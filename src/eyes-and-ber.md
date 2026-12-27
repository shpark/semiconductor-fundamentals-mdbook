# Eye diagrams and bit error rate

**Question:** a link sends billions of bits each second. How do we see, in one picture, whether it is healthy?

## Many bits, one picture

Cut the received signal into pieces of one or two bit times. Draw all pieces over each other. The 1s form the top, the 0s form the bottom, and the edges cross at both sides. The empty area in the middle is the **eye**.

{{#include figures/eye-diagram.html}}

- **Eye height:** the distance between the lowest 1 and the highest 0. It shows voltage margin. ISI, crosstalk and noise make it smaller.
- **Eye width:** the time between the last late edge on the left and the first early edge on the right. It shows timing margin. Jitter makes it smaller.
- **Mask:** a forbidden area. If a trace enters it, the test fails.

The receiver samples at one point: a time and a Vref. The question is the distance from this point to the walls of the eye. It is the safe window of chapter 6, now in two dimensions.

An eye on an oscilloscope shows the signal at the *probe*. The receiver's own decision point, inside the chip and after its equalizer, cannot be reached. Therefore many chips measure an **internal eye**: they move the sampling time and Vref step by step and count errors at each point.

## The edge of an eye is not a line

The longer you collect, the more rare traces appear, and the smaller the eye becomes. An eye from 1,000 bits is always more beautiful than one from a billion.

So the size of an eye needs a companion: the **bit error rate (BER)**, or bit error ratio:

$$
\text{BER} = \frac{\text{wrong bits}}{\text{all bits}}
$$

A "contour at BER $10^{-9}$" is the line on which one bit in a billion is wrong.

## The bathtub

Keep Vref fixed and move only the sampling time. Plot BER on a multiplying scale. Near both edges, BER is high. It falls steeply towards the middle. The picture looks like a bathtub.

{{#include figures/ber-bathtub.html}}

| Sampling time | BER |
|---|---|
| 14 ps | $10^{-3}$ |
| 18 ps | $10^{-6}$ |
| 21 ps | $10^{-9}$ |
| 79 ps | $10^{-9}$ |
| 82 ps | $10^{-6}$ |
| 86 ps | $10^{-3}$ |

*(Illustrative, for a bit time of 100 ps.)*

At $10^{-9}$ the opening is 79 - 21 = 58 ps. At $10^{-3}$ it seems to be 72 ps.

To see $10^{-15}$ directly at 10 Gb/s takes more than a day for a single error. So people measure the steep walls down to about $10^{-9}$ and *extend* them with a model. This is only right if the walls continue in the same way.

## How long must a test run?

If no error is seen in $N$ bits, what do we know? Not that BER is zero. With about 95 % confidence we may say

$$
\text{BER is below } \frac{3}{N}
$$

This is the **rule of three** (more in chapter 44). It assumes that errors are independent. To show $10^{-12}$, we need $3 \times 10^{12}$ bits without an error. At 10 Gb/s:

$$
\frac{3 \times 10^{12}}{10^{10}\ \text{per second}} = \res{300\ \text{s}} = 5\ \text{minutes}
$$

## Worked example: from errors to a statement

*Illustrative numbers.* A link has 16 lanes at 8 Gb/s each. The test runs for 10 minutes. Lane 9 has 3 errors, the others have none.

Bits in each lane:

$$
8 \times 10^9 \times 600 = 4.8 \times 10^{12}
$$

Lane 9:

$$
\frac{3}{4.8 \times 10^{12}} = \res{6 \times 10^{-13}}
$$

The others, each (95 % confidence):

$$
\text{below } \frac{3}{4.8 \times 10^{12}} = \res{6 \times 10^{-13}}
$$

All 15 together, as an average:

$$
\text{below } \frac{3}{7.2 \times 10^{13}} = \res{4 \times 10^{-14}}
$$

Surprise: lane 9 is measured at about the same number that is only an *upper limit* for each other lane. So we have not proved that lane 9 is different from each single lane. But 0 errors in 15 lanes together, and 3 in one, is a strong hint. If all lanes were equal, three errors in the same lane by chance would be rare: the second and third must hit the same lane as the first, 1/16 x 1/16, which is 1 in 256.

The useful next step is not a longer run. It is a run with *stress*: move the sampling time by a fixed amount in all lanes, and compare. If lane 9 is weaker, its errors grow much earlier.

## Official term or teaching label?

- **Common:** eye height, eye width, mask, BER, bathtub curve, unit interval (UI, one bit time), contour.
- **BER** is used for both *rate* and *ratio*. Here it is a ratio without a time unit.
- **Before or after correction:** many links correct errors. "Raw" BER is before the correction. Always say which one.
- **Second meaning:** "bathtub curve" also describes failures over the life of a product (chapter 40).

## Silicon validation case

*This case is invented.*

**Symptom.** Internal eye scans of 20 chips are all good, 55 to 60 ps wide. One product with these chips shows a burst of errors every few hours.

**First thought.** The scans prove that the link is good, so the errors come from software.

**What do the scans prove?** Each point was measured for 1 ms: $10^7$ bits at 10 Gb/s. So they show the eye at about $10^{-6}$ or $10^{-7}$. They were made at one moment, with a quiet system.

A burst every few hours is not a rate of independent errors. It is an *event*. A scan of a few seconds will almost never meet it.

**Plan.** Do not improve the average. Catch the event:

1. Log every error with a time stamp, and with temperature, voltage minimum and PLL status.
2. Look for a rhythm. Result: the bursts come 2 s after a fan changes speed.
3. Force it: switch the fan every 10 s. Bursts appear at once.
4. Remove it: supply the fan separately. No burst in 48 hours.

**Statement.** "The bursts follow the fan's switching, through its supply connection. The eye was good before and after the event." A BER over a long time would have hidden this: a few hundred errors in $10^{15}$ bits look excellent.

## What software sees

- Counters of corrected errors. A slowly growing number is a warning, long before data is lost.
- An error counter can *saturate* (stop at its maximum) or wrap around. Read it often enough.
- For an eye scan: set time and Vref, wait, clear the counter, run a fixed number of bits, read, repeat. Restore the original point afterwards.
- Before you trust "zero errors", inject an error, and see whether the counter sees it.

## Check yourself

<div class="quiz">

**1.** Why does the eye become smaller with a longer measurement?

- [ ] The receiver becomes warmer
- [ ] Rare, large deviations appear
- [ ] The noise grows with time

<details><summary>Answer</summary>

- [ ] It happens at constant temperature too.
- [x] More bits contain more extreme cases.
- [ ] Its RMS value stays the same.

</details>

</div>

<div class="quiz">

**2.** $10^{10}$ bits without an error: which BER can you claim with 95 % confidence?

- [ ] 0
- [ ] Below $10^{-10}$
- [ ] Below $3 \times 10^{-10}$

<details><summary>Answer</summary>

- [ ] A rare error may simply not have happened yet.
- [ ] With this rate, no error would still appear in 37 % of the runs.
- [x] The rule of three.

</details>

</div>

<div class="quiz all">

**3.** "The eye width is 60 ps." What is missing in this sentence? Select all that are true.

- [ ] The BER or the number of bits
- [ ] The place of measurement
- [ ] The unit
- [ ] The pattern

<details><summary>Answer</summary>

- [x] The width depends on it.
- [x] The eye at the driver is not the eye in the receiver.
- [ ] Picoseconds are there.
- [x] Some patterns have more ISI than others.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the bathtub table.** Which sampling time is best, and how much timing margin is there on each side at $10^{-9}$?

- [ ] 50 ps, 58 ps
- [ ] 50 ps, 29 ps
- [ ] 21 ps, 58 ps

<details><summary>Solution</summary>

- [ ] This is the whole width. Each side has half of it.
- [x] The walls are at 21 and 79 ps.
- [ ] 21 ps lies on the wall itself, with no margin to the left.

</details>

</div>

<div class="quiz">

What do you know after a clock drift of +20 ps?

- [ ] Errors will show the problem at once
- [ ] Only 9 ps of margin remain on one side
- [ ] The margin is still 29 ps

<details><summary>Solution</summary>

- [ ] At 70 ps the BER is probably still below $10^{-9}$.
- [x] An ordinary error count may show nothing. That is why margin should be measured.
- [ ] The walls stay where they are while the sampling point moves.

The centre is (21 + 79) / 2 = **50 ps**, with a margin of **29 ps** on each side. After a drift to 70 ps, 9 ps remain on the right. The table has no value at 70 ps. If the walls keep falling towards the middle, the BER there is still below $10^{-9}$, and an ordinary error count may show nothing. This is an inference. Only a measurement at 70 ps can confirm it. This is why margin should be measured, and not only errors.

</details>

</div>

<div class="quiz all">

**2. Calculate.** You must show BER below $10^{-13}$ with 95 % confidence on a lane of 32 Gb/s. Select all that are true.

- [ ] About 5 minutes without an error are enough
- [ ] About 16 minutes without an error are enough
- [ ] If one error appears, start again until a run has none
- [ ] A plan that allows one error needs a test about 1.6 times longer

<details><summary>Solution</summary>

- [ ] This is $10^{13}$ bits. The rule of three needs three times as many.
- [x] $3 \times 10^{13}$ bits.
- [ ] Repeating a test until it passes once proves nothing.
- [x] The limit for one error is about $4.7 / N$. Fix this before the test.

$$
\begin{aligned}
\text{bits} &= \frac{3}{10^{-13}} = 3 \times 10^{13} \\[4pt]
\text{time} &= \frac{3 \times 10^{13}}{3.2 \times 10^{10}\ \text{per second}} \\[4pt]
&= 938\ \text{s} \approx \res{16\ \text{minutes}}
\end{aligned}
$$

If one error appears, this claim is not shown by this run. The limit for one error is about $4.7 / N$, so the test must be about 1.6 times longer in total. This rule must be fixed *before* the test. Even then, a longer run only after an error gives about 92 % confidence and not 95 %. For the full 95 %, plan the longer test from the start and allow at most one error. Repeating a test until it passes once proves nothing.

</details>

</div>

**3. Diagnose.** Lane A has 100 errors, spread evenly over an hour. Lane B has 100 errors, all within 2 ms. Both have the same BER. What do you do differently?

<details><summary>Solution</summary>

**Lane A:** a constantly thin margin. Measure the eye, look at Vref, sampling time, ISI and noise.

**Lane B:** one event. Look at what happened at that time: supply, clock lock, temperature change, another block, a switching device. Log events and try to repeat them. An eye scan would probably look normal.

</details>
