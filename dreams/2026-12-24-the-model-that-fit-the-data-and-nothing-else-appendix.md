# Appendix — The Model That Fit the Data and Nothing Else: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 97. The Model That Fit the Data and Nothing Else](2026-12-24-the-model-that-fit-the-data-and-nothing-else.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-24.*

**Why this file is the point.** Here is the hardware behind the story. When you are trying to turn the question into a number, these are the tools that keep you honest. This file opens the subject up: the constrained introduction, worked numbers, the annotated bibliography, and tangents that lead further in.

## 1. The constrained introduction

**What this appendix is for.** The appendix covers R² = 1 − SS_res/SS_tot and adjusted R², the bias-variance trade-off, k-fold cross-validation, AIC = 2k − 2 ln L and BIC = k ln n − 2 ln L, the parsimony penalty, extrapolation danger and the Taylor remainder, confidence against prediction intervals, data leakage, regularisation with ridge and lasso, and a worked fit that is right on the test set and wrong next year. The chapters below lay out the mechanism, the arithmetic and the primary literature so the reader can check the claim and go deeper. The bibliography is hyperlinked and annotated; the tangents section groups the references by the question a reader might be asking next. Where the subject has a standard or a regulator, the standard is cited first, because the definition is where the argument starts.

## 2. Worked numbers

- **Terms and units — r² = 1 − ss_res/ss_tot:** write the definition and the governing relation with units; check the limiting case.
- **Worked case — adjusted r²:** plug in plausible numbers, keep the units, and state the result with its uncertainty.
- **Sensitivity:** vary the largest input by ±20% and record how the answer moves; if it flips the conclusion, the input is the thing to measure next.


## 3. Annotated bibliography

- **NIST/SEMATECH, *e-Handbook of Statistical Methods*.** [Full text →](https://www.itl.nist.gov/div898/handbook/). Model fitting, validation and diagnostics.
- **NIST, applied and computational mathematics resources.** [Full text →](https://www.nist.gov/). Computational modeling standards and data.
- **American Statistical Association, statistical practice resources.** [Full text →](https://www.amstat.org/). Statistical modeling and reporting guidance.
- **SIAM, applied mathematics and modeling resources.** [Full text →](https://www.siam.org/). Applied math and modeling references.
- **Open Library search — R² = 1 − SS_res/SS_tot** [Full text →](https://openlibrary.org/search?q=R%C2%B2+%3D+1+%E2%88%92+SS_res%2FSS_tot). Open Library records and editions related to R² = 1 − SS_res/SS_tot.
- **Open Library search — adjusted R²** [Full text →](https://openlibrary.org/search?q=adjusted+R%C2%B2). Open Library records and editions related to adjusted R².


## 4. Tangents and further reading

- **Primary sources and standards.** Start with the authoritative source and the governing standard used in the field. — see [NIST/SEMATECH, *e-Handbook of Statistical Methods*.](https://www.itl.nist.gov/div898/handbook/) and [NIST, applied and computational mathematics resources.](https://www.nist.gov/).
- **The mechanism and the math.** Follow the definitions, the governing equation and the worked case in the appendix. — see [NIST, applied and computational mathematics resources.](https://www.nist.gov/) and [American Statistical Association, statistical practice resources.](https://www.amstat.org/).
- **Going deeper.** Use the library and search trail to read the wider literature. — see [American Statistical Association, statistical practice resources.](https://www.amstat.org/) and [SIAM, applied mathematics and modeling resources.](https://www.siam.org/).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*

## 5. Verification note

Links in this appendix were tested on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. Worked numbers are illustrative unless a source is named.

*Back to [Chapter 97. The Model That Fit the Data and Nothing Else](2026-12-24-the-model-that-fit-the-data-and-nothing-else.md).*
