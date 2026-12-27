# Measuring power

**Question:** three instruments show three different powers for the same chip. Which one is right?

## Measure two things at the right place

Electrical power is voltage times current. Voltage is easy: put a meter across two points. Current is harder, because it must pass *through* something or be sensed from outside.

Before you choose an instrument, answer four questions:

1. **Where?** Before the regulator, after it, or at the die?
2. **Which rails?** A chip may have ten supplies. One of them is not "the power".
3. **How fast?** An average over a second, or a peak of a microsecond?
4. **How exact?** To find a 5 % difference, the error must be clearly smaller than 5 %.

## The tools

**Shunt.** A small, exact resistor in the current path. Measure the small voltage across it, and divide by the resistance. At 25 A, the voltage and the power lost in the shunt are:

$$
\begin{aligned}
\text{voltage} &= 25\ \text{A} \times 1\ \text{milliohm} = \res{25\ \text{mV}} \\[4pt]
\text{lost power} &= 25 \times 0.025 = \res{0.63\ \text{W}}
\end{aligned}
$$

A larger shunt gives a larger signal, but it also lowers the voltage of the chip and becomes hot. A hot shunt changes its resistance a little.

The two sense wires must be connected directly at the resistor, separate from the wires that carry the load current. This is a **Kelvin connection** (four-wire measurement). Otherwise you also measure the resistance of solder and copper. With 1 milliohm, this can be a large part of the result.

{{#include ../diagrams/kelvin-shunt.html}}

**Careful:** both ends of this shunt are at the supply voltage. Never connect the ground clip of a normal oscilloscope probe to one of them. The clip is connected to earth and can short the supply. Use a battery-powered multimeter, a differential probe or a current-sense amplifier. Never disconnect the earth of the oscilloscope.

**Magnetic probe.** A clamp around the wire senses the magnetic field of the current. Nothing is cut. Check that the probe can measure direct current (DC). Some clamps measure only alternating current and do not see the steady supply current of a chip. The probe also has an *offset*: it shows a current even when none flows. This offset drifts. Set it to zero before each measurement.

**Oscilloscope with a current or voltage probe.** It shows the shape over time: steps, bursts, droop. It is usually not the best tool for an exact average.

**Telemetry.** Many regulators and chips measure themselves and offer the value through a register or a bus. This is easy and always available. But you must learn what is behind it: where it measures, how often it samples, over which time it averages, and whether it was calibrated.

**Estimation.** Some "power" registers contain no measurement at all. A circuit counts events and multiplies them by known energies. This is good for control. It is not proof of real power.

## Three classic errors

**Offset and gain.** An offset adds the same value everywhere. A gain error multiplies. Take an amplifier with an offset of 50 microvolt and a 1 milliohm shunt. This is an error of 0.05 A:

$$
\begin{aligned}
\text{at 25 A:}\quad &\frac{0.05}{25} = \res{0.2\ \%} \\[4pt]
\text{at 1 A:}\quad &\frac{0.05}{1} = \res{5\ \%}
\end{aligned}
$$

The same equipment is good for full load and bad for idle.

**Average of the product.** Assume that a chip switches between two states of equal length: 40 A at 0.76 V, and 10 A at 0.82 V. We can multiply first, or average first:

$$
\begin{blocks}
\text{multiply first} &= (\term{40 \times 0.76}{state 1} + \term{10 \times 0.82}{state 2}) / 2 = \res{19.3\ \text{W}} \\
\text{average first} &= \term{25}{average current} \times \term{0.79}{average voltage} = \res{19.75\ \text{W}}
\end{blocks}
$$

The first result is right, the second is wrong. Multiply first, then average. Or make sure that the voltage is really constant.

**Sampling in step.** The workload repeats every 10 ms, and the telemetry samples every 10 ms. Then each sample sees the same phase of the workload. The result looks perfectly steady and can be totally wrong. This is called **aliasing**. Change the sampling time a little. If the value changes, do not trust either.

## Worked example: separate leakage from dynamic power

Dynamic power is proportional to the clock, and leakage is not. So measure at several clock frequencies, at constant voltage, and draw a line. The slope is dynamic power per GHz. The value at zero is the rest, mostly leakage.

We do this twice with the example chip. First, a temperature control holds the junction at 75 °C. Second, a colleague uses only the fan and lets the temperature do what it wants.

<figure class="diagram" style="--min:523px">
<svg class="dia" viewBox="24 22 585 316" style="max-width:585px" role="img" aria-labelledby="mp-line-t mp-line-d" xmlns="http://www.w3.org/2000/svg">
<title id="mp-line-t">Power against clock frequency, with and without temperature control</title>
<desc id="mp-line-d">Horizontal axis: clock from 0 to 2 gigahertz. Vertical axis: power from 0 to 20 watts. With the junction held at 75 degrees, the points lie on a line from 4 watts at 0 to 20 watts at 2 gigahertz. Without control, the points are 1.1, 5.5, 10, 14.8 and 20 watts, with temperatures from 28 to 75 degrees.</desc>
<path class="grid" fill="none" d="M 190 280 L 190 30"/>
<path class="grid" fill="none" d="M 300 280 L 300 30"/>
<path class="grid" fill="none" d="M 410 280 L 410 30"/>
<path class="grid" fill="none" d="M 520 280 L 520 30"/>
<path class="grid" fill="none" d="M 80 220 L 600 220"/>
<path class="grid" fill="none" d="M 80 160 L 600 160"/>
<path class="grid" fill="none" d="M 80 100 L 600 100"/>
<path class="grid" fill="none" d="M 80 40 L 600 40"/>
<path class="wave" fill="none" d="M 80 30 L 80 280 L 600 280"/>
<path class="axis" fill="none" d="M 80 280 L 80 285"/>
<text class="num" x="80" y="301" text-anchor="middle">0</text>
<path class="axis" fill="none" d="M 190 280 L 190 285"/>
<text class="num" x="190" y="301" text-anchor="middle">0.5</text>
<path class="axis" fill="none" d="M 300 280 L 300 285"/>
<text class="num" x="300" y="301" text-anchor="middle">1.0</text>
<path class="axis" fill="none" d="M 410 280 L 410 285"/>
<text class="num" x="410" y="301" text-anchor="middle">1.5</text>
<path class="axis" fill="none" d="M 520 280 L 520 285"/>
<text class="num" x="520" y="301" text-anchor="middle">2.0</text>
<path class="axis" fill="none" d="M 75 280 L 80 280"/>
<text class="num" x="70" y="285" text-anchor="end">0</text>
<path class="axis" fill="none" d="M 75 220 L 80 220"/>
<text class="num" x="70" y="225" text-anchor="end">5</text>
<path class="axis" fill="none" d="M 75 160 L 80 160"/>
<text class="num" x="70" y="165" text-anchor="end">10</text>
<path class="axis" fill="none" d="M 75 100 L 80 100"/>
<text class="num" x="70" y="105" text-anchor="end">15</text>
<path class="axis" fill="none" d="M 75 40 L 80 40"/>
<text class="num" x="70" y="45" text-anchor="end">20</text>
<text x="340" y="325" text-anchor="middle">Clock frequency (GHz)</text>
<text x="43.2" y="155" text-anchor="middle" transform="rotate(-90 43.2 155)">Power (W)</text>
<path class="wave" fill="none" d="M 80 232 L 520 40"/>
<path class="wave second" fill="none" d="M 80 267 L 190 214.5 L 300 160 L 410 102.4 L 520 40"/>
<circle class="dot" cx="80" cy="267" r="4"/>
<text class="lab" x="94" y="275" text-anchor="start">28 °C</text>
<circle class="dot" cx="190" cy="214.5" r="4"/>
<text class="lab" x="204" y="234.5" text-anchor="start">39 °C</text>
<circle class="dot" cx="300" cy="160" r="4"/>
<text class="lab" x="314" y="180" text-anchor="start">50 °C</text>
<circle class="dot" cx="410" cy="102.4" r="4"/>
<text class="lab" x="424" y="122.4" text-anchor="start">62 °C</text>
<circle class="dot" cx="520" cy="40" r="4"/>
<text class="lab" x="534" y="60" text-anchor="start">75 °C</text>
<text class="lab" x="230" y="134" text-anchor="end">held at 75 °C</text>
</svg>
<figcaption>Solid: junction held at 75 °C. Dashed: temperature free, with the junction temperature at each point. Values are calculated from the invented model of the example chip.</figcaption>
</figure>

| Junction | 1 GHz | 2 GHz | Slope | Value at zero |
|---|---|---|---|---|
| Held at 75 °C | 12 W | 20 W | 8 W per GHz | 12 - 8<br>= **4 W** |
| Not held | 10 W | 20 W | 10 W per GHz | 10 - 10<br>= **0 W** |

The 4 W are correct, the 0 W are wrong: in the second series, the leakage **has vanished**. The chip did not change. It was cooler at 1 GHz, so it leaked less. The method calls everything that grows with the clock "dynamic", also the additional leakage.

The points themselves give a warning. With the clock stopped, 1.1 W are measured, not 0. If a line does not fit an independent point, do not use the line.

## How sure are we?

Every result needs an **uncertainty**. If the error sources are independent of each other, add their squares and take the root (*root sum square*). Here the shunt has 1.0 %, the amplifier gain 0.5 % and the voltage 0.3 %:

$$
\sqrt{1.0^2 + 0.5^2 + 0.3^2} = \sqrt{1.34} = \res{1.16\ \%}
$$

For 20 W, the result is 20.0 W ± 0.2 W.

The largest source dominates. A better voltmeter would not help here. A better shunt would.

A repeated reading shows only the *random* part. If you read ten times and always see 20.31 W, the result is steady, but the shunt can still be 1 % wrong.

## Official term or teaching label?

- **Common in industry:** shunt, Kelvin connection, offset, gain error, aliasing, telemetry, root sum square.
- **Differs:** "accuracy" is used for several things. A formal uncertainty statement also says with which probability the true value is inside the range. For a report in a company, at least say what your ± means.
- **Assumptions:** all errors and the free-temperature points.

## Silicon validation case

*This case is invented.*

**Symptom.** A new chip version should save 8 % of power through better clock gating. The first measurement shows 9 % *more*.

**Evidence.** Old version: 20.0 W, measured in spring in one laboratory. New version: 21.8 W, measured now in another. Both at 0.80 V "set", 2.0 GHz, same test.

**Competing explanations.**

| Explanation | It predicts |
|---|---|
| Clock gating does not work | High dynamic slope at equal temperature |
| Hotter set-up | Higher TJ, more leakage; same slope |
| Other measurement place or tool | Old *chip* also shows more on the new set-up: about 18 %, if the new version really saves 8 % |

**Next measurement.** Put the old chip on the new set-up. This is the cheapest experiment, and it tests the third explanation for all set-up differences at once. It shows 23.7 W. So the new version uses 8 % less than the old one, *in the same place*.

**Then ask why the set-ups differ.** The new one measures at the regulator input. With 85 % efficiency, 20 W become 23.5 W. The rest fits the tolerance.

**Lesson.** Compare A with B on the same bench, in the same week, in changing order: A, B, B, A. Absolute numbers from two places are weak evidence for small differences.

## What software sees

- **Reading costs power.** A program that reads telemetry a thousand times per second keeps the chip awake. Idle power measured this way is too high. Use an outside instrument for idle.
- **Mark the time.** Set an output pin or write a time stamp when the workload starts and stops. Then the power curve can be matched with the program.
- **Units and scales.** Many power registers use steps such as 1/8 W, or a value that must be multiplied by another register. A result that is wrong by exactly 2 or 8 is probably a scale error.

## Check yourself

<div class="quiz">

**1.** Why are the sense wires of a shunt separate from the load wires?

- [ ] To halve the load current
- [ ] Otherwise the drop on the connections is measured too
- [ ] To protect the voltmeter

<details><summary>Answer</summary>

- [ ] The full current must pass through the shunt.
- [x] Almost no current flows in the sense wires.
- [ ] The voltage is only millivolts.

</details>

</div>

<div class="quiz">

**2.** A magnetic probe shows 0.3 A with no wire in it. What do you do?

- [ ] Subtract 0.3 A for the rest of the day
- [ ] Ignore it at high current
- [ ] Set it to zero, and check again at the end

<details><summary>Answer</summary>

- [ ] The zero drifts.
- [ ] First set it right. It costs seconds.
- [x] So you notice a drift during the measurement.

</details>

</div>

<div class="quiz">

**3.** In the frequency method, which quantity must be held constant besides the voltage?

- [ ] The junction temperature
- [ ] The total power
- [ ] The current

<details><summary>Answer</summary>

- [x] Otherwise leakage changes with the frequency.
- [ ] It must change. This is what you measure.
- [ ] It grows with the frequency.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** What power do you expect at 1.5 GHz with the junction held at 75 °C, and why is the free point lower?

- [ ] 14.8 W; it uses a lower voltage
- [ ] 12 W; it has less leakage
- [ ] 16 W; it has less leakage

<details><summary>Solution</summary>

- [ ] Voltage and clock are the same.
- [ ] This leaves out the 4 W of leakage at 75 °C.
- [x] At only 62 °C, leakage is 2.8 W instead of 4 W.

4 + 8 x 1.5 = **16 W**. The free point shows 14.8 W, because the chip was only at 62 °C. Its leakage is 2.8 W instead of 4 W. The dynamic part is 12 W in both cases.

</details>

</div>

<div class="quiz">

**2. Calculate.** At 0.80 V and a junction held at 60 °C, a chip uses 10.6 W at 1.0 GHz and 17.4 W at 1.8 GHz. Find the dynamic power per GHz, the constant part and $C_{\text{eff}}$.

- [ ] 10.6 W/GHz, 0 W, 16.6 nF
- [ ] 8.5 W/GHz, 2.1 W, 13.3 nF
- [ ] 8.5 W/GHz, 2.1 W, 10.6 nF

<details><summary>Solution</summary>

- [ ] A line through zero does not reach 17.4 W at 1.8 GHz.
- [x] (17.4 - 10.6) / 0.8, then 10.6 - 8.5, then 8.5 / 0.64.
- [ ] $C_{\text{eff}}$ needs the *square* of the voltage.

$$
\begin{aligned}
\text{slope} &= \frac{17.4 - 10.6}{1.8 - 1.0} = \res{8.5\ \text{W/GHz}} \\[4pt]
\text{constant} &= 10.6 - 8.5 \times 1.0 = \res{2.1\ \text{W}} \\[4pt]
C_{\text{eff}} &= \frac{8.5}{0.80^2} = \res{13.3\ \text{nF}}
\end{aligned}
$$

With only two points, you cannot see whether they really lie on a line. Measure a third one, and one with the clock stopped.

</details>

</div>

**3. Diagnose.** An outside instrument with known accuracy shows 1.00 A at idle and 25.0 A at full load. Telemetry shows 1.60 A and 25.6 A. Is this an offset or a gain error? What would you do, and which old results are now doubtful?

<details><summary>Solution</summary>

The difference is 0.6 A in both cases, so it is an **offset**. A gain error would grow with the current.

Correct it with a zero measurement if the design allows it, and repeat at another temperature, because offsets drift. At full load the error was 2.4 %, but at idle it was 60 %. So all old *idle* and sleep results from telemetry are doubtful.

</details>
