# Experiment: move the clock edge

This experiment is optional. It uses the path of chapters 5 to 7 and lets you move its clock edge.

**[Open the experiment](experiment/timing.html)**

It is one page that runs in your browser and needs no internet connection. If you prefer paper, all tasks can be solved without it.

Start values: $T$ = 500 ps, clock-to-Q 25/50, logic 10/425, setup 30, hold 28, skew 0. All values are invented for teaching.

## Tasks

**Predict first. Write down your answer, and only then move a control.** Press "Reset values" before each task.

**1. Repair setup with skew only.** What is the smallest skew that gives zero or positive setup slack? What did hold pay for it?

<details><summary>Solution</summary>

Setup slack at zero skew is -5 ps, and each picosecond of skew adds one. So **+5 ps** is enough: setup slack 0. Hold slack falls from +7 to +2 ps.

</details>

**2. Try to repair hold with the clock.** Set the skew to +10 ps. Hold slack is -3 ps. Now change only the clock period. Which period repairs hold?

<details><summary>Solution</summary>

**None.** At $T$ = 1,000 ps, setup slack is +505 ps, but hold slack is still -3 ps. The period is not in the hold equation, because launch and capture belong to the same edge.

</details>

**3. Find the balance.** At which skew are both slacks equal? How large are they?

<details><summary>Solution</summary>

Setup slack is $-5 + t_{\text{skew}}$, and hold slack is $7 - t_{\text{skew}}$. They are equal when $2\,t_{\text{skew}} = 12$, so at **+6 ps**. Both are then **+1 ps**. In the plot, this is the point where the two lines cross.

</details>

**4. Repair hold without breaking setup.** Set the skew to +10 ps. Compare the buffer in the short route with the buffer in both routes. Then switch the conditions to "slow" and compare both buffers again. What do you learn?

<details><summary>Solution</summary>

| Buffer at +10 ps | Setup slack | Hold slack |
|---|---|---|
| None | +5 ps | -3 ps |
| Short route only | +5 ps | +2 ps |
| Both routes | -4 ps | +2 ps |

The short route is the right place. Under slow conditions, setup slack is:

- buffer in the short route only: 510 - 1.1 x 475 - 30 = **-42.5 ps**;
- buffer in both routes: 510 - 1.1 x 484 - 30 = **-52.4 ps**.

The repair was good for hold here, but the path still needs a longer period, or faster logic, to pass setup under slow conditions. Now try "fast": with either buffer, hold slack is 0.8 x 40 - 38 = **-6 ps**, so hold needs a larger buffer too. No period repairs that.

</details>

## Limits of the model

Delays are fixed numbers and edges are perfectly sharp. There is no jitter. A violation is shown as "captured value not guaranteed", because the model cannot say which value a real flip-flop would keep.
