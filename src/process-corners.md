# Process corners: TT, SS, FF, SF and FS

**Question:** what does a name like "SF" promise about a chip, and what does it leave open?

## One word is not enough

"This chip is slow" sounds clear. But a CMOS gate contains two kinds of transistor. The NMOS transistor pulls the output down to 0. The PMOS transistor pulls it up to 1. They are made in the same wafer, but some manufacturing steps are different for each kind.

So a chip can have slow NMOS and fast PMOS transistors at the same time. Is this chip slow or fast? One word cannot answer. We need two.

A **process corner** is a named point in the model of a manufacturing process. The name tells how the model sets the two transistor types:

- **S**, slow: the transistor delivers less current than the typical one. The gate needs more time.
- **T**, typical: the centre of the model.
- **F**, fast: it delivers more current. The gate needs less time, and it usually leaks more when it is off.

{{#include figures/corner-map.html}}

| Name | NMOS | PMOS | Falling output | Rising output |
|---|---|---|---|---|
| TT | typical | typical | typical | typical |
| SS | slow | slow | late | late |
| FF | fast | fast | early | early |
| SF | slow | fast | late | early |
| FS | fast | slow | early | late |

TT, SS and FF treat both types equally. SF and FS are called **skewed corners** or **cross corners**. This "skew" has nothing to do with clock skew in chapter 6. The same word has two jobs.

## Read the order before the letters

The table uses a common order: **the first letter is NMOS, the second is PMOS**. It is a convention, not a law of nature. Some documents write the PMOS first, or write both types out, such as "slow-N fast-P". The document that comes with the process decides.

A mistake here is expensive, because SF and FS are opposites. With the wrong order, you look for late falling edges on a chip that has late rising edges.

More names that you may meet:

| Name | Usual reading | What to check |
|---|---|---|
| NN | nominal NMOS, nominal PMOS: another name for TT | Is N "nominal" here? |
| SN | slow NMOS, nominal PMOS | N may also be read as "NMOS" |
| NS | nominal NMOS, slow PMOS | the same danger |
| FN, NF | fast with nominal | the same danger |
| SNFP, FNSP | slow NMOS and fast PMOS; fast NMOS and slow PMOS | clear, because each type is written |
| SSG, FFG | "global" slow and fast corners in some processes | which variation is inside, and which is added separately |

Usually SS contains global and local variation, and SSG contains only the global part. So SSG lies nearer to the centre, and the timing tool adds the local part separately (chapter 20). Do not compare an SS result directly with an SSG result. The process document decides.

Look at "NS". If N means *nominal*, the name says: nominal NMOS, slow PMOS. If a colleague reads N as *NMOS* and S as *slow*, they hear "slow NMOS". These are two different chips. Therefore, write the first use in a report in full:

> Corner SN (slow NMOS, nominal PMOS; order NMOS, PMOS, as defined in the process document, version ...).

Memory cells and special transistors often have their own corner names, because their devices are not the same as the logic transistors. A die that is "FF" for logic need not be fast in its memory.

## A corner is not a chip

A corner belongs to a **model**. The model says: "calculate the circuit as if all transistors had these values". Real dies are not points. They are spread around the centre, and the transistors inside one die differ from each other too (chapter 16).

This gives three sentences that sound alike and mean different things:

1. "We **simulated** at SS." The model was set to SS. No silicon was involved.
2. "This wafer was **targeted** at SS." The factory changed some steps on purpose, to move the wafer towards SS. It may have arrived somewhere near it (chapter 18).
3. "This die **measures** like SS." A test structure on the die gave a value that is close to the SS model (chapter 19).

"The die is SS" hides which one is meant. Ask.

How far out is a corner? Often it is described as about three sigma from the centre. **Sigma** is a measure of spread, explained in chapter 16. Ask also: three sigma of the global part, or of the total? But the exact choice belongs to each process, so do not calculate yield from the name alone.

Voltage and temperature are not in the name. SS says nothing about them. A full condition has all three parts of PVT, for example "SS, low voltage, cold".

## Worked example: the corner that SS and FF do not show

A buffer copies a clock pulse. It has two inverters in a row. The first drives a long wire, so it is slower. In the typical case, assume:

- first inverter: 30 ps for a rising or a falling output;
- second inverter: 10 ps for a rising or a falling output;
- a slow transistor multiplies its delay by 1.2, and a fast one by 0.8.

All these values are illustrative. Follow the two edges of a high pulse.

**The input rises.** The first output *falls*, which is NMOS work. The second output *rises*, which is PMOS work.

**The input falls.** The first output *rises* (PMOS). The second output *falls* (NMOS).

The delays of the start and the end of the pulse are:

$$
\begin{aligned}
\text{start} &= 30 \times \text{NMOS factor} \\
&\quad + 10 \times \text{PMOS factor} \\[4pt]
\text{end} &= 30 \times \text{PMOS factor} \\
&\quad + 10 \times \text{NMOS factor}
\end{aligned}
$$

| Corner | Start (ps) | End (ps) | Change of width = end - start |
|---|---|---|---|
| TT | 30.0 + 10.0 = 40 | 30.0 + 10.0 = 40 | 0 ps |
| SS | 36.0 + 12.0 = 48 | 36.0 + 12.0 = 48 | 0 ps |
| FF | 24.0 + 8.0 = 32 | 24.0 + 8.0 = 32 | 0 ps |
| SF | 36.0 + 8.0 = 44 | 24.0 + 12.0 = 36 | -8 ps |
| FS | 24.0 + 12.0 = 36 | 36.0 + 8.0 = 44 | +8 ps |

At SF the pulse starts later and ends earlier. It loses 8 ps in each buffer. Ten equal buffers take away 80 ps. A clock with $T$ = 500 ps should be high for 250 ps. At the end of the chain it is high for only 170 ps, which is 34 % of the period instead of 50 %.

{{#include diagrams/corner-pulse.html}}

Now look at the average delay at SF: (44 + 36) / 2 = 40 ps. This is exactly the typical value. **A measurement of average speed cannot see this chip.** And simulations at SS and FF alone report no change of width at all.

This is why the skewed corners exist. They matter most where the *balance* of the two transistor types matters:

- clock pulses, and circuits that use both clock edges;
- the input voltage at which a gate decides between 0 and 1;
- memory cells and latches, in which an NMOS and a PMOS work against each other.

**What the short pulse costs a path.** Take a half-cycle path (chapter 5) at the end of this chain. It starts at the rising edge and is captured at the falling edge, so it has only the high time. Assume that it needs 200 ps in total, including clock-to-Q and setup:

| Corner | High time | Setup slack |
|---|---|---|
| TT | 250 ps | 250 - 200<br>= **+50 ps** |
| SF | 250 - 80<br>= 170 ps | 170 - 200<br>= **-30 ps** |

For simplicity, the path itself is equally slow in both rows. A slower clock helps here. The buffers still take away about 80 ps, not a fixed percentage. So half a period must be at least 200 + 80 = 280 ps, and $T$ at least 560 ps.

## Official term or teaching label?

- **Common in industry:** process corner; TT, SS, FF, SF, FS; skewed or cross corner; NMOS-first order.
- **Differs between processes:** NN, SN, NS and "global" names; the distance of a corner from the centre; the letter order in some documents.
- **Teaching assumptions of this book:** the factors 1.2 and 0.8, and one factor for all gates. In a real process the factor depends on the cell, the voltage and the temperature.

## Silicon validation case

*This case is invented.*

**Symptom.** Out of 40 boards, 3 give wrong data on a link that captures on both clock edges. Every second bit is wrong. At 80 % of the clock frequency, all boards pass.

**First evidence.** Each die has a ring oscillator, a loop of inverters whose frequency shows how fast the gates are (chapter 19). The three bad boards read 101 %, 99 % and 100 % of the typical value. One engineer writes: "The process is typical, so the problem is not process related."

**Is this right?** No. A ring oscillator adds rising and falling delays. As the worked example shows, slow NMOS and fast PMOS can hide each other in the sum.

**Competing explanations.**

| Explanation | It predicts |
|---|---|
| Skewed process, SF or FS | Clock high time far from 50 % on bad dies, near 50 % on good ones |
| Bad clock source on the board | The error stays with the *board* when the chip is moved |
| Noise on the supply | Errors change with activity, and not only every second bit |

**Next measurement.** Measure the high time of the clock on a test output, on the 3 bad boards *and* on 3 good ones. If the chip has separate NMOS and PMOS monitors, read them. Then exchange the chips between one good and one bad board.

**Result.** The high time is 41 % on the bad parts and 49 to 51 % on the good parts. The error moves with the chip.

**What may we say now?** "The failure follows the die and correlates with the high time of the clock. This agrees with a skewed process." We may *not* yet say "SF is the cause". We should first show that restoring the high time, for example with a duty-cycle adjustment, removes the error.

## What software sees

- **Fuses or registers with process data.** Many chips store a speed grade or monitor value for each die. Read what the number measures. One "speed" number cannot show a skewed part.
- **Calibration that behaves differently by die.** A duty-cycle or driver-strength code near the end of its range on a few parts is an early warning. Log the code and not only "calibration passed".
- **Records.** Store the die identity, the monitor values and the voltage and temperature with every failure. Without them nobody can look for a relation later.

## Check yourself

<div class="quiz">

**1.** In NMOS-first order, which edge is late at FS?

- [ ] The rising output
- [ ] The falling output
- [ ] Both

<details><summary>Answer</summary>

- [x] The slow PMOS pulls the output up.
- [ ] The NMOS pulls it down, and here it is fast.
- [ ] That is SS.

</details>

</div>

<div class="quiz all">

**2.** "The die is SS." What is missing in this statement? Select all that are true.

- [ ] Whether SS was simulated, targeted or measured
- [ ] Which clock frequency was used
- [ ] Voltage and temperature

<details><summary>Answer</summary>

- [x] These are three different things with one name.
- [ ] A process corner does not depend on the clock.
- [x] A process corner alone does not give a delay.

</details>

</div>

<div class="quiz">

**3.** A circuit passes simulation at TT, SS and FF. Which problem can still be there?

- [ ] A path that is too slow when both types are slow
- [ ] Leakage that is too high when both types are fast
- [ ] A clock pulse that becomes too short

<details><summary>Answer</summary>

- [ ] SS covers this.
- [ ] FF covers this.
- [x] SF and FS move the two edges in opposite directions.

</details>

</div>

## Exercises

<div class="quiz all">

**1. Read the map.** Use the figure. Die A is halfway between TT and FS. Die B lies on the line from SS to FF, a little to the right of TT. For each one, compare the rising and falling delays with typical. Which die would you expect to be rarer in the example? Select all that are true.

- [ ] Die A has early falling outputs and late rising outputs
- [ ] Die B has late rising outputs
- [ ] Die A is rarer than die B in this example

<details><summary>Solution</summary>

- [x] Its NMOS is somewhat fast and its PMOS somewhat slow.
- [ ] Both of its transistor types are a little fast.
- [x] It lies outside the shaded area, which holds most of the dies.

**Die A:** its NMOS is somewhat fast and its PMOS somewhat slow. Falling outputs come early and rising outputs late.

**Die B:** both types are a little fast. Both edges come early by a similar amount.

Die A lies outside the shaded area, which holds most of the dies, so it is rarer in this example. This is a statement about the invented area. A real process needs measured data.

</details>

</div>

<div class="quiz all">

**2. Calculate a ring oscillator.** A ring has 5 equal inverters. In the typical case, each has 10 ps for a rising and 10 ps for a falling output. An edge must travel around the ring twice for one full period, so the period is 5 x (rising delay + falling delay). Use the factors 1.2 and 0.8, and find the period at all five corners. Select all that are true.

- [ ] The period at SS is 120 ps
- [ ] The ring separates SF from FS
- [ ] The ring cannot separate TT from FS
- [ ] The period at FF is 125 ps

<details><summary>Solution</summary>

- [x] 5 x (12 + 12).
- [ ] Both give 5 x (12 + 8) = 100 ps.
- [x] Both have 100 ps. A second monitor is needed that depends mostly on one transistor type.
- [ ] Fast gates make the period shorter: 80 ps.

| Corner | Period |
|---|---|
| TT | 5 x (10 + 10) = **100 ps** |
| SS | 5 x (12 + 12) = **120 ps** |
| FF | 5 x (8 + 8) = **80 ps** |
| SF | 5 x (8 + 12) = **100 ps** |
| FS | 5 x (12 + 8) = **100 ps** |

TT, SF and FS give the same period. The ring cannot separate them. A second monitor is needed that depends mostly on one transistor type.

The exact equality comes from the simple factors. In a real chip the values are only close, which is still a problem.

</details>

</div>

**3. Decide.** A report says: "Two NS parts fail at 0.90 V, and the TT parts pass." You can ask three questions before the meeting. What are they, and why?

<details><summary>Solution</summary>

A good set:

1. **What does NS mean in this process, and in which order?** It could be nominal NMOS with slow PMOS, or somebody's own abbreviation.
2. **How do we know that these parts are NS?** Were the wafers targeted, or were the dies measured?
3. **How many parts of each kind, and at which temperature?** Two parts are few. If the TT parts were tested warmer, two things changed at once.

Also good: "Is 0.90 V the setting of the supply, or was it measured at the chip?" (chapter 29).

</details>

[First milestone · step 10 of 14](power-delivery-ir-drop.md)
