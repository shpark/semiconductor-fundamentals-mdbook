# The MOSFET

**Question:** how can a voltage on one wire switch the current in another, without touching it?

## Two diodes that block each other

Take a piece of P-type silicon. Make two N-type areas at its surface. Between them there are now two PN junctions, back to back. Whatever voltage we apply, one of them is in reverse. No current flows.

Now put a thin insulator over the gap, and a conducting plate on top. This plate is the **gate**. The two N areas are **source** and **drain**. The silicon below is the **body**.

{{#include figures/mosfet-section.html}}

Make the gate positive. It cannot send current through the insulator. But its *field*, the push that a charge feels at a distance, reaches the silicon. First it pushes holes away from the surface. Then it attracts electrons. When enough electrons collect, a thin conducting layer connects source and drain: the **channel**. The transistor is on.

The name says it all: **MOSFET**, metal-oxide-semiconductor *field-effect* transistor. The gate voltage that forms the channel is the **threshold voltage, $V_{\text{t}}$**. Chapter 13 is about it.

An NMOS turns on when its gate is *higher* than its source by more than $V_{\text{t}}$. A PMOS is the mirror: N-type body, P-type source and drain, and holes in the channel. It turns on when its gate is *lower* than its source by more than the size of its threshold.

## Two voltages decide the current

- **$V_{\text{GS}}$**: gate voltage minus source voltage. It decides how strong the channel is. The part above the threshold, $V_{\text{GS}} - V_{\text{t}}$, is called **overdrive**.
- **$V_{\text{DS}}$**: drain voltage minus source voltage. It pushes the electrons through the channel.

Drawings write the same names on one line, for example VGS for $V_{\text{GS}}$.

With these two, three regions are usual for an NMOS:

| Region | Condition | Behaviour |
|---|---|---|
| Cut-off | $V_{\text{GS}}$ below $V_{\text{t}}$ | Almost no current. "Almost" is chapter 14 |
| Linear | $V_{\text{GS}}$ above $V_{\text{t}}$, $V_{\text{DS}}$ small | Like a resistor. Current grows with $V_{\text{DS}}$ |
| Saturation | $V_{\text{GS}}$ above $V_{\text{t}}$, $V_{\text{DS}}$ larger than about $V_{\text{GS}} - V_{\text{t}}$ | Current is nearly constant |

{{#include figures/mosfet-curves.html}}

Why does the current stop growing? At the drain end, the gate is no longer much higher than the channel. The channel becomes very thin there. More drain voltage mostly falls across this thin end and gives only a little more current.

**A trap for software people:** a "saturated" MOSFET is not "fully switched on with low resistance". That is the *linear* region. For another transistor type, the bipolar transistor, "saturation" has almost the opposite use.

## A simple formula

For large, old transistors, the saturation current follows the **square law**:

$$
I_{\text{D}} = K\,(V_{\text{GS}} - V_{\text{t}})^2
$$

$I_{\text{D}}$ is the drain current. $K$ contains the mobility, the insulator and the ratio of width to length. A transistor that is twice as wide carries twice the current. A shorter one carries more.

In modern short transistors, electrons reach a maximum speed. The current then grows less than with the square, for example with a power of about 1.3. The direction remains: **more overdrive, more current, shorter delay.** This book's experiments use 1.5 as a teaching value.

## From current to delay

A gate drives a capacitance $C$, formed by wires and other gates. To move its voltage by $V$, it must deliver the charge $C \times V$. With current $I$, this takes roughly

$$
\text{time} = \frac{C\,V}{I}
$$

This one line explains much of this book. More load: slower. More current: faster. The rest of the chapters ask what changes the current.

## Worked example: a small voltage change, a large effect

*Illustrative numbers.* $V_{\text{t}}$ = 0.35 V. The supply is 0.80 V, and a turned-on NMOS has $V_{\text{GS}}$ = 0.80 V. Use the square law.

| Supply | Overdrive | Squared |
|---|---|---|
| 0.80 V | 0.45 V | $0.45^2 = 0.2025$ |
| 0.72 V | 0.37 V | $0.37^2 = 0.1369$ |

$$
\text{current ratio} = \frac{0.1369}{0.2025} = \res{0.676}
$$

The voltage fell by 10 %. The current fell by 32 %. Now the delay, $C\,V / I$:

$$
\begin{aligned}
\text{delay ratio} &= \frac{0.72 / 0.80}{0.676} \\[4pt]
&= \frac{0.90}{0.676} = \res{1.33}
\end{aligned}
$$

33 % slower. With the more modern power of 1.3:

$$
\begin{aligned}
0.37 / 0.45 &= 0.822 \\
0.822^{1.3} &\approx 0.775 \\
0.90 / 0.775 &\approx \res{1.16}
\end{aligned}
$$

16 % slower. The exact law matters for the size. Both say the same thing: near the threshold, a small voltage loss costs a lot of speed.

## Official term or teaching label?

- **Common:** MOSFET, gate, source, drain, body or bulk, channel, overdrive, cut-off, linear or triode region, saturation.
- **Notation:** $V_{\text{TH}}$ and $V_{\text{T}}$ are also used for the threshold. In some texts, $V_{\text{T}}$ means the "thermal voltage", which is about 26 mV at room temperature. Check.
- **Simplified:** the square law, one $V_{\text{t}}$, and a flat transistor. The gate is no longer always metal on oxide, but the name stayed.

## Silicon validation case

*This case is invented.*

**Symptom.** An output pin should pull a line down to 0 V. An LED and a resistor on the line deliver 4 mA. The measured low level is 0.12 V at 25 °C, and 0.17 V at 105 °C. The limit is 0.20 V. Is something wrong?

**Explain.** The NMOS is on, and $V_{\text{DS}}$ is small. It works in the linear region, like a resistor:

$$
\begin{aligned}
\text{cold:}\quad \frac{0.12\ \text{V}}{4\ \text{mA}} &= \res{30\ \text{ohms}} \\[4pt]
\text{hot:}\quad \frac{0.17\ \text{V}}{4\ \text{mA}} &= \res{42.5\ \text{ohms}}
\end{aligned}
$$

The resistance rises by 42 %. Mobility falls with temperature (chapter 10), so a rise is expected.

**Questions before we say "pass".** Is 4 mA the largest current that the product will use? What was the supply voltage? At the lowest allowed supply, the overdrive is smaller and the resistance higher. If it rises by another 20 %:

$$
\begin{aligned}
42.5 \times 1.2 \times 4\ \text{mA} &= 51\ \text{ohms} \times 4\ \text{mA} \\
&= \res{0.204\ \text{V}}
\end{aligned}
$$

This is above the limit.

**Statement.** "Passes at nominal supply, with 30 mV of margin when hot. The case hot, low supply and slow NMOS has not been measured, and a simple estimate puts it slightly above the limit. This is the next measurement."

## What software sees

- **Drive strength** settings usually switch more parallel transistors on. Twice the width, twice the current, half the resistance.
- Pins have a current limit. Firmware that sets several strong outputs at once can exceed the limit of the whole chip, even if each pin is allowed.
- A lower core voltage saves power, but the frequency must follow (chapter 30).

## Check yourself

<div class="quiz">

**1.** Why does almost no current flow from source to drain when the gate is at 0 V?

- [ ] The silicon between them is an insulator
- [ ] There is no channel, and one of the two junctions is in reverse
- [ ] The gate oxide stops the current

<details><summary>Answer</summary>

- [ ] It is doped and conducts. The junctions block.
- [x] Only a very small leakage remains.
- [ ] The oxide lies between gate and channel, not between source and drain.

</details>

</div>

<div class="quiz">

**2.** An NMOS has $V_{\text{t}}$ = 0.4 V, $V_{\text{GS}}$ = 0.9 V, $V_{\text{DS}}$ = 0.1 V. Which region?

- [ ] Cutoff
- [ ] Saturation
- [ ] Linear

<details><summary>Answer</summary>

- [ ] $V_{\text{GS}}$ is above $V_{\text{t}}$.
- [ ] This needs $V_{\text{DS}}$ of at least 0.5 V.
- [x] The overdrive is 0.5 V, and $V_{\text{DS}}$ is much smaller.

</details>

</div>

<div class="quiz">

**3.** What happens to the delay of a gate if its load capacitance doubles?

- [ ] It roughly doubles
- [ ] It stays the same
- [ ] It roughly halves

<details><summary>Answer</summary>

- [x] Twice the charge must be moved with the same current.
- [ ] The current is the same, but there is more to fill.
- [ ] More capacitance never makes an edge faster.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the curves.** Use the figure ($V_{\text{t}}$ = 0.4 V). For $V_{\text{GS}}$ = 1.2 V, at about which $V_{\text{DS}}$ does saturation begin? What is the current ratio in saturation between $V_{\text{GS}}$ = 1.2 V and 0.8 V in the figure?

- [ ] 1.2 V, ratio 1.5
- [ ] 0.8 V, ratio 2
- [ ] 0.8 V, ratio 4
- [ ] 0.4 V, ratio 4

<details><summary>Solution</summary>

- [ ] Saturation begins at the overdrive, $V_{\text{GS}} - V_{\text{t}}$, and the current follows its square.
- [ ] The overdrive doubles, but the current grows with its square.
- [x] 1.2 - 0.4 = 0.8 V, and 160 µA against 40 µA.
- [ ] This is where saturation begins for $V_{\text{GS}}$ = 0.8 V.

Saturation begins at $V_{\text{DS}}$ = $V_{\text{GS}} - V_{\text{t}}$ = 1.2 - 0.4 = **0.8 V**.

The square law gives $0.8^2 / 0.4^2 = 0.64 / 0.16$ = **4**. The figure shows 160 µA and 40 µA.

</details>

</div>

<div class="quiz">

**2. Calculate.** A gate drives 2 fF (femtofarad, $10^{-15}$ farad) through 0.75 V with an average current of 50 µA. Find the time. Then the wire becomes longer, and the load is 5 fF.

- [ ] 40 ps, then 100 ps
- [ ] 30 ps, then 75 ps
- [ ] 30 ps, then 30 ps
- [ ] 30 ps, then 12 ps

<details><summary>Solution</summary>

- [ ] This leaves out the voltage: charge is $C \times V$.
- [x] 1.5 fC and 3.75 fC, moved with 50 µA.
- [ ] The larger load needs more charge at the same current.
- [ ] A larger load takes longer, not shorter.

$$
\begin{aligned}
\text{charge} &= 2\ \text{fF} \times 0.75\ \text{V} \\
&= 1.5\ \text{fC} \\[4pt]
\text{time} &= \frac{1.5\ \text{fC}}{50\ \text{µA}} \\[4pt]
&= 0.03\ \text{ns} = \res{30\ \text{ps}}
\end{aligned}
$$

With 5 fF, the charge is 3.75 fC:

$$
\text{time} = \frac{3.75\ \text{fC}}{50\ \text{µA}} = \res{75\ \text{ps}}
$$

The time grows with the load, 2.5 times.

</details>

</div>

**3. Diagnose.** Two chips drive the same load. Chip X is slower only when the output rises. Chip Y is slower for both edges. Give a possible transistor-level explanation for each, and one non-transistor explanation for Y.

<details><summary>Solution</summary>

**X:** the PMOS is weaker: slow process for PMOS, as in the FS direction (chapter 17).

**Y:** both types are weaker, as in the SS direction. A non-transistor explanation is a lower supply voltage at this chip. Swap the chips or measure the voltage at the pin before you blame the process.

</details>
