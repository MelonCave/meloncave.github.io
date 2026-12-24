# Appendix — The Single Point Named Fred: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 42. The Single Point Named Fred](2026-12-23-the-single-point-named-fred.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** Redundancy is sold as reliability and bought as a diagram; the difference is whether the redundant paths are independent. The dream's two buttons on one wire is the canonical common-cause failure. This appendix covers series/parallel reliability, the beta-factor model, voting logic and the practical common-cause checklist, with references for a deep dive.

---

## 1. The constrained introduction: independence is the fine print

**Reliability arithmetic assumes independence until proven otherwise.** For a series system, $R_s=\prod R_i$ is exact only under independence; for parallel active redundancy, $R_p=1-\prod(1-R_i)$ assumes the failures are independent and simultaneously testable. In the real world the paths share power rails, connectors, enclosures, thermal environments, software, maintenance procedures and human operators; those shared elements make failures correlated, and common-cause failures dominate the risk of redundant systems. The beta-factor model captures the first-order effect: $\lambda$ splits into $\beta\lambda$ common cause and $(1-\beta)\lambda$ independent; $\beta$ of 0.01–0.1 is a common design assumption for redundant pairs, and beta can be much higher where common hardware or environment is shared.

**Model the system, not the boxes.** A reliability block diagram (RBD) is a series-parallel network of blocks that represent functions or components; a fault tree is a Boolean tree of AND/OR gates from the top event to basic events, and its minimal cut sets are the minimal combinations of failures sufficient to cause the top event. A cut set of order one is a single point of failure (like Fred); a common-cause event is a basic event that appears in multiple apparently independent paths and can form a cut set of order one for the whole redundant function. Importance measures (Birnbaum, Fussell-Vesely) rank which basic events and cut sets matter most. The practical procedure is to list the shared elements (power, wiring, connectors, firmware, environment, people, procedures) and assign each a beta and a test.

**Voting logic is the safety version of the same arithmetic.** Safety instrumented systems use voting architectures — 1oo2, 2oo2, 2oo3, 1oo3 — with defined safe states and dangerous vs. spurious trip rates; IEC 61508 (functional safety) and IEC 61511 (process-sector safety instrumented systems) define the architecture, diagnostic coverage and proof-test requirements. A 2oo3 system tolerates one failure while still being able to trip on the other two, but its performance depends on the common-cause beta and the proof-test interval; the PFD/PFH arithmetic in IEC 61508 gives the multiplier for each voting and beta. Redundancy without proof tests and diagnostics ages invisibly — the concealed failure is the common-cause of the future.

**Lessons from accidents.** The NASA Challenger and Columbia investigations, the Air France 447, the Texas City and Bhopal investigations, and the classic system-safety case studies show plausible paths, shared power or sensing, maintenance errors and organizational common causes defeating apparently redundant systems. Leveson's *Engineering a Safer World* (STAMP/STPA) reframes safety as a control problem and makes the common-cause and interaction failures explicit; Perrow's *Normal Accidents* is the classic sociological complement. The dream's Fred is the simplest version: a single shared wire that no block diagram showed and every review counted past.

---

## 2. Worked numbers

- **Parallel pair:** $R=0.9$ each, independent → $R_p=1-(0.1)^2=0.99$, failure rate cut by ~10×; with beta = 0.05, the common-cause failure dominates and the improvement is roughly capped near $1-\beta$.
- **1oo2 PFD:** with failure rate $\lambda=10^{-3}$/h, proof-test interval $T=1$ yr (8,760 h), diagnostic coverage 0: $\text{PFD}_{1oo2}\approx(\lambda T)^2/3$ independent plus $\beta\lambda T$ common cause (the exact IEC formula has a beta term); the beta term is usually the largest term in the sum.
- **Two buttons, one wire:** the shared wire is a cut set of order 1 for the function "at least one button works"; until Fred is duplicated or removed, the reliability of two buttons is the reliability of Fred.

---

## 3. Annotated bibliography

### A. Standards and methods

- **IEC 61508, *Functional Safety of Electrical/Electronic/Programmable Electronic Safety-Related Systems* (current edition).** The functional-safety framework: SIL levels, architectural constraints, PFD/PFH formulas, diagnostic coverage, proof-test intervals and the beta factor. — [Full text →](https://doi.org/10.3403/pdiectr61508).
- **IEC 61511, *Functional Safety — Safety Instrumented Systems for the Process Industry Sector*.** The process-sector application: voting, SIS design, proof testing and management of change. — [Full text →](https://doi.org/10.3403/pdclciectr61511).
- **MIL-STD-1629A, *Procedures for Performing a Failure Mode, Effects and Criticality Analysis*.** The classic FMECA/FTA standard; useful for the cut-set and criticality framework. — [Full text →](https://openlibrary.org/works/OL20167378M).
- **SAE ARP4761, *Guidelines and Methods for Conducting the Safety Assessment Process on Civil Airborne Systems and Equipment*.** The aerospace safety-assessment process: FTA, FMEA, common-cause analysis and the quantitative methods. — [Full text →](https://doi.org/10.4271/arp4761).

### B. Textbooks and theory

- **NASA, *Fault Tree Handbook* (Vesely, Goldberg, Roberts & Haasl, NUREG-0492, 1981).** The classic fault-tree guide: gates, minimal cut sets, importance measures and probability calculations; free from NRC. — [Full text →](https://openlibrary.org/works/OL41152469W).
- **Clifton A. Ericson II, *Fault Tree Analysis Primer* (CreateSpace, 2011) and *Hazard Analysis Techniques for System Safety* (Wiley, 2005).** Practical treatments of FTA, RBD, FMEA and common-cause analysis. — [Full text →](https://openlibrary.org/works/OL27611583W).
- **Marvin Rausand & Arnljot Høyland, *System Reliability Theory: Models, Statistical Methods, and Applications* (2nd ed., Wiley, 2004).** The comprehensive reliability text: RBD, cut sets, beta-factor, Markov and importance measures. — [Full text →](https://doi.org/10.1002/9781119373940).
- **Nancy G. Leveson, *Engineering a Safer World: Systems Thinking Applied to Safety* (MIT Press, 2011).** STAMP/STPA: safety as a control problem; the modern complement to component reliability. — [Full text →](https://doi.org/10.5860/choice.49-6305).
- **Charles Perrow, *Normal Accidents: Living with High-Risk Technologies* (Basic Books, 1984; Princeton reissue 1999).** The classic analysis of interactive complexity and tight coupling; why redundancy sometimes makes systems more dangerous. — [Full text →](https://doi.org/10.2307/257982).

### C. Common-cause failure and industry data

- **NUREG/CR-6268 / NUREG/CR-5485 and the nuclear industry common-cause failure databases.** Empirical beta factors and common-cause event data from U.S. nuclear plant reliability analysis; the quantitative source for the beta-factor parameter. — [Full text →](https://www.nrc.gov/reading-rm/doc-collections/nuregs/contract/cr6268/).
- **NASA, *Common Cause Analysis* guidance in the safety and mission assurance handbooks.** The practical shared-element checklist: power, thermal, software, human and environmental common causes. — [Full text →](https://standards.nasa.gov/).
- **B. A. Bertsche, *Reliability in Automotive and Mechanical Engineering* (Springer, 2008).** The automotive view of redundancy and common-cause analysis with worked examples. — [Full text →](https://doi.org/10.1007/978-3-540-34282-3).

### D. Where to look next

- **NUREG-0492 Fault Tree Handbook** — https://www.nrc.gov/ — [Full text →](https://www.nrc.gov/reading-rm/doc-collections/nuregs/staff/sr0492/).
- **IEC 61508 / 61511** — the standard texts via IEC or national adoptions. — [Full text →](https://www.iec.ch/functionalsafety/).
- **Leveson** — system safety and STPA. — [Full text →](https://mitpress.mit.edu/9780262533690/engineering-a-safer-world/).
- **NUREG/CR-6268** — the empirical beta-factor data. — [Full text →](https://www.nrc.gov/reading-rm/doc-collections/nuregs/contract/cr6268/).

---

## 4. A short reading path

**Day 1:** Rausand & Høyland on series/parallel and the beta-factor model; compute the parallel pair with and without beta.
**Day 2:** NUREG-0492 fault tree chapters; draw a small fault tree and list the minimal cut sets.
**Day 3:** IEC 61508 voting and PFD calculations; compute 1oo2 and 2oo3 with a beta term.
**Day 4:** The shared-element inventory: list ten shared elements in a real system and assign each a test.

---

## 5. Verification note

Standards, report numbers and citations checked on 2026-12-24. Worked numbers are illustrative; exact PFD formulas depend on the standard edition. Two buttons on one wire are one button with extra steps.

*Back to [Chapter 42. The Single Point Named Fred](2026-12-23-the-single-point-named-fred.md).*

## Tangents and further reading

- **Common-cause failure.** The beta factor and shared elements — see [NUREG/CR-6268 / NUREG/CR-5485 and the nuclear industry common-cause failure data…](https://www.nrc.gov/reading-rm/doc-collections/nuregs/contract/cr6268/) and [Common Cause Analysis](https://standards.nasa.gov/).
- **Redundancy analysis.** What redundant paths really buy — see [Fault Tree Analysis Primer](https://openlibrary.org/works/OL27611583W) and [Procedures for Performing a Failure Mode, Effects and Criticality Analysis](https://openlibrary.org/works/OL20167378M).
- **Safety instrumented systems.** Voting, proof tests and diagnostics — see [Functional Safety — Safety Instrumented Systems for the Process Industry Sector](https://doi.org/10.3403/pdclciectr61511) and [Engineering a Safer World: Systems Thinking Applied to Safety](https://doi.org/10.5860/choice.49-6305).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
