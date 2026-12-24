# Semiconductor Fundamentals for Silicon Validation Engineers

*From Transistors and Timing to Signal Integrity and Silicon Characterization*

A book for people who test real chips, or work with those who do. It starts with a single logic gate and explains timing, transistors, process variation, analog basics, clocks, power, heat and fast signals. It ends in the laboratory, with one failing part and a written report.

You need basic arithmetic, but no programming or electronics experience. The book has 57 chapters with exercises and worked solutions, five interactive experiments, an exit check and a glossary.

Live: https://semiconductor-fundamentals.pages.dev (the old address, https://digital-logic-and-timing.pages.dev, redirects there)

**Status:** written by AI models. Not yet reviewed by a human. The build, links, figures and the self-tests of all five experiments have been checked in a browser. The calculated numbers in all chapters were recalculated with scripts. AI reviewers compared about 100 important statements with public sources, and 46 findings were corrected (December 2026). Still open: a review by a human expert, and the JEDEC standards, which nobody could open. The first page of the book tells readers that no expert has reviewed it.

**All numbers are illustrative.** They are chosen for easy arithmetic and do not describe a real process, cell library or product. All validation cases are invented.

## Build

You need [mdBook](https://github.com/rust-lang/mdBook) 0.5.4 and [Node.js](https://nodejs.org/), which turns the formulas into MathML. Nothing is downloaded during the build.

```sh
mdbook build     # writes the site to book/
mdbook serve     # local preview
```

## Diagrams

All figures are generated. Do not edit the drawings by hand. Change the scripts in `diagrams/`, then run:

```sh
pip install -r diagrams/requirements.txt   # only needed for the circuits
python3 diagrams/build.py
```

- **Waveforms** (`waves_a.py`, `waves_b.py`, `waves_c.py`) are drawn from real edge times by `svgkit.py`, with the Python standard library only.
- **Circuits** (`circuits.py`) use [Schemdraw](https://schemdraw.readthedocs.io/). Without it, `build.py` skips them and keeps the existing files.
- **Plots, block diagrams and sketches** (`figures.py`, with the shared parts in `plain.py`) are drawn into `src/figures/` and into the chapters in `src/power-thermal/`. Only the drawing is replaced: edit titles, descriptions and captions in those files. They must not contain blank lines, because Markdown would end the HTML block there.

All figures share one plain style, like a datasheet. Keep to it:

- Black and grey only. Letters are 14 px, lines 1.6 px, and axes, guides and dimension lines 1 px.
- One filled arrowhead. Names of blocks and states may be bold; nothing else is.
- Plots: axis lines at the left and bottom, ticks outside, a pale grid, and titles like "Clock frequency (GHz)". The first curve is solid, the second dashed, the third dotted.
- Waveforms: signal names at the left, time axis on top, sloped edges. Grey: may be changing. Dark grey: undecided. Dotted box: setup or hold time.
- Resistors are zigzags. Rectangles are blocks or physical parts, never resistors. A dot marks joined wires.

All figures are inline SVG and follow the light or dark theme (`theme/diagrams.css`).

## Formulas

Formulas are LaTeX: `$...$` in a sentence, and `$$...$$` in its own paragraph. `tools/math.mjs` turns them into MathML during the build, so readers need no script and no internet. It uses [Temml](https://temml.org/) 0.14.1 (MIT licence), stored in `tools/vendor/temml/`. A LaTeX mistake stops the build. Write `\$` for a dollar sign.

Use LaTeX for definitions, general formulas, fractions, roots, powers and subscripts, and for worked calculations. Write several steps with `aligned`, lined up at the equals sign, one step per line. Put values that are only listed into a table. Keep reports, logs, program output, code and bit patterns as plain text. Under a root sign or in brackets, write `L / C` and not a tall fraction: some fonts cannot stretch the signs.

## Check

Run these after a build. They need Python 3 and Node, and no extra packages.

```sh
python3 -I tools/check.py .
node tools/check-experiment.mjs
```

`check.py` looks at the chapter list, links, page fragments, `<details>` tags, code fences, local paths and remote files. `check-experiment.mjs` compares the model in `timing.html` with its 12 hand-calculated cases. The other four experiments show their own self-test at the bottom of the page; they are not yet part of the script. GitHub Actions builds the book, runs both checks, and confirms that the figures match their scripts on every push. It does not deploy.

## Deploy

The site is the Cloudflare Pages project `semiconductor-fundamentals`. Run the checks first, then:

```sh
mdbook build && wrangler pages deploy --branch main
```

## Layout

| Path | Content |
|---|---|
| `src/SUMMARY.md` | Chapter list. It decides the chapter numbers |
| `src/README.md` | Introduction: the first page of the book |
| `src/ch01-gates.md` to `src/ch09-sta-pvt.md` | Chapters 1 to 9, on logic and timing |
| Other `src/*.md` files with topic names | Chapters 10 to 45 |
| `src/power-thermal/` | Chapters 46 to 57, on power and heat |
| `src/experiment.md` | Tasks for the timing experiment |
| `src/experiment/` | The interactive pages: one HTML file each, also working offline |
| `src/exit-check.md`, `src/glossary.md`, `src/references.md` | Final questions, terms and sources |
| `src/diagrams/`, `src/figures/` | Generated figures |
| `diagrams/`, `theme/diagrams.css` | Scripts and styles for the figures |
| `theme/math.css` | Style for the formulas |
| `tools/` | The two check scripts, and the formula converter |
| `.github/workflows/build.yml` | The build and checks on GitHub |
| `book.toml`, `wrangler.jsonc` | Settings for the build and for hosting |
| `CONTRIBUTING.md` | Rules for the text, and the shape of a chapter |
| `book/` | Build output, not in git |

**Chapter numbers:** the text says "chapter 17" in many places. New chapters should go to the end of the numbered list. If one is inserted in the middle, all later references must change.

## Licence

- **Text and figures**, which is everything in `src/` except the interactive pages: [Creative Commons Attribution 4.0](LICENSE-CC-BY-4.0). You may share and change them if you name the source.
- **Code**, which is `diagrams/`, `tools/`, `theme/`, the settings, and the interactive pages in `src/experiment/`: [MIT](LICENSE).
- Temml in `tools/vendor/temml/` has its own MIT licence.
