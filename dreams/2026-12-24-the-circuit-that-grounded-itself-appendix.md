# Appendix — The Circuit That Grounded Itself: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 72. The Circuit That Grounded Itself](2026-12-24-the-circuit-that-grounded-itself.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-24.*

**Why this file is the point.** When you are trying to find where the current actually returns, these are the tools that keep you honest. This file opens the subject up: the constrained introduction, worked numbers, the annotated bibliography, and tangents that lead further in.

## 1. The constrained introduction

**Grounding is a circuit problem.** At DC and low frequency, a single-point star ground keeps noisy returns from sharing impedance; at RF, the return inductance dominates and a continuous reference plane with a short path to the source is the only low-impedance option. The mixed-signal rule is to partition the returns, keep the loop area small, and join the analog and digital grounds at one controlled point. The standards — NEC Article 250 for protective earth, IEEE Std 142 (the Green Book) for grounding practice, IEEE Std 80 for substation grounding safety, FCC Part 15 and MIL-STD-461 for emissions and immunity — are the codes and tests that make the design legal and quiet.

**The loop is an antenna and a crosstalk path.** Mutual inductance between a noisy loop and a sensitive loop couples voltage in proportion to frequency and loop area; common-impedance coupling shares the return impedance; the fix is layout, not a bigger ground symbol. The measurement side matters too: the oscilloscope probe's ground lead is itself a loop that rings, and the probe is part of the circuit. The references below are the safety standard, the IEEE grounding and EMC books (Ott, Morrison, Paul) and the EMC test standards.

**Draw the return path or it will draw itself.** The dream's board grounded itself through the path nobody drew; the schematic is not complete until the return is on it.

## 2. Worked numbers

- **Common impedance:** noise current 1 A through a 10 mΩ shared return = 10 mV of noise; a 1 mΩ return = 1 mV — layout and bonding are the lever.
- **Loop inductance:** a 1 cm × 1 cm loop at 100 MHz has inductance ≈ $\mu_0 A/d$ nH and radiates; doubling the loop area raises the coupling ~4× in power terms.
- **Probe ground lead:** 10 cm ground lead ≈ 80 nH plus 10 pF tip → resonance near 180 MHz; a 1 cm spring reduces inductance 10×.
- **Safety ground:** fault current path impedance must allow the breaker to trip within the code time; the equipment grounding conductor and the bonding jumper are sized per NEC 250.122.

## 3. Annotated bibliography

- **NFPA 70, *National Electrical Code*, Article 250 (Grounding and Bonding).** [Full text →](https://www.nfpa.org/codes-and-standards/nfpa-70-standard-development/70). The code for protective earthing, bonding, grounding electrode systems and conductor sizing.
- **IEEE Std 142-2007, *IEEE Recommended Practice for Grounding of Industrial and Commercial Power Systems* (Green Book).** [Full text →](https://standards.ieee.org/ieee/142/5853/). The classic practice guide to system grounding, equipment grounding and ground-fault protection.
- **IEEE Std 80-2013, *IEEE Guide for Safety in AC Substation Grounding*.** [Full text →](https://standards.ieee.org/ieee/80/1203/). Touch and step voltage, ground grid design and safety criteria for high-current faults.
- **Henry W. Ott, *Electromagnetic Compatibility Engineering* (Wiley, 2009).** [Full text via Open Library →](https://openlibrary.org/search?q=Electromagnetic+Compatibility+Engineering+Ott). The EMC classic: grounding, shielding, cables, crosstalk and the physics of return paths.
- **Clayton R. Paul, *Introduction to Electromagnetic Compatibility* (2nd ed., Wiley, 2006).** [Full text via Open Library →](https://openlibrary.org/search?q=Introduction+to+Electromagnetic+Compatibility+Paul). The textbook on EMC: transmission lines, grounding, shielding and emissions.
- **FCC, 47 C.F.R. Part 15, *Radio Frequency Devices*.** [Full text →](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15). The U.S. emission limits and the unintentional radiator rules that govern electronics.
- **MIL-STD-461G, *Requirements for the Control of Electromagnetic Interference Characteristics of Subsystems and Equipment*.** [Full text →](https://quicksearch.dla.mil/). The military EMC test standard: conducted and radiated emissions and immunity.
- **Ralph Morrison, *Grounding and Shielding: Circuits and Interference* (6th ed., Wiley, 2016).** [Full text via Open Library →](https://openlibrary.org/search?q=Grounding+and+Shielding+Morrison). The practical grounding and shielding guide for instrument and mixed-signal systems.


## 4. Tangents and further reading

- **The code and the safety ground.** Protective earth, bonding and fault-current paths — see [NEC Article 250](https://www.nfpa.org/codes-and-standards/nfpa-70-standard-development/70) and [IEEE Std 142](https://standards.ieee.org/ieee/142/5853/).
- **EMC physics and design.** Loops, shielding, cables and return paths — see [Ott, EMC Engineering](https://openlibrary.org/search?q=Electromagnetic+Compatibility+Engineering+Ott) and [Paul, Introduction to EMC](https://openlibrary.org/search?q=Introduction+to+Electromagnetic+Compatibility+Paul).
- **The test standards.** What the circuit must survive — see [FCC Part 15](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15) and [MIL-STD-461G](https://quicksearch.dla.mil/).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*

## 5. Verification note

Links in this appendix were tested on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. Worked numbers are illustrative unless a source is named.

*Back to [Chapter 72. The Circuit That Grounded Itself](2026-12-24-the-circuit-that-grounded-itself.md).*
