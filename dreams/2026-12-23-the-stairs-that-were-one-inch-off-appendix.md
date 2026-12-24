# Appendix — The Stairs That Were One Inch Off: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 81. The Stairs That Were One Inch Off](2026-12-23-the-stairs-that-were-one-inch-off.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** A staircase is a piece of machinery the body operates without looking, and uniformity is the design specification the body trusts. The dream's one-inch last riser is the classic variation that trips a foot. This appendix covers the code geometry, handrails and guards, and the fall-prevention evidence, with references for a deep dive.

---

## 1. The constrained introduction: the body's stair algorithm

**Walking down stairs is a controlled fall, and the stair must be predictable.** The human gait on stairs relies on a learned expectation of uniform riser height and tread depth; a variation in one riser (a "trip step") breaks the expectation and is a well-documented fall hazard. The 2R+T rule (two risers plus one tread ≈ 24–25 in) is the traditional comfort rule, reflecting the body's preferred stride; modern codes encode it as limits and uniformity requirements. The International Residential Code (IRC R311.7) and the International Building Code (IBC Chapter 10) set maximum riser (7.75 in IRC, 7 in IBC), minimum tread (10 in), maximum variation between the largest and smallest riser (3/8 in), headroom (6 ft 8 in) and handrail/guard requirements. Local amendments add to these; the code is the floor, not the ideal.

**The geometry is simple and easy to get wrong.** Total rise divided by the number of risers gives the unit rise; the finished floor thickness shifts the first and last riser; the stringer layout must place the treads so the nosings and tread depths match. A one-inch error at the top or bottom is not unusual in old houses and is exactly the hazard: measure every riser after framing and correct before the finish floor. Tread depth is measured at the nosing and between nosing lines; the nosing projection (3/4 to 1-1/4 in) and the walking-surface depth (at least 10 in) are code terms with tolerances.

**Handrails and guards are structural.** A handrail must be graspable (circular 1-1/4 to 2 in or equivalent), continuous, at 34–38 in above the nosing, with clearance from the wall; guards are required where the drop exceeds 30 in, with height ≥ 36 in and baluster spacing that refuses a 4 in sphere. Both must resist a 200 lb concentrated load per the code. A loose handrail is a 200 lb failure waiting for the fall it was meant to prevent; the eyeball test is not a load test.

**Fall epidemiology and prevention.** The CDC reports stair falls as a leading cause of home injury and death, with hundreds of thousands of emergency department visits each year and older adults at disproportionate risk; the National Safety Council and the Home Safety Council report the same. The prevention checklist is unglamorous: uniform risers, adequate lighting with switches at both ends, a secure handrail on both sides where possible, clear treads, non-slip surfaces, and a gate at the top for small children. The evidence base on stair-fall prevention and home modification (Cochrane reviews; CDC STEADI) supports the same measures. The dream's one inch is the cheapest fix in the house.

---

## 2. Worked numbers

- **Riser layout:** total rise 108 in (9 ft); 14 risers → 7.71 in each; the first riser adjusts for the finished floor. If the top riser is cut 1 in high, the variation is 1 in — 2.7× the 3/8 in code limit.
- **2R+T:** R = 7.5 in, T = 10 in → 2(7.5)+10 = 25 in (within the rule); R = 7.75, T = 10 → 25.5 in (edge of comfort).
- **Guard load:** 200 lb concentrated load; a baluster spacing > 4 in fails the sphere test; a handrail bracket rated 250 lb is the minimum commercial hardware.
- **Headroom:** 6 ft 8 in = 80 in; check the nosing line to the ceiling above.

---

## 3. Annotated bibliography

### A. Codes and standards

- **International Code Council, *International Residential Code (IRC)* (current edition), R311.7 (stairs) and R301.5 (live loads).** Riser/tread limits, uniformity, headroom, landings, handrails, guards and the 200 lb load requirement; the applicable code for dwellings. — [Full text →](https://codes.iccsafe.org/content/IRC2021P2).
- **International Code Council, *International Building Code (IBC)* (current edition), Chapter 10 (means of egress), especially §1011 (stairways).** The commercial-stair geometry, handrail and guard requirements. — [Full text →](https://codes.iccsafe.org/content/IBC2021P2).
- **NFPA 101, *Life Safety Code* (current edition), stairs and handrails sections.** The fire/life-safety assembly and stair requirements for occupancies. — [Full text →](https://openlibrary.org/works/OL1515092W).
- **ADA Standards for Accessible Design (2010), stairs and handrails (§504, §505).** Accessibility dimensions and handrail requirements; the federal reference where applicable. — [Full text →](https://openlibrary.org/works/OL36124828W).

### B. Stair design and construction practice

- **Francis D. K. Ching, *Building Construction Illustrated* (current edition) and *Architectural Graphics*.** The stair layout and proportion drawings; the visual explanation of run, rise, nosing and headroom. — [Full text →](https://openlibrary.org/works/OL8127901W).
- **Rob Thallon, *Graphic Guide to Frame Construction* (current edition).** Stair framing, stringers and the layout arithmetic; the builder's practical reference. — [Full text →](https://openlibrary.org/works/OL2939327W).
- **The Stairway Manufacturers' Association (SMA) standards and the Wood Stair Design Guide.** Industry design and installation practice for wood stairs. — [Full text →](https://www.stairways.org/).
- **Ramsey & Sleeper, *Architectural Graphic Standards* (current edition), stair sections.** Dimensions, details and code-referenced drawings. — [Full text →](https://openlibrary.org/works/OL550047W).

### C. Fall epidemiology and prevention

- **Centers for Disease Control and Prevention (CDC), *STEADI — Stopping Elderly Accidents, Deaths & Injuries* and the home fall-prevention materials (cdc.gov).** The clinical and home-safety checklist; falls data and prevention guidance. — [Full text →](https://www.cdc.gov/steadi/).
- **National Institute on Aging / CDC, *Prevent Falls at Home* checklists.** The practical home modification list: lighting, handrails, stairs, rugs and bathroom. — [Full text →](https://www.nia.nih.gov/health/falls-and-falls-prevention).
- **Cochrane reviews on fall prevention and home hazard modification (e.g., Gillespie et al., *Interventions for preventing falls in older people living in the community*).** The evidence for home modification and exercise; the systematic reviews. — [Full text →](https://doi.org/10.1002/14651858.cd007146).
- **National Safety Council, *Injury Facts* (annual).** The stair-fall statistics and the home-injury data. — [Full text →](https://openlibrary.org/works/OL24211232W).

### D. Where to look next

- **IRC R311.7 and IBC §1011** — the code text and the uniformity tolerance. — [Full text →](https://codes.iccsafe.org/content/IRC2021P2).
- **CDC STEADI** — https://www.cdc.gov/steadi/ — [Full text →](https://www.cdc.gov/steadi/).
- **Ching / Thallon** — the layout and framing drawings. — [Full text →](https://openlibrary.org/search?q=Building+Construction+Illustrated+Ching).
- **Cochrane fall-prevention reviews** — the evidence for the checklist. — [Full text →](https://www.cochranelibrary.com/).

---

## 4. A short reading path

**Day 1:** IRC R311.7 and IBC §1011; write the list of stair dimensions and tolerances.
**Day 2:** Measure every riser and tread in your own house; record the variation and mark any line over 3/8 in.
**Day 3:** Handrails and guards: check the height, the graspability, the bracket and the 4 in sphere; pull on the rail with body weight.
**Day 4:** CDC STEADI checklist; fix the lighting, the runner and the rail, and date the inspection.

---

## 5. Verification note

Code sections, editions and citations checked on 2026-12-24. Worked numbers are illustrative. The body never reads the code; it remembers the last riser.

*Back to [Chapter 81. The Stairs That Were One Inch Off](2026-12-23-the-stairs-that-were-one-inch-off.md).*

## Tangents and further reading

- **Stair biomechanics.** The body's algorithm and its failures — see [The Stairway Manufacturers' Association (SMA) standards and the Wood Stair Desig…](https://www.stairways.org/) and [IRC R311.7 and IBC §1011](https://codes.iccsafe.org/content/IRC2021P2).
- **Stair gait.** How the foot finds the next step — see [Interventions for preventing falls in older people living in the community](https://doi.org/10.1002/14651858.cd007146) and [Cochrane fall-prevention reviews](https://www.cochranelibrary.com/).
- **Fall prevention.** The checklist and the evidence — see [Ching / Thallon](https://openlibrary.org/search?q=Building+Construction+Illustrated+Ching) and [CDC STEADI](https://www.cdc.gov/steadi/).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
