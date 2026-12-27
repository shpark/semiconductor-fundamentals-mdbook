# Binning, limits and yield

**Question:** every chip is a little different. How does a factory sell them under only two or three names?

## Sorting

After test, parts are sorted into **bins**. A bin is a group with the same decision: "sell as fast version", "sell as standard version", "reject: memory fault".

{{#include figures/bin-flow.html}}

Two systems often exist side by side:

- **Hard bin:** where the part physically goes, a tray or a tube.
- **Soft bin:** a finer code for the reason, for example "failed PLL lock".

**Yield** is the share of good parts:

$$
\text{yield} = \frac{\text{good parts}}{\text{tested parts}}
$$

In the figure: (420 + 440) / 1,000 = 86 %. But "yield" always needs a place: wafer test yield, final test yield, or all together. Yields of steps one after another are *multiplied*: 90 % and 95 % give 85.5 %.

## A bin is not a corner

A fast bin contains parts that passed a fast *test*. Many of them have fast transistors, but this is not the same:

- a part near FF may be rejected because it leaks too much;
- an SS part with a good critical path may pass the fast test;
- a slow bin can contain fast parts, if the market needs more standard parts and the factory labels them down.

So never conclude "bin 2 = SS".

## Test limits and the two mistakes

A test has a **limit**, for example "Fmax must be at least 2.0 GHz". The measurement has an error. Near the limit, two mistakes are possible:

| | Part is really good | Part is really bad |
|---|---|---|
| Test says pass | Correct | **Escape** (customer's problem) |
| Test says fail | **Overkill** (lost money) | Correct |

If we make the limit stricter, for example 2.05 GHz for a promise of 2.0 GHz, we get fewer escapes and more overkill. The difference between test limit and promise is again a **guardband**.

Escapes are counted in **DPPM**, defective parts per million.

A test can only find what it looks for. **Test coverage** says which part of the possible faults, *in a certain fault model*, a test would detect. "99 % coverage" is a statement about the model, not about all physical faults.

## Speed and leakage: two-sided selection

Fast parts often leak more. A product has a speed limit *and* a power limit. So good parts lie in a band between "too slow" and "too leaky". Some products use this: a leaky, fast part gets a lower voltage and reaches the same speed with acceptable power. A slow part gets a higher voltage. This is adaptive voltage for each part (chapter 30). It can raise the yield without changing the silicon.

## Worked example: move a limit

*Illustrative numbers.* Fmax of the parts follows a bell curve with a mean of 2.10 GHz and a sigma of 0.05 GHz. The promise is 2.0 GHz.

**Limit at 2.00 GHz.** This is 2 sigma below the mean. About 2.3 % fall below, on one side.

**Limit at 2.05 GHz** (guardband 0.05). This is 1 sigma below the mean. About 16 % fall below.

| Limit | Yield loss |
|---|---|
| Without guardband | 2.3 % |
| With guardband | 16 % |

About 13.6 % of all parts are rejected although they are better than 2.0 GHz at the time of the test. That is expensive. Is it wrong? It depends on why the guardband exists. If aging costs 0.03 GHz and the tester's error is ±0.02 GHz, it is needed.

Now improve the *tester* to ±0.005 GHz. The guardband can be 0.035 GHz, the limit 2.035 GHz, which is 1.3 sigma below the mean. About 9.7 % are lost. A better measurement brought back 6 % of the production.

## Official term or teaching label?

- **Common:** bin, hard and soft bin, yield, guardband, escape, overkill, DPPM, coverage, limit.
- **Company-specific:** bin numbers. "Bin 1" is often the best or first good bin, but this is only a habit.
- **Cp and Cpk** are numbers that compare the spread with the limits. Definitions exist in quality standards. Check which sigma is used.
- **Illustrative:** all shares and limits.

## Silicon validation case

*This case is invented.*

**Symptom.** Final test yield falls from 94 to 88 % in one week. Bin "PLL fail" grew from 1 to 7 %. The design team is asked to repair the PLL.

**First cut the data.** Do not look at the mean only. Split the PLL failures by lot, by tester, by test position (site) and by time.

| Split | Result |
|---|---|
| Lot | Similar in all five lots |
| Tester | Tester 3: 21 %. Testers 1 and 2: 1 % each. Tester 3 tests about 30 % of the parts |
| Site on tester 3 | Site 4: 80 %. Other sites: 1 to 2 % |

One place makes nearly all failures. The parts come from the same lots everywhere. So the *equipment* is suspicious, not the chip.

**Test.** Take 30 "PLL fail" parts from site 4 and test them on tester 1: 29 pass. One part also fails there.

**Cause.** A worn contact in the socket of site 4 disturbs the reference clock.

**Two follow-ups are easy to forget.** The one part that fails everywhere is really bad. And parts that *passed* at site 4 passed with a bad clock contact. They are probably fine, but did any other test there become weaker?

## What software sees

- A **speed grade** or bin stored in fuses. Firmware uses it to choose tables. It must have a safe answer for an unknown value.
- Characterization on one bin does not represent the others. Ask which bins the samples came from. Samples are often the best parts.
- A re-test that passes is not a proof that the part is good. A part that needs two tries is suspicious.

## Check yourself

<div class="quiz">

**1.** Three steps have yields of 90, 98 and 95 %. What is the total?

- [ ] 90 %
- [ ] 83.8 %
- [ ] 94.3 %

<details><summary>Answer</summary>

- [ ] This is the worst step alone. The others lose parts too.
- [x] The yields multiply.
- [ ] This is the average.

</details>

</div>

<div class="quiz">

**2.** A customer receives a bad part. Which of the two mistakes was it?

- [ ] An escape
- [ ] An overkill
- [ ] Both

<details><summary>Answer</summary>

- [x] Unless the part became bad later.
- [ ] This rejects a *good* part, and the customer never sees it.
- [ ] One part can be only one of them.

</details>

</div>

<div class="quiz all">

**3.** Why can a fast part be rejected? Select all that are true.

- [ ] It leaks too much
- [ ] It misses setup
- [ ] It violates hold

<details><summary>Answer</summary>

- [x] It can exceed the power limit.
- [ ] Fast gates help setup.
- [x] New data may come too early.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** What part of the parts that work at all goes to bin 1? If the 1.8 GHz test is removed and all 520 parts are sold as standard, what happens?

- [ ] 42.0 %; nothing, because the parts work
- [ ] 44.7 %; about 850 DPPM are shipped
- [ ] 44.7 %; about 85,000 DPPM are shipped

<details><summary>Solution</summary>

- [ ] This counts dead parts too, and 80 of the shipped parts would be too slow.
- [ ] 80 of 940 is 8.5 %.
- [x] 420 of 940, and 80 of 940.

420 / 940 = **44.7 %**. Without the second test, the 80 parts that are too slow are shipped: 80 of 940 parts, about 85,000 DPPM. The test costs seconds and is necessary.

</details>

</div>

<div class="quiz">

**2. Calculate.** 1,000 parts are tested, and 20 are really bad. The test finds 90 % of the bad ones and wrongly rejects 1 % of the good ones. How many are shipped, and how many of them are bad? In DPPM?

- [ ] 972 shipped, about 100,000 DPPM
- [ ] 972 shipped, about 2,060 DPPM
- [ ] 980 shipped, about 2,000 DPPM

<details><summary>Solution</summary>

- [ ] 10 % is the share of the *bad* parts that escape, not of the shipped ones.
- [x] 2 bad parts among 972.2.
- [ ] This leaves out the 9.8 good parts that are rejected and the 2 bad ones that pass.

| Parts | Rejected | Shipped |
|---|---|---|
| Bad | 18 (found) | 2 |
| Good | 9.8 (wrongly) | 970.2 |
| **Total shipped** | | **972.2** |

$$
\begin{aligned}
\text{bad share} &= \frac{2}{972.2} = 0.00206 \\[4pt]
&\approx \res{2{,}060\ \text{DPPM}}
\end{aligned}
$$

90 % detection sounds good, and 2,000 DPPM is far too many for most products.

</details>

</div>

<div class="quiz">

**3. Decide.** Management asks for more yield and proposes: "Test every failing part up to three times. If it passes once, ship it." What do you answer? What is a better way?

- [ ] Agree, if every part gets the same three tries
- [ ] Agree, but use five tries
- [ ] Refuse, and find out why parts fail the first time

<details><summary>Solution</summary>

- [ ] Being equal does not help: a marginal part passes once by chance.
- [ ] More tries let more bad parts escape.
- [x] A dirty contact can be cleaned, and marginal parts belong in a lower bin.

This adds escapes in a systematic way. A part near the limit passes by chance in one of three tries, and later fails at the customer. For contact problems, one re-test can be right, but then the reason must be known.

Better: record why parts fail the first time. If re-tested parts pass, find out whether it is the contact (clean it) or marginal parts (they belong in a lower bin). Measure the repeatability of the test, and choose the guardband from it. Allow a re-test only for defined failure types, and follow the share of re-tests over time.

</details>

</div>
