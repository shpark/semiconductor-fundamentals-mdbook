# Setup, hold and clock-to-Q

**Question:** what does a flip-flop need from its input, and what does it promise at its output?

## Taking a photograph takes time

Chapter 3 said that a flip-flop looks at D "at the edge". No real circuit can look for zero time. In the two-latch flip-flop, the first door needs a moment to close. If D changes during that moment, the storage loop gets a mixture of old and new.

Think of a camera with a short exposure. If the subject moves *just before or just after* the click, the picture is blurred. So the flip-flop has two **requirements** for its input:

- **Setup time** ($t_{\text{setup}}$): D must already be stable for this time *before* the clock edge.
- **Hold time** ($t_{\text{hold}}$): D must stay stable for this time *after* the clock edge.

In return it makes a **promise** about its output:

- **Clock-to-Q delay**: after the edge, Q keeps its old value for at least **$t_{\text{cq,min}}$** and shows the new one after at most **$t_{\text{cq,max}}$**.

These are the contamination and propagation delay of chapter 2, with the *clock edge* as the starting point, not D. The drawing writes the four names on one line, for example tcq_max for $t_{\text{cq,max}}$.

{{#include diagrams/ch04-window.html}}

This book calls the interval from setup to hold the **forbidden window** for changes at D. *That is a teaching label.*

If the requirement is kept, the promise holds. If D changes inside the window, **the captured value is not guaranteed**. It may be the old value, the new value, or for a short time neither (chapter 8). It is not "always wrong". That makes the failure hard to find: it often works.

## Worked example

Use this illustrative flip-flop in the whole book: $t_{\text{setup}}$ = 30 ps, $t_{\text{hold}}$ = 28 ps, $t_{\text{cq,min}}$ = 25 ps, $t_{\text{cq,max}}$ = 50 ps. The clock edge arrives at 1,000 ps.

| What | Time |
|---|---|
| D must be stable from | 1,000 - 30 = 970 ps |
| D must be stable until | 1,000 + 28 = 1,028 ps |
| Q keeps the old value until at least | 1,000 + 25 = 1,025 ps |
| Q shows the new value at the latest | 1,000 + 50 = 1,050 ps |

The window in which D must be stable is 58 ps wide.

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

<div class="quiz all">

**1.** Which are requirements for the input D? Select all that are true.

- [ ] Setup time
- [ ] Clock-to-Q delay
- [ ] Hold time

<details><summary>Answer</summary>

- [x] D must be stable for this long before the edge.
- [ ] This is a promise about the output.
- [x] D must stay stable for this long after the edge.

</details>

</div>

<div class="quiz">

**2.** Setup time is 30 ps and hold time is 28 ps. D changes 5 ps after the edge. What is broken?

- [ ] Setup
- [ ] Hold
- [ ] Both
- [ ] Nothing, the edge has passed

<details><summary>Answer</summary>

- [ ] Setup looks at the time before the edge, and D was stable there.
- [x] D had to stay stable until 28 ps after the edge.
- [ ] D was stable before the edge, so setup is met.
- [ ] The flip-flop needs a stable D for 28 ps after the edge.

</details>

</div>

<div class="quiz">

**3.** D changed inside the window, but the flip-flop captured the correct value. What does this show?

- [ ] The timing is fine
- [ ] The window is specified too wide
- [ ] Only that it worked this time

<details><summary>Answer</summary>

- [ ] Another chip, voltage or temperature may give the other value.
- [ ] The window must cover all chips and conditions. One result says nothing about the others.
- [x] Not guaranteed does not mean always wrong.

</details>

</div>

## Exercises

<div class="quiz" data-at="262 455 616">

**1. Read the waveform.** The flip-flop of the worked example gets clock edges at 1,000, 1,500 and 2,000 ps. D starts as value V0 and changes three times. At which edge is the captured value not guaranteed? Select it in the figure or below.

{{#include diagrams/ch04-ex-edges.html}}

- [ ] 1,000 ps
- [ ] 1,500 ps
- [ ] 2,000 ps

<details><summary>Solution</summary>

- [ ] D changed at 955 ps, 45 ps before the edge. It captures V1.
- [x] D changed at 1,480 ps, only 20 ps before the edge, but 30 are needed.
- [ ] D changed at 2,060 ps, 60 ps after the edge, and only 28 are needed. It captures V2.

*Edge at 1,000.* The window is 970 to 1,028. D changed at 955, 45 ps before the edge, and does not change again until 1,480. Setup and hold are met. It captures **V1**.

*Edge at 1,500.* The window is 1,470 to 1,528. D changed at 1,480, only 20 ps before the edge, but 30 are needed. Setup is violated. The captured value is **not guaranteed**: V1 or V2.

*Edge at 2,000.* The window is 1,970 to 2,028. The changes at 1,480 and 2,060 are both outside. It captures **V2**. The change at 2,060 is 60 ps after the edge, more than the 28 ps needed for hold.

If the edge at 1,500 captured V1, then V2 appears one cycle late. In both cases, nothing reports the problem.

</details>

</div>

<div class="quiz">

**2. Calculate.** For the same flip-flop: (a) how wide is the interval in which D may change, if the clock period is 500 ps?

- [ ] 442 ps
- [ ] 470 ps
- [ ] 472 ps
- [ ] 558 ps

<details><summary>Solution</summary>

- [x] From 28 ps after one edge until 30 ps before the next: 500 - 28 - 30.
- [ ] This leaves out the hold time.
- [ ] This leaves out the setup time.
- [ ] Setup and hold time make the interval shorter, not longer.

</details>

</div>

<div class="quiz">

(b) Which share of the period is forbidden at 500 ps, and which at 1,000 ps?

- [ ] 11.6% at both
- [ ] 5.8% and 11.6%
- [ ] 6% and 3%
- [ ] 11.6% and 5.8%

<details><summary>Solution</summary>

- [ ] The window stays 58 ps wide while the period doubles.
- [ ] The other way round: a faster clock leaves relatively less room.
- [ ] This counts only the setup time.
- [x] The window is 58 ps wide: 58 / 500 and 58 / 1,000.

</details>

</div>

<div class="quiz">

**3. Decide.** An SPI device samples on the rising clock edge. It needs 5 ns setup and 3 ns hold. The clock is 20 MHz with equal high and low times. Software chooses when the sender changes its data. Ignore all delays. What do you choose?

- [ ] The rising edge
- [ ] The rising edge, with a slower clock
- [ ] The falling edge
- [ ] Either edge

<details><summary>Solution</summary>

- [ ] The data changes at the moment of sampling, but 3 ns of hold are needed.
- [ ] Data and sampling edge still move together, so hold is still violated.
- [x] The data is stable for 25 ns before and 25 ns after the sampling edge.
- [ ] Only one of them keeps the data stable after the sampling edge.

One period is 50 ns, so half a period is 25 ns.

*Change on the rising edge:* data changes at the moment of sampling. The time after the edge is 0 ns, and 3 ns are needed. Hold is violated on paper. In reality the controller's own output delay may add a few ns, so it may work on one board and fail on another.

*Change on the falling edge:* the data is stable 25 ns before the rising edge (5 needed) and 25 ns after it (3 needed). Both are met with 20 ns and 22 ns to spare.

Choose the falling edge. A lower clock would *not* repair the first choice, because data and sampling edge would still move together. Chapter 5 shows the same fact inside a chip.

</details>

</div>
