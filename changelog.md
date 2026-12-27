# Changelog

This book has its own version number. The English and Korean editions share it.

For each reader-facing release, add a dated entry here, newest first. Summarize what changed and why. Update the version in the README and tag the same commit with the matching `vX.Y.Z` in Git.

| Change | Version increment |
|---|---|
| Fixes and clarifications | Patch |
| New lessons or labs | Minor |
| New edition or substantial restructuring | Major |

## v0.2.2 — 2026-12-27

Both the English and Korean editions.

- **Quizzes with the keyboard:** in a question with one right answer, pressing the space key again now takes the choice back, as a second click already did.

## v0.2.1 — 2026-12-27

Both the English and Korean editions.

- **Zero failures:** the chapters on diagnosis and on how much testing is enough now state the assumption behind their numbers: independent failures at a constant rate. No errors in five hours shows that the rate has very probably changed, not that the new setting changed it. The A-B-A test is needed for that.
- **Run time after a repair:** the exercise in chapter 43 names its own failure rate, separate from the one in Case 3, and says to round up: 18.44 becomes 18.5 hours, because 18.4 hours still leaves slightly more than 1 %.
- **Correction:** in the intersymbol interference example, a link that is one third faster covers 49.7 % of the distance in each bit. A lonely 1 can then be misread, but other patterns still work. The book said that the link fails completely.
- **Correction:** the reason for dividing by (number - 1) in the standard deviation is that the mean comes from the same samples.
- **Current, power and energy:** current is defined as charge per unit of time, and the chapter on leakage and switching power gives P = V × I and E = P × t before it uses them.

## v0.2.0 — 2026-12-27

Both the English and Korean editions.

- **Questions you can click:** the questions in all chapters, the experiment and the exit check now offer answers to choose from: 330 questions in each edition, 45 of them "select all that are true". Each choice says at once whether it is right and why. The right answer opens the explanations of all choices, and a second click takes a choice back. Three questions are answered inside a figure.
- **Still written:** exercises where a list of choices would give the idea away, mostly diagnoses, ask for your own answer as before. Without JavaScript, and in print, every question shows its choices and a solution to open.
- **Correction:** in chapter 43, a repaired system must run 18.5 hours, not 18.4, before chance falls below 1 %.

## v0.1.2 — 2026-12-27

Both the English and Korean editions.

- **Reader level:** the book now says that it is for technical readers who are new to silicon. It expects powers, logarithms, plots, bits, clocks, and having met voltage, current and resistance. It still needs no calculus or programming.
- **Shorter basics:** 34 edits set this level and shorten explanations of units, series and parallel, power, registers and interrupts. Transistors, timing, variation, noise, fast signals, statistics and laboratory work are still explained from the beginning.

## v0.1.1 — 2026-12-26

Both the English and Korean editions.

- **Less explaining of the obvious:** removed or shortened 27 passages that explained school maths, such as what CV² or 10⁹ means, or that only repeated the calculation above them. Nothing about chips, circuits or measurements was removed.

## v0.1.0 — 2026-12-26

Technical review, revision [`5e5604d`](https://github.com/shpark/semiconductor-fundamentals-mdbook/commit/5e5604da541ad3a297cb0c183858de31b7e9f5dd). All changes below are in both the English and Korean editions.

- **Navigation:** from step 7 of the first milestone, a link at the bottom of each chapter leads to the next step, and the last one leads to the Board 7 case. Readers no longer have to return to the introduction each time.
- **Capstone:** the case now gives the measured regulator output and says how the parts were chosen. The retest at the original chip voltage stays an open question, because the first version claimed more than its tests showed.
- **Timing and circuits:** added half-cycle paths, which the capstone needs, and the conditions for Gray code, false paths and multicycle paths. Corrected the PN junction balance, the equalizer's decision level and the sensor temperature example.
- **Measurement:** uncertainty terms are now clearly one sigma each, the bit error rate between measured points is marked as an inference, and the Vmin search counts its steps correctly.
- **Experiment tasks:** the timing task shows the results for both buffer positions, and the thermal task asks for more than one physical explanation of the same curve.
