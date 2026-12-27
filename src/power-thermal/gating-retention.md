# Clock gating, power gating and retention

**Question:** a block has nothing to do for one millisecond. Should we switch it off?

## Three ways to rest

A resting block still costs something. How much depends on how deeply it rests.

**Clock gating.** Stop the clock of the block. Nothing switches, so its dynamic power is almost zero. The flip-flops keep their values, because the supply is still on. Leakage continues. The block can work again after a few clock cycles.

**Power gating.** Disconnect the supply of the block with large transistor switches, called **power switches** or sleep transistors. Now most leakage stops as well. But the flip-flops and memories in the block lose their contents. Before the block works again, the supply must return, the block must be reset, and the data must be restored.

**Retention.** Keep only what must be remembered. There are two common forms:

- special flip-flops with a small second storage cell on a supply that stays on;
- a memory whose voltage is lowered to a value that is just enough to hold the bits, but not to read or write them.

A block that is powered off has undefined outputs. **Isolation cells** at its border hold these signals at a safe value for the neighbours that are still working. The exact order of clock stop, isolation, save, switch-off and the way back is explained in [power-up, reset and power gating](../reset-power-sequence.md). This chapter asks when switching off is worth it.

| State | Dynamic power | Leakage | Contents | Way back |
|---|---|---|---|---|
| Running | yes | full | kept | |
| Clock gated | almost none | full | kept | very short |
| Retention | none | small | the retained part | medium |
| Power gated | none | very small | lost | long |

## Switching off is not free

Entering and leaving a deep state costs energy. Data are saved and restored. The capacitance of the block is charged again. During this time the block does no useful work.

So there is a shortest rest that is worth it. It is called the **break-even time**:

$$
t_{\text{break-even}} = \frac{E_{\text{extra}}}{P_{\text{saved}}}
$$

$E_{\text{extra}}$ is the extra energy for one entry and exit. $P_{\text{saved}}$ is the power saved while resting.

For a shorter rest, the deep state *wastes* energy.

## Worked example: how long must the rest be?

All values are invented. While it waits, the block has:

| State | Power while resting | Energy for one entry and exit |
|---|---|---|
| Clock gated | 0.50 W | about 0 |
| Retention | 0.05 W | 0.09 mJ |
| Power gated | 0.02 W | 0.90 mJ |

Milliwatt-seconds and millijoules are the same, so W x ms = mJ. The break-even times are:

| Choice | Extra energy / power saved |
|---|---|
| Retention instead of clock gating | 0.09 / (0.50 - 0.05)<br>= **0.20 ms** |
| Power gating instead of clock gating | 0.90 / (0.50 - 0.02)<br>= **1.9 ms** |
| Power gating instead of retention | (0.90 - 0.09) / (0.05 - 0.02)<br>= **27 ms** |

<figure class="diagram" style="--min:484px">
<svg class="dia" viewBox="31 22 541 296" style="max-width:541px" role="img" aria-labelledby="gr-be-t gr-be-d" xmlns="http://www.w3.org/2000/svg">
<title id="gr-be-t">Energy of three resting states against the length of the rest</title>
<desc id="gr-be-d">Horizontal axis: rest from 0 to 4 milliseconds. Vertical axis: energy from 0 to 2 millijoules. The clock-gated line starts at 0 and rises steeply to 2.0. The retention line starts at 0.09 and rises to 0.29. The power-gated line starts at 0.90 and rises to 0.98. The clock-gated line crosses retention at 0.2 milliseconds and power gating at 1.9 milliseconds.</desc>
<path class="grid" fill="none" d="M 200 260 L 200 30"/>
<path class="grid" fill="none" d="M 320 260 L 320 30"/>
<path class="grid" fill="none" d="M 440 260 L 440 30"/>
<path class="grid" fill="none" d="M 560 260 L 560 30"/>
<path class="grid" fill="none" d="M 80 160 L 560 160"/>
<path class="grid" fill="none" d="M 80 60 L 560 60"/>
<path class="wave" fill="none" d="M 80 30 L 80 260 L 560 260"/>
<path class="axis" fill="none" d="M 80 260 L 80 265"/>
<text class="num" x="80" y="281" text-anchor="middle">0</text>
<path class="axis" fill="none" d="M 200 260 L 200 265"/>
<text class="num" x="200" y="281" text-anchor="middle">1</text>
<path class="axis" fill="none" d="M 320 260 L 320 265"/>
<text class="num" x="320" y="281" text-anchor="middle">2</text>
<path class="axis" fill="none" d="M 440 260 L 440 265"/>
<text class="num" x="440" y="281" text-anchor="middle">3</text>
<path class="axis" fill="none" d="M 560 260 L 560 265"/>
<text class="num" x="560" y="281" text-anchor="middle">4</text>
<path class="axis" fill="none" d="M 75 260 L 80 260"/>
<text class="num" x="70" y="265" text-anchor="end">0</text>
<path class="axis" fill="none" d="M 75 160 L 80 160"/>
<text class="num" x="70" y="165" text-anchor="end">1</text>
<path class="axis" fill="none" d="M 75 60 L 80 60"/>
<text class="num" x="70" y="65" text-anchor="end">2</text>
<text x="320" y="305" text-anchor="middle">Length of the rest (ms)</text>
<text x="50.6" y="145" text-anchor="middle" transform="rotate(-90 50.6 145)">Energy (mJ)</text>
<path class="guide" fill="none" d="M 305 166 L 305 260"/>
<path class="wave" fill="none" d="M 80 260 L 560 60"/>
<path class="wave second" fill="none" d="M 80 251 L 560 231"/>
<path class="wave third" fill="none" d="M 80 170 L 560 162"/>
<circle class="dot" cx="104" cy="250" r="4"/>
<circle class="dot" cx="305" cy="166.2" r="4"/>
<text class="lab" x="440" y="98" text-anchor="end">clock gated</text>
<text class="lab" x="480" y="186" text-anchor="middle">power gated</text>
<text class="lab" x="480" y="224" text-anchor="middle">retention</text>
<text class="lab" x="294" y="152" text-anchor="end">1.9 ms</text>
<text class="lab" x="92" y="226" text-anchor="start">0.2 ms</text>
</svg>
<figcaption>The lowest line is the best choice for that length of rest. Retention and power gating cross much later, at 27 ms, outside this figure.</figcaption>
</figure>

For our rest of 1 ms: clock gating costs 0.50 mJ, retention 0.14 mJ and power gating 0.92 mJ. **Retention wins.** Full power gating would cost almost twice as much as doing nothing special.

Two warnings. First, the numbers change with temperature. A hot block leaks more, so more is saved, and the break-even time becomes shorter. Second, nobody tells the block how long the rest will be. The decision is a *prediction*, and a wrong one costs energy or response time.

## Waking up pulls current

When the power switches are turned on, the empty capacitance of the block fills. The charge is capacitance x voltage. For 100 nF and 0.80 V this is 80 nC.

$$
\begin{aligned}
\text{in 20 ns:}\quad &\frac{80\ \text{nC}}{20\ \text{ns}} = \res{4.0\ \text{A}} \\[4pt]
\text{in 400 ns:}\quad &\frac{80\ \text{nC}}{400\ \text{ns}} = \res{0.2\ \text{A}}
\end{aligned}
$$

This **inrush current** can pull down the voltage of *neighbours* that are working. Therefore the switches are turned on in groups, one after the other. The price is a longer wake-up time.

## Official term or teaching label?

- **Common in industry:** clock gating, power gating, power switch, retention flip-flop, isolation cell, break-even time, inrush current.
- **Differs between products:** the names of the states. "Idle", "sleep", "deep sleep", "standby" and "off" have no fixed meaning. Look for the table that says what is on, off and kept.
- **Assumptions:** all powers and energies; one break-even time without temperature.

## Silicon validation case

*This case is invented.*

**Symptom.** After sleep, a memory sometimes contains wrong bits. Sleeps of up to 0.1 ms never fail. Sleeps of 10 ms fail on 4 of 30 parts, only at 85 °C.

**Competing explanations.**

| Explanation | It predicts |
|---|---|
| Wrong order at entry or exit | Failures also after short sleeps |
| Some cells need a higher retention voltage | Same cells each time; better at a higher retention setting |
| The retention supply sinks slowly under high leakage | Dependence on the *length* of the sleep; many cells at once |

A wrong order acts on every entry and exit, so the length should not matter. This makes the first explanation weak. The second and third both fit "hot". The length speaks for the third.

**Next measurement.** Measure the retention rail during a 10 ms sleep at 85 °C. Record it with a high-resistance probe, so that the probe does not load the weak supply. In a second test, raise the retention setting by one step.

**Result.** On bad parts the rail sinks from 0.55 V to 0.43 V within about 1 ms. The small retention regulator cannot supply the hot leakage of these parts. A quick estimate agrees: if 1 mA is missing and the rail has 10 microfarad, it loses 0.001 x 0.001 / 0.00001 = 0.1 V in 1 ms.

**What we say.** "The bits are lost because the rail falls below the need of the cells." We do *not* say "bad memory cells": they were never given the promised voltage.

## What software sees

- **Registers that forgot.** After power gating, configuration registers have their reset values. The driver must write them again, unless hardware restores them. A typical bug: a block works after boot, but not after its first sleep.
- **Do not touch a sleeping block.** A read to a block without power may return a fixed value, an error, or never finish. This depends on the design.
- **Policy.** Count how often each state is entered and how long it lasted. Many very short sleeps mean that the prediction is bad.
- **Test the length.** Sleep tests need short, medium *and* long rests, hot and cold. A quick test loop checks only the first.

## Check yourself

<div class="quiz">

**1.** Which part of the power does clock gating not remove?

- [ ] The clock buffers behind the gate
- [ ] Leakage
- [ ] The flip-flops

<details><summary>Answer</summary>

- [ ] They stop too.
- [x] The supply stays on.
- [ ] Without a clock edge they do not switch.

</details>

</div>

<div class="quiz">

**2.** A block is power gated for a time shorter than the break-even time. What happened to the total energy?

- [ ] It fell, but only a little
- [ ] It stayed the same
- [ ] It increased

<details><summary>Answer</summary>

- [ ] Entry and exit cost more than the short rest saved.
- [ ] That is true exactly at the break-even time.
- [x] Compared with the shallower state.

</details>

</div>

<div class="quiz">

**3.** Why are the power switches not turned on all at once?

- [ ] To limit the inrush current
- [ ] To save switching energy
- [ ] To keep the register values

<details><summary>Answer</summary>

- [x] It could pull down the supply of blocks that are working.
- [ ] The charge is the same, fast or slow.
- [ ] They are already lost, unless retention cells keep them.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** A rest of 3 ms begins. Read the three energies. Which state is best, and how much does it save compared with clock gating?

- [ ] Power gated, 0.54 mJ
- [ ] Retention, 1.35 mJ
- [ ] Retention, 1.26 mJ

<details><summary>Solution</summary>

- [ ] It leaks least, but entry and exit cost 0.90 mJ.
- [ ] Entry and exit cost 0.09 mJ too.
- [x] 0.24 mJ against 1.50 mJ.

| State | Resting for 3 ms | Entry and exit | Energy |
|---|---|---|---|
| Clock gated | 0.50 x 3<br>= 1.50 mJ | about 0 | **1.50 mJ** |
| Retention | 0.05 x 3<br>= 0.15 mJ | 0.09 mJ | **0.24 mJ** |
| Power gated | 0.02 x 3<br>= 0.06 mJ | 0.90 mJ | **0.96 mJ** |

Retention is best and saves **1.26 mJ**.

</details>

</div>

<div class="quiz">

**2. Calculate.** At high temperature, the leakage of the block doubles: 1.00 W clock gated, 0.10 W in retention, 0.04 W power gated. The entry energies stay the same. Find the new break-even times for power gating against clock gating, and against retention.

- [ ] 1.9 and 27 ms
- [ ] 0.94 and 13.5 ms
- [ ] 0.94 and 15 ms
- [ ] 3.8 and 54 ms

<details><summary>Solution</summary>

- [ ] These are the values before the leakage doubled.
- [x] Both are half as long, because twice the power is saved.
- [ ] Retention also has an entry energy: 0.90 - 0.09.
- [ ] More leakage makes deep states worthwhile *sooner*.

| Power gating against | Extra energy / power saved |
|---|---|
| Clock gating | 0.90 / (1.00 - 0.04)<br>= **0.94 ms** |
| Retention | (0.90 - 0.09) / (0.10 - 0.04)<br>= **13.5 ms** |

Both are half as long as before. A sleep policy that was adjusted on a cold laboratory table is not the best one for a hot product.

</details>

</div>

**3. Diagnose.** An update changes the driver. Now a sensor block enters power gating between two readings. Average power rises from 210 to 260 mW. Readings come every 0.5 ms. All readings are correct. Explain, and propose two repairs.

<details><summary>Solution</summary>

The rest is shorter than 0.5 ms, probably much shorter than the break-even time (1.9 ms in our example). Each entry and exit costs more than it saves. With 2,000 cycles per second, an extra 50 mW means 50 / 2,000 = 0.025 mJ for each cycle more than before. Correct readings show that this is not a functional fault.

Repairs: use a shallower state for such short rests, or collect several readings in one go so that there are fewer and longer rests. In both cases, measure average power again and check the counters for the number of entries.

</details>
