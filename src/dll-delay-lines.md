# Delay lines and the DLL

**Question:** a receiver should sample in the middle of each bit. How do we make a delay of exactly a quarter period from gates whose delay is never exact?

## A chain of small delays

A **delay line** is a row of equal delay elements, for example buffers. A selector, controlled by a **code**, chooses after how many elements the signal is taken. More elements, more delay.

The problem is familiar. If one element has 10 ps in a typical chip, it may have 8 ps in a fast one and 13 ps in a slow, hot one. "Code 25" means 250 ps in one chip and 325 ps in another. A code is **not** a time.

There are two answers:

1. **Measure:** find out how many elements make one period in *this* chip, now. Then calculate the needed code.
2. **Control:** change the delay of all elements until the whole chain is exactly one period long. This is a **delay-locked loop (DLL)**.

{{#include figures/delay-line.html}}

In the figure, the end of the chain is compared with the next clock edge. If it comes too late, all elements are made faster. When both agree, each of the 8 elements has $T/8$. A tap after 2 elements gives $T/4$.

## DLL and PLL

| | PLL | DLL |
|---|---|---|
| Has its own oscillator | Yes | No, only delays |
| Multiplies the frequency | Yes | Not in the basic form |
| Timing errors | Can accumulate from cycle to cycle until corrected | Start new with each input edge |
| Jitter of the input | Filters the fast part | Passes it on |
| Typical wrong lock | Outside the oscillator range | To two periods, or to the shortest delay |

The last line is a real trap. If the chain is $2T$ long, its end also meets a clock edge. A simple detector is satisfied: **harmonic lock**. Every tap is then twice as late as expected. A good design limits the range or checks for it.

## Finer than one element

A **phase interpolator** mixes two clocks, for example the taps at $T/8$ and $2T/8$. "30 % of the first and 70 % of the second" gives a point between them. The steps can be small, a few picoseconds or less. They are not perfectly equal. The unequal steps are described by DNL and INL, as for converters (chapter 25).

## Worked example: from period to code

*Illustrative numbers.* A delay line has 128 elements. The clock has $T$ = 800 ps. Firmware starts a measurement, and the hardware reports how many elements make one period.

| Condition | Elements in one period | Delay of one element |
|---|---|---|
| 0.80 V, 25 °C | 80 | 10.0 ps |
| 0.80 V, 100 °C | 72 | 11.1 ps |

We want a quarter period, 200 ps.

| Condition | Elements for a quarter period | Their delay |
|---|---|---|
| 25 °C | 80 / 4 = **20** | 20&nbsp;x&nbsp;10.0&nbsp;ps<br>= 200 ps |
| 100 °C | 72 / 4 = **18** | 18&nbsp;x&nbsp;11.1&nbsp;ps<br>≈ 200 ps |

Both give 200 ps.

If firmware keeps the code 20 while the chip warms up:

$$
20 \times 11.1\ \text{ps} = \res{222\ \text{ps}}
$$

The error is +22 ps.

**Resolution.** At 25 °C one step is 10 ps. The best code can be wrong by up to 5 ps. If one period had 82 elements, a quarter would be 20.5, and we must choose 20 or 21.

**Range.** In a fast chip at high voltage, an element may have 6 ps. The complete line has 128 x 6 = 768 ps. This is shorter than one period of 800 ps! The measurement cannot find a full period, and it reports the maximum, 128. Firmware that trusts this number calculates 32 elements: 32 x 6 = 192 ps instead of 200 ps. In this case the error is small, but at $T$ = 1,600 ps it would be a factor of two.

## Official term or teaching label?

- **Common:** delay line, tap, DLL, phase interpolator, harmonic lock, code.
- **Words that vary:** "coarse" and "fine" delay; "tap" for the output point or for the element; "phase" in degrees, where a full period is 360 degrees and $T/4$ is 90 degrees.
- **Illustrative:** all element delays.

## Silicon validation case

*This case is invented.*

**Symptom.** An image sensor sends data to a chip. After a start in a cold room, the picture is good. After 20 minutes, coloured points appear. A restart of the warm system repairs it completely.

**Think.** The restart changes nothing in the hardware. It repeats the *calibration*. So a value from the cold start is probably no longer right.

**Alternative ideas.** The sensor may drift, not the receiver. Or a program error builds up over time, and the restart clears it.

**Discriminating tests.**

1. Start warm and run for 20 minutes at constant temperature: no errors. A time-only software problem becomes unlikely.
2. Start cold, then warm up, and read the delay code: 20 all the time. Then run only the calibration again: it finds 18, and the errors stop.
3. Write 20 by hand in the warm system: the errors come back.

Test 3 is the strongest. The cause can be switched on and off.

**What we still do not know.** Does the delay line drift, or does the sensor's own timing? The element measurement says 80 elements when cold and 72 when warm. This change alone predicts 20 to 18. The delay line explains the result, and nothing is left for the sensor to explain, within one step.

**Repair.** Repeat the measurement regularly, or when the temperature changes by more than a limit. Change the code only when no data is being received, or by one step at a time if the hardware allows it.

## What software sees

- Log the *code* and the *elements per period* together. Then you can calculate a time.
- Codes at 0 or at the maximum are suspicious, even if the interface works.
- Changing a code can create a short false clock pulse. Follow the manual: stop the clock, or use the "update" mechanism.
- After a frequency change, all codes that mean a part of a period are wrong. Calibrate again.

## Check yourself

1. Why is "code 20" not a time?
2. A DLL with 8 elements has locked to $2T$. What delay has the tap that should give $T/4$?
3. Does a DLL remove jitter of its input clock?

<details><summary>Answer</summary>

1. The delay of one element depends on process, voltage and temperature.
2. $T/2$, twice as much.
3. No, it passes most of it on.

</details>

## Exercises

**1. Read the figure.** After which element do you take a delay of $3T/4$? What does the tap give if the supply voltage changes slowly?

<details><summary>Solution</summary>

After element **6**, because $6 \times T/8 = 3T/4$. When the voltage changes slowly, the loop corrects all elements, so it stays $3T/4$. A fast dip is over before the loop reacts, and the tap moves for this time.

</details>

**2. Calculate.** $T$ = 500 ps. A measurement finds 62 elements per period. Which code is nearest to $T/4$? What is the real delay, and the error?

<details><summary>Solution</summary>

$$
\begin{aligned}
\text{one element} &= \frac{500}{62} = 8.06\ \text{ps} \\[4pt]
\frac{62}{4} &= \res{15.5}
\end{aligned}
$$

The codes 15 and 16 are equally near:

$$
\begin{aligned}
15 \times 8.06 &= \res{121\ \text{ps}} \\
16 \times 8.06 &= \res{129\ \text{ps}}
\end{aligned}
$$

The error is -4 ps for code 15 and +4 ps for code 16.

</details>

**3. Diagnose.** Firmware logs the elements per period for 100 chips. 97 chips have 70 to 95. Two chips have 128, and one has 41. The line has 128 elements. Explain both groups and propose a test for each.

<details><summary>Solution</summary>

**128** is the maximum. The line is too short for one period in these fast chips, or the measurement failed. Test: use a shorter clock period. The number should then become smaller than 128 and be plausible.

**41** is about half of 82. The hardware may have found a *half* period, for example by comparing with the wrong clock edge, or the chip is really two times slower. Test: read the speed monitor. If the chip is typical, repeat the measurement at several periods and see whether the result is always half.

Do not simply average the 100 values. The three unusual ones carry the information.

</details>
