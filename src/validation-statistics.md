# How much testing is enough?

**Question:** ten chips passed. What may we promise about the next million?

## Zero is not zero

"No failure in 10 parts" is a fact. "The failure rate is zero" is not. How large could the true rate be, without contradicting what we saw?

Suppose that 26 % of all parts were bad. The chance that 10 random parts are all good is

$$
\begin{aligned}
& 0.74 \times 0.74 \times \dots \ \text{(10 times)} \\
&\quad = 0.74^{10} = 0.049 \approx \res{5\ \%}
\end{aligned}
$$

So even with 26 % bad parts, one of twenty such tests shows ten good parts. Only rates *above* 26 % can be excluded with about 95 % confidence.

{{#include figures/zero-failures.html}}

## The rule of three

For larger numbers, a simple approximation works. After zero failures in $n$ tests, the true rate is below about

$$
\frac{3}{n}
$$

with 95 % confidence.

For $n$ = 100: 3 %. For $n$ = 1,000: 0.3 %. For small $n$ it is too rough: for 10 parts, it gives 30 % instead of 26 %.

Where does the 3 come from? If the tests are independent, all with the same small probability of failure, and we expect 3 failures on average, the probability to see none is $1 / e^3$ = 5 %.

The same works for time. If failures are independent and come at a constant rate $\lambda$, the probability of none in a time $t$ is $e^{-\lambda t}$. Failures that come in bursts break this assumption. Chapter 43 uses this to judge a repair.

If failures did appear, the limits are

| Failures seen | True expected number is below (95 %) |
|---|---|
| 0 | 3.0 |
| 1 | 4.7 |
| 2 | 6.3 |
| 3 | 7.8 |

Divide by $n$ to get the rate.

**"95 % confidence"** describes the *method*: if we always make such statements, they are right in at least 95 of 100 cases. It does not say that this one chip is good with 95 % probability.

## What counts as one test?

The rule needs **independent** and **representative** samples.

- 10 chips tested 100 times are not 1,000 chips. Repeats tell about the *noise* of each chip, not about the variation between chips.
- 1,000 chips from one lot are 1,000 chips, but only one lot.
- Engineering samples are often selected good parts.

Ask: *over which thing do I want to make a promise?* Over chips: many chips. Over lots: many lots. Over time: many hours. Over programs: many programs.

## Coverage: which boxes are empty?

Statistics does not help for conditions that were never tested. A **coverage matrix** shows them:

| | Cold | Room | Hot |
|---|---|---|---|
| Low voltage | 20 parts | 20 parts | - |
| Nominal | 20 parts | 200 parts | 20 parts |
| High voltage | - | 20 parts | 20 parts |

Two boxes are empty. The 200 parts in the middle do not fill them. Adding 1,000 more parts in the middle does not either.

Many failures need *two* conditions at once, for example low voltage and cold. A plan in which each condition is tested alone will miss them. If all combinations are too many, choose a set in which at least every *pair* of values appears once. This is **pairwise testing**.

## A margin tells more than a pass

"Pass" is one bit of information. "Passes with 42 mV of margin" is a number, and numbers can be averaged, compared and extended.

*Illustrative example:* 30 parts all pass at 0.70 V. The rule of three says only: fewer than about 10 % bad. But each part's Vmin was measured: mean 640 mV, sigma 9 mV. How many sigma is the limit of 700 mV away from the mean?

$$
\begin{blocks}
\text{distance} &= (\term{700}{limit} - \term{640}{mean Vmin}) / \term{9}{sigma} = 60 / 9 = \res{6.7\ \text{sigma}}
\end{blocks}
$$

This is far better evidence. It has a price: we must believe that the bell curve continues beyond 30 parts, and that no second group with another mechanism exists. A look at a **histogram** (how many parts have each value) can show a second hump.

## Worked example: plan a test

*Illustrative numbers.* We want to show with 95 % confidence that fewer than 1 % of start-ups fail. How many start-ups without a failure?

$$
\frac{3}{n} = 0.01 \quad \rightarrow \quad n = \res{300\ \text{start-ups}}
$$

At 20 s each: 100 minutes. This is easy. Now for 0.01 %: 30,000 start-ups, and 167 hours. With 10 boards in parallel: 17 hours.

But wait: 10 boards x 3,000 starts. If only one board in 30 has the weakness, 10 boards will probably not contain it: $(29/30)^{10}$ = 71 %. The number of starts is excellent, and the number of *boards* is weak. A better plan: 60 boards x 500 starts. The chance to miss such a board falls to $(29/30)^{60}$ = 13 %.

## Official term or teaching label?

- **Common:** confidence, sample, independent, representative, coverage, pairwise testing, histogram, outlier.
- **Rule of three:** a well-known approximation for zero events.
- **Company-specific:** the accepted confidence level, and what "coverage" counts.

## Silicon validation case

*This case is invented.*

**Symptom.** Validation: 40 parts, no failure, "passed". In production, 2 % of the parts fail the same function. "Validation was careless."

**Was it?** If 2 % are bad, the chance that 40 random parts are all good is $0.98^{40}$ = 45 %. Almost a coin toss. The validation did not make a mistake in the *test*. The mistake was in the *sentence*: "passed" was understood as "will not fail". The honest sentence was: "Zero failures in 40 parts. The true rate is below about 7.5 % with 95 % confidence."

**What could have helped?** Were margins recorded? Yes: a delay code, range 0 to 63. 38 parts were between 20 and 40. Two parts were at 58 and 61. Nobody had looked, because all "passed".

The failing production parts have the code 63, the end of the range. The two unusual parts were the visible edge of the problem.

**New rule for the team.** Report the distribution and the most extreme parts, not only pass or fail.

## What software sees

- Automated tests make large numbers cheap. Then the limit is usually the number of *different* chips, boards and conditions.
- Use random data and random timing, but store the **random seed**, the number that starts the random sequence. With it, the same sequence can be repeated.
- Count how often a condition really happened. "Tested during a frequency change" is true only if the log proves the overlap.

## Check yourself

<div class="quiz">

**1.** Zero failures in 600 tests. What can you claim with 95 % confidence?

- [ ] The rate is 0
- [ ] The rate is below 0.17 %
- [ ] The rate is below 0.5 %

<details><summary>Answer</summary>

- [ ] A small rate would look the same.
- [ ] This is 1 / 600. The rule of three uses 3 / 600.
- [x] For the tested conditions.

</details>

</div>

<div class="quiz">

**2.** Why are 100 repeats on one chip not 100 chips?

- [ ] They say nothing about other chips
- [ ] The chip becomes warm
- [ ] Repeats are less accurate

<details><summary>Answer</summary>

- [x] They show the variation of one chip in time.
- [ ] Even at constant temperature it is one chip.
- [ ] They may be very accurate, for this chip.

</details>

</div>

<div class="quiz all">

**3.** What does a histogram show that mean and sigma hide? Select all that are true.

- [ ] Two groups
- [ ] The centre of the data
- [ ] Single extreme parts

<details><summary>Answer</summary>

- [x] Their common mean may lie where no part is.
- [ ] The mean shows this.
- [x] They only make sigma a little larger.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** A colleague has tested 30 parts without a failure and wants to promise "less than 5 % bad". Is this supported? How many parts would be needed?

- [ ] Yes, 30 are enough
- [ ] No, 20 more are needed for 50 together
- [ ] No, 60 are needed

<details><summary>Solution</summary>

- [ ] The bar for 30 parts ends at 9.5 %.
- [ ] 3 / 50 is still 6 %.
- [x] 3 / 0.05, all without a failure.

No. The bar for 30 parts ends at 9.5 %. For 5 %: 3 / 0.05 = **60 parts** (exactly: 59) without a failure.

</details>

</div>

<div class="quiz">

**2. Calculate.** A lane is tested with $5 \times 10^{12}$ bits, and 2 errors appear. Is "BER below $10^{-12}$" shown with 95 % confidence?

- [ ] Yes, the measured BER is $4 \times 10^{-13}$
- [ ] Yes, the upper limit is $6 \times 10^{-13}$
- [ ] No, the upper limit is $1.26 \times 10^{-12}$

<details><summary>Solution</summary>

- [ ] The true value may be higher than the measured one.
- [ ] 3 / N is the rule for *zero* errors.
- [x] For two errors the limit is $6.3 / N$.

$$
\begin{aligned}
\text{measured} &= \frac{2}{5 \times 10^{12}} = \res{4.0 \times 10^{-13}} \\[4pt]
\text{upper limit} &= \frac{6.3}{5 \times 10^{12}} = \res{1.26 \times 10^{-12}}
\end{aligned}
$$

**Not shown.** The measured value is below $10^{-12}$, but the upper limit is above. About $6.3 \times 10^{12}$ bits with 2 errors would have been enough. Decide the length before the test.

</details>

</div>

<div class="quiz all">

**3. Decide.** You have 200 machine hours. Plan A: 5 parts x 40 hours at room temperature. Plan B: 50 parts x 4 hours, spread over cold, room and hot, and two voltages. For which questions is plan B better? Select all that are true.

- [ ] Do parts differ from each other?
- [ ] Does a slow memory leak stop the software after 10 hours?
- [ ] Does a failure depend on temperature or voltage?

<details><summary>Solution</summary>

- [x] It has ten times more parts.
- [ ] No run of plan B is this long.
- [x] Plan A has only one condition.

**B** is better for most questions: ten times more parts and six conditions. It finds differences between parts and condition-dependent failures.

**A** is better if the suspected failure needs *time*: a slow memory leak in the software, a drift, or an event that happens once a day. With 4 hours per part, B sees a daily event too, but only as single cases on different parts, and never a problem that needs 10 hours in one run.

A mix is sensible: 40 parts x 4 hours and 2 parts x 20 hours.

</details>

</div>
