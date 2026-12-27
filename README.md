# Semiconductor Fundamentals for Silicon Validation Engineers

*From Transistors and Timing to Signal Integrity and Silicon Characterization*

[v0.2.2 · Changelog](changelog.md)

A book for people who test real chips, or work with those who do. It starts with a single logic gate and explains timing, transistors, process variation, analog basics, clocks, power, heat and fast signals. It ends in the laboratory, with one failing part and a written report.

It is written for technical readers who are new to silicon. They should know powers, logarithms and plots, bits and clocks, and have met voltage, current and resistance; no calculus or programming is needed. The book has 57 chapters with exercises and worked solutions, five interactive experiments, an exit check and a glossary.

Live: https://semiconductor-fundamentals.pages.dev

**Status:** written by AI models. Not yet reviewed by a human. The build, links, figures and the self-tests of all five experiments have been checked in a browser. The calculated numbers in all chapters were recalculated with scripts. AI reviewers compared about 100 important statements with public sources, and 46 findings were corrected (December 2026). Still open: a review by a human expert, and the JEDEC standards, which nobody could open. The first page of the book tells readers that no expert has reviewed it.

**All numbers are illustrative.** They are chosen for easy arithmetic and do not describe a real process, cell library or product. All validation cases are invented.

## Build

You need [mdBook](https://github.com/rust-lang/mdBook) 0.5.4 and [Node.js](https://nodejs.org/), which turns the formulas into MathML. Nothing is downloaded during the build.

```sh
node tools/build.mjs     # writes the English site to book/ and the Korean one to book/ko/
mdbook serve             # local preview, English only
MDBOOK_BOOK__LANGUAGE=ko mdbook serve    # local preview, Korean only
```

A preview overwrites `book/`. Run `node tools/build.mjs` again before the checks.

## Korean version

The English text in `src/` is the only source. `po/ko.po` holds the Korean text in the gettext format, one entry for each paragraph, chapter title and figure label. While the Korean book is built, `tools/i18n.mjs` swaps them. A paragraph that is new or was changed in English has no matching entry, so it appears in English until it is translated again. Formulas, links and drawings stay correct because nothing else is touched.

```sh
node tools/i18n.mjs status ko        # which texts have no translation
node tools/i18n.mjs export ko DIR    # writes the Korean chapters as Markdown to DIR (outside the project)
node tools/i18n.mjs merge ko DIR     # checks the edited chapters and writes po/ko.po
```

`merge` compares numbers, formulas, links, tags and table sizes with the English text. Style and fixed terms are in `po/GUIDE.md`. The interactive pages are translated as whole files in `po/experiment-ko/`; each names the English version it was made from, and an outdated one is replaced by the English page. The general tool `mdbook-i18n-helpers` is not used, because it rewrites the Markdown and damages the LaTeX formulas.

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

- Black and grey first. Colour is a rare exception: one highlight (`red`, for a problem) that the reader should see before anything else, or a figure that is hard to read without it. A label or the caption must say the same.
- Letters are 14 px (subscripts and small labels 12 px), lines 1.6 px, and axes, guides and dimension lines 1 px.
- One filled arrowhead. Names of blocks and states may be bold; nothing else is.
- Plots: axis lines at the left and bottom, ticks outside, a pale grid, and titles like "Clock frequency (GHz)". The first curve is solid, the second dashed, the third dotted.
- Waveforms: signal names at the left, time axis on top, sloped edges, an X where a value changes. Grey: may be changing. Dark grey: undecided. Dotted box: setup or hold time.
- Resistors are zigzags. Rectangles are blocks or physical parts, never resistors. A dot marks joined wires.

All figures are inline SVG and follow the light or dark theme (`theme/diagrams.css`).

## Formulas

Formulas are LaTeX: `$...$` in a sentence, and `$$...$$` in its own paragraph. `tools/math.mjs` turns them into MathML during the build, so readers need no script and no internet. It uses [Temml](https://temml.org/) 0.14.1 (MIT licence), stored in `tools/vendor/temml/`. A LaTeX mistake stops the build. Write `\$` for a dollar sign.

Use LaTeX for definitions, general formulas, fractions, roots, powers and subscripts, and for worked calculations. Put values that are only listed into a table. Keep reports, logs, program output, code and bit patterns as plain text. Under a root sign or in brackets, write `L / C` and not a tall fraction: some fonts cannot stretch the signs.

Worked calculations: a calculation ends with its number and unit; pass, fail, OK or "too late" goes into the sentence next to it. The final result is bold: `\res{+2\ \text{ps}}`. Choose the form by what the reader needs:

- **Labelled blocks** when the numbers need names: `\begin{blocks} ... \end{blocks}` inside `$$`, with `\term{25}{logic}` for a number and its name and `\key{5}{buffer}` for the one term that the text is about. Exactly one `&` in each line, at the equals sign. Long lines wrap by themselves.
- **A simple formula** (`aligned`, the last step and the result on one line) when the units already explain the numbers, for one or two steps, or for a real fraction. `\\[4pt]` before a new left side adds a little space.
- **A side-by-side table** for the same calculation in several cases, one row for each case. In a cell, `<br>` separates the calculation from its result. No ledger tables that add up line by line.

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
node tools/build.mjs && wrangler pages deploy --branch main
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
| `theme/language.css`, `theme/language.js` | The language link, and the search in Korean |
| `tools/` | The two check scripts, the formula converter, and the build and translation tools |
| `po/` | Korean translation and its guide |
| `.github/workflows/build.yml` | The build and checks on GitHub |
| `book.toml`, `wrangler.jsonc` | Settings for the build and for hosting |
| `CONTRIBUTING.md` | Rules for the text, and the shape of a chapter |
| `book/` | Build output, not in git |

**Chapter numbers:** the text says "chapter 17" in many places. New chapters should go to the end of the numbered list. If one is inserted in the middle, all later references must change.

## Licence

- **Text, figures and translations**, which is everything in `src/` and `po/` except the interactive pages: [Creative Commons Attribution 4.0](LICENSE-CC-BY-4.0). You may share and change them if you name the source.
- **Code**, which is `diagrams/`, `tools/`, `theme/`, the settings, and the interactive pages in `src/experiment/` and `po/experiment-ko/`: [MIT](LICENSE).
- Temml in `tools/vendor/temml/` has its own MIT licence.
