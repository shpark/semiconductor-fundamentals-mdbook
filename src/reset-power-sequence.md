# Power-up, reset and power gating

**Question:** at the first moment, no flip-flop holds a defined value. How does a chip begin?

## Chaos first

When the supply rises, every flip-flop falls into 0 or 1 by chance. Some chips prefer one side, but nobody promises it. **Reset** is a signal that brings the important flip-flops to known values. It must be active until the conditions for normal work are true:

1. all supplies are inside their limits;
2. the clock runs and is stable;
3. fixed settings, such as fuses, are loaded, if the logic needs them.

{{#include figures/power-sequence.html}}

**Power good** is a signal, usually from the regulator. It says that the voltage is above a limit. Like a lock bit (chapter 27), it says exactly what its rule says. Usually it is measured at the regulator, not at the chip.

## Why order matters

A chip often has several supplies: one for the core, one for inputs and outputs, one for analog blocks. The manual gives an order and limits. Reasons:

- With I/O power but no core power, the outputs may have no valid command. Some of them could drive by chance.
- A diode between two supplies may conduct if one is much higher than the other (chapter 11).
- Analog blocks may need a reference first.

The order for power-**down** is not always the exact reverse. Read both.

## Entering and leaving reset

An **asynchronous** reset works without a clock. This is good for entering reset: the clock may not run yet. But *leaving* is dangerous. If reset ends close to a clock edge, some flip-flops see this edge as their first, and others the next one (recovery and removal, chapter 8). The usual solution: reset becomes active at once, but its end passes through a synchronizer. "Assert asynchronously, release synchronously."

A chip has several kinds of reset. Names vary, but the levels are typical:

| Kind | What it clears |
|---|---|
| Power-on reset | All logic that has a reset. Memory contents are usually undefined until something writes them |
| Warm reset | Logic, but perhaps not debug information or memory contents |
| Block reset | One unit |

After a failure, *which* reset you use decides whether the evidence survives.

## Switching blocks off

**Clock gating** stops the clock of a block. Values stay, leakage stays. It returns within a few cycles.

**Power gating** disconnects the supply with large transistor switches. Leakage is almost gone, but so are the values. Three helpers are needed:

- **Isolation cells** hold the outputs of the dead block at a defined value, so that the living logic beside it does not see a floating voltage.
- **Retention flip-flops** save selected values in a small part that stays powered.
- A **sequence** controls the order.

Off: stop the clock, save, isolate, assert reset, switch off.
On: switch on (isolation and reset stay active), wait, end reset, restore, release isolation, start the clock.

Isolation normally ends only when the outputs of the block are correct, so after the restore. The exact order of the other middle steps depends on the design. The switches are turned on in groups. Otherwise the sudden charging current causes a droop in the neighbours (chapter 29).

## Worked example: is the reset long enough?

*Illustrative numbers.* The manual says: "Reset must stay active for at least 1 ms after all supplies are valid *and* for at least 100 clock cycles after the clock is stable."

In the figure: supplies valid (power good) at 5 ms, clock stable at 6 ms, reset released at 8 ms. The clock has 25 MHz.

After power good, at least 1 ms is needed:

$$
\begin{blocks}
\text{real} &= \term{8}{reset release} - \term{5}{power good} = \res{3\ \text{ms}}
\end{blocks}
$$

After the stable clock, 100 cycles of 40 ns are needed:

$$
\begin{blocks}
\text{needed} &= 100 \times 40\ \text{ns} = 4\ \text{µs} = 0.004\ \text{ms} \\
\text{real} &= \term{8}{reset release} - \term{6}{clock stable} = \res{2\ \text{ms}}
\end{blocks}
$$

Both times are long enough. Another board has a slower crystal circuit. Its clock is stable at 7.999 ms in cold conditions:

$$
\begin{aligned}
\text{real} &= 8.000 - 7.999 = 0.001\ \text{ms} \\
&= 1\ \text{µs} = \res{25\ \text{cycles}}
\end{aligned}
$$

The rule needs 100 cycles, so this is a **violation**.

The board will *mostly* start. A few flip-flops may not be cleared correctly. The result is a rare, cold-only, first-start-only failure: one of the hardest kinds to find later. The timing diagram shows it in one minute.

## Official term or teaching label?

- **Common:** power good, power-on reset, isolation, retention, clock gating, power gating, inrush current.
- **Names vary:** "cold", "warm", "soft", "hard" reset. Never assume; look at what is cleared.
- **Active low:** a signal that works when it is 0. Often written with a trailing N, a # or a bar over the name.

## Silicon validation case

*This case is invented.*

**Symptom.** After waking from sleep, a sound block sometimes plays noise. A full restart always repairs it. It happens in about 1 of 300 wake-ups, mostly on two of ten devices.

**Explanations.** (1) Retained values are damaged. (2) The block starts before its supply is stable. (3) Isolation is released too early, and a wrong value enters a neighbour. (4) Firmware does not write one register after waking.

**Tests.**

- After waking, read all 64 configuration registers and compare them with the saved values. In failing cases, 1 or 2 bits are wrong. In good cases, none.
- Which bits? Different ones each time, but always in retained registers. Registers that firmware writes itself are correct. Idea 4 does not explain random bits.
- Raise the *retention voltage* in sleep from 0.50 to 0.55 V: no error in 20,000 wake-ups. Lower it to 0.48 V: errors in 1 of 15.

**Statement.** "Bits in the retention flip-flops are lost, depending on the retention voltage. The two worst devices need more voltage to hold their values." This behaves like a Vmin problem for *holding* (chapter 37), not like a sequence problem.

**What we do not know yet.** Is the voltage at the block really 0.50 V during sleep, or is there a dip at the entry? Measure it before you change the specification.

## What software sees

- A **reset cause** register. Read and store it at the very start, before something clears it.
- After power gating, a block is like new. Drivers must write all settings again, except retained ones.
- Accessing a block that is off can hang the bus. Check its state first.
- For a failure analysis, prefer a warm reset that keeps the error registers.

## Check yourself

<div class="quiz">

**1.** Why should the end of an asynchronous reset be synchronized?

- [ ] So that reset also works without a clock
- [ ] So that all flip-flops leave reset at the same edge
- [ ] So that reset ends sooner

<details><summary>Answer</summary>

- [ ] The *start* of an asynchronous reset works without a clock.
- [x] With enough distance to this edge.
- [ ] It ends a little later.

</details>

</div>

<div class="quiz">

**2.** Which one keeps register values without helpers?

- [ ] Clock gating
- [ ] Power gating
- [ ] Both

<details><summary>Answer</summary>

- [x] The supply stays on.
- [ ] The values are lost, unless retention cells or a copy keep them.
- [ ] Without a supply, a flip-flop forgets.

</details>

</div>

<div class="quiz all">

**3.** What does "power good" not tell you? Select all that are true.

- [ ] The voltage at the chip
- [ ] Whether there are short dips
- [ ] Whether the regulator output has reached its range
- [ ] Whether the clock is stable

<details><summary>Answer</summary>

- [x] It watches the regulator output.
- [x] It reacts too slowly for them.
- [ ] This is exactly what it reports.
- [x] It knows nothing about the clock.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** Which condition comes last before reset is released, and what would you change if the start must be 1 ms faster?

- [ ] Power good; release reset at 5 ms
- [ ] The stable clock; release reset at 7 ms
- [ ] The stable clock; release reset at 6 ms

<details><summary>Solution</summary>

- [ ] The clock is not stable before 6 ms.
- [x] Both rules are still met, if 6 ms is the worst case for the clock.
- [ ] This leaves no time after the clock is stable, and it is more than was asked.

The last condition is the **stable clock at 6 ms**. Reset could be released at 7 ms: 2 ms after power good and 1 ms after the stable clock. Both rules are still met with margin, *if* 6 ms is the worst case for the clock. Check this at cold and with slow parts first.

</details>

</div>

<div class="quiz">

**2. Calculate.** A power-gated block has 20 nF of internal capacitance. It is charged to 0.8 V. What is the average current if it is charged in 10 ns? In 2 µs?

- [ ] 2 A, and 10 mA
- [ ] 1.6 A, and 0.8 A
- [ ] 1.6 A, and 8 mA

<details><summary>Solution</summary>

- [ ] This uses 1 V. The block is charged to 0.8 V.
- [ ] 2 µs is 200 times longer than 10 ns.
- [x] 16 nC in both cases.

$$
\begin{aligned}
\text{charge} &= 20\ \text{nF} \times 0.8\ \text{V} = 16\ \text{nC} \\[4pt]
\text{in 10 ns:}\quad \frac{16\ \text{nC}}{10\ \text{ns}} &= \res{1.6\ \text{A}} \\[4pt]
\text{in 2 µs:}\quad \frac{16\ \text{nC}}{2\ \text{µs}} &= 0.008\ \text{A} = \res{8\ \text{mA}}
\end{aligned}
$$

1.6 A in 10 ns could disturb the neighbours. Turn the switches on slowly, and wait before using the block.

</details>

</div>

**3. Diagnose.** A board starts 100 % of the time from the bench supply, and 97 % from the product's own power button. Firmware is the same. Name two differences and a measurement that shows both.

<details><summary>Solution</summary>

The **ramp** of the supply can differ: slower, in steps or with a dip when the load starts. And the **time between off and on** can differ: with a quick press, the capacitors are not empty, and the chip begins from a half-high voltage. A power-on reset circuit may not notice it.

Record all supplies, the clock and reset with an oscilloscope at one time, for a good and a bad start. Trigger on the button. Compare with the limits in the manual, not only with each other.

</details>
