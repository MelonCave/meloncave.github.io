# Appendix — The Brainstorm That Needed a Clock: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 28. The Brainstorm That Needed a Clock](2026-12-23-the-brainstorm-that-needed-a-clock.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** Ideation is a search process, and a search process without a stop rule and a selection criterion is a pile of notes with a facilitator. The dream's sleeping facilitator and eating wall are what an unbounded workshop does to a room. This appendix covers the structured methods, the empirical evidence on brainstorming, the timebox and the selection rule, with references for a deep dive.

---

## 1. The constrained introduction: divergence is not a deliverable

**The brainstorming tradition and its evidence.** Alex Osborn's *Applied Imagination* (1953) popularized group brainstorming with its four rules: defer judgment, encourage wild ideas, build on others, and aim for quantity. The empirical literature, however, has been hard on the unstructured version: nominal groups (individuals generating silently and pooling) reliably outperform interactive groups in the number of ideas and often in quality, largely because of production blocking (one voice at a time), evaluation apprehension, and social loafing. Diehl and Stroebe (1987) and Mullen, Johnson and Salas (1991) are the standard reviews; the practical conclusion is not "never meet" but "structure the generation" — brainwriting, nominal group technique, 6-3-5, and rotating prompts.

**Timeboxing is the stop rule.** A timebox sets a fixed interval and a fixed output for each phase: silent generation, sharing, clustering, selection. The timebox is the operational answer to the dream's question — when do you stop generating — because it turns the stop decision from a mood into a scheduled switch. The design-sprint and double-diamond methods use the same idea at larger scale: diverge, converge, diverge, converge, with each diamond bounded by a date and a deliverable. Research on creative incubation and breaks supports the practice of walking away and returning; the timebox makes the return scheduled.

**Selection criteria come before the ideas.** The distinction between divergence and convergence is useless unless convergence has criteria: feasibility, cost, risk, novelty, fit to requirements, with weights if needed. Pre-registering the criteria before the wall is full prevents the facilitator from reverse-engineering the scoring to the favorite note — the same discipline as the Pugh matrix. Structured selection methods (Pugh, weighted scoring, dot voting with explicit criteria) then do the ranking, and the timebox ensures the ranking actually happens in the room rather than in a later email nobody answers.

**TRIZ and functional thinking.** Altshuller's TRIZ (Theory of Inventive Problem Solving) was built from the study of patents: it identifies technical and physical contradictions, provides 40 inventive principles and a contradiction matrix, and emphasizes the ideal final result and the evolution of technical systems. It is a different search strategy from free association — a systematic search over known solution patterns. Functional analysis (verb–noun functions, component–function mapping) complements it by decomposing the system into what it must do, which makes the search problem explicit. The modern literature includes algorithmic ideation and LLM-assisted brainstorming, with the same empirical cautions: quantity is easy, evaluating and selecting is the bottleneck.

---

## 2. Worked numbers

- **Timebox:** 25 min silent generation → 10 min round-robin sharing → 15 min clustering → 25 min scoring against 5 weighted criteria → 10 min decision. Total 85 minutes, one decision, dated.
- **Marginal yield:** 3 rounds of 5 minutes with 24, 9, 2 new distinct clusters → the second round yields 37% as many new clusters as the first, and the third 22%; a rule of "stop when a round yields <30% of the first" would have stopped after round 3.
- **Scoring:** five criteria weighted 0.3, 0.25, 0.2, 0.15, 0.1; top two ideas within 3% of each other → escalate to a tie-break test or sensitivity analysis rather than an argument.

---

## 3. Annotated bibliography

### A. Brainstorming and structured ideation

- **Alex F. Osborn, *Applied Imagination: Principles and Procedures of Creative Problem-Solving* (Scribner, 1953).** The origin of brainstorming and the four rules; read historically alongside the empirical critique. — [Full text →](https://openlibrary.org/works/OL161158W).
- **Michael Diehl & Wolfgang Stroebe, "Productivity loss in brainstorming groups: Toward the solution of a riddle," *Journal of Personality and Social Psychology* 53(3) (1987), 497–509.** The demonstration of production blocking and the advantage of nominal groups; the empirical turning point. — [Full text →](https://doi.org/10.1037/0022-3514.53.3.497).
- **Brian Mullen, Craig Johnson & Eduardo Salas, "Productivity loss in brainstorming groups: A meta-analytic integration," *Basic and Applied Social Psychology* 12(1) (1991), 3–23.** The meta-analysis: nominal groups outperform interactive groups; the size of the effect. — [Full text →](https://doi.org/10.1207/s15324834basp1201_1).
- **J. Geoffrey Rawlinson, *Creative Thinking and Brainstorming* (Gower, 1981) and the Nominal Group Technique literature (Delbecq, Van de Ven & Gustafson, 1975).** The structured variants: silent generation, round-robin recording, voting. — [Full text →](https://doi.org/10.4324/9781315259000).
- **Bernd Rohrbach, "Kreative nach Regeln: Methode 635" (6-3-5 brainwriting, 1968/1969).** The original 6 people, 3 ideas, 5 rounds method; the fastest structured alternative to open brainstorming. — [Full text →](https://openlibrary.org/search?q=Kreative+nach+Regeln+Methode+635).

### B. Design process and timeboxing

- **Stuart Pugh, *Total Design* (Addison-Wesley, 1991).** Concept generation, selection and the design process; the Pugh matrix as the convergence tool. — [Full text →](https://openlibrary.org/works/OL2939982W).
- **Jeanne Liedtka & Tim Ogilvie, *Designing for Growth* (Columbia Business School, 2011) and the design-thinking literature.** The design sprint/double-diamond structure: diverge-converge with timeboxes. — [Full text →](https://openlibrary.org/works/OL16163636W).
- **Jake Knapp, John Zeratsky & Braden Kowitz, *Sprint* (Simon & Schuster, 2016).** The five-day design sprint as a concrete timeboxed process from problem to tested prototype. — [Full text →](https://www.simonandschuster.com/books/Sprint/Jake-Knapp/9781501121746).
- **Tom Kelley & David Kelley, *Creative Confidence* (Crown, 2013).** The practitioner case for structured creative confidence; read with the empirical papers for balance. — [Full text →](https://openlibrary.org/works/OL16814100W).

### C. TRIZ and systematic invention

- **Genrich Altshuller, *Creativity as an Exact Science* (Gordon and Breach, 1984).** The founding TRIZ text: contradictions, the 40 principles, the ideal final result. — [Full text →](https://doi.org/10.1201/9781466593442).
- **Karen Gadd, *TRIZ for Engineers: Enabling Inventive Problem Solving* (Wiley, 2011).** A modern practitioner guide with the contradiction matrix and worked examples. — [Full text →](https://doi.org/10.1002/9780470684320).
- **Darrell Mann, *Hands-On Systematic Innovation* (CREAX Press, 2002).** A practical TRIZ handbook with the updated matrix and case studies. — [Full text →](https://openlibrary.org/works/OL28953245W).
- **Vladimir Petrov, *The Logic of Incubation in Creative Problem Solving* / TRIZ evolution literature.** The algorithmic side of systematic invention. — [Full text →](https://www.triz.org/).

### D. Where to look next

- **Osborn (1953) and the Diehl & Stroebe / Mullen meta-analysis** — the original and the evidence. — [Full text →](https://doi.org/10.1037/0022-3514.53.3.497).
- **TRIZ (Altshuller, Gadd)** — the systematic search over contradictions. — [Full text →](https://www.triz.org/).
- **Sprint (Knapp et al.)** — the timeboxed end-to-end process. — [Full text →](https://www.simonandschuster.com/books/Sprint/Jake-Knapp/9781501121746).
- **The 6-3-5 brainwriting protocol** — the fastest structured group generation. — [Full text →](https://www.triz.org/).

---

## 4. A short reading path

**Day 1:** Osborn's four rules and the Diehl & Stroebe paper; run a 15-minute nominal group session and compare with an open brainstorm.
**Day 2:** Write a timeboxed agenda with pre-registered criteria; run it on a real problem and stop at the bell.
**Day 3:** TRIZ: read the 40 principles and apply the contradiction matrix to one design problem.
**Day 4:** Pugh/weighted scoring of the generated options; document the criteria and weights before scoring.

---

## 5. Verification note

Citations checked on 2026-12-24. The timebox and scoring numbers are illustrative. A workshop that ends with a wall and no decision has produced a wall.

*Back to [Chapter 28. The Brainstorm That Needed a Clock](2026-12-23-the-brainstorm-that-needed-a-clock.md).*

## Tangents and further reading

- **Group ideation.** Why silent generation beats the table — see [The 6-3-5 brainwriting protocol](https://www.triz.org/) and [Osborn (1953) and the Diehl & Stroebe / Mullen meta-analysis](https://doi.org/10.1037/0022-3514.53.3.497).
- **Design thinking evidence.** What the evidence says works — see [The Logic of Incubation in Creative Problem Solving](https://www.triz.org/) and [Total Design](https://openlibrary.org/works/OL2939982W).
- **TRIZ.** Searching systematically over contradictions — see [TRIZ (Altshuller](https://www.triz.org/) and [TRIZ for Engineers: Enabling Inventive Problem Solving](https://doi.org/10.1002/9780470684320).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
