# Models and silicon

**Question:** the simulation says 475 ps and the chip says 500 ps. Which one is wrong?

## Perhaps neither

A model is a simplified description that lets us calculate. A measurement is a number from a real object, with its own errors. They answer slightly different questions, so we expect a difference. The useful questions are: how large is it, does it have a pattern, and is it inside what we expected?

The comparison is called **model-to-hardware correlation**, or *silicon correlation*.

## Three ways to include variation

**1. Corners.** Calculate once with all transistors slow, once with all fast, and so on (chapter 17). This is simple. But it moves *all* devices together. If the corner also contains the local variation, it is too pessimistic for the delay of one long path, because random local errors partly cancel. If it contains only the global variation, the local part is missing and must be added (method 2). For circuits that compare two paths or two transistors a corner can be too optimistic, because it contains no difference between neighbours.

**2. Corners plus a local allowance.** Use a corner for the global part. For the local part, make some delays a few percent longer or shorter. There are three common ways. **OCV** uses one fixed percentage. **AOCV** uses a table in which long paths get a smaller percentage, because random errors partly cancel (chapter 16). **POCV** gives each cell a typical delay and a sigma, and the tool combines the random parts along the path by squares. Tools and companies use these names in slightly different ways.

**3. Monte Carlo.** Let a computer "manufacture" the circuit many times. In each run it draws random values for the transistors from the model's distributions. After 1,000 runs we have 1,000 delays and can see their spread.

| Method | Good for | Weak point |
|---|---|---|
| Corners | Fast check of all paths | Does not say how probable the result is |
| Corners plus allowance | Whole chips | The percentages or sigmas must be chosen well |
| Monte Carlo | Small, sensitive circuits | Slow; 1,000 runs say little about events of 1 in a million |

All three depend on the model. If an effect is not in the model, more runs do not find it.

## Make the comparison fair first

Before you compare, both sides must describe the same thing:

- **Process:** use the measured position of this die, not "TT" by habit.
- **Voltage:** the voltage at the transistors, not at the power supply.
- **Temperature:** of the silicon, not of the room.
- **Path:** the same path, the same edge, the same input pattern.
- **Definition:** from which level to which level is the delay measured?

Often the difference shrinks when these are corrected.

## Offset or slope?

One pair of numbers cannot show the kind of the error. Measure several paths, and compare.

{{#include figures/correlation-plot.html}}

- **Slope error:** silicon is always 5 % slower. Something scales all delays, such as voltage, temperature or process.
- **Offset error:** silicon is always 20 ps slower, for short and long paths alike. Something fixed is added, such as a cable, a clock difference or the output circuit.
- **Scatter:** the points lie around a line without a pattern. Local variation or measurement noise.
- **One lonely point:** this path is special. Look there. Perhaps the model of one wire or cell is wrong.

## Worked example: separate offset and slope

*Illustrative numbers.*

| Path | Model | Silicon | Difference |
|---|---|---|---|
| A | 100 ps | 130 ps | +30 ps |
| B | 300 ps | 340 ps | +40 ps |
| C | 500 ps | 550 ps | +50 ps |

In percent the differences are 30 %, 13 % and 10 %, so a slope alone does not fit. In ps they are 30, 40 and 50, so an offset alone does not fit. Try both together:

$$
\text{silicon} = \text{offset} + \text{slope} \times \text{model}
$$

$$
\begin{aligned}
\text{slope} &= \frac{550 - 130}{500 - 100} = \frac{420}{400} = \res{1.05} \\[4pt]
\text{offset} &= 130 - 1.05 \times 100 = \res{25\ \text{ps}}
\end{aligned}
$$

Check with path B. The result is correct:

$$
25 + 1.05 \times 300 = \res{340\ \text{ps}}
$$

Two separate stories: everything is 5 % slower, *and* there are 25 ps that do not depend on the path. If somebody "corrects" the model by one factor of 1.10, path C is right, and path A is wrong by 20 ps.

Two points always fit a line exactly. The third point is what makes the result believable.

## Official term or teaching label?

- **Common in industry:** corner, Monte Carlo, OCV, correlation, offset, slope, outlier (the "lonely point").
- **Varies:** what a "statistical corner" contains, and how much local variation is in the SS or SSG model. Read the process document.
- **Teaching assumptions:** straight lines, and every number here.

## Silicon validation case

*This case is invented.*

**Symptom.** A report says: "Silicon is 8 % slower than the model at TT. The library is wrong. Please add 8 % margin to all products."

**Check whether the comparison was fair.**

| Item | In the model | On the bench |
|---|---|---|
| Process | TT | Monitor: 3 % slower than typical |
| Voltage | 0.80 V | Supply set to 0.80 V; 0.79 V measured at the die |
| Temperature | 25 °C | Room 25 °C; die 45 °C |

For this circuit the model itself predicts how the delay reacts: +1.5 % for 10 mV less, and +2.5 % for 20 °C more.

| Cause | Factor |
|---|---|
| Process | 1.030 |
| Voltage | 1.015 |
| Temperature | 1.025 |

Together, this is about 7.2 %:

$$
1.030 \times 1.015 \times 1.025 = \res{1.0716}
$$

The corrected model predicts 7.2 %. The bench shows 8 %. Only 0.8 % is left, and the measurement itself repeats to within 1 %.

**Statement.** "After correction for the measured process, voltage and temperature, model and silicon agree within the measurement uncertainty on this path." This path gives no reason to add margin for the *model*. Other paths, dies and voltages must still be compared. But a new question appears: does the product's margin include 10 mV of loss in the supply, and a die that is 20 °C warmer than the room?

## Experiment: one path at many corners

**[Open the experiment](experiment/corners.html)**

The page calculates one path with a simple model. It needs no internet connection. Predict first, then move a control. Press "Reset values" before each task. The solutions here can also be checked with paper.

**Task 1.** At 0.80 V and 25 °C, set SS and then SF. Compare the setup slack and the pulse width.

<details><summary>Solution</summary>

At SS, setup slack falls from +55 to **+7.5 ps**, because 475 x 1.1 = 522.5 and 560 - 30 - 522.5 = 7.5. The pulse width does not change.

At SF, setup slack stays **+55 ps**, but a high clock pulse becomes **40 ps shorter** after 10 buffers. Each corner shows something that the other hides.

</details>

**Task 2.** Set FF and 0.90 V at 25 °C. Which check fails? Can the clock period repair it?

<details><summary>Solution</summary>

The factor is 0.9 x 0.856 = 0.770. The shortest path is 35 x 0.770 = 27.0 ps. Hold slack is 27.0 - 28 = **-1.0 ps**. The period is not in the hold formula, so moving it changes nothing.

</details>

**Task 3.** Use TT. At 0.80 V, compare 25 °C with 125 °C. Do the same at 0.50 V, with a period of 1,600 ps. What is surprising?

<details><summary>Solution</summary>

At 0.80 V the hot path is slower: the factor rises from 1.000 to 1.174, and setup slack falls from +55 to about -28 ps. At 0.50 V the hot path is *faster*: the factor falls from 2.471 to 2.076. This is temperature inversion, the subject of chapter 36.

</details>

## What software sees

- A performance table made from a model is a *prediction*. Mark which entries were measured.
- Fixed waiting times often come from a simulation at one condition. If the hardware offers a "ready" bit, use it, with a time limit.
- When you log a delay or speed, log die, voltage and temperature too. Without them, nobody can make a fair comparison.

## Check yourself

<div class="quiz">

**1.** Why is a corner pessimistic for the random local variation of one long path?

- [ ] The corner makes all devices slow together
- [ ] The corner uses a higher temperature
- [ ] Long paths have no local variation

<details><summary>Answer</summary>

- [x] In reality, random local errors partly cancel.
- [ ] This is true without any change of temperature.
- [ ] Each gate has it. The sum varies relatively less.

</details>

</div>

<div class="quiz">

**2.** All paths are 20 ps slower than the model, short and long ones. What is this?

- [ ] A slope error
- [ ] An offset
- [ ] Random variation

<details><summary>Answer</summary>

- [ ] Then long paths would miss by more.
- [x] Look for something common and fixed, for example in the measurement.
- [ ] Then the differences would not all be equal.

</details>

</div>

<div class="quiz">

**3.** You run 1,000 Monte Carlo samples and see no failure. Can you promise less than 1 failure in a million?

- [ ] Yes, zero failures is the best result
- [ ] Yes, if the model is right
- [ ] No

<details><summary>Answer</summary>

- [ ] A rate of 1 in 10,000 would usually give zero failures here too.
- [ ] Even a perfect model needs enough samples.
- [x] 1,000 samples can say something about events near 1 in 1,000.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** In the plot, which path should be examined first?

- [ ] The path with the largest delay
- [ ] Path E
- [ ] The path nearest to the model value

<details><summary>Solution</summary>

- [ ] It lies on the line, so a common cause already explains its difference.
- [x] It lies far above the line that describes all the others.
- [ ] The common line explains this one too.

Path E. It lies far above the line that describes all the others. The longest path lies on the line, so a common cause already explains its difference. For path E something *else* must be true: another wire, another cell, or an error in its measurement.

</details>

</div>

<div class="quiz">

**2. Calculate.** Model values of two paths are 200 and 600 ps. Silicon gives 214 and 634 ps. Find slope and offset. Predict a path of 400 ps. The measurement of that path is 455 ps. What do you say?

- [ ] Prediction 420 ps: change the model for all paths
- [ ] Prediction 424 ps: change the model for all paths
- [ ] Prediction 424 ps: repeat the measurement of this path

<details><summary>Solution</summary>

- [ ] The offset of 4 ps is missing, and one unusual path says nothing about all the others.
- [ ] The two other paths fit the line. The problem belongs to this path.
- [x] It is 31 ps above the common line. If this stays, look for a special cause.

$$
\begin{aligned}
\text{slope} &= \frac{634 - 214}{600 - 200} = \frac{420}{400} = \res{1.05} \\[4pt]
\text{offset} &= 214 - 1.05 \times 200 = \res{4\ \text{ps}} \\[4pt]
\text{prediction} &= 4 + 1.05 \times 400 = \res{424\ \text{ps}}
\end{aligned}
$$

The measured 455 ps is 31 ps above the prediction. This path does not follow the common line. Repeat the measurement first, then look for a special cause in this path. Do not change the model for all paths.

</details>

</div>

<div class="quiz all">

**3. Decide.** A colleague multiplies the model by 1.08 until it fits one die at one voltage, and calls it "calibrated". Which measurements would test the new model? Select all that are true.

- [ ] The same die at another voltage
- [ ] The same die at the same voltage, with more readings
- [ ] The same die at another temperature
- [ ] A die with another process position

<details><summary>Solution</summary>

- [x] The factor may hide a low voltage on this bench.
- [ ] The model was adjusted exactly here, so it must fit.
- [x] At low voltage, the direction may even be different.
- [x] A model earns trust by predicting points that it has not seen.

The factor hides the cause. If the reason was a low voltage on this bench, the factor is wrong on every other bench. If the reason was temperature, it can even have the wrong direction at low voltage.

Test the new model where it was **not** adjusted: at another voltage, at another temperature, and on a die with another process position. A model earns trust by predicting points that it has not seen.

</details>

</div>
