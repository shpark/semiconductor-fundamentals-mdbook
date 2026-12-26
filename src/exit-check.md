# Exit check

Answer without looking back, in a few lines each. An answer passes when it contains the points in **bold** and you can explain the reason. All numbers are illustrative.

## 1

*D changes three times while the clock is high, and is steady at both edges. Compare the output of a latch that is transparent while the clock is high with that of a rising-edge flip-flop.*

<details><summary>Answer</summary>

The latch output **follows all three changes**, because the latch reacts to a level. The flip-flop output **does not react to them**. It shows the value that D had at the rising edge, until the next rising edge.

</details>

## 2

*What is the difference between setup time and setup slack?*

<details><summary>Answer</summary>

Setup time is a **requirement of the flip-flop cell**: how long the data must be stable before the edge. Setup slack is the **time left over for one path** after this requirement is met. A violation means that the **slack is negative**. The requirement does not change.

</details>

## 3

*$T$ = 800 ps, clock-to-Q 30/60, logic 20/650, setup 40, hold 35, skew +20 (all ps). Calculate both slacks. What is the safe range of skew?*

<details><summary>Answer</summary>

- Setup: (800 + 20) - (60 + 650 + 40) = 820 - 750 = **+70 ps**.
- Hold: (30 + 20) - (35 + 20) = 50 - 55 = **-5 ps**, a violation.
- Setup needs a skew of at least 750 - 800 = -50 ps. Hold needs at most 50 - 35 = +15 ps. The range is **-50 to +15 ps**.

</details>

## 4

*Why can a slower clock repair a setup violation but not an ordinary hold violation?*

<details><summary>Answer</summary>

Setup compares the slowest data with the **next** edge, and a longer period moves that edge. Hold compares the fastest new data with what the capturing flip-flop still needs around the **same** edge. The period **does not appear** in that comparison.

</details>

## 5

*$t_{\text{setup}}$ = 25 ps, $t_{\text{hold}}$ = 30 ps, no skew. Is this path correct?*

{{#include diagrams/exit-hold.html}}

<details><summary>Answer</summary>

Setup: stable from 370, needed from 400 - 25 = 375. Slack **+5 ps**. Hold: the old value is needed until 30, but D may change from 22. Slack **-8 ps**. The path has a **hold violation**, and no clock frequency repairs it. It needs at least 8 ps more minimum delay.

</details>

## 6

*A two-flip-flop synchronizer is used for each of the 8 bits of a counter that crosses into another clock domain. Is this safe?*

<details><summary>Answer</summary>

Metastability is handled for **each bit**, but the **value is not safe**. When several bits change together, some may arrive one cycle earlier than others, and the reader sees a number that never existed. Use **Gray code** if the counter moves by one, or a **handshake** or asynchronous FIFO. Gray code is safe only if each bit comes directly from a flip-flop, the **delays of the bits differ by less than one sending period**, and the counter cannot go through a full round unseen.

</details>

## 7

*A timing report shows positive slack everywhere. The product still fails. Name three possible reasons that the report could not show.*

<details><summary>Answer</summary>

Any three: the **logic is wrong**; a false-path or multicycle **exception is wrong**; an **unsafe clock domain crossing**; operation **outside the checked voltage, temperature or frequency**; a problem that is not timing, such as a broken connection.

</details>

## 8

*A chip fails at 1.2 GHz and passes at 1.0 GHz. A colleague says: "This proves a setup violation." Do you agree?*

<details><summary>Answer</summary>

Not yet. It **fits** a setup violation. But a lower frequency also reduces **power, heat and voltage dips**, and may change what the test does. More evidence is needed: for example, does a small allowed increase in **voltage** help at 1.2 GHz, does the limit move with **temperature**, and is the **supply** stable during the test?

</details>

Questions 1 to 8 belong to chapters 1 to 9. The next ones belong to the later chapters.

## 9

*A report says: "The failing die is SF." Explain the letters, and name three things that are missing.*

<details><summary>Answer</summary>

In the common order, SF means **slow NMOS and fast PMOS**. Missing: the **letter order** used in this process; whether SF was **simulated, targeted or measured**; and the **voltage and temperature**, which are not in the name.

</details>

## 10

*A ring oscillator reads exactly typical. Can the die still have an unusual process?*

<details><summary>Answer</summary>

Yes. An ordinary ring **adds rising and falling delays**. A slow NMOS and a fast PMOS can **cancel** in the sum. A **second monitor** that depends mostly on one transistor type is needed.

</details>

## 11

*Three independent sources of variation have sigmas of 2, 3 and 6 ps. What is the total, and which one do you reduce first?*

<details><summary>Answer</summary>

The total is $\sqrt{4 + 9 + 36} = \sqrt{49}$ = **7 ps**. Reduce the **largest**, 6 ps. Removing the smallest completely would leave 6.7 ps.

</details>

## 12

*A chip passes hot and fails cold at 0.55 V. At 0.85 V it is slower when hot. Is one of the measurements wrong?*

<details><summary>Answer</summary>

Not necessarily. Heat **lowers mobility** (slower) and **lowers the threshold** (faster). At high voltage the first wins, and at low voltage the second. This is **temperature inversion**.

</details>

## 13

*In a shmoo plot, all points at the highest voltage fail, at every frequency. Setup or hold? What do you check?*

<details><summary>Answer</summary>

More voltage makes it worse and the frequency does not matter, so **setup does not fit**. A **hold violation** is a candidate: fast gates make the short path too short. Check also a **protection circuit** and the real voltage. Temperature is a useful test: does the failure disappear when the gates become slower?

</details>

## 14

*The regulator is set to 750 mV and the current is 15 A. The path has 2 mΩ, and the droop is 35 mV below the steady level. What does the logic get at the worst moment? Why does a voltmeter not show it?*

<details><summary>Answer</summary>

15 A x 2 mΩ = 30 mV. The steady level is 720 mV, and the lowest **685 mV**. A voltmeter **averages** over a time much longer than the dip.

</details>

## 15

*A driver of 50 Ω sends 1.0 V into a 50 Ω line with an open end. What is seen at the end, and what in the middle of the line?*

<details><summary>Answer</summary>

The first wave is 0.5 V. At the open end it **doubles to 1.0 V** in one step. In the middle, the voltage is **0.5 V first**, and 1.0 V only when the echo returns.

</details>

## 16

*A new setting is tested on 20 parts without a failure. A colleague writes "problem solved". Improve the sentence.*

<details><summary>Answer</summary>

For example: "Zero failures in 20 parts; the true rate is **below about 14 to 15 %** with 95 % confidence, for the tested conditions." Add which **conditions** were tested, whether the failure **returns with the old setting** (A-B-A), and what the **margin** is.

</details>
