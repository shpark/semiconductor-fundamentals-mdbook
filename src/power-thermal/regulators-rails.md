# Regulators and power rails

**Question:** a chip wants 0.80 V and 25 A. The wall gives something very different. What is in between, and what can go wrong there?

## From the input to the transistors

Power travels in steps. A common way is a board input of, for example, 12 V. A **voltage regulator** turns it into the low voltage of the chip and holds it steady, although the current changes. The wires and planes that carry one supply voltage are called a **rail**.

The complete path from the regulator to the transistors, with all its wires, planes and capacitors, is the **power delivery network (PDN)**.

<figure class="diagram" style="--min:659px">
<svg class="dia" viewBox="12 10 737 184" style="max-width:737px" role="img" aria-labelledby="rr-path-t rr-path-d" xmlns="http://www.w3.org/2000/svg">
<title id="rr-path-t">Path of the power from the board input to the transistors</title>
<desc id="rr-path-d">Four boxes in a row: input 12 volts, regulator, board and package, die. The input delivers 22.2 watts, the regulator turns 2.2 watts into heat, and 20 watts leave it at 0.800 volts. After 0.6 milliohms of wiring, 0.785 volts arrive at the die. A sense line can return from the package to the regulator. Points A, B and C mark the regulator input, its output and the die.</desc>
<rect class="wave" x="20" y="60" width="110" height="60"/>
<text class="name" x="75" y="86" text-anchor="middle">Input</text>
<text x="75" y="104" text-anchor="middle">12 V, 1.85 A</text>
<rect class="wave" x="210" y="60" width="130" height="60"/>
<text class="name" x="275" y="86" text-anchor="middle">Regulator</text>
<text x="275" y="104" text-anchor="middle">90 % efficient</text>
<rect class="wave" x="430" y="60" width="130" height="60"/>
<text class="name" x="495" y="86" text-anchor="middle">Board, package</text>
<text x="495" y="104" text-anchor="middle">0.6 mΩ</text>
<rect class="wave" x="640" y="60" width="100" height="60"/>
<text class="name" x="690" y="86" text-anchor="middle">Die</text>
<text x="690" y="104" text-anchor="middle">0.785 V</text>
<path class="wave" fill="none" d="M 130 90 L 204 90"/>
<path class="dot" d="M210 90 L201 93.8 L201 86.2 Z"/>
<path class="wave" fill="none" d="M 340 90 L 424 90"/>
<path class="dot" d="M430 90 L421 93.8 L421 86.2 Z"/>
<path class="wave" fill="none" d="M 560 90 L 634 90"/>
<path class="dot" d="M640 90 L631 93.8 L631 86.2 Z"/>
<path class="wave second" fill="none" d="M 560 108 L 600 108 L 600 160 L 275 160 L 275 126"/>
<path class="dot" d="M275 120 L278.8 129 L271.2 129 Z"/>
<path class="wave" fill="none" d="M 275 60 L 275 44"/>
<path class="dot" d="M275 38 L278.8 47 L271.2 47 Z"/>
<text x="170" y="80" text-anchor="middle">22.2 W</text>
<text x="385" y="80" text-anchor="middle">20 W</text>
<text x="385" y="138" text-anchor="middle">0.800 V, 25 A</text>
<text x="275" y="30" text-anchor="middle">2.2 W of heat</text>
<text x="440" y="181" text-anchor="middle">optional sense line: the regulator measures here instead of at B</text>
<text class="name" x="170" y="48" text-anchor="middle">A</text>
<text class="name" x="385" y="48" text-anchor="middle">B</text>
<text class="name" x="690" y="48" text-anchor="middle">C</text>
</svg>
<figcaption>Three places to measure "the power of the chip": A, B and C. Each gives another number, and none of them is wrong. All values are invented.</figcaption>
</figure>

## Two kinds of regulator

**Linear regulator.** It behaves like a resistor that adjusts itself. The extra voltage is turned into heat. A type that works with a small difference between input and output is called an **LDO** (low-dropout regulator). It is simple and quiet. Its efficiency cannot be better than output voltage divided by input voltage. So the best possible values are:

$$
\begin{aligned}
\text{from 1.2 V to 0.8 V:}\quad &\frac{0.8}{1.2} = \res{67\ \%} \\[4pt]
\text{from 12 V to 0.8 V:}\quad &\frac{0.8}{12} = \res{7\ \%}
\end{aligned}
$$

**Switching regulator.** It connects the input for a short time, disconnects it, and repeats this some hundred thousand to some million times per second. A coil and capacitors smooth the result. The common type that lowers a voltage is the **buck converter**. If it loses nothing, the output is input voltage x on-time share: 0.80 / 12 = 6.7 % on-time. Real ones reach high efficiency, but leave a small regular wave on the output, called **ripple**.

Two names tell you more about the *package* than about the principle:

- **VRM**, voltage regulator module: the regulator for a rail with high current, close to the chip. Often it has several **phases**, buck converters that share the current.
- **PMIC**, power management integrated circuit: one chip with several regulators, and usually control of their start order, limits and measurements.

## Efficiency depends on the load

**Efficiency** is output power divided by input power. One number in an advertisement is the best point of a curve. A regulator needs some power for itself, even without load. Therefore efficiency is often poor at very low current. At very high current, resistance losses grow with the square of the current, and it falls again.

This has a practical result. At low load, a test that measures idle power at the board input can measure more of the regulator than of the chip. How much depends on the regulator and on its light-load mode.

## The last millimetres: a short bridge

A regulator holds the voltage at the point where it measures. The transistors are somewhere else. The *die* is the piece of silicon itself, inside the package. Three things matter on the way to it. The chapter on [power delivery and IR drop](../power-delivery-ir-drop.md) explains them. Here is one number for each. Charge is measured in coulombs: 1 A for 1 s is 1 coulomb.

- **IR drop.** Current $I$ through resistance $R$ loses the voltage $I \times R$. With 25 A and 0.6 milliohm: 25 x 0.0006 = 0.015 V = 15 mV.
- **Droop.** When the current *jumps*, the regulator needs time to react. Capacitors near the chip must deliver the charge. If 5 A more flow for 100 ns, the charge is 0.5 microcoulomb. The voltage change is charge / capacitance. With 20 microfarad: 0.5 / 20 = 0.025 V = 25 mV. The path also has *inductance*: a wire resists a fast change of its current. This adds a further, faster dip.
- **Target impedance**, a planning value: allowed voltage change divided by the current step. For 40 mV and a step of 10 A: 0.040 / 10 = 4 milliohm. The network should stay below this for all speeds of change that matter.

Two methods act on the slow part:

- **Remote sense:** a pair of thin wires, with almost no current, brings the voltage from a point near the load back to the regulator. The regulator then corrects the drop up to that point, but not behind it.
- **Load line:** the regulator lowers its voltage *on purpose* when the current rises, for example by 0.5 mV for each ampere. This leaves more room for the jump that follows when the load stops. A lower voltage under load is then correct behaviour, and not a fault.

## Protection in the regulator

A regulator also protects itself and the board. Common functions, with common abbreviations:

| Name | Reacts to | Typical reaction |
|---|---|---|
| UVLO, undervoltage lockout | Input too low | Does not start, or switches off |
| OCP, overcurrent protection | Output current too high | Limits, or switches off |
| OVP, overvoltage protection | Output voltage too high | Switches off |
| OTP, overtemperature protection | *Regulator* too hot | Switches off |

After a protection event some regulators try again, and others stay off until a reset. (In other documents OTP means "one-time programmable" memory. Look at the context.)

## Worked example: three answers to "how much power?"

The example chip takes 20 W and 25 A at the regulator output (point B).

$$
\begin{blocks}
\text{point A} &= \term{20\ \text{W}}{output power} / \term{0.90}{efficiency} = \res{22.2\ \text{W}} \\
\text{input current} &= 22.2\ \text{W} / 12\ \text{V} = \res{1.85\ \text{A}} \\
\text{point B} &= 0.800\ \text{V} \times 25\ \text{A} = \res{20.0\ \text{W}} \\
\text{point C} &= (\term{0.800}{volts at B} - \term{0.015}{IR drop}) \times 25\ \text{A} = \res{19.6\ \text{W}}
\end{blocks}
$$

Between A and C are 2.6 W, about 12 % of the input. If one laboratory measures at A and another at C, they will argue about a difference that is not in the chip. (The book gives 20 W as the chip's power and neglects the small part in the wiring.)

## Official term or teaching label?

- **Common in industry:** rail, PDN, LDO, buck converter, VRM, PMIC, load line, remote sense, target impedance, OCP, OVP, UVLO.
- **Differs:** "PMIC" can be a small helper or the complete supply of a device. Load line is also called *droop control* or *adaptive voltage positioning*.
- **Assumptions:** all resistances, currents and efficiencies.

## Silicon validation case

*This case is invented.*

**Symptom.** One board of 20 resets when a heavy workload *starts*. If the workload is increased slowly, the board is stable at full power.

**Evidence.** The regulator reports "OK", and its own voltage reading is 0.80 V before and after. Temperature is normal.

**Competing explanations.**

| Explanation | It predicts |
|---|---|
| Overcurrent protection trips on the short peak | A fault bit in the regulator, output switched off |
| Droop at the die | No fault bit; the voltage at the package dips for microseconds or less |
| The chip has a timing problem | Failure also with a slow start |

The slow start passes, so the third explanation is weak. The fault bit is clear, but it may be cleared at reset.

**Next measurement.** Read the regulator status *before* anything clears it. Connect an oscilloscope, an instrument that draws voltage against time, to a sense point near the package. Let it start recording when the workload starts. Compare with a good board.

**Result.** The bad board dips by 95 mV, a good one by 40 mV. Several capacitors near the chip have cracked solder joints. After repair the dip is 42 mV and the resets stop.

**Lesson.** A reading once per millisecond cannot show a dip that lasts microseconds. "The voltage is OK" was true for the average.

## What software sees

- **Setting is not voltage.** A register holds the *requested* voltage. The die gets less, by IR drop, load line and tolerance.
- **Status bits need care.** Read and store them first, then clear them.
- **Changes take time.** After a request for a higher voltage, wait for the regulator's "done" signal or the specified time. Only then raise the clock.
- **Increase the load in steps.** Starting all units in the same microsecond creates the largest current step. Many products start them in turn.

## Check yourself

<div class="quiz">

**1.** Why is a linear regulator from 12 V to 0.80 V a bad idea for 25 A?

- [ ] It cannot reach 0.80 V
- [ ] It would lose 280 W as heat
- [ ] It makes too much ripple

<details><summary>Answer</summary>

- [ ] It can, but at a price.
- [x] (12 - 0.8) x 25, to deliver 20 W.
- [ ] It has less ripple than a switching regulator.

</details>

</div>

<div class="quiz">

**2.** Does remote sense at the package correct the IR drop inside the die?

- [ ] Yes, the whole path
- [ ] Only when the current is constant
- [ ] No, only up to the point where it measures

<details><summary>Answer</summary>

- [ ] The regulator knows only the voltage at the sense point.
- [ ] Even then, the part behind the sense point stays.
- [x] The drop behind it remains.

</details>

</div>

<div class="quiz">

**3.** The rail voltage falls by 12 mV when the load rises by 24 A. Is this a fault?

- [ ] Perhaps not: it may be a load line
- [ ] Yes, a rail must not move
- [ ] Yes, the droop is too deep

<details><summary>Answer</summary>

- [x] 0.5 mV for each ampere. Compare with the regulator setting.
- [ ] Many regulators lower the voltage with the load on purpose.
- [ ] A droop is short. This is a steady change.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** A colleague moves the sense line from the regulator output to a point *inside* the box "Board, package". Of the 0.6 milliohm, 0.4 lie between the regulator and this point, and 0.2 lie between this point and the die. The regulator now holds 0.800 V at this point. What is the voltage at the regulator output and at the die for 25 A?

- [ ] 0.800 V and 0.785 V
- [ ] 0.815 V and 0.800 V
- [ ] 0.810 V and 0.795 V

<details><summary>Solution</summary>

- [ ] The regulator holds 0.800 V at the *sense point*, not at its output.
- [ ] This would need the sense point at the die.
- [x] 10 mV before the sense point and 5 mV behind it.

From the regulator to the sense point: 25 x 0.4 milliohm = 10 mV. The regulator output rises to **0.810 V**.

From the sense point to the die: 25 x 0.2 milliohm = 5 mV. The die gets **0.795 V**, which is 10 mV more than before. (This assumes that the current stays 25 A. It would really rise slightly.)

</details>

</div>

<div class="quiz">

**2. Calculate.** A chip is idle at 0.80 V and 0.5 A. The regulator needs 0.6 W for itself and loses little else. What are the efficiency and the input power?

- [ ] 67 %, 0.6 W
- [ ] 40 %, 1.0 W
- [ ] 60 %, 1.0 W

<details><summary>Solution</summary>

- [ ] The input also contains the 0.4 W of the chip.
- [x] 0.4 W of 1.0 W. Measured at the input, the chip would look 2.5 times too hungry.
- [ ] This is the share that the regulator uses itself.

$$
\begin{aligned}
\text{chip} &= 0.80 \times 0.5 = \res{0.4\ \text{W}} \\[4pt]
\text{input} &= 0.4 + 0.6 = \res{1.0\ \text{W}} \\[4pt]
\text{efficiency} &= \frac{0.4}{1.0} = \res{40\ \%}
\end{aligned}
$$

The input shows 1.0 W, which is 2.5 times the power of the chip. Measure at the output of the regulator for this question. For the battery life of the product, however, 1.0 W is the correct number.

</details>

</div>

<div class="quiz">

**3. Decide.** A system switches off after 40 minutes in a hot room. The chip's highest temperature was 82 °C, and its limit is 105 °C. The regulator has OCP, OVP and OTP. Which two measurements do you make first?

- [ ] The junction temperature again, and the leakage
- [ ] The regulator's fault status, and its temperature
- [ ] The load step, and the output capacitance

<details><summary>Solution</summary>

- [ ] The chip is 23 K below its limit.
- [x] A slow failure in a hot room fits its overtemperature protection.
- [ ] These act within microseconds, not after 40 minutes.

The chip is far from its limit, but the regulator has its own temperature. A slow failure in a hot room fits its **overtemperature protection**.

First, read the stored fault status of the regulator after the event. Second, measure the temperature of the regulator during a run. A quick supporting test is to blow air only at the regulator: if the system survives, the chip was not the cause. Overcurrent is less likely, because it does not need 40 minutes, but the status will tell.

</details>

</div>
