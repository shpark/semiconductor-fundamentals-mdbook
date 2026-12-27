# First power-on

**Question:** the first chips have arrived. The screen stays black. Where do you begin?

## The problem of the first day

In normal debugging, one thing is broken and everything else is trusted. On the first day of a new chip, *nothing* is trusted: the chip, the board, the firmware, the tools and the documents are all new.

**Bring-up** is the work of turning an unknown system into a known one, step by step. The central idea is a ladder: each step proves one thing, using only what was proved before.

{{#include figures/bringup-ladder.html}}

If step 6 fails, and steps 1 to 5 have been proved, the search is small. If you jump to step 7 and it fails, anything can be the cause.

## Before the chips arrive

Much can be done early:

- Write down the **expected value** for each step: every voltage, the current in reset, the ID number, the clock on the test output.
- Test the board without the chip, or with a dummy.
- Test the scripts and tools on an older chip or a simulation.
- Plan **visibility**: test pins, a serial output, a debug port, status registers.
- Decide the safe limits: maximum current, voltage and temperature. Set the current limit of the supply low.

The expected values must exist *before* the measurement. Otherwise every number looks plausible.

## The first power-on

Before you touch a board or a chip, follow the static (ESD) rules of your laboratory, for example a tested wrist strap and a grounded mat. A discharge that you cannot feel can damage a chip.

1. Measure the resistance from each supply to ground with the power off. Compare with the expected value, and with a second board.
2. Set a low current limit. Switch on one supply after the other, in the required order.
3. Look at the current. Zero is suspicious, and much too high is dangerous. Touch nothing with a finger. Use a thermal camera or a sensor. If the current reaches the limit, switch off and find the reason. Do not raise the limit only to make the voltage come up. If the current is below the limit but not as expected, find the reason before the next step.
4. Measure the voltages *at the chip*.
5. Check the reference clock, then reset.
6. Connect the debug port. Read the ID. Read it many times.

Take one photo or record for each step. In a week, nobody will remember what the current was "in the beginning".

## Good habits

- **Change one thing at a time**, or at least write down all that you changed.
- **Use slow and safe settings first:** low clock, nominal voltage, room temperature, simple modes.
- **A second sample early.** One dead chip says little. Two chips with the same behaviour say a lot.
- **Prove that your test can fail.** Read a register that must be different. Disconnect the cable. If the "pass" stays, the test does not test.
- **Keep one working combination** untouched: board, chip, firmware version. It is your reference.

## Worked example: is the current right?

*Illustrative numbers.* The core supply is 0.80 V. In reset, the clock is off. The design team expects 35 mA of leakage at 25 °C for a typical part, and between 15 and 90 mA for the corners.

Board 1 shows 41 mA. That is inside the range: go on. Board 2 shows 260 mA.

What could it be? Calculate the resistance that would take the difference:

$$
\begin{aligned}
\text{extra current} &= 260 - 41 \approx 220\ \text{mA} \\[4pt]
\text{resistance} &= \frac{0.80\ \text{V}}{0.22\ \text{A}} = \res{3.6\ \text{Ω}}
\end{aligned}
$$

A solder bridge usually has far less than 1 Ω, and it would take the current up to the limit of the supply. A leaky fast part would be at most 90 mA. A block with a running clock could take 200 mA.

**Test.** Hold the external clock at a constant level. The current falls to 47 mA. So 213 mA were *dynamic*: something runs although the chip should be in reset. On board 2, the reset pin is at 1.1 V instead of 0 V. Its pull-down resistor has a wrong value.

Three simple measurements found a board error, before anybody opened the firmware.

## Official term or teaching label?

- **Common:** bring-up, first silicon, smoke test (first power-on), debug port, JTAG (a standard serial test access port), errata (list of known chip errors).
- **Teaching label:** "ladder of proofs".
- **Varies:** where bring-up ends and *validation* and *characterization* begin. A useful distinction: bring-up asks "does it work at all?", validation "does it work as promised everywhere?", characterization "where are the limits?".

## Silicon validation case

*This case is invented.*

**Symptom.** The debug tool reads the ID of a new chip as 0x3456789A. The document says 0x1A2B3C4D. The team suspects that the factory delivered the wrong chip.

**Look at the number first.** 0x3456789A is exactly *twice* 0x1A2B3C4D. In binary, doubling moves all bits by one place. A wrong chip would hardly have this ID by chance. So the chip probably sends the right bits, and the tool takes each one at the wrong moment.

**Use the ladder.** Steps 1 to 3 again: supplies correct, clock present, reset released. Good.

**Make the tool prove itself.** Connect the data output of the tool directly to its data input. It reads its own data back correctly. The tool works.

**Look with an oscilloscope.** The chip sends the highest bit first and changes its output just after the rising clock edge. (This invented port is not JTAG. JTAG sends the lowest bit first and changes its output after the falling edge, which avoids this problem.) The tool samples at the same rising edge, but its own clock path is late. It already sees the *next* bit. This gives a shift by one place.

**Read slower?** At half the clock frequency, the result is the same. This is a hold problem between two devices: the period is not in the equation (chapter 5). When the tool samples at the falling edge, it reads 0x1A2B3C4D, 1,000 times out of 1,000.

**Lesson.** "The tool shows a wrong number" was a fact. "It is the wrong chip" was an interpretation. A wrong value often contains a hint: shifted, inverted, all 0 or all 1 each point to different causes.

## What software sees

- The first program should be tiny: write a counter to a fixed address, toggle a pin. No library, no interrupt, no cache.
- Store progress codes ("checkpoint 0x23") in a register or memory that survives a warm reset.
- Time limits for every wait loop. A program that waits forever tells nothing.
- One program version for all boards, with its version number readable in the log.

## Check yourself

<div class="quiz">

**1.** Why should the expected value be written down before the measurement?

- [ ] The report needs two values
- [ ] Otherwise one easily accepts whatever is measured
- [ ] It makes the measurement more accurate

<details><summary>Answer</summary>

- [ ] A value filled in afterwards satisfies the form but not the purpose.
- [x] Afterwards, almost every value looks plausible.
- [ ] The measurement stays the same. Your judgement improves.

</details>

</div>

<div class="quiz">

**2.** The first program hangs. What do you check before the source code?

- [ ] The compiler version
- [ ] The timing of the external interface
- [ ] Supplies, clock, reset, debug access and memory

<details><summary>Answer</summary>

- [ ] This is still on the software side. The lower steps are not proven yet.
- [ ] The first program usually does not need it.
- [x] Everything the program stands on.

</details>

</div>

<div class="quiz">

**3.** What is a quick way to prove that a test can fail?

- [ ] Break the condition on purpose
- [ ] Run it many times
- [ ] Run it on a second board

<details><summary>Answer</summary>

- [x] A wrong expected value, a disconnected cable or changed data.
- [ ] A test that always passes will pass again.
- [ ] If both boards are good, you learn nothing about the test.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the ladder.** An interface test at full speed fails. The team proved steps 1 to 4 and "saw that the processor starts". Which proof is missing?

- [ ] The clock
- [ ] The debug access
- [ ] The internal memory

<details><summary>Solution</summary>

- [ ] It belongs to the steps that were proved.
- [ ] It belongs to the steps that were proved.
- [x] The test program and its data are there, and a start uses only a small part of it.

Step 5, the **internal memory**. The test program and its data are in this memory. If it has errors, the interface test can report failures that are not from the interface. "The processor starts" is a weak proof, because it uses only a small part of the memory.

</details>

</div>

<div class="quiz">

**2. Calculate.** A supply has a current limit of 0.5 A and is set to 0.80 V. A board has a short of 0.2 Ω. Which voltage and which power do you see? Why is the low limit useful?

- [ ] 0.80 V and 0.4 W
- [ ] 0.10 V and 0.05 W
- [ ] 0.80 V and 3.2 W

<details><summary>Solution</summary>

- [ ] The supply cannot hold 0.80 V: this would need 4 A.
- [x] 0.5 A through 0.2 Ω. Without the limit it would be 3.2 W.
- [ ] This is the case without the limit.

Without the limit:

$$
\begin{aligned}
\text{current} &= \frac{0.80\ \text{V}}{0.2\ \text{Ω}} = 4\ \text{A} \\[4pt]
\text{power} &= 0.80 \times 4 = \res{3.2\ \text{W}}
\end{aligned}
$$

With the limit:

$$
\begin{aligned}
\text{voltage} &= 0.5\ \text{A} \times 0.2\ \text{Ω} = \res{0.10\ \text{V}} \\[4pt]
\text{power} &= 0.10 \times 0.5 = \res{0.05\ \text{W}}
\end{aligned}
$$

You see 0.10 V instead of 0.80 V, and the current at its limit. Only 0.05 W is turned into heat at the short, so little is damaged, and you can search calmly.

</details>

</div>

<div class="quiz">

**3. Decide.** Five new boards. Two work, three do not answer on the debug port. You have two hours before a meeting. Which action comes first?

- [ ] Rewrite the start code
- [ ] Exchange the chips
- [ ] Compare all supplies and the clock with a good board
- [ ] Look at the boards with a microscope

<details><summary>Solution</summary>

- [ ] The debug port works before any start code, and two boards run with the same code.
- [ ] It separates chip from board, but it costs time and can damage parts. Do the simple checks first.
- [x] It is quick, changes nothing and covers the lowest steps.
- [ ] This is without risk too, but slower and less certain than the supply check.

A good order: **b, d, e, c**, and not a.

(b) is quick, changes nothing and covers the lowest steps. (d) takes one minute and separates "slow or marginal" from "dead". (e) is also without risk. (c) separates chip from board, but costs time and can damage parts, so do it after the simple checks. (a) has no logical support: the debug port works before any start code, and two boards run with the same code.

In the meeting, report facts: "3 of 5 boards do not answer; supplies and clock are equal to the good ones; next step ...".

</details>

</div>
