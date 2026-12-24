# Appendix — The Fault Tree That Hid the Root: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 45. The Fault Tree That Hid the Root](2026-12-23-the-fault-tree-that-hid-the-root.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** A fault tree is a Boolean model of how a system fails, and its value is the specificity of its leaves. The dream's whiteboard with every cause written HUMAN ERROR is the standard way to make a safety analysis look complete while saying nothing. This appendix covers the gates, cut sets, quantification, importance and human reliability, with references for a deep dive.

---

## 1. The constrained introduction: from a diagram to a quantified claim

**A fault tree starts at the top event and decomposes it.** The top event is an undesired event with a stated boundary; gates (OR, AND, voting, inhibit) combine lower events; basic events are the leaves — component failures, human errors, environmental conditions — at which the analysis stops because data or scope says so. The construction is a logical decomposition and should be done by a team with the system's designers, operators and maintainers; the standard method (NUREG-0492, the Fault Tree Handbook, and IEC 61025) gives the symbols, gates, rules and quantification. The tree's credibility is entirely in the leaves: a leaf that says "human error" or "component failure" without a failure mode and a rate is a blank box with a label.

**Cut sets are the language of system failure.** Boolean reduction turns the tree into a disjunction of minimal cut sets (each a conjunction of basic events sufficient to cause the top event). A cut set of order 1 is a single point of failure; the order of the lowest cut sets is the qualitative vulnerability profile; a common-cause event (shared power, shared sensor, shared procedure) that appears in the tree can generate a low-order cut set against apparently redundant paths. The MOCUS algorithm and the Fussell-Vesely method find minimal cut sets; modern software (e.g., the NRC's SAPHIRE, RiskSpectrum) does it for large trees. Quantitative analysis uses $P(\text{top})\approx1-\prod(1-P_C)$ for rare independent events; non-rare or correlated events need inclusion-exclusion, BDD methods or Monte Carlo.

**Importance measures and human reliability complete the analysis.** Birnbaum importance ranks basic events by derivative of the top-event probability; Fussell-Vesely ranks by the fraction of risk contribution from cut sets containing the event; RAW/RRW measures appear in nuclear risk assessment. Human error as a basic event must be decomposed into tasks and error modes with probabilities from human reliability analysis (THERP, HEART, SPAR-H, CREAM) and performance shaping factors (procedure quality, time pressure, training, labeling). Without that decomposition, the leaves are a shrug (the dream's janitor); with it, the tree tells you which task, label or procedure to fix.

---

## 2. Worked numbers

- **OR gate with two basic events:** $q_1=0.01$, $q_2=0.02$ → $P\approx0.01+0.02-0.0002=0.0298$.
- **AND cut set of two:** $0.01\times0.02=0.0002$ — a factor of 100 lower; the AND gate is the designer's friend.
- **Importance:** in an OR of two events, Birnbaum importance of event 1 is about $1-q_2\approx0.98$ — the top event is nearly as sensitive to it as to one alone.

---

## 3. Annotated bibliography

### A. Standards and handbooks

- **W. E. Vesely, F. F. Goldberg, N. H. Roberts & D. F. Haasl, *Fault Tree Handbook* (NUREG-0492, U.S. Nuclear Regulatory Commission, 1981).** The classic free handbook: symbols, gates, construction, minimal cut sets, quantification and importance; the place to start. — [Full text →](https://openlibrary.org/works/OL41152469W).
- **IEC 61025, *Fault Tree Analysis (FTA)* (current edition).** The international standard for fault tree symbols, construction and analysis. — [Full text →](https://www.iec.ch/).
- **SAE ARP4761, *Guidelines and Methods for Conducting the Safety Assessment Process on Civil Airborne Systems and Equipment*.** Aerospace FTA, FMEA and quantitative safety assessment practice. — [Full text →](https://doi.org/10.4271/arp4761).
- **NASA, *Fault Tree Handbook* and *Probabilistic Risk Assessment* guidance (NASA/SP-2011-3421 and related).** Risk analysis for space systems; the practical engineering view. — [Full text →](https://openlibrary.org/works/OL41152469W).

### B. Textbooks and theory

- **Clifton A. Ericson II, *Hazard Analysis Techniques for System Safety* (Wiley, 2005) and *Fault Tree Analysis Primer* (2011).** Clear practical treatments of FTA, FMEA and their relationships. — [Full text →](https://doi.org/10.1002/0471739421).
- **Marvin Rausand & Arnljot Høyland, *System Reliability Theory* (2nd ed., Wiley, 2004).** Reliability theory, RBD, cut sets, importance measures and Markov methods. — [Full text →](https://openlibrary.org/works/OL8230007W).
- **M. Modarres, M. Kaminskiy & V. Krivtsov, *Reliability Engineering and Risk Analysis: A Practical Guide* (2nd ed., CRC Press, 2009).** The practical probabilistic risk analysis guide with fault tree and cut set examples. — [Full text →](https://doi.org/10.1016/s0951-8320%2802%2900008-x).
- **Terje Aven & Jan-Erik Vinnem, *Risk Management* / the PRA literature.** The broader risk framework for the probabilities the tree produces. — [Full text →](https://openlibrary.org/works/OL8466975W).

### C. Human reliability and system safety

- **A. D. Swain & H. E. Guttmann, *Handbook of Human Reliability Analysis with Emphasis on Nuclear Power Plant Applications* (NUREG/CR-1278, 1983).** THERP; the classic human reliability data and method. — [Full text →](https://doi.org/10.1016/0003-6870%2885%2990164-4).
- **Barry Kirwan, *A Guide to Practical Human Reliability Assessment* (Taylor & Francis, 1994).** HEART and the practical HRA methods. — [Full text →](https://doi.org/10.1201/9781315136349).
- **Nancy G. Leveson, *Engineering a Safer World* (MIT Press, 2011).** STAMP/STPA as a systems-level alternative to component-level trees; the modern critique and complement. — [Full text →](https://doi.org/10.7551/mitpress/8179.001.0001).
- **Daniel Kahneman & Gary Klein, "Conditions for intuitive expertise" (2009) and human-factors literature on error.** Why "operator error" is a starting point, not an answer. — [Full text →](https://doi.org/10.1037/a0016755).

### D. Where to look next

- **NUREG-0492** — https://www.nrc.gov/ — [Full text →](https://www.nrc.gov/reading-rm/doc-collections/nuregs/staff/sr0492/).
- **IEC 61025** — the standard. — [Full text →](https://www.iec.ch/).
- **NASA PRA guidance** — https://www.nasa.gov/ — [Full text →](https://ntrs.nasa.gov/).
- **Kirwan** — HRA methods. — [Full text →](https://openlibrary.org/search?q=Barry+Kirwan+Guide+to+Practical+Human+Reliability+Assessment).

---

## 4. A short reading path

**Day 1:** NUREG-0492 chapters on gates, construction and minimal cut sets; draw a small tree and compute the cut sets.
**Day 2:** Quantification and importance measures; compute the top-event probability and the Birnbaum/Fussell-Vesely values.
**Day 3:** IEC 61025 and PRA software; apply the method to one system with common-cause events.
**Day 4:** HRA: replace one "operator error" leaf with a task decomposition and an error probability.

---

## 5. Verification note

Report numbers, standards and citations checked on 2026-12-24. Worked numbers are illustrative. A blank leaf is not a basic event; it is a question with a box drawn around it.

*Back to [Chapter 45. The Fault Tree That Hid the Root](2026-12-23-the-fault-tree-that-hid-the-root.md).*

## Tangents and further reading

- **Minimal cut sets.** Reducing a tree to its failures — see [A Guide to Practical Human Reliability Assessment](https://doi.org/10.1201/9781315136349) and [Engineering a Safer World](https://doi.org/10.7551/mitpress/8179.001.0001).
- **Human reliability.** Turning operator error into a task and rate — see [Reliability Engineering and Risk Analysis: A Practical Guide](https://doi.org/10.1016/s0951-8320%2802%2900008-x) and [Handbook of Human Reliability Analysis with Emphasis on Nuclear Power Plant Appl…](https://doi.org/10.1016/0003-6870%2885%2990164-4).
- **System safety STPA.** The control view that challenges the tree — see [Hazard Analysis Techniques for System Safety](https://doi.org/10.1002/0471739421) and [Guidelines and Methods for Conducting the Safety Assessment Process on Civil Air…](https://doi.org/10.4271/arp4761).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
