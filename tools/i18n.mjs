// Translations. English is the only source; po/LANG.po holds the other language, one entry per paragraph.
// 1. mdBook preprocessor: swaps paragraphs, chapter titles and figure labels when book.language is not "en".
//    Anything without a matching entry (new or changed English text) stays English.
// 2. node tools/i18n.mjs merge LANG DIR : checks the translated chapters in DIR and writes po/LANG.po.
//    DIR has the same files as src/ (Markdown with the same paragraphs) and figures.json (see "figures").
// 3. node tools/i18n.mjs export LANG DIR : writes such a DIR from po/LANG.po, to edit or to extend it.
// 4. node tools/i18n.mjs check LANG DIR FILE... : the checks of "merge" for some files, writes nothing.
// 5. node tools/i18n.mjs status LANG    : lists the English paragraphs that have no translation.
import { existsSync, mkdirSync, readFileSync, readdirSync, writeFileSync } from "node:fs";
import { createHash } from "node:crypto";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = fileURLToPath(new URL("..", import.meta.url));
const SRC = path.join(ROOT, "src");
const read = file => readFileSync(file, "utf8");
const key = (where, text) => where + "\u0004" + text;

// Paragraphs are separated by empty lines. Code, formulas and figures stay in one piece.
export function blocks(text) {
  const out = [];
  let now = [], until = null;
  const flush = () => { if (now.length) out.push(now.join("\n")); now = []; };
  for (const line of text.replace(/\s+$/, "").split("\n")) {
    if (!until && !line.trim()) { flush(); continue; }
    now.push(line);
    const fence = line.match(/^[\s>]*(`{3,}|~{3,})/);
    if (until) { if (until.test(line)) until = null; }
    else if (fence) until = new RegExp("^[\\s>]*" + fence[1] + "\\s*$");
    else if (/^\s*<figure\b/.test(line) && !line.includes("</figure>")) until = /<\/figure>/;
  }
  flush();
  return out;
}

// The texts of a figure: labels, title, description, caption.
const LABEL = /(<(text|title|desc|figcaption)\b[^>]*>)([\s\S]*?)(?=<\/\2>)/g;
const labels = figure => [...figure.matchAll(LABEL)].map(m => m[3]);
const figureName = figure => "figure:" + (figure.match(/<title id="([^"]+)-t"/)?.[1] ?? "?");
const INCLUDE = /^\{\{#include (\S+\.html)\}\}$/;

const words = text => text.replace(/<[^>]+>/g, " ").match(/[A-Za-z]{2,}/);
const slug = title => title.replace(/<[^>]+>|[*`]/g, "").trim().toLowerCase()
  .replace(/[^\p{L}\p{N}_\s-]/gu, "").replace(/\s/g, "-");

export function parsePo(text) {
  const map = new Map();
  for (const entry of text.split(/\n\s*\n/)) {
    const field = {};
    let name = null;
    for (const line of entry.split("\n")) {
      const m = line.match(/^(?:(msgctxt|msgid|msgstr) )?(".*")\s*$/);
      if (!m) continue;
      if (m[1]) name = m[1];
      field[name] = (field[name] ?? "") + JSON.parse(m[2]);
    }
    if (/^#,.*\bfuzzy\b/m.test(entry) || !field.msgid || !field.msgstr) continue;
    map.set(key(field.msgctxt, field.msgid), field.msgstr);
  }
  return map;
}
const loadPo = lang => {
  const file = path.join(ROOT, "po", lang + ".po");
  return existsSync(file) ? parsePo(read(file)) : new Map();
};
const quote = text => text.split(/(?<=\n)/).map(JSON.stringify).join("\n");

const translateFigure = (figure, po) => {
  const name = figureName(figure);
  return figure.replace(LABEL, (all, open, _tag, text) => open + (po.get(key(name, text)) ?? text));
};

// Markdown rules that fail when a Korean particle follows directly:
// the end of bold text after a bracket or % ("**5 %**입니다"), and the closing quotation mark ("경로"와).
function typography(text) {
  if (/^[\s>]*(```|~~~|\$\$)/.test(text)) return text;
  let open = false;
  return text
    .replace(/`[^`]*`|\*\*(\S(?:[^*]*?\S)?)\*\*/g, (all, bold, at, whole) => bold && /[가-힣]/.test(whole[at + all.length] ?? "") ? `<strong>${bold}</strong>` : all)
    .replace(/`[^`]*`|<[^>]+>|\$[^$\n]+\$|\]\([^)]*\)|"/g, all => all === '"' ? ((open = !open) ? "“" : "”") : all);
}

function translateChapter(text, file, po) {
  const used = new Map();
  return blocks(text).map(block => {
    const include = block.match(INCLUDE);
    if (include) return translateFigure(read(path.join(SRC, path.dirname(file), include[1])).trim(), po);
    if (/^\s*<figure\b/.test(block)) return translateFigure(block, po);
    const heading = block.match(/^#+ +(.*)$/);
    const text = po.get(key(file, block)) ?? block;
    if (!heading) return typography(text);
    // Same link target as the English heading.
    const id = slug(heading[1]), n = used.get(id) ?? 0;
    used.set(id, n + 1);
    return `${typography(text)} {#${n ? id + "-" + n : id}}`;
  }).join("\n\n") + "\n";
}

const summaryTitles = () => read(path.join(SRC, "SUMMARY.md")).split("\n")
  .map(line => (line.match(/^\s*(?:- )?\[(.*)\]\(/) ?? line.match(/^# (.*)/))?.[1]).filter(Boolean);

function preprocess() {
  const [context, book] = JSON.parse(readFileSync(0, "utf8"));
  const lang = context.config.book?.language ?? "en";
  if (lang !== "en") {
    const po = loadPo(lang);
    const title = text => po.get(key("SUMMARY.md", text)) ?? text;
    const walk = items => {
      for (const item of items) {
        if (item.PartTitle) item.PartTitle = title(item.PartTitle);
        const chapter = item.Chapter;
        if (!chapter) continue;
        if (chapter.source_path ?? chapter.path) chapter.content = translateChapter(chapter.content, chapter.source_path ?? chapter.path, po);
        chapter.name = title(chapter.name);
        walk(chapter.sub_items);
      }
    };
    walk(book.items);
  }
  process.stdout.write(JSON.stringify(book));
}

const chapters = () => readdirSync(SRC, { recursive: true }).filter(f => f.endsWith(".md") && f !== "SUMMARY.md").sort();

// Every figure once: name -> its texts, in drawing order.
function figures() {
  const all = {};
  for (const file of chapters())
    for (const block of blocks(read(path.join(SRC, file)))) {
      const include = block.match(INCLUDE);
      const figure = include ? read(path.join(SRC, path.dirname(file), include[1])) : /^\s*<figure\b/.test(block) ? block : null;
      if (figure) all[figureName(figure)] = { file, texts: [...new Set(labels(figure))] };
    }
  return all;
}

const isFigure = block => INCLUDE.test(block) || /^\s*<figure\b/.test(block);
const count = list => list.reduce((map, x) => map.set(x, (map.get(x) ?? 0) + 1), new Map());
const missing = (a, b) => { const m = count(b); return a.filter(x => { const n = m.get(x) ?? 0; m.set(x, n - 1); return n <= 0; }); };
const numbers = text => (text.replace(/\{,\}/g, ",").replace(/\]\([^)]*\)/g, "]").match(/\d+(?:,\d{3})*(?:\.\d+)?/g) ?? []);
// "Thirty chips" may become "칩 30개".
const WORDS = { 0: "zero|no", 1: "one|a|an|first|once|single", 2: "two|second|twice|both|half|double|pair", 3: "three|third|thirds", 4: "four|fourth|quarter", 5: "five|fifth", 6: "six|sixth", 7: "seven|seventh", 8: "eight|eighth", 9: "nine|ninth", 10: "ten|tenth|tens", 11: "eleven", 12: "twelve", 13: "thirteen", 14: "fourteen", 15: "fifteen", 16: "sixteen", 20: "twenty", 29: "twenty-nine", 30: "thirty", 40: "forty", 50: "fifty|half", 60: "sixty", 90: "ninety", 100: "hundred", "1,000": "thousand", 1000: "thousand" };
const spelled = en => Object.entries(WORDS).filter(([, w]) => new RegExp(`\\b(${w})\\b`, "i").test(en)).map(([n]) => n);
// \term{number}{name} in a formula: the name is translated, the number is not.
const BLOCK = /\\(term|key)\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}\s*\{([^{}]*)\}/g;
const formulas = text => [...text.matchAll(/\$\$([\s\S]+?)\$\$|(?<!\\)\$([^$\n]+)\$/g)].map(m => (m[1] ?? m[2]).replace(BLOCK, "\\$1{$2}{T}").replace(/\\text\{(?:[^{}])*\}/g, "T").replace(/\s+/g, ""));
const shape = block => block.split("\n").map(line => line.match(/^\s*(#+ |[-*] (?:\[[ x]\] )?|\d+\. |> ?|\||```)?/)[1]?.trim() ?? "").filter(Boolean).join(" ");
const tags = text => text.match(/<\/?[a-z][^>]*>/g) ?? [];

// Differences between an English paragraph and its translation. Empty list: fine.
export function compare(en, tr) {
  const bad = [];
  if (shape(en) !== shape(tr)) bad.push(`shape "${shape(en).slice(0, 60)}" became "${shape(tr).slice(0, 60)}"`);
  for (const [what, get] of [["number", numbers], ["formula", formulas], ["link", t => t.match(/\]\([^)]*\)/g) ?? []],
    ["tag", tags], ["code", t => t.match(/`[^`\n]+`/g) ?? []], ["cells", t => t.split("\n").filter(l => /^\s*\|/.test(l)).map(l => String(l.replace(/\\\|/g, "").split("|").length))]]) {
    const lost = missing(get(en), get(tr));
    let extra = missing(get(tr), get(en));
    if (what === "number") {
      extra = extra.filter(n => !spelled(en).includes(n));
      if (/\b(hundred|thousand|million|billion)\b/i.test(en) && /\d[\d,.]*[만억]/.test(tr)) continue; // 3.5 million = 350만; a person must check these
      if (/\b(January|February|March|April|May|June|July|August|September|October|November|December)\b/.test(en)) extra = extra.filter(n => +n > 12);
    }
    if (lost.length || extra.length) bad.push(`${what}: lost [${lost.join(" ; ")}], new [${extra.join(" ; ")}]`);
  }
  const noWords = /^\$\$/.test(en) && !/[a-z]{4,}/.test([...en.replace(/_\{\\text\{[^{}]*\}\}/g, "").matchAll(/\\text\{([^{}]*)\}/g)].map(m => m[1]).concat([...en.matchAll(BLOCK)].map(m => m[3])).join(" ").replace(/\b(setup|hold|slack|skew|jitter|overdrive|clock gated|power gated|retention)\b/g, "")); // terms that stay in English
  if (!noWords && (words(en)?.length && en.replace(/\$[^$]*\$|\]\([^)]*\)|<[^>]*>|`[^`]*`/g, "").match(/[A-Za-z]{3,}/g)?.length > 6) && !/[가-힣]/.test(tr) && !/[^\x00-\x7f]{3}/.test(tr)) bad.push("not translated");
  if ((tr.match(/\*\*/g)?.length ?? 0) % 2) bad.push("odd number of **");
  return bad;
}

function merge(lang, dir, only = null) {
  const po = [], old = loadPo(lang), seen = new Set();
  let problems = 0, missingFiles = 0;
  const say = text => { problems++; console.log(text); };
  const add = (where, en, tr) => {
    if (!en.trim() || !tr?.trim() || seen.has(key(where, en))) return;
    seen.add(key(where, en));
    po.push(`msgctxt ${quote(where)}\nmsgid ${quote(en)}\nmsgstr ${quote(tr)}`);
  };
  const titles = path.join(dir, "titles.json");
  const named = existsSync(titles) ? JSON.parse(read(titles)) : {};
  for (const t of summaryTitles()) { if (!named[t] && !old.get(key("SUMMARY.md", t))) say(`titles.json: no title for "${t}"`); add("SUMMARY.md", t, named[t] ?? old.get(key("SUMMARY.md", t))); }
  for (const file of only ?? chapters()) {
    if (file === "figures.json") continue;
    const en = blocks(read(path.join(SRC, file)));
    const translated = path.join(dir, file);
    if (!existsSync(translated)) { missingFiles++; for (const b of en) add(file, b, old.get(key(file, b))); continue; }
    const tr = blocks(read(translated));
    if (en.length !== tr.length) {
      const i = en.findIndex((b, k) => shape(b) !== shape(tr[k] ?? "") || isFigure(b) !== isFigure(tr[k] ?? ""));
      say(`${file}: ${en.length} paragraphs in English, ${tr.length} in the translation; first different place, paragraph ${i + 1}: ${en[i]?.slice(0, 80)}`);
      continue;
    }
    en.forEach((b, i) => {
      if (isFigure(b)) { if (b !== tr[i]) say(`${file}, paragraph ${i + 1}: leave the figure as it is`); return; }
      for (const bad of compare(b, tr[i])) say(`${file}, paragraph ${i + 1} (${b.slice(0, 50).replace(/\n/g, " ")}): ${bad}`);
      add(file, b, tr[i]);
    });
  }
  const drawn = path.join(dir, only && !only.includes("figures.json") ? "none" : "figures.json");
  const have = existsSync(drawn) ? JSON.parse(read(drawn)) : {};
  for (const [name, { texts }] of Object.entries(figures()))
    for (const text of texts) {
      const tr = have[name]?.[text] ?? old.get(key(name, text));
      if (!tr) { if (existsSync(drawn)) say(`${name}: no translation for "${text.slice(0, 60)}"`); continue; }
      for (const bad of compare(text, tr)) say(`${name} "${text.slice(0, 40)}": ${bad}`);
      add(name, text, tr);
    }
  if (only) { console.log(`${problems} problems`); process.exit(problems ? 1 : 0); }
  mkdirSync(path.join(ROOT, "po"), { recursive: true });
  const head = `# Translation of the book. Made with: node tools/i18n.mjs merge ${lang} DIR\nmsgid ""\nmsgstr "Language: ${lang}\\nMIME-Version: 1.0\\nContent-Type: text/plain; charset=UTF-8\\nContent-Transfer-Encoding: 8bit\\n"`;
  writeFileSync(path.join(ROOT, "po", lang + ".po"), [head, ...po].join("\n\n") + "\n");
  console.log(`${po.length} entries, ${missingFiles} chapters not in ${dir}, ${problems} problems`);
  process.exit(problems ? 1 : 0);
}

function exportDir(lang, dir) {
  const po = loadPo(lang), get = (w, t) => po.get(key(w, t)) ?? t;
  const write = (file, text) => { mkdirSync(path.dirname(path.join(dir, file)), { recursive: true }); writeFileSync(path.join(dir, file), text); };
  for (const file of chapters()) write(file, blocks(read(path.join(SRC, file))).map(b => get(file, b)).join("\n\n") + "\n");
  write("titles.json", JSON.stringify(Object.fromEntries(summaryTitles().map(t => [t, get("SUMMARY.md", t)])), null, 1));
  write("figures.json", JSON.stringify(Object.fromEntries(Object.entries(figures()).map(([n, f]) => [n, Object.fromEntries(f.texts.map(t => [t, get(n, t)]))])), null, 1));
}

function status(lang) {
  const po = loadPo(lang);
  let open = 0;
  const look = (where, text) => { if (words(text) && !po.has(key(where, text))) { open++; console.log(`${where}: ${text.slice(0, 90).replace(/\n/g, " ")}`); } };
  for (const t of summaryTitles()) look("SUMMARY.md", t);
  for (const file of chapters()) for (const b of blocks(read(path.join(SRC, file)))) if (!isFigure(b)) look(file, b);
  for (const [name, f] of Object.entries(figures())) for (const t of f.texts) look(name, t);
  for (const file of readdirSync(path.join(SRC, "experiment"))) if (!experimentIsCurrent(lang, file)) { open++; console.log(`experiment/${file}: no current translation`); }
  console.log(open ? `${open} texts without a translation` : "everything is translated");
  process.exit(open ? 1 : 0);
}

// The interactive pages are translated as whole files: po/experiment-LANG/NAME.html.
// Their second line names the English version that was translated.
export const stamp = file => createHash("sha256").update(readFileSync(path.join(SRC, "experiment", file))).digest("hex").slice(0, 16);
export function experimentIsCurrent(lang, file) {
  const own = path.join(ROOT, "po", "experiment-" + lang, file);
  return existsSync(own) && read(own).includes(`<!-- translated from ${stamp(file)} -->`);
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const [, , command, a, b] = process.argv;
  if (command === "supports") process.exit(a === "html" ? 0 : 1);
  else if (command === "merge" && b) merge(a, b);
  else if (command === "check" && b) merge(a, b, process.argv.slice(5));
  else if (command === "export" && b) exportDir(a, b);
  else if (command === "status" && a) status(a);
  else if (!command) preprocess();
  else { console.error("usage: node tools/i18n.mjs merge LANG DIR | check LANG DIR FILE... | export LANG DIR | status LANG"); process.exit(2); }
}
