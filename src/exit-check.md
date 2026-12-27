# Exit check

Answer without looking back. An answer passes when you choose right at the first try and can explain the reason. The points in **bold** are the ones that matter. All numbers are illustrative.

## 1

<div class="quiz all">

D changes three times while the clock is high, and is steady at both edges. Compare a latch that is transparent while the clock is high with a rising-edge flip-flop. Select all that are true.

- [ ] The latch output changes three times
- [ ] The flip-flop output shows only the last of the three changes
- [ ] The flip-flop output keeps the value of D at the rising edge

<details><summary>Answer</summary>

- [x] The latch reacts to a level.
- [ ] It shows none of them.
- [x] Until the next rising edge.

The latch output **follows all three changes**, because the latch reacts to a level. The flip-flop output **does not react to them**. It shows the value that D had at the rising edge, until the next rising edge.

</details>

</div>

## 2

<div class="quiz">

What is the difference between setup time and setup slack?

- [ ] Setup time is the target, slack the measured value
- [ ] Setup time belongs to the cell, slack to the path
- [ ] Setup time is positive, slack is negative

<details><summary>Answer</summary>

- [ ] Both can come from the same report, and neither is a target.
- [x] One is a requirement, the other is what is left over after it is met.
- [ ] Slack is negative only for a violation.

Setup time is a **requirement of the flip-flop cell**: how long the data must be stable before the edge. Setup slack is the **time left over for one path** after this requirement is met. A violation means that the **slack is negative**. The requirement does not change.

</details>

</div>

## 3

<div class="quiz all">

$T$ = 800 ps, clock-to-Q 30/60, logic 20/650, setup 40, hold 35, skew +20 (all ps). Select all that are true.

- [ ] The setup slack is +70 ps
- [ ] The hold slack is +15 ps
- [ ] The safe range of skew is -50 to +15 ps
- [ ] A longer period moves both ends of this range

<details><summary>Answer</summary>

- [x] 820 - 750.
- [ ] This is the value without skew. With +20 ps it is -5 ps, a violation.
- [x] Setup sets the lower end and hold the upper end.
- [ ] Only the setup end moves.

<!-- -->

- Setup: (800 + 20) - (60 + 650 + 40) = 820 - 750 = **+70 ps**.
- Hold: (30 + 20) - (35 + 20) = 50 - 55 = **-5 ps**, a violation.
- Setup needs a skew of at least 750 - 800 = -50 ps. Hold needs at most 50 - 35 = +15 ps. The range is **-50 to +15 ps**.

</details>

</div>

## 4

<div class="quiz">

Why can a slower clock repair a setup violation but not an ordinary hold violation?

- [ ] A slower clock also makes the logic slower
- [ ] Hold violations are too large
- [ ] Setup looks at the next edge, hold at the same edge

<details><summary>Answer</summary>

- [ ] The delay of the logic does not depend on the clock.
- [ ] Even a violation of 1 ps cannot be repaired this way.
- [x] Only the next edge moves with the period.

Setup compares the slowest data with the **next** edge, and a longer period moves that edge. Hold compares the fastest new data with what the capturing flip-flop still needs around the **same** edge. The period **does not appear** in that comparison.

</details>

</div>

## 5

<div class="quiz all">

*$t_{\text{setup}}$ = 25 ps, $t_{\text{hold}}$ = 30 ps, no skew. Is this path correct?* Select all that are true.

{{#include diagrams/exit-hold.html}}

- [ ] The setup slack is -5 ps
- [ ] The hold slack is -8 ps
- [ ] A slower clock repairs the path
- [ ] The path needs at least 8 ps more minimum delay

<details><summary>Answer</summary>

- [ ] D is stable from 370 and needed from 375: +5 ps.
- [x] The old value is needed until 30, but D may change from 22.
- [ ] Hold does not depend on the period.
- [x] Then the hold slack reaches 0.

Setup: stable from 370, needed from 400 - 25 = 375. Slack **+5 ps**. Hold: the old value is needed until 30, but D may change from 22. Slack **-8 ps**. The path has a **hold violation**, and no clock frequency repairs it. It needs at least 8 ps more minimum delay.

</details>

</div>

## 6

<div class="quiz">

A two-flip-flop synchronizer is used for each of the 8 bits of a counter that crosses into another clock domain. Is this safe?

- [ ] Yes, metastability is handled
- [ ] No, but three flip-flops for each bit would be
- [ ] No, use Gray code or a handshake

<details><summary>Answer</summary>

- [ ] For each bit, but the bits may arrive in different cycles.
- [ ] The value could still be one that never existed.
- [x] Otherwise the reader may see a number that never existed.

Metastability is handled for **each bit**, but the **value is not safe**. When several bits change together, some may arrive one cycle earlier than others, and the reader sees a number that never existed. Use **Gray code** if the counter moves by one, or a **handshake** or asynchronous FIFO. Gray code is safe only if each bit comes directly from a flip-flop, the **delays of the bits differ by less than one sending period**, and the counter cannot go through a full round unseen.

</details>

</div>

## 7

<div class="quiz all">

A timing report shows positive slack everywhere. The product still fails. Which reasons could the report not show? Select all that are true.

- [ ] A wrong multicycle exception
- [ ] A path that is too slow in a checked corner
- [ ] Operation outside the checked voltage
- [ ] An unsafe clock domain crossing

<details><summary>Answer</summary>

- [x] The tool was told to allow more time.
- [ ] This would have negative slack.
- [x] The report is valid only for its conditions.
- [x] Unrelated clocks have no fixed distance to check.

Any three: the **logic is wrong**; a false-path or multicycle **exception is wrong**; an **unsafe clock domain crossing**; operation **outside the checked voltage, temperature or frequency**; a problem that is not timing, such as a broken connection.

</details>

</div>

## 8

<div class="quiz">

A chip fails at 1.2 GHz and passes at 1.0 GHz. A colleague says: "This proves a setup violation." Do you agree?

- [ ] Yes, only setup depends on the frequency
- [ ] No, it must be a hold violation
- [ ] Not yet, it only fits

<details><summary>Answer</summary>

- [ ] Power, heat and voltage dips depend on it too.
- [ ] Ordinary hold does not depend on the frequency.
- [x] Test more voltage at 1.2 GHz, other temperatures, and the supply during the test.

Not yet. It **fits** a setup violation. But a lower frequency also reduces **power, heat and voltage dips**, and may change what the test does. More evidence is needed: for example, does a small allowed increase in **voltage** help at 1.2 GHz, does the limit move with **temperature**, and is the **supply** stable during the test?

</details>

</div>

Questions 1 to 8 belong to chapters 1 to 9. The next ones belong to the later chapters.

## 9

<div class="quiz all">

A report says: "The failing die is SF." What is missing? Select all that are true.

- [ ] The letter order of this process
- [ ] Whether SF was simulated, targeted or measured
- [ ] Which of the two transistor types is faster
- [ ] Voltage and temperature

<details><summary>Answer</summary>

- [x] Commonly, SF means slow NMOS and fast PMOS, but not everywhere.
- [x] One name stands for three different things.
- [ ] This is what the letters say, once the order is known.
- [x] They are not in the name.

In the common order, SF means **slow NMOS and fast PMOS**. Missing: the **letter order** used in this process; whether SF was **simulated, targeted or measured**; and the **voltage and temperature**, which are not in the name.

</details>

</div>

## 10

<div class="quiz">

A ring oscillator reads exactly typical. Can the die still have an unusual process?

- [ ] No, both transistor types are in the ring
- [ ] Yes, slow NMOS and fast PMOS can cancel
- [ ] Yes, because rings do not depend on the process

<details><summary>Answer</summary>

- [ ] That is the problem: a slow and a fast type can cancel.
- [x] A second monitor is needed that depends mostly on one type.
- [ ] They do. An SS die would read slow.

Yes. An ordinary ring **adds rising and falling delays**. A slow NMOS and a fast PMOS can **cancel** in the sum. A **second monitor** that depends mostly on one transistor type is needed.

</details>

</div>

## 11

<div class="quiz">

*Three independent sources of variation have sigmas of 2, 3 and 6 ps. What is the total, and which one do you reduce first?*

- [ ] 11 ps, the 6 ps source
- [ ] 7 ps, the 6 ps source
- [ ] 7 ps, the 2 ps source

<details><summary>Answer</summary>

- [ ] Independent sigmas do not simply add.
- [x] $\sqrt{49}$. Without the smallest source, 6.7 ps would remain.
- [ ] It hardly matters in the sum of squares.

The total is $\sqrt{4 + 9 + 36} = \sqrt{49}$ = **7 ps**. Reduce the **largest**, 6 ps. Removing the smallest completely would leave 6.7 ps.

</details>

</div>

## 12

<div class="quiz">

*A chip passes hot and fails cold at 0.55 V. At 0.85 V it is slower when hot. Is one of the measurements wrong?*

- [ ] Yes, the one at 0.55 V
- [ ] Yes, the one at 0.85 V
- [ ] Not necessarily

<details><summary>Answer</summary>

- [ ] At low voltage, cold can really be slower.
- [ ] At high voltage, hot is normally slower.
- [x] Heat lowers mobility and the threshold. Which one wins depends on the voltage: temperature inversion.

Not necessarily. Heat **lowers mobility** (slower) and **lowers the threshold** (faster). At high voltage the first wins, and at low voltage the second. This is **temperature inversion**.

</details>

</div>

## 13

<div class="quiz all">

In a shmoo plot, all points at the highest voltage fail, at every frequency. Which candidates fit? Select all that are true.

- [ ] A setup violation
- [ ] A hold violation
- [ ] A protection circuit

<details><summary>Answer</summary>

- [ ] It would improve with more voltage and with a slower clock.
- [x] Fast gates make the short path too short.
- [x] It may switch something off at this voltage.

More voltage makes it worse and the frequency does not matter, so **setup does not fit**. A **hold violation** is a candidate: fast gates make the short path too short. Check also a **protection circuit** and the real voltage. Temperature is a useful test: does the failure disappear when the gates become slower?

</details>

</div>

## 14

<div class="quiz">

The regulator is set to 750 mV and the current is 15 A. The path has 2 mΩ, and the droop is 35 mV below the steady level. What does the logic get at the worst moment, and what does a voltmeter at the chip show?

- [ ] 715 mV, and 750 mV
- [ ] 685 mV, and 685 mV
- [ ] 685 mV, and 720 mV

<details><summary>Answer</summary>

- [ ] This leaves out the steady loss of 30 mV.
- [ ] The meter averages over a time much longer than the dip.
- [x] 750 - 30 - 35, and the steady level.

15 A x 2 mΩ = 30 mV. The steady level is 720 mV, and the lowest **685 mV**. A voltmeter **averages** over a time much longer than the dip.

</details>

</div>

## 15

<div class="quiz">

*A driver of 50 Ω sends 1.0 V into a 50 Ω line with an open end. What is seen at the end, and what in the middle of the line?*

- [ ] 1.0 V at the end; 1.0 V in the middle from the start
- [ ] 1.0 V in one step at the end; 0.5 V and later 1.0 V in the middle
- [ ] 0.5 V and later 1.0 V at the end; 1.0 V in one step in the middle

<details><summary>Answer</summary>

- [ ] Driver and line divide the voltage, so the first wave is 0.5 V.
- [x] The wave doubles at the open end, and the echo reaches the middle later.
- [ ] It is the other way round.

The first wave is 0.5 V. At the open end it **doubles to 1.0 V** in one step. In the middle, the voltage is **0.5 V first**, and 1.0 V only when the echo returns.

</details>

</div>

## 16

*A new setting is tested on 20 parts without a failure. A colleague writes "problem solved". Improve the sentence.*

<details><summary>Answer</summary>

For example: "Zero failures in 20 parts; the true rate is **below about 14 to 15 %** with 95 % confidence, for the tested conditions." Add which **conditions** were tested, whether the failure **returns with the old setting** (A-B-A), and what the **margin** is.

</details>
