# Launch and capture skew

**Question:** what happens when the clock does not arrive everywhere at the same moment?

## The clock is a signal too

Chapter 5 assumed that one clock edge reaches both flip-flops together. But the clock travels through wires and gates like every other signal. To reach thousands of flip-flops it passes through a tree of buffers (gates that only copy and strengthen a signal), and the branches are never perfectly equal.

The difference in arrival time is **clock skew**:

$$
\begin{aligned}
t_{\text{skew}} &=\ \text{capture clock arrival} \\
&\quad -\ \text{launch clock arrival}
\end{aligned}
$$

With this definition, **positive skew means that the capture clock comes later**. Some texts use the opposite sign. Always look for the definition before you use a number.

## Skew moves both checks

A late capture clock moves everything that belongs to FF B: its next capture edge, *and* its hold requirement at the present edge.

$$
\begin{aligned}
\text{setup slack} &= (T + t_{\text{skew}}) \\
&\quad - (t_{\text{cq,max}} + t_{\text{logic,max}} + t_{\text{setup}}) \\[4pt]
\text{hold slack} &= (t_{\text{cq,min}} + t_{\text{logic,min}}) \\
&\quad - (t_{\text{hold}} + t_{\text{skew}})
\end{aligned}
$$

For setup, a later capture is a gift: more time. For hold it is a burden: FF B still needs the old value for longer.

## Worked example: +10 ps

Take the path of chapter 5: $T$ = 500, clock-to-Q 25/50, logic 10/425, setup 30, hold 28 (all ps, illustrative). Now the capture clock is 10 ps late.

$$
\begin{blocks}
\text{setup slack} &= (\term{500}{period} + \key{10}{skew}) - (\term{50}{clock-to-Q} + \term{425}{logic} + \term{30}{setup}) = 510 - 505 = \res{+5\ \text{ps}} \\
\text{hold slack} &= (\term{25}{clock-to-Q} + \term{10}{logic}) - (\term{28}{hold} + \key{10}{skew}) = 35 - 38 = \res{-3\ \text{ps}}
\end{blocks}
$$

Compare this with the result of chapter 5:

| Skew | Setup slack | Hold slack |
|---|---|---|
| 0 | -5 ps | +7 ps |
| +10 ps | +5 ps | -3 ps |

Without skew, setup is violated and hold passes. With +10 ps, the setup problem is repaired and a hold problem has appeared. **Skew did not create time. It moved 10 ps from the hold side to the setup side.**

The same result as a waveform:

{{#include diagrams/ch06-skew.html}}

1. FF B captures the *old* value at 10 ps and needs it until 10 + 28 = **38 ps**.
2. The new value may arrive at 25 + 10 = **35 ps**. That is 3 ps too early.
3. The next capture edge is at **510 ps**. D must be stable from 510 - 30 = **480 ps**.
4. The slowest new value is stable at 50 + 425 = **475 ps**. That is 5 ps early enough.

## Is there a skew that passes both?

Write each check as a limit for the skew:

$$
\begin{aligned}
\text{setup:}\quad t_{\text{skew}} - 5 &\ge 0 \\
t_{\text{skew}} &\ge \res{+5\ \text{ps}} \\[4pt]
\text{hold:}\quad 7 - t_{\text{skew}} &\ge 0 \\
t_{\text{skew}} &\le \res{+7\ \text{ps}}
\end{aligned}
$$

So any skew from +5 to +7 ps passes. This book calls the range the **safe skew window**. *That is a teaching label.* At +6 ps, both slacks are +1 ps.

Notice the sum of the two slacks:

| Skew | Setup slack + hold slack |
|---|---|
| 0 | -5 + 7<br>= **2 ps** |
| +6 ps | 1 + 1<br>= **2 ps** |
| +10 ps | 5 - 3<br>= **2 ps** |

The sum is always 2 ps, because skew takes from one side exactly what it gives to the other. The sum is also the width of the window. If it is negative, *no* skew can save the path.

Designers do sometimes add skew on purpose. It is called **useful skew**. FF B also launches the next path, so a later clock at FF B takes the same time away from the setup check of that path. But a window of 2 ps is not a safe place to live: a small change in temperature is enough to leave it. Chapter 7 shows a better repair. You can try all of this in the [experiment](experiment.md).

## What software sees

- Nothing directly. Skew is designed into the chip, and no register shows it.
- A part of the chip can fail at every clock frequency because of skew, since it can cause a hold violation.
- Between separate chips, some controllers let software shift a clock or a data signal by small steps. That *is* a skew setting. The same trade applies: a shift that helps one side hurts the other.

## Check yourself

<div class="quiz">

**1.** The capture clock arrives earlier than the launch clock. What is the sign of $t_{\text{skew}}$ in this book?

- [ ] Positive
- [ ] Negative
- [ ] It has no sign

<details><summary>Answer</summary>

- [ ] Positive skew means that the capture clock comes later.
- [x] Skew is capture arrival minus launch arrival.
- [ ] The direction decides which check becomes harder.

</details>

</div>

<div class="quiz">

**2.** Which check improves when the capture clock comes later?

- [ ] Hold
- [ ] Both
- [ ] Setup

<details><summary>Answer</summary>

- [ ] The old value must then stay for longer.
- [ ] What one check gains, the other loses.
- [x] The new data has more time, and hold loses the same amount.

</details>

</div>

<div class="quiz">

**3.** The sum of setup slack and hold slack of a path is -4 ps. Can skew repair it?

- [ ] No
- [ ] Yes, with +4 ps
- [ ] Yes, with -4 ps

<details><summary>Answer</summary>

- [x] Skew only moves time from one side to the other. The sum stays -4 ps, so one check always fails.
- [ ] Setup gains 4 ps, but hold loses 4 ps.
- [ ] Hold gains 4 ps, but setup loses 4 ps.

</details>

</div>

## Exercises

<div class="quiz all">

**1. Read the waveform.** A different path: $t_{\text{setup}}$ = 20 ps, $t_{\text{hold}}$ = 20 ps. Find the clock period, the skew and both slacks. Select all that are true.

{{#include diagrams/ch06-ex-skew.html}}

- [ ] The period is 615 ps
- [ ] The skew is +15 ps
- [ ] The setup slack is +5 ps
- [ ] The hold slack is +20 ps

<details><summary>Solution</summary>

- [ ] Measure the period at one clock: 0 to 600 ps at A.
- [x] The clock at B rises 15 ps after the clock at A.
- [x] D must be stable from 615 - 20 = 595 ps and is stable from 590.
- [ ] This leaves out the skew. The old value is needed until 15 + 20 = 35 ps, so the slack is +5 ps.

*Period:* the clock at A rises at 0 and 600, so $T$ = **600 ps**. *Skew:* 15 - 0 = **+15 ps**.

*Setup:* the capture edge is at 615. D must be stable from 615 - 20 = 595 ps. It is stable from 590. Slack = **+5 ps**.

*Hold:* FF B captures the old value at 15 and needs it until 15 + 20 = 35 ps. D may change from 40. Slack = **+5 ps**.

Both slacks are equal, so this skew is exactly in the middle of the safe skew window. The window is 10 ps wide: from +10 to +20 ps.

</details>

</div>

<div class="quiz">

**2. Calculate.** Use the path of the worked example again. (a) The capture clock is 10 ps *early*. What are the setup and hold slacks?

- [ ] +5 and -3 ps
- [ ] -15 and -3 ps
- [ ] -15 and +17 ps

<details><summary>Solution</summary>

- [ ] This is a capture clock that is 10 ps late.
- [ ] An early capture clock helps hold.
- [x] Setup loses 10 ps and hold gains 10 ps. The sum is still 2 ps.

</details>

</div>

<div class="quiz">

(b) The period is changed to 520 ps. What is the safe skew window now?

- [ ] +5 to +27 ps
- [ ] -15 to +7 ps
- [ ] -5 to +17 ps

<details><summary>Solution</summary>

- [ ] The upper limit comes from hold, which does not contain the period.
- [x] The 20 ps of extra period all go to the setup side.
- [ ] The extra time is not shared between the two sides.

(a) $t_{\text{skew}}$ = -10. Setup slack = 490 - 505 = **-15 ps**. Hold slack = 35 - (28 - 10) = 35 - 18 = **+17 ps**. The sum is still 2 ps.

(b) Setup: $520 + t_{\text{skew}} - 505 \ge 0$, so $t_{\text{skew}} \ge -15$ ps. Hold is unchanged: $t_{\text{skew}} \le +7$ ps. The window is **-15 to +7 ps**, 22 ps wide. The 20 ps of extra period all went to the setup side. The hold limit did not move.

</details>

</div>

<div class="quiz">

**3. Decide.** Two neighbouring flip-flops of a shift register are connected directly, so $t_{\text{logic}}$ is 0 ps. Clock-to-Q is 25/50 ps and hold is 28 ps. The clock wire runs in the same direction as the data, so it reaches the second flip-flop 5 ps later. (a) What is the hold slack?

- [ ] -3 ps
- [ ] +2 ps
- [ ] -8 ps
- [ ] +17 ps

<details><summary>Solution</summary>

- [ ] This leaves out the skew.
- [ ] This has the skew with the wrong sign. A later capture clock makes hold harder.
- [x] 25 + 0 - (28 + 5).
- [ ] Hold uses the minimum clock-to-Q delay, 25 ps, not 50 ps.

</details>

</div>

<div class="quiz all">

(b) Which changes repair it? Select all that are true.

- [ ] A delay gate with a minimum of 10 ps in the data wire
- [ ] A slower clock
- [ ] A clock wire that runs in the opposite direction
- [ ] A delay gate with a maximum of 10 ps in the data wire

<details><summary>Solution</summary>

- [x] At least 8 ps are needed, so 2 ps remain.
- [ ] Hold does not depend on the period.
- [x] With a skew of -5 ps, the slack is 25 - (28 - 5) = +2 ps.
- [ ] Only the minimum counts for hold, and this says nothing about it.

(a) Hold slack = 25 + 0 - (28 + 5) = **-8 ps**. Violation.

(b) *Delay gate:* it needs a **minimum** delay of at least 8 ps, plus some margin. Setup has plenty of room in such a short path. It costs an extra gate for each bit.

*Reversed clock wire:* hold slack = 25 - (28 - 5) = **+2 ps**. It passes with no extra gate, but with little margin. Setup loses 10 ps compared with before, which does not matter here.

Either answer can be right. A common choice is the delay gate, because it does not change the clock for other flip-flops. A slower clock is not on the list, because it cannot help.

</details>

</div>
