# Chapter 44. The Bearing That Died at the Same Hour

Pull up a chair, and take a slow breath with me before we begin. Pick different exercises to work on, but do at least one breathwork exercise every day — it is more important to understand your body and what your body is telling you as you breathe than it is to understand any engineering or science mumbo-jumbo. Start with four-square box breathing if you like: four counts in, four held, four out, four held — or pick something like the 4-7-8 exercise: inhale as deeply and quickly as you can for four counts, hold for a full seven counts or maybe longer, then exhale as slowly as you can for eight counts. Try others and pick the one that suits you best — but the important thing about dreaming is that you should be working on your breathing habits during your waking state, so that you are not in as much of an oxygen-deprived state when you are sleeping. Sweeter dreams — probably the ones you cannot remember — depend upon healthy breathing habits, and you will not develop good habits without an element of careful practice and self-coaching that comes from being very familiar with the repetitions. So know your breath FIRST, before you get excited about other factoids, because your nice mood lighting and music over a comfortable chair make every idiotic carbon copy of an old bad idea look like the patentable idea of a genius — that is how tards fool themselves. So NO coffee for these dream narratives — just oxygen for the brain.

Before the dream, a word about where dreams come from. The mind keeps the unfinished case and works it after hours — the bearing that failed, the report that said everything was fine, the hour on the clock that does not make sense. What I had not settled was a row of identical bearings and a failure time that repeated. It mattered because a failure time is a distribution before it is a story, and the shape of the distribution is the name of the mechanism; if all of them die at the same hour, the question is not "why did this one fail" but "what repeated."

And then, right there next to my guns, with a worn bearing on the desk and the Weibull paper open on my knee, I must have drifted off.

In the dream, I was back on the night shift in the gear shop — the one with the long bench and the felt mat and the foreman's clipboard hanging on the wall. Seven identical bearings sat in a row on the felt mat, new and bright and oiled, each one tagged with a number.

The clock over the parts crib read 2:14. The first bearing seized. Then the second, then the third, and one by one the whole row seized at the same hour, 2:14 on the nose.

The machine beside them was running perfectly — smooth as a sewing machine — and the oil was clean and the load was nominal. The operator looked at me and said, "they always do."

I checked the log. Every entry said 2:14 a.m., different dates, same hour, and the numbers beside them were not years of wear but a single column of identical numbers.

I picked up the last bearing and it was warm, and it said its name was 2:14.

I woke up with a snort, my water untouched, the real bearing on the desk and the graph paper beside it still blank.

I sat there for a long minute with the one question the dream left behind: what repeats when nothing should?

You see, the real demon in our line of work isn't the bad bearing, and it isn't the load or the lubricant. The demon is the same hour — a shared cause hidden in one part, a failure-time distribution with its scatter squeezed to nothing, every clock in the building set by one man. You can replace a hundred bearings, but if you never fit the distribution, if you never ask whether the slope is infant mortality or wear-out or a common cause, then you are changing parts and calling it root cause.

That's the fountainhead of everything we do: the shape of the failure-time distribution names the mechanism. If you want a root cause instead of a rumor, fit the Weibull before the theory, plot the times, and look at the slope.

Now, do not flip past the appendix. **The appendix is the point of this whole exercise**, the serious engineering and scientific core the dream was only the door to. It comes in two parts. **Part One**, below, is the field math — eight tools from Weibull analysis and bearing life. **Part Two** is the full companion file: an expansive introduction to reliability distributions, bearing life and condition monitoring, with a fully annotated bibliography. It is linked at the end of Part One and it is the main event.

---

## Appendix — Part One: The Field Math of Failure Times

Here is the hardware behind the story. When you are trying to tell whether seven bearings dying at 2:14 is load, wear or a shared cause, these are the eight tools that keep you honest.

### 1. The Weibull Distribution

The two-parameter Weibull distribution is the workhorse of life data:

$$F(t)=1-\exp\!\left[-\left(\frac{t}{\eta}\right)^{\beta}\right],\qquad R(t)=\exp\!\left[-\left(\frac{t}{\eta}\right)^{\beta}\right]$$

Here $F(t)$ is the fraction failed by time $t$, $\eta$ the characteristic life (63.2% failed), and $\beta$ the shape parameter. The linearized form is the plot: $\ln\!\left[-\ln(1-F)\right] = \beta\ln t - \beta\ln\eta$, so a log-log plot of the empirical failure CDF against time gives a straight line of slope $\beta$.

### 2. Reading the Slope

$\beta < 1$ is infant mortality (decreasing hazard); $\beta = 1$ is a constant-hazard random failure (exponential); $\beta > 1$ is wear-out; and a very high $\beta$ — failures packed into a narrow time window — means a shared, clock-like cause rather than independent wear. The dream's 2:14 row has almost no scatter: plot it and ask whether the slope is a common cause, a duty cycle, or a maintenance schedule. The hazard function $h(t)=(\beta/\eta)(t/\eta)^{\beta-1}$ is the slope's meaning in rate terms.

### 3. Bearing Life: L10 = (C/P)^p

For rolling bearings, the basic rating life in millions of revolutions is $L_{10} = (C/P)^p$, where $C$ is the dynamic load rating, $P$ the equivalent dynamic bearing load, and $p = 3$ for ball bearings and $p = 10/3$ for roller bearings. ISO 281 adds the life modification factor $a_{\mathrm{ISO}}$ for lubrication and contamination: $L_{10m}=a_1 a_{\mathrm{ISO}} L_{10}$, with $a_1$ for reliability (for 95% reliability, $a_1 \approx 0.64$; for 90%, 1.0). L10 is the life at which 10% of a population has failed — a population statement, not a guarantee for the one bearing on the mat.

### 4. The Oil Film Ratio λ = h/σ

Elastohydrodynamic lubrication has a film thickness $h$ and a composite surface roughness $\sigma = \sqrt{\sigma_1^2+\sigma_2^2}$. The film ratio $\lambda = h/\sigma$ grades the regime: $\lambda \ge 3$ full-film separation, $1 \le \lambda < 3$ mixed, $\lambda < 1$ boundary. A bearing that runs dry or too hot changes $\lambda$ and the failure mode follows; the same hour on the clock can be a lube starvation that repeats on a shift schedule.

### 5. Weibull Plotting and the Median Rank

With small samples, the empirical CDF needs a median-rank position: $F_i \approx (i-0.3)/(n+0.4)$ (Benard's approximation), or the exact beta median. Plot $\ln\ln(1/(1-F_i))$ against $\ln t_i$, fit the line by least squares or maximum likelihood, and read $\beta$ from the slope and $\eta$ from the intercept. Seven points is a small sample: report confidence intervals (likelihood ratio or Fisher matrix) and do not over-read a slope.

### 6. Maximum Likelihood for Weibull

For complete data, the log-likelihood is $\ell(\beta,\eta)=n\ln\beta - n\beta\ln\eta + (\beta-1)\sum_i\ln t_i - \sum_i (t_i/\eta)^\beta$; right-censored data adds $R(t_c)$ terms for units still running. Solve numerically, and check the fit with a probability plot and an Anderson-Darling or Kolmogorov-Smirnov statistic. With seven bearings all failed, a two-parameter MLE will fit with wide uncertainty — which is itself the finding.

### 7. Hazard, Bathtub and the Competing Risks

The bathtub curve is three regimes added: infant mortality ($\beta<1$), random failures ($\beta=1$), wear-out ($\beta>1$). A mixed population can look like a single Weibull with a misleading slope; fit subpopulations or a mixture model when the physical story suggests two causes. For the 2:14 failures, list the candidate shared causes (shift change, lubrication interval, ambient temperature cycle, power quality, operator) and test each against the time record before concluding "bearing defect."

### 8. From Failure Times to Action: Condition Monitoring

Vibration and temperature condition monitoring (ISO 10816 / ISO 20816 vibration severity, envelope/demodulation for bearing defects, oil analysis) produce a trend line — health index versus time. The remaining useful life is a projection of that trend to a threshold; the modern literature (see the companion appendix) is full of data-driven RUL models, but the physics baseline is the L10 life, the film ratio and the defect frequencies (BPFO, BPFI, BSF, FTF). Trend the condition, then fit the distribution; the dream's clock is a feature, not a mystery.

---

## Part Two — The Main Appendix

The eight formulas above are the pocket card. The real appendix is a separate file: an expansive but constrained introduction to Weibull analysis, rolling-bearing life, lubrication and condition monitoring, followed by a **fully annotated bibliography** of the classic texts, standards and current arXiv/engineering literature, with links and notes.

👉 **[Open the full appendix and annotated bibliography →](2026-12-23-the-bearing-that-died-at-the-same-hour-appendix.md)**

Start there. Do not stop at the card.
