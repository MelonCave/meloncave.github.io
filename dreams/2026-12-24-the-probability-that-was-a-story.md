# Chapter 100. The Probability That Was a Story

Pull up a chair, and take a slow breath with me before we start. Pick different ones to work on, but work on at least one breathwork exercise every day — it is more important to understand your body and what your body is telling you as you breathe than it is to understand any engineering or science mumbo-jumbo. Take the 4-7-8 exercise if you like: inhale as deeply and quickly as you can for four counts, hold for a full seven counts or maybe longer, then exhale as slowly as you can for eight counts; try four-square box breathing too and pick the one that suits you best. The important thing about dreaming is that you should be working on your breathing habits during your waking state, so that you are not in as much of an oxygen-deprived state when you are sleeping. Sweeter dreams — probably the ones you cannot remember — depend upon healthy breathing habits, and you will not develop good habits without careful practice and self-coaching that comes from being very familiar with the repetitions. So know your breath FIRST, before you get excited about other factoids, because your nice mood lighting and music over a comfortable chair make every idiotic carbon copy of an old bad idea look like the patentable idea of a genius — that is how tards fool themselves. So NO coffee for these dream narratives — just oxygen for the brain.

Before the dream, a word about where dreams come from. The mind keeps the unfinished causal question and turns it after hours — and what I had left unresolved was a probability assigned by narrative instead of data. It mattered because a plausible story is not a likelihood: the probability that things happened because of a named cause is a claim about a counterfactual, and a counterfactual requires a model.

And then, right there next to my guns, with a probability text and a pencil on my knee, I must have drifted off.

In the dream, I was back in the seminar room of the old building, the one with the green board and the long table. The professor wrote a single line on the board: the rooster crowed and the sun rose.

He asked for the probability that the rooster caused the sunrise. The class laughed.

He wrote a second line: the factory opened and the town's income rose. He asked for the probability that the factory caused the income rise. The class did not laugh.

He wrote a third line: the medicine was taken and the patient recovered. He asked what the counterfactual was. The room was silent.

The board filled with arrows and the arrows all pointed one way. The arrows said CAUSE and the arrows had no controls.

I asked how we would know what would have happened without the cause. The professor said, "That is the only question."

I woke up with a snort, my water untouched, the real notebook open on the table and a diagram of arrows on the page.

I sat there for a long minute with the one question the dream left behind: what would have happened without the cause?

You see, the real demon in our line of work isn't the rooster, and it isn't the factory. The demon is the story told as a probability. You can fit a hundred regressions, but if the counterfactual is not defined, if the confounders are not controlled, if the arrows are drawn without a model, then the probability is not causal. It's a narrative with a standard error.

That's the fountainhead of everything we do: a causal probability is a claim about a counterfactual, so the counterfactual must be modeled. If you want a cause instead of a story, draw the causal graph, define the intervention and the counterfactual, adjust for the confounders or randomize, and report the effect with its interval.

Now, do not flip past the appendix. **The appendix is the point of this whole exercise**, the serious engineering and scientific core the dream was only the door to. It comes in two parts. **Part One**, below, is the field math — 6 tools that keep you honest. **Part Two** is the full companion file: an expansive introduction to the subject and a fully annotated, hyperlinked bibliography with tangents. It is linked at the end of Part One.

---

## Appendix — Part One: The Field Math of Causality

Here is the hardware behind the story. When you are trying to tell a cause from a story with a standard error, these are the tools that keep you honest.

### 1. The Counterfactual and Potential Outcomes

For unit $i$, the potential outcomes are $Y_i(1)$ under treatment and $Y_i(0)$ under control; the causal effect is $\tau_i=Y_i(1)-Y_i(0)$. We never observe both for the same unit — the fundamental problem of causal inference — so we compare groups whose outcomes would have been the same absent treatment.

### 2. Randomization and the Difference in Means

In a randomized experiment, treatment assignment is independent of potential outcomes, so the difference in mean outcomes between treated and control is an unbiased estimate of the average treatment effect: $\hat\tau=\bar Y_1-\bar Y_0$. Randomization balances confounders in expectation; with imperfect compliance, use the intent-to-treat or instrumental variables.

### 3. Confounding and Adjustment: the Backdoor Criterion

A confounder is a common cause of treatment and outcome; the backdoor criterion says adjust for a set of variables that blocks all backdoor paths from treatment to outcome (and does not open collider paths). In observational data, $\hat\tau$ from regression or matching on the adjustment set; naive comparison is biased when confounders exist.

### 4. Causal Graphs and d-Separation

A directed acyclic graph (DAG) encodes assumptions about causes; d-separation tells you which conditional independences the graph implies and which paths are open. Conditioning on a collider (a common effect) opens a spurious path; conditioning on a mediator removes part of the effect; the graph makes these choices explicit.

### 5. Do-Calculus and the Intervention

The intervention $do(X=x)$ replaces the equation for $X$ with a constant; the do-calculus gives the rules for expressing $P(Y\mid do(X))$ in terms of observational distributions. When the causal effect is identifiable, the adjustment formula $P(Y\mid do(X))= \sum_z P(Y\mid X,Z=z)P(Z=z)$ applies; when it is not, the problem is not solvable from observational data alone.

### 6. Identification, Instruments and Natural Experiments

When randomization is impossible, natural experiments (instrumental variables, regression discontinuity, difference-in-differences, synthetic control) identify the effect under assumptions: an instrument affects the outcome only through treatment; RD compares near a threshold; DiD requires parallel trends. The assumptions are the whole claim; state and test them.

---

## Part Two — The Main Appendix

The tools above are the card. The real appendix is a separate file: the constrained introduction, worked numbers, the fully annotated bibliography and the tangents with their own links.

👉 **[Open the full appendix and annotated bibliography →](2026-12-24-the-probability-that-was-a-story-appendix.md)**
