# Appendix — The Average That Was Not There: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 92. The Average That Was Not There](2026-12-23-the-average-that-was-not-there.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** A mean is a single number standing in front of a whole distribution, and the summary can tell a story that no member of the population lives. The dream's 2.3 children and faceless statistician are the everyday failure of descriptive statistics done without a plot. This appendix covers distributions, spread, inference, Simpson's paradox and visualization, with references for a deep dive.

---

## 1. The constrained introduction: the distribution is the data

**Descriptive statistics begins with the distribution.** The mean is a coordinate (the center of mass); the median is the typical value; the mode is the peak; the variance and standard deviation measure spread; the quartiles and IQR measure spread robustly; and the histogram, box plot, empirical CDF and density plot reveal the shape. A summary that reports only a mean is a report on a location with no claim about the population: the mean of a right-skewed distribution can exceed the vast majority of its members, and "the average family has 2.3 children" is a statement about a ratio, not about a family. The order statistics, the tails and the outliers carry the information the mean discards.

**Inference is what the sample says about the population.** The standard error of the mean is $s/\sqrt n$; the central limit theorem makes the mean approximately normal for moderate $n$ and finite variance, but heavy tails break it. Confidence intervals, hypothesis tests, effect sizes and power must be reported together (the American Statistical Association's 2016 statement on p-values is the policy marker: no single threshold, report the interval and the effect). The bootstrap and permutation methods require fewer assumptions and are standard practice in modern applied statistics. Failure modes: the multiple-comparisons problem, p-hacking, and the garden of forking paths — the remedies are pre-registration, correction (Bonferroni, Benjamini-Hochberg) and honest reporting.

**Pooling is where the paradox lives.** Simpson's paradox occurs when an association in the pooled data reverses within every subgroup, because the subgroups differ in size and in the distribution of the confounder; the kidney-stone and admissions examples are the classic. The remedy is stratification and modelling, not the choice of a favourite aggregate. Related traps: the ecological fallacy (group averages inferring individual behavior), regression to the mean (extreme measurements regress without any intervention), and the base-rate confusion in moderation/extremes. Plot the subgroups and fit the model with the covariates.

**Visualization and modern practice.** Tufte's data-ink ratio and the misleading-chart tradition (Huff's *How to Lie with Statistics*; Cairo's *The Truthful Art*; Cleveland's graphical perception work) make the visual ethics of the summary explicit: bar charts of means with no uncertainty, truncated axes and dual axes mislead. The modern recommendations: show the data points (strip/raincloud plots), show intervals, label units and n, and use the correct chart for the distribution and the relationship. The references here are the textbooks (Wheelan's *Naked Statistics* for the readable tour, Freedman/Pisani/Purves for the serious course, Efron & Tibshirani for the bootstrap) plus the visualization classics.

---

## 2. Worked numbers

- **Mean vs median:** incomes 20, 22, 25, 27, 1000 (thousands) → mean 218.8, median 25; the mean describes nobody, the median describes most.
- **Standard error:** $s=10$, $n=100$ → SE = 1; 95% CI ≈ ±1.96; $n=400$ → SE = 0.5, CI ≈ ±0.98 — quadrupling the sample halves the interval.
- **Simpson's paradox:** mild cases A 18/20 (90%) vs B 80/100 (80%); severe cases A 1/80 (1.25%) vs B 1/100 (1%); overall A 19/100 (19%) vs B 81/200 (40.5%) — A wins each subgroup and loses the pooled table because the groups differ in size.

---

## 3. Annotated bibliography

### A. Statistics fundamentals

- **David Freedman, Robert Pisani & Roger Purves, *Statistics* (4th ed., W. W. Norton, 2007).** The classic conceptual introduction: distributions, scatter plots, correlation, regression and the traps — the best book for thinking about the mean.
- **Charles Wheelan, *Naked Statistics: Stripping the Dread from the Data* (Norton, 2013).** A readable tour of descriptive stats, inference and the ways numbers mislead.
- **Bradley Efron & Robert J. Tibshirani, *An Introduction to the Bootstrap* (Chapman & Hall, 1993).** The bootstrap and its confidence intervals; the modern resampling tool.
- **Larry Wasserman, *All of Statistics: A Concise Course in Statistical Inference* (Springer, 2004).** The rigorous compact reference for distributions, estimation and testing.
- **American Statistical Association, "ASA Statement on Statistical Significance and P-Values" (2016).** The six principles on p-values and the reporting of uncertainty; the policy reference for inference practice.

### B. Paradoxes, causality and misinterpretation

- **Edward H. Simpson, "The interpretation of interaction in contingency tables," *Journal of the Royal Statistical Society, Series B* 13(2) (1951), 238–241.** The original paradox; the numbers and the warning.
- **Richard A. Berk / the confounding and ecological inference literature (e.g., King, *A Solution to the Ecological Inference Problem*, Princeton, 1997).** Group-to-individual inference and its limits.
- **Judea Pearl, *Causality: Models, Reasoning, and Inference* (2nd ed., Cambridge, 2009).** Correlation vs. causation, confounders and the do-calculus; the modern formal treatment.
- **Daniel Kahneman & Amos Tversky, "Judgment under uncertainty" (1974) and the base-rate literature.** The psychology of averages, representatives and the neglect of spread.
- **Andrew Gelman & John Carlin, "Beyond power calculations: Assessing type S (sign) and type M (magnitude) errors," *Perspectives on Psychological Science* (2014).** The danger of small samples and noisy summaries; a modern complement.

### C. Visualization and communication

- **Edward R. Tufte, *The Visual Display of Quantitative Information* (2nd ed., Graphics Press, 2001).** Data-ink, integrity and the lie of the truncated axis; the classic.
- **Alberto Cairo, *The Truthful Art: Data, Charts, and Maps for Communication* (New Riders, 2016).** The modern guide to honest and effective charts.
- **Dona M. Wong, *The Wall Street Journal Guide to Information Graphics* (Norton, 2010).** The practical rules for bars, lines, scales and labels.
- **William S. Cleveland, *Visualizing Data* (Hobart Press, 1993) / *The Elements of Graphing Data*.** Graphical perception and the empirical basis for chart design.

### D. Where to look next

- **Freedman, Pisani & Purves** — the mean, the spread and the traps.
- **Simpson (1951)** — the paradox at the source.
- **Tufte and Cairo** — honest charts.
- **Efron & Tibshirani** — the bootstrap.

---

## 4. A short reading path

**Day 1:** Freedman/Pisani/Purves chapters on distributions and the mean; plot one real dataset and compare its mean and median.
**Day 2:** Simpson (1951) and a real subgroup dataset; find a pooled-vs-stratified reversal and explain it.
**Day 3:** Standard errors, intervals and the ASA statement; compute and report an interval for a real mean.
**Day 4:** Tufte/Cairo; redraw a misleading chart honestly with points, intervals and units.

---

## 5. Verification note

Citations, standards and data points checked on 2026-12-23. Worked numbers are illustrative. A mean is a coordinate; the distribution is the country.

*Back to [Chapter 92. The Average That Was Not There](2026-12-23-the-average-that-was-not-there.md).*
