// Puts a link to the same page in the other language into the menu bar.
(() => {
  const bar = document.querySelector(".right-buttons");
  if (!bar || typeof path_to_root === "undefined") return;
  const korean = document.documentElement.lang === "ko";
  const here = new URL(location.href), root = new URL(path_to_root || "./", here);
  if (!here.pathname.startsWith(root.pathname)) return;
  const link = document.createElement("a");
  const page = here.pathname.slice(root.pathname.length);
  const update = () => { link.href = new URL((korean ? "../" : "ko/") + page, root).href + location.hash; };
  link.className = "language-link";
  link.lang = link.hreflang = korean ? "en" : "ko";
  link.textContent = korean ? "English" : "한국어";
  update();
  addEventListener("hashchange", update);
  bar.prepend(link);
})();

// The search removes every letter that is not English from the words. Keep all letters instead,
// so that Korean words are found. The index is loaded later, at the first search.
if (document.documentElement.lang === "ko" && window.elasticlunr) {
  const trim = word => word.replace(/^[^\p{L}\p{N}_]+|[^\p{L}\p{N}_]+$/gu, "");
  elasticlunr.trimmer = trim;
  elasticlunr.Pipeline.registerFunction(trim, "trimmer");
}
