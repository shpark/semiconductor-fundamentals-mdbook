# Launch and capture skew

**Question:** what happens when the clock does not arrive everywhere at the same moment?

## The clock is a signal too

Chapter 5 assumed that one clock edge reaches both flip-flops together. But the clock travels through wires and gates like every other signal. To reach thousands of flip-flops it passes through a tree of buffers (gates that only copy and strengthen a signal), and the branches are never perfectly equal.

The difference in arrival time is **clock skew**:

```text
tskew  =  capture clock arrival  -  launch clock arrival
```

With this definition, **positive skew means that the capture clock comes later**. Some texts use the opposite sign. Always look for the definition before you use a number.

## Skew moves both checks

A late capture clock moves everything that belongs to FF B: its next capture edge, *and* its hold requirement at the present edge.

```text
setup slack =  (T + tskew)  -  (tcq_max + tlogic_max + tsetup)

hold slack  =  (tcq_min + tlogic_min)  -  (thold + tskew)
```

For setup, a later capture is a gift: more time. For hold it is a burden: FF B still needs the old value for longer.

## Worked example: +10 ps

Take the path of chapter 5: T = 500, clock-to-Q 25/50, logic 10/425, setup 30, hold 28 (all ps, illustrative). Now the capture clock is 10 ps late.

| | Setup slack | Hold slack |
|---|---|---|
| No skew | 500 - 505 = **-5 ps**, violation | 35 - 28 = **+7 ps**, pass |
| +10 ps | 510 - 505 = **+5 ps**, pass | 35 - 38 = **-3 ps**, violation |

The setup problem is repaired and a hold problem has appeared. **Skew did not create time. It moved 10 ps from the hold side to the setup side.**

The same result as a waveform (not to scale; use the times):

```text
time (ps)     0    10        35   38           475  480  500  510
              |    |         |    |            |    |    |    |
clock at A  __~~~~~~~~~~~~~~~~~~~~_______________________~~~~~~~~~~
clock at B  _______~~~~~~~~~~~~~~~~~~~~_______________________~~~~~
D of FF B   == old value ====XXXXXXXXXXXXXXXXXX= new value ========
                   |<--- hold --->|                 |<-setup->|
```

1. FF B captures the *old* value at 10 ps and needs it until 10 + 28 = **38 ps**.
2. The new value may arrive at 25 + 10 = **35 ps**. That is 3 ps too early.
3. The next capture edge is at **510 ps**. D must be stable from 510 - 30 = **480 ps**.
4. The slowest new value is stable at 50 + 425 = **475 ps**. That is 5 ps early enough.

## Is there a skew that passes both?

Write each check as a limit for the skew:

```text
setup:  tskew - 5 >= 0      ->   tskew >= +5 ps
hold:   7 - tskew >= 0      ->   tskew <= +7 ps
```

So any skew from +5 to +7 ps passes. This book calls the range the **safe skew window**. *That is a teaching label.* At +6 ps, both slacks are +1 ps.

Notice the sum of the two slacks:

```text
skew  0:   -5 + 7  =  2 ps
skew +6:   +1 + 1  =  2 ps
skew +10:  +5 - 3  =  2 ps
```

The sum is always 2 ps, because skew takes from one side exactly what it gives to the other. The sum is also the width of the window. If it is negative, *no* skew can save the path.

Designers do sometimes add skew on purpose. It is called **useful skew**. FF B also launches the next path, so a later clock at FF B takes the same time away from the setup check of that path. But a window of 2 ps is not a safe place to live: a small change in temperature is enough to leave it. Chapter 7 shows a better repair. You can try all of this in the [experiment](experiment.md).

## What software sees

- Nothing directly. Skew is designed into the chip, and no register shows it.
- A part of the chip can fail at every clock frequency because of skew, since it can cause a hold violation.
- Between separate chips, some controllers let software shift a clock or a data signal by small steps. That *is* a skew setting. The same trade applies: a shift that helps one side hurts the other.

## Check yourself

1. The capture clock arrives earlier than the launch clock. What is the sign of tskew in this book?
2. Which check improves when the capture clock comes later?
3. The sum of setup slack and hold slack of a path is -4 ps. Can skew repair it?

<details><summary>Answer</summary>

1. Negative.
2. Setup. Hold becomes worse by the same amount.
3. No. Skew only moves time from one side to the other. The sum stays -4 ps, so at least one check always fails.

</details>

## Exercises

**1. Read the waveform.** A different path: tsetup = 20 ps, thold = 20 ps. Find the clock period, the skew and both slacks. Not to scale; use the times.

```text
time (ps)     0     15        40                590 600   615
              |     |         |                 |   |     |
clock at A  __~~~~~~~~~~~~~~~~~~____________________~~~~~~~~~~~~
clock at B  ________~~~~~~~~~~~~~~~~~~____________________~~~~~~
D of FF B   == old value =====XXXXXXXXXXXXXXXXXX= new value ====
```

<details><summary>Solution</summary>

*Period:* clock A rises at 0 and 600, so T = **600 ps**. *Skew:* 15 - 0 = **+15 ps**.

*Setup:* the capture edge is at 615. D must be stable from 615 - 20 = 595 ps. It is stable from 590. Slack = **+5 ps**.

*Hold:* FF B captures the old value at 15 and needs it until 15 + 20 = 35 ps. D may change from 40. Slack = **+5 ps**.

Both slacks are equal, so this skew is exactly in the middle of the safe skew window. The window is 10 ps wide: from +10 to +20 ps.

</details>

**2. Calculate.** Use the path of the worked example again. (a) The capture clock is 10 ps *early*. Find both slacks. (b) The period is changed to 520 ps. What is the safe skew window now?

<details><summary>Solution</summary>

(a) tskew = -10. Setup slack = 490 - 505 = **-15 ps**. Hold slack = 35 - (28 - 10) = 35 - 18 = **+17 ps**. The sum is still 2 ps.

(b) Setup: 520 + tskew - 505 >= 0, so tskew >= -15 ps. Hold is unchanged: tskew <= +7 ps. The window is **-15 to +7 ps**, 22 ps wide. The 20 ps of extra period all went to the setup side. The hold limit did not move.

</details>

**3. Decide.** Two neighbouring flip-flops of a shift register are connected directly, so tlogic is 0 ps. Clock-to-Q is 25/50 ps and hold is 28 ps. The clock wire runs in the same direction as the data, so it reaches the second flip-flop 5 ps later. (a) Find the hold slack. (b) Compare two repairs: a delay gate in the data wire, or a clock wire that runs in the opposite direction, so that tskew becomes -5 ps.

<details><summary>Solution</summary>

(a) Hold slack = 25 + 0 - (28 + 5) = **-8 ps**. Violation.

(b) *Delay gate:* it needs a **minimum** delay of at least 8 ps, plus some margin. Setup has plenty of room in such a short path. It costs an extra gate for each bit.

*Reversed clock wire:* hold slack = 25 - (28 - 5) = **+2 ps**. It passes with no extra gate, but with little margin. Setup loses 10 ps compared with before, which does not matter here.

Either answer can be right. A common choice is the delay gate, because it does not change the clock for other flip-flops. A slower clock is not on the list, because it cannot help.

</details>
