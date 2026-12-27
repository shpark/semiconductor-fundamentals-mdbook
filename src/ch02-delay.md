# Delay has a minimum and a maximum

**Question:** why is one delay number not enough?

## Two different promises

Chapter 1 showed that a gate needs time. Imagine that an input changes at time 0. For the output there are two interesting moments:

- Until some time, the output **still shows the old value**. It has not started to react.
- After some later time, the output **shows the new value and stays there**.

Between them, the output may change, perhaps more than once. The two moments have names:

- **Contamination delay** ($t_{\text{cd}}$): the *minimum* time before the output may *start* to change.
- **Propagation delay** ($t_{\text{pd}}$): the *maximum* time until the output has *settled*.

The drawing writes these names on one line: tcd and tpd.

{{#include diagrams/ch02-two-delays.html}}

Why keep both? They answer two opposite fears. "Is the new value there *yet*?" needs the maximum. "Is the old value *still* there?" needs the minimum. Chapter 5 turns these fears into two checks.

"Contamination delay" is common in textbooks. Timing tools usually say *minimum delay*.

## Where the spread comes from

- **Different routes.** One input change may reach the output through several chains of gates.
- **Different directions.** Rising and falling edges use different transistors.
- **Different conditions.** Temperature, supply voltage and manufacturing change every gate. Chapter 9 returns to this.

## Adding up a path

A **path** is one route through the logic. Its delay is a sum.

$$
\begin{aligned}
&\text{minimum of the block} \\
&\quad =\ \text{smallest path sum,} \\
&\quad \phantom{=}\ \text{using minimum gate delays} \\[4pt]
&\text{maximum of the block} \\
&\quad =\ \text{largest path sum,} \\
&\quad \phantom{=}\ \text{using maximum gate delays}
\end{aligned}
$$

These illustrative values are used in the rest of the chapter:

| Gate | Minimum | Maximum |
|---|---|---|
| Inverter | 5 ps | 8 ps |
| NAND | 8 ps | 14 ps |
| XOR | 12 ps | 20 ps |

An **XOR** outputs 1 when its two inputs are different.

### Worked example: two routes that meet again

Signal A goes to an XOR directly, and also through two inverters.

{{#include diagrams/ch02-reconvergent.html}}

Two inversions cancel, so both XOR inputs carry the same value. Y should always be 0. But look at the times.

| Route | Gates | Minimum | Maximum |
|---|---|---|---|
| Short | XOR | 12 ps | 20 ps |
| Long | INV + INV + XOR | 5 + 5 + 12 = 22 ps | 8 + 8 + 20 = 36 ps |

For the block, the contamination delay is 12 ps and the propagation delay is 36 ps.

Let A rise at 100 ps, and let every gate have its maximum delay. The direct input tells the XOR first: "A is 1". The other input still says 0. The inputs are different, so Y becomes 1. Then the slow route arrives and Y returns to 0.

{{#include diagrams/ch02-glitch.html}}

Y rises at 100 + 20 = 120 ps and falls at 100 + 36 = 136 ps. This false pulse of 16 ps is a **glitch**. The logic is correct, and the final value is correct. Only the middle is wrong. Routes that split and meet again are called **reconvergent paths**, and they are in almost every circuit. (A real gate may swallow a very short pulse. The model here does not show that.)

So glitches are normal. The answer is not to remove them. It is to **look at the output only after it has settled**. This is the job of the clock.

## What software sees

- Normally nothing. Glitches are gone before anybody looks at the result.
- You do see them when a combinational signal (one that comes straight from gates, with no storage) is used where *every change counts*: as a clock, a reset, a "write now" signal, or an interrupt. Then a false pulse is a real event.
- A delay in a data sheet with "min" and "max" columns has two meanings. Use the maximum to decide how long to wait. Use the minimum to decide how long the old value can still be trusted.

## Check yourself

<div class="quiz">

**1.** Which delay tells you when the output may be used?

- [ ] The propagation delay
- [ ] The contamination delay
- [ ] The average of both

<details><summary>Answer</summary>

- [x] It is the maximum: after it, the output has settled.
- [ ] After it the output may *begin* to change.
- [ ] Some changes take longer than the average.

</details>

</div>

<div class="quiz">

**2.** Which delay tells you how long the old output is still safe?

- [ ] The propagation delay
- [ ] The contamination delay
- [ ] The delay of the longest route

<details><summary>Answer</summary>

- [ ] By then the old value may be long gone.
- [x] It is the minimum: before it, nothing changes at the output.
- [ ] The first change comes over the shortest route.

</details>

</div>

<div class="quiz">

**3.** The final value of a block is correct, but its output pulses once on the way. What do you conclude?

- [ ] The logic design is wrong
- [ ] One gate is defective
- [ ] It matters only if something reacts to the pulse

<details><summary>Answer</summary>

- [ ] The final value is correct. Different delays are enough for a glitch.
- [ ] Healthy gates make glitches too.
- [x] A glitch is a normal result of routes with different delays.

</details>

</div>

## Exercises

<div class="quiz" data-at="371.9 439.7 517.2 652.8">

**1. Read the waveform.** The input changes once, at 0 ps. The output is drawn from one measurement. (a) At which change has the output settled? Select it in the figure or below.

{{#include diagrams/ch02-ex-glitches.html}}

(a) When does the output first change, and when has it settled? (b) How many times does it change? (c) May you write "contamination delay = 18 ps, propagation delay = 47 ps" into a data sheet?

- [ ] 18 ps
- [ ] 25 ps
- [ ] 33 ps
- [ ] 47 ps

<details><summary>Solution</summary>

- [ ] This is only the first change.
- [ ] The output is at its final value, but it leaves it again at 33 ps.
- [ ] The output is 1 here, and it ends at 0.
- [x] After it nothing changes any more.

</details>

</div>

<div class="quiz">

(b) What may you write into a data sheet after this measurement?

- [ ] Contamination delay 18 ps, propagation delay 47 ps
- [ ] Contamination delay at least 18 ps, propagation delay at most 47 ps
- [ ] Neither value

<details><summary>Solution</summary>

- [ ] Another input value, chip or temperature may be faster or slower.
- [ ] The other way round: one measurement cannot exclude faster or slower cases.
- [x] One measurement shows only that the minimum is at most 18 ps and the maximum at least 47 ps.

(a) First change at 18 ps, settled at 47 ps.

(b) Four times: at 18, 25, 33 and 47 ps. It starts at 0 and ends at 0, so here every change belongs to a glitch.

(c) No. This is one measurement, of one input change, on one chip, at one temperature. It shows only that the true minimum is *at most* 18 ps and the true maximum is *at least* 47 ps. Other input values or conditions can be faster or slower.

</details>

</div>

<div class="quiz">

**2. Calculate a block.** A block has two routes from input to output. Route P is NAND, XOR. Route Q is INV, NAND, XOR, INV. Use the gate table. What are the minimum and maximum of the block?

- [ ] 20 and 34 ps
- [ ] 30 and 50 ps
- [ ] 20 and 50 ps
- [ ] 50 and 84 ps

<details><summary>Solution</summary>

- [ ] These are the values of route P alone.
- [ ] These are the values of route Q alone.
- [x] The minimum comes from route P and the maximum from route Q.
- [ ] The routes run side by side, so their delays do not add.

| Route | Minimum | Maximum |
|---|---|---|
| P | 8 + 12 = 20 ps | 14 + 20 = 34 ps |
| Q | 5 + 8 + 12 + 5 = 30 ps | 8 + 14 + 20 + 8 = 50 ps |

Block: contamination delay = $\min(20, 30)$ = 20 ps. Propagation delay = $\max(34, 50)$ = 50 ps. The two numbers come from *different* routes. This is common, and it means that you can often change one without the other.

</details>

</div>

<div class="quiz">

**3. Decide.** A processor puts an address on several wires. A decoder, made of gates, recognises the address of a timer. The decoder output goes directly to the timer's "write now" input, which reacts to every rising edge. Sometimes the timer is overwritten although no program addressed it. Which repair do you choose?

- [ ] A software delay between two accesses
- [ ] A flip-flop between the decoder and the timer
- [ ] Faster gates in the decoder

<details><summary>Solution</summary>

- [ ] The pulse comes from the address change itself, however long you wait before it.
- [x] The decoder output is then looked at only after it has settled.
- [ ] The address bits still arrive at different times, so a short pulse remains possible.

When the address changes, its bits arrive at the decoder at slightly different times. For a moment the decoder sees an address that nobody requested. If that address selects the timer, the output pulses. An input that reacts to edges takes the glitch as a real write.

Fix: do not use the raw decoder output as an event. Store it in a flip-flop first (chapter 3 explains this circuit), so that it is looked at only after it has settled.

To support the diagnosis, check whether the false writes happen only when certain address bits change together. A software delay between accesses would not help, because the pulse comes from the address change itself.

</details>

</div>
