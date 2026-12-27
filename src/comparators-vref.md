# Comparators and reference voltages

**Question:** a wire carries 487 mV. Who decides whether this is a 0 or a 1?

## A judge with two inputs

A **comparator** has two inputs and one digital output. If the plus input is higher than the minus input, the output is 1. Otherwise it is 0.

One input gets the signal. The other gets a steady voltage, the **reference voltage** or **Vref**. Every receiver contains such a decision, even a simple gate. In a gate, the reference is hidden: it is the input voltage at which NMOS and PMOS are equally strong. It moves with the process, the supply and the temperature. An explicit Vref gives control.

## Real judges are not perfect

**Offset.** Two transistors at the inputs should be equal, but they differ a little (chapter 10). So the comparator decides not at exactly Vref but, for example, at Vref + 6 mV. At fixed conditions, the offset is constant for this comparator, and different in the next one. It can move a little with temperature, supply voltage and age.

**Noise.** The decision level trembles. If the input is close to the level, the same voltage gives sometimes 0 and sometimes 1.

**Delay that depends on the input.** A small difference needs more time. With 100 mV of difference the comparator is quick. With 1 mV it is slow. With almost 0 it can take very long. This is the metastability of chapter 8 again. The difference is called **overdrive** here. (In chapter 12, the same word means $V_{\text{GS}} - V_{\text{t}}$.)

**Input range.** If both inputs are too near to ground or to the supply, the circuit stops working properly.

## Hysteresis: a stubborn judge

A slow, noisy edge crosses the level several times. The output then toggles several times. **Hysteresis** uses two levels: a higher one for rising inputs, a lower one for falling inputs.

{{#include figures/hysteresis.html}}

The price: the output changes later, and small signals are not seen at all. An input with hysteresis is often called a **Schmitt trigger**. Reset and button inputs commonly use it. Fast data inputs usually do not, because they need sensitivity.

## Where Vref comes from

- A **resistor divider** from the supply. Simple. It follows the supply, which is good if the signal follows it as well, and bad otherwise.
- A **bandgap reference**. A circuit that combines two effects with opposite temperature behaviour. The sum is nearly constant, about 1.2 V in the classic version.
- A **DAC**, a digital setting for the voltage (chapter 25). Software can move Vref in steps.

Vref is a signal like any other. It needs a capacitor against noise, a quiet route, and time to settle after a change. One bad Vref disturbs *all* receivers that use it.

## Worked example: find the best Vref

*Illustrative numbers.* A DAC sets Vref in steps of 5 mV. A known pattern is sent, and errors are counted at each setting.

| Vref (mV) | Errors in 1 million bits |
|---|---|
| 400 | 3,100 |
| 410 | 24 |
| 420 | 0 |
| 460 | 0 |
| 500 | 0 |
| 540 | 0 |
| 550 | 41 |
| 560 | 5,200 |

The error-free range that we saw reaches from 420 to 540 mV.

$$
\begin{aligned}
\text{width} &= 540 - 420 = \res{120\ \text{mV}} \\[4pt]
\text{centre} &= \frac{420 + 540}{2} = \res{480\ \text{mV}}
\end{aligned}
$$

The rule "half of the supply" would give 500 mV for a supply of 1.0 V. That works too, but the margins are 80 and 40 mV instead of 60 and 60 mV.

The zeros need care. Zero errors in one million bits does not mean "error-free" (chapter 44). The true safe range for a very low error rate is smaller than 120 mV. The *centre* is usually more reliable than the *width*, if both sides fall off in the same way.

Now the offset. Another receiver, with the same signal, has its range from 430 to 550 mV. Its width is equal, and its centre is 490 mV. The difference of 10 mV is the difference of the two offsets. If both must share one Vref, choose the middle of the common range, 430 to 540 mV: 485 mV. The common margin is 55 mV on each side.

## Official term or teaching label?

- **Common:** comparator, offset, hysteresis, Schmitt trigger, bandgap reference, Vref.
- **Names differ:** Vref, VREF, "slicer level", "threshold". Do not confuse this decision threshold with the transistor's threshold $V_{\text{t}}$.
- **Teaching assumptions:** all values, and equal noise at both sides.

## Silicon validation case

*This case is invented.*

**Symptom.** A supply monitor should raise "voltage low" when the supply falls below 0.90 V. In production, 4 % of the chips raise it at 0.93 V, during normal work at 0.94 V with small dips. Customers see random resets.

**Measurement on one bad chip.** Lower the supply slowly: the flag comes at 0.931 V. Raise it slowly: the flag goes at 0.936 V. On a good chip the values are 0.902 V and 0.907 V.

**What does this say?** The difference between both directions, the hysteresis, is 5 mV in both chips. It is fine. The *position* is wrong by 29 mV. Noise is not the cause: a steady shift is an offset, either in the comparator or in the reference.

**Separate the two.** The chip has a second comparator on the same reference, for "voltage high" with a limit of 1.10 V. If the reference is wrong by 3.2 %, the second limit moves by about 3.2 % too, to 1.135 V. If the first comparator is wrong, the second is normal.

**Result.** The second limit is at 1.134 V. The reference is common to both, and it is about 3 % too high.

**Next.** The reference has a trim value, stored in production. In the bad chips it is 0: it was never written. Firmware loads a missing value as if it were valid.

**Repair.** Correct the production step. Firmware should also check a "trim valid" bit and report the problem.

## What software sees

- **Trim values** for references are often loaded at start. Load them *before* you enable the monitors that use them.
- After a change of Vref, wait for the settling time. A sweep that is too quick shows a shifted window, and a different shift for upward and downward sweeps.
- When you sweep Vref, save the whole curve and not only the centre. A window that becomes narrow is a warning, even if its centre is right.

## Check yourself

<div class="quiz">

**1.** Why is a comparator slower with a tiny input difference?

- [ ] The input wires become slower
- [ ] The decision starts almost balanced and must grow
- [ ] Hysteresis blocks small signals

<details><summary>Answer</summary>

- [ ] The delay is inside the comparator.
- [x] A small start needs more time to reach a full level.
- [ ] It also happens without hysteresis.

</details>

</div>

<div class="quiz all">

**2.** What does hysteresis cost? Select all that are true.

- [ ] The output reacts later
- [ ] Small signals are not seen
- [ ] More false pulses near the level

<details><summary>Answer</summary>

- [x] The input must go further before the output changes.
- [x] Anything smaller than the hysteresis is ignored.
- [ ] It is there to prevent them.

</details>

</div>

<div class="quiz">

**3.** Averaging 100 decisions reduces which error?

- [ ] Offset
- [ ] Both
- [ ] Noise

<details><summary>Answer</summary>

- [ ] It is the same in every decision.
- [ ] The offset stays.
- [x] It differs from decision to decision and partly cancels.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** At which input voltage does the hysteresis output rise? Would it fall again if the input later came down to 490 mV?

- [ ] 500 mV, and yes
- [ ] 520 mV, and yes
- [ ] 520 mV, and no

<details><summary>Solution</summary>

- [ ] This is the middle. Hysteresis has two levels.
- [ ] On the way down, the lower level counts: 480 mV.
- [x] The falling level is 480 mV.

It rises when the input reaches **520 mV**. At 490 mV it stays 1, because the falling level is 480 mV.

</details>

</div>

<div class="quiz all">

**2. Calculate.** A receiver works from Vref = 310 mV to 430 mV at 25 °C, and from 340 mV to 450 mV at 105 °C. Find one Vref for both. What is the margin? How much larger would it be if firmware adjusted Vref at each temperature? Select all that are true.

- [ ] One Vref for both is 385 mV
- [ ] Its margin is 60 mV
- [ ] Adjustment at each temperature gains 10 to 15 mV

<details><summary>Solution</summary>

- [x] The common range is 340 to 430 mV.
- [ ] This is the margin at 25 °C alone. The common one is 45 mV.
- [x] 60 and 55 mV against 45 mV.

| | Centre | Margin |
|---|---|---|
| Common range, 340 to 430 mV | 385 mV | 45 mV |
| Cold alone | 370 mV | 60 mV |
| Hot alone | 395 mV | 55 mV |

Adjustment gives 10 to 15 mV more. In exchange, firmware must track the temperature and change Vref safely.

</details>

</div>

**3. Diagnose.** Firmware sweeps Vref upwards in steps of 5 mV and finds a window of 420 to 540 mV. Downwards it finds 410 to 530 mV. What do you suspect, and which test proves it?

<details><summary>Solution</summary>

Upwards, the true voltage is *lower* than the setting if it has not settled. So the edges appear at settings that are too high. Downwards, the opposite. The half difference is 5 mV on each side. This points to a **settling time** that is too short.

Test: make the waiting time 10 times longer. Both windows should become equal, at about 415 to 535 mV. If the difference stays, look for real hysteresis in the receiver.

</details>
