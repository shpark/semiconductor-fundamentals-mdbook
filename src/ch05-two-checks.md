# Setup slack and hold slack

**Question:** when is a path between two flip-flops too slow, and when is it too fast?

## The race between two flip-flops

Nearly all digital logic has this form (FF means flip-flop):

{{#include diagrams/ch05-path.html}}

At a clock edge, FF A **launches** a new value. It runs through the logic to FF B, which **captures** it at the *next* edge. In this chapter the clock reaches both flip-flops at the same moment. Chapter 6 removes this simplification.

"Long route" and "short route" are teaching labels for the slowest and the fastest path between the two.

FF B has the two requirements of chapter 4. Each one gives a question.

**Setup: is the slowest new value early enough for the next edge?**

**Hold: is the fastest new value late enough, so that it does not disturb the edge that is happening now?**

The second question surprises most people. At the launching edge, FF B is busy too. It captures the *previous* value. If FF A's new value runs over the short route and arrives during FF B's hold time, it damages the capture of the old one.

## Slack: how much is left over

**Slack** is the time that is left after the requirement is met. Zero or positive slack passes. Negative slack is a **violation**.

$$
\begin{aligned}
\text{setup slack} &= T - (t_{\text{cq,max}} + t_{\text{logic,max}} + t_{\text{setup}}) \\[4pt]
\text{hold slack} &= (t_{\text{cq,min}} + t_{\text{logic,min}}) - t_{\text{hold}}
\end{aligned}
$$

Here $t_{\text{cq}}$ is the clock-to-Q delay. Drawings write the same names on one line, for example tcq_max for $t_{\text{cq,max}}$.

Setup uses the *maximum* delays, and hold uses the *minimum* delays. The clock period $T$ is in the first line only.

Keep two words apart. Setup *time* is a requirement of the cell, for example 30 ps. Setup *slack* is the result for one path, for example -5 ps. "Setup violation" means that the slack is negative. The requirement did not change.

## Worked example

Illustrative values, used again in chapters 6 to 9:

| Quantity | Value |
|---|---|
| $T$ (2 GHz) | 500 ps |
| $t_{\text{cq,min}}$ / $t_{\text{cq,max}}$ | 25 / 50 ps |
| $t_{\text{logic,min}}$ / $t_{\text{logic,max}}$ | 10 / 425 ps |
| $t_{\text{setup}}$, $t_{\text{hold}}$ | 30, 28 ps |

Setup check at FF B:

$$
\begin{blocks}
\text{latest arrival} &= \term{50}{clock-to-Q} + \term{425}{logic} = 475\ \text{ps} \\
\text{needed at the latest} &= \term{500}{next edge} - \term{30}{setup} = 470\ \text{ps} \\
\text{setup slack} &= 470 - 475 = \res{-5\ \text{ps}}
\end{blocks}
$$

The setup slack is negative: a violation.

Hold check at FF B:

$$
\begin{blocks}
\text{earliest arrival} &= \term{25}{clock-to-Q} + \term{10}{logic} = 35\ \text{ps} \\
\text{old value needed until} &= \term{0}{same edge} + \term{28}{hold} = 28\ \text{ps} \\
\text{hold slack} &= 35 - 28 = \res{+7\ \text{ps}}
\end{blocks}
$$

The hold check passes. As a picture:

{{#include diagrams/ch05-slacks.html}}

The new value should be stable from 470 ps, but it can be late until 475 ps.

The shortest period that this path allows is 50 + 425 + 30 = 505 ps, so the highest clock is 1 / 505 ps = 1.98 GHz. In a whole block, the path with the smallest setup slack decides the clock. It is called the **critical path**.

## What a slower clock can and cannot do

Double the period to 1,000 ps:

$$
\begin{aligned}
\text{setup slack} &= 1{,}000 - 505 = \res{+495\ \text{ps}} \\[4pt]
\text{hold slack} &= 35 - 28 = \res{+7\ \text{ps}}
\end{aligned}
$$

The hold slack is unchanged.

Setup compares an edge with the *next* edge, so $T$ matters. Hold compares things that happen around the *same* edge, so $T$ does not matter. A hold violation cannot be repaired with a slower clock. A chip that has one may fail at every frequency.

This is the ordinary case: both flip-flops use the same edge of the same clock. A path can also start at a rising edge and be captured at the next *falling* edge. It is called a **half-cycle path**, and it has only the high time of the clock. Its setup slack is the high time minus clock-to-Q, logic and setup time. So the shape of the clock matters too, not only $T$. Chapter 17 shows an example.

## What software sees

- **The highest allowed clock frequency** in a data sheet is limited by the setup check of the critical path, with some extra margin.
- **Lowering the clock is a useful test.** If a failure disappears, a setup problem is possible. If it stays, setup is less likely. Chapter 7 makes this more careful.
- **There is no register for slack.** You learn it from the design team's reports, or you see its effects.

## Check yourself

<div class="quiz">

**1.** Which check uses the fastest path?

- [ ] Setup
- [ ] Hold
- [ ] Both

<details><summary>Answer</summary>

- [ ] Setup asks whether the slowest new value is early enough.
- [x] The danger there is that new data comes too early.
- [ ] Setup uses the maximum delays.

</details>

</div>

<div class="quiz">

**2.** A path has a setup slack of 0 ps. What does this mean?

- [ ] A violation
- [ ] The requirement is met, with nothing to spare
- [ ] The setup time of the cell is 0 ps

<details><summary>Answer</summary>

- [ ] Only negative slack is a violation.
- [x] Nothing is left for effects that the numbers did not include.
- [ ] Setup time belongs to the cell, slack to the path.

</details>

</div>

<div class="quiz">

**3.** Why is $T$ not in the hold equation?

- [ ] Hold time is much shorter than $T$
- [ ] Both events belong to the same clock edge
- [ ] The fastest path has no clock-to-Q delay

<details><summary>Answer</summary>

- [ ] The size does not matter. Even a long hold time would not bring $T$ into the equation.
- [x] The new value starts at this edge, and the old one is needed just after it. The next edge plays no role.
- [ ] It has one: the hold check uses its minimum.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the waveform.** The drawing shows the clock and the D input of the capturing flip-flop for another path. $t_{\text{setup}}$ = 40 ps, $t_{\text{hold}}$ = 45 ps. Find both slacks.

{{#include diagrams/ch05-ex-slacks.html}}

- [ ] Setup +70 ps, hold +60 ps
- [ ] Setup +30 ps, hold +15 ps
- [ ] Setup -30 ps, hold -15 ps
- [ ] Setup +30 ps, hold +60 ps

<details><summary>Solution</summary>

- [ ] This leaves out the setup time and the hold time.
- [x] D is stable 30 ps before 760 and stays 15 ps longer than 45.
- [ ] The sizes are right, but the data is early enough and stays long enough. Slack is positive.
- [ ] This leaves out the hold time.

*Setup.* The next edge is at 800. D must be stable from 800 - 40 = 760 ps. It is stable from 730. Setup slack = 760 - 730 = **+30 ps**.

*Hold.* The old value must stay until 0 + 45 = 45 ps. It may change from 60. Hold slack = 60 - 45 = **+15 ps**.

Both pass. Notice that you did not need the separate clock-to-Q and logic delays. The arrival times at D already contain them.

</details>

</div>

<div class="quiz all">

**2. Calculate.** Three paths use the flip-flop of the worked example and $T$ = 500 ps. Find both slacks for each path, then select all that are true.

| Path | $t_{\text{logic,min}}$ | $t_{\text{logic,max}}$ |
|---|---|---|
| P1 | 40 ps | 300 ps |
| P2 | 10 ps | 425 ps |
| P3 | 3 ps | 120 ps |

- [ ] P2 is the critical path
- [ ] P3 violates hold
- [ ] The block can run at 2 GHz
- [ ] The path with the most setup slack has the least hold slack

<details><summary>Solution</summary>

- [x] Its setup slack is the smallest: -5 ps.
- [ ] Its hold slack is 0 ps. That is no violation, but nothing is left.
- [ ] P2 needs a period of 505 ps, so the highest clock is 1.98 GHz.
- [x] P3 has +300 and 0 ps. A very short path is quick in both senses.

$$
\begin{aligned}
\text{setup slack} &= 500 - 50 - 30 - t_{\text{logic,max}} \\
&= 420 - t_{\text{logic,max}} \\[4pt]
\text{hold slack} &= 25 - 28 + t_{\text{logic,min}} \\
&= t_{\text{logic,min}} - 3
\end{aligned}
$$

| Path | Setup slack | Hold slack |
|---|---|---|
| P1 | +120 ps | +37 ps |
| P2 | **-5 ps** | +7 ps |
| P3 | +300 ps | **0 ps** |

P2 is the critical path. The highest clock is 1 / 505 ps = 1.98 GHz. P3 passes hold with nothing to spare. The path with the most setup slack has the least hold slack, which is typical: a very short path is quick in both senses.

</details>

</div>

<div class="quiz all">

**3. Correct the report.** A colleague writes: "The setup time of this path is -5 ps. Please ask the cell library team to raise it to at least 0." Which changes could really help? Select all that are true.

- [ ] A larger setup time
- [ ] Slowest logic that is 5 ps faster
- [ ] More delay on the shortest route
- [ ] A period of 505 ps
- [ ] Another cell with a shorter clock-to-Q delay

<details><summary>Solution</summary>

- [ ] This makes it worse: with 35 ps the slack would be -10 ps.
- [x] The slack becomes 0 ps.
- [ ] This helps hold, not setup.
- [x] The path gets the 5 ps that it lacks.
- [x] The data starts earlier. This means choosing another cell, not editing a number.

The setup *time* is a property of the cell: +30 ps. The *slack* of the path is -5 ps. A larger setup time would make things worse: with 35 ps the slack would be -10 ps.

Changes that help are those that shorten the time that the path needs or give more time. For example, make the slowest logic at least 5 ps faster, or run the block with a period of 505 ps or more. A cell with a smaller setup time or a faster clock-to-Q would help too, but that means choosing another cell, not editing a number.

</details>

</div>
