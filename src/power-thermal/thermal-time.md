# Heat takes time

**Question:** the workload jumps from idle to 20 W. How long does it take until the chip is hot?

## Warming up needs energy

A pot of water does not boil at once. The stove must first bring energy into it. The same is true for a chip and its heat sink.

**Thermal capacitance**, $C_{\text{th}}$, is the energy needed to warm a body by one kelvin, in joules per kelvin (J/K). It is the mass multiplied by a number for the material, the *specific heat*. Rounded values, in joules per gram and kelvin: copper 0.39, aluminium 0.90, silicon 0.70.

```text
52 g of copper:             52 x 0.39    =  about 20 J/K
die of 10 x 10 x 0.7 mm:    0.16 g x 0.70  =  about 0.1 J/K
```

The heat sink can store 200 times more energy per degree than the die. This will be important.

## The thermal RC

We have a resistance through which heat leaves, and a capacitance that stores it. This is the same pair as the resistor and capacitor of a slow logic edge ([from transistor to gate](../ch01-gates.md)). It has the same curve.

At the beginning, the chip is as cold as the air. No heat leaves, so all power goes into warming. The temperature rises fast. As it gets hotter, more heat leaves, and less remains for warming. The rise becomes slower and slower, until all power leaves: steady state.

The speed is given by the **time constant**, written with the Greek letter tau, $\tau$. $R_{\text{th}}$ is the thermal resistance:

$$
\tau = R_{\text{th}} \times C_{\text{th}}
$$

For the example chip, this is 2.5 K/W x 20 J/K = 50 s.

After one $\tau$, 63.2 % of the change is done. After each further $\tau$, 63.2 % *of the rest* is done:

| Time | $1\,\tau$ | $2\,\tau$ | $3\,\tau$ | $4\,\tau$ | $5\,\tau$ |
|---|---|---|---|---|---|
| Part of the change that is done | 63.2 % | 86.5 % | 95.0 % | 98.2 % | 99.3 % |

For any time $t$ the part is $1 - e^{-t/\tau}$. The number $e$ is about 2.718, and most calculators have a key $e^x$. You can solve most tasks with the table.

Two things are easy to miss:

- $\tau$ does not depend on the power. Twice the power gives twice the temperature rise, *in the same time*.
- Cooling has the same $\tau$, if $R_{\text{th}}$ stays the same. If the fan stops as well, $R_{\text{th}}$ grows, and so does $\tau$.

## Worked example: warm up and cool down

The example chip starts at 25 °C, the temperature of the air. At time 0 a constant 20 W begins. (We hold leakage constant here. The next chapter lets it change.)

```text
final value:      25 + 20 x 2.5        =  75 °C      change: 50 K
after 50 s:       25 + 0.632 x 50      =  56.6 °C
after 100 s:      25 + 0.865 x 50      =  68.2 °C
after 250 s:      25 + 0.993 x 50      =  74.7 °C
```

Now the power is switched off at 75 °C. After 50 s, 63.2 % of the way down is done: 75 - 31.6 = 43.4 °C.

A check at the very beginning: 20 W into 20 J/K give 1 K per second. The curve starts with exactly this slope. If the slope continued, it would reach the final value after one $\tau$.

## One time constant is not enough

Our single capacitance pretends that the die and the sink are one body. They are not. The die is tiny and warms up in a fraction of a second. A better model has **two stages**:

| Stage | $R$ | $C$ | $\tau$ | Step at 20 W |
|---|---|---|---|---|
| Die to sink | 0.5 K/W | 0.1 J/K | 0.05 s | 10 K |
| Sink to air | 2.0 K/W | 20 J/K | 40 s | 40 K |

<figure class="diagram" style="--min:600px">
<svg class="dia" viewBox="0 0 700 330" style="max-width:700px" role="img" aria-labelledby="th-step-t th-step-d" xmlns="http://www.w3.org/2000/svg">
<title id="th-step-t">Junction temperature after a step of 20 watts, with one and with two stages</title>
<desc id="th-step-d">Time from 0 to 200 seconds, temperature from 25 to 75 degrees. The one-stage curve starts at 25 and passes 56.6 at 50 seconds and 68.2 at 100 seconds. The two-stage curve jumps to 35 almost at once, then passes 63.5 at 50 seconds and 71.7 at 100 seconds. Both approach 75.</desc>
<path class="axis" fill="none" d="M 80 270 L 640 270 M 80 270 L 80 30"/>
<path class="guide" fill="none" d="M 80 70 L 640 70 M 220 30 L 220 270 M 80 143.6 L 220 143.6"/>
<polyline class="wave" points="80,270 94,251 108,233.6 122,218.2 150,191.3 185,164.5 220,143.6 255,127.3 290,114.6 360,97.2 430,86.8 500,80 570,76.2 640,73.6"/>
<polyline class="wave" style="stroke-dasharray:9 5" points="80,270 80,230 94,211.2 108,194.8 122,180 150,155.6 185,132.7 220,115.8 255,103.4 290,94.4 360,83.2 430,77.2 500,73.6 570,72 640,71.2"/>
<text class="num" x="72" y="274" text-anchor="end">25 °C</text>
<text class="num" x="72" y="234" text-anchor="end">35 °C</text>
<text class="num" x="72" y="74" text-anchor="end">75 °C</text>
<text class="num" x="72" y="148" text-anchor="end">56.6 °C</text>
<text class="num" x="80" y="290" text-anchor="middle">0</text>
<text class="num" x="220" y="290" text-anchor="middle">50</text>
<text class="num" x="360" y="290" text-anchor="middle">100</text>
<text class="num" x="500" y="290" text-anchor="middle">150</text>
<text class="num" x="640" y="290" text-anchor="middle">200 s</text>
<text x="360" y="316" text-anchor="middle">time after the start of the workload</text>
<text class="num" x="200" y="112" text-anchor="end">two stages</text>
<text class="num" x="300" y="138">one stage</text>
</svg>
<figcaption>Solid: one stage with tau = 50 s. Dashed: two stages with 0.05 s and 40 s. The final values are equal. At the beginning the curves are far apart.</figcaption>
</figure>

After 1 second, one stage says 26.0 °C and two stages say about 36 °C. If you need the temperature after a minute, both are useful. If you must protect the chip from a short burst, only the second one warns you.

### A short burst

The chip is in steady state. For 10 ms, an *extra* 60 W is switched on. The sink cannot react in this time. Only the first stage counts:

```text
final rise of this stage:    60 x 0.5              =  30 K
part done after 10 ms:       1 - e^(-0.010/0.05)   =  18 %
rise after 10 ms:            0.18 x 30             =  5.4 K
```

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

1. The power is doubled. What happens to the final temperature rise and to the time constant?
2. A heat sink with the same resistance but twice the mass is mounted. What changes?
3. Why is the die much faster than the sink?

<details><summary>Answer</summary>

1. The rise doubles. The time constant stays.
2. The final temperature stays. The time constant doubles.
3. Its mass, and therefore its thermal capacitance, is far smaller. Its resistance to the sink is also small.

</details>

## Exercises

**1. Read the figure.** At which time does each curve reach 65 °C, roughly? How many degrees apart are they at 50 s?

<details><summary>Solution</summary>

65 °C is 80 % of the way from 25 to 75 °C. The solid curve reaches it at about **80 s**: $1 - e^{-80/50} = 0.80$. The dashed curve reaches it at about **55 s**: it must do 30 of its 40 slow kelvins, and $1 - e^{-55/40} = 0.75$.

At 50 s they show 56.6 and 63.5 °C, so they are about **7 K** apart.

</details>

**2. Calculate.** A chip is at 30 °C in air of 30 °C. A constant 12 W begins. After 40 s it is at 49 °C, and after a very long time at 60 °C. Find $R_{\text{th}}$, $\tau$ and $C_{\text{th}}$.

<details><summary>Solution</summary>

$$
R_{\text{th}} = \frac{60 - 30}{12} = 2.5\ \text{K/W}
$$

The part done at 40 s is 19 / 30 = 63 %, so $\tau$ = 40 s.

$$
C_{\text{th}} = \frac{\tau}{R_{\text{th}}} = \frac{40}{2.5} = 16\ \text{J/K}
$$

Three numbers from one curve. This is a common way to characterize a cooler. It works well when one stage dominates.

</details>

**3. Diagnose.** A log with one value per second shows a flat 88 °C. But the hardware sets a "105 °C reached" bit about twice per minute. The workload has bursts of 20 ms. Is the bit wrong?

<details><summary>Solution</summary>

Not necessarily. A burst can heat the die for some tens of milliseconds. The slow log misses it or shows an average. From 88 to 105 °C are 17 K. With the first stage of our example, 20 ms gives $1 - e^{-0.4}$ = 33 % of its final rise, so the burst would need 17 / (0.33 x 0.5) = about 103 W extra. This is a lot, so also look for a hotspot with a higher local resistance, or a sensor fault.

Next: make a fast record around the event. Compare the time of the bit with the start of the bursts. If the bit also appears without bursts, suspect the sensor or its threshold.

</details>
