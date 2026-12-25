# Semiconductor Fundamentals for Silicon Validation Engineers

*From Transistors and Timing to Signal Integrity and Silicon Characterization*

> **Please note:** this book was written by AI models and checked by other AI models. No human expert has reviewed it yet. Check important facts against your own documents before you rely on them.

Thirty new chips lie on a table. Twenty-nine pass every test. One fails, but only when it is cold. Is it broken? Is it slow? Is the board to blame, or the test, or one line of software?

This book teaches what you need to answer such questions. It begins with a single logic gate, and explains time, transistors, manufacturing differences, noise, clocks, power and fast signals. It ends in the laboratory, with one failing part and a report that you write yourself.

## Who this is for

You only need basic arithmetic and curiosity. No programming or electronics experience is required. Every term is explained when it first appears.

The book is written for people who will test real chips or who work with those who do: new validation engineers, software and firmware engineers, students and technicians.

## What you can do afterwards

- Calculate setup slack and hold slack, and say which one a slower clock repairs.
- Explain why two chips from one design differ, and read names such as TT, SS, FF, SF and FS with care.
- Read a shmoo plot, an eye diagram and a monitor value.
- Find out whether a failure follows the chip, the board or the test.
- Say what a test result proves, what it does not prove, and how sure you can be.

## Start here: the first milestone

The whole book is long. You do not need all of it to begin. These 14 chapters take you from a logic gate to your first diagnosis of a failing board. Allow about 14 hours with the exercises, in as many sittings as you like.

**Before you begin,** you need only arithmetic and these ideas:

- **Voltage** pushes, **current** flows, and **resistance** limits the flow: voltage = current x resistance. For example, 10 A through 2 mΩ loses 20 mV.
- **Capacitance** stores charge, so a voltage needs time to change. **Inductance** resists a quick change of current.

Read in this order:

| Step | Chapter | What you take with you |
|---|---|---|
| 1 | [1. From transistor to gate](ch01-gates.md) | How switches make logic |
| 2 | [2. Delay has a minimum and a maximum](ch02-delay.md) | Why one delay number is not enough |
| 3 | [3. Latches and flip-flops](ch03-latches-flops.md) | How a clock edge stores a bit |
| 4 | [4. Setup, hold and clock-to-Q](ch04-setup-hold.md) | What a flip-flop demands |
| 5 | [5. Setup slack and hold slack](ch05-two-checks.md) | The two calculations behind most timing questions |
| 6 | [6. Launch and capture skew](ch06-skew.md) | What a late clock gives and takes |
| 7 | [7. Violations and fixes](ch07-violations.md) | What clock and voltage changes suggest |
| 8 | [9. Static timing analysis and PVT](ch09-sta-pvt.md) | Which conditions are dangerous |
| 9 | [17. Process corners](process-corners.md) | Why chips differ, and what SF does not say |
| 10 | [29. Power delivery and IR drop](power-delivery-ir-drop.md) | Which voltage the transistors really get |
| 11 | [42. Measuring in the laboratory](lab-measurement.md) | How far to trust a reading |
| 12 | [37. Vmin and Fmax](vmin-fmax.md) | What a limit includes, and what it leaves out |
| 13 | [38. Shmoo plots](shmoo.md) | What the shape of a failure suggests |
| 14 | [43. Diagnosis: from symptom to cause](diagnosis.md) | How to choose the next test |

The numbers are the chapter numbers in the full book. The path skips some chapters, and the "next" button follows the full book. After steps 7 to 14, **come back to this page** for the next link.

**Words from chapters that you skip.** These short meanings are enough for the first milestone:

| Word | Meaning for now | Full chapter |
|---|---|---|
| Metastability | A flip-flop whose input changed too close to the clock edge may stay undecided for a while | [8](ch08-metastability-cdc.md) |
| Sigma | A measure of spread. In a bell curve, about 68 % of the values lie within one sigma of the mean | [16](variation-sources.md) |
| Jitter | Clock edges that come a little early or late. "RMS" gives its typical size as one number | [26](jitter.md) |
| PLL | A circuit that makes a fast clock from a slow one. Dividers set the ratio | [27](pll.md) |
| Eye width | The part of a bit time in which the data can be sampled safely | [35](eyes-and-ber.md) |
| Temperature inversion | At low voltage, cold can make gates slower, not faster | [36](pvt-temperature-inversion.md) |

When one of these chapters is mentioned on the way, you can continue without opening it. Other terms are in the [glossary](glossary.md).

### End task: the board that needs more voltage

*This case is invented. Work on paper before you open the solution.*

Twenty boards run the same test at 1.6 GHz ($T$ = 625 ps). Nineteen pass. Board 7 fails, always in the same test. Every regulator is set to 770 mV, and a meter at each regulator output shows 770 mV. During the test, the current is 10 A.

| Observation | Board 3 (good) | Board 7 |
|---|---|---|
| Steady voltage at the chip | 750 mV | 720 mV |
| Test at 1.6 GHz | pass | fail |
| Test at 0.8 GHz | pass | pass |
| After the two chips are exchanged, at 1.6 GHz | pass | fail |
| Regulator at 800 mV, then 770, then 800 again | not tested | pass, fail, pass |

For the failing path, $t_{\text{cq,max}} + t_{\text{logic,max}}$ is 560 ps with 750 mV at the chip, and 600 ps with 720 mV. $t_{\text{setup}}$ is 30 ps. Ignore skew and clock uncertainty.

1. Calculate the setup slack on both boards.
2. Calculate the resistance between regulator and chip on both boards.
3. Compare three explanations: a slow chip, a hold violation, and too much resistance on board 7. What does each one predict? Which one fits?
4. A colleague writes: "Chip 7 has a Vmin that is 30 mV too high." What is wrong with this sentence?
5. What is not proven yet? Name the next measurement.
6. Write a report of at most 80 words: symptom, evidence, conclusion, open question.

<details><summary>Solution</summary>

**1. Slack.** Period minus the path delay and the setup time:

| Board | Setup slack |
|---|---|
| 3 | 625 - (560 + 30)<br>= 625 - 590 = **+35 ps** |
| 7 | 625 - (600 + 30)<br>= 625 - 630 = **-5 ps** |

Board 3 passes. Board 7 has a setup violation of 5 ps.

**2. Resistance.**

$$
\begin{aligned}
\text{board 3:}\quad \frac{(770 - 750)\ \text{mV}}{10\ \text{A}} &= \res{2\ \text{mΩ}} \\[4pt]
\text{board 7:}\quad \frac{(770 - 720)\ \text{mV}}{10\ \text{A}} &= \res{5\ \text{mΩ}}
\end{aligned}
$$

**3. Explanations.**

| Explanation | It predicts | Observed |
|---|---|---|
| Slow chip | The failure moves with the chip | It stays with board 7 |
| Hold violation | A slower clock does not help; more voltage usually does not help | Both help |
| Too much resistance on board 7 | Low voltage at the chip; the failure stays with the board; more voltage helps | All three fit |

The size fits too. The additional 3 mΩ cost 30 mV at 10 A. With the regulator at 800 mV and the same current, the chip on board 7 gets 750 mV, like the good board.

**4. The sentence.** Vmin belongs to a measurement. The 30 mV appear only when the voltage is read at the regulator. The chip also passed on board 3, so the difference belongs to the board and not to the chip.

**5. Open.** We do not know *which part* of the path has the additional resistance: a connector, a solder joint or a wrong component. Measure the voltage step by step along the path, supply and ground, at the same current. Then repair the suspected part and test again at 770 mV. The meter also shows only a steady value. A short droop could take away more, and needs a faster measurement at the chip.

**6. A possible report.** "Board 7 fails one test at 1.6 GHz with the regulator at 770 mV. The failure stays with the board when chips are exchanged. The chip receives 720 mV, against 750 mV on a good board, at 10 A. Setting 800 mV removes the failure, and 770 mV brings it back. This agrees with a setup violation caused by about 3 mΩ of additional resistance in the supply path. The location is unknown. Next: measure the voltage along the path."

</details>

**Have you reached the milestone?** Yes, if your two slacks and two resistances are right, you rejected the other two explanations *with evidence*, and your report says what is still open. If not, return to the chapter behind the difficulty: 5 for slack, 7 for clock and voltage, 29 for resistance, 37 for Vmin, 43 for explanations.

### Next, when you want more

The second milestone ends with the [capstone](capstone.md). Read these first, in this order: [metastability](ch08-metastability-cdc.md), [doping](semiconductors-doping.md), [the MOSFET](mosfet.md), [threshold voltage](threshold-voltage.md), [why no two chips are equal](variation-sources.md), [skew lots](skew-lots.md), [process monitors](process-monitors.md), [reset and power gating](reset-power-sequence.md), [temperature inversion](pvt-temperature-inversion.md), [first power-on](bring-up.md) and [how much testing is enough](validation-statistics.md).

Everything else is depth. Open it when your work or your curiosity asks for it. You can also read the full book from the first page to the last.

## Chapter map

| Part | Chapters | Question |
|---|---|---|
| Logic that takes time | 1-3 | Why is an output late, and how does a circuit remember? |
| One path, two checks | 4-6 | When is data too late, and when is it too early? |
| When timing goes wrong | 7-9 | How do we find, repair and prevent timing problems? |
| Inside the transistor | 10-15 | What is behind the simple switch? |
| Process variation | 16-20 | Why are no two chips equal, and how do we describe it? |
| Analog basics | 21-25 | What do real voltages do between 0 and 1? |
| Clock and power | 26-31 | Where do clock and supply come from, and how do they fail? |
| Signals that leave the chip | 32-35 | What happens on a long, fast wire? |
| Silicon characterization | 36-40 | Where are the limits of a real chip? |
| Post-silicon validation in practice | 41-45 | How do we find and prove a cause? |
| Going deeper: power and heat | 46-57 | Where do the watts go, and how hot does the chip become? |
| Practice | Experiment, exit check | Can you do it yourself? |

Chapters 1 to 9 use the transistor only as a switch. This is enough to understand timing, and you get useful results early. Chapter 10 then opens the switch.

**Other short routes.** For laboratory work, take the first milestone above and then the second. For timing only: chapters 1 to 9. For process variation: chapters 1, 2, 10, 12, 13 and 16 to 20. For power and heat: chapters 14, 29 to 31 and 46 to 57.

Allow about 30 minutes for each chapter, and as much again for its exercises. **Do the exercises with paper.** Each chapter has three, with worked solutions: usually one drawing or table to read, one calculation, and one diagnosis or decision. Five interactive experiments run in your browser without an internet connection.

## One set of symbols

| Symbol | Meaning | Chapter |
|---|---|---|
| $T$ | Clock period. In chapters about heat, also temperature | 3 |
| $t_{\text{cq,min}}$, $t_{\text{cq,max}}$ | Clock-to-Q delay, minimum and maximum | 4 |
| $t_{\text{logic,min}}$, $t_{\text{logic,max}}$ | Delay of the logic between two flip-flops | 5 |
| $t_{\text{setup}}$, $t_{\text{hold}}$ | Setup time and hold time | 4 |
| $t_{\text{skew}}$ | Capture clock arrival minus launch clock arrival | 6 |
| $V_{\text{t}}$ | Threshold voltage of a transistor | 13 |
| $V_{\text{GS}}$, $V_{\text{DS}}$, $I_{\text{D}}$ | Gate-source voltage, drain-source voltage, drain current | 12 |
| $\sigma$ (sigma) | Standard deviation: a measure of spread | 16 |
| $Z_0$ | Characteristic impedance of a line | 32 |

Drawings write these names on one line, for example tcq_max for $t_{\text{cq,max}}$.

Times are in picoseconds (ps) unless stated. 1 ns = 1,000 ps. In waveforms, a low line is 0 and a high line is 1. Two parallel lines show a value that is steady, but may be 0 or 1. Where they cross, the value changes. A grey box means that the value may be changing. Rising and falling edges are drawn with a slope, because a real signal needs time to change. The time of an edge is the middle of its slope. The slope itself is not to scale. Thin dashed lines help you to compare times.

**Small and large units:** m (milli) is a thousandth, µ (micro) a millionth, n (nano) a billionth, p (pico) a thousandth of n, f (femto) a thousandth of p. k (kilo) is a thousand, M (mega) a million, G (giga) a billion. $10^9$ is a 1 with nine zeros, and $10^{-9}$ is one divided by $10^9$.

## How facts are labelled

- Definitions follow common engineering usage. See the [references](references.md) for further reading and the assumptions behind the examples.
- **All numbers are illustrative** unless the text says otherwise. They are chosen for easy arithmetic. None describes a real process, cell library or product.
- **All validation cases are invented.** They show a way of thinking, not a real event.
- **Teaching label** marks a name that this book uses for convenience and that you should not expect elsewhere.
- The section "Official term or teaching label?" says which words are common, and which differ between companies. When a document of your own process or product defines a word differently, that document is right.

## Licence

You may share and change the text and the figures if you name this book as the source ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). The interactive pages are under the MIT licence.
