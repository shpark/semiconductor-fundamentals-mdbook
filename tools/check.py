"""Check the book sources and the built site.

Usage (after "mdbook build"): python3 -I tools/check.py <book-root>
Standard library only. Exit code 0: no problems. 1: problems found. 2: wrong usage.
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

SITE = "http://book.invalid/"  # stand-in for the site root, never contacted
LOCAL_PATH = re.compile(r"/(?:home|mnt)/")
CSS_URL = re.compile(r"""url\(\s*(?:"([^"]*)"|'([^']*)'|([^)"'\s]*))\s*\)|@import\s+["']([^"']+)["']""")
JS_REMOTE = re.compile(r"""\b(?:import|importScripts|from)\s*\(?\s*["'`](?:https?:)?//[^"'`]*""")
# "[text](target)" or "[text][name]" in the visible text: Markdown that was not turned into a link,
# for example right after </details> without a blank line, or with an undefined name.
RAW_LINK = re.compile(r"\[[^\[\]]+\](?:\([^()\s]+\)|\[[^\[\]]+\])")
TEXT_FILES = {".html", ".css", ".js", ".mjs", ".md", ".svg", ".json", ".txt", ".xml"}
# Attributes that make the browser load a file. Plain <a href> is only a link.
LOADS = {("script", "src"), ("link", "href"), ("img", "src"), ("iframe", "src"), ("source", "src"),
         ("audio", "src"), ("video", "src"), ("video", "poster"), ("track", "src"), ("embed", "src"),
         ("object", "data"), ("input", "src"), ("image", "href"), ("image", "xlink:href"),
         ("use", "href"), ("use", "xlink:href")}

problems = []


def problem(where, message):
    problems.append(f"{where}: {message}")


def read(path):
    return path.read_text(encoding="utf-8")


def css_urls(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    return [next(g for g in m.groups() if g is not None) for m in CSS_URL.finditer(css)]


class Page(HTMLParser):
    """Collect ids, links, loaded files and <details> balance of one built page."""

    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.base = None
        self.ids = set()
        self.links = []  # (url, is_loaded_by_browser)
        self.scripts = []
        self.raw_links = []
        self.code = 0  # depth of <code> and <pre>
        self.details = 0
        self.details_error = False
        self.inside = None
        self.feed(text)
        self.close()

    def handle_starttag(self, tag, attrs):
        self.inside = tag if tag in ("script", "style") else None
        if tag == "details":
            self.details += 1
        elif tag in ("code", "pre"):
            self.code += 1
        for name, value in attrs:
            if value is None:
                continue
            if name == "id" or (tag == "a" and name == "name"):
                self.ids.add(value)
            elif tag == "base" and name == "href":
                self.base = self.base or value
            elif (tag, name) in LOADS:
                self.links.append((value, True))
            elif name == "srcset":
                self.links += [(part.split()[0], True) for part in value.split(",") if part.strip()]
            elif name == "href":
                self.links.append((value, False))
            elif name == "style":
                self.links += [(url, True) for url in css_urls(value)]

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)  # HTML ignores "/>" on tags such as <details/>
        self.inside = None

    def handle_endtag(self, tag):
        self.inside = None
        if tag == "details":
            self.details -= 1
            if self.details < 0:
                self.details_error = True
                self.details = 0
        elif tag in ("code", "pre"):
            self.code = max(0, self.code - 1)

    def handle_data(self, data):
        if self.inside == "style":
            self.links += [(url, True) for url in css_urls(data)]
        elif self.inside == "script":
            self.scripts.append(data)
        elif not self.code:
            self.raw_links += RAW_LINK.findall(data)


def check_summary(src):
    """SUMMARY.md and the Markdown files must name each other."""
    listed = set()
    for title, target in re.findall(r"\[([^\]]*)\]\(([^)]*)\)", read(src / "SUMMARY.md")):
        target = unquote(target.strip())
        if not target:
            problem("src/SUMMARY.md", f'entry "{title}" has no file')
        elif target in listed:
            problem("src/SUMMARY.md", f"{target} is listed twice")
        elif not (src / target).is_file():
            problem("src/SUMMARY.md", f"{target} does not exist")
        listed.add(target)
    if not listed - {""}:
        problem("src/SUMMARY.md", "no entries found")
    for path in sorted(src.rglob("*.md")):
        name = path.relative_to(src).as_posix()
        if name != "SUMMARY.md" and name not in {Path(t).as_posix() for t in listed}:
            problem(f"src/{name}", "is not listed in SUMMARY.md")
    return listed - {""}


def check_markdown(path, where):
    """Code fences must be closed, and <details> outside code must be balanced."""
    fence, opened, opened_details = None, 0, []
    for number, line in enumerate(read(path).splitlines(), 1):
        mark = re.match(r"[\s>]*(`{3,}|~{3,})(.*)$", line)
        if fence:
            if mark and mark[1][0] == fence[0] and len(mark[1]) >= len(fence):
                if not mark[2].strip():
                    fence = None
                else:
                    problem(f"{where}:{number}", f"new code fence inside the one from line {opened}")
            continue
        if mark and not (mark[1][0] == "`" and "`" in mark[2]):
            fence, opened = mark[1], number
            continue
        for tag in re.findall(r"<(/?)details\b", re.sub(r"(`+).*?\1", "", line), flags=re.I):
            if not tag:
                opened_details.append(number)
            elif opened_details:
                opened_details.pop()
            else:
                problem(f"{where}:{number}", "</details> without <details>")
    if fence:
        problem(f"{where}:{opened}", "code fence is never closed")
    for number in opened_details:
        problem(f"{where}:{number}", "<details> is never closed")


def check_quizzes(path, where):
    """<div class="quiz">: a list of choices, and <details> that starts with one explanation for each of them."""
    for quiz in re.finditer(r'^<div class="quiz([^"]*)"([^>]*)>\n(.*?)^</div>', read(path), flags=re.M | re.S):
        line = f"{where}:{read(path)[:quiz.start()].count(chr(10)) + 1}"
        question, _, answer = quiz[3].partition("<details>")
        choices = re.findall(r"^- \[(.)\] ", question, flags=re.M)
        first = next((block for block in answer.split("\n\n") if block.startswith("- [")), "")
        reasons = re.findall(r"^- \[(.)\] ", first, flags=re.M)
        if len(choices) < 2 or len(choices) != len(reasons):
            problem(line, f"quiz with {len(choices)} choices and {len(reasons)} explanations")
        if "x" in choices or "x" not in reasons or (quiz[1] != " all" and reasons.count("x") != 1):
            problem(line, "quiz: mark the true choices in the explanations, and only one unless it has class \"quiz all\"")
        after = answer.partition(first)[2].lstrip("\n") if first else ""
        if after.startswith("- "):
            problem(line, "quiz: the solution starts with a list, which joins the explanations; put <!-- --> between them")
        at = re.search(r'data-at="([^"]*)"', quiz[2])
        if at and len(at[1].split()) != len(choices):
            problem(line, "quiz: data-at needs one position for each choice")


def check_local_paths(path, where):
    for number, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        for match in LOCAL_PATH.finditer(line):
            problem(f"{where}:{number}", f"local path: ...{line[max(0, match.start() - 20):match.end() + 40]}")


def check_url(url, loaded, base, where, book, pages):
    """One link or asset, resolved the way a browser does it."""
    url = url.strip()
    try:
        full = urlsplit(urljoin(base, url))
    except ValueError as error:
        problem(where, f"bad URL {url}: {error}")
        return
    if full.scheme not in ("http", "https"):
        if full.scheme == "file":
            problem(where, f"file URL: {url}")
        return  # data:, mailto: and similar
    if full.netloc != urlsplit(SITE).netloc:
        if loaded:
            problem(where, f"loads a remote file: {url}")
        return
    name = unquote(full.path).lstrip("/")
    target = book / name
    if target.is_dir():
        target = target / "index.html"
    if not target.is_file():
        problem(where, f"broken link: {url}")
        return
    fragment = unquote(full.fragment)
    page = pages.get(target.relative_to(book).as_posix())
    if page and fragment and fragment.lower() != "top" and fragment not in page.ids:
        problem(where, f"link to a missing fragment: {url}")


def check_built(book, listed):
    for name in sorted(listed):
        parts = Path(name)
        stem = "index" if parts.stem.lower() == "readme" else parts.stem
        if not (book / parts.with_name(stem + ".html")).is_file():
            problem(f"src/{name}", "has no built page; run mdbook build again")
    files = {p.relative_to(book).as_posix(): p for p in sorted(book.rglob("*")) if p.is_file()}
    pages = {name: Page(read(p)) for name, p in files.items() if p.suffix == ".html"}
    links = 0
    for name, page in pages.items():
        where = f"book/{name}"
        base = urljoin(SITE + name, page.base or "")
        if page.details or page.details_error:
            problem(where, "<details> tags are not balanced")
        for text in dict.fromkeys(page.raw_links):
            problem(where, f"Markdown link shown as plain text: {text}")
        for url, loaded in dict.fromkeys(page.links):
            links += 1
            # mdBook gives 404.html a <base href="/">, so the browser takes its heading
            # link "#..." to the home page. Harmless: only check that the heading exists.
            own = page.base and url.startswith("#")
            check_url(url, loaded, SITE + name if own else base, where, book, pages)
        for match in JS_REMOTE.finditer("\n".join(page.scripts)):
            problem(where, f"script loads a remote file: {match[0]}")
    for name, path in files.items():
        if path.suffix == ".css":
            for url in dict.fromkeys(css_urls(read(path))):
                links += 1
                check_url(url, True, SITE + name, f"book/{name}", book, pages)
        elif path.suffix in (".js", ".mjs"):
            for match in JS_REMOTE.finditer(read(path)):
                problem(f"book/{name}", f"script loads a remote file: {match[0]}")
        if path.suffix in TEXT_FILES:
            check_local_paths(path, f"book/{name}")
    return len(pages), links


def main():
    if len(sys.argv) != 2:
        print("usage: python3 -I tools/check.py <book-root>", file=sys.stderr)
        return 2
    root = Path(sys.argv[1]).resolve()
    src, book = root / "src", root / "book"
    if not (src / "SUMMARY.md").is_file():
        print(f"PROBLEM no src/SUMMARY.md in {root}")
        return 1
    listed = check_summary(src)
    for path in sorted(src.rglob("*")):
        where = f"src/{path.relative_to(src).as_posix()}"
        if path.is_file() and path.suffix == ".md":
            check_markdown(path, where)
            check_quizzes(path, where)
        if path.is_file() and path.suffix in TEXT_FILES:
            check_local_paths(path, where)
    pages = links = 0
    if (book / "index.html").is_file():
        pages, links = check_built(book, listed)
    else:
        problem("book/", "no built site; run mdbook build first")
    for line in problems:
        print("PROBLEM", line)
    print(f"{len(problems)} problems; {len(listed)} chapters, {pages} built pages, {links} links and assets checked")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
