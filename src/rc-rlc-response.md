# Edges that crawl and edges that ring

**Question:** an output switches from 0 to 1. Why is the edge at the other end sometimes slow, and sometimes higher than the supply?

## Filling a tank through a pipe

A driver has a resistance $R$. The load has a capacitance $C$. At the start, the full voltage lies across $R$, so the current is large and the capacitor fills quickly. As it fills, less voltage remains across $R$. The current falls, and the filling becomes slower.

The speed is described by one number, the **time constant**, $\tau$ (tau):

$$
\tau = R\,C
$$

It is a time: 1,000 Ω x 1 pF = 1 ns.

{{#include figures/rc-step.html}}

| Time | Voltage reached |
|---|---|
| $0.69\,RC$ | 50 % |
| $1\,RC$ | 63 % |
| $2\,RC$ | 86 % |
| $3\,RC$ | 95 % |
| $5\,RC$ | 99.3 % |

In each time constant, 63 % of the *missing* part is filled. In theory, the capacitor is never full. In practice, we ask "full enough for what?"

Two numbers are used every day:

- the **delay** to 50 % is $0.69\,RC$;
- the **rise time** from 10 % to 90 % is about $2.2\,RC$.

They are not the same. A signal can have a small delay and still a slow edge. When you compare rise times, check whether 10-90 % or 20-80 % is meant.

A falling edge works in the same way: 37 % remains after one time constant.

## When inductance joins

Now the wire has inductance as well. The current cannot stop at once (chapter 21). When the capacitor reaches the final voltage, current still flows and fills it *further*. The voltage goes above the target. This is **overshoot**. Then it swings back, below the target: **undershoot**. The voltage swings around its final value until the resistance has used up the energy. This is **ringing**.

{{#include figures/rlc-ringing.html}}

How long it rings depends on **damping**. A lot of resistance: no ringing, but a slower edge. Little resistance: a fast edge, and long ringing. A small resistor in series with the driver is a common compromise.

The ringing frequency of a simple circuit with little damping is

$$
f = \frac{1}{2 \pi \sqrt{L C}}
$$

This formula is also a detective's tool. Measure the frequency, estimate $C$, and you learn $L$. Then you can ask which wire is long enough to have it.

For a simple series circuit, ringing disappears when

$$
R > 2 \sqrt{L / C}
$$

## Worked example: a reset signal that is not ready

*Illustrative numbers.* A reset pin has a pull-up of 10 kΩ to 1.8 V. A capacitor of 100 nF to ground should delay the reset. The chip sees "1" when the voltage passes 1.26 V, which is 70 %.

$$
\begin{aligned}
\text{time constant} &= 10{,}000\ \text{Ω} \times 100\ \text{nF} \\
&= \res{1\ \text{ms}}
\end{aligned}
$$

When is 70 % reached? The table shows that it is between $1\,RC$ (63 %) and $2\,RC$ (86 %). In general, the time to reach a part $p$ of the final voltage is

$$
t = R\,C \times \ln\frac{1}{1 - p}
$$

For $p = 0.70$ it is $\ln(3.33) = 1.20$, so the time is $1.20\,RC$. The reset ends after 1.2 ms.

This counts from a supply that rises at once. If the supply rises slowly, the capacitor follows it, and reset can end before the supply is valid. A supervisor chip, which measures the supply, is safer.

Tolerances: the resistor may differ by 5 % and the capacitor by 20 %, each in both directions.

The two extreme cases:

| Case | Both factors | End of reset |
|---|---|---|
| Both low<br>(earliest) | 0.95 x 0.80<br>= 0.76 | 0.76 x 1.2 ms<br>= **0.91 ms** |
| Both high<br>(latest) | 1.05 x 1.20<br>= 1.26 | 1.26 x 1.2 ms<br>= **1.51 ms** |

Here we assume that the input switches at exactly 1.26 V. A data sheet usually gives two limits instead: surely 0 below one voltage, surely 1 above another. A real chip may switch anywhere between them. For the earliest end of reset, use the lower limit. With 30 % it is 0.357 x 0.76 ms = 0.27 ms.

If the chip needs 1.0 ms of reset after its clock is stable, this circuit is not safe at the early end. Also note that the edge is very slow: the voltage needs a long time to cross the input's decision level, and noise can cross it several times (chapter 24).

## Official term or teaching label?

- **Common:** time constant ($\tau$), rise time, slew rate (volts per time), overshoot, undershoot, ringing, damping, settling time.
- **Must be defined:** rise time (10-90 or 20-80 %), and settling time (settled to within *how much*?).
- **Simplified:** one $R$, one $L$ and one $C$. A real wire has them along its whole length (chapter 32).

## Silicon validation case

*This case is invented.*

**Symptom.** A counter in a chip counts button pulses. With a new cable of 20 cm it sometimes counts two for one pulse. The software team rules out a missing debounce delay, because the pulses come from a clean generator.

**Measurement.** At the input, the oscilloscope shows a fast rising edge with overshoot to 2.6 V (supply 1.8 V). It then falls to 1.1 V before it settles. The peaks are 10 ns apart. The input's decision level is about 0.9 V, with some uncertainty.

**First thought.** The undershoot reaches 1.1 V, which is above 0.9 V. So it should not count twice. But the probe itself changes the signal, and its long ground wire can ring too. Is the ringing real?

**Test 1.** Use a very short ground connection at the probe. The overshoot is now 2.4 V, and the lowest value is 1.3 V. Some of the ringing came from the probe, but most of it is real.

**Test 2.** Look at the *falling* edge as well. It is faster. It goes past 0 V to -0.9 V and then rises to 0.75 V, close to the decision level. A little noise is enough for a second pulse here! The problem is at the falling edge, which nobody had looked at.

**Test 3.** Put 33 Ω in series at the driver. The ringing nearly disappears. 100,000 pulses are counted correctly.

**Statement.** "Ringing after the falling edge came within 0.15 V of the decision level. Damping it with 33 Ω removed the extra counts in 100,000 pulses." Next, test at the other end of voltage and temperature. Also compare the highest and lowest voltage with the absolute maximum ratings of the pin. Ringing can stress or damage an input even when the count is right.

## What software sees

- **Slew rate and drive strength** settings change the edge. The strongest setting is not the best one. It can add ringing.
- **Debouncing** and input filters ignore changes that are too short. They can hide ringing, but they add delay.
- After switching on a pull-up, wait several time constants before you read the pin.

## Check yourself

<div class="quiz">

**1.** $R$ = 50 Ω and $C$ = 4 pF. What is the time constant?

- [ ] 12.5 ps
- [ ] 200 ps
- [ ] 138 ps

<details><summary>Answer</summary>

- [ ] This divides. The time constant is the product.
- [x] 50 Ω x 4 pF.
- [ ] This is the time to 50 %, 0.69 $RC$.

</details>

</div>

<div class="quiz">

**2.** After $2\,RC$, how much is still missing?

- [ ] 0 %
- [ ] 37 %
- [ ] 14 %

<details><summary>Answer</summary>

- [ ] The curve comes nearer and nearer but needs about 5 $RC$ to be within 1 %.
- [ ] This is after one $RC$.
- [x] 37 % of 37 %.

</details>

</div>

<div class="quiz">

**3.** Why can a stronger driver make a signal worse?

- [ ] Less resistance means less damping
- [ ] It fills the capacitance more slowly
- [ ] It adds capacitance to the load

<details><summary>Answer</summary>

- [x] The faster edge can overshoot and ring.
- [ ] It fills it faster.
- [ ] The ringing comes from the inductance and the missing damping.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the ringing figure.** What is the overshoot in percent? What is the ringing frequency? After which time does the solid curve stay within 15 % of 1 V?

- [ ] 150 %, 500 MHz, 2.3 ns
- [ ] 50 %, 1 GHz, 2.3 ns
- [ ] 50 %, 500 MHz, 1.5 ns
- [ ] 50 %, 500 MHz, 2.3 ns

<details><summary>Solution</summary>

- [ ] Overshoot is measured from the final value: 0.5 V above 1 V.
- [ ] From 1 to 3 ns is one full cycle, so 2 ns.
- [ ] At 2 ns the curve is 25 % away again.
- [x] After the extreme at 2 ns, the next one is only 12.5 % away.

<!-- -->

- Overshoot: 0.5 V above 1 V, so **50 %**.
- Peaks at 1 ns and 3 ns: 2 ns for one cycle, so **500 MHz**.
- The extreme at 2 ns is 25 % away. The one at 3 ns is only 12.5 % away. So the curve enters the 15 % range while it rises after 2 ns, at **about 2.3 ns**, and never leaves it again.

</details>

</div>

<div class="quiz">

**2. Calculate.** A ringing of 500 MHz is seen at a load of 5 pF. Solve the ringing formula for the inductance, and estimate it:

$$
L = \frac{1}{(2 \pi f)^2\,C}
$$

- [ ] 2 nH
- [ ] 20 nH
- [ ] 800 nH

<details><summary>Solution</summary>

- [ ] A factor of 10 is lost. $5 \times 10^{-12}$ x $9.87 \times 10^{18}$ is $4.93 \times 10^7$.
- [x] This suggests about 2 cm of loose wire, for example the ground wire of a probe.
- [ ] This uses $f$ in place of $2 \pi f$.

$$
\begin{aligned}
2 \pi f &= 2 \pi \times 500 \times 10^6 = 3.14 \times 10^9 \\[3pt]
(2 \pi f)^2 &= 9.87 \times 10^{18} \\[3pt]
(2 \pi f)^2\,C &= 9.87 \times 10^{18} \times 5 \times 10^{-12} \\
&= 4.93 \times 10^7 \\[3pt]
L &= \frac{1}{4.93 \times 10^7} = 2.0 \times 10^{-8}\ \text{H} \approx \res{20\ \text{nH}}
\end{aligned}
$$

As a rough rule, a loose wire has about 1 nH for each millimetre. 20 nH suggests about 2 cm of wire. A probe's ground wire could have this length. Check that first.

</details>

</div>

<div class="quiz">

**3. Decide.** An edge must cross 80 % of the supply within 1.0 ns. The load is 5 pF. Reaching 80 % takes $1.61\,RC$. Which driver setting do you choose?

- [ ] 60 Ω
- [ ] 80 Ω
- [ ] 120 Ω
- [ ] 240 Ω

<details><summary>Solution</summary>

- [ ] It is fast enough, but has less damping and larger current pulses than needed.
- [x] 0.64 ns, with room for variation.
- [ ] 0.97 ns: it fits, but with almost no margin.
- [ ] 1.9 ns, too slow.

$$
\begin{aligned}
RC &= \frac{1.0\ \text{ns}}{1.61} = 0.62\ \text{ns} \\[4pt]
R &= \frac{0.62\ \text{ns}}{5\ \text{pF}} = \res{124\ \text{Ω}}
\end{aligned}
$$

120 Ω fits, but with almost no margin: 1.61 x 0.6 = 0.97 ns. **80 Ω** gives 1.61 x 0.4 = 0.64 ns and leaves room for variation. 60 Ω is faster still, but it has less damping and larger current pulses. Confirm the choice with a measurement at the load.

</details>

</div>
