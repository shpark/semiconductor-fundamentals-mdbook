# Latches and flip-flops

**Question:** how does a circuit remember a bit, and at which moment does it decide what to remember?

## A loop that holds a value

The gates of chapter 1 forget. When the input changes, the output follows. To remember, a circuit must feed its output back to its own input.

```text
      +--->[ INV ]---+
      |              |          Left wire 1 -> right wire 0 -> left wire 1 ...
      +---[ INV ]<---+          The loop confirms itself for as long as it has power.
```

This loop has two stable states: left = 1, or left = 0. That is one bit. What is missing is a door to put a new value in.

## The latch: a door that stays open

A **D latch** has a data input D, an enable input EN and an output Q.

- While EN is 1, the door is open. Q follows D. The latch is **transparent**.
- While EN is 0, the door is closed. The loop holds the last value.

(Some latches are transparent while EN is 0. Always check.)

A latch reacts to a **level**. If D changes three times while the door is open, Q changes three times.

## The flip-flop: one look at an edge

Often we want exactly one decision per clock cycle. Take two latches with opposite doors:

```text
            open while CLK = 0            open while CLK = 1
  D ------->[ first latch  ]---- m ------>[ second latch ]-------> Q
```

- While CLK is 0, the first latch follows D. The second is closed, so Q is steady.
- When CLK rises, the first latch closes and keeps the last D. The second opens and shows it at Q.
- While CLK is 1, changes at D are stopped at the first door.

From outside, the circuit takes one look at D, at the **rising edge**. This is an **edge-triggered D flip-flop**. It is one common way to build one; others exist. Edge means the moment of change. A flip-flop for the falling edge is also possible.

CLK is the **clock**: a signal that switches between 0 and 1 at a steady rhythm. The time from one rising edge to the next is the **period**, T. The number of periods per second is the **frequency**: 1 / T. A period of 2 ns is a frequency of 500 MHz.

## Worked example: one waveform, two readings

One character is 1 ns. Q starts at 0. We ignore all delays in this example, so that only the *rule* is visible.

```text
time (ns)  0         10        20        30        40        50        60
           |         |         |         |         |         |         |
CLK / EN   __________~~~~~~~~~~__________~~~~~~~~~~__________~~~~~~~~~~
D          ______________~~~_________~~~~~~~~~~~~~~~~~~________________
Q latch    ______________~~~_____________~~~~~~~~~~~~~~~~~~~~__________
Q flop     ______________________________~~~~~~~~~~~~~~~~~~~~__________
```

D is high from 14 to 17 ns and from 26 to 44 ns.

| Time | What happens | Latch | Flip-flop |
|---|---|---|---|
| 10 | CLK rises, D = 0 | opens, Q = 0 | captures 0 |
| 14-17 | D pulses | open: Q pulses too | ignores it |
| 20 | CLK falls | closes, keeps 0 | nothing |
| 26 | D rises | closed: ignores it | nothing |
| 30 | CLK rises, D = 1 | opens, Q = 1 | captures 1 |
| 44 | D falls | closed: keeps 1 | nothing |
| 50 | CLK rises, D = 0 | opens, Q = 0 | captures 0 |

The only difference in this drawing is the pulse at 14 ns. The latch let it through. That is why most logic uses flip-flops: between two edges, the logic may glitch as much as it likes.

Latches are not "bad flip-flops". They are smaller, and they are useful in memories, clock gates and some fast designs. In a latch-based design, a slow stage can use a part of the next open phase. This is called **time borrowing**, and this book does not need it.

## Registers

A **register** in hardware is a group of flip-flops with the same clock. A 32-bit register that software can write is usually 32 flip-flops, plus logic for the address. Reading a status register returns what a set of flip-flops captured at some earlier edge. It is a photograph, not a live picture.

## What software sees

- A status pulse that is shorter than the distance between two clock edges can be missed by the flip-flop. A pulse that was captured can still be over before firmware reads the register. For that second case, hardware often adds a **sticky** bit, which stays 1 until firmware clears it.
- If a block's clock is stopped, its flip-flops capture nothing. A register write may be lost, or the bus may wait for ever. Turn on the clock first.
- After power-on, a flip-flop holds an unknown value until reset or the first capture. This is why "reset value: undefined" appears in register manuals.

## Check yourself

1. D changes while a latch is transparent. What does Q do?
2. D changes in the middle of the high phase of a rising-edge flip-flop's clock. What does Q do?
3. Why do glitches between clock edges normally do no harm?

<details><summary>Answer</summary>

1. Q follows D.
2. Nothing. Q changes only as a result of a rising edge.
3. The flip-flops look only at the edge. If the logic has settled by then, the false values are never stored.

</details>

## Exercises

**1. Read the waveform.** D is high from 8 to 13, from 18 to 35, and from 55 ns onwards. Ignore delays. Q starts at 0. Give all changes of Q for (a) a latch that is transparent while CLK is 1, and (b) a rising-edge flip-flop.

```text
time (ns)  0         10        20        30        40        50        60
           |         |         |         |         |         |         |
CLK / EN   __________~~~~~~~~~~__________~~~~~~~~~~__________~~~~~~~~~~
D          ________~~~~~_____~~~~~~~~~~~~~~~~~____________________~~~~~
```

<details><summary>Solution</summary>

(a) Latch. At 10 it opens and D is 1: Q = 1. At 13 D falls: Q = 0. At 18 D rises: Q = 1. At 20 it closes and holds 1. At 30 it opens, D is still 1: no change. At 35 D falls: Q = 0. At 40 it closes and holds 0. At 50 it opens, D = 0: no change. At 55 D rises: Q = 1. **Changes: 10, 13, 18, 35, 55.**

(b) Flip-flop. Look only at the edges. At 10, D = 1. At 30, D = 1. At 50, D = 0. **Q rises at 10 and falls at 50.**

```text
time (ns)  0         10        20        30        40        50        60
           |         |         |         |         |         |         |
Q latch    __________~~~_____~~~~~~~~~~~~~~~~~____________________~~~~~
Q flop     __________~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~__________
```

</details>

**2. Calculate.** Three flip-flops are connected in a row, with the same 500 MHz clock and no logic between them. A new value is captured by the first one at edge 0. When does the third one capture it? Ignore clock-to-Q.

<details><summary>Solution</summary>

One period is 1 / 500 MHz = 2 ns. The first captures at edge 0. At that same edge, the second still captures the *old* value of the first. It captures the new one at edge 1, and the third captures it at edge 2.

2 edges x 2 ns = **4 ns** after the first capture. A row like this is called a shift register or, if there is logic between the stages, a pipeline.

</details>

**3. Decide.** To save power, a designer stops a clock with an AND gate: `gated = CLK and EN`. CLK is high from 10 to 20 ns. EN falls at 13 ns. (a) What does the gated clock look like? (b) Why is this dangerous? (c) How does a latch that is transparent while CLK is *low* solve it, when it is placed in the EN path?

<details><summary>Solution</summary>

(a) It is high from 10 to 13 ns only: a 3 ns pulse in place of a 10 ns pulse.

(b) Flip-flops need a clock pulse of a minimum width. With a pulse that is too short, some may capture and others not, so the block's state is not guaranteed.

(c) While CLK is high, the latch is closed. The change of EN at 13 ns waits at the door, and the pulse keeps its full width, 10 to 20 ns. At 20 ns CLK falls, the latch opens and passes EN = 0. The next pulse, at 30 ns, does not appear at all. The clock is stopped between pulses and never inside one. This is the usual idea of a clock gating cell.

</details>
