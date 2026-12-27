# Vmin and Fmax

**Question:** how low can the voltage go, and how high the clock, before the first error?

## Two views of one boundary

- **Fmax:** the highest frequency at which a part passes a test, at a fixed voltage and temperature.
- **Vmin:** the lowest voltage at which it passes, at a fixed frequency and temperature.

Both describe the same boundary, from two directions.

{{#include figures/vmin-curve.html}}

The curve has two parts:

- **The slope on the right.** The logic is too slow for the clock. A slower clock allows a lower voltage. This is setup.
- **The floor on the left.** A slower clock does not help any more. Something fails that does not depend on the clock period: a memory cell cannot hold or be written, a latch loses its value, a level converter stops working, or, less often, a hold violation exists. (Hold is usually worse at high voltage, see chapter 38. At low voltage it can appear when the capture clock path slows down more than the short data path.)

Finding the floor early is valuable. In the figure, at 1.0 GHz the logic alone could work much lower, but the floor decides.

## Vmin is not a property of the chip alone

It belongs to a *measurement*:

- **Test content.** Another program uses other paths. A small program may pass at 0.62 V and a heavy one fail at 0.66 V.
- **Temperature.** See chapter 36.
- **Duration.** A test of 1 ms finds only errors that happen often. A test of 1 hour also finds rare ones. Longer tests usually give a higher Vmin.
- **Where voltage is measured.** At the regulator or at the die.
- **What counts as failure.** A wrong result, a corrected memory error, a hang?
- **Search direction.** See below.

Write all six beside the number.

## How to search

**Linear search:** start high, go down in small steps, stop at the first failure. Simple and slow.

**Binary search:** first test both ends. The top must pass and the bottom must fail. Then test the middle, then the middle of the remaining half. A range of 160 mV with steps of 5 mV has 32 intervals. After the two ends, only 5 more tests are needed. But this assumes *one* boundary: everything above passes and everything below fails. With a hole in the pass region, it can give a wrong answer without any warning.

A good practice: binary search to come near, then a linear check over several steps on both sides.

**After a failure,** the chip may be in a bad state: wrong register values, damaged memory contents. Reset and load everything again before the next step. Otherwise the first failure makes all following steps fail, and Vmin looks too high.

**Repeat.** Near the boundary, noise decides. The same step may pass in 7 of 10 runs. Define the rule, for example "Vmin is the lowest step at which 20 of 20 runs pass, and all higher steps also pass".

## Guardband

A product may not run exactly at its measured Vmin. We add a **guardband** for everything that the measurement did not include:

| Reason | Example |
|---|---|
| Regulator tolerance and droop beyond the test | 20 mV |
| Test uncertainty and repeatability | 5 mV |
| Temperature not tested | 10 mV |
| Aging over the lifetime | 15 mV |

Adding all of them directly gives 50 mV. This is safe if all can be bad together. Independent *random* parts may be added by squares (chapter 16), but a systematic part, such as aging, must be added directly.

Too little guardband: failures in the field. Too much: every chip wastes power for its whole life. For a supply of 750 mV, 50 mV more cost $(750 / 700)^2 = 1.148$, about 15 % more dynamic power.

## Worked example: set a voltage

*Illustrative numbers.* 100 parts are measured at 1.6 GHz with the heaviest test, at the worst temperature. The mean of Vmin is 682 mV, sigma is 8 mV, and the highest value is 701 mV. Guardband as above: 50 mV.

| Start from | Vmin | With guardband |
|---|---|---|
| Highest measured part | 701 mV | 701 + 50<br>= **751 mV** |
| Mean + 3 sigma | 682 + 24<br>= 706 mV | 706 + 50<br>= **756 mV** |
| Mean + 4 sigma | 682 + 32<br>= 714 mV | 714 + 50<br>= **764 mV** |

Which is right? The highest of 100 parts is not the highest of a million. If we sell a million parts and accept that a few dozen may be above the limit, 4 sigma is a reasonable start: about 32 of a million (one side) for a bell curve. But the bell must be checked, and 100 parts cannot show the far tail. A production test that rejects parts above 714 mV closes this gap. Then the guardband protects the shipped parts.

## Official term or teaching label?

- **Common:** Vmin, Fmax, guardband, search, floor (informal).
- **Vmin has several uses:** logic Vmin, memory Vmin, retention Vmin (only holding data), and "minimum supply in the data sheet". The last one is a promise, not a measurement.
- **Illustrative:** all values and the guardband list.

## Silicon validation case

*This case is invented.*

**Symptom.** After a new version of the test program, the mean Vmin of the same 50 parts rises from 640 to 668 mV. "The parts have aged."

**Think.** 28 mV in two weeks on a shelf? Aging needs voltage and heat. The test program changed at the same time. Two changes, one result.

**Test 1.** Run the *old* program on the same parts today: 641 mV. The parts did not change.

**Test 2.** What is different in the new program? It has a new pattern for a memory, and it runs three times longer.

**Test 3.** New program without the memory pattern: 642 mV. With the pattern alone: 668 mV. At half the frequency: still 667 mV.

**Statement.** "The new memory pattern finds a limit at 668 mV that does not depend on frequency. It existed before, but no test looked at it." This is good news for quality, and bad news for the voltage plan. The right question now is not "how do we get the old number back?", but "does a customer's program do what this pattern does?"

## What software sees

- Voltage tables are guardbanded for the *worst accepted* part. A single good part can go lower, but nobody has promised it for the next part.
- "Undervolting" removes the guardband. A test of ten minutes does not replace it.
- Counters of corrected memory errors rise before real failures. Log them during a Vmin search.

## Check yourself

<div class="quiz">

**1.** The clock is slowed from 1.2 to 0.8 GHz, and Vmin does not change. What does this say?

- [ ] The setup limit is reached
- [ ] The limit is a floor
- [ ] The measurement is wrong

<details><summary>Answer</summary>

- [ ] A setup limit would move down with a slower clock.
- [x] Look at memories, latches and hold.
- [ ] A constant limit is a normal result at low frequency.

</details>

</div>

<div class="quiz">

**2.** Why is a reset needed between search steps?

- [ ] To cool the chip
- [ ] To load the next voltage
- [ ] An earlier failure can leave a bad state

<details><summary>Answer</summary>

- [ ] A reset is much too short for this.
- [ ] The voltage comes from the regulator.
- [x] Later steps would then fail too.

</details>

</div>

<div class="quiz all">

**3.** Which facts belong beside a Vmin number? Select all that are true.

- [ ] The frequency
- [ ] The place of the voltage measurement
- [ ] The temperature
- [ ] The highest voltage that passed

<details><summary>Answer</summary>

- [x] Vmin usually rises with it.
- [x] The regulator and the chip see different voltages.
- [x] It moves the limit, in either direction.
- [ ] This is Vmax. It says nothing about the lower limit.

</details>

</div>

## Exercises

<div class="quiz all">

**1. Read the figure.** What is Vmin at 1.6 GHz? What is Fmax at 0.76 V? A colleague wants to run at 1.0 GHz with 0.60 V. What do you say? Select all that are true.

- [ ] Vmin at 1.6 GHz is 0.70 V
- [ ] Fmax at 0.76 V is 1.6 GHz
- [ ] 0.60 V is enough at 1.0 GHz

<details><summary>Solution</summary>

- [x] The lowest passing voltage at this frequency.
- [ ] It still passes at 1.8 GHz.
- [ ] This is below the floor of 0.62 V. The part fails at every measured frequency.

Vmin at 1.6 GHz is **0.70 V**. Fmax at 0.76 V is **1.8 GHz**. At 0.60 V the part is below the floor of 0.62 V. It fails at every frequency that was measured.

</details>

</div>

<div class="quiz">

**2. Calculate.** A search range goes from 600 to 920 mV in steps of 5 mV. Both ends are already tested: 920 mV passes and 600 mV fails. One test takes 40 s, including a restart. How long are the longest linear search and a binary search?

- [ ] 43 and 21 minutes
- [ ] 42 and 4 minutes
- [ ] 42 minutes and 40 seconds

<details><summary>Solution</summary>

- [ ] A binary search halves the range in *each* step, not once.
- [x] 63 tests against 6, because 64 = $2^6$.
- [ ] One test is not enough to choose among 64 intervals.

$$
\begin{aligned}
\text{intervals} &= \frac{320}{5} = \res{64} \\[4pt]
\text{settings between the ends} &= 64 - 1 = 63 \\[4pt]
\text{linear} &= 63 \times 40\ \text{s} = 2{,}520\ \text{s} \\
&= \res{42\ \text{minutes}} \\[4pt]
\text{binary} &= 6 \times 40\ \text{s} = 240\ \text{s} \\
&= \res{4\ \text{minutes}}
\end{aligned}
$$

The binary search needs only 6 tests, because each test halves the number of intervals and 64 = $2^6$. Both searches start with the same knowledge: the two ends.

Add, for example, 6 linear tests near the result: 8 minutes together. This is still about five times faster, and it finds small holes near the boundary.

</details>

</div>

**3. Diagnose.** Searching downwards gives Vmin = 700 mV. Searching upwards from 600 mV, the first pass is at 715 mV. The step is 5 mV. Give two explanations and a test for each.

<details><summary>Solution</summary>

**1. A state is left over.** Upwards, the chip fails first and is not completely reset, so it needs more voltage to recover. Test: full power cycle before every step.

**2. Temperature.** The search directions have a different history. A chip that hangs uses less power and is colder, or the first steps run before the chip is warm. Test: log the junction temperature at every step, and wait for a fixed value.

Also possible: starting needs a higher voltage than running. Test: start at a high voltage, then lower to the test voltage. For a product that starts at this voltage, the *starting* limit is the real one.

</details>

[First milestone · step 13 of 14](shmoo.md)
