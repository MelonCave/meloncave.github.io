# Chapter 65. The Tolerance That Ate the Assembly

Pull up a chair, and take a slow breath with me before we start. Pick different ones to work on, but work on at least one breathwork exercise every day — it is more important to understand your body and what your body is telling you as you breathe than it is to understand any engineering or science mumbo-jumbo. So pick something like the 4-7-8 exercise: inhale as deeply and quickly as you can for four counts, hold for a full seven counts or maybe longer, then exhale as slowly as you can for eight counts. You should try others like four-square box breathing, and you will want to pick the one that suits you best — but the important thing about dreaming is that you should be working on your breathing habits during your waking state, so that you are not in as much of an oxygen-deprived state when you are sleeping. Sweeter dreams — probably the ones you cannot remember — depend upon healthy breathing habits, and you will not develop good habits without an element of careful practice and self-coaching that comes from being very familiar with the repetitions. So know your breath FIRST, before you get excited about other factoids, because your nice mood lighting and music over a comfortable chair make every idiotic carbon copy of an old bad idea look like the patentable idea of a genius — that is how tards fool themselves. So NO coffee for these dream narratives — just oxygen for the brain.

Before the dream, a word about where dreams come from. The mind keeps what was left unresolved and keeps turning it after the lights go out — and the thing I had left unresolved was a stack of five plates, every plate in tolerance and the stack wrong. It mattered because a tolerance is a promise made part by part, and the promise is only kept by the sum; the datum reference frame is decided before the first dimension, and a stack that was never computed before the print was released is a gate that opens onto a wall.

And then, right there next to my guns, with a stack of old prints on my knees and a pocket comparator on the shelf, I must have drifted off.

In the dream, I was back on the shop floor at the inspection bench, the one with the granite plate and the height gauge and the old inspector, Walt, who sharpened a pencil like it owed him money. Five machined plates were stacked on the plate in front of us, each one blue with layout ink, each one tagged with a serial number.

Walt measured each plate with the micrometer and the height gauge. Every plate was in tolerance. He wrote the numbers on the route sheet and put a green check beside each one.

Then he stacked the five plates and put a dial indicator on top. The stack was too thick by a number the dial would not show because the dial was a ruler with no marks.

I looked at the gauge and the gauge was a ruler with no marks, and the print in my hand had a datum symbol for A, B and C but the boxes were empty.

I asked Walt whose tolerance the stack was. He said, "Every plate is good."

The stack kept growing — six plates, seven — every one of them in tolerance and the assembly further out of it, and the pile ate the bench and then the aisle.

I woke up with a snort, my water untouched, the real surface plate in the dark beside me and a stack of prints on my knees.

I sat there for a long minute with the one question the dream left behind: whose tolerance the stack is?

You see, the real demon in our line of work isn't a bad machinist, and it isn't a wrong dimension. The demon is the ruler without marks — tolerances that never add, a datum reference frame left empty, a print released without the stack-up computed because each individual feature looked fine on its own. You can inspect a hundred plates, but if each one is accepted against its own tolerance and the sum is never computed, then the assembly is not being built to the print. It's being built to hope.

That's the fountainhead of everything we do: the assembly tolerance is a sum and the datum is decided first. If you want a stack that fits, compute the stack before the print is released, name the datum reference frame, and check the worst case and the statistical case side by side.

Now, do not flip past the appendix. **The appendix is the point of this whole exercise**, the serious engineering and scientific core the dream was only the door to. It comes in two parts. **Part One**, below, is the field math — eight tools from GD&T and tolerance stack-up. **Part Two** is the full companion file: an expansive introduction to geometric dimensioning and tolerancing, datums, MMC and stack-up analysis, with a fully annotated bibliography. It is linked at the end of Part One and it is the main event.

---

## Appendix — Part One: The Field Math of Tolerance Stack-Up

Here is the hardware behind the story. When you are trying to stack five plates that each pass on the bench and the assembly does not, these are the eight tools that keep you honest.

### 1. Worst-Case Stack-Up

For a linear assembly with independent dimensions $x_i \pm t_i$, the worst-case stack is the sum of the limits: the mean shifts by the sum of the means and the total tolerance is the sum of the tolerances.

$$T_{\text{worst}} = \sum_{i=1}^{n} t_i$$

Worst-case is the guard band for a guaranteed fit with no statistical assumptions; it is also expensive, because it forces every part to be tighter than any single part needs to be. It is the answer to "will it always fit?" — and the dream's stack was a worst-case failure while every part passed its own tolerance.

### 2. Statistical Stack-Up (RSS)

If the individual variations are independent and roughly normal, the variances add and the standard deviations add in quadrature:

$$T_{\text{RSS}} = \sqrt{\sum_{i=1}^{n} t_i^2}$$

Five plates each $\pm 0.05$ mm: worst case $\pm 0.25$ mm, RSS $\pm 0.05\sqrt{5} = \pm 0.112$ mm. RSS is not a guarantee; it is a statement about the fraction of assemblies outside the limit, and it holds only if the processes are centered and independent. For non-normal processes, use the actual distributions or a Monte Carlo simulation.

### 3. ASME Y14.5-2018 Datum Reference Frame and Rule #1

The datum reference frame is an ordered set of datum features — primary A, secondary B, tertiary C — that immobilizes the part in all six degrees of freedom; the order matters because each datum is established from the higher-priority ones. Rule #1 (the envelope principle) says the surface of a feature of size shall not violate the perfect form boundary at MMC unless the drawing states otherwise. If the datum boxes on the print are empty, the frame is not defined and the inspector is guessing.

### 4. Position Tolerance at MMC and Bonus Tolerance

A position tolerance at maximum material condition (MMC) permits a bonus tolerance equal to the actual feature's departure from MMC. For an internal feature (a hole), MMC is the minimum hole size, and bonus $= \text{actual size} - \text{MMC size}$; for an external feature (a shaft), MMC is the maximum shaft size, and bonus $= \text{MMC size} - \text{actual size}$. A hole at $\phi 10.0^{+0.1}_{-0}$ with a position tolerance of $\phi 0.2$ at MMC therefore gets up to $0.1$ of bonus when it is at its largest.

### 5. Virtual Condition and Functional Gauging

The virtual condition is the boundary that the feature must not violate, combining the MMC size and the geometric tolerance: for a shaft, $\mathrm{VC} = \mathrm{MMC} + t_{\text{geom}}$; for a hole, $\mathrm{VC} = \mathrm{MMC} - t_{\text{geom}}$. A functional gauge built to the virtual condition checks the part the way the mating part will; the gauge is the physical version of the stack-up at the feature level.

### 6. The Five-Plate Stack, Both Ways

Five plates, nominal thickness $12.00$ mm each, each tolerance $\pm 0.05$: nominal stack $60.00$ mm, worst case $60.00 \pm 0.25$ (59.75 to 60.25), RSS $\pm 0.112$ (59.888 to 60.112). If the assembly gap is $60.00 \pm 0.10$, worst case fails and RSS leaves a fraction of assemblies outside. The answer is not to argue with the machinist; it is to change the datum scheme, the tolerance allocation or the assembly allowance before release.

### 7. Tolerance Allocation

You can move tolerance from the parts that are cheap to hold to the parts that are expensive: a simple allocation minimizes cost subject to $\sum t_i \le T_{\text{assembly}}$ (worst case) or $\sqrt{\sum t_i^2}\le T_{\text{assembly}}$ (RSS), or allocates proportional to process capability. The wrong question is "is this part in tolerance?" The right question is "what does this part's tolerance do to the assembly?"

### 8. Inspection, CMM and the Datum Question

A coordinate measuring machine reports coordinates relative to the datum reference frame it was programmed to use; if the print's datum order or material condition is ambiguous, the CMM output is a story about a frame that may not be the mating frame. Inspect against the functional gauge where possible, verify the datum feature order, and record the fixture. The dream's gauge had no marks because the print had no datum.

---

## Part Two — The Main Appendix

The eight formulas above are the pocket card. The real appendix is a separate file: an expansive but constrained introduction to GD&T, datum reference frames, material condition modifiers and tolerance stack-up analysis, followed by a **fully annotated bibliography** of the standards, textbooks and current references, with links and notes.

👉 **[Open the full appendix and annotated bibliography →](2026-12-23-the-tolerance-that-ate-the-assembly-appendix.md)**

Start there. Do not stop at the card.
