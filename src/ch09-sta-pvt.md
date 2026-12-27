# Static timing analysis and PVT

**Question:** a chip has millions of paths. How can all of them be checked, and under which conditions?

## Why not simulate everything?

A simulation shows what happens for *one* set of input values. The slowest path of an adder may need one special pair of numbers. With two 32-bit inputs there are $2^{64}$ pairs, so nobody can try them all.

**Static timing analysis (STA)** takes another way. It does not use input values. It adds the delays along every path between flip-flops, takes the maximum and the minimum, and calculates the two slacks of chapters 5 and 6. "Static" means that nothing is run.

This is fast and complete for the paths and rules it is given. It also has clear limits:

| STA answers | STA does not answer |
|---|---|
| Can the slowest and fastest data meet setup and hold? | Does the logic compute the right thing? |
| Which path has the least slack? | Is this path ever used in practice? |
| Do the paths meet *the rules we wrote*? | Were the rules right? |
| | Is a crossing between unrelated clocks safe? (chapter 8) |

## The delays are not fixed

The same gate has different delays in different chips and on different days. Three causes are grouped as **PVT**:

- **Process:** manufacturing is never perfectly equal, so some chips have faster transistors than others.
- **Voltage:** at a lower supply voltage, transistors usually deliver less current, and gates become slower.
- **Temperature:** it changes the delay too. The direction depends on the voltage: hot is often slower, but at low voltage *cold* can be the slower case.

A **corner** is one extreme combination, for example "slow process, low voltage". Tools repeat the whole analysis at several corners. Setup is usually worst where data paths are slow, and hold where they are fast. But clock paths change as well, so both checks are made at more than one corner.

Even inside one chip, two gates of the same type differ a little. This is **on-chip variation**. Tools include it by assuming the unlucky case: for setup, that the launch clock path is a bit slow while the capture clock path is a bit fast, and for hold the opposite.

One more item: the clock edge itself is not perfectly regular. It comes a little early or late from cycle to cycle, which is called **jitter**. The analysis subtracts a fixed amount for this and other unknowns, called **clock uncertainty**.

## Worked example: read a report

Timing tools print a table for each path. This one is **invented**, and simpler than a real one:

```text
SETUP CHECK    launch: count_reg    capture: sum_reg

  clock edge at launch                    0 ps
  clock-to-Q of count_reg      +50       50
  NAND                         +60      110
  wire                         +35      145
  adder                       +240      385      <- data arrival

  next clock edge                       500
  skew of capture clock        +10      510
  clock uncertainty            -20      490
  setup time of sum_reg        -30      460      <- data required

  slack = required - arrival            +75 ps   MET
```

Read it as a race. The upper half says when the data comes. The lower half says when it is needed. All delays are maximum values, because this is a setup check. Without the uncertainty, the slack would be +95 ps.

The report also shows where to work. The adder takes 240 of 385 ps. Saving 5 ps in the wire is not worth a discussion.

## Exceptions: telling the tool less

Some paths cannot fail, although their numbers look bad. The designer can write an exception:

- **False path:** this path never matters, so ignore it. Example: a setting that is written once before the block starts. This is right only if the setting is stable before the first clock edge that uses it, in every operating mode.
- **Multicycle path:** the result is used only after several cycles, so the setup check moves to a later edge. The path still has a setup check and a hold check. The edge for hold must be chosen with care too, because it is a separate check.

An exception removes a check or makes it easier. If it is wrong, the report stays clean and the chip fails. "All slacks are positive" therefore means "with the rules that we gave".

## What software sees

- **Limits in the data sheet**: a highest frequency for a voltage and temperature range. These are the conditions for which the timing was checked. Outside them, nothing is promised.
- **An order for changes.** When raising both clock and voltage, raise the voltage *first*. When lowering both, lower the clock first. Otherwise there is a moment with a fast clock and slow gates.
- **What prototypes do not show.** A normal logic simulation, or a prototype on programmable chips, runs the same *logic* as the final chip. It does not have the final chip's picosecond delays. Software that works there has not been tested for timing on the real chip.

## Check yourself

<div class="quiz">

**1.** Why does STA not need input values?

- [ ] It adds up delays along paths and looks at the extremes
- [ ] It tries all input values itself
- [ ] Input values do not affect timing

<details><summary>Answer</summary>

- [x] The result covers any data.
- [ ] There are far too many. STA does not simulate the logic.
- [ ] They do in the real chip. STA covers them with the extremes.

</details>

</div>

<div class="quiz">

**2.** Which delays belong to the data path in a hold report?

- [ ] Maximum
- [ ] Typical
- [ ] Minimum

<details><summary>Answer</summary>

- [ ] These belong in a setup report.
- [ ] A typical value does not cover the fastest case.
- [x] Hold fails when data comes too early.

</details>

</div>

<div class="quiz all">

**3.** A report shows no violations. Which problems can still exist? Select all that are true.

- [ ] Wrong logic
- [ ] A path marked as an exception by mistake
- [ ] A negative setup slack in a checked corner
- [ ] An unsafe clock domain crossing

<details><summary>Answer</summary>

- [x] STA checks when a value arrives, not whether it is right.
- [x] The tool was told not to look there.
- [ ] This would be in the report.
- [x] Two unrelated clocks have no fixed distance to check.

</details>

</div>

## Exercises

<div class="quiz">

**1. Read a report.** This invented report is for a hold check. Fill in the slack. Is it a violation, and what would you change?

```text
HOLD CHECK     launch: bit3_reg    capture: bit4_reg

  clock edge at launch                    0 ps
  clock-to-Q (minimum)         +25       25
  buffer (minimum)              +6       31
  wire (minimum)                +4       35      <- data arrival

  same clock edge                         0
  skew of capture clock        +10       10
  hold time of bit4_reg        +28       38
  clock uncertainty             +5       43      <- old data needed until

  slack = arrival - needed until          ?
```

- [ ] +8 ps, no violation
- [ ] -8 ps, use a slower clock
- [ ] -8 ps, add minimum delay to this path
- [ ] -8 ps, use a faster buffer

<details><summary>Solution</summary>

- [ ] For hold, the slack is arrival minus needed time: 35 - 43.
- [ ] The slack is right, but the report contains no clock period.
- [x] The new value comes 8 ps too early.
- [ ] Then the new value would come even earlier.

Slack = 35 - 43 = **-8 ps**: a violation. The new value comes 8 ps too early.

Notice the opposite sign of the subtraction. For hold, arriving *later* is good.

Repair: at least 8 ps of additional *minimum* delay in this path, for example another buffer, then check the setup slack of the paths that share it. Less skew would also help. A slower clock would not: the report contains no clock period.

</details>

</div>

<div class="quiz">

**2. Calculate two corners.** Take the path of chapter 6 with +10 ps skew: $T$ = 500, clock-to-Q 25/50, logic 10/425, setup 30, hold 28. In the slow corner, multiply clock-to-Q and logic delays by 1.1. In the fast corner, multiply them by 0.8. Keep setup, hold and skew constant (a simplification; real ones change too). Find the setup slack in the slow corner and the hold slack in the fast corner.

- [ ] Setup +5 ps, hold -3 ps
- [ ] Setup -42.5 ps, hold -10 ps
- [ ] Setup -45.5 ps, hold -2 ps
- [ ] Setup -52.5 ps, hold 0 ps

<details><summary>Solution</summary>

- [ ] These are the slacks with the normal values.
- [x] Slow: 510 - 552.5. Fast: 28 - 38.
- [ ] Setup and hold times are kept constant here. Only clock-to-Q and logic are multiplied.
- [ ] This leaves out the skew of +10 ps.

Slow corner:

$$
\begin{blocks}
\text{latest arrival} &= 1.1 \times (50 + 425) = 522.5\ \text{ps} \\
\text{setup slack} &= \term{510}{capture edge} - (\term{522.5}{arrival} + \term{30}{setup}) = 510 - 552.5 = \res{-42.5\ \text{ps}}
\end{blocks}
$$

Fast corner:

$$
\begin{blocks}
\text{earliest arrival} &= 0.8 \times (25 + 10) = 28\ \text{ps} \\
\text{hold slack} &= \term{28}{arrival} - (\term{28}{hold} + \term{10}{skew}) = 28 - 38 = \res{-10\ \text{ps}}
\end{blocks}
$$

With the normal values the slacks were +5 and -3 ps. Each check has its own dangerous corner. The normal values hide the setup violation completely, and they show a hold violation of only 3 ps instead of 10.

</details>

</div>

**3. Diagnose.** A path has $t_{\text{cq,max}}$ = 50 and $t_{\text{logic,max}}$ = 620 ps, with $T$ = 500, $t_{\text{setup}}$ = 30 and no skew or uncertainty. The designer marked it as a multicycle path with two cycles, and the report is clean. The product sometimes calculates wrong sums, but only in one operating mode. Calculate the slack with two cycles and with one. What do you suspect, and what do you ask?

<details><summary>Solution</summary>

| Time allowed | Setup slack |
|---|---|
| Two cycles | <span class="key">1,000</span> - 30 - (50 + 620)<br>= 970 - 670 = **+300 ps** |
| One cycle | <span class="key">500</span> - 30 - (50 + 620)<br>= 470 - 670 = **-200 ps** |

The exception is right only if the result is really used after two cycles. Suspect that in the failing mode it is used after *one* cycle. Then the true slack is -200 ps, and the tool was told not to look.

Ask: which circuit guarantees the second cycle, and is it active in every mode? As a test, run the failing mode with a period above 700 ps (50 + 620 + 30), if that is allowed. If the errors stop, this supports the idea. The repair is to correct the control logic or the path, and to remove or limit the exception.

</details>

## Looking ahead: when the wire leaves the chip

Everything so far happened inside one chip. Now let the wire between the two flip-flops run to *another* chip. The two questions stay the same: is the new data there in time, and does the old data stay long enough? Three things change.

- **The delay is not known in advance.** It depends on the board or package, and it can be longer than a clock period. Fast interfaces therefore often send a clock along with the data, so that both are late by a similar amount.
- **The sampling point is found by trying.** After power-on, the receiver moves its clock in small steps, notes where the data is correct, and chooses a point near the middle. This is the safe skew window of chapter 6, but measured on real hardware.
- **The result is a probability.** Noise and jitter blur the edges, so engineers speak about error *rates* and not only about pass and fail.

If you understand why +6 ps was the best choice between +5 and +7, you already know the main idea. Chapters 32 to 35 continue from here.

The timing part of the book ends here. The next chapters open the transistor, to find out *why* chips differ and why voltage and temperature matter.

[First milestone · step 9 of 14](process-corners.md)
