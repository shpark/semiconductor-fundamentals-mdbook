# Clocks and jitter

**Question:** a clock should come every 500 ps. What if it does not?

## Where a clock comes from

Most systems start with a **crystal**, a small piece of quartz that vibrates at a very stable frequency. Typical values are tens of megahertz. A circuit in the chip multiplies this to the high frequency that the logic needs (chapter 27). Then a **clock tree** of buffers carries it to all flip-flops.

Every step adds small timing errors. A slow, constant error in frequency is called **frequency offset** and is given in **ppm**, parts per million. Fast errors of single edges are **jitter**.

## Three ways to measure the same edges

{{#include figures/jitter-edges.html}}

- **Time interval error (TIE):** how far is each edge from its ideal place? In the figure: 0, +10, +5, -10, 0 ps.
- **Period jitter:** how much does each period differ from the ideal period? 510, 495, 485, 510 give +10, -5, -15, +10 ps.
- **Cycle-to-cycle jitter:** how much does one period differ from the period before? 495 - 510 = -15, 485 - 495 = -10, 510 - 485 = +25 ps.

Same clock, three different sets of numbers. "The jitter is 15 ps" is incomplete. Ask: which kind? RMS or peak-to-peak? Over how many edges?

Which kind matters depends on the user:

| User | Relevant kind |
|---|---|
| Setup check inside a chip | Period jitter: the shortest period |
| Hold check with the same edge | Almost none from the common clock |
| Data link with a separate clock | TIE, compared with what the receiver can follow |

## Jitter in the slack

The setup check uses two *different* edges. If the capture edge comes early, time is lost. So the clock uncertainty (chapter 9) includes jitter:

$$
\begin{aligned}
\text{setup slack} &= (T - \text{jitter}) + t_{\text{skew}} \\
&\quad - t_{\text{cq,max}} - t_{\text{logic,max}} - t_{\text{setup}}
\end{aligned}
$$

The ordinary hold check uses the *same* edge at both flip-flops. If the common source is late, launch and capture are late together, and it cancels. What does not cancel is jitter that is added in the *separate* branches of the clock tree after they split. Designers therefore use a smaller uncertainty for hold.

## Random and deterministic

**Random jitter (RJ)** comes from random noise. It has a bell curve without a hard limit, so it is given as RMS.

**Deterministic jitter (DJ)** has a cause and a limit: supply ripple, crosstalk, unequal delays for rising and falling edges. It is given as peak-to-peak.

They must be combined with care. A usual model is

$$
\begin{aligned}
&\text{total jitter (peak-to-peak)} \\
&\quad = \text{DJ} + n \times \text{RJ (RMS)}
\end{aligned}
$$

$n$ depends on the error rate that we accept. For 1 error in $10^{12}$ bits, $n$ is about 14, because both sides count 7 sigma. **An RMS value and a peak-to-peak value must never be added directly.**

In this model, DJ is a value that the instrument fits, often written DJ(δδ). It is usually smaller than the real peak-to-peak value. Check which one a report gives.

## Worked example: how much jitter fits?

*Illustrative numbers.* The path of chapter 5 at $T$ = 520 ps and zero skew has a setup slack of 520 - 50 - 425 - 30 = +15 ps. The clock has a random period jitter of 1.2 ps RMS and a deterministic part of 6 ps peak-to-peak. A period can be shorter by half of the peak-to-peak value.

Take 7 sigma for the random part on the early side:

$$
\begin{blocks}
\text{early side} &= \term{6 / 2}{half of DJ} + \term{7 \times 1.2}{random, 7 sigma} = 3 + 8.4 = 11.4\ \text{ps} \\
\text{slack} &= \term{15}{without jitter} - \key{11.4}{jitter} = \res{+3.6\ \text{ps}}
\end{blocks}
$$

The path passes. If a noisy supply doubles both parts:

$$
\begin{aligned}
\text{early side} &= 6 + 16.8 = 22.8\ \text{ps} \\
\text{slack} &= 15 - 22.8 = \res{-7.8\ \text{ps}}
\end{aligned}
$$

Now the setup check fails. And hold? The slack is 25 + 10 - 28 - 0 = +7 ps in both cases, if all the jitter comes from the common source.

This gives a diagnostic idea: **a problem that is caused by jitter of the common clock behaves like a setup problem.** It disappears with a longer period.

## Official term or teaching label?

- **Common:** period jitter, cycle-to-cycle jitter, TIE, RJ, DJ, total jitter, phase noise (the same noise, described by frequency).
- **Careful:** some data sheets give cycle-to-cycle jitter as a maximum over a number of cycles, or use "peak" for one side. Look for the definition and the sample count.
- **Illustrative:** symmetric halves of DJ, and the simple sum.

## Silicon validation case

*This case is invented.*

**Symptom.** A processor fails a calculation test at 2.0 GHz about once per hour. At 1.95 GHz it runs for days. Raising the voltage by 20 mV also helps. "Setup violation. The logic is too slow."

**Is the logic the only possible cause?** Both a slow path and jitter cost setup slack. The two repairs help in both cases.

**Compare with activity.** The failure appears only while a graphics block in the same chip is busy.

| Explanation | Prediction |
|---|---|
| The busy block lowers the supply, logic is slower | The ring oscillator near the processor slows down |
| The busy block disturbs the clock generator | Period jitter on the clock test output grows; the ring does not change much |

**Measurement.** The clock test output shows 1.1 ps RMS when quiet. When the block is busy, the histogram of the periods has *two* humps, 14 ps apart. Two humps are typical for deterministic jitter with two states. The ring oscillator changes by 0.1 %.

**Test the cause.** The graphics block is moved to another clock frequency. The rhythm of the jitter moves with it. The supply of the clock generator should have a filter, and on this board it is missing. With the filter fitted, the two humps disappear, and the test runs for days at 2.0 GHz.

**Caution.** The test output adds its own jitter. The absolute value is not the value inside the chip. The *change* between quiet and busy is the useful information.

## What software sees

- **Spread spectrum:** some clocks move their frequency slowly on purpose, for example by 0.5 %, to spread their radio emission. A counter comparison between two clocks then shows an error that is not a fault.
- An error rate that depends on another block's activity may come through the clock. Log what else was running.
- Timers from different crystals drift apart. If two clocks differ by 50 ppm, they drift apart by 50 µs in each second, or 4.3 s in a day. Two crystals of ±50 ppm each can differ by twice as much.

## Check yourself

<div class="quiz">

**1.** Periods of 498, 503 and 499 ps are measured. What are the two cycle-to-cycle values?

- [ ] -2 and +3 ps
- [ ] +5 and -4 ps
- [ ] +5 and +1 ps

<details><summary>Answer</summary>

- [ ] These are differences from 500 ps: period jitter.
- [x] Each period minus the one before it.
- [ ] The second value compares 499 with 503, not with 498.

</details>

</div>

<div class="quiz">

**2.** Why does jitter from the common clock source not harm the same-edge hold check?

- [ ] Launch and capture use the same edge
- [ ] Hold time is longer than the jitter
- [ ] Jitter only makes periods longer

<details><summary>Answer</summary>

- [x] Both move together.
- [ ] The sizes do not matter here.
- [ ] It makes them longer and shorter.

</details>

</div>

<div class="quiz">

**3.** Why is peak-to-peak random jitter without a sample count a weak statement?

- [ ] Peak-to-peak is always larger than RMS
- [ ] Random jitter has no peaks
- [ ] It grows when more edges are measured

<details><summary>Answer</summary>

- [ ] That is true, but not the weakness.
- [ ] Every finite measurement has them.
- [x] Rare large values appear.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** What is the average of the four periods? Which single period limits the setup check, and by how much?

- [ ] 500 ps; the second period, by 5 ps
- [ ] 500 ps; the first period, by 10 ps
- [ ] 500 ps; the third period, by 15 ps

<details><summary>Solution</summary>

- [ ] 495 ps is short, but the third period is shorter.
- [ ] A long period gives setup more time.
- [x] 485 ps is the shortest one. The average hides it.

(510 + 495 + 485 + 510) / 4 = 2,000 / 4 = **500 ps**. The average is perfect. The third period, 485 ps, limits setup: **15 ps** are lost. A frequency counter would show nothing, because it averages.

</details>

</div>

<div class="quiz">

**2. Calculate.** A link has a bit time of 100 ps. DJ is 12 ps peak-to-peak and RJ is 1.5 ps RMS. Use $n$ = 14. Find the total jitter and the part of the bit time that remains. What if RJ is 3 ps?

- [ ] 13.5 and 86.5 ps; with 3 ps RMS, 15 and 85 ps
- [ ] 33 and 67 ps; with 3 ps RMS, 54 and 46 ps
- [ ] 33 and 67 ps; with 3 ps RMS, 66 and 34 ps

<details><summary>Solution</summary>

- [ ] RJ is given as RMS and must be multiplied by 14 first.
- [x] 1.5 ps more RMS costs 21 ps of opening.
- [ ] Only the random part doubles. DJ stays 12 ps.

| RJ (RMS) | Total jitter | Remaining |
|---|---|---|
| 1.5 ps | 12 + 14 x 1.5<br>= **33 ps** | 100 - 33<br>= **67 ps** |
| 3 ps | 12 + 14 x 3.0<br>= **54 ps** | 100 - 54<br>= **46 ps** |

1.5 ps more RMS costs 21 ps of opening. Small RMS numbers matter.

</details>

</div>

**3. Diagnose.** A failure in a path disappears when the clock is slowed by 2 %, and also when the clock comes from an external clean generator at *full* speed. The supply and the temperature are the same. What do you conclude, and what is your next question?

<details><summary>Solution</summary>

At full speed with a clean clock, the path is fast enough. So the logic alone is not too slow. The internal clock's shorter periods, that is jitter, use up the slack. This supports a clock problem.

But the external clock may also differ in frequency, duty cycle (the share of the period in which the clock is high) or skew. Next: measure the exact average frequency of both, then compare the shortest periods. Then ask what disturbs the internal generator: its supply, its reference, or its settings (chapter 27).

</details>
