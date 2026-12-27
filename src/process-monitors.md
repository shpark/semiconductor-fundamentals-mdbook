# Process monitors: asking the chip how fast it is

**Question:** a finished chip lies on the board. How can we find out where its transistors are, compared with typical?

## A stopwatch made of inverters

We cannot see a transistor's speed from outside. But we can build a small circuit whose *frequency* depends on it.

Connect an odd number of inverting gates in a loop. If the input of the first gate is 1, the signal comes back as 0. Then it goes around again and comes back as 1. The loop never rests. This is a **ring oscillator**.

{{#include figures/ring-monitor.html}}

An edge must travel around twice for one full period, once as a rising and once as a falling edge at each gate:

$$
\begin{aligned}
\text{period} &= n \times (\text{rising delay} \\
&\qquad\ + \text{falling delay})
\end{aligned}
$$

Here $n$ is the number of gates.

The frequency may be too high to count directly. A **divider** produces one edge for every 16 periods. A **counter** counts these edges during a known time window, which comes from an accurate clock on the board. The result is a number that software can read.

## Worked example: from delay to count

*Illustrative numbers.* A ring has 101 gates with 10 ps for each edge. The divider is 16, and the window is 10 microseconds (µs).

$$
\begin{aligned}
\text{period} &= 101 \times (10 + 10) = 2{,}020\ \text{ps} \\[4pt]
\text{frequency} &= \frac{1}{2{,}020\ \text{ps}} \approx 495\ \text{MHz} \\[4pt]
\text{after the divider} &= \frac{495}{16} \approx 30.9\ \text{MHz} \\[4pt]
\text{count in 10 µs} &= 30.9\ \text{million} \times 0.00001 \\
&\approx \res{309}
\end{aligned}
$$

(1 MHz is one million cycles in a second. In 1 µs, a 1 MHz signal has one cycle.)

The counter shows whole numbers only. One count is 1 / 309, or about 0.3 %. If 0.3 % is too coarse, use a longer window: 100 µs gives about 3,094 counts and steps of 0.03 %. But then temperature and voltage must also stay steady for longer.

## A speed monitor sees everything, not only process

A lower supply voltage also makes the ring slower. So does a change of temperature. Suppose that 1 % less voltage lowers this ring's frequency by 1.5 %. A chip with a supply 20 mV below 800 mV has 2.5 % less voltage and a count that is 3.75 % lower. It looks like a slower *process*, but it is a normal chip with a bad supply.

Before you compare the process of two chips:

1. measure both at the same voltage **at the chip**, and the same temperature;
2. wait until the temperature is stable;
3. stop other activity that loads the supply;
4. repeat the reading, and note how much it changes.

The opposite use is also possible. After the process of a chip is known, the same ring can watch its voltage and temperature. One reading cannot do both jobs at once.

## Two unknowns need two monitors

An ordinary ring adds NMOS and PMOS delays. Chapter 17 showed the result: SF looks like TT. The solution is a second ring in which one transistor type does most of the work. For example, special gates make one edge much slower than the other.

*Illustrative example.* $N$ is the delay factor of the NMOS and $P$ that of the PMOS. Typical is 1.0.

- Ring A, balanced: period = $50N + 50P$. Typical: 100 ps.
- Ring B, mostly NMOS: period = $80N + 20P$. Typical: 100 ps.

A die gives A = 100 ps and B = 112 ps. Find $N$ and $P$.

$$
\begin{aligned}
\text{from A:}\quad 50N + 50P &= 100 \\
P &= 2 - N \\[6pt]
\text{in B:}\quad 80N + 20\,(2 - N) &= 112 \\
80N + 40 - 20N &= 112 \\
60N &= 72 \\
N &= \res{1.2} \\[6pt]
P &= 2 - 1.2 = \res{0.8}
\end{aligned}
$$

The NMOS is slow and the PMOS is fast: this die lies in the SF direction. Ring A alone says "perfectly typical".

## What a monitor represents

A ring is a *sample*, like a thermometer on one wall of a house. Ask four questions:

- **Where is it?** Another area of the die can be different.
- **Which transistors?** A ring from fast transistor types says little about slow, low-leakage ones (chapter 13).
- **Which gates and wires?** A ring of small inverters contains almost no long wire. A real critical path may be half wire.
- **Which voltage supply?** The monitor may be connected to another supply than the block that you study.

Other monitors also exist. Some measure leakage current. Some copy a critical path, often called a *replica path*. Memory blocks may have their own monitors. The test structures between the dies (chapter 18) measure single transistors, but they are normally cut away when the wafer is divided.

## Official term or teaching label?

- **Common in industry:** ring oscillator, process monitor, replica path. Company names for monitor blocks differ widely.
- **Watch the direction:** some reports give a frequency or count, where high is fast. Others give a delay or period, where high is slow. A normalized value may be "percent of typical". Write the unit.
- **Teaching assumptions:** the 1.5 % rule, the coefficients of rings A and B, and all other numbers.

## Silicon validation case

*This case is invented.*

**Symptom.** Monitor readings from two test sites are compared. The mean at site 1 is 309 counts, at site 2 it is 300 counts. The dies come from the same wafers. Somebody proposes: "Site 2 received the slower parts."

**Think in sizes.** 300 / 309 is 0.971, so 2.9 % slower. With the 1.5 % rule, about 1.9 % less voltage would do the same. At 800 mV this is 15 mV.

**Explanations and predictions.**

| Explanation | If 10 dies are exchanged between the sites |
|---|---|
| The dies are different | The low values move with the dies |
| Voltage or temperature is different at the sites | The low values stay at site 2 |
| The time window is different | The low values stay at site 2 |

The exchange separates the first idea from the other two. It costs one afternoon.

**Result.** The low values stay at site 2. The next measurement is the voltage at the chip: 799 mV and 798 mV. The difference of 1 mV explains only about 0.2 %. The temperature is equal too. Finally, the engineers measure the window: site 2 uses a clock divider setting that gives 9.7 µs instead of 10 µs.

$$
\frac{309 \times 9.7}{10} = 299.7 \approx \res{300}
$$

**Lesson.** The chips were equal, and even the voltage was right. The *ruler* was shorter. A count has a meaning only together with its window.

## What software sees

- A sequence: enable the ring, wait, open the window, wait, close it, read the count, disable the ring. If the counter is read while it still runs, the bits may be inconsistent (chapter 8).
- A counter with a maximum. A long window and a fast die can make it overflow and start again from 0. A very fast chip then appears very slow. Check for an overflow flag.
- Stored values from production test were measured at the *production* voltage and temperature. Compare them only with readings under the same conditions.

## Check yourself

<div class="quiz">

**1.** Why does the ring need an odd number of inverting gates?

- [ ] An even number would make it too fast
- [ ] The signal must come back inverted
- [ ] Rising and falling delays would not be equal

<details><summary>Answer</summary>

- [ ] With an even number it would not oscillate at all.
- [x] So no steady state exists.
- [ ] They may differ in any ring.

</details>

</div>

<div class="quiz">

**2.** A die has a high ring period. Is it fast or slow?

- [ ] Slow
- [ ] Fast
- [ ] Neither: the period does not depend on speed

<details><summary>Answer</summary>

- [x] Each trip around the ring takes longer.
- [ ] A high *frequency* would mean fast.
- [ ] The period is the sum of the gate delays.

</details>

</div>

<div class="quiz all">

**3.** A monitor gives a low count. Which reasons other than process are possible? Select all that are true.

- [ ] A lower voltage
- [ ] A longer window
- [ ] An overflow of the counter
- [ ] Another temperature

<details><summary>Answer</summary>

- [x] The gates become slower.
- [ ] It gives a higher count, unless the counter overflows.
- [x] It starts again from 0.
- [x] It changes the delay of the gates.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the data.** Rings A and B from the text give these periods. For each die, find the direction (TT, SS, FF, SF or FS).

| Die | Ring A | Ring B |
|---|---|---|
| 1 | 120 ps | 120 ps |
| 2 | 100 ps | 88 ps |
| 3 | 100 ps | 100 ps |

- [ ] 1: SS, 2: FF, 3: TT
- [ ] 1: SS, 2: SF, 3: TT
- [ ] 1: SS, 2: FS, 3: TT
- [ ] 1: FF, 2: FS, 3: TT

<details><summary>Solution</summary>

- [ ] At FF, ring A would be faster than 100 ps too.
- [ ] For die 2, $N$ = 0.8 and $P$ = 1.2. A factor below 1 means fast, so the NMOS is fast.
- [x] Ring A is the same for dies 2 and 3. Only ring B separates them.
- [ ] Longer periods mean slower gates.

Use $P = A / 50 - N$, where $A$ is the period of ring A, and put it into B.

| Die | Equations | Result |
|---|---|---|
| 1: **SS** | $P = 2.4 - N$<br>$80N + 48 - 20N = 120$<br>$60N = 72$ | $N = 1.2$<br>$P = 1.2$ |
| 2: **FS** | $P = 2.0 - N$<br>$80N + 40 - 20N = 88$<br>$60N = 48$ | $N = 0.8$<br>$P = 1.2$ |
| 3: **TT** | $P = 2.0 - N$<br>$80N + 40 - 20N = 100$<br>$60N = 60$ | $N = 1.0$<br>$P = 1.0$ |

A factor above 1 means more delay, so slow. Dies 2 and 3 have the same ring A.

</details>

</div>

<div class="quiz">

**2. Calculate.** A 12-bit counter can count from 0 to 4,095. The divided ring clock is 30.9 MHz on a typical die, and up to 40 % faster on the fastest die at high voltage. What is the longest safe window? Use whole multiples of 10 µs.

- [ ] 130 µs
- [ ] 100 µs
- [ ] 90 µs
- [ ] 60 µs

<details><summary>Solution</summary>

- [ ] This uses the typical die. The fastest die would overflow.
- [ ] The fastest die would reach 4,326, and the counter would show 230.
- [x] The fastest die reaches about 3,893.
- [ ] This is safe too, but not the longest one.

$$
\begin{aligned}
\text{fastest clock} &= 30.9 \times 1.4 = 43.26\ \text{MHz} \\[4pt]
\text{counts in 10 µs} &= 432.6 \\[4pt]
\frac{4{,}095}{432.6} &= \res{9.47}
\end{aligned}
$$

Nine steps of 10 µs fit: **90 µs**, with about 3,893 counts. A window of 100 µs would give 4,326. The counter would start again and show 4,326 - 4,096 = 230. This looks like an extremely slow die.

</details>

</div>

**3. Diagnose.** A chip's monitor reads 5 % slower while the main processor runs a heavy program than when it is idle. The process of a chip cannot change in a second. What are two likely causes, and how do you separate them by looking at *time*?

<details><summary>Solution</summary>

**Supply voltage:** a heavy load takes more current, and the voltage at the gates falls (chapter 29). This happens within microseconds or faster.

**Temperature:** the chip becomes warmer over milliseconds to seconds or longer.

Read the monitor many times, starting before the program starts. A sudden step at the start suggests voltage. A slow change afterwards suggests temperature. Both can be present. Note that at low voltage, heat may even make the ring *faster* (chapter 36), so use the temperature sensor and a voltage measurement to confirm.

</details>
