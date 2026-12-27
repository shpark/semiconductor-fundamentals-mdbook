# When a wire becomes a line

**Question:** when you switch on a signal, how does the driver know what is connected at the far end of the wire?

## It does not know

A signal travels fast, but not infinitely fast. On a typical circuit board it needs roughly 6 to 7 ps for each millimetre. A trace of 150 mm takes about 1 ns.

So for the first nanosecond, the driver cannot feel the load at all. It feels only the wire. The far end has not even heard of the change.

In a short wire, this does not matter. The echo returns so quickly that the whole wire seems to move together. The simple RC picture of chapter 22 is enough. In a long wire, we must think of a travelling **wave**.

**When is a wire "long"?** A common rule of thumb: when the time forth and back is longer than about the rise time of the signal. Stricter rules compare the time in *one* direction with a third or a sixth of the rise time. Note that the *edge* counts, not the clock frequency. A slow clock with fast edges can have reflections.

## Characteristic impedance

A wire above a ground plane has inductance and capacitance along its whole length. While the wave moves, it charges the next piece of wire, and then the next. The ratio of its voltage to its current is constant. This is the **characteristic impedance, $Z_0$**:

$$
Z_0 = \sqrt{L / C}
$$

Here $L$ is the inductance and $C$ is the capacitance, both for the same length of wire.

Typical values on boards are 40 to 60 Ω for a single wire. It is not a resistance that makes heat. A meter does not show it. And it does not depend on the length. It depends on the *cross-section*: a wider trace, or one nearer to its ground plane, has a lower $Z_0$.

## Echoes

At the end, the wave meets a resistance $R$. If $R = Z_0$, everything continues as if the wire went on. The energy is absorbed. If not, a part is **reflected**:

$$
\text{reflection} = \frac{R - Z_0}{R + Z_0}
$$

| End | $R$ | Reflection |
|---|---|---|
| Matched | $Z_0$ | 0 |
| Open | Very large | +1: full echo, same sign |
| Short circuit | 0 | -1: full echo, opposite sign |

At the end, the voltage is the arriving wave *plus* the reflected one. At an open end, the voltage therefore **doubles**.

The echo travels back to the driver. If the driver's resistance is not equal to $Z_0$, it is reflected again.

## Worked example: follow the echo

*Illustrative numbers.* Driver 25 Ω, $Z_0$ = 50 Ω, open end, step of 1.00 V.

**Start.** The driver and the wire form a divider:

$$
\begin{aligned}
\text{first wave} &= 1.00 \times \frac{50}{25 + 50} \\
&= \res{0.667\ \text{V}}
\end{aligned}
$$

The reflection is +1 at the load. At the driver it is:

$$
\frac{25 - 50}{25 + 50} = \res{-0.333}
$$

**At the load:** ($T_{\text{d}}$ is the time that the wave needs for the wire in one direction. The drawing writes Td.)

| Time | Arriving wave | Added at the load (twice the wave) | Voltage |
|---|---|---|---|
| $1\,T_{\text{d}}$ | +0.667 | +1.333 | 1.333 V |
| $3\,T_{\text{d}}$ | -0.222 | -0.444 | 0.889 V |
| $5\,T_{\text{d}}$ | +0.074 | +0.148 | 1.037 V |
| $7\,T_{\text{d}}$ | -0.025 | -0.049 | 0.988 V |

{{#include figures/reflection-steps.html}}

This looks like the ringing of chapter 22. It is in fact a similar story, now with the length of the wire included.

Now use a driver of 50 Ω. The first wave is 0.5 V. It doubles at the open end to 1.0 V. The echo returns to the driver and is absorbed. One clean step at the load! This is **series termination**. Notice that *near the driver* the voltage stays at 0.5 V for $2\,T_{\text{d}}$. A second receiver in the middle of the wire would see this half step.

## Official term or teaching label?

- **Common:** transmission line, characteristic impedance, reflection coefficient, matched, series and parallel termination, TDR (time-domain reflectometry).
- **Rules of thumb:** 6 to 7 ps per mm, and every limit for a "long" wire.
- **Simplified:** no loss, ideal edges, pure resistors at the ends.

## Silicon validation case

*This case is invented.*

**Symptom.** One data line of eight has errors on new boards. Old boards are good. Under the microscope, all solder joints look normal.

**Measurement.** A **TDR** instrument sends a step into the line and shows the voltage against time. Echoes show where the impedance changes. On line 5 of the new board, a small positive step appears 0.60 ns after the start. The other lines are flat until 1.3 ns, where the chip is.

**Where?** The time covers the way forth *and* back. With 6.5 ps per mm:

$$
\begin{aligned}
\text{one way} &= \frac{0.60\ \text{ns}}{2} = 300\ \text{ps} \\[4pt]
\text{distance} &= \frac{300}{6.5} \approx \res{46\ \text{mm}}
\end{aligned}
$$

The distance counts from the start of the line.

**How large?** The step is +10 % of the arriving wave:

$$
\begin{aligned}
0.10 &= \frac{R - 50}{R + 50} \\[4pt]
R - 50 &= 0.10\,R + 5 \\
0.90\,R &= 55 \\
R &= \res{61\ \text{Ω}}
\end{aligned}
$$

At 46 mm the impedance rises from 50 to at least about 61 Ω. (If the disturbed piece is very short, the TDR shows a smaller bump than the real change.) A higher impedance fits a narrower trace or a missing ground plane below it. The layout shows it: at this place, the new board has a slot in the ground plane, and only line 5 crosses it.

**What is not yet proved.** The impedance step exists, and it is at the slot. That it *causes the errors* needs one more test, for example a small bridge of copper over the slot. Then repeat the error test.

## Experiment: echoes on a wire

**[Open the experiment](experiment/line.html)**

It runs without an internet connection. Predict first. Press "Reset values" before each task.

**Task 1.** Load open. Find the driver resistance with no overshoot and the fastest full step.

<details><summary>Solution</summary>

**50 Ω**. The first wave is 0.5 V and doubles to 1.0 V. With more than 50 Ω there is no overshoot either, but the load needs several steps to reach 1 V.

</details>

**Task 2.** Keep the driver at 25 Ω and set the load to 50 Ω. What is good, and what does it cost?

<details><summary>Solution</summary>

The load gets one clean step, because its reflection is 0. But the final voltage is only 50 / 75 = **0.667 V**, and a steady current of 1.00 V / 75 Ω = 13.3 mA flows. This is *parallel termination*.

</details>

**Task 3.** Driver 100 Ω, load open. Predict the first two voltages at the load.

<details><summary>Solution</summary>

First wave: 50 / 150 = 0.333 V, doubled: **0.667 V**. Reflection at the driver: 50 / 150 = +0.333. The next wave is 0.111 V, doubled 0.222 V. Together **0.889 V**. A staircase without overshoot.

</details>

## What software sees

- **Drive strength** in ohms is meant for matching. "40 Ω" next to a 40 Ω line gives a clean step.
- An impedance calibration compares the driver with an exact external resistor. If this resistor is missing, all codes go to an end of their range.
- Errors that depend on the *data rate* in an irregular way can come from echoes: at some rates the echo arrives exactly at the sampling time.

## Check yourself

<div class="quiz">

**1.** Why can the driver not feel the load immediately?

- [ ] The wave needs time to the far end and back
- [ ] The load has a high resistance
- [ ] The capacitance of the wire hides the load

<details><summary>Answer</summary>

- [x] Until then, the driver sees only $Z_0$.
- [ ] This is true for any load.
- [ ] Then more distance would not matter, but it does.

</details>

</div>

<div class="quiz">

**2.** A wave of 0.4 V arrives at an open end. Which voltage appears there?

- [ ] 0 V
- [ ] 0.4 V
- [ ] 0.8 V

<details><summary>Answer</summary>

- [ ] This is a short circuit.
- [ ] This is a matched end, without an echo.
- [x] Wave and echo add.

</details>

</div>

<div class="quiz">

**3.** What happens to $Z_0$ if the wire is twice as long?

- [ ] It doubles
- [ ] It stays the same
- [ ] It halves

<details><summary>Answer</summary>

- [ ] Resistance does that. $Z_0$ is not a resistance along the wire.
- [x] It depends on the cross-section.
- [ ] Capacitance *and* inductance grow with the length, and their ratio stays.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** $T_{\text{d}}$ is 200 ps. How high is the overshoot? From which time on does the voltage stay within 5 % of 1 V?

- [ ] 33 %, from 600 ps
- [ ] 33 %, from 1,000 ps
- [ ] 133 %, from 1,000 ps

<details><summary>Solution</summary>

- [ ] The step at $3\,T_{\text{d}}$ is still 11 % too low.
- [x] From $5\,T_{\text{d}}$ the values are 1.037 and 0.988 V.
- [ ] Overshoot is counted from the final value of 1 V.

The overshoot is **0.333 V, or 33 %**. The step at $3\,T_{\text{d}}$ is 11 % too low. From **$5\,T_{\text{d}}$ = 1,000 ps** the values are 1.037 and 0.988 V, both within 5 %.

</details>

</div>

<div class="quiz">

**2. Calculate.** $Z_0$ = 50 Ω, and the load is 75 Ω. The driver has 50 Ω and a step of 1.2 V. Find the voltage at the load after $1\,T_{\text{d}}$. Compare it with the final voltage from the divider.

- [ ] 0.60 V, and later 0.72 V
- [ ] 0.72 V, already the final voltage
- [ ] 0.48 V, and later 0.72 V
- [ ] 1.44 V, and later 0.72 V

<details><summary>Solution</summary>

- [ ] The echo appears at the load together with the wave.
- [x] The driver is matched and absorbs the echo.
- [ ] A load above $Z_0$ reflects with a plus sign.
- [ ] The first wave is only half of the step, because the driver divides with the line.

$$
\begin{aligned}
\text{first wave} &= 1.2 \times \frac{50}{100} = 0.60\ \text{V} \\[4pt]
\text{reflection} &= \frac{75 - 50}{125} = 0.20 \\[4pt]
\text{at the load} &= 0.60 \times 1.20 = \res{0.72\ \text{V}} \\[4pt]
\text{divider} &= 1.2 \times \frac{75}{75 + 50} = \res{0.72\ \text{V}}
\end{aligned}
$$

They are equal at once, because the driver is matched and absorbs the echo.

</details>

</div>

<div class="quiz">

**3. Decide.** A 25 mm trace has 6.5 ps per mm. The signal has a rise time of 1.5 ns. Must the engineer treat it as a transmission line? What if a new driver has a rise time of 0.2 ns?

- [ ] Yes in both cases
- [ ] No in both cases
- [ ] No with 1.5 ns, yes with 0.2 ns

<details><summary>Solution</summary>

- [ ] 1.5 ns is far longer than the time forth and back, 325 ps.
- [ ] 0.2 ns is shorter than the time forth and back.
- [x] The rise time decides, not the clock frequency.

$$
\begin{aligned}
\text{one way} &= 25 \times 6.5 = \res{163\ \text{ps}} \\[4pt]
\text{forth and back} &= \res{325\ \text{ps}}
\end{aligned}
$$

1.5 ns is more than four times 325 ps. By the simple rule, the wire is short. The stricter "one sixth" rule gives 1.5 ns / 6 = 250 ps. One way is 163 ps, so the wire is short by this rule too.

With 0.2 ns the return time is longer than the edge: it is a line, and it needs matching. The clock frequency has not changed at all. A "better", faster driver can create a signal problem.

</details>

</div>
