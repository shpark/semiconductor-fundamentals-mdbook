# Drivers, termination and equalization

**Question:** the channel makes the signal worse. What can the two ends do about it?

## The driver as a resistor

An output driver connects the line to the supply through PMOS transistors, or to ground through NMOS transistors. In the linear region they behave like resistors (chapter 12). So the driver has an **output impedance**, for example 40 Ω.

It is built from many parallel pieces. A code selects how many are on. Because transistors vary with process, voltage and temperature, the code for 40 Ω differs from chip to chip. An **impedance calibration** finds it by comparison with an exact resistor. Pull-up (PMOS) and pull-down (NMOS) need separate codes. In a skewed corner such as SF or FS (chapter 17), these two codes move apart. This is one of the best places to *see* such a corner.

## Termination

{{#include figures/terminations.html}}

| | Series, at the start | Parallel, at the end |
|---|---|---|
| Steady current | None | Yes |
| Voltage swing at the receiver | Full | Smaller |
| Receivers in the middle of the line | See half steps | See good steps |
| Typical use | One driver, one receiver | High speed, or several receivers |

Many receivers have the parallel resistor inside the chip: **on-die termination (ODT)**. It can be switched, so that it uses power only when needed. Its value varies too and is calibrated.

The **termination voltage** decides the resting level. A resistor to the supply, to ground or to the middle gives different levels and different currents for 0 and 1. The best Vref follows from this. After a change of termination or drive strength, *Vref must be found again*.

## Equalization: undo the channel

The channel weakens fast changes more than slow ones. An **equalizer** does the opposite, so that both arrive with a similar size. Three forms are common:

**1. At the transmitter (FFE, often "de-emphasis").** Send the first bit after a change with full strength, and repeated bits with less. The slow part is made smaller, on purpose.

**2. A filter at the receiver (CTLE).** An amplifier that amplifies fast changes more. It also amplifies fast noise and crosstalk.

**3. Decision feedback (DFE).** The receiver already knows the last bits. It subtracts their expected leftover from the present voltage. This does not amplify noise. But if one decision is wrong, the next correction is wrong too, and errors come in groups (**error propagation**).

No form creates margin from nothing. Too much equalization is as bad as too little.

## Worked example: a one-tap DFE

*Illustrative numbers.* Take the channel of chapter 33: 60 % of the distance in each bit, levels 0 and 1 V. At the end of a bit, the voltage is

$$
v = 0.60\,b + 0.40\,v_{\text{last}}
$$

Here $b$ is the new bit (0 or 1), and $v_{\text{last}}$ is the voltage at the end of the last bit.

To make it simple, look only at the last bit and assume that the voltage before had settled.

| Last bit | New bit | Voltage | Leftover of the last bit |
|---|---|---|---|
| 0 | 0 | 0.00 | 0 |
| 0 | 1 | 0.60 | 0 |
| 1 | 0 | 0.40 | 0.40 |
| 1 | 1 | 1.00 | 0.40 |

Without DFE: the lowest 1 is 0.60 and the highest 0 is 0.40. The opening is 0.20 V, the margin is 0.10 V at a level of 0.50.

With DFE: if the last bit was 1, subtract 0.40 V. Now every 0 gives 0.00 and every 1 gives 0.60. The opening is 0.60 V. The best level is 0.30 V, and the margin is **0.30 V**: three times more.

This is the ideal case. In reality the voltage has not always settled, and older bits leave something too. Then the worst margin with a correction of 0.40 V is only 0.14 V. A correction of 0.24 V, the leftover of a single 1 (0.40 x 0.60), can be better, but only if the level moves too:

| Correction | Range of 0 | Range of 1 | Level | Worst margin |
|---|---|---|---|---|
| 0.40 V | -0.16 to 0.16 V | 0.44 to 0.76 V | 0.30 V | 0.14 V |
| 0.24 V | 0 to 0.16 V | 0.60 to 0.76 V | 0.30 V, not moved | 0.14 V |
| 0.24 V | 0 to 0.16 V | 0.60 to 0.76 V | 0.38 V, the new middle | **0.22 V** |

With the new level, the margin is about twice the margin without DFE. Correction and level must be adjusted together.

**An error.** Go back to the ideal case, with a correction of 0.40 V and a level of 0.30 V. The last bit was 0, but was decided as 1. The receiver subtracts 0.40 V by mistake. A new 1 gives 0.60 - 0.40 = 0.20 V, below 0.30: a second error follows.

## Training

The best values depend on the chip, the board and the temperature. So the system searches: send a known pattern, change a setting, count errors or measure the opening, choose the middle or the best. This is **link training**.

The settings influence each other: driver, termination, equalizer, Vref and sampling time. A search of one setting after the other can end at a place that is good, but not the best. Often two rounds are made.

## Official term or teaching label?

- **Common:** output impedance, ODT, FFE, CTLE, DFE, de-emphasis, training, tap (here: one correction term of an equalizer).
- **Overlap:** pre-emphasis and de-emphasis describe similar shapes with a different reference. "Tap" also means a point in a delay line (chapter 28).
- **Illustrative:** the simple channel and all voltages.

## Silicon validation case

*This case is invented.*

**Symptom.** After an update, a link reports a larger eye opening than before, and yet more errors with real data.

**The update** increased the receiver's CTLE gain. The training pattern is 010101...

**Think.** The pattern 0101 has only fast changes, no long runs. It cannot show ISI from long runs. With more CTLE, this pattern looks larger. But the long runs of real data, and the amplified crosstalk, are not in the measurement.

**Tests.** Repeat the eye measurement with PRBS31 and with active neighbours. Compare the old and new settings.

| Setting | Eye with 0101 | Eye with PRBS31, neighbours on |
|---|---|---|
| Old | 90 mV | 48 mV |
| New | 120 mV | 31 mV |

**Conclusion.** The search optimized the wrong number. The setting was "better" only for the training pattern. The repair is in the *method*: train or at least verify with a pattern that stresses the channel like real data.

This error is very general. A measurement that is easy to improve is not always the one that matters.

## What software sees

- Pull-up code and pull-down code for each chip. Log both. A large difference points to a skewed process.
- A code at the end of its range means "calibration did not find the target", even if a done bit is set.
- Training results are for one temperature, voltage and speed. Store them with these conditions.
- Compare every new training algorithm with the old one on the *same* parts, with an independent test.

## Check yourself

<div class="quiz">

**1.** Why must Vref be checked after a change of ODT?

- [ ] ODT changes the supply voltage
- [ ] The levels of 0 and 1 at the receiver change
- [ ] ODT delays the signal

<details><summary>Answer</summary>

- [ ] The supply stays. The divider with the driver changes.
- [x] So their middle changes too.
- [ ] That would be a question of timing, not of Vref.

</details>

</div>

<div class="quiz">

**2.** Which equalizer does not amplify noise, and what is its own danger?

- [ ] CTLE; it needs an exact clock
- [ ] DFE; it makes the signal smaller
- [ ] DFE; one wrong decision can cause more

<details><summary>Answer</summary>

- [ ] It amplifies high frequencies, and noise with them.
- [ ] It subtracts what earlier bits left behind, not signal.
- [x] It works with the bits that it has already decided.

</details>

</div>

<div class="quiz">

**3.** Why do pull-up and pull-down need separate calibration codes?

- [ ] PMOS and NMOS vary independently
- [ ] They have different external resistors
- [ ] They switch at different times

<details><summary>Answer</summary>

- [x] One code could be right for only one of them.
- [ ] Both can use the same one.
- [ ] Calibration sets the resistance, not the moment.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** In the series circuit, driver and resistor together have about 50 Ω. A driver in a slow corner has 16 Ω instead of 10 Ω, and in a fast corner 7 Ω. How large are the reflections?

- [ ] -0.52 and -0.75
- [ ] -0.06 and +0.03
- [ ] +0.06 and -0.03

<details><summary>Solution</summary>

- [ ] This leaves out the external 40 Ω.
- [ ] More than 50 Ω reflects with a plus sign.
- [x] 56 and 47 Ω: the exact external resistor dominates.

Driver and resistor together have 56 Ω in the slow corner and 47 Ω in the fast corner. The reflections are:

$$
\begin{aligned}
\text{slow} &= \frac{56 - 50}{106} = \res{+0.06} \\[4pt]
\text{fast} &= \frac{47 - 50}{97} = \res{-0.03}
\end{aligned}
$$

The exact external 40 Ω dominate. The driver changes by a large percentage, but the sum changes only a little.

</details>

</div>

<div class="quiz">

**2. Calculate.** Parallel termination: 50 Ω to ground. The driver has 40 Ω and a supply of 1.1 V. Find the high level at the receiver, the best Vref for a low level of 0 V, and the current for a constant 1.

- [ ] 1.1 V, 0.55 V, 27.5 mA
- [ ] 0.611 V, 0.55 V, 12.2 mA
- [ ] 0.611 V, 0.306 V, 12.2 mA
- [ ] 0.489 V, 0.244 V, 12.2 mA

<details><summary>Solution</summary>

- [ ] This leaves out the divider of driver and termination.
- [ ] Half of the supply would leave only 0.06 V of margin for a 1.
- [x] Vref lies in the middle of the received levels.
- [ ] This is the voltage across the driver. The receiver sees the 50 Ω.

$$
\begin{aligned}
\text{high level} &= 1.1 \times \frac{50}{90} = \res{0.611\ \text{V}} \\[4pt]
V_{\text{ref}} &= \frac{0.611}{2} = \res{0.306\ \text{V}} \\[4pt]
\text{current} &= \frac{1.1\ \text{V}}{90\ \text{Ω}} = \res{12.2\ \text{mA}}
\end{aligned}
$$

"Half of the supply", 0.55 V, would leave only 0.06 V of margin for a 1.

</details>

</div>

**3. Diagnose.** Pull-up codes of 50 chips are between 18 and 26, and pull-down codes between 20 and 27, of 0 to 31. A higher code turns on more pieces. One chip has pull-up 30 and pull-down 19. What can you say about its transistors? Which corner name fits in NMOS-first order? What do you check before you say it?

<details><summary>Solution</summary>

The pull-up needs many pieces, so its PMOS is weak: **slow PMOS**. The pull-down needs few: **fast NMOS**. The direction is **FS**.

Before: repeat the calibration at the same temperature and voltage. Check the external resistor and the supply of this board. Move the chip to another board. If the codes follow the chip, compare with separate NMOS and PMOS monitors (chapter 19). Also note: code 30 of 31 has almost no range left when the chip becomes hot.

</details>
