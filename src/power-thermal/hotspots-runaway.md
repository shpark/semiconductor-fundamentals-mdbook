# Hotspots, leakage and thermal runaway

**Question:** a hot chip uses more power, and more power makes it hotter. Where does this end?

## Not all of the die is equally hot

So far, one temperature described the whole die. But the power is not spread evenly. A small arithmetic unit may work hard next to a quiet memory.

What matters is **power density**: watts for each square millimetre. The example chip has 20 W on 100 mm², an average of 0.2 W/mm². If a unit of 1 mm² uses 1 W, its density is five times higher. The heat needs to spread sideways through the silicon, and this needs a temperature difference. The place becomes a **hotspot**.

A simple model adds a local term:

$$
\begin{aligned}
T_{\text{hotspot}} &= T_{\text{average}} \\
&\quad + \text{local power} \times \text{local resistance}
\end{aligned}
$$

$$
75\ \text{°C} + 1\ \text{W} \times 8\ \text{K/W} = \res{83\ \text{°C}}
$$

The local resistance of 8 K/W is invented. In real chips it is simulated or measured. It depends on the size of the unit, on the thickness of the die and on the time.

A sensor 3 mm away from the hotspot sees only a part of the 8 K, perhaps 2 K. It reports 77 °C, while the transistors in the unit have 83 °C. Therefore large chips have many sensors, and limits include a reserve for the difference.

## Leakage grows with temperature

Leakage current through transistors that are off grows roughly *exponentially* with temperature: in equal steps of temperature, it is multiplied by an equal factor. The example chip doubles its leakage every 25 °C. (Not all kinds of leakage behave so. Current through the thin gate insulator, for example, changes much less.)

| Temperature | 25 °C | 50 °C | 75 °C | 100 °C | 125 °C |
|---|---|---|---|---|---|
| Leakage of the example chip | 1 W | 2 W | 4 W | 8 W | 16 W |

For temperatures between these values, use this formula. $T$ is the temperature in °C.

$$
\text{leakage} = 4\ \text{W} \times 2^{(T - 75) / 25}
$$

At 67.5 °C: (67.5 - 75) / 25 = -0.3, and $2^{-0.3}$ = 0.81. The leakage is 4 W x 0.81 = 3.2 W.

This closes a loop:

> more temperature → more leakage → more power → more temperature

This is **positive feedback**. It does not always end in a disaster. It depends on how quickly each round becomes smaller.

## Worked example: does the loop settle?

Dynamic power is 16 W, the air is at 25 °C, and the resistance is 2.5 K/W. We begin with the leakage of a cold chip and go around the loop. In round 1, the new temperature T is $25 + 2.5 \times 17.0 = 67.5$ °C.

| Round | Leakage | Total (W) | T (°C) |
|---|---|---:|---:|
| 1 | 1.0 W at 25.0 °C | 17.0 | 67.5 |
| 2 | 3.2 W at 67.5 °C | 19.2 | 73.1 |
| 3 | 3.8 W at 73.1 °C | 19.8 | 74.5 |
| 4 | 3.9 W at 74.5 °C | 19.9 | 74.9 |
| ... | | | 75.0 |

Each step is smaller than the one before. The loop settles at **75 °C and 20 W**.

Now the air path is partly blocked, and the resistance is 4 K/W:

| Round | Leakage | Total (W) | T (°C) |
|---|---:|---:|---:|
| 1 | 1.0 W | 17.0 | 93 |
| 2 | 6.6 W | 22.6 | 115 |
| 3 | 12.2 W | 28.2 | 138 |
| 4 | 22.9 W | 38.9 | 181 |

The steps become *larger*. There is no steady state. This is **thermal runaway**. A real chip would be switched off or damaged long before the last row.

(The rounds are a way to calculate. They are not moments in time. The real rise is a smooth curve, slowed by the thermal capacitance.)

### The picture

<figure class="diagram" style="--min:550px">
<svg class="dia" viewBox="24 22 615 336" style="max-width:615px" role="img" aria-labelledby="hr-bal-t hr-bal-d" xmlns="http://www.w3.org/2000/svg">
<title id="hr-bal-t">Heat produced and heat removed against junction temperature</title>
<desc id="hr-bal-d">Horizontal axis: junction temperature from 25 to 135 degrees. Vertical axis: power from 0 to 45 watts. The curve of the heat produced starts at 17 watts and bends upwards to 37 watts. The straight line for 2.5 kelvin per watt starts at zero and crosses the curve at 75 degrees and 20 watts. The straight line for 4 kelvin per watt is less steep and always stays below the curve.</desc>
<path class="grid" fill="none" d="M 205 300 L 205 30"/>
<path class="grid" fill="none" d="M 330 300 L 330 30"/>
<path class="grid" fill="none" d="M 455 300 L 455 30"/>
<path class="grid" fill="none" d="M 580 300 L 580 30"/>
<path class="grid" fill="none" d="M 80 240 L 630 240"/>
<path class="grid" fill="none" d="M 80 180 L 630 180"/>
<path class="grid" fill="none" d="M 80 120 L 630 120"/>
<path class="grid" fill="none" d="M 80 60 L 630 60"/>
<path class="wave" fill="none" d="M 80 30 L 80 300 L 630 300"/>
<path class="axis" fill="none" d="M 80 300 L 80 305"/>
<text class="num" x="80" y="321" text-anchor="middle">25</text>
<path class="axis" fill="none" d="M 205 300 L 205 305"/>
<text class="num" x="205" y="321" text-anchor="middle">50</text>
<path class="axis" fill="none" d="M 330 300 L 330 305"/>
<text class="num" x="330" y="321" text-anchor="middle">75</text>
<path class="axis" fill="none" d="M 455 300 L 455 305"/>
<text class="num" x="455" y="321" text-anchor="middle">100</text>
<path class="axis" fill="none" d="M 580 300 L 580 305"/>
<text class="num" x="580" y="321" text-anchor="middle">125</text>
<path class="axis" fill="none" d="M 75 300 L 80 300"/>
<text class="num" x="70" y="305" text-anchor="end">0</text>
<path class="axis" fill="none" d="M 75 240 L 80 240"/>
<text class="num" x="70" y="245" text-anchor="end">10</text>
<path class="axis" fill="none" d="M 75 180 L 80 180"/>
<text class="num" x="70" y="185" text-anchor="end">20</text>
<path class="axis" fill="none" d="M 75 120 L 80 120"/>
<text class="num" x="70" y="125" text-anchor="end">30</text>
<path class="axis" fill="none" d="M 75 60 L 80 60"/>
<text class="num" x="70" y="65" text-anchor="end">40</text>
<text x="355" y="345" text-anchor="middle">Junction temperature (°C)</text>
<text x="43.2" y="165" text-anchor="middle" transform="rotate(-90 43.2 165)">Power (W)</text>
<path class="wave" d="M 80 198 C 121.7 196 163.3 194.7 205 192 C 246.7 189.3 288.3 185.1 330 180 C 355 177 380 172.4 405 167.6 C 421.7 164.4 438.3 160.4 455 156 C 471.7 151.6 488.3 146.4 505 140.6 C 521.7 134.8 538.3 128.1 555 120.4 C 571.7 112.7 588.3 103.5 605 93.7 C 613.3 88.8 621.7 82.8 630 77.4"/>
<path class="wave second" fill="none" d="M 80 300 L 630 36"/>
<path class="wave third" fill="none" d="M 80 300 L 630 135"/>
<circle class="dot" cx="330" cy="180" r="4"/>
<text class="lab" x="96" y="170" text-anchor="start">heat produced</text>
<text class="lab" x="470" y="88" text-anchor="end">removed, 2.5 K/W</text>
<text class="lab" x="490" y="204" text-anchor="start">removed, 4 K/W</text>
<text class="lab" x="322" y="166" text-anchor="end">balance</text>
</svg>
<figcaption>Curve: heat produced, 16 W plus leakage. Straight lines: heat that the cooling removes, (TJ - 25) / R. A crossing is a steady state. With 4 K/W there is none. All values are invented.</figcaption>
</figure>

Look at the crossing at 75 °C. A little to the right of it, the cooling removes more than the chip produces, so the chip cools back. A little to the left, it warms up. The point is **stable**.

There is a rule for this. The loop settles near a crossing if

$$
R_{\text{th}} \times (\text{extra leakage per kelvin}) < 1
$$

At 75 °C, the leakage of 4 W grows by about 0.11 W per kelvin (for doubling every 25 °C, this is 2.8 % of the leakage per kelvin). So 2.5 x 0.11 = 0.28. This is far below 1. Each extra kelvin returns as 0.28 K, then 0.08 K, and so on.

The rule needs a crossing first. In the example, the steady state is at 92.5 °C for 3.0 K/W, and it disappears a little above 3.2 K/W. The way from "warm" to "no solution" is short: **near the limit, a small loss of cooling has a large effect.**

The two lines cross a second time, further to the right. For 2.5 K/W this is near 154 °C, outside the figure and far above any safe temperature. That point is **unstable**: a chip hotter than this runs away, although the crossing at 75 °C still exists. With worse cooling the two points move together. For 3.2 K/W they are only about 5 degrees apart.

## Runaway is a property of the whole system

It depends on the chip *and* the cooler *and* the air *and* the workload. "This chip has thermal runaway" is therefore incomplete. A die with high leakage, from the fast end of production, is in danger earlier than a typical one with the same cooler. This is one reason why leakage is limited in production tests.

## Official term or teaching label?

- **Common in industry:** hotspot, power density, leakage, thermal runaway, positive feedback.
- **Differs:** "runaway" is sometimes used for any chip that becomes too hot. This book uses it only when the temperature does not settle at a stable steady state.
- **Assumptions:** doubling every 25 °C, constant dynamic power, and one temperature for all leakage. Real factors must be measured on the process.

## Silicon validation case

*This case is invented.*

**Symptom.** In an oven at 85 °C, 2 of 25 parts switch off after some minutes. The other 23 settle between 96 and 104 °C. The workload is light: 3 W of dynamic power. All parts have the same cooler with 2.5 K/W.

**Evidence.** Leakage measured at 25 °C, with the clock stopped: 23 parts have between 0.2 and 0.5 W, and the 2 failing parts have 2.4 and 2.6 W.

**Competing explanations.**

| Explanation | It predicts |
|---|---|
| Runaway through high leakage | *Current* rises together with temperature, faster and faster, at constant activity |
| Bad thermal contact on two parts | High $(T_{\text{J}} - T_{\text{A}}) / P$ from the first minute; normal leakage at 25 °C |
| Faulty sensor | Switch-off without a rise in current |

**Check the first with numbers.** With our doubling rule, 2.5 W at 25 °C becomes $2.5 \times 2^{60/25}$ = 13 W at 85 °C, even before self-heating. Then 85 + 2.5 x (3 + 13) = 125 °C, where leakage is 40 W. No balance is possible. For a part with 0.4 W at 25 °C: 2.1 W at 85 °C, and the loop settles near 101 °C, inside the group.

**Next measurement.** Record current and temperature every second until the switch-off. Then exchange the coolers between a good and a bad part.

**Result.** The current rises with the temperature, and the problem stays with the parts. This supports runaway. The decision is then not only technical: limit the leakage in the production test, or limit the ambient temperature, or lower the voltage for such parts.

## What software sees

- **Same work, more power.** If power rises while the workload, voltage and clock are constant, look at the temperature first.
- **Compare at equal temperature.** A power number without temperature is hard to repeat.
- **Placement of work.** On chips with several equal units, moving the work between them spreads the heat and lowers the hotspot.
- **Read all sensors.** An average hides the hotspot. Log the maximum *and which* sensor reported it.

## Check yourself

<div class="quiz">

**1.** Does positive feedback always lead to runaway?

- [ ] Yes, each round adds heat
- [ ] No
- [ ] Only in old processes

<details><summary>Answer</summary>

- [ ] The additions can become smaller and smaller.
- [x] If each round is smaller than the one before, the loop settles.
- [ ] The strength of the loop decides, not the age.

</details>

</div>

<div class="quiz">

**2.** A sensor shows 80 °C. Can a transistor on the same die have 88 °C?

- [ ] Yes, at a hotspot
- [ ] No, silicon conducts too well
- [ ] Only if the sensor is faulty

<details><summary>Answer</summary>

- [x] The sensor knows only its own place.
- [ ] Not well enough for a small, strong source of heat.
- [ ] A correct sensor shows this too.

</details>

</div>

<div class="quiz all">

**3.** Which changes outside the chip make runaway more likely? Select all that are true.

- [ ] Hotter air
- [ ] Blocked fins
- [ ] A larger heat sink

<details><summary>Answer</summary>

- [x] The chip starts from a higher temperature.
- [x] The resistance grows, and so does each round of the loop.
- [ ] It makes the loop weaker.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** With 2.5 K/W, how much heat is produced and how much is removed at 100 °C? What will the temperature do from there? Do the same for 4 K/W.

- [ ] Both heat up further
- [ ] With 2.5 K/W it cools down, with 4 K/W it heats up
- [ ] With 2.5 K/W it heats up, with 4 K/W it cools down

<details><summary>Solution</summary>

- [ ] With 2.5 K/W the cooling removes 30 W, more than the 24 W produced.
- [x] 30 W and 18.8 W are removed, against 24 W produced.
- [ ] A higher resistance removes *less* heat.

At 100 °C the chip produces 24 W.

- With 2.5 K/W, the cooling removes 75 / 2.5 = 30 W. That is more than 24 W, so the chip **cools down**, towards 75 °C.
- With 4 K/W, it removes 75 / 4 = 18.8 W. That is less, so the chip **heats up further**.

</details>

</div>

<div class="quiz">

**2. Calculate.** The clock is halved, so dynamic power is 8 W. The resistance is 2.5 K/W, and the air is at 25 °C. Begin with a guess of 50 °C and check it. Then use 4 K/W: is there a steady state now? Try values between 65 and 75 °C.

- [ ] 50 °C; with 4 K/W, 65 °C
- [ ] 50 °C; with 4 K/W, about 71.5 °C
- [ ] 50 °C; with 4 K/W, no steady state

<details><summary>Solution</summary>

- [ ] Leakage grows with the temperature, so 10 W is no longer right.
- [x] At half the clock, even the bad cooler finds a balance.
- [ ] That was at the full clock.

At 50 °C leakage is 2 W. Then $T$ = 25 + 2.5 x (8 + 2) = **50 °C**. The guess was right.

With 4 K/W, try 67 °C: leakage = $4 \times 2^{-8/25}$ = 3.2 W, so $T$ = 25 + 4 x 11.2 = 69.8 °C. Try 71 °C: leakage 3.6 W, $T$ = 71.3 °C. Try 72 °C: 3.7 W, $T$ = 71.7 °C. The balance is at about **71.5 °C**.

So there is a steady state. At half the clock, the bad cooler is good enough. This is why lowering the frequency can stop a runaway.

</details>

</div>

**3. Diagnose.** A chip runs a constant workload. For 20 minutes TJ is 90 °C and power 22 W. Then, within 3 minutes, TJ climbs to 105 °C and power to 25 W, and the clock is reduced. A colleague says: "The power went up, so the workload changed." Give another explanation and one measurement that separates the two.

<details><summary>Solution</summary>

The cooling may have become worse, for example a fan that stopped or slowed down. Then the temperature rises *first*, and leakage follows. In our example, leakage at 90 °C is 6.1 W and at 105 °C 9.2 W. The 3 W of extra power are explained by temperature alone.

Separate them: look at the *order* in the log and at the fan speed. If activity counters are constant and $(T_{\text{J}} - T_{\text{A}}) / P$ has grown, the cooling changed. With the numbers: 65 / 22 = 3.0 K/W before, and with TA = 25 °C, 80 / 25 = 3.2 K/W at the end, still rising because it was not yet steady.

</details>
