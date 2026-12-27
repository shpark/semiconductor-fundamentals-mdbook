# DVFS: changing voltage and frequency

**Question:** a phone shows a clock most of the day. Why should its processor always run as if it were playing a game?

## The idea

At a lower voltage, gates are slower, so the clock must be slower too. But the energy for each operation falls with the *square* of the voltage (chapter 14). So when there is little work, it pays to go down with both.

**DVFS** means *dynamic voltage and frequency scaling*. The chip has a list of allowed pairs, often called **operating points**:

| Point | Voltage | Frequency |
|---|---|---|
| Low | 0.60 V | 0.6 GHz |
| Middle | 0.70 V | 1.0 GHz |
| High | 0.80 V | 1.6 GHz |

*(Illustrative values.)* Each pair must be safe for the slowest allowed chip at the worst allowed temperature. Some products use a different voltage for each chip, based on its monitors or on stored test results. This is **adaptive voltage scaling (AVS)**. The general idea is the same.

## The order is a safety rule

**Up: voltage first, then frequency. Down: frequency first, then voltage.**

{{#include figures/dvfs-order.html}}

The rule keeps one condition true at every moment: *the voltage is high enough for the present clock*. In the wrong order, there is a time with a fast clock and slow gates. That is a setup violation in many paths at once.

"Voltage first" also means *wait until it has arrived*. The regulator receives a command, for example over a slow serial bus. Then the voltage rises with a limited **slew rate**, and then it settles.

$$
\begin{aligned}
\text{waiting time} &= \text{bus time} + \frac{\text{change}}{\text{slew rate}} \\
&\quad + \ \text{settling time}
\end{aligned}
$$

## Worked example 1: how long to wait

*Illustrative numbers.* From 0.70 V to 0.80 V. The regulator changes 5 mV per µs. The command takes 8 µs on the bus. Settling takes 10 µs.

$$
\begin{blocks}
\text{ramp} &= 100\ \text{mV} / (5\ \text{mV per µs}) = 20\ \text{µs} \\
\text{total} &= \term{8}{bus} + \term{20}{ramp} + \term{10}{settling} = \res{38\ \text{µs}}
\end{blocks}
$$

A fixed wait of 40 µs is just enough here. If another board uses a regulator with 2.5 mV per µs, the ramp takes 40 µs, and the total is 58 µs. The same firmware then switches the clock while the voltage is still rising. It may work on fast chips and fail on slow ones. A "voltage ready" signal or a reading of the voltage is better than a fixed time.

## Worked example 2: is slow always cheaper?

A job needs 1.6 billion clock cycles. $a\,C$ = 1 nF (activity factor times capacitance, chapter 14). Leakage power is 0.10 W at 0.80 V and 0.06 W at 0.70 V.

High takes 1.0 s and Middle takes 1.6 s. The energy is dynamic power plus leakage power, multiplied by the time:

| Point | Dynamic power | Energy |
|---|---|---|
| **High** | 1 nF x 0.80²<br>x 1.6 GHz<br>= 1.024 W | (1.024 + 0.10)&nbsp;W<br>x 1.0 s<br>= **1.124 J** |
| **Middle** | 1 nF x 0.70²<br>x 1.0 GHz<br>= 0.490 W | (0.490 + 0.06)&nbsp;W<br>x 1.6 s<br>= **0.880 J** |

Middle saves 22 % of the energy and takes 60 % longer.

Now add another part of the system, a display or memory of 0.5 W, that must stay on until the job is done:

$$
\begin{blocks}
\text{High} &= \term{1.124}{chip} + \key{0.5 \times 1.0}{other part} = \res{1.624\ \text{J}} \\
\text{Middle} &= \term{0.880}{chip} + \key{0.5 \times 1.6}{other part} = \res{1.680\ \text{J}}
\end{blocks}
$$

Now High wins. "Finish quickly and sleep" is called **race to idle**. The right choice depends on the *whole* system.

## Things that must follow

A new operating point can also change:

- waiting cycles of memories, which may need more time at a low voltage;
- delay codes that mean a part of a clock period (chapter 28);
- the memory supply, which may be separate and must stay within a certain distance of the logic supply;
- timers that count this clock.

## Official term or teaching label?

- **Common:** DVFS, operating point, slew rate, AVS, race to idle.
- **Names vary:** "P-state", "OPP", "performance level" are used in different software worlds.
- **Illustrative:** all tables, and one constant value for $a\,C$.

## Silicon validation case

*This case is invented.*

**Symptom.** A device hangs once in about 5,000 changes from Middle to High. It never hangs when it stays in High for a week.

**What does this say?** The point High itself is good. The *transition* is suspicious.

**Explanations.** (1) The clock rises before the voltage has arrived. (2) The clock switch makes a short pulse. (3) The voltage overshoots. (4) A program error happens between two processors.

**Measurement.** An oscilloscope shows the voltage at the chip and a test pin that firmware sets just before the clock change. Trigger on the hang. In normal cases the voltage is at 0.80 V. In the failing case it is at 0.785 V and still rising.

**Why only sometimes?** The bus to the regulator is shared with a battery monitor. If this one is active, the command waits up to 15 µs. Firmware starts its timer when it *writes the command into a queue*, not when the command has been sent.

**Test.** Make the bus always busy. The hang rate rises from 1 in 5,000 to 1 in 40. Start the timer after the bus reports "done": no hang in 200,000 changes.

**Lesson.** A rare error became frequent when the suspected cause was made *stronger*. That is a good way to test an idea about a rare failure.

## What software sees

- Every step can fail: bus error, no "ready", no PLL lock. Define what happens then. Usually: stay at the slow clock.
- Two parts of the software must not change the point at the same time.
- Test *transitions*, not only points: up, down, quickly repeated, under load, hot and cold.

## Check yourself

<div class="quiz">

**1.** Why is the frequency lowered first on the way down?

- [ ] The PLL needs the high voltage to lock
- [ ] The high voltage must still be there while the clock is fast
- [ ] It saves more energy

<details><summary>Answer</summary>

- [ ] The reason lies in the logic paths.
- [x] Otherwise slow paths miss setup.
- [ ] The order is about safety, not energy.

</details>

</div>

<div class="quiz">

**2.** A firmware function "set voltage" returns immediately. What must you check?

- [ ] Whether the register holds the new value
- [ ] Whether the clock has changed
- [ ] Whether the voltage has really arrived

<details><summary>Answer</summary>

- [ ] The command was accepted, but the rail may still be moving.
- [ ] The clock must wait for the voltage.
- [x] The return may only mean that the command was accepted.

</details>

</div>

<div class="quiz">

**3.** When does race to idle win?

- [ ] A large constant power can be switched off after the job
- [ ] Dynamic power is the largest part
- [ ] The job has no deadline

<details><summary>Answer</summary>

- [x] A short run then pays it for a shorter time.
- [ ] Then a lower voltage saves more.
- [ ] Then slow and low voltage is possible, and often better.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** How long is the wait after the voltage has reached 0.80 V on the way up, and what could go wrong if the clock changed at 20 µs?

- [ ] 10 µs; slow paths would miss hold
- [ ] 10 µs; slow paths would miss setup
- [ ] 40 µs; slow paths would miss setup

<details><summary>Solution</summary>

- [ ] Too little voltage makes gates slow, and slow paths are a setup problem.
- [x] At 20 µs the voltage is only 0.75 V.
- [ ] The voltage arrives at 30 µs. The wait begins there.

From 30 to 40 µs: **10 µs**. At 20 µs the voltage is halfway, 0.75 V. The clock of 1.6 GHz needs 0.80 V in the table. Slow paths would miss setup.

</details>

</div>

<div class="quiz">

**2. Calculate.** Compare dynamic power at Low and High in the table, with the same $a\,C$. Compare also the dynamic *energy for one cycle*.

- [ ] Power 2.7 times, energy 1.8 times
- [ ] Power 4.7 times, energy 4.7 times
- [ ] Power 3.6 times, energy 1.3 times
- [ ] Power 4.7 times, energy 1.8 times

<details><summary>Solution</summary>

- [ ] 2.7 is the ratio of the frequencies. The voltage counts too.
- [ ] Each cycle is also shorter at High.
- [ ] The voltage enters with its square.
- [x] High also does 2.7 times the work each second.

$$
\begin{aligned}
\text{power, Low} &= 0.60^2 \times 0.6 = 0.216 \\[4pt]
\text{power, High} &= 0.80^2 \times 1.6 = 1.024 \\[4pt]
\text{power ratio} &= \frac{1.024}{0.216} = \res{4.7} \\[4pt]
\text{energy ratio, one cycle} &= \frac{0.64}{0.36} = \res{1.8}
\end{aligned}
$$

High uses 4.7 times the power, but it also does 2.7 times the work each second. For each cycle it needs 1.8 times the energy.

</details>

</div>

<div class="quiz">

**3. Decide.** A new version of the firmware reduces the fixed wait from 40 to 25 µs "because all 20 test devices pass". The regulator is that of example 1. What do you answer?

- [ ] Accept: 20 devices are enough
- [ ] Accept, if the regulator reaches 0.785 V by then
- [ ] Refuse: the full change needs 38 µs

<details><summary>Solution</summary>

- [ ] They pass because they have margin. The margin belongs to the rare slow chips.
- [ ] It does, and that is 15 mV too little for the clock.
- [x] Use the "ready" signal or a faster slew rate if the time must be shorter.

The calculation says 38 µs for the full change. After 25 µs, 8 µs have gone to the bus and 17 µs to the ramp: the voltage is at 0.70 + 17 x 0.005 = 0.785 V. The clock then starts with 15 mV too little, runs through the rest of the ramp, and gets no settling time.

The 20 devices pass because they have margin: they are perhaps not the slowest chips, nor at the worst temperature. The margin that is used up belongs to the rare chips. If a shorter time is needed, use the "ready" signal or a faster slew rate, and test with slow parts.

</details>

</div>
