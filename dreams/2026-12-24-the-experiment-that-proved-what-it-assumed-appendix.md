# Appendix — The Experiment That Proved What It Assumed: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 55. The Experiment That Proved What It Assumed](2026-12-24-the-experiment-that-proved-what-it-assumed.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-24.*

**Why this file is the point.** When you are trying to run a test that can actually fail its own hypothesis, these are the tools that keep you honest. This file opens the subject up: the constrained introduction, worked numbers, the annotated bibliography, and tangents that lead further in.

## 1. The constrained introduction

**An experiment is a comparison against a counterfactual.** The control group supplies what would have happened without the treatment; randomization balances unmeasured confounders in expectation; blocking and stratification handle known heterogeneity. Design of experiments (Fisher's factorial designs, Box–Hunter–Hunter response surface methods) estimates main effects and interactions efficiently, and power analysis sets the sample size from the variance, the effect size and the error rates before the data are collected. The NIST/SEMATECH e-Handbook is a free, practical course in these methods.

**The credibility revolution.** Pre-registration, pre-analysis plans and registered reports were adopted across psychology, medicine and economics after the replication crisis: Ioannidis's "Why most published research findings are false" (2005), the Open Science Collaboration's replication project (2015) and the ASA statement on p-values (2016) document the failures and the remedies. The confounds are human as well as statistical: confirmation bias, selective reporting, the garden of forking paths — the analysis choices made after seeing the data. Blinding, an analysis plan, effect sizes with intervals, and replication are the defenses. The references below include the classic design texts, the NIST handbook and the open-science and reproducibility literature.

**The empty control flask is the whole lesson.** The control is not optional; it is the experiment.

## 2. Worked numbers

- **Power:** two-arm trial, effect size 0.5 SD, α=0.05, power 80% → n≈64 per arm; cut to 25 per arm and the power drops below 50%.
- **Factorial:** $2^3$ design, 8 runs; main effects and three two-way interactions estimated; a one-factor-at-a-time design misses the interaction.
- **Confounding:** treatment group mean age 52 vs control 41 → age is a confounder; randomize or adjust.
- **Effect with interval:** difference +4.2 points, 95% CI [0.8, 7.6] — report both; a p=0.04 with CI crossing zero is not a result to build on.

## 3. Annotated bibliography

- **NIST/SEMATECH, *e-Handbook of Statistical Methods*, §5 (Process Improvement) and the design-of-experiments chapters.** [Full text →](https://www.itl.nist.gov/div898/handbook/). A free, worked course in factorial design, blocking and response surfaces.
- **Ronald A. Fisher, *The Design of Experiments* (Oliver & Boyd, 1935; 9th ed. 1971).** [Full text via Open Library →](https://openlibrary.org/search?q=The+Design+of+Experiments+Fisher). The origin of randomization, replication and factorial design.
- **George E. P. Box, J. Stuart Hunter & William G. Hunter, *Statistics for Experimenters* (2nd ed., Wiley, 2005).** [Full text via Open Library →](https://openlibrary.org/search?q=Statistics+for+Experimenters+Box+Hunter). The classic practical guide to experimental design and analysis.
- **John P. A. Ioannidis, "Why most published research findings are false," *PLoS Medicine* 2(8) (2005), e124.** [Full text →](https://pmc.ncbi.nlm.nih.gov/articles/PMC1182327/). The statistical argument about bias, multiplicity and small studies; the paper that framed the replication crisis.
- **Open Science Collaboration, "Estimating the reproducibility of psychological science," *Science* 349(6251) (2015), aac4716.** [Full text →](https://doi.org/10.1126/science.aac4716). The large-scale replication project; the empirical measure of reproducibility.
- **American Statistical Association, "ASA Statement on Statistical Significance and P-Values" (2016).** [Full text →](https://www.tandfonline.com/doi/full/10.1080/00031305.2016.1154108). The six principles on p-values, intervals and reporting.
- **Center for Open Science, *Pre-Registration* and *Registered Reports*.** [Full text →](https://www.cos.io/initiatives/prereg). The practical tools for pre-registering hypotheses and analysis plans.
- **Daniel Kahneman & Amos Tversky, "On the psychology of prediction," *Psychological Review* 80(4) (1973), 237–251.** [Full text →](https://doi.org/10.1037/h0034747). Base-rate neglect and the representativeness heuristic; the psychology behind confirmation.


## 4. Tangents and further reading

- **Design of experiments.** Randomization, replication, factorial designs and blocking — see [NIST e-Handbook](https://www.itl.nist.gov/div898/handbook/) and [Box, Hunter & Hunter](https://openlibrary.org/search?q=Statistics+for+Experimenters+Box+Hunter).
- **The replication crisis.** What happens when the experiment is repeated — see [Ioannidis 2005](https://pmc.ncbi.nlm.nih.gov/articles/PMC1182327/) and [Open Science Collaboration 2015](https://doi.org/10.1126/science.aac4716).
- **Pre-registration and honest reporting.** Fixing the analysis before the data — see [Center for Open Science](https://www.cos.io/initiatives/prereg) and [ASA Statement on p-values](https://www.tandfonline.com/doi/full/10.1080/00031305.2016.1154108).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*

## 5. Verification note

Links in this appendix were tested on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. Worked numbers are illustrative unless a source is named.

*Back to [Chapter 55. The Experiment That Proved What It Assumed](2026-12-24-the-experiment-that-proved-what-it-assumed.md).*
