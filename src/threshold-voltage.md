# Threshold voltage

**Question:** at which gate voltage does a transistor turn on, and why does the answer change?

## There is no click

The word "threshold" suggests a sharp line: below $V_{\text{t}}$ off, above $V_{\text{t}}$ on. In reality, the current rises smoothly. Below the threshold, it grows by multiplication. Above it, it grows more slowly.

{{#include figures/subthreshold.html}}

So where is $V_{\text{t}}$? People *define* it. Two common methods:

- **Constant current:** $V_{\text{t}}$ is the gate voltage at which the drain current reaches a chosen small value, adjusted for the size of the transistor.
- **Extrapolation:** draw a straight line along the steep part of the curve on a normal scale, and see where it meets zero.

The two methods give different numbers for the same transistor, often tens of millivolts apart. Never compare two $V_{\text{t}}$ values before you know that the method and the drain voltage were the same.

## What moves the threshold?

**Process.** The kind of gate material, the thickness of the insulator and the doping under the gate. Each varies a little.

**Temperature.** $V_{\text{t}}$ falls when silicon becomes warmer, often by about 0.5 to 2 mV for each degree. This makes a hot transistor turn on *earlier*. At the same time mobility falls, which makes it *weaker*. Chapter 36 shows who wins.

**Body voltage.** The body acts like a weak second gate. If the source of an NMOS is higher than its body, $V_{\text{t}}$ rises. This is the **body effect**. It matters in a stack of transistors, such as the NMOS pair in a NAND gate: the source of the upper one is not at ground while it switches. Some technologies change the body voltage on purpose, to make a block faster or less leaky (*body biasing*).

**Drain voltage.** In a very short transistor, the drain is close to the source. A high drain voltage helps the gate to open the channel, and $V_{\text{t}}$ becomes lower. This is **DIBL**, drain-induced barrier lowering.

**Length.** Short transistors often have a different $V_{\text{t}}$ than long ones. Small errors in length then become errors in $V_{\text{t}}$.

**Age.** $V_{\text{t}}$ slowly drifts during years of use (chapter 40).

## Fast or quiet: a menu of thresholds

A low $V_{\text{t}}$ gives more overdrive, so a faster gate. But it leaks more. A high $V_{\text{t}}$ gives a slower gate that leaks less. One chip therefore uses several kinds:

| Teaching description | Common abbreviations | Use |
|---|---|---|
| Low threshold | LVT, SLVT, ULVT | The few critical paths |
| Standard | SVT, RVT | Everything else |
| High threshold | HVT, UHVT | Slow paths, and blocks that wait a lot |

The abbreviations and their order differ between processes. "SVT" in one is not equal to "SVT" in another.

For validation this has a consequence. Each kind may need its own manufacturing step. So they can move *independently*. A speed monitor (a small circuit on the chip that shows how fast its gates are, chapter 19) made of SVT gates may say "typical" while the LVT gates in the critical path are slow.

## Worked example: threshold against speed and leakage

*Illustrative rules.* Speed: current grows with $(0.75\ \text{V} - V_{\text{t}})^{1.5}$. Leakage: 10 times more for each 90 mV less $V_{\text{t}}$. This 90 mV is called the **subthreshold swing**. About 60 mV at room temperature is the best value that an ordinary MOSFET can have.

Compare $V_{\text{t}}$ = 0.35 V with $V_{\text{t}}$ = 0.26 V.

| Threshold | Overdrive |
|---|---|
| 0.35 V | 0.75 - 0.35<br>= **0.40 V** |
| 0.26 V | 0.75 - 0.26<br>= **0.49 V** |

$$
\begin{aligned}
\text{current ratio} &= (0.49 / 0.40)^{1.5} \\
&= 1.225^{1.5} = \res{1.36} \\[4pt]
\text{delay ratio} &= \frac{1}{1.36} = \res{0.74} \\[4pt]
\text{leakage steps} &= \frac{90\ \text{mV}}{90\ \text{mV}} = \res{1}
\end{aligned}
$$

The delay is 26 % shorter. One step means 10 times more leakage.

This is why low-$V_{\text{t}}$ gates are used only where they are needed.

**How many?** A block has 1,000 gates, and each leaks 1 unit. If 5 % are changed to low $V_{\text{t}}$:

$$
\begin{blocks}
\text{leakage} &= \term{950 \times 1}{unchanged gates} + \key{50 \times 10}{changed gates} = 950 + 500 = \res{1{,}450\ \text{units}}
\end{blocks}
$$

Only 5 % of the gates add 45 % more leakage.

## Official term or teaching label?

- **Common:** threshold voltage, body effect, DIBL, subthreshold swing (mV per decade; a *decade* is a factor of ten), LVT, SVT, HVT.
- **Must be defined each time:** the extraction method, the drain voltage ($V_{\text{t,lin}}$ at low and $V_{\text{t,sat}}$ at high drain voltage), the temperature and the transistor size.
- **Illustrative:** the power 1.5, 90 mV and all results.

## Silicon validation case

*This case is invented.*

**Symptom.** Two laboratories measure the same wafer. Laboratory 1 reports $V_{\text{t}}$ = 0.342 V, laboratory 2 reports 0.311 V. The wafer limit is 0.32 to 0.36 V. Laboratory 2 wants to reject the wafer.

**Before accusing the wafer, compare the methods.**

| | Laboratory 1 | Laboratory 2 |
|---|---|---|
| Method | Constant current | Constant current |
| Drain voltage | 0.05 V | 0.75 V |
| Temperature | 25 °C | 25 °C |

Laboratory 2 used a high drain voltage. DIBL lowers the result. If the shift is 45 mV for each volt of drain voltage:

$$
\begin{blocks}
\text{expected shift} &= \term{0.70\ \text{V}}{extra drain voltage} \times \term{45\ \text{mV/V}}{DIBL} = \res{31.5\ \text{mV}} \\
\text{measured shift} &= \term{0.342\ \text{V}}{laboratory 1} - \term{0.311\ \text{V}}{laboratory 2} = \res{31\ \text{mV}}
\end{blocks}
$$

The two results agree. The limit was written for the low drain voltage.

**Statement.** "No difference between the laboratories is left after the drain voltage is considered. The wafer is inside the limit, if the limit is meant for $V_{\text{t,lin}}$. Please confirm this in the document of the limit." The decisive check is simple: laboratory 2 repeats one device at 0.05 V.

## What software sees

- Sleep modes that lower a supply or disconnect it exist because "off" transistors leak.
- A chip with fast silicon often has low thresholds and therefore more leakage. In the same product, the *fastest* parts may have the *highest* idle power.
- Some chips let firmware select a body-bias level. Treat it like a voltage change: follow the order in the manual and wait for "ready".

## Check yourself

<div class="quiz all">

**1.** Two correct measurements of $V_{\text{t}}$ differ. What can be the reason? Select all that are true.

- [ ] Another method of extraction
- [ ] Another temperature
- [ ] Another load at the output
- [ ] Another drain voltage

<details><summary>Answer</summary>

- [x] $V_{\text{t}}$ is a definition, and there are several.
- [x] $V_{\text{t}}$ falls when the transistor becomes warmer.
- [ ] The load changes the delay, not the threshold.
- [x] In short transistors, the drain also influences the threshold.

</details>

</div>

<div class="quiz">

**2.** $V_{\text{t}}$ falls by 90 mV. What happens to leakage in the example?

- [ ] It doubles
- [ ] It falls to a tenth
- [ ] It becomes 10 times larger

<details><summary>Answer</summary>

- [ ] 90 mV is a whole decade here.
- [ ] A lower threshold means more leakage.
- [x] The swing of the example is 90 mV for each factor of 10.

</details>

</div>

<div class="quiz">

**3.** Why may a monitor of SVT gates miss a slow critical path?

- [ ] The path may use another kind of transistor
- [ ] SVT gates do not vary
- [ ] Monitors cannot measure slow gates

<details><summary>Answer</summary>

- [x] LVT gates, for example, can move independently.
- [ ] They vary too, but not always together with the others.
- [ ] They can. They measure only themselves.

</details>

</div>

## Exercises

**1. Read the figure.** At $V_{\text{GS}}$ = 0 V, how much more current flows in the low-$V_{\text{t}}$ transistor than in the standard one? Which feature of the plot shows it?

<details><summary>Solution</summary>

**10 times more.** Each horizontal line is a factor of 10. At 0 V the two curves are one line apart: 10 nA against 1 nA. The low-$V_{\text{t}}$ curve is the same curve, moved 90 mV to the left.

</details>

<div class="quiz">

**2. Calculate.** Leakage is 2 µA for a block. The subthreshold swing is 90 mV per decade. $V_{\text{t}}$ is 45 mV lower than expected. What leakage do you expect?

- [ ] 3 µA
- [ ] 10 µA
- [ ] 6.3 µA
- [ ] 0.63 µA

<details><summary>Solution</summary>

- [ ] This takes half of a doubling. The scale is a factor of 10 for each 90 mV.
- [ ] Half a decade is not a factor of 5.
- [x] Half a decade is $\sqrt{10}$ = 3.16.
- [ ] A lower $V_{\text{t}}$ increases leakage.

$$
\begin{aligned}
45 / 90 &= 0.5\ \text{(half a decade)} \\
\text{factor} &= 10^{0.5} = \sqrt{10} = 3.16 \\
\text{leakage} &= 2 \times 3.16 \approx \res{6.3\ \text{µA}}
\end{aligned}
$$

Half a decade is not a factor of 5. Two such steps must multiply to 10, and 3.16 x 3.16 = 10.

</details>

</div>

<div class="quiz">

**3. Decide.** One path misses setup by 12 ps. It has 20 gates of about 20 ps each. A low-$V_{\text{t}}$ version of a gate saves 4 ps and leaks 10 times more. How many gates do you change, and what must be checked besides setup?

- [ ] All 20, and hold
- [ ] 3 or a few more, and hold
- [ ] 3 or a few more, and nothing else

<details><summary>Solution</summary>

- [ ] This saves far more time than needed and costs 200 units of leakage, against 47.
- [x] 12 / 4 = 3. Faster gates also shorten the minimum delay of paths that share them.
- [ ] A shared gate may now make a short path too fast.

12 / 4 = **3 gates**. Option B gives the repair with 3 x 10 + 17 = 47 units of leakage, compared with 20 before and 200 for option A. For safety against variation, one or two more may be sensible.

Check **hold** too: faster gates also shorten the minimum delay of paths that share them. And check a corner in which LVT and SVT gates do not move together.

</details>

</div>
