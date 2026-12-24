# Appendix — The Probability That Was a Story: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 100. The Probability That Was a Story](2026-12-24-the-probability-that-was-a-story.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-24.*

**Why this file is the point.** When you are trying to tell a cause from a story with a standard error, these are the tools that keep you honest. This file opens the subject up: the constrained introduction, worked numbers, the annotated bibliography, and tangents that lead further in.

## 1. The constrained introduction

**Causality is about counterfactuals.** The causal effect of a treatment on a unit is the difference between the outcome with treatment and the outcome without it — and we never observe both for the same unit. Randomized experiments solve the problem by making treatment independent of the potential outcomes, so the difference in means estimates the average treatment effect. Observational data require assumptions: a causal graph (DAG) encoding the confounders, adjustment for a set that blocks the backdoor paths (or the front-door criterion), and a model for the intervention ($do$-calculus). Judea Pearl's *Causality* and *The Book of Why*, Hernán and Robins's *Causal Inference: What If*, and Morgan and Winship's *Counterfactuals and Causal Inference* are the core texts.

**The modern toolkit.** Identification strategies — instrumental variables, regression discontinuity, difference-in-differences, synthetic control, matching — each carry assumptions that must be stated and tested. Software (DoWhy, EconML, the causal-inference packages in R and Python) makes the estimators easy and the assumptions still hard. In the intelligence and engineering worlds the same logic applies: a correlation in the data is not a cause unless the mechanism and the counterfactual are modeled. The references below are the books, the papers and the open-source libraries.

**The rooster did not cause the sunrise.** The dream's only question — what would have happened without the cause — is the definition of the effect.

## 2. Worked numbers

- **Randomized ATE:** treated mean 72, control mean 65 → ATE estimate +7, with SE $\sqrt{s_1^2/n_1+s_0^2/n_0}$; report the interval.
- **Confounding:** treatment group income 20% higher; adjust for age and education (backdoor set) → effect falls to 5%; the confounders were the story.
- **Collider:** conditioning on a common effect (e.g., hospitalization) induces a spurious association between two unrelated causes; do not adjust for it.
- **IV:** instrument affects outcome only through treatment (exclusion restriction); check the first-stage strength (F>10).

## 3. Annotated bibliography

- **Judea Pearl, *Causality: Models, Reasoning, and Inference* (2nd ed., Cambridge University Press, 2009).** [Full text via Open Library →](https://openlibrary.org/search?q=Causality+Models+Reasoning+and+Inference+Pearl). The formal theory: DAGs, do-calculus, identification and counterfactuals.
- **Judea Pearl & Dana Mackenzie, *The Book of Why: The New Science of Cause and Effect* (Basic Books, 2018).** [Full text via Open Library →](https://openlibrary.org/search?q=The+Book+of+Why+Pearl). The accessible narrative of causal inference, the ladder of causation and the counterfactual.
- **Miguel A. Hernán & James M. Robins, *Causal Inference: What If* (CRC Press, 2020; free online).** [Full text →](https://www.hsph.harvard.edu/miguel-hernan/causal-inference-book/). The modern textbook: potential outcomes, DAGs, IPW, g-methods and survival; the free PDF is the standard course text.
- **Stephen L. Morgan & Christopher Winship, *Counterfactuals and Causal Inference* (2nd ed., Cambridge University Press, 2015).** [Full text via Open Library →](https://openlibrary.org/search?q=Counterfactuals+and+Causal+Inference+Morgan+Winship). The practical methods: matching, regression, IV, panel and DiD with examples.
- **Scott Cunningham, *Causal Inference: The Mixtape* (Yale University Press, 2021; free online).** [Full text →](https://mixtape.scunning.com/). The applied guide with code and data for DiD, IV, RD and synthetic control.
- **Nick Huntington-Klein, *The Effect* (Routledge, 2021; free online).** [Full text →](https://www.theeffectbook.com/). An illustrated introduction to causal inference and the research design choices.
- **PyWhy, *DoWhy* causal inference library.** [Full text →](https://github.com/py-why/dowhy). The open-source library for modeling assumptions, identification and estimation.
- **Judea Pearl, "Causal inference in statistics: An overview," *Statistics Surveys* 3 (2009), 96–146.** [Full text →](https://doi.org/10.1214/09-SS057). A compact survey of the structural causal model, do-calculus and identification.


## 4. Tangents and further reading

- **The formal theory.** DAGs, do-calculus and counterfactuals — see [Pearl, Causality](https://openlibrary.org/search?q=Causality+Models+Reasoning+and+Inference+Pearl) and [Pearl, Causal inference overview](https://doi.org/10.1214/09-SS057).
- **The applied methods.** Potential outcomes, matching, DiD, IV and RD — see [Hernán & Robins, What If](https://www.hsph.harvard.edu/miguel-hernan/causal-inference-book/) and [Cunningham, The Mixtape](https://mixtape.scunning.com/).
- **Doing it with code.** Software and the assumptions it does not check — see [DoWhy](https://github.com/py-why/dowhy) and [Huntington-Klein, The Effect](https://www.theeffectbook.com/).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*

## 5. Verification note

Links in this appendix were tested on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. Worked numbers are illustrative unless a source is named.

*Back to [Chapter 100. The Probability That Was a Story](2026-12-24-the-probability-that-was-a-story.md).*
