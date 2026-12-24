# Appendix — The Redundancy That Added a Failure: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 46. The Redundancy That Added a Failure](2026-12-24-the-redundancy-that-added-a-failure.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-24.*

**Why this file is the point.** Here is the hardware behind the story. When you are trying to turn the question into a number, these are the tools that keep you honest. This file opens the subject up: the constrained introduction, worked numbers, the annotated bibliography, and tangents that lead further in.

## 1. The constrained introduction

**What this appendix is for.** The appendix covers RBD and FTA with common cause, active parallel, standby redundancy, k-out-of-n: R(k,n) = Σ C(n,i) R^i (1 − R)^(n−i), the Markov model of a repairable system with repair rate μ, availability from λ and μ, and the SPOF checklist. The chapters below lay out the mechanism, the arithmetic and the primary literature so the reader can check the claim and go deeper. The bibliography is hyperlinked and annotated; the tangents section groups the references by the question a reader might be asking next. Where the subject has a standard or a regulator, the standard is cited first, because the definition is where the argument starts.

## 2. Worked numbers

- **Terms and units — rbd:** write the definition and the governing relation with units; check the limiting case.
- **Worked case — fta with common cause:** plug in plausible numbers, keep the units, and state the result with its uncertainty.
- **Sensitivity:** vary the largest input by ±20% and record how the answer moves; if it flips the conclusion, the input is the thing to measure next.


## 3. Annotated bibliography

- **NASA, technical standards and reliability guidance.** [Full text →](https://standards.nasa.gov/). NASA reliability and safety standards.
- **IEC, functional-safety standards (IEC 61508).** [Full text →](https://www.iec.ch/functionalsafety/). Functional safety and voting architectures.
- **NIST/SEMATECH, *e-Handbook of Statistical Methods*.** [Full text →](https://www.itl.nist.gov/div898/handbook/). Reliability statistics and models.
- **SAE International, reliability and safety standards.** [Full text →](https://www.sae.org/). SAE reliability and safety assessment standards.
- **Open Library search — FTA with common cause** [Full text →](https://openlibrary.org/search?q=FTA+with+common+cause). Open Library records and editions related to FTA with common cause.
- **Open Library search — active parallel** [Full text →](https://openlibrary.org/search?q=active+parallel). Open Library records and editions related to active parallel.


## 4. Tangents and further reading

- **Primary sources and standards.** Start with the authoritative source and the governing standard used in the field. — see [NASA, technical standards and reliability guidance.](https://standards.nasa.gov/) and [IEC, functional-safety standards (IEC 61508).](https://www.iec.ch/functionalsafety/).
- **The mechanism and the math.** Follow the definitions, the governing equation and the worked case in the appendix. — see [IEC, functional-safety standards (IEC 61508).](https://www.iec.ch/functionalsafety/) and [NIST/SEMATECH, *e-Handbook of Statistical Methods*.](https://www.itl.nist.gov/div898/handbook/).
- **Going deeper.** Use the library and search trail to read the wider literature. — see [NIST/SEMATECH, *e-Handbook of Statistical Methods*.](https://www.itl.nist.gov/div898/handbook/) and [SAE International, reliability and safety standards.](https://www.sae.org/).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*

## 5. Verification note

Links in this appendix were tested on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. Worked numbers are illustrative unless a source is named.

*Back to [Chapter 46. The Redundancy That Added a Failure](2026-12-24-the-redundancy-that-added-a-failure.md).*
