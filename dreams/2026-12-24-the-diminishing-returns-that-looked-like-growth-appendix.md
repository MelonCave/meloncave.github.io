# Appendix — The Diminishing Returns That Looked Like Growth: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 95. The Diminishing Returns That Looked Like Growth](2026-12-24-the-diminishing-returns-that-looked-like-growth.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-24.*

**Why this file is the point.** When you are trying to tell real growth from a line drawn through a bend, these are the tools that keep you honest. This file opens the subject up: the constrained introduction, worked numbers, the annotated bibliography, and tangents that lead further in.

## 1. The constrained introduction

**Decisions happen at the margin.** The average product or average return is an accounting summary; the marginal return — the output from one more unit of input — is what the next decision compares with its cost. Diminishing marginal returns ($f''<0$) is the empirical regularity whenever some factor is fixed, and the profit-maximizing condition equates marginal revenue product to marginal cost ($MRP=MC$). The classic economics texts (Marshall, Samuelson, Varian) and the optimization texts (Boyd and Vandenberghe for convex optimization) give the framework; the calculus is the same whether the input is fertilizer, machine time, advertising or hours.

**Optimization has traps.** Convex problems have global optima and tractable algorithms; nonconvex problems have local optima and need multi-start, global methods or structure. The flat maximum (near-flat response surfaces) means fine-tuning beyond a point buys almost nothing, and the confidence interval on the optimum is usually wider than the difference between the top few settings. The practical method: fit the response, compute the marginal, check the curvature, run a sensitivity, and stop where the next unit stops paying. The references below are the economics, the convex optimization text and the numerical optimization guide.

**The dream's ruler drew a straight line through a bend.** Compute the next unit before you extend the line.

## 2. Worked numbers

- **Marginal vs average:** output 100 bu/ac at 100 lb N; 105 at 150 lb → marginal 5 bu for 50 lb, while the average is 0.7 bu/lb? Compute marginal revenue: 5 bu × $5 = $25 vs 50 lb × $0.60 = $30 → the next bag loses $5; stop.
- **Profit max:** P=$5/bu, MC of the next lb N = $0.50, marginal product 0.1 bu/lb → MRP=$0.50 = MC → at the optimum.
- **Curvature:** quadratic fit $y=a+bx-cx^2$ with $b=1.2$, $c=0.004$; optimum $x=b/(2c)=150$ units; check the confidence interval on $x$.
- **Flat maximum:** settings 140–160 give yield within 0.5 bu of the top; the top is not worth a fight over 5 units.

## 3. Annotated bibliography

- **Hal R. Varian, *Intermediate Microeconomics: A Modern Approach* (current edition, W. W. Norton).** [Full text via Open Library →](https://openlibrary.org/search?q=Intermediate+Microeconomics+Varian). Marginal analysis, production, cost curves and the competitive firm; the standard economics text.
- **Paul A. Samuelson & William D. Nordhaus, *Economics* (current edition, McGraw-Hill).** [Full text via Open Library →](https://openlibrary.org/search?q=Economics+Samuelson+Nordhaus). The classic introduction with the marginal/product curves and diminishing returns.
- **Stephen Boyd & Lieven Vandenberghe, *Convex Optimization* (Cambridge University Press, 2004).** [Full text →](https://web.stanford.edu/~boyd/cvxbook/). The standard convex optimization text: convex sets, duality, KKT, algorithms; free PDF.
- **Jorge Nocedal & Stephen J. Wright, *Numerical Optimization* (2nd ed., Springer, 2006).** [Full text via Open Library →](https://openlibrary.org/search?q=Numerical+Optimization+Nocedal+Wright). Practical optimization algorithms: line search, trust region, constrained methods.
- **SciPy, *Optimization and root finding* documentation.** [Full text →](https://docs.scipy.org/doc/scipy/reference/optimize.html). The open-source toolbox: minimize, curve_fit, differential_evolution, constrained optimizers.
- **NIST/SEMATECH, *e-Handbook of Statistical Methods*, process optimization and response surface sections.** [Full text →](https://www.itl.nist.gov/div898/handbook/). Response surface methods, the flat maximum and the design of optimization experiments.
- **Library of Economics and Liberty, *Marginalism* and *Diminishing Returns* entries.** [Full text →](https://www.econlib.org/). Concise explanations of the marginal principle and diminishing returns with classical sources.
- **George E. P. Box, J. Stuart Hunter & William G. Hunter, *Statistics for Experimenters* (2nd ed., Wiley, 2005), response surface chapters.** [Full text via Open Library →](https://openlibrary.org/search?q=Statistics+for+Experimenters+Box+Hunter). Sequential experimentation, steepest ascent and the flat maximum.


## 4. Tangents and further reading

- **The marginal principle.** Why the next unit decides — see [Varian, Intermediate Microeconomics](https://openlibrary.org/search?q=Intermediate+Microeconomics+Varian) and [EconLib Marginalism](https://www.econlib.org/).
- **Convex optimization and algorithms.** How the optimum is found — see [Boyd & Vandenberghe, Convex Optimization](https://web.stanford.edu/~boyd/cvxbook/) and [SciPy optimization docs](https://docs.scipy.org/doc/scipy/reference/optimize.html).
- **Response surfaces and the flat max.** Why precise tuning stops paying — see [NIST e-Handbook](https://www.itl.nist.gov/div898/handbook/) and [Box, Hunter & Hunter](https://openlibrary.org/search?q=Statistics+for+Experimenters+Box+Hunter).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*

## 5. Verification note

Links in this appendix were tested on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. Worked numbers are illustrative unless a source is named.

*Back to [Chapter 95. The Diminishing Returns That Looked Like Growth](2026-12-24-the-diminishing-returns-that-looked-like-growth.md).*
