# Silicon and doping

**Question:** copper always conducts and glass never does. How can one material do both, on command?

## Why open the switch now?

Chapters 1 to 9 used the transistor as a switch: on or off. That was enough for logic and timing. But a validation engineer meets questions that a simple switch cannot answer. Why does an "off" chip still use current? Why does heat change the speed? Why are two chips different? For these, we must look inside.

## Current is moving charge

An electron carries a small negative charge. A voltage pushes the charge, and **current** is the charge that passes a point per unit of time: 1 ampere is 1 coulomb per second.

In a metal, some electrons are free. They can move through the whole piece, so metal conducts. In glass, all electrons are held in place, so glass is an **insulator**. Silicon is in between: a **semiconductor**.

## Four hands for four neighbours

A silicon atom has four outer electrons. In a silicon **crystal**, each atom has four neighbours and shares one electron pair with each of them. All outer electrons are now busy. At a temperature of absolute zero, pure silicon would not conduct.

At room temperature, heat shakes the crystal. Now and then an electron breaks free. Two things appear:

- a **free electron**, which can move and carries negative charge;
- a **hole**, the empty place that it left. A neighbour's electron can jump into the hole, and then the hole is at the neighbour. So the hole moves as well. It behaves like a *positive* charge.

A useful picture is a full row of seats with one empty seat. When the people move one by one to the left, the empty seat moves to the right.

But this is rare. Pure silicon at room temperature has about $10^{10}$ free electrons in a cubic centimetre. That sounds like many. The same volume has about $5 \times 10^{22}$ atoms. So only about one atom in $5 \times 10^{12}$ has given one.

## Doping: a few guests change everything

**Doping** means adding a very small amount of another element.

**N-type.** Phosphorus or arsenic has *five* outer electrons. Four are used for the neighbours. The fifth is almost free. Each such atom, called a **donor**, gives one free electron.

**P-type.** Boron has *three* outer electrons. One place in its bonds stays empty: a hole. Each such atom, called an **acceptor**, gives one hole.

{{#include figures/doping-lattice.html}}

| Type | Added element, for example | Main moving charge | The fixed atom left behind is |
|---|---|---|---|
| N | Phosphorus, arsenic | Electrons (negative) | Positive |
| P | Boron | Holes (positive) | Negative |

The last column is easy to forget. **A piece of N-type silicon is not negatively charged.** Every free electron came from an atom that is now positive. In total, the piece is neutral. The fixed charges become important in chapter 11.

The names NMOS and PMOS come from here. In an NMOS transistor electrons carry the current. In a PMOS transistor holes do.

## Electrons are faster than holes

How fast do charges move for a given push? This is called **mobility**. In ordinary silicon, electrons have a mobility that is two to three times higher than that of holes. So a PMOS transistor of the same size has traditionally delivered less current. Designers made it wider to compensate. In modern processes, the silicon is mechanically strained, which helps holes especially, and the difference can be much smaller.

Heat has two effects:

- **Mobility falls** when silicon becomes warmer. The atoms shake more and disturb the moving charges.
- **More electrons break free.** In doped silicon at normal temperatures this hardly changes the main charge, because the doping gives far more. But it increases some small unwanted currents a lot (chapter 11).

## Worked example: how little is needed

*Rounded textbook-size numbers.* Add phosphorus at $5 \times 10^{16}$ atoms per cubic centimetre.

$$
\begin{aligned}
\text{silicon atoms} &= 5 \times 10^{22} \\
\text{phosphorus atoms} &= 5 \times 10^{16} \\[3pt]
\text{ratio} &= \frac{5 \times 10^{22}}{5 \times 10^{16}} = \res{10^6}
\end{aligned}
$$

One guest for one million silicon atoms. And the free electrons?

$$
\begin{aligned}
\text{before} &\approx 10^{10} \\
\text{after} &\approx 5 \times 10^{16} \\[3pt]
\text{factor} &= \frac{5 \times 10^{16}}{10^{10}} = \res{5{,}000{,}000}
\end{aligned}
$$

One atom in a million makes five million times more free electrons. This is why the material can be *controlled* so well, and also why purity matters so much.

**Now make it small.** A transistor's active volume may be 100 nm x 20 nm x 10 nm. (1 cm = $10^7$ nm.)

$$
\begin{aligned}
\text{volume} &= 20{,}000\ \text{nm}^3 \\
1\ \text{cm}^3 &= 10^7 \times 10^7 \times 10^7\ \text{nm}^3 \\
&= 10^{21}\ \text{nm}^3
\end{aligned}
$$

At a doping of $10^{18}$ per cm³:

$$
\text{atoms} = \frac{20{,}000 \times 10^{18}}{10^{21}} = \res{20}
$$

On average 20 atoms. One transistor gets 16 of them and its neighbour 24, by chance. They have different thresholds, although their masks are equal. This is one source of the *random local variation* in chapter 16. Many modern transistors use a channel with almost no doping, which makes this source smaller.

## Official term or teaching label?

- **Common:** N-type, P-type, donor, acceptor, hole, mobility, carrier (a moving electron or hole), majority carrier (the more frequent kind).
- **Notation:** N+ and P+ mean "strongly doped". N- and P- mean "weakly doped". They do not give the sign of a charge.
- **Simplified here:** shared electron pairs and free electrons are a picture. A full description uses energy bands.

## Silicon validation case

*This case is invented.*

**Symptom.** Two neighbouring, equally drawn transistors in a test structure differ by 12 mV in threshold voltage. A repeat on the next die gives -5 mV, then +8 mV, then -14 mV. A colleague wants to report a layout error.

**Think.** A layout error is the same in every die. It would give a difference with the *same sign* and similar size everywhere. The four values are 12, -5, 8 and -14. Their mean is 1 / 4 = 0.25 mV, near zero. The sign changes. This looks like random variation.

**Next measurement.** Measure 100 dies. If the mean stays near zero, the pair is balanced on average, and the spread is random. If the mean moves to, say, +6 mV, there is a systematic part too, and the layout deserves a look.

**What would change your mind?** Also measure one pair ten times. If the *same* pair jumps between -14 and +12, the problem is the measurement, not the silicon.

## What software sees

- Every chip has slightly different analog behaviour. Software compensates with **calibration**: it measures and stores a correction for each chip.
- A calibration value from chip A must not be copied to chip B. The random part is different.
- Temperature changes silicon continuously. A correction found when cold may need an update when warm.

## Check yourself

<div class="quiz">

**1.** What is a hole?

- [ ] A gap in the crystal where an atom is missing
- [ ] An electron that has lost its charge
- [ ] A missing electron in a bond

<details><summary>Answer</summary>

- [ ] All atoms are in place. An electron is missing in a bond.
- [ ] Electrons keep their charge.
- [x] It acts like a moving positive charge.

</details>

</div>

<div class="quiz">

**2.** Is N-type silicon negatively charged?

- [ ] No
- [ ] Yes, it has additional electrons
- [ ] Only when current flows

<details><summary>Answer</summary>

- [x] The positive fixed atoms balance the free electrons.
- [ ] Each donor atom also brings one more positive charge in its nucleus.
- [ ] As many electrons enter as leave.

</details>

</div>

<div class="quiz">

**3.** What happens to mobility when the chip becomes hotter?

- [ ] It rises
- [ ] It falls
- [ ] It stays the same

<details><summary>Answer</summary>

- [ ] Heat does not clear the way. It shakes the atoms.
- [x] Charges are disturbed more often by the shaking atoms.
- [ ] Doping sets the number of charges, not how easily they move.

</details>

</div>

## Exercises

**1. Read the figure.** In the left part, which atom is the donor? Which charge can move, and which cannot?

<details><summary>Solution</summary>

The atom marked P (phosphorus) is the donor. The extra electron can move away. The phosphorus atom stays in the crystal, and it is then positively charged.

</details>

<div class="quiz">

**2. Calculate.** A volume of 50 nm x 20 nm x 10 nm is doped with $3 \times 10^{18}$ atoms per cm³. How many atoms are there on average? For such random counts, sigma ($\sigma$ in formulas) is about the square root of the average. How large is it in percent?

- [ ] 30 atoms, about 5.5 %
- [ ] 300 atoms, about 6 %
- [ ] 30 atoms, about 18 %

<details><summary>Solution</summary>

- [ ] Sigma is about 5.5 *atoms*. Divide by 30 for the percentage.
- [ ] One cm³ is $10^{21}$ nm³, not $10^{20}$.
- [x] $\sqrt{30}$ is about 5.5, and 5.5 / 30 is 18 %.

$$
\begin{aligned}
\text{volume} &= 10{,}000\ \text{nm}^3 \\[3pt]
\text{atoms} &= \frac{10{,}000 \times 3 \times 10^{18}}{10^{21}} = \res{30} \\[3pt]
\sigma &= \sqrt{30} \approx 5.5 \\[3pt]
\text{percent} &= 5.5 / 30 \approx \res{18\ \%}
\end{aligned}
$$

A volume four times as large would have 120 atoms, a sigma of 11 and only 9 %. Larger transistors match better.

</details>

</div>

**3. Diagnose.** A resistor is made of a strip of doped silicon. Its resistance is 100 ohms at 25 °C and 112 ohms at 85 °C. A colleague says: "Heat makes more free electrons, so resistance should fall. The measurement is wrong." What do you answer?

<details><summary>Solution</summary>

In doped silicon at these temperatures, the doping sets the number of moving charges. The few extra electrons from heat hardly matter. What changes is mobility: it falls, so the resistance rises. The direction is plausible. In *pure* silicon, the colleague's argument would be right.

To check the size, measure at a third temperature and return to 25 °C, to see that the first value comes back.

</details>
