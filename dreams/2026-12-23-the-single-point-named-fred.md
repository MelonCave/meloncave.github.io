# Chapter 42. The Single Point Named Fred

Pull up a chair, and take a slow breath with me before we begin. Pick different ones to work on as you go, but work on at least one breathwork exercise every day — it is more important to understand your body and what your body is telling you as you breathe than it is to understand any engineering or science mumbo-jumbo. Pick something like four-square box breathing to start: inhale for four counts, hold for four, exhale for four, and hold for four — then try the 4-7-8 exercise: inhale as deeply and quickly as you can for four counts, hold for a full seven counts or maybe longer, then exhale as slowly as you can for eight counts. You should try others and pick the one that suits you best — but the important thing about dreaming is that you should be working on your breathing habits during your waking state, so that you are not in as much of an oxygen-deprived state when you are sleeping. Sweeter dreams — probably the ones you cannot remember — depend upon healthy breathing habits, and you will not develop good habits without an element of careful practice and self-coaching that comes from being very familiar with the repetitions. So know your breath FIRST, before you get excited about other factoids, because your nice mood lighting and music over a comfortable chair make every idiotic carbon copy of an old bad idea look like the patentable idea of a genius — that is how tards fool themselves. So NO coffee for these dream narratives — just oxygen for the brain.

Before the dream, a word about where dreams come from. The mind keeps the unfinished case and works it after hours — and what I had left unresolved was a console with two of everything and one wire that both buttons shared. It mattered because redundancy is only redundancy when the paths are independent; a common cause defeats parallel paths, and the reliability of two is not two when the two are not two.

And then, right there next to my guns, with a drawing of a control console and a red pencil on my knee, I must have drifted off.

In the dream, I was back in the test cell at the plant, the one with the launch console and the two big red buttons under the glass. Two of everything — two buttons, two relays, two power supplies — and a single wire running from both buttons down through the floor.

The wire had a name tag on it. The name tag said FRED.

I pressed both buttons and nothing happened. I traced the wire and the wire was Fred, and Fred was the one wire both buttons shared.

The technician said Fred had been in the design since the first drawing. Every redundancy review had counted two buttons and nobody had counted one Fred.

I asked him what the reliability of two buttons is when the two buttons share one wire. He said, "Two buttons, one Fred."

I woke up with a snort, my water untouched, the console drawing open on the table and one wire circled in red.

I sat there for a long minute with the one question the dream left behind: what is the reliability of two when the two are not two?

You see, the real demon in our line of work isn't the bad relay, and it isn't the failed button. The demon is the shared wire — redundancy that is not, a common cause hidden in the wiring, the bracket, the power supply, the software build, the same technician on both shifts. You can duplicate a hundred channels, but if you never list the shared elements and test each, then the parallel paths are one path with a bigger drawing.

That's the fountainhead of everything we do: common cause defeats parallel paths. If you want redundancy instead of a diagram, list the shared elements, model the beta factor, and test each common cause.

Now, do not flip past the appendix. **The appendix is the point of this whole exercise**, the serious engineering and scientific core the dream was only the door to. It comes in two parts. **Part One**, below, is the field math — six tools from redundancy and common-cause analysis. **Part Two** is the full companion file with the expansive introduction and the fully annotated bibliography. It is linked at the end of Part One.

---

## Appendix — Part One: The Field Math of Redundancy

Here is the hardware behind the story. When you are trying to tell real redundancy from two copies of the same point, these are the tools that keep you honest.

### 1. Series and Parallel Reliability

For independent components with reliabilities $R_i$: series $R_s=\prod_i R_i$ (every stage must work); parallel (active redundancy) $R_p=1-\prod_i(1-R_i)$ (at least one works). Two identical 0.9 blocks in parallel give $1-0.1^2=0.99$ — only if the failures are independent. The independence assumption is the whole bet.

### 2. Failure Rate and MTBF

For a constant failure rate $\lambda$, reliability is $R(t)=e^{-\lambda t}$ and MTBF $=1/\lambda$; availability with repair is $A=\mathrm{MTBF}/(\mathrm{MTBF}+\mathrm{MTTR})$. The bathtub curve frames the three regimes (infant mortality, random, wear-out); redundancy does not cure a common-cause failure in any of them.

### 3. Common Cause and the Beta-Factor Model

The beta-factor model splits a component failure rate into independent and common-cause parts: $\lambda_{\text{common}}=\beta\lambda$, $\lambda_{\text{indep}}=(1-\beta)\lambda$, with $\beta$ typically 0.01–0.1 for well-designed redundant pairs and larger where shared hardware, power, environment or maintenance exist. For a redundant pair with a common cause, $R_p \approx 1-\beta$ in the limit — the tenfold improvement you expected is capped by beta.

### 4. Redundancy Block Diagrams and Minimal Cut Sets

A reliability block diagram (RBD) or fault tree reduces a system to its minimal cut sets: the minimal combinations of component failures that cause system failure. The system reliability is computed from the cut sets (with inclusion-exclusion or Monte Carlo); a cut set of order one is a single point of failure, and a common-cause event can be the one cut set that defeats every redundant path.

### 5. 1oo2, 2oo3 and Voting Logic

Safety instrumented systems are specified by voting logic: 1oo2 (one out of two to trip) is fail-safe against one failure but trips on a spurious one; 2oo3 (two out of three) tolerates one failure while requiring two to act. IEC 61508/61511 define the architecture and the diagnostic coverage; the PFD/PFH calculations depend on the voting and the common-cause beta.

### 6. The Shared-Element Inventory

List every element shared by both paths — power, wire, connector, enclosure, firmware, clock, environment, maintenance crew, procedure — and give each a beta estimate and a test. The inventory is the deliverable the dream's technician did not have: two buttons and one Fred, written on one page.

---

## Part Two — The Main Appendix

The tools above are the card. The real appendix is a separate file: the constrained introduction to redundancy, common-cause failure and voting logic, plus the fully annotated bibliography with links and notes.

👉 **[Open the full appendix and annotated bibliography →](2026-12-23-the-single-point-named-fred-appendix.md)**
