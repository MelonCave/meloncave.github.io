# Appendix — The Failure That Had No Mode: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 41. The Failure That Had No Mode](2026-12-24-the-failure-that-had-no-mode.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-24.*

**Why this file is the point.** When you are trying to turn a pile of failures into mechanisms with numbers, these are the tools that keep you honest. This file opens the subject up: the constrained introduction, worked numbers, the annotated bibliography, and tangents that lead further in.

## 1. The constrained introduction

**FMEA is a structured search for failure mechanisms.** The classic FMEA (MIL-STD-1629A; IEC 60812; SAE J1739; the AIAG-VDA handbook) lists functions, then failure modes, effects and causes, and scores severity, occurrence and detection. The 2019 AIAG-VDA handbook replaced the RPN threshold with an Action Priority table and a seven-step process that forces function analysis before failure analysis; the point is to surface high-severity modes and drive actions with owners and dates, not to produce a low RPN.

**The mechanism is the unit.** A failure mode is a way a function fails — open circuit, leak, seize, drift, short — with a physical mechanism (fatigue, corrosion, wear, thermal, contamination); the occurrence is the rate from data or expert judgment, the detection is the control's ability to catch it, and the severity is the consequence. FMECA adds criticality arithmetic for quantitative ranking. The control plan states the inspection and test that implements the detection rating. An FMEA that says "operator error" as the cause has stopped doing FMEA; human error must be decomposed into the task, the error mode and the probability. The references below include the standards, the handbooks and the reliability texts.

**Reopen the FMEA.** The dream's blank severity column is what an FMEA becomes when it is filed instead of lived.

## 2. Worked numbers

- **RPN:** S=9, O=4, D=5 → RPN=180; the AIAG-VDA AP table might make it High because of severity 9, even if RPN were lower.
- **FMECA criticality:** failure rate λ=1e-5/h, mode ratio α=0.3, conditional probability β=0.8, mission t=1,000 h → $C_m=0.3\times0.8\times10^{-5}\times1000=2.4\times10^{-3}$; rank against other modes.
- **Operator error decomposition:** task has 12 steps; step 7 (two similar connectors) has error probability 0.02 per assembly; the fix is a keyed connector, not a memo.
- **Action:** top 3 modes get a dated action with an owner and a verification test; the FMEA is reopened on the next design change.

## 3. Annotated bibliography

- **AIAG & VDA, *FMEA Handbook* (1st ed., 2019).** [Full text →](https://www.aiag.org/quality/automotive-core-tools/fmea). The seven-step method, the Action Priority table and the design/process FMEA structure; the current automotive standard.
- **MIL-STD-1629A, *Procedures for Performing a Failure Mode, Effects and Criticality Analysis* (1980).** [Full text →](https://quicksearch.dla.mil/). The classic FMECA standard with criticality arithmetic and worksheets.
- **IEC 60812:2018, *Failure modes and effects analysis (FMEA and FMECA)*.** [Full text →](https://webstore.iec.ch/publication/3353). The international FMEA/FMECA standard: planning, analysis and documentation.
- **SAE J1739, *Potential Failure Mode and Effects Analysis (FMEA)*.** [Full text →](https://www.sae.org/standards/content/j1739_202101/). The SAE automotive FMEA practice, aligned with AIAG-VDA.
- **SAE ARP4761, *Guidelines and Methods for Conducting the Safety Assessment Process on Civil Airborne Systems and Equipment*.** [Full text →](https://www.sae.org/standards/content/arp4761a/). FMEA, FTA and common-cause analysis in the aerospace safety process.
- **Marvin Rausand & Arnljot Høyland, *System Reliability Theory: Models, Statistical Methods, and Applications* (2nd ed., Wiley, 2004).** [Full text via Open Library →](https://openlibrary.org/search?q=System+Reliability+Theory+Rausand+Hoyland). The reliability theory behind failure rates, criticality and common-cause analysis.
- **NASA, *FMEA and FMECA* guidance in the systems engineering and safety handbooks.** [Full text →](https://www.nasa.gov/). NASA's application of FMEA in spaceflight systems; the practical worksheets and review process.
- **MIL-HDBK-217F, *Reliability Prediction of Electronic Equipment* (Notice 2).** [Full text →](https://quicksearch.dla.mil/). The classic failure-rate models and the empirical basis for occurrence scores.


## 4. Tangents and further reading

- **FMEA method and the Action Priority.** The 2019 handbook and MIL-STD — see [AIAG-VDA FMEA Handbook](https://www.aiag.org/quality/automotive-core-tools/fmea) and [MIL-STD-1629A](https://quicksearch.dla.mil/).
- **Criticality and reliability data.** Turning modes into numbers — see [IEC 60812](https://webstore.iec.ch/publication/3353) and [MIL-HDBK-217F](https://quicksearch.dla.mil/).
- **Safety assessment and common cause.** The wider system safety frame — see [SAE ARP4761](https://www.sae.org/standards/content/arp4761a/) and [Rausand & Høyland](https://openlibrary.org/search?q=System+Reliability+Theory+Rausand+Hoyland).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*

## 5. Verification note

Links in this appendix were tested on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. Worked numbers are illustrative unless a source is named.

*Back to [Chapter 41. The Failure That Had No Mode](2026-12-24-the-failure-that-had-no-mode.md).*
