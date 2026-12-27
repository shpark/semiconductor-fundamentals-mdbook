# Where the watts go

**Question:** a chip uses 20 watts. What is it doing with them, and which part can we change?

## Power and energy are different

**Energy** is what a job costs, in joules. **Power** is how fast the energy is used, in watts.

With voltage $V$, current $I$ and time $t$:

$$
\begin{aligned}
P &= V \times I \\
E &= P \times t
\end{aligned}
$$

For example, a chip at 0.80 V takes 25 A, for 3 s:

$$
\begin{aligned}
P &= 0.80\ \text{V} \times 25\ \text{A} = \res{20\ \text{W}} \\
E &= 20\ \text{W} \times 3\ \text{s} = \res{60\ \text{J}}
\end{aligned}
$$

Both matter, but to different people. A battery holds energy. A cooler must remove power. A regulator, the circuit that makes the supply voltage, must deliver current. "The chip is efficient" can mean any of the three, so always ask which.

## Four parts of the total

The chapter on [leakage and switching power](../leakage-switching-power.md) looks at one gate. Here we need only its results, and we apply them to a whole chip.

**1. Dynamic (switching) power.** Every wire has capacitance, $C$: it needs charge to reach a voltage. When a gate output goes from 0 to 1 and later back to 0, the supply has delivered an energy of $C V^2$. All of it becomes heat, half on the way up and half on the way down. If this happens $f$ times per second:

$$
P_{\text{dynamic}} = a\,C\,V^2 f
$$

Here $a$ is the **activity factor**: the average share of the capacitance that makes one full up-and-down cycle per clock cycle. A clock wire does it every cycle, so its $a$ is 1. Most logic is far below. (Some texts count single changes instead of full cycles and write a factor of $\tfrac{1}{2}$. Check before you compare numbers.)

It is often convenient to use one number, the **effective capacitance** $C_{\text{eff}} = a\,C$, added over the whole chip.

**2. Short-circuit power.** While an input moves between 0 and 1, both transistors of a gate conduct for a moment. A little current then flows directly from supply to ground. It is usually a small part when edges are sharp, and grows when edges are slow. It appears only with switching, so many tools report it together with other energy *inside* the cell as "internal power".

**3. Leakage power.** A transistor that is off still lets a small current through. Billions of them together are not small. Leakage does not need a clock. It grows strongly with temperature and with voltage.

**4. Everything else that always flows**, for example in bias circuits (circuits that need a small constant current), clock generators and receivers. This is often called *static* or *DC* current. Some documents include leakage in "static power" and others do not.

**Total power** is the sum. A useful picture for debugging: some power follows the *workload*, some follows the *clock*, and some is there *whenever the supply is on*.

## Worked example: the example chip

The next chapters use one invented chip. It runs at 0.80 V and 2.0 GHz.

First $V^2 f$ = 0.64 x 2.0 = 1.28 (in V² GHz). Multiply it by $C_{\text{eff}}$ in nF to get watts, because nano and giga cancel.

| Part | $C$ | $a$ | $C_{\text{eff}}$ | Power |
|---|---|---|---|---|
| Clock network | 4 nF | 1.0 | 4.0 nF | 5.12 W |
| Logic | 60 nF | 0.12 | 7.2 nF | 9.22 W |
| Memory | 13 nF | 0.10 | 1.3 nF | 1.66 W |

The leakage at 75 °C is 4.0 W. Together:

$$
\begin{blocks}
C_{\text{eff}} &= 4.0 + 7.2 + 1.3 = \res{12.5\ \text{nF}} \\
\text{dynamic} &= \term{5.12}{clock} + \term{9.22}{logic} + \term{1.66}{memory} = \res{16.0\ \text{W}} \\
\text{total} &= \term{16.0}{dynamic} + \term{4.0}{leakage} = \res{20.0\ \text{W}}
\end{blocks}
$$

The model puts the short-circuit part into $C_{\text{eff}}$. The current is 20 / 0.80 = 25 A.

Look at the clock. It has only 5 % of the capacitance (4 of 77 nF), but it uses 32 % of the dynamic power, because it never rests.

### Lower power, more energy

A task needs 4 billion clock cycles. We compare three ways to run it. To keep it simple, leakage is taken at 75 °C in all three, and it is assumed to change with $V^3$.

| Way | Dynamic + leakage | Energy |
|---|---|---|
| A) 2.0 GHz, 0.80 V | 16.0 + 4.0 = 20.0 W | for 2 s: 40 J |
| B) 1.0 GHz, 0.80 V | 8.0 + 4.0 = 12.0 W | for 4 s: 48 J |
| C) 1.0 GHz, 0.60 V | 4.5 + 1.7 = 6.2 W | for 4 s: 25 J |

For C, dynamic power is 12.5 x 0.36 x 1.0 = 4.5 W, and leakage is $4 \times (0.60 / 0.80)^3$ = 4 x 0.42 = 1.7 W.

<figure class="diagram" style="--min:514px">
<svg class="dia" viewBox="34 12 575 281" style="max-width:575px" role="img" aria-labelledby="pb-bars-t pb-bars-d" xmlns="http://www.w3.org/2000/svg">
<title id="pb-bars-t">Power and energy of three ways to run one task</title>
<desc id="pb-bars-d">Three bars for power. A has 16 watts dynamic and 4 watts leakage. B has 8 and 4 watts. C has 4.5 and 1.7 watts. Below the bars, the energy is 40 joules for A, 48 for B and 25 for C.</desc>
<path class="grid" fill="none" d="M 90 130 L 600 130"/>
<path class="grid" fill="none" d="M 90 40 L 600 40"/>
<path class="wave" fill="none" d="M 90 20 L 90 220 L 600 220"/>
<path class="axis" fill="none" d="M 85 220 L 90 220"/>
<text class="num" x="80" y="225" text-anchor="end">0</text>
<path class="axis" fill="none" d="M 85 130 L 90 130"/>
<text class="num" x="80" y="135" text-anchor="end">10</text>
<path class="axis" fill="none" d="M 85 40 L 90 40"/>
<text class="num" x="80" y="45" text-anchor="end">20</text>
<text x="53.2" y="120" text-anchor="middle" transform="rotate(-90 53.2 120)">Power (W)</text>
<rect class="blank" x="130" y="40" width="90" height="180"/>
<rect class="changing" x="130" y="76" width="90" height="144"/>
<rect class="wave" x="130" y="40" width="90" height="36"/>
<text x="175" y="153" text-anchor="middle">dynamic 16</text>
<text x="175" y="63" text-anchor="middle">leakage 4</text>
<text class="name" x="175" y="242" text-anchor="middle">A</text>
<text x="175" y="261" text-anchor="middle">2.0 GHz, 0.80 V</text>
<text x="175" y="280" text-anchor="middle">2 s: 40 J</text>
<rect class="blank" x="300" y="112" width="90" height="108"/>
<rect class="changing" x="300" y="148" width="90" height="72"/>
<rect class="wave" x="300" y="112" width="90" height="36"/>
<text x="345" y="189" text-anchor="middle">dynamic 8</text>
<text x="345" y="135" text-anchor="middle">leakage 4</text>
<text class="name" x="345" y="242" text-anchor="middle">B</text>
<text x="345" y="261" text-anchor="middle">1.0 GHz, 0.80 V</text>
<text x="345" y="280" text-anchor="middle">4 s: 48 J</text>
<rect class="blank" x="470" y="164.2" width="90" height="55.8"/>
<rect class="changing" x="470" y="179.5" width="90" height="40.5"/>
<rect class="wave" x="470" y="164.2" width="90" height="15.3"/>
<text x="515" y="204.8" text-anchor="middle">4.5</text>
<text class="name" x="515" y="242" text-anchor="middle">C</text>
<text x="515" y="261" text-anchor="middle">1.0 GHz, 0.60 V</text>
<text x="515" y="280" text-anchor="middle">4 s: 25 J</text>
<text class="lab" x="568" y="177" text-anchor="start">1.7</text>
</svg>
<figcaption>Filled: dynamic power. Empty: leakage power. B has less power than A but needs more energy, because it leaks for twice as long. All values are invented.</figcaption>
</figure>

A slower clock alone lowers the power, which helps the cooler. It does not make the switching for the task cheaper: the same wires change the same number of times. Only a lower **voltage** does that. This is the reason for changing voltage and frequency together, called [**DVFS**](../dvfs.md) (dynamic voltage and frequency scaling). But the voltage may only fall if the paths still meet setup time at the lower voltage ([static timing analysis and PVT](../ch09-sta-pvt.md)).

## A power budget

A **power budget** lists how much each part may use, for a stated condition. A total without its conditions is not a result. At least these belong to it:

- voltage and frequency, *measured* where possible;
- workload, by name and version;
- junction temperature, which is the temperature of the transistors;
- the time over which the value is an average;
- which supply rails (separate supply voltages) are included.

The time matters more than it seems. A chip may use 20 W on average over a second, 35 W for a millisecond and 60 W for a few nanoseconds. The cooler reacts to the first, the regulator to the second and the capacitors near the chip to the third.

## Official term or teaching label?

- **Common in industry:** dynamic, switching, short-circuit, internal and leakage power; activity factor; effective capacitance.
- **Differs between documents:** what "static" and "idle" power include; whether activity counts edges or cycles; *TDP* (thermal design power), a value for choosing a cooler, whose exact definition belongs to each manufacturer. It is not a promised maximum.
- **Assumptions of this book:** all values of the example chip, and leakage that is proportional to $V^3$. Real leakage must be measured.

## Silicon validation case

*This case is invented.*

**Symptom.** Simulation promised 16 W of dynamic power. The first chips use 18.5 W of dynamic power at the same voltage, clock and temperature.

**Evidence.** In an endless empty loop, the chip uses 8.5 W more than with the clock stopped. The plan says 6 W. With the clock stopped, it uses 4.0 W, as planned.

**Competing explanations.**

| Explanation | It predicts |
|---|---|
| The workload in simulation was less active | The difference disappears for the empty loop |
| Clocks of idle blocks are not stopped | Excess even in the empty loop, proportional to $f$ |
| More leakage than planned | Excess with the clock stopped |

The excess is already there in the empty loop and is not there with the clock stopped. This supports the second line.

**Next measurement.** Stop the clock of one block at a time through its register, and note the change. For one block, which should be idle and should save about 2.5 W, the power does not change at all: its clock-stop bit has no effect.

**What would change our mind?** If the 2.5 W did not grow in proportion to the frequency, it would not be a clock.

## What software sees

- **Counters.** Many chips have energy or power registers. Find out if the value is measured or *estimated* from activity counters, which rails it includes, and how often it is updated.
- **Workload is a setting.** The same frequency with another instruction mix can change dynamic power by a large factor. Record the workload like a voltage.
- **Fast or slow?** Whether it is better to finish fast and sleep, or to run slowly, depends on voltage and on how deep the sleep is ([gating and retention](gating-retention.md)). Measure energy per task.

## Check yourself

<div class="quiz">

**1.** The voltage falls by 10 %. By how much does dynamic power fall, with everything else equal?

- [ ] 10 %
- [ ] 27 %
- [ ] 19 %

<details><summary>Answer</summary>

- [ ] The voltage enters with its square.
- [ ] This would need the frequency to fall by 10 % too.
- [x] $0.9^2 = 0.81$.

</details>

</div>

<div class="quiz all">

**2.** A chip has its clock stopped but uses 3 W. What can this power be? Select all that are true.

- [ ] Leakage
- [ ] Switching of the main logic
- [ ] Constant currents of bias circuits

<details><summary>Answer</summary>

- [x] It flows as long as the supply is on.
- [ ] Nothing switches without a clock.
- [x] They do not need the clock.

</details>

</div>

<div class="quiz">

**3.** Why can a lower clock frequency increase the energy for a task?

- [ ] Leakage and constant power flow for a longer time
- [ ] Each cycle needs more switching energy
- [ ] The task needs more cycles

<details><summary>Answer</summary>

- [x] The task takes longer.
- [ ] At the same voltage it needs the same.
- [ ] The number of cycles stays.

</details>

</div>

## Exercises

<div class="quiz all">

**1. Read the figure.** Compare the three ways. Select all that are true.

- [ ] C needs the smallest cooler
- [ ] Only A is ready in 3 seconds
- [ ] C is safe for every chip, because it uses the least energy

<details><summary>Solution</summary>

- [x] It has the lowest power.
- [x] B and C take 4 seconds.
- [ ] Energy says nothing about timing. Check the slowest chips at 0.60 V and 1.0 GHz.

**C** needs the smallest cooler, because it has the lowest power. For a limit of 3 seconds only **A** is possible: B and C take 4 seconds.

Before using C, check that the chip works at 0.60 V and 1.0 GHz, including the slowest chips of the production and all temperatures. The energy calculation says nothing about timing.

</details>

</div>

<div class="quiz">

**2. Calculate.** The example chip gets a new workload with $C_{\text{eff}}$ = 15 nF. It runs at 0.75 V and 1.8 GHz. Leakage at the operating temperature is 3.3 W. Find the dynamic power, the total and the current.

- [ ] 20.25 W, 23.55 W, 31.4 A
- [ ] 15.19 W, 18.49 W, 20.3 A
- [ ] 15.19 W, 18.49 W, 24.7 A

<details><summary>Solution</summary>

- [ ] This leaves out the square of the voltage.
- [ ] The current is the *total* power divided by the voltage.
- [x] Less power than the first example, but almost the same current.

$$
\begin{aligned}
\text{dynamic} &= 15 \times 0.75^2 \times 1.8 \\
&= 15 \times 0.5625 \times 1.8 = \res{15.19\ \text{W}} \\[4pt]
\text{total} &= 15.19 + 3.3 = \res{18.49\ \text{W}} \\[4pt]
\text{current} &= \frac{18.49}{0.75} = \res{24.7\ \text{A}}
\end{aligned}
$$

The power is lower than the 20 W of the first example, but the current is almost the same. For the wires of the supply, this chip is as difficult as before.

</details>

</div>

**3. Diagnose.** A test at constant voltage and temperature gives: clock stopped 4.1 W, 0.5 GHz 8.0 W, 1.0 GHz 12.1 W, 2.0 GHz 25.9 W. Which point does not fit? Give two possible causes.

<details><summary>Solution</summary>

From 0 to 1.0 GHz the power grows by about 8 W per GHz. So 2.0 GHz should give 4 + 16 = 20 W. The measured 25.9 W is about 6 W too high.

Possible causes:

- The voltage was not really constant. A firmware table may raise it at 2.0 GHz. 0.90 V instead of 0.80 V would multiply dynamic power by 1.27, giving about 20 W plus higher leakage.
- The temperature was not really constant, so that leakage grew.
- Another block starts at this frequency.

Measure voltage and temperature *during* the 2.0 GHz run before anything else.

</details>
