# Setup slack and hold slack

**Question:** when is a path between two flip-flops too slow, and when is it too fast?

## The race between two flip-flops

Nearly all digital logic has this form:

```text
              +-------------- long route (slowest) ----+
              |                                        |
 [FF A] Q ----+-------------- short route (fastest) ---+--> D [FF B]
   ^                                                            ^
   +------------------------- clock ----------------------------+
```

At a clock edge, FF A **launches** a new value. It runs through the logic to FF B, which **captures** it at the *next* edge. In this chapter the clock reaches both flip-flops at the same moment. Chapter 6 removes this simplification.

"Long route" and "short route" are teaching labels for the slowest and the fastest path between the two.

FF B has the two requirements of chapter 4. Each one gives a question.

**Setup: is the slowest new value early enough for the next edge?**

**Hold: is the fastest new value late enough, so that it does not disturb the edge that is happening now?**

The second question surprises most people. At the launching edge, FF B is busy too. It captures the *previous* value. If FF A's new value runs over the short route and arrives during FF B's hold time, it damages the capture of the old one.

## Slack: how much is left over

**Slack** is the time that is left after the requirement is met. Zero or positive slack passes. Negative slack is a **violation**.

```text
setup slack =  T  -  (tcq_max + tlogic_max + tsetup)

hold slack  =  (tcq_min + tlogic_min)  -  thold
```

Setup uses the *maximum* delays, and hold uses the *minimum* delays. The clock period T is in the first line only.

Keep two words apart. Setup *time* is a requirement of the cell, for example 30 ps. Setup *slack* is the result for one path, for example -5 ps. "Setup violation" means that the slack is negative. The requirement did not change.

## Worked example

Illustrative values, used again in chapters 6 to 9:

| Quantity | Value |
|---|---|
| T (2 GHz) | 500 ps |
| tcq_min / tcq_max | 25 / 50 ps |
| tlogic_min / tlogic_max | 10 / 425 ps |
| tsetup, thold | 30, 28 ps |

```text
latest arrival at FF B     50 + 425       =  475 ps
needed at the latest       500 - 30       =  470 ps
setup slack                470 - 475      =   -5 ps      VIOLATION

earliest arrival at FF B   25 + 10        =   35 ps
old value needed until     0 + 28         =   28 ps
hold slack                 35 - 28        =   +7 ps      pass
```

As a picture (not to scale):

```text
time (ps)     0        28   35                    470  475     500
              |        |    |                     |    |       |
CLK        ___~~~~~~~~~~~~~~~~~~~______________________________~~~~~~~~
D of FF B  == old value ====XXXXXXXXXXXXXXXXXXXXXXXXXXX= new value ====
              |< hold >|                          |<- setup -->|
```

The new value should be stable from 470 ps, but it can be late until 475 ps.

The shortest period that this path allows is 50 + 425 + 30 = 505 ps, so the highest clock is 1 / 505 ps = 1.98 GHz. In a whole block, the path with the smallest setup slack decides the clock. It is called the **critical path**.

## What a slower clock can and cannot do

Double the period to 1,000 ps:

```text
setup slack = 1,000 - 505 = +495 ps
hold slack  =    35 -  28 =   +7 ps      unchanged
```

Setup compares an edge with the *next* edge, so T matters. Hold compares things that happen around the *same* edge, so T does not matter. A hold violation cannot be repaired with a slower clock. A chip that has one may fail at every frequency.

(This is the ordinary case: both flip-flops use the same edge of the same clock. Special cases, such as launching on one edge and capturing on the opposite one, have other relations.)

## What software sees

- **The highest allowed clock frequency** in a data sheet is limited by the setup check of the critical path, with some extra margin.
- **Lowering the clock is a useful test.** If a failure disappears, a setup problem is possible. If it stays, setup is less likely. Chapter 7 makes this more careful.
- **There is no register for slack.** You learn it from the design team's reports, or you see its effects.

## Check yourself

1. Which check uses the fastest path?
2. A path has a setup slack of 0 ps. Does it pass?
3. Why is T not in the hold equation?

<details><summary>Answer</summary>

1. Hold. The danger there is that new data comes too early.
2. Yes, by definition. But nothing is left for effects that the numbers did not include.
3. The new value and the hold requirement belong to the same clock edge. The next edge plays no role.

</details>

## Exercises

**1. Read the waveform.** The drawing shows the clock and the D input of the capturing flip-flop for another path. tsetup = 40 ps, thold = 45 ps. Not to scale. Find both slacks.

```text
time (ps)     0             60                      730           800
              |             |                       |             |
CLK        ___~~~~~~~~~~~~~~~~~~~~________________________________~~~~~~~
D          == old value ====XXXXXXXXXXXXXXXXXXXXXXXX= new value =========
```

<details><summary>Solution</summary>

*Setup.* The next edge is at 800. D must be stable from 800 - 40 = 760 ps. It is stable from 730. Setup slack = 760 - 730 = **+30 ps**.

*Hold.* The old value must stay until 0 + 45 = 45 ps. It may change from 60. Hold slack = 60 - 45 = **+15 ps**.

Both pass. Notice that you did not need the separate clock-to-Q and logic delays. The arrival times at D already contain them.

</details>

**2. Calculate.** Three paths use the flip-flop of the worked example and T = 500 ps. Find both slacks for each path, the critical path, and the highest clock of the block.

| Path | tlogic_min | tlogic_max |
|---|---|---|
| P1 | 40 ps | 300 ps |
| P2 | 10 ps | 425 ps |
| P3 | 3 ps | 120 ps |

<details><summary>Solution</summary>

Setup slack = 500 - 50 - 30 - tlogic_max = 420 - tlogic_max. Hold slack = 25 - 28 + tlogic_min = tlogic_min - 3.

| Path | Setup slack | Hold slack |
|---|---|---|
| P1 | +120 ps | +37 ps |
| P2 | **-5 ps** | +7 ps |
| P3 | +300 ps | **0 ps** |

P2 is the critical path. The highest clock is 1 / 505 ps = 1.98 GHz. P3 passes hold with nothing to spare. The path with the most setup slack has the least hold slack, which is typical: a very short path is quick in both senses.

</details>

**3. Correct the report.** A colleague writes: "The setup time of this path is -5 ps. Please ask the cell library team to raise it to at least 0." Explain what is wrong. Name two changes that could really help.

<details><summary>Solution</summary>

The setup *time* is a property of the cell: +30 ps. The *slack* of the path is -5 ps. A larger setup time would make things worse: with 35 ps the slack would be -10 ps.

Changes that help are those that reduce the left-over demand or give more time. For example, make the slowest logic at least 5 ps faster, or run the block with a period of 505 ps or more. A cell with a smaller setup time or a faster clock-to-Q would help too, but that means choosing another cell, not editing a number.

</details>
