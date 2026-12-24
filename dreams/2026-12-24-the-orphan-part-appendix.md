# Appendix — The Orphan Part: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 14. The Orphan Part](2026-12-24-the-orphan-part.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-24.*

**Why this file is the point.** When you are trying to tell a part that will still be available from a part that is already an orphan, these are the tools that keep you honest. This file opens the subject up: the constrained introduction, worked numbers, the annotated bibliography, and tangents that lead further in.

## 1. The constrained introduction

**Every long-life system carries a lifecycle clock.** Diminishing Manufacturing Sources and Material Shortages (DMSMS) is the discipline of tracking part availability against the program's production and support life. Commercial electronics turn over in a few years while defense and industrial systems live for decades; the result is last-time-buy notices, counterfeit risk and redesign scrambles. The standard practice (DoD's DMSMS guidebook, DLA and NASA programs, IEC 62402 obsolescence management) is a BOM-level watch list with lifecycle status, last-time-buy dates, alternate candidates and a dated review.

**The arithmetic is a bridge.** A last-time buy of $Q$ units at demand $D$ covers $Q/D$ years; against that you compare the redesign and qualification lead time plus margin. If the buy does not bridge the redesign, the program has a cliff with a date on it. Carrying cost makes the greedy buy expensive — stock that is never used is a warehouse of the same kind as the dream's — so the buy quantity and the redesign schedule are optimized together. Part criticality (RPN or a criticality matrix) ranks which parts get the engineering attention, and form-fit-function qualification turns a pin-compatible guess into a tested alternate.

**The orphan is forecastable.** The references below are the DoD and NASA handbooks, the standards and the case literature; read them with a BOM open.

## 2. Worked numbers

- **Last-time buy coverage:** demand 500/yr, buy 2,000 → 4 years of coverage; redesign + qualification lead time is 3 years + 1 year margin → the buy exactly bridges.
- **Carrying cost:** 2,000 units at $10 = $20k, carrying 25%/yr ≈ $5k/yr; a $60k redesign over 3 years may be cheaper than holding ten years of stock.
- **RPN:** probability 6 × impact 9 × detectability 4 = 216; rank the BOM and assign the top 10% of parts a dated watch-list review.
- **FFF check:** alternate with same footprint but 85°C rating vs 125°C required → fails function; not a drop-in.

## 3. Annotated bibliography

- **U.S. Department of Defense, *Diminishing Manufacturing Sources and Material Shortages (DMSMS) Guidebook* (SD-22, current edition).** [Full text →](https://www.dau.edu/tools/dmsms-guidebook). The DoD's practical guide to DMSMS programs, BOM watch lists, last-time buys and redesign.
- **Defense Logistics Agency, *DMSMS Program*.** [Full text →](https://www.dla.mil/Special-Programs/DMSMS/). The DLA program page with tools, notices and case guidance for obsolescence.
- **NASA, *DMSMS and Obsolescence Management* (NEPP).** [Full text →](https://nepp.nasa.gov/). NASA's parts and obsolescence program; long-life system guidance and alerts.
- **IEC 62402:2019, *Obsolescence management*.** [Full text →](https://webstore.iec.ch/). The international standard for obsolescence management plans and processes.
- **U.S. Government Accountability Office, *Weapon System Requirements and Obsolescence* reports (GAO).** [Full text →](https://www.gao.gov/). GAO audits of DMSMS and parts obsolescence in defense programs; the empirical record.
- **SAE International, *G-19 DMSMS standards and technical reports*.** [Full text →](https://www.sae.org/). Industry standards for obsolescence management and parts data exchange.
- **U.S. Department of Defense, *SD-22 DMSMS Guidebook* companion tools and case studies.** [Full text →](https://www.dau.edu/). Templates for the watch list, last-time-buy analysis and the redesign decision.
- **ISO 9001 / AS9100 configuration and parts management guidance.** [Full text →](https://www.iso.org/standard/62085.html). The quality-system context for configuration control and part changes.


## 4. Tangents and further reading

- **Programs and watch lists.** How DMSMS programs track parts against the program clock — see [DoD DMSMS Guidebook](https://www.dau.edu/tools/dmsms-guidebook) and [DLA DMSMS](https://www.dla.mil/Special-Programs/DMSMS/).
- **The obsolescence standard.** A plan, not a scramble — see [IEC 62402:2019](https://webstore.iec.ch/) and [NASA NEPP DMSMS](https://nepp.nasa.gov/).
- **The empirical record.** What audits find in real programs — see [GAO](https://www.gao.gov/) and [SAE G-19](https://www.sae.org/).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*

## 5. Verification note

Links in this appendix were tested on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. Worked numbers are illustrative unless a source is named.

*Back to [Chapter 14. The Orphan Part](2026-12-24-the-orphan-part.md).*
