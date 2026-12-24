# References

## Further reading

- [Computation Structures, Sequential Logic](https://computationstructures.org/notes/sequential_logic/notes.html) explains latches and registers, then derives the timing constraints on a register-to-register path. Compare its common-clock case with Chapter 5 before introducing skew in Chapter 6.
- Ran Ginosar, [Metastability and Synchronizers: A Tutorial](https://cris.technion.ac.il/en/publications/metastability-and-synchronizers-a-tutorial-2/), *IEEE Design & Test of Computers*, 28(5), 2011. Use this alongside Chapter 8 for background on sampling asynchronous inputs.

These two sources cover the main ideas of chapters 3 to 5 and 8. For the other parts of chapters 1 to 9 (for example the RC delay, skew, static timing analysis and PVT) no source is given. Treat them like chapters 10 to 57.

## State of the sources for chapters 10 to 57

**No outside source was opened while these chapters were written.** They contain general engineering knowledge, written by an AI model. In December 2026, other AI models compared about 100 important statements of the whole book with public sources, such as application notes, lecture notes and papers. Most agreed, and the problems they found were corrected. They could not open the JEDEC standards. All other statements are still unchecked, and no human expert took part. Therefore, no chapter cites a source for a fact. Before you use a statement for a real decision, check it in a textbook, in a standard, or in the documents of your process or product.

These statements vary most between processes, or are rules of thumb. Check them first:

| Statement | Chapter |
|---|---|
| Order of the letters in corner names, and the meaning of NN, SN, NS, SSG and FFG | 17 |
| Distance of a corner from the centre, and what is inside a "global" corner | 17, 20 |
| Meaning of OCV, AOCV and POCV | 20 |
| Temperature coefficients of diode voltage, leakage and threshold | 11, 13 |
| Voltage at which temperature inversion begins | 36 |
| Delay of a board trace per millimetre, and rules for a "long" line | 32 |
| Activation energy and other constants for aging | 40 |
| Factor between bandwidth and rise time | 42 |

## What is invented

- Every delay, setup time, hold time, frequency, voltage step, current, temperature and yield in the examples and exercises.
- All reports, monitors, register names, boards, parts, laboratories and validation cases.
- The delay model in the corner and shmoo experiments. Its form is common in teaching, and its constants are chosen for easy numbers.

## What is simplified

- One set of minimum and maximum delays, except where a chapter says otherwise.
- Setup and hold time as two fixed numbers. In real cells they depend on each other and on the shape of the edges.
- The RC delay formula, with one resistance and one capacitance.
- The MTBF formula, with constant values for $\tau$ and $T_{\text{w}}$.
- One speed factor for NMOS and one for PMOS, equal for all gates.
- The square law of the transistor, and one threshold for each transistor.
- Bell curves and independence in all statistics.
- Transmission lines without loss, and channels with one time constant.
