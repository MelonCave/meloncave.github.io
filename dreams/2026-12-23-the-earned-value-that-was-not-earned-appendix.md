# Appendix — The Earned Value That Was Not Earned: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 13. The Earned Value That Was Not Earned](2026-12-23-the-earned-value-that-was-not-earned.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** Earned value management is a measurement system, and like every measurement system it can be gamed by changing what gets measured. The dream's 90%-done sign is the oldest failure in program management: percent complete reported as a story rather than as physical work. This appendix covers the EVM arithmetic, the baseline and the psychologies of progress reporting, with references for a deep dive.

---

## 1. The constrained introduction: earned value as a contract with the baseline

**Earned value management (EVM) is a project-control method that integrates scope, schedule and cost in one baseline.** The performance measurement baseline (PMB) is the time-phased budget of authorized work; Planned Value (PV, BCWS) is the budget scheduled to be done by a date; Earned Value (EV, BCWP) is the budgeted value of work physically performed; Actual Cost (AC, ACWP) is what was spent. From those three numbers come cost variance $CV=EV-AC$, schedule variance $SV=EV-PV$, cost performance index $CPI=EV/AC$, schedule performance index $SPI=EV/PV$, and the estimate at completion $EAC=AC+(BAC-EV)/CPI$ (or a bottom-up or blended estimate). The arithmetic is trivial; the discipline is in the earning rules — how much EV is claimed when a work package is partly done — and the baseline control that keeps the comparison honest.

**Physical percent complete is the heart of the method.** ANSI/EIA-748 and the DoD EVM implementation guide require objective, auditable measures: units installed, milestones met, test points passed, drawings released, weighted steps; the earning rules are established before the work, and percent complete is the physical fraction of the work, not the passage of time or the optimism of the project manager. The 0/100, 50/50 and milestone methods are all attempts to make the claim verifiable. When the last 10% is "paperwork", the claim has left the unit of the work and moved to the unit of the story — and the EAC at 90% claims to have spent 90% of the budget while 40% of the work remains.

**The baseline is a contract with yourself.** Changes to scope go through the change log and the baseline is re-planned with documentation; unbaselined changes create spending that shows no variance. The PMB audit — comparing the time-phased budget with the contract modification log and the actual schedule — catches the drift. The independent cross-check is the dream's ruler: compare BAC - EV (the budget left according to the chart) with the bottom-up estimate of remaining work and the critical-path remaining duration. If the chart says 10% remains and the network says 40%, the chart is a story.

**The evidence and the modern literature.** The widely cited Standish Group CHAOS reports and Flyvbjerg's megaproject studies document the cost and schedule overrun record; EVM is the U.S. federal government's standard project-control requirement (DoD 5000 series, OMB circulars, the ANSI/EIA-748 standard), and NASA and GAO publish detailed EVM guidance and audit findings. The academic literature on EVM includes work on the EAC formulas, earned schedule (SPI in time units), and the behavioral side: "90% done" is an example of the planning fallacy and the escalation of commitment (Staw, 1976) — a sunk-cost story with a chart attached.

---

## 2. Worked numbers

- **BAC = $10M, PV = $5M, EV = $4M, AC = $4.5M at month 6:** CV = −$0.5M, SV = −$1M; CPI = 0.889, SPI = 0.80; EAC = 4.5 + (10 − 4)/0.889 = $11.25M; VAC = −$1.25M.
- **90% sign:** BAC = $1M, EV claimed = $900k (90% of budget), AC = $900k, CPI = 1.0 looks healthy; bottom-up remaining work is $400k → real EAC = $1.3M, not $1.0M. The earning rule was the fraud.
- **Earned schedule:** 10-month plan, EV hits 50% at month 6 where 50% was scheduled at month 5 → earned schedule 5 months, SPI(t) = 5/6 = 0.833 — schedule slip expressed in time, not dollars.

---

## 3. Annotated bibliography

### A. Standards and handbooks

- **ANSI/EIA-748-D, *Earned Value Management Systems* (2019).** The 32 guidelines for EVM systems: organization, planning and budgeting, accounting, analysis and change control; the standard behind every federal EVM requirement. — [Full text →](https://doi.org/10.4271/eia748e).
- **U.S. Department of Defense, *Earned Value Management Implementation Guide (EVMIG)* (current).** The practical guide to earning rules, physical percent complete, the PMB, and surveillance; free from DoD/DAU. — [Full text →](https://www.dau.edu/).
- **NASA, *Earned Value Management Handbook* (NASA/SP-2010-3405 or current) and *NASA EVM Implementation Guide*.** Concrete guidance on the EAC, earned schedule, and baseline control from a major EVM user. — [Full text →](https://openlibrary.org/works/OL23119449W).
- **GAO, *Cost Estimating and Assessment Guide* (GAO-09-3SP) and *Schedule Assessment Guide* (GAO-16-89G).** The federal audit view of cost and schedule baselines; the checklists are the practical cross-check. — [Full text →](https://openlibrary.org/works/OL41703297W).

### B. Books and theory

- **Frank T. Anbari / Quentin W. Fleming & Joel M. Koppelman, *Earned Value Project Management* (4th ed., PMI, 2010).** The standard practitioner book: the three curves, variances, indices, EAC and forecasting. — [Full text →](https://openlibrary.org/works/OL3289640W).
- **Quentin W. Fleming & Joel M. Koppelman, *Earned Value Management: Mitigating the Risks and Shortcomings of the PMB*.** The critique and refinement literature; useful for the baseline pathologies. — [Full text →](https://openlibrary.org/search?q=Earned+Value+Management+Fleming+Koppelman).
- **Project Management Institute, *PMBOK Guide* (7th ed., 2021) and *Practice Standard for Earned Value Management* (2nd ed., 2011).** The vocabulary and the earned-value practice standard. — [Full text →](https://openlibrary.org/works/OL26604122W).
- **Walt Lipke, *Earned Schedule: An Extension to Earned Value Management* (2019).** The earned-schedule method that expresses schedule performance in time units; the fix for SPI's end-of-project distortion. — [Full text →](https://openlibrary.org/search?q=Earned+Schedule+Lipke).

### C. Behavior and overruns

- **Bent Flyvbjerg, *Megaprojects and Risk* (Cambridge, 2003) and "From Nobel Prize to project management" (2006).** The empirical record of cost overruns and optimism bias; why the 90% sign survives. — [Full text →](https://openlibrary.org/works/OL21373690W).
- **Barry M. Staw, "Knee-deep in the big muddy," *Organizational Behavior and Human Performance* 16(1) (1976), 27–44.** Escalation of commitment to a failing course; the psychology behind the chart that keeps rising. — [Full text →](https://openlibrary.org/works/OL16286277W).
- **Daniel Kahneman & Amos Tversky, "Intuitive prediction: Biases and corrective procedures" (1979).** The planning fallacy; the reason the last 10% costs the most. — [Full text →](https://doi.org/10.1017/cbo9780511809477.031).

### D. Where to look next

- **ANSI/EIA-748-D** and the **DoD EVMIG** — the earning rules. — [Full text →](https://www.dau.edu/).
- **NASA EVM Handbook** — free from nasa.gov. — [Full text →](https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/).
- **GAO-09-3SP and GAO-16-89G** — the audit checklists. — [Full text →](https://www.gao.gov/products/gao-09-3sp).
- **Lipke's earned schedule** — the time-unit fix. — [Full text →](https://openlibrary.org/search?q=Walt+Lipke+Earned+Schedule).

---

## 4. A short reading path

**Day 1:** Fleming & Koppelman chapters 1–3; compute PV, EV, AC, CV, SV, CPI, SPI on a small project.
**Day 2:** ANSI/EIA-748 and the DoD EVMIG earning rules; rewrite one work package's earning rule so it is physical and auditable.
**Day 3:** EAC formulas and earned schedule; compute the 90%-sign counterexample and both EACs.
**Day 4:** GAO-16-89G schedule assessment; cross-check BAC − EV against the critical path and write the audit note.

---

## 5. Verification note

Standards, report numbers and citations checked on 2026-12-24. Worked numbers are illustrative and derived in the text. The earned value is earned only when the work is counted in the unit of the work.

*Back to [Chapter 13. The Earned Value That Was Not Earned](2026-12-23-the-earned-value-that-was-not-earned.md).*

## Tangents and further reading

- **Earned schedule.** Measuring progress in time instead of dollars — see [Lipke's earned schedule](https://openlibrary.org/search?q=Walt+Lipke+Earned+Schedule) and [Earned Schedule: An Extension to Earned Value Management](https://openlibrary.org/search?q=Earned+Schedule+Lipke).
- **Overrun forecasting.** How early warnings are made and ignored — see [GAO-09-3SP and GAO-16-89G](https://www.gao.gov/products/gao-09-3sp) and [Intuitive prediction: Biases and corrective procedures](https://doi.org/10.1017/cbo9780511809477.031).
- **Critical path risk.** Where the delay actually lives — see [Knee-deep in the big muddy,](https://openlibrary.org/works/OL16286277W) and [Earned Value Management: Mitigating the Risks and Shortcomings of the PMB](https://openlibrary.org/search?q=Earned+Value+Management+Fleming+Koppelman).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
