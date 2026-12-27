# Diagnosis: from symptom to cause

**Question:** you have a failure and twenty ideas. How do you find the right one without testing all twenty?

## Good questions first

Before any idea, describe the failure so that another person could find it:

- **What** exactly is wrong: which value was expected, which one came?
- **Where:** which chips, boards, addresses, bits?
- **When:** always, sometimes, after how long, after which event?
- **Under which conditions:** voltage, temperature, frequency, program, versions?
- **Where not?** Which similar cases work? This is often the most useful question. The *difference* between good and bad contains the cause.

{{#include figures/diagnosis-loop.html}}

## A test must be able to say "no"

List at least three explanations. For each one, write what it *predicts*. Then look for a test for which the predictions differ.

A test for which all explanations predict the same result is wasted, even if it is easy. "It also fails on another day" fits everything.

Write the prediction down before you measure. Afterwards, everything seems to have been obvious.

## Four levers

Most hardware questions can be divided with a few levers:

| Lever | If the failure changes, think of | Note |
|---|---|---|
| Slower clock | Setup type; also jitter, droop | Not a same-edge hold violation |
| Higher voltage: failure goes away | Slow logic, floor | Usually not hold |
| Higher voltage: failure appears | Hold, protection circuit, noise from stronger edges | Usually not setup |
| Temperature | Compare both directions (chapter 36) | Speed, leakage or a mechanical contact |
| Swap parts | Follows the chip, the board or the place | Where to look next |

"Suggests" is the right word. A slower clock also reduces power and heat. One lever changes several things.

**Before you exchange chips,** switch the power off and wait until all supplies have fallen to 0 V. Follow the static (ESD) rules of your laboratory, for example a tested wrist strap. A discharge that you cannot feel can damage a chip.

**The A-B-A rule.** Change something and the failure disappears: this is not yet a proof. Change it *back*. If the failure returns, the change matters. If it does not return, something else happened in the meantime.

## Correlation and cause

If the failure rate and the temperature rise together, heat may be the cause. Or a heavy program causes both, the heat and the failure. To decide, change *one* of them: heat the chip from outside, with the program stopped.

## Cause, repair and root cause

There are usually several levels:

1. The bit was sampled wrong.
2. Because the setup slack was negative.
3. Because the supply dipped by 60 mV.
4. Because all units started at once.
5. Because nobody checked this change of firmware against the droop limit.

Where do we stop? For the repair, level 4 may be enough. To prevent the next one, level 5 matters. The "why" question is asked until the answer is something that we can change.

## Case 1: The counter that loses events

*All three cases are invented.*

**Symptom.** A counter of pulses from a light sensor shows about 1 in 10,000 too few. The pulses are at least 40 ns long. The chip's clock has a period of 30 ns.

**Explanations.** (a) The input is not synchronized: metastability. (b) Some pulses are too short to be seen. (c) Two pulses are too close together. (d) Software loses counts while reading.

**Predictions for "use pulses of 100 ns with large gaps":** (a) errors stay, (b) and (c) errors disappear, (d) errors stay.

**Result:** errors stay. (b) and (c) are out. This fits the calculation: 40 ns is longer than 30 ns, so each pulse meets at least one clock edge.

**Next test, for (a) and (d):** read the counter only once, at the end. (a) errors stay, (d) errors disappear.

**Result:** no errors in 10 million pulses. The hardware counts correctly. Software reads and then clears the counter with two separate accesses. A pulse between them is lost. The repair: never clear; calculate the difference to the last value.

**Lesson.** The most "electrical" idea, metastability, was attractive and wrong. A cheap test removed it.

## Case 2: Good in the morning

**Symptom.** A test station finds 0 to 1 % failures in the morning and 6 % in the afternoon. The failing test is a frequency test at the limit.

**Explanations.** (a) Afternoon parts are worse. (b) The room is warmer. (c) The station drifts. (d) Another person works differently.

**Test 1.** Take 20 good parts of the morning and test them again in the afternoon: 2 fail. (a) is not needed as an explanation.

**Test 2.** Record room temperature, chip temperature and voltage at the socket, all day.

| Time | Room | Chip | Voltage at the socket |
|---|---|---|---|
| 9:00 | 21 °C | 60 °C (controlled) | 0.748 V |
| 15:00 | 26 °C | 60 °C (controlled) | 0.741 V |

The chip temperature is controlled and equal. But the voltage is 7 mV lower.

**Is 7 mV enough?** The known sensitivity: 1 mV changes Fmax by 0.15 %. So 7 mV is about 1 %. The parts near the limit then fail. The size fits.

**Test 3.** Raise the voltage in the afternoon by 7 mV: failures return to 1 %. Lower it in the morning by 7 mV: 6 %. The A-B-A rule is satisfied, in both directions.

**Root cause.** The supply regulates its output at the instrument, not at the socket. So every loss on the way is missing at the socket. The copper of the cable cannot explain 7 mV: 5 °C more raise its resistance by only about 2 %. The engineers measure along the path and find a worn connector. Its loss grows from 3 mV in the morning to 10 mV in the afternoon. Replace the connector, and use remote sensing (chapter 29).

## Case 3: The fix that did not fix

**Symptom.** A link has an error every 20 minutes on average. An engineer changes the driver setting. For the next hour, no error. "Fixed."

**Think in numbers.** Assume that the errors are independent and come at a constant rate $\lambda$ while the conditions stay the same. Then the probability of no error in a time $t$ is $e^{-\lambda t}$. The average alone is not enough: errors that come in bursts leave much longer quiet times, so look at the times in the log first.

Here $\lambda$ is 3 per hour, and the probability of a quiet hour by chance is $e^{-3}$ = 5 %. This is weak evidence for a repair, but not nothing. How many settings had been tried before? Ten. If we try ten useless settings, one hour each, the probability that at least one shows zero errors is

$$
1 - 0.95^{10} = 1 - 0.60 = \res{40\ \%}
$$

So "success" with one of ten settings is no surprise at all.

**Better.** Run the "fixed" setting for 5 hours: 15 errors expected without a real improvement. At the old rate, the chance of seeing zero is $e^{-15}$, about 3 in 10 million. A quiet run is strong evidence against the old rate under these assumptions. Did the setting cause the change? Go back to the old setting and then to the new one again (A-B-A). In addition, measure something continuous, such as the eye width. It shows an improvement in minutes and not in hours.

**Result.** After 5 hours: 14 errors. Nothing was fixed. The eye width had not changed either.

## Official term or teaching label?

- **Common:** root cause, failure mode (what is seen) and failure mechanism (the physical reason), regression (something that worked before and fails after a change), A-B-A or ABA test, 5 whys.
- **Teaching label:** "levers".
- **Careful:** "root cause found" is a strong claim. Reserve it for a cause that can be switched on and off and explains the size of the effect.

## What software sees

- A failure report without versions, conditions and raw data costs days. Automate the collection.
- Keep logs of *passing* runs too. Without them you cannot see the difference.
- "Cannot reproduce" is not a result. Write how long, how many parts and under which conditions you tried.

## Check yourself

<div class="quiz">

**1.** Why is "where does it *not* fail?" a useful question?

- [ ] It keeps the report positive
- [ ] It shows which boards can be shipped
- [ ] The difference to the good cases limits the causes

<details><summary>Answer</summary>

- [ ] Its value is technical.
- [ ] A board that does not fail today may still have the problem.
- [x] A cause must explain both groups.

</details>

</div>

<div class="quiz">

**2.** What does A-B-A add to a simple before-and-after comparison?

- [ ] The effect returns with the change
- [ ] Twice as much data for the average
- [ ] A second cause

<details><summary>Answer</summary>

- [x] So it is not chance or a drift.
- [ ] More data at B alone would not exclude a drift.
- [ ] It tests one cause more strictly.

</details>

</div>

<div class="quiz">

**3.** A test fits all your explanations. What is it worth?

- [ ] It proves all of them
- [ ] It does not help to decide between them
- [ ] It makes the most likely one certain

<details><summary>Answer</summary>

- [ ] They cannot all be the cause.
- [x] A useful test has different results for different causes.
- [ ] It raises none above the others.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the data.** Two chips (X, Y) and two boards (1, 2) give these error counts: X on 1: 0; X on 2: 85; Y on 1: 0; Y on 2: 91. What follows?

- [ ] Board 2 is broken
- [ ] Chip Y is worse than chip X
- [ ] The errors follow board 2 or its surroundings

<details><summary>Solution</summary>

- [ ] Its supply, cable, position or temperature may differ. Exchange those next.
- [ ] Both have no errors on board 1, and 85 against 91 is a small difference.
- [x] Both chips show it.

The errors follow **board 2**, for both chips. It does not follow that board 2 is broken. Its *surroundings* may differ: supply, cable, position, temperature. Exchange those next. Also, only two chips were used, and both could be fine on board 2 if they had more margin.

</details>

</div>

<div class="quiz">

**2. Calculate.** A system fails once every 4 hours on average. Assume independent failures at a constant rate, here 0.25 per hour (the link in Case 3 had 3 per hour). How long must a repaired system run without a failure until chance is below 5 %? Below 1 %? Round up to the next half hour. ($e^{-3}$ = 5 %, $e^{-4.61}$ = 1 %.)

- [ ] 4 and 18.5 hours
- [ ] 12 and 18.5 hours
- [ ] 80 and 400 hours

<details><summary>Solution</summary>

- [ ] After 4 hours, chance is still 37 %.
- [x] 3 and 4.61 times the average time between failures, rounded up to the next half hour.
- [ ] This divides by 5 % and 1 %. The probability falls much faster.

$$
\begin{aligned}
\text{time for 5 \%} &= 3 \times 4\ \text{hours} = \res{12\ \text{hours}} \\[4pt]
\text{time for 1 \%} &= 4.61 \times 4\ \text{hours} = 18.44\ \text{hours} \rightarrow \res{18.5\ \text{hours}}
\end{aligned}
$$

Always round **up** here. After 18.4 hours, the probability is $e^{-4.6}$ = 1.005 %, still slightly above 1 %.

If several repairs were tried, demand the stricter value. Better: find a stress that makes the original failure frequent, and test the repair there.

</details>

</div>

**3. Diagnose.** A chip fails at 0.75 V and passes at 0.80 V. At half the clock it still fails at 0.75 V. When hot, it passes at 0.75 V. The monitor says typical. Give two candidate mechanisms, one mechanism that you exclude, and the next test.

<details><summary>Solution</summary>

**Excluded, or very improbable:** an ordinary setup violation. Half the clock would give the path a whole extra period.

**Candidates:** a memory or latch with a voltage floor that is worse when cold; an analog block or level converter that does not start at low voltage when cold.

**Next:** which test and which address or block fails first? Run a memory test alone. Then start at 0.80 V and lower the voltage only after the start. If it then passes at 0.75 V, the problem is in *starting* and not in running.

</details>

[First milestone · solve the Board 7 case](index.html#end-task-the-board-that-needs-more-voltage)
