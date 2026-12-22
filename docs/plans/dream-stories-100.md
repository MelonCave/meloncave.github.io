# Stories Under Development — A List of 100 Possibilities

***TBD ... eventually, maybe ... probably not in sequential order***

This work-in-progress list is a companion to [the work-in-progress template, which isn't actually a real template yet](https://github.com/MelonCave/meloncave.github.io/blob/main/docs/plans/dream-stories-template.md) and [Dream 0 (a template) -- The Shoe](https://github.com/MelonCave/meloncave.github.io/blob/main/dreams/2026-12-22-the-shoe.md). 

*FWIW, my pi.dev agent spent a little less than 10c on [DeepSeek v4.1-flash-1214 thru OpenRouter](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214) developing both the template story AND the full list of 100 candidate stories.*

Each entry on this list is based on the initial Dream 0 architecture and is explained in five sentences: 

1) what I was thinking about as I fell asleep; 
2) the dream; 
3) the question or riddle I cannot answer; 
4) the decoding, a fountainhead of ideas/expansions, the morals of the stories and perhaps the demons named, ie who gets his melon caved in; 
5) the detailed engineering appendix for the dream — the real math, physics, standards and hard numbers. The appendix might be the whole point of this exercise since it demonstrates the practical implications of knowledge that has been in the public domain since basically forever.

The list comes from my interactions with my agent and prompts over time, based on whatever the agent has learned about me and my lifetime of work in intelligence, DOD contracting, invention, patents and IP, FMEA, what-ifs, and the whole topic of manufacturability or how would we pull something like that off.


---

## Band 1 · Intelligence and analysis (1–10)

### 1 · The Overdue Estimate — *intelligence*

1. Falling asleep over Bayes — how a prior, a likelihood ratio and a base rate become one number, and how the ODNI probability yardstick turns words like "likely" into a band.
2. In the dream a briefer hands me a folder with one page; the page is blank except for the line at the bottom that says "high confidence," and the sources tab is empty.
3. The question I cannot answer is whose confidence it is when the source is gone.
4. The demon is the confident folder — the ego laundering an unexamined prior into a conclusion — and the fountainhead is that confidence without a source is a mood, so the moral is write the source line first and date one estimate a day with the base rate named.
5. The appendix works Bayes in odds form (posterior odds = prior odds × likelihood ratio), the ODNI yardstick bands, base-rate neglect, calibration and the Brier score, and one worked prior-to-posterior example with real numbers.

### 2 · The Duplicate Source — *intelligence*

1. Falling asleep over source reliability and evaluation — the NATO A1–F6 scale, where "A" is completely reliable and "1" is confirmed by other sources — and how two reports from one origin look like corroboration.
2. In the dream two men in identical coats stand at the door and give the same testimony; I count them as two witnesses, and when I turn to look there is one man and a mirror.
3. The question I cannot answer is what counts as independent corroboration.
4. The demon is the echo chamber — double-counting dependent evidence — and the fountainhead is that two copies of one source are still one source, so the moral is provenance before count, and log the origin on every report.
5. The appendix carries the NATO source-reliability/evaluation matrix, the correlation of two estimates with ρ = 1 collapsing into one, Bayes with correlated evidence, Heuer's ACH consistency matrix, and the fusion arithmetic when two of three reports share an origin.

### 3 · The Analyst Who Kept the Hypothesis — *intelligence*

1. Falling asleep over the Analysis of Competing Hypotheses — scoring a matrix of hypotheses against evidence and looking for the hypothesis with the least inconsistency, not the most support.
2. In the dream I keep one hypothesis card in my pocket; at the table it is the only card in the deck; a colonel asks for the discarded cards and I cannot produce them.
3. The question I cannot answer is why I cannot produce the hypothesis I threw away.
4. The demon is the kept card — defending the chosen hypothesis — and the fountainhead is that rejected hypotheses must be kept on paper or they were never rejected, only dropped, so the moral is write three hypotheses before any evidence and date the page.
5. The appendix runs the ACH matrix, disconfirmation logic, Popper's asymmetry, likelihood ratios and Bayes factors for a negative test, with a worked three-hypothesis example and the numbers.

### 4 · The Map with No Scale — *intelligence*

1. Falling asleep over maps and datums — WGS84 against a local datum, UTM zones, the 1:50,000 sheet, grid convergence, and error ellipses on a point.
2. In the dream I unfold a map of a town I know; the streets are right but I cannot tell how far anything is, every road is a different width, and there is no scale bar.
3. The question I cannot answer is how far it is to the bridge when the map has no scale.
4. The demon is the unmeasured certainty — a map that answers the shape and not the distance — and the fountainhead is that a map without a scale is a story, so the moral is put the units and the source on every number.
5. The appendix works geodesy: WGS84/NAD83 and the datum shift, UTM central meridian scale k0 = 0.9996, MGRS, CEP = 1.1774σ for a circular normal, 2DRMS = 2σ, R95, and the map-scale arithmetic on a 1:50,000 sheet.

### 5 · The Calendar of the Coup — *intelligence*

1. Falling asleep over indicators and warning — the bow wave, time-distance analysis, the "what would we see if" list, and the difference between activity and intent.
2. In the dream a wall calendar has the same date on every page; a man in a suit moves a chess piece forward one square each night, and the calendar never changes.
3. The question I cannot answer is what it means when the indicator moves and the clock does not.
4. The demon is the frozen clock — activity mistaken for progress — and the fountainhead is that an indicator without a time axis is decoration, so the moral is date every indicator and write the warning threshold before the watch begins.
5. The appendix carries time-distance analysis, Poisson arrival rate λ and waiting time, detection probability 1 − e^(−λt), the ROC curve and signal-detection d′, and one worked indicator-and-tripwire timeline.

### 6 · The Interpreter's Three Words — *intelligence*

1. Falling asleep over translation fidelity — the literal gloss against the smooth reading, the three words circled on a captured page, the courier waiting, and who owns the mistranslation.
2. In the dream a captured letter is in a language I read; three words circled give three different orders of battle, and the courier says the commander will act on whichever I write down.
3. The question I cannot answer is which reading to act on and who is responsible for it.
4. The demon is the fluent liar — a confident reading with no source note — and the fountainhead is that fluency is not fidelity, so the moral is keep the literal gloss beside the smooth one and log the source word.
5. The appendix covers translation QA, back-translation, inter-rater agreement with Cohen's κ, confidence intervals on proportions (Wilson score), and the arithmetic of how one word changes a tactical conclusion.

### 7 · The Signal in the Noise Floor — *measurement*

1. Falling asleep over receivers — SNR in dB, bandwidth, the noise figure, the waterfall display, and the gain knob that makes the world feel either clear or empty.
2. In the dream I stand in a room full of static; a dial marked dB turns the noise down, the voice goes with it, and a man behind me breathes on my neck.
3. The question I cannot answer is how to know the voice is there at all when every gain setting kills it.
4. The demon is the gain knob — turning sensitivity up and down to feel certain instead of computing — and the fountainhead is that the signal is whatever stands above the measured floor, so the moral is measure the floor before the signal.
5. The appendix does the RF arithmetic: dB = 10 log10(P1/P2) for power and 20 log10 for amplitude, the −174 dBm/Hz thermal floor at 290 K, noise figure F = 10 log10(F_lin), Friis's cascaded-NF formula, processing gain, and the sensitivity chain of a receiver.

### 8 · The Dossier and the Man — *intelligence*

1. Falling asleep over source handling — vetting, access, reliability, the polygraph's false positives, and the difference between what a source knows and what a source wants.
2. In the dream a man I have never met hands me a leather folder about me; every fact in it is true and none of it is mine, and he asks for a signature.
3. The question I cannot answer is why my own file is not mine.
4. The demon is the dossier — identity outsourced to the file — and the fountainhead is that the file is not the man, so the moral is judge the source's access and motive, not the polish of the claim.
5. The appendix works the polygraph base rates and the PPV math (a 90% sensitive test at a 5% base rate still has a large false-positive share), access versus reporting, vetting bias, and a two-source corroboration checklist.

### 9 · The Unaudited Ledger — *intelligence*

1. Falling asleep over provenance — hash chains, timestamps, Merkle trees, and the difference between a consensus and a record of what actually happened.
2. In the dream I open a ledger where every page is the same page but the handwriting changes slightly; a clerk says the audit is complete because the pages agree.
3. The question I cannot answer is whether agreeing pages are independent records.
4. The demon is the consensus clerk — counting copies as verification — and the fountainhead is that provenance is a chain and not a vote, so the moral is one traced origin per datum and never a count of copies.
5. The appendix covers hash chains and Merkle trees, SHA-256 collision hardness, Byzantine fault tolerance 3f + 1, the algebra of why n-of-m voting inherits the dependence of its copies, and the structure of an auditable event ledger.

### 10 · The Room Where the Answer Was Already Decided — *intelligence*

1. Falling asleep over estimative intelligence — the pre-printed slide, the dissent footnote, the difference between a probability and a preference, and who gets to say "high confidence."
2. In the dream a briefing room where the slide is already printed before I speak; every question I ask is answered by the slide, and the general reads the dissent note aloud and laughs.
3. The question I cannot answer is whether my analysis is a source or a footnote.
4. The demon is the printed slide — advocacy dressed as analysis — and the fountainhead is that the analyst's job is to make the wrong answer falsifiable, not to be right on paper, so the moral is write the dissent first and date it.
5. The appendix covers estimative probability language, confidence versus likelihood, calibration and the Brier score (0.25 is a coin flip, 0.10 is good), skill scores with their reliability/resolution decomposition, and the red-team dissent memo template.

---

## Band 2 · DOD contracting and acquisition (11–20)

### 11 · The Proposal That Was Too Good — *DOD contracting*

1. Falling asleep over a cost volume — the basis of estimate, the realism adjustment in source selection, cost-plus-award-fee, and the price that shrinks as the pages turn.
2. In the dream I write a proposal where the price drops every time I turn a page; the contracting officer keeps smiling, and when I reach the last page it is blank and the price is zero.
3. The question I cannot answer is what the cost is of the page I have not written.
4. The demon is the low number — the bid that buys the contract with a promise — and the fountainhead is that a proposal price is a forecast and not a bid, so the moral is write the basis of estimate before the price.
5. The appendix works FAR 15.101 best-value tradeoff against LPTA, cost-volume realism and the probable cost of the offeror, should-cost and the independent government estimate, the WBS, cost estimating relationships, Wright's learning curve (85–90% typical), and ROM versus budget-quality estimate ranges.

### 12 · The Change Order That Grew a Tail — *DOD contracting*

1. Falling asleep over the changes clause — the modification, the equitable adjustment, the cardinal change, the unauthorized commitment that gets ratified, and scope that grows through an envelope slot.
2. In the dream a change order arrives in a small envelope; every time I open the door the envelope is bigger; by morning the porch is a warehouse.
3. The question I cannot answer is which point in the growth should have been a new contract.
4. The demon is the small envelope — assuming the modification is still minor — and the fountainhead is that every change is priced on the day it is priced, so the moral is log every change against the contract line and date the price.
5. The appendix covers FAR 52.243-1 and 52.243-4, the cardinal change doctrine, constructive change, equitable adjustment, ripple costs, and the arithmetic of the total price of one change across the WBS.

### 13 · The Earned Value That Was Not Earned — *program management*

1. Falling asleep over earned value — BCWP, BCWS, ACWP, CPI = EV/AC, SPI = EV/PV, EAC, and the 90% sign that never comes down.
2. In the dream a progress chart rises while the work does not; the same "90% done" sign hangs on every door, and a PM says the last 10% is just paperwork.
3. The question I cannot answer is how much is actually left.
4. The demon is the ninety-percent sign — claiming the easy part as progress — and the fountainhead is that percent complete is measured in the unit of the work, not in the story, so the moral is measure physical percent complete against a dated baseline.
5. The appendix works the EVM formulas (CV, SV, CPI, SPI, TCPI = (BAC − EV)/(BAC − AC)), the ANSI/EIA-748 32 criteria, EAC variants, earned schedule, the S-curve, critical path, and one full worked program trace.

### 14 · The Orphan Part — *acquisition*

1. Falling asleep over obsolescence — DMSMS, the diminishing manufacturer, the last-time buy, the redrawn datasheet, and the shelf that says "obsolete."
2. In the dream I find a part on a shelf labelled "obsolete"; a clerk says it does not exist; when I look back the shelf is full and the clerk is gone.
3. The question I cannot answer is how many to buy when the part has no future.
4. The demon is the last-time buy — hoarding against a fear instead of planning a lifecycle — and the fountainhead is that the platform's life is the buying horizon, so the moral is date the last buy and the redesign.
5. The appendix covers DMSMS and obsolescence forecasting, the lifetime buy quantity from a demand forecast (Poisson or normal) plus safety stock, the newsvendor critical fractile Cu/(Co+Cu), ANSI/GEIA-859, EIA-649 configuration management, and the bathtub curve on the orphan's reliability.

### 15 · The Evaluator's Pen — *source selection*

1. Falling asleep over proposal evaluation — the SSEB, the strength/weakness/deficiency definitions, the consensus scorecard, the cost-technical tradeoff, and the pen that writes the number.
2. In the dream I sit on an evaluation panel; every proposal gets the same score until I touch the pen, the pen writes a number, and the paper changes beneath it.
3. The question I cannot answer is how much of a score is the pen.
4. The demon is the scoring pen — unanchored judgment — and the fountainhead is that the anchors must exist before the paper is opened, so the moral is write the rubric before the proposal.
5. The appendix covers weighted scoring and pairwise comparison, the AHP 1–9 scale and its consistency ratio CR < 0.1, inter-rater reliability (Cohen's κ, Krippendorff's α), the FAR 15.101 best-value tradeoff and LPTA, and a worked scoring sensitivity sweep.

### 16 · The Audit That Came with a Calculator — *DOD contracting*

1. Falling asleep over indirect rates — the pool and the base, DCAA and DCMA, the cost accounting standards, the allowability factors of FAR 31.201-2, and the forward pricing rate agreement.
2. In the dream an auditor hands me a calculator that only divides; every number I enter loses digits, and the audit is declared fair because the math is checkable.
3. The question I cannot answer is which of my own cost pools is a lie.
4. The demon is the fair share — indirect-rate games — and the fountainhead is that a rate is a fraction, so show the pool and the base, and the moral is reconcile pool to base before closing.
5. The appendix works the rate arithmetic (pool ÷ base), the allocation bases, CAS 401–420, FAR Part 31 allowability, provisional versus final rates, DCAA sampling, the overhead absorption variance, and one worked indirect-rate reconciliation.

### 17 · The Requirement that Was a Preference — *requirements*

1. Falling asleep over requirements writing — "shall" against "should," the key performance parameter, threshold against objective, measures of effectiveness, and the trade space that nobody bounded.
2. In the dream a requirements document is read aloud; every "shall" becomes "should" when spoken and back to "shall" when written, and the customer signs either way.
3. The question I cannot answer is which sentence the contractor will be held to in five years.
4. The demon is the shall/should — the preference hiding inside mandatory language — and the fountainhead is that every requirement has a number, a test and an owner, so the moral is number and test every shall.
5. The appendix covers JCIDS KPPs and TPMs, ISO/IEC/IEEE 29148 requirements quality, the verification matrix and DT&E/OT&E, requirements traceability, and the error-cost staircase (a defect fixed in requirements versus operations).

### 18 · The Invoice from the Future — *DOD contracting*

1. Falling asleep over progress payments and milestone billing — the invoice that precedes delivery, the financing of the contractor, and the time value of money in a payment schedule.
2. In the dream I receive an invoice dated next year for work not yet done; I pay it because the stamp says "paid," and when the work arrives the invoice is blank.
3. The question I cannot answer is when a bill is a bill.
4. The demon is the prepaid ghost — paying against a schedule — and the fountainhead is that payment follows evidence of work, so the moral is date and inspect every payment.
5. The appendix covers FAR 52.232-16 progress payments, milestone and incentive-fee structures, delivery-based payments, the PV/EV timeline on a cash curve, and the NPV arithmetic of paying early at a discount rate.

### 19 · The Small Business Set-Aside — *contracting policy*

1. Falling asleep over size standards and affiliation — the NAICS threshold, the SBA, 8(a), joint ventures, the ostensible subcontractor rule, and the limitations on subcontracting.
2. In the dream a tiny shop has a giant's shadow behind the curtain; the owner says the shadow is his own and it is; the form asks for the size standard and he writes "small" on a page that grows larger.
3. The question I cannot answer is when a small business is not the business.
4. The demon is the shadow subcontractor — the name in front belongs to the work in back — and the fountainhead is count the employees of the prime you sign for, so the moral is read the size standard before the signature.
5. The appendix covers NAICS size standards, SBA affiliation, FAR 52.219-14 limitations on subcontracting percentages, joint-venture and mentor-protégé analysis, GAO protest timeliness (10 days after award, 5 after debrief), and the size recertification arithmetic.

### 20 · The Depo and the Data Rights — *IP in contracts*

1. Falling asleep over rights in technical data — DFARS 252.227-7013 and -7014, the -7017 assertions, SBIR data rights and their five-year tail, and the marking that must be on the deliverable.
2. In the dream I sign a drawing; the signature is invisible on the original and printed on every copy, and the customer can see only the copies.
3. The question I cannot answer is who owns the invisible signature.
4. The demon is the invisible mark — assuming rights follow the paper — and the fountainhead is that data rights are asserted in a table, not in good faith, so the moral is assert before delivery, one table per deliverable.
5. The appendix covers DFARS 252.227-7013/7014 categories (unlimited, government purpose, limited, SBIR, restricted), the -7017 assertion table, marking requirements, FAR 52.227-14, Bayh-Dole 35 USC 200–212 and march-in rights, the SBIR five-year data-rights period, and a worked assertion on one drawing package.

---

## Band 3 · Invention and brainstorming (21–30)

### 21 · The Meeting That Invented Nothing — *invention*

1. Falling asleep over structured ideation — TRIZ, morphological analysis, SCAMPER, the Pugh matrix, and the difference between a room full of nouns and a concept.
2. In the dream a conference room of people shout ideas; every idea is a noun and the nouns pile in a heap until they cover the whiteboard; a quiet man in the corner keeps picking one up and asking "what would make this fail?"
3. The question I cannot answer is how a noun becomes a concept.
4. The demon is the noun pile — quantity mistaken for invention — and the fountainhead is that a brainstorm without constraints and a matrix is a pile, so the moral is fix the function first, then the matrix.
5. The appendix runs TRIZ's contradiction table and 40 principles (segmentation, another dimension, composites), SCAMPER, Zwicky's morphological analysis with the combination product of its box, the Pugh concept-selection matrix, and one invented widget carried from contradiction to down-select.

### 22 · The Patent That Was Obvious — *patents*

1. Falling asleep over non-obviousness — 35 USC 103, KSR v. Teleflex, the teaching-suggestion-motivation test, the PHOSITA, and what counts as an unexpected result.
2. In the dream I file a patent on a hinge; the examiner holds up one object and says "combine these two references," the hinge combines, and the examiner asks where my unexpected result is.
3. The question I cannot answer is what makes a combination unexpected.
4. The demon is the obvious combination — novelty hunting without a teaching-away — and the fountainhead is that non-obviousness is an argument about unexpected results or teaching away, not a feeling, so the moral is write the unexpected result before the claims.
5. The appendix covers 35 USC 101/102/103, the Graham v. John Deere factors, KSR v. Teleflex, teaching away and unexpected results, long-felt need and commercial success, MPEP 2143, and a worked obviousness argument for and against the hinge.

### 23 · The Claim With No Anchor — *patents*

1. Falling asleep over claim construction — Phillips v. AWH, the intrinsic evidence hierarchy, 35 USC 112(b) definiteness, Nautilus, and the elastic words "about" and "substantially."
2. In the dream I argue a claim in a room whose walls keep moving; the words "about" and "substantially" expand to fill the room, and the judge says the wall is where the words end.
3. The question I cannot answer is how much "about" covers.
4. The demon is the elastic word — certainty sold in adverbs — and the fountainhead is that a claim is a fence of numerals, not adjectives, so the moral is use numbers and units in claims.
5. The appendix covers Phillips, Nautilus "reasonable certainty," Williamson v. Citrix on means-plus-function, Teva v. Sandoz, the all-elements rule, doctrine of equivalents (Warner-Jenkinson) and Festo estoppel, the vitiation doctrine, and a claim chart with real numerals.

### 24 · The Prior Art In the Drawer — *patents*

1. Falling asleep over prior art — 35 USC 102(a)(1) and (a)(2), the AIA first-inventor-to-file, the grace-period exceptions in 102(b)(1), and whether the drawer counts as the world.
2. In the dream I search an attic and find a box with my own invention inside, dated before my filing; the box has been there all along, and a clerk says it doesn't count because it was "in the drawer."
3. The question I cannot answer is when the drawer is the world.
4. The demon is the private prior — knowledge held privately is still not public — and the fountainhead is that what is public is what is searchable and dated, so the moral is date the disclosure and log the search.
5. The appendix covers 35 USC 102(a)(1)/(a)(2) and 102(b)(1)/(b)(2), printed publication, public use, the on-sale bar and Helsinn v. Teva, derivation under 102(b)(2)(C), the Paris Convention 12-month and PCT 30-month clocks, and a prior-art dating ledger.

### 25 · The Infringer in the Supply Chain — *IP licensing*

1. Falling asleep over freedom to operate — the clearance analysis, the patent in the supply chain, the indemnity clause, and exhaustion of rights when a part is lawfully sold.
2. In the dream I buy a component from a supplier; it carries a tag reading "licensed for everything except you," and the ink is visible only when held up to the smoke.
3. The question I cannot answer is whether the license is in the part or in the paper.
4. The demon is the invisible tag — assuming the supplier's license passes through — and the fountainhead is that a license is a contract, not an attribute of the part, so the moral is get the license chain in writing before the purchase order.
5. The appendix covers patent exhaustion (Impression Products v. Lexmark), field-of-use and territory licenses, sublicensing, patent indemnity and UCC 2-312 warranty, the royalty-stacking arithmetic of complementary patents, and standard-essential patents with FRAND commitments.

### 26 · The Trade Secret in the Weight — *IP*

1. Falling asleep over trade secrets against patents — the DTSA, reasonable measures, misappropriation, reverse engineering as lawful, and the economics of secrecy versus a 20-year term.
2. In the dream I lock a drawing in a safe made of glass; a man walks past taking photographs, the drawing is still there, and my boss says "now it's obvious."
3. The question I cannot answer is where the secret ends.
4. The demon is the glass safe — protection by intent instead of measure — and the fountainhead is that a trade secret is a practice, not a paper, so the moral is document access and mark the secret.
5. The appendix covers 18 USC 1836–1839, reasonable measures, the inevitable-disclosure doctrine, Kewanee Oil v. Bicron on reverse engineering, NDA mechanics, the secrecy-versus-patent expected-value comparison over 20 years, and a secret-marking checklist.

### 27 · The Obvious Next Step — *invention*

1. Falling asleep over the adjacent possible — invention versus improvement, constraints as the source of the design, and the theory of constraints asking where the bottleneck is before the feature is added.
2. In the dream I invent a new kind of door; every door in the building opens onto the same corridor, and a man says "the exit is the door you didn't add."
3. The question I cannot answer is how much of the design is just a door.
4. The demon is the new door — novelty as an end in itself — and the fountainhead is that you invent the constraint, not the feature, so the moral is list the constraint you are honoring before the feature.
5. The appendix works constraints-first design: Goldratt's five focusing steps and throughput accounting, the FAST functional diagram, value engineering with value = function ÷ cost, the Kano model, Pareto-front trade curves, and the sensitivity of the design to the binding constraint.

### 28 · The Brainstorm That Needed a Clock — *invention*

1. Falling asleep over timeboxes and divergence — the double diamond, the design sprint, and the difference between generating options and choosing one.
2. In the dream I stand in a workshop with a wall of sticky notes; every time I turn around the wall has grown a foot, the facilitator with the stopwatch is asleep, and the notes begin to crawl across the floor.
3. The question I cannot answer is when you stop generating.
4. The demon is the endless sticky note — divergence without a selection rule — and the fountainhead is that a timebox forces a decision rule, so the moral is set the clock and the criterion before the first note.
5. The appendix covers the double diamond and the five-day sprint, multi-attribute weighted scoring and its normalization, the sample size for usability (N = 1 − (1 − r)^n), the 2^k factorial design with main effects and interactions computed from the high and low averages, and the cost of delay arithmetic.

### 29 · The Pugh Matrix That Chose the Wrong One — *decision*

1. Falling asleep over concept selection — the Pugh matrix, the datum baseline, weighted scoring, and the way the weights drift when the scores do not suit.
2. In the dream I score five shoelace designs; the numbers say design 3, and every time I change the weights the numbers change, and the matrix sweats.
3. The question I cannot answer is what a ranking means when it can be made to say anything.
4. The demon is the modifiable weight — choosing the weights after the scores — and the fountainhead is that the weights and the datum are set before scoring, so the moral is pre-register the weights.
5. The appendix covers the Pugh matrix, weighted sum with Σw = 1, sensitivity analysis with a tornado chart and swing weights, AHP's 9-point Saaty scale and consistency ratio, TOPSIS, dominance and the Pareto frontier, and iso-utility lines.

### 30 · The Prototype Nobody Could Build — *design*

1. Falling asleep over the concept that looks good on paper — the white-room design that violates process, tolerance and physics, and the vendor who will not quote it.
2. In the dream a beautiful machine sits in a white room; I turn the knob and it is made of glass; the spec sheet says "TBD," and the room smells of toner.
3. The question I cannot answer is what happens when the prototype meets the vendor.
4. The demon is the white room — design detached from material and process — and the fountainhead is that every feature is a process step, so the moral is name the process and the tolerance for every feature.
5. The appendix covers DFM/DFA, tolerance stack-up worst-case (Σt) and RSS (√Σt²), ASME Y14.5-2018 datum reference frames, Ashby material selection, process selection charts, TRL, tooling amortization, and one part redesigned from unbuildable to buildable.

---

## Band 4 · Patents and IP (31–40)

### 31 · The Examiner's Second Rejection — *patents*

1. Falling asleep over prosecution — the office action, the rejection types, the response, the examiner interview, the RCE, and the appeal to the PTAB.
2. In the dream the same rejection letter arrives twice; the second time the reference is my own earlier application, and the examiner is a mirror.
3. The question I cannot answer is what happens when the obvious prior art is me.
4. The demon is the mirror citation — not reading your own record — and the fountainhead is that your own earlier filing is prior art to you unless an exception fits, so the moral is read the file history before the next claim.
5. The appendix covers 35 USC 102(a)(2) and the 102(b)(2)(C) common-ownership exception, the three-month shortened statutory period with extensions to five, RCE and PTAB appeal timelines, prosecution history disclaimer and estoppel, and the claim-status arithmetic of a real file.

### 32 · The Design Patent on a Spoon — *patents*

1. Falling asleep over design patents — ornamentality, the ordinary-observer test, and where a useful article ends and a protected look begins.
2. In the dream I hold a spoon too beautiful to use; a customer holds it upside down and says it's a fork, and the inspector says ornament and function must not be told apart.
3. The question I cannot answer is where the look ends and the useful article begins.
4. The demon is the ornamental lie — protecting the shape while pretending the function — and the fountainhead is that the look must not be dictated by function alone, so the moral is show the ornament in the drawings and keep the function in the text.
5. The appendix covers 35 USC 171, the 15-year design term, obviousness for designs (one reference, In re Rosen and In re Klein), the Egyptian Goddess ordinary-observer test, the functionality bar, the drawing requirements, the Hague System, and orthographic-view geometry.

### 33 · The Trademark That Was Merely Descriptive — *IP/trademark*

1. Falling asleep over the distinctiveness spectrum and Lanham Act §2(e) — whether a word describes the goods, and how a descriptive word acquires secondary meaning.
2. In the dream I name a product with the plainest word I can find; the examiner says the word describes the goods; I add a picture of my face and the answer is the same; the word is the product and the product is the word.
3. The question I cannot answer is how a word becomes a brand.
4. The demon is the descriptive name — confusing description with distinctiveness — and the fountainhead is that a mark is a source identifier, not a dictionary entry, so the moral is search the mark and document use in commerce.
5. The appendix covers 15 USC 1052 and the spectrum (generic, descriptive, suggestive, arbitrary, fanciful), secondary meaning and §2(f), the USPTO TEAS/TSDR search, specimens and intent-to-use, the DuPont and Polaroid confusion factors, incontestability at five years, and dilution under 15 USC 1125(c).

### 34 · The Copyright on the Spec Sheet — *IP/copyright*

1. Falling asleep over copyright in engineering documents — the idea/expression line, the merger doctrine, work made for hire, and the notice that may or may not mean anything.
2. In the dream I find a spec sheet on the copier; the copy says "all rights reserved" and the original says nothing, and a clerk tells me the original is the copy.
3. The question I cannot answer is whether the notice is the rights.
4. The demon is the reserved word — paper notice mistaken for ownership — and the fountainhead is that copyright protects expression and not the function, so the moral is mark the work and keep the license file.
5. The appendix covers 17 USC 102 and the idea/expression, merger and scenes-à-faire limits, work made for hire under §101, registration benefits under §412 and §504, fair use's four factors, Star Athletica v. Varsity on useful articles, and open-source license compatibility.

### 35 · The Patent That Covered the Math — *IP/software*

1. Falling asleep over §101 and Alice/Mayo — abstract idea plus generic computer, the inventive concept, and the improving-technology cases that survived.
2. In the dream I patent an algorithm; the examiner says "this is a thought"; I write the algorithm into a machine and the thought is still there, and the machine says the word "compute."
3. The question I cannot answer is what an inventive concept is when the math is generic.
4. The demon is the generic computer — the abstraction machine — and the fountainhead is that you claim the improvement in the machine, not the idea, so the moral is write the technical improvement in the spec before the claim.
5. The appendix covers Alice Corp. v. CLS Bank, Mayo v. Prometheus, the two-step framework, Enfish, DDR Holdings, Finjan, Berkheimer v. HP on factual questions, the 2019 PEG's 56 examples, MPEP 2106, the Bilski machine-or-transformation test, and a worked §101 analysis.

### 36 · The Provisional That Was Too Provisional — *patents*

1. Falling asleep over priority — the provisional's 12-month window, the written-description requirement, enablement, antecedent basis, and the difference between a receipt and a disclosure.
2. In the dream I file a one-page provisional and the year burns down to a day; when I file the nonprovisional the only new thing is an idea, and the examiner says the idea wasn't in the first one.
3. The question I cannot answer is what the provisional actually taught.
4. The demon is the placeholder — a filing date without a disclosure — and the fountainhead is that priority is measured in words and figures, not in a receipt, so the moral is write the provisional like the nonprovisional you will need.
5. The appendix covers 35 USC 119(e), the 12-month window, 35 USC 112(a) written description and enablement, Ariad v. Eli Lilly, Lockwood v. American Airlines on new matter, Paris 12-month and PCT 30-month deadlines, the 18-month publication, and the priority chain arithmetic.

### 37 · The Infringement Chart with One Row — *patents/litigation*

1. Falling asleep over claim charts and damages — literal infringement against the doctrine of equivalents, the all-elements rule, Panduit lost profits, and the fifteen Georgia-Pacific factors.
2. In the dream a patent has one claim and the infringer one product; the lawyer draws two columns; every element is met but the last, and that element has a substitute doing substantially the same function in substantially the same way for substantially the same result.
3. The question I cannot answer is whether substantially the same is the same.
4. The demon is the chart's missing row — equivalence stretched to fill a gap — and the fountainhead is that every element must be present literally or by equivalent, with prosecution history holding a veto, so the moral is chart the claim element by element before the demand letter.
5. The appendix covers Phillips construction, the all-elements rule, Warner-Jenkinson and element-by-element equivalence, Festo estoppel, vitiation, means-plus-function under 112(f), Panduit's four factors, the Georgia-Pacific factors, Uniloc v. Microsoft rejecting the 25% rule, and Halo v. Pulse on willfulness.

### 38 · The License That Wrote Its Own Terms — *IP licensing*

1. Falling asleep over license drafting — the grant clause, field of use, exclusivity, milestones, royalties, audit rights, termination and surviving terms, and the "agree to agree."
2. In the dream a two-page license grows a page each time I read it; the new page is always the one I did not negotiate, and the signature page is at an end I cannot find.
3. The question I cannot answer is which terms I actually agreed to.
4. The demon is the growing page — the unread term that arrives by boilerplate — and the fountainhead is that every obligation has a number, a date and an owner, so the moral is redline every license and keep the term sheet.
5. The appendix covers license anatomy, patent license versus assignment under 35 USC 261, sublicensing, field-of-use, running royalties versus paid-up, milestones and minimums, audit rights, and the NPV arithmetic of a royalty stream at a stated discount rate.

### 39 · The Open Source That Was Not Free — *IP/software*

1. Falling asleep over open-source licenses — the Apache patent grant, GPLv3's patent and source terms, contributor license agreements, and the standards-essential FRAND promise.
2. In the dream I download a library "for free"; the library has a clause that waits until my product ships, and on the ship date the clause appears in the hold and says "you promised."
3. The question I cannot answer is what I promised when I used the free thing.
4. The demon is the free download — the obligation you did not read — and the fountainhead is that the license is the product, so the moral is read the license and record the version.
5. The appendix covers MIT/BSD-3 and Apache-2.0 (patent grant §3, termination, NOTICE), GPLv2/v3 copyleft and patent terms, LGPL/AGPL, SPDX and SBOM practice, ETSI/IEEE FRAND, the compatibility matrix, and the termination triggers in one worked compliance review.

### 40 · The Patent Portfolio Nobody Found — *IP strategy*

1. Falling asleep over a patent portfolio — landscape and citation analysis, claim coverage of a roadmap, the cost of a family, annuities and the 20-year term.
2. In the dream a fortress is built of paper bricks; a man asks for the key; the key is a patent number and it opens one brick, and the fortress is a stack of paper.
3. The question I cannot answer is which brick bears the load.
4. The demon is the paper fortress — patents filed for count rather than for a claim that reads on a product — and the fountainhead is that a portfolio is a set of claims that read on a roadmap, not a wall, so the moral is name the product claim and the year.
5. The appendix covers patent landscaping, citation analysis, claim coverage mapping, US filing fees for large/small/micro entities, PCT and EP costs, PTA and PTE, annuity/renewal schedules, real-options valuation of a patent, and a portfolio scorecard keyed to S-curves.

---

## Band 5 · FMEA and reliability (41–50)

### 41 · The Failure That Had No Mode — *FMEA*

1. Falling asleep over a failure review board — item, function, failure mode, effect, cause, controls, and the severity/occurrence/detection scores that turn into an action priority.
2. In the dream every failure is "operator error"; the operator's chair is empty, and the board points at the chair and calls it a cause.
3. The question I cannot answer is what failure mode is hiding inside the phrase "operator error."
4. The demon is operator error — naming a symptom as a cause — and the fountainhead is that a failure mode is a mechanism with a number, so the moral is write the mechanism or leave it blank.
5. The appendix covers the AIAG-VDA FMEA 2019 seven-step, severity/occurrence/detection 1–10 scales, the Action Priority table against RPN = S × O × D, MIL-STD-1629A FMECA criticality, failure rate estimation from field data, and the binomial and Weibull ways to score occurrence.

### 42 · The Single Point Named Fred — *reliability*

1. Falling asleep over redundancy — series and parallel reliability, the failure rate λ, MTBF = 1/λ, common-cause failures, and the beta-factor model.
2. In the dream a launch console has two of everything; the two buttons share one wire, the wire is named Fred, and when Fred fails both buttons fail.
3. The question I cannot answer is what the reliability of two is when the two are not two.
4. The demon is the shared wire — redundancy that is not — and the fountainhead is that common cause defeats parallel paths, so the moral is list the shared elements and test each.
5. The appendix works R_series = ∏R_i, R_parallel = 1 − ∏(1 − R_i), the exponential R(t) = e^(−λt), the bathtub curve, IEC 61078 reliability block diagrams, IEC 61025 fault trees with minimal cut sets, availability A = MTBF/(MTBF + MTTR), 1oo2/2oo3 math, and the β-factor arithmetic.

### 43 · The Halt Without a Hass — *reliability testing*

1. Falling asleep over accelerated testing — HALT and HASS, thermal and vibration stress, combined environments, and what an accelerated test can and cannot prove.
2. In the dream a test chamber gets hotter only when I am not looking; the item fails only when I look away; the test report says "passed."
3. The question I cannot answer is what happened in the unobserved chamber.
4. The demon is the unobserved chamber — a test run under a witness's eye — and the fountainhead is that an unrecorded test is an opinion, so the moral is log the stress profile and the time to failure.
5. The appendix covers HALT/HASS, the Arrhenius acceleration factor exp[(Ea/k)(1/T1 − 1/T2)], Coffin-Manson for thermal cycling, Miner's rule for cumulative damage, stress-strength interference, the random-vibration Grms, the Weibull fit to the failures, and the rule-of-three confidence bound on zero failures in n samples.

### 44 · The Bearing That Died at the Same Hour — *root cause*

1. Falling asleep over failure analysis — the Weibull slope, the characteristic life, the bearing L10 life, oil-film thickness, and the difference between infant mortality, random and wear-out.
2. In the dream a row of identical bearings all seize at 2:14 a.m.; the clock is the same on every wall and the machine is otherwise perfect.
3. The question I cannot answer is what repeats when nothing should.
4. The demon is the same hour — a shared cause hidden in one part — and the fountainhead is that the shape of the failure-time distribution names the mechanism, so the moral is fit the Weibull before the theory.
5. The appendix covers Weibull F(t) = 1 − e^(−(t/η)^β), the hazard h(t) = (β/η)(t/η)^(β−1), η at 63.2%, L10 and B10 life, bearing life L10 = (C/P)^p × 10^6 rev with p = 3 ball and 10/3 roller, ISO 281, EHL film ratio λ = h/σ, and a worked fit to the 2:14 failures.

### 45 · The Fault Tree That Hid the Root — *fault tree*

1. Falling asleep over fault tree analysis — the top event, the AND/OR gates, minimal cut sets, and importance measures (Birnbaum, Fussell-Vesely).
2. In the dream a fault tree is drawn on a wall; every event below the top event is "human"; the lowest leaves are blank, and a janitor sweeps the leaves into a heap and the top event happens again.
3. The question I cannot answer is what a tree is when the leaves are blank.
4. The demon is the empty leaf — a tree without basic events — and the fountainhead is that a top event is quantified by its cut sets, so the moral is name the bottom events with a mechanism.
5. The appendix covers IEC 61025, Boolean algebra, the MOCUS algorithm for minimal cut sets, P(top) = 1 − ∏(1 − ∏p_i), Birnbaum and Fussell-Vesely importance, RAW, common-cause beta, and a worked tree quantified to a number.

### 46 · The Redundancy That Added a Failure — *systems*

1. Falling asleep over redundancy and common-mode design — two pumps, one valve, one control board, and the isolation that was supposed to make them independent.
2. In the dream I build two of everything to be safe; the two share a control board and a power supply, the control board fails and asks the pump for help, and both are silent.
3. The question I cannot answer is when redundancy makes a system worse.
4. The demon is the shared control board — the safety system carrying the risk — and the fountainhead is that redundancy must be independent in source, path and control, so the moral is draw the common elements and add a barrier.
5. The appendix covers RBD and FTA with common cause, active parallel, standby redundancy, k-out-of-n: R(k,n) = Σ C(n,i) R^i (1 − R)^(n−i), the Markov model of a repairable system with repair rate μ, availability from λ and μ, and the SPOF checklist.

### 47 · The Vendor's FMEA Was a Brochure — *supplier quality*

1. Falling asleep over the supplier's process FMEA, PPAP, the control plan, the process flow, and the difference between a purchased part and purchased confidence.
2. In the dream the supplier's FMEA arrives as one page reading "no known failures"; I shake the page and a tiny line falls out saying "see appendix"; there is no appendix.
3. The question I cannot answer is who owns the failure knowledge.
4. The demon is the brochure FMEA — the purchased confidence — and the fountainhead is that the failure modes live with the people who touch the process, so the moral is demand the process FMEA and control plan as contract deliverables.
5. The appendix covers AIAG PPAP submission levels, the process flow and PFMEA and control plan, measurement systems analysis with %GRR under 10/10–30/over 30, SPC with Cp = (USL − LSL)/6σ and Cpk, AQL sampling to ANSI/ASQ Z1.4 and zero-acceptance C=0, and verification versus validation.

### 48 · The Test That Passed Because It Was Wrong — *verification*

1. Falling asleep over verification and validation — measuring the wrong thing, choosing the criterion after the data, and the confidence of a very small sample.
2. In the dream a test rig passes everything; when I ask what it measures the answer is "the last test"; the gauge has no units and the dial is painted on.
3. The question I cannot answer is what passing means when the instrument is a painting.
4. The demon is the painted dial — the metric that cannot fail — and the fountainhead is that a test is a falsifier or it is a ceremony, so the moral is write the acceptance criterion first.
5. The appendix covers type I/II error with α and β, power 1 − β, sample size for a proportion (n = z²p(1 − p)/e², about 384 at 5% margin), the rule of three (zero in n gives a 95% bound near 3/n), the GUM combined uncertainty u_c = √Σu_i² with coverage k = 2, calibration traceability, and the guard-band decision rule.

### 49 · The FMEA That Nobody Reopened — *configuration*

1. Falling asleep over the living FMEA — configuration control, the engineering change proposal, the revision block, and the safety document that is not a revision of the drawing.
2. In the dream the FMEA is a book on a shelf; the design changes every Monday; the book is updated by a man who cannot find the shelf; the shelf is on fire and the pages are in a drawer.
3. The question I cannot answer is how the document moves with the design.
4. The demon is the shelf book — safety analysis outside configuration control — and the fountainhead is that the FMEA is a revision of the drawing, not a bound report, so the moral is link each failure mode to the drawing revision.
5. The appendix covers configuration management to EIA-649 and MIL-HDBK-61A, the ECR/ECO flow, revision blocks and effectivity, item identification, the traceability matrix from requirement to failure mode to test, and the cost of late change across the review gates.

### 50 · The Two Failures That Were One — *FRACAS*

1. Falling asleep over failure reporting — FRACAS, 8D, CAPA, the difference between closing a ticket and closing a cause, and the recurrence count.
2. In the dream I close a failure ticket and the same ticket opens again with a new number; the customer is the same customer, and the fix is a note in the margin.
3. The question I cannot answer is how many unique failures are the same failure.
4. The demon is the new ticket number — counting closures instead of causes — and the fountainhead is that the fix is the mechanism, not the disposition, so the moral is close on the mechanism and check the recurrence count.
5. The appendix covers FRACAS, the 8D steps D0–D8, CAPA, the five whys and the Ishikawa fishbone, Pareto 80/20, the Poisson recurrence rate over time, the Duane and Crow-AMSAA reliability-growth models, and the difference between correction and corrective action.

---

## Band 6 · What-ifs, red team, wargaming (51–60)

### 51 · The Wargame That Was Too Fair — *what-if*

1. Falling asleep over wargaming — free play against seminar play, the red cell, the COA, and the rule that the red team must actually want you to lose.
2. In the dream a chessboard has both sides the same colour; I move first, the pieces move themselves back, and my opponent is me.
3. The question I cannot answer is how you lose when everyone agrees.
4. The demon is the same-colour board — a wargame with no adversary — and the fountainhead is that the red team's victory condition must be real, so the moral is write the red win condition before the game.
5. The appendix covers the Perla wargaming framework, COA development, Lanchester's linear and quadratic laws with the parabola invariant, Hughes's salvo model, search theory, minimax and mixed-strategy Nash, and the payoff matrix of a worked engagement.

### 52 · The What-If That Had No Number — *risk*

1. Falling asleep over the risk register — probability times consequence, the risk matrix, aleatory against epistemic uncertainty, and the cell marked "everything."
2. In the dream a risk matrix hangs on the wall; every cell is empty except one that says "everything"; I put a number in the cell and it says "not that"; the wall is a mirror.
3. The question I cannot answer is what the probability of "everything" is.
4. The demon is the everything cell — the risk that cannot be scored — and the fountainhead is that a risk has a scenario, a probability and a consequence or it is a feeling, so the moral is split the risk until it can be scored.
5. The appendix covers expected loss P × C, MIL-STD-882E severity 1–5 and probability levels, the bow-tie diagram, ALARP, Monte Carlo propagation, decision trees with EVPI, epistemic and aleatory distinction, and tail risk from a Pareto fit.

### 53 · The Scenario That Had a Wrong Map — *what-if*

1. Falling asleep over scenario planning — the 2×2 matrix of two critical uncertainties, the predetermined elements, the cone of plausibility, and the assumptions that never move.
2. In the dream a map has four corners and a road that runs off the paper; I walk it and each corner is the same corner from another side, and the compass needle is a paper clip.
3. The question I cannot answer is what a scenario is when the map is folded.
4. The demon is the paper-clip compass — scenarios built on fixed assumptions — and the fountainhead is that two critical uncertainties make the quadrants, so the moral is date every scenario and name the uncertainties.
5. The appendix covers Schwartz's scenario steps, the 2×2 and 2×3 matrices, the cross-impact matrix, the Delphi method, scenario weighting from elicited probabilities, the Brier score for calibration, and the base rates that anchor the cone.

### 54 · The Pre-Mortem That Came True — *red team*

1. Falling asleep over the pre-mortem — prospective hindsight, the planning fallacy, the reference class, and the meeting where everyone knows how the project fails and nobody dates it.
2. In the dream I call the meeting and say the project has already failed; the team laughs, each laugh is a cause, the list of causes covers the wall, and the wall is the schedule.
3. The question I cannot answer is how they saw it and did nothing.
4. The demon is the laughing wall — a pre-mortem treated as a deliverable — and the fountainhead is that a pre-mortem ends in a decision, not a list, so the moral is convert the top three causes into dates and owners.
5. The appendix covers the pre-mortem and prospective hindsight, the planning fallacy and reference-class forecasting, the PERT estimate te = (a + 4m + b)/6 with σ = (b − a)/6, critical path, the sunk-cost fallacy, and the expected cost of the top three risks on a calendar.

### 55 · The Experiment That Proved What It Assumed — *what-if*

1. Falling asleep over designed experiments — the confounder, randomisation, blocking, the 2^k factorial, and the difference between a demonstration and a test.
2. In the dream a lab has one door; I enter and the experiment proves the hypothesis; the door opens onto the same lab; I enter with the opposite hypothesis and it proves that too, and the equipment is a mirror.
3. The question I cannot answer is what made the result.
4. The demon is the mirror lab — the experiment without a control — and the fountainhead is that you change one factor at a time and randomise the rest or you have measured yourself, so the moral is write the control and the randomisation before the run.
5. The appendix covers 2^k factorials with main effect and interaction from the high/low averages, the t-test and ANOVA F = MS_between/MS_within, p-value and power, causal inference with DAGs and the backdoor criterion, instrumental variables, difference-in-differences, and Simpson's paradox.

### 56 · The Map Room with No Adversary — *red team*

1. Falling asleep over adversarial design — the threat model, the attack tree, cost-to-attack against cost-to-defend, and the security of a wall designed for guests.
2. In the dream I design a castle wall; each morning a new gate appears; the gate is the one I designed for a guest, the guest never comes, and the enemy uses the gate.
3. The question I cannot answer is who the gate is for.
4. The demon is the guest gate — a threat model written for friends — and the fountainhead is that the adversary reads your spec, so the moral is write the attack tree before the architecture.
5. The appendix covers STRIDE threat modelling, attack trees with AND/OR and cost-to-attack, the cyber kill chain's seven stages, MITRE ATT&CK, the attack surface, security economics with expected loss = asset × vulnerability × threat, and the ROI of a control.

### 57 · The Second-Order What-If — *systems thinking*

1. Falling asleep over feedback loops — the cobra effect, Goodhart's law, the fixes that fail, and the difference between a patch and a system response.
2. In the dream I fix a leak in a boat and the boat sinks faster; the bailer is a sieve; each time I fix one leak the water rises to the next; a man says "the boat is thirsty."
3. The question I cannot answer is what feedback the fix created.
4. The demon is the thirsty boat — the local fix and the system response — and the fountainhead is that you name the loop before you place the patch, so the moral is draw the loop and date the measure.
5. The appendix covers system dynamics stocks and flows with dS/dt = inflow − outflow, causal loop diagrams and the archetypes (fixes that fail, shifting the burden, limits to growth), logistic growth dN/dt = rN(1 − N/K), Lotka-Volterra, delay-driven oscillation, and Goodhart's distortion arithmetic.

### 58 · The Tabletop with No Dice — *wargaming*

1. Falling asleep over the tabletop exercise — the action-reaction chain, the non-kinetic effects, and the logistics tail that decides the plan.
2. In the dream a tabletop map has tokens, every token is a truck, the trucks move and the fuel never does; when I ask about fuel the table tilts and the tokens slide off.
3. The question I cannot answer is what the plan is without the truck.
4. The demon is the sliding token — the plan that ignores the logistics tail — and the fountainhead is that the tooth-to-tail ratio is the plan, so the moral is count the consumables before the maneuver.
5. The appendix covers classes of supply, consumption rates, stockage math with safety stock zσ√L, the EOQ Wilson formula Q = √(2DS/H), the reorder point dL + SS, Little's law L = λW, M/M/c repair queues, MTTR and availability, and the sustainment arithmetic of one movement.

### 59 · The Honest Broker's Question — *analysis*

1. Falling asleep over the honest-broker question — "what would change your mind?" — and the difference between a judgment and an unfalsifiable stance.
2. In the dream a man in a suit asks what would change my mind; I give an answer; he writes it down, and the answer is a word that is already true.
3. The question I cannot answer is what would actually change it.
4. The demon is the unfalsifiable estimate — a judgment that cannot lose — and the fountainhead is that every judgment gets a dated disconfirmer, so the moral is write the falsifier and the date it would arrive.
5. The appendix covers falsifiability, Bayes factors, the disconfirmation matrix, confidence versus probability, tripwire thresholds, the Brier score decomposition into reliability, resolution and uncertainty, the Murphy skill score, and the ROC area under the curve.

### 60 · The "Just In Case" That Built a Warehouse — *what-if/logistics*

1. Falling asleep over contingency stock — just-in-case against just-in-time, the carrying cost, the critical fractile, and the difference between a hedge and a hoard.
2. In the dream I hide a spare of everything behind a door; the door is a warehouse; each spare is a copy of me; a clerk asks which one is the real one and I point at the shelf.
3. The question I cannot answer is what the holding cost of certainty is.
4. The demon is the spare of everything — hedging without a number — and the fountainhead is that a contingency needs a probability and a carrying cost, so the moral is price the hedge and date the trigger.
5. The appendix covers safety stock zσ_d√L, the newsvendor critical fractile C_u/(C_o + C_u), EOQ, ABC analysis, carrying cost at 20–30% a year, risk pooling with √N, spares for repairable systems, Palm's theorem, and the total cost of ownership arithmetic.

---

## Band 7 · Manufacturability (61–70)

### 61 · The Part That Could Not Be Machined — *DFM*

1. Falling asleep over design for manufacturability — the tool radius, the inside corner, the undercut, the setup count, and the machinist's flat "no."
2. In the dream a part has an inside corner like a razor; the machinist says the corner is a knife and the knife is not a feature; the drawing is beautiful and unmakeable, and the only line I can hold is the dimension line.
3. The question I cannot answer is what makes a shape manufacturable.
4. The demon is the razor corner — design for the drawing instead of the tool — and the fountainhead is that the cutter has a radius, the die has a draft and the process has a tolerance, so the moral is name the process and the cutter for every feature.
5. The appendix covers DFM, tool radius against corner radius, minimum wall thickness, injection draft 1–3°, setup count and cost per feature, ASME Y14.5 GD&T and datum reference frames, worst-case and RSS stack-up, Cp and Cpk with the 1.33 target, and one part redrawn for the mill.

### 62 · The Weld That Pulled — *fabrication*

1. Falling asleep over welding distortion — residual stress, the heat-affected zone, preheat and interpass temperature, and the sequence of heat as a design variable.
2. In the dream a steel frame is welded true and then walks; the corners pull in; the machinist measures the same length twice and it changes; the jig is on fire.
3. The question I cannot answer is what warp is when the drawing says square.
4. The demon is the walking frame — ignoring the thermal history — and the fountainhead is that the sequence of heat is a design, so the moral is number the weld sequence and the preheat.
5. The appendix covers α for steel near 12×10^−6/°C, ΔL = α L ΔT (12 mm on a 1000 mm member at a 1000 °C swing), residual stress and angular/bowing distortion, backstep and balanced sequences, preheat and low-hydrogen electrodes under AWS D1.1, fillet throat 0.707 × leg, PWHT, and the repair cost of a rework.

### 63 · The Mold That Cost a Draft — *plastics manufacturing*

1. Falling asleep over injection molding — draft, wall thickness, ribs, sink, cooling time, gate location, tonnage, and the part that stays in the mold.
2. In the dream a plastic part has a perfect vertical wall; the mold opens and the part stays; the ejector pins push through the part's own face, and the vendor says "the draft is the draw."
3. The question I cannot answer is how to make a part that cannot leave the mold.
4. The demon is the vertical wall — a shape that ignores the draw direction — and the fountainhead is that the mold is a two-part story, pull and cool, so the moral is draw the parting line and the draft on the sketch.
5. The appendix covers draft 0.5–2°, uniform walls of 1–3 mm, ribs at 0.5–0.6 of the wall, cooling time from t²/(π²α) times the log term, clamp tonnage F = A × P/1000 at 300–800 bar, shrinkage 0.5–2%, weld lines, gate placement, and a cycle-time and cost-per-shot calculation.

### 64 · The Thread That Stripped — *fasteners*

1. Falling asleep over bolted joints — preload, the nut factor K, thread engagement, proof load, joint stiffness, and the torque wrench as a proxy for a force it never measures.
2. In the dream I tighten a bolt until it says "no"; the wrench reads a number that is not a torque; the bolt is the only thing holding the room together and the room is a tomb.
3. The question I cannot answer is what a tight bolt is.
4. The demon is the wrench number — torque mistaken for preload — and the fountainhead is that a bolt is a spring, preloaded, and the joint is a system, so the moral is specify the preload and the lubrication, not just the torque.
5. The appendix covers F_i = T/(K d) with K ≈ 0.2 dry and 0.15 lubricated, 75–90% of proof, joint stiffness and the load factor, Goodman and Gerber fatigue, thread shear stripping and the 1.5d engagement, ISO 898 class 8.8/10.9 and SAE grades, the ±25% torque scatter, turn-of-nut and torque-angle tightening, and a worked preload stack.

### 65 · The Tolerance That Ate the Assembly — *GD&T*

1. Falling asleep over tolerance stack-up — the datum reference frame, position tolerance at MMC, bonus tolerance, the virtual condition, and five plates that are each in tolerance and wrong together.
2. In the dream a stack of five plates is too thick; every plate is correct and the stack is wrong; the gauge says the plates are fine, and the gauge is a ruler with no marks.
3. The question I cannot answer is whose tolerance the stack is.
4. The demon is the ruler without marks — tolerances that never add — and the fountainhead is that the assembly tolerance is a sum and the datum is decided first, so the moral is compute the stack before the print is released.
5. The appendix works worst-case T = Σt_i against RSS T = √(Σt_i²), ASME Y14.5-2018 datums A/B/C, the MMC bonus (t + MMC − actual), virtual condition VC = MMC + geometric tolerance, functional gauging, Rule #1 envelope, and the five-plate stack worked both ways.

### 66 · The Surface That Was Too Smooth — *metrology*

1. Falling asleep over surface finish — Ra, Rz, Rq, the stylus cutoff, waviness against roughness, and a spec that says "smooth" without a function.
2. In the dream a mirror surface cannot hold paint; the paint slides off; the painter says "the surface is perfect, that's the problem," and the mirrored room does not reflect me.
3. The question I cannot answer is what smooth is for.
4. The demon is the perfect surface — finish without function — and the fountainhead is that the spec is a function (lubrication, adhesion, sealing), not a number, so the moral is name the function and the units of Ra and Rz.
5. The appendix covers ISO 4287/4288 and ASME B46.1 surface texture, Ra/Rz/Rq and the sampling length and cutoff, roughness versus waviness versus form, the tribology Stribeck curve and λ = h/σ, wetting and contact angle for adhesion, the stylus-tip and filter limits under ISO 16610, and one coating-adhesion surface prep.

### 67 · The Line That Ran Out of Parts — *production*

1. Falling asleep over line balancing — takt time, the bottleneck, the buffer, the andon, kanban, WIP, and the line that runs faster than its slowest supply.
2. In the dream a factory line waits at every station for the same part; the part is a small box with no label; the line runs faster and the box stays; the foreman shouts "hurry up" at the pace of the empty belt.
3. The question I cannot answer is what the rate of the line is when the bottleneck is not the machine.
4. The demon is the unlabeled box — the bottleneck in the supply chain, not on the floor — and the fountainhead is that the line's rate is the bottleneck's rate, so the moral is find the bottleneck and count the buffer.
5. The appendix covers Goldratt's five focusing steps, takt = available time ÷ demand, line-balance efficiency = Σtask times ÷ (n × cycle time), Little's law, WIP, drum-buffer-rope, kanban card count from demand × lead time ÷ container, OEE = availability × performance × quality, and the six big losses.

### 68 · The Inspection That Missed the Part — *quality*

1. Falling asleep over acceptance sampling — the AQL, the code letter, the acceptance number, the operating characteristic curve, producer's and consumer's risk, and the assumption that looking equals controlling.
2. In the dream I inspect every part through a glass lens; the lens sees every part as perfect; the one bad part is behind the inspector, and the inspector is me.
3. The question I cannot answer is what fraction of defects 100% inspection catches.
4. The demon is the perfect lens — the belief that looking is controlling — and the fountainhead is that inspection is a sample and a probability while the process makes the quality, so the moral is control the process and verify with a gauge.
5. The appendix covers ANSI/ASQ Z1.4 and ISO 2859-1 sampling, the AQL, code letters, Ac/Re, the OC curve Pa = P(d ≤ Ac), hypergeometric against binomial, producer's and consumer's risk, the rule of three for zero defectives, AOQ and AOQL, and the documented effectiveness of 100% inspection well below 100%.

### 69 · The Drawing That Had No Revision — *configuration*

1. Falling asleep over the revision block — the red-line, as-built against as-designed, the bill of materials, the phantom BOM, and the part called "same."
2. In the dream a drawing has no revision block; the parts all carry one number; the BOM lists a part called "same"; the shop builds from memory and memory builds a different part.
3. The question I cannot answer is what the configuration of "same" is.
4. The demon is the part called same — configuration without a baseline — and the fountainhead is that the revision is a date and a reason and the baseline is the contract, so the moral is stamp every change and count the BOM.
5. The appendix covers EIA-649 and MIL-HDBK-61A configuration management, EBOM against MBOM and the phantom BOM, revision letters and effectivity by date or serial, the change request/order flow, ASME Y14.100 and Y14.5, AS9102 first-article inspection, PPAP, and the cost-of-change curve across the phases.

### 70 · The Supplier Who Was the Only One — *supply chain*

1. Falling asleep over sole-source risk — the second source, the technical data package, build-to-print, make-versus-buy, tooling ownership, and the one door.
2. In the dream a supplier has one door and one machine; I ask for a second source and the door is the machine; the machine makes the door.
3. The question I cannot answer is what the cost of the only supplier is.
4. The demon is the one-door supplier — single-sourced, with the source as the risk — and the fountainhead is that a second source is a process (tooling, data rights, qualification) and not a phone call, so the moral is list the sole sources and name the exit.
5. The appendix covers the technical data package, build-to-print qualification, PPAP and first article, relevant-cost make-versus-buy with NPV, tooling amortisation, should-cost modelling, EOQ lot sizing, supplier criticality from FMECA, and the break-even between dual-source investment and expected loss P × C.

---

## Band 8 · Machines, trades, materials, energy (71–80)

### 71 · The Motor That Was Too Small — *electrical*

1. Falling asleep over motor sizing — torque, the duty cycle, the VFD, the service factor, and the difference between "it runs" and "it runs at temperature."
2. In the dream a motor drives a door that gets heavier every night; the motor runs and the door creaks; the motor is warm in the memory of the dream, and the nameplate shows a number I cannot read.
3. The question I cannot answer is what the load is.
4. The demon is the running motor — starting mistaken for sizing — and the fountainhead is that torque is the requirement and not the wattage, so the moral is measure the load and then add the margin.
5. The appendix works P = Tω with ω = 2πN/60, the acceleration torque T = Jα + T_load, HP = T(lb-ft) × N/5252, NEMA design B and the service factor, efficiency and temperature rise, V/f control and the torque limit, locked-rotor against full-load current, insulation class, and a worked fan-and-door sizing.

### 72 · The Circuit That Grounded Itself — *electrical*

1. Falling asleep over grounding and bonding — neutral against ground, the separately derived system, the ground-fault loop, the GFCI trip, and the assumption that the ground is a dump.
2. In the dream a wire touches the case of a tool and the case touches a hand; the hand feels nothing; the meter says the case is hot and the ground says zero, and the ground is a wire with a label I cannot read.
3. The question I cannot answer is where the current went.
4. The demon is the labelled ground — trust in a wire not traced — and the fountainhead is that the fault path is a loop, an impedance and a time, so the moral is trace the bond and test the trip.
5. The appendix covers NEC 250 grounding and bonding (250.4 general requirements, the 250.66 conductor table), the fault-loop impedance Z_s, the time-current curve of the overcurrent device, touch voltage, the 4–6 mA Class A GFCI trip, voltage drop 2LIR, body resistance near 1 kΩ wet, the 30 mA let-go threshold, and one traced fault path.

### 73 · The Valve That Would Not Open — *hydraulics*

1. Falling asleep over pressure and flow — the system curve, the pump curve, the valve Cv, NPSH, cavitation, and the difference between pressure on a gauge and flow in a pipe.
2. In the dream a valve opens when I do not want it and closes when I do; the pipe is full of air; the gauge reads a number in a language I cannot read, and the fluid is the dream.
3. The question I cannot answer is what the flow is when the pump says the pressure is right.
4. The demon is the air in the pipe — ignoring the medium and the losses — and the fountainhead is that pressure is not flow and flow needs a path, so the moral is state the flow, the medium and the loss.
5. The appendix works P = F/A, Q = vA, continuity A1v1 = A2v2, Bernoulli, Darcy-Weisbach h_f = f(L/D)(v²/2g) with the Moody chart, Hazen-Williams, the pump and system curves meeting at the operating point, NPSH_a against NPSH_r, the valve Cv relation Q = Cv√(ΔP/SG), and a worked circuit.

### 74 · The House That Breathed Cold — *building science*

1. Falling asleep over heat transfer and air sealing — R-values, thermal bridging, the stack effect, dew point, the blower door, and HVAC sized from a load calculation rather than a guess.
2. In the dream the wind comes through a wall that is not torn; I chase a draft and find a line of light; the line of light is a stud and the stud is a bridge, and the house is the room is the doorway.
3. The question I cannot answer is where the heat is going.
4. The demon is the light through the wall — the invisible thermal bridge — and the fountainhead is that heat flows the whole path, R at the surface, and air carries more than conduction, so the moral is measure the envelope before buying the furnace.
5. The appendix covers conduction Q = UAΔT with U = 1/R, bridge arithmetic on studs, infiltration Q = 0.018 × cfm × ΔT, the blower door ACH50 and the 50-to-natural conversion, the dew point from psychrometrics, Manual J design temperatures at the 99%/1% points, duct static pressure and friction rate, bath exhaust 50–110 cfm, combustion air and backdrafting, and the numbers.

### 75 · The Truck That Would Not Brake — *mechanical*

1. Falling asleep over brakes — hydraulic pressure, friction, the stopping distance v²/2μg, weight transfer, brake bias, fade and the boiling point of the fluid.
2. In the dream a truck rolls down a hill that gets steeper each time I look; I press the pedal and it goes to the floor; the route home is a map of the same hill, and the emergency brake is a rope.
3. The question I cannot answer is what stops the truck.
4. The demon is the floor pedal — belief in the lever — and the fountainhead is that stopping distance is speed squared, friction and time, so the moral is check the brakes at the top of the hill.
5. The appendix works reaction distance at 1.5 s plus v²/(2μg) at μ = 0.7 dry, weight transfer and brake force distribution, brake torque T = F × r, hydraulic P = F/A, DOT 3 and DOT 4 wet and dry boiling points, kinetic energy ½mv² and the heat in a descent, brake power Fv, the friction circle, slip ratio and ABS, and the stopping distance at 60 mph.

### 76 · The Gear That Was in a Hurry — *mechanical*

1. Falling asleep over gear trains — the ratio, pitch-line velocity, bending and pitting, backlash, helix angle, the planetary set and the efficiency of a mesh.
2. In the dream the last gear turns the first; the small gear is the same as the big gear; the ratio is one and the load is the world, and the answer is a number that turns.
3. The question I cannot answer is what the ratio is.
4. The demon is the gear that turns itself — the transmission without a load — and the fountainhead is that the ratio is teeth, not size, and torque costs speed, so the moral is write the ratio and the load.
5. The appendix works ω_out/ω_in = N_in/N_out and T_out = T_in × ratio × η, involute geometry d = mN, the Lewis bending stress σ = W/(bmY), AGMA 2001 bending and pitting, helix thrust, the planetary ratio with the ring fixed, mesh efficiency (98–99% spur, worm self-locking below the friction angle), reflected inertia J_eq, and the service factor.

### 77 · The Wire That Glowed in the Wrong Place — *electrical*

1. Falling asleep over ampacity — the insulation temperature rating, derating for bundling and ambient, the breaker's trip curve, and heat at a connection that is not the wire.
2. In the dream a wire is cool in the wall and hot at the lamp; the lamp is not lit; the heat is at the connection I cannot see, and the wall is warm and the wall is not the wire.
3. The question I cannot answer is where the heat is.
4. The demon is the warm wall — dissipation at the bad joint — and the fountainhead is that heat is I²R and a bad joint is a resistor, so the moral is torque the lugs and measure the drop.
5. The appendix covers NEC 310.16 ampacity and 310.15 derating, voltage drop 2LIR with 12 AWG copper near 1.93 Ω/1000 ft, contact resistance and connector watts, the breaker thermal/magnetic curve, the 80% continuous-load rule, aluminium creep and the antioxidant pigtail, and a worked 20 A branch circuit.

### 78 · The Foam That Held the Heat — *thermal*

1. Falling asleep over insulation and draft — R-value per inch, thermal bridging, the vapour plane, stove clearances and the chimney's draft as a pressure difference.
2. In the dream a wood stove burns cold; the flame goes the wrong way; the chimney draws from the room; the room is sealed and the stove suffocates, and the fire is a mirror of the house.
3. The question I cannot answer is where the air comes from.
4. The demon is the sealed room — a stove without makeup air — and the fountainhead is that a fire is a pressure difference and the house is part of the chimney, so the moral is give the fire its own air and check the draft.
5. The appendix covers wood combustion stoichiometry near 5–6 lb of air per lb of wood, the draft ΔP = ghρ(T_out − T_in)/T, flue sizing, house depressurisation from exhaust fans, CO and incomplete combustion, NFPA 211 clearances, R-values per inch for fibreglass, mineral wool and foam, the 20% moisture target, EPA stove limits, and a worked draft estimate.

### 79 · The Battery That Died in the Cold — *energy storage*

1. Falling asleep over batteries — Peukert's law, internal resistance, the C-rate, the cold derate, CC/CV charging, and a capacity that depends on how you ask for it.
2. In the dream a battery is full and empty at once; the voltage says full and the load says empty; the cold is a thing without a temperature, and the fuel gauge is a calendar.
3. The question I cannot answer is what a full battery is in the cold.
4. The demon is the calendar gauge — counting a capacity that the temperature and the load take away — and the fountainhead is that capacity is a function of rate and temperature, not a stamp, so the moral is derate and log the temperature.
5. The appendix covers Peukert's C_p = I^k t with k ≈ 1.1–1.3 for lead-acid, the resistance sag V = OCV − IR, the Arrhenius temperature effect, LiFePO4 charge cutoffs 3.65 V and discharge 2.5 V, the 0 °C lithium charging limit, depth-of-discharge against cycle life, the CC/CV profile, BMS behaviour, and a worked winter derate.

### 80 · The Pump That Ran Dry — *fluids*

1. Falling asleep over wells and pumps — static and dynamic level, the pump curve against the well curve, the pressure tank's drawdown, NPSH and the foot valve.
2. In the dream a pump in a field pumps air; the water table is a staircase going down; the pressure gauge says the pressure is fine; the tank is a balloon that never fills.
3. The question I cannot answer is where the water is when the pump spins.
4. The demon is the spinning pump — flow mistaken for water — and the fountainhead is that the pump curve and the well curve meet at a point and the point moves when the level drops, so the moral is log the static and dynamic level.
5. The appendix covers the pump and system curves, static level and drawdown, specific capacity in gpm/ft, NPSH, the pressure tank's Boyle's-law drawdown P1V1 = P2V2, starts per hour, the 20/40, 30/50 and 40/60 switch settings, 0.433 psi per foot of elevation, friction loss, water hammer, submersible pump sizing, and a worked well and tank cycle.

---

## Band 9 · Civil, structural, home and safety (81–90)

### 81 · The Stairs That Were One Inch Off — *home and falls*

1. Falling asleep over stair geometry — riser and tread, the 2R + T rule, the code limits, the handrail and guard, and the variation that makes the body trip.
2. In the dream I climb a staircase where every riser is the same height except the last, which steps into air; the stair is true and the cliff is real; the handrail is a hand and the steps are the dream's heartbeat.
3. The question I cannot answer is what the height of the last step is.
4. The demon is the last step — the unmeasured variation — and the fountainhead is that the body measures the step by the last one and the variation is the fall, so the moral is measure every riser and mark the variation.
5. The appendix covers IRC R311.7 (riser max 7.75 in, tread min 10 in, the 3/8 in maximum variation, nosing 3/4–1-1/4 in, handrail 34–38 in, guard 36 in, headroom 6 ft 8 in), the 2R + T ≈ 24–25 in rule, the 8 ft floor-to-floor split into 13 risers at 7.38 in, the stair angle, and the balance and fall mechanics.

### 82 · The Footing That Sat on Fill — *geotechnical*

1. Falling asleep over bearing capacity — presumptive soil values, the frost line, the footing width from load over pressure, settlement and the expansive clay.
2. In the dream a house sits on a hill of fill; the footing floats in the soil; I dig for the hard layer and find the same view; a mason says "the soil is a promise," and the concrete is a language.
3. The question I cannot answer is what the footing sits on.
4. The demon is the promise of soil — bearing capacity assumed, not tested — and the fountainhead is that load divided by bearing area is the number and the soil must be known, so the moral is dig a test pit and measure.
5. The appendix covers IBC 1806 presumptive bearing (clay 1,500 psf, sand 2,000, gravel 3,000, rock 12,000), footing width = load ÷ allowable, Terzaghi's q_u = cN_c + qN_q + 0.5γBN_γ with a factor of safety of 3, frost depth, consolidation settlement and the 1 in differential, Rankine Ka = (1 − sin φ)/(1 + sin φ), and the drainage that keeps the water off.

### 83 · The Beam That Bent — *structural*

1. Falling asleep over beam deflection — L/360, the bending stress Mc/I, section modulus bh²/6, the fourth power of span, and the notch in the joist.
2. In the dream a floor dips in the middle; I lay a level on the floor and the bubble points at me; the joist is a line and the line is the limit, and the house is a boat.
3. The question I cannot answer is how much a floor may sag.
4. The demon is the level's bubble — deflection that no one designed — and the fountainhead is that deflection goes as the fourth power of the distributed load span, so the span is the design, and the moral is compute the deflection against the criterion.
5. The appendix works δ = 5wL⁴/(384EI) and δ = PL³/(48EI), σ = M/S with S = bh²/6, M = wL²/8, I = bh³/12, the L/360 live and L/240 total limits, wood E near 1.6–2.0 Mpsi and Fb near 1,000–1,500 psi, LVL, the span tables, the notch and hole code limits, creep, vibration and a worked 2×10 16 in o.c. floor.

### 84 · The Roof That Held the Snow — *structural*

1. Falling asleep over roof loads — dead and snow and wind uplift, the truss web, the gusset plate, the permanent bracing, and the member that must never be cut.
2. In the dream a roof sags under a white weight; the truss is a web of triangles with one triangle missing; the missing triangle is the one I cut; the roof is a roof of cards.
3. The question I cannot answer is which member is the one you cannot cut.
4. The demon is the missing triangle — the cut web member in the attic — and the fountainhead is that a truss is triangles and the bracing makes the triangles real, so the moral is never cut a truss member and mark the bracing.
5. The appendix covers dead load, the ground snow load with exposure and thermal factors and slope, wind pressure q = 0.00256 V² with coefficients, method of joints and the two-force members, the gusset plate, permanent bracing of top chord, bottom chord and webs, the tributary width, Euler buckling of compression chords, and the roof pitch factor.

### 85 · The Drain That Ran Uphill — *civil drainage*

1. Falling asleep over grade and drainage — pipe slope, the swale, the French drain, the downspout, the footing drain, and the yard that is a bowl with the house in the bottom.
2. In the dream I dig a trench and the water flows toward the house; the grade is a law I cannot see; the level is a bubble that points uphill, and the yard is a bowl and the bowl is the house.
3. The question I cannot answer is where the water goes.
4. The demon is the bowl yard — grade ignored — and the fountainhead is that water goes to the lowest point and you are standing in it, so the moral is survey the grade and name the outlet.
5. The appendix covers Manning's equation V = (1.486/n) R^(2/3) S^(1/2) in US units, pipe sizing and slope per cent, the rational method Q = CiA, percolation and dry wells, the French drain, the 2% fall away from the house and the 1% lot grade, the footing drain and sump and backwater valve, the swale and ditch geometry, and one worked yard drainage plan.

### 86 · The Septic That Smelled in August — *civil/environmental*

1. Falling asleep over septic systems — the tank, the baffles, the retention time, the drainfield, the perc test, the loading rate, and the rectangle of grass that is too green.
2. In the dream a yard is too green in one rectangle; the green is a map; I dig and find the line; the line is a calendar of the house, and the smell is a time of year.
3. The question I cannot answer is what the loading of the field is.
4. The demon is the green rectangle — a drainfield doing its job badly — and the fountainhead is that the field's capacity is its length, its soil and its dosing, so the moral is know the perc, the tank size and the loading rate.
5. The appendix covers tank sizing by bedroom (1,000–1,500 gal), retention time 24–48 h, design flow near 60–100 gal per capita per day, soil treatment area sizing from the hydraulic loading rate by soil type, the perc test, the separation to the water table, gravity against pressure dosing, the distribution box, NSF/ANSI 40 for aerobic units, and the mound-system geometry.

### 87 · The Ladder That Had One More Rung — *safety and statics*

1. Falling asleep over ladders — the 4:1 rule, the base-out distance, the load rating, the footing friction, and the trigonometry that decides whether a ladder stands or kicks.
2. In the dream a ladder is one rung longer than the wall; I climb and the top is the bottom; the ladder is a hypotenuse that never ends, and the wall is a floor.
3. The question I cannot answer is what angle.
4. The demon is the hypotenuse — a ladder set at 60° and trusted at 75° — and the fountainhead is that the ladder is a triangle and the base is the safety, so the moral is set the 4:1 and tie the top.
5. The appendix covers the 4:1 angle of 75.5° and tan θ = 4, the ANSI duty ratings (Type IAA 375 lb, IA 300, I 250, II 225, III 200), rung spacing and OSHA 1926.1053, the base friction μ near 0.6 rubber on concrete against 0.3 wood, the tipping moment and centre of mass, the top three feet above the landing, the three-point contact rule, and the fall energy arithmetic.

### 88 · The Window That Leaked in a Wind — *envelope*

1. Falling asleep over wind and rain — the pressure difference, the stack effect, the rain screen, the flashing laps, capillary action and the dew point inside a wall.
2. In the dream a window in a storm runs water up the glass; the rain is inside; the inside of the house is the outside, and the wind has a key.
3. The question I cannot answer is why the water goes up.
4. The demon is the keyed wind — rain driven by pressure difference, not by gravity — and the fountainhead is that the flashing is the resistance and the pressure plane is the design, so the moral is draw the drainage plane and the pressure plane.
5. The appendix covers q = 0.00256 V² in psf for mph, pressure coefficients, the stack pressure, the blower door leakage, the rain screen and head/sill/jamb flashing laps, weep holes, capillary rise, the dew point from psychrometrics, vapour permeance in perms, the interior surface temperature and mould threshold, window U-value and SHGC, and the pressure equalisation arithmetic.

### 89 · The Trench That Collapsed — *safety and soil*

1. Falling asleep over excavation safety — the angle of repose, the OSHA soil classes, the trench box, the spoil pile, the water, and the job that is "just a quick one."
2. In the dream I stand in a trench with vertical walls of soil; a man tells me I am in the trench's tomb; the wall is fine until the second look, and the second look is the wall.
3. The question I cannot answer is what holds the wall.
4. The demon is the second look — a trench that fails without warning — and the fountainhead is that the soil's weight is the load and the water is the weakness, and the shield or the slope is the answer, so the moral is class the soil and box the trench.
5. The appendix covers OSHA 1926 Subpart P slopes (Type A 3/4:1, B 1:1, C 1.5:1), the angle of repose at 30–45°, active earth pressure Ka = tan²(45 − φ/2), the spoil pile 2 ft from the edge, the 25 ft egress rule, the competent person, the pocket penetrometer and ribbon tests, the trench box and shoring, and the soil weight near 110–120 lb/ft³.

### 90 · The Bearing That Was Not on the Drawing — *mechanical design*

1. Falling asleep over bearing fits — the shaft and housing tolerances, the clearance, the preload, thermal growth of a shaft, and the note on the drawing that only says "fit."
2. In the dream a shaft has two bearings and one shaft; the shaft grows when the machine warms; the bearings are the same and the load is not, and the drawing has a note that says "fit."
3. The question I cannot answer is what the fit is.
4. The demon is the note called fit — a tolerance not specified — and the fountainhead is that the bearing's life is a load and a fit and the thermal growth moves the inner ring, so the moral is specify the fit and the preload.
5. The appendix covers bearing ratings C and C0, L10 = (C/P)^p × 10^6 rev and the hours form, ISO 281, the equivalent load P = XFr + YFa, clearance and interference fits (shaft k5/m5, housing H7/J7), thermal growth Δd = α d ΔT, preload, grease base-oil viscosity and the λ ratio, alignment and soft foot, and a worked shaft.

---

## Band 10 · Math, physics, measurement, causality (91–100)

### 91 · The Estimate That Started with a Guess — *estimation*

1. Falling asleep over Fermi decomposition — the order of magnitude, the chain of factors, the sanity check against something known, and the exponent that decides the answer.
2. In the dream a chalkboard holds a number I need; every piece of the calculation opens onto a smaller chalkboard; the final chalkboard is blank and says "trust the exponent."
3. The question I cannot answer is what the number is when the guess is the method.
4. The demon is the blank exponent — neglected magnitudes — and the fountainhead is that a Fermi estimate is a chain of factors whose exponents add, so the moral is write ten factors and sanity-check against something you know.
5. The appendix covers dimensional analysis and the factor-label method, significant figures and order of magnitude, the bounding and two-ways-to-compute tests, the geometric mean and log scales, and the benchmark numbers (1 hp = 746 W, 1 Btu = 1055 J, 1 psi = 2.31 ft of water, 1 kWh = 3.6 MJ, 1 acre-foot = 325,851 gal, 1 gal of water = 8.34 lb).

### 92 · The Average That Was Not There — *statistics*

1. Falling asleep over the mean, the median and the distribution — the outlier, the margin of error, the 2.3 children, and Simpson's paradox.
2. In the dream a town where every family has 2.3 children and I meet one; the child is a fraction; the town's statistic is a person in a suit, and the courthouse has a bell curve painted on the door.
3. The question I cannot answer is what an average tells you about anyone.
4. The demon is the fractional child — the mean mistaken for a member — and the fountainhead is that the distribution is the data and the mean is a coordinate, so the moral is plot the distribution before quoting the mean.
5. The appendix covers mean, median, variance and standard deviation, the normal 68-95-99.7 rule and Chebyshev, the standard error s/√n and the central limit theorem, confidence intervals p ± z√(p(1 − p)/n), the margin of error and sample size, skew and QQ plots, regression to the mean, survivorship bias, base rates, and Simpson's paradox.

### 93 · The Measurement That Measured the Meter — *metrology*

1. Falling asleep over the SI redefinition — the kilogram from the Planck constant, the second from the caesium transition, the metre from the speed of light, the kilogram's last artefact, and the traceability chain.
2. In the dream a metre stick shrinks in the cold; the room shrinks with it; the same stick measures both and says "same."
3. The question I cannot answer is which measurement is the standard.
4. The demon is the shrinking stick — the standard as an object instead of a relation — and the fountainhead is that a measurement is a comparison and the uncertainty is a plus-or-minus, so the moral is record the uncertainty and the traceability chain.
5. The appendix covers the 2019 SI fixes (c = 299,792,458 m/s, Δν Cs = 9,192,631,770 Hz, h = 6.62607015×10^−34 J s, e = 1.602176634×10^−19 C, k = 1.380649×10^−23 J/K, N_A = 6.02214076×10^23), the GUM combined uncertainty u_c = √Σu_i² with coverage k = 2, gauge blocks, the Abbe error, thermal expansion α L ΔT, the 10:1 gauge rule, and the resolution and repeatability budget.

### 94 · The Queue That Never Moved — *operations*

1. Falling asleep over queueing — arrival rate λ, service rate μ, utilisation ρ = λ/μ, Little's law, and why a system at 95% busy is not 95% of the wait.
2. In the dream a line of people waits at a window; the window serves nobody; the line moves only when I turn my back; every turn of my back the line is longer, and the window is the mirror.
3. The question I cannot answer is what the wait is when the server is fully busy.
4. The demon is the 100% busy server — utilisation approaching one and the wait going to infinity — and the fountainhead is that ρ = λ/μ and the wait rises as 1/(1 − ρ), so the moral is measure arrivals and service and plan below 0.8.
5. The appendix works Little's law L = λW, M/M/1 with L = ρ/(1 − ρ), W = 1/(μ − λ) and W_q = ρ/(μ(1 − ρ)), M/M/c with Erlang C, Kingman's approximation with the squared coefficient of variation, the priority queue and balking, and a worked desk at 10 arrivals and 12 service completions per hour.

### 95 · The Diminishing Returns That Looked Like Growth — *optimisation*

1. Falling asleep over scaling — the learning curve, Amdahl's law, the serial fraction, Brooks's law and the ceiling that makes doubling pointless.
2. In the dream I double a team and the output grows by half; I double again and the output grows by a quarter; the people are the same person, the floor is a treadmill, and the ceiling is a law.
3. The question I cannot answer is what limits the doubling.
4. The demon is the new person who is the same person — adding resources to a fixed constraint — and the fountainhead is Amdahl's law and the bottleneck rule, so the moral is find the serial fraction before hiring.
5. The appendix covers Amdahl's S = 1/((1 − p) + p/s) and its limit 1/(1 − p), Gustafson's law, Wright's learning curve C_n = C_1 n^(log r/log 2) at 80%, Brooks's communication overhead n(n − 1)/2, Metcalfe's n², the Pareto distribution, marginal analysis and the second derivative test, and the break-even of a doubling.

### 96 · The Feedback Loop That Sang — *control*

1. Falling asleep over feedback control — gain, phase margin, the derivative term, the loop delay, and the thermostat that hunts instead of holding.
2. In the dream a thermostat switches the heater full on and full off; the room overshoots hot and cold; the room is the hallway and the hallway is a wave and the wave has my name.
3. The question I cannot answer is why the control oscillates.
4. The demon is the hunting thermostat — gain without damping and a delay in the loop — and the fountainhead is that stability is a phase margin and the loop's delay is the enemy, so the moral is add the derivative, find the delay and tune the loop.
5. The appendix covers the first-order lag and its 63% time constant, dead time, the PID law u = Kp e + Ki ∫e dt + Kd de/dt, Ziegler-Nichols tuning from Ku and Tu, phase margin 45° and gain margin 6 dB, the second-order overshoot %OS = 100 e^(−ζπ/√(1 − ζ²)), settling time 4/(ζωn), integral windup, and a worked loop.

### 97 · The Model That Fit the Data and Nothing Else — *modelling*

1. Falling asleep over overfitting — the R², the degrees of freedom, cross-validation, the parsimony penalty, and the curve that goes through every point of the past.
2. In the dream a curve passes through every point of a scatter plot; I ask for a prediction and the curve exits the paper; the paper is a photograph of the past, and the future is off the page.
3. The question I cannot answer is what the prediction beyond the data is.
4. The demon is the curve that fits the photograph — the model fitted to noise — and the fountainhead is that the number of parameters is a budget, so the moral is hold out a test set and date the bet.
5. The appendix covers R² = 1 − SS_res/SS_tot and adjusted R², the bias-variance trade-off, k-fold cross-validation, AIC = 2k − 2 ln L and BIC = k ln n − 2 ln L, the parsimony penalty, extrapolation danger and the Taylor remainder, confidence against prediction intervals, data leakage, regularisation with ridge and lasso, and a worked fit that is right on the test set and wrong next year.

### 98 · The Load That Shared Itself — *shells and statics*

1. Falling asleep over load paths — the arch, the catenary, the dome, membrane forces, buckling, and the egg that holds a brick until the crack.
2. In the dream an egg in my hand holds a brick; I add a second brick and the egg holds; the brick is the same brick, the force is the hand I cannot see, and the egg is the house.
3. The question I cannot answer is where the load goes.
4. The demon is the load that hides — membrane action — and the fountainhead is that curvature turns bending into membrane, strong in compression and weak in buckling, so the moral is identify the load path and the buckling mode.
5. The appendix covers the funicular polygon and the catenary y = a cosh(x/a), shell membrane theory and the dome's hoop and meridional stresses, the spherical shell buckling p_cr = 2E(t/R)²/√(3(1 − ν²)), Euler's column P_cr = π²EI/(KL)² and the slenderness KL/r, the eggshell demonstration, the truss method of joints, and the statics ΣF = 0 and ΣM = 0 at work.

### 99 · The Signal That Was Only the Medium — *information*

1. Falling asleep over information theory — Shannon entropy, capacity, bandwidth, redundancy, the sampling theorem and the difference between the message and the carrier.
2. In the dream I send a message and it arrives as a shape; the shape is the alphabet; the alphabet is a font; I read the font and not the message, and the channel is a river I cannot see.
3. The question I cannot answer is what the message was.
4. The demon is the font — the medium mistaken for the message — and the fountainhead is that capacity is bandwidth times log(1 + SNR) and redundancy is the error correction, so the moral is separate the message from the carrier and check the entropy.
5. The appendix covers H = −Σp log2 p (a fair coin is 1 bit), the capacity C = B log2(1 + SNR), source coding, the Hamming distance and the repetition and CRC codes, the Nyquist rate fs ≥ 2 f_max and aliasing, quantisation SNR = 6.02n + 1.76 dB, lossless against lossy compression, latency, and a worked link budget.

### 100 · The Probability That Was a Story — *Bayes and causality*

1. Falling asleep over conditional probability — the base rate, the false positive, the prosecutor's fallacy, the prior, and a test that is 99% accurate on a thing that is rare.
2. In the dream a test result says I am something; the test is 99% accurate; the something is rare; the room fills with people who are "something" and none of them are, and the mirror is the prior.
3. The question I cannot answer is what a positive test means.
4. The demon is the 99% that tells you nothing — base-rate neglect — and the fountainhead is that the posterior is the likelihood times the prior over the evidence, so the moral is write the prior and the base rate before the test.
5. The appendix works Bayes P(H|E) = P(E|H)P(H)/P(E), the odds form and the likelihood ratio LR+ = Se/(1 − Sp), sensitivity and specificity and the PPV (1% prevalence, 99% sensitivity, 99% specificity gives a PPV near 50%), the confusion matrix, ROC and AUC, the Fagan nomogram, the number needed to treat, DAGs and the backdoor criterion, instrumental variables, difference-in-differences, and Simpson's paradox.

---

*One hundred entries. Pick the one whose proof can be dated this week, write it as Dream 1 against the template, and let the appendix carry the knowledge the dream recovered.*

**Soli Deo gloria.**
