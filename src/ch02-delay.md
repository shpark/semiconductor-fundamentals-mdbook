# Delay has a minimum and a maximum

**Question:** why is one delay number not enough?

## Two different promises

Chapter 1 showed that a gate needs time. Imagine that an input changes at time 0. For the output there are two interesting moments:

- Until some time, the output **still shows the old value**. It has not started to react.
- After some later time, the output **shows the new value and stays there**.

Between them, the output may change, perhaps more than once. The two moments have names:

- **Contamination delay** (tcd): the *minimum* time before the output may *start* to change.
- **Propagation delay** (tpd): the *maximum* time until the output has *settled*.

```text
input    ______~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
               |
output   = old value ===XXXXXXXXXXX= new value ==
               |<- tcd->|          |
               |<------ tpd ------>|

XXXX = may be changing; do not trust it
```

Why keep both? They answer two opposite fears. "Is the new value there *yet*?" needs the maximum. "Is the old value *still* there?" needs the minimum. Chapter 5 turns these fears into two checks.

"Contamination delay" is common in textbooks. Timing tools usually say *minimum delay*.

## Where the spread comes from

- **Different routes.** One input change may reach the output through several chains of gates.
- **Different directions.** Rising and falling edges use different transistors.
- **Different conditions.** Temperature, supply voltage and manufacturing change every gate. Chapter 9 returns to this.

## Adding up a path

A **path** is one route through the logic. Its delay is a sum.

```text
                 minimum of the block  =  smallest path sum, using minimum gate delays
                 maximum of the block  =  largest path sum,  using maximum gate delays
```

These illustrative values are used in the rest of the chapter:

| Gate | Minimum | Maximum |
|---|---|---|
| Inverter | 5 ps | 8 ps |
| NAND | 8 ps | 14 ps |
| XOR | 12 ps | 20 ps |

An **XOR** outputs 1 when its two inputs are different.

### Worked example: two routes that meet again

Signal A goes to an XOR directly, and also through two inverters.

```text
 A ----+-------------------------->[     ]
       |                           [ XOR ]----> Y
       +-->[ INV ]-->[ INV ]------>[     ]
```

Two inversions cancel, so both XOR inputs carry the same value. Y should always be 0. But look at the times.

```text
short route:  XOR only               minimum  12 ps      maximum  20 ps
long route:   INV + INV + XOR        minimum  5+5+12 = 22 ps
                                     maximum  8+8+20 = 36 ps

block:        contamination delay = 12 ps      propagation delay = 36 ps
```

Let A rise at 100 ps, and let every gate have its maximum delay. The direct input tells the XOR first: "A is 1". The other input still says 0. The inputs are different, so Y becomes 1. Then the slow route arrives and Y returns to 0.

```text
A rises at                     100 ps
Y rises at    100 + 20      =  120 ps
Y falls at    100 + 36      =  136 ps
false pulse                 =   16 ps wide
```

This false pulse is a **glitch**. The logic is correct, and the final value is correct. Only the middle is wrong. Routes that split and meet again are called **reconvergent paths**, and they are in almost every circuit. (A real gate may swallow a very short pulse. The model here does not show that.)

So glitches are normal. The answer is not to remove them. It is to **look at the output only after it has settled**. This is the job of the clock.

## What software sees

- Normally nothing. Glitches are gone before anybody looks at the result.
- You do see them when a combinational signal (one that comes straight from gates, with no storage) is used where *every change counts*: as a clock, a reset, a "write now" signal, or an **interrupt**, which is a signal that makes a processor stop and react. Then a false pulse is a real event.
- A delay in a data sheet with "min" and "max" columns has two meanings. Use the maximum to decide how long to wait. Use the minimum to decide how long the old value can still be trusted.

## Check yourself

1. Which delay tells you when the output may be used?
2. Which delay tells you how long the old output is still safe?
3. The final value of a block is correct, but its output pulses once on the way. Is the logic design wrong?

<details><summary>Answer</summary>

1. The propagation delay, the maximum.
2. The contamination delay, the minimum.
3. No. A glitch is a normal result of routes with different delays. It becomes a problem only if something reacts to it.

</details>

## Exercises

**1. Read the waveform.** The input changes once, at 0 ps. The output is drawn from one measurement. Not to scale; use the times.

```text
time (ps)       0        18     25     33          47
                |        |      |      |           |
input     ______~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
output    _______________~~~~~~~_______~~~~~~~~~~~~_________
```

(a) When does the output first change, and when has it settled? (b) How many times does it change? (c) May you write "contamination delay = 18 ps, propagation delay = 47 ps" into a data sheet?

<details><summary>Solution</summary>

(a) First change at 18 ps, settled at 47 ps.

(b) Four times: at 18, 25, 33 and 47 ps. It starts at 0 and ends at 0, so here every change belongs to a glitch.

(c) No. This is one measurement, of one input change, on one chip, at one temperature. It shows only that the true minimum is *at most* 18 ps and the true maximum is *at least* 47 ps. Other input values or conditions can be faster or slower.

</details>

**2. Calculate a block.** A block has two routes from input to output. Route P is NAND, XOR. Route Q is INV, NAND, XOR, INV. Use the gate table. Find the minimum and maximum of each route and of the block.

<details><summary>Solution</summary>

```text
route P   minimum   8 + 12          = 20 ps
          maximum  14 + 20          = 34 ps
route Q   minimum   5 + 8 + 12 + 5  = 30 ps
          maximum   8 + 14 + 20 + 8 = 50 ps
```

Block: contamination delay = min(20, 30) = 20 ps. Propagation delay = max(34, 50) = 50 ps. The two numbers come from *different* routes. This is common, and it means that you can often change one without the other.

</details>

**3. Decide.** A processor puts an address on several wires. A decoder, made of gates, recognises the address of a timer. The decoder output goes directly to the timer's "write now" input, which reacts to every rising edge. Sometimes the timer is overwritten although no program addressed it. Explain a likely cause and propose a fix.

<details><summary>Solution</summary>

When the address changes, its bits arrive at the decoder at slightly different times. For a moment the decoder sees an address that nobody requested. If that address selects the timer, the output pulses. An input that reacts to edges takes the glitch as a real write.

Fix: do not use the raw decoder output as an event. Store it in a flip-flop first (chapter 3 explains this circuit), so that it is looked at only after it has settled.

To support the diagnosis, check whether the false writes happen only when certain address bits change together. A software delay between accesses would not help, because the pulse comes from the address change itself.

</details>
