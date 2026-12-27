# Why no two chips are equal

**Question:** two chips come from the same design. Why is one faster, and how do we describe the difference with numbers?

## The same recipe, a different cake

A chip factory repeats hundreds of steps: add a thin layer, print a pattern, remove material, heat the wafer. Every step has a small error. A layer is one percent thicker. A line is a little narrower. A furnace is slightly warmer at one side.

These errors change the transistors. A shorter gate (a narrower printed line) or a lower threshold voltage usually gives more current, so the gate switches earlier. No step has failed. This is normal **process variation**.

It helps to ask *over which distance* things differ:

| Level | What differs | Example of a cause |
|---|---|---|
| Lot to lot | Groups of wafers made together, often 25 | A machine was adjusted between two lots |
| Wafer to wafer | Wafers in one lot | Different place in the furnace |
| Die to die | Dies on one wafer | Centre and edge are not treated equally |
| Within one die | Transistors in one chip | Local pattern, or the random position of single atoms |

The first three levels move **all transistors of a die together**. This is called *global* variation. The last level makes neighbours differ. It is called *local* variation, or *on-chip variation*.

## Systematic or random?

**Systematic** variation has a pattern that repeats. Dies at the wafer edge may always be slower. If we know the position, we can predict part of the delay.

**Random** variation cannot be predicted for a single transistor. A small transistor may contain only a modest number of the special atoms that set its threshold (chapter 10). One transistor receives a few more than its neighbour, by chance. We can only say how large the spread is.

The difference decides what to do. A pattern has a cause that can perhaps be repaired. Random spread needs margin.

## Two numbers for a crowd: mean and sigma

Suppose that five dies have path delays of 94, 98, 100, 102 and 106 ps.

The **mean** is 500 / 5 = 100 ps. It says where the crowd is. It does not say how wide it is.

The **standard deviation**, written **sigma** ($\sigma$ in formulas), measures the width:

| Step | Result |
|---|---|
| 1. Distance from the mean | -6, -2, 0, +2, +6 |
| 2. Square each distance | 36, 4, 0, 4, 36 |
| 3. Add them | 80 |
| 4. Divide by (number - 1) | 80 / 4 = 20 |
| 5. Take the square root | sigma = about 4.5 ps |

Squaring makes all distances positive and gives far values more weight. In step 4 we divide by 4 and not by 5, because the mean was calculated from the same five dies. It lies closer to them than the true mean of the production does, so the squared distances are a little too small on average. Dividing by (number - 1) corrects this for the variance, the square of sigma, if the samples are independent and come from the same distribution.

Many small independent errors, added together, often give a **bell curve**, also called a normal or Gaussian distribution. For a bell curve:

- about 68 % of the values are within 1 sigma of the mean;
- about 95 % are within 2 sigma;
- about 99.7 % are within 3 sigma.

{{#include figures/variation-bell.html}}

Two warnings. Real data is not always a bell. Leakage current, for example, usually has a long tail at the high side. And five dies are far too few to know what happens at 3 sigma.

## Adding spreads

The levels add up. If they are independent, which means that one does not influence the other, **the squares of the sigmas add**, not the sigmas themselves.

$$
\sigma_{\text{total}} = \sqrt{\sigma_1^2 + \sigma_2^2 + \sigma_3^2 + \dots}
$$

Here $\sigma_1$, $\sigma_2$ and $\sigma_3$ are the sigmas of the single levels.

Why? It is unlikely that all the errors are bad in the same chip at once. Some errors cancel. So the total is smaller than the simple sum.

## Worked example: from one gate to the wafer

*All values are illustrative.*

**Part 1: the levels.** A path has a mean delay of 100 ps. The sigmas are 4 ps for lots, 2 ps for wafers, 2 ps for dies, and 1 ps for local variation.

$$
\begin{blocks}
\text{sum of squares} &= \key{4^2}{lots} + \term{2^2}{wafers} + \term{2^2}{dies} + \term{1^2}{local} = 16 + 4 + 4 + 1 = 25 \\
\text{total sigma} &= \sqrt{25} = \res{5\ \text{ps}} \\
\text{mean} + 3\ \text{sigma} &= 100 + 3 \times 5 = \res{115\ \text{ps}}
\end{blocks}
$$

The simple sum would be 9 ps. Now remove the *smallest* source completely: $\sqrt{24} = 4.9$ ps. Almost nothing changes. Halve the *largest* one instead: 4 + 4 + 4 + 1 = 13, and the square root is 3.6 ps. **Work on the largest contribution first.**

**Part 2: long paths average local errors.** A path has 25 gates of 4 ps each. Every gate has a sigma of 0.4 ps, which is 10 %.

If all gates move together (global):

$$
\begin{aligned}
\sigma_{\text{path}} &= 25 \times 0.4 = \res{10\ \text{ps}} \\
&= 10\ \%\ \text{of}\ 100\ \text{ps}
\end{aligned}
$$

If every gate moves alone (local, random):

$$
\begin{aligned}
\sigma_{\text{path}} &= \sqrt{25} \times 0.4 = 5 \times 0.4 \\
&= \res{2\ \text{ps}} = 2\ \%\ \text{of}\ 100\ \text{ps}
\end{aligned}
$$

The same 10 % becomes 2 % when it is random, because fast and slow gates partly cancel. This is why a short path suffers more, in percent, from random variation than a long one. Hold paths are often short. Remember this when a hold failure appears on only a few dies.

## Official term or teaching label?

- **Common in industry:** lot, wafer, die, process variation, global and local variation, systematic and random, mean, sigma, on-chip variation (OCV).
- **Differs between companies:** the number of levels, the names "inter-die" and "intra-die", and which part of local variation is treated as random.
- **Teaching assumptions:** the bell curve, independent levels, and every number above.

## Silicon validation case

*This case is invented.*

**Symptom.** A test limit for a delay is 112 ps. In one wafer, 9 of 100 dies are above it. In earlier wafers it was 1 of 100.

**The table shows the mean delay by distance from the wafer centre:**

| Zone | Dies | Mean delay | Dies above the limit |
|---|---|---|---|
| Centre | 40 | 99 ps | 0 |
| Middle | 40 | 101 ps | 1 |
| Edge | 20 | 109 ps | 8 |

This is not a random spread. It has a pattern: the edge is slow.

**But which cause?** Two explanations fit so far.

1. The edge dies really are slower. The factory made them so.
2. The measurement is worse at the edge. For example, the test needles may touch badly there, so the die receives less voltage. A lower voltage also makes it slower.

**Next measurement.** Test the edge dies again after cleaning the needles, and read the supply voltage *at the die*. Also compare a value that does not depend on this contact, such as the measurements that the factory makes on separate test structures.

**Result.** The second test gives 108.7 ps at the edge, and the voltage is correct. The explanation "bad contact" becomes unlikely. The factory data also shows longer gates (wider printed lines) at the edge.

**Statement.** "The edge zone of this wafer is about 10 ps slower than the centre. Repeated tests and separate factory data agree. We have examined one wafer." The last sentence matters. We do not know yet whether other wafers have the pattern.

## What software sees

- A test program should store **lot, wafer, and the X and Y position** of each die, if they can be read from the chip. A pattern on the wafer is invisible if only "pass" is saved.
- A setting that works on ten chips from one wafer has seen only one lot and one wafer. The code must expect a wider range.
- Calibration removes much of the global part, because it measures the real die. It cannot remove local differences for every single gate.

## Check yourself

<div class="quiz">

**1.** Lot-to-lot variation is global. What does this mean for two gates in the same die?

- [ ] One becomes faster and the other slower
- [ ] Both move in the same direction
- [ ] They have exactly the same delay

<details><summary>Answer</summary>

- [ ] That is local variation.
- [x] They change by a similar percentage.
- [ ] Local variation still makes them differ.

</details>

</div>

<div class="quiz">

**2.** Two independent sigmas are 3 ps and 4 ps. What is the total sigma?

- [ ] 7 ps
- [ ] 3.5 ps
- [ ] 5 ps

<details><summary>Answer</summary>

- [ ] Independent parts rarely reach their extremes together, so they do not simply add.
- [ ] The total is larger than each part.
- [x] $\sqrt{9 + 16}$.

</details>

</div>

<div class="quiz">

**3.** Why does the percentage of random variation shrink in a long path?

- [ ] Fast and slow gates partly cancel
- [ ] Long paths use better transistors
- [ ] The random sigma stays constant

<details><summary>Answer</summary>

- [x] The delay grows with the number of gates, the random sigma only with its square root.
- [ ] The effect appears with identical transistors.
- [ ] It grows too, but more slowly than the delay.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read a wafer map.** The numbers are delays in ps for the dies of a small invented wafer. What do you see?

| | x1 | x2 | x3 | x4 | x5 |
|---|---|---|---|---|---|
| **y1** | - | 96 | 100 | 104 | - |
| **y2** | 92 | 96 | 101 | 104 | 108 |
| **y3** | 92 | 97 | 100 | 104 | 107 |
| **y4** | 93 | 96 | 100 | 103 | 108 |
| **y5** | - | 95 | 100 | 104 | - |

- [ ] Random variation
- [ ] A pattern from the centre to the edge
- [ ] A pattern from left to right

<details><summary>Solution</summary>

- [ ] High and low values would be mixed everywhere.
- [ ] Then x1 and x5 would be alike.
- [x] The delay grows by about 4 ps for each column and hardly changes up and down.

It is mostly **systematic**. The delay grows from left to right by about 4 ps for each column. Up and down, it changes by only about 1 ps, and without a pattern.

Compare the columns: about 92, 96, 100, 104 and 108 ps. A random spread would mix high and low values everywhere. A next question is whether the direction is fixed to the wafer or to the tester. Turning the wafer and testing it again would separate the two.

</details>

</div>

<div class="quiz">

**2. Calculate.** A delay has a mean of 200 ps. Global sigma is 6 ps and local sigma is 8 ps, and they are independent. Then the gates are made four times larger in area, and the local sigma halves. What is the mean + 3 sigma before and after?

- [ ] 242 and 230 ps
- [ ] 230 and 221.6 ps
- [ ] 230 and 215 ps
- [ ] 210 and 207.2 ps

<details><summary>Solution</summary>

- [ ] This adds the two sigmas directly.
- [x] The total sigma falls from 10 to 7.2 ps.
- [ ] Only the local part halves, not the total.
- [ ] This is the mean plus one sigma.

| | Squares | Total sigma | Mean + 3 sigma |
|---|---|---|---|
| Before | 36 + 64<br>= 100 | 10 ps | 200 + 30<br>= 230 ps |
| After | 36 + 16<br>= 52 | 7.2 ps | 200 + 21.6<br>= 221.6 ps |

The local part was the larger one, so the change helped. A second halving of the local sigma, to 2 ps, gives $\sqrt{40} = 6.3$ ps. The benefit becomes small, because the global part now dominates.

(The exercise keeps the mean at 200 ps for simplicity. Larger gates also have more capacitance.)

</details>

</div>

<div class="quiz">

**3. Decide.** A colleague tests 5 dies from the centre of one wafer. The delays are between 99 and 101 ps. The colleague writes: "The process spread is about 1 %. A limit of 103 ps is safe." Which samples do you ask for next?

- [ ] 50 more dies from the same centre
- [ ] The same 5 dies, measured 20 times
- [ ] Dies from several zones, wafers and lots

<details><summary>Solution</summary>

- [ ] They show the difference between near neighbours more exactly, and nothing else.
- [ ] This shows the spread of the measurement, not of the process.
- [x] These levels are missing, and they are often the larger ones.

The five dies show only the variation between near neighbours. Three levels are missing: other lots, other wafers, and other zones of the wafer. These are often the larger ones.

Ask for dies from the centre, middle and edge, from several wafers and at least a few lots. Skew lots (chapter 18) can add more extreme parts on purpose. Until then, the honest sentence is: "Five neighbouring dies differ by about 1 %. The spread of the process is not known."

</details>

</div>
