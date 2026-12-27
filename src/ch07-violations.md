# Violations and fixes

**Question:** which change helps which check, and how do you recognise the problem from outside?

## Two illnesses, two treatments

| | Setup violation | Hold violation |
|---|---|---|
| In one sentence | New data comes too late | New data comes too early |
| Caused by | The slowest path | The fastest path |
| Slower clock | Helps | Does not help |
| Typical repair | Make the slow path faster, or give it more time | Make the fast path slower |

**Repairs for setup**, each with its price:

- *Slower clock:* simple, but the whole block loses speed.
- *Less or faster logic:* takes design work, or larger gates that use more power.
- *Pipelining:* cut the path with a flip-flop in the middle. The clock can be fast, but the result comes one or more cycles later.
- *Higher supply voltage:* gates usually become faster, but power and heat rise. It must stay within the allowed limits.

**Repair for hold:** add delay to the *minimum* path, normally with buffers. The price is area, some power, and care not to damage setup.

A hold violation in a finished chip is serious. There is usually no setting that repairs it. This is why hold is checked with great care before manufacturing.

## Worked example: where to put the buffer

Return to the +10 ps case of chapter 6: setup slack +5 ps, hold slack -3 ps. Add a buffer with 5 ps minimum and 9 ps maximum delay (illustrative).

{{#include diagrams/ch07-buffer.html}}

*Position 1.* The fastest delay rises by 5 ps. The slowest route does not contain the buffer.

$$
\begin{blocks}
\text{hold slack} &= (\term{25}{clock-to-Q} + \term{10}{logic} + \key{5}{buffer}) - (\term{28}{hold} + \term{10}{skew}) = 40 - 38 = \res{+2\ \text{ps}} \\
\text{setup slack} &= \term{510}{capture edge} - (\term{50}{clock-to-Q} + \term{425}{logic} + \term{30}{setup}) = 510 - 505 = \res{+5\ \text{ps}}
\end{blocks}
$$

Both checks pass.

*Position 2.* Both routes get slower. The hold slack is again +2 ps, but the slowest route now contains the buffer too:

$$
\begin{blocks}
\text{setup slack} &= \term{510}{capture edge} - (\term{50}{clock-to-Q} + \term{425}{logic} + \key{9}{buffer} + \term{30}{setup}) = 510 - 514 = \res{-4\ \text{ps}}
\end{blocks}
$$

This is a setup violation. The same buffer is a repair in one place and a new fault in the other. Hold gains only its *minimum* delay, while setup pays its *maximum*. (We assume that the short route stays the fastest and the long route the slowest.)

Notice also what position 1 did that skew could not do. The sum of the slacks rose from 2 to 7 ps. Skew only moves time. Narrowing the difference between the fastest and slowest path really creates room.

## Recognising a violation from outside

You often have only a finished chip, a clock setting and a voltage setting. Change one thing at a time.

| Observation | Suggests |
|---|---|
| Fails at high frequency, passes at a lower one | Setup |
| Same frequency passes with slightly more voltage | Setup, if a slower clock helps too. If it does not: a circuit with a minimum voltage, such as a memory, or hold at very low voltage (chapter 37) |
| Fails only at higher voltage, at every frequency | Hold is a candidate (chapter 38) |
| Fails at every frequency | Hold, or something that is not timing at all: a design error, a broken wire, a wrong setting |
| Fails rarely and at random, between two blocks with unrelated clocks | Clock domain crossing (chapter 8) |
| Only some chips fail | Small margin, or damage |

The word is *suggests*. A lower clock also reduces power, heat and voltage dips. So "slower helps" is also true for a weak power supply. A test pattern may also run differently at a different speed. Collect several observations before you name a cause.

Stay within the limits in the data sheet when you change voltage or frequency.

## What software sees

- A failure without an error message: a wrong result, a hang, a crash in a different place each time.
- **Useful things to log:** chip identity, clock, voltage, temperature, and which test failed with which data. A timing problem depends on all of them.
- **A bug that disappears when you add a print statement** is often a software race. But it can also be a change in activity and therefore in temperature and voltage. Do not decide too early.

## Check yourself

<div class="quiz">

**1.** Why does a hold repair use the buffer's minimum delay in the calculation?

- [ ] The minimum is easier to measure
- [ ] In the worst case for hold, the buffer adds only its minimum
- [ ] The maximum would make setup fail

<details><summary>Answer</summary>

- [ ] Both come from the library.
- [x] Hold is about the earliest possible arrival.
- [ ] Setup has its own check, with the maximum.

</details>

</div>

<div class="quiz">

**2.** Which repair makes the clock faster but delivers the result later?

- [ ] A faster cell type
- [ ] A buffer in the short route
- [ ] Pipelining

<details><summary>Answer</summary>

- [ ] The result then comes earlier too.
- [ ] This repairs hold and does not make the clock faster.
- [x] Each stage is shorter, but the result passes through more stages.

</details>

</div>

<div class="quiz">

**3.** A chip fails at all frequencies. What does this show?

- [ ] A hold violation is possible, and so are other causes
- [ ] It is a hold violation
- [ ] It is a setup violation

<details><summary>Answer</summary>

- [x] A logic error, a broken connection or a wrong setting look the same.
- [ ] The symptom fits, but it fits other causes as well.
- [ ] A setup violation usually disappears when the clock is slow enough.

</details>

</div>

## Exercises

<div class="quiz all">

**1. Read the waveform.** $t_{\text{setup}}$ = 30 ps, $t_{\text{hold}}$ = 28 ps, no skew. Find both slacks and name the violation. What is the shortest period that repairs it? Select all that are true.

{{#include diagrams/ch07-ex-setup.html}}

- [ ] The setup slack is -10 ps
- [ ] The hold slack is negative
- [ ] The shortest period is 570 ps
- [ ] With this period, the hold slack grows by 10 ps

<details><summary>Solution</summary>

- [x] D must be stable from 560 - 30 = 530 ps, but is stable only from 540.
- [ ] The old value is needed until 28 ps and stays until 32 ps: +4 ps.
- [x] 540 + 30 ps.
- [ ] The hold slack is +4 ps at any period.

*Setup:* D must be stable from 560 - 30 = 530 ps. It is stable from 540. Slack = **-10 ps**: a setup violation.

*Hold:* the old value is needed until 28 ps. D may change from 32. Slack = **+4 ps**: pass.

The shortest period is 540 + 30 = **570 ps**. The hold slack stays +4 ps at any period.

</details>

</div>

<div class="quiz">

**2. Calculate a pipeline.** A path has $t_{\text{logic,max}}$ = 900 ps. $T$ = 500 ps, $t_{\text{cq,max}}$ = 50 ps, $t_{\text{setup}}$ = 30 ps, no skew. The logic can be cut into equal parts with flip-flops between them. How many parts are needed, and how many extra cycles does the result take?

- [ ] 2 parts, 1 extra cycle
- [ ] 3 parts, 3 extra cycles
- [ ] 3 parts, 2 extra cycles
- [ ] 4 parts, 3 extra cycles

<details><summary>Solution</summary>

- [ ] Every stage pays clock-to-Q and setup again: 50 + 450 + 30 = 530 ps.
- [ ] Three parts need only two additional flip-flop stages.
- [x] Each stage needs 50 + 300 + 30 = 380 ps.
- [ ] This works too, but three parts already have a slack of +120 ps.

Each stage needs 50 + (its logic) + 30 ps.

| Parts | Setup slack |
|---|---|
| (a) 1 | 500 - (50 + <span class="key">900</span> + 30)<br>= 500 - 980 = **-480 ps** |
| (b) 2 | 500 - (50 + <span class="key">450</span> + 30)<br>= 500 - 530 = **-30 ps** |
| (c) 3 | 500 - (50 + <span class="key">300</span> + 30)<br>= 500 - 380 = **+120 ps** |

(d) Three parts need two additional flip-flop stages, so the result comes **2 cycles later** than with a single stage.

Two parts are not enough, although 900 / 2 = 450 is less than 500. Every stage pays clock-to-Q and setup again. A new result can still leave the pipeline in every cycle.

</details>

</div>

**3. Diagnose three boards.** What do you suspect for each, and what is your next test?

| Board | 0.2 GHz | 0.8 GHz | 1.0 GHz | 1.0 GHz with 30 mV more |
|---|---|---|---|---|
| X | pass | pass | fail | pass |
| Y | fail | fail | fail | fail |
| Z | rare, random errors | rare, random errors | somewhat more of them | somewhat more of them |

Board Z has errors only when data arrives from a sensor with its own clock.

<details><summary>Solution</summary>

*X: setup is likely.* It needs more time or faster gates. Next: find the exact limit at two voltages, and repeat warm and cold. Also check the supply voltage during the test, because a weak supply can look the same.

*Y: setup is unlikely.* It would need a path slower than 5 ns. Hold is possible, but so are a logic error, a broken connection or a wrong setting. Next: run the same test on a second board. If all boards fail in the same way, suspect the design or the setting first. If only this one fails, suspect damage or a chip with thin hold margin.

*Z: suspect the crossing between the two clocks.* A slower clock makes the errors rarer, but there is no frequency at which they stop, and they follow the data from the unrelated clock. Next: look at how the signal enters the clock domain. This is the subject of chapter 8. Another frequency changes the rate, but it does not repair the crossing.

</details>

[First milestone · step 8 of 14](ch09-sta-pvt.md)
