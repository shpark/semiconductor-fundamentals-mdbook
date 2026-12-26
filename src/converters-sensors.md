# Converters and on-chip sensors

**Question:** software can only read numbers. How does a voltage become a number, and how far can we trust it?

## Two translators

An **analog-to-digital converter (ADC)** turns a voltage into a number, called a **code**. A **digital-to-analog converter (DAC)** turns a code into a voltage.

With $n$ bits there are $2^n$ codes. A 3-bit converter has 8 codes, a 10-bit one has 1,024. The input range is divided into this many steps. One step is one **LSB** (least significant bit):

$$
\text{LSB} = \frac{\text{range}}{2^n}
$$

{{#include figures/adc-steps.html}}

Every voltage inside one step gives the same code. This loss is called **quantization**. The reading can be wrong by up to one step, or half a step if we use the middle of the step as the result.

## Resolution is not accuracy

**Resolution** is the size of the step. **Accuracy** is the distance to the truth. A converter with 16 bits and a bad reference shows many digits, most of them meaningless.

| Error | What it does | Repair |
|---|---|---|
| Offset | Moves all codes by the same amount | One-point calibration |
| Gain | Error grows with the voltage | Two-point calibration |
| Non-linearity | Steps are not equal | Table, or accept it |
| Noise | Codes jump around | Averaging |
| Reference error | Looks like a gain error | Better reference |

**DNL** (differential non-linearity) says how much one step differs from the ideal size. **INL** (integral non-linearity) says how far the whole curve is from a straight line. A DAC that sometimes goes *down* when the code goes up is not **monotonic**. A search algorithm can fail on it.

## Sampling in time

An ADC looks at certain moments. Anything between them is lost. A 20 ns dip of the supply is invisible to a monitor that samples every 10 µs, unless it happens at the right time. Worse, a fast rhythm can appear as a slow one. This is **aliasing**. A wheel in a film that seems to turn backwards is the same effect.

To follow a sine wave, one must sample more than twice in each period. In practice, engineers take more, and put a filter in front.

## Sensors inside the chip

- **Temperature sensor**: a diode-like voltage (chapter 11) or a ring oscillator, plus a converter.
- **Voltage monitor**: an ADC connected to the internal supply, or a ring oscillator that slows down.
- **Droop detector**: a fast circuit that reacts to short dips and may only say "yes, there was one".
- **Process monitor**: chapter 19.

A sensor measures *its own place*. A large chip can have differences of tens of degrees between a busy and a quiet area.

## Worked example: two-point calibration

*Illustrative numbers.* A 10-bit ADC has a nominal range of 1.024 V, so 1 LSB = 1 mV. Two exact voltages are applied:

| Applied | Code |
|---|---|
| 200 mV | 208 |
| 800 mV | 826 |

$$
\begin{aligned}
\text{gain} &= \frac{826 - 208}{800 - 200} = \frac{618}{600} \\[4pt]
&= \res{1.03\ \text{codes per mV}} \\[4pt]
\text{offset} &= 208 - 1.03 \times 200 \\
&= 208 - 206 = \res{2\ \text{codes}}
\end{aligned}
$$

$$
\text{voltage in mV} = \frac{\text{code} - 2}{1.03}
$$

A code of 620 means (620 - 2) / 1.03 = **600 mV**. Without calibration we would say 620 mV. An error of 20 mV on a supply is a lot (chapter 29).

Check with a third point: apply 500 mV and expect 2 + 515 = 517. If the ADC says 517 or 518, the straight line is good. If it says 525, the curve is bent, and two points are not enough.

## Official term or teaching label?

- **Common:** ADC, DAC, LSB, resolution, accuracy, quantization, INL, DNL, monotonic, aliasing.
- **Two uses of LSB:** the lowest bit in a word, and the size of one step.
- **Teaching assumptions:** the first step at one full LSB; other converters place it at half an LSB.

## Silicon validation case

*This case is invented.*

**Symptom.** Firmware limits the clock when the chip is above 100 °C. In a hot chamber, some chips slow down at a sensor reading of 101 °C, although a thermocouple on the package shows 88 °C. "The sensors are wrong by 13 degrees."

**Are the two readings comparable?** The thermocouple measures the *outside* of the package. The sensor sits in the silicon next to the processor. The chip uses 6 W. On this board and with this cooling, a thermal test chip in the same package was 2 degrees warmer than the package top for each watt of *total* power. So a difference of about 12 degrees is expected. (This is a psi-JT value, chapter 50. It is not the thermal resistance to the top, because only a part of the heat goes that way.)

**Discriminating test.** Reduce the power to nearly zero and wait until everything has the same temperature. Then both should agree.

```text
chamber 85 °C, chip almost off, after 30 minutes:
thermocouple  85.1 °C      sensor  86.0 °C
```

At low power, the sensor error is about 1 degree, not 13. Together with the expected 12 degrees, this explains the difference.

**But do not stop.** A one-point check at 85 °C does not test the slope. At 25 °C the sensor shows 25.5 °C, so the slope is good too. Both checks were made with the chip almost off. Under load, noise or a voltage drop on the sensor's supply could add an error. To test this, switch the load off and read the sensor quickly, many times. An electrical error disappears at once. Real heat fades more slowly.

**Statement.** "At low power, the sensor agrees with the thermocouple within 1 degree at 25 and 85 °C. The difference of 13 degrees at 6 W is consistent with the measured behaviour of this package. The accuracy under load has not been tested yet." Until then, keep the clock limit. If the test under load is good too, the slowdown is correct behaviour, and the question for the product is cooling.

## What software sees

- Sequence for a reading: power up the sensor, wait, start, wait for "done", read, check the "valid" bit. An old value in the register looks like a new one.
- **Units:** the code may be signed, may need an offset, or may count downwards with temperature. Test the formula at two temperatures.
- Alarms compare the *raw* code with a limit. Convert the limit with the same calibration as the reading.
- Use hysteresis for actions: slow down at 100 °C, speed up again at 95 °C. Otherwise the chip jumps between both states.

## Check yourself

1. A 12-bit ADC has a range of 2.048 V. How large is one LSB?
2. A reading is wrong by 5 mV at 0.1 V and at 0.9 V. Offset or gain?
3. Why can an ADC miss a supply dip?

<details><summary>Answer</summary>

1. 2,048 mV / 4,096 = 0.5 mV.
2. Offset, because the error is the same at both ends.
3. The dip can start and end between two samples. A filter can also make it smaller.

</details>

## Exercises

**1. Read the figure.** What code does the ideal converter give at 430 mV? And the one with the offset? For which part of the inputs do the two codes differ?

<details><summary>Solution</summary>

Ideal: **4** (400 to 500 mV). With the offset, code 4 starts at 450 mV, so 430 mV gives **3**. The codes differ in the first 50 mV after each of the 7 ideal steps: 350 of 800 mV, a little less than half.

</details>

**2. Calculate.** A DAC for Vref has 6 bits and a range from 300 to 615 mV, both ends included. How large is one step? Which code gives 480 mV?

<details><summary>Solution</summary>

There are 64 codes, 0 to 63, and therefore 63 steps between the ends:

$$
\begin{aligned}
\text{step} &= \frac{615 - 300}{63} = \res{5\ \text{mV}} \\[4pt]
\text{code} &= \frac{480 - 300}{5} = \res{36}
\end{aligned}
$$

Dividing by 64 would give 4.92 mV and a small growing error. Always ask whether the last code reaches the end of the range.

</details>

**3. Decide.** You must find out how deep a supply dip of about 30 ns is, inside the chip. You have an ADC with one sample every 2 µs, a droop detector with an adjustable limit, and the ability to repeat the event exactly. Propose two methods.

<details><summary>Solution</summary>

**A. Droop detector.** Repeat the event and lower the limit step by step, until the detector no longer reports. The last limit that reports is near the depth.

**B. ADC with a moving start.** Repeat the event many times. In each repetition, take the ADC sample 2 ns later relative to the event. Together the samples draw the dip. This is called *equivalent-time sampling*. The ADC's sampling moment itself must be short, clearly less than 30 ns. Otherwise it averages over the dip and shows too little.

Doing both is a good check, because they have different errors.

</details>
