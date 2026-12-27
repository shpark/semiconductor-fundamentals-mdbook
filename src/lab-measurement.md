# Measuring in the laboratory

**Question:** the instrument shows a number. How much of it is the chip, and how much is the instrument?

## Every measurement changes something

A probe is a part of the circuit while it is connected. It adds resistance, capacitance and inductance. The cable delays the signal, and the instrument filters it. The question is never "is the measurement perfect?", but "is its error small enough for this decision?"

Three different words:

- **Resolution:** the smallest step on the display.
- **Repeatability:** how close repeated readings are to each other.
- **Accuracy:** how close they are to the truth.

A meter that shows 0.80123 V every time has fine resolution and good repeatability. If its calibration is wrong by 10 mV, the accuracy is poor.

## The main instruments

| Instrument | Shows | Typical trap |
|---|---|---|
| Multimeter | Steady voltage, current, resistance | Averages; hides short events |
| Oscilloscope | Voltage against time | Bandwidth, probe, trigger |
| Logic analyzer | Many digital signals | Shows only 0 and 1; hides slow edges and small pulses |
| Spectrum analyzer | Strength at each frequency | No information on *when* |
| Error-rate tester (BERT) | Bit errors | Tests only the pattern you choose |
| TDR | Impedance along a line | Needs a good connection |

Choose the instrument from the question, not from the desk.

## Oscilloscope: four things to check

**1. Bandwidth.** An oscilloscope weakens high frequencies. Its own rise time is about

$$
\text{rise time} = \frac{0.35}{\text{bandwidth}}
$$

For 1 GHz this is 350 ps. A sharper edge will still look like about 350 ps. The rise times add approximately by squares:

$$
\text{shown}^2 = \text{real}^2 + \text{instrument}^2
$$

(The factor 0.35 belongs to a simple filter. Many modern fast oscilloscopes need 0.40 to 0.50. Use the rise time from the data sheet, for the oscilloscope and probe together.)

**2. Sample rate.** Too few points per second, and short pulses are lost or look wrong.

**3. Ground connection.**

{{#include figures/probe-ground.html}}

A long ground wire has a large loop and thus inductance. Together with the probe's capacitance it rings (chapter 22). Test: change the length of the ground wire. If the ringing changes, part of it is yours.

**Careful:** on most bench oscilloscopes, the ground clips of all channels are connected together and to the protective earth of the building. Connect the clip only to the ground of the board, never to a supply or a signal. Otherwise you can make a short circuit through the probe. This is only for boards with an isolated low-voltage supply. The ground of a circuit that is connected directly to the mains can be dangerous: do not connect the probe there. To measure between two other points, use a differential probe, or a battery-powered multimeter for a steady voltage. Never disconnect the earth of the oscilloscope.

**4. Loading.** An ordinary passive probe has about 10 pF. On a weak or fast signal this changes the result. Active probes have far less.

**Trigger:** the condition at which the screen starts. "I see no glitch" means nothing, if the trigger was not set to look for glitches. A trigger on pulses shorter than 5 ns, left overnight, is a strong tool.

## Supply measurements

Ripple of 10 mV on a supply of 0.8 V needs care:

- measure at the chip, between supply and ground *of the chip*, with the shortest connection;
- use a small voltage range, with an offset. A range of 1 V on an 8-bit oscilloscope has steps of 4 mV;
- limit the bandwidth only if you know what you remove;
- check the zero: touch both contacts to ground. What you see now is the instrument.

## Uncertainty in one line

A result without uncertainty cannot be compared with a limit. Collect the main parts, and add independent ones by squares:

*Illustrative example:* a delay measurement has three independent parts: 2 ps repeatability, 3 ps cable matching and 6 ps from the instrument. Each number is one sigma.

$$
\sqrt{2^2 + 3^2 + 6^2} = \sqrt{49} = \res{7\ \text{ps}}
$$

The report says: 105 ps ± 7 ps (one sigma). If the limit is 110 ps, the result does *not* safely pass: 5 ps of distance is less than one sigma. Repeating 100 times reduces only the 2 ps part. The total becomes 6.7 ps.

Data sheets often give a *limit*, for example ±6 ps, and not one sigma. Do not put a limit into this formula. Convert it first: if every value inside ±$a$ is equally likely, one sigma is $a / \sqrt{3}$.

## Worked example: how fast is the edge?

*Illustrative numbers.* An oscilloscope with a probe has 1.5 GHz together. It shows a rise time of 290 ps. We assume that the factor 0.35 is right for this instrument.

$$
\begin{aligned}
\text{instrument} &= \frac{0.35}{1.5\ \text{GHz}} = 233\ \text{ps} \\[4pt]
\text{real}^2 &= 290^2 - 233^2 \\
&= 84{,}100 - 54{,}289 = 29{,}811 \\[4pt]
\text{real} &= \sqrt{29{,}811} \approx \res{173\ \text{ps}}
\end{aligned}
$$

The edge is about 173 ps, not 290 ps. But look at the sensitivity: if the instrument has 250 ps instead, we get 147 ps. With the factor 0.45 it would have 300 ps, more than the 290 ps on the screen. Then this method gives no answer. When the instrument is slower than the signal, the correction becomes a guess. Rule of thumb: the instrument should be three to five times faster than the edge. For 173 ps we want below 58 ps, so a bandwidth of at least 6 GHz, or about 8 GHz with the factor 0.45.

## Official term or teaching label?

- **Common:** bandwidth, sample rate, trigger, loading, repeatability, accuracy, uncertainty, de-embedding (calculating the fixture out of the result), golden sample (a known part for checking the setup).
- **Definitions vary** for rise time (chapter 22), and for whether ± means one sigma, two sigma or a limit. Write it.
- **Rules of thumb:** 0.35 / bandwidth and "three to five times".

## Silicon validation case

*This case is invented.*

**Symptom.** Lab A measures a clock jitter of 1.8 ps RMS. Lab B measures 3.1 ps on the same chip. The limit is 2.5 ps.

**Do not take the mean.** 2.45 ps would "pass", but it has no meaning.

**Compare the setups.** Same chip, same settings. Lab B uses a longer cable and an instrument with 2.4 ps of its own jitter. Lab A's has 0.5 ps.

If the instrument's jitter is random and independent:

$$
\begin{aligned}
\text{Lab A} &= \sqrt{1.8^2 - 0.5^2} = \sqrt{2.99} = \res{1.73\ \text{ps}} \\[4pt]
\text{Lab B} &= \sqrt{3.1^2 - 2.4^2} = \sqrt{3.85} = \res{1.96\ \text{ps}}
\end{aligned}
$$

The corrected results are near each other. Lab B's correction is large, so its result is less certain.

**Prove it.** Exchange a known, clean clock source between the laboratories. Lab B should then show about 2.4 ps. It shows 2.45 ps. Good.

**Statement.** "The chip's jitter is about 1.7 ps RMS. Lab B's instrument is not suitable for this limit."

## What software sees

- Software is a measuring instrument too. A time stamp has a resolution, and reading it takes time.
- A register read over a debug port can disturb the behaviour that you study: it uses the bus and wakes a block.
- Automatic measurements should store the *instrument settings* with the result: range, bandwidth, averaging.
- Measure a golden sample at the start and end of each test day. If it moves, the setup has moved.

## Check yourself

<div class="quiz">

**1.** An oscilloscope has a bandwidth of 500 MHz. How fast is its own edge?

- [ ] 2 ns
- [ ] 700 ps
- [ ] 175 ps

<details><summary>Answer</summary>

- [ ] This is the period of 500 MHz.
- [x] 0.35 / 0.5 GHz.
- [ ] This multiplies. The edge is 0.35 *divided* by the bandwidth.

</details>

</div>

<div class="quiz">

**2.** How do you find out whether ringing comes from the probe?

- [ ] Average more traces
- [ ] Lower the time base
- [ ] Shorten the ground connection

<details><summary>Answer</summary>

- [ ] Ringing repeats exactly, so it stays.
- [ ] This only changes the picture.
- [x] If the ringing changes, the probe contributes.

</details>

</div>

<div class="quiz">

**3.** A reading is repeatable to 0.1 mV. Is it accurate?

- [ ] Yes, to 0.1 mV
- [ ] Not necessarily
- [ ] No, repeatable readings are never accurate

<details><summary>Answer</summary>

- [ ] Repeatable means precise.
- [x] It may be wrong by the same amount every time.
- [ ] They can be both.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** What can you say about the two screens?

- [ ] The left one is more correct, because it shows more detail
- [ ] The right one is more correct and free of error
- [ ] The right one is more correct, but not free of error

<details><summary>Solution</summary>

- [ ] The additional ringing comes from the larger loop.
- [ ] A small loop, the probe's capacitance and the bandwidth remain.
- [x] Its small overshoot could be real or not.

The right one: the loop is smaller, so it adds less ringing. It is not free of error. A small loop, the probe's capacitance and the bandwidth remain. The small overshoot could be real or not. An even shorter connection, or an active probe, tells more.

</details>

</div>

<div class="quiz">

**2. Calculate.** A driver of 200 Ω drives a node with 2 pF. A probe adds 10 pF. Compare the 10-90 % rise times ($2.2\,RC$) with and without the probe.

- [ ] 0.88 and 4.4 ns
- [ ] 0.88 and 5.28 ns
- [ ] 0.88 and 0.73 ns

<details><summary>Solution</summary>

- [ ] The probe *adds* 10 pF to the 2 pF that are already there.
- [x] Six times slower: we measure mainly the probe.
- [ ] Capacitances side by side add. They do not become smaller.

$$
\begin{aligned}
\text{without} &= 2.2 \times 200 \times 2\ \text{pF} = \res{0.88\ \text{ns}} \\[4pt]
\text{with} &= 2.2 \times 200 \times 12\ \text{pF} = \res{5.28\ \text{ns}}
\end{aligned}
$$

The probe makes the edge six times slower. We measure mainly the probe. Use an active probe with, for example, 0.5 pF: 1.1 ns. Or observe the signal at a stronger buffer.

</details>

</div>

**3. Diagnose.** A supply seems to have 60 mV of ripple at 500 kHz. When the probe tip is connected to its own ground clip at the same place, 45 mV remain. What is the real ripple? What do you do?

<details><summary>Solution</summary>

Most of the signal is picked up by the probe's loop. The real ripple is not simply 60 - 45 = 15 mV, because the two parts can add in different ways. We only know: this measurement cannot answer the question.

Make the loop small: a coaxial connection soldered at the capacitor, or a ground spring. Repeat the zero test until it shows, for example, below 3 mV. Then measure again.

</details>

[First milestone · step 12 of 14](vmin-fmax.md)
