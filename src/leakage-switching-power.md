# Leakage and switching power

**Question:** a chip does nothing and still becomes warm. Where does the energy go?

## Two ways to spend

A chip spends power in two main ways:

- **Dynamic power**: used when signals *change*.
- **Static power**, mostly **leakage**: used all the time, even when nothing changes.

Power is energy per unit of time. At a steady voltage and current, $P = V \times I$, and in a time $t$ the chip uses the energy $E = P \times t$.

## Dynamic power: filling and emptying buckets

Every wire and gate input has a capacitance $C$ (chapter 21). When an output rises, the charge $C \times V$ flows from the supply to fill it. When the output falls, this charge flows to ground. One full cycle, up and down, takes from the supply

$$
E = C V^2
$$

Half of it becomes heat during the rise, and the other half during the fall.

Now count how often this happens. The **activity factor**, here called $a$, is the average number of full up-and-down cycles per clock period. A clock wire has $a = 1$. Typical data wires have much less, for example 0.1.

$$
P_{\text{dynamic}} = a\,C\,V^2 f
$$

$f$ is the clock frequency. *Watch the definition:* some texts count single changes instead of full cycles. Then a factor $\tfrac{1}{2}$ appears in the formula. Both are right if they are used consistently.

A smaller part is **short-circuit power**. While the input passes through the middle, NMOS and PMOS conduct together for a moment. Slow edges make this worse.

**The square matters.** If $V$ falls by 10 %, dynamic power falls to $0.9^2 = 0.81$ of its old value, at the same frequency. This is the strongest tool against power.

## Leakage: the switch that is not quite off

Several currents flow in an "off" transistor:

- **Subthreshold leakage** from drain to source. It is usually the largest one when hot. It multiplies when the threshold voltage $V_{\text{t}}$ falls (chapter 13).
- **Gate leakage** through the very thin insulator.
- **Junction leakage** in the PN junctions (chapter 11).

Leakage depends on:

| Change | Leakage |
|---|---|
| Hotter | Much higher |
| Higher supply voltage | Higher |
| Fast process, FF | Higher, usually |
| Clock stopped | **Unchanged** at the same temperature |
| Supply disconnected | Nearly zero |

The fourth line is important. *Clock gating* stops dynamic power but not leakage. *Power gating* stops both (chapter 31).

## Heat that makes heat

Leakage warms the chip. A warmer chip leaks more. If cooling is good, the temperature settles at a somewhat higher value. If cooling is poor, it rises without end. This is **thermal runaway**. Protection circuits should switch the chip off before damage.

The connection from power to temperature is, in the simplest form:

$$
T_{\text{chip}} = T_{\text{air}} + P \times R_{\text{th}}
$$

$T$ is a temperature here, not a clock period. $R_{\text{th}}$ is the **thermal resistance**. It is given in degrees for each watt. A good heat sink makes it small.

## Worked example: separate the two parts

*Illustrative numbers.* A chip runs at 0.80 V. The supply current is measured at three clock frequencies, with the same program and at a constant chip temperature.

| Frequency | Current |
|---|---|
| 500 MHz | 0.70 A |
| 1,000 MHz | 1.10 A |
| 1,500 MHz | 1.50 A |

Each step of 500 MHz adds 0.40 A. The line continues to zero frequency:

$$
\begin{aligned}
\text{current at 0 MHz} &= 0.70 - 0.40 = \res{0.30\ \text{A}}
\end{aligned}
$$

This is the static part. The rest is dynamic. At 1,000 MHz:

$$
\begin{aligned}
\text{dynamic current} &= 1.10 - 0.30 = 0.80\ \text{A} \\[4pt]
\text{static power} &= 0.80\ \text{V} \times 0.30\ \text{A} = \res{0.24\ \text{W}} \\
\text{dynamic power} &= 0.80\ \text{V} \times 0.80\ \text{A} = \res{0.64\ \text{W}} \\
\text{total} &= 0.24 + 0.64 = \res{0.88\ \text{W}}
\end{aligned}
$$

The dynamic part also gives $a\,C$, the capacitance that is really switched in each clock period:

$$
\begin{aligned}
a\,C &= \frac{P_{\text{dynamic}}}{V^2 f} = \frac{0.64\ \text{W}}{(0.80\ \text{V})^2 \times 10^9\ \text{Hz}} \\[4pt]
&= 1.0 \times 10^{-9}\ \text{F} = \res{1\ \text{nF}}
\end{aligned}
$$

{{#include figures/power-split.html}}

**Predict 0.72 V at 1,000 MHz.** Dynamic: 0.64 x 0.81 = 0.518 W. For leakage we need another measurement, because it does not follow a simple square.

**The usual mistake.** If the three points are measured one after the other without temperature control, the chip becomes hotter at 1,500 MHz. Leakage rises, and the line bends upwards. The calculated "zero" is then wrong.

## Official term or teaching label?

- **Common:** dynamic power, static power, leakage, activity factor, short-circuit power, thermal resistance, thermal runaway, IDDQ (quiet supply current of a CMOS chip).
- **Not uniform:** the factor $\tfrac{1}{2}$ in the formula, and what "idle power" includes. An "idle" chip can still have running clocks.
- **Teaching assumptions:** one supply, one temperature for the whole chip, a constant $a\,C$.

## Silicon validation case

*This case is invented.*

**Symptom.** One board uses 1.9 W in idle. Others use 1.2 W. All run the same firmware.

**Explanations.**

| Idea | Predicts |
|---|---|
| Leaky die (fast process) | Difference grows strongly with temperature, remains with stopped clocks |
| A block's clock was not stopped | Difference disappears when this block's clock is stopped |
| A block's supply was not switched off | Difference remains with stopped clocks and grows with temperature; it disappears when this supply is switched off |
| Fault on the board | The extra power stays with the board when its chip is exchanged with a chip from a good board |

**Measurement 1.** Stop all clocks. The boards now use 1.3 W and 0.6 W. The difference is still 0.7 W, so it is not dynamic power.

**Measurement 2.** Cool both chips from 80 °C to 30 °C. They use 0.33 W and 0.16 W. The difference shrinks from 0.70 to 0.17 W. The *ratio* stays about 2: 1.3 / 0.6 = 2.2, and 0.33 / 0.16 = 2.1.

A current that rises with heat, by about the same factor in both chips, looks like leakage. Here the power falls about 4 times over 50 degrees, so it doubles about every 25 degrees. The rule "doubles for every 10 degrees" in chapter 11 is an old rule for the leakage of a PN junction. The leakage of a whole chip has several causes and can grow more slowly. Measure it for your chip. A resistor-like fault on the board would hardly change with the chip temperature.

**Measurement 3.** The speed monitor of this die reads 8 % fast.

**Statement.** "The extra idle power follows the behaviour of leakage, and the die is fast. This is consistent with a normal, fast, leaky die. Two checks remain: read the power state of every block on both chips, and exchange the chips between the boards." Whether the part is acceptable is a question for the power limit, not for debugging.

## What software sees

- *Doing nothing in a loop* is not idle. The processor's clock still runs. A sleep instruction may stop it.
- "Finish fast, then sleep" can beat "run slowly all the time" if leakage is high and sleep really removes the supply. If voltage can be lowered, the slow way may win. Measure.
- Power figures without temperature, voltage and program are not comparable.

## Check yourself

<div class="quiz">

**1.** The clock is stopped. Which part of the power remains?

- [ ] The dynamic part
- [ ] Leakage
- [ ] None

<details><summary>Answer</summary>

- [ ] It needs signals that change.
- [x] It is there as long as the supply is on.
- [ ] The transistors still leak.

</details>

</div>

<div class="quiz">

**2.** $V$ is lowered by 20 % at the same frequency. How does dynamic power change?

- [ ] It falls by 20 %
- [ ] It falls by 40 %
- [ ] It falls by 36 %

<details><summary>Answer</summary>

- [ ] The voltage enters twice: charge and energy per charge.
- [ ] Two steps of 20 % multiply: 0.8 x 0.8.
- [x] $0.8^2 = 0.64$.

</details>

</div>

<div class="quiz">

**3.** Why should the chip temperature be constant while you separate the two parts?

- [ ] Leakage changes strongly with temperature
- [ ] Capacitance changes strongly with temperature
- [ ] The ammeter would become inaccurate

<details><summary>Answer</summary>

- [x] Otherwise its change is mistaken for dynamic power.
- [ ] It hardly changes.
- [ ] The meter is not on the chip.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** The line meets the left axis at 0.30 A. What would the line of a chip with twice the leakage but the same circuit look like?

- [ ] It starts at 0.30 A and is twice as steep
- [ ] It starts at 0.60 A and is twice as steep
- [ ] It starts at 0.60 A and is parallel

<details><summary>Solution</summary>

- [ ] The slope is $a\,C\,V$, and the circuit is the same.
- [ ] Only the static part doubles.
- [x] The left axis is zero frequency, where only leakage remains.

It is the current at zero frequency: the static part, 0.30 A. A chip with twice the leakage has a *parallel* line, starting at 0.60 A. The slope is the same, because $a\,C\,V$ is the same.

</details>

</div>

<div class="quiz">

**2. Calculate.** A chip uses 3 W. The air is at 25 °C, and the thermal resistance is 15 degrees per watt. Find the chip temperature. The limit is 95 °C. How much power is allowed if the air is at 50 °C?

- [ ] 45 °C, and 6.3 W
- [ ] 70 °C, and 3 W
- [ ] 70 °C, and 4.7 W

<details><summary>Solution</summary>

- [ ] The heat of 3 W adds 3 x 15 degrees to the *air* temperature, and the warm air leaves less room.
- [x] 25 + 45, and (95 - 50) / 15.
- [ ] This uses air at 25 °C for the limit too.

$$
\begin{aligned}
\text{chip temperature} &= 25 + 3 \times 15 = \res{70\ \text{°C}} \\[4pt]
\text{allowed power} &= \frac{95 - 50}{15} = \res{3\ \text{W}}
\end{aligned}
$$

At 50 °C air, 3 W is exactly the limit, with no margin. And at a higher chip temperature the leakage is higher, so the chip that used 3 W in cool air uses *more* in warm air. It will exceed the limit.

</details>

</div>

<div class="quiz">

**3. Decide.** A sensor device must do 1 ms of work every 100 ms. Option A: run at full speed for 1 ms at 100 mW, then stop the clock; leakage is 5 mW. Option B: as A, but switch the supply of the block off after the work. Restarting it costs 0.05 mJ each time. Leakage is then 0. Which uses less energy in each 100 ms?

- [ ] A: 105 µJ against 150 µJ
- [ ] B: 150 µJ against 595 µJ
- [ ] B, whatever the waiting time

<details><summary>Solution</summary>

- [ ] The leakage of A lasts 99 ms, not 1 ms.
- [x] The leakage of A during 99 ms costs 495 µJ.
- [ ] If the work came every 5 ms, A would use only 120 µJ.

1 mW during 1 ms is 1 µJ.

$$
\begin{blocks}
\text{energy A} &= \term{100\ \text{mW} \times 1\ \text{ms}}{work} + \key{5\ \text{mW} \times 99\ \text{ms}}{leakage} = 100 + 495 = \res{595\ \text{µJ}} \\
\text{energy B} &= \term{100\ \text{mW} \times 1\ \text{ms}}{work} + \term{50\ \text{µJ}}{restart} = 100 + 50 = \res{150\ \text{µJ}}
\end{blocks}
$$

**B** uses about a quarter. If the work came every 5 ms, A would use 100 + 5 x 4 = 120 µJ, and B still 150 µJ. The answer depends on the waiting time.

</details>

</div>
