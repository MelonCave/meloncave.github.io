# Appendix — The Calendar of the Coup: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 5. The Calendar of the Coup](2026-12-24-the-calendar-of-the-coup.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-24.*

**Why this file is the point.** When you are trying to turn a stream of activity into warning with a date on it, these are the tools that keep you honest. This file opens the subject up: the constrained introduction, worked numbers, the annotated bibliography, and tangents that lead further in.

## 1. The constrained introduction

**Warning is a race between indicators and a clock.** The classic literature (Cynthia Grabo's *Anticipating Surprise*, the CIA and DoD warning communities) distinguishes indicators — observable preparations and activities — from the estimate of intent, and insists on time-distance: how long the observed sequence takes compared with the time needed to decide and act. An indicator without a dated baseline cannot be read; the duty log's line "activity increasing" tells a commander nothing until it is plotted against a calendar.

**The statistics are detection theory.** Each indicator is a noisy signal; the ROC curve shows the trade between misses and false alarms, and the detection threshold should be chosen from the costs of each. Poisson arrival arithmetic ($1-e^{-\lambda t}$) sets expectations for how long a rare event takes to appear, and Bayes' rule in odds form gives a disciplined way to let each indicator move the alert level — with a cap on any single ambiguous event. Tripwires pre-commit responses to thresholds so the decision is made before the crisis, not during it. The references below include the CIA/NDU warning literature, ICD 203 standards for likelihood and confidence, and the detection-theory texts.

**The clock is not optional.** The dream's calendar had one date on every page because a warning system that cannot measure duration is a sentence without a verb. Date the indicator, date the threshold, and date the review.

## 2. Worked numbers

- **Time-distance:** an adversary's sequence takes 14 days from the first observable step to the action; your decision-to-act time is 10 days → the last responsible decision date is day 4, not day 14.
- **Poisson detection:** indicator rate 0.1/day over a 7-day window: $P=1-e^{-0.7}\approx50\%$; over 14 days, 75% — the window decides whether the indicator warns in time.
- **ROC:** at a threshold giving $P_d=0.8$, $P_{fa}=0.2$; raising the threshold lowers both — choose from the cost of a miss versus a false alarm and write it down.
- **Bayes:** an ambiguous intercept with LR 2 moves odds 1:10 to 1:5; cap single-event moves and log the source.

## 3. Annotated bibliography

- **Cynthia Grabo, *Anticipating Surprise: Analysis for Strategic Warning* (Center for Strategic Intelligence Research / Joint Military Intelligence College, 2002).** [Full text →](https://www.cia.gov/resources/csi/). The classic on indicators, warning and the difference between activity and intent.
- **Richard J. Heuer, Jr., *Psychology of Intelligence Analysis* (CIA Center for the Study of Intelligence, 1999).** [Full text →](https://www.cia.gov/resources/csi/books-monographs/psychology-of-intelligence-analysis-2/). Perception, expectations and the disciplined treatment of evidence that warning analysis needs.
- **Office of the Director of National Intelligence, *Intelligence Community Directive 203: Analytic Standards* (2015, amended 2022).** [Full text →](https://www.odni.gov/files/documents/ICD/ICD-203.pdf). The likelihood lexicon and the confidence/likelihood separation; the standards for dated judgments.
- **Central Intelligence Agency, *A Tradecraft Primer: Structured Analytic Techniques for Improving Intelligence Analysis* (2009).** [Full text →](https://www.cia.gov/resources/csi/books-monographs/a-tradecraft-primer/). Indicators, key assumptions check and alternative futures in a short handbook.
- **Steven M. Kay, *Fundamentals of Statistical Signal Processing: Detection Theory* (Prentice Hall, 1998).** [Full text via Open Library →](https://openlibrary.org/search?q=Fundamentals+of+Statistical+Signal+Processing+Detection+Theory+Kay). Hypothesis testing, ROC curves, $P_d$ and $P_{fa}$; the mathematics of the detection threshold.
- **Philip E. Tetlock, *Expert Political Judgment* (Princeton, 2005).** [Full text via Open Library →](https://openlibrary.org/search?q=Expert+Political+Judgment+Tetlock). Calibration and the failure of confident prediction; why dated probabilities beat narrative.
- **Heuer & Pherson, *Structured Analytic Techniques for Intelligence Analysis* (3rd ed., CQ Press, 2020).** [Full text via Open Library →](https://openlibrary.org/search?q=Structured+Analytic+Techniques+for+Intelligence+Analysis+Heuer+Pherson). The toolkit for indicators, scenarios and warning.
- **Office of the Director of National Intelligence, *Intelligence Community Directive 206: Sourcing Requirements for Disseminated Analytic Products*.** [Full text →](https://www.dni.gov/files/documents/ICD/ICD-206.pdf). Source and provenance standards for the reports that feed the watch.


## 4. Tangents and further reading

- **Indicators, intent and surprise.** The warning literature's core distinction — see [Grabo, Anticipating Surprise](https://www.cia.gov/resources/csi/) and [Heuer, Psychology of Intelligence Analysis](https://www.cia.gov/resources/csi/books-monographs/psychology-of-intelligence-analysis-2/).
- **Detection thresholds and time windows.** The statistics of seeing an indicator in time — see [Kay, Detection Theory](https://openlibrary.org/search?q=Fundamentals+of+Statistical+Signal+Processing+Detection+Theory+Kay) and [ICD 203](https://www.odni.gov/files/documents/ICD/ICD-203.pdf).
- **Dated judgments.** How likelihood language and confidence are separated — see [A Tradecraft Primer](https://www.cia.gov/resources/csi/books-monographs/a-tradecraft-primer/) and [ICD 206](https://www.dni.gov/files/documents/ICD/ICD-206.pdf).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*

## 5. Verification note

Links in this appendix were tested on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. Worked numbers are illustrative unless a source is named.

*Back to [Chapter 5. The Calendar of the Coup](2026-12-24-the-calendar-of-the-coup.md).*
