# Glossary

The last column links to the chapter that explains the term.

| Term | Meaning | Chapter |
|---|---|---|
| Acceleration factor | How much faster a stress test ages a part than normal use | [40](aging-reliability.md) |
| Accuracy | Closeness of a measurement to the truth | [42](lab-measurement.md) |
| Activity factor | Here: average number of full up-and-down changes for each clock period | [14](leakage-switching-power.md) |
| ADC, DAC | Converter from voltage to number, and from number to voltage | [25](converters-sensors.md) |
| Aggressor, victim | Wire that causes crosstalk, and wire that receives it | [33](loss-crosstalk-isi.md) |
| Asynchronous FIFO | Buffer that is written with one clock and read with another | [8](ch08-metastability-cdc.md) |
| Bandwidth | Range of frequencies that a circuit or instrument passes well | [42](lab-measurement.md) |
| Bathtub curve | BER against sampling time; also failure rate against product life | [35](eyes-and-ber.md), [40](aging-reliability.md) |
| BER | Bit error rate: wrong bits divided by all bits | [35](eyes-and-ber.md) |
| Bin | Group of tested parts with the same decision | [39](binning-yield.md) |
| Body effect | Change of the threshold when source and body have different voltages | [13](threshold-voltage.md) |
| Break-even time | Shortest sleep for which switching off saves energy | [48](power-thermal/gating-retention.md) |
| Bring-up | Turning a new, unknown system into a working, known one | [41](bring-up.md) |
| BTI | Aging mechanism that slowly changes the threshold | [40](aging-reliability.md) |
| Buffer | Gate that copies a signal and adds delay or strength | [6](ch06-skew.md) |
| Burn-in | Running new parts hot and at raised voltage to find weak ones | [40](aging-reliability.md) |
| Capacitance | Charge needed for each volt on a wire or input | [1](ch01-gates.md), [21](resistor-capacitor-inductor.md) |
| Capture | Storing the value of D at a clock edge | [5](ch05-two-checks.md) |
| CDC | Clock domain crossing: a signal goes to an unrelated clock domain | [8](ch08-metastability-cdc.md) |
| Channel | Thin conducting layer under the gate of a transistor; also the path of a signal between chips | [12](mosfet.md), [33](loss-crosstalk-isi.md) |
| Characteristic impedance, Z0 | Ratio of voltage to current of a wave on a line | [32](transmission-lines.md) |
| Characterization | Measuring how a chip behaves across conditions, and where its limits are | [36](pvt-temperature-inversion.md) |
| Clock domain | All flip-flops whose clocks have a known relation | [8](ch08-metastability-cdc.md) |
| Clock gating | Stopping the clock of a block | [31](reset-power-sequence.md) |
| Clock-to-Q delay | Time from the clock edge to the change of Q; has a minimum and a maximum | [4](ch04-setup-hold.md) |
| Clock uncertainty | Fixed amount subtracted from slack for jitter and other unknowns | [9](ch09-sta-pvt.md) |
| CMOS | Logic built from two complementary kinds of transistor switch | [1](ch01-gates.md) |
| Comparator | Circuit that says which of two voltages is higher | [24](comparators-vref.md) |
| Confidence | How often a statistical method gives a true statement | [44](validation-statistics.md) |
| Contamination delay | Minimum time before an output may start to change; also "minimum delay" | [2](ch02-delay.md) |
| Corner | One extreme combination of process, voltage and temperature; a process corner names only the process part | [9](ch09-sta-pvt.md), [17](process-corners.md) |
| Coverage | Which conditions or modelled faults a test reaches | [39](binning-yield.md), [44](validation-statistics.md) |
| Critical path | Path with the smallest setup slack; it limits the clock | [5](ch05-two-checks.md) |
| Crosstalk | Disturbance of a wire by a neighbouring wire | [33](loss-crosstalk-isi.md) |
| Damping | Loss of energy that makes ringing stop | [22](rc-rlc-response.md) |
| Decibel, dB | Way to write a ratio; 6 dB is about half of a voltage | [33](loss-crosstalk-isi.md) |
| Decoupling capacitor | Small store of charge near a chip, for fast current changes | [29](power-delivery-ir-drop.md) |
| Depletion region | Zone at a PN junction without moving charges | [11](pn-junction.md) |
| Die | One chip on a wafer | [15](how-chips-are-made.md) |
| DLL | Delay-locked loop: controls a delay line to one clock period | [28](dll-delay-lines.md) |
| Doping | Adding a few foreign atoms to silicon to control its current | [10](semiconductors-doping.md) |
| Droop | Short dip of the supply after a change of the load | [29](power-delivery-ir-drop.md) |
| Duty cycle | Share of the period in which the clock is high | [45](capstone.md) |
| DVFS | Changing voltage and frequency with the workload | [30](dvfs.md) |
| Dynamic power | Power used when signals change | [14](leakage-switching-power.md) |
| Electromigration | Movement of metal atoms by current; can open a wire | [40](aging-reliability.md) |
| Equalizer | Circuit that partly undoes the loss of a channel | [34](drivers-termination-equalization.md) |
| Escape, overkill | Bad part that passes the test, and good part that fails it | [39](binning-yield.md) |
| ESD | Electrostatic discharge: a very short pulse of high voltage | [11](pn-junction.md) |
| Eye diagram | Many received bits drawn over each other | [35](eyes-and-ber.md) |
| False path | Path that the analysis is told to ignore | [9](ch09-sta-pvt.md) |
| Fan-out | Number of inputs that one output drives | [1](ch01-gates.md) |
| FF, SS, TT, SF, FS | Process corners; the first letter is commonly the NMOS, the second the PMOS | [17](process-corners.md) |
| Firmware | Software that controls hardware directly | [1](ch01-gates.md) |
| FIT | Failures in $10^9$ device-hours | [40](aging-reliability.md) |
| Flip-flop | Storage circuit that looks at its input at a clock edge | [3](ch03-latches-flops.md) |
| Fmax | Highest frequency at which a part passes a test | [37](vmin-fmax.md) |
| Forbidden window | *Teaching label:* the interval from setup to hold around an edge | [4](ch04-setup-hold.md) |
| Fuse | Memory element on the chip that is written once, usually in the factory | [17](process-corners.md) |
| Glitch | Short false pulse, caused by routes with different delays | [2](ch02-delay.md) |
| Global, local variation | Variation that moves a whole die, and variation between neighbours | [16](variation-sources.md) |
| Gray code | Number code in which one bit changes for each step | [8](ch08-metastability-cdc.md) |
| Guardband | Reserve for everything that a measurement did not include | [37](vmin-fmax.md) |
| Handshake | Transfer in which the receiver confirms, so that the sender can hold the value still | [8](ch08-metastability-cdc.md) |
| Hold slack | Time by which the fastest new data arrives after the hold requirement has ended | [5](ch05-two-checks.md) |
| Hold time | Time for which D must stay stable after the edge | [4](ch04-setup-hold.md) |
| Hole | Missing electron in a crystal bond, acts like a positive charge; also a failing area inside the pass region of a shmoo | [10](semiconductors-doping.md), [38](shmoo.md) |
| Hysteresis | Two different levels for rising and falling inputs | [24](comparators-vref.md) |
| Impedance | Ratio of voltage to current, also for changing signals | [21](resistor-capacitor-inductor.md) |
| Inductance | Property of a current loop that resists a change of current | [21](resistor-capacitor-inductor.md) |
| Interrupt | Signal that makes a processor stop and react | [2](ch02-delay.md) |
| IR drop | Voltage lost in the resistance of the supply path | [29](power-delivery-ir-drop.md) |
| ISI | Intersymbol interference: old bits disturb the present bit | [33](loss-crosstalk-isi.md) |
| Isolation cell | Holds the output of a switched-off block at a safe value | [31](reset-power-sequence.md) |
| Jitter | Small movement of a clock edge from its ideal place | [9](ch09-sta-pvt.md), [26](jitter.md) |
| Junction temperature | Temperature of the silicon | [36](pvt-temperature-inversion.md), [50](power-thermal/theta-and-temperatures.md) |
| Latch | Storage circuit that is open for a whole clock level | [3](ch03-latches-flops.md) |
| Latch-up | Unwanted conducting state between supply and ground | [11](pn-junction.md) |
| Launch | Sending a new value from a flip-flop at a clock edge | [5](ch05-two-checks.md) |
| Leakage | Current that flows although a transistor is off | [14](leakage-switching-power.md) |
| Level converter | Circuit that passes a signal between two supply voltages | [37](vmin-fmax.md) |
| Load line | Intended fall of the supply voltage with rising current | [29](power-delivery-ir-drop.md) |
| Long route, short route | *Teaching labels:* the slowest and the fastest path between two flip-flops | [5](ch05-two-checks.md) |
| Lot | Group of wafers made together | [16](variation-sources.md) |
| Metastability | Undecided state of a storage circuit, for a time that cannot be predicted | [8](ch08-metastability-cdc.md) |
| Mobility | How easily charges move through a material | [10](semiconductors-doping.md) |
| Monte Carlo | Calculating a circuit many times with random device values | [20](models-vs-silicon.md) |
| MOSFET | Transistor whose gate voltage controls the current from source to drain | [12](mosfet.md) |
| MTBF | Mean time between failures | [8](ch08-metastability-cdc.md) |
| Multicycle path | Path that is allowed more than one clock period | [9](ch09-sta-pvt.md) |
| NAND, NOR | "Not (A and B)", "not (A or B)" | [1](ch01-gates.md) |
| Offset | Constant error that averaging does not remove | [24](comparators-vref.md) |
| On-chip variation | Differences between equal gates in the same chip | [9](ch09-sta-pvt.md) |
| Overdrive | $V_{\text{GS}} - V_{\text{t}}$ of a transistor; also the input difference of a comparator | [12](mosfet.md), [24](comparators-vref.md) |
| Period, T | Time from one rising clock edge to the next | [3](ch03-latches-flops.md) |
| Pipelining | Cutting a path into stages with flip-flops | [7](ch07-violations.md) |
| PLL | Phase-locked loop: makes a fast clock that follows a slow, accurate one | [27](pll.md) |
| PN junction | Border between P-type and N-type silicon; conducts well in one direction | [11](pn-junction.md) |
| Power gating | Disconnecting the supply of a block | [31](reset-power-sequence.md) |
| Propagation delay | Maximum time until an output has settled | [2](ch02-delay.md) |
| PRBS | Pseudo-random bit sequence, a test pattern | [33](loss-crosstalk-isi.md) |
| PVT | Process, voltage, temperature | [9](ch09-sta-pvt.md) |
| Reconvergent paths | Routes that split and meet again | [2](ch02-delay.md) |
| Recovery, removal | Requirements for the release of a reset before and after a clock edge | [8](ch08-metastability-cdc.md) |
| Reflection | Part of a wave that returns where the impedance changes | [32](transmission-lines.md) |
| Register | Group of flip-flops with one clock; for software, storage with an address | [3](ch03-latches-flops.md) |
| Ring oscillator | Loop of inverting gates; its frequency shows how fast the gates are | [19](process-monitors.md) |
| Ringing | Voltage that swings around its final value | [22](rc-rlc-response.md) |
| Ripple | Small, regular movement of a supply voltage | [23](noise.md) |
| Rise time | Time of an edge, often from 10 % to 90 % | [22](rc-rlc-response.md) |
| RMS | Root mean square; for noise with a mean of zero, equal to sigma | [23](noise.md) |
| Rule of three | Zero failures in $n$ tests: the rate is below about $3 / n$ with 95 % confidence | [44](validation-statistics.md) |
| Safe skew window | *Teaching label:* range of skew for which setup and hold both pass | [6](ch06-skew.md) |
| Setup slack | Time by which the slowest new data is early enough | [5](ch05-two-checks.md) |
| Setup time | Time for which D must be stable before the edge | [4](ch04-setup-hold.md) |
| Shmoo plot | Map of pass and fail over two settings | [38](shmoo.md) |
| Sigma | Standard deviation, a measure of spread | [16](variation-sources.md) |
| Skew | Here: capture clock arrival minus launch clock arrival | [6](ch06-skew.md) |
| Skew lot, split lot | Lot in which some wafers are moved towards a corner on purpose | [18](skew-lots.md) |
| Slack | Time left over after a requirement is met | [5](ch05-two-checks.md) |
| STA | Static timing analysis: checking paths by adding delays, without input values | [9](ch09-sta-pvt.md) |
| Synchronizer | Flip-flops in a row that give an unrelated signal time to settle | [8](ch08-metastability-cdc.md) |
| TDR | Time-domain reflectometry: sends a step into a line and shows the echoes | [32](transmission-lines.md) |
| Temperature inversion | At low voltage, cold circuits are slower than hot ones | [36](pvt-temperature-inversion.md) |
| Termination | Resistance at an end of a line that prevents echoes | [32](transmission-lines.md), [34](drivers-termination-equalization.md) |
| Thermal resistance | Degrees of temperature difference for each watt | [14](leakage-switching-power.md), [49](power-thermal/heat-transfer.md) |
| Thermal runaway | Heat raises leakage, and leakage raises heat, without a stable end | [52](power-thermal/hotspots-runaway.md) |
| Threshold voltage, Vt | Gate voltage at which a transistor is said to turn on | [13](threshold-voltage.md) |
| Throttling | Reducing the work or the clock to limit heat or power | [53](power-thermal/throttling-capping-protection.md) |
| Time constant | $R\,C$; after this time, 63 % of a step is done | [22](rc-rlc-response.md) |
| Transparent | State of a latch in which Q follows D | [3](ch03-latches-flops.md) |
| Via | Vertical connection between two metal levels | [15](how-chips-are-made.md) |
| Violation | Negative slack; the captured value is not guaranteed | [5](ch05-two-checks.md) |
| Vmin | Lowest voltage at which a part passes a test | [37](vmin-fmax.md) |
| Vref | Reference voltage of a decision between 0 and 1 | [24](comparators-vref.md) |
| Wafer | Thin round slice of silicon on which many dies are made | [15](how-chips-are-made.md) |
| XOR | Output is 1 when the two inputs differ | [2](ch02-delay.md) |
| Yield | Good parts divided by tested parts | [39](binning-yield.md) |
