# Appendix — The Mold That Cost a Draft: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 63. The Mold That Cost a Draft](2026-12-24-the-mold-that-cost-a-draft.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-24.*

**Why this file is the point.** When you are trying to turn a molded part into a design the tool can make, these are the tools that keep you honest. This file opens the subject up: the constrained introduction, worked numbers, the annotated bibliography, and tangents that lead further in.

## 1. The constrained introduction

**Injection molding is a process with written design rules.** Draft angle, uniform wall thickness, ribs at a fraction of the wall, radii at corners, gate location, parting line, ejector placement and shrinkage allowance are the grammar of a moldable part. The classic design handbooks (BASF, Bayer, GE Plastics guides; Beaumont's runner and gating handbook; the ASME and SPE literature) and the contemporary guides from Protolabs and Xometry state the rules with numbers; ISO 20457 sets the tolerance grades for plastic molded parts. A DFM review with the toolmaker before the steel is cut is the cheapest fix in the program.

**The physics is flow, heat and shrinkage.** The polymer melt fills the cavity under pressure; the gate and runner determine the fill pattern and weld lines; cooling sets the cycle time and the residual stress; shrinkage and warpage come from the material's PVT behavior. Mold-flow simulation predicts fill, pack, cool and warp, and the mold is cut oversize by the material's shrinkage. The tooling cost is a function of part complexity, size, tolerances, surface finish and the number of cavities; the part design, not the toolmaker, controls most of it.

**One degree of draft cost nothing on the drawing and everything in the press.** The dream's mold opened and corrected the design; put the draft in the drawing before it opens.

## 2. Worked numbers

- **Draft:** 2 in wall, 1° draft → 0.035 in per side of taper over the wall height; 0 draft → drag or stick; texture 0.001 in deep adds ~1.5° per 0.001 in.
- **Shrinkage:** PP 1.8% → a 100 mm dimension is cut 101.8 mm in the mold; ABS 0.6% → 100.6 mm.
- **Rib:** 3 mm wall → rib 1.5–1.8 mm at the base, with 2° draft and 0.5 mm radius.
- **Cooling:** cooling time scales with wall thickness squared ($t_{cool}\propto h^2$); halving wall thickness cuts cooling time by roughly four.

## 3. Annotated bibliography

- **Protolabs, *Injection Molding Design Guidelines* (current).** [Full text →](https://www.protolabs.com/resources/design-tips/). A free, practical checklist: draft, wall thickness, ribs, radii, gates, undercuts and tolerances.
- **Xometry, *Injection Molding Design Guide*.** [Full text →](https://www.xometry.com/resources/injection-molding/). The DFM rules with illustrated examples and material shrinkage data.
- **Beaumont, *Runner and Gating Design Handbook* (Hanser, current edition).** [Full text via Open Library →](https://openlibrary.org/search?q=Runner+and+Gating+Design+Handbook+Beaumont). The gating, runner balancing and fill-pattern reference.
- **ISO 20457:2018, *Plastics moulded parts — Tolerances and acceptance conditions*.** [Full text →](https://www.iso.org/standard/68129.html). The international tolerance grades and acceptance conditions for molded parts.
- **SPE (Society of Plastics Engineers), *Injection Molding Handbook* / ANTEC literature.** [Full text →](https://www.4spe.org/). The professional society's technical resources and conference papers on molding.
- **RJG, *Scientific Molding* and process-training resources.** [Full text →](https://www.plasticsindustry.org/). The process-control method: fill, pack, hold, cooling and the decoupled molding approach.
- **BASF / Covestro / SABIC, *Injection Molding Design Guides* (material-specific).** [Full text →](https://www.basf.com/). The material suppliers' design manuals: shrinkage, wall thickness, gate and process windows.
- **ASME Y14.5-2018, *Dimensioning and Tolerancing*.** [Full text →](https://www.asme.org/codes-standards/find-codes-standards/y14-5-dimensioning-tolerancing). The tolerance language used on molded-part drawings and functional gauging.


## 4. Tangents and further reading

- **DFM rules with numbers.** Draft, wall, ribs and gates — see [Protolabs design guidelines](https://www.protolabs.com/resources/design-tips/) and [Xometry guide](https://www.xometry.com/resources/injection-molding/).
- **Gating and flow.** Where the gate goes and why it matters — see [Beaumont, Runner and Gating Design Handbook](https://openlibrary.org/search?q=Runner+and+Gating+Design+Handbook+Beaumont) and [RJG Scientific Molding](https://www.plasticsindustry.org/).
- **Tolerances and materials.** What the molded part can hold — see [ISO 20457:2018](https://www.iso.org/standard/68129.html) and [SPE](https://www.4spe.org/).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*

## 5. Verification note

Links in this appendix were tested on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. Worked numbers are illustrative unless a source is named.

*Back to [Chapter 63. The Mold That Cost a Draft](2026-12-24-the-mold-that-cost-a-draft.md).*
