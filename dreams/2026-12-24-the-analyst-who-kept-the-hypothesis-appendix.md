# Appendix — The Analyst Who Kept the Hypothesis: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 3. The Analyst Who Kept the Hypothesis](2026-12-24-the-analyst-who-kept-the-hypothesis.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-24.*

**Why this file is the point.** When you are trying to choose among competing hypotheses without falling in love with one, these are the tools that keep you honest. This file opens the subject up: the constrained introduction, worked numbers, the annotated bibliography, and tangents that lead further in.

## 1. The constrained introduction

**Analysis of competing hypotheses is a disconfirmation machine.** Richard Heuer's ACH matrix (in *Psychology of Intelligence Analysis*, 1999) lists the hypotheses and the items of evidence, then scores each item against each hypothesis for consistency or inconsistency; the preferred hypothesis is the one for which the least evidence is inconsistent, not the one with the most evidence in favor. The method is a discipline against confirmation bias and against the analyst who keeps one card in his pocket. The matrix also tells you what to collect next: the evidence item whose removal would flip the ranking.

**The arithmetic underneath is Bayes.** Each item carries a likelihood ratio; in odds form the posterior odds are prior odds times the product of the likelihood ratios (in log form, a running sum). The prior odds come from the reference class — how often does this kind of hypothesis turn out to be true? — and the analyst should say the base rate out loud. The ACH matrix and the Bayes ledger are two views of one argument: what would we expect to see under each hypothesis, and how much does what we actually saw favor one over the other? The failure modes are known: a matrix filled out after the conclusion, evidence counted twice, and unverified items given the weight of verified ones.

**Keep the discarded cards.** The moral of the dream is procedural: write three hypotheses before the evidence, keep them dated, score them honestly, and keep the whole matrix in the file. An analysis that cannot show its rejected hypotheses is a conclusion with a filing cabinet.

## 2. Worked numbers

- **Likelihood ratio:** evidence is 3× more likely under H1 than H2 → odds multiply by 3; prior odds 1:4 become 3:4, posterior probability 43%.
- **Negative test:** sensitivity 90%, specificity 80% → $\mathrm{LR}^{-}=(1-0.9)/0.8=0.125$; a negative result cuts the odds to one-eighth, a strong result.
- **ACH ranking:** hypothesis A has 2 inconsistencies, B has 4, C has 9 → A is preferred until one of its two inconsistent items is verified or the matrix is expanded.
- **One-card check:** if removing a single unverified evidence item flips the ranking, that item is the next thing to verify.

## 3. Annotated bibliography

- **Richard J. Heuer, Jr., *Psychology of Intelligence Analysis* (CIA Center for the Study of Intelligence, 1999).** [Full text →](https://www.cia.gov/resources/csi/books-monographs/psychology-of-intelligence-analysis-2/). The classic ACH chapter and the psychology of perception and prior expectations; the free primary source.
- **Central Intelligence Agency, *A Tradecraft Primer: Structured Analytic Techniques for Improving Intelligence Analysis* (2009).** [Full text →](https://www.cia.gov/resources/csi/books-monographs/a-tradecraft-primer/). The key assumptions check, quality-of-information check and ACH in a short practitioner's handbook.
- **Office of the Director of National Intelligence, *Intelligence Community Directive 203: Analytic Standards* (2015, amended 2022).** [Full text →](https://www.odni.gov/files/documents/ICD/ICD-203.pdf). The standards on likelihood language, confidence and sourcing that every analytic product lives under.
- **Robert E. Kass & Adrian E. Raftery, "Bayes factors," *JASA* 90(430) (1995), 773–795.** [Full text →](https://doi.org/10.1080/01621459.1995.10476572). The canonical Bayes factor treatment and evidence-strength bands; the odds-form arithmetic behind the matrix.
- **Heuer & Pherson, *Structured Analytic Techniques for Intelligence Analysis* (3rd ed., CQ Press, 2020).** [Full text via Open Library →](https://openlibrary.org/search?q=Structured+Analytic+Techniques+for+Intelligence+Analysis+Heuer+Pherson). The full ACH and alternative-analysis toolkit with worksheets and worked examples.
- **Philip E. Tetlock, *Expert Political Judgment: How Good Is It? How Can We Know?* (Princeton, 2005).** [Full text via Open Library →](https://openlibrary.org/search?q=Expert+Political+Judgment+Tetlock). The twenty-year calibration study; the empirical case for scoring and against confident narrative.
- **Karl R. Popper, *The Logic of Scientific Discovery* (Routledge, 2002 reissue).** [Full text via Open Library →](https://openlibrary.org/search?q=The+Logic+of+Scientific+Discovery+Popper). Falsification and the asymmetry of evidence; the philosophy under the matrix.
- **Office of the Director of National Intelligence, *Intelligence Community Directive 206: Sourcing Requirements for Disseminated Analytic Products*.** [Full text →](https://www.dni.gov/files/documents/ICD/ICD-206.pdf). The sourcing and provenance standard; what a source line must contain.


## 4. Tangents and further reading

- **Disconfirmation in practice.** How ACH separates the favored story from the least-inconsistent one — see [Heuer's Psychology of Intelligence Analysis](https://www.cia.gov/resources/csi/books-monographs/psychology-of-intelligence-analysis-2/) and [A Tradecraft Primer](https://www.cia.gov/resources/csi/books-monographs/a-tradecraft-primer/).
- **The odds arithmetic.** Turning each evidence item into a likelihood ratio and adding in log-odds — see [Kass & Raftery, Bayes factors](https://doi.org/10.1080/01621459.1995.10476572) and [ICD 203 Analytic Standards](https://www.odni.gov/files/documents/ICD/ICD-203.pdf).
- **Forecasting and calibration.** Why scored forecasters beat confident experts — see [Tetlock, Expert Political Judgment](https://openlibrary.org/search?q=Expert+Political+Judgment+Tetlock) and [Heuer & Pherson](https://openlibrary.org/search?q=Structured+Analytic+Techniques+for+Intelligence+Analysis+Heuer+Pherson).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*

## 5. Verification note

Links in this appendix were tested on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. Worked numbers are illustrative unless a source is named.

*Back to [Chapter 3. The Analyst Who Kept the Hypothesis](2026-12-24-the-analyst-who-kept-the-hypothesis.md).*
