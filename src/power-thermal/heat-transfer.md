# How heat leaves a chip

**Question:** a chip turns 20 W into heat, every second. Where does this heat go, and what decides how hot the chip becomes?

## Heat needs a temperature difference

Almost all electrical power that enters a chip becomes heat. (A very small part leaves as signals.) If the heat could not get out, the chip would become hotter and hotter.

Heat flows from hot to cold. The larger the temperature difference, the more heat flows. So the chip warms up until it is hot enough to push out exactly as much heat as it produces. This balance is called the **steady state**.

For many heat paths, the flow is proportional to the difference. Then one number is enough, the **thermal resistance**:

$$
\begin{aligned}
&\text{temperature difference} \\
&\quad = \text{heat flow} \times \text{thermal resistance}
\end{aligned}
$$

For example:

$$
10\ \text{K} = 20\ \text{W} \times 0.5\ \text{K/W}
$$

It says how many degrees are needed for each watt. **K** means kelvin. A difference of 1 K is the same as a difference of 1 °C. Only the zero point is different: 0 °C is 273.15 K.

This has the same form as Ohm's law, voltage = current x resistance. Temperature difference takes the place of voltage, and heat flow the place of current. Resistances in one line are added.

## Three ways out

**Conduction** is heat flow through a material, or from one body to another that touches it. For a flat layer, the thermal resistance $R$ is:

$$
R = \frac{\text{thickness}}{\text{conductivity} \times \text{area}}
$$

**Thermal conductivity**, $k$, belongs to the material. Rounded values, in W per metre and kelvin: copper 400, silicon about 120 at chip temperatures, thermal paste 1 to 10, still air 0.03. Air is thousands of times worse than metal. This explains why a gap as thin as a hair matters. A **thermal interface material (TIM)**, such as paste or a pad, fills the gap. It is not a good conductor. It is only much better than air.

**Convection** is heat flow from a surface into a moving liquid or gas:

$$
R = \frac{1}{h \times \text{area}}
$$

The value $h$ says how well the surface gives heat to the air. Hot air rises by itself, which is **natural convection**, with $h$ around 5 W per square metre and kelvin. A fan gives **forced convection**, with $h$ of perhaps 20 to 100. A **heat sink** with fins makes the area larger. That is all it does: it does not destroy heat.

**Radiation** is heat sent out as infrared light. It needs no air. It grows with the *fourth power* of the absolute temperature, in kelvin:

$$
\begin{aligned}
P &= \text{emissivity} \times 5.67 \times 10^{-8} \times \text{area} \\
&\quad \times \left(T_{\text{surface}}^4 - T_{\text{surroundings}}^4\right)
\end{aligned}
$$

Here $P$ is the heat flow in watts, and the area is in m².

**Emissivity** is a number from 0 to 1. It says how well a surface radiates. Matt black paint has about 0.9, and shiny metal can be below 0.1. We will meet it again when we use an infrared camera.

### Is radiation important?

Take a surface of 0.01 m² (10 cm x 10 cm) at 75 °C in a room at 25 °C. These are 348 K and 298 K.

| Way | Calculation | Heat flow |
|---|---|---:|
| Radiation, matt black (0.9) | formula above | about 3.5 W |
| Radiation, shiny (0.05) | formula above | about 0.2 W |
| Natural convection ($h = 5$) | $5 \times 0.01 \times 50$ | 2.5 W |
| Forced convection ($h = 50$) | $50 \times 0.01 \times 50$ | 25 W |

Without a fan, radiation from a surface with high emissivity is as important as the air. From shiny metal it is small. With a strong fan, it can be neglected. Fins do not help it much, because they mostly shine on each other.

## Worked example: the layers of the example chip

The die is 10 mm x 10 mm, so its area is 0.0001 m². All values are illustrative.

| Step | Calculation | $R$ in K/W | Difference at 20 W |
|---|---|---|---|
| Silicon, 0.7 mm | 0.0007 / (120 x 0.0001) | 0.058 | 1.2 K |
| Paste, 0.05 mm, $k = 4$ | 0.00005 / (4 x 0.0001) | 0.125 | 2.5 K |
| Copper, 3 mm | 0.003 / (400 x 0.0001) | 0.075 | 1.5 K |
| Spreading into a wide sink | given | 0.24 | 4.8 K |
| Fins to air, 0.025 m², $h = 20$ | 1 / (20 x 0.025) | 2.0 | 40 K |

Resistances in one line are added. With 20 W, and air of 25 °C:

$$
\begin{blocks}
\text{sum} &= \term{0.058}{silicon} + \term{0.125}{paste} + \term{0.075}{copper} + \term{0.24}{spreading} + \key{2.0}{fins to air} \approx \res{2.5\ \text{K/W}} \\
\text{hot side} &= \term{25}{air} + \term{20 \times 2.5}{rise} = 25 + 50 = \res{75\ \text{°C}}
\end{blocks}
$$

**Spreading resistance** appears where heat goes from a small area into a large one. The outer parts of the sink are far away, so they help less. The simple formula for a flat layer does not work here. Engineers use longer approximate formulas, a simulation or a measurement.

<figure class="diagram" style="--min:541px">
<svg class="dia" viewBox="42 22 605 207" style="max-width:605px" role="img" aria-labelledby="ht-stack-t ht-stack-d" xmlns="http://www.w3.org/2000/svg">
<title id="ht-stack-t">Temperature along the heat path of the example chip</title>
<desc id="ht-stack-d">Three points joined by two resistances. Junction at 75 degrees, then 0.5 kelvin per watt, then the heat sink at 65 degrees, then 2.0 kelvin per watt, then the air at 25 degrees. A bar below shows that 10 of the 50 kelvin are inside, and 40 are between the sink and the air.</desc>
<circle class="dot" cx="80" cy="80" r="4"/>
<text class="name" x="80" y="42" text-anchor="middle">Junction</text>
<text x="80" y="61" text-anchor="middle">75 °C</text>
<circle class="dot" cx="330" cy="80" r="4"/>
<text class="name" x="330" y="42" text-anchor="middle">Heat sink</text>
<text x="330" y="61" text-anchor="middle">65 °C</text>
<circle class="dot" cx="620" cy="80" r="4"/>
<text class="name" x="620" y="42" text-anchor="middle">Air</text>
<text x="620" y="61" text-anchor="middle">25 °C</text>
<path class="wave" fill="none" d="M 80 80 L 181 80"/>
<path class="wave" fill="none" d="M 181 80 L 185 72 L 193 88 L 201 72 L 209 88 L 217 72 L 225 88 L 229 80"/>
<path class="wave" fill="none" d="M 229 80 L 330 80"/>
<text x="205" y="110" text-anchor="middle">0.5 K/W</text>
<path class="wave" fill="none" d="M 330 80 L 451 80"/>
<path class="wave" fill="none" d="M 451 80 L 455 72 L 463 88 L 471 72 L 479 88 L 487 72 L 495 88 L 499 80"/>
<path class="wave" fill="none" d="M 499 80 L 620 80"/>
<text x="475" y="110" text-anchor="middle">2.0 K/W</text>
<text x="350" y="138" text-anchor="middle">heat flow 20 W, from left to right</text>
<rect class="changing" x="80" y="160" width="108" height="34"/>
<rect class="wave" x="188" y="160" width="432" height="34"/>
<text x="134" y="182" text-anchor="middle">10 K</text>
<text x="404" y="182" text-anchor="middle">40 K</text>
<text x="350" y="216" text-anchor="middle">share of the total difference of 50 K</text>
</svg>
<figcaption>A thermal circuit. The largest resistance takes the largest part of the temperature difference. Here it is the step from the fins to the air.</figcaption>
</figure>

Where should we improve? A paste that is twice as good saves 1.25 K. A fan with twice the $h$ saves 20 K. **Work on the largest resistance first.**

Now let the fan stop, so that $h$ falls to 5. The last step becomes 8.0 K/W, and the sum about 8.5 K/W. The calculation gives 25 + 8.5 x 20 = 195 °C. The real chip would not reach this. It would first be switched off by its protection. The number means only: *without the fan, there is no safe steady state at 20 W.*

## Official term or teaching label?

- **Common:** conduction, convection, radiation, conductivity, emissivity, thermal resistance, heat sink, TIM, spreading resistance.
- **Differs:** K/W and °C/W are the same unit. Thermal resistance is written $R_{\text{th}}$ or with the Greek letter theta, $\theta$. Two related quantities are different. Thermal *resistivity* is $1/k$ and belongs to a material. *Resistance times area*, for example in K mm²/W, describes a layer or a contact; data sheets of pastes and pads often give it.
- **Assumptions:** all dimensions and the values of $h$. Real $h$ depends on the air speed and on the shape. The heat is assumed to flow only upwards; in reality a part goes into the board.

## Silicon validation case

*This case is invented.*

**Symptom.** After a heat sink was removed and mounted again, the chip runs at 87 °C instead of 75 °C, with the same workload, voltage, clock, fan and air. The power has risen from 20 to 21.6 W, because a hotter chip leaks more.

**Reasoning.** The total resistance is now (87 - 25) / 21.6 = 2.87 K/W instead of 2.5. Which step can grow by 0.37 K/W?

| Explanation | It predicts |
|---|---|
| Fan slower or air path blocked | Heat *sink* clearly hotter than 25 + 2.0 x 21.6 = 68 °C |
| Bad contact, old paste, air bubble | Sink at about 68 °C, larger step from chip to sink |
| Wrong temperature reading | Power and sink as before: 20 W and 65 °C |

**Next measurement.** Temperature of the sink near its base. It is 68 °C, exactly what 21.6 W should give. So the step from the sink to the air is healthy. The step from the chip to the sink is 19 K, although it should be 0.5 x 21.6 = 11 K. The contact is the suspect. The higher power speaks against a wrong reading: the chip is really hotter.

**Result.** The sink is taken off. The paste layer is thick and uneven, with large air bubbles. New paste and evenly tightened screws bring back 75 °C.

## What software sees

- **Fan control is a control of resistance.** The fan changes only the step from sink to air. If the contact is bad, more fan speed helps little.
- **The room is part of the system.** All temperatures move with the air temperature. A log without it is hard to use.
- **Two chips, one air stream.** The second chip gets the warm air of the first. Its "ambient" depends on the neighbour's workload.

## Check yourself

<div class="quiz">

**1.** Why does paste help, although its conductivity is far below that of copper?

- [ ] It cools by drying
- [ ] It replaces air in small gaps
- [ ] It keeps the metals apart

<details><summary>Answer</summary>

- [ ] It conducts. Dry paste is worse.
- [x] Air is a much worse conductor.
- [ ] Contact between the metals would be best.

</details>

</div>

<div class="quiz">

**2.** A fan is added inside a sealed box. What improves?

- [ ] Nothing
- [ ] The whole way to the room
- [ ] Only the step from the chip to the air in the box

<details><summary>Answer</summary>

- [ ] Moving air takes heat from the chip better.
- [ ] The wall of the box is still in the way.
- [x] The heat must still pass through the wall.

</details>

</div>

<div class="quiz">

**3.** Which way of heat transfer works in a vacuum without contact?

- [ ] Conduction
- [ ] Radiation
- [ ] Convection

<details><summary>Answer</summary>

- [ ] It needs contact.
- [x] It needs no material.
- [ ] It needs a gas or a liquid.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** The power rises to 30 W, and nothing else changes. What are the temperatures of the heat sink and the junction?

- [ ] 60 and 75 °C
- [ ] 97.5 and 112.5 °C
- [ ] 85 and 100 °C

<details><summary>Solution</summary>

- [ ] This leaves out the air temperature.
- [ ] The air stays at 25 °C. Only the differences grow with the power.
- [x] 25 + 60, and 15 more.

$$
\begin{blocks}
\text{sink} &= \term{25}{air} + \term{30 \times 2.0}{sink to air} = \res{85\ \text{°C}} \\
\text{junction} &= \term{85}{sink} + \term{30 \times 0.5}{junction to sink} = \res{100\ \text{°C}}
\end{blocks}
$$

Resistances stay, and all differences grow in proportion to the power. (The 30 W must be the *total* power at the new temperature, including the higher leakage.)

</details>

</div>

<div class="quiz">

**2. Calculate.** A pad of 1 mm thickness and $k = 5$ is used instead of the paste, on the same 10 mm x 10 mm area. Find its resistance and the new junction temperature at 20 W.

- [ ] 0.125 K/W, and 75 °C
- [ ] 2.0 K/W, and 115 °C
- [ ] 2.0 K/W, and 112.5 °C

<details><summary>Solution</summary>

- [ ] This is still the paste.
- [ ] The pad replaces the paste, so its 0.125 K/W go away.
- [x] The pad conducts better, but it is 20 times thicker.

$$
\begin{blocks}
\text{pad} &= 0.001 / (5 \times 0.0001) = \res{2.0\ \text{K/W}} \\
\text{new sum} &= \term{2.5}{old sum} - \term{0.125}{paste} + \key{2.0}{pad} = \res{4.375\ \text{K/W}} \\
\text{junction} &= \term{25}{air} + \term{20 \times 4.375}{rise} = \res{112.5\ \text{°C}}
\end{blocks}
$$

The paste had only 0.125 K/W. The pad has a better $k$ than the paste, but it is 20 times thicker. Thickness and conductivity must be looked at together.

</details>

</div>

<div class="quiz">

**3. Decide.** A small device without a fan has a shiny metal case. A designer may either polish it more or paint it matt black. The paint is thin and conducts heat badly. Which one do you choose, and what do you check?

- [ ] Polish, because paint blocks the heat
- [ ] Paint, and check that the surroundings are cooler
- [ ] Paint, and check that the colour is really black

<details><summary>Solution</summary>

- [ ] A thin layer adds only about 0.025 K/W.
- [x] Radiation grows with the emissivity, but next to something hot it brings heat *in*.
- [ ] In the infrared range, white paint can radiate well too.

Choose **matt black paint**. Without a fan, radiation can carry about as much heat as natural convection, and it grows with the emissivity. A thin layer adds very little resistance: 0.05 mm with $k = 0.2$ on 0.01 m² is 0.00005 / (0.2 x 0.01) = 0.025 K/W.

Check that the case can radiate to something cooler. Next to a hot engine or in strong sunlight, a black surface may *receive* heat. In the infrared range, white paint can also have a high emissivity, so the visible colour alone does not decide.

</details>

</div>
