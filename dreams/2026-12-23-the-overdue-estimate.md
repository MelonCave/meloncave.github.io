# Chapter 1. The Overdue Estimate

Pull up a chair, and take a slow breath with me before we start. Pick different ones to work on, but work on at least one breathwork exercise every day — it is more important to understand your body and what your body is telling you as you breathe than it is to understand any engineering or science mumbo-jumbo. So pick something like the 4-7-8 exercise: inhale as deeply and quickly as you can for four counts, hold for a full seven counts or maybe longer, then exhale as slowly as you can for eight counts. You should try others like four-square box breathing, and you will want to pick the one that suits you best — but the important thing about dreaming is that you should be working on your breathing habits during your waking state, so that you are not in as much of an oxygen-deprived state when you are sleeping. Sweeter dreams — probably the ones you cannot remember — depend upon healthy breathing habits, and you will not develop good habits without an element of careful practice and self-coaching that comes from being very familiar with the repetitions. So know your breath FIRST, before you get excited about other factoids, because your nice mood lighting and music over a comfortable chair make every idiotic carbon copy of an old bad idea look like the patentable idea of a genius — that is how tards fool themselves. So NO coffee for these dream narratives — just oxygen for the brain.

Before the dream, a word about where dreams come from — not the whole science of it, just the part a tired man can hold on to. Nobody has ever caught a dream at the source, but every account agrees on the raw material: the mind borrows from the day, takes what was left unfinished, and keeps working the case after hours. A dream is not a message from nowhere; it is the subconscious trying to make sense of something it could not close while the lights were on. The thing you did not settle is the thing that follows you down the stairs. What I had not settled was an estimate — overdue, one page, a number in the middle and a stamp at the bottom and no source line anywhere — and I had been turning it over for a week. It mattered because a man makes these calls all day: whether the part will hold, whether the market will move, whether the man will call back, and each one gets a number and a confidence and a decision hanging off it. The ones with a confidence level and no source are the ones that cost.

And then, right there next to my guns, looking over some old used books from my library, I must have drifted off.

In the dream, I was back in the Ph.D. program giving a seminar one afternoon to a mostly empty room, except for Dr. Faden, standing in front of the chalkboard and not really planning to use chalk in a stale, humid classroom in East Hall. In front of me was a long table and one chair, and a candidate I was supposed to be showing around was sitting up front in a clean white shirt and a tie too neatly knotted, sliding a folder across the table toward me.

The folder held one page. The page was blank except for a single line at the bottom, stamped in bold black ink: HIGH CONFIDENCE.

I asked for the source line. Dr. Faden smiled and said, "Look at the back!" The back was blank.

I asked for the base rate. He said it was already factored in. There were no numbers on the page.

I looked at the clock on the wall. It had one hand, and the hand pointed to a single word: OVERDUE.

Every time I looked at the source tab, the tab was empty and the page was blank. Every time I looked away at the clock, the page filled itself in — tidy columns, little arrows, a confident summary — and Dr. Faden nodded as if we had agreed on something. I asked the candidate his name. He said we were all very confident. The stack of folders grew taller while we talked, each one a single page, each one stamped at the bottom.

The cycle timer on the wall chimed, Dr. Faden closed the folder, and the printer beside him chattered to life and spat out one clean sheet stamped at the bottom in bold black ink: PASSED.

I woke up with a snort, my water untouched on the desk and the screen blinking in the dark with one line: AWAITING SOURCE.

I sat there for a long minute, staring at the real stack of estimates beside the keyboard, unable to shake the one question the dream left behind: whose confidence is it when the source line is gone?

You see, the real demon in our line of work isn't the blank page, and it isn't the missing number. The demon is the confident folder — a conclusion dressed in a clean shirt, the ego laundering an unexamined prior into a verdict. You can write a hundred estimates, but if the source line is blank, if the base rate was never named, if the prior was never dragged into the light and made to testify, then that HIGH CONFIDENCE stamp at the bottom of the report isn't analysis. It's a mood.

That's the fountainhead of everything we do: confidence without a source is a mood. If you want facts instead of moods, you don't trust a clean shirt and a neat tie — you write the source line first, you name the base rate, you date the estimate, and you score the number against what actually happened.

Now, before you flip past it — do not flip past it. The appendix is not the back matter you skip on the way to the footnotes. **The appendix is the point of this whole exercise**, the serious engineering and scientific core the dream was only the door to. A compelling story gets you into the room; the appendix is the library inside it, and the library is where a reader can spend radically more time than the story ever cost. So the appendix comes in two parts. **Part One**, below, is the field math — the eight tools that keep a man from fooling himself when the lights go out. **Part Two** is the real thing, a full independent file: the expansive introduction to the topic plus the fully annotated bibliography, current arXiv included, for the reader who wants to go deep. It is linked at the end of Part One and it is the main event.

---

## Appendix — Part One: The Field Math of Overdue Estimates

Here is the hardware behind the story. When you are trying to turn one page of confidence into one defensible number, these are the eight tools that keep you from fooling yourself.

### 1. Bayes in Odds Form

A prior and a piece of evidence become a posterior in one multiplication once you stop talking about probabilities and start talking about odds.

$$\text{posterior odds} = \text{prior odds} \times \text{likelihood ratio}$$

$$\frac{P(H\mid E)}{P(\neg H\mid E)}=\frac{P(H)}{P(\neg H)}\cdot\frac{P(E\mid H)}{P(E\mid \neg H)}$$

The likelihood ratio is how much more likely the evidence is under the hypothesis than under its denial. When the ratio is $1$, the evidence told you nothing and the prior stands. When the source line is gone, the ratio is missing and the folder is just the prior wearing a tie.

### 2. Likelihood Ratios and the Log-Odds Ledger

Odds multiply, so log-odds add. That little trick turns a stack of evidence into a running balance a man can keep in a notebook.

$$\operatorname{logit}(p)=\ln\!\left(\frac{p}{1-p}\right)$$

$$\operatorname{logit}(p_{\text{post}})=\operatorname{logit}(p_{\text{prior}})+\ln(\mathrm{LR})$$

The Kass and Raftery bands read $1$–$3$ barely worth a sentence, $3$–$20$ positive, $20$–$150$ strong, above $150$ very strong (Jeffreys' older scale puts "decisive" above $100$) — which is the reason a single anonymous tip should not move the ledger past a few points. Write the source, write the LR, write the new balance.

### 3. Base-Rate Arithmetic and Natural Frequencies

Most confident folders are base-rate neglect wearing a suit. The formula below is the whole argument, and the numbers are sobering.

$$P(H\mid E)=\frac{P(E\mid H)\,P(H)}{P(E\mid H)\,P(H)+P(E\mid \neg H)\,P(\neg H)}$$

Take a condition that is true in 1 of 1,000 cases, a test that catches 99% of them, and a false alarm rate of 5%. Then $P(H\mid E)=0.99\times0.001\,/\,(0.0099+0.05\times0.999)\approx 1.9\%$ — the "positive" is wrong 98 times in 100. Before you trust a stamp, ask what the base rate of that kind of event is, and say it out loud in natural frequencies.

### 4. The ODNI Probability Yardstick (ICD 203)

Words are bands, and the bands are written down. The US Intelligence Community lexicons from ICD 203, Analytic Standards (2015, amended 2022):

| Range | Term | Alternate |
|---|---|---|
| 01–05% | almost no chance | remote |
| 05–20% | very unlikely | highly improbable |
| 20–45% | unlikely | improbable (improbably) |
| 45–55% | roughly even chance | roughly even odds |
| 55–80% | likely | probable (probably) |
| 80–95% | very likely | highly probable |
| 95–99% | almost certain(ly) | nearly certain |

Two rules from the directive: do not mix terms from different rows, and **never put a confidence level and a likelihood term in the same sentence.** "High confidence" is about the quality of the evidence and the soundness of the reasoning; "very likely" is about the event. The UK's PHIA probability yardstick runs seven slightly different bands (remote $>0$–$\approx5\%$; highly unlikely $\approx10$–$20\%$; unlikely $\approx25$–$35\%$; realistic possibility $\approx40$–$<50\%$; likely or probable $\approx55$–$75\%$; highly likely $\approx80$–$90\%$; almost certain $\approx95$–$<100\%$), with deliberate gaps so the language never fakes precision it does not have.

### 5. Calibration and the Reliability Diagram

A forecaster is calibrated when the events he calls 70% happen 70% of the time. You test that with a reliability diagram and you score it with Expected Calibration Error across $K$ bins:

$$\mathrm{ECE}=\sum_{k=1}^{K}\frac{n_k}{N}\left|\,\operatorname{acc}(B_k)-\operatorname{conf}(B_k)\,\right|$$

Here $n_k$ is the number of forecasts in bin $k$, $\operatorname{conf}(B_k)$ their mean forecast, and $\operatorname{acc}(B_k)$ the observed frequency of the outcome. The sharper diagnostic is the logistic recalibration fit $\operatorname{logit}(o)=a+b\,\operatorname{logit}(f)$: perfect calibration is $a=0$, $b=1$; $b<1$ is overconfidence, and $a\ne0$ is a systematic bias. A confidence stamp with no out-of-sample sample behind it is a reliability diagram with no dots on it.

### 6. The Brier Score and Its Three-Way Decomposition

The proper score for a probability is squared error on the outcome. It rewards honesty and punishes both kinds of lying.

$$B=\frac{1}{N}\sum_{i=1}^{N}\left(f_i-o_i\right)^2$$

Guessing $0.5$ on everything scores $0.25$; perfect clairvoyance scores $0$; a lower number is a better forecast, and the score is strictly proper — you cannot game it by shading your probability. The Murphy decomposition splits the whole thing into three terms: $B=\text{uncertainty}-\text{resolution}+\text{reliability}$, where uncertainty is $\bar{o}(1-\bar{o})$, resolution is how far your bins' observed frequencies move from the base rate, and reliability is the squared gap between bins' forecasts and their observed frequencies. In ForecastBench (2025), the median superforecaster scored $0.096$ on the 200-question human subset, the public $0.121$, and the top model with crowd access $0.122$ — the gap is a number, not a story.

### 7. Aggregating Many Estimates Without Double Counting

Average probabilities do not average their arguments. In log-odds space, a crowd of independent forecasts combines as the mean of their logits, and the result is usually less extreme than the evidence deserves — so you extremize it with a power $\alpha>1$:

$$\bar p=\frac{1}{1+\exp\!\left(-\frac{1}{n}\sum_{i=1}^{n}\operatorname{logit}(p_i)\right)},\qquad p^{*}=\frac{\bar p^{\alpha}}{\bar p^{\alpha}+(1-\bar p)^{\alpha}}$$

The simple logit aggregation model (Satopää et al., 2014) is the workhorse; the extremizing case is argued in Baron et al. (2014). The missing clause is independence: two analysts reading one source are one analyst, and the formula will happily double-count a shared prior until the folder looks certain.

### 8. Small Samples and the Overdue Line: Wilson and the Rule of Three

A record of $n$ trials with zero bad outcomes does not prove zero risk. At 95% confidence, the upper bound on the true failure rate is roughly

$$p_{\text{upper}}\approx\frac{3}{n}\quad (n\ge30)$$

and the Wilson score interval is the honest general-purpose treatment for a proportion:

$$\frac{\hat p+\frac{z^2}{2n}\pm z\sqrt{\frac{\hat p(1-\hat p)}{n}+\frac{z^2}{4n^2}}}{1+\frac{z^2}{n}}$$

If you test 60 samples with no failures, you can say with 95% confidence that the true rate is no worse than about 5%; to claim 99% reliability with zero failures you need roughly $n=300$. For a count with no denominator, the Laplace succession rule $(k+1)/(n+2)$ pulls an overconfident zero back toward the prior. An overdue estimate is what happens when a man skips this step and stamps the folder anyway.

---

## Part Two — The Main Appendix

The eight formulas above are the pocket card. The real appendix is a separate file and it is where the reading starts: an expansive but constrained introduction to the whole subject — Bayesian estimation, scoring rules, the psychology of calibration, forecasting tournaments, aggregation, and the 2024–2026 arXiv frontier on machine forecasters — followed by a **fully annotated bibliography** of the primary papers, standards and books, with links, numbers and notes on what each one is good for.

👉 **[Open the full appendix and annotated bibliography →](2026-12-23-the-overdue-estimate-appendix.md)**

Start there. Do not stop at the card.
