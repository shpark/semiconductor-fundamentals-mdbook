// Selection quizzes. Markdown (see CONTRIBUTING.md): <div class="quiz"> with a question, a list of choices "- [ ]",
// and <details> whose first list explains every choice in the same order; "- [x]" there marks what is true.
// class="quiz all": several choices may be true. data-at="x x x" or "x,y,width,height ...": the choices are also places in the figure.
(() => {
  const T = document.documentElement.lang === "ko"
    ? { yes: "✓ 맞음", no: "✕ 아님", more: "여기까지 맞습니다. 더 있습니다.", undo: "✕ 표시가 있는 선택을 취소하세요.", done: "모두 찾았습니다." }
    : { yes: "✓ Right", no: "✕ Not this", more: "Right so far. There is more to find.", undo: "Unselect the choice marked ✕.", done: "That is all of them." };
  const make = (tag, cls, text = "") => Object.assign(document.createElement(tag), { className: cls, textContent: text });
  const svg = (tag, attrs) => { const e = document.createElementNS("http://www.w3.org/2000/svg", tag); for (const k in attrs) e.setAttribute(k, attrs[k]); return e; };

  document.querySelectorAll(".quiz").forEach((quiz, id) => {
    const list = quiz.querySelector(":scope > ul"), details = quiz.querySelector(":scope > details"), answers = details?.querySelector(":scope > ul");
    if (!list || !answers || list.children.length !== answers.children.length) return;
    const many = quiz.classList.contains("all"), at = quiz.dataset.at?.split(" ").map(place => place.split(",").map(Number)), figure = quiz.querySelector(".diagram svg");
    const box = make("div", "quiz-choices"), status = make("p", "quiz-status");
    box.setAttribute("role", "group");
    status.setAttribute("role", "status");
    const content = li => [...li.cloneNode(true).childNodes].filter(n => n.nodeName !== "INPUT");
    const choices = [...list.children].map((li, i) => {
      const row = make("div", "quiz-choice"), label = make("label", ""), input = make("input", ""), text = make("span", ""), mark = make("span", "quiz-mark"), why = make("div", "quiz-why");
      input.type = many ? "checkbox" : "radio";
      input.name = "quiz-" + id;
      why.setAttribute("aria-live", "polite");
      text.append(...content(li));
      label.append(input, text, mark);
      row.append(label, why);
      box.append(row);
      const c = { row, input, mark, why, on: false, right: answers.children[i].querySelector("input").checked, reason: () => content(answers.children[i]) };
      input.addEventListener("click", () => toggle(c)); // a second click on the same choice takes it back
      if (!many) { // browsers ignore the space key on a radio button that is already chosen
        let taken = false;
        input.addEventListener("keydown", e => { if (e.key === " " && c.on && !e.repeat) { e.preventDefault(); taken = true; toggle(c); } });
        input.addEventListener("keyup", e => { if (e.key === " " && taken) { e.preventDefault(); taken = false; } });
      }
      return c;
    });
    if (at && figure) {
      const [, , , height] = figure.getAttribute("viewBox").split(" ").map(Number);
      const width = Math.min(116, ...at.slice(1).map(([x], i) => (x - at[i][0]) * .9));
      choices.forEach((c, i) => {
        const [x, y, w, h] = at[i].length === 4 ? at[i] : [at[i][0] - width / 2, 3, width, height - 6];
        c.hit = svg("g", { class: "quiz-hit" }); // for the pointer; the list below serves the keyboard and screen readers
        c.hit.append(svg("rect", { x, y, width: w, height: h, rx: 4 }));
        c.hit.addEventListener("click", () => toggle(c));
        figure.append(c.hit);
      });
    }
    function toggle(choice) {
      const on = !choice.on;
      if (!many) choices.forEach(c => { c.on = false; });
      choice.on = on;
      show();
    }
    function show() {
      const solved = choices.every(c => c.on === c.right), any = choices.some(c => c.on), wrong = choices.some(c => c.on && !c.right);
      for (const c of choices) {
        c.input.checked = c.on;
        for (const e of [c.row, c.hit]) { e?.classList.toggle("is-true", c.on && c.right); e?.classList.toggle("is-false", c.on && !c.right); }
        c.mark.textContent = c.on ? (c.right ? T.yes : T.no) : "";
        const open = c.on || solved; // the right answer opens every explanation
        if (open !== c.why.hasChildNodes()) c.why.replaceChildren(...(open ? c.reason() : []));
      }
      status.textContent = !many || !any ? "" : solved ? T.done : wrong ? T.undo : T.more;
    }
    list.replaceWith(box);
    if (many) box.after(status);
    // A longer solution after the explanations stays available; otherwise the choices already say everything.
    (answers.nextElementSibling ? answers : details).classList.add("quiz-hidden");
  });
})();
