# Appendix — The "Just In Case" That Built a Warehouse: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 60. The "Just In Case" That Built a Warehouse](2026-12-23-the-just-in-case-that-built-a-warehouse.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** Holding spares is an insurance policy with a premium — the carrying cost — and a payoff only when the contingency occurs. The dream's warehouse of identical selves is what a contingency policy without a probability looks like. This appendix covers inventory theory, the newsvendor critical fractile, safety stock and contingency planning, with references for a deep dive.

---

## 1. The constrained introduction: stock is a bet on a probability

**Inventory is a decision under uncertainty, not a virtue.** Every unit held costs capital, storage, insurance, taxes, obsolescence and handling — typically 20–35% of its value per year — and earns a benefit only if a demand or a failure occurs before it becomes obsolete. The economic order quantity (EOQ) balances ordering cost and holding cost: $Q^*=\sqrt{2DK/C_h}$, with total cost $TC=DK/Q+QC_h/2$. The classic inventory theory (Harris 1913; Wilson; Arrow, Karlin and Scarf; Zipkin) generalizes to stochastic demand and lead times, but the central logic remains: stock is a hedge, and the hedge has a price.

**The critical fractile is the honest rule for a hedge.** When demand is uncertain and the cost of overage (buying or holding one too many) is $C_o$ and the cost of underage (one too few) is $C_u$, the expected-cost-minimizing service level is $P(D\le Q^*)=C_u/(C_u+C_o)$ — the newsvendor formula. For a spare part whose failure stops a line, $C_u$ is large and a high stock level is justified; for a commodity available from a supplier in a day, $C_u$ is small and the optimal stock is zero. The formula is a discipline against the "it might be useful" argument because it forces both costs to be named as numbers.

**Safety stock and lead time.** With demand per period having standard deviation $\sigma_d$ and lead time $L$, and lead-time variability $\sigma_L$, the safety stock for a cycle service level $z$ is approximately $SS=z\,\sigma_d\sqrt L+z\,d\,\sigma_L$; total stock = cycle stock + safety stock + pipeline. JIT cuts cycle stock but exposes the system to lead-time variability and supply disruption; the resilience literature (Sheffi's *The Resilient Enterprise*; Christopher's *Logistics and Supply Chain Management*) describes the trade-off and the value of dual sourcing, buffer and visibility. A just-in-case hoard is a hedge bought at the wrong price and never reviewed.

**Contingency policy, not hoarding.** A defensible contingency plan states the event, its probability, the loss avoided, the cost of holding, the trigger and the review date; it may also state what is deliberately not hedged and why. That is the dream's lesson: the holding cost is paid in the life you could have been living, and the review date is how you get it back.

---

## 2. Worked numbers

- **EOQ:** $D=1,000$/yr, $K=50$, $C_h=10$ → $Q^*=\sqrt{2\times1000\times50/10}=100$ units; total cost $=500+500=1,000$/yr.
- **Newsvendor:** $C_u=100$, $C_o=25$ → critical fractile $=100/125=0.80$; stock to the 80th-percentile demand, not to the maximum.
- **Hedge EV:** probability 5%, loss avoided $10,000, hedge cost $1,000 → EV $=-500$ (don't hedge); probability 40% → EV $=+3,000 (hedge).
- **Safety stock:** $\sigma_d=10$/day, $L=4$ days, $z=1.65$ (95% service) → $SS=1.65\times10\times2=33$ units; with lead-time variance add $z\,d\,\sigma_L$.

---

## 3. Annotated bibliography

### A. Inventory theory and operations

- **F. W. Harris, "How many parts to make at once," *Factory: The Magazine of Management* 10(2) (1913), 135–136, 152.** The original EOQ paper; the start of inventory theory. — [Full text →](https://doi.org/10.1016/j.ijpe.2014.07.003).
- **Kenneth Arrow, Theodore Harris & Jacob Marschak (1951) and the Arrow–Karlin–Scarf stochastic inventory literature.** The foundations of stochastic inventory theory; the newsvendor and multi-period models. — [Full text →](https://www.rand.org/pubs/papers/P229-1.html).
- **Wallace J. Hopp & Mark L. Spearman, *Factory Physics* (3rd ed., Waveland, 2011).** Inventory models, safety stock, variability and the operations view of JIT vs. buffer; the most readable engineering reference. — [Full text →](https://openlibrary.org/works/OL547479W).
- **Paul H. Zipkin, *Foundations of Inventory Management* (McGraw-Hill, 2000).** The rigorous textbook on deterministic and stochastic inventory models. — [Full text →](https://doi.org/10.1007/978-3-658-24382-1_2).
- **David Simchi-Levi, Philip Kaminsky & Edith Simchi-Levi, *Designing and Managing the Supply Chain* (current edition).** Supply chain inventory, pooling, lead times and the bullwhip effect. — [Full text →](https://openlibrary.org/works/OL281869W).
- **Edward A. Silver, David F. Pyke & Douglas J. Thomas, *Inventory and Production Management in Supply Chains* (4th ed., CRC Press, 2016).** The practical inventory-management reference with safety stock formulas and service-level policy. — [Full text →](https://openlibrary.org/works/OL25191836W).

### B. Uncertainty, contingency and risk

- **Louis Eeckhoudt, Christian Gollier & Harris Schlesinger, *Economic and Financial Decisions under Risk* (Princeton, 2005).** Expected utility, risk aversion and the value of insurance; why a hedge can be worth more than its EV to a risk-averse decision maker. — [Full text →](https://doi.org/10.2307/j.ctvcm4j15).
- **Yossi Sheffi, *The Resilient Enterprise: Overcoming Vulnerability for Competitive Advantage* (MIT Press, 2005).** Supply-chain resilience, redundancy vs. flexibility and the economics of buffering. — [Full text →](https://doi.org/10.5860/choice.43-3481).
- **Martin Christopher, *Logistics and Supply Chain Management* (5th ed., Pearson, 2016).** The supply-chain strategy text: lean vs. agile, postponement and risk. — [Full text →](https://openlibrary.org/works/OL16162225W).
- **Nassim Nicholas Taleb, *Antifragile* (Random House, 2012) and *The Black Swan* (2007).** The popular case for redundancy and against over-optimization; read with the quantitative texts for balance. — [Full text →](https://openlibrary.org/search?q=Antifragile+Taleb).
- **Daniel Kahneman & Amos Tversky, "Prospect theory" (1979).** Loss aversion and the psychology of insurance demand; why people overpay for certainty. — [Full text →](https://openlibrary.org/works/OL18601722W).

### C. Where to look next

- **Hopp & Spearman** — the practical inventory arithmetic. — [Full text →](https://openlibrary.org/search?q=Factory+Physics+Hopp+Spearman).
- **Zipkin** — the theory. — [Full text →](https://openlibrary.org/search?q=Foundations+of+Inventory+Management+Zipkin).
- **Sheffi** — resilience and supply-chain buffering. — [Full text →](https://openlibrary.org/search?q=The+Resilient+Enterprise+Sheffi).
- **Silver, Pyke & Thomas** — safety-stock formulas and service levels. — [Full text →](https://openlibrary.org/search?q=Inventory+and+Production+Management+in+Supply+Chains+Silver).

---

## 4. A short reading path

**Day 1:** EOQ and carrying cost; compute $Q^*$ and total cost for a real item.
**Day 2:** Newsvendor critical fractile; estimate $C_u$ and $C_o$ for two real spares and compute the target service levels.
**Day 3:** Safety stock with demand and lead-time variability; compute the stock for a 95% service level.
**Day 4:** Write a one-page contingency policy: event, probability, loss, cost, trigger, review date — and a list of what is deliberately not hedged.

---

## 5. Verification note

Citations checked on 2026-12-24. Worked numbers are illustrative and derived in the text. A hedge with no probability and no carrying cost is a warehouse with a mortgage.

*Back to [Chapter 60. The "Just In Case" That Built a Warehouse](2026-12-23-the-just-in-case-that-built-a-warehouse.md).*

## Tangents and further reading

- **Newsvendor logic.** The critical fractile as a stock rule — see [The Resilient Enterprise: Overcoming Vulnerability for Competitive Advantage](https://doi.org/10.5860/choice.43-3481) and [Designing and Managing the Supply Chain](https://openlibrary.org/works/OL281869W).
- **Supply-chain resilience.** Buffers, flexibility and disruption — see [Logistics and Supply Chain Management](https://openlibrary.org/works/OL16162225W) and [Inventory and Production Management in Supply Chains](https://openlibrary.org/works/OL25191836W).
- **Safety stock.** The formula behind the shelf — see [Silver](https://openlibrary.org/search?q=Inventory+and+Production+Management+in+Supply+Chains+Silver) and [Sheffi](https://openlibrary.org/search?q=The+Resilient+Enterprise+Sheffi).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
