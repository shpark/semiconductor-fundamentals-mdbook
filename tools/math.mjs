// mdBook preprocessor: turns LaTeX into MathML while the book is built.
// $...$ is a formula in a sentence. $$...$$ in its own paragraph is a display formula.
// Extra commands: \res{+2\ \text{ps}} is a final result (bold), \mark{5} has a grey background.
// A calculation with labelled blocks: \begin{blocks} ... \end{blocks} inside $$...$$, with \term{25}{logic} for a
// number and its name, and \key{5}{buffer} for the one that matters most. & and \\ work as in aligned.
// Code is left alone. Write \$ for a dollar sign. A LaTeX error or an unpaired $ stops the build.
// Temml 0.14.1 (MIT) is in tools/vendor/temml, so the build downloads nothing.
import { readFileSync } from "node:fs";
import vm from "node:vm";

if (process.argv[2] === "supports") process.exit(process.argv[3] === "html" ? 0 : 1);

const temml = vm.runInThisContext(
  readFileSync(new URL("vendor/temml/temml.min.js", import.meta.url), "utf8") + "\n;temml");

const macros = { "\\res": "\\class{res}{#1}", "\\mark": "\\class{mark}{#1}" };
const safe = html => html.replace(/\n/g, " ").replace(/\*/g, "&#42;").replace(/_/g, "&#95;"); // not Markdown
const temmlHtml = (tex, displayMode) =>
  safe(temml.renderToString(tex.trim(), { displayMode, throwOnError: true, trust: ({ command }) => command === "\\class", macros: { ...macros } }));

// \\[4pt] before a line with a new left side: a little space between two calculations. Temml ignores it.
const spaced = tex => tex.replace(/\\\\\[[^\]]*\](?=\s*[^\s&][^&]*&)/g, "\\\\ \\class{gap}{}").replace(/\\\\\[[^\]]*\]/g, "\\\\");

// Parts of a formula outside braces. Commands and braces stay in one piece.
function pieces(tex) {
  const out = [];
  for (let i = 0; i < tex.length;) {
    let j = i + 1;
    if (tex[i] === "\\") { j = i + (/^\\([A-Za-z]+|.)/s.exec(tex.slice(i))?.[0].length ?? 1); }
    else if (tex[i] === "{") {
      let depth = 1;
      for (; j < tex.length && depth; j++) { if (tex[j] === "\\") j++; else if (tex[j] === "{") depth++; else if (tex[j] === "}") depth--; }
      if (depth) throw new Error("a { without a }");
    }
    out.push(tex.slice(i, j));
    i = j;
  }
  return out;
}
const split = (list, mark) => list.reduce((all, x) => (x === mark ? all.push([]) : all.at(-1).push(x), all), [[]]);
const REL = { "=": "=", "<": "&lt;", ">": "&gt;", "\\approx": "≈", "\\le": "≤", "\\ge": "≥", "\\ne": "≠" };
const OP = { "+": "+", "-": "−", "/": "/", "\\times": "×", "\\cdot": "·", "\\div": "÷" };
const SPACE = /^(\s+|\\[ ,;:!]|\\q?quad)$/;
const inner = arg => { if (arg?.[0] !== "{") throw new Error("write \\term{number}{name}"); return arg.slice(1, -1); };
const plain = text => { if (!text.trim() || /[\\$]/.test(text)) throw new Error(`the name of a block is plain text: "${text}"`); return safe(text.trim().replace(/&/g, "&amp;").replace(/</g, "&lt;")); };

// Plain numbers with units become text, so that they line up with the blocks. Everything else is MathML.
function value(tex) {
  const res = tex.trim().match(/^\\res\{([\s\S]*)\}$/);
  const text = (res ? res[1] : tex).replace(/\\text\{([^{}]*)\}/g, (_, s) => s.replace(/[A-Za-z]/g, c => "\u0001" + c).replace(/-/g, "\u0002"))
    .replace(/\{,\}/g, ",").replace(/\\times/g, "×").replace(/\\%/g, "%").replace(/\\[ ,]/g, "\u00a0").replace(/-/g, "−").trim();
  if (/[\\{}^_$&<>]|(?<!\u0001)[A-Za-z]/.test(text)) return temmlHtml(/\\frac/.test(tex) ? "\\displaystyle " + tex : tex, false);
  const html = safe(text.replace(/\u0001/g, "").replace(/\u0002/g, "-").replace(/(?<=[\d)%])\s*([+−×/])\s*(?=[\d(])/g, " $1 "));
  return res ? `<strong>${html}</strong>` : `<span>${html}</span>`;
}

// One side of a line. A group never breaks: a sign stays with the number after it, ")" with the one before it.
function side(list) {
  const groups = [];
  let signs = "", tex = "", rel = false;
  const push = html => { groups.push(signs + html); signs = ""; };
  const flush = () => { if (tex.trim() && !SPACE.test(tex)) push(value(tex)); tex = ""; };
  const hasBlock = from => { for (let k = from; k < list.length && !(list[k] in REL); k++) if (/^\\(term|key)$/.test(list[k])) return true; return false; };
  let blocks = hasBlock(0);
  for (let i = 0; i < list.length; i++) {
    const x = list[i];
    if (x in REL) { flush(); signs += `<i>${REL[x]}</i>`; blocks = hasBlock(i + 1); }
    else if (x === "\\term" || x === "\\key") {
      flush();
      const next = () => { do i++; while (/^\s+$/.test(list[i] ?? "")); return inner(list[i]); };
      const number = next(), name = next();
      push(`<span class="${x === "\\key" ? "block key" : "block"}">${value(number)}<small>${plain(name)}</small></span>`);
    }
    else if (blocks && x in OP) { flush(); signs += `<i>${OP[x]}</i>`; }
    else if (blocks && (x === "(" || x === "[")) { flush(); signs += `<i>${x}</i>`; }
    else if (blocks && (x === ")" || x === "]")) {
      flush();
      if (!groups.length) throw new Error(`${x} without a number before it`);
      let up = "";
      if (list[i + 1] === "^") { const e = list[i + 2] ?? ""; up = `<sup>${plain(e[0] === "{" ? inner(e) : e).replace("-", "−")}</sup>`; i += 2; }
      groups[groups.length - 1] += `<i>${x}${up}</i>`;
    }
    else tex += x;
  }
  flush();
  if (signs) groups.push(signs);
  return groups.map(g => `<span class="group">${g}</span>`).join("");
}
function blockLines(tex) {
  const rows = split(pieces(tex.replace(/\\\\\[[^\]]*\]/g, "\\\\")), "\\\\").filter(row => row.join("").trim());
  return `<div class="blocks">` + rows.map(row => {
    const [left, ...right] = split(row, "&");
    if (right.length !== 1) throw new Error("each line of blocks needs exactly one &");
    const name = left.join("").trim();
    const plain = /\\(term|key)\b/.test(right[0].join("")) ? "" : " plain"; // a line without blocks is lower
    return `<div class="sum-name${plain}">${name ? value(name) : ""}</div><div class="sum${plain}">${side(right[0])}</div>`;
  }).join("") + `</div>`;
}
function render(tex, displayMode) {
  const blocks = tex.trim().match(/^\\begin\{blocks\}([\s\S]*)\\end\{blocks\}$/);
  if (blocks && displayMode) return blockLines(blocks[1]);
  return temmlHtml(spaced(tex), displayMode);
}

// In order: fenced code, HTML comments, inline code, \$, display formula, inline formula, a lone $.
const PARTS = /^([ \t>]*)(`{3,}|~{3,})[^\n]*\n[\s\S]*?^[ \t>]*\2[^\n]*$|<!--[\s\S]*?-->|(`+)[^`][\s\S]*?\3|\\\$|\$\$([\s\S]+?)\$\$|\$([^\s$](?:[^$\n]*[^\s$])?)\$|\$/gm;

// A calculation in a table cell with a line break, such as "| 35 + 5 - 38<br>= **+2 ps** |", keeps its lines in one piece.
const cells = text => text.replace(/^\|.*<br>.*$/gm, row => row.split(/(?<!\\)\|/).map(cell => !/<br>/.test(cell) ? cell.replace(/^(\s*(?:\*\*)?[\d.,]+) (\S{1,4}\s*)$/, "$1\u00a0$2")
  : cell.replace(/(?<=^|[\s(*])-(?=\s?[\d(<])/g, "−").replace(/(?<=\S) (?=[+−×/=<>] ?\S)|(?<=[+−×/=]) (?=\S)|(?<=\d) (?=[A-Za-zµΩ°%])/g, "\u00a0")).join("|"));

function convert(text, where) {
  return cells(text).replace(PARTS, (all, _indent, _fence, _tick, display, inline) => {
    try {
      if (all === "\\$") return "&#36;";
      if (display) return `<div class="formula" tabindex="0" role="group" aria-label="Formula">${render(display, true)}</div>`;
      if (inline) return render(inline, false);
      if (all === "$") throw new Error("a $ without a partner; write \\$ for a dollar sign");
      return all;
    } catch (error) {
      console.error(`PROBLEM ${where}: ${error.message}\n  in: ${all}`);
      process.exit(1);
    }
  });
}

function walk(items) {
  for (const { Chapter: chapter } of items) {
    if (!chapter) continue;
    chapter.content = convert(chapter.content, chapter.path ?? chapter.name);
    walk(chapter.sub_items);
  }
}

const [, book] = JSON.parse(readFileSync(0, "utf8"));
walk(book.items);
process.stdout.write(JSON.stringify(book));
