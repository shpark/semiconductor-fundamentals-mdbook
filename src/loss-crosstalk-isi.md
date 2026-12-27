# Loss, crosstalk and memory of old bits

**Question:** the ends are matched and there is no echo. Why does a fast signal still arrive in a bad shape?

## Loss grows with speed

A real wire takes energy from the wave. Two effects matter:

- **Skin effect:** fast-changing current flows only in a thin layer near the surface of the metal. The useful cross-section is smaller, so the resistance is higher.
- **Dielectric loss:** the insulating material of the board warms up a little with each change of the field.

Both grow with frequency. A sharp edge contains high frequencies. If these are weakened more than the low ones, the edge becomes round and slow. The wire is a kind of filter.

Engineers express loss in **decibels (dB)**. This is a way to write a *ratio*. For voltages:

| Loss | Voltage that remains |
|---|---|
| 0 dB | 100 % |
| 3 dB | 71 % |
| 6 dB | 50 % |
| 12 dB | 25 % |
| 20 dB | 10 % |

The practical point: losses in series are *added* in dB. 6 dB and another 6 dB are 12 dB: half of a half is a quarter.

## Intersymbol interference

Suppose that the channel is so slow that a bit cannot reach its full value in one bit time. Then the voltage at the end of a bit depends on where it *started*, which means on the earlier bits. This is **intersymbol interference (ISI)**: old bits disturb the new one.

{{#include figures/isi-bits.html}}

ISI is not noise. The same pattern gives the same voltage every time. It is worst for a single 1 after many 0s, and for a single 0 after many 1s. This is why test patterns matter: a pattern 010101 may work, and 0000 1 0000 may fail.

## Crosstalk

Two neighbouring wires have capacitance and inductance between them. If one switches (the **aggressor**), it pushes a small pulse into the other (the **victim**).

Crosstalk grows with

- a shorter distance between the wires;
- a longer parallel route (up to a limit, for the noise at the near end);
- faster edges.

The near end is the end of the victim beside the aggressor's driver. The far end is the other end. Near-end noise stops growing when the parallel route is long enough.

There is also an effect on *time*. If the neighbour switches in the same direction, the victim's edge can become earlier or later, and in the opposite direction the reverse. Inside a chip, where the wire capacitance dominates, a neighbour in the opposite direction makes the victim slower. Crosstalk thus becomes jitter.

A useful test: change only the *neighbours'* data and keep the victim's data the same.

## Worked example: the lonely 1

*Illustrative numbers.* As in the figure, the voltage covers 60 % of the remaining distance in each bit time. The levels are 0 and 1 V, and the decision level is 0.50 V.

**A lonely 1 after many 0s:**

$$
\begin{blocks}
\text{voltage} &= \term{0}{start} + \term{0.60}{part covered} \times (\term{1}{target} - \term{0}{start}) = \res{0.60\ \text{V}} \\
\text{margin} &= \term{0.60}{voltage} - \term{0.50}{decision level} = \res{0.10\ \text{V}}
\end{blocks}
$$

The other cases work in the same way:

| Case | Voltage | Margin |
|---|---|---|
| Lonely 1 after many 0s | **0.60 V** | **0.10 V** |
| A 1 after a 1 | 0.60 + 0.60 x (1 - 0.60)<br>= **0.84 V** | 0.84 - 0.50<br>= **0.34 V** |
| Lonely 0 after many 1s | 1 - 0.60 x (1 - 0)<br>= **0.40 V** | 0.50 - 0.40<br>= **0.10 V** |

The worst margin is 0.10 V, although the driver sends a full volt. Now add crosstalk of 0.04 V and a Vref error of 0.03 V: 0.03 V remain for noise. With 5 mV RMS, this is 6 sigma: about one error in a billion of such worst-case bits (chapter 23).

**Faster by one third.** Each bit now lasts only 3/4 as long. With the same time constant, the part that is *not* covered grows from 0.40 to $0.40^{3/4}$ = 0.503, so only 49.7 % is covered. A lonely 1 reaches 0.497 V, just below the decision level, and can be read as 0. A 1 after a 1 still reaches at least 0.747 V, a margin of about 0.25 V. The link now fails for some patterns, not for all.

## Official term or teaching label?

- **Common:** ISI, crosstalk, aggressor, victim, near-end and far-end crosstalk (NEXT, FEXT), insertion loss (the loss of the whole path from start to end), dB, skin effect.
- **Watch the sign:** loss is sometimes given as +6 dB of loss, sometimes as -6 dB of gain. Both mean 50 %.
- **Different formula for power:** a power ratio of one half is 3 dB, and a voltage ratio of one half is 6 dB.
- **Illustrative:** "60 % in each bit" is a simple model of a channel with one time constant.

## Silicon validation case

*This case is invented.*

**Symptom.** Lane 3 of an 8-lane connection passes when it is tested alone, and fails when all lanes run.

**Explanations.** (1) Crosstalk from lanes 2 and 4. (2) A supply droop when all lanes switch. (3) A software error in the distribution of data to lanes.

**Design the test so that the ideas differ.** Lane 3 always sends the same critical pattern. The other lanes change:

| Active lanes | Total activity | Errors in lane 3 |
|---|---|---|
| 3 | low | 0 |
| 3 + 2 and 4 | low | 180 |
| 3 + 0, 1, 5, 6, 7 | higher | 0 |
| all | highest | 210 |

Five distant lanes cause no error, although they use more power than two near ones. So the total current (idea 2) is not the main reason. The *neighbours* matter: crosstalk. Lane distribution is excluded, because the same software sends the same pattern in all rows.

**One more test.** Shift the neighbours' edges by half a bit relative to lane 3. If the errors disappear, the disturbance arrives near the sampling time.

**Open.** Is it the wires on the board or those in the package? A board with greater spacing, or a measurement at another point, can tell.

## What software sees

- A memory test with only 0x55 and 0xAA is weak. Use patterns with long runs and single bits, and patterns in which neighbours change together and against the victim.
- **PRBS**, a pseudo-random bit sequence, contains many combinations and is easy to check. "PRBS7" contains runs of up to 7 equal bits, "PRBS31" up to 31. A longer one stresses slow channels more.
- Log *which bit* and *which data* failed. "3 errors" loses the most valuable information.

## Check yourself

<div class="quiz">

**1.** How do you distinguish ISI from random noise?

- [ ] ISI is always larger
- [ ] ISI repeats with the same pattern
- [ ] ISI disappears with averaging

<details><summary>Answer</summary>

- [ ] Either can be larger.
- [x] Noise changes from time to time.
- [ ] Noise does. ISI stays, because it repeats exactly.

</details>

</div>

<div class="quiz">

**2.** Two pieces of a channel have 4 dB and 8 dB loss. What remains of the voltage?

- [ ] 6 %
- [ ] 40 %
- [ ] 25 %

<details><summary>Answer</summary>

- [ ] This is the share of the *power*.
- [ ] This is the second piece alone.
- [x] 12 dB together, twice 6 dB.

</details>

</div>

<div class="quiz">

**3.** Which pattern is critical for a slow channel?

- [ ] A single different bit after a long run of equal bits
- [ ] A long run of equal bits
- [ ] 0 and 1 alternating

<details><summary>Answer</summary>

- [x] The voltage starts far away and has only one bit time to move.
- [ ] The voltage has time to arrive.
- [ ] The voltage stays near the middle, so each bit starts from nearer.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read the figure.** What is the received voltage of the last 0, and what would two more 0s before it do?

- [ ] 0.38 V, a wrong decision; two more 0s would not change it
- [ ] 0.38 V, a right decision; two more 0s would bring it near 0
- [ ] 0.38 V, a right decision; two more 0s would raise it

<details><summary>Solution</summary>

- [ ] It is below 0.50 V, so it is a 0.
- [x] The bits before decide where the voltage starts.
- [ ] More 0s give the voltage more time to fall.

0.38 V, below 0.50 V, so it is correctly a 0, with 0.12 V of margin. If more 0s came before it, the start voltage would be low already, and the value would be near 0. The bits before decide.

</details>

</div>

<div class="quiz">

**2. Calculate.** In another channel, 70 % of the distance is covered in each bit. What is the margin of a lonely 1 with a decision level at 0.50 V, and which bits suffer if the level is wrongly set to 0.56 V?

- [ ] 0.20 V, the lonely 0
- [ ] 0.70 V, the lonely 1
- [ ] 0.20 V, the lonely 1

<details><summary>Solution</summary>

- [ ] Its margin becomes better: 0.26 V.
- [ ] This is the voltage. The margin is its distance from the level.
- [x] Its margin falls to 0.14 V, and the worse one decides.

| | Lonely 1 | Lonely 0 |
|---|---|---|
| Voltage | 0.70 V | 0.30 V |
| Margin, level at 0.50 V | 0.20 V | 0.20 V |
| Margin, level at 0.56 V | 0.14 V | 0.26 V |

The lonely 1 suffers. The better margin of the 0 does not help, because the worse one decides.

</details>

</div>

**3. Diagnose.** A link has errors only for the data word 0x00000001 when it follows many zeros. It fails more at higher speed and less with a shorter cable. The error count does not change when the neighbouring cables are switched off. Which effect, and which two repairs?

<details><summary>Solution</summary>

A lonely 1, more errors at higher speed and with a longer cable: **ISI** from loss. The neighbours do not matter, so it is not crosstalk.

Repairs: equalization (next chapter), a lower data rate, a shorter or better cable. Check also that Vref is in the middle, because a high Vref harms exactly the lonely 1. Try the lonely 0 as a comparison: if it has no errors at all, Vref is suspicious.

</details>
