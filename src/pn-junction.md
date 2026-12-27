# The PN junction

**Question:** what happens at the border where N-type silicon touches P-type silicon?

## A border that guards itself

The N side has many free electrons. The P side has many holes. At the border, electrons wander into the P side and holes wander into the N side, just as smoke spreads in a room. This spreading is called **diffusion**. When an electron meets a hole, it fills it, and both disappear as moving charges.

But the fixed atoms stay (chapter 10). Near the border, the N side now has uncovered *positive* atoms, and the P side has uncovered *negative* ones. These charges make an electric field. It pushes electrons back to the N side and holes back to the P side. This movement in a field is called **drift**.

Diffusion does not stop. But the field grows until drift carries back as much charge as diffusion brings across. The two currents are then equal and opposite, and the *net* current is zero.

The result is a thin zone without moving charges, called the **depletion region**. It behaves like an insulator. The voltage across it is the **built-in potential**, often about 0.6 to 0.9 V in silicon. A voltmeter does not show it, because the metal contacts have voltages of their own that cancel it.

## One way only: the diode

Connect a voltage across this **PN junction**:

- **Forward:** plus at P, minus at N. The voltage works against the barrier. When it is low enough, many charges cross, and current flows.
- **Reverse:** plus at N, minus at P. The depletion region becomes wider. Almost no current flows.

A part with one PN junction is a **diode**. It is a one-way valve for current. The P side is called *anode*, the N side *cathode*.

{{#include figures/diode-curve.html}}

There is no sharp switch-on voltage. The forward current grows by *multiplication*: near room temperature, about 60 mV more voltage gives 10 times more current in a good diode. "0.6 or 0.7 V" is only a practical value for ordinary currents.

In reverse direction, two things remain. A small **leakage current** flows, because heat creates a few free charges in the depletion region. An old rule of thumb says that it doubles for about every 10 °C. And if the reverse voltage becomes too high, the junction suddenly conducts. This is **breakdown**. It can destroy the part if nothing limits the current.

## Junctions are everywhere

A transistor contains PN junctions between its N and P areas. In normal use, all of them must stay in reverse direction or at zero volts. Three practical consequences:

**1. Capacitance.** Two conducting sides with an insulating zone between them store charge. So each junction adds a small capacitance to its node (chapter 21).

**2. Protection diodes.** A person can carry a charge of thousands of volts. This **electrostatic discharge (ESD)** would destroy a thin transistor gate. Many input pins therefore have two diodes: one from ground to the pin, and one from the pin to the supply. In normal use both are in reverse. If the pin rises above the supply by about a diode voltage, the upper one conducts.

{{#include figures/esd-diodes.html}}

**3. Unwanted powering.** Look at the upper diode again. Suppose that the chip's supply is *off*, but another chip drives the pin to 1.8 V. Current flows from the pin through the diode into the supply line. The "off" chip receives perhaps 1.2 V through its input! This is called **back-powering** or *parasitic powering*. Chips designed for such use have special "fail-safe" inputs without this path.

There is also a dangerous combination of four layers, N-P-N-P, which exists naturally in many CMOS chips. A strong disturbance can switch it on, and then it stays on and connects supply to ground. This is **latch-up**. Often only switching the power off stops it. It has nothing to do with the storage latch in chapter 3.

## A diode is a thermometer

At a constant current, the forward voltage of a silicon diode falls by roughly 2 mV for each degree. So a diode and a current source make a temperature sensor.

## Worked example: measure the temperature

*Illustrative values.* A small constant current flows through a diode on the chip. At 25 °C, the voltage is 650 mV. The slope is -2 mV for each degree. The voltage is now 540 mV.

$$
\begin{aligned}
\text{voltage change} &= 540 - 650 = -110\ \text{mV} \\[4pt]
\text{temperature rise} &= \frac{-110}{-2} = +55\ \text{degrees} \\[4pt]
\text{temperature} &= 25 + 55 = \res{80\ \text{°C}}
\end{aligned}
$$

What if the real slope of this diode is -1.8 mV per degree?

$$
\begin{aligned}
\text{temperature rise} &= \frac{-110}{-1.8} = +61.1\ \text{degrees} \\[4pt]
\text{temperature} &= 25 + 61.1 = \res{86.1\ \text{°C}}
\end{aligned}
$$

An error of 6 degrees, from a small error in one constant. If we calibrate at 25 °C only, the error is zero there and grows with distance. A second calibration point at a high temperature removes most of it.

**A second trap.** The current itself heats the diode. And if the wires have resistance, their voltage is added. With 100 µA and 50 ohms of wire, 100 µA x 50 ohms = 5 mV. The voltage reads 5 mV too high, which looks like 2.5 degrees too cold.

## Official term or teaching label?

- **Common:** diode, forward, reverse, depletion region, built-in potential, breakdown, ESD, latch-up, back-powering.
- **Rules of thumb, not laws:** 0.6 to 0.7 V, 60 mV for a factor of ten, 2 mV per degree, doubling every 10 degrees. All depend on current and construction.

## Silicon validation case

*This case is invented.*

**Symptom.** A board has two chips. Firmware switches off the supply of chip B, waits 10 ms and switches it on. Chip B should start from zero. In 1 of 20 trials it starts with old register values and hangs.

**First measurement.** With the supply "off", the supply pin of chip B shows 0.9 V instead of 0 V.

**Explanations.**

1. The capacitors on the supply are discharging slowly.
2. Chip B is powered through one of its signal pins.
3. The switch does not open completely.

**Discriminating test.** Look at the voltage over time. If it falls slowly and would reach zero after a longer wait, idea 1 fits. If it stays at 0.9 V for minutes, something supplies current. Then set all outputs of chip A that go to chip B to 0, one by one.

**Result.** The voltage stays at 0.9 V. It falls to 0.05 V when one signal, a serial data line that rests at 1.6 V, is set low. The difference of 0.7 V is plausible for a diode. Idea 2 is confirmed by a change that we can switch on and off.

**Repair.** Firmware sets all lines to chip B low, or disconnects them, *before* it removes the power. It then waits until the supply is really low. A longer wait alone would not have helped.

## What software sees

- **Order matters** when a neighbour chip is switched off: first quiet the signals, then remove the power.
- "Power good = 0" does not always mean 0 V.
- Temperature sensors report a number that contains calibration constants. Read them from the chip if they are stored there, and check that they are not blank.

## Check yourself

<div class="quiz">

**1.** The depletion region stops growing by itself. What is zero then?

- [ ] Diffusion
- [ ] The electric field
- [ ] The net current

<details><summary>Answer</summary>

- [ ] It continues, but drift balances it.
- [ ] The field is what drives the drift.
- [x] Drift and diffusion both continue, in opposite directions.

</details>

</div>

<div class="quiz">

**2.** When does a diode conduct strongly?

- [ ] P is positive compared with N, by enough voltage
- [ ] N is positive compared with P
- [ ] Any voltage, if it is steady

<details><summary>Answer</summary>

- [x] The voltage works against the built-in field.
- [ ] This is reverse. The depletion region grows.
- [ ] Direction and size of the voltage decide.

</details>

</div>

<div class="quiz">

**3.** Why can an unpowered chip receive power through a signal pin?

- [ ] The input gate conducts when the supply is missing
- [ ] The protection diode to the supply line conducts
- [ ] The ground pin works in reverse

<details><summary>Answer</summary>

- [ ] The gate is insulated, with or without a supply.
- [x] The pin is higher than the missing supply.
- [ ] Ground stays the return path.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** In the pin drawing, the supply is 1.8 V and ground is 0 V. Which diode conducts strongly at 2.8 V, at -1.0 V and at 0.9 V? Assume that a diode conducts strongly from 0.7 V.

- [ ] Upper, lower, upper
- [ ] Upper, lower, neither
- [ ] Lower, upper, neither

<details><summary>Solution</summary>

- [ ] At 0.9 V the upper diode is in reverse: the supply is higher.
- [x] 1.0 V above the supply, 1.0 V below ground, and a normal voltage.
- [ ] The upper diode leads to the supply, and conducts when the pin is above it.

<!-- -->

- **2.8 V:** the pin is 1.0 V above the supply. The upper diode conducts.
- **-1.0 V:** ground is 1.0 V above the pin. The lower diode conducts.
- **0.9 V:** neither. Both are in reverse. This is a normal voltage.

</details>

</div>

<div class="quiz">

**2. Calculate.** Leakage of a junction is 1 nA at 25 °C and doubles every 10 degrees. How large is it at 85 °C and at 125 °C?

- [ ] 7 and 11 nA
- [ ] 12 and 20 nA
- [ ] 256 and 4,096 nA
- [ ] 64 nA and about 1 µA

<details><summary>Solution</summary>

- [ ] This adds 1 nA for each step. Leakage doubles.
- [ ] Six doublings are a factor of $2^6$, not 6 x 2.
- [ ] This counts from 5 °C. The reference is 25 °C.
- [x] 6 and 10 doublings.

<!-- -->

- **25 to 85 °C:** 60 degrees = 6 doublings. $1\ \text{nA} \times 2^6$ = 64 nA.
- **25 to 125 °C:** 100 degrees = 10 doublings. $1\ \text{nA} \times 2^{10}$ = 1,024 nA, about 1 µA.

A test at room temperature tells very little about leakage at the hot limit. Use the rule only for a rough estimate.

</details>

</div>

**3. Diagnose.** A die temperature sensor (a diode) shows 31 °C in a chamber at 25 °C while the chip is idle. After switching off all clocks it falls quickly by about 2 °C, and then slowly to 26 °C over some minutes. Is the sensor wrong?

<details><summary>Solution</summary>

Probably not. An idle chip still uses power and is warmer than the air. When the clocks stop, the power falls and the reading approaches the chamber temperature. The small die cools fast. The package and the board need longer. A wrong calibration constant would give an error that stays. If the whole change comes at once, also check whether the clocks or the supply disturb the sensor.

To calibrate a sensor, make the chip use as little power as possible, or wait and account for its heat. Otherwise the "error" that you correct is real temperature.

</details>
