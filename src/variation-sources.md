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

The **mean** is the sum divided by the number: 500 / 5 = 100 ps. The mean says where the crowd is. It does not say how wide it is.

The **standard deviation**, written **sigma** ($\sigma$ in formulas), measures the width:

| Step | Result |
|---|---|
| 1. Distance from the mean | -6, -2, 0, +2, +6 |
| 2. Square each distance | 36, 4, 0, 4, 36 |
| 3. Add them | 80 |
| 4. Divide by (number - 1) | 80 / 4 = 20 |
| 5. Take the square root | sigma = about 4.5 ps |

Squaring makes all distances positive and gives far values more weight. In step 4 we divide by 4 and not by 5, because five samples show a little less than the full spread of the whole production.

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

1. Lot-to-lot variation is global. What does this mean for two gates in the same die?
2. Two independent sigmas are 3 ps and 4 ps. What is the total sigma?
3. Why does the percentage of random variation shrink in a long path?

<details><summary>Answer</summary>

1. Both move in the same direction by a similar percentage.
2. $\sqrt{9 + 16} = \sqrt{25} = 5$ ps. The simple sum, 7 ps, would be too large.
3. Fast and slow gates partly cancel. The delay grows with the number of gates, but the random sigma grows only with its square root.

</details>

## Exercises

**1. Read a wafer map.** The numbers are delays in ps for the dies of a small invented wafer. Is the variation mostly random or systematic? Describe the pattern.

| | x1 | x2 | x3 | x4 | x5 |
|---|---|---|---|---|---|
| **y1** | - | 96 | 100 | 104 | - |
| **y2** | 92 | 96 | 101 | 104 | 108 |
| **y3** | 92 | 97 | 100 | 104 | 107 |
| **y4** | 93 | 96 | 100 | 103 | 108 |
| **y5** | - | 95 | 100 | 104 | - |

<details><summary>Solution</summary>

It is mostly **systematic**. The delay grows from left to right by about 4 ps for each column. Up and down, it changes by only about 1 ps, and without a pattern.

Compare the columns: about 92, 96, 100, 104 and 108 ps. A random spread would mix high and low values everywhere. A next question is whether the direction is fixed to the wafer or to the tester. Turning the wafer and testing it again would separate the two.

</details>

**2. Calculate.** A delay has a mean of 200 ps. Global sigma is 6 ps and local sigma is 8 ps, and they are independent. Find the total sigma and the mean + 3 sigma. Then a design change makes the path from gates that are four times larger in area, and the local sigma halves. Find the new values.

<details><summary>Solution</summary>

| | Squares | Total sigma | Mean + 3 sigma |
|---|---|---|---|
| Before | 36 + 64<br>= 100 | 10 ps | 200 + 30<br>= 230 ps |
| After | 36 + 16<br>= 52 | 7.2 ps | 200 + 21.6<br>= 221.6 ps |

The local part was the larger one, so the change helped. A second halving of the local sigma, to 2 ps, gives $\sqrt{40} = 6.3$ ps. The benefit becomes small, because the global part now dominates.

(The exercise keeps the mean at 200 ps for simplicity. Larger gates also have more capacitance.)

</details>

**3. Decide.** A colleague tests 5 dies from the centre of one wafer. The delays are between 99 and 101 ps. The colleague writes: "The process spread is about 1 %. A limit of 103 ps is safe." What is wrong, and which samples would you ask for?

<details><summary>Solution</summary>

The five dies show only the variation between near neighbours. Three levels are missing: other lots, other wafers, and other zones of the wafer. These are often the larger ones.

Ask for dies from the centre, middle and edge, from several wafers and at least a few lots. Skew lots (chapter 18) can add more extreme parts on purpose. Until then, the honest sentence is: "Five neighbouring dies differ by about 1 %. The spread of the process is not known."

</details>
