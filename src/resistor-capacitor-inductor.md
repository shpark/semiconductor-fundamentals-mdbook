# Resistors, capacitors and inductors

**Question:** a wire is "just a wire". Why does it lose voltage, need time and even push back?

## Three ways to disturb a signal

Real wires do three things that ideal wires do not:

- they lose voltage while current flows: **resistance**;
- they need charge before their voltage can change: **capacitance**;
- they resist a *change* of current: **inductance**.

A water picture helps, if we do not take it too far. Voltage is pressure and current is flow. A resistor is a narrow pipe. A capacitor is a tank that must be filled. An inductor is a heavy water wheel that is hard to start and hard to stop.

## Resistance

**Ohm's law:** $V = R\,I$.

A wire's resistance grows with length and falls with width and thickness. In a **series** connection, resistances add. In a **parallel** connection, the total is smaller than the smallest one: for two resistors, $R_1 R_2 / (R_1 + R_2)$.

**The divider.** Two resistors in series share the voltage in proportion to their resistance:

$$
V_{\text{out}} = V_{\text{in}} \times \frac{R_2}{R_1 + R_2}
$$

{{#include figures/divider.html}}

You will meet dividers everywhere: a weak driver against a pull-up resistor, a probe against a circuit, a supply line against a chip.

## Capacitance

Two conductors with an insulator between them store charge: $Q = C\,V$. On a chip we meet femtofarads (fF, $10^{-15}$ F), and on a board picofarads to microfarads.

The important rule: **the voltage of a capacitor cannot jump.** To change it, current must flow for some time:

$$
\text{change in voltage} = \frac{\text{current} \times \text{time}}{C}
$$

A steady voltage needs no current. That is why a CMOS input takes almost no current while it is quiet.

## Inductance

Current makes a magnetic field. To change the current, the field must change, and this creates a voltage against the change:

$$
\text{voltage} = L \times \frac{\text{change in current}}{\text{time}}
$$

Wires in a package have roughly nanohenries. The rule is the mirror of the capacitor: **the current of an inductor cannot jump.**

Current always flows in a *loop*, out and back. The inductance depends on the area of this whole loop. So we make loops small: the return path, usually ground, stays close to the signal.

## Slow signals and fast signals

| | Steady | Fast change |
|---|---|---|
| Resistor | the same | the same |
| Capacitor | blocks | lets current through easily |
| Inductor | lets current through easily | blocks |

The general word for "voltage divided by current", including this dependence on speed, is **impedance**. For a resistor it is the resistance.

This explains why a voltmeter can show a perfect supply while the chip fails. The meter shows the steady value. The chip feels the fast changes.

## Worked example: three effects of one wire

*Illustrative numbers.* A supply wire has $R$ = 2 mΩ and $L$ = 0.1 nH. The current of a chip rises from 5 A to 15 A in 20 ns.

**Resistance**, after the step:

$$
0.002\ \text{Ω} \times 15\ \text{A} = 0.030\ \text{V} = \res{30\ \text{mV}}
$$

**Inductance**, during the step:

$$
\begin{aligned}
\frac{\text{change in current}}{\text{time}} &= \frac{10\ \text{A}}{20\ \text{ns}} \\[4pt]
&= 0.5\ \text{A for each ns} \\[4pt]
0.1\ \text{nH} \times 0.5\ \text{A/ns} &= 0.05\ \text{V} = \res{50\ \text{mV}}
\end{aligned}
$$

The fast part is larger than the steady part, and it exists only for 20 ns.

**A capacitor helps.** Place $C$ = 4 µF near the chip. Suppose that it must deliver the missing 10 A alone for 20 ns:

$$
\begin{aligned}
\text{change in voltage} &= \frac{10\ \text{A} \times 20\ \text{ns}}{4\ \text{µF}} \\[4pt]
&= \frac{200\ \text{nC}}{4\ \text{µF}} \\[4pt]
&= 0.05\ \text{V} = \res{50\ \text{mV}}
\end{aligned}
$$

A capacitor is not magic: it is a small tank, and its voltage falls while it helps. A real capacitor also has a small $R$ and $L$ of its own, which limit the first moments.

## Official term or teaching label?

- **Common:** resistance, capacitance, inductance, impedance, series, parallel, divider, loop.
- **Parasitic** means an unwanted $R$, $C$ or $L$ that comes with the real object. **ESR** and **ESL** are the parasitic series resistance and inductance of a capacitor.
- **Teaching picture:** the water model. It does not explain fields.

## Silicon validation case

*This case is invented.*

**Symptom.** A reset line should be at 1.8 V, held up by a pull-up resistor of 100 kΩ. A chip reads it as 0 from time to time. When the engineer connects a probe to look, the chip is in reset all the time.

**Calculate.** The probe has an input resistance of 1 MΩ. Divider:

$$
1.8\ \text{V} \times \frac{1{,}000}{100 + 1{,}000} = \res{1.64\ \text{V}}
$$

This is still a good 1. So the probe's resistance alone does not explain it. Now suppose that the line has an additional leakage to ground through dirt on the board, 150 kΩ.

Without the probe:

$$
1.8 \times \frac{150}{100 + 150} = \res{1.08\ \text{V}}
$$

With the probe, 150 kΩ and 1 MΩ are in parallel:

$$
\begin{aligned}
\frac{150 \times 1{,}000}{1{,}150} &= 130.4\ \text{kΩ} \\[4pt]
1.8 \times \frac{130.4}{100 + 130.4} &= \res{1.02\ \text{V}}
\end{aligned}
$$

If the input decides near 1.05 V, the line is just above it without the probe, and just below with it.

**Prediction to test.** With a meter of a much higher input resistance, the line should read about 1.08 V, not 1.8 V. Cleaning the board, or removing one part after another from the line, should bring it back.

**Lesson.** The probe did not cause the problem. It made a hidden problem visible. A smaller pull-up, for example 10 kΩ, makes the line stronger: 1.8 x 150 / 160 = 1.69 V. But the leakage should still be found.

## What software sees

- **Pull-up and pull-down** settings of a pin choose a resistor that holds the line when nobody drives it. If both sides or two chips pull in different directions, the result is a divider and not a clean 0 or 1.
- After changing a pull setting, the voltage needs time (next chapter). Read too early, and you see the old value.

## Check yourself

<div class="quiz">

**1.** What cannot jump in a capacitor, and what in an inductor?

- [ ] Current, and voltage
- [ ] Voltage, and current
- [ ] Voltage in both

<details><summary>Answer</summary>

- [ ] It is the other way round.
- [x] Charge needs time to flow, and a changing current needs a voltage.
- [ ] The voltage of an inductor can jump. That is what makes it dangerous.

</details>

</div>

<div class="quiz">

**2.** Two equal resistors of 100 Ω are in parallel. What is the total?

- [ ] 200 Ω
- [ ] 100 Ω
- [ ] 50 Ω

<details><summary>Answer</summary>

- [ ] This is the total in series.
- [ ] The second path lets more current through.
- [x] Half of one of them.

</details>

</div>

<div class="quiz">

**3.** Why does a voltmeter not show a drop of 50 mV that lasts 20 ns?

- [ ] It averages over a much longer time
- [ ] 50 mV is below its resolution
- [ ] Its wires block fast changes completely

<details><summary>Answer</summary>

- [x] Typically many milliseconds.
- [ ] It shows a *steady* difference of 50 mV without trouble.
- [ ] Even without the wires, the average hides the drop.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** In the divider drawing, $R_1$ = 30 Ω, $R_2$ = 90 Ω and $V_{\text{in}}$ = 1.2 V. Find $V_{\text{out}}$. Then a chip input is connected at $V_{\text{out}}$ that takes no steady current. What changes?

- [ ] 0.30 V, and it falls a little
- [ ] 0.40 V, and nothing changes
- [ ] 0.90 V, and only the edges become slower

<details><summary>Solution</summary>

- [ ] This is the voltage across $R_1$, and the input takes no steady current.
- [ ] The divider uses the *sum* of both resistors: 90 / 120.
- [x] The capacitance of the input must be filled during an edge.

$V_{\text{out}}$ = 1.2 x 90 / 120 = **0.90 V**. In the steady state nothing changes, because the input takes no current. During an edge, the capacitance of the input must be filled, so the edge becomes slower.

</details>

</div>

<div class="quiz">

**2. Calculate.** An output switches 8 lines at the same time. Each line changes its current by 10 mA in 0.5 ns. All return through one ground pin with 1 nH. How large is the voltage across this pin? What happens with four ground pins, if the current is shared equally and they do not influence each other?

- [ ] 20 mV, then 5 mV
- [ ] 160 mV, then 40 mV
- [ ] 160 mV, then 640 mV
- [ ] 80 mV, then 20 mV

<details><summary>Solution</summary>

- [ ] This is the change of a single line. All eight return through the pin.
- [x] 0.16 A/ns through 1 nH, and through 0.25 nH.
- [ ] Inductances in parallel become smaller, not larger.
- [ ] The 80 mA change in 0.5 ns, not in 1 ns.

$$
\begin{aligned}
\text{change} &= 8 \times 10\ \text{mA} \\
&= 80\ \text{mA in 0.5 ns} \\
&= 0.16\ \text{A/ns} \\[4pt]
\text{voltage} &= 1\ \text{nH} \times 0.16\ \text{A/ns} \\
&= 0.16\ \text{V} = \res{160\ \text{mV}} \\[4pt]
\text{four pins} &= 0.25\ \text{nH} \times 0.16\ \text{A/ns} \\
&= \res{40\ \text{mV}}
\end{aligned}
$$

The chip's own ground moves by 160 mV against the board. This is called **ground bounce**, or simultaneous switching noise.

</details>

</div>

**3. Diagnose.** A supply is set to 1.00 V. At the chip a meter shows 0.94 V at 6 A, and 0.97 V at 3 A. What is the resistance of the path? A colleague proposes a larger capacitor at the chip. Will it repair the meter reading?

<details><summary>Solution</summary>

$$
\begin{aligned}
\frac{0.06\ \text{V}}{6\ \text{A}} &= \res{10\ \text{mΩ}} \\[4pt]
\frac{0.03\ \text{V}}{3\ \text{A}} &= \res{10\ \text{mΩ}}
\end{aligned}
$$

Both agree: a resistance of 10 mΩ. A capacitor does not help against a steady loss, because it blocks steady current. Use a better connection, more metal, or regulate the voltage at the chip (chapter 29). The capacitor helps only for fast changes.

</details>
