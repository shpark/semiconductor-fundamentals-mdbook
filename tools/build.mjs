// Builds the English book into book/ and the Korean one into book/ko/. Usage: node tools/build.mjs [path/to/mdbook]
import { spawnSync } from "node:child_process";
import { copyFileSync, readdirSync, readFileSync, writeFileSync } from "node:fs";
import path from "node:path";
import vm from "node:vm";
import { fileURLToPath } from "node:url";
import { experimentIsCurrent } from "./i18n.mjs";

const root = fileURLToPath(new URL("..", import.meta.url));
const mdbook = process.argv[2] ?? "mdbook";
function build(out, env) {
  const { status, error } = spawnSync(mdbook, ["build", root, "-d", path.join(root, out)], { stdio: "inherit", env: { ...process.env, ...env } });
  if (status !== 0) { console.error(error?.message ?? "mdbook failed"); process.exit(1); }
}
build("book", {}); // empties book/ first, so it must run before the other language
build("book/ko", { MDBOOK_BOOK__LANGUAGE: "ko", MDBOOK_OUTPUT__HTML__SITE_URL: "/ko/", MDBOOK_BOOK__TITLE: "실리콘 검증 엔지니어를 위한 반도체 기초" });
for (const file of readdirSync(path.join(root, "src/experiment"))) {
  if (experimentIsCurrent("ko", file)) copyFileSync(path.join(root, "po/experiment-ko", file), path.join(root, "book/ko/experiment", file));
  else console.error(`note: experiment/${file} is English in the Korean book (no current translation)`);
}

// mdBook drops every word without English letters from its search index. Build the Korean index again
// from the texts in it, with the search library of the book. theme/language.js does the same for the query.
const ko = path.join(root, "book/ko"), named = start => path.join(ko, readdirSync(ko).find(f => f.startsWith(start) && f.endsWith(".js")));
const context = vm.createContext({ console: { warn() {} } });
context.window = context;
vm.runInContext(readFileSync(named("elasticlunr"), "utf8"), context);
context.search = {};
const file = named("searchindex");
vm.runInContext(readFileSync(file, "utf8"), context);
const { elasticlunr, search } = context;
const trim = word => word.replace(/^[^\p{L}\p{N}_]+|[^\p{L}\p{N}_]+$/gu, "");
elasticlunr.Pipeline.registerFunction(trim, "trimmer");
const old = search.index, index = new elasticlunr.Index();
index.pipeline.add(trim, elasticlunr.stopWordFilter, elasticlunr.stemmer);
index.setRef(old.ref);
old.fields.forEach(field => index.addField(field));
Object.values(old.documentStore.docs).forEach(doc => index.addDoc(doc));
search.index = index.toJSON();
writeFileSync(file, `window.search = Object.assign(window.search, ${JSON.stringify(search)});`);
