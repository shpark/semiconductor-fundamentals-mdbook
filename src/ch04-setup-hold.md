# Setup, hold and clock-to-Q

**Question:** what does a flip-flop need from its input, and what does it promise at its output?

## Taking a photograph takes time

Chapter 3 said that a flip-flop looks at D "at the edge". No real circuit can look for zero time. In the two-latch flip-flop, the first door needs a moment to close. If D changes during that moment, the storage loop gets a mixture of old and new.

Think of a camera with a short exposure. If the subject moves *just before or just after* the click, the picture is blurred. So the flip-flop has two **requirements** for its input:

- **Setup time** (tsetup): D must already be stable for this time *before* the clock edge.
- **Hold time** (thold): D must stay stable for this time *after* the clock edge.

In return it makes a **promise** about its output:

- **Clock-to-Q delay**: after the edge, Q keeps its old value for at least **tcq_min** and shows the new one after at most **tcq_max**.

These are the contamination and propagation delay of chapter 2, with the *clock edge* as the starting point, not D.

```text
                 tsetup      thold
               |<------->|<------->|
 D     XXXXXXXX= must be stable ===XXXXXXXXXXXXXXXXXX
                         |
 CLK   __________________~~~~~~~~~~~~~~~~~~~~~~~~~~~~
                         |
 Q     = old value ==============XXXXXXXXXX= new value
                         |<----->|         |
                          tcq_min          |
                         |<---- tcq_max -->|

XXXX = may change
```

This book calls the interval from setup to hold the **forbidden window** for changes at D. *That is a teaching label.*

If the requirement is kept, the promise holds. If D changes inside the window, **the captured value is not guaranteed**. It may be the old value, the new value, or for a short time neither (chapter 8). It is not "always wrong". That makes the failure hard to find: it often works.

## Worked example

Use this illustrative flip-flop in the whole book: tsetup = 30 ps, thold = 28 ps, tcq_min = 25 ps, tcq_max = 50 ps. The clock edge arrives at 1,000 ps.

```text
D must be stable from   1,000 - 30  =    970 ps
                 until  1,000 + 28  =  1,028 ps      window: 58 ps
Q keeps the old value until at least  1,000 + 25  =  1,025 ps
Q shows the new value at the latest   1,000 + 50  =  1,050 ps
```

Now test three single changes of D:

| D changes at | Position | Result |
|---|---|---|
| 940 ps | 60 ps before the edge | Allowed. This edge captures the new value |
| 990 ps | 10 ps before the edge | Inside the window. Not guaranteed |
| 1,040 ps | 40 ps after the edge | Allowed. This edge captures the old value |

A change is never "bad" by itself. Only its distance to an edge matters.

## Who decides these numbers?

The designer of the flip-flop cell. The values are measured or simulated for each cell type, load, voltage and temperature, and stored in a library. For the engineer who uses the cell they are *given*. You cannot repair a problem by wishing for a smaller setup time. You can choose another cell, or change when D arrives.

Real cells can even have a negative setup or hold time, because of delays inside the cell. The window then moves to one side of the edge. The rules stay the same.

## The same idea on a board

Separate chips on a board have the same needs. A temperature sensor may be connected with **SPI** (Serial Peripheral Interface), a simple bus with a clock wire and data wires. Its data sheet gives setup and hold times too, usually in nanoseconds. If the sensor samples on the rising clock edge, its data input must be stable around that edge. SPI has *modes* for this reason: they choose which edge changes the data and which edge samples it.

## What software sees

- **No error bit.** A flip-flop does not report that its input moved. You see a wrong value, a rare hang, or nothing.
- **A mode or edge setting** for SPI and similar interfaces. A wrong choice puts the data change on the sampling edge. It may still work on your desk.
- **Setup and hold settings** in some controllers for external chips, counted in clock cycles. There, software really does choose when the data changes.

## Check yourself

1. Which two of setup time, hold time and clock-to-Q are requirements?
2. D changes 5 ps after the edge. Which requirement is broken?
3. A flip-flop captured the correct value although D changed inside the window. Does this show that the timing is fine?

<details><summary>Answer</summary>

1. Setup time and hold time. Clock-to-Q is a promise about the output.
2. Hold: D did not stay stable for 28 ps after the edge.
3. No. Not guaranteed does not mean always wrong. Another chip, voltage or temperature may give the other value.

</details>

## Exercises

**1. Read the waveform.** The flip-flop of the worked example gets clock edges at 1,000, 1,500 and 2,000 ps. D starts as value V0 and changes three times. Not to scale; use the times. For each edge, say whether setup and hold are met and what is captured.

```text
D       == V0 ====X===== V1 ==========X== V2 ==============X== V3 =====
                  955                 1480                 2060
CLK     _______________~~~~~~~__________~~~~~~~~______~~~~~~~~~~_______
                       1000             1500          2000
```

<details><summary>Solution</summary>

*Edge at 1,000.* The window is 970 to 1,028. D changed at 955, 45 ps before the edge, and does not change again until 1,480. Setup and hold are met. It captures **V1**.

*Edge at 1,500.* The window is 1,470 to 1,528. D changed at 1,480, only 20 ps before the edge, but 30 are needed. Setup is violated. The captured value is **not guaranteed**: V1 or V2.

*Edge at 2,000.* The window is 1,970 to 2,028. The changes at 1,480 and 2,060 are both outside. It captures **V2**. The change at 2,060 is 60 ps after the edge, more than the 28 ps needed for hold.

If V2 is still wanted, it arrives one cycle late, and nothing reported the problem at 1,500.

</details>

**2. Calculate.** For the same flip-flop: (a) how wide is the interval in which D may change, if the clock period is 500 ps? (b) Which share of the period is forbidden at 500 ps, and which at 1,000 ps?

<details><summary>Solution</summary>

(a) D may change from 28 ps after one edge until 30 ps before the next. 500 - 28 - 30 = **442 ps**.

(b) The window is 58 ps wide. 58 / 500 = **11.6%**. 58 / 1,000 = **5.8%**. The window has a fixed size in ps, so a faster clock leaves relatively less room.

</details>

**3. Decide.** An SPI device samples on the rising clock edge. It needs 5 ns setup and 3 ns hold. The clock is 20 MHz with equal high and low times. Software can make the sender change its data on the rising edge or on the falling edge. Compare both. Ignore all delays.

<details><summary>Solution</summary>

One period is 50 ns, so half a period is 25 ns.

*Change on the rising edge:* data changes at the moment of sampling. The time after the edge is 0 ns, and 3 ns are needed. Hold is violated on paper. In reality the controller's own output delay may add a few ns, so it may work on one board and fail on another.

*Change on the falling edge:* the data is stable 25 ns before the rising edge (5 needed) and 25 ns after it (3 needed). Both are met with 20 ns and 22 ns to spare.

Choose the falling edge. A lower clock would *not* repair the first choice, because data and sampling edge would still move together. Chapter 5 shows the same fact inside a chip.

</details>
