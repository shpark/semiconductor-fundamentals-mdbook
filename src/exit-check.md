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

*T = 800 ps, clock-to-Q 30/60, logic 20/650, setup 40, hold 35, skew +20 (all ps). Calculate both slacks. What is the safe range of skew?*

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

*Not to scale. tsetup = 25 ps, thold = 30 ps, no skew. Is this path correct?*

```text
time (ps)     0       22                      370   400
              |       |                       |     |
CLK         __~~~~~~~~~~~~~~~~~~____________________~~~~~~~~
D           = old ====XXXXXXXXXXXXXXXXXXXXXXXX= new value ==
```

<details><summary>Answer</summary>

Setup: stable from 370, needed from 400 - 25 = 375. Slack **+5 ps**. Hold: the old value is needed until 30, but D may change from 22. Slack **-8 ps**. The path has a **hold violation**, and no clock frequency repairs it. It needs at least 8 ps more minimum delay.

</details>

## 6

*A two-flip-flop synchronizer is used for each of the 8 bits of a counter that crosses into another clock domain. Is this safe?*

<details><summary>Answer</summary>

Metastability is handled for **each bit**, but the **value is not safe**. When several bits change together, some may arrive one cycle earlier than others, and the reader sees a number that never existed. Use **Gray code** if the counter moves by one, or a **handshake** or asynchronous FIFO.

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
