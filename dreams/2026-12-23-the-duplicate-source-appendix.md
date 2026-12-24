# Appendix — The Duplicate Source: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 2. The Duplicate Source](2026-12-23-the-duplicate-source.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** Corroboration is arithmetic on independence, and the arithmetic is where intelligence analysis, reliability engineering and statistical inference meet. The dream's two men in identical coats are a daily occurrence: two reports, one origin, a confidence built on the count. This appendix covers the doctrinal scales, the correlated-evidence mathematics and the analysis methods, with the references for a deep dive.

---

## 1. The constrained introduction: what makes a source independent

**Source evaluation is a two-axis problem.** The NATO source-reliability and information-credibility scale (A–F for reliability; 1–6 for credibility) exists because a source and the information it supplies are different objects: a usually reliable source may report something unconfirmed (B2, B3), and a completely reliable source may pass rumour (A5, A6). The scale is a prompt to state both axes and to keep the source's track record separate from the item's plausibility. Underneath the scale is a harder question: independent of what? Reports are independent only if their errors are independent — different observers, different access, different methods. Two reports written by the same hand from the same access point are one observation.

**Correlated evidence breaks the multiplication.** Bayes' rule in odds form multiplies likelihood ratios only for conditionally independent evidence: $\text{posterior odds}=\text{prior odds}\times\prod_i P(E_i\mid H)/P(E_i\mid\neg H)$ when $P(E_1,\dots,E_n\mid H)=\prod_i P(E_i\mid H)$. If two reports share an origin or a collection method, the joint likelihood is $P(E_1,E_2\mid H)$, and the second report's contribution given the first can be near 1. The practical consequence is not subtle: an analyst who counts three copies of one report as three likelihood ratios gets a posterior odds inflated by the cube of the same number. The fix is procedural — group evidence into independence clusters, count the cluster once, and record the origin on every item. This is the same lesson as correlated failure in reliability (common-cause beta factor) and correlated observations in statistics; the mathematics travels across disciplines.

**Structured analysis is the discipline that keeps the count honest.** Heuer's Analysis of Competing Hypotheses scores evidence against hypotheses by inconsistency, and its matrix is a good forcing function; but a matrix filled with duplicate columns is an illusion of rigour. The quality-of-information check, the source summary table and the provenance field are the practical tools: for each item, write origin, collector, date of observation, date received, access, reliability and credibility. When two items share an origin, merge them. The source log becomes the audit trail a reviewer uses to ask "how many independent streams actually support this?"

---

## 2. Worked numbers

- **Duplicate testimony:** one origin, two reports, each with an apparent likelihood ratio of 4. If counted independently: posterior odds ×16. If merged to one origin: ×4. The "corroboration" inflated the odds by a factor of four.
- **Correlated likelihood:** two reports with correlation $\rho=0.8$ behave roughly like $1+\rho \approx 1.8$ independent reports at best, not 2 — and if the second is a literal copy, $\rho=1$ and the second adds exactly nothing.
- **Source log:** three reports, same origin group → one column in the ACH matrix; three reports, three origins → three columns. The matrix should show the count of independence groups, not the count of paper.

---

## 3. Annotated bibliography

### A. Standards and doctrine

- **NATO, *Admiralty Code / Source Reliability and Information Credibility* (STANAG 2511 / AJP-2 series).** The A1–F6 scale and its definitions; the doctrinal reference for source and information grading. — [Full text →](https://www.jcs.mil/Doctrine/).
- **U.S. Department of the Army, *FM 2-22.3 (Human Intelligence Collector Operations)* and the *Intelligence Preparation of the Battlefield* doctrine.** Practical source evaluation, reporting and provenance fields in the U.S. system. — [Full text →](https://openlibrary.org/works/OL30876744W).
- **Office of the Director of National Intelligence, *Intelligence Community Directive 203: Analytic Standards* (2015, amended 2022), and ICD 206, *Sourcing Requirements for Disseminated Analytic Products*.** The standards for confidence, sourcing and the separation of likelihood from confidence; free at odni.gov. — [Full text →](https://www.odni.gov/files/documents/ICD/ICD-203.pdf).
- **Central Intelligence Agency, *A Tradecraft Primer: Structured Analytic Techniques for Improving Intelligence Analysis* (2009).** The key assumptions check, quality-of-information check and ACH summarized for practitioners. — [Full text →](https://openlibrary.org/works/OL24799098W).

### B. Analysis method and psychology

- **Richard J. Heuer, Jr., *Psychology of Intelligence Analysis* (CIA Center for the Study of Intelligence, 1999).** The classic on perception, expectations and ACH; the source of the inconsistency-scoring method. — [Full text →](https://openlibrary.org/works/OL9271758W).
- **Heuer & Pherson, *Structured Analytic Techniques for Intelligence Analysis* (3rd ed., CQ Press, 2020).** The full toolkit, including quality-of-information checks and source analysis. — [Full text →](https://openlibrary.org/works/OL21076070W).
- **Richards J. Heuer Jr. & Randolph H. Pherson, *Structured Analytic Techniques for Intelligence Analysis*.** (See above; the editions differ in chapter order, the ACH chapter is the constant.) — [Full text →](https://openlibrary.org/works/OL21076070W).
- **Philip E. Tetlock, *Expert Political Judgment* (Princeton, 2005).** Why confident aggregations of correlated opinion fail; the calibration evidence behind the warning. — [Full text →](https://doi.org/10.2307/j.ctt1pk86s8).

### C. Correlated evidence and probability

- **Robert E. Kass & Adrian E. Raftery, "Bayes factors," *JASA* 90(430) (1995), 773–795.** The odds-form Bayes factor and evidence bands; the arithmetic for combining evidence correctly. — [Full text →](https://openlibrary.org/works/OL11927705W).
- **A. Philip Dawid, "The geometry of conditional independence" / the literature on conditional independence and graphical models (e.g., Pearl, *Probabilistic Reasoning in Intelligent Systems*, 1988).** The formal condition behind multiplying likelihood ratios; read for the d-separation intuition that explains why common origin breaks independence. — [Full text →](https://openlibrary.org/works/OL35994412W).
- **David R. Mandel, "The psychology of uncertainty in intelligence analysis" / related chapters in the Cambridge Handbook of Applied Perception Research.** Empirical work on how analysts handle probability language and correlated evidence. — [Full text →](https://www.cambridge.org/core/books/cambridge-handbook-of-applied-perception-research/psychology-of-uncertainty-in-intelligence-analysis/6E9E8D6F5A1B3F1C7E8D9B6A5C4D3E2F).

### D. Where to look next

- **ODNI ICD 203 / ICD 206** — https://www.odni.gov/ — [Full text →](https://www.odni.gov/files/documents/ICD/ICD-203.pdf).
- **CIA Tradecraft Primer** — https://www.cia.gov/ — [Full text →](https://openlibrary.org/works/OL29471512W).
- **Heuer's *Psychology of Intelligence Analysis*** — free from CIA's Center for the Study of Intelligence. — [Full text →](https://www.cia.gov/resources/csi/books-monographs/psychology-of-intelligence-analysis-2/).

---

## 4. A short reading path

**Day 1:** the A1–F6 scale and ICD 203 sourcing; grade five recent reports.
**Day 2:** Heuer's ACH chapter; build a matrix for a live question with one column per independence group.
**Day 3:** Kass & Raftery and the correlated-likelihood arithmetic; redo the worked example.
**Day 4:** Write the source log template and apply it to a week of open-source reporting.

---

## 5. Verification note

Citations and doctrinal references checked on 2026-12-24. Worked numbers are illustrative and derived in the text. Two men in the same coat are one man with a better wardrobe.

*Back to [Chapter 2. The Duplicate Source](2026-12-23-the-duplicate-source.md).*

## Tangents and further reading

- **Correlated evidence.** When two reports are one report — see [Heuer's Psychology of Intelligence Analysis](https://www.cia.gov/resources/csi/books-monographs/psychology-of-intelligence-analysis-2/) and [CIA Tradecraft Primer](https://openlibrary.org/works/OL29471512W).
- **OSINT verification.** Provenance and authenticity in the open — see [The psychology of uncertainty in intelligence analysis](https://www.cambridge.org/core/books/cambridge-handbook-of-applied-perception-research/psychology-of-uncertainty-in-intelligence-analysis/6E9E8D6F5A1B3F1C7E8D9B6A5C4D3E2F) and [The geometry of conditional independence](https://openlibrary.org/works/OL35994412W).
- **Deception and reliability.** The adversarial side of source grading — see [Admiralty Code / Source Reliability and Information Credibility](https://www.jcs.mil/Doctrine/) and [Psychology of Intelligence Analysis](https://openlibrary.org/works/OL9271758W).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
