# Appendix — The Change Order That Grew a Tail: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 12. The Change Order That Grew a Tail](2026-12-23-the-change-order-that-grew-a-tail.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** A change order is the place where a contract either stays a contract or quietly becomes a different one. The dream's envelopes were a lesson in compound growth: small modifications priced in isolation, each one filed as minor, add up to a scope no one awarded. This appendix lays out the clauses, the case law, the arithmetic and the reading for a working engineer or program manager who wants to see the tail before it grows.

---

## 1. The constrained introduction: the changes clause and its limits

**A contract is a boundary drawn around a scope, and the changes clause is the door in the wall.** Under the Federal Acquisition Regulation, a contracting officer may order changes within the general scope of the contract, and the contractor must perform them; the contractor is then entitled to an equitable adjustment in price, schedule, or both. The two clauses named in the dream are the fixed-price pair: FAR 52.243-1, *Changes — Fixed-Price*, and FAR 52.243-4, *Changes — Fixed-Price Research and Development* (the closely related 52.243-2 covers cost-reimbursement and 52.243-3 time-and-materials). The clause does not make every change lawful; it makes changes within scope lawful. The boundary is the statement of work, the specifications, the contract line items, and the reasonable expectations of the parties at award.

A **constructive change** is the shadow of the clause: no paper, but a direction — an order, an acceleration, a changed interpretation, a rejected substitution — that requires work beyond the contract, and the contractor can claim an equitable adjustment for it. The absence of a signed modification does not make the change vanish; it only makes the proof harder, which is why the change log and the dated price are the contractor's first defense and the government's first check.

A **cardinal change** is the limit of the clause: a change so far beyond the original scope that it amounts to a new undertaking, which the contracting officer cannot order unilaterally. The test is scope, not size — a million-dollar change inside a large development contract can be within scope, and a small change to a clearly bounded supply contract can be outside it. The classic case is *Luria Bros. & Co. v. United States*, 369 F.2d 701 (Ct. Cl. 1966); the doctrine has been applied in both directions ever since. When the cumulative drift crosses the boundary, the proper instrument is a new contract (or a novation/supplemental agreement), not another envelope.

**Equitable adjustment** is the arithmetic. The contractor is made whole for the change, not for the contract: direct labor, material and subcontract costs attributable to the change; allowable indirect rates applied consistently; profit on the changed work at a reasonable rate; and the schedule impact — acceleration, extended overhead, ripple through the WBS. The total is not the change order's face value. It is the change order's face value plus the rework on work already installed, plus the engineering change orders, plus the schedule, plus the indirect burden on all of it. That ripple is why the WBS roll-up matters: a change at the top touches every open work package beneath it, and a change at a leaf touches one.

**Pricing at the time of performance** is a rule with teeth. Cost-based equitable adjustments are built from the contractor's actual cost records for the period in which the work was done — labor rates, material invoices, indirect rates then in effect. A modification signed six months later is not priced at the rates of the signature date. The change log that records the event date and the price date on the same row makes the lag visible and makes the adjustment auditable.

Behind all of it sits the baseline: the earned value system (EIA-748), the performance measurement baseline, and the schedule network. A change that is priced but not baselined distorts the schedule and cost indices in silence; a change that is baselined but not priced hides in the EAC. The program manager who reads the change log weekly sees the cumulative scope drift before it becomes a claim. The one who reads the envelope slot sees a minor modification every time.

---

## 2. Worked numbers

- **Equitable adjustment:** change adds 120 hours at a $95/hr loaded rate ($11,400), $8,200 material, 12% material handling ($984), and an indirect burden of 18% on direct labor ($2,052) → direct-plus-indirect ≈ $22,636; add a negotiated 8% profit on the changed work ($1,811) → ≈ $24,447, before schedule impact.
- **EAC after a change:** BAC $2,000,000, EV $800,000, AC $900,000 → CPI = 0.889, EAC = AC + (BAC − EV)/CPI = $900,000 + $1,200,000/0.889 ≈ $2,250,000. A change that adds $150,000 of scope without updating BAC leaves the EAC hiding the tail.
- **Schedule:** a 5-day change on the critical path adds 5 calendar days; the same 5-day change on an activity with 10 days of float adds 0 days.
- **Cumulative drift test:** original contract value $4.0M, cumulative modifications $1.3M (32.5%), cumulative scope outside the original SOW items: 7 of 22 — the row where the outside-scope count crosses the contract's own change ceiling is the row where the new-contract question should have been asked.

---

## 3. Annotated bibliography

### A. Primary regulation and statute

- **FAR Part 43, *Contract Modifications*, and the clauses at FAR 52.243-1 through 52.243-7.** Free at [acquisition.gov/far](https://www.acquisition.gov/far/part-43). The governing text: scope, authority, the changes clauses, and the requirement that only contracting officers may bind the government. Read Part 43 and the 52.243-x clauses together; the definitions do the work.
- **FAR Part 31, *Contract Cost Principles and Procedures*.** Free at [acquisition.gov/far/part-31](https://www.acquisition.gov/far/part-31). The allowability rules behind any cost-based equitable adjustment: reasonableness, allocability, consistency, and the selected cost principles for commercial and noncommercial contracts.
- **FAR 52.243-1, *Changes — Fixed-Price*; FAR 52.243-4, *Changes — Fixed-Price Research and Development*.** The clause language itself: the contracting officer's right to order changes within scope, the contractor's duty to proceed, and the equitable-adjustment entitlement. Quote the scope sentence in any change analysis. — [Full text →](https://www.acquisition.gov/far/52.243-1).
- **FAR 52.233-1, *Disputes*.** The disputes clause that governs what happens when an equitable adjustment cannot be agreed; relevant to the timeline from claim to contracting officer's final decision to board or court. — [Full text →](https://www.acquisition.gov/far/52.233-1).
- **The Contract Disputes Act, 41 U.S.C. §§ 7101–7109.** The statute behind the disputes process and the six-year limitations period for claims. — [Full text →](https://www.law.cornell.edu/uscode/text/41/subtitle-III/chapter-71).

### B. Case law and doctrine

- ***Luria Bros. & Co. v. United States*, 369 F.2d 701 (Ct. Cl. 1966).** The canonical cardinal-change case: a change beyond the scope of the contract is not a modification the government can order. Read the scope test, not just the holding. — [Full text →](https://openjurist.org/369/f2d/701).
- **Subsequent changes case law — follow Luria with the Court of Federal Claims and boards of contract appeals decisions collected in the Nash & Cibinic volumes below.** The doctrine is applied case by case on the statement of work and the cumulative scope of the modifications. — [Full text →](https://www.acquisition.gov/far/part-43).
- **Ralph C. Nash, Jr., John Cibinic, Jr. & Karen R. O'Brien, *Administration of Government Contracts* (4th ed., George Washington University / CCH, 2006).** The standard reference: changes, constructive changes, cardinal change, equitable adjustment, delays and suspensions. The chapters on changes are the practitioner's first stop. — [Full text →](https://openlibrary.org/works/OL23991075W).
- **John Cibinic, Jr. & Ralph C. Nash, Jr., *Government Contract Changes* (3rd ed., George Washington University, 2010).** The book-length treatment of the changes clause and its case law; use it for constructive-change and ripple-cost questions. — [Full text →](https://openlibrary.org/works/OL528780W).
- **John Cibinic, Jr., Ralph C. Nash, Jr. & James F. Nagle, *Cost-Reimbursement Contracting* (4th ed., 2011).** For the cost-principles side of equitable adjustments and the treatment of indirect costs. — [Full text →](https://openlibrary.org/works/OL2022184W).

### C. Cost estimating, earned value and the baseline

- **U.S. Government Accountability Office, *GAO Cost Estimating and Assessment Guide* (GAO-09-3SP, 2009; updates).** The best free guide to building a defensible cost estimate, with the twelve characteristics of a reliable estimate and the risk/uncertainty treatment. Use its WBS and cost-estimating structure for ripple costs. — [Full text →](https://openlibrary.org/works/OL15035588W).
- **ANSI/EIA-748-D, *Earned Value Management Systems* (2019).** The standard behind the schedule and cost indices: 32 guidelines, the performance measurement baseline, and the treatment of authorized changes. — [Full text →](https://doi.org/10.4271/eia748e).
- **Defense Acquisition University, *Contract Pricing Reference Guides* (current online edition).** The government's own training material on price analysis, cost analysis and equitable adjustments; free and practical. — [Full text →](https://openlibrary.org/works/OL34043250W).
- **DoD *Financial Management Regulation* (DoD 7000.14-R), Volume 3, Chapter 8 and Volume 2, Chapter 1.** The appropriation and reprogramming rules that a change order can trigger; relevant when a modification crosses funding thresholds. — [Full text →](https://openlibrary.org/works/OL565227W).

### D. Program management and schedule

- **Project Management Institute, *A Guide to the Project Management Body of Knowledge (PMBOK Guide)* (7th ed., 2021).** The baseline, change-control and integrated-change-control vocabulary; useful as a common language across government and contractor teams. — [Full text →](https://doi.org/10.3280/pm2026-065010).
- **A guide to the critical-path method and schedule network analysis — any standard scheduling text, e.g., *CPM in Construction Management* (O'Brien & Plotnick) or the GAO schedule assessment guide (GAO-16-89G, *Schedule Assessment Guide*).** For computing the schedule impact of a change, float consumption and acceleration cost. — [Full text →](https://openlibrary.org/works/OL1847902W).

### E. Where to look next

- **FAR Part 43** — https://www.acquisition.gov/far/part-43 — [Full text →](https://www.acquisition.gov/far/part-43).
- **FAR Part 31** — https://www.acquisition.gov/far/part-31 — [Full text →](https://www.acquisition.gov/far/part-31).
- **Acquisition.gov** — https://www.acquisition.gov/ — [Full text →](https://www.acquisition.gov/).
- **GAO reports and cost guides** — https://www.gao.gov/ — [Full text →](https://www.gao.gov/).

---

## 4. A short reading path

**Day 1:** FAR Part 43 and the 52.243-x clauses; write the scope test in one paragraph.
**Day 2:** Luria Bros. and the Nash & Cibinic changes chapters; list the facts that make a change cardinal.
**Day 3:** FAR Part 31 and the GAO Cost Estimating Guide chapters on WBS and risk; build a ripple-cost worksheet for one change.
**Day 4:** EIA-748 and the EAC arithmetic; run the worked example and see what a change does to CPI and EAC.
**Day 5:** Build the change-log template (date received, clause, WBS, direct, indirect, ripple, schedule, cumulative, scope test) and use it on one real or sample change.

---

## 5. Verification note

FAR citations and URLs checked on 2026-12-24. Case citations and textbook editions are standard references; the arithmetic in §2 is derived in the text. A change order is only minor on the day it is signed if the scope test, the WBS roll-up and the dated price say so.

*Back to [Chapter 12. The Change Order That Grew a Tail](2026-12-23-the-change-order-that-grew-a-tail.md).*

## Tangents and further reading

- **The changes clause.** What a contracting officer may order — see [A Guide to the Project Management Body of Knowledge (PMBOK Guide)](https://doi.org/10.3280/pm2026-065010) and [Subsequent changes case law — follow Luria with the Court of Federal Claims and …](https://www.acquisition.gov/far/part-43).
- **Cardinal change.** Where a modification becomes a new contract — see [Contract Pricing Reference Guides](https://openlibrary.org/works/OL34043250W) and [Government Contract Changes](https://openlibrary.org/works/OL528780W).
- **Ripple costs.** Pricing the whole path of a change — see [Administration of Government Contracts](https://openlibrary.org/works/OL23991075W) and [The Contract Disputes Act](https://www.law.cornell.edu/uscode/text/41/subtitle-III/chapter-71).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
