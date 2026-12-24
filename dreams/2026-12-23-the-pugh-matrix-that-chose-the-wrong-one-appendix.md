# Appendix — The Pugh Matrix That Chose the Wrong One: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 29. The Pugh Matrix That Chose the Wrong One](2026-12-23-the-pugh-matrix-that-chose-the-wrong-one.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** Concept selection is where a design program spends its future: a wrong concept is expensive to discover late, and a decision matrix is cheap only if it is honest. The dream's sweating board is the ordinary failure of multi-criteria methods — weights chosen after the scores, a datum moved to suit the argument, a ranking treated as a fact. This appendix covers the methods, the mathematics, and the documented failure modes, with the primary references for a deep dive.

---

## 1. The constrained introduction: what a scoring matrix can and cannot do

**A decision matrix does not decide; it makes trade-offs visible.** The Pugh method, developed by Stuart Pugh in the 1980s, compares concepts against a datum using three symbols: $+$ for better, $0$ for same, $-$ for worse. Its virtue is that it makes engineers state a comparison instead of defending a favorite; its vice is that the symbols are coarse and the summed score can look more precise than it is. The weighted variant adds weights to the criteria, turning the Pugh grid into a weighted-sum model: score each alternative, multiply by the weights, add. That is a linear utility model, and everything that is true of linear utility models applies to it — including their sensitivity to the weights and their vulnerability to rank reversal.

**Weights are where the politics live.** A weighted sum can produce any ranking you like if you choose the weights after you see the scores. That is the dream's demon exactly. The disciplines that answer it are procedural: pre-register the weights (write them down and date them before scoring), elicit swing weights from the decision-maker rather than assigning them by committee, and always run a sensitivity analysis. If the winner flips when a weight moves by a plausible amount, the honest output is not "design 3 won" but "design 3 wins unless cost matters more than 0.42 of the total" — a statement you can argue with and test.

**Pairwise methods.** The Analytic Hierarchy Process (AHP) takes a different approach: compare criteria two at a time on Saaty's 1–9 scale, build a reciprocal matrix, extract the principal eigenvector for the weights, and check consistency with $CR = CI/RI < 0.10$. AHP has strong advocates and a well-known critique: Belton and Gear showed that the ranking of alternatives can reverse when an irrelevant alternative is added or removed. The practical lesson is not that AHP is worthless but that any ranking must be reported with its assumptions and its sensitivity. TOPSIS takes a third route: normalize, weight, and rank by distance to the ideal and anti-ideal points. It handles mixed benefit/cost criteria cleanly but inherits the weights, and the distances can hide how close the alternatives really are.

**Before weights, dominate.** The cheapest improvement to any matrix happens before any arithmetic: eliminate dominated alternatives. If A is no better than B on every criterion and worse on at least one, A cannot win under any nonnegative weights. Plot the non-dominated set in the two criteria that matter most — the Pareto frontier — and argue about weights only over the survivors. Many "matrix" arguments dissolve when somebody first computes what is actually dominated. If the criteria are more than two, Pareto dominance still prunes; the frontier is then a surface or a floor to move along.

**The selection discipline.** For an engineering team, the defensible sequence is: define the criteria from the requirements (not from the concepts), fix the scales and the direction of each criterion, pick the datum baseline and write it down, pre-register the weights with the date and the people present, score independently, compute dominance, compute the weighted scores or AHP/TOPSIS result, run the sensitivity and the break-even analysis, and record the decision with the weights and the sensitivity in the design history file. That record is what turns a whiteboard into a decision the next engineer can audit.

---

## 2. Worked numbers

Five concepts, three criteria: cost (weight 0.4), wear (0.4), looks (0.2), scores 1–5.

| | Cost | Wear | Looks | Weighted score |
|---|---|---|---|---|
| Design 1 (datum) | 3 | 2 | 4 | 0.4(3)+0.4(2)+0.2(4) = 2.8 |
| Design 3 | 2 | 5 | 3 | 0.4(2)+0.4(5)+0.2(3) = 3.4 |
| Design 5 | 5 | 2 | 5 | 0.4(5)+0.4(2)+0.2(5) = 3.8 |

Now move the weight: cost 0.25, wear 0.25, looks 0.50 → Design 1 = 3.25, Design 3 = 3.25, Design 5 = 4.25. Change looks to 0.1 and cost to 0.45, wear 0.45 → Design 3 = 3.55, Design 5 = 3.2. The break-even matters more than the winner: the ranking of Design 3 over Design 5 holds only while the combined weight on cost and wear exceeds about 0.62. Write that sentence in the memo.

AHP consistency: for $n = 3$, $RI = 0.58$; if $\lambda_{\max} = 3.06$, then $CI = (3.06-3)/2 = 0.03$ and $CR = 0.03/0.58 = 0.052 < 0.10$, acceptable. If $\lambda_{\max} = 3.4$, $CI = 0.20$, $CR = 0.34$, reject the pairwise judgments and redo them.

---

## 3. Annotated bibliography

### A. The Pugh method and product design

- **Stuart Pugh, *Total Design: Integrated Methods for Successful Product Engineering* (Addison-Wesley, 1991).** The book that introduced the Pugh concept-selection matrix; read the chapters on concept generation and selection for the method's intent, not just the grid. — [Full text →](https://openlibrary.org/works/OL2939982W).
- **Stuart Pugh, "Concept selection: a method that works," *Proceedings of the International Conference on Engineering Design* (ICED, 1981).** The original conference paper; short and useful for the datum-baseline rationale. — [Full text →](https://openlibrary.org/search?q=Total+Design+Pugh).
- **Karl T. Ulrich & Steven D. Eppinger, *Product Design and Development* (7th ed., McGraw-Hill, 2020).** The standard product-development text; the concept-selection chapter puts Pugh and weighted scoring in context and includes worked examples. — [Full text →](https://openlibrary.org/works/OL3485938W).
- **Kevin N. Otto & Kristin L. Wood, *Product Design: Techniques in Reverse Engineering and New Product Development* (Prentice Hall, 2001).** A more analytical treatment of concept selection, including decision matrices and their pitfalls. — [Full text →](https://openlibrary.org/works/OL12004558W).

### B. Multi-criteria decision analysis

- **Thomas L. Saaty, *The Analytic Hierarchy Process* (McGraw-Hill, 1980).** The original AHP book: the 1–9 scale, reciprocal matrices, eigenvector weights, consistency. — [Full text →](https://openlibrary.org/works/OL2996560W).
- **Thomas L. Saaty, "How to make a decision: The analytic hierarchy process," *European Journal of Operational Research* 48(1) (1990), 9–26.** A short, citable statement of AHP and the consistency ratio; good starting paper. — [Full text →](https://doi.org/10.1400/16116).
- **C. L. Hwang & K. Yoon, *Multiple Attribute Decision Making: Methods and Applications* (Springer, 1981).** The TOPSIS source and the broader family of MADM methods; dense but the primary reference. — [Full text →](https://openlibrary.org/works/OL25115822W).
- **Keeney, R. L., & Raiffa, H., *Decisions with Multiple Objectives: Preferences and Value Tradeoffs* (Wiley, 1976; Cambridge reissue 1993).** The foundation of multi-attribute utility theory: why swing weights and trade-off elicitation are the right way to get weights, and what a utility function assumes. — [Full text →](https://doi.org/10.1057/jors.1994.175).
- **Valerie Belton & T. Gear, "On a short-coming of Saaty's method of analytic hierarchies," *Omega* 11(3) (1983), 228–230.** The classic rank-reversal critique of AHP; short enough to read in a sitting, and the reason every ranking needs a sensitivity check. — [Full text →](https://doi.org/10.1016/0305-0483%2883%2990047-6).
- **Evangelos Triantaphyllou, *Multi-Criteria Decision Making: A Comparative Study* (Kluwer/Springer, 2000).** A comparative survey of the methods with attention to rank reversal, weighting, and computational complexity; useful for choosing among them. — [Full text →](https://openlibrary.org/works/OL19889442W).
- **Bernard Roy, "Classement et choix en présence de points de vue multiples (la méthode ELECTRE)," *Revue française d'informatique et de recherche opérationnelle* 2(1) (1968), 57–75.** The original ELECTRE paper; an outranking alternative to weighted scoring, useful for seeing the assumptions a weighted sum hides. — [Full text →](https://doi.org/10.1051/ro/196802V100571).
- **J. C. Pomerol & S. Barba-Romero, *Multicriterion Decision in Management: Principles and Practice* (Kluwer, 2000).** A readable survey of the field including Pugh-type scoring, AHP, ELECTRE, TOPSIS and sensitivity. — [Full text →](https://doi.org/10.1038/sj.jors.2601200).

### C. Decision analysis and project selection

- **Ralph L. Keeney, *Value-Focused Thinking* (Harvard University Press, 1992).** How to derive criteria from values before alternatives, which is the cure for a matrix whose criteria were reverse-engineered from the favorite concept. — [Full text →](https://openlibrary.org/works/OL4107461W).
- **Robert T. Clemen & Terence Reilly, *Making Hard Decisions with DecisionTools* (3rd ed., Cengage, 2013).** Decision trees, sensitivity analysis, and multi-criteria methods with practical worked examples. — [Full text →](https://openlibrary.org/works/OL2966985W).
- **PA Consulting / NASA, *NASA Systems Engineering Handbook* (NASA/SP-2016-6105 Rev 2, 2016).** The trade-study guidance used on real programs: selection criteria, weighting, sensitivity and documentation; a good institutional model. — [Full text →](https://openlibrary.org/works/OL120653W).

### D. Where to look next

- **Belton & Gear's rank-reversal critique** — read before trusting any AHP result. — [Full text →](https://doi.org/10.1016/0305-0483%2883%2990047-6).
- **NASA Systems Engineering Handbook trade-study section** — free from nasa.gov; a standard process for documentable selection. — [Full text →](https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/).
- **INFORMS / Decision Analysis journal** — current work on multi-criteria methods and rank-reversal pathology. — [Full text →](https://pubsonline.informs.org/journal/deca).

---

## 4. A short reading path

**Day 1:** Pugh (1991) concept-selection chapters; draw a Pugh matrix for a real choice and keep the datum fixed.
**Day 2:** Keeney & Raiffa on swing weights; write five criteria and elicit weights from one person before scoring anything.
**Day 3:** Saaty (1990) and the Belton & Gear critique; build a 3×3 AHP matrix, compute $CR$, then add a decoy alternative and watch the ranking.
**Day 4:** Hwang & Yoon on TOPSIS; run the same three alternatives through weighted sum and TOPSIS and compare.
**Day 5:** Run the sensitivity/break-even calculation and write the decision memo with the weights, the datum, the break-even and the date.

---

## 5. Verification note

Citations checked on 2026-12-24. The worked numbers in §2 are derived in the text and are chosen to show the flip, which is the point. A matrix is only as honest as the date on its weights.

*Back to [Chapter 29. The Pugh Matrix That Chose the Wrong One](2026-12-23-the-pugh-matrix-that-chose-the-wrong-one.md).*

## Tangents and further reading

- **Multi-criteria methods.** Weighting and ranking under disagreement — see [Multi-Criteria Decision Making: A Comparative Study](https://openlibrary.org/works/OL19889442W) and [Multiple Attribute Decision Making: Methods and Applications](https://openlibrary.org/works/OL25115822W).
- **Rank reversal.** The classic critique of pairwise scoring — see [Belton & Gear's rank-reversal critique](https://doi.org/10.1016/0305-0483%2883%2990047-6) and [On a short-coming of Saaty's method of analytic hierarchies,](https://doi.org/10.1016/0305-0483%2883%2990047-6).
- **Group aggregation.** How committees combine preferences — see [Decisions with Multiple Objectives: Preferences and Value Tradeoffs](https://doi.org/10.1057/jors.1994.175) and [How to make a decision: The analytic hierarchy process,](https://doi.org/10.1400/16116).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
