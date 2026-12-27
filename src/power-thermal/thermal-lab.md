# Experiment: power and temperature over time

**Question:** can you predict the curve before the page draws it?

**[Open the experiment](../experiment/thermal.html)**

It is one page that runs in your browser and needs no internet connection. If you prefer paper, tasks 1 to 4 can be solved without it, except for the exact curves.

## What the page does

You choose the workload, supply voltage, clock, air temperature and cooling. The page calculates power and junction temperature in small time steps and draws both against time.

<figure class="diagram" style="--min:591px">
<svg class="dia" viewBox="28 14 661 192" style="max-width:661px" role="img" aria-labelledby="tl-loop-t tl-loop-d" xmlns="http://www.w3.org/2000/svg">
<title id="tl-loop-t">The loop that the experiment calculates</title>
<desc id="tl-loop-d">Three boxes in a row: power, thermal RC and junction temperature. Workload, voltage and clock enter the power box. Air temperature and cooling enter the thermal box. An arrow returns from the junction temperature to the power box and is labelled leakage.</desc>
<rect class="wave" x="50" y="80" width="150" height="50"/>
<text x="125" y="110" text-anchor="middle">Power</text>
<rect class="wave" x="290" y="80" width="150" height="50"/>
<text x="365" y="110" text-anchor="middle">Thermal RC</text>
<rect class="wave" x="530" y="80" width="150" height="50"/>
<text x="605" y="110" text-anchor="middle">Junction</text>
<path class="wave" fill="none" d="M 200 105 L 284 105"/>
<path class="dot" d="M290 105 L281 108.8 L281 101.2 Z"/>
<path class="wave" fill="none" d="M 440 105 L 524 105"/>
<path class="dot" d="M530 105 L521 108.8 L521 101.2 Z"/>
<path class="wave" fill="none" d="M 125 44 L 125 74"/>
<path class="dot" d="M125 80 L121.2 71 L128.8 71 Z"/>
<path class="wave" fill="none" d="M 365 44 L 365 74"/>
<path class="dot" d="M365 80 L361.2 71 L368.8 71 Z"/>
<path class="wave second" fill="none" d="M 605 130 L 605 172 L 125 172 L 125 136"/>
<path class="dot" d="M125 130 L128.8 139 L121.2 139 Z"/>
<text x="125" y="34" text-anchor="middle">workload, voltage, clock</text>
<text x="365" y="34" text-anchor="middle">air, cooling</text>
<text x="365" y="193" text-anchor="middle">leakage grows with temperature</text>
</svg>
<figcaption>The dashed arrow closes the loop. If you set leakage to "fixed", you cut it. Then the power stays constant, and the simple rules for one RC are exact.</figcaption>
</figure>

**All parameters are invented.** Start values: workload 100 %, 0.80 V, 2.0 GHz, air 25 °C, 2.50 K/W, 20 J/K. The chip starts at air temperature.

The page checks itself in three ways:

- **Steady state:** when the run is long enough, the power produced and the heat removed must be equal. "Not equal yet" is not a fault. Choose 10 minutes.
- **One time constant:** with constant power, 63.2 % of the rise must be done after one time constant, $\tau$.
- **Self-test:** the last line of the page compares the model with 14 cases that were calculated by hand.

If one of them reports a problem, do not trust the page.

## Tasks

**Predict first. Write down your answer, and only then move a control.** Press "Reset values" before each task.

**1. Check the model.** Calculate the steady state for the start values with *fixed* leakage, and the temperature after 50 s. Then set leakage to "fixed" and compare. After that, set it back to "grows with temperature". Why is the curve now slower, although it has the same end?

<details><summary>Solution</summary>

$$
\begin{aligned}
\text{power} &= 16 + 4 = 20\ \text{W} \\[4pt]
\text{steady state} &= 25 + 2.5 \times 20 = \res{75\ \text{°C}} \\[4pt]
\tau &= 2.5 \times 20 = 50\ \text{s} \\[4pt]
\text{after 50 s} &= 25 + 0.632 \times 50 = \res{56.6\ \text{°C}}
\end{aligned}
$$

With real leakage, the cold chip uses only 17 W at the beginning. The last watts come only when it is hot. So it warms up more slowly and reaches the same 75 °C later.

</details>

**2. Half the clock.** Predict the steady state for 1.0 GHz. Is the temperature *rise* half as large?

<details><summary>Solution</summary>

Try 50 °C: dynamic power 8 W, leakage 2 W, together 10 W. 25 + 2.5 x 10 = **50 °C**. This fits.

The rise falls from 50 to 25 K, which is exactly half. But this is a coincidence of the numbers. Dynamic power halved, and leakage halved only because the chip is 25 K cooler. Test it with 1.5 GHz: the page shows about 62 °C, a rise of 37 K.

</details>

**3. Voltage or clock?** You must reduce the dynamic power from 16 W to about 10 W. Compare 0.80 V at 1.25 GHz with 0.63 V at 2.0 GHz. Which one ends cooler? What does the page not tell you?

<details><summary>Solution</summary>

$$
\begin{aligned}
\text{power, 0.80 V} &= 12.5 \times 0.64 \times 1.25 = \res{10.0\ \text{W}} \\[4pt]
\text{power, 0.63 V} &= 12.5 \times 0.3969 \times 2.0 = \res{9.9\ \text{W}}
\end{aligned}
$$

The dynamic power is almost equal, but the lower voltage also cuts leakage: $(0.63 / 0.80)^3$ = 0.49. So **0.63 V** ends cooler. (The page has clock steps of 0.1 GHz. Use 1.2 and 1.3 GHz, and look at the values between them.)

The page does not say whether the chip still calculates correctly at 0.63 V and 2.0 GHz. This is a timing question, and the answer may well be no.

</details>

**4. Block the fan slowly.** Set 10 minutes. Increase the resistance from 2.50 to 3.00 and on to 3.25 K/W. Write down the steady state each time. What happens between 3.00 and 3.25?

<details><summary>Solution</summary>

| Resistance | Steady state |
|---|---|
| 2.50 K/W | 75.0 °C |
| 2.75 K/W | about 82.5 °C |
| 3.00 K/W | about 92.5 °C |
| 3.25 K/W | none |

Each step is larger than the one before, and then the solution disappears: thermal runaway. At 3.25 K/W the curve still climbs slowly when the 10 minutes end, and it has not reached the shutdown yet. A test of this length would call it "almost stable". It is not: the page says that there is no steady state.

</details>

**5. Use a guard.** Set 4.00 K/W and 10 minutes. Compare three runs: no guard, throttling on, and a power cap of 16 W. Which one keeps a constant temperature? Keep a curve with the button to compare.

<details><summary>Solution</summary>

- **No guard:** the junction reaches 125 °C, and the protection switches the chip off.
- **Throttling:** the temperature swings between 95 and 85 °C.
- **Cap of 16 W:** the total power is constant, so the end is 25 + 4 x 16 = **89 °C**, without swinging.

The cap works here because someone chose 16 W for *this* cooler and air. In a hot room, at 45 °C, the same cap would end at 109 °C. It watches power, not temperature. Real systems use both.

</details>

**6. See the die jump.** Set leakage to "fixed" and the time to 10 seconds. Keep the curve. Then choose two stages. Estimate both at 1 second, halfway to the first time mark.

<details><summary>Solution</summary>

One stage: about 26 °C. Two stages: about 36 °C. The die warms by about 10 K (20 W x 0.5 K/W) in a fraction of a second, long before the heat sink moves. If a guard reads the temperature only once per second, this jump has happened before the first look.

</details>

**7. Diagnose from a curve.** Someone sends you a curve: 25 °C at the start, 75 °C at the end, but 56.6 °C is reached only after 100 s instead of 50 s. The power is constant 20 W. What is different, and what is not? Find it with one control. Then name two changes of the hardware that could cause it.

<details><summary>Solution</summary>

The final temperature is the same, so the thermal *resistance* is still 2.5 K/W. The time constant is 100 s, so the *effective* heat capacity in this one-stage model is 100 / 2.5 = **40 J/K**, twice the start value. Set the heat capacity to 40, fixed leakage and 10 minutes, and you get the same curve.

The curve does not say *which* part stores the heat. A heavier heat sink is one explanation. Another is a metal plate or frame that warms up together with the old sink, while the total resistance stays the same. To decide, look at the hardware, or measure the temperature at several places during the warm-up.

</details>

## Check yourself

<div class="quiz">

**1.** Which control changes only the time and not the steady state?

- [ ] The resistance
- [ ] The heat capacity
- [ ] The cap

<details><summary>Answer</summary>

- [ ] It changes the final temperature too.
- [x] It decides how long the way takes, not where it ends.
- [ ] It limits the power, and so the final temperature.

</details>

</div>

<div class="quiz">

**2.** Why does the 63.2 % check need fixed leakage?

- [ ] The rule is exact only for constant power
- [ ] Leakage changes the heat capacity
- [ ] Without it there is no steady state

<details><summary>Answer</summary>

- [x] With real leakage the power grows during the warm-up.
- [ ] It changes the power.
- [ ] There usually is one, a little higher.

</details>

</div>

<div class="quiz">

**3.** The page shows a steady state of 118 °C. Is the design acceptable?

- [ ] Yes, there is a balance
- [ ] No, above 100 °C every chip fails
- [ ] The page cannot say

<details><summary>Answer</summary>

- [ ] A balance can lie far above the limit of the chip.
- [ ] Limits differ from product to product.
- [x] Compare with the maximum junction temperature, and add reserves for sensor, hotspot and hotter air.

</details>

</div>

## Limits of the model

One die temperature, no hotspot, no sensor error, constant resistances, no radiation, no regulator losses, and any voltage with any clock. "Two stages" is still a strong simplification: real packages have many layers. The page teaches how the quantities act on each other. It does not predict a product.
