# Glossary

The last column links to the chapter that explains the term.

| Term | Meaning | Chapter |
|---|---|---|
| Asynchronous FIFO | Buffer that is written with one clock and read with another | [8](ch08-metastability-cdc.md) |
| Buffer | Gate that copies a signal and adds delay or strength | [6](ch06-skew.md) |
| Capacitance | Charge needed for each volt on a wire or input | [1](ch01-gates.md) |
| Capture | Storing the value of D at a clock edge | [5](ch05-two-checks.md) |
| CDC | Clock domain crossing: a signal goes to an unrelated clock domain | [8](ch08-metastability-cdc.md) |
| Clock domain | All flip-flops whose clocks have a known relation | [8](ch08-metastability-cdc.md) |
| Clock-to-Q delay | Time from the clock edge to the change of Q; has a minimum and a maximum | [4](ch04-setup-hold.md) |
| Clock uncertainty | Fixed amount subtracted from slack for jitter and other unknowns | [9](ch09-sta-pvt.md) |
| CMOS | Logic built from two complementary kinds of transistor switch | [1](ch01-gates.md) |
| Contamination delay | Minimum time before an output may start to change; also "minimum delay" | [2](ch02-delay.md) |
| Corner | One extreme combination of process, voltage and temperature | [9](ch09-sta-pvt.md) |
| Critical path | Path with the smallest setup slack; it limits the clock | [5](ch05-two-checks.md) |
| False path | Path that the analysis is told to ignore | [9](ch09-sta-pvt.md) |
| Fan-out | Number of inputs that one output drives | [1](ch01-gates.md) |
| Firmware | Software that controls hardware directly | [1](ch01-gates.md) |
| Flip-flop | Storage circuit that looks at its input at a clock edge | [3](ch03-latches-flops.md) |
| Forbidden window | *Teaching label:* the interval from setup to hold around an edge | [4](ch04-setup-hold.md) |
| Glitch | Short false pulse, caused by routes with different delays | [2](ch02-delay.md) |
| Gray code | Number code in which one bit changes for each step | [8](ch08-metastability-cdc.md) |
| Handshake | Transfer in which the receiver confirms, so that the sender can hold the value still | [8](ch08-metastability-cdc.md) |
| Hold slack | Time by which the fastest new data arrives after the hold requirement has ended | [5](ch05-two-checks.md) |
| Hold time | Time for which D must stay stable after the edge | [4](ch04-setup-hold.md) |
| Interrupt | Signal that makes a processor stop and react | [2](ch02-delay.md) |
| Jitter | Small movement of a clock edge from cycle to cycle | [9](ch09-sta-pvt.md) |
| Latch | Storage circuit that is open for a whole clock level | [3](ch03-latches-flops.md) |
| Launch | Sending a new value from a flip-flop at a clock edge | [5](ch05-two-checks.md) |
| Long route, short route | *Teaching labels:* the slowest and the fastest path between two flip-flops | [5](ch05-two-checks.md) |
| Metastability | Undecided state of a storage circuit, for a time that cannot be predicted | [8](ch08-metastability-cdc.md) |
| MTBF | Mean time between failures | [8](ch08-metastability-cdc.md) |
| Multicycle path | Path that is allowed more than one clock period | [9](ch09-sta-pvt.md) |
| NAND, NOR | "Not (A and B)", "not (A or B)" | [1](ch01-gates.md) |
| On-chip variation | Differences between equal gates in the same chip | [9](ch09-sta-pvt.md) |
| Period, T | Time from one rising clock edge to the next | [3](ch03-latches-flops.md) |
| Pipelining | Cutting a path into stages with flip-flops | [7](ch07-violations.md) |
| Propagation delay | Maximum time until an output has settled | [2](ch02-delay.md) |
| PVT | Process, voltage, temperature | [9](ch09-sta-pvt.md) |
| Reconvergent paths | Routes that split and meet again | [2](ch02-delay.md) |
| Recovery, removal | Requirements for the release of a reset before and after a clock edge | [8](ch08-metastability-cdc.md) |
| Register | Group of flip-flops with one clock; for software, storage with an address | [3](ch03-latches-flops.md) |
| Safe skew window | *Teaching label:* range of skew for which setup and hold both pass | [6](ch06-skew.md) |
| Setup slack | Time by which the slowest new data is early enough | [5](ch05-two-checks.md) |
| Setup time | Time for which D must be stable before the edge | [4](ch04-setup-hold.md) |
| Skew | Here: capture clock arrival minus launch clock arrival | [6](ch06-skew.md) |
| Slack | Time left over after a requirement is met | [5](ch05-two-checks.md) |
| STA | Static timing analysis: checking paths by adding delays, without input values | [9](ch09-sta-pvt.md) |
| Synchronizer | Flip-flops in a row that give an unrelated signal time to settle | [8](ch08-metastability-cdc.md) |
| Transparent | State of a latch in which Q follows D | [3](ch03-latches-flops.md) |
| Violation | Negative slack; the captured value is not guaranteed | [5](ch05-two-checks.md) |
| XOR | Output is 1 when the two inputs differ | [2](ch02-delay.md) |
