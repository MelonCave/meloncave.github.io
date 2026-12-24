# Appendix — The Wargame That Was Too Fair: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 51. The Wargame That Was Too Fair](2026-12-23-the-wargame-that-was-too-fair.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** A wargame exists to find the ways your plan loses before the real adversary does. If the red team is polite, if both sides wear the same colour, the game has found nothing but your own assumptions. This appendix covers the wargame design types, red teaming, game theory and the military/intelligence doctrine, with references for a deep dive.

---

## 1. The constrained introduction: the adversary must want you to lose

**Wargaming is a method for exploring conflict and competition.** The modern professional tradition (Naval War College, the RAND Corporation, the U.S. Army's Training and Doctrine Command) distinguishes seminar games, matrix games, free-play games and computer-assisted simulations; the purpose ranges from education to concept development to operational planning. The design variables are the scenario, the players (blue, red, green, white control), the rules and adjudication, and the information available to each side. The classic RAND texts (e.g., *The Complete Wargames Handbook* lineage; Perla's *The Art of Wargaming*) describe the craft; the Naval War College's *Wargaming Handbook* and the UK's *Wargaming Handbook* (Development, Concepts and Doctrine Centre, 2017) are current official guides.

**Red teaming institutionalizes the adversary.** The U.S. Army's University of Foreign Military and Cultural Studies (UFMCS) publishes *The Red Team Handbook* — an accessible collection of techniques (devil's advocacy, alternative analysis, key assumptions check, what-if, red team planning). The UK MoD's *Red Teaming Guide* (2013) and the CIA's *Tradecraft Primer* (2009) describe similar structured techniques. The common principle: the red cell is given the adversary's objectives, capabilities and constraints, and it is rewarded for finding the ways the blue plan fails. If the red cell is rewarded for cooperation or if its victory condition is undefined, the exercise becomes a rehearsal.

**Game theory supplies the formal skeleton.** A finite two-player zero-sum game has a payoff matrix and a value (von Neumann and Morgenstern); minimax and mixed strategies describe the equilibrium. Most real wargames are not zero-sum or finite, but the payoff matrix is a thinking discipline: write down what each side gets from each combination, ask what the other side would do if it wanted you to lose, and look for the strategy that is robust to that. Schelling's *The Strategy of Conflict* and *Arms and Influence* are the classic strategic-thinking references; Axelrod's *The Evolution of Cooperation* covers repeated games and reciprocity.

**History and the practice.** The U.S. Navy's wargames between the world wars (the "Fleet Problems") are the canonical case of wargaming that tested doctrine and produced change; the Millennium Challenge 2002 exercise is the canonical case of a game whose red team was constrained and whose lessons were contested. The literature emphasizes the umpire/adjudication and the after-action review: the game produces a record, a set of findings, and dated changes to the plan. Without the record and the changes, it was a meeting with pieces.

---

## 2. Worked numbers

- **Payoff matrix (blue rows, red columns):** two blue plans, two red responses; entries are blue's outcome value. If the worst entry in row 1 is worse than the worst entry in row 2, minimax picks row 2; write the matrix to see the choice.
- **Red win condition:** blue plan assumptions list of 12; red cell attacks 4; if any one fails the mission, the plan has 4 single-point assumptions — convert each into a dated test.
- **Game design:** 4 hours, 3 moves, 2 red players, 1 white umpire, 8 blue players; outcome matrix 6 rows × 4 red actions; after-action findings 5, dated actions 3.

---

## 3. Annotated bibliography

### A. Wargaming doctrine and handbooks

- **U.S. Naval War College, *Wargaming Handbook* (current).** The naval service's guide to game design, facilitation, adjudication and analysis; free from the Naval War College. — [Full text →](https://usnwc.edu/Research-and-Wargaming/Wargaming).
- **UK Ministry of Defence, Development, Concepts and Doctrine Centre, *Wargaming Handbook* (2017).** A clear, short official guide: why wargame, how to design, the players and the analysis. — [Full text →](https://www.gov.uk/government/groups/development-concepts-and-doctrine-centre).
- **U.S. Army, *The Red Team Handbook* (University of Foreign Military and Cultural Studies, current).** The practical red-team techniques and the red-cell role; free online. — [Full text →](https://usacac.army.mil/organizations/cace/ufmcs).
- **UK Ministry of Defence, *Red Teaming Guide* (2013).** The institutional guide to red teaming in planning. — [Full text →](https://www.gov.uk/government/groups/development-concepts-and-doctrine-centre).
- **Peter P. Perla, *The Art of Wargaming* (Naval Institute Press, 1990).** The classic history and craft of wargaming; the reference for the design vocabulary. — [Full text →](https://openlibrary.org/works/OL4792470W).

### B. Game theory and strategy

- **John von Neumann & Oskar Morgenstern, *Theory of Games and Economic Behavior* (Princeton, 1944).** The founding text: zero-sum games, minimax, expected utility. — [Full text →](https://openlibrary.org/works/OL1204974W).
- **Thomas C. Schelling, *The Strategy of Conflict* (Harvard, 1960) and *Arms and Influence* (Yale, 1966).** The strategic-thinking classics: commitment, credibility, bargaining and the logic of conflict. — [Full text →](https://openlibrary.org/works/OL2259845W).
- **Robert Axelrod, *The Evolution of Cooperation* (Basic Books, 1984).** Repeated games, tit-for-tat and reciprocity; the bridge from game theory to strategy. — [Full text →](https://openlibrary.org/works/OL2620286W).
- **Avinash Dixit & Susan Skeath, *Games of Strategy* (current edition).** The accessible textbook: simultaneous and sequential games, mixed strategies, credible threats. — [Full text →](https://openlibrary.org/works/OL2979476W).

### C. Military and intelligence red teaming

- **Central Intelligence Agency, *A Tradecraft Primer: Structured Analytic Techniques for Improving Intelligence Analysis* (2009).** Key assumptions check, devil's advocacy, alternative analysis and indicators; free from CIA. — [Full text →](https://openlibrary.org/works/OL24799098W).
- **Heuer & Pherson, *Structured Analytic Techniques for Intelligence Analysis* (3rd ed., CQ Press, 2020).** The comprehensive toolkit for red-team and alternative analysis. — [Full text →](https://openlibrary.org/works/OL21076070W).
- **Micah Zenko, *Red Team: How to Succeed by Thinking Like the Enemy* (Basic Books, 2015).** The case for institutional red teams across government and business, with case studies including Millennium Challenge 2002. — [Full text →](https://doi.org/10.5860/choice.195322).
- **Peter Perla & the Naval War College *Wargaming* literature.** The craft and its history. — [Full text →](https://openlibrary.org/search?q=The+Art+of+Wargaming+Perla).

### D. Where to look next

- **Naval War College Wargaming Handbook** and the **UK DCDC Wargaming Handbook** — game design. — [Full text →](https://usnwc.edu/Research-and-Wargaming/Wargaming).
- **UFMCS Red Team Handbook** — the techniques. — [Full text →](https://archive.org/details/ufmcs-red-team-handbook-2012).
- **Schelling** — strategy. — [Full text →](https://openlibrary.org/search?q=The+Strategy+of+Conflict+Schelling).
- **Zenko** — the institutional case. — [Full text →](https://openlibrary.org/search?q=Red+Team+Micah+Zenko).

---

## 4. A short reading path

**Day 1:** Perla and the UK Wargaming Handbook on design and adjudication; sketch a one-hour game.
**Day 2:** The UFMCS Red Team Handbook; write the red win condition and the red resource limits for a real plan.
**Day 3:** Payoff matrix and minimax; build a small matrix and find the robust row.
**Day 4:** Run a tabletop with a real red cell and an umpire; produce the after-action findings and dated changes.

---

## 5. Verification note

Handbooks, standards and citations checked on 2026-12-24. Worked numbers are illustrative. A game where both sides want the same thing has one player and a mirror.

*Back to [Chapter 51. The Wargame That Was Too Fair](2026-12-23-the-wargame-that-was-too-fair.md).*

## Tangents and further reading

- **Red teaming.** Institutionalizing the adversary — see [Red Team: How to Succeed by Thinking Like the Enemy](https://doi.org/10.5860/choice.195322) and [Red Teaming Guide](https://www.gov.uk/government/groups/development-concepts-and-doctrine-centre).
- **Game theory.** The formal shape of a real opponent — see [The Evolution of Cooperation](https://openlibrary.org/works/OL2620286W) and [The Strategy of Conflict](https://openlibrary.org/works/OL2259845W).
- **Wargaming design.** Umpires, adjudication and lessons — see [Naval War College Wargaming Handbook](https://usnwc.edu/Research-and-Wargaming/Wargaming) and [Wargaming](https://openlibrary.org/search?q=The+Art+of+Wargaming+Perla).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
