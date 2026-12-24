# References

## Further reading

- [Computation Structures, Sequential Logic](https://computationstructures.org/notes/sequential_logic/notes.html) explains latches and registers, then derives the timing constraints on a register-to-register path. Compare its common-clock case with Chapter 5 before introducing skew in Chapter 6.
- Ran Ginosar, [Metastability and Synchronizers: A Tutorial](https://cris.technion.ac.il/en/publications/metastability-and-synchronizers-a-tutorial-2/), *IEEE Design & Test of Computers*, 28(5), 2011. Use this alongside Chapter 8 for background on sampling asynchronous inputs.

## What is invented

- Every delay, setup time, hold time, frequency and voltage step in the examples and exercises.
- Both timing reports in chapter 9, and the register names in them.
- The three boards in chapter 7.

## What is simplified

- One set of minimum and maximum delays, except where chapter 9 says otherwise.
- Setup and hold time as two fixed numbers. In real cells they depend on each other and on the shape of the edges.
- The RC delay formula, with one resistance and one capacitance.
- The MTBF formula, with constant values for tau and Tw.
