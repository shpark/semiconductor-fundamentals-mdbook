# Throttling, power capping and protection

**Question:** the chip becomes too hot, or takes too much power. Who reacts, how fast, and what if this reaction fails?

## Three guards with different jobs

People often say "it throttled" for every kind of slowdown. But there are three different mechanisms. They watch different things and must not be mixed up.

| | Thermal throttling | Power capping | Protection |
|---|---|---|---|
| Watches | Temperature | Power or current | Temperature, current or voltage at a dangerous limit |
| Reaction | Lower clock, lower voltage, pauses | The same means | Fast stop or power off |
| Goal | Stay below the temperature limit | Stay in a budget of the supply, the rack or the battery | Prevent damage |
| Is it normal? | Yes, in a hot place | Yes, in a planned system | No. Something has failed |
| Can software be involved? | Yes | Yes | It must work *without* software |

**Thermal throttling** lets the chip continue its work, but more slowly.

**Power capping** holds the average power below a chosen value, even if the chip is cool. The averaging time is part of the rule. "20 W over 1 second" allows 40 W for a tenth of a second. Another, faster guard may limit the current within microseconds, to protect the regulator.

**Protection**, often called thermal shutdown or *thermal trip*, is the last line. A simple circuit compares the temperature with a fixed limit and switches off. It does not ask the firmware, because the firmware may be the thing that hangs.

## A guard needs two thresholds

Suppose that throttling starts at 95 °C and ends at 95 °C. At this temperature the clock would jump up and down all the time. So we use two values: slow down at 95 °C, and return to full speed only below 85 °C. The gap is called **hysteresis**.

Take the example chip with a weak fan. The total resistance is 4 K/W, and $\tau$ is 4 x 20 = 80 s. To keep the calculation short, leakage is held at 6 W. For each clock, the formula gives the power, and the temperature at which the chip would end:

| Clock | Power | End temperature |
|---|---|---|
| Full speed, 2 GHz | 16 + 6<br>= 22 W | 25 + 4 x 22<br>= **113 °C** |
| Throttled, 1 GHz | 8 + 6<br>= 14 W | 25 + 4 x 14<br>= **81 °C** |

One end is above 95 °C, the other below 85 °C. So the chip swings between them for ever.

The time for a part of an exponential curve is

$$
t = \tau \times \ln\frac{\text{distance at the start}}{\text{distance at the end}}
$$

where both distances are measured from the final value. The final values here are 113 °C and 81 °C:

| Way | Start | End | Time |
|---|---|---|---|
| Warm up, 85 to 95 °C | 113 - 85<br>= 28 K | 113 - 95<br>= 18 K | 80 x ln(28 / 18)<br>= **35 s** |
| Cool down, 95 to 85 °C | 95 - 81<br>= 14 K | 85 - 81<br>= 4 K | 80 x ln(14 / 4)<br>= **100 s** |

<figure class="diagram" style="--min:582px">
<svg class="dia" viewBox="24 32 650 276" style="max-width:650px" role="img" aria-labelledby="tc-saw-t tc-saw-d" xmlns="http://www.w3.org/2000/svg">
<title id="tc-saw-t">Temperature with throttling between 95 and 85 degrees</title>
<desc id="tc-saw-d">Temperature against time from 0 to 271 seconds. It rises from 85 to 95 degrees in 35 seconds at 2 gigahertz, falls back to 85 degrees in 100 seconds at 1 gigahertz, and repeats. A dashed level line at 90 degrees shows a power cap with a steady clock of 1.28 gigahertz.</desc>
<path class="grid" fill="none" d="M 80 220 L 600 220"/>
<path class="grid" fill="none" d="M 80 150 L 600 150"/>
<path class="grid" fill="none" d="M 80 80 L 600 80"/>
<path class="wave" fill="none" d="M 80 40 L 80 250 L 600 250"/>
<path class="axis" fill="none" d="M 80 250 L 80 255"/>
<text class="num" x="80" y="271" text-anchor="middle">0</text>
<path class="axis" fill="none" d="M 143.5 250 L 143.5 255"/>
<text class="num" x="143.5" y="271" text-anchor="middle">35</text>
<path class="axis" fill="none" d="M 323.9 250 L 323.9 255"/>
<text class="num" x="323.9" y="271" text-anchor="middle">136</text>
<path class="axis" fill="none" d="M 387.4 250 L 387.4 255"/>
<text class="num" x="387.4" y="271" text-anchor="middle">171</text>
<path class="axis" fill="none" d="M 567.8 250 L 567.8 255"/>
<text class="num" x="567.8" y="271" text-anchor="middle">271</text>
<path class="axis" fill="none" d="M 75 220 L 80 220"/>
<text class="num" x="70" y="225" text-anchor="end">85</text>
<path class="axis" fill="none" d="M 75 150 L 80 150"/>
<text class="num" x="70" y="155" text-anchor="end">90</text>
<path class="axis" fill="none" d="M 75 80 L 80 80"/>
<text class="num" x="70" y="85" text-anchor="end">95</text>
<text x="340" y="295" text-anchor="middle">Time (s)</text>
<text x="43.2" y="145" text-anchor="middle" transform="rotate(-90 43.2 145)">Temperature (°C)</text>
<path class="wave" d="M 80 220 C 86 204.7 92 188.4 98 174 C 104 159.6 110 145.8 116 133.3 C 125.2 114.2 134.3 97.8 143.5 80"/>
<path class="wave" d="M 143.5 80 C 155.5 94.5 167.5 110.8 179.5 123.4 C 191.5 136 203.5 147.2 215.5 157.1 C 227.5 167 239.5 175.8 251.5 183.5 C 263.5 191.2 275.5 197.9 287.5 203.9 C 299.6 209.9 311.8 214.6 323.9 220"/>
<path class="wave" d="M 323.9 220 C 329.9 204.7 335.9 188.4 341.9 174 C 347.9 159.6 353.9 145.8 359.9 133.3 C 369.1 114.2 378.2 97.8 387.4 80"/>
<path class="wave" d="M 387.4 80 C 399.4 94.5 411.4 110.8 423.4 123.4 C 435.4 136 447.4 147.2 459.4 157.1 C 471.4 167 483.4 175.8 495.4 183.5 C 507.4 191.2 519.4 197.9 531.4 203.9 C 543.5 209.9 555.7 214.6 567.8 220"/>
<path class="wave second" fill="none" d="M 80 150 L 600 150"/>
<text x="112" y="64" text-anchor="middle">2 GHz</text>
<text x="236" y="64" text-anchor="middle">1 GHz</text>
<text x="355" y="64" text-anchor="middle">2 GHz</text>
<text x="480" y="64" text-anchor="middle">1 GHz</text>
<text x="606" y="155" text-anchor="start">1.28 GHz</text>
</svg>
<figcaption>Solid: throttling with two thresholds. Dashed: a power cap that holds 90 °C with a constant clock. All values are invented.</figcaption>
</figure>

### Compare with a power cap

The average clock of the swinging chip is

$$
\begin{aligned}
&\frac{35.3\ \text{s} \times 2\ \text{GHz} + 100.2\ \text{s} \times 1\ \text{GHz}}{135.5\ \text{s}}\\
&\quad = \res{1.26\ \text{GHz}}
\end{aligned}
$$

Now use a cap that holds the chip at 90 °C instead. The power may be (90 - 25) / 4 = 16.25 W. Without 6 W of leakage, 10.25 W remain for switching. The chip needs 8 W per GHz, so the clock is 10.25 / 8 = **1.28 GHz**.

The average speed is almost the same. But the second chip has a *constant* speed, and its temperature does not swing. If each answer must come at a predictable time, this is much better. If the voltage is lowered together with the clock, both ways can become faster.

## How far below the limit must we react?

The limit applies to the hottest transistor. The guard sees only a sensor. Between them are several gaps. The sensor may read 2 K too low. The hotspot may be 6 K hotter than the sensor's place. The temperature may rise by 2 K more before the reaction takes effect. So throttling must start at this reading, or lower:

$$
\begin{blocks}
\text{threshold} &= \term{105}{junction limit} - \term{2}{sensor error} - \term{6}{hotspot} - \term{2}{further rise} = \res{95\ \text{°C}}
\end{blocks}
$$

Every kelvin of uncertainty costs performance. So a better calibrated sensor is not a luxury. It allows a higher threshold with the same safety.

Protection has its own, higher threshold. It must be above the normal range of throttling, and low enough that the die is not damaged. If both are too close together, a short overshoot switches the product off although throttling was about to help.

## Official term or teaching label?

- **Common in industry:** throttling, thermal trip, thermal shutdown, power cap or power limit, hysteresis, overcurrent protection.
- **Differs between products:** the names of limits and their averaging times, which events are reported as "throttling", and whether a trip needs a full power cycle afterwards.
- **Teaching label:** "guard". The word is only a common name for the three mechanisms here.
- **Assumptions:** constant leakage of 6 W in the swing example, one thermal stage, and an instant reaction.

## Silicon validation case

*This case is invented.*

**Symptom.** A benchmark is 30 % slower on one of two equal systems. The log of the slow system shows 71 °C, far below the 95 °C threshold. "So it cannot be throttling", says the report.

**Competing explanations.**

| Explanation | It predicts |
|---|---|
| Thermal throttling through another sensor | A thermal status bit; another sensor is hot |
| Power cap set lower | Power flat at one value; clock changes with the workload |
| Regulator limit | A signal or bit from the regulator; the regulator is hot |
| Lower clock table | Constant low clock even at light workload |

**Next measurement.** Record clock, power and *all* limit bits during the run. The power of the slow system is flat at 15.0 W, while the fast one moves between 17 and 21 W.

**Result.** A flat line at a round number looks like a cap. The setting is 15 W, left by an earlier test. After setting it back, both systems are equal.

**Lesson.** The conclusion "no thermal throttling" was right. The conclusion "so nothing limits the chip" was wrong.

## Testing the guards

A protection that was never tested is only a hope. Test each guard separately, on parts that you can afford to lose, with an independent way to switch off:

1. **Reaction:** lower the *threshold* to a safe temperature instead of heating the chip to the real limit. Does it act? Does it return with the hysteresis?
2. **Real path:** on a few parts, heat to the real threshold in a controlled way. This also checks the sensor.
3. **Without software:** stop the firmware on purpose. The protection must still work.
4. **Speed:** apply the steepest power step. How far does the temperature overshoot?

## What software sees

- **"Reason" bits.** Good hardware reports *why* the clock was reduced. Read them before you guess. Note if a bit shows the present state or remembers an event.
- **Speed is a result, not a setting.** The requested clock and the real clock can differ. For every benchmark, record the real one.
- **After a trip, the evidence is thin.** The chip was without power. Store temperature and status regularly in a place that survives.

## Check yourself

<div class="quiz">

**1.** A cool chip runs below its full clock, and its power is constant at 18.0 W. Which guard is probably active?

- [ ] Thermal throttling
- [ ] The power cap
- [ ] The thermal trip

<details><summary>Answer</summary>

- [ ] The chip is cool.
- [x] It holds the power at a fixed value.
- [ ] It would switch the chip off.

</details>

</div>

<div class="quiz">

**2.** What happens if the hysteresis is zero?

- [ ] The guard never ends
- [ ] The chip becomes hotter
- [ ] The guard switches on and off very often

<details><summary>Answer</summary>

- [ ] It ends as soon as the temperature falls a little.
- [ ] The temperature stays very near the threshold.
- [x] Always around one temperature.

</details>

</div>

<div class="quiz">

**3.** Why must a thermal trip not depend on firmware?

- [ ] The firmware may hang or be wrong
- [ ] Firmware cannot read a temperature
- [ ] Firmware is not allowed to switch the supply

<details><summary>Answer</summary>

- [x] That may be the very reason why the chip overheats.
- [ ] It can, and throttling often uses this.
- [ ] Even if it may, it must be running to do so.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** The room becomes colder, and the throttled state would now end at 70 °C instead of 81 °C. Will the falling part of the curve be steeper or flatter? What about the rising part? Will the average clock go up?

- [ ] Falling flatter, rising steeper, average down
- [ ] Both steeper, average the same
- [ ] Falling steeper, rising flatter, average up

<details><summary>Solution</summary>

- [ ] This would be a *warmer* room.
- [ ] When rising, the final value is now nearer.
- [x] 41 s instead of 100 s, and 71 s instead of 35 s.

All final values move down by 11 K: 70 °C throttled and 102 °C at full speed.

- The falling part is **steeper**: the distance to the final value is larger. $80 \times \ln(25 / 15)$ = 41 s instead of 100 s.
- The rising part is **flatter**: $80 \times \ln(17 / 7)$ = 71 s instead of 35 s.

The chip spends more time at full speed, so the average clock **goes up**: (71 x 2 + 41 x 1) / 112 = 1.63 GHz.

</details>

</div>

<div class="quiz">

**2. Calculate a threshold.** The junction limit is 110 °C. The sensor error is ±5 K, and the hotspot can be 10 K hotter than the sensor's place. The temperature can rise with 100 K per second, and the reaction takes 20 ms. At which reading must throttling start? How much would a sensor with ±2 K give back?

- [ ] 95 °C, and 3 K
- [ ] 93 °C, and 3 K
- [ ] 103 °C, and 3 K
- [ ] 93 °C, and 2 K

<details><summary>Solution</summary>

- [ ] This leaves out the overshoot of 2 K during the reaction.
- [x] 110 - 5 - 10 - 2.
- [ ] This leaves out the hotspot.
- [ ] The error becomes smaller *by* 3 K, from 5 to 2.

$$
\begin{blocks}
\text{overshoot} &= 100\ \text{K/s} \times 0.020\ \text{s} = 2\ \text{K} \\
\text{threshold} &= \term{110}{limit} - \key{5}{sensor error} - \term{10}{hotspot} - \term{2}{overshoot} = \res{93\ \text{°C}}
\end{blocks}
$$

With ±2 K, the threshold is **96 °C**, 3 K higher. At 2.5 K/W, this means 1.2 W more steady power.

</details>

</div>

**3. Diagnose.** After a firmware update, a product switches off under heavy load. Before, it only became slower. The trip threshold in hardware is 115 °C and did not change. The throttling loop runs in firmware, now once every 2 seconds instead of every 50 ms. Explain. Which test shows it, and what is the repair?

<details><summary>Solution</summary>

The loop is now too slow. After a load step, the die can warm up by many kelvin in 2 seconds. The temperature passes the throttling threshold and reaches the trip before the firmware looks again.

Test: record the temperature every few milliseconds during a load step, with the old and the new firmware. As a second test, use the new firmware with a slowly rising load. If it throttles correctly there, the speed of the loop is the cause.

Repair: bring back the fast loop, or let hardware do the fast part. Do **not** raise the trip threshold. The protection worked correctly.

</details>
