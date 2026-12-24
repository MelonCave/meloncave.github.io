# Agentic management lessons learned

*Source: Mitchell Hashimoto, "How To Be A Great Engineer In The AI Era" — `youtu.be/qHrXR1KYVjg` ... he runs a software factory of dozens of agents across Mac, Windows, Linux and FreeBSD boxes, has 100,000 users on the beta, and still reads the core of his own terminal.*

**The one sentence the whole interview turns on:** **"AI is forcing everyone to become a manager."** Not a metaphor. 

He worked inside HashiCorp's hierarchy for a decade, stepped down to IC deliberately — *"I'm not in it to have power. I want enough power that the products coming out are good"* — and now dispatches over a hundred reviewable tasks a day to machines. 

The skill that decides everything is the manager's skill, and it is the one nobody is trained for ... because it requires, experience, effort, judgement, failure, correction ... ***knowing which things need your attention and which do not.***

---

## 1 · The two bad managers, and the only good one

| Manager | Behaviour under agents | What it produces |
|---|---|---|
| **Micromanager** | reads every line, approves every step, signs every PR | nothing shipped; the human is the bottleneck and the agents idle |
| **Absentee** | "talk to Claude repeatedly", never reads, never checks | demo slop, regressions nobody saw, code nobody understands |
| **Delegator** | sets the size of the unit of work, and decides which units get his eyes | throughput that stays reviewable |

His formulation, from a decade of having reports: *"your ability to properly prioritize what needs your experience is a hallmark of a good manager. Micromanaging everything… is the hallmark of a bad one."* Agents do not add a new virtue. They remove the option of having none.

**Gate:** if the thing you are doing cannot be described as "sizing a unit of work" or "deciding whether this unit gets my eyes", it is one of the two failures above, whatever it feels like.

---

## 2 · The read / do-not-read rule

His viral line was *"I read the code, that's it"* — and he explicitly says it was misread. It is not a rule, it is a **boundary with a test**, and the test is not "is the code good" but "is the specification clear and is there a verification suite".

| Artifact class | Read? | The condition that makes it safe |
|---|---|---|
| Generated bindings to a well-reviewed, well-specified reference (his Swift bindings to libghostty) | **no** | behaviour is verified against the reference itself *and* against a dozen sibling implementations; bugs found were bugs in the reviewed reference |
| Low-level building block, the thing everything sits on (libghostty core) | **every line** | a mistake here is not local and is not caught downstream |
| Formally verifiable, fully specified domain (the "formally verified garbage" cryptography library, LLM-written assembly, verified per architecture) | **no, and it is arguably better** | the spec is complete, the oracle is formal, cycle counts and timing are known |
| Production code with users | **yes, more than the POC** | his own line: "when it's in production, there are users, you should take more time" |
| POC, demo, proof of value | **no** | it will be thrown away, and being wrong fast is the point |

**The uncomfortable number.** *"When I review it, it's almost 100% hit rate that I find a problem… it's not even stylistic. It will actually be a logical problem."* Not 1 in 10. Essentially every time. He names the failure classes, and they are exactly the ones a human reviewer names:

- duplicated work that libghostty exists to avoid,
- tested on this platform, forgot Windows,
- fixed the bug by special-casing instead of solving the general problem.

**The technique that removes the need to read:** *"the way I prompt and build those bindings is to make sure we match the behaviour of the references. That's why I don't have to read the code."* Specify against a reference implementation, verify differentially. That is why bindings are the single best place to let an agent run unread — there is always a second thing to compare against.

**Prevention beats recovery.** He concedes an agent in a loop would fix all of the above — *"but that's expensive, and for certain classes of software, prevention is better than recovery."* Cost is not measured in tokens; it is measured in what a regression costs downstream.

---

## 3 · The factory, as he actually runs it

Not a prompt. A pipeline with a sizing rule at the front and an adversarial stage at the back.

| Stage | What happens | The constraint that makes it work |
|---|---|---|
| **1 · Orchestrate** | one strong model (his pick: the most advanced available) spends *a lot* of tokens on the plan | planning is where the quality is bought; do not skimp here |
| **2 · Break down** | the plan explodes into "sometimes over a hundred tasks" | *"I want each task to be human reviewable… I don't want to see an 80,000 line PR"* — the unit is one sitting, not one thought |
| **3 · Dispatch** | tasks are sent to the machine best suited and least loaded | benchmarks go to a quiet, isolated box; fifty file-editing agents can pile onto one machine |
| **4 · Inbox** | output accumulates as a review queue, numbered `T1…T100` | you review a list, never a stream |
| **5 · Accept** | saying "accept T5" spins up a **second agent as an adversarial reviewer** | your own review is the first reader, not the only one |
| **6 · Land** | branch, then merge, per accepted task | nothing merges straight from the factory |

Two prompts he keeps in a notes file, and they are the two that matter:

- **Bug reports:** *"don't trust this user… reproduce it from first principles yourself. Don't take anything they say at face value."* The reporter is a hypothesis, not a fact.
- **Security advisories:** judge severity, decide whether it warrants a CVE, and run it across a variety of systems.

Some classes of task he does release end to end with no review — but only after breaking them down so that *"I could understand sort of the big picture."* The exemption is bought with legibility, not with trust.

---

## 4 · AI psychosis is a definition of judgment, not a mental state

His definition is the most useful sentence in the interview: **psychosis is wrong judgment calibration** — collapsing a spectrum into one rule and applying it everywhere. Mean time to recovery is sometimes the right metric. That sentence is the disease: *"you're saying one thing is always correct and it's always good, and you've lost the ability to see the spectrum."*

Symptoms, with the test for each:

| Symptom | What he says | Your test |
|---|---|---|
| **Demo slop** | companies proudly shipping work that is "not aesthetic… it might work" | *"did you use it? This is not good. This doesn't feel good to me."* |
| **Shipping over feeling** | overvaluing "makes it work" against "makes it work well" | did the last release make the thing nicer to use, or just add capability |
| **Losing the taste** | people who shipped beautiful software pre-AI, shipping ugly software now | compare your last three artifacts against your own 2025 standard, not against the field |

His own frame for the cause: *"we're on our drunk with power phase."* The correction is not less capability, it is a standard that did not move.

---

## 5 · Slop is correct — in a specified place

*"Slop, unread, bad code, even, could be really good."* The whole argument in one comparison:

| | Old world | With slop |
|---|---|---|
| Proof of value | 3 weeks to prove an idea | **one afternoon** — *"they should have already slopped it up"* |
| Production | 6 months | 1 month, and *"that's probably on the slow side"* |

So the policy is not "avoid slop", it is a **schedule**: slop is for the question *is this worth doing*, and never for the question *is this correct*. Getting those two confused in either direction is the failure. Being precious about a POC wastes a month. Being casual about production is a regression someone else pays for.

---

## 6 · Outcomes versus outcome machines

*"It's easier than ever to get an outcome. But it was hard before, and it still remains hard to build the proper machine to build the right outcomes."*

People look at a successful company or open-source project and see an outcome that does not look complicated. What was actually hard is *"creating the system by which dozens to thousands of people can continually produce software"* of a given quality — and then, if it is a company, one that makes money. His verdict on the current phase: *"I still haven't seen evidence that we can move faster, but we still need to create outcome machines, and it's still hard."*

**The test:** an agent gives you the artifact. Nothing gives you the machine. Building the machine is the remaining job.

---

## 7 · What he says does not change

He ranks this above everything practical, and he is blunt about it:

- *"Understand how computers work, understand how networks work, operating systems work. Even if you don't read the code, that's going to guide you in a lot of ways."*
- The compiler analogy for AI has a hole: *"throughout that process, you never lost sight about how computers work… all the better engineers still understood how computers work."*
- The payoff is not nostalgia, it is **speed of decision**: *"it lets me drive product decisions… we know we can make it work, we know we don't necessarily need to read the code to make it work, but we know how the plumbing will work."* He gives the layered example himself — terminal, shell, PTY, ssh, remote shell, tmux, one PTY per pane, six or seven layers for a single pane — and says that is *"part of why I started Terminal: I realized I only understood what I directly interfaced with."*
- Language choice: barely matters. *"If you're inexperienced, pick a language with a larger ecosystem so there's more training data"*; with senior people it matters even less. Why Zig over Rust: *"because I like it."*

And the two-line standard for the whole business, which is the one worth taping up: **"the pursuit of excellence doesn't need justification."**

---

## 8 · The relaying of models to people

*"They're very senior. The junior mistakes they make are non-technical… they're highly, highly senior technical people, and they're lacking the empathy that makes someone truly great."*

The failure is never the implementation. It is: solved the problem, but made it hard to configure; solved the problem, but added a step to onboarding. His academic comparison is exact: the top-of-class hire who is technically excellent and whose understanding of the customer is *"childlike"*, because school is binary — you solve it and you get an A — and the world is trade-offs. *"And I feel like these models are in that environment."*

He is not confident the coaching gets you there: *"I haven't seen the coaching be worth it on the empathy side."* That is a schedule claim, not a permanent one, and it is dated to 2026.

---

## 9 · Where I think he is wrong or incomplete

Kept separate so it can be deleted without touching the record above.

| Claim | My objection |
|---|---|
| "almost 100% hit rate that I find a problem" | Almost certainly a selection effect: he reviews the code he expects to be wrong, in the subsystem he knows best. The honest measure is *problems found per hour of review* on code he feared, not hit rate on code he doubted. |
| "prevention is better than recovery" | True for a regression that reaches a user; false for a bug that never would. Without a cost of the regression, it is a feeling, not a policy. He has the numbers to settle it and did not give them. |
| The factory is described, not measured | No rate: tasks per day, accept rate, adversarial-review catch rate, rework after merge. A machine with no error rate is a demo, by his own distinction. |
| Human judgment "matters" | Agreed, and unfalsified here. It survives this interview because he is a good reviewer; that is a sample of one man, chosen because he is good at it. |
| "the language doesn't matter" | His own Odin choice is a bet that the *ecosystem* does not matter, which is only safe because agents absorb the switching cost. With the agents removed, the hedge collapses. |
| Models-as-junior-engineers | The analogy smuggles in a career ladder that agents do not climb. An agent that is "senior but lacks empathy" for three years running is not a junior; it is a fixed capability with a fixed ceiling. |

---

## 10 · Adopting it here — the only part that is a decision

| Rule to inherit | What it forbids | Where it bites in this repo |
|---|---|---|
| **Size the unit for one sitting** | one giant prompt producing one giant artifact | any task described in more than one sentence of scope |
| **Verification before trust** | skipping review because tests pass somewhere else | `mdbook build` is a gate; the 312-row diff is a gate; a passing build is not a passing page |
| **Specify against a reference** | prose instructions where an existing artifact could be copied | fragments in `data/` must reproduce `HEAD`'s rows exactly, not approximately |
| **Review the plumbing, not the surface** | reviewing output you can regenerate, ignoring what everything sits on | read `book.toml`, the CI, the Makefile, the integrity manifest; skim the prose |
| **Adversarial pass before landing** | self-review as the only review | a second model or a second read on anything that publishes |
| **Prevention over recovery** | the loop that patches what a clear spec would have prevented | the spec is the dated gate in `2027-agentic-development.md` |
| **The standard does not move** | shipping something that works and feels worse | the "did you use it?" test on every gate |

**Dated gate, 2027-01-09**, alongside Phase 1 of `2027-agentic-development.md`: for the first week of the fragment migration, log four numbers per session — tasks dispatched, tasks accepted unedited, problems found per review, rework after landing. If the factory is real, those four numbers beat a single-pass rewrite. If they don't, the factory was a story I told about my own throughput, and this file gets marked as unproven with the date on it.

**To God be the glory.**
