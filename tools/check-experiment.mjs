// Runs the inline script of the interactive page with a tiny stand-in for the
// browser, and compares its model with the hand-calculated cases in the page.
// Usage: node tools/check-experiment.mjs [path/to/timing.html]
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import vm from "node:vm";

const EXPECTED_CASES = 12;
const file = process.argv[2] ?? fileURLToPath(new URL("../src/experiment/timing.html", import.meta.url));

function fail(message) {
  console.error(`PROBLEM ${file}: ${message}`);
  process.exitCode = 1;
}

const scripts = [...readFileSync(file, "utf8").matchAll(/<script>([\s\S]*?)<\/script>/g)];
if (scripts.length !== 1) {
  fail(`expected 1 inline script, found ${scripts.length}`);
} else {
  const elements = new Map();
  const getElementById = id => {
    if (!elements.has(id)) {
      let value = "";
      elements.set(id, {
        get value() { return value; },
        set value(v) { value = String(v); }, // form fields always hold text
        textContent: "", innerHTML: "", className: "", addEventListener() {},
      });
    }
    return elements.get(id);
  };
  try {
    const page = vm.runInNewContext(
      `${scripts[0][1]}\n;({ BASE, CASES, setupSlack, holdSlack });`,
      { document: { getElementById } }, { filename: file, timeout: 10000 });

    const { BASE, CASES, setupSlack, holdSlack } = page;
    if (CASES.length !== EXPECTED_CASES) fail(`expected ${EXPECTED_CASES} cases, found ${CASES.length}`);
    let good = 0;
    for (const [change, setup, hold] of CASES) {
      const p = { ...BASE, ...change };
      const wrong = [["setup", setup, setupSlack(p)], ["hold", hold, holdSlack(p)]]
        .filter(([, want, got]) => want !== null && !(Math.abs(got - want) < 1e-6));
      if (setup === null && hold === null) fail(`case ${JSON.stringify(change)} has no expected value`);
      else if (wrong.length === 0) good++;
      for (const [name, want, got] of wrong) fail(`case ${JSON.stringify(change)}: ${name} slack is ${got}, expected ${want}`);
    }

    // Task 4 compares both buffer placements before and after changing corner.
    for (const [buf, k, setup, hold] of [
      ["short", 1.1, -42.5, 6], ["both", 1.1, -52.4, 6],
      ["short", 0.8, 100, -6], ["both", 0.8, 92.8, -6],
    ]) {
      const p = { ...BASE, skew: 10, buf, k };
      if (Math.abs(setupSlack(p) - setup) > 1e-6 || Math.abs(holdSlack(p) - hold) > 1e-6)
        fail(`Task 4, buffer ${buf}, factor ${k}: expected ${setup}/${hold} ps`);
    }

    // The page must also report success itself, and draw its start values.
    const report = getElementById("selftest").textContent;
    if (!report.includes(`${EXPECTED_CASES} of ${EXPECTED_CASES} `) && !report.includes(`${EXPECTED_CASES}개 중 ${EXPECTED_CASES}개`)) fail(`the page reports: "${report}"`);
    if (getElementById("error").textContent) fail(`error at the start values: ${getElementById("error").textContent}`);
    for (const id of ["wave", "plot"]) {
      const svg = getElementById(id).innerHTML;
      if (!svg || /NaN|undefined|Infinity/.test(svg)) fail(`drawing "${id}" is empty or contains a bad number`);
    }
    console.log(`${good} of ${CASES.length} cases match`);
  } catch (error) {
    fail(`the script does not run: ${error?.stack ?? error}`);
  }
}
