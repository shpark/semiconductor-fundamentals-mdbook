# Metastability and clock domain crossing

**Question:** what if the input has no relation to the clock at all?

## A button does not know your clock

Until now, data came from a flip-flop with the same clock, so we could calculate its arrival. A person who presses a button does not wait for a clock edge. Sooner or later, the change falls into the forbidden window of chapter 4. No calculation can prevent it.

All flip-flops that share a clock, or have clocks with a known relation, form a **clock domain**. A signal that goes from one domain to an unrelated one makes a **clock domain crossing (CDC)**. Buttons, sensors and other chips with their own clock are all outside your domain. A signal with no fixed relation to your clock is called **asynchronous**.

## Balanced on a hilltop

The storage loop of chapter 3 has two stable states, like a ball in one of two valleys. Between them is a hilltop. If D changes at a very unlucky moment, the loop may start almost exactly on the top. It falls to one side in the end, but nobody can say when, or to which side.

This condition is called **metastability**. While it lasts, Q may have a voltage in the middle, or change late. Two gates that read this Q may even disagree about its value.

```text
CLK        _____~~~~~~~~~~~~~~~__________
D          ____~~~~~~~~~~~~~~~~~~~~~~~~~~     changes inside the window
Q normal   ______~~~~~~~~~~~~~~~~~~~~~~~~     new value, on time
Q late     ______????????~~~~~~~~~~~~~~~~     undecided for a while, then 1
Q late     ______????????________________     undecided for a while, then 0
```

Both final values are acceptable for a button: this edge or the next one, it does not matter. The danger is the *undecided time*.

## The two-flip-flop synchronizer

We cannot prevent metastability. We can **wait**. The chance that the loop is still undecided falls very quickly with time. So let one flip-flop take the risk, and let a second one look at the result a full cycle later.

```text
                  +------+   s1   +------+   s2
 async input ---->| FF 1 |------->| FF 2 |-------> rest of the logic
                  +------+        +------+
                     |               |
 clock --------------+---------------+         nothing else may use s1
```

This is the **two-flip-flop synchronizer**. It makes failure rare. It does not make it impossible. The price is a delay of one to two cycles, and it is not always the same number.

## How rare? A worked example

A common model for the mean time between failures (MTBF) is

```text
MTBF  =  exp(tr / tau)  /  (Tw x f_clock x f_data)
```

- **exp(x)** is e to the power x, with e = 2.718. It grows very fast: each extra tau of settling time multiplies the MTBF by about 2.7.
- **tr** is the time available to settle: roughly the period minus clock-to-Q and the setup time of FF 2.
- **tau** and **Tw** describe the flip-flop: how fast it decides, and how wide its critical window is.
- **f_data** is how often the input changes per second.

Invented values: tau = 10 ps, Tw = 20 ps, f_clock = 1 GHz, f_data = 100 million changes per second. The two settling times are chosen freely, as if slow wires and cells used up the rest of the period.

```text
Tw x f_clock x f_data  =  20e-12 x 1e9 x 1e8  =  2e6 per second

tr = 200 ps:   exp(20) = 4.85e8    MTBF = 4.85e8 / 2e6  = 243 s         about 4 minutes
tr = 400 ps:   exp(40) = 2.35e17   MTBF = 2.35e17 / 2e6 = 1.2e11 s      about 3,700 years
```

Twice the settling time did not give twice the safety. It gave about 500 million times more, because time is in the exponent. For the same reason, a third flip-flop is a cheap improvement for very fast clocks. An average is not a guarantee, though: a failure can still happen on the first day.

## One bit is easy. Several bits are not

A synchronizer may deliver a change one cycle earlier or later. For one bit this is harmless. For a number made of several bits, some bits may arrive in one cycle and the others in the next. For one cycle you then read a number that never existed.

| What must cross | Usual method |
|---|---|
| One slow level (button, "ready") | Two-flip-flop synchronizer |
| A short pulse | Change a level for each event (toggle) and synchronize that, or use a handshake |
| A value of several bits, sometimes | **Handshake:** hold the value still, synchronize one "valid" bit, wait for an acknowledgement |
| A counter that moves by one | **Gray code**, in which only one bit changes for each step |
| A stream of data | **Asynchronous FIFO**: a small buffer that is written with one clock and read with the other. Its position counters cross in Gray code |

## Reset has the same problem

A reset may begin at any time. The dangerous moment is its *end*. If it is released close to a clock edge, some flip-flops may start one cycle before others, or become metastable. A flip-flop therefore has two more requirements: **recovery time**, how long before a clock edge the reset must be released, and **removal time**, how long after an edge it must stay active. They are like setup and hold, but for the end of reset.

The usual solution: let reset begin immediately, but pass its *release* through a synchronizer in each clock domain.

## What software sees

- **Errors that are rare, random and hard to repeat.** They follow the activity of the asynchronous signal.
- **Torn values.** A 32-bit processor reads a running 64-bit counter in two halves. If the counter rolls over between the two reads, the halves do not belong together. A common software answer is to read high, low and high again, and repeat if the two high values differ. The problem is the same as in this chapter: several bits, no common moment.
- **Bounce is something else.** A mechanical button closes and opens several times in a few milliseconds. A synchronizer does not remove this. Software or a slow filter must do it.

## Check yourself

1. Does a two-flip-flop synchronizer prevent metastability?
2. Why must nothing else use the signal s1?
3. Why does Gray code help a counter that crosses clock domains?

<details><summary>Answer</summary>

1. No. The first flip-flop can still become metastable. The circuit gives it time to settle, so the undecided value very rarely reaches the rest of the logic.
2. s1 may still be undecided. Two users might read two different values.
3. Only one bit changes for each step. If it is seen early or late, the reader gets the old or the new number, and both are real values.

</details>

## Exercises

**1. Read the waveform.** A 3-bit counter goes from 3 (binary 011) to 4 (binary 100). The three wires have slightly different delays. One character is 1 ps. An unrelated clock captures all three bits at 106 ps, marked with `^`. Ignore setup and hold.

```text
time (ps)   95   100 104  109
            |    |   |    |
bit 2       _____~~~~~~~~~~~~~~~
bit 1       ~~~~~~~~~___________
bit 0       ~~~~~~~~~~~~~~______
                       ^
```

(a) Which number is captured? (b) In Gray code, 3 is 010 and 4 is 110. Which numbers could be captured?

<details><summary>Solution</summary>

(a) At 106 ps, bit 2 has risen (at 100), bit 1 has fallen (at 104), and bit 0 has not fallen yet (109). The captured value is 101, which is **5**. The counter was never 5.

(b) Only bit 2 changes. Before its change you read 010, which is 3. After it, 110, which is 4. **Only 3 or 4** are possible, and both are real values.

</details>

**2. Calculate.** Use the model with tau = 10 ps, Tw = 20 ps and f_data = 1e8 per second. The clock is raised from 1 GHz to 2 GHz, and the time to settle falls from 400 ps to 150 ps. What is the new MTBF? What would a third flip-flop do?

<details><summary>Solution</summary>

```text
Tw x f_clock x f_data  =  20e-12 x 2e9 x 1e8  =  4e6 per second
exp(150 / 10)          =  exp(15)             =  3.27e6
MTBF                   =  3.27e6 / 4e6        =  0.82 s
```

From 3,700 years to less than one second. The doubled clock rate explains only a factor of 2. The rest comes from the lost settling time.

A third flip-flop adds roughly one more settling interval of 150 ps: exp(30) = 1.07e13, so MTBF is about 2.7e6 s, or 31 days. That is much better, but still poor for a product. It needs a fourth stage, a slower clock for the crossing, or a flip-flop with a smaller tau.

</details>

**3. Diagnose.** A block with an 800 MHz clock sends a pulse of one cycle to a block with a 200 MHz clock, through a two-flip-flop synchronizer. Software counts far fewer events than expected. Why? Which share would you expect to see? Propose a repair.

<details><summary>Solution</summary>

The pulse is 1 / 800 MHz = 1.25 ns wide. The slow clock looks only every 1 / 200 MHz = 5 ns. Most pulses begin and end between two looks. A synchronizer cannot show what its clock never saw.

If the pulses come at random moments, about 1.25 / 5 = **25%** are seen.

Repair: let the sender change a level (0 to 1, or 1 to 0) for each event. The level stays, so the receiver sees every change, if the events are far enough apart. If they are not, use a counter in Gray code or an asynchronous FIFO. More synchronizer stages would not help. They reduce metastability, and that is not the problem here.

</details>
