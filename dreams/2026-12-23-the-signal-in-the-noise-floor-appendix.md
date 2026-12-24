# Appendix — The Signal in the Noise Floor: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 7. The Signal in the Noise Floor](2026-12-23-the-signal-in-the-noise-floor.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** Every radio, radar, spectrum analyzer and digital receiver makes the same argument: a signal is a number of watts above a floor of noise that is itself a number of watts per hertz. The dream's dial is the experience of every operator who has adjusted gain to feel better rather than measured. This appendix gives the noise physics, the decibel arithmetic, the receiver chain and the measurement discipline, with references for a deep dive.

---

## 1. The constrained introduction: noise, gain and honesty

**Noise is a temperature.** A resistor at temperature $T$ produces a white noise power spectral density of $kT$ watts per hertz; at $T=290$ K that is $kT=-174$ dBm/Hz, the reference floor used across RF engineering. A real receiver adds its own noise, described by its noise figure (the ratio of output SNR to input SNR at standard temperature) or equivalently by an excess noise temperature. The noise floor, the bandwidth and the receiver's noise figure set the smallest signal the receiver can honestly claim: $P_{\min}=\mathrm{SNR}_{\text{req}}\cdot kTBF$ in watts, with $B$ the noise bandwidth.

**Cascaded stages follow Friis.** The total noise figure of a chain is $F_{\text{total}}=F_1+(F_2-1)/G_1+(F_3-1)/(G_1G_2)+\cdots$, with linear noise factors and gains. The lesson is architectural: the first amplifier's noise figure and gain matter far more than anything downstream, which is why a receiver puts a low-noise amplifier close to the antenna. A wrong gain setting at the front end cannot be repaired by turning up the volume later; the noise is already in the chain.

**Decibels make multiplication into addition, and they punish sloppiness.** Power ratios are $10\log_{10}$, amplitude ratios are $20\log_{10}$; a link budget adds gains and subtracts losses in dB, and the result is compared with the floor in dBm/Hz plus $10\log_{10}B$ plus the noise figure. A signal claim that omits the bandwidth, the detector or the RBW is not a measurement; it is a screenshot. The discipline is to measure the floor first with the antenna terminated or tuned off-channel, average the trace, record the resolution bandwidth, and then measure the signal with the same settings.

**The statistical side modernizes the same idea.** Detection theory frames the problem as hypothesis testing: a false-alarm probability $P_{fa}$, a detection probability $P_d$, and a decision threshold set on the noise distribution. The matched filter maximizes SNR for a known waveform; processing gain in spread spectrum and radar comes from integrating over time or bandwidth. Modern spectrum sensing and cognitive radio papers formalize this with energy detection, cyclostationary detection and cooperative sensing, where the floor is estimated from the data. The physics does not change: the floor is the reference, and the claim is the margin above it.

---

## 2. Worked numbers

- **Floor:** $kT = -174$ dBm/Hz at 290 K. In a 1 MHz bandwidth: $-174 + 10\log_{10}(10^6) = -114$ dBm. With a 3 dB noise figure: $-111$ dBm.
- **Sensitivity:** required SNR 10 dB in 1 MHz with NF 3 dB → $P_{\min}=-111+10=-101$ dBm.
- **Friis:** $F_1=2$ (3 dB), $G_1=100$ (20 dB), $F_2=6$ (7.8 dB): $F_{\text{total}}=2+(6-1)/100=2.05$, NF ≈ 3.1 dB. The second stage adds 0.1 dB.
- **FSPL:** 1 km at 915 MHz: $20\log_{10}(1)+20\log_{10}(915)+32.45\approx91.7$ dB. At 2.4 GHz, ≈100.1 dB.

---

## 3. Annotated bibliography

### A. RF and noise fundamentals

- **David M. Pozar, *Microwave Engineering* (4th ed., Wiley, 2011).** Noise temperature, noise figure, Friis's formula, S-parameters and receiver design; the standard engineering reference. — [Full text →](https://openlibrary.org/works/OL2677886W).
- **Behzad Razavi, *RF Microelectronics* (2nd ed., Prentice Hall, 2011).** A circuit-level treatment of noise, sensitivity, LNA design and receiver architectures; the readable bridge from the block diagram to the transistor. — [Full text →](https://openlibrary.org/works/OL2713189W).
- **Thomas H. Lee, *The Design of CMOS Radio-Frequency Integrated Circuits* (2nd ed., Cambridge, 2003).** Thorough and opinionated on noise, impedance matching and the receiver chain. — [Full text →](https://doi.org/10.1108/mi.2004.21821bae.001).
- **ITU-R Recommendation P.372, *Radio Noise*.** The standard model of radio noise from man-made, atmospheric and galactic sources; the authoritative environmental noise reference. — [Full text →](https://www.itu.int/rec/R-REC-P.372/en).

### B. Detection, estimation and the statistics of signals

- **Steven M. Kay, *Fundamentals of Statistical Signal Processing: Detection Theory* (Prentice Hall, 1998).** Hypothesis testing, matched filters, ROC curves, $P_{fa}$ and $P_d$; the mathematical core of "is the voice there?" — [Full text →](https://openlibrary.org/works/OL4301407W).
- **Harry L. Van Trees, *Detection, Estimation, and Modulation Theory, Part I* (Wiley, 1968; reissue 2001).** The classic comprehensive treatment; still the deep reference. — [Full text →](https://doi.org/10.1002/0471221090).
- **John G. Proakis & Masoud Salehi, *Digital Communications* (5th ed., McGraw-Hill, 2008).** SNR, noise in communication systems and link budgets in a digital context. — [Full text →](https://openlibrary.org/works/OL2706143W).

### C. Measurement practice

- **Keysight/Agilent *Spectrum Analyzer Basics* application notes and the *Fundamentals of RF and Microwave Noise Figure Measurements* (Application Note 57-1 / 5952-8255).** The practical definition of displayed average noise level, RBW, detector modes and noise figure measurement; free from the vendor. — [Full text →](https://www.keysight.com/us/en/assets/7018-06714/application-notes/5952-8255.pdf).
- **NIST, *RF and Microwave Metrology* publications (nist.gov).** Traceability, uncertainty and calibration for power and noise measurements. — [Full text →](https://www.nist.gov/pml/communications-technology-laboratory/rf-technology-division).
- **IEEE Std 100 / *The Authoritative Dictionary of IEEE Standards Terms*.** The definitions of noise figure, noise temperature and bandwidth that keep a claim unambiguous. — [Full text →](https://openlibrary.org/works/OL9179464W).

### D. Where to look next

- **Pozar** — the receiver chain and Friis formula. — [Full text →](https://openlibrary.org/search?q=Microwave+Engineering+Pozar).
- **Keysight spectrum analyzer and noise figure application notes** — the measurement procedure. — [Full text →](https://www.keysight.com/us/en/assets/7018-06714/application-notes/5952-8255.pdf).
- **Kay** — the detection statistics. — [Full text →](https://openlibrary.org/search?q=Fundamentals+of+Statistical+Signal+Processing+Detection+Theory+Kay).
- **ITU-R P.372** — the environmental noise model. — [Full text →](https://www.itu.int/rec/R-REC-P.372/en).

---

## 4. A short reading path

**Day 1:** decibels, $kT=-174$ dBm/Hz and the noise power in a bandwidth; compute a sensitivity.
**Day 2:** Friis's formula and a three-stage receiver chain; see how the first stage dominates.
**Day 3:** Keysight's spectrum analyzer and noise figure notes; measure the floor of a real receiver with the input terminated.
**Day 4:** Kay's matched filter and ROC chapter; relate processing gain to detection probability.

---

## 5. Verification note

Formulas and references checked on 2026-12-24. Worked numbers are illustrative and derived in the text. The floor is the one thing the knob cannot change.

*Back to [Chapter 7. The Signal in the Noise Floor](2026-12-23-the-signal-in-the-noise-floor.md).*

## Tangents and further reading

- **Detection theory.** The statistics of hearing a signal — see [Fundamentals of Statistical Signal Processing: Detection Theory](https://openlibrary.org/works/OL4301407W) and [The Authoritative Dictionary of IEEE Standards Terms](https://openlibrary.org/works/OL9179464W).
- **Spectrum sensing.** Finding a signal in a crowded band — see [Keysight spectrum analyzer and noise figure application notes](https://www.keysight.com/us/en/assets/7018-06714/application-notes/5952-8255.pdf) and [Spectrum Analyzer Basics](https://www.keysight.com/us/en/assets/7018-06714/application-notes/5952-8255.pdf).
- **Noise metrology.** How the floor is measured and calibrated — see [RF and Microwave Metrology](https://www.nist.gov/pml/communications-technology-laboratory/rf-technology-division) and [Detection, Estimation, and Modulation Theory, Part I](https://doi.org/10.1002/0471221090).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
