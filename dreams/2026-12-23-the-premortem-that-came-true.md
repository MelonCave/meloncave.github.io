# Chapter 54. The Pre-Mortem That Came True

Pull up a chair, and take a slow breath with me before we begin. Pick different ones to work on as you go, but work on at least one breathwork exercise every day — it is more important to understand your body and what your body is telling you as you breathe than it is to understand any engineering or science mumbo-jumbo. Pick something like four-square box breathing to start: inhale for four counts, hold for four, exhale for four, and hold for four — then try the 4-7-8 exercise: inhale as deeply and quickly as you can for four counts, hold for a full seven counts or maybe longer, then exhale as slowly as you can for eight counts. You should try others and pick the one that suits you best — but the important thing about dreaming is that you should be working on your breathing habits during your waking state, so that you are not in as much of an oxygen-deprived state when you are sleeping. Sweeter dreams — probably the ones you cannot remember — depend upon healthy breathing habits, and you will not develop good habits without an element of careful practice and self-coaching that comes from being very familiar with the repetitions. So know your breath FIRST, before you get excited about other factoids, because your nice mood lighting and music over a comfortable chair make every idiotic carbon copy of an old bad idea look like the patentable idea of a genius — that is how tards fool themselves. So NO coffee for these dream narratives — just oxygen for the brain.

Before the dream, a word about where dreams come from. The mind takes the thing you did not finish and runs it after hours — the meeting where everyone knew how the project would fail and nobody wrote a single date on the wall. What I had left unresolved was a pre-mortem that produced a long list of causes and no owner for any of them. It mattered because a risk that is named and not dated is a compliment paid to caution; the project fails on the calendar the same way whether or not the list was beautiful.

And then, right there next to my guns, with the proposal binder open on the arm of the chair and a red marker in my shirt pocket, I must have drifted off.

In the dream, I was back in the small conference room at the plant, the one with the green board and the table that wobbled. The program manager stood at the wall with a red marker, and the team sat around the table with their water glasses and their tired faces.

I stood up and called the meeting. I said: the project has already failed. It is eighteen months from now and the thing is dead — tell me why.

The team laughed. Every laugh was a cause. The first laugh was "the requirements changed," the second was "the supplier never delivered," the third was "we cut the test," and each laugh wrote itself on the wall in red marker.

The list of causes covered the wall from the ceiling to the floor. It covered the schedule too, and the schedule was the wall.

I walked the wall looking for a date and an owner. There was no date on any line and the owner column was a blank column with a little box at the end.

I asked the program manager who owned the top three. He smiled and said, "They're on the wall."

The wall began to laugh. It sounded like the team, and the team was gone by then.

I woke up with a snort, my water untouched, the red marker in my hand and the real whiteboard blank in the dark.

I sat there for a long minute with the one question the dream left behind: how did they see it and do nothing?

You see, the real demon in our line of work isn't the failure that nobody saw, and it isn't the list of risks. The demon is the laughing wall — a pre-mortem treated as a deliverable, a meeting that turns into a document and the document into a shelf ornament. You can run a hundred pre-mortems, but if the top causes do not become dates, owners, and a test that closes them, then the wall is not risk management. It's a comedy routine with a marker.

That's the fountainhead of everything we do: a pre-mortem ends in a decision, not a list. If you want a project to survive the future it just imagined, convert the top three causes into dated owners, put them on the calendar, and check them on the day.

Now, do not flip past the appendix. **The appendix is the point of this whole exercise**, the serious engineering and scientific core the dream was only the door to. It comes in two parts. **Part One**, below, is the field math — eight tools for turning prospective hindsight into a schedule. **Part Two** is the full companion file: an expansive introduction to the pre-mortem, prospective hindsight, planning-fallacy evidence and risk quantification, with a fully annotated bibliography. It is linked at the end of Part One and it is the main event.

---

## Appendix — Part One: The Field Math of Premortems and Risk

Here is the hardware behind the story. When you are trying to turn a wall of causes into a project that survives, these are the eight tools that keep you honest.

### 1. Prospective Hindsight

The pre-mortem is built on "prospective hindsight": instead of asking "what might go wrong?" ask "it is a year from now and the project failed — why?" Mitchell, Russo and Pennington (1989) showed that imagining an event as already having happened increases the number of causes people generate by roughly 30%. That is the entire mechanism: the tense change moves the mind from defense to explanation, and explanation is where the specific causes hide.

### 2. The Pre-Mortem Procedure

Klein's procedure: (1) at the start of the review, tell the team the project has failed — a complete failure, an outcome that would embarrass everyone; (2) each person silently writes down the reasons, 5–10 minutes; (3) go around the room and record every reason on the wall, no criticism; (4) group and rank; (5) convert the top causes into actions with owners and dates. The dream's failure was step 5 — the wall was never converted into a calendar.

### 3. The Planning Fallacy and Reference-Class Forecasting

Kahneman and Tversky (1979) named the planning fallacy: people underestimate time, cost and risk and overestimate benefits because they build the plan from the inside view of the current case. The cure is the outside view: find the reference class of similar projects, take the distribution of their actual outcomes (Flyvbjerg, 2006), and use it as the prior. A pre-mortem supplies the inside-view causes; reference-class forecasting supplies the base rate the inside view always forgets.

### 4. PERT and the Three-Point Estimate

For each task, take optimistic $a$, most likely $m$ and pessimistic $b$ durations, and compute the expected time and standard deviation

$$t_e=\frac{a+4m+b}{6},\qquad \sigma=\frac{b-a}{6}$$

Sum on the critical path: $\mu_{CP}=\sum t_e$ and $\sigma_{CP}=\sqrt{\sum \sigma^2}$. A date is not a point estimate; it is a distribution, and the PERT arithmetic gives the spread that the wall of causes implies.

### 5. The Critical Path and Float

The critical path is the longest path through the network; its length is the shortest possible project duration, and any delay on it delays the end date one-for-one. Activities off the critical path have float — the amount they can slip without moving the end date. A pre-mortem cause that lands on the critical path is not a risk; it is a schedule change until proven otherwise. Plot the top causes on the network before assigning a date.

### 6. Expected Monetary Value and the Risk Register

For each risk, estimate probability $p$ and impact $I$ (cost or schedule), and compute expected value $\mathrm{EMV}=p\times I$; the sum across the register is the expected loss the plan carries. The register is a table: risk, cause, $p$, $I$, EMV, owner, response (avoid, mitigate, transfer, accept), trigger date, and status. A risk without an owner row is a line on the laughing wall.

### 7. Sunk Cost and the Sunk-Cost Fallacy

The money and time already spent are gone; the only question is the value of finishing versus stopping from here. The sunk-cost fallacy keeps a project alive because of what has been spent, not because of what remains valuable. A dated pre-mortem gives permission to kill the doomed project early — the cheapest risk response is the decision not to continue.

### 8. Dates, Owners and the Top-Three Rule

The dream's blank owner column is the whole lesson in one image. The rule: the top three causes each get one dated action, one named owner, and one pass/fail test by a date — and the actions go on the calendar, where the program manager will actually see them. Review at the trigger date; close the risk if the test passes, escalate if it fails. The risk register is only alive if the calendar is.

---

## Part Two — The Main Appendix

The eight formulas above are the pocket card. The real appendix is a separate file: an expansive but constrained introduction to the pre-mortem, prospective hindsight, the planning fallacy and reference-class forecasting, risk quantification and decision traps, followed by a **fully annotated bibliography** of the primary research and practitioner sources, with links and notes.

👉 **[Open the full appendix and annotated bibliography →](2026-12-23-the-premortem-that-came-true-appendix.md)**

Start there. Do not stop at the card.
