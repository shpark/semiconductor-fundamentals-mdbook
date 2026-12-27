# Diagnosing power and thermal problems

**Question:** a board is too hot. Is it the chip, the paste, the fan, the room or the thermometer?

## "Too hot" is not a diagnosis

A high temperature is the *end* of a chain: workload → power → resistance → air. A fault in any part gives the same symptom. If you replace parts at random, you may repair the board without knowing why. Then the next hundred boards will have the same fault.

The way out is simple: measure enough to calculate each link separately. Four values are enough for a first decision:

- **TA**, the air next to the board;
- **TS**, the heat sink near its base;
- **TJ**, from the on-chip sensor;
- **P**, the total power, in steady state.

From them, calculate two resistances and one expectation:

$$
\begin{aligned}
\text{inner resistance} &= \frac{T_{\text{J}} - T_{\text{S}}}{P} \\[4pt]
\text{outer resistance} &= \frac{T_{\text{S}} - T_{\text{A}}}{P} \\[4pt]
\text{expected power} &= 16\ \text{W} \\
&\quad + 4\ \text{W} \times 2^{(T_{\text{J}} - 75) / 25}
\end{aligned}
$$

The healthy values are 0.5 K/W for the inner and 2.0 K/W for the outer resistance.

The formula for the expected power is the invented model of the example chip: 16 W dynamic power, and leakage that doubles every 25 °C. It says how much a *healthy* chip would use **at the measured temperature**. This is important. A hot chip uses more power even if it is healthy.

## The order of questions

<figure class="diagram" style="--min:624px">
<svg class="dia" viewBox="12 8 697 305" style="max-width:697px" role="img" aria-labelledby="pd-tree-t pd-tree-d" xmlns="http://www.w3.org/2000/svg">
<title id="pd-tree-t">Order of questions for a chip that is too hot</title>
<desc id="pd-tree-d">Five questions in a row. First: steady state and same workload? If not, repeat the test. Second: is the air hotter? Then it is the room or the box. Third: are both resistances wrong by the same factor? Then suspect the power measurement. Fourth: is one resistance too high? Inner means contact, outer means air flow. Fifth: is the power above the expected value? Then separate leakage from dynamic power.</desc>
<rect class="wave" x="20" y="16" width="400" height="40"/>
<text x="34" y="41" text-anchor="start">1. Steady state and the same workload?</text>
<path class="wave" fill="none" d="M 420 36 L 464 36"/>
<path class="dot" d="M470 36 L461 39.8 L461 32.2 Z"/>
<text x="478" y="41" text-anchor="start">no: repeat the test</text>
<rect class="wave" x="20" y="78" width="400" height="40"/>
<text x="34" y="103" text-anchor="start">2. Is the air hotter than usual?</text>
<path class="wave" fill="none" d="M 420 98 L 464 98"/>
<path class="dot" d="M470 98 L461 101.8 L461 94.2 Z"/>
<text x="478" y="103" text-anchor="start">yes: room, box, neighbours</text>
<path class="wave" fill="none" d="M 220 56 L 220 72"/>
<path class="dot" d="M220 78 L216.2 69 L223.8 69 Z"/>
<rect class="wave" x="20" y="140" width="400" height="40"/>
<text x="34" y="165" text-anchor="start">3. Are both resistances wrong by one factor?</text>
<path class="wave" fill="none" d="M 420 160 L 464 160"/>
<path class="dot" d="M470 160 L461 163.8 L461 156.2 Z"/>
<text x="478" y="165" text-anchor="start">yes: suspect the power reading</text>
<path class="wave" fill="none" d="M 220 118 L 220 134"/>
<path class="dot" d="M220 140 L216.2 131 L223.8 131 Z"/>
<rect class="wave" x="20" y="202" width="400" height="40"/>
<text x="34" y="227" text-anchor="start">4. Is one resistance too high?</text>
<path class="wave" fill="none" d="M 420 222 L 464 222"/>
<path class="dot" d="M470 222 L461 225.8 L461 218.2 Z"/>
<text x="478" y="218" text-anchor="start">inner: contact, paste</text>
<text x="478" y="236" text-anchor="start">outer: fan, dust, air path</text>
<path class="wave" fill="none" d="M 220 180 L 220 196"/>
<path class="dot" d="M220 202 L216.2 193 L223.8 193 Z"/>
<rect class="wave" x="20" y="264" width="400" height="40"/>
<text x="34" y="289" text-anchor="start">5. Is P above the expected power for this T<tspan class="sub" dy="4">J</tspan><tspan dy="-4">?</tspan></text>
<path class="wave" fill="none" d="M 420 284 L 464 284"/>
<path class="dot" d="M470 284 L461 287.8 L461 280.2 Z"/>
<text x="478" y="289" text-anchor="start">yes: leakage or activity</text>
<path class="wave" fill="none" d="M 220 242 L 220 258"/>
<path class="dot" d="M220 264 L216.2 255 L223.8 255 Z"/>
</svg>
<figcaption>Go from top to bottom. Each answer removes a group of causes. More than one can be true, so do not stop reading the data after the first "yes".</figcaption>
</figure>

## Worked example: five boards, five stories

All boards run the same workload at 0.80 V and 2.0 GHz, for 10 minutes. All values are invented.

| Board | P | TA | TS | TJ |
|---|---|---|---|---|
| A (healthy) | 20.0 W | 25 °C | 65.0 °C | 75.0 °C |
| B | 21.7 W | 25 °C | 68.4 °C | 88.0 °C |
| C | 22.5 W | 25 °C | 81.3 °C | 92.5 °C |
| D | 23.6 W | 25 °C | 72.2 °C | 84.0 °C |
| E | 22.0 W | 25 °C | 65.0 °C | 75.0 °C |

Now calculate:

| Board | Inner | Outer | Expected power at this TJ | Difference |
|---|---|---|---|---|
| A | 0.50 | 2.00 | 20.0 W | 0 |
| B | **0.90** | 2.00 | 21.7 W | 0 |
| C | 0.50 | **2.50** | 22.5 W | 0 |
| D | 0.50 | 2.00 | 21.1 W | **+2.5 W** |
| E | **0.45** | **1.82** | 20.0 W | **+2.0 W** |

**Board B** has a high inner resistance. The heat does not reach the sink well: contact or paste. Its higher power is only the leakage of a hotter chip, and not a second fault.

**Board C** has a high outer resistance: fan, dust or a blocked air path.

**Board D** has a healthy heat path. The chip itself uses 2.5 W more than expected. To find out which kind, stop the clock and hold 75 °C. A healthy chip then shows 4.0 W. This one shows 5.9 W, so its leakage is about 1.5 times the normal value. (At 84 °C: 5.1 x 1.48 = 7.6 W, which explains the 2.5 W.)

**Board E** is the trap. TS and TJ are exactly those of board A. Only the power is 10 % higher, and *both* resistances seem 10 % better. A cooler does not improve in two places by the same factor. More likely, the power reading is 10 % too high. Measure with a second instrument.

Notice that B and C are both "about 90 °C". From TJ alone, nobody could tell them apart.

## A small characterization plan

Diagnosis needs a healthy reference. This plan gives one:

1. **Check the tools.** Zero the current measurement. Compare the sensors with each other while everything is off and at room temperature: all should agree within their tolerance.
2. **Leakage against temperature.** Clock stopped, voltage constant, four junction temperatures. Result: the doubling step of *this* chip.
3. **Power against frequency.** Junction temperature held constant. Result: slope and constant part.
4. **Power against voltage.** Clock and temperature constant.
5. **Thermal resistance.** Three power levels, each until steady state. With a fan at constant speed, $T_{\text{J}} - T_{\text{A}}$ against $P$ should be close to a straight line. Without a fan it bends: a hotter surface gives off heat better, so the resistance falls as the power rises.
6. **Thermal time.** One power step, fast recording at the beginning. Result: the time constants.
7. **Guards.** Throttling, cap and trip.
8. **Repeat the first point at the end.** If it has moved, something changed during the day.

Use several parts, from different wafers if possible, and at least one with high leakage. For each point, store part, board, set-up, tool, time and conditions.

## Official term or teaching label?

- **Teaching labels:** "inner" and "outer" resistance. In documents you will find theta-JS (junction to sink) or the sum of theta-JC and theta-CS for the first, and theta-SA for the second. Also a teaching label: "expected power".
- **Assumptions:** the power model, one path for all heat, and steady state.

## Silicon validation case

*This case is invented, and it has two causes.*

**Symptom.** A system throttles after 15 minutes in summer. In spring it did not.

**Evidence.** P = 23.8 W, TA = 33 °C, TS = 83 °C, TJ = 95 °C, when throttling begins.

**Calculate.** Inner: 12 / 23.8 = 0.50, healthy. Outer: 50 / 23.8 = 2.10, slightly high. Expected power at 95 °C: $16 + 4 \times 2^{0.8}$ = 23.0 W. The difference of 0.8 W is 3.5 %.

**First idea: "It is only the summer air."** Test this with numbers. For a healthy system in 33 °C air, the balance is at TJ = 33 + 2.5 x (16 + leakage). It settles at about 87 °C: leakage 5.6 W, 33 + 2.5 x 21.6 = 87. That is 8 K below throttling. So the air explains 12 of the 20 K above 75 °C, but not all.

**What else?** The outer resistance is 5 % high, and the power is 3.5 % high. When leakage is high, small changes have a larger effect. Dust on the fins is removed, and the outer resistance returns to 2.0. The supply is measured: 0.812 V instead of 0.800 V, which means 3 % more dynamic power and slightly more leakage.

**Conclusion.** No single part was "broken". Hot air, dust and a voltage at the upper end of its tolerance came together. The repair is a cleaning interval and a correction of the voltage setting. The *finding* for the design team is more important: the reserve was too small.

**What would change our mind?** If throttling still began in 33 °C air after both repairs, a cause would be missing.

## What software sees

- **A health check can be software.** Fan speed, power, TJ and an air sensor allow you to calculate a total resistance in the field. A slow increase over months means dust or aging paste.
- **Only compare steady states.** A resistance calculated during a warm-up is too small.
- **Store the raw values.** If only "too hot" is logged, the five boards above look the same.

## Check yourself

<div class="quiz">

**1.** The power is higher than on the reference board, and TJ is higher too. Is the chip faulty?

- [ ] Yes, both values are too high
- [ ] Not necessarily
- [ ] No, the workload is different

<details><summary>Answer</summary>

- [ ] Heat alone raises leakage, and so the power.
- [x] First compare with the expected power at *this* temperature.
- [ ] Perhaps, but nothing shows it yet.

</details>

</div>

<div class="quiz">

**2.** Which measurement separates bad paste from a bad fan?

- [ ] The temperature of the heat sink
- [ ] The junction temperature
- [ ] The chip power

<details><summary>Answer</summary>

- [x] Bad paste leaves the sink normal, a bad fan makes it hot.
- [ ] Both faults raise it.
- [ ] Both faults raise it a little, through leakage.

</details>

</div>

<div class="quiz">

**3.** Why must the first point be repeated at the end?

- [ ] To have more data for the average
- [ ] To cool the chip down
- [ ] To notice a drift

<details><summary>Answer</summary>

- [ ] One more point hardly changes an average.
- [ ] Cooling is not the purpose.
- [x] Of the chip, the set-up or the tools.

</details>

</div>

## Exercises

<div class="quiz">

**1. Use the figure.** Two more boards run the same workload, and both have TJ = 90.3 °C:

| Board | P | TA | TS |
|---|---|---|---|
| F | 26.1 W | 25 °C | 77.2 °C |
| G | 22.1 W | 35 °C | 79.2 °C |

The expected power at 90.3 °C is 22.1 W. Find the cause for each board.

- [ ] F: bad fan; G: bad paste
- [ ] F: too much power; G: hot air
- [ ] F: hot air; G: too much power

<details><summary>Solution</summary>

- [ ] Both boards have healthy resistances: 0.50 and 2.0 K/W.
- [x] F uses 4 W more than expected. G has the expected power in air that is 10 K hotter.
- [ ] Look at TA and P again: it is the other way round.

| Board | Calculation | Resistance |
|---|---|---|
| F, inner | (90.3 - 77.2) / 26.1 | **0.50 K/W** |
| F, outer | (77.2 - 25) / 26.1 | **2.0 K/W** |
| G, inner | (90.3 - 79.2) / 22.1 | **0.50 K/W** |
| G, outer | (79.2 - 35) / 22.1 | **2.0 K/W** |

**G:** question 2 is "yes": the air is 10 K hotter. Everything else is healthy.

**F:** the air and both resistances are healthy. The power is 4 W above the expectation (question 5). Next, stop the clock at 75 °C. If the leakage is a normal 4 W, the *activity* is higher, for example because a unit does not stop its clock or because another workload is running.

</details>

</div>

<div class="quiz">

**2. Calculate.** Board H shows P = 21.0 W, TA = 25 °C, TS = 58 °C, TJ = 80.5 °C. Find both resistances and the expected power. ($2^{5.5/25}$ = 1.165.) What do you suspect, and why is the outer value strange?

- [ ] Bad paste, because the inner resistance is 1.07 K/W
- [ ] A chip with too much leakage
- [ ] A wrong reading of TS

<details><summary>Solution</summary>

- [ ] Then the outer resistance would be normal, not *better* than normal.
- [ ] The power fits: 20.7 W are expected.
- [x] A thermocouple with bad contact reads too low and moves a part of the difference from outer to inner.

$$
\begin{aligned}
\text{inner} &= \frac{80.5 - 58}{21.0} = \res{1.07\ \text{K/W}} \\[4pt]
\text{outer} &= \frac{58 - 25}{21.0} = \res{1.57\ \text{K/W}} \\[4pt]
\text{sum} &= \frac{55.5}{21.0} = \res{2.64\ \text{K/W}} \\[4pt]
\text{expected} &= 16 + 4 \times 1.165 = \res{20.7\ \text{W}}
\end{aligned}
$$

The power fits the expectation. The inner value is far too high, and the outer value is *better* than healthy. The sum is only slightly high. A bad contact would not improve the fan. So perhaps **TS is wrong**: a thermocouple with bad contact reads too low. This moves a part of the difference from the outer to the inner resistance. Check the sensor before you touch the paste. After correction, only a small excess of about 0.1 K/W remains.

</details>

</div>

<div class="quiz">

**3. Decide.** You have one hour, board C (outer resistance 2.5) and these tools: a new tube of paste, a second fan, a hand-held air speed meter, a camera. What do you do first, and what result do you expect if you are right?

- [ ] New paste; the inner resistance returns to 0.50
- [ ] Look at fan and fins and measure the air speed; after a repair the outer resistance returns to 2.0
- [ ] Exchange fan and paste together; TJ falls to 75 °C

<details><summary>Solution</summary>

- [ ] It is already healthy.
- [x] Take a photograph before you change anything.
- [ ] It may work, but you would not know which one was the cause.

The paste is *not* the right start, because the inner resistance is healthy.

First **look** at the fins and the fan, and take a photograph before changing anything. Then measure the air speed and compare it with board A. If it is lower, exchange the fan, *only* the fan.

Expected: the outer resistance returns to 2.0, TJ falls to 75 °C and the power to 20.0 W, because the leakage falls too. If possible, put the old fan on board A as a counter-check. The fault should follow the fan.

</details>

</div>
