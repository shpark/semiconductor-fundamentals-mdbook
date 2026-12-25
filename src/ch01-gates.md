# From transistor to gate

**Question:** how do switches compute, and why is the output never instant?

## Two switches with opposite habits

A chip computes with **transistors**. For this book, a transistor is a switch that is controlled by a voltage. The control terminal is called its *gate*. (The word is used twice in this subject: a *logic gate* is a small circuit made of several transistors.)

Modern logic is **CMOS** (complementary metal-oxide-semiconductor). "Complementary" means that it uses two kinds of switch:

| Switch | Conducts when its control is | Usually connects the output to |
|---|---|---|
| NMOS | High (1) | Ground, which is 0 |
| PMOS | Low (0) | Supply, which is 1 |

Put one of each between supply and ground, and connect both controls to the same input:

{{#include diagrams/ch01-inverter.html}}

In a steady state exactly one switch conducts. So the output is always tied firmly to 1 or to 0. That is why CMOS signals are clean.

## Two inputs: NAND

Now use two NMOS switches **in series**, one after the other, and two PMOS switches **in parallel**, side by side.

{{#include diagrams/ch01-nand.html}}

| A | B | Path to ground | Path to supply | Output |
|---|---|---|---|---|
| 0 | 0 | broken | yes | 1 |
| 0 | 1 | broken | yes | 1 |
| 1 | 0 | broken | yes | 1 |
| 1 | 1 | complete | no | 0 |

This is a **NAND** gate: "not (A and B)". Swap series and parallel, and you get **NOR**: the output is 1 only if both inputs are 0. Notice that the two networks are never on together. When one has a path, the other has none.

Every digital function can be built from NAND gates alone. An AND is a NAND followed by an inverter. Adders, multiplexers (circuits that select one of several inputs) and, in chapter 3, memory are only arrangements of such gates.

## Why the output is late

The output wire, and the transistor inputs connected to it, must be filled with charge before the voltage is high. The amount of charge needed for each volt is the **capacitance**, $C$. The switch is not perfect. It has a **resistance**, $R$, that limits the current. So the output rises gradually.

A common first estimate for the time to reach half of the supply voltage is

$$
\text{delay} = 0.69\,R\,C
$$

### Worked example

Illustrative values: $R$ = 2,000 ohm, $C$ = 5 fF (femtofarad, $10^{-15}$ F).

$$
\begin{aligned}
R\,C &= 2{,}000 \times 5 \times 10^{-15}\ \text{s} \\
&= 10 \times 10^{-12}\ \text{s} = 10\ \text{ps}
\end{aligned}
$$

$$
\text{delay} = 0.69 \times 10\ \text{ps} = \res{6.9\ \text{ps}}
$$

Connect twice as many inputs, so $C$ = 10 fF:

$$
\text{delay} = 0.69 \times 20\ \text{ps} = \res{13.8\ \text{ps}}
$$

The gate did not change, but its delay doubled, because its *load* doubled. The number of inputs that an output drives is called its **fan-out**. So "the delay of a NAND gate" is not one number. It depends on what it drives. Chapter 2 continues from here.

The formula is a simple model: a fixed resistance and one lump of capacitance. Real tools use measured tables. At lower supply voltage, a transistor typically supplies less current, so charging the same load can take longer.

## What software sees

Software that controls hardware directly is called **firmware**. It talks to hardware through **registers**: small storage places with an address, which it can read and write. Firmware never sees a gate. It sees three consequences.

- **Inputs need a driver.** A pin with nothing connected has no path to 1 or 0. It *floats*, and may read as either. This is why many pins have a *pull-up* or *pull-down* setting: a weak connection to 1 or 0 that decides the value when nothing else does.
- **Active-low names.** Signals such as `reset_n` are 0 when active. (A *reset* forces a circuit into a known starting state.) With NAND and NOR as natural gates, inverted signals are everywhere. Check the polarity before you write the bit.
- **Speed has a cost.** A long chain of gates needs time. A chip has a highest allowed speed, because its slowest chain must be able to finish.

## Check yourself

1. Which switch pulls a CMOS output to 0, and when does it conduct?
2. A NAND gate has inputs A = 1 and B = 0. What is the output, and which switches conduct?
3. Why does a gate become slower when it drives more inputs?

<details><summary>Answer</summary>

1. The NMOS. It conducts when its control is high.
2. The output is 1. PMOS B conducts, because B = 0. NMOS A conducts too, but NMOS B does not, so the path to ground is broken.
3. Each input adds capacitance. More charge must flow through the same resistance, and that takes longer.

</details>

## Exercises

**1. Read the waveform.** A and B are the inputs of a NAND gate. A is high from 100 to 400 ps, and B is high from 200 to 500 ps. (a) When is the output low, if the gate has no delay? (b) When is it low, if every output change comes 10 ps after its cause?

{{#include diagrams/ch01-ex-nand.html}}

<details><summary>Solution</summary>

(a) A NAND is 0 only while both inputs are 1. Both are high from 200 ps (when B rises) to 400 ps (when A falls). So the output is low from 200 to 400 ps.

(b) Both changes move by 10 ps. The output is low from 210 to 410 ps. It still has the same width, 200 ps, but it is shifted. (Here we assumed the same delay for rising and falling. Real gates can have two values.)

</details>

**2. Calculate a delay.** A gate with $R$ = 3,000 ohm drives four inputs of 1 fF each through a wire of 2 fF. (a) What is the delay with the simple formula? (b) A designer moves two of the inputs to another gate. What is it now?

<details><summary>Solution</summary>

(a) $C$ = 4 x 1 + 2 = 6 fF. $R\,C = 3{,}000 \times 6 \times 10^{-15}\ \text{s}$ = 18 ps. Delay = 0.69 x 18 = 12.4 ps.

(b) $C$ = 2 x 1 + 2 = 4 fF. $R\,C$ = 12 ps. Delay = 8.3 ps. The delay did not halve, because the wire is still there.

</details>

**3. Diagnose.** A board has an unused input pin. Firmware reads it as 0 on some boards and 1 on others. The value sometimes changes when someone touches the board. A colleague says that the input register is broken. What is more likely, and what do you do?

<details><summary>Solution</summary>

The pin floats. Nothing pulls it to 1 or 0, so tiny charges, for example from a hand, decide its voltage. The register reports correctly what the input circuit sees.

There is a second effect. With an input voltage in the middle, both switches of the input inverter can conduct a little, so current flows from supply to ground.

Enable the pull-up or pull-down of the pin, or connect it on the board. Then read again: a stable value on all boards supports the diagnosis. If the value still changes, look for something that really drives the pin.

</details>
