# Chapter 14. The Orphan Part

Pull up a chair, and take a slow breath with me before we start. Pick different ones to work on, but work on at least one breathwork exercise every day — it is more important to understand your body and what your body is telling you as you breathe than it is to understand any engineering or science mumbo-jumbo. Take the 4-7-8 exercise if you like: inhale as deeply and quickly as you can for four counts, hold for a full seven counts or maybe longer, then exhale as slowly as you can for eight counts; try four-square box breathing too and pick the one that suits you best. The important thing about dreaming is that you should be working on your breathing habits during your waking state, so that you are not in as much of an oxygen-deprived state when you are sleeping. Sweeter dreams — probably the ones you cannot remember — depend upon healthy breathing habits, and you will not develop good habits without careful practice and self-coaching that comes from being very familiar with the repetitions. So know your breath FIRST, before you get excited about other factoids, because your nice mood lighting and music over a comfortable chair make every idiotic carbon copy of an old bad idea look like the patentable idea of a genius — that is how tards fool themselves. So NO coffee for these dream narratives — just oxygen for the brain.

Before the dream, a word about where dreams come from. The mind keeps what was left unresolved and turns it after hours — and what I had left open was a part on a shelf that no supplier would quote because the last vendor had closed. It mattered because obsolescence is a date on every bill of materials; the orphan part is not a surprise, it is a forecast that was never made.

And then, right there next to my guns, with a bill of materials and a last-time-buy notice on my knee, I must have drifted off.

In the dream, I was back in the stockroom of the old plant, the one with the gray shelves and the bin labels faded to ghosts. One shelf held a single part in a cardboard box with a yellow tag.

I picked up the part and the tag said LAST BUY. The part was a small connector, the only one in the bin, and the drawing beside it said use on every unit.

I called the vendor. The phone rang in an empty office and a recorded voice said the company had been dissolved in 2009.

I looked at the bill of materials and every line was this part. The whole assembly was a shelf of one connector.

I asked the part when it became an orphan. It said, "The day the last order was placed and nobody counted."

I woke up with a snort, my water untouched, the real BOM open on the table and a red tag beside it.

I woke up with a snort, my water untouched, the real BOM open on the table and one line highlighted in yellow.

I sat there for a long minute with the one question the dream left behind: when a part becomes an orphan?

You see, the real demon in our line of work isn't the closed vendor, and it isn't the empty bin. The demon is the last-time-buy notice filed without a date. You can qualify a hundred parts, but if no one tracks the lifecycle, the sole source, the last-time-buy notice and the redesign clock, then the bill of materials is a list of future orphans. Obsolescence is not bad luck; it is a date that was never forecast.

That's the fountainhead of everything we do: obsolescence is a date on every bill of materials. If you want a producible system, track lifecycle and sole sources from the first BOM, price the last-time buy, and date the redesign before the notice arrives.

Now, do not flip past the appendix. **The appendix is the point of this whole exercise**, the serious engineering and scientific core the dream was only the door to. It comes in two parts. **Part One**, below, is the field math — 6 tools that keep you honest. **Part Two** is the full companion file: an expansive introduction to the subject and a fully annotated, hyperlinked bibliography with tangents. It is linked at the end of Part One.

---

## Appendix — Part One: The Field Math of Obsolescence and DMSMS

Here is the hardware behind the story. When you are trying to tell a part that will still be available from a part that is already an orphan, these are the tools that keep you honest.

### 1. DMSMS and the Lifecycle Curve

Diminishing Manufacturing Sources and Material Shortages (DMSMS) is the loss of sources for a part; the risk is highest for long-life systems with commercial parts. Plot part lifecycle stage (active, last-time buy, discontinued, obsolete) against remaining production and support years; the gap is the exposure.

### 2. Last-Time-Buy Arithmetic

For annual demand $D$, a last-time buy quantity $Q$ covers $Q/D$ years. Total cost is purchase price plus carrying cost (often 20–35% per year) plus the risk of obsolescence of the stock itself; compare against the cost of redesign: $\text{LTB cost}=Q\,p + \sum_t Q_t\,c_h$. The decision is a break-even date.

### 3. The Risk Priority Number and Criticality

Score each part by probability of obsolescence, impact (production stop, safety, cost), and detectability: $\text{RPN}=P\times I\times D$, or use a criticality matrix. Rank the BOM by risk; the top few percent of parts usually carry most of the exposure.

### 4. Redesign Lead Time and the Bridge

The redesign clock is the time to find or design a replacement, qualify it and get it into production. If the last-time buy covers less than the redesign lead time plus margin, the program has a bridge to nowhere; the arithmetic is $T_{LTB} > T_{redesign} + T_{qualification} + \text{margin}$.

### 5. Form, Fit and Function (FFF) Substitution

An alternate part must match form, fit and function and be qualified: electrical, mechanical, environmental and reliability equivalence. The FFF review is a test plan, not a datasheet comparison; a pin-compatible part with a different thermal limit is not a drop-in.

### 6. The BOM Watch List

Maintain a dated watch list: manufacturer, part number, lifecycle status, last-time-buy date, alternate candidates, redesign owner, next review date. The watch list is the only artifact that turns obsolescence from an incident into a managed risk.

---

## Part Two — The Main Appendix

The tools above are the card. The real appendix is a separate file: the constrained introduction, worked numbers, the fully annotated bibliography and the tangents with their own links.

👉 **[Open the full appendix and annotated bibliography →](2026-12-24-the-orphan-part-appendix.md)**
