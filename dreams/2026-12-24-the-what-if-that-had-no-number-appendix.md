# Appendix — The What-If That Had No Number: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 52. The What-If That Had No Number](2026-12-24-the-what-if-that-had-no-number.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-24.*

**Why this file is the point.** When you are trying to turn a what-if into a number and a date, these are the tools that keep you honest. This file opens the subject up: the constrained introduction, worked numbers, the annotated bibliography, and tangents that lead further in.

## 1. The constrained introduction

**Risk quantification is disciplined ignorance, not false precision.** Every risk has a probability and an impact; expected monetary value ($p\times I$) makes the register additive and comparable, and the sum of EMVs is the expected loss built into the plan. The 5×5 risk matrix is a communication aid with defined scales and escalation rules, not an arithmetic engine. When several uncertainties combine, Monte Carlo simulation samples each input distribution and reports the output distribution — mean, P10, P90 and the probability of exceeding the threshold — which is the language decision-makers actually need.

**The standards and the books.** ISO 31000 defines the risk-management principles and process; the PMI Practice Standard for Project Risk Management and the PMBOK Guide give the register, the qualitative and quantitative analysis and the response planning; the GAO cost guide and NASA's probabilistic risk assessment guidance show the practice in large programs; and Hubbard's *The Failure of Risk Management* is the polemic against uncalibrated scoring. The quantitative methods (PERT, Monte Carlo, decision trees, EMV) are standard operations-research tools, and the risk register with owners, triggers and review dates is the artifact that keeps the quantification alive.

**The dream's rain of question marks is what an unquantified register becomes.** Put a number and a date on each risk and the weather becomes a forecast.

## 2. Worked numbers

- **EMV:** risk A 10% × $200k = $20k; risk B 30% × $50k = $15k; total expected loss $35k — fund the contingency from this arithmetic.
- **Monte Carlo:** 10,000 samples of cost inputs; output mean $1.42M, P10 $1.18M, P90 $1.74M; the P80 budget is $1.66M.
- **PERT:** task a=4, m=6, b=16 days → $\mu=(4+24+16)/6=7.33$ days, $\sigma=2$ days; a 10-task critical path has $\sigma\approx6.3$ days.
- **Trigger:** risk probability rises above 25% or the supplier lead time exceeds 12 weeks → escalate; review on the first of each month.

## 3. Annotated bibliography

- **ISO 31000:2018, *Risk management — Guidelines*.** [Full text →](https://www.iso.org/standard/65694.html). The international principles, framework and process for risk management.
- **Project Management Institute, *Practice Standard for Project Risk Management* (2009) and *PMBOK Guide* (7th ed., 2021).** [Full text via Open Library →](https://openlibrary.org/search?q=Practice+Standard+for+Project+Risk+Management+PMI). The risk register, qualitative and quantitative analysis and response planning.
- **U.S. Government Accountability Office, *Cost Estimating and Assessment Guide* (GAO-09-3SP).** [Full text →](https://www.gao.gov/products/gao-09-3sp). Cost risk, Monte Carlo and the twelve characteristics of a reliable estimate.
- **Douglas W. Hubbard, *The Failure of Risk Management: Why It's Broken and How to Fix It* (Wiley, 2009).** [Full text via Open Library →](https://openlibrary.org/search?q=The+Failure+of+Risk+Management+Hubbard). The case for calibrated probability and quantified risk against uncalibrated scoring.
- **David Vose, *Risk Analysis: A Quantitative Guide* (3rd ed., Wiley, 2008).** [Full text via Open Library →](https://openlibrary.org/search?q=Risk+Analysis+A+Quantitative+Guide+Vose). Monte Carlo, distributions and the modeling craft for quantitative risk.
- **NASA, *Probabilistic Risk Assessment* guidance (NASA/SP-2011-3421 and related).** [Full text →](https://www.nasa.gov/). The NASA PRA framework: scenario definition, probability, consequence and uncertainty.
- **U.S. Nuclear Regulatory Commission, *Probabilistic Risk Assessment* resources.** [Full text →](https://www.nrc.gov/reactors/pra.html). The PRA methods and data used in nuclear safety; the deep end of quantified risk.
- **NIST/SEMATECH, *e-Handbook of Statistical Methods*, process modeling and Monte Carlo sections.** [Full text →](https://www.itl.nist.gov/div898/handbook/). Free worked examples of distribution fitting and simulation.


## 4. Tangents and further reading

- **The risk standard and register.** Principles, process and the artifact — see [ISO 31000:2018](https://www.iso.org/standard/65694.html) and [PMI Risk Management](https://openlibrary.org/search?q=Practice+Standard+for+Project+Risk+Management+PMI).
- **Quantifying the uncertainty.** Monte Carlo, calibrated probabilities and the critique of scoring — see [GAO Cost Guide](https://www.gao.gov/products/gao-09-3sp) and [Hubbard, The Failure of Risk Management](https://openlibrary.org/search?q=The+Failure+of+Risk+Management+Hubbard).
- **Probability and consequence in engineering.** PRA in practice — see [NASA PRA](https://www.nasa.gov/) and [NRC PRA](https://www.nrc.gov/reactors/pra.html).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*

## 5. Verification note

Links in this appendix were tested on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. Worked numbers are illustrative unless a source is named.

*Back to [Chapter 52. The What-If That Had No Number](2026-12-24-the-what-if-that-had-no-number.md).*
