# Noise

**Question:** nobody touches the circuit, and the voltage still moves. How much movement is too much?

## Two families

**Random noise** comes from nature. Electrons move at random because the material is warm. This *thermal noise* exists in every resistance. Transistors add other kinds. Random noise has no pattern, and very large values are rare but possible.

**Interference** comes from other circuits: a clock line beside a sensor line, a switching regulator, a radio. It has a source, and often a rhythm. If you find the source, you can remove it.

The first question is always: which family is it? Random noise must be *budgeted*. Interference can be *found*.

A simple test: change something in the suspected source. Stop its clock, or change its frequency. If the disturbance follows, you have found interference.

## How large is noise?

A noisy voltage has no single value, so we use statistics (chapter 16):

- **RMS** (root mean square): for noise around a mean of zero, this is the same as **sigma**.
- **Peak-to-peak**: the largest minus the smallest value that was *seen*.

Peak-to-peak has a trap. The longer you look, the larger it becomes, because rare values appear. "Noise is 20 mV peak-to-peak" says little without the number of samples. RMS does not grow in this way.

For a bell curve, a single sample exceeds the mean by more than

| Distance | One side, about |
|---|---|
| 3 sigma | 1 in 740 |
| 4 sigma | 1 in 32,000 |
| 5 sigma | 1 in 3.5 million |
| 6 sigma | 1 in 1 billion |

A chip that decides a billion times per second meets the "one in a billion" case every second.

## Averaging helps, but not against everything

Take $N$ independent readings and average them. The random part becomes smaller by the square root of $N$:

$$
\text{sigma of the average} = \frac{\sigma}{\sqrt{N}}
$$

Here $\sigma$ is the sigma of a single reading.

16 readings: 4 times better. 100 readings: 10 times better. To halve the noise you need four times the time.

{{#include figures/noise-average.html}}

An **offset** is a constant error. Averaging does not touch it. A thousand readings of a wrong ruler give a very precise wrong answer. Slow drift and interference with a fixed relation to the sampling clock also remain.

## Adding noise

Independent random sources add by squares, as in chapter 16. For 3 mV and 4 mV RMS:

$$
\sqrt{3^2 + 4^2} = \sqrt{9 + 16} = \res{5\ \text{mV RMS}}
$$

Interference with a known worst value is different. It is added directly, because it can always arrive at the bad moment. So a typical budget is:

$$
\text{needed margin} = D + n\,\sigma
$$

where $D$ is the sum of the worst known disturbances and $\sigma$ is the random sigma, with $n$ chosen from the table and the allowed error rate.

## Worked example: is the margin enough?

*Illustrative numbers.* A receiver decides between 0 and 1. The signal is 60 mV away from the decision level. Known disturbances: crosstalk (disturbance from a neighbouring wire, chapter 33) 15 mV worst case, supply ripple (a small regular movement of the supply voltage) 10 mV worst case. Random noise: 3 mV RMS from the input, 4 mV RMS from the reference.

The random parts together are 5 mV RMS. First the margin after the known part, then the same margin in sigma:

$$
\begin{blocks}
\text{margin left} &= \term{60}{signal} - \term{15}{crosstalk} - \term{10}{supply ripple} = \res{35\ \text{mV}} \\
\text{in sigma} &= 35 / 5 = \res{7\ \text{sigma}}
\end{blocks}
$$

7 sigma is far. Errors from this cause are very rare, about 1 in $10^{12}$.

Now the signal shrinks by 15 mV at a slow, cold corner:

$$
\frac{45 - 25}{5} = \res{4\ \text{sigma}}
$$

This means about 1 error in 32,000.

25 % less signal made errors about 25 million times more frequent. This **cliff** is typical for noise-limited systems. A test at room temperature shows "no errors at all", and nothing warns you.

## Official term or teaching label?

- **Common:** RMS, peak-to-peak, thermal noise, interference, noise margin, signal-to-noise ratio (SNR).
- **Two meanings:** *noise margin* of a logic gate is the difference between output and input voltage limits. In everyday lab talk it means any distance to the decision level.
- **Teaching assumptions:** a perfect bell curve far out in the tails, and independence. Real tails must be measured (chapter 35).

## Silicon validation case

*This case is invented.*

**Symptom.** A temperature sensor on a chip reads 40.2 °C with a spread of 0.8 °C RMS. The specification asks for 0.3 °C. The team averages 16 readings and expects 0.8 / 4 = 0.2 °C. The result is 0.6 °C.

**Think.** Averaging helped much less than it should. So the readings are *not independent*, or the disturbance is not random.

**Measurement.** Plot 1,000 readings against time instead of only calculating sigma. A slow wave appears, with a period of 40 readings. One reading takes 25 µs. So the wave has a period of 1 ms: 1 kHz.

**Explanations.** The firmware has a timer interrupt every 1 ms. It wakes the processor, which draws current and moves the sensor's supply. Or the chip really becomes warmer and cooler with this rhythm. The second is less probable, because 1 ms is short compared with the heating of a whole chip. But a small hot spot can react quickly, so test it.

**Test.** Change the timer to 2 ms. The wave now has a period of 80 readings. The cause is connected to the timer. Then move the sensor's reading to a moment at which the processor sleeps. The spread is 0.25 °C without averaging.

**Lesson.** Look at noise *over time* before you calculate one number from it. The rhythm was the fingerprint.

## What software sees

- Reading a sensor right after switching on a large block gives a disturbed value.
- For averaging, choose a number of samples that covers whole periods of a known interference. In the case above, 40 samples cover exactly one wave, and the wave cancels.
- A **median** (the middle value after sorting) ignores a few wild values better than an average does. But do not hide wild values without counting them.

## Check yourself

<div class="quiz">

**1.** You need noise 5 times smaller by averaging. How many readings do you need, if the noise is random and independent?

- [ ] 5
- [ ] 10
- [ ] 25

<details><summary>Answer</summary>

- [ ] This makes it only about 2.2 times smaller.
- [ ] This makes it only about 3.2 times smaller.
- [x] Noise falls with the square root of the number of readings.

</details>

</div>

<div class="quiz">

**2.** Which value grows if you measure longer?

- [ ] RMS
- [ ] Peak-to-peak
- [ ] The average

<details><summary>Answer</summary>

- [ ] It settles at a steady value.
- [x] Rare large values appear.
- [ ] It becomes more exact, not larger.

</details>

</div>

<div class="quiz">

**3.** How do you test whether a disturbance comes from a certain clock?

- [ ] Change or stop this clock
- [ ] Average more readings
- [ ] Add a capacitor to the supply

<details><summary>Answer</summary>

- [x] See whether the disturbance follows.
- [ ] This hides the disturbance but does not name its source.
- [ ] This tests one path into the circuit, not the source.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** The averages lie around 502 mV, and the true value is 500 mV. A colleague proposes averages of 1,600 readings in place of 16. What will improve?

- [ ] The offset of 2 mV
- [ ] Spread and offset
- [ ] Only the spread

<details><summary>Solution</summary>

- [ ] Every reading has it, so the average has it too. It needs calibration.
- [ ] Averaging does not move the centre.
- [x] It becomes 10 times smaller than with 16 readings.

The averages lie around 502 mV, so the offset is **2 mV**. With 1,600 readings, the spread becomes 10 times smaller than with 16. The offset of 2 mV stays. It needs calibration against a known voltage.

</details>

</div>

<div class="quiz">

**2. Calculate.** Three independent random sources have 2, 3 and 6 mV RMS. Find the total. Which one do you attack first? What is the total if this one is halved?

- [ ] 11 mV, the 6 mV source, then 8 mV
- [ ] 7 mV, the 6 mV source, then 4.7 mV
- [ ] 7 mV, the 2 mV source, then 6.8 mV
- [ ] 7 mV, the 6 mV source, then 3.5 mV

<details><summary>Solution</summary>

- [ ] Independent noise does not simply add.
- [x] $\sqrt{49}$ and $\sqrt{22}$.
- [ ] The smallest source hardly matters in the squares.
- [ ] Only this source halves. The other two stay.

$$
\begin{aligned}
\sqrt{4 + 9 + 36} &= \sqrt{49} \\
&= \res{7\ \text{mV RMS}}
\end{aligned}
$$

With the 6 mV source halved:

$$
\begin{aligned}
\sqrt{4 + 9 + 9} &= \sqrt{22} \\
&\approx \res{4.7\ \text{mV RMS}}
\end{aligned}
$$

Attack the 6 mV source. Removing the 2 mV source completely would only give $\sqrt{45} = 6.7$ mV.

</details>

</div>

**3. Diagnose.** A comparator output shows false pulses only while a motor of the test handler runs. An engineer adds a capacitor to the chip's supply, and nothing changes. What next?

<details><summary>Solution</summary>

The motor is a clear source: this is interference. The capacitor tested one path, the supply. Other paths remain: the signal wire, the reference voltage, the ground connection between handler and board, or the field around the cable.

Separate them one at a time. Short the input at the chip to a quiet voltage: if the pulses stop, they came in through the input wire. Move or shield the cable. Run the board from a battery to cut the ground path. Each test should predict a different result for each path.

</details>
