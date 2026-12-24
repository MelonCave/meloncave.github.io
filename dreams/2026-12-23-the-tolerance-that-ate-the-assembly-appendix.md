# Appendix — The Tolerance That Ate the Assembly: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 65. The Tolerance That Ate the Assembly](2026-12-23-the-tolerance-that-ate-the-assembly.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** Every mechanical assembly is an argument about tolerances: what each part is allowed to be, what frame it is measured in, and whether the sum of the allowances leaves room for the thing to go together. The dream's five plates — every one in tolerance, the stack wrong — is the ordinary result of inspecting parts instead of analyzing the stack. This appendix gives the standards, the datum and material-condition machinery, the stack-up mathematics and the reading for a deep dive.

---

## 1. The constrained introduction: from a single dimension to a functional assembly

**Geometric dimensioning and tolerancing (GD&T) is a language for function.** A simple plus/minus dimension says how big a feature may be; a geometric tolerance says how much the feature may vary in form, orientation, location or runout, and relative to what datum. ASME Y14.5-2018 is the U.S. standard (ISO 1101:2017 is the ISO counterpart), and its central idea is that a part is defined by a datum reference frame and a set of tolerance zones, not by a pile of numbers. The datum reference frame is an ordered set of datum features — primary A, secondary B, tertiary C — chosen to match how the part is mounted and used; the primary datum establishes three degrees of freedom, the secondary two, the tertiary one. If the datum boxes on the print are blank or the order is arbitrary, every downstream measurement is measured against a frame that may not be the mating frame.

**Material condition modifiers are the bridge between size and geometry.** Maximum material condition (MMC) is the size of a feature when it contains the most material: the largest shaft, the smallest hole. A position tolerance applied "at MMC" allows a bonus tolerance equal to the actual feature size's departure from MMC — the hole that is larger than its minimum gets extra positional freedom, because the clearance in the mating part can absorb it. The virtual condition combines MMC size and geometric tolerance into the boundary the feature may not violate: for an external feature (shaft), $VC = MMC + t_{\text{geom}}$; for an internal feature (hole), $VC = MMC - t_{\text{geom}}$. Functional gauges are built to the virtual condition and check the part the way the mating part will. Rule #1 (the envelope principle) says a feature of size may not violate the perfect-form boundary at MMC unless the drawing says otherwise — the reason a bent shaft that is "within size" still fails.

**The stack-up is where parts become an assembly.** For a linear stack, the worst-case tolerance is the sum of the individual tolerances, $T_{\text{worst}}=\sum t_i$, and the statistical (root-sum-square) tolerance is $T_{\text{RSS}}=\sqrt{\sum t_i^2}$, valid when the variations are independent and approximately normal. Five plates each $\pm 0.05$ mm give a worst case of $\pm 0.25$ mm and an RSS of about $\pm 0.112$ mm; if the assembly gap is $\pm 0.10$ mm, the worst case fails while RSS leaves a tail of assemblies outside. The choice between worst-case and RSS is a business decision about risk and cost, not a mathematical one, and it should be made on the print, in writing, before release. Tolerance allocation — moving tolerance from expensive processes to cheap ones subject to the assembly constraint — is the design lever. Monte Carlo simulation is the tool when the distributions are not normal or the stack is nonlinear.

**Inspection completes the loop.** A CMM measures coordinates in the datum frame it was programmed with; a fixture measures the functional boundary; a functional gauge measures the virtual condition. The three can disagree if the datum scheme is ambiguous, and the disagreement is the dream's ruler without marks. The release package should include the datum scheme, the material condition modifiers, the stack-up calculation (worst case and statistical), the inspection method and the functional gauge or fixture definition. That package is what makes the print a contract instead of a drawing.

**The standards and the reading.** ASME Y14.5-2018 is the primary U.S. standard; ASME Y14.5.1 covers the mathematical definition of dimensioning and tolerancing principles; ISO 1101:2017 and ISO 286-1:2010 (limits and fits) are the international counterparts; ASME B4.1/B4.2 cover limits and fits in the U.S. The practitioner books — Krulikowski, Henzold, Meadows — translate the standard into inspection practice, and the design-for-six-sigma literature covers tolerance allocation and statistical stack-up. The one rule that survives every standard revision is the dream's: the assembly tolerance is a sum, and the datum is decided first.

---

## 2. Worked numbers

- **Five plates:** nominal 12.00 mm each, tolerance $\pm 0.05$ mm → nominal stack 60.00 mm; worst case $\pm 0.25$ mm (59.75–60.25); RSS $\pm 0.112$ mm (59.888–60.112). Against a required 60.00 $\pm$ 0.10, worst case fails; the RSS spread is $0.10/0.112 = 0.893\sigma$, so about 37% of a normal stack would exceed $\pm0.10$ — RSS is not a guarantee.
- **Position at MMC:** hole $\phi 10.0^{+0.1}_{-0}$ with position $\phi 0.2$ at MMC; at actual $\phi 10.08$, bonus $= 0.08$; total allowed position tolerance $= 0.28$ (diametral). Virtual condition $= 10.0 - 0.2 = 9.8$ mm for the hole boundary.
- **Limits and fits:** $\phi 25$ H7/g6: hole $25.000$–$25.021$ mm, shaft $24.980$–$24.993$ mm → clearance $0.007$–$0.041$ mm; check against ISO 286-1 tables before quoting.
- **Allocation:** if assembly allows $0.15$ mm RSS and five equal contributors, each needs $\le 0.15/\sqrt{5}=0.067$ mm — or allocate more to the cheap process and less to the expensive one.

---

## 3. Annotated bibliography

### A. Standards

- **ASME Y14.5-2018, *Dimensioning and Tolerancing*.** The U.S. standard: symbols, datum reference frames, material condition modifiers, position, profile, runout, Rule #1, and the figures that answer most inspection arguments. The primary source for this band. — [Full text →](https://doi.org/10.1201/b10894-3).
- **ASME Y14.5.1-2019, *Mathematical Definition of Dimensioning and Tolerancing Principles*.** The mathematical formalization of the tolerance zones and datums; use it when the verbal standard is ambiguous. — [Full text →](https://openlibrary.org/works/OL1145944W).
- **ASME Y14.41-2019, *Digital Product Definition Data Practices*.** Model-based definition and the 3D annotation practices that modern CAD relies on; useful when the print is a model. — [Full text →](https://openlibrary.org/works/OL32007392W).
- **ISO 1101:2017, *Geometrical product specifications (GPS) — Geometrical tolerancing — Tolerances of form, orientation, location and run-out*.** The ISO counterpart to Y14.5; compare the symbol sets and the default rules before working across standards. — [Full text →](https://doi.org/10.3403/30244906).
- **ISO 286-1:2010 and ISO 286-2:2010, *Geometrical product specifications (GPS) — ISO code system for tolerances on linear sizes*.** Limits and fits tables; the hole-basis and shaft-basis systems and the IT grades. — [Full text →](https://doi.org/10.3403/30198832u).
- **ASME B4.1-1967 (R2013) and B4.2-1978 (R2013), *Preferred Limits and Fits for Cylindrical Parts*.** The U.S. limits-and-fits tables; practical for clearance/interference selection. — [Full text →](https://www.asme.org/codes-standards/find-codes-standards/b4-1-preferred-limits-fits-cylindrical-parts).

### B. Textbooks and practitioner guides

- **Alex Krulikowski, *Fundamentals of Geometric Dimensioning and Tolerancing* (3rd ed., 2009) and his *GD&T Inspection* guides.** The clearest teaching text for the symbols and the datum/MMC mechanics; good for training and for settling shop-floor disputes. — [Full text →](https://doi.org/10.5281/zenodo.7644379).
- **Georg Henzold, *Geometrical Dimensioning and Tolerancing for Design, Manufacturing and Inspection* (2nd ed., Butterworth-Heinemann, 2006).** A European-leaning reference covering both ISO and ASME practice, with inspection examples. — [Full text →](https://doi.org/10.1016/c2020-0-01081-9).
- **James D. Meadows, *Geometric Dimensioning and Tolerancing: Applications and Inspection* (current edition) and *Measurement of Geometric Tolerances in Manufacturing* (1998).** The inspection point of view: how to verify the tolerance zones with real instruments and CMMs. — [Full text →](https://openlibrary.org/works/OL29828W).
- **Bruce A. Wilson (ed.), *Design Dimensioning and Tolerancing* / *GD&T: Application and Interpretation*.** Workbook-style introductions for the shop and the classroom. — [Full text →](https://openlibrary.org/works/OL8978030W).
- **Creveling, Slocum & Antis, *Design for Six Sigma in Technology and Product Development* (Prentice Hall, 2003).** The statistical tolerance and capability side: allocation, RSS, process capability and Monte Carlo. — [Full text →](https://doi.org/10.1080/00224065.2003.11980242).

### C. Tolerance analysis and inspection

- **Kenneth W. Chase & W. H. Greenwood, "Design issues in mechanical tolerance analysis," *Manufacturing Review* 1(1) (1988), 50–59.** The classic overview of worst-case, statistical and Monte Carlo stack-up methods; the conceptual foundation. — [Full text →](https://openlibrary.org/search?q=Design+issues+in+mechanical+tolerance+analysis+Chase).
- **Kenneth W. Chase, *Tolerance Analysis of 2-D and 3-D Mechanical Assemblies* (ADCATS / BYU, current materials).** The direct linearization and Monte Carlo methods used in assembly tolerance analysis software; good for nonlinear stacks. — [Full text →](https://openlibrary.org/search?q=Design+issues+in+mechanical+tolerance+analysis+Chase).
- **NIST, *Engineering Metrology Toolbox* and *Dimensional Metrology* resources (nist.gov).** Uncertainty, calibration and measurement practice for the inspection side; the difference between a reading and a measurement. — [Full text →](https://www.nist.gov/pml/weights-and-measures/dimensional-metrology).
- **ASME B89.1.5 / B89.3.4 standards on micrometers, CMM performance and axis-of-motion.** The metrology standards behind the instruments that check the print. — [Full text →](https://www.asme.org/codes-standards/find-codes-standards/b89-1-5-micrometers).

### D. Where to look next

- **ASME Y14.5-2018** — the standard itself; read the datum and position sections first. — [Full text →](https://www.asme.org/codes-standards/find-codes-standards/y14-5-dimensioning-tolerancing).
- **ISO 1101:2017 and ISO 286** — the ISO equivalents. — [Full text →](https://www.iso.org/standard/66777.html).
- **NIST Engineering Metrology Toolbox** — [Full text →](https://www.nist.gov/pml/weights-and-measures/dimensional-metrology).
- **ASME** — https://www.asme.org/ — [Full text →](https://www.asme.org/).

---

## 4. A short reading path

**Day 1:** ASME Y14.5-2018 sections on datums, Rule #1 and material condition; redraw one print with explicit A/B/C datums.
**Day 2:** Krulikowski's MMC and virtual-condition chapters; calculate bonus tolerance and virtual condition for a hole and a shaft.
**Day 3:** Chase & Greenwood on worst-case, RSS and Monte Carlo; run the five-plate stack three ways.
**Day 4:** ISO 286-1 limits and fits; compute a clearance hole/shaft pair and check the table.
**Day 5:** Inspection practice: write the functional gauge definition and the CMM datum setup for the same part, and compare the two results on one real part.

---

## 5. Verification note

Standards designations, editions and citations checked on 2026-12-24. Worked numbers are illustrative and derived in the text; the five-plate RSS tail calculation assumes a normal stack and independence, which is exactly the assumption a real stack-up must defend. Every tolerance is a promise, and the stack is where promises go to be kept or broken.

*Back to [Chapter 65. The Tolerance That Ate the Assembly](2026-12-23-the-tolerance-that-ate-the-assembly.md).*

## Tangents and further reading

- **GD&T.** Datums, MMC and the virtual condition — see [ISO 1101:2017 and ISO 286](https://www.iso.org/standard/66777.html) and [Tolerance Analysis of 2-D and 3-D Mechanical Assemblies](https://openlibrary.org/search?q=Design+issues+in+mechanical+tolerance+analysis+Chase).
- **Tolerance stack-up.** Worst case, RSS and Monte Carlo — see [Design issues in mechanical tolerance analysis,](https://openlibrary.org/search?q=Design+issues+in+mechanical+tolerance+analysis+Chase) and [Design for Six Sigma in Technology and Product Development](https://doi.org/10.1080/00224065.2003.11980242).
- **Coordinate metrology.** What the CMM can and cannot tell you — see [NIST Engineering Metrology Toolbox](https://www.nist.gov/pml/weights-and-measures/dimensional-metrology) and [Engineering Metrology Toolbox](https://www.nist.gov/pml/weights-and-measures/dimensional-metrology).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
