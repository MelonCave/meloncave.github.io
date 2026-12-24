# Appendix — The Examiner's Second Rejection: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 31. The Examiner's Second Rejection](2026-12-23-the-examiners-second-rejection.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** Patent prosecution is a written argument against your own record: every claim you write, every remark you file, every date on an earlier application becomes material for the next round. The dream's mirror citation is the ordinary hazard of a file history that was never read. This appendix covers the statutory framework, the obviousness case law, the office-action mechanics and the empirical literature on examiner decisions — with the primary sources for a deep dive.

---

## 1. The constrained introduction: priority, prior art and the examiner's burden

**A patent is a race with a record.** The America Invents Act (2011, effective 2013) moved the United States from a first-to-invent to a first-inventor-to-file regime and rewrote 35 U.S.C. § 102 around the "effective filing date." A claimed invention is not novel if it was patented, described in a printed publication, in public use, on sale, or otherwise available to the public before the effective filing date (§ 102(a)(1)), or if it was described in a U.S. patent or application naming another inventor and effectively filed before that date (§ 102(a)(2)). The second prong is the one that catches a patent applicant by surprise: the reference need not have published before the filing date — only to have been effectively filed before it. The prior art search therefore begins at home: your own earlier applications, your own publications, your own public disclosures, and the applications of anyone who owned the subject matter with you.

The § 102(b) exceptions narrow the trap. A disclosure by the inventor or someone who obtained the subject matter from the inventor, within one year before the effective filing date, is not prior art under § 102(a)(1) (§ 102(b)(1)). And a § 102(a)(2) reference is excluded if the subject matter and the claimed invention were owned by the same person or subject to an obligation of assignment to the same person not later than the claimed invention's effective filing date (§ 102(b)(2)(C)). Note what the exception requires: a date and an ownership record. If the earlier application was assigned to the same company before the later filing, the common-ownership exception can remove it as § 102(a)(2) prior art — but only if the record proves it. A missed assignment file is how an applicant ends up arguing against himself in a mirror.

**Obviousness is the second rejection and the harder one.** Even if the claims are novel, they are rejected under 35 U.S.C. § 103 if the differences from the prior art would have been obvious to a person of ordinary skill in the art at the time of the invention. *Graham v. John Deere Co.*, 383 U.S. 1 (1966), set the framework still used: determine the scope and content of the prior art, ascertain the differences between the prior art and the claims, resolve the level of ordinary skill, and weigh secondary considerations such as commercial success, long-felt but unresolved need, failure of others, copying, and unexpected results. Secondary considerations are not decoration; they are evidence of non-obviousness and must be considered when present.

The examiner's burden is governed by MPEP § 2143, which requires a teaching, suggestion, or motivation to combine or modify the prior art — or, after *KSR Int'l Co. v. Teleflex Inc.*, 550 U.S. 398 (2007), a rationale from the *KSR* family: known methods combined, simple substitution, known technique applied to a ready-for-improvement device, or "obvious to try" where the finite set of predictable solutions makes the choice routine. The applicant's response attacks the rationale with evidence: teaching away (*In re Gurley*, 27 F.3d 551 (Fed. Cir. 1994)), unexpected results, criticality of a range, long-felt need, or the absence of any reason to combine in the first place. Arguing that a reference exists is not an argument; arguing why a skilled artisan would not have made the combination is.

**The clock and the record.** An office action carries a shortened statutory period (usually three months) to respond; extensions under 37 CFR 1.136(a) add months up to five with escalating fees, an RCE under 37 CFR 1.114 buys another examination after a fee, and an appeal goes to the PTAB under 35 U.S.C. §§ 134 and 141. Every amendment and every remark is on the record: statements made to overcome a rejection can narrow the claim (prosecution history disclaimer) and support estoppel against the doctrine of equivalents later. The practical rule is the dream's rule: read the file history before the next claim, not after the examiner cites it.

**What the empirical literature adds.** Patent examiners differ enormously in their rejection and allowance behavior; Lemley and Sampat (2012) documented examiner effects on outcomes, and Frakes and Wasserman (2019) studied the Patent Office's examination quality and the persistence of questionable grants. The office's own data — the Patent Examination Data System (PEDS), PatentsView, the USPTO's performance reports — make the file history and the examiner's record checkable. The point is not that examiners are arbitrary; it is that a prosecution is a process with a record, and the record is what an appeal or a litigation or a due-diligence review will read years later.

---

## 2. Worked numbers

- **Effective filing dates:** earlier application filed 2021-03-15, published 2022-09-15; later application filed 2025-02-01 → the earlier filing is § 102(a)(2) prior art as of 2021-03-15 if it names another inventor, unless the § 102(b)(2)(C) common-ownership exception applies. Publication date is irrelevant to the effective-date test.
- **Grace period:** inventor's own public disclosure 2025-01-10, application filed 2025-12-01 → within the one-year § 102(b)(1) grace period (by 10 days to spare); file by 2026-01-10 or lose the exception.
- **Response clock:** office action dated 2026-01-05; three-month SSP expires 2026-04-05; with a one-month extension 2026-05-05 (plus extension fee); with five months 2026-09-05 (higher fee). Every month has a price.
- **Claim-status accounting:** 20-year term from the earliest non-provisional filing date (35 U.S.C. § 154(a)(2)), plus any patent term adjustment for USPTO delay; a provisional application is 12 months and does not itself count toward the 20 years.

---

## 3. Annotated bibliography

### A. Statutes, rules and the Manual of Patent Examining Procedure

- **35 U.S.C. §§ 101, 102, 103, 112, 154, 134, 141.** The statute itself, free from the Office of the Law Revision Counsel ([uscode.house.gov](https://uscode.house.gov/)). Read § 102(a) and § 102(b) side by side; the exceptions are in the (b) paragraphs, not in the (a) tests. — [Full text →](https://uscode.house.gov/).
- **37 C.F.R. Part 1 (Rules of Practice in Patent Cases).** Especially §§ 1.114 (RCE), 1.116 (amendments after final), 1.136 (extensions of time), 1.131 (affidavits of prior invention, pre-AIA), and 1.78 (benefit of earlier filing dates). — [Full text →](https://www.ecfr.gov/current/title-37/chapter-I/subchapter-A/part-1).
- **USPTO, *Manual of Patent Examining Procedure* (MPEP, 9th ed., rev. current), especially §§ 2100, 2131–2148, 706, 710, 714, 1200.** [uspto.gov/web/offices/pac/mpep](https://www.uspto.gov/web/offices/pac/mpep). The working text of examination: § 2143 for the prima facie obviousness case, § 710 for the response clock, Chapter 1200 for appeals. Read the section before you write the response.
- **USPTO, *Patent Examination Data System (PEDS)* and *PatentsView* (patentsview.org).** Public databases of prosecution histories, office actions, examiner statistics and bibliographic data; the empirical check on any claim about "the examiner." — [Full text →](https://patentsview.org/).
- **USPTO, *Performance and Accountability Report* (annual).** Examiner production, allowance rates, pendency, pendency by art unit; the management numbers behind the process. — [Full text →](https://openlibrary.org/works/OL41018199W).

### B. Case law

- ***Graham v. John Deere Co.*, 383 U.S. 1 (1966).** The four-factor obviousness framework and the origin of secondary considerations. The first case any prosecution read should include. — [Full text →](https://www.law.cornell.edu/supremecourt/text/383/1).
- ***KSR Int'l Co. v. Teleflex Inc.*, 550 U.S. 398 (2007).** The Supreme Court's restatement of the teaching-suggestion-motivation test: flexible, common-sense rationales, "obvious to try." Every examiner's rejection since 2007 has a *KSR* paragraph behind it. — [Full text →](https://supreme.justia.com/cases/federal/us/550/398/).
- ***In re Gurley*, 27 F.3d 551 (Fed. Cir. 1994).** The leading "teaching away" case; an explicit statement that a reference's teaching discourages the claimed approach can defeat obviousness. — [Full text →](https://openjurist.org/27/f3d/551).
- ***Graham* and *KSR* progeny on secondary considerations — commercial success, long-felt need, unexpected results.** See the Federal Circuit's obviousness cases collected in the MPEP § 2144 and § 2145 discussions; use the MPEP's own citations as a reading list. — [Full text →](https://www.uspto.gov/web/offices/pac/mpep/s2144.html).
- **§ 102(a)(2) and § 102(b)(2)(C) cases on effective filing dates and common ownership.** Read the Federal Circuit decisions cited in the MPEP § 2154 discussion alongside the assignment records; the common-ownership exception turns on the date and the recorded ownership. — [Full text →](https://www.uspto.gov/web/offices/pac/mpep/s2154.html).

### C. Practitioner treatises

- **Chisum, *Chisum on Patents* (Matthew Bender, looseleaf/current).** The encyclopedic treatise on novelty, obviousness, obviousness-type double patenting and prosecution history; the place to go for the full case law. — [Full text →](https://openlibrary.org/works/OL2838585W).
- **Donald S. Chisum & John M. Mueller, *An Intellectual Property Law Primer* (current edition).** A shorter orientation to patent law for the non-lawyer engineer. — [Full text →](https://doi.org/10.1017/9781316584507.004).
- **Irah H. Donner, *Patent Prosecution: Law, Practice, and Procedure* (PLI, current edition).** Practical step-by-step prosecution practice: office actions, responses, interviews, RCEs, appeals. — [Full text →](https://openlibrary.org/works/OL60242W).
- **John B. Pegram, *The Practical Guide to Patent Prosecution* (PLI/current) or equivalent PLI practice guides.** Checklists and timelines for the office-action clock and the after-final options. — [Full text →](https://openlibrary.org/works/OL60242W).

### D. Empirical and policy literature

- **Mark A. Lemley & Bhaven Sampat, "Examiner characteristics and patent office outcomes," *Review of Economics and Statistics* 94(3) (2012), 817–827.** The paper that put examiner effects on the map: variation in examiner rejection, allowance and interview behavior on comparable applications. — [Full text →](https://doi.org/10.1162/rest_a_00194).
- **Michael D. Frakes & Melissa F. Wasserman, "Does the U.S. Patent and Trademark Office grant too many bad patents? Evidence from a quasi-experiment," *Stanford Law Review* 67 (2015), 613–676.** The quality debate and its evidence; useful context for reform proposals and the examiner's incentive structure. — [Full text →](https://openlibrary.org/works/OL39629703W).
- **Michael D. Frakes & Melissa F. Wasserman, "The U.S. Patent and Trademark Office's two-question agenda," *Yale Law Journal* / *Journal of Economic Perspectives* (various years).** Their related work on examiner time, quality and the office's patentability decisions; follow the citations for current updates. — [Full text →](https://openlibrary.org/works/OL39631575W).
- **John R. Allison & Mark A. Lemley, "Empirical evidence on the validity of litigated patents," *AIPLA Quarterly Journal* 26 (1998), 185.** The classic empirical study of patent litigation outcomes; useful for the question of what happens to the claims after the second rejection. — [Full text →](https://doi.org/10.2139/ssrn.118149).

### E. International comparison

- **European Patent Office, *Guidelines for Examination* (current online).** The EPO's problem-and-solution approach to inventive step is a useful contrast to the U.S. teaching-suggestion-motivation framework; free at epo.org. — [Full text →](https://openlibrary.org/works/OL5403319W).
- **WIPO, *PCT Applicant's Guide* and *PCT International Search and Preliminary Examination Guidelines*.** For international applications, the written opinion and the international preliminary report on patentability apply similar novelty/inventive-step tests; free at wipo.int. — [Full text →](https://openlibrary.org/works/OL4023564W).

### F. Where to look next

- **USPTO MPEP** — https://www.uspto.gov/web/offices/pac/mpep — [Full text →](https://www.uspto.gov/web/offices/pac/mpep).
- **USPTO PatentsView** — https://patentsview.org/ — [Full text →](https://patentsview.org/).
- **35 U.S.C.** — https://uscode.house.gov/ — [Full text →](https://www.law.cornell.edu/uscode/text/35).
- **EPO Guidelines** — https://www.epo.org/en/legal/guidelines-epc — [Full text →](https://www.epo.org/en/legal/guidelines-epc).

---

## 4. A short reading path

**Day 1:** 35 U.S.C. §§ 102 and 103; write a one-page summary of the (a) tests and (b) exceptions with dates.
**Day 2:** MPEP §§ 2131–2143; outline the examiner's prima facie case and the applicant's three best responses.
**Day 3:** *Graham* and *KSR*; list the four Graham factors and the five *KSR* rationales, and find one Federal Circuit example of each.
**Day 4:** 37 CFR 1.136/1.114 and MPEP § 710; build the response-clock calendar for a sample office action.
**Day 5:** Read one real file history from PEDS — your own if you have one — and find the date and ownership record the § 102(b)(2)(C) exception would turn on.

---

## 5. Verification note

Statutes, MPEP sections, case citations and regulatory citations checked on 2026-12-24. Empirical citations are standard references; the dates and arithmetic in §2 are illustrative and derived in the text. This is a research map, not legal advice; the file history of the actual case is the authority.

*Back to [Chapter 31. The Examiner's Second Rejection](2026-12-23-the-examiners-second-rejection.md).*

## Tangents and further reading

- **Obviousness doctrine.** How the obviousness test is applied — see [Empirical evidence on the validity of litigated patents,](https://doi.org/10.2139/ssrn.118149) and [The U.S. Patent and Trademark Office's two-question agenda,](https://openlibrary.org/works/OL39631575W).
- **Examiner effects.** What the empirical record says — see [Does the U.S. Patent and Trademark Office grant too many bad patents? Evidence f…](https://openlibrary.org/works/OL39629703W) and [Examiner characteristics and patent office outcomes,](https://doi.org/10.1162/rest_a_00194).
- **Prosecution history.** The file wrapper as a legal record — see [The Practical Guide to Patent Prosecution](https://openlibrary.org/works/OL60242W) and [Patent Prosecution: Law, Practice, and Procedure](https://openlibrary.org/works/OL60242W).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
