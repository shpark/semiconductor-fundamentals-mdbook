# Shmoo plots

**Question:** one failing test tells you *that* something is wrong. Which picture tells you *what kind* of thing?

## A map made of tests

Choose two settings, for example voltage and frequency. Run the same test at every combination. Mark each point as pass or fail. The result is a **shmoo plot**.

The two axes can be anything that you can set: voltage and frequency, voltage and temperature, Vref and sampling time (this is the eye scan of chapter 35).

One point is a single fact. The *shape* of the whole boundary shows the mechanism.

{{#include figures/shmoo-types.html}}

## Reading shapes

**1. Slope.** Higher voltage allows a higher frequency. This is what a healthy, setup-limited part looks like.

**2. The top row fails.** At high voltage, everything fails, at *any* frequency. More voltage makes it worse. So it is not setup. A typical candidate is a **hold** violation: the gates have become so fast that the short path is too short. Others: a protection circuit that reacts to high voltage, or noise from stronger edges.

**3. A wall.** Below a certain voltage, everything fails at any frequency. This is the floor of chapter 37: a memory cell, a latch, an analog block or a reset circuit.

**4. A hole.** An area inside the pass region fails, and both faster and slower points pass. Something depends on a *particular* frequency: a resonance of the supply, interference, or a clock ratio that uses a wrong setting.

**5. A ragged edge.** Pass and fail points are mixed along the boundary. This is noise, or a test that does not reset the chip completely. A narrow ragged zone is normal. A wide one deserves attention.

**6. Everything shifted.** The shape is normal, but moved by 30 mV against other parts. Think of a slow part, or of voltage loss between regulator and chip.

A shape suggests, it does not prove. Several mechanisms can make the same shape, and two mechanisms can appear in one plot.

## Making a good shmoo

- **Reset between points.** Otherwise a failure spreads to its neighbours.
- **Order of points.** If you always go from low to high frequency, the chip warms up along the row. A tilted boundary may be temperature. A random order, or a second run in the opposite direction, shows it.
- **Step size.** Small enough to see the shape, large enough to finish. Start coarse, then fine near the boundary.
- **Record more than P and F.** Store *which* test failed and how. Two areas with different failing tests have different causes.
- **The settings are not the reality.** Check that the clock really was at each frequency, and the voltage at the chip.

## Worked example: predict a shmoo

*Illustrative model.* The longest path needs 475 ps at 0.80 V, plus 30 ps setup. The delay factors are those of the experiment below.

| Voltage | Delay factor | Needed period | Highest frequency |
|---|---|---|---|
| 0.90 V | 0.856 | 436.5 ps | 2.29 GHz |
| 0.80 V | 1.000 | 505.0 ps | 1.98 GHz |
| 0.70 V | 1.223 | 610.9 ps | 1.64 GHz |
| 0.60 V | 1.614 | 796.5 ps | 1.26 GHz |

For 0.70 V: 475 x 1.223 + 30 = 610.9 ps, and 1,000 / 610.9 = 1.637 GHz.

From 0.60 to 0.70 V, we gain 0.38 GHz. From 0.80 to 0.90 V, only 0.31 GHz. The boundary bends. If the measured boundary of a chip is a *vertical* line instead, voltage does not help. Then the limit is perhaps not in transistors: a long wire, or a fixed clock problem.

## Official term or teaching label?

- **Common:** shmoo plot; pass region; hole. The word is said to come from a cartoon figure with a similar rounded shape.
- **Teaching labels:** "slope", "wall", "top row fails". Engineers use many informal names, such as "brick wall", "ceiling" or "floor", and not always for the same shape.
- **Check the axes.** Some plots have voltage upwards, others to the right. Some use the clock *period* instead of the frequency. Then the picture is mirrored.

## Silicon validation case

*This case is invented.*

**Symptom.** A shmoo of a new part has a hole at 1.4 GHz, between 0.70 and 0.80 V. At 1.3 and 1.5 GHz all is good. The product will run at 1.6 GHz. "The hole is far from our point. Ignore it?"

**Why not ignore it?** We do not know what moves the hole. If it is a resonance of the supply, another board may move it to 1.6 GHz.

**Explanations and tests.**

| Idea | Test |
|---|---|
| The PLL uses another range or divider at 1.4 GHz | Read the PLL settings; reach 1.4 GHz with other dividers |
| Resonance of the power network | Change a decoupling capacitor; the hole should move |
| Test program error at one point | Swap the order; run only this point |

**Result.** At 1.4 GHz firmware selects PLL output divider 3, and divider 2 at its neighbours. With divider 2 at 1.4 GHz the hole is gone. With divider 3 at 1.5 GHz a new hole appears. So the hole follows the *divider*, not the frequency.

**Next.** An odd divider can give a clock that is not high for exactly 50 % of the time. The chip has paths that use both clock edges. Measure the high time: 44 %. This fits, but divider 3 also changes the oscillator frequency. So correct the high time to 50 % and keep divider 3: the hole disappears. Now the cause is shown, and it matters for every product point that uses divider 3.

## Experiment: make a shmoo plot

**[Open the experiment](experiment/shmoo.html)**

It needs no internet connection. Press "Reset values" before each task.

**Task 1.** Part A, TT, 25 °C. Write down the highest passing frequency at 0.60, 0.70 and 0.80 V. Then set SS. What moves?

<details><summary>Solution</summary>

TT: **1.2, 1.6 and 1.9 GHz** in steps of 0.1 GHz. With SS the shape stays, and the boundary moves to the left. At 0.80 V the needed period is 475 x 1.1 + 30 = 552.5 ps, so 1.81 GHz: **1.8 GHz** passes.

</details>

**Task 2.** Look at parts B, C and D at TT and 25 °C. For each one, describe the shape and give a candidate mechanism, before you open the explanation on the page.

<details><summary>Solution</summary>

**B:** the row at 0.90 V fails at all frequencies: a hold-like failure at high voltage. The short path is 31 x 0.856 = 26.5 ps, less than the hold time of 28 ps.

**C:** all rows below 0.70 V fail: a wall, for example a memory limit.

**D:** 1.5 and 1.6 GHz fail at 0.80 V and below, but 1.7 GHz passes at 0.75 V: a hole.

</details>

**Task 3.** Part B: make the temperature 125 °C. What happens to the failing row? Explain.

<details><summary>Solution</summary>

The row at 0.90 V passes at low and middle frequencies. At 0.90 V, heat makes the gates slower, so the short path becomes longer: the factor is about 1.05, and 31 x 1.05 = 32.6 ps is more than 28 ps. A hold problem can therefore disappear when hot. In this model, the cold side is worse for it.

</details>

## What software sees

- A shmoo needs automation: set, wait, check the real value, test, log, reset. The *wait* and the *check* are often forgotten.
- Store raw data in a table: part, voltage set, voltage measured, frequency, temperature, result, failing test. The picture can always be made again from it.
- Protect the board: limits for the highest voltage belong in the script.

## Check yourself

<div class="quiz">

**1.** More voltage makes a failure appear, at every frequency. Which cause is typical?

- [ ] A setup violation
- [ ] A hold violation
- [ ] Too much IR drop

<details><summary>Answer</summary>

- [ ] Setup would improve with more voltage.
- [x] Fast gates make the short path too short.
- [ ] This makes the voltage at the chip lower, not higher.

</details>

</div>

<div class="quiz">

**2.** Why is it dangerous to ignore a hole that is not at the product's frequency?

- [ ] Every hole grows with time
- [ ] A hole always means a defect
- [ ] Its position may depend on something that changes

<details><summary>Answer</summary>

- [ ] Nothing says so. It may move.
- [ ] It can also come from the board or the clock divider.
- [x] For example the board, a divider or the temperature.

</details>

</div>

<div class="quiz all">

**3.** What does a ragged boundary suggest? Select all that are true.

- [ ] Noise near the limit
- [ ] A missing reset between points
- [ ] A slow process

<details><summary>Answer</summary>

- [x] The same point can pass once and fail once.
- [x] Then the points influence each other.
- [ ] This moves the whole boundary and keeps it smooth.

</details>

</div>

## Exercises

<div class="quiz all">

**1. Read the figure.** Look at shapes 1, 3 and 4. Select all that are true.

- [ ] Shape 1: the highest passing frequency at 0.70 V is 1.6 GHz
- [ ] Shape 3: only the row at 0.60 V fails completely
- [ ] Shape 4: the hole is at 1.4 GHz

<details><summary>Solution</summary>

- [x] This row has four shaded cells, from 1.0 GHz on.
- [ ] The row at 0.65 V does too.
- [x] At 0.75 and 0.70 V.

Shape 1: the row at 0.70 V has 4 shaded cells: 1.0, 1.2, 1.4 and **1.6 GHz**. Shape 3: the rows **0.65 and 0.60 V**. Shape 4: **1.4 GHz at 0.75 and 0.70 V**.

</details>

</div>

<div class="quiz">

**2. Calculate.** A shmoo has 17 voltages and 21 frequencies. Each point takes 3 s for the test and 2 s for reset and settling. How long does it take for one part? For 10 parts at 3 temperatures, with 30 minutes for each temperature change (all parts together)? How could you save time?

- [ ] 30 minutes; 14.9 hours; fewer parts
- [ ] 18 minutes; 10.4 hours; no reset between points
- [ ] 30 minutes; 16.4 hours; a coarse grid first

<details><summary>Solution</summary>

- [ ] The three temperature changes add 1.5 hours. Fewer parts also lose information about the spread.
- [ ] Without the reset, a failure can spoil the next points.
- [x] Then fine steps along the boundary. Keep some points in the interior to find holes.

$$
\begin{aligned}
\text{points} &= 17 \times 21 = 357 \\[4pt]
\text{one shmoo} &= 357 \times 5\ \text{s} = 1{,}785\ \text{s} \\
&\approx 30\ \text{minutes} \\[4pt]
\text{all shmoos} &= 10\ \text{parts} \times 3 = 30 \\[4pt]
\text{test time} &= 30 \times 1{,}785\ \text{s} \\
&= 53{,}550\ \text{s} = 14.9\ \text{hours} \\[4pt]
\text{temperature} &= 3 \times 0.5\ \text{h} = 1.5\ \text{hours} \\[4pt]
\text{total} &= 14.9 + 1.5 = \res{16.4\ \text{hours}}
\end{aligned}
$$

Save time: a coarse grid first (every second step in both directions gives 9 x 11 = 99 points, 28 %), then fine steps only along the boundary. But keep some points in the interior, or holes will be missed.

</details>

</div>

**3. Diagnose.** Part X has a normal slope, but it is 40 mV worse than 19 other parts. Its speed monitor reads typical. The failing test is always the same single path. Part Y is also 40 mV worse. Its monitor reads 7 % slow, and different tests fail. Which one is a slow part, which one is probably not? What next?

<details><summary>Solution</summary>

**Y** behaves like a slow part: the monitor agrees, and many paths are near their limit together.

**X** has a normal process but one slow path: a local defect, for example a via (a vertical connection between metal levels) with high resistance (chapter 15), is plausible. Next for X: does the shift change with temperature in an unusual way? Where is this path? Send it to failure analysis. For Y: compare with the distribution of the process, and check the voltage at the chip.

</details>

[First milestone · step 14 of 14](diagnosis.md)
