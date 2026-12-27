# The PLL

**Question:** the crystal gives 25 MHz and the processor needs 2,000 MHz. Who makes the missing edges?

## Follow the leader

Inside the chip, an oscillator can run at 2,000 MHz. But alone, its frequency changes with process, voltage and temperature, like the ring in chapter 19. The crystal is accurate but slow. A **phase-locked loop (PLL)** joins both: the fast oscillator is steered so that it follows the slow, accurate one.

{{#include figures/pll-loop.html}}

1. The fast output is divided by $N$. For $N$ = 80, one pulse comes for every 80 output cycles.
2. The **phase detector** compares this pulse with the reference. Which one comes first?
3. If the feedback is late, the oscillator is too slow. The detector says "faster". If it is early: "slower".
4. The **loop filter** smooths these commands.
5. The **controlled oscillator** changes its frequency. In analog PLLs it is a VCO, voltage-controlled oscillator. In digital ones it is often a DCO.

After some time, both pulses arrive together, again and again. The PLL is **locked**. Many PLLs first divide the reference by a number $M$. After lock,

$$
\text{output frequency} = \frac{\text{reference}}{M} \times N
$$

Many PLLs have one more divider after the output.

## Two choices that conflict

The loop has a **bandwidth**: how quickly it reacts.

- A **high** bandwidth follows the reference quickly. It locks fast and corrects its own oscillator's noise well. But it also copies the noise of the reference.
- A **low** bandwidth smooths the reference's noise. But it reacts slowly, and it corrects its own oscillator's errors less.

There is no best value for all uses. It depends on which source is noisier.

A second limit is the **range** of the oscillator. It may cover, for example, 1,500 to 3,000 MHz at one setting. A slow chip in a cold or hot corner has a shifted range. If the target lies outside, the loop pushes as hard as it can and never locks.

## What "locked" means

A **lock detector** is a circuit with a rule, for example: "the phase error was below 200 ps in 100 comparisons one after another". So a lock bit says exactly this, and no more. It does not say:

- that the frequency is the *intended* one: with a wrong $N$, the PLL locks perfectly to the wrong frequency;
- that jitter is small;
- that it will stay locked.

And while it was not locked, the output may have been *too fast*. Logic that runs on it can fail. So the clock is switched to the PLL only after lock.

## Worked example: settings and time

*Illustrative numbers.* Reference 25 MHz, target 2,000 MHz, $M$ = 1. The oscillator must run between 1,500 and 3,000 MHz.

$$
N = \frac{2{,}000}{25} = \res{80}
$$

The oscillator runs at 2,000 MHz, which is in range.

Now a target of 800 MHz. $N$ = 32 would need the oscillator at 800 MHz, which is out of range. Use an output divider $P$:

| $P$ | Oscillator | $N$ | In range? |
|---|---|---|---|
| 2 | 1,600 MHz | 64 | yes |
| 3 | 2,400 MHz | 96 | yes |

Both work. The manual or a jitter measurement decides which is better.

**Lock time.** The manual says: "at most 500 cycles of the reference". One cycle of 25 MHz is 40 ns. 500 x 40 ns = **20 µs**. If a board uses a 50 MHz crystal with $M$ = 1, the same rule gives 10 µs. If firmware waits for a fixed number of *processor* cycles instead, its waiting time changes with the processor clock. Poll the lock bit, with a time limit.

## Official term or teaching label?

- **Common:** PLL, phase detector, charge pump (turns the detector's commands into small currents), loop filter, VCO, DCO, lock, bandwidth, divider.
- **Letters vary:** the names $M$, $N$ and $P$ differ between chips. Some registers hold $N - 1$ or a coded value. This is a classic source of errors.
- **Simplified:** a whole-number $N$. *Fractional-N* PLLs change $N$ in time to reach values between.

## Silicon validation case

*This case is invented.*

**Symptom.** 2 of 200 chips do not start at -20 °C. The firmware log ends with "PLL lock timeout". At 25 °C all start.

**Explanations.**

1. The oscillator cannot reach the target frequency when cold in these chips.
2. Locking takes longer when cold, and the time limit is too short.
3. The reference clock is missing or weak when cold.

**Discriminating tests.**

- Measure the reference at the chip: present, with the correct amplitude. Idea 3 becomes unlikely.
- Extend the time limit from 50 µs to 50 ms. Still no lock. Idea 2 is out.
- Read the oscillator's control code, a register that shows how hard the loop pushes. It is at 255, its maximum. The loop wants to go faster, but cannot.

**Check with a changed target.** With $N$ reduced by 5 %, the PLL locks, and the code is 251. So the oscillator is only slightly too slow.

**Cause.** The configuration uses a "low range" setting for the oscillator that ends just above the target. On typical chips the code is about 200 at 25 °C. The slowest chips reach the end when cold, because this oscillator slows down at low temperature.

**Repair and proof.** Choose the next range. Then record the *control code* for all chips at both temperatures. The test is not "it locks", but "the code stays far from both ends".

## What software sees

A safe sequence:

1. Run on the slow, safe clock.
2. Program the dividers and the range while the PLL is off.
3. Switch the PLL on and wait for the time in the manual.
4. Poll the lock bit, with a time limit and an error path.
5. Measure the frequency with a counter, if possible. A count against the PLL's own reference checks only the dividers. To find a wrong reference, compare with a second, independent clock.
6. Switch the clock over, and only then raise the load.

To change the frequency, many PLLs need the way back: switch to the safe clock first. Also remember the voltage order (chapter 9).

A **sticky** "lock lost" bit keeps the information that lock was lost at some time, even if it came back. Read it when you see strange failures. Clear it after the start sequence, because it may be set during a normal start.

## Check yourself

<div class="quiz">

**1.** Reference 40 MHz, $M$ = 2, $N$ = 100. What is the output?

- [ ] 4,000 MHz
- [ ] 2,000 MHz
- [ ] 8,000 MHz

<details><summary>Answer</summary>

- [ ] The reference is divided by $M$ first.
- [x] 40 / 2 x 100.
- [ ] $M$ divides, it does not multiply.

</details>

</div>

<div class="quiz">

**2.** The lock bit is 1 and the frequency is wrong. How can this be?

- [ ] The lock bit is defective
- [ ] The oscillator is at the end of its range
- [ ] The dividers or the reference are not what we think

<details><summary>Answer</summary>

- [ ] It works. It only compares the two inputs of the loop.
- [ ] Then it could not follow, and the lock bit would be 0.
- [x] The PLL has locked correctly to the wrong target.

</details>

</div>

<div class="quiz">

**3.** Which PLL value shows an approaching range problem before it fails?

- [ ] The control voltage or control code
- [ ] The lock bit
- [ ] The output frequency

<details><summary>Answer</summary>

- [x] It comes near the end of its range first.
- [ ] It changes only when it is too late.
- [ ] The loop holds it at the right value until the range ends.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the block diagram.** The feedback pulse arrives *earlier* than the reference pulse. Is the output too fast or too slow, and what does the loop do? What happens if the feedback wire is broken?

- [ ] Too slow: the loop speeds it up. With a broken wire it runs at its lowest frequency
- [ ] Too fast: the loop slows it down. With a broken wire it runs at its lowest frequency
- [ ] Too fast: the loop slows it down. With a broken wire it runs at its highest frequency

<details><summary>Solution</summary>

- [ ] Early feedback means that the output is ahead.
- [ ] Without pulses, the detector thinks that the oscillator is too slow.
- [x] The loop pushes harder and harder for pulses that never come.

The feedback is early, so the output is too fast (or its phase is ahead). The loop slows the oscillator down.

With a broken feedback, no pulse comes. The detector thinks that the oscillator is far too slow and pushes it to its *highest* frequency.

</details>

</div>

<div class="quiz">

**2. Calculate.** A register NDIV holds $N - 1$. The reference is 25 MHz, $M$ = 1. A programmer writes 80 for 2,000 MHz. What frequency results? How large is the error in percent? Will the lock bit show it?

- [ ] 2,000 MHz, no error, lock bit 1
- [ ] 2,025 MHz, 1.25 % too fast, lock bit 0
- [ ] 1,975 MHz, 1.25 % too slow, lock bit 1
- [ ] 2,025 MHz, 1.25 % too fast, lock bit 1

<details><summary>Solution</summary>

- [ ] The register holds $N - 1$, so $N$ is 81.
- [ ] The loop follows $N$ = 81 correctly, so it locks.
- [ ] $N$ is one more than the register, not one less.
- [x] 25 x 81. A frequency counter shows the error.

$N$ = 81, so 25 x 81 = **2,025 MHz**, 1.25 % too fast. The lock bit is 1, because the loop works correctly. A frequency counter shows the error. Without it, the error appears as "mysterious" setup failures on a few slow chips.

</details>

</div>

**3. Diagnose.** During a stress test, the lock bit is always 1 when firmware reads it once per second. But the data link reports short bursts of errors. The sticky "lock lost" bit is 1. What do you know, what do you not know, and what do you do next?

<details><summary>Solution</summary>

Known: lock was lost at least once since the sticky bit was last cleared. A reading once per second can miss events of microseconds.

Not known: *when*. It may be from the start sequence.

Next: clear the sticky bit after the start, and check that it stays 0 when idle. Run the stress test and store the time of each error burst together with the bit. If they come together, look for the cause at the PLL: supply, reference, control code. If the bit stays 0 during bursts, the PLL lock is not the reason.

</details>
