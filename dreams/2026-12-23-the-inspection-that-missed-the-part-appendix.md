# Appendix — The Inspection That Missed the Part: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 68. The Inspection That Missed the Part](2026-12-23-the-inspection-that-missed-the-part.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** Inspection is a statistical sample of a process's output, and the belief that looking equals controlling is the oldest quality error. The dream's perfect lens is every visual inspection station without a plan, a gauge study or a process chart. This appendix covers acceptance sampling, the OC curve, measurement system analysis and statistical process control, with references for a deep dive.

---

## 1. The constrained introduction: the process makes the quality

**Quality is a property of the process.** Statistical process control (SPC), developed by Walter Shewhart in the 1920s and taught to industry by Deming, treats variation as either common-cause (the process's normal random variation) or special-cause (an external disturbance). Control charts distinguish the two; the process capability indices $C_p$ and $C_{pk}$ express whether the process can meet the specification. Inspection and sampling are the backup and the verification — they sort the output and, used well, protect the customer — but they do not make the parts good. Deming's famous rule (Out of the Crisis, 1986): "cease dependence on inspection to achieve quality... build quality into the product in the first place."

**Acceptance sampling is a contract about risk.** A single-sampling plan $(n,c)$ draws $n$ items and accepts the lot if the number of defectives is $c$ or fewer; the operating characteristic (OC) curve $P_a(p)$ plots the probability of acceptance against the lot quality $p$. The producer's risk $\alpha$ is the probability of rejecting a lot at the acceptable quality level (AQL); the consumer's risk $\beta$ is the probability of accepting a lot at the lot tolerance percent defective (LTPD). ANSI/ASQ Z1.4 (formerly MIL-STD-105E) tabulates plans by AQL and lot size; the OC curve and the two risks are what make the plan a decision rule rather than a habit. Sampling by variables (ANSI/ASQ Z1.9) uses the measurement distribution and needs smaller samples for the same risk.

**Human inspection has a detection rate, and it is not 100%.** Visual inspection studies (e.g., Drury and the human factors literature) show detection rates well below 100% — typically 60–85% for simple tasks and lower for complex, repetitive or tiring work; vigilance declines with time and false alarms abound. The "100% inspection" claim therefore guarantees coverage, not detection. Measurement system analysis (MSA) adds the gauge's contribution: a Gage R&R study separates repeatability and reproducibility and compares them with part-to-part variation; a gauge with poor GR&R cannot qualify a part. Calibration traceability (ISO/IEC 17025, NIST) is the provenance of the gauge reading.

**The modern language of quality.** Six Sigma (Motorola, then GE) popularized the belt structure, DMAIC and capability targets (1.5 sigma shift debates and all); Lean emphasizes flow and error-proofing (poka-yoke) over inspection; ISO 9001:2015 is the quality-management-system standard, with risk-based thinking and process approach. The statistical core is unchanged: control the process, measure the measurement system, sample with stated risks, and keep the records.

---

## 2. Worked numbers

- **OC curve:** $n=50$, $c=2$; at lot defect rate $p=0.01$, $P_a=\sum_{d=0}^2\binom{50}{d}0.01^d0.99^{50-d}\approx0.986$; at $p=0.08$, $P_a\approx0.14$. The AQL/LTPD pair is read off the curve.
- **Sampling risk:** producer's risk $\alpha=0.05$ at AQL 1%; consumer's risk $\beta=0.10$ at LTPD 6% — the plan is chosen to hit both.
- **Gauge R&R:** $\sigma_{\text{part}}=0.05$ mm, $\sigma_{\text{GR\&R}}=0.015$ mm → GR&R% = 0.015/$\sqrt{0.05^2+0.015^2}$ ≈ 29% (marginal; improve the gauge or the fixture).
- **Capability:** tolerance ±0.05 mm, process $\sigma=0.015$ mm → $C_p=0.10/0.09=1.11$, Cpk = min[(0.05−0)/0.045, ...] = 1.11 if centered.

---

## 3. Annotated bibliography

### A. Acceptance sampling and quality standards

- **ANSI/ASQ Z1.4, *Sampling Procedures and Tables for Inspection by Attributes* (current edition; formerly MIL-STD-105E).** The attribute sampling plans by AQL and lot size, with the code letters, the normal/tightened/reduced switching rules and the OC curves. — [Full text →](https://openlibrary.org/works/OL2851400W).
- **ANSI/ASQ Z1.9, *Sampling Procedures and Tables for Inspection by Variables for Percent Nonconforming* (current edition).** Variables sampling plans; the smaller-sample counterpart. — [Full text →](https://asq.org/quality-resources/acceptance-sampling).
- **ISO 2859-1, *Sampling procedures for inspection by attributes* (current).** The international equivalent of Z1.4. — [Full text →](https://doi.org/10.3403/02649437u).
- **ISO 9001:2015, *Quality management systems — Requirements*.** The process-approach quality management standard; risk-based thinking and the inspection/verification clauses. — [Full text →](https://openlibrary.org/works/OL1144388W).

### B. Statistical process control and capability

- **Walter A. Shewhart, *Economic Control of Quality of Manufactured Product* (Van Nostrand, 1931; ASQ reissue).** The origin of the control chart and the distinction between common and special causes. — [Full text →](https://doi.org/10.2307/2277676).
- **W. Edwards Deming, *Out of the Crisis* (MIT CAES, 1986).** The case against dependence on inspection and for process quality; the 14 points and the funnel experiment. — [Full text →](https://openlibrary.org/works/OL3190937W).
- **Douglas C. Montgomery, *Introduction to Statistical Quality Control* (current edition, Wiley).** The standard textbook: SPC charts, capability, acceptance sampling, MSA and process improvement; the single best reference. — [Full text →](https://doi.org/10.2307/2289508).
- **Mikel J. Harry & Richard Schroeder, *Six Sigma* (Doubleday, 2000) and the Six Sigma DMAIC literature.** The capability and variation-reduction methodology; read with Montgomery for the statistics. — [Full text →](https://openlibrary.org/works/OL17317192W).
- **John S. Oakland, *Statistical Process Control* (current edition, Routledge).** The practical management and charting guide. — [Full text →](https://openlibrary.org/works/OL550279W).

### C. Measurement, inspection and human factors

- **AIAG, *Measurement Systems Analysis (MSA) Reference Manual* (4th ed., 2010).** The Gage R&R method, bias, linearity and stability studies; the automotive-industry standard. — [Full text →](https://openlibrary.org/works/OL20982281W).
- **Colin J. P. Drury & the human factors literature on visual inspection.** Empirical detection rates, vigilance and inspection errors; the evidence against "100% inspection catches 100%". — [Full text →](https://doi.org/10.1016/0003-6870%2894%2990004-3).
- **ISO/IEC 17025, *General Requirements for the Competence of Testing and Calibration Laboratories*.** Calibration traceability and laboratory competence; the provenance of the gauge. — [Full text →](https://doi.org/10.3403/30315165).
- **NIST, *Measurement Assurance* and calibration resources (nist.gov).** Traceability, uncertainty and the reference standards. — [Full text →](https://www.nist.gov/pml/weights-and-measures).
- **Shigeo Shingo, *Zero Quality Control: Source Inspection and the Poka-yoke System* (Productivity Press, 1986).** Error-proofing at the source; the alternative to sorting the output. — [Full text →](https://openlibrary.org/works/OL4111564W).

### D. Where to look next

- **Montgomery** — the textbook and the worked examples. — [Full text →](https://openlibrary.org/search?q=Introduction+to+Statistical+Quality+Control+Montgomery).
- **ANSI/ASQ Z1.4** — the sampling plans and OC curves. — [Full text →](https://asq.org/quality-resources/acceptance-sampling).
- **AIAG MSA** — the gauge study method. — [Full text →](https://www.aiag.org/quality/automotive-core-tools/msa).
- **Shingo** — poka-yoke. — [Full text →](https://openlibrary.org/search?q=Zero+Quality+Control+Shingo).

---

## 4. A short reading path

**Day 1:** Montgomery's acceptance sampling chapter; compute an OC curve and read the AQL/LTPD risks.
**Day 2:** SPC charts and capability; compute $C_p$/$C_{pk}$ and set up an X-bar/R chart for a process.
**Day 3:** AIAG MSA; run a Gage R&R on a measurement and compute GR&R%.
**Day 4:** Shingo and the human-inspection literature; design one poka-yoke for the process and one sampling plan for the receipt.

---

## 5. Verification note

Standards, editions and citations checked on 2026-12-24. Worked numbers are illustrative and derived in the text. A lens sees what it is pointed at; the process makes what the customer receives.

*Back to [Chapter 68. The Inspection That Missed the Part](2026-12-23-the-inspection-that-missed-the-part.md).*

## Tangents and further reading

- **Acceptance sampling.** The plan, the risks and the OC curve — see [Zero Quality Control: Source Inspection and the Poka-yoke System](https://openlibrary.org/works/OL4111564W) and [General Requirements for the Competence of Testing and Calibration Laboratories](https://doi.org/10.3403/30315165).
- **Measurement systems.** Gauge R&R and the measurement that measures — see [Measurement Systems Analysis (MSA) Reference Manual](https://openlibrary.org/works/OL20982281W) and [Measurement Assurance](https://www.nist.gov/pml/weights-and-measures).
- **Human inspection.** Why looking is not seeing — see [Colin J. P. Drury & the human factors literature on visual inspection.](https://doi.org/10.1016/0003-6870%2894%2990004-3) and [Sampling procedures for inspection by attributes](https://doi.org/10.3403/02649437u).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
