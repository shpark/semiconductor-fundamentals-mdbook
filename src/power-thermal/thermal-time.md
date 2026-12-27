# Heat takes time

**Question:** the workload jumps from idle to 20 W. How long does it take until the chip is hot?

## Warming up needs energy

A pot of water does not boil at once. The stove must first bring energy into it. The same is true for a chip and its heat sink.

**Thermal capacitance**, $C_{\text{th}}$, is the energy needed to warm a body by one kelvin, in joules per kelvin (J/K). It is the mass multiplied by a number for the material, the *specific heat*. Rounded values, in joules per gram and kelvin: copper 0.39, aluminium 0.90, silicon 0.70. For a heat sink with 52 g of copper, and a die of 10 x 10 x 0.7 mm (0.16 g):

$$
\begin{aligned}
\text{heat sink} &= 52 \times 0.39 \approx \res{20\ \text{J/K}} \\[4pt]
\text{die} &= 0.16 \times 0.70 \approx \res{0.1\ \text{J/K}}
\end{aligned}
$$

The heat sink can store about 200 times more energy per degree than the die. This will be important.

## The thermal RC

We have a resistance through which heat leaves, and a capacitance that stores it. This is the same pair as the resistor and capacitor of a slow logic edge ([from transistor to gate](../ch01-gates.md)). It has the same curve.

At the beginning, the chip is as cold as the air. No heat leaves, so all power goes into warming. The temperature rises fast. As it gets hotter, more heat leaves, and less remains for warming. The rise becomes slower and slower, until all power leaves: steady state.

The speed is given by the **time constant**, $\tau$ (tau). $R_{\text{th}}$ is the thermal resistance:

$$
\tau = R_{\text{th}} \times C_{\text{th}}
$$

For the example chip, this is 2.5 K/W x 20 J/K = 50 s.

After one $\tau$, 63.2 % of the change is done. After each further $\tau$, 63.2 % *of the rest* is done:

| Time | $1\,\tau$ | $2\,\tau$ | $3\,\tau$ | $4\,\tau$ | $5\,\tau$ |
|---|---|---|---|---|---|
| Part of the change that is done | 63.2 % | 86.5 % | 95.0 % | 98.2 % | 99.3 % |

For any time $t$ the part is $1 - e^{-t/\tau}$. You can solve most tasks with the table.

Two things are easy to miss:

- $\tau$ does not depend on the power. Twice the power gives twice the temperature rise, *in the same time*.
- Cooling has the same $\tau$, if $R_{\text{th}}$ stays the same. If the fan stops as well, $R_{\text{th}}$ grows, and so does $\tau$.

## Worked example: warm up and cool down

The example chip starts at 25 °C, the temperature of the air. At time 0 a constant 20 W begins. (We hold leakage constant here. The next chapter lets it change.) From the start to the final value, the change is 50 K. The final value is:

$$
25 + 20 \times 2.5 = \res{75\ \text{°C}}
$$

On the way there, with $\tau$ = 50 s:

| Time | Part done | Temperature |
|---|---|---|
| 50 s | 63.2 % | 25 + 0.632 x 50<br>= **56.6 °C** |
| 100 s | 86.5 % | 25 + 0.865 x 50<br>≈ **68.2 °C** |
| 250 s | 99.3 % | 25 + 0.993 x 50<br>= **74.7 °C** |

Now the power is switched off at 75 °C. After 50 s, 63.2 % of the way down is done: 75 - 31.6 = 43.4 °C.

A check at the very beginning: 20 W into 20 J/K give 1 K per second. The curve starts with exactly this slope. If the slope continued, it would reach the final value after one $\tau$.

## One time constant is not enough

Our single capacitance pretends that the die and the sink are one body. They are not. The die is tiny and warms up in a fraction of a second. A better model has **two stages**:

| Stage | $R$ | $C$ | $\tau$ | Step at 20 W |
|---|---|---|---|---|
| Die to sink | 0.5 K/W | 0.1 J/K | 0.05 s | 10 K |
| Sink to air | 2.0 K/W | 20 J/K | 40 s | 40 K |

<figure class="diagram" style="--min:582px">
<svg class="dia" viewBox="9 22 651 306" style="max-width:651px" role="img" aria-labelledby="th-step-t th-step-d" xmlns="http://www.w3.org/2000/svg">
<title id="th-step-t">Junction temperature after a step of 20 watts, with one and with two stages</title>
<desc id="th-step-d">Time from 0 to 200 seconds, temperature from 25 to 75 degrees. The one-stage curve starts at 25 and passes 56.6 at 50 seconds and 68.2 at 100 seconds. The two-stage curve jumps to 35 almost at once, then passes 63.5 at 50 seconds and 71.7 at 100 seconds. Both approach 75.</desc>
<path class="wave" fill="none" d="M 80 30 L 80 270 L 640 270"/>
<path class="axis" fill="none" d="M 80 270 L 80 275"/>
<text class="num" x="80" y="291" text-anchor="middle">0</text>
<path class="axis" fill="none" d="M 220 270 L 220 275"/>
<text class="num" x="220" y="291" text-anchor="middle">50</text>
<path class="axis" fill="none" d="M 360 270 L 360 275"/>
<text class="num" x="360" y="291" text-anchor="middle">100</text>
<path class="axis" fill="none" d="M 500 270 L 500 275"/>
<text class="num" x="500" y="291" text-anchor="middle">150</text>
<path class="axis" fill="none" d="M 640 270 L 640 275"/>
<text class="num" x="640" y="291" text-anchor="middle">200</text>
<path class="axis" fill="none" d="M 75 270 L 80 270"/>
<text class="num" x="70" y="275" text-anchor="end">25</text>
<path class="axis" fill="none" d="M 75 230 L 80 230"/>
<text class="num" x="70" y="235" text-anchor="end">35</text>
<path class="axis" fill="none" d="M 75 143.6 L 80 143.6"/>
<text class="num" x="70" y="148.6" text-anchor="end">56.6</text>
<path class="axis" fill="none" d="M 75 70 L 80 70"/>
<text class="num" x="70" y="75" text-anchor="end">75</text>
<text x="360" y="315" text-anchor="middle">Time after the start of the workload (s)</text>
<text x="28.4" y="150" text-anchor="middle" transform="rotate(-90 28.4 150)">Temperature (°C)</text>
<path class="guide" fill="none" d="M 80 70 L 640 70"/>
<path class="guide" fill="none" d="M 80 143.6 L 220 143.6 L 220 270"/>
<path class="wave" fill="none" d="M 80 270 L 85.6 262.2 L 91.2 254.6 L 96.8 247.4 L 102.4 240.4 L 108 233.7 L 113.6 227.3 L 119.2 221.2 L 124.8 215.2 L 130.4 209.5 L 136 204.1 L 141.6 198.8 L 147.2 193.8 L 152.8 188.9 L 158.4 184.2 L 164 179.8 L 169.6 175.5 L 175.2 171.3 L 180.8 167.4 L 186.4 163.5 L 192 159.9 L 197.6 156.3 L 203.2 153 L 208.8 149.7 L 214.4 146.6 L 220 143.6 L 225.6 140.7 L 231.2 137.9 L 236.8 135.3 L 242.4 132.7 L 248 130.2 L 253.6 127.9 L 259.2 125.6 L 264.8 123.4 L 270.4 121.3 L 276 119.3 L 281.6 117.4 L 287.2 115.5 L 292.8 113.7 L 298.4 112 L 304 110.4 L 309.6 108.8 L 315.2 107.3 L 320.8 105.8 L 326.4 104.4 L 332 103.1 L 337.6 101.8 L 343.2 100.5 L 348.8 99.3 L 354.4 98.2 L 360 97.1 L 365.6 96 L 371.2 95 L 376.8 94 L 382.4 93.1 L 388 92.2 L 393.6 91.3 L 399.2 90.5 L 404.8 89.7 L 410.4 88.9 L 416 88.1 L 421.6 87.4 L 427.2 86.7 L 432.8 86.1 L 438.4 85.5 L 444 84.9 L 449.6 84.3 L 455.2 83.7 L 460.8 83.2 L 466.4 82.7 L 472 82.2 L 477.6 81.7 L 483.2 81.2 L 488.8 80.8 L 494.4 80.4 L 500 80 L 505.6 79.6 L 511.2 79.2 L 516.8 78.8 L 522.4 78.5 L 528 78.2 L 533.6 77.8 L 539.2 77.5 L 544.8 77.2 L 550.4 76.9 L 556 76.7 L 561.6 76.4 L 567.2 76.2 L 572.8 75.9 L 578.4 75.7 L 584 75.5 L 589.6 75.3 L 595.2 75 L 600.8 74.8 L 606.4 74.7 L 612 74.5 L 617.6 74.3 L 623.2 74.1 L 628.8 74 L 634.4 73.8 L 640 73.7"/>
<path class="wave second" fill="none" d="M 80 270 L 80 230 L 85.6 222.2 L 91.2 214.8 L 96.8 207.7 L 102.4 201 L 108 194.6 L 113.6 188.5 L 119.2 182.8 L 124.8 177.3 L 130.4 172 L 136 167 L 141.6 162.3 L 147.2 157.8 L 152.8 153.5 L 158.4 149.5 L 164 145.6 L 169.6 141.9 L 175.2 138.4 L 180.8 135.1 L 186.4 131.9 L 192 128.9 L 197.6 126 L 203.2 123.3 L 208.8 120.7 L 214.4 118.2 L 220 115.8 L 225.6 113.6 L 231.2 111.5 L 236.8 109.5 L 242.4 107.5 L 248 105.7 L 253.6 104 L 259.2 102.3 L 264.8 100.7 L 270.4 99.2 L 276 97.8 L 281.6 96.4 L 287.2 95.2 L 292.8 93.9 L 298.4 92.8 L 304 91.7 L 309.6 90.6 L 315.2 89.6 L 320.8 88.6 L 326.4 87.7 L 332 86.9 L 337.6 86 L 343.2 85.3 L 348.8 84.5 L 354.4 83.8 L 360 83.1 L 365.6 82.5 L 371.2 81.9 L 376.8 81.3 L 382.4 80.8 L 388 80.2 L 393.6 79.7 L 399.2 79.3 L 404.8 78.8 L 410.4 78.4 L 416 78 L 421.6 77.6 L 427.2 77.2 L 432.8 76.9 L 438.4 76.5 L 444 76.2 L 449.6 75.9 L 455.2 75.6 L 460.8 75.3 L 466.4 75.1 L 472 74.8 L 477.6 74.6 L 483.2 74.4 L 488.8 74.2 L 494.4 74 L 500 73.8 L 505.6 73.6 L 511.2 73.4 L 516.8 73.2 L 522.4 73.1 L 528 72.9 L 533.6 72.8 L 539.2 72.7 L 544.8 72.5 L 550.4 72.4 L 556 72.3 L 561.6 72.2 L 567.2 72.1 L 572.8 72 L 578.4 71.9 L 584 71.8 L 589.6 71.7 L 595.2 71.6 L 600.8 71.5 L 606.4 71.5 L 612 71.4 L 617.6 71.3 L 623.2 71.3 L 628.8 71.2 L 634.4 71.1 L 640 71.1"/>
<text class="lab" x="200" y="108" text-anchor="end">two stages</text>
<text class="lab" x="300" y="140" text-anchor="start">one stage</text>
</svg>
<figcaption>Solid: one stage with tau = 50 s. Dashed: two stages with 0.05 s and 40 s. The final values are equal. At the beginning the curves are far apart.</figcaption>
</figure>

After 1 second, one stage says 26.0 °C and two stages say about 36 °C. If you need the temperature after a minute, both are useful. If you must protect the chip from a short burst, only the second one warns you.

### A short burst

The chip is in steady state. For 10 ms, an *extra* 60 W is switched on. The sink cannot react in this time. Only the first stage counts. We need its final rise, and the part of it that is done after 10 ms:

$$
\begin{aligned}
\text{final rise} &= 60 \times 0.5 = 30\ \text{K} \\[4pt]
\text{part done} &= 1 - e^{-0.010/0.05} = 18\ \% \\[4pt]
\text{rise after 10 ms} &= 0.18 \times 30 = \res{5.4\ \text{K}}
\end{aligned}
$$

The averaged temperature hardly changes, but the junction is 5.4 K hotter for a moment. A log with one value per second would probably not show it.

Data sheets express this with a curve of **transient thermal impedance**, $Z_{\text{th}}$: the temperature rise per watt after a pulse of a given length. For long pulses it reaches $R_{\text{th}}$.

## Official term or teaching label?

- **Common in industry:** thermal capacitance (also *heat capacity*), thermal time constant, transient thermal impedance $Z_{\text{th}}$, RC network, steady state.
- **Two standard ways to draw several stages:** a *Cauer* network follows the real layers. A *Foster* network is a list of independent RC pairs that gives the same curve at the junction, but its inner points are not real places.
- **Assumptions:** all values, one direction of heat flow, resistances that do not change with temperature. "One stage" and "two stages" are *teaching labels*.

## Silicon validation case

*This case is invented.*

**Symptom.** A thermal test runs each workload for 30 seconds and reports the last temperature. All workloads stay below 70 °C. In the customer's system, the same workload reaches 85 °C.

**Competing explanations.**

| Explanation | It predicts |
|---|---|
| The test ended before steady state | Temperature still rising at 30 s |
| Worse cooling at the customer | Higher $(T_{\text{J}} - T_{\text{A}}) / P$ *in steady state* |
| Other workload | Different power |

**Next measurement.** Look at the complete curve of the test, not only at the last value. At 20 s it shows 61 °C, at 30 s 66 °C. It is still rising by half a kelvin per second.

**Result.** The same test with 10 minutes ends at 84 °C in the laboratory. This agrees well with the customer's 85 °C.

**Rule for the test plan.** Wait at least five time constants, *or* until the temperature changes by less than a stated amount, for example 0.2 K in one minute. The time constant must be measured with the cooler that is really used.

## What software sees

- **Fast and slow limits.** A sudden jump of some kelvin within milliseconds is normal. A control loop that reads once per second cannot see it.
- **The past counts.** The temperature now depends on the workload of the last minutes. For equal tests, start from an equal state.
- **Boost.** Many products allow more power for a short time, because the sink is still cold. This uses thermal capacitance like a small battery. When it is "full", the speed drops, although nothing is broken.

## Check yourself

<div class="quiz">

**1.** The power is doubled. What happens to the final temperature rise and to the time constant?

- [ ] Both double
- [ ] The rise doubles, the time constant stays
- [ ] The rise doubles, the time constant halves

<details><summary>Answer</summary>

- [ ] The time constant contains only resistance and capacitance.
- [x] The curve has the same shape and twice the height.
- [ ] It is steeper, but it also has further to go.

</details>

</div>

<div class="quiz">

**2.** A heat sink with the same resistance but twice the mass is mounted. What changes?

- [ ] The final temperature falls
- [ ] Nothing
- [ ] The time constant doubles

<details><summary>Answer</summary>

- [ ] It depends on the resistance alone.
- [ ] More mass takes longer to warm up.
- [x] The final temperature stays.

</details>

</div>

<div class="quiz">

**3.** Why is the die much faster than the sink?

- [ ] Its mass is far smaller
- [ ] Its power is higher
- [ ] Silicon conducts heat better than metal

<details><summary>Answer</summary>

- [x] So its thermal capacitance is too.
- [ ] The same heat flows through both.
- [ ] Copper conducts better.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** At which time does each curve reach 65 °C, roughly? How many degrees apart are they at 50 s?

- [ ] 55 s and 80 s; 7 K
- [ ] 80 s and 55 s; 7 K
- [ ] 50 s and 40 s; 10 K

<details><summary>Solution</summary>

- [ ] The dashed curve starts with a quick step, so it arrives first.
- [x] At 50 s they show 56.6 and 63.5 °C.
- [ ] These are the time constants, where only 63 % is done.

65 °C is 80 % of the way from 25 to 75 °C. The solid curve reaches it at about **80 s**: $1 - e^{-80/50} = 0.80$. The dashed curve reaches it at about **55 s**: it must do 30 of its 40 slow kelvins, and $1 - e^{-55/40} = 0.75$.

At 50 s they show 56.6 and 63.5 °C, so they are about **7 K** apart.

</details>

</div>

<div class="quiz">

**2. Calculate.** A chip is at 30 °C in air of 30 °C. A constant 12 W begins. After 40 s it is at 49 °C, and after a very long time at 60 °C. Find $R_{\text{th}}$, $\tau$ and $C_{\text{th}}$.

- [ ] 2.5 K/W, 40 s, 100 J/K
- [ ] 5 K/W, 40 s, 8 J/K
- [ ] 2.5 K/W, 40 s, 16 J/K

<details><summary>Solution</summary>

- [ ] The capacitance is $\tau$ *divided* by $R_{\text{th}}$.
- [ ] The rise counts from the air: 60 - 30.
- [x] After 40 s, 19 of 30 K are done: 63 %.

$$
R_{\text{th}} = \frac{60 - 30}{12} = \res{2.5\ \text{K/W}}
$$

The part done at 40 s is 19 / 30 = 63 %, so $\tau$ = 40 s.

$$
C_{\text{th}} = \frac{\tau}{R_{\text{th}}} = \frac{40}{2.5} = \res{16\ \text{J/K}}
$$

Three numbers from one curve. This is a common way to characterize a cooler. It works well when one stage dominates.

</details>

</div>

**3. Diagnose.** A log with one value per second shows a flat 88 °C. But the hardware sets a "105 °C reached" bit about twice per minute. The workload has bursts of 20 ms. Is the bit wrong?

<details><summary>Solution</summary>

Not necessarily. A burst can heat the die for some tens of milliseconds. The slow log misses it or shows an average. From 88 to 105 °C are 17 K. With the first stage of our example, 20 ms gives $1 - e^{-0.4}$ = 33 % of its final rise, so the burst would need 17 / (0.33 x 0.5) = about 103 W extra. This is a lot, so also look for a hotspot with a higher local resistance, or a sensor fault.

Next: make a fast record around the event. Compare the time of the bit with the start of the bursts. If the bit also appears without bursts, suspect the sensor or its threshold.

</details>
