# Contributing

Corrections are welcome, above all from people who design or test chips. Name the chapter, say what is wrong, and add a public source if you have one. The statements that need checking most are listed in `src/references.md`.

## Rules for the text

- **Reader:** a technical person who is new to silicon, such as a firmware engineer, a new validation engineer or an engineering student. Assume powers, roots, logarithms, plots, unit prefixes, bits, clocks, registers, and having met voltage, current and resistance. No calculus and no programming. Teach transistors, setup and hold, variation, sigma and confidence, noise, signal integrity, laboratory work and diagnosis from the beginning. Explain every term of these subjects at its first use.
- **Do not explain school maths or common sense:** no "$C V^2$ means $C \times V \times V$", no powers of ten in words, no calculator keys, and no sentence that only repeats the calculation or table above it. The reader is an adult who chose a technical book.
- **Independent:** no company, product, real foundry process or local path. The reader needs no other book.
- **Language:** simple, clear English in short sentences, without idioms.
- **Numbers:** invented, chosen for easy arithmetic, and labelled "illustrative". Never use real confidential data.
- **Sources:** never invent a citation, a page number or a link. If a source was not opened, say so. Sources belong in `src/references.md`, not in a chapter.
- **"Requirement" and "slack"** are different things, and so are *variation* (what silicon does) and *corner* (a point in a model). A part is not "an SS part"; it behaves near the SS model in some measurement.

## Shape of a chapter

1. The title, then `**Question:** ...`
2. The problem first, then the explanation, built from what the reader knows.
3. A worked example with every step.
4. `## Official term or teaching label?` where names matter: which are common, which vary between companies, which are used only here.
5. `## Silicon validation case`: symptom, evidence, competing explanations, next measurement, and what would change your mind. Say that it is invented.
6. `## What software sees`
7. `## Check yourself`: three questions.
8. `## Exercises`: three, each with a solution.

Answers go into `<details><summary>Solution</summary>`, with an empty line after `</summary>` and before `</details>`.

Chapters 1 to 9 have no validation case. The chapters on diagnosis, the capstone and the experiments have their own shape.

## Examples that several chapters share

- **The timing path of chapter 5:** period 500, clock-to-Q 25 to 50, logic 10 to 425, setup 30, hold 28 ps. Skew is the arrival of the capture clock minus the arrival of the launch clock.
- **The example chip of chapters 46 to 57:** 0.80 V, 2.0 GHz, 16 W dynamic power, and 4 W leakage at 75 °C that doubles every 25 °C. From junction to air 2.5 K/W, so 75 °C in air of 25 °C.

If you change one of these numbers, change it in every chapter that uses it.

## Before a pull request

Build the book and run the checks in `README.md`. The same file explains figures, formulas and the Korean version.
