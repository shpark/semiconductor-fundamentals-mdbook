# Capstone: the case of part 17

**Question:** one part of thirty fails. Can you find out why, prove it, and explain it to others?

This last chapter is one long exercise. It uses ideas from the whole book. **At each stage, stop, take paper, and answer before you open the solution.** The case, the parts and all numbers are invented.

## Stage 1: the first message

A colleague writes:

> Part 17 is broken. The self-test fails in the cold. The other 29 are fine. I think it is an SS part. Can we replace it and go on?

The chip controls an electric motor. Its core should run at 1.6 GHz with a regulator setting of 0.70 V, from -10 to 85 °C. The thirty parts were taken at random from one production lot.

**Your task.** What is fact here, and what is interpretation? Which four questions do you ask?

<details><summary>Solution</summary>

**Fact:** a self-test failed on part 17 in the cold. **Interpretation:** "broken", "SS". Even "the other 29 are fine" only means that they passed this test once.

Good questions:

1. Which part of the self-test fails, and is it always the same?
2. Which voltage was measured *at the chip*, and what was the temperature of the silicon?
3. Does the failure follow the part, the board or the station?
4. Does it pass at a slower clock, at a higher voltage, or when warm?

Do not throw the part away. It is the most valuable of the thirty.

</details>

## Stage 2: a fair comparison

You measure:

| | Part 17 on its board | Typical other part on its board |
|---|---|---|
| Regulator setting | 700 mV | 700 mV |
| Voltage at the regulator output, during the test | 700 mV | 700 mV |
| Voltage at the chip, at the same time | 689 mV | 697 mV |
| Current | 5.0 A | 5.0 A |

You also exchange the parts between the two boards. Part 17 fails on both. The lowest working voltage, *measured at the chip*, at 1.6 GHz and -10 °C is

- part 17: 720 mV;
- the other 29: mean 668 mV, sigma 9 mV.

**Your task.** (a) What is the path resistance of the two boards? (b) Is the board the cause? (c) How unusual is part 17?

<details><summary>Solution</summary>

(a) From the *measured* regulator output to the chip: 11 mV / 5 A = **2.2 mΩ**, and 3 mV / 5 A = **0.6 mΩ**. The setting alone would not be enough, because the real output can differ from it.

(b) No. The failure follows the part. But the board makes it 8 mV worse, and this deserves its own note. Two things can be wrong at once.

(c) (720 - 668) / 9 = **5.8 sigma**. For a bell curve, this is far less than one in a million. In 30 parts it is not a normal member of the group. It suggests another mechanism, or a part from an unusual process position.

</details>

## Stage 3: read the shmoo

{{#include figures/capstone-shmoo.html}}

**Your task.** Is the failure setup-like, hold-like, a wall or a hole? What does the shape exclude?

<details><summary>Solution</summary>

The boundary of part 17 is a slope, like that of the good part, but moved to the left by one step of 0.2 GHz in most rows. A slower clock helps, and more voltage helps.

So it is **setup-like**: the time is not enough. It excludes a same-edge hold violation, which a slower clock would not repair. It is not a wall, because at 0.65 V the part still works at 1.2 GHz. There is no hole.

"Setup-like" is not yet a cause. A slow path, a lower voltage, jitter, or a clock pulse that is too short all look like this.

</details>

## Stage 4: the monitors

The chip has the two ring oscillators of chapter 19:

- Ring A: period = $50N + 50P$. Typical 100 ps.
- Ring B: period = $80\,N + 20\,P$. Typical 100 ps.

Part 17 shows A = 100.5 ps and B = 112 ps, compared at the same voltage and temperature as the typical values.

**Your task.** Is it an SS part? Calculate $N$ and $P$.

<details><summary>Solution</summary>

$$
\begin{aligned}
\text{A:}\quad N + P &= 2.01 \\
P &= 2.01 - N \\[6pt]
\text{B:}\quad 80\,N + 20 \times (2.01 - N) &= 112 \\
60\,N + 40.2 &= 112 \\
N &= 71.8 / 60 = \res{1.197} \\
P &= \res{0.813}
\end{aligned}
$$

The NMOS is slow and the PMOS is fast. In NMOS-first order, the part lies in the **SF** direction, not SS. The average speed (ring A) is typical. Someone who reads only ring A would write "process normal".

</details>

## Stage 5: from corner to mechanism

The design team tells you: the failing part of the self-test uses a path that starts at the *rising* clock edge and is captured at the *falling* edge. So it has only the high time of the clock, not the whole period. The path needs 285 ps in total, including clock-to-Q and setup, at -10 °C and 0.70 V.

You measure the high time on a clock test output. Good parts: 50 % of the period. Part 17, at 1.6 GHz: 43 %.

**Your task.** (a) Calculate the slack for a good part and for part 17 at 1.6 GHz. (b) Predict the highest frequency at 0.70 V for both. (c) Do the predictions agree with the shmoo? (d) Why does SF shorten the high time?

<details><summary>Solution</summary>

(a) $T$ = 1 / 1.6 GHz = 625 ps. The slack is the high time minus the 285 ps of the path:

| Part | High time | Slack |
|---|---|---|
| Good part | 0.50 x 625<br>= 312.5 ps | 312.5 - 285<br>= **+27.5 ps** |
| Part 17 | 0.43 x 625<br>= 268.75 ps | 268.75 - 285<br>= **-16.25 ps** |

{{#include diagrams/capstone-half-cycle.html}}

(b) At 1.6 GHz, part 17 loses 312.5 - 268.75 = 43.75 ps of high time. The clock buffers take away about the same *time* at any frequency (chapter 17), so the percentage changes a little with the clock. The high time must be at least 285 ps. So half a period needs 285 ps in the good part, and 43.75 ps more in part 17:

| Part | Half period | Period | Highest clock |
|---|---|---|---|
| Good part | 285 ps | 570 ps | **1.75 GHz** |
| Part 17 | 285 + 43.75<br>= 328.75 ps | 657.5 ps | **1.52 GHz** |

(c) Yes. In the row at 0.70 V, the good part passes at 1.6 and fails at 1.8 GHz. Part 17 passes at 1.4 and fails at 1.6 GHz.

(d) As in chapter 17: in a chain of clock buffers with unequal stages, slow NMOS and fast PMOS delay the two clock edges differently. In such a chain the high pulse becomes shorter in the SF direction. Whether it becomes shorter or longer depends on the circuit.

**Why only in the cold?** The design team adds that this path uses high-$V_{\text{t}}$ gates. They reach temperature inversion at a higher voltage (chapter 36), so at 0.70 V this path is slower when cold. At 25 °C it needs only 262 ps. That is less than the 268.75 ps of part 17, so the part passes there.

We assumed the same 285 ps for both parts. In part 17 it may be a little different, because its transistors are different.

</details>

## Stage 6: prove it

The clock circuit has a duty-cycle adjustment with a code from 0 to 15. Firmware writes the fixed value 7 to all parts.

**Your task.** Design the test that turns "agrees with" into "is caused by". Include a prediction.

<details><summary>Solution</summary>

**A-B-A on part 17**, at 1.6 GHz, 0.70 V at the chip, -10 °C:

1. Code 7: high time 43 %, fails.
2. Raise the code until the high time is about 50 %. Prediction: it passes.
3. Back to code 7. Prediction: it fails again.

**The reverse on a good part:** lower the code until its high time is 43 %. Prediction: it fails like part 17, although its transistors are typical.

Result of the case: code 11 gives 49 % and passes 1,000 of 1,000 runs. Code 7 fails again. The good part with code 3 has 43 % and fails.

The last test is the strongest. It creates the failure in a healthy part with the suspected cause *only*.

**What is still open?** These tests ran with 0.70 V at the chip. On its own board, part 17 gets only 689 mV, and there the path is slower. With code 11, the slack at 0.70 V is 0.49 x 625 - 285 = +21.25 ps. How much of it is left at 689 mV is not known. So repeat the A-B-A on the original board before you say that the repair works there.

</details>

## Stage 7: how large is the problem?

**Your task.** (a) One of 30 parts failed. What can you say about production? (b) Which additional parts and tests do you ask for? (c) What is the repair?

<details><summary>Solution</summary>

(a) Measured: 3.3 %. With one failure, the upper limit (95 %) is about 4.7 / 30 = **16 %**. The estimate is very uncertain. It is valid only because the parts were taken at random, and only for their lot. Other lots may be different, so it is not yet a limit for all production. Both numbers are too high to ignore.

(b) Parts from the SF *and* FS wafers of a skew lot, with measured process data, cold and hot, at the lowest voltage. For FS, the *low* time may become too short, so look for paths that use it. Record the high time of all parts, not only pass or fail.

These parts are chosen on purpose. They test the mechanism, so do not count them in a failure rate. For the rate, ask for a separate random sample from several normal lots.

(c) Do not choose a new fixed code: it would help part 17 and harm FS parts. Firmware should **measure and adjust each part**, and repeat it if the temperature changes much. Then the margin should be measured again. In a later chip version, the path could get a whole period.

There is a second risk. Good parts have a mean Vmin of 668 mV and a sigma of 9 mV. At 697 mV this leaves 29 mV, or 3.2 sigma. On a board like that of part 17 it leaves 21 mV, or 2.3 sigma: about 1 in 100 normal parts could fail there. The clock repair does not solve this. The voltage setting and the board need their own review.

"Replace part 17" would have hidden the problem until production.

</details>

## Stage 8: write the report

**Your task.** Write at most 170 words for a reader who has not followed the case. Separate facts, conclusion, uncertainty and next steps.

<details><summary>Solution</summary>

One possible report:

> **Summary.** Part 17 (1 of 30) fails the self-test at 1.6 GHz, 0.70 V at the chip, -10 °C. The cause is a short clock high time (43 %, not 50 %).
>
> **Evidence.** The failure follows the part. The shmoo is setup-like. Monitors show slow NMOS, fast PMOS (SF, NMOS first). Half-cycle slack is -16 ps. At that voltage, 49 % passes and 43 % fails again. A typical part set to 43 % fails too.
>
> **Not known.** Production share: 1 of 30 from one lot (up to 16 % there). The repair at 689 mV on its board. FS parts.
>
> **Side finding.** Its board has 2.2 instead of 0.6 mΩ, which costs 8 mV. Good parts have only 21 mV margin there (2.3 sigma).
>
> **Next.** Per-part duty-cycle calibration in firmware. Retest part 17 on its board. Test SF and FS wafers, cold and hot, and random parts from several lots. Record every high time.

Check your own text: could a reader repeat the test? Is every sentence either a measurement or marked as a conclusion?

</details>

## Official term or teaching label?

- **Common:** duty cycle (the share of the period in which the clock is high), half-cycle path, duty-cycle adjustment or correction.
- **Invented:** the case, the monitors' formulas, all codes and numbers.

## What software sees

The bug was one constant in firmware: code 7 for everybody. It was tuned on typical parts and looked correct for months. Many "hardware" problems end in such a line, and many "software" problems end in a transistor. The useful skill is to follow the evidence across the border.

## Check yourself

<div class="quiz">

**1.** Which measurement contradicted "SS"?

- [ ] The failing voltage
- [ ] Ring A was typical
- [ ] The good part passed

<details><summary>Answer</summary>

- [ ] A slow part could fail there too.
- [x] An SS part would have a long period in ring A.
- [ ] This says nothing about the process of part 17.

</details>

</div>

<div class="quiz">

**2.** Why was the reverse test on the good part important?

- [ ] It showed that the good part has more margin
- [ ] It repaired part 17
- [ ] It showed that the short high time alone causes the failure

<details><summary>Answer</summary>

- [ ] That was already known.
- [ ] The test used the other part.
- [x] The good part failed too, with everything else unchanged.

</details>

</div>

If a stage was difficult, read again: stage 2, chapters 29 and 44; stage 3, chapter 38; stage 4, chapter 19; stage 5, chapters 5 and 17; stage 6, chapter 43.

## Exercises

<div class="quiz">

**1. Read the figure again.** At 0.75 V and 1.8 GHz the good part passes and part 17 fails. Is this in agreement with the explanation?

- [ ] No: a good path cannot pass where part 17 fails
- [ ] Yes, if the path needs between 234 and 278 ps at 0.75 V
- [ ] Yes, and it proves the explanation

<details><summary>Solution</summary>

- [ ] The good part has 44 ps more high time.
- [x] Plausible, because it needs 285 ps at 0.70 V. It is not an independent proof.
- [ ] It only agrees. Other explanations could agree too.

At 1.8 GHz the period is 556 ps. The high time is 278 ps for the good part and about 234 ps for part 17, because the clock buffers take away about 44 ps. A path that needs between 234 and 278 ps at 0.75 V explains both results. At 0.70 V it needs 285 ps, and more voltage makes it faster, so a value such as 250 ps is plausible. **It agrees.** It is not an independent proof.

</details>

</div>

<div class="quiz">

**2. Calculate.** An FS part has a high time of 57 %. Another path uses only the *low* time and needs 260 ps. What is its slack at 1.6 GHz? And with a corrected clock of 50 %?

- [ ] +96.25 ps, and +52.5 ps
- [ ] +8.75 ps, and +52.5 ps
- [ ] +8.75 ps, and +8.75 ps

<details><summary>Solution</summary>

- [ ] This path uses the *low* time, 43 %.
- [x] Without the correction it passes with little margin. Pass and fail alone would hide this.
- [ ] The correction gives the low time 50 % of the period.

With the high time of 57 %, the low time is 43 %. With the corrected clock, it is 50 %:

| Clock | Low time | Slack |
|---|---|---|
| Not corrected | 0.43 x 625<br>= 268.75 ps | 268.75 - 260<br>= **+8.75 ps** |
| Corrected | 0.50 x 625<br>= 312.5 ps | 312.5 - 260<br>= **+52.5 ps** |

Without the correction, the path passes, but with little margin. If only pass and fail are recorded, nobody sees it.

</details>

</div>

**3. Decide.** The project leader asks: "With 0.70 V at the chip, the new firmware passes on part 17 and on ten other parts, taken at random from the same lot. Can we ship on Monday?" Give an answer in four sentences.

<details><summary>Solution</summary>

For example: "The repair is proved for part 17 at 0.70 V at the chip, but not at the 689 mV that it gets on its own board. Ten random parts without a failure exclude only failure shares above about 26 % in this lot, and no FS part has been tested. The missing tests are part 17 on its own board, SF and FS parts, cold and hot, and random parts from other lots. I recommend to ship after these tests, or on Monday only to a group that accepts this written risk."

The number: $0.74^{10}$ is about 5 %. Part 17 does not count, because it was chosen for its failure. If the ten parts had been picked by hand, the 26 % would not be valid either.

</details>
