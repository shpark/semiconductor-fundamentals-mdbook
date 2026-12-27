# Aging and reliability

**Question:** a chip passes every test today. Will it still work in ten years?

## Three periods

{{#include figures/life-bathtub.html}}

- **Early failures:** parts with a hidden weakness, such as a nearly broken wire, fail soon.
- **Useful life:** few failures, by rare random events.
- **Wear-out:** the normal parts become old, many at a similar time.

Reliability engineering tries to remove the first group before shipping, and to move the third beyond the life of the product.

## How silicon becomes old

| Mechanism | What happens | Made worse by | Typical sign |
|---|---|---|---|
| **BTI**, bias temperature instability | Charges are trapped at the gate insulator while the transistor is on; the size of $V_{\text{t}}$ (the threshold voltage) grows | Voltage, heat, time in the "on" state | Slower; part of it *recovers* when the stress ends |
| **HCI**, hot carrier injection | Fast electrons damage the insulator near the drain | Voltage, switching activity | Slower, mostly permanent |
| **TDDB**, dielectric breakdown | The thin insulator suddenly conducts | Voltage, heat | A short circuit; sudden |
| **EM**, electromigration | Electrons push metal atoms along a wire | Current density, heat | Rising resistance, then an open wire or a short |

The first two make the chip *gradually slower*. This is a loss of slack. The others can end in a sudden failure.

BTI has a special trap: **recovery**. If you stress a part, remove the voltage, carry it to another room and measure it an hour later, part of the shift has disappeared. The time between stress and measurement must be short, equal and recorded.

## Speeding up time

We cannot wait ten years. So parts are stressed at a higher voltage and temperature. An **acceleration factor (AF)** says how much faster this ages them. For temperature, the **Arrhenius** formula is common:

$$
\begin{aligned}
\text{AF} &= e^{x} \\[4pt]
x &= \frac{E_{\text{a}}}{k} \times (1 / T_{\text{use}} - 1 / T_{\text{stress}})
\end{aligned}
$$

$T$ is absolute temperature, $k = 8.62 \times 10^{-5}$ eV per degree, $e = 2.718$. $E_{\text{a}}$ is the *activation energy* of the mechanism, given in electronvolts (eV), an energy unit. It is different for each mechanism. An AF is only valid for the mechanism for which it was determined. If the stress is too strong, it causes failures that never happen in real use.

**Burn-in** uses the same idea for the early failures: parts run hot and at a raised voltage for some hours, so that weak ones fail before shipping. It costs money and uses a little of the life of good parts.

**HTOL** (high-temperature operating life) is a common qualification test. A group of parts runs under stress, often for 1,000 hours.

## Worked example: hours for years

*Illustrative numbers.* $E_{\text{a}}$ = 0.7 eV. Use at 55 °C (328 K), stress at 125 °C (398 K).

$$
\begin{aligned}
\frac{1}{328} - \frac{1}{398} &= 0.003049 - 0.002513 \\
&= 0.000536 \\[4pt]
\frac{E_{\text{a}}}{k} &= \frac{0.7}{0.0000862} = 8{,}121 \\[4pt]
x &= 8{,}121 \times 0.000536 = 4.35 \\[4pt]
\text{AF} &= 2.718^{4.35} \approx \res{78}
\end{aligned}
$$

1,000 hours of stress correspond to 78,000 hours of use, almost 9 years.

What if $E_{\text{a}}$ is really 0.5 eV? The product is 5,800 x 0.000536 = 3.11, and AF is about 22. The same test then covers only 2.5 years. **The assumption decides the answer.** State it always.

**And how many parts?** 77 parts pass 1,000 hours without a failure. With the rule of three (chapter 44): the share of failures under these conditions is below 3 / 77 = 3.9 %, with 95 % confidence. This does *not* show "one in a million". Reliability claims need many parts, several lots and knowledge of the mechanisms.

## Aging as a line in the budget

If the slowest path becomes 3 % slower over ten years, this must be in the guardband on day one. A path of 475 ps then loses this much setup slack:

$$
475\ \text{ps} \times 0.03 \approx \res{14\ \text{ps}}
$$

Hold can suffer too. If one clock branch ages more than the other, because it was stopped at a constant level for years, the *skew* changes. So "aging only makes things slower, therefore hold is safe" is not always true.

## Official term or teaching label?

- **Common:** BTI (NBTI for PMOS, PBTI for NMOS), HCI, TDDB, EM, burn-in, HTOL, acceleration factor, FIT.
- **FIT** means failures in $10^9$ device-hours. 10 FIT and 1 million devices: $10 \times 10^6 \times \text{hours} / 10^9$ = one failure each 100 hours.
- **MTBF is not lifetime.** 1,000,000 hours does not mean that a device works for 114 years. It describes the rate in the flat part of the curve.
- **Illustrative:** $E_{\text{a}}$, AF and 3 %.

## Silicon validation case

*This case is invented.*

**Symptom.** After 500 hours of stress, Fmax of a group fell by 2.5 % on average. The model said 1.5 %. Alarm?

**Check the measurement.** Beside the stressed group there are 5 *control parts*. They lay on a shelf and were measured at the same times. Their Fmax "fell" by 0.9 %.

A part on a shelf does not age like this. So the *test system* changed by 0.9 %, for example its voltage or temperature. The corrected aging is about 2.5 - 0.9 = 1.6 %. This agrees with the model within the measurement error.

**Check further.** Repeat the control parts with a calibrated voltage. The meter shows 6 mV less than before at the socket. That explains it.

**One part** lost 7 %, much more than all others. The mean does not show it. Its loss does not recover after rest. It needs its own analysis. Is it a different mechanism, such as a wire that is slowly opening?

**Lesson.** Without control parts, a drift of the instrument looks like aging. Without looking at single parts, one real problem hides in the mean.

## What software sees

- Limits for voltage and temperature are also limits for *life*. A setting that "works" can shorten it.
- Some products count hours at each temperature and voltage, and adapt the voltage with age.
- Memory that stores data without power, such as flash, wears out with writing. Firmware that writes a log every second can destroy it.
- A device that has been running for years has other optimal settings than a new one. Repeat calibration.

## Check yourself

<div class="quiz">

**1.** Why must the time between stress and measurement be recorded for BTI?

- [ ] The shift partly recovers when the stress ends
- [ ] The shift continues to grow without stress
- [ ] The tester drifts

<details><summary>Answer</summary>

- [x] A later measurement shows a smaller shift.
- [ ] It goes in the other direction.
- [ ] Control parts show this.

</details>

</div>

<div class="quiz">

**2.** What do control parts show?

- [ ] How fast normal parts age
- [ ] Changes of the measurement system
- [ ] Whether the stress was strong enough

<details><summary>Answer</summary>

- [ ] They receive no stress.
- [x] These changes are not aging.
- [ ] Only the stressed parts can show this.

</details>

</div>

<div class="quiz">

**3.** Does zero failures in 77 parts prove less than 1 % failures?

- [ ] Yes, 0 is less than 1 %
- [ ] No, it proves nothing
- [ ] No, only about 4 % or less

<details><summary>Answer</summary>

- [ ] With a true rate of 1 %, 77 parts show no failure in almost half of the tests.
- [ ] It does exclude high rates.
- [x] With 95 % confidence: 3 / 77.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the curve.** Which period does burn-in address? Why does it not help against wear-out?

- [ ] Wear-out; it makes the remaining life longer
- [ ] Early failures; and it also removes parts that would wear out
- [ ] Early failures; wear-out happens to normal parts

<details><summary>Solution</summary>

- [ ] Burn-in uses up a little life.
- [ ] Wear-out happens to normal parts, so there is nothing to sort out.
- [x] Weak parts fail before shipping.

The **early failures**. It makes weak parts fail before shipping. Wear-out happens to normal parts. Burn-in uses up a little of their life and cannot extend it.

</details>

</div>

<div class="quiz">

**2. Calculate.** A product has 20 FIT. 500,000 devices run all day. How many failures are expected in a year (8,760 hours)?

- [ ] 0.09
- [ ] 4
- [ ] 88

<details><summary>Solution</summary>

- [ ] This is 1,000 times too small. FIT counts failures in $10^9$ device-hours.
- [ ] This leaves out the 20 FIT.
- [x] $4.38 \times 10^9$ device-hours x 20 failures for each $10^9$.

$$
\begin{aligned}
\text{device-hours} &= 500{,}000 \times 8{,}760 \\
&= 4.38 \times 10^9 \\[4pt]
\text{failures in a year} &= 4.38 \times 20 \approx \res{88}
\end{aligned}
$$

For one device this is 0.018 % a year. For the service team, it is one or two parcels every week.

</details>

</div>

**3. Diagnose.** After two years, devices in a hot factory hall fail at the start, but only in the morning after a weekend without power. They work after a second start. Two ideas: aging of a slow path, or a dry solder joint. How do you separate them?

<details><summary>Solution</summary>

**Aged slow path at low voltage:** cold makes it worse (temperature inversion). It should follow voltage and frequency: a higher voltage or a slower clock at the start removes it. BTI would partly *recover* over the weekend, which does not fit well with "worse after the weekend". The cold start fits.

**Solder joint:** a mechanical opening when cold. It depends little on frequency. Pressure on the package or gentle bending changes it.

Test in a chamber: cold start with three voltages and two frequencies. Then the mechanical test. Compare with a *new* device under the same cold conditions. If the new one fails too, it is not aging at all.

</details>
