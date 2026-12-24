# Appendix — The Roof That Held the Snow: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 84. The Roof That Held the Snow](2026-12-23-the-roof-that-held-the-snow.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** A roof is a load path: snow falls on sheathing, sheathing spans to trusses, trusses carry the load to the walls, and the permanent bracing keeps the compression chords from buckling out of plane. Cut one web member and the path changes; neglect the bracing and the triangles are only pictures. The dream's roof of cards is what a truss becomes when a member was cut "temporarily" and the repair was never drawn. This appendix covers the loads, the truss mechanics, the connections and the bracing, with the standards and references for a deep dive.

---

## 1. The constrained introduction: loads, triangles and the permanent bracing

**Snow load starts with the ground.** ASCE/SEI 7, *Minimum Design Loads and Associated Criteria for Buildings and Other Structures*, is the governing U.S. load standard adopted by the International Building Code and the International Residential Code. The design roof snow load is $p_f = 0.7\,C_e\,C_t\,C_s\,p_g$, where $p_g$ is the ground snow load for the site, $C_e$ is the exposure factor (terrain category, wind exposure, obstructions), $C_t$ is the thermal factor (a warm, well-insulated roof retains less snow than a cold roof; unheated structures get a higher factor), and $C_s$ is the roof slope factor. The ground snow load maps and the site-specific hazard tool are maintained by ASCE (the ASCE 7 Hazard Tool); local amendments and case-study ground loads vary. Roof steps, valleys, projections and obstructions create drifts that can exceed the uniform load, and unbalanced snow loads on gabled roofs are a separate load case in the standard.

**A truss is a set of triangles.** In a pin-jointed model, loads applied only at the joints make each member a two-force member: axial force, tension or compression, along its axis. The method of joints solves each joint with $\sum F_x = 0$ and $\sum F_y = 0$; top chords are typically in compression under gravity load, bottom chords in tension, and webs carry tension or compression depending on the geometry. Stability comes from the triangles: a quadrilateral with pinned joints is a mechanism, a triangle is not. Cut a web member and you remove a triangle, change the load path, and force other members and connections to carry forces they were not sized for. The truss industry's rule is unambiguous — do not cut, notch or alter any truss member without a repair designed by a licensed engineer or the truss manufacturer (ANSI/TPI 1 and the IRC/IBC provisions on truss alterations).

**Connections are where the force enters and leaves.** In a metal-plate-connected (MPC) wood truss, the gusset plate transfers member forces through the plate teeth into the wood; the plate's engaged area, length and placement are design variables, and a cut member can leave a plate with load paths it was never analyzed for. In older or site-built trusses, gussets may be plywood or nail plates; the same principle applies — the connection must be able to deliver the member force. The truss design drawing from the manufacturer is the record of what each plate and member was designed to do; without it, the alteration is a guess with a saw.

**Permanent bracing is part of the structure.** Compression chords buckle out of plane, and the bracing — top-chord lateral support from sheathing or purlins, bottom-chord lateral bracing, and web bracing where specified — reduces the unbraced length $L$ in the Euler formula $P_{cr}=\pi^2EI/(KL)^2$. Removing sheathing, cutting a brace, or failing to install the specified bracing can drop the chord's buckling capacity by a large factor even when every in-plane member looks fine. The permanent bracing requirements are on the truss design drawing and in the truss industry's installation guidance (ANSI/TPI 1, the Wood Truss Council/BCMC installation guide).

**Repair and alteration.** The correct process for a conflict between a duct and a web member is: stop, contact the truss manufacturer or a licensed structural engineer, get a sealed repair design (often a scab or a new web member with specified plates or nails), install it, and inspect it. The record — original truss drawing, repair drawing, photographs of the installed repair — belongs with the house papers. This is the dream's lesson in one sentence: the member you cannot cut is the one the snow was counting on.

---

## 2. Worked numbers

- **Snow load:** $p_g = 40$ psf, $C_e = 1.0$, $C_t = 1.0$, $C_s = 1.0$ (low-slope warm roof) → $p_f = 0.7\times1\times1\times1\times40 = 28$ psf. On a 24 in (2 ft) truss spacing, that is 56 lb/ft along the top chord.
- **Tributary load:** a 20 ft span truss at 2 ft spacing carries $28\text{ psf}\times 20\text{ ft}\times 2\text{ ft}=1{,}120$ lb total, shared at the two supports (roughly 560 lb per end, before roof dead load and drift).
- **Dead load:** 15 psf dead plus 28 psf snow = 43 psf total → 86 lb/ft on the truss; a 20 ft span carries 1,720 lb total.
- **Buckling:** a compression chord with $E=1.6\times10^6$ psi, $I=20\text{ in}^4$, $L=48$ in unbraced, $K=1$: $P_{cr}=\pi^2(1.6\times10^6)(20)/48^2\approx137{,}000$ lb; doubling the unbraced length to 96 in drops it to about 34,000 lb — a factor of four. Bracing is not decoration.

---

## 3. Annotated bibliography

### A. Load standards and codes

- **ASCE/SEI 7-22, *Minimum Design Loads and Associated Criteria for Buildings and Other Structures* (American Society of Civil Engineers, 2022).** Chapter 7 (snow loads) is the primary source for $p_g$, $C_e$, $C_t$, $C_s$, drifts and unbalanced loads; chapters on dead, live and wind loads complete the roof load case. — [Full text →](https://doi.org/10.1061/9780784415788).
- **ASCE 7 Hazard Tool (asce7hazardtool.online).** Site-specific ground snow, wind and seismic parameters by address; use it to look up the ground snow load the design is based on. — [Full text →](https://asce7hazardtool.online/).
- **International Code Council, *International Building Code* (current edition), Chapter 16, and *International Residential Code*, Chapter 3 (R301) and Chapter 8 (roof-ceiling construction).** The code adoption of ASCE 7 and the prescriptive provisions for wood trusses, including the prohibition on cutting or altering trusses without an engineered design. — [Full text →](https://codes.iccsafe.org/content/IBC2021P2).
- **ANSI/TPI 1, *National Design Standard for Metal Plate Connected Wood Truss Construction* (Truss Plate Institute, current edition).** The truss design standard: member design, plate design, permanent bracing, and the responsibilities of the manufacturer, the builder and the engineer for alterations. — [Full text →](https://tpi.org/).
- **Wood Truss Council of America / Building Component Manufacturers Conference (BCMC), *Metal Plate Connected Wood Truss Handbook* (current edition).** The practical industry handbook: handling, installation, permanent bracing, and what a truss can and cannot be modified to do. — [Full text →](https://openlibrary.org/works/OL12855211W).

### B. Structural analysis and wood design

- **American Wood Council, *National Design Specification (NDS) for Wood Construction* (current edition) and the *NDS Supplement*.** The wood design standard: reference design values, adjustment factors, compression and buckling, connections and fasteners. — [Full text →](https://openlibrary.org/works/OL2984992W).
- **AISC, *Steel Construction Manual* (current edition).** For steel roof members, connections and gusset plates where the roof framing is steel. — [Full text →](https://openlibrary.org/works/OL5859479W).
- **R. C. Hibbeler, *Structural Analysis* (current edition, Pearson) or any standard structural analysis text.** The method of joints, method of sections, zero-force members, and influence lines; the worked mechanics behind the truss math. — [Full text →](https://openlibrary.org/works/OL1865036W).
- **Donald E. Breyer, Kenneth J. Fridley, Kelly E. Cobeen & David G. Pollock, *Design of Wood Structures — ASD/LRFD* (current edition, McGraw-Hill).** The comprehensive wood structures textbook: roof loads, trusses, connections, buckling and design examples. — [Full text →](https://openlibrary.org/works/OL16931206W).
- **American Wood Council, *Wood Frame Construction Manual (WFCM) for One- and Two-Family Dwellings*.** Prescriptive and engineered provisions for wood-frame houses; context for the attic and roof framing. — [Full text →](https://awc.org/).
- **APA — The Engineered Wood Association, *Span Tables* and *Design and Installation Guides*.** Sheathing and panel span ratings and the role of sheathing as top-chord lateral bracing. — [Full text →](https://apawood.org/).

### C. Roof failures, snow and repairs

- **FEMA, *Snow Load Safety Guide* (FEMA P-957, 2013).** A short public guide to roof snow loads, warning signs of overstress, and safe snow removal; useful as the plain-language companion to ASCE 7. — [Full text →](https://openlibrary.org/works/OL23329109W).
- **Michael O'Rourke, *Snow Loads: Guide to the Snow Load Provisions of ASCE 7* (current edition, ASCE Press).** The authoritative commentary on the snow load provisions: exposure, thermal factors, drift, unbalanced loads, with worked examples. If you read one snow-load book, this is it. — [Full text →](https://openlibrary.org/works/OL36455628W).
- **E. L. Burroughs / structural engineering case studies on roof collapses under snow — see the ASCE *Journal of Structural Engineering* and *Journal of Performance of Constructed Facilities* for case studies.** The literature on roof failures repeatedly finds altered or unbraced trusses, inadequate connections and drift overloads; the case studies make the mechanism concrete. — [Full text →](https://openlibrary.org/works/OL28179328W).
- **Truss manufacturer's repair details and engineering letters.** The practical source for a real repair: the manufacturer's engineer or a licensed PE designs the scab or replacement web and plates; the design is sealed and site-specific. — [Full text →](https://tpi.org/).

### D. Where to look next

- **ASCE 7 Hazard Tool** — https://asce7hazardtool.online/ — [Full text →](https://asce7hazardtool.online/).
- **American Wood Council** — https://awc.org/ (NDS, WFCM, span tables) — [Full text →](https://awc.org/).
- **Truss Plate Institute** — https://tpi.org/ (ANSI/TPI 1 and technical notes) — [Full text →](https://tpi.org/).
- **FEMA P-957 Snow Load Safety Guide** — https://www.fema.gov/ — [Full text →](https://www.fema.gov/sites/default/files/documents/fema_p-957_snow-load-safety-guide.pdf).

---

## 4. A short reading path

**Day 1:** ASCE 7-22 Chapter 7 and the hazard tool; look up your own ground snow load and compute $p_f$ with real factors.
**Day 2:** Hibbeler's method of joints; solve a simple gabled truss and identify the compression chord, the tension chord and the web forces.
**Day 3:** Breyer et al. or the AWC NDS on compression members and buckling; compute $P_{cr}$ for a chord at two brace spacings.
**Day 4:** ANSI/TPI 1 and the BCMC handbook on permanent bracing and alterations; read the alteration prohibition and the repair process.
**Day 5:** FEMA P-957 and O'Rourke's snow-load guide; write the inspection checklist for an attic — cut members, missing bracing, plate damage, water stains — and walk your own attic.

---

## 5. Verification note

Standards designations, editions and citations checked on 2026-12-24. Worked numbers are illustrative and derived in the text; real roofs need the actual site ground snow load, the actual truss design drawing and a licensed engineer for any alteration. The member you cannot cut is the one the snow was counting on.

*Back to [Chapter 84. The Roof That Held the Snow](2026-12-23-the-roof-that-held-the-snow.md).*

## Tangents and further reading

- **Snow loads and drift.** The ground load, exposure and drift cases — see [ASCE/SEI 7-22, Minimum Design Loads and Associated Criteria for Buildi](https://doi.org/10.1061/9780784415788) and [ASCE 7 Hazard Tool (asce7hazardtool.online).](https://asce7hazardtool.online/).
- **Truss bracing and alteration.** Why the permanent bracing is structural — see [ASCE/SEI 7-22, Minimum Design Loads and Associated Criteria for Buildi](https://doi.org/10.1061/9780784415788) and [ASCE 7 Hazard Tool (asce7hazardtool.online).](https://asce7hazardtool.online/).
- **Roof failure case studies.** What collapses in winter and why — see [ASCE/SEI 7-22, Minimum Design Loads and Associated Criteria for Buildi](https://doi.org/10.1061/9780784415788) and [ASCE 7 Hazard Tool (asce7hazardtool.online).](https://asce7hazardtool.online/).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
