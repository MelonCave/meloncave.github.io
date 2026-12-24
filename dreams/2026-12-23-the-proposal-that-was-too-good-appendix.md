# Appendix — The Proposal That Was Too Good: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 11. The Proposal That Was Too Good](2026-12-23-the-proposal-that-was-too-good.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** A proposal is a forecast of what the work will cost, wearing a bow tie. When the price shrinks as the pages turn, what is being sold is not efficiency but an unpriced future. This appendix covers the basis of estimate, cost realism analysis, should-cost, the fee framework and the GAO cost-estimating discipline, with references for a deep dive.

---

## 1. The constrained introduction: from a number in a box to a forecast

**Cost estimating is a discipline with a paper trail.** The GAO Cost Estimating and Assessment Guide (GAO-09-3SP) lays out the twelve characteristics of a reliable estimate — clear scope, documented, accurate, comprehensive, well-documented, credible, etc. — and the practical mechanisms: a work breakdown structure, a data collection plan, a cost-estimating method (analogy, parametric, engineering build-up, extrapolation from actuals), risk and uncertainty analysis (Monte Carlo), and sensitivity analysis. The basis of estimate (BOE) is the record that ties each number to its method and source. A price without a BOE is a bid; a price with a BOE is a forecast that can be audited and improved.

**Source selection separates cost from price and asks which is realistic.** In cost-reimbursement acquisitions, the government performs a cost realism analysis: each offeror's proposed cost is adjusted to a most-probable cost using government rates, historical factors and technical evaluation; the evaluated cost (realistic cost plus fee) is what gets compared. A proposal that prices far below realistic cost is adjusted upward — or rejected if the offeror does not understand the work. In fixed-price acquisitions the proposed price is evaluated for reasonableness and balance across CLINs; an unrealistically low price on early line items (unbalanced bidding) is a risk marker rather than a saving.

**Fee is bounded and negotiated, not wished.** For cost-reimbursement contracts, the statutory cost principles (FAR Part 31) define allowable costs; the fee is negotiated (with DoD weighted guidelines as a structured starting point) and, under cost-plus-award-fee, the award portion is tied to performance evaluation criteria. A low proposed price with an aggressive fee schedule is a warning that the offeror plans to recover later through changes, claims or award fees. Realism analysis is the mechanism that forces the conversation before award rather than after.

**The arithmetic.** A bottom-up estimate rolls labor hours × loaded rates, material, ODCs and subcontracts through the WBS, applies indirect rates and fee, escalates to the year of expenditure, and adds contingency for identified risks (probability × impact, or a Monte Carlo distribution). A parametric cross-check — cost per unit weight, per line of code, per square foot, per test point — catches the estimate that is wrong by a factor of two. Independent government estimates (IGE) and should-cost analyses provide the reference the proposals are compared against. The dream's blank last page is what a BOE-less proposal leaves for the negotiators: a promise with no number behind it.

---

## 2. Worked numbers

- **Cost realism:** offeror proposes $1.0M; evaluation finds 10,000 hours at $95/h realistic loaded ($950k) plus $150k material and 12% indirect ($132k) → realistic cost ≈ $1.232M; fee 8% → evaluated price ≈ $1.331M, not the $1.0M proposed.
- **Fee:** $1.232M cost, 8% fee = $98.6k; a 10% fee is $123.2k; the fee is a policy and negotiation variable, not a rounding error.
- **Escalation:** $1.0M base-year cost at 3%/yr over 3 years ≈ $1.0M × (1.03)^2 (mid-point) ≈ $1.061M; state the base year.
- **Parametric check:** a 500 lb assembly at a historical $800/lb gives $400k; if the bottom-up is $900k, explain the 2.25× gap before submission.

---

## 3. Annotated bibliography

### A. Cost estimating and program analysis

- **U.S. Government Accountability Office, *GAO Cost Estimating and Assessment Guide: Best Practices for Developing and Managing Capital Program Costs* (GAO-09-3SP, 2009; updates).** The free, authoritative guide: twelve characteristics, WBS, risk, sensitivity and documentation. [gao.gov](https://www.gao.gov/products/gao-09-3sp)
- **GAO, *Schedule Assessment Guide* (GAO-16-89G, 2015).** The companion on schedule estimating and critical path; pairs with the cost guide. — [Full text →](https://openlibrary.org/works/OL40352941W).
- **Defense Acquisition University, *Contract Pricing Reference Guides* (current online).** Practical price and cost analysis: quantitative techniques, should-cost, cost realism, negotiation. — [Full text →](https://openlibrary.org/works/OL34043250W).
- **Paul F. Williams / the DAU *Cost Estimating* handbook series (Defense Acquisition University).** The government's own cost-estimating body of knowledge; free. — [Full text →](https://www.dau.edu/).
- **INCOSE, *Systems Engineering Handbook* (current edition), trade-study and cost sections.** The systems-engineering context for the WBS and the estimate. — [Full text →](https://openlibrary.org/works/OL20709862W).

### B. Regulation and selection

- **FAR Part 15, *Contracting by Negotiation*, and FAR 15.404-1, *Proposal Analysis Techniques*.** The source-selection rules: price analysis, cost analysis, cost realism, technical analysis and the trade-off process. Free at [acquisition.gov/far/part-15](https://www.acquisition.gov/far/part-15).
- **FAR Part 31, *Contract Cost Principles and Procedures*.** Allowability, allocability and reasonableness — the ground under any cost analysis. — [Full text →](https://www.acquisition.gov/far/part-31).
- **FAR 16.403 / 16.404 and the cost-plus-award-fee clauses (FAR 52.216-7, 52.216-10).** The cost-reimbursement and award-fee framework; read with the DoD award-fee guidance. — [Full text →](https://www.acquisition.gov/far/16.403).
- **DoD *Contract Pricing Reference Guides* and the DoD *Financial Management Regulation*.** Fee and profit policy, weighted guidelines and the audit trail. — [Full text →](https://openlibrary.org/works/OL34043250W).

### C. Cost and schedule estimation technique

- **Dan Galorath & Karen Evans, *Software Sizing, Estimation, and Risk Management* (Auerbach, 2006).** Parametric estimating and the COCOMO tradition for software; a worked example of analogy and parametric cross-checks. — [Full text →](https://doi.org/10.1201/9781420013122).
- **Barry Boehm, *Software Engineering Economics* (Prentice Hall, 1981).** The classic on software cost estimation, still the source of the constructive cost model mindset. — [Full text →](https://openlibrary.org/works/OL6034830W).
- **Project Management Institute, *PMBOK Guide* (7th ed., 2021), cost and schedule management sections.** The general vocabulary of estimates, reserves and baselines. — [Full text →](https://openlibrary.org/works/OL26604122W).
- **NASA, *Cost Estimating Handbook* (current edition).** A practical government handbook with WBS templates, methods and documentation standards. — [Full text →](https://openlibrary.org/works/OL24939196W).

### D. Where to look next

- **GAO-09-3SP** — https://www.gao.gov/products/gao-09-3sp — [Full text →](https://www.gao.gov/products/gao-09-3sp).
- **FAR Part 15 and Part 31** — https://www.acquisition.gov/far/ — [Full text →](https://www.acquisition.gov/far/part-15).
- **DAU Contract Pricing Reference Guides** — https://www.dau.edu/ — [Full text →](https://www.dau.edu/tools/contract-pricing-reference-guides).
- **DoD award-fee guidance** — current DoD instruction on award fees. — [Full text →](https://www.acq.osd.mil/dpap/).

---

## 4. A short reading path

**Day 1:** GAO-09-3SP chapters on the twelve characteristics and the WBS; write a BOE template.
**Day 2:** FAR 15.404-1 and the cost realism process; run the worked realism example.
**Day 3:** DAU Contract Pricing Reference Guides on should-cost and quantitative price analysis.
**Day 4:** Build a bottom-up estimate for a small job and cross-check it with a parametric ratio; explain any gap over 20%.

---

## 5. Verification note

Regulatory citations, GAO report numbers and URLs checked on 2026-12-24. Worked numbers are illustrative and derived in the text. A price is a forecast; a forecast without a basis is a bid with its fingers crossed.

*Back to [Chapter 11. The Proposal That Was Too Good](2026-12-23-the-proposal-that-was-too-good.md).*

## Tangents and further reading

- **Cost estimating bias.** Why the estimate is low before the bid is — see [Cost Estimating Handbook](https://openlibrary.org/works/OL24939196W) and [FAR 16.403 / 16.404 and the cost-plus-award-fee clauses (FAR 52.216-7](https://www.acquisition.gov/far/16.403).
- **Procurement auctions.** What the award rule makes bidders do — see [DoD award-fee guidance](https://www.acq.osd.mil/dpap/) and [DAU Contract Pricing Reference Guides](https://www.dau.edu/tools/contract-pricing-reference-guides).
- **Cost realism.** The gap between proposed and probable cost — see [Contract Cost Principles and Procedures](https://www.acquisition.gov/far/part-31) and [GAO Cost Estimating and Assessment Guide: Best Practices for Developing and Mana…](https://www.gao.gov/products/gao-09-3sp).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
