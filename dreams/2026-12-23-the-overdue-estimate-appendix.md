# Appendix — The Overdue Estimate: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 1. The Overdue Estimate](2026-12-23-the-overdue-estimate.md). Part One — the brief field math — is in that file; this is the main event. Every link below was checked on 2026-12-24.*

**Why this file is the point.** The dream is a door. This file is the room behind it, and the room is a library. What follows is a constrained introduction to the science the dream was built out of — Bayesian estimation, probability language, scoring rules, calibration, forecasting tournaments, aggregation, and the current machine-forecasting literature — followed by a fully annotated bibliography for a real deep dive. Read the introduction once; then live in the bibliography. One habit is worth more than any of it: write one dated, falsifiable estimate a day, name the base rate, and score it at the end of the month with the Brier score.

---

## 1. The constrained introduction: what a probability is doing

**A probability is a degree of belief that has agreed to be graded.** That is the whole subject in one line. The dream's confident folder failed because it asked for the authority of a number without submitting to the discipline of a number: a stated source, a named base rate, a date, and a score when the event resolves. Everything in this appendix is an elaboration of that sentence.

Start with Bayes. The theorem is not controversial in the mathematics; it is a consequence of the definition of conditional probability. The argument is about the inputs: where the prior comes from, how the likelihood ratio is estimated, and what happens when a human being with a clean shirt replaces both with a feeling. In odds form the whole thing is one multiplication — posterior odds equal prior odds times the likelihood ratio — and in log-odds form it is one addition. That is why the log-odds ledger is the single most useful piece of arithmetic in this file: evidence adds up, and the analyst can see, line by line, how far from the base rate the folder has traveled and on whose authority.

Base rates are where most confident folders die. When the base rate of an event is 1 in 1,000 and a test is 99% sensitive with a 5% false-alarm rate, a positive result leaves the event only about 1.9% likely. Humans are famously bad at this — Kahneman and Tversky's 1973 experiments showed people ignoring base rates in favor of a vivid description — and the fix is not a lecture on logic but a change of notation: natural frequencies (99 of 100,000 sick, 5,000 of 99,000 well flagged) make the answer hard to miss. The intelligence community's standards took the lesson to heart in a different way: they wrote the probability words down and attached numbers to them.

The language of estimative probability is the bridge between a number and a decision-maker. Sherman Kent asked in 1964 what "probable" means, and found that readers and writers disagreed by tens of percentage points. The US Intelligence Community's ICD 203 (2015, amended 2022) pins seven phrases to seven ranges and, crucially, separates **likelihood** (how probable the event is) from **confidence** (how good the evidence and reasoning are) — and forbids putting the two in the same sentence. The UK's PHIA probability yardstick does the same job with seven slightly different bands and deliberate gaps, so the language cannot pretend to a precision the judgment does not have. A "HIGH CONFIDENCE" stamp is a claim about the quality of the evidence, not about the event; when the source line is blank, the claim is empty.

Then there is the scoring problem, and this is the part that turns an opinion into engineering. A probability forecast is graded with a **strictly proper scoring rule** — one that rewards you for reporting your true belief and punishes shading. For binary events the canonical score is the Brier score, the mean squared error between forecast probability and outcome, where 0.5 on everything scores 0.25. Its great virtue is its decomposition: the score can be split into **uncertainty** (how hard the question was), **resolution** (how much you actually knew), and **reliability** (how well your stated probabilities match observed frequencies — calibration). A forecaster can be overconfident (calibration slope below 1), underconfident, or biased (intercept off zero), and the decomposition tells you which disease he has. Expected Calibration Error gives the binned one-number version; proper scores like Brier and the logarithmic score are what you use when you want a contest that cannot be gamed.

The human research sits on top of this. Overconfidence in probability judgments is one of the most replicated findings in psychology (Lichtenstein, Fischhoff and Phillips, 1982; Moore and Healy, 2008): people say they are 90% sure and are right 70% of the time. But the Good Judgment Project showed that calibration is trainable and that a small group of **superforecasters** — careful, numeric, willing to update in small increments, allergic to grand theory — beat experts and beaten-path intelligence analysts on real geopolitical questions (Tetlock, 2005; Mellers et al., 2014, 2015; Mandel and Barnes, 2014). The ingredients were modest: base rates, frequent small updates, explicit uncertainty, and scores. The same discipline is what an analyst needs when a briefer slides a folder across the table.

Aggregation is the next layer. Log-odds averaging of independent forecasts is a practical, near-optimal combiner (Satopää et al., 2014), and because averaging in probability space compresses toward the middle, aggregators **extremize** the logit average by a power (Baron et al., 2014). But the independence clause is load-bearing: two forecasts that share a source, a prior, or a briefing are one forecast, and the logit formula will happily double-count the echo. Prediction markets and forecasting polls both aggregate information; the evidence is that they do it differently and that well-designed polls of independent, scored forecasters can match or beat markets on some questions (Atanasov et al., 2017).

Behind all of it is the Bayesian workflow. Gelman and colleagues (2020) describe priors not as an embarrassment to be hidden but as a modeling choice to be checked: build the model, fit it, check it against data, compare it to simpler and more complicated models, and report the sensitivity. Prior elicitation has its own methods (Garthwaite et al., 2005; O'Hagan et al., 2006) because "I don't have a prior" is not a thing — you have one, and the only question is whether you wrote it down. A confident folder is a prior that was never written down and then presented as if it were a fact.

And the frontier, as of late 2026, is machine forecasters. Guo et al. (2017) documented that modern neural networks are badly miscalibrated; Ovadia et al. (2019) showed calibration degrades further under distribution shift. Then the forecasting benchmarks arrived: Halawi et al. (2024) built retrieval-augmented LLM forecasters scored by Brier, Hsieh et al. (2024) added reasoning and tools, Karger et al. (2025) launched **ForecastBench**, a continuously refreshed benchmark to prevent data leakage, and found that expert human forecasters still beat the best LLMs at the time (median superforecaster Brier 0.096 vs 0.122 for the top model with crowd access). The methodological counter-arguments came fast: Paleka et al. (2025) catalogued the pitfalls in evaluating LLM forecasters — Brier comparability across base rates, label noise, accuracy not being proper, calibration being gameable on skewed datasets — and Paleka et al. (2025b) proposed consistency checks that can be run without waiting for resolution. Angelopoulos and Bates (2021) supply the distribution-free guarantee toolbox (conformal prediction) that a forecaster needs when "calibrated on average" is not enough. The lesson for the dream is unchanged: the folder is only as good as its source line, and the score is the only part of the conversation that cannot flatter you.

---

## 2. Core mathematics, worked once

### Bayes, the odds way

Prior: 10% that a particular program will slip a schedule. Evidence: a supplier misses a milestone; suppose a slip makes that miss 70% likely, while no slip makes it 20% likely.

- Prior odds: $0.10/0.90 = 1/9 = 0.111$.
- Likelihood ratio: $0.70/0.20 = 3.5$.
- Posterior odds: $0.111 \times 3.5 = 0.389$.
- Posterior: $0.389/(1+0.389) = 0.28$.

One piece of evidence took 10% to 28%; the log-odds ledger moved by $\ln 3.5 = 1.25$ nats. The source line would record: supplier milestone report, dated, and the two conditional estimates that produced the LR.

### The base-rate trap

Event true in 1 of 1,000. Test sensitivity 99%, false-alarm rate 5%.

- True positives per 100,000: $0.99 \times 0.001 \times 100{,}000 = 99$.
- False positives per 100,000: $0.05 \times 0.999 \times 100{,}000 = 4{,}995$.
- $P(H\mid E) = 99/(99+4{,}995) \approx 1.94\%$.

The test is "99% accurate" in the only sense the phrase usually means — and a positive result is wrong 98 times in 100.

### Brier and its decomposition

Four forecasts: 0.9, 0.8, 0.3, 0.2; outcomes 1, 0, 0, 0.

- Individual Brier $= \frac{1}{4}[(0.9-1)^2+(0.8-0)^2+(0.3-0)^2+(0.2-0)^2] = (0.01+0.64+0.09+0.04)/4 = 0.195$.
- Base rate $\bar o = 0.25$; uncertainty $= 0.25 \times 0.75 = 0.1875$.
- Bin the four forecasts into two bins (high: 0.9, 0.8, mean 0.85, observed frequency 0.5; low: 0.3, 0.2, mean 0.25, observed frequency 0). The binned forecasts are 0.85, 0.85, 0.25, 0.25, giving reliability $= 0.5(0.85-0.5)^2 + 0.5(0.25-0)^2 = 0.0925$, resolution $= 0.5(0.5-0.25)^2 + 0.5(0-0.25)^2 = 0.0625$, and check: $0.1875 - 0.0625 + 0.0925 = 0.2175$, the Brier score of the binned forecasts. Bin choice changes the split — the individual 0.195 and the binned 0.2175 differ — so the formulas in Murphy (1973) and Murphy and Winkler (1987) come with a warning: a score is not a verdict until you know what was binned.

### The rule of three

Zero failures in $n=60$ trials: 95% upper bound on the true rate $\approx 3/60 = 5\%$; reliability at least 95%. To bound the true rate at 1% with zero failures, $n \approx 3/0.01 = 300$.

---

## 3. The language of estimative probability

| Standard | Bands | Note |
|---|---|---|
| Sherman Kent, "Words of Estimative Probability" (1964) | argued for explicit numeric ranges | the founding complaint: "probable" means nothing until it means a number |
| ODNI ICD 203 Analytic Standards (2015, amend. 2022) | 7 likelihood bands, 01–99%, two synonym rows | also separates confidence (high/moderate/low) from likelihood; never in one sentence |
| UK PHIA Probability Yardstick (updated 2025) | 7 bands with deliberate gaps | "not continuous to avoid a false impression of accuracy" |
| IPCC guidance | nested likelihood bands | different purpose, different bands; do not mix standards in one product |

The empirical study of how people interpret these words (Dhami and Mandel, 2020 review US and UK policies) finds wide individual variation even with a published yardstick; the yardstick helps, but only if the analyst uses one row consistently and attaches the number.

---

## 4. Calibration, overconfidence, and forecasting research

The psychology: people neglect base rates (Kahneman and Tversky, 1973; Tversky and Kahneman, 1974; Koehler, 1996), are overconfident about their own judgment (Lichtenstein et al., 1982; Moore and Healy, 2008), and love coherent stories. The remedial literature: calibration training with immediate feedback and scoring; frequency formats for base rates; "consider the opposite" and pre-mortem prompts; and structured analytic techniques (Heuer, 1999; Heuer and Pherson, 2020).

The forecasting tournaments: Tetlock's twenty-year study of expert political judgment (2005) found famous experts worse calibrated than modest ones; the Good Judgment Project (2011–2015) recruited tens of thousands of volunteers, scored them with Brier, and identified a top ~2% — the superforecasters — whose median Brier score was dramatically better than the public and better than intelligence analysts with classified access (Tetlock and Gardner, 2015; Mellers et al., 2014, 2015; Mandel and Barnes, 2014). The traits: numerate, granular, willing to say "maybe" and update, team players who shared numbers.

The scoring theory: Brier (1950) introduced the score for weather forecasts; Murphy (1973) and Murphy and Winkler (1987) gave the decomposition; Gneiting and Raftery (2007) gave the general theory of strictly proper scoring rules; Bröcker and Smith (2007) explain why propriety matters and what goes wrong with accuracy rates and other improper scores.

---

## 5. Aggregation and prediction markets

- **Logit averaging** of probabilities is a good, robust combiner (Satopää et al., 2014).
- **Extremizing**: averaging shrinks; a power transform in odds space restores confidence (Baron et al., 2014).
- **Independence is the hidden assumption**: correlated forecasts (one source, one prior, one briefing) must be deduplicated first; this is where "two witnesses" becomes one man and a mirror.
- **Prediction markets vs polls**: market prices aggregate money and information; well-structured prediction polls of scored forecasters can compete (Atanasov et al., 2017). Live arenas: Good Judgment Open (gjopen.com), Metaculus (metaculus.com), ForecastBench (forecastbench.org).

---

## 6. Bayesian workflow and prior elicitation

Gelman et al. (2020), *Bayesian workflow* ([arXiv:2011.01808](https://arxiv.org/abs/2011.01808)), is the map: model building, prior checking, inference, model comparison, and reporting; Gelman and Shalizi (2013) on philosophy; McElreath (2020) for a course and code; Gelman et al. (2013) for the reference. Prior elicitation methods are in Garthwaite et al. (2005) and O'Hagan et al. (2006). The practical rule from all of it: write the prior down before the data, and show how the conclusion changes when the prior changes.

---

## 7. The 2024–2026 arXiv frontier: machine forecasters and calibration

The last three years moved the field fast. What a reader should know before trusting a leaderboard:

- **Calibration of neural networks is not automatic**: Guo et al. (2017) showed modern nets are miscalibrated and that temperature scaling helps; Ovadia et al. (2019) showed calibration collapses under distribution shift.
- **LLM forecasters approach human level but not superforecasters**: Halawi et al. (2024, [arXiv:2402.18563](https://arxiv.org/abs/2402.18563) built retrieval-augmented systems on binary questions scored by Brier; Hsieh et al. (2024, [arXiv:2408.12036](https://arxiv.org/abs/2408.12036) added reasoning and tools. Both improve calibration over base models. — [Full text →](https://arxiv.org/abs/2402.18563).
- **ForecastBench** (Karger et al., 2025, [arXiv:2409.19839](https://arxiv.org/abs/2409.19839); ICLR 2025) is a dynamic, leakage-resistant benchmark of 1,000 questions refreshed every two weeks, with a public leaderboard comparing LLMs, the public and superforecasters; on the 200-question human subset, median superforecasters scored Brier 0.096, the public 0.121, and the best LLM with crowd access 0.122. — [Full text →](https://arxiv.org/abs/2409.19839).
- **Pitfalls**: Paleka et al. (2025, [arXiv:2506.00723](https://arxiv.org/abs/2506.00723) show that accuracy is improper, Brier scores are not comparable across base rates, and label noise can break strict propriety; report Brier, log score and calibration together. — [Full text →](https://arxiv.org/abs/2506.00723).
- **Instant evaluation**: Paleka et al. (2025b, [arXiv:2412.18544](https://arxiv.org/abs/2412.18544) propose consistency checks on forecasters (e.g., logical and sensitivity consistency) that do not require waiting for outcomes. — [Full text →](https://arxiv.org/abs/2412.18544).
- **Training on outcomes**: Turtel (2025, [arXiv:2505.17989](https://arxiv.org/abs/2505.17989) trains models with outcome-based RL using Brier reward; the resulting systems beat some frontier models but not prediction markets. — [Full text →](https://arxiv.org/abs/2505.17989).
- **Guarantees**: Conformal prediction (Angelopoulos and Bates, 2021, [arXiv:2107.07511](https://arxiv.org/abs/2107.07511) gives distribution-free interval coverage; useful where average calibration is not enough. — [Full text →](https://arxiv.org/abs/2107.07511).

Treat every number as of the paper's date. The ForecastBench leaderboard moves; check it before quoting.

---

## 8. Annotated bibliography

### A. Standards, doctrine and primary intelligence sources

- **ODNI, *Intelligence Community Directive 203: Analytic Standards* (2015; technical amendment 2022).** [odni.gov PDF](https://www.odni.gov/files/documents/ICD/ICD-203.pdf). The governing US IC directive: analytic standards, the likelihood lexicon with percentage bands, the separation of confidence and likelihood, and the requirement to explain uncertainty and key assumptions. Read §D.6.e first. The 2022 technical amendment is at [dni.gov](https://www.dni.gov/files/documents/ICD/ICD-203-TA-Analytic-Standards-21-Dec-2022.pdf).
- **UK Professional Head of Intelligence Assessment, *Explaining Uncertainty in UK Intelligence Assessment* (GOV.UK, 2025).** [gov.uk](https://www.gov.uk/government/publications/explaining-uncertainty-in-uk-intelligence-assessment/explaining-uncertainty-in-uk-intelligence-assessment). The PHIA probability yardstick in its current official form, with the seven bands and the analytical confidence ratings; useful as a second national standard to compare against ICD 203.
- **Sherman Kent, "Words of Estimative Probability," *Studies in Intelligence* 8(4) (1964).** The essay that started the argument over what "probable" means in an intelligence estimate. Short, opinionated, still worth the hour; explains why the numeric yardstick exists. — [Full text →](https://openlibrary.org/works/OL23521925W).
- **Richard J. Heuer, Jr., *Psychology of Intelligence Analysis* (CIA Center for the Study of Intelligence, 1999).** The classic practitioner's account of perception, prior expectations, and structured techniques; chapters on statistics of estimation and "Analysis of Competing Hypotheses." Free from the CIA's CSI site. — [Full text →](https://openlibrary.org/works/OL9271758W).
- **Heuer & Pherson, *Structured Analytic Techniques for Intelligence Analysis* (3rd ed., 2020).** The toolkit edition — ACH, key assumptions check, quality of information check, indicators, pre-mortem. A reference shelf for the working analyst. — [Full text →](https://openlibrary.org/works/OL21076070W).

### B. Scoring rules and forecast verification

- **G. W. Brier, "Verification of forecasts expressed in terms of probability," *Monthly Weather Review* 78(1) (1950), 1–3.** The two-page origin of the Brier score. Read it for the definition and the plain-spoken motivation. — [Full text →](https://doi.org/10.1175/1520-0493%281950%29078%3C0001:vofeit%3E2.0.co;2).
- **Allan H. Murphy, "A new vector partition of the probability score," *Journal of Applied Meteorology* 12(4) (1973), 595–600.** The decomposition into reliability, resolution, and uncertainty. The formula behind every calibration discussion in this appendix. — [Full text →](https://doi.org/10.1175/1520-0450%281973%29012%3C0595:anvpot%3E2.0.co;2).
- **Murphy & Winkler, "A general framework for forecast verification," *Monthly Weather Review* 115 (1987), 1330–1338.** The joint distribution framework — calibration, refinement, likelihood-base rate — that puts the decompositions in one place. — [Full text →](https://doi.org/10.1175/1520-0493%281987%29115%3C1330:agfffv%3E2.0.co;2).
- **Tilmann Gneiting & Adrian E. Raftery, "Strictly proper scoring rules, prediction, and estimation," *JASA* 102(477) (2007), 359–378.** The definitive theory of proper scoring rules: why squared error and log score reward honesty and accuracy rates do not. The reference to cite when someone asks whether the metric can be gamed. — [Full text →](https://doi.org/10.21236/ada459827).
- **Jochen Bröcker & Leonard A. Smith, "Scoring probabilistic forecasts: The importance of being proper," *Weather and Forecasting* 22(2) (2007), 382–388.** A short, clear argument for proper scores with the standard counterexamples. — [Full text →](https://doi.org/10.1175/waf966.1).

### C. Bayes, inference and workflow

- **Robert E. Kass & Adrian E. Raftery, "Bayes factors," *JASA* 90(430) (1995), 773–795.** The canonical treatment of Bayes factors and the evidence-strength bands (1–3 barely worth mentioning, 3–20 positive, 20–150 strong, >150 very strong; Jeffreys' older scale puts "decisive" above 100). — [Full text →](https://openlibrary.org/works/OL11927705W).
- **Andrew Gelman & Cosma Rohilla Shalizi, "Philosophy and the practice of Bayesian statistics," *British Journal of Mathematical and Statistical Psychology* 66 (2013), 8–38.** What Bayesian inference does and does not claim; model checking as the heart of the practice. — [Full text →](https://doi.org/10.48550/arxiv.1006.3868).
- **Gelman, Carlin, Stern, Dunson, Vehtari & Rubin, *Bayesian Data Analysis* (3rd ed., CRC Press, 2013).** The reference text; prior choice, hierarchical models, model checking. — [Full text →](https://openlibrary.org/works/OL12630389W).
- **Richard McElreath, *Statistical Rethinking* (2nd ed., CRC Press, 2020).** The best teaching book for a working scientist: generative stories, priors, multilevel models, code. If you only buy one, this one. — [Full text →](https://openlibrary.org/works/OL20743446W).
- **Gelman, Vehtari, Simpson, Margossian, Carpenter, Yao, Kennedy, Gabry, Bürkner & Modrák, "Bayesian workflow," [arXiv:2011.01808](https://arxiv.org/abs/2011.01808) (2020).** The paper that made workflow a subject: build, fit, check, compare, iterate. Read alongside the dream's blank source line. — [Full text →](https://arxiv.org/abs/2011.01808).
- **Paul H. Garthwaite, Joseph B. Kadane & Anthony O'Hagan, "Statistical methods for eliciting prior distributions," *JASA* 100(470) (2005), 680–700.** How to get a real prior out of an expert without fooling either of you. — [Full text →](https://doi.org/10.1198/016214504000001646).
- **O'Hagan et al., *Uncertain Judgements: Eliciting Experts' Probabilities* (Wiley, 2006).** The book-length treatment of elicitation: structuring, encoding, aggregation, feedback. — [Full text →](https://doi.org/10.1002/0470033312).

### D. Calibration, judgment and overconfidence

- **Daniel Kahneman & Amos Tversky, "On the psychology of prediction," *Psychological Review* 80(4) (1973), 237–251.** Base-rate neglect and the representativeness heuristic; the classic demonstration that a vivid description beats a base rate. — [Full text →](https://openlibrary.org/works/OL13098452W).
- **Tversky & Kahneman, "Judgment under uncertainty: Heuristics and biases," *Science* 185 (1974), 1124–1131.** The wider map of heuristics; still the best short introduction to why intuition needs a score. — [Full text →](https://doi.org/10.21236/ad0767426).
- **Jonathan J. Koehler, "The base rate fallacy reconsidered," *Behavioral and Brain Sciences* 19(1) (1996), 1–17.** A careful review that separates the normative question from the empirical one; good for the reader who wants the debate, not the slogan. — [Full text →](https://www.cambridge.org/core/journals/behavioral-and-brain-sciences).
- **Lichtenstein, Fischhoff & Phillips, "Calibration of probabilities: The state of the art to 1980," in *Judgment Under Uncertainty* (1982), 306–334.** The classic review of overconfidence in probability judgments. — [Full text →](https://doi.org/10.1017/cbo9780511809477.023).
- **Don A. Moore & Paul J. Healy, "The trouble with overconfidence," *Psychological Review* 115(2) (2008), 502–517.** Separates overestimation, overplacement, and overprecision — three different diseases that get one name. — [Full text →](https://doi.org/10.1184/r1/6708806.v1).
- **Daniel Kahneman, *Thinking, Fast and Slow* (FSG, 2011).** The popular synthesis; useful for the vocabulary, not as a substitute for the papers. — [Full text →](https://openlibrary.org/works/OL15992072W).

### E. Forecasting tournaments and intelligence

- **Philip E. Tetlock, *Expert Political Judgment: How Good Is It? How Can We Know?* (Princeton, 2005).** The twenty-year study: experts are worse calibrated than they think, and hedging beats conviction. — [Full text →](https://doi.org/10.5860/choice.43-3634).
- **Philip E. Tetlock & Dan Gardner, *Superforecasting: The Art and Science of Prediction* (Crown, 2015).** The narrative account of the Good Judgment Project and the traits of its top forecasters. — [Full text →](https://doi.org/10.5860/choice.196400).
- **Barbara Mellers et al., "Psychological strategies for winning a geopolitical forecasting tournament," *Psychological Science* 25(5) (2014), 1106–1115.** The Good Judgment Project design, scoring and what the best forecasters did differently. — [Full text →](https://doi.org/10.1177/0956797614524255).
- **Barbara Mellers et al., "Identifying and cultivating superforecasters as a method of improving probabilistic predictions," *Perspectives on Psychological Science* 10(3) (2015), 267–281.** The superforecaster selection and the (small) training effect; the Brier-score and calibration numbers. — [Full text →](https://doi.org/10.1177/1745691615577794).
- **David R. Mandel & Alan Barnes, "Accuracy of forecasts in strategic intelligence," *PNAS* 111(30) (2014), 10984–10989.** Compares intelligence analysts with forecasters; the empirical case that scoring and aggregation beat uncalibrated expertise. — [Full text →](https://doi.org/10.1073/pnas.1406138111).
- **Nate Silver, *The Signal and the Noise* (Penguin, 2012).** A readable tour of probabilistic prediction across domains; the Bayesian-in-practice chapter is the one for this shelf. — [Full text →](https://openlibrary.org/works/OL16700318W).

### F. Aggregation and prediction markets

- **Ville A. Satopää, J. Baron, D. P. Foster, B. A. Mellers, P. E. Tetlock & L. H. Ungar, "Combining multiple probability predictions using a simple logit model," *International Journal of Forecasting* 30(2) (2014), 344–356.** The logit-average combiner and its calibration properties; the default aggregation rule. — [Full text →](https://doi.org/10.1016/j.ijforecast.2013.09.009).
- **Jonathan Baron, Barbara A. Mellers, Philip E. Tetlock, Eric Stone & Lyle H. Ungar, "Two reasons to make aggregated probability forecasts more extreme," *Decision Analysis* 11(2) (2014), 63–73.** Why averaging compresses and the power-extremizing fix. — [Full text →](https://doi.org/10.1287/deca.2014.0293).
- **Pavel Atanasov, Phillip Rescober, Eric Stone, Samuel A. Swift, Emile Servan-Schreiber, Philip Tetlock, Lyle Ungar & Barbara Mellers, "Distilling the wisdom of crowds: Prediction markets vs. prediction polls," *Management Science* 63 (2017).** Head-to-head on forecasting tournaments; a key caveat to market triumphalism. — [Full text →](https://doi.org/10.1287/mnsc.2015.2374).

### G. Machine forecasters, calibration, and the current arXiv frontier

- **Chuan Guo, Geoff Pleiss, Yu Sun & Kilian Q. Weinberger, "On calibration of modern neural networks," ICML 2017, [arXiv:1706.04599](https://arxiv.org/abs/1706.04599).** Modern nets are overconfident; temperature scaling is the cheap fix; the start of the ML calibration literature. — [Full text →](https://arxiv.org/abs/1706.04599).
- **Yaniv Ovadia et al., "Can you trust your model's uncertainty? Evaluating predictive uncertainty under dataset shift," NeurIPS 2019, [arXiv:1906.02530](https://arxiv.org/abs/1906.02530).** Calibration under shift; the numbers are worse than in-distribution reliability diagrams suggest. — [Full text →](https://arxiv.org/abs/1906.02530).
- **Danny Halawi, Fred Zhang, Chen Yueh-Han & Jacob Steinhardt, "Approaching human-level forecasting with language models," [arXiv:2402.18563](https://arxiv.org/abs/2402.18563) (2024).** Retrieval-augmented LLM forecasting on binary questions scored by Brier; a careful benchmark protocol and the calibration analysis. — [Full text →](https://arxiv.org/abs/2402.18563).
- **Elvis Hsieh, Preston Fu & Jonathan Chen, "Reasoning and tools for human-level forecasting," [arXiv:2408.12036](https://arxiv.org/abs/2408.12036) (2024).** Reasoning traces and tool use for LLM forecasters; calibration-index results. — [Full text →](https://arxiv.org/abs/2408.12036).
- **Ezra Karger, Houtan Bastani, Chen Yueh-Han, Zachary Jacobs, Danny Halawi, Fred Zhang & Philip E. Tetlock, "ForecastBench: A dynamic benchmark of AI forecasting capabilities," ICLR 2025, [arXiv:2409.19839](https://arxiv.org/abs/2409.19839).** The live, leakage-resistant benchmark (1,000 questions refreshed every two weeks) with leaderboard; superforecasters 0.096, public 0.121, top model with crowd access 0.122 on the 200-question human subset. Start at [forecastbench.org](https://www.forecastbench.org/). — [Full text →](https://arxiv.org/abs/2409.19839).
- **Daniel Paleka, Shashwat Goel, Jonas Geiping & Florian Tramèr, "Pitfalls in evaluating language model forecasters," [arXiv:2506.00723](https://arxiv.org/abs/2506.00723) (2025).** The methodology checklist: improper metrics, Brier comparability across base rates, label noise, resolution errors; report multiple scores. — [Full text →](https://arxiv.org/abs/2506.00723).
- **Daniel Paleka, Abhimanyu Pallavi Sudhir, Alejandro Alvarez, Vineeth Bhat, Adam Shen, Evan Wang & Florian Tramèr, "Consistency checks for language model forecasters," [arXiv:2412.18544](https://arxiv.org/abs/2412.18544) (2025).** Instant consistency tests for forecasters; useful when you cannot wait for resolution. — [Full text →](https://arxiv.org/abs/2412.18544).
- **Benjamin Turtel, "Outcome-based reinforcement learning to predict the future," [arXiv:2505.17989](https://arxiv.org/abs/2505.17989) (2025).** Fine-tuning forecasters with Brier-reward RL; compares with human markets and frontier models. — [Full text →](https://arxiv.org/abs/2505.17989).
- **Anastasios N. Angelopoulos & Stephen Bates, "A gentle introduction to conformal prediction and distribution-free uncertainty quantification," [arXiv:2107.07511](https://arxiv.org/abs/2107.07511) (2021).** Distribution-free coverage guarantees for prediction sets; the practical answer when calibration on average is not enough. — [Full text →](https://arxiv.org/abs/2107.07511).

### H. Where to look next (live)

- **ForecastBench** — https://www.forecastbench.org/ — the leaderboard and open question sets. — [Full text →](https://www.forecastbench.org/).
- **Good Judgment Open** — https://www.gjopen.com/ — free forecasting tournaments scored on Brier. — [Full text →](https://www.gjopen.com/).
- **Metaculus** — https://www.metaculus.com/ — open forecasting questions with community aggregation. — [Full text →](https://www.metaculus.com/).
- **ODNI ICD 203** — https://www.odni.gov/files/documents/ICD/ICD-203.pdf — the standard itself. — [Full text →](https://www.odni.gov/files/documents/ICD/ICD-203.pdf).

---

## 9. A four-week reading path

**Week 1 — the language and the score.** Kent (1964) → ICD 203 §D.6.e → ODNI/PHIA tables → Brier (1950) → Murphy (1973). Exercise: take ten phrases from a news story and pin each to a number band, then write the source line you would demand.

**Week 2 — the psychology and the tournaments.** Kahneman & Tversky (1973) → Koehler (1996) → Moore & Healy (2008) → Tetlock (2005) chapters on calibration → Mellers et al. (2015). Exercise: write seven dated estimates for the coming week, each with a base rate and a confidence level, and score them on day seven.

**Week 3 — the arithmetic and the workflow.** Kass & Raftery (1995) → Gelman et al. (2020) → McElreath (2020) chapters on priors and model checking → Garthwaite et al. (2005). Exercise: redo the worked Bayes example from §2 with your own numbers and write the log-odds ledger line by line.

**Week 4 — aggregation and the frontier.** Satopää et al. (2014) → Baron et al. (2014) → Atanasov et al. (2017) → Halawi et al. (2024) → Karger et al. (2025) → Paleka et al. (2025). Exercise: register on Good Judgment Open or Metaculus, make five forecasts, and decompose your month's Brier score into reliability, resolution and uncertainty.

---

## 10. Exercises keyed to the dream

1. A folder says HIGH CONFIDENCE and the source line is blank. Write the four fields that would make it an estimate: source, base rate, likelihood ratio, date.
2. Base rate 2%, sensitivity 95%, false alarm 10%. Compute $P(H\mid E)$. (Answer: $0.019/(0.019+0.098)=16.2\%$.)
3. Prior odds 1:4, LR 12. Posterior probability? (Odds 3:1 → 75%.)
4. Ten forecasts of 0.8; two come true. Brier? ($(2\times0.04+8\times0.64)/10 = 0.52$.)
5. Why is accuracy not a proper scoring rule? (Because 0.51 and 0.99 pay the same when the event happens; you are not rewarded for honesty about uncertainty.)
6. Compute the 95% rule-of-three bound for zero failures in 45 trials. ($3/45 = 6.7\%$.)
7. In one sentence: what is the difference between likelihood and confidence per ICD 203? (Likelihood is about the event; confidence is about the evidence and reasoning — and the directive forbids combining them in one sentence.)
8. Name three ways a forecast benchmark can mislead. (Base-rate mixing, label noise, improper metrics; see Paleka et al. 2025.)
9. In the dream, the briefer says "we're all very confident." Rewrite that as an ICD 203 sentence with a likelihood band and a confidence level in separate sentences.
10. The overdue line: what does "overdue" do to the base rate of an estimate that is already in the drawer? (It changes the reference class — late estimates have a different resolution distribution; state the new base rate and redo the prior.)

---

## 11. Verification note

All URLs and arXiv identifiers above were checked on 2026-12-24. Empirical numbers (ForecastBench 0.096 / 0.121 / 0.122; rule-of-three bounds; worked computations) are reproduced from the cited sources or derived in the text. Where the live leaderboard may have moved, the paper's date is given and the leaderboard is linked. Nothing in this appendix is a claim that a formula is a substitute for a source line — that was the dream's whole complaint.

*Back to [Chapter 1. The Overdue Estimate](2026-12-23-the-overdue-estimate.md).*

## Tangents and further reading

- **Proper scoring rules.** How the score shapes honest reporting — see [Scoring probabilistic forecasts: The importance of being proper,](https://doi.org/10.1175/waf966.1) and [Strictly proper scoring rules, prediction, and estimation,](https://doi.org/10.21236/ada459827).
- **Superforecasting and crowds.** Whether aggregate judgment beats the expert — see [Superforecasting: The Art and Science of Prediction](https://doi.org/10.5860/choice.196400) and [Distilling the wisdom of crowds: Prediction markets vs. prediction polls,](https://doi.org/10.1287/mnsc.2015.2374).
- **Machine forecasters.** The 2024-2026 benchmark wave and its pitfalls — see [Pitfalls in evaluating language model forecasters,](https://arxiv.org/abs/2506.00723) and [The Signal and the Noise](https://openlibrary.org/works/OL16700318W).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
