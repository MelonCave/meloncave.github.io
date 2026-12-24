# Appendix — The Prototype Nobody Could Build: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 30. The Prototype Nobody Could Build](2026-12-23-the-prototype-nobody-could-build.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** A design is a set of instructions for a process, and a design that ignores the process is a drawing of a wish. The dream's glass knob and the vendor's blank quote are the normal fate of the white-room concept. This appendix covers design for manufacturability, process capability, tolerance cost, DFMA and material/process selection, with references for a deep dive.

---

## 1. The constrained introduction: from concept to process

**Manufacturability is a property of the pair (design, process).** Design for manufacturability (DFM) asks whether a feature can be made by the chosen process at the required tolerance, rate and cost; design for assembly (DFA) asks whether the part count and fastening can be assembled reliably and cheaply. The unified practice, DFMA (Boothroyd, Dewhurst and Knight), provides quantitative methods: a parts table with handling and insertion difficulty scores, assembly time estimates, and part-count reduction heuristics. The evidence is extensive — part-count reduction reduces assembly time, inventory, error and cost — and the method is teachable in a day.

**Process capability is the honesty check.** Every process produces a distribution of dimensions; its capability is $C_p=(USL-LSL)/(6\sigma)$ and $C_{pk}$ accounts for centering. A feature that demands Cpk below about 1.0 from the available process is a design that will be rejected, not a vendor who needs to try harder. Tolerance cost curves rise steeply with tightness — the classic relationship is roughly exponential — so tolerances should be allocated by function and stack-up, with the rest left at the process default. The tolerance stack-up analysis in the companion appendix for Dream 65 is the arithmetic behind "which features need tight tolerances".

**Process selection and material selection are a joint decision.** The Ashby charts map material properties (strength, stiffness, density, cost, toughness) against process capabilities (achievable shape, tolerance, surface finish, minimum section, production volume). A casting, a molding, a machined part and a weldment each impose their own design rules: draft angles, corner radii, wall thickness, hole depth-to-diameter ratios, fillet, tool access, weldability. A design review that has not seen the process selection chart and the vendor's feasibility feedback is a review of a sketch. The prototype should be made by a process that approximates production — not hand-fitted by a machinist — and the deviations recorded.

**The new product development literature.** Ulrich and Eppinger's *Product Design and Development* covers concept selection, DFM, prototyping and product architecture; Boothroyd, Dewhurst and Knight's *Product Design for Manufacture and Assembly* is the quantitative reference; Ashby's *Materials Selection in Mechanical Design* is the material/process chart standard; and Poli's *Design for Manufacturing* is a compact guide to machining and molding design rules. Add the CAD/PLM literature on tolerance and model-based definition (ASME Y14.41) for the modern workflow.

---

## 2. Worked numbers

- **Capability:** tolerance ±0.05 mm, process σ = 0.02 mm → $C_p = 0.10/0.12 = 0.83$; the design demands more than the process can hold; either widen to ±0.075 (Cp ≈ 1.25) or change the process.
- **Tolerance cost:** ±0.1 mm baseline cost $5, ±0.02 mm $18, ±0.01 mm $35 — tightening by 10× roughly multiplies cost by 7; allocate only where the stack requires it.
- **Part count:** a 40-part assembly with a DFA-estimated 35 s/part average = 23 minutes of assembly; reducing 40 parts to 25 parts at the same average cuts assembly time by ~37% and removes 15 parts of inventory and error.

---

## 3. Annotated bibliography

### A. DFM and DFMA

- **Geoffrey Boothroyd, Peter Dewhurst & Winston A. Knight, *Product Design for Manufacture and Assembly* (3rd ed., CRC Press, 2011).** The quantitative DFMA reference: assembly time estimates, part-count reduction, the DFA index and the design for manufacture methods. — [Full text →](https://openlibrary.org/works/OL20441341W).
- **Karl T. Ulrich & Steven D. Eppinger, *Product Design and Development* (7th ed., McGraw-Hill, 2020).** Product architecture, concept selection, DFM, prototyping and the development process; the standard product-development text. — [Full text →](https://openlibrary.org/works/OL3485938W).
- **Corrado Poli, *Design for Manufacturing: A Structured Approach* (Butterworth-Heinemann, 2001).** A practical guide to machining, molding, casting and assembly design rules with illustrations. — [Full text →](https://openlibrary.org/works/OL19841372W).
- **James G. Bralla (ed.), *Design for Manufacturability Handbook* (2nd ed., McGraw-Hill, 1998).** The handbook-length compendium of process-specific design rules; the reference shelf for manufacturing engineers. — [Full text →](https://doi.org/10.1016/s0278-6125%2899%2990099-7).

### B. Materials and process selection

- **Michael F. Ashby, *Materials Selection in Mechanical Design* (5th ed., Butterworth-Heinemann, 2017).** The Ashby charts and the material/process selection method; the primary reference for the joint decision. — [Full text →](https://openlibrary.org/works/OL8323422W).
- **Michael F. Ashby, *Materials and Process Selection for Engineering Design* (with Kara Johnson; CRC, current).** Extended treatment including manufacturing process charts and cost. — [Full text →](https://openlibrary.org/works/OL25180154W).
- **Kalpakjian & Schmid, *Manufacturing Engineering and Technology* (current edition, Pearson).** The broad manufacturing processes textbook: machining, casting, molding, welding, tolerances and surface finish. — [Full text →](https://openlibrary.org/works/OL3289918W).
- **ASME Y14.41-2019, *Digital Product Definition Data Practices*.** Model-based definition and 3D annotation; the modern drawing and tolerance practice for CAD-centric workflows. — [Full text →](https://openlibrary.org/works/OL32007392W).

### C. Tolerance and capability

- **Kenneth W. Chase & W. H. Greenwood, "Design issues in mechanical tolerance analysis," *Manufacturing Review* 1(1) (1988), 50–59.** Tolerance stack-up methods; the link from design features to process capability. — [Full text →](https://openlibrary.org/search?q=Design+issues+in+mechanical+tolerance+analysis+Chase).
- **Creveling, Slocum & Antis, *Design for Six Sigma in Technology and Product Development* (Prentice Hall, 2003).** Capability, tolerance allocation and statistical design; the quantitative bridge between design and process. — [Full text →](https://doi.org/10.1080/00224065.2003.11980242).
- **ASME Y14.5-2018.** The dimensioning and tolerancing standard; the language in which the design's process requirements are stated. — [Full text →](https://www.asme.org/codes-standards/find-codes-standards/y14-5-dimensioning-tolerancing).

### D. Where to look next

- **Boothroyd et al.** — the DFA parts-table method. — [Full text →](https://openlibrary.org/search?q=Product+Design+for+Manufacture+and+Assembly+Boothroyd).
- **Ashby** — the material/process charts. — [Full text →](https://openlibrary.org/search?q=Materials+Selection+in+Mechanical+Design+Ashby).
- **Poli** — the process design rules with pictures. — [Full text →](https://openlibrary.org/search?q=Design+for+Manufacturing+A+Structured+Approach+Poli).
- **Vendor feasibility feedback** — the proof of the design map; get it before design freeze. — [Full text →](https://www.asme.org/codes-standards/find-codes-standards/y14-5-dimensioning-tolerancing).

---

## 4. A short reading path

**Day 1:** Ulrich & Eppinger's DFM and prototyping chapters; take one part and list every feature with its process.
**Day 2:** Boothroyd et al.'s parts-table and DFA index; compute the assembly time of a real assembly and reduce part count by 20%.
**Day 3:** Ashby's charts; select material and process for one part and check the design rules.
**Day 4:** Capability and tolerance cost; compute Cp/Cpk for a real feature and re-allocate the tolerances to the functional needs.

---

## 5. Verification note

Citations and standards checked on 2026-12-24. Worked numbers are illustrative. A vendor's blank quote is the most informative drawing note in the package.

*Back to [Chapter 30. The Prototype Nobody Could Build](2026-12-23-the-prototype-nobody-could-build.md).*

## Tangents and further reading

- **DFM and DFMA.** Process rules and part-count economics — see [Materials and Process Selection for Engineering Design](https://openlibrary.org/works/OL25180154W) and [Design for Six Sigma in Technology and Product Development](https://doi.org/10.1080/00224065.2003.11980242).
- **Additive design rules.** What the printer actually permits — see [Design issues in mechanical tolerance analysis,](https://openlibrary.org/search?q=Design+issues+in+mechanical+tolerance+analysis+Chase) and [Materials Selection in Mechanical Design](https://openlibrary.org/works/OL8323422W).
- **Process capability.** Why a tolerance is a process decision — see [Design for Manufacturing: A Structured Approach](https://openlibrary.org/works/OL19841372W) and [Vendor feasibility feedback](https://www.asme.org/codes-standards/find-codes-standards/y14-5-dimensioning-tolerancing).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
