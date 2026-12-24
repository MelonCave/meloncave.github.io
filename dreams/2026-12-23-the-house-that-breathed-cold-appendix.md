# Appendix — The House That Breathed Cold: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 74. The House That Breathed Cold](2026-12-23-the-house-that-breathed-cold.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** A house is a thermal and moisture system, and the furnace is the last thing to buy. The dream's line of light through the wall is a thermal bridge — the path the R-value chart forgot. This appendix covers heat transfer, air leakage, moisture, envelope diagnostics and load calculation, with references for a deep dive.

---

## 1. The constrained introduction: heat, air and water

**Heat moves by conduction, convection and radiation, and through the envelope all three meet.** Conduction through each layer follows $q=A\Delta T/R$; the assembly R comes from the layer resistances plus the surface films; the U-factor is $1/R$. Framing members (studs, plates, headers, corners, window frames) are thermal bridges: a 2×6 wall with batt insulation has a framing fraction of 15–25% and a whole-wall R lower than the cavity R; continuous exterior insulation, insulated sheathing and careful detailing reduce the bridge. Windows and doors multiply the problem through their frames and edges.

**Air carries more heat than the R-value suggests.** A leaky envelope moves warm moist air out at the top and cold air in at the bottom (the stack effect), and wind drives it sideways; the latent heat carried by the escaping moisture and the discomfort of the cold draft are the practical result. The diagnostic is the blower door: a fan pressurizes the house to 50 Pa and measures the airflow (CFM50); dividing by the volume gives ACH50, and a conversion (roughly ACH50/20, or the LBL/ASHRAE correlation) estimates natural air changes per hour. Air sealing is usually the highest-return improvement per dollar; the air barrier is details, not a product.

**Moisture is the other half of the design.** Water vapor diffuses and air carries it; condensation happens where a surface is below the dew point. The design rules (the "perfect wall" sequence from Joseph Lstiburek: water control, air control, vapor control, thermal control) order the layers from the outside in; the classic failures are the warm-side vapor retarder in a cold climate, the cold-side one in a hot-humid climate, and the missing air seal that carries moisture into the wall. Drying potential must exceed wetting potential; the assembly is an engineered system, not a stack of products.

**The load calculation and diagnostics.** Manual J (ACCA) is the residential load-calculation standard: design temperatures, areas, U-factors, infiltration, gains and orientation; Manual S and D size and select the equipment and ducts. Oversizing causes short cycling and humidity problems; undersizing fails on the design day. The diagnostic sequence — blower door, infrared camera, duct-blaster and a written load calculation — turns the house into numbers. The building-science references are Lstiburek's Building Science Corporation papers, Rose's *Water in Buildings*, the ASHRAE Handbook of Fundamentals, and the Department of Energy / NREL guidance.

---

## 2. Worked numbers

- **Wall conduction:** 1,000 ft² wall, ΔT 40°F, R-13 cavity → $q=1000\times40/13\approx3{,}077$ BTU/h; with 20% framing at R-4, $U_{\text{eff}}=0.8/13+0.2/4=0.1115$ → effective R ≈ 9.0 and $q\approx4{,}444$ BTU/h — the bridge costs ~1,400 BTU/h.
- **Blower door:** 3,000 CFM50 in a 2,000 ft² house with 16,000 ft³ volume → ACH50 = 3,000×60/16,000 = 11.25; natural infiltration roughly 11.25/20 ≈ 0.56 ACH — leaky; target ≤ 3 ACH50 in a cold climate with an air-sealed and insulated envelope.
- **Window:** 100 ft² of single-pane R-1 vs. double-pane low-e R-3: at ΔT 40°F, 4,000 vs 1,333 BTU/h — a 2,667 BTU/h difference.

---

## 3. Annotated bibliography

### A. Building science and envelope design

- **ASRAE Handbook — Fundamentals (current edition), chapters on heat, air and moisture transfer and thermal comfort.** The engineering reference for the physics and the design data. — [Full text →](https://www.ashrae.org/technical-resources/ashrae-handbook).
- **Joseph Lstiburek, *The Perfect Wall* and the Building Science Corporation papers (buildingscience.com).** The layering sequence (water, air, vapor, thermal) and the cold-climate details; free and practical. — [Full text →](https://www.buildingscience.com/).
- **William B. Rose, *Water in Buildings: An Architect's Guide to Moisture and Mold* (Wiley, 2005).** The moisture physics and the building failures that follow; the best book on the subject. — [Full text →](https://openlibrary.org/works/OL21512950W).
- **William A. Shurcliff, *Air-to-Air Heat Exchangers* / the residential ventilation literature; ASHRAE Standard 62.2.** Ventilation requirements and the role of mechanical ventilation in a tight house. — [Full text →](https://openlibrary.org/works/OL10398252W).
- **NIST, *Building Science* and envelope-thermal publications (nist.gov).** Measurement and modeling research on envelope performance. — [Full text →](https://openlibrary.org/works/OL7046217W).

### B. Diagnostics and load calculation

- **ACCA, *Manual J — Residential Load Calculation* (current edition).** The standard residential load calculation; Manual S (equipment selection) and Manual D (duct design) complete the set. — [Full text →](https://openlibrary.org/works/OL693822W).
- **RESNET, *Mortgage Industry National Home Energy Rating Standards* (HERS) and the blower door/duct-blaster protocols.** The U.S. rating and diagnostic standards; the ACH50 and duct leakage measurement procedures. — [Full text →](https://www.resnet.us/).
- **ASHRAE Standard 152, *Method of Test for Determining the Design and Seasonal Efficiencies of Residential Thermal Distribution Systems*.** The duct efficiency test standard. — [Full text →](https://openlibrary.org/works/OL5068685W).
- **U.S. Department of Energy / NREL, *Building America* and *Building Energy Codes Program* resources (energy.gov, nrel.gov).** Envelope details, climate-zone guidance and the code baselines (IECC). — [Full text →](https://www.energy.gov/eere/buildings/building-america).

### C. Comfort, moisture and health

- **ASHRAE Standard 55, *Thermal Environmental Conditions for Human Occupancy*.** Comfort temperature, humidity and air-speed ranges; the standard behind "the wall says 41". — [Full text →](https://openlibrary.org/works/OL6589719W).
- **ASHRAE Standard 62.2, *Ventilation and Acceptable Indoor Air Quality in Residential Buildings*.** The ventilation rate requirements for tight houses. — [Full text →](https://www.ashrae.org/technical-resources/bookstore/standards-62-1-62-2).
- **EPA, *Moisture Control Guidance for Building Design, Construction and Maintenance* (EPA 402-F-13-053, 2013).** The practical moisture-control guidance; free from EPA. — [Full text →](https://openlibrary.org/works/OL41175252W).

### D. Where to look next

- **Building Science Corporation** — https://www.buildingscience.com/ — [Full text →](https://www.buildingscience.com/).
- **ASHRAE Handbook of Fundamentals** — the heat and moisture chapters. — [Full text →](https://openlibrary.org/works/OL6589721W).
- **ACCA Manual J** — the load calculation. — [Full text →](https://www.acca.org/standards/technical-manual).
- **DOE Building America** — https://www.energy.gov/eere/buildings/ — [Full text →](https://www.energy.gov/eere/buildings/building-america).

---

## 4. A short reading path

**Day 1:** ASHRAE Fundamentals heat-transfer chapter; compute the wall R and U with framing.
**Day 2:** Rose's *Water in Buildings* and Lstiburek's perfect-wall papers; sketch the layer order for a cold-climate wall.
**Day 3:** Blower door and duct-blaster protocols; interpret ACH50 and estimate infiltration.
**Day 4:** Manual J load calculation for one room; compare with the existing equipment size.

---

## 5. Verification note

Standards, publications and citations checked on 2026-12-24. Worked numbers are illustrative and derived in the text. The furnace heats the house; the envelope decides how much of the heat stays.

*Back to [Chapter 74. The House That Breathed Cold](2026-12-23-the-house-that-breathed-cold.md).*

## Tangents and further reading

- **Thermal bridging.** Where the heat actually leaves — see [Thermal Environmental Conditions for Human Occupancy](https://openlibrary.org/works/OL6589719W) and [Method of Test for Determining the Design and Seasonal Efficiencies of Residenti…](https://openlibrary.org/works/OL5068685W).
- **Air leakage.** The leak that carries the heat — see [Air-to-Air Heat Exchangers](https://openlibrary.org/works/OL10398252W) and [Ventilation and Acceptable Indoor Air Quality in Residential Buildings](https://www.ashrae.org/technical-resources/bookstore/standards-62-1-62-2).
- **Hygrothermal design.** Dew point, drying and the wall — see [Moisture Control Guidance for Building Design, Construction and Maintenance](https://openlibrary.org/works/OL41175252W) and [The Perfect Wall](https://www.buildingscience.com/).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
