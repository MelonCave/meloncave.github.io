# Chapter 45. The Fault Tree That Hid the Root

Pull up a chair, and take a slow breath with me before we begin. Pick different ones to work on as you go, but work on at least one breathwork exercise every day — it is more important to understand your body and what your body is telling you as you breathe than it is to understand any engineering or science mumbo-jumbo. Pick something like four-square box breathing to start: inhale for four counts, hold for four, exhale for four, and hold for four — then try the 4-7-8 exercise: inhale as deeply and quickly as you can for four counts, hold for a full seven counts or maybe longer, then exhale as slowly as you can for eight counts. You should try others and pick the one that suits you best — but the important thing about dreaming is that you should be working on your breathing habits during your waking state, so that you are not in as much of an oxygen-deprived state when you are sleeping. Sweeter dreams — probably the ones you cannot remember — depend upon healthy breathing habits, and you will not develop good habits without an element of careful practice and self-coaching that comes from being very familiar with the repetitions. So know your breath FIRST, before you get excited about other factoids, because your nice mood lighting and music over a comfortable chair make every idiotic carbon copy of an old bad idea look like the patentable idea of a genius — that is how tards fool themselves. So NO coffee for these dream narratives — just oxygen for the brain.

Before the dream, a word about where dreams come from. The mind keeps the unfinished diagram and works it after hours — and what I had left unresolved was a fault tree whose lowest events were all "human error" and whose bottom leaves were blank. It mattered because a top event is quantified by its cut sets, and a tree without basic events is a drawing of an excuse.

And then, right there next to my guns, with a rolled-up fault tree and a marker on my knee, I must have drifted off.

In the dream, I was back in the safety review room, the one with the tall whiteboard and the door that stuck. A fault tree was drawn on the whiteboard from the top event all the way down.

Every event below the top event said HUMAN ERROR in the same block letters. The lowest leaves were blank boxes.

A janitor came in with a broom and swept the blank leaves into a heap by the door. He swept them up, carried them out, and the top event happened again on the board.

I drew the tree again and the leaves were still blank and the janitor was still there.

I asked the janitor what the leaves were. He said, "They're whatever the operator did."

I woke up with a snort, my water untouched, the whiteboard blank in the dark and the marker in my hand.

I sat there for a long minute with the one question the dream left behind: what is a fault tree when the leaves are blank?

You see, the real demon in our line of work isn't the operator, and it isn't the top event. The demon is the empty leaf — a tree without basic events, a top event quantified by a word instead of a mechanism. You can draw a hundred trees, but if the bottom leaves are not named with a mechanism, a rate and a test, then the cut sets are not cut sets. They're a shrug with gates.

That's the fountainhead of everything we do: a top event is quantified by its cut sets. If you want a fault tree instead of a drawing, name the bottom events with a mechanism, give each a failure rate, and compute the minimal cut sets.

Now, do not flip past the appendix. **The appendix is the point of this whole exercise**, the serious engineering and scientific core the dream was only the door to. It comes in two parts. **Part One**, below, is the field math — six tools from fault tree and cut set analysis. **Part Two** is the full companion file with the expansive introduction and the fully annotated bibliography. It is linked at the end of Part One.

---

## Appendix — Part One: The Field Math of Fault Trees

Here is the hardware behind the story. When you are trying to turn a fault tree into a number, these are the tools that keep you honest.

### 1. Gates and Boolean Structure

Fault tree gates: OR (any input causes the event), AND (all inputs required), plus voting and inhibit gates. The Boolean representation is a logic expression; the tree is drawn top-down from the top event to basic events. The gate structure is a model of the failure logic, not a description of the room; state the boundary conditions and the assumptions (independence, no repairs, constant rates).

### 2. Minimal Cut Sets

A minimal cut set is the smallest combination of basic events that causes the top event; the system fails if any cut set occurs. The minimal cut sets are found by Boolean reduction (MOCUS algorithm, or Fussell-Vesely) — not by eyeballing the tree. A cut set of order one is a single point of failure; the order of the lowest cut sets is the system's vulnerability class.

### 3. Probability of the Top Event

For rare, independent basic events with probabilities $q_i$, the top event probability is approximately the union of cut sets: $P(\text{top}) \approx 1-\prod_C(1-P_C)$, with $P_C=\prod_{j\in C}q_j$ for an AND cut set; use exact inclusion-exclusion or Monte Carlo when events are not rare or not independent. The arithmetic is a floor for the design, not a prophecy.

### 4. Importance Measures

Birnbaum importance is the partial derivative of the top-event probability with respect to basic event $i$: $I_i^B=\partial P(\text{top})/\partial q_i$. Fussell-Vesely is the fraction of the top-event probability contributed by cut sets containing event $i$. These rank where to spend the design and test budget; a high-importance basic event with a cheap test is the next action.

### 5. Human Error and the Empty Leaf

"Human error" as a basic event is a placeholder that hides the mechanism: the missing step, the ambiguous procedure, the unlabeled control, the startup under time pressure. Human reliability analysis (HRA: THERP, HEART, SPAR-H, CREAM) replaces the label with a task decomposition, error probabilities and performance shaping factors. The leaf is only a leaf when it names the task, the error mode and the probability.

### 6. Common-Cause and Boundary Conditions

Add common-cause events explicitly (shared power, shared sensor, shared procedure); they can form cut sets of order one against an apparently redundant tree. Define the boundary (component vs. system, normal vs. accident conditions) and assumptions (independence, repair policy, mission time) on the same sheet as the tree. A fault tree without boundaries is a diagram without a claim.

---

## Part Two — The Main Appendix

The tools above are the card. The real appendix is a separate file: the constrained introduction to fault tree analysis, cut sets, human error and importance measures, plus the fully annotated bibliography with links and notes.

👉 **[Open the full appendix and annotated bibliography →](2026-12-23-the-fault-tree-that-hid-the-root-appendix.md)**
