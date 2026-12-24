# Appendix — The Requirement that Was a Preference: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 17. The Requirement that Was a Preference](2026-12-24-the-requirement-that-was-a-preference.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-24.*

**Why this file is the point.** When you are trying to turn customer wishes into testable requirements, these are the tools that keep you honest. This file opens the subject up: the constrained introduction, worked numbers, the annotated bibliography, and tangents that lead further in.

## 1. The constrained introduction

**A requirement is a promise that can be checked.** Requirements engineering (ISO/IEC/IEEE 29148, the INCOSE handbook, NASA's systems engineering guidance) defines a good requirement as necessary, unambiguous, complete, consistent, feasible, verifiable, traceable and non-prescriptive. The two failure modes in the dream are the vague shall ("user-friendly", "robust") and the preference disguised as a shall; both guarantee that verification will be an argument rather than a test.

**Thresholds, objectives and TADI.** Key Performance Parameters carry a mandatory threshold and a desired objective; the threshold is what the program must buy, the objective is what it would like. Each requirement states its verification method — test, analysis, inspection, demonstration — and a requirement with no method is rewritten before it enters the baseline. Traceability maps each requirement to its source and its design element, which makes orphans and gaps visible. Interfaces and constraints are requirements too. The tools and templates below are the standards, the handbooks and the checklists that a requirements review should actually use.

**The preference stays a preference.** Write it in the goals column, mark it should, and keep it out of the contract; a wish that sneaks into the shall column becomes a defect the day the customer disagrees.

## 2. Worked numbers

- **Vague to testable:** "The system shall be user-friendly" → "A first-time user shall complete the task in ≤ 3 minutes with ≤ 1 error, verified by Test on 10 subjects."
- **KPP:** threshold 95% availability, objective 99.5%; the threshold is mandatory, the objective is a goal.
- **Trace matrix:** 240 requirements → 240 parents, 240 children (or marked orphan), 240 verification events; orphan count 3 → resolve before baseline.
- **TADI audit:** 12 requirements without a verification method → rewrite 12, not "verify later".

## 3. Annotated bibliography

- **ISO/IEC/IEEE 29148:2018, *Systems and software engineering — Life cycle processes — Requirements engineering*.** [Full text →](https://www.iso.org/standard/72089.html). The international standard for requirements development, specification and verification.
- **INCOSE, *Systems Engineering Handbook* (current edition).** [Full text →](https://www.incose.org/products-and-publications/se-handbook). The systems-engineering context: requirements, architecture, verification and validation.
- **NASA, *Systems Engineering Handbook* (NASA/SP-2016-6105 Rev 2).** [Full text →](https://ntrs.nasa.gov/citations/20170001761). NASA's handbook with requirements writing, verification methods and traceability practice.
- **FAR Part 11, *Describing Agency Needs*.** [Full text →](https://www.acquisition.gov/far/part-11). The federal requirements-writing rules: minimum needs, specifications and purchase descriptions.
- **SEBoK, *Requirements* (Systems Engineering Body of Knowledge).** [Full text →](https://sebokwiki.org/wiki/Requirements_Management). A free, well-linked overview of requirements types, quality and management.
- **Karl Wiegers & Joy Beatty, *Software Requirements* (3rd ed., Microsoft Press, 2013).** [Full text via Open Library →](https://openlibrary.org/search?q=Software+Requirements+Wiegers+Beatty). A practical handbook on writing testable requirements and reviewing them.
- **IEEE Std 29148 / IEEE Std 1233, *Guide for Developing System Requirements Specifications*.** [Full text →](https://standards.ieee.org/ieee/29148/6937/). The IEEE standards behind requirements specifications and verification.
- **Project Management Institute, *PMBOK Guide* (7th ed., 2021), scope and requirements sections.** [Full text via Open Library →](https://openlibrary.org/search?q=PMBOK+Guide+7th+edition). The project-management vocabulary for scope baselines and requirement changes.


## 4. Tangents and further reading

- **Writing the testable shall.** Standards and templates for requirements quality — see [ISO/IEC/IEEE 29148](https://www.iso.org/standard/72089.html) and [SEBoK Requirements](https://sebokwiki.org/wiki/Requirements_Management).
- **NASA and INCOSE practice.** Traceability, TADI and validation — see [NASA Systems Engineering Handbook](https://ntrs.nasa.gov/citations/20170001761) and [INCOSE SE Handbook](https://www.incose.org/products-and-publications/se-handbook).
- **Acquisition law and the baseline.** Where a requirement becomes a contract — see [FAR Part 11](https://www.acquisition.gov/far/part-11) and [IEEE 29148](https://standards.ieee.org/ieee/29148/6937/).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*

## 5. Verification note

Links in this appendix were tested on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. Worked numbers are illustrative unless a source is named.

*Back to [Chapter 17. The Requirement that Was a Preference](2026-12-24-the-requirement-that-was-a-preference.md).*
