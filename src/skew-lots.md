# Skew lots: making unusual chips on purpose

**Question:** normal production gives mostly typical chips. How can we test the rare ones before customers find them?

## The problem with waiting

Suppose that 1 chip in 700 is as slow as the slow corner. The first engineering samples are 50 chips. Very probably none of them is that slow. We could test for months and see only friendly silicon.

A **skew lot**, also called a *split lot* or *corner lot*, solves this. The factory takes one lot and treats some wafers differently on purpose. For example, it changes a step that sets the threshold voltage of the transistors. One wafer is moved towards SS, another towards FF, and so on. Some wafers stay at the normal setting as a comparison.

The word **skew** means "pushed away from the centre" here. Clock skew in chapter 6 is something else.

| Wafers | Target | Typical use |
|---|---|---|
| 1-5 | TT | Comparison |
| 6-10 | SS | Lowest speed, setup margin, lowest voltage |
| 11-15 | FF | Leakage, power, hold margin |
| 16-20 | SF | Balance of rising and falling edges |
| 21-25 | FS | Balance, in the other direction |

This plan is an example. Real plans depend on cost and risk. They may use fewer splits, or change only one step.

## Target is not result

The factory aims at SS. It does not promise SS. After production, small test structures on the wafer are measured. They often sit in the narrow lanes between the dies. This measurement has several names, for example *wafer acceptance test* (WAT) or *process control monitor* (PCM) data. It gives transistor current and threshold voltage, among other things.

{{#include figures/skew-lot-map.html}}

In the figure, the SF wafer was meant to be at -10 % NMOS current and +10 % PMOS current. It arrived at -4 % and +6 %. Tests on this wafer are useful. But the sentence "we passed at SF" would be wrong. The true sentence is: "we passed at -4 % NMOS and +6 % PMOS."

So a sample has three descriptions:

1. the **target** (SF);
2. the **measured** wafer value (-4 %, +6 %);
3. the monitor value of **this die** (chapter 19), because dies on one wafer differ too.

Keep all three in the data.

## What a skew lot proves, and what it does not

**It can show:**

- how a result changes with process, for example "the lowest working voltage rises by 25 mV from TT to SS";
- that a circuit is sensitive to N and P balance;
- that settings chosen on typical parts also work on unusual ones.

**It does not show:**

- *how often* such parts occur in production. We made them on purpose, so counting them says nothing about yield;
- the lot-to-lot changes of a whole year. It is still **one lot**;
- all other variation: wire thickness, memory cells, special devices. Most splits push the transistors only;
- reliability after years of use (chapter 40).

A split can also bring side effects. The changed step may alter leakage or matching in a way that natural variation would not. Therefore, a failure only on a skewed wafer is a serious *question*, not automatically a design error.

## Worked example: how far is far enough?

*Illustrative numbers.* The lowest working voltage of a block, Vmin, is measured on three groups. The specification says that it must work at 720 mV.

| Group | Measured current, average of N and P | Mean Vmin |
|---|---|---|
| FF wafer | +8.5 % | 640 mV |
| TT wafer | +0.5 % | 664 mV |
| SS wafer | -8.5 % | 691 mV |

The SS model corner of this process lies at -10 %. We have only -8.5 %. Use the slope between TT and SS:

$$
\begin{aligned}
\text{change in current} &= 0.5 - (-8.5) = 9.0\ \% \\[4pt]
\text{change in Vmin} &= 691 - 664 = 27\ \text{mV} \\[4pt]
\text{slope} &= \frac{27}{9.0} \\
&= \res{3.0\ \text{mV for each }\%} \\[4pt]
\text{missing distance} &= 10 - 8.5 = 1.5\ \%
\end{aligned}
$$

$$
\begin{blocks}
\text{estimate at }{-10}\ \% &= \term{691}{SS wafer} + \key{1.5 \times 3.0}{missing distance} = \res{695.5\ \text{mV}}
\end{blocks}
$$

The margin at the corner is 720 - 695.5 = 24.5 mV, *for the mean*. Single dies vary around the mean. If their sigma is 6 mV, a die at 3 sigma is at 695.5 + 18 = 713.5 mV. Only 6.5 mV remain. This is the number to discuss, and not the comfortable first difference of 720 - 664 = 56 mV.

Going a little beyond the measured data is called **extrapolation**. A step of 1.5 % is reasonable here, because 9 % was measured. An extrapolation from 1 % to 10 % would be a guess.

## Official term or teaching label?

- **Common in industry:** skew lot, split lot, corner lot, corner wafers, WAT or PCM data, target.
- **Varies:** which steps are changed, how many wafers, whether the letter order is NMOS first (chapter 17).
- **Teaching assumptions:** using the *average* of N and P current as one number, and a straight line for Vmin. For balance problems the average is the wrong number, as chapter 17 showed.

## Silicon validation case

*This case is invented.*

**Symptom.** A sensor interface passes on TT, SS and FF wafers. On the FS wafer, 18 of 20 dies fail when cold. The project leader asks: "Is FS real? Production will never look like this."

**Evidence.** The wafer measurement says +9 % NMOS and -8 % PMOS, near the target. The model corner is at ±10 %, so the wafer is *inside* the range that the design promised to support.

**Explanations.**

1. The interface has a real weakness when the PMOS is slow and the NMOS is fast.
2. The FS wafer has another defect that only looks like a corner effect.
3. The FS parts were tested with a different board or test program version.

**Tests.** First exclude the third idea, because it is the cheapest: test five TT and five FS dies on the same board, in mixed order. Then simulate the interface at the *measured* values and cold. If the simulation fails too, idea 1 becomes strong. Test also some dies from the TT wafers whose own monitors lean towards FS. A smaller but similar change there supports idea 1, because these dies have had no special treatment.

**Decision.** The mixed test repeats the result. The simulation shows a too-weak rising edge. It is a design weakness inside the promised range. "Rare" may change the priority of the repair. It does not change the diagnosis.

## What software sees

- Firmware tables that were tuned on TT parts may be wrong at a corner. Run the **same released firmware** on all splits before you tune.
- Do not select behaviour by wafer number. Select it by a value that every production die can measure, such as a monitor or a calibration result.
- In a log, `corner=SS` is weak. Better: `target=SS, wafer=07, monitor=914`.

## Check yourself

<div class="quiz">

**1.** Why can the failure rate of a skew lot not be used as the failure rate in production?

- [ ] Skew lots are tested more strictly
- [ ] The share of unusual parts was chosen, not natural
- [ ] Skew lots come from another product

<details><summary>Answer</summary>

- [ ] The same test would still give the wrong rate.
- [x] They were made on purpose.
- [ ] It is the same product with a shifted process.

</details>

</div>

<div class="quiz">

**2.** An FF wafer passes all setup tests. Which other tests is it especially good for?

- [ ] Hold margin, leakage and power
- [ ] The highest clock frequency in production
- [ ] The balance of rising and falling edges

<details><summary>Answer</summary>

- [x] The gates are fast and usually leak more.
- [ ] For the limit you need slow parts.
- [ ] SF and FS wafers show this.

</details>

</div>

<div class="quiz">

**3.** What is the difference between target and measured value?

- [ ] The target comes from simulation, the measured value from the die monitor
- [ ] None, if the wafer was accepted
- [ ] The factory aimed at one, and reached the other

<details><summary>Answer</summary>

- [ ] The target is an aim for the factory, and test structures on the wafer give the measured value.
- [ ] An accepted wafer can still miss its target.
- [x] Test structures show the second one after production.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** Which wafer came least near to its target? Use the differences: SS (-8, -9), FF (+9, +8), SF (-4, +6), FS (+9, -8), and targets at ±10.

- [ ] SS
- [ ] FF
- [ ] SF
- [ ] FS

<details><summary>Solution</summary>

- [ ] It misses by only 2 and 1 percent points.
- [ ] It misses by only 1 and 2 percent points.
- [x] It misses by 6 and 4 percent points.
- [ ] It misses by only 1 and 2 percent points.

The missing distances, NMOS and PMOS, in percent points:

| Corner | Missing, NMOS | Missing, PMOS |
|---|---|---|
| SS | 2 | 1 |
| FF | 1 | 2 |
| SF | 6 | 4 |
| FS | 1 | 2 |

SS, FF and FS are equally near: each misses by 1 and 2. **SF is least near**, with 6 and 4. A report about SF needs this fact beside the result.

</details>

</div>

<div class="quiz all">

**2. Calculate.** On TT parts (0 %) a block uses 40 mA of leakage current. On the FF wafer (+8 %) it uses 72 mA. Somebody extends this as a straight line to +10 %. What is the result? Would you trust it for leakage? Select all that are true.

- [ ] The straight line gives 80 mA
- [ ] The straight line gives 90 mA
- [ ] The real value is probably higher than the line
- [ ] The real value is probably lower than the line

<details><summary>Solution</summary>

- [x] 4 mA for each percent, so 72 + 8.
- [ ] The line starts at 40 mA for 0 %, not at zero.
- [x] Leakage grows by multiplication: about 83 mA.
- [ ] Equal steps in the threshold voltage multiply leakage, so the curve bends upwards.

$$
\begin{aligned}
\text{slope} &= \frac{72 - 40}{8} \\
&= \res{4\ \text{mA for each percent}} \\[4pt]
\text{at }{+10}\ \% &= 72 + 2 \times 4 = \res{80\ \text{mA}}
\end{aligned}
$$

The value is probably **too low**. Leakage usually grows by *multiplication* and not by addition: equal steps in the threshold voltage multiply it. Here it was multiplied by 1.8 over 8 %. The same factor for each percent gives $72 \times 1.8^{2/8}$, which is about 72 x 1.16 = 83 mA. The difference is small for 2 % and becomes large for longer steps. Say which rule you used.

</details>

</div>

<div class="quiz">

**3. Decide.** You may package only 40 dies for a first test. The lot has TT, SS, FF, SF and FS wafers. The main risks are a clock that uses both edges and an uncertain highest speed. How do you share the parts?

- [ ] 20 SS and 20 FF
- [ ] 36 TT and one of each other kind
- [ ] 8 from each group

<details><summary>Solution</summary>

- [ ] This has no SF or FS part for the balance of the clock, and no TT part to compare with.
- [ ] One part of a kind may be unusual itself. You would not notice it.
- [x] SF and FS test the balance, SS the speed, and TT is the comparison.

One sensible plan: 8 parts from each of the five groups. Both risks are covered: SF and FS for the balance of the clock, SS for speed, FF for hold and power, TT as the comparison. Dropping SF and FS "because they are rare" would remove the test for the first risk.

Another good plan takes 4 TT parts and 9 from each other group. What matters is that every group has several parts, from more than one place on the wafer.

Write down for each part: target, wafer, position, wafer measurement, die monitor value, board, test program version, and the voltage and temperature at the chip.

</details>

</div>
