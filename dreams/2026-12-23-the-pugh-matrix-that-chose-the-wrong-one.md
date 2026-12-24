# Chapter 29. The Pugh Matrix That Chose the Wrong One

Pull up a chair, and take a slow breath with me before we start. Pick different ones to work on, but work on at least one breathwork exercise every day — it is more important to understand your body and what your body is telling you as you breathe than it is to understand any engineering or science mumbo-jumbo. So pick something like the 4-7-8 exercise: inhale as deeply and quickly as you can for four counts, hold for a full seven counts or maybe longer, then exhale as slowly as you can for eight counts. You should try others like four-square box breathing, and you will want to pick the one that suits you best — but the important thing about dreaming is that you should be working on your breathing habits during your waking state, so that you are not in as much of an oxygen-deprived state when you are sleeping. Sweeter dreams — probably the ones you cannot remember — depend upon healthy breathing habits, and you will not develop good habits without an element of careful practice and self-coaching that comes from being very familiar with the repetitions. So know your breath FIRST, before you get excited about other factoids, because your nice mood lighting and music over a comfortable chair make every idiotic carbon copy of an old bad idea look like the patentable idea of a genius — that is how tards fool themselves. So NO coffee for these dream narratives — just oxygen for the brain.

Before the dream, a word about where dreams come from. The mind takes what was left unresolved and keeps turning it after the lights go out — and the thing I had left unresolved was a decision matrix with five designs on the board and a weight column that had changed every time the answer got uncomfortable. It mattered because a ranking that can be made to say anything has not decided anything at all; the only thing a scoring matrix can do is make the trade-offs visible before the choice is made, and only if the weights are fixed before the scores.

And then, right there next to my guns, with a clipboard of old design-review notes on my knee and the radio hissing, I must have drifted off.

In the dream, I was back in the back room of the shop, the little design studio with the whiteboard that never quite erased. Five sketches of a boot lace were taped to the wall — five shoelace designs, all of them mine — and the Pugh matrix was drawn in blue marker across the board.

The column headings were the criteria: grip, wear, cost, ease of manufacture, looks. The rows were the five designs, and design 1 was the datum baseline, marked with zeros.

I scored the five designs and the numbers said design 3. Then I looked at the weight column and noticed I had written the weights in after the scores.

I moved the weight off cost and onto looks; the numbers said design 5. I moved it onto wear; the numbers said design 2. Every time I changed a weight the matrix changed its mind, and the marker began to drip.

The board started to sweat. The ink ran down the criteria columns and the little plus and minus signs slid off the board and pooled on the floor.

The numbering on the rows shifted while I watched: 1, 3, 5, 2, 4. Design 3 slid from the middle to the top and back again.

I asked the board which design was the right one. The board said the weights were not final yet.

I woke up with a snort, my water untouched, a marker in my fist and the real product notebook open to a blank matrix on the page.

I sat there for a long minute with the one question the dream left behind: what does a ranking mean when it can be made to say anything?

You see, the real demon in our line of work isn't a bad score, and it isn't the wrong design. The demon is the modifiable weight — choosing the weights after the scores, setting the baseline after the argument, letting the matrix be a mirror of the last man who spoke. You can score a hundred concepts, but if the weights and the datum were not fixed and dated before the first score was entered, then the ranking on the whiteboard isn't a decision. It's a negotiation with an audience.

That's the fountainhead of everything we do: set the weights and the datum before scoring, or the matrix is a mood with arithmetic. If you want a decision instead of a mood, you pre-register the weights, you write the baseline down, and you run the sensitivity before you circle the winner.

Now, do not flip past the appendix. **The appendix is the point of this whole exercise**, the serious engineering and scientific core the dream was only the door to. It comes in two parts. **Part One**, below, is the field math — eight tools for making a decision matrix mean what it says. **Part Two** is the full companion file: an expansive introduction to multi-criteria decision analysis, with a fully annotated bibliography. It is linked at the end of Part One and it is the main event.

---

## Appendix — Part One: The Field Math of Concept Selection

Here is the hardware behind the story. When you are trying to rank five designs without the ranking turning to soup, these are the eight tools that keep you honest.

### 1. The Pugh Matrix and the Datum Baseline

The Pugh concept-selection method scores each concept against a datum baseline — usually the current design or the simplest concept — using only $+$ (better), $0$ (same) and $-$ (worse) on each criterion. The datum row is all zeros by definition, and the weighted sum is

$$S_j = \sum_{i=1}^{n} w_i\, s_{ij}, \qquad s_{ij}\in\{-1,0,+1\}$$

The method is deliberately coarse: it forces comparison and surfaces disagreements, but it is not a measurement. The rule from the dream is the rule of the method: pick the datum before scoring and do not move it.

### 2. Weighted Sum with Normalized Weights

When the criteria are not equal, give each a weight $w_i \ge 0$ with $\sum_i w_i = 1$. The weighted score is $S_j = \sum_i w_i x_{ij}$ for scores on a common scale (1–5 or 1–10). Normalize explicitly and keep the weight vector in the memo. If the weights are "about equal" and nobody writes them down, the matrix will do whatever the meeting wants.

### 3. Sensitivity Analysis and the Tornado Chart

If a ranking flips when a weight moves by a plausible amount, the ranking is not robust. Vary each weight over its realistic range and plot the effect on each design's score — a tornado chart — and find the break-even weight where two designs tie. That break-even number is the useful output: "design 3 beats design 1 unless cost weight exceeds 0.42" is a decision; "design 3 wins" is a screenshot.

### 4. Swing Weights

Swing weighting elicits the weight from the decision-maker by asking which improvement matters most, not by assigning numbers in the abstract. You define the worst and best levels on each criterion, imagine moving from the worst to the best on one criterion at a time, and assign 100 points to the biggest swing; all other swings get a fraction of 100. It is slower than a guess and much harder to reverse-engineer afterward.

### 5. AHP and the Consistency Ratio

The Analytic Hierarchy Process pairs criteria two at a time on Saaty's 1–9 scale ("1 = equal, 3 = moderate, 5 = strong, 7 = very strong, 9 = extreme"), builds a reciprocal matrix, and extracts the principal eigenvector as the weights. Check consistency with

$$CI = \frac{\lambda_{\max}-n}{n-1}, \qquad CR=\frac{CI}{RI}<0.10$$

where $RI$ is the random-index value for $n$ criteria. A consistency ratio above 0.10 means the pairwise judgments contradict each other; fix the judgments, not the calculator.

### 6. TOPSIS and Distance-Based Ranking

TOPSIS ranks alternatives by distance from the ideal point and the anti-ideal point: normalize each criterion, weight it, take the vector of best values and the vector of worst values, and score

$$C_j = \frac{D_j^{-}}{D_j^{+}+D_j^{-}}$$

where $D_j^{+}$ is the weighted Euclidean distance to the ideal and $D_j^{-}$ to the anti-ideal. It handles mixed benefit/cost criteria cleanly and makes the ideal explicit; it does not fix bad weights, only a better arithmetic arrangement of them.

### 7. Dominance and the Pareto Frontier

Before any weighting, eliminate the dominated alternatives: if design A is no better than design B on any criterion and worse on at least one, A is out and no weight can save it. Plot the non-dominated set in the two criteria that matter most — the Pareto frontier — and only then argue about weights over the survivors. Many matrix fights disappear when someone first computes what is actually dominated.

### 8. Iso-Utility Lines and Rank Reversal

For two criteria, draw iso-utility lines whose slope is the ratio of the two weights; the design that touches the highest line wins. Then check rank reversal: adding or removing an alternative, or changing a scale, can flip the ranking of the untouched designs — a known pathology of weighted-sum and AHP methods (Belton and Gear's critique of AHP is the classic). A ranking that reverses when an irrelevant alternative is added is not a law of nature; it is a property of the model, and the model should be reported with its sensitivity.

---

## Part Two — The Main Appendix

The eight formulas above are the pocket card. The real appendix is a separate file: an expansive but constrained introduction to multi-criteria decision analysis — Pugh matrices, weighted sums, AHP, TOPSIS, dominance, sensitivity — followed by a **fully annotated bibliography** of the primary books and papers, with links and notes.

👉 **[Open the full appendix and annotated bibliography →](2026-12-23-the-pugh-matrix-that-chose-the-wrong-one-appendix.md)**

Start there. Do not stop at the card.
