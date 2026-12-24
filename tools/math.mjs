// mdBook preprocessor: turns LaTeX into MathML while the book is built.
// $...$ is a formula in a sentence. $$...$$ in its own paragraph is a display formula.
// Code is left alone. Write \$ for a dollar sign. A LaTeX error or an unpaired $ stops the build.
// Temml 0.14.1 (MIT) is in tools/vendor/temml, so the build downloads nothing.
import { readFileSync } from "node:fs";
import vm from "node:vm";

if (process.argv[2] === "supports") process.exit(process.argv[3] === "html" ? 0 : 1);

const temml = vm.runInThisContext(
  readFileSync(new URL("vendor/temml/temml.min.js", import.meta.url), "utf8") + "\n;temml");

const render = (tex, displayMode) =>
  temml.renderToString(tex.trim(), { displayMode, throwOnError: true })
    .replace(/\n/g, " ").replace(/\*/g, "&#42;").replace(/_/g, "&#95;"); // not Markdown

// In order: fenced code, HTML comments, inline code, \$, display formula, inline formula, a lone $.
const PARTS = /^([ \t>]*)(`{3,}|~{3,})[^\n]*\n[\s\S]*?^[ \t>]*\2[^\n]*$|<!--[\s\S]*?-->|(`+)[^`][\s\S]*?\3|\\\$|\$\$([\s\S]+?)\$\$|\$([^\s$](?:[^$\n]*[^\s$])?)\$|\$/gm;

function convert(text, where) {
  return text.replace(PARTS, (all, _indent, _fence, _tick, display, inline) => {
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
