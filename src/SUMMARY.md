# Summary

[Introduction](README.md)

# Logic that takes time

- [From transistor to gate](ch01-gates.md)
- [Delay has a minimum and a maximum](ch02-delay.md)
- [Latches and flip-flops](ch03-latches-flops.md)

# One path, two checks

- [Setup, hold and clock-to-Q](ch04-setup-hold.md)
- [Setup slack and hold slack](ch05-two-checks.md)
- [Launch and capture skew](ch06-skew.md)

# When timing goes wrong

- [Violations and fixes](ch07-violations.md)
- [Metastability and clock domain crossing](ch08-metastability-cdc.md)
- [Static timing analysis and PVT](ch09-sta-pvt.md)

# Inside the transistor

- [Silicon and doping](semiconductors-doping.md)
- [The PN junction](pn-junction.md)
- [The MOSFET](mosfet.md)
- [Threshold voltage](threshold-voltage.md)
- [Leakage and switching power](leakage-switching-power.md)
- [How a chip is made](how-chips-are-made.md)

# Process variation

- [Why no two chips are equal](variation-sources.md)
- [Process corners: TT, SS, FF, SF and FS](process-corners.md)
- [Skew lots: making unusual chips on purpose](skew-lots.md)
- [Process monitors: asking the chip how fast it is](process-monitors.md)
- [Models and silicon](models-vs-silicon.md)

# Analog basics

- [Resistors, capacitors and inductors](resistor-capacitor-inductor.md)
- [Edges that crawl and edges that ring](rc-rlc-response.md)
- [Noise](noise.md)
- [Comparators and reference voltages](comparators-vref.md)
- [Converters and on-chip sensors](converters-sensors.md)

# Clock and power

- [Clocks and jitter](jitter.md)
- [The PLL](pll.md)
- [Delay lines and the DLL](dll-delay-lines.md)
- [Power delivery and IR drop](power-delivery-ir-drop.md)
- [DVFS: changing voltage and frequency](dvfs.md)
- [Power-up, reset and power gating](reset-power-sequence.md)

# Signals that leave the chip

- [When a wire becomes a line](transmission-lines.md)
- [Loss, crosstalk and memory of old bits](loss-crosstalk-isi.md)
- [Drivers, termination and equalization](drivers-termination-equalization.md)
- [Eye diagrams and bit error rate](eyes-and-ber.md)

# Silicon characterization

- [PVT and temperature inversion](pvt-temperature-inversion.md)
- [Vmin and Fmax](vmin-fmax.md)
- [Shmoo plots](shmoo.md)
- [Binning, limits and yield](binning-yield.md)
- [Aging and reliability](aging-reliability.md)

# Post-silicon validation in practice

- [First power-on](bring-up.md)
- [Measuring in the laboratory](lab-measurement.md)
- [Diagnosis: from symptom to cause](diagnosis.md)
- [How much testing is enough?](validation-statistics.md)
- [Capstone: the case of part 17](capstone.md)

# Going deeper: power

- [Where the watts go](power-thermal/power-budget.md)
- [Regulators and power rails](power-thermal/regulators-rails.md)
- [Clock gating, power gating and retention](power-thermal/gating-retention.md)

# Going deeper: heat and temperature

- [How heat leaves a chip](power-thermal/heat-transfer.md)
- [Junction, case, ambient and the thetas](power-thermal/theta-and-temperatures.md)
- [Heat takes time](power-thermal/thermal-time.md)
- [Hotspots, leakage and thermal runaway](power-thermal/hotspots-runaway.md)
- [Throttling, power capping and protection](power-thermal/throttling-capping-protection.md)

# Going deeper: measuring power and heat

- [Measuring power](power-thermal/measuring-power.md)
- [Measuring temperature](power-thermal/measuring-temperature.md)
- [Diagnosing power and thermal problems](power-thermal/power-thermal-diagnosis.md)
- [Experiment: power and temperature over time](power-thermal/thermal-lab.md)

# Practice

- [Experiment: move the clock edge](experiment.md)
- [Exit check](exit-check.md)

---

[Glossary](glossary.md)
[References](references.md)
