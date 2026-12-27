# Measuring temperature

**Question:** the sensor says 70 °C, the thermocouple 58 °C and the infrared camera 32 °C. How hot is the chip?

## Every sensor shows its own temperature

A thermometer never shows "the temperature of the chip". It shows the temperature of its own sensitive part, plus its errors. Good measurement means bringing this part to the temperature you want to know, without disturbing it.

So the three values in the question may all be correct, for three different places and assumptions. Let us look at them one by one.

## On-chip sensors

Many chips contain temperature sensors. A common principle uses a PN junction: at constant current, its voltage falls by roughly 2 mV for each kelvin. A converter turns this into a number. (In practice, circuits often compare two currents, because the difference is easier to predict.)

They measure close to the transistors, and they are fast. Their limits:

- **Place.** A sensor next to a hotspot does not show the hotspot ([hotspots](hotspots-runaway.md)).
- **Differences between chips.** Without correction, sensors from equal chips can differ by several kelvin.
- **Conditions.** Supply noise and the time of the sample can influence the reading.

### Calibration

**Calibration** means comparing a sensor with a better reference. **Trimming** then stores a correction in the chip. One comparison can repair an offset. Two are needed for offset and gain.

**Worked example.** At a known 25.0 °C, the sensor reads 22. At a known 100.0 °C, it reads 93. What is the true temperature when it reads 70? First we need the real change per count:

$$
\begin{aligned}
\text{per count} &= \frac{100 - 25}{93 - 22} = \frac{75}{71} = 1.056\ \text{K} \\[4pt]
\text{true} &= 25 + (70 - 22) \times 1.056 = \res{75.7\ \text{°C}}
\end{aligned}
$$

<figure class="diagram" style="--min:488px">
<svg class="dia" viewBox="24 22 545 316" style="max-width:545px" role="img" aria-labelledby="mt-cal-t mt-cal-d" xmlns="http://www.w3.org/2000/svg">
<title id="mt-cal-t">Two-point calibration of a temperature sensor</title>
<desc id="mt-cal-d">Horizontal axis: true temperature. Vertical axis: sensor reading. A dashed line shows an ideal sensor. The real sensor is a solid line below it, through the calibration points 25 degrees with reading 22, and 100 degrees with reading 93. A guide line goes from reading 70 to the solid line and down to 75.7 degrees.</desc>
<path class="wave" fill="none" d="M 80 30 L 80 280 L 560 280"/>
<path class="axis" fill="none" d="M 130 280 L 130 285"/>
<text class="num" x="130" y="301" text-anchor="middle">25</text>
<path class="axis" fill="none" d="M 383.5 280 L 383.5 285"/>
<text class="num" x="383.5" y="301" text-anchor="middle">75.7</text>
<path class="axis" fill="none" d="M 505 280 L 505 285"/>
<text class="num" x="505" y="301" text-anchor="middle">100</text>
<path class="axis" fill="none" d="M 75 248.8 L 80 248.8"/>
<text class="num" x="70" y="253.8" text-anchor="end">22</text>
<path class="axis" fill="none" d="M 75 124 L 80 124"/>
<text class="num" x="70" y="129" text-anchor="end">70</text>
<path class="axis" fill="none" d="M 75 64.2 L 80 64.2"/>
<text class="num" x="70" y="69.2" text-anchor="end">93</text>
<text x="320" y="325" text-anchor="middle">True temperature (°C)</text>
<text x="43.2" y="155" text-anchor="middle" transform="rotate(-90 43.2 155)">Reading (°C)</text>
<path class="wave second" fill="none" d="M 130 241 L 505 46"/>
<path class="wave" fill="none" d="M 130 248.8 L 505 64.2"/>
<path class="guide" fill="none" d="M 80 124 L 383.5 124 L 383.5 280"/>
<circle class="dot" cx="130" cy="248.8" r="4"/>
<circle class="dot" cx="505" cy="64.2" r="4"/>
<text x="416" y="74" text-anchor="end">ideal sensor</text>
<text x="436" y="122" text-anchor="start">real sensor</text>
</svg>
<figcaption>Dots: the two calibration points. The correction is reliable between them. Outside this range it is only a guess. All values are invented.</figcaption>
</figure>

**The trap: self-heating.** You put the chip in an oven at 100 °C and read the sensor. But the chip is switched on. If it uses 0.5 W and has 4 K/W to the air, its junction is at 102 °C. You then store an error of 2 K in every chip. So calibrate with very little power, for a very short time, or correct the calculated rise.

## Thermocouples

A **thermocouple** is a pair of wires from two different metals, joined at one end. If this joint is hotter than the other end, a small voltage appears, some tens of microvolts per kelvin. The instrument must know the temperature at its *own* end too, and adds it. (This is called cold-junction compensation.)

Thermocouples are cheap and small, and they work over a large range. Typical errors:

- **Bad contact.** The joint measures a mixture of surface and air.
- **The wire is a cooling fin.** It leads heat away from exactly the place you measure. Use thin wire, and let the first centimetres lie along the surface.
- **It disturbs the assembly.** A thermocouple between chip and heat sink creates a gap. It should lie in a small groove.
- **Wrong type setting.** Each pair of metals has a letter, such as K or T. The instrument must be set to the same one.

A thermocouple on the package top measures TC, not TJ.

## Infrared cameras

An infrared (IR) camera needs no contact. It receives heat radiation and calculates a temperature. To do this it must *assume* the **emissivity** of the surface ([how heat leaves a chip](heat-transfer.md)).

A shiny surface radiates little, and it reflects the room like a mirror. Take a polished heat sink at 80 °C with an emissivity of 0.1. The room is at 25 °C. The camera is set to 0.95. In a simple model that adds the radiation of the surface and the reflected radiation of the room, the camera calculates **about 32 °C**.

The picture looks convincing, and it is wrong by almost 50 K. The usual remedy: put matt paint or a tape with known, high emissivity on the surface, and check one point with a contact sensor. A layer on the surface can change the cooling a little, so keep it small.

Three more points:

- Normal glass and many plastics block the usual infrared range. A camera cannot look through a glass window; special windows exist.
- If one image contains different materials, one emissivity setting cannot be right for all of them.
- A small hotspot needs enough pixels. Otherwise the camera shows an average.

## Chambers and other ways to set a temperature

A **thermal chamber** (oven or climate chamber) controls the temperature of its *air*. A **thermal stream** blows heated or cooled air at the chip. A **thermal head** presses a controlled block on the package.

The set value is not the junction temperature:

$$
T_{\text{J}} = \text{chamber air} + P \times \text{resistance}
$$

$$
85\ \text{°C} + 8\ \text{W} \times 2.5\ \text{K/W} = \res{105\ \text{°C}}
$$

The resistance is not that of the laboratory table, because the fan in the chamber moves the air.

Wait until the parts have reached their temperature. This waiting time is called the **soak time**. Air is fast, but a large board is slow. The best sign is a steady reading at the device itself, not a clock.

When you cool below the dew point of the air, water collects on the board. Use dry air or nitrogen, and warm up before opening the door.

## How sure is a measured theta?

We measured TJ = 75 °C ± 2 K, TA = 25 °C ± 1 K and P = 20 W ± 1.2 %.

The difference is 50 K. Its uncertainty is

$$
\sqrt{2^2 + 1^2} = \res{2.2\ \text{K}}
$$

This is 4.5 % of 50 K. The power has 1.2 %. Together:

$$
\sqrt{4.5^2 + 1.2^2} \approx \res{4.6\ \%}
$$

$$
\begin{aligned}
\theta &= \frac{50}{20} = \res{2.5\ \text{K/W}} \\[4pt]
\text{uncertainty} &= 2.5 \times 0.046 \approx \res{0.12\ \text{K/W}}
\end{aligned}
$$

With only 2 W, the difference would be 5 K, and the same 2.2 K would be 45 % of it. **Measure thermal resistance with enough power.**

## Official term or teaching label?

- **Common in industry:** calibration, trimming, cold-junction compensation, emissivity, soak time, thermal stream.
- **Differs:** names for on-chip sensors (thermal diode, thermal sensor, digital temperature sensor), and what "±2 °C" on a sensor covers: the range, the voltage, and how many of the parts.
- **Assumptions:** the values of all examples, and the simple camera model. A real camera sees only a part of the infrared range, so its wrong value will be different.

## Silicon validation case

*This case is invented.*

**Symptom.** A chip fails a memory test in the chamber at 85 °C. On the bench, with a thermal stream and the *sensor* at 85 °C, the same chip passes.

**Competing explanations.**

| Explanation | It predicts |
|---|---|
| The junction is hotter in the chamber | Sensor in the chamber clearly above 85 °C |
| The supply is worse in the chamber (long cables) | Lower voltage at the board |
| Vibration or moisture in the chamber | Failure also at 25 °C in the chamber |

**Next measurement.** Read the on-chip sensor *in* the chamber during the test, and measure the voltage at the board. The sensor shows 104 °C, and the voltage is right.

**Result.** "85 °C" was the air in one case and the junction in the other. On the bench at a sensor value of 104 °C, the chip fails in the same way.

**The new question.** Must the chip work at 104 °C? This is decided by the specification, not by the measurement. If the limit is 105 °C junction, this is a real failure. If it is 85 °C *junction*, the chamber test was too hard.

## What software sees

- **Raw or corrected?** Find out whether the register contains counts, degrees, or degrees after trimming. Never correct twice.
- **Impossible values.** 0, 255 or a value that never changes usually means "no measurement", not a temperature. Test the sensor before you trust a thermal log.
- **Log three things together:** temperature, power and time, and note the sensor's place.

## Check yourself

<div class="quiz">

**1.** Why should a chip be calibrated with little power?

- [ ] The sensor needs a quiet supply
- [ ] Its own power makes the junction hotter than the reference
- [ ] Leakage damages the sensor

<details><summary>Answer</summary>

- [ ] That helps too, but the main error is heat.
- [x] You would correct a real temperature difference away.
- [ ] It only heats.

</details>

</div>

<div class="quiz">

**2.** An infrared camera shows a shiny lid at 30 °C. What do you do before you believe it?

- [ ] Move the camera nearer
- [ ] Average several pictures
- [ ] Put matt tape on it, and compare with a contact sensor

<details><summary>Answer</summary>

- [ ] It then sees the same reflection, larger.
- [ ] They all have the same error.
- [x] A shiny surface mostly reflects the room.

</details>

</div>

<div class="quiz">

**3.** A chamber is set to 85 °C. What must you know to find TJ?

- [ ] The power, and the thermal resistance in this chamber
- [ ] Nothing, TJ is 85 °C
- [ ] Theta-JA from the data sheet

<details><summary>Answer</summary>

- [x] Or a calibrated sensor on the chip.
- [ ] Only without any power.
- [ ] It was measured on another board and in other air.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** The sensor reads 50. Is the true temperature higher or lower? Calculate it. How large is the error of the uncorrected sensor at 25 °C and at 100 °C?

- [ ] 47 °C; the error is the same everywhere
- [ ] 53 °C; the error is the same everywhere
- [ ] 54.6 °C; the error grows towards 100 °C

<details><summary>Solution</summary>

- [ ] The sensor reads too low, so the true value is higher, and the slope is wrong too.
- [ ] This corrects only the 3 K of offset.
- [x] From -3 K at 25 °C to -7 K at 100 °C.

The real line lies below the ideal one, so the sensor reads **too low**. The true value is 25 + (50 - 22) x 1.056 = **54.6 °C**.

The error is -3 K at 25 °C and -7 K at 100 °C. It is largest where it matters most: near the limit.

</details>

</div>

<div class="quiz">

**2. Calculate.** Another sensor reads 34 at 30 °C and 91 at 90 °C. Find the true temperature for a reading of 80. During calibration, the chip was really 1 K hotter than assumed at both points. How does this change the answer?

- [ ] 78.4 °C; the answer stays
- [ ] 78.4 °C; the answer becomes 79.4 °C
- [ ] 79.0 °C; the answer becomes 80.0 °C

<details><summary>Solution</summary>

- [ ] Both reference points move up, and the line with them.
- [x] The same error at both points is an offset.
- [ ] This takes one count as one kelvin. The slope is 1.053.

$$
\begin{aligned}
\text{per count} &= \frac{90 - 30}{91 - 34} = \frac{60}{57} = 1.053\ \text{K} \\[4pt]
\text{true} &= 30 + (80 - 34) \times 1.053 = \res{78.4\ \text{°C}}
\end{aligned}
$$

If the chip was 1 K hotter at both points, the real points are 31 and 91 °C. The slope stays, and every result moves up by 1 K: **79.4 °C**. An equal error at both points becomes an offset.

</details>

</div>

<div class="quiz">

**3. Decide.** An engineer measures a polished aluminium heat sink: the IR camera shows 34 °C, a thermocouple with good contact 66 °C. The chip uses 20 W, and the sink-to-air resistance is about 2 K/W in 25 °C air. Which value is plausible? What do you write in the report?

- [ ] The camera, because it does not touch the sink
- [ ] The average of both, 50 °C
- [ ] The thermocouple

<details><summary>Solution</summary>

- [ ] Polished aluminium reflects the room.
- [ ] Averaging a good and a bad value gives a bad one.
- [x] 25 + 20 x 2 = 65 °C supports it. Report the camera image as not usable for absolute values.

The expected value is 25 + 20 x 2 = 65 °C. This supports the **thermocouple**. Polished aluminium has a low emissivity, so the camera mostly sees the reflected room.

In the report: "Sink temperature 66 °C (thermocouple, contact near the base). The IR image is not used for absolute values, because the emissivity of the polished surface is unknown. Repeat with matt tape." The estimate alone would not be a proof, but here two independent ways agree.

</details>

</div>
