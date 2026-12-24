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

## Check

Run these after a build. They need Python 3 and Node, and no extra packages.

```sh
python3 -I tools/check.py .
node tools/check-experiment.mjs
```

`check.py` looks at the chapter list, links, page fragments, `<details>` tags, code fences, local paths and remote files. `check-experiment.mjs` compares the model in the interactive page with its 12 hand-calculated cases. GitHub Actions builds the book and runs both checks on every push. It does not deploy.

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
| `tools/` | The two check scripts |
| `.github/workflows/build.yml` | The build and checks on GitHub |
| `book.toml`, `wrangler.jsonc` | Settings for the build and for hosting |
| `book/` | Build output, not in git |

## Licence

- **Text**, which is everything in `src/` except the interactive pages: [Creative Commons Attribution 4.0](LICENSE-CC-BY-4.0). You may share and change them if you name the source.
- **Code**, which is `tools/`, the settings, and the interactive pages in `src/experiment/`: [MIT](LICENSE).
