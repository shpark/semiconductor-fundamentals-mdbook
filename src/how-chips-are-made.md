# How a chip is made

**Question:** how do billions of transistors get onto a piece of silicon, and where can it go wrong?

## Printing, not assembling

Nobody places transistors one by one. A **wafer**, a thin round slice of silicon, commonly 300 mm wide, is covered and printed layer by layer. All chips on it grow at the same time. One chip on the wafer is a **die**.

The most important loop is called **lithography**:

1. Cover the wafer with a thin film, and then with a light-sensitive layer, the *resist*.
2. Shine light through a **mask**, a plate with the pattern.
3. Develop the resist, so that it remains only in some places.
4. **Etch** away the film where it is not covered, or shoot doping atoms into the open places (*ion implantation*).
5. Remove the resist, clean, and go on with the next layer.

A modern chip repeats this many dozens of times, over weeks to months.

{{#include figures/wafer-to-part.html}}

## Two halves

- **Front end of line (FEOL):** the transistors in the silicon.
- **Back end of line (BEOL):** the metal wires above them, in ten or more levels. Lower levels are thin and short. Upper levels are thick and carry power and clocks. Vertical connections between levels are **vias**.

(These words have a second use: "front-end" and "back-end" *manufacturing* often mean making the wafer, and packaging and testing it.)

The two halves vary independently. A chip can have fast transistors *and* slow wires. Timing is therefore also checked at different **wire corners**, usually for high and low resistance and capacitance.

## From flat to fin

For decades, the transistor was flat (**planar**): the gate lay on top of the channel. When transistors became very short, the drain began to influence the channel as much as the gate did. The switch no longer closed well.

The answer was to surround the channel:

- **FinFET:** the channel stands up as a thin wall, a *fin*. The gate covers three sides.
- **Gate-all-around, also nanosheet:** the channel is a stack of thin sheets, and the gate surrounds each one.

More control means less leakage and a lower useful voltage. A practical consequence: the width of a FinFET cannot be chosen freely. It has a whole number of fins: 1, 2, 3 or more. Strength comes in steps.

**About names such as "5 nm".** Today a **node name** is a name for a generation of technology. No single dimension of the transistor has to be 5 nm. Two companies' processes with the same number are not equal.

## Test, cut, package, test

After the last layer:

1. Test structures between the dies are measured (chapter 18).
2. **Wafer test** (or *wafer sort*, *probe*): thin needles touch each die, and an automatic tester runs short tests. Bad dies are marked in a map.
3. The wafer is cut (*dicing*).
4. Good dies are put into **packages**, which connect the tiny contacts to pins or solder balls and protect the die.
5. **Final test**: packaged parts are tested again, often hot and cold.
6. Some parts go through burn-in (chapter 40), and samples go to qualification.

Chapter 39 explains bins and yield.

A chip version has a **stepping** or revision name, such as A0, A1 or B0. A change of only the metal layers is called a *metal spin*. It is faster and cheaper than changing all layers. The exact numbering is a company choice.

## Worked example: how many dies and how many good ones?

*Illustrative numbers.* A die is 10 mm x 10 mm. The wafer has a diameter of 300 mm.

$$
\begin{aligned}
\text{wafer area} &= 3.14 \times 150 \times 150 \\
&= 70{,}650\ \text{mm}^2 \\[4pt]
\text{positions} &= \frac{70{,}650}{100} \approx \res{706}
\end{aligned}
$$

But dies are square and the wafer is round, so many at the edge are not complete. Suppose that 640 are complete.

Small particles make defects. Assume 0.1 defects per cm² that destroy a die. One die has an area of 1 cm², so there are on average 0.1 fatal defects in each die. The simplest model, the *Poisson* model, says that the part without any defect is

$$
\text{yield} = \frac{1}{2.718^{m}}
$$

where $m$ is the average number of fatal defects in each die. Here $m = 0.1$:

$$
\begin{aligned}
\text{yield} &= \frac{1}{2.718^{0.1}} \approx \res{0.905} \\[4pt]
\text{good dies} &= 640 \times 0.905 \approx \res{579}
\end{aligned}
$$

Now a die with four times the area: 0.4 defects on average, and a yield of $1 / 2.718^{0.4} = 0.67$. A big die loses twice: fewer positions, and a smaller share of good ones.

(The constant 2.718 is $e$. Real defects come in groups, so companies use other formulas too.)

## Defect or variation?

This difference guides every diagnosis:

| | Defect | Variation |
|---|---|---|
| What | Something is broken: an open wire, a short, a particle | Everything is present but a little different |
| Who | One place in one die | All transistors a little |
| Typical sign | Fails at any speed, or behaves strangely | Slow part: passes when slower or at higher voltage. Fast part with a hold problem: a slower clock does not help, but lower voltage often does |
| Repair | Reject the die, or use spare parts | Margin, calibration, sorting |

The border is not sharp. A thin, almost open via has a high resistance. It works slowly and fails only at speed. Such a **resistive defect** looks like a slow corner, but in *one* path only.

## Official term or teaching label?

- **Common:** wafer, die, mask, lithography, etch, FEOL, BEOL, via, planar, FinFET, gate-all-around, wafer sort, final test, stepping.
- **Marketing or company names:** node names, step names, test names.
- **Teaching assumptions:** the simple yield formula and all numbers.

## Silicon validation case

*This case is invented.*

**Symptom.** One chip of 30 fails a memory test at 1.5 GHz. It passes at 0.5 GHz. A colleague says: "Slow chip. SS."

**Look at the scope of the failure.** The speed monitors of this chip read 101 % of typical. All other tests pass at 1.7 GHz. The failure is always in the same address range, one block of the memory.

A slow *process* would slow down everything. Here one place is slow in a normal chip. A resistive defect in this block is more plausible.

**Next measurements.** Does the failing address stay the same over voltage and temperature? What is the lowest speed at which it fails? Compare: a neighbouring, equal block in the same chip. Then give the location to the failure analysis team, who can cut and look.

**What would change your mind?** If a second and a third chip fail at the *same* address, a random defect becomes unlikely. Then look for a design weakness or a systematic process problem at this place.

## What software sees

- An **ID register** with the stepping. Workarounds should depend on it. A workaround for A0 may harm B0.
- **Repair data:** many memories have spare rows. Production test stores which rows are replaced. Firmware may have to load this before the memory is used.
- Chips of one stepping are not all equal. Variation remains.

## Check yourself

<div class="quiz">

**1.** Why can transistors be fast while wires are slow in the same chip?

- [ ] They are made in different steps with independent errors
- [ ] Fast transistors load the wires more
- [ ] They are measured at different voltages

<details><summary>Answer</summary>

- [x] FEOL makes the transistors, BEOL the wires.
- [ ] The wire itself is slow here, whatever drives it.
- [ ] The difference is real, not a matter of measurement.

</details>

</div>

<div class="quiz">

**2.** What does "5 nm" tell you?

- [ ] The length of a gate
- [ ] The width of the thinnest wire
- [ ] The name of a generation

<details><summary>Answer</summary>

- [ ] Real gates have other lengths.
- [ ] No single dimension has this size.
- [x] It is not a measured length.

</details>

</div>

<div class="quiz">

**3.** One path in one chip is much slower than expected, and the monitors of this chip are typical. What is more plausible?

- [ ] A slow process
- [ ] A defect
- [ ] An error in the model

<details><summary>Answer</summary>

- [ ] The monitors would be slow too.
- [x] For example a via with high resistance. Local variation is possible if the difference is small.
- [ ] Then the same path would be slow in all chips.

</details>

</div>

## Exercises

<div class="quiz all">

**1. Read the figure.** A die is tested for the first time as a complete circuit at wafer test. Which faults can wafer test not find, but final test can? Select all that are true.

- [ ] A crack from cutting
- [ ] A short between two wires on the die
- [ ] A bad connection between die and package

<details><summary>Solution</summary>

- [x] The wafer is cut after the wafer test.
- [ ] It exists already on the wafer.
- [x] The connection is made later.

At **wafer test**. It cannot find damage that happens later: a crack from cutting, or a bad connection between die and package.

</details>

</div>

<div class="quiz">

**2. Calculate.** Use the simple yield formula with 0.1 defects per cm². Compare one die of 2 cm² with two dies of 1 cm² each that are tested before they are combined in one package. Which share of the silicon area is good? Use $1 / 2.718^{0.2} = 0.819$.

- [ ] The same: 81.9 % for both
- [ ] 81.9 % for the large die, 90.5 % for the small ones
- [ ] 90.5 % for the large die, 81.9 % for the small ones

<details><summary>Solution</summary>

- [ ] A defect in one small die leaves the other one usable.
- [x] The bad small dies are removed before they are combined.
- [ ] The larger die has more area in which a defect can fall.

One large die: **81.9 %** of the area is good. Small dies: **90.5 %**, if bad ones are removed by the wafer test. The small dies win here in silicon area. But joining them costs area and work, and the joining step can fail too.

</details>

</div>

**3. Diagnose.** Wafer test gives 90 % good dies. In final test 6 % of the packaged parts fail, mostly at cold and with an open pin. What do you suspect, and which evidence do you need?

<details><summary>Solution</summary>

The dies passed on the wafer, so suspect a step after it: packaging, or the test contact. "Open" and "cold" fit a mechanical connection that shrinks when cooled.

Evidence: test the parts again in another socket, to exclude the contact. Compare packaging lots. Check whether it is always the same pin or the same corner of the package. X-ray pictures or a cut through the connection can confirm it.

</details>
