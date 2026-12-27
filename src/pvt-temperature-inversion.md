# PVT and temperature inversion

**Question:** which is the worst condition for a chip: hot or cold?

## A room with three directions

Chapter 9 introduced **PVT**: process, voltage, temperature. **Characterization** means measuring how a chip behaves across this space, and where its limits are. It is not the same as a pass/fail test. A pass/fail test asks "good at this point?". Characterization asks "how far is the edge, and which way does it move?"

- **Process:** we cannot change it for a finished part. We select parts: skew lots and monitors (chapters 18 and 19).
- **Voltage:** easy to change, quick. But measure it at the chip (chapter 29).
- **Temperature:** slow to change. The silicon is warmer than the air. The temperature of the silicon, the **junction temperature**, is what counts.

If there are 5 kinds of parts, 5 voltages and 3 temperatures, this makes 75 points, times the parts in each group, times the tests. Nobody measures everything with everything. We must choose, and to choose well we must know the directions.

## Voltage: the simple direction

More voltage: more overdrive, more current, faster gates. So setup is worst at low voltage, and same-edge hold is often worst at high voltage, where the short path becomes very short. Power and stress are worst at high voltage.

## Temperature: two effects that fight

When silicon becomes warmer,

1. **mobility falls** (chapter 10): less current, *slower*;
2. **the threshold falls** (chapter 13): more overdrive, *faster*.

Which one wins? It depends on the overdrive.

- At **high** supply voltage, the change of the threshold (100 mV for 100 degrees in the example below) is a smaller part of the overdrive. Mobility wins. **Hot is slow.** This is the traditional case.
- At **low** supply voltage, the same change is a large part of the small overdrive. The threshold wins. **Cold is slow.**

The second case is called **temperature inversion**. Between them is a voltage at which temperature hardly matters.

{{#include figures/temp-inversion.html}}

Two consequences:

- "Worst case is hot" is wrong for many modern low-voltage circuits. Check setup at both ends.
- The crossing voltage is different for each kind of transistor. High-$V_{\text{t}}$ gates reach inversion at a higher supply voltage. So in one chip at one voltage, one path can be slowest when cold and another when hot.

Wires follow another rule: the resistance of metal rises with temperature. A path with a lot of wire is more often slow when hot.

## Worked example: calculate both effects

*Teaching model.* Delay is proportional to

$$
\frac{V}{(V - V_{\text{t}})^{1.5}} \times (T / 298)^{1.5}
$$

Here $V$ is the supply voltage and $V_{\text{t}}$ is the threshold. The second part is the mobility factor, and $T$ is the absolute temperature. $V_{\text{t}}$ is 0.30 V at 25 °C and falls by 1 mV per degree. Compare 25 °C with 125 °C.

Mobility part, the same at every voltage:

$$
(398 / 298)^{1.5} = 1.336^{1.5} = \res{1.54}
$$

Threshold at 125 °C: 0.30 - 0.10 = 0.20 V.

At 0.80 V, the overdrive goes from 0.50 to 0.60 V. At 0.50 V, it goes from 0.20 to 0.30 V. The overdrive part, and both parts together:

| Supply | Overdrive part | Together |
|---|---|---|
| 0.80 V | (0.50 / 0.60)<sup>1.5</sup><br>= 0.76 | 1.54 × 0.76<br>= **1.17** |
| 0.50 V | (0.20 / 0.30)<sup>1.5</sup><br>= 0.544 | 1.54 × 0.544<br>= **0.84** |

At 0.80 V, hot is 17 % slower. At 0.50 V, hot is faster: the delay is 16 % shorter.

The same chip and the same 100 degrees, and opposite results.

## Choosing test points

A useful plan starts with the *mechanism*:

| Risk | Process | Voltage | Temperature |
|---|---|---|---|
| Setup | SS | Low | **Both** ends |
| Hold | FF, plus others if clock paths differ | High, and check low | Both |
| Leakage and power | FF | High | Hot |
| Balance of edges | SF and FS | Low | Both |
| Aging stress | Any | High | Usually hot |

This table is a starting point and not a rule. Then add points in the middle: a problem can hide there, such as a hole in a shmoo (chapter 38).

## Official term or teaching label?

- **Common:** PVT, characterization, junction temperature ($T_{\text{J}}$), ambient temperature ($T_{\text{A}}$), case temperature ($T_{\text{C}}$), temperature inversion.
- **Different use:** "PVT" also means *production validation test* in product development, a late build stage. Look at the context.
- **Teaching model:** all numbers here. In a real process, the exponent, the temperature coefficient and the crossing voltage must be measured.

## Silicon validation case

*This case is invented.*

**Symptom.** Characterization at 0.80 V says that hot is the worst case. The team saves time: all later tests run only hot. A customer reports failures in the winter, in a low-power mode at 0.55 V.

**What went wrong?** The conclusion "hot is worst" was measured at one voltage and then used at another.

**Test.** Measure the highest frequency at 0.55 V:

| Junction temperature | Highest frequency at 0.80 V | At 0.55 V |
|---|---|---|
| -20 °C | 2.20 GHz | 0.62 GHz |
| 25 °C | 2.05 GHz | 0.74 GHz |
| 100 °C | 1.84 GHz | 0.86 GHz |

The low-power mode uses 0.70 GHz. It passes at 25 °C and hot, and fails at -20 °C. The direction is inverted.

**But is it only speed?** At the customer, the device was in the cold *before* it started. Its self-heating was not there yet. After some minutes of work it was warm, and the failure disappeared. In the laboratory, a test that starts with a long warm-up would never see it. So the test must start cold.

**Repair.** For example: a higher voltage in this mode below 10 °C. The table predicts only a direction. Measure the new point.

## What software sees

- Temperature compensation of voltage may need *more* voltage when cold at low operating points, and when hot at high points. One formula with one sign is not enough.
- The reading of the sensor during start is important: the chip is at its coldest.
- A calibration at start happens at the starting temperature. Think about both directions of drift.

## Check yourself

<div class="quiz">

**1.** Why does the threshold effect win at low voltage?

- [ ] The threshold changes more at low voltage
- [ ] Mobility no longer depends on temperature
- [ ] The same change is a large part of a small overdrive

<details><summary>Answer</summary>

- [ ] It changes by the same amount.
- [ ] It still falls when hot, by the same factor.
- [x] At high voltage, the overdrive hardly notices it.

</details>

</div>

<div class="quiz">

**2.** Setup at low voltage: which temperatures do you test?

- [ ] Hot only
- [ ] Hot and cold
- [ ] Cold only

<details><summary>Answer</summary>

- [ ] At low voltage, cold may be slower.
- [x] Which end is slower depends on the voltage.
- [ ] Near the crossing, hot may still be slower.

</details>

</div>

<div class="quiz">

**3.** Why is the junction temperature higher than the air temperature?

- [ ] The heat of the chip flows through a thermal resistance
- [ ] Silicon stores heat from the bench
- [ ] The sensor always reads too high

<details><summary>Answer</summary>

- [x] The difference grows with the power.
- [ ] Without power, the chip takes the temperature of the air.
- [ ] The difference is real.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** At 0.7 V, which temperature is slower, and by which factor? Where would you test if you could choose only one voltage to find temperature inversion?

- [ ] Cold, by 1.23; test at 0.7 V
- [ ] Hot, by 1.23; test at the highest voltage
- [ ] Hot, by 1.23; test at the lowest voltage

<details><summary>Solution</summary>

- [ ] At 0.7 V hot has the longer delay: 1.35 against 1.10.
- [ ] There mobility wins, and hot is simply slower.
- [x] At 0.5 V cold is slower, by 1.48.

At 0.7 V: hot 1.35, cold 1.10. **Hot is slower by 1.35 / 1.10 = 1.23.** To find inversion, choose the *lowest* voltage of the product. At 0.5 V, cold is slower by 3.08 / 2.08 = 1.48.

</details>

</div>

<div class="quiz">

**2. Calculate.** Use the teaching model at 0.65 V. Is hot (125 °C) slower or faster than 25 °C? Use 1.54 for mobility and $(0.35 / 0.45)^{1.5} = 0.686$.

- [ ] 54 % slower
- [ ] 31 % faster
- [ ] 6 % slower

<details><summary>Solution</summary>

- [ ] This is mobility alone. The lower threshold helps.
- [ ] This is the threshold alone.
- [x] 1.54 x 0.686 = 1.06. The crossing is near 0.60 V.

Overdrive: 0.65 - 0.30 = 0.35 V, and 0.65 - 0.20 = 0.45 V.

$$
1.54 \times 0.686 = \res{1.06}
$$

Hot is still about 6 % slower. The crossing between 25 and 125 °C is a little lower, near 0.60 V in this model.

</details>

</div>

<div class="quiz">

**3. Decide.** You have time for 12 measurements on one block that runs at 0.60 V and 0.85 V. The risks are setup and hold. You have TT, SS and FF parts. Which plan do you choose?

- [ ] TT parts at six temperatures and both voltages
- [ ] SS for setup and FF for hold, hot and cold at both voltages; TT as reference
- [ ] SS for hold and FF for setup, hot and cold at both voltages; TT as reference

<details><summary>Solution</summary>

- [ ] Typical parts show neither the slowest nor the fastest case.
- [x] 4 + 4 + 4 measurements. Write into the report what is left out, for example SF and FS.
- [ ] Slow parts are hard for setup and fast parts for hold.

One plan: temperatures cold and hot (2) x voltages at both operating points with their lower limit for setup and upper limit for hold (2).

| Parts and test | Number of measurements |
|---|---|
| SS, setup test | 2 voltages × 2 temperatures = 4 |
| FF, hold test | 2 voltages × 2 temperatures = 4 |
| TT, both tests at 25 °C, both voltages | 4 |

Left out: SF and FS parts, points in the middle, several parts for each group, aging. Write this list into the report. A gap that is written down can be judged by others.

</details>

</div>
