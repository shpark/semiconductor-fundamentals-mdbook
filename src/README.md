# Digital Logic and Timing Fundamentals

Imagine a calculator that takes a photograph of its answer every ten nanoseconds. What happens if the last digit is still changing when the shutter opens? A digital circuit faces a similar problem every time it captures a result.

You will follow a signal through logic gates, see how a circuit stores a bit, and calculate how much time is left before a change can cause an error.

## Who this is for

You only need basic arithmetic and a little curiosity about how computers work. The examples introduce gates, clocks and registers as you encounter them. No programming or electronics experience is required.

## What you can do afterwards

- Read a timing diagram and say what a latch or a flip-flop will output.
- Compute setup slack and hold slack for one path, with clock skew.
- Explain why a slower clock repairs one kind of violation and not the other.
- Say why a signal from another clock domain needs special treatment.
- Read a small timing report, and know what it does not prove.

## Chapter map

| Part | Chapters | Question |
|---|---|---|
| Logic that takes time | 1-3 | Why is an output late, and how does a circuit remember? |
| One path, two checks | 4-6 | When is data too late, and when is it too early? |
| When timing goes wrong | 7-9 | How do we find, repair and prevent timing problems? |
| Practice | Experiment, exit check | Can you do it yourself? |

About 5 hours: 20 minutes for each chapter, and the rest for the exercises. **Do the exercises with paper.** Each chapter has three, with worked solutions: usually one drawing to read, one calculation, and one diagnosis or design decision.

## One set of symbols

| Symbol | Meaning | Chapter |
|---|---|---|
| T | Clock period | 3 |
| tcq_min, tcq_max | Clock-to-Q delay, minimum and maximum | 4 |
| tlogic_min, tlogic_max | Delay of the logic between two flip-flops | 5 |
| tsetup, thold | Setup time and hold time | 4 |
| tskew | Capture clock arrival minus launch clock arrival | 6 |

Times are in picoseconds (ps) unless stated. 1 ns = 1,000 ps. In waveforms, a low line is 0 and a high line is 1. Two parallel lines show a value that is steady, but may be 0 or 1. A vertical bar between them marks a change. A grey box means that the value may be changing. Thin dashed lines help you to compare times.

## How facts are labelled

- Definitions follow common textbook usage. See the [references](references.md) for further reading and the assumptions behind the examples.
- **All numbers are illustrative**, chosen for easy arithmetic. None describes a real process, cell library or product.
- **Teaching label** marks a name that this book uses for convenience and that you should not expect elsewhere.

## Licence

You may share and change the text and the figures if you name this book as the source ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). The interactive pages are under the MIT licence.
