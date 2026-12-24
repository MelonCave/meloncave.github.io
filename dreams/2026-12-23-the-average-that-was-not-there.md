# Chapter 92. The Average That Was Not There

Pull up a chair, and take a slow breath with me before we start. Pick different ones to work on, but work on at least one breathwork exercise every day — it is more important to understand your body and what your body is telling you as you breathe than it is to understand any engineering or science mumbo-jumbo. So pick something like the 4-7-8 exercise: inhale as deeply and quickly as you can for four counts, hold for a full seven counts or maybe longer, then exhale as slowly as you can for eight counts. You should try others like four-square box breathing, and you will want to pick the one that suits you best — but the important thing about dreaming is that you should be working on your breathing habits during your waking state, so that you are not in as much of an oxygen-deprived state when you are sleeping. Sweeter dreams — probably the ones you cannot remember — depend upon healthy breathing habits, and you will not develop good habits without an element of careful practice and self-coaching that comes from being very familiar with the repetitions. So know your breath FIRST, before you get excited about other factoids, because your nice mood lighting and music over a comfortable chair make every idiotic carbon copy of an old bad idea look like the patentable idea of a genius — that is how tards fool themselves. So NO coffee for these dream narratives — just oxygen for the brain.

Before the dream, a word about where dreams come from. The mind keeps the unfinished question and works it after hours — and what I had left unresolved was a mean that described nobody: a town where every family had 2.3 children and I met one of them. It mattered because the distribution is the data and the mean is a coordinate; a report that quotes the average without the spread has said almost nothing about anyone.

And then, right there next to my guns, with a statistics book and a pencil on my knee, I must have drifted off.

In the dream, I was in a town square where every family had 2.3 children. I met one of the children.

The child was a fraction. He stood on the courthouse steps with his hand out and his body was 0.3 of a boy.

The town's statistic was a person in a suit with a clipboard. The clipboard said AVERAGE across the top and the person in the suit had no face under the hat.

The courthouse had a bell curve painted on the door. The bell curve was a bell and the bell was a doorbell and nobody answered.

I asked the statistic where the average was. He said, "Between the families."

I woke up with a snort, my water untouched, the statistics book open to the mean and a pencil mark under the 2.3.

I sat there for a long minute with the one question the dream left behind: what does an average tell you about anyone?

You see, the real demon in our line of work isn't the arithmetic, and it isn't the average. The demon is the fractional child — the mean mistaken for a member, the summary mistaken for the people, the average income or average family or average temperature that nobody actually is. You can quote a hundred means, but if the distribution is not plotted, if the outliers are not named, if the subgroups are pooled into a Simpson's paradox, then the average is not a description. It's a costume with a clipboard.

That's the fountainhead of everything we do: the distribution is the data and the mean is a coordinate. If you want to know what is true, plot the distribution before quoting the mean, show the spread, and check the subgroups.

Now, do not flip past the appendix. **The appendix is the point of this whole exercise**, the serious engineering and scientific core the dream was only the door to. It comes in two parts. **Part One**, below, is the field math — six tools from statistics. **Part Two** is the full companion file with the expansive introduction and the fully annotated bibliography. It is linked at the end of Part One.

---

## Appendix — Part One: The Field Math of Distributions

Here is the hardware behind the story. When you are trying to tell a distribution from a summary, these are the tools that keep you honest.

### 1. Mean, Median, Mode and Spread

The sample mean $\bar x=\frac{1}{n}\sum x_i$ is sensitive to outliers; the median is the middle value and is robust; the mode is the most frequent. Report a measure of spread with the center: standard deviation $s=\sqrt{\frac{1}{n-1}\sum(x_i-\bar x)^2}$, interquartile range (IQR, the 25th to 75th percentile), and the min/max. A mean without a spread is a point without an error bar.

### 2. The Shape of the Distribution

Skewness (asymmetry) and kurtosis (tail weight) describe the shape; a histogram or density plot is the first look. Many real quantities are right-skewed (income, city sizes, file sizes) and log-normal or power-law rather than normal; the mean of a right-skewed distribution sits above the typical value and the "average" person is a fiction. For heavy-tailed data, the sample mean may not converge and the median is the better summary.

### 3. The Law of Large Numbers and the Standard Error

The sample mean's standard error is $s/\sqrt n$; the 95% confidence interval is approximately $\bar x\pm1.96\,s/\sqrt n$ (or the t-interval with $n-1$ df for small $n$). The margin of error scales as $1/\sqrt n$: quadrupling the sample halves the interval. A reported mean without $n$ and the interval is not evidence; the "margin of error" in a poll is the CI for a proportion ($\pm1.96\sqrt{p(1-p)/n}$).

### 4. Simpson's Paradox and Pooled Subgroups

A trend in pooled data can reverse in every subgroup (or vice versa) when the groups differ in size and composition: Simpson's paradox. The classic admissions and treatment examples are the warning; the fix is to stratify, model the subgroup effect (e.g., regression with group covariates) and plot the subgroups. Pooling without checking the strata is the most common way a true statistic tells a false story.

### 5. Correlation, Regression and the Ecological Fallacy

Correlation $r$ measures linear association, not causation; regression with a single predictor is $y=\beta_0+\beta_1x+\epsilon$, and the inference requires the assumptions (linearity, independence, constant variance, normality of residuals). The ecological fallacy infers individual behavior from group averages; the regression-to-the-mean effect makes extreme groups look like they improved without any intervention. Plot the scatter before the fit.

### 6. The Bootstrap and Modern Summary

For a quantity without a closed-form interval, the bootstrap resamples the data with replacement to estimate the sampling distribution ($\hat\theta^{*(b)}$), giving percentile or BCa confidence intervals. Report the distribution (a raincloud or box-and-strip plot), the effect size, the interval and the sample size; a bar chart of means with no error bars is the dream's clipboard in graphical form.

---

## Part Two — The Main Appendix

The tools above are the card. The real appendix is a separate file: the constrained introduction to descriptive statistics, distributions, Simpson's paradox, inference and visualization, plus the fully annotated bibliography with links and notes.

👉 **[Open the full appendix and annotated bibliography →](2026-12-23-the-average-that-was-not-there-appendix.md)**
