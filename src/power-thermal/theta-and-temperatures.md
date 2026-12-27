# Junction, case, ambient and the thetas

**Question:** a data sheet says "theta-JA = 40 K/W". Can we use this number to calculate the temperature of the chip in our product?

## Three temperatures

"The chip is at 80 degrees" is incomplete. Where?

- **Junction temperature, TJ**: the temperature of the transistors. The name comes from the PN junctions inside them, the borders between two kinds of silicon. It decides speed, leakage and lifetime. A die has many junctions with different temperatures. Usually the *hottest* one is meant, but a sensor shows the temperature at *its own* place.
- **Case temperature, TC**: the temperature on the surface of the package, at a point that the document defines. Often this is the centre of the top.
- **Ambient temperature, TA**: the temperature of the air around, again at a defined point. It is not simply "the room". Inside a closed box, the air may be 20 K warmer.

The package also has a **board temperature, TB**, near its edge.

<figure class="diagram" style="--min:534px">
<svg class="dia" viewBox="52 45 597 230" style="max-width:597px" role="img" aria-labelledby="tt-pkg-t tt-pkg-d" xmlns="http://www.w3.org/2000/svg">
<title id="tt-pkg-t">Where the temperatures are defined on a package without a heat sink</title>
<desc id="tt-pkg-d">Side view of a board with a package on it. A die is inside the package. TJ is at the die, TC is at the centre of the package top, TB is on the board next to the package, and TA is in the air away from the package. An upward arrow from the die through the package top marks 20 percent of the heat. A downward arrow from the die into the board marks 80 percent.</desc>
<rect class="changing" x="60" y="220" width="580" height="22"/>
<rect class="wave" x="230" y="130" width="240" height="74"/>
<rect class="changing" x="300" y="164" width="100" height="18"/>
<path class="wave" fill="none" d="M 250 204 L 250 220"/>
<path class="wave" fill="none" d="M 290 204 L 290 220"/>
<path class="wave" fill="none" d="M 330 204 L 330 220"/>
<path class="wave" fill="none" d="M 370 204 L 370 220"/>
<path class="wave" fill="none" d="M 410 204 L 410 220"/>
<path class="wave" fill="none" d="M 450 204 L 450 220"/>
<circle class="dot" cx="350" cy="164" r="4"/>
<text x="360" y="152" text-anchor="start">T<tspan class="sub" dy="4">J</tspan></text>
<circle class="dot" cx="350" cy="130" r="4"/>
<text x="360" y="120" text-anchor="start">T<tspan class="sub" dy="4">C</tspan></text>
<circle class="dot" cx="500" cy="220" r="4"/>
<text x="510" y="206" text-anchor="start">T<tspan class="sub" dy="4">B</tspan></text>
<circle class="dot" cx="600" cy="60" r="4"/>
<text x="612" y="65" text-anchor="start">T<tspan class="sub" dy="4">A</tspan></text>
<text x="80" y="236" text-anchor="start">board</text>
<text x="240" y="150" text-anchor="start">package</text>
<path class="wave" fill="none" d="M 320 164 L 320 76"/>
<path class="dot" d="M320 70 L323.8 79 L316.2 79 Z"/>
<path class="wave" fill="none" d="M 350 182 L 350 225"/>
<path class="dot" d="M350 231 L346.2 222 L353.8 222 Z"/>
<text x="310" y="80" text-anchor="end">20 % of the heat</text>
<text x="350" y="262" text-anchor="middle">80 % of the heat, into the board</text>
</svg>
<figcaption>A small package without a heat sink. In this invented example most of the heat goes down into the board, and only little passes the point where TC is measured.</figcaption>
</figure>

## Theta: resistance under test conditions

**Theta** ($\theta$) is the usual letter for thermal resistance between two named points. In formulas, we write theta-JA as $\theta_{\text{JA}}$ and TJ as $T_{\text{J}}$. $P$ is the total power of the chip.

$$
\theta_{\text{JA}} = \frac{T_{\text{J}} - T_{\text{A}}}{P}
$$

The next formula is right only if (almost) all heat leaves through the case:

$$
\theta_{\text{JC}} = \frac{T_{\text{J}} - T_{\text{C}}}{P}
$$

These numbers come from a test, and the test is part of the number.

**Theta-JA** contains the package, but also the *board* and the *air*. For a small package, the board does most of the cooling. The same chip can have 40 K/W on a board with solid copper layers and 80 K/W on a board with thin wires. Standard tests therefore define the board, the still air and its box. Values with moving air must name the air speed.

**Theta-JC** is measured with the case pressed to a cold metal plate, so that the heat has only this way out. It describes the package itself, and it is useful with a heat sink:

$$
\theta_{\text{JA}} = \theta_{\text{JC}} + \theta_{\text{CS}} + \theta_{\text{SA}}
$$

The three parts are the package (theta-JC), the contact (theta-CS) and the way from the sink to the air (theta-SA).

Some packages have two values, for the top and for the bottom of the case.

## Two common mistakes

**Mistake 1: use theta-JA for your own product.** The value was measured on another board, in other air, usually without neighbours that heat. It is good for *comparing packages* that were tested in the same way. For your product, it is at best a first guess. Measure on your board or simulate it.

**Mistake 2: use theta-JC without a heat sink.** You measure the top of the package and add $\theta_{\text{JC}} \times P$. But in the figure only 20 % of the heat passes the top. The difference from TJ to TC is much smaller than the formula says.

For this situation there is another number, **psi-JT** (Greek letter psi, $\psi$):

$$
T_{\text{J}} = T_{\text{C,top}} + \psi_{\text{JT}} \times P
$$

$P$ is again the total power.

It looks like a resistance, but it is not one, because $P$ is not the heat that flows through the top. It is a *characterization parameter*: a practical number from a test in which the heat was free to choose its way. It also depends on the board and the air flow, sometimes by a large factor. But it is a small number, so the error in degrees usually stays small. Use the value for conditions like yours.

## Worked example: three answers, one chip

A small chip uses 2 W. Its data sheet gives theta-JA 40 K/W, theta-JC 10 K/W and psi-JT 2 K/W. On *our* board, the air is at 25 °C, and a sensor on the top of the package shows 80 °C. All values are invented.

| Number used | Start from | TJ |
|---|---|---|
| $\theta_{\text{JA}}$ | air, 25 °C | 25 + 2 x 40<br>= **105 °C** |
| $\theta_{\text{JC}}$ | top, 80 °C | 80 + 2 x 10<br>= **100 °C** |
| $\psi_{\text{JT}}$ | top, 80 °C | 80 + 2 x 2<br>= **84 °C** |

Which one is best here? There is no heat sink, and we measured the top. **84 °C** has the best basis. The theta-JC result adds a difference that would exist only if all 2 W went through the top. The theta-JA result describes the test board and not ours.

We can now find the value for *our* system: (84 - 25) / 2 = 29.5 K/W. This is better than the data sheet, for example because our board has more copper. It is valid only for this board, position and air. We call it "theta-JA of our system" and write down the conditions. An on-chip sensor, if there is one, should confirm the 84 °C.

## Limits with names

- **Maximum junction temperature** in the operating conditions: up to here, the maker promises the function.
- **Absolute maximum**: beyond this, permanent damage is possible. It is no operating point.
- **Ambient or case range**: "0 to 70 °C" on a label may refer to TA, TC or TJ. The grade says which.

## Official term or teaching label?

- **Common in industry:** TJ, TC, TA, TB; theta-JA, theta-JC, theta-JB; psi-JT, psi-JB. Theta-JA is also written $R_{\theta\text{JA}}$ or $\Theta_{\text{JA}}$.
- **Differs:** the exact point of TC and TA, the board of the test, and "top" or "bottom" of the case.
- **Our own use:** "theta-JA of our system" is a *teaching label* for the measured value in one product. Some companies call it an *effective* theta-JA. The 20 % and 80 % in the figure are assumptions. They fit the worked example: 20 % of the heat through a theta-JC of 10 K/W gives the same difference as a psi-JT of 2 K/W.

## Silicon validation case

*This case is invented.*

**Symptom.** Two teams test the same chip at 2 W and "25 °C ambient". Team A reports TJ = 84 °C, team B 103 °C. Both read the on-chip sensor.

**Competing explanations.**

| Explanation | It predicts |
|---|---|
| The sensors differ from chip to chip | The difference follows the *chip* when teams exchange parts |
| Another board or other air flow | The difference stays with the *team* |
| Different power | Different current at the same voltage |

**Next measurement.** Exchange the chips. The difference stays with the team. The currents agree within 1 %. Then compare the set-ups. Team A's board has solid copper planes, and an air conditioner blows across the table. Team B uses a small adapter board inside a closed box, and measures TA *outside* the box.

**Repair.** TA is now defined as the air 5 cm to the side of the package. Team B's local air is 36 °C. Theta is then (103 - 36) / 2 = 33.5 K/W against 29.5 K/W for team A. The small rest fits the difference between the boards.

**Lesson.** No chip was bad. "25 °C ambient" had two meanings.

## What software sees

- **Which temperature is in the register?** It may be one sensor, the maximum of several, or an estimate of the hottest place with a correction. Read the description.
- **Relative values.** Some chips report the *distance to the limit* instead of a temperature. Zero then means "at the limit", not "freezing".
- **A "case" sensor on the board** is slower and cooler than the junction. Do not use it alone to protect the chip from fast events.

## Check yourself

<div class="quiz all">

**1.** What changes theta-JA without any change of the chip? Select all that are true.

- [ ] The copper in the board
- [ ] The power of the chip, doubled
- [ ] The air speed

<details><summary>Answer</summary>

- [x] It spreads the heat.
- [ ] The temperature rise doubles too, so the ratio hardly changes.
- [x] Moving air takes more heat away.

</details>

</div>

<div class="quiz">

**2.** When is theta-JC the right number?

- [ ] For a small package without a heat sink
- [ ] Always, because it is printed on the data sheet
- [ ] When almost all heat leaves through that side of the case

<details><summary>Answer</summary>

- [ ] There, much of the heat goes into the board.
- [ ] It is valid only for its own condition.
- [x] As with a good heat sink on it.

</details>

</div>

<div class="quiz">

**3.** Why is psi-JT not a real thermal resistance?

- [ ] It divides by the total power
- [ ] It has another unit
- [ ] It is measured without power

<details><summary>Answer</summary>

- [x] Only a part of the heat flows from the junction to the top.
- [ ] The unit is the same: K/W.
- [ ] Without power there is no difference to measure.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** A large heat sink is now pressed on the top of the package. How does the share of heat through the top change? Which of the two numbers, theta-JC or psi-JT, becomes the better one?

- [ ] The share falls; psi-JT
- [ ] The share grows; psi-JT
- [ ] The share grows; theta-JC

<details><summary>Solution</summary>

- [ ] The way up now has a lower resistance, so more heat takes it.
- [ ] The value of the data sheet was measured without the sink.
- [x] Its condition is now nearly true.

The way up now has a much lower resistance, so most of the heat goes through the top. **Theta-JC** becomes the better number, because its condition is nearly true. The psi-JT from the data sheet was measured without the sink, and it no longer fits.

</details>

</div>

<div class="quiz">

**2. Calculate.** The example chip has TJ limit 105 °C and a total resistance of 2.5 K/W, measured in our system. The air in the box can reach 45 °C. What is the highest steady power? And with a reserve of 10 K?

- [ ] 42 W, and 38 W
- [ ] 24 W, and 20 W
- [ ] 24 W, and 28 W

<details><summary>Solution</summary>

- [ ] The air is at 45 °C, so only 60 K are left.
- [x] 60 and 50 K, divided by 2.5 K/W. This is the total, with leakage.
- [ ] A reserve lowers the allowed power.

$$
\begin{blocks}
\text{no reserve} &= (\term{105}{TJ limit} - \term{45}{air}) / 2.5 = 60 / 2.5 = \res{24\ \text{W}} \\
\text{with 10 K} &= (\term{105}{TJ limit} - \key{10}{reserve} - \term{45}{air}) / 2.5 = 50 / 2.5 = \res{20\ \text{W}}
\end{blocks}
$$

The power is the total, including leakage at the high temperature. The example chip uses 16 W for switching and 4 W of leakage at 75 °C. If the leakage doubles every 25 °C, it is about 7 W at 95 °C. Then only 13 W remain for switching. For the same workload, this needs a clock that is about 19 % lower, or a lower voltage if the timing allows it.

</details>

</div>

<div class="quiz">

**3. Decide.** Package X has theta-JA 32 K/W "on a 4-layer board, still air". Package Y has theta-JA 25 K/W "at 2 m/s air speed". Your product has no fan. A colleague chooses Y, because 25 is less than 32. What do you say?

- [ ] Y is better, by 7 K/W
- [ ] X is better, because it was measured in still air
- [ ] Open until you have the value of Y in still air

<details><summary>Solution</summary>

- [ ] Moving air lowers theta-JA, and this product has none.
- [ ] The right condition does not make its value lower than that of Y.
- [x] Or until both are measured on your board.

The numbers cannot be compared, because the conditions are different. Moving air lowers theta-JA. In still air, Y may be better or worse than X.

Ask for the still-air value of Y on the same type of board. If there is none, ask for a thermal model of both packages or measure both on your board. Until then the choice is open.

</details>

</div>
