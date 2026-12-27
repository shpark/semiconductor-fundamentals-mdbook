# Power delivery and IR drop

**Question:** the regulator is set to 800 mV. Which voltage do the transistors get?

## A long way for a big current

A modern chip may need 10, 100 or even more amperes at less than one volt. The current starts at a **voltage regulator** on the board. It flows through copper planes, a connector or socket, package wires, solder balls and the thin metal in the chip. Then it returns through ground by a similar way.

Each part has resistance. The loss is $V = I\,R$ (chapter 21), and because of the letters it is called **IR drop**. The return path counts too: if ground at the chip rises by 10 mV, the transistors lose 10 mV just the same.

All these parts together are the **power delivery network (PDN)**.

## Two kinds of loss

{{#include figures/droop.html}}

**Static IR drop** is the steady loss. It depends on the average current.

**Dynamic droop** is a short dip after the current changes quickly. The inductance of the path does not let the current rise at once (chapter 21). For a moment, the chip takes the charge from its own capacitance, and its voltage falls.

**Decoupling capacitors** help at different speeds:

| Place | Size | Helps for |
|---|---|---|
| In the chip | Small | About the first nanoseconds |
| In the package | Medium | Nanoseconds to tens of nanoseconds |
| On the board, near the chip | Larger | Up to microseconds |
| Regulator | - | Microseconds and slower |

The times are rough sizes. Together with the inductances, these capacitors can form a *resonance*: at one rhythm of the load, the voltage swings much more than at others. A program that alternates between heavy and light work at exactly this rhythm is the worst case. It is worse than a constant heavy load.

## Where do you measure?

This may be the most useful question of the chapter. "800 mV" can mean:

1. the number in the regulator's register;
2. the voltage at the regulator's output;
3. the voltage at the chip's package balls;
4. the voltage on the die, seen through a **sense line**, a thin wire pair that carries almost no current and shows the voltage at its far end;
5. the voltage at one busy block, for one nanosecond.

**Remote sensing** connects the regulator's control to a point near the chip. The regulator then raises its output until *this* point has the target. It corrects the static loss up to the sense point. It cannot correct a fast droop.

**Load line.** Some systems lower the voltage on purpose when the current rises, for example by 1 mV for each ampere. This leaves room for the overshoot when the load stops suddenly, and it saves power. A lower voltage at high load is then correct behaviour, not a fault.

## Worked example: what is left at the transistors?

*Illustrative numbers.* The set value is 800 mV with a tolerance of ±1 %. The path has 2 mΩ, and there is no remote sensing. The current is 12 A. The droop below the steady level is 40 mV.

$$
\begin{blocks}
\text{static loss} &= 12\ \text{A} \times 2\ \text{mΩ} = 24\ \text{mV} \\
\text{steady at the chip} &= \term{800}{set value} - \term{8}{tolerance} - \term{24}{static loss} = \res{768\ \text{mV}} \\
\text{during the droop} &= \term{768}{steady} - \key{40}{droop} = \res{728\ \text{mV}}
\end{blocks}
$$

The logic needs at least 740 mV at its clock frequency. The steady voltage is good, and a meter would show "768 mV, pass". For some nanoseconds, the logic gets 12 mV too little.

What helps?

- 15 mV more at the regulator: 743 mV in the dip. Costs power: $(815/800)^2 = 1.038$, about 4 % more dynamic power.
- Start the load in steps, so that the droop is smaller. Costs a little time.
- Slow the clock for the moment of the dip. Some chips do this automatically (*adaptive clocking*).

## Official term or teaching label?

- **Common:** PDN, IR drop, droop, decoupling, remote sense, load line, VRM (voltage regulator module).
- **Used loosely:** "IR drop" is often used for *all* loss, also the inductive part. "First droop", "second droop" and "third droop" name dips at different times after the step. Ask for the time scale.
- **Illustrative:** every number, and one resistance for the whole path.

## Silicon validation case

*This case is invented.*

**Symptom.** A matrix program fails about once in ten minutes. The failure comes nearly always in the first microsecond after a waiting phase. A supply logger shows 769 ± 2 mV without any dip.

**Is the supply excluded?** No. The logger takes one sample every 100 µs. A dip of 20 ns is invisible to it (chapter 25).

**Predictions.**

| Explanation | Prediction |
|---|---|
| Droop at the start of the load | Fewer failures with a slow start, or with a higher voltage |
| Data not ready after the waiting phase (program error) | Failures also at low clock frequency |
| Hot spot | Failures later in the program, not at the start |

**Tests.** At half the frequency: no failure in 24 hours. With 20 mV more: no failure in 24 hours. With a program that starts 1/4 of the units at a time: no failure in 24 hours. The on-die droop detector reports dips below 735 mV only for the original start.

**Statement.** "Failures come together with dips below 735 mV at the start of the load. Three independent changes that reduce the dip or its effect remove them." Note that a lower frequency or higher voltage alone would also repair a normal slow path. The *slow start* is the strongest hint, because voltage setting and frequency stay the same.

## What software sees

- Power management can limit how fast units are started.
- "Idle, then everything at once" is a stress test of its own. Include it, with different waiting times.
- Voltage readings from a regulator are averages at the regulator. Store the place and the averaging time with the value.

## Check yourself

<div class="quiz">

**1.** Why does ground also count in IR drop?

- [ ] Ground wires are thinner
- [ ] The transistors see the difference between supply and ground
- [ ] The regulator measures only ground

<details><summary>Answer</summary>

- [ ] Even with equal wires it counts.
- [x] A rising ground reduces it.
- [ ] It controls the supply voltage.

</details>

</div>

<div class="quiz all">

**2.** Which losses can remote sensing not correct? Select all that are true.

- [ ] Fast droop
- [ ] Steady loss between regulator and sense point
- [ ] Loss behind the sense point

<details><summary>Answer</summary>

- [x] It is over before the regulator reacts.
- [ ] This is what remote sensing is for.
- [x] The regulator cannot see it.

</details>

</div>

<div class="quiz">

**3.** A supply falls from 800 to 780 mV when the current rises from 0 to 20 A. What do you conclude?

- [ ] 1 mΩ, so the board has a fault
- [ ] 39 mΩ, so the board has a fault
- [ ] 1 mΩ, path loss or an intended load line

<details><summary>Answer</summary>

- [ ] It may be intended.
- [ ] Use the *change* of the voltage, 20 mV, not its value.
- [x] Check the specification.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** Check the two steady values with a resistance of 2 mΩ. How deep is the droop below the new steady level?

- [ ] 64 mV
- [ ] 60 mV
- [ ] 40 mV
- [ ] 24 mV

<details><summary>Solution</summary>

- [ ] This measures from the regulator setting, not from the new steady level.
- [ ] This measures from the *old* steady level, 796 mV.
- [x] The new steady level is 800 - 24 = 776 mV, and the lowest point is 736 mV.
- [ ] This is the steady loss at 12 A.

$$
\begin{aligned}
2\ \text{A} \times 2\ \text{mΩ} &= \res{4\ \text{mV}} \\
12\ \text{A} \times 2\ \text{mΩ} &= \res{24\ \text{mV}}
\end{aligned}
$$

This gives 796 mV and 776 mV. Both values in the figure are correct. The droop is:

$$
776 - 736 = \res{40\ \text{mV}}
$$

</details>

</div>

<div class="quiz">

**2. Calculate.** A chip has 200 nF of capacitance on the die. The current jumps by 10 A. The package can help only after 1 ns. Estimate the first dip. How much capacitance is needed for a dip of at most 30 mV?

- [ ] 50 mV, and 120 nF
- [ ] 50 mV, and 333 nF
- [ ] 20 mV, and 133 nF

<details><summary>Solution</summary>

- [ ] A smaller dip needs *more* capacitance.
- [x] The charge is 10 nC.
- [ ] Voltage is charge divided by capacitance, 10 / 200, not the other way round.

$$
\begin{aligned}
\text{charge} &= 10\ \text{A} \times 1\ \text{ns} = 10\ \text{nC} \\[4pt]
\text{dip} &= \frac{10\ \text{nC}}{200\ \text{nF}} \\[4pt]
&= 0.05\ \text{V} = \res{50\ \text{mV}} \\[4pt]
\text{needed} &= \frac{10\ \text{nC}}{0.030\ \text{V}} = \res{333\ \text{nF}}
\end{aligned}
$$

</details>

</div>

**3. Diagnose.** Two boards run the same program with the same chip type. Board A needs a regulator setting of 790 mV, board B needs 815 mV. The meter at the chip shows 770 mV on both boards at these settings. The current is 10 A. What do you conclude, and where do you look?

<details><summary>Solution</summary>

At the chip both need the same 770 mV. So the chips are alike, and the paths differ:

$$
\begin{aligned}
\text{board A:}\quad \frac{20\ \text{mV}}{10\ \text{A}} &= \res{2.0\ \text{mΩ}} \\[4pt]
\text{board B:}\quad \frac{45\ \text{mV}}{10\ \text{A}} &= \res{4.5\ \text{mΩ}}
\end{aligned}
$$

Board B has 2.5 mΩ too much. Look for a bad contact in the socket, a poor solder joint or a wrong part. Measure the voltage step by step along the path, at the same current. The section with the unexpected drop is the place. "Chip B has a higher Vmin" would have been the wrong report.

</details>

[First milestone · step 11 of 14](lab-measurement.md)
