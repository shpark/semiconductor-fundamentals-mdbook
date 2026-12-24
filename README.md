# Digital Logic and Timing Fundamentals

A short book about why digital circuits need time, and what happens when they do not get enough of it. It starts with a single logic gate. It ends with setup and hold slack, clock skew, metastability and a small timing report.

It is for general readers. You need basic arithmetic, but no programming or electronics experience. The book has nine chapters with exercises and worked solutions, an interactive experiment, an exit check and a glossary. Allow about 5 hours.

Live: https://digital-logic-and-timing.pages.dev

**Status:** written and checked by AI models. Not yet reviewed by a human.

**All numbers are illustrative.** They are chosen for easy arithmetic and do not describe a real process, cell library or product.

## Build

You need [mdBook](https://github.com/rust-lang/mdBook) 0.5.4. There are no preprocessors or plugins.

```sh
mdbook build     # writes the site to book/
mdbook serve     # local preview
```

## Diagrams

The figures in `src/diagrams/` are generated. Do not edit them by hand. Change the scripts in `diagrams/`, then run:

```sh
pip install -r diagrams/requirements.txt   # only needed for the circuits
python3 diagrams/build.py
```

- **Waveforms** (`waves_a.py`, `waves_b.py`) are drawn from real edge times by `svgkit.py`, with the Python standard library only.
- **Circuits** (`circuits.py`) use [Schemdraw](https://schemdraw.readthedocs.io/). Without it, `build.py` skips them and keeps the existing files.

The figures are inline SVG and follow the light or dark theme (`theme/diagrams.css`).

## Check

Run these after a build. They need Python 3 and Node, and no extra packages.

```sh
python3 -I tools/check.py .
node tools/check-experiment.mjs
```

`check.py` looks at the chapter list, links, page fragments, `<details>` tags, code fences, local paths and remote files. `check-experiment.mjs` compares the model in the interactive page with its 12 hand-calculated cases. GitHub Actions builds the book, runs both checks, and confirms that the figures match their scripts on every push. It does not deploy.

## Deploy

The site is the Cloudflare Pages project `digital-logic-and-timing`. Run the checks first, then:

```sh
mdbook build && wrangler pages deploy --branch main
```

## Layout

| Path | Content |
|---|---|
| `src/SUMMARY.md` | Chapter list |
| `src/README.md` | Introduction: the first page of the book |
| `src/ch01-gates.md` to `src/ch09-sta-pvt.md` | The nine chapters |
| `src/experiment.md` | Tasks for the experiment |
| `src/experiment/timing.html` | The interactive page: one HTML file that also works offline |
| `src/exit-check.md`, `src/glossary.md`, `src/references.md` | Final questions, terms and sources |
| `src/diagrams/` | Generated figures |
| `diagrams/`, `theme/diagrams.css` | Scripts and styles for the figures |
| `tools/` | The two check scripts |
| `.github/workflows/build.yml` | The build and checks on GitHub |
| `book.toml`, `wrangler.jsonc` | Settings for the build and for hosting |
| `book/` | Build output, not in git |

## Licence

- **Text and figures**, which is everything in `src/` except the interactive pages: [Creative Commons Attribution 4.0](LICENSE-CC-BY-4.0). You may share and change them if you name the source.
- **Code**, which is `diagrams/`, `tools/`, `theme/`, the settings, and the interactive pages in `src/experiment/`: [MIT](LICENSE).
