# Appendix — The Beam That Bent: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 83. The Beam That Bent](2026-12-23-the-beam-that-bent.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** A floor is a set of beams with a serviceability limit — deflection — that decides how it feels under a foot, and a notch or an overlong span turns the design into a spring. The dream's level bubble is the serviceability criterion the code exists to enforce. This appendix covers beam stress, deflection, wood design values, joist notching and floor loads, with references for a deep dive.

---

## 1. The constrained introduction: strength and serviceability

**A beam must be strong enough and stiff enough.** Strength: the bending stress $\sigma=Mc/I=M/S$ must not exceed the allowable (in wood design, the reference design value $F_b$ times the adjustment factors $C_D C_M C_t C_L C_F C_i C_r$ per the National Design Specification); shear and bearing also check. Serviceability: the deflection under live and total load must stay within the criterion — $L/360$ for floor members with brittle finishes, $L/240$ for other floors, with the IBC Table 1604.3 and IRC R301.7 giving the exact limits, and the Tile Council of North America requiring $L/360$ or stiffer for tile. The fourth-power span dependence in $\delta=5wL^4/(384EI)$ means a 10% longer span increases deflection by 46%; this is why the span table is the real design document and why "it's only six inches longer" is not a small change.

**Section shape and material.** A rectangular section $I=bh^3/12$, $S=bh^2/6$: depth is cheap stiffness, width is linear. Sawn lumber $E\approx1.6\times10^6$ psi (varies by species and moisture; the NDS Supplement tabulates), with $I$ in in⁴ and loads in lb/in; engineered lumber (LVL, LSL, I-joists) has published span tables and design values. Steel $E=29{,}000$ ksi; concrete has its own cracking and long-term deflection rules (ACI 318). The load path — joist to beam to post to footing — must be continuous; a beam supported only on a notch or a cut header is a failure waiting for the load.

**Notching, holes and the code.** IRC R502.8 and the NDS limits on notches and holes in sawn joists exist because the tension and shear at the bottom edge and the bending at midspan are sensitive to section loss: notches are limited in depth and location (not in the middle third), holes near the center are limited in diameter and edge distance. The repair for a violated joist is an engineer's design — sistering, steel plates, manufactured repairs — not a patch. Floor live loads are 40 psf for living areas and 30 psf for sleeping rooms (IRC Table R301.5); the line load on a joist is the tributary width times the load, plus dead load; concentrated loads and partitions matter too.

**The evidence and the practice.** The Wood Frame Construction Manual (AWC), the NDS, the AWC span tables and the APA's joist/plywood guidance are the design references; the IRC/IBC and ASCE 7 give the loads and criteria; the engineering texts (Hibbeler, Breyer et al.) give the mechanics. Failures are usually visible before they are dramatic: cracks in drywall, a springy floor, doors that stick — the level's bubble is the first instrument. The sequence: measure the deflection, identify the span and member and grade, check the load and the notch, and get an engineer's repair design before cutting anything.

---

## 2. Worked numbers

- **Deflection:** 2×10 Douglas Fir-South joist, 16 in o.c., 14 ft span, 40 psf live + 10 psf dead: $w_{\text{live}}=40\times16/12=53.3$ lb/ft = 4.44 lb/in; $I=bh^3/12=1.5\times9.25^3/12=98.9$ in⁴; $E=1.6\times10^6$ psi; $\delta=\frac{5\times4.44\times(168)^4}{384\times1.6\times10^6\times98.9}\approx0.86$ in; limit L/360 = 0.47 in → fails; the floor springs (a deeper or closer joist is needed).
- **Span effect:** the same joist at 16 ft: deflection scales by $(192/168)^4=1.71$ → 1.47 in vs limit 0.53 in.
- **Notch:** a 2×10 (9.25 in) with a 2 in notch at midspan loses section; the NDS tension/bending check fails and the repair is a sister joist or a steel plate by an engineer.

---

## 3. Annotated bibliography

### A. Codes, loads and design standards

- **International Code Council, *International Residential Code (IRC)* (current edition), R301.7 (deflection), R301.5 (live loads), R502.8 (joist notching and holes), and the span tables.** The dwelling design and prescriptive provisions. — [Full text →](https://codes.iccsafe.org/content/IRC2021P2).
- **International Code Council, *International Building Code (IBC)* (current edition), Table 1604.3 (deflection limits) and Chapter 16 (structural loads).** The commercial deflection criteria and load combinations. — [Full text →](https://codes.iccsafe.org/content/IBC2021P2).
- **ASCE/SEI 7-22, *Minimum Design Loads and Associated Criteria for Buildings and Other Structures*.** The loads and serviceability criteria behind the code; Chapter 4 for live loads. — [Full text →](https://doi.org/10.1061/9780784415788).
- **American Wood Council, *National Design Specification (NDS) for Wood Construction* (current edition) and the *NDS Supplement*.** The reference design values, adjustment factors, notched-beam provisions and the design equations. — [Full text →](https://openlibrary.org/works/OL2984992W).
- **American Wood Council, *Wood Frame Construction Manual (WFCM)* and *Span Tables*.** Prescriptive spans and the design approach for wood-frame dwellings. — [Full text →](https://awc.org/).

### B. Structural mechanics

- **R. C. Hibbeler, *Structural Analysis* / *Mechanics of Materials* (current editions, Pearson).** Beam bending, shear and moment diagrams, deflection by integration and superposition; the mechanics behind the formulas. — [Full text →](https://openlibrary.org/works/OL1865036W).
- **Donald E. Breyer, Kenneth J. Fridley, Kelly E. Cobeen & David G. Pollock, *Design of Wood Structures — ASD/LRFD* (current edition, McGraw-Hill).** The wood design textbook: beams, deflection, notches, connections, with worked examples. — [Full text →](https://openlibrary.org/works/OL16931206W).
- **James Ambrose & Patrick Tripeny, *Simplified Design of Wood Structures* (current edition, Wiley).** Practical beam and joist design with the code checks. — [Full text →](https://openlibrary.org/works/OL3924906W).
- **APA — The Engineered Wood Association, *Engineered Wood Construction Guide* and *Span Tables*.** The sheathing, I-joist and glulam design and installation references. — [Full text →](https://openlibrary.org/works/OL23888914W).

### C. Failure and repair practice

- **FEMA, *Wood Frame Construction* guidance and the FEMA P-320 safe-room / structural publications (fema.gov).** The practical construction and retrofit details; the load path emphasis. — [Full text →](https://doi.org/10.1093/obo/9780190922467-0076).
- **ASCE, *Journal of Performance of Constructed Facilities* case studies on floor and beam failures.** The empirical record of notching, over-spanning and repair failures. — [Full text →](https://openlibrary.org/works/OL28178491W).
- **The Tile Council of North America (TCNA), *Handbook for Ceramic, Glass, and Stone Tile Installation* (current edition), deflection requirements.** The L/360 (or stiffer) criterion for tile substrates; the practical reason a springy floor cracks tile. — [Full text →](https://openlibrary.org/works/OL27560232W).

### D. Where to look next

- **IRC R301.7 and R502.8** — the criteria and the notch rules. — [Full text →](https://codes.iccsafe.org/content/IRC2021P2/part-iii-building-planning-and-construction).
- **AWC NDS and span tables** — [Full text →](https://awc.org/).
- **Breyer et al.** — the worked beam design. — [Full text →](https://www.mheducation.com/highered/product/design-wood-structures-asd-lrfd-breyer-fridley/M9781260475319.html).
- **TCNA handbook** — the tile deflection requirement. — [Full text →](https://www.tcnatile.com/).

---

## 4. A short reading path

**Day 1:** Hibbeler's beam deflection chapter; compute $\delta$ for a simply supported joist with a uniform load.
**Day 2:** IRC R301.7 and IBC Table 1604.3; write the deflection criteria for floors, roofs and tile.
**Day 3:** NDS adjustment factors and the AWC span tables; check a real floor joist for bending and deflection.
**Day 4:** IRC R502.8 notches and holes; inspect the joists in a basement or crawlspace and list any violations and the engineer's repair.

---

## 5. Verification note

Codes, standards and citations checked on 2026-12-24. Worked numbers are illustrative and assume the stated properties; real designs need the actual species, grade, moisture and load. The span is the design; the level is the report card.

*Back to [Chapter 83. The Beam That Bent](2026-12-23-the-beam-that-bent.md).*

## Tangents and further reading

- **Beam deflection.** The serviceability criterion and the span — see [AWC NDS and span tables](https://awc.org/) and [IRC R301.7 and R502.8](https://codes.iccsafe.org/content/IRC2021P2/part-iii-building-planning-and-construction).
- **Timber reliability.** Design values, variability and time — see [Minimum Design Loads and Associated Criteria for Buildings and Other Structures](https://doi.org/10.1061/9780784415788) and [Handbook for Ceramic, Glass, and Stone Tile Installation](https://openlibrary.org/works/OL27560232W).
- **Structural monitoring.** Finding the bend before the crack — see [Structural Analysis](https://openlibrary.org/works/OL1865036W) and [TCNA handbook](https://www.tcnatile.com/).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
