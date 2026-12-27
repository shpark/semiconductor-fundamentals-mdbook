# Metastability and clock domain crossing

**Question:** what if the input has no relation to the clock at all?

## A button does not know your clock

Until now, data came from a flip-flop with the same clock, so we could calculate its arrival. A person who presses a button does not wait for a clock edge. Sooner or later, the change falls into the forbidden window of chapter 4. No calculation can prevent it.

All flip-flops that share a clock, or have clocks with a known relation, form a **clock domain**. A signal that goes from one domain to an unrelated one makes a **clock domain crossing (CDC)**. Buttons, sensors and other chips with their own clock are all outside your domain. Their signals are **asynchronous**: they have no fixed relation to your clock.

## Balanced on a hilltop

The storage loop of chapter 3 has two stable states, like a ball in one of two valleys. Between them is a hilltop. If D changes at a very unlucky moment, the loop may start almost exactly on the top. It falls to one side in the end, but nobody can say when, or to which side.

This condition is called **metastability**. While it lasts, Q may have a voltage in the middle, or change late. Two gates that read this Q may even disagree about its value.

{{#include diagrams/ch08-undecided.html}}

Both final values are acceptable for a button: this edge or the next one, it does not matter. The danger is the *undecided time*.

## The two-flip-flop synchronizer

We cannot prevent metastability. We can **wait**. The chance that the loop is still undecided falls very quickly with time. So let one flip-flop take the risk, and let a second one look at the result a full cycle later.

{{#include diagrams/ch08-synchronizer.html}}

This is the **two-flip-flop synchronizer**. It makes failure rare. It does not make it impossible. The price is a delay of one to two cycles, and it is not always the same number.

## How rare? A worked example

A common model for the mean time between failures (MTBF) is

$$
\text{MTBF} = \frac{e^{t_{\text{r}} / \tau}}{T_{\text{w}} \times f_{\text{clock}} \times f_{\text{data}}}
$$

- **$e^{t_{\text{r}} / \tau}$** grows very fast: each extra $\tau$ of settling time multiplies the MTBF by $e$, about 2.7.
- **$t_{\text{r}}$** is the time available to settle: roughly the period minus clock-to-Q and the setup time of FF 2.
- **$\tau$** (tau) and **$T_{\text{w}}$** describe the flip-flop: how fast it decides, and how wide its critical window is.
- **$f_{\text{data}}$** is how often the input changes per second. $f_{\text{clock}}$ is the clock frequency.

Example values, the same as in Ginosar's tutorial (see the [references](references.md)): $\tau$ = 10 ps, $T_{\text{w}}$ = 20 ps, $f_{\text{clock}}$ = 1 GHz, $f_{\text{data}}$ = 100 million changes per second. The two settling times are our own choice, as if slow wires and cells used up the rest of the period. The tutorial uses the whole period of 1,000 ps, so its MTBF is far larger.

$$
\begin{aligned}
&T_{\text{w}} \times f_{\text{clock}} \times f_{\text{data}} \\
&\quad = 20 \times 10^{-12} \times 10^9 \times 10^8 \\
&\quad = 2 \times 10^6\ \text{per second}
\end{aligned}
$$

For $t_{\text{r}}$ = 200 ps, the MTBF is about 4 minutes:

$$
\begin{aligned}
e^{200 / 10} &= e^{20} = 4.85 \times 10^8 \\[3pt]
\text{MTBF} &= \frac{4.85 \times 10^8}{2 \times 10^6} = \res{243\ \text{s}}
\end{aligned}
$$

For $t_{\text{r}}$ = 400 ps, it is about 3,700 years:

$$
\begin{aligned}
e^{400 / 10} &= e^{40} = 2.35 \times 10^{17} \\[3pt]
\text{MTBF} &= \frac{2.35 \times 10^{17}}{2 \times 10^6} = \res{1.2 \times 10^{11}\ \text{s}}
\end{aligned}
$$

Twice the settling time did not give twice the safety. It gave about 500 million times more, because time is in the exponent. For the same reason, a third flip-flop is a cheap improvement for very fast clocks. An average is not a guarantee, though: a failure can still happen on the first day.

**This is for one synchronizer on one chip.** A chip with 1,000 of them fails every 3.7 years on average. If 1,000 such chips are in use, one of them fails every one or two days. So each synchronizer needs a much larger MTBF.

## One bit is easy. Several bits are not

A synchronizer may deliver a change one cycle earlier or later. For one bit this is harmless. For a number made of several bits, some bits may arrive in one cycle and the others in the next. For one cycle you then read a number that never existed.

| What must cross | Usual method |
|---|---|
| One slow level (button, "ready") | Two-flip-flop synchronizer |
| A short pulse | Change a level for each event (toggle) and synchronize that, or use a handshake |
| A value of several bits, sometimes | **Handshake:** hold the value still, synchronize one "valid" bit, wait for an acknowledgement |
| A counter that moves by one | **Gray code**, in which only one bit changes for each step. It has conditions, see below |
| A stream of data | **Asynchronous FIFO**: a small buffer that is written with one clock and read with the other. Its position counters cross in Gray code |

Two conditions apply to the two-flip-flop synchronizer. Inside a chip, the signal must come directly from a flip-flop of the sending domain, not from gates. A synchronizer can pass on a glitch as a real event. And each level must last longer than one period of the receiving clock. Two periods is a safe rule.

A counter in Gray code needs more than the code:

- Each bit comes directly from a flip-flop of the sender and has its own synchronizer.
- The delays of the bits differ by less than one period of the *sending* clock. Suppose that the counter goes 00, 01, 11. If the first change arrives after the second, the reader can see 10, a number that the counter has not reached. The ordinary timing check does not compare these delays, so the design team must limit them separately.
- The reader may miss some steps. But the counter must not go through a full round unseen. An asynchronous FIFO prevents this: it stops writing when it is full.

## Reset has the same problem

A reset may begin at any time. The dangerous moment is its *end*. If it is released close to a clock edge, some flip-flops may start one cycle before others, or become metastable. A flip-flop therefore has two more requirements: **recovery time**, how long before a clock edge the reset must be released, and **removal time**, how long after an edge it must stay active. They are like setup and hold, but for the end of reset.

The usual solution: let reset begin immediately, but pass its *release* through a synchronizer in each clock domain.

## What software sees

- **Errors that are rare, random and hard to repeat.** They follow the activity of the asynchronous signal.
- **Torn values.** A 32-bit processor reads a running 64-bit counter in two halves. If the counter rolls over between the two reads, the halves do not belong together. A common software answer is to read high, low and high again, and repeat if the two high values differ. The problem is the same as in this chapter: several bits, no common moment.
- **Bounce is something else.** A mechanical button closes and opens several times in a few milliseconds. A synchronizer does not remove this. Software or a slow filter must do it.

## Check yourself

<div class="quiz">

**1.** What does a two-flip-flop synchronizer do about metastability?

- [ ] It prevents it
- [ ] It reports it with an error bit
- [ ] It gives it time to end

<details><summary>Answer</summary>

- [ ] The first flip-flop can still become metastable.
- [ ] Nothing reports it.
- [x] So the undecided value very rarely reaches the rest of the logic.

</details>

</div>

<div class="quiz">

**2.** Why must nothing else use the signal s1?

- [ ] Two users might read two different values
- [ ] The extra load would make the second flip-flop fail setup
- [ ] s1 comes one cycle too late

<details><summary>Answer</summary>

- [x] s1 may still be undecided when they look.
- [ ] Even without any extra load, s1 is not safe to use.
- [ ] It comes one cycle *earlier* than the safe signal. That is why it is tempting.

</details>

</div>

<div class="quiz">

**3.** Why does Gray code help a counter that crosses clock domains?

- [ ] It removes metastability
- [ ] Only one bit changes in each step
- [ ] All bits arrive at the same time

<details><summary>Answer</summary>

- [ ] The changing bit can still be caught at its edge. It still needs a synchronizer.
- [x] Seen early or late, the number is the old or the new one, if the bit delays differ by less than one sending period.
- [ ] The wires still have different delays.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the waveform.** A 3-bit counter goes from 3 (binary 011) to 4 (binary 100). The three wires have slightly different delays. An unrelated clock captures all three bits at 106 ps, marked with a dashed line. Ignore setup and hold.

{{#include diagrams/ch08-ex-counter.html}}

(a) Which number is captured?

- [ ] 3
- [ ] 4
- [ ] 5
- [ ] 7

<details><summary>Solution</summary>

- [ ] Bits 2 and 1 have already changed.
- [ ] Bit 0 falls only at 109 ps.
- [x] Bit 2 has risen, bit 1 has fallen, bit 0 is still 1: 101.
- [ ] Bit 1 has fallen at 104 ps.

</details>

</div>

<div class="quiz">

(b) In Gray code, 3 is 010 and 4 is 110. Which numbers could be captured?

- [ ] 3 or 4
- [ ] Only 4
- [ ] Any number from 0 to 7

<details><summary>Solution</summary>

- [x] Only bit 2 changes, and both readings are real values.
- [ ] If bit 2 is late, you still read 010.
- [ ] Two of the three bits do not change at all.

(a) At 106 ps, bit 2 has risen (at 100), bit 1 has fallen (at 104), and bit 0 has not fallen yet (109). The captured value is 101, which is **5**. The counter was never 5.

(b) Only bit 2 changes. Before its change you read 010, which is 3. After it, 110, which is 4. **Only 3 or 4** are possible, and both are real values.

</details>

</div>

<div class="quiz">

**2. Calculate.** Use the model with $\tau$ = 10 ps, $T_{\text{w}}$ = 20 ps and $f_{\text{data}} = 10^8$ per second. The clock is raised from 1 GHz to 2 GHz, and the time to settle falls from 400 ps to 150 ps. What is the new MTBF?

- [ ] About 1,850 years
- [ ] About 1.6 s
- [ ] About 0.8 s

<details><summary>Solution</summary>

- [ ] This is only the effect of the doubled clock rate. The lost settling time matters far more.
- [ ] This uses the old clock of 1 GHz.
- [x] $e^{15}$ divided by $4 \times 10^6$ per second.

</details>

</div>

<div class="quiz">

What would a third flip-flop do?

- [ ] MTBF grows by half
- [ ] MTBF grows to about a month
- [ ] Metastability becomes impossible

<details><summary>Solution</summary>

- [ ] The time to settle is in the exponent.
- [x] It adds about 150 ps of settling, a factor of $e^{15}$. This is still poor for a product.
- [ ] It becomes rarer, never impossible.

$$
\begin{aligned}
&T_{\text{w}} \times f_{\text{clock}} \times f_{\text{data}} \\
&\quad = 20 \times 10^{-12} \times 2 \times 10^9 \times 10^8 \\
&\quad = 4 \times 10^6\ \text{per second}
\end{aligned}
$$

$$
\begin{aligned}
e^{150 / 10} &= e^{15} = 3.27 \times 10^6 \\[3pt]
\text{MTBF} &= \frac{3.27 \times 10^6}{4 \times 10^6} = \res{0.82\ \text{s}}
\end{aligned}
$$

From 3,700 years to less than one second. The doubled clock rate explains only a factor of 2. The rest comes from the lost settling time.

A third flip-flop adds roughly one more settling interval of 150 ps: $e^{30} = 1.07 \times 10^{13}$, so MTBF is about $2.7 \times 10^6$ s, or 31 days. That is much better, but still poor for a product. It needs a fourth stage, a slower clock for the crossing, or a flip-flop with a smaller $\tau$.

</details>

</div>

**3. Diagnose.** A block with an 800 MHz clock sends a pulse of one cycle to a block with a 200 MHz clock, through a two-flip-flop synchronizer. Software counts far fewer events than expected. Why? Which share would you expect to see? Propose a repair.

<details><summary>Solution</summary>

The pulse is 1 / 800 MHz = 1.25 ns wide. The slow clock looks only every 1 / 200 MHz = 5 ns. Most pulses begin and end between two looks. A synchronizer cannot show what its clock never saw.

If the pulses come at random moments, about 1.25 / 5 = **25%** are seen.

Repair: let the sender change a level (0 to 1, or 1 to 0) for each event. The level stays, so the receiver sees every change, if the events are far enough apart. If they are not, use a counter in Gray code, with the conditions of this chapter, or an asynchronous FIFO. More synchronizer stages would not help. They reduce metastability, and that is not the problem here.

</details>
