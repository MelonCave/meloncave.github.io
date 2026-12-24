# Appendix — The Test That Passed Because It Was Wrong: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 48. The Test That Passed Because It Was Wrong](2026-12-24-the-test-that-passed-because-it-was-wrong.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-24.*

**Why this file is the point.** When you are trying to tell a test that proves something from a test that only produces a green check, these are the tools that keep you honest. This file opens the subject up: the constrained introduction, worked numbers, the annotated bibliography, and tangents that lead further in.

## 1. The constrained introduction

**Verification and validation are two questions.** Verification ("did we build it right?") checks the product against the requirements and specifications; validation ("did we build the right thing?") checks the product against the user's needs and the operational environment. A test procedure that is not traced to a requirement verifies nothing; a product that passes every requirement test but fails in the field was never validated. The standards (IEEE 1012, ISO/IEC/IEEE 29119, NASA's V&V guidance, DO-178C for airborne software) define the processes and the independence expectations.

**A test is an experiment with a pre-registered criterion.** The acceptance criterion comes from the requirement before the test runs; the expected value and tolerance are written down; the test method itself is validated (calibration, gauge R&R, coverage); and independent review or red-team testing challenges the assumption that the test is measuring the right thing. Coverage analysis asks which requirements and boundary conditions the tests exercise, and the defect-escape record tells you how good the test suite is. The dream's flat line was a pass because the criterion had a minus sign nobody read; traceability and an independent reviewer would have caught it.

**The dream's test was wrong because it was written backwards.** Write the requirement first, then the procedure, then run it.

## 2. Worked numbers

- **Trace check:** 180 requirements, 180 trace rows, 12 with no verification procedure → open holes; 5 procedures with no requirement → delete or trace.
- **Acceptance criterion:** requirement is 5.0 V ± 0.25 V; procedure says 0–5 V → rewrite the criterion before the run.
- **Coverage:** 12 requirements × 3 boundary cases = 36 tests; nominal-only set covers 12 (33%); add the boundaries.
- **Defect escape:** 8 defects found in test, 5 in the field → escape ratio 5/13 = 38%; test suite needs review.

## 3. Annotated bibliography

- **IEEE Std 1012-2016, *IEEE Standard for System, Software, and Hardware Verification and Validation*.** [Full text →](https://standards.ieee.org/ieee/1012/6260/). The V&V process standard: integrity levels, activities, independence and reporting.
- **ISO/IEC/IEEE 29119 (series), *Software and Systems Engineering — Software Testing*.** [Full text →](https://www.iso.org/standard/45142.html). The international software-testing standard: processes, test documentation, techniques and coverage.
- **NASA, *Verification and Validation* guidance (NASA-STD-7009 and the Systems Engineering Handbook).** [Full text →](https://standards.nasa.gov/standard/NASA/NASA-STD-7009). NASA's V&V standards and the independence and evidence requirements for spaceflight.
- **U.S. Food and Drug Administration, 21 CFR 820.30, *Design Controls*.** [Full text →](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfcfr/CFRSearch.cfm?fr=820.30). Design verification and validation for medical devices; the traceability and review record.
- **Glenford J. Myers, Corey Sandler & Tom Badgett, *The Art of Software Testing* (3rd ed., Wiley, 2011).** [Full text via Open Library →](https://openlibrary.org/search?q=The+Art+of+Software+Testing+Myers). The classic on test design, boundary values and the psychology of testing.
- **RTCA DO-178C, *Software Considerations in Airborne Systems and Equipment Certification*.** [Full text →](https://www.rtca.org/). The airborne software certification standard: requirements traceability, verification independence and coverage.
- **NIST, *Software Assurance* and *Software Testing* resources (CSRC).** [Full text →](https://csrc.nist.gov/). The NIST guidance and test-method references.
- **NASA, *Systems Engineering Handbook* (NASA/SP-2016-6105 Rev 2), verification and validation chapters.** [Full text →](https://ntrs.nasa.gov/citations/20170001761). The practical V&V process and traceability in a systems-engineering program.


## 4. Tangents and further reading

- **The two questions.** Verification and validation processes and independence — see [IEEE 1012](https://standards.ieee.org/ieee/1012/6260/) and [NASA V&V](https://standards.nasa.gov/standard/NASA/NASA-STD-7009).
- **Test design and coverage.** Boundary values, fault models and the test record — see [ISO/IEC/IEEE 29119](https://www.iso.org/standard/45142.html) and [Myers, The Art of Software Testing](https://openlibrary.org/search?q=The+Art+of+Software+Testing+Myers).
- **Regulated V&V.** How design controls and certification write the trace — see [21 CFR 820.30](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfcfr/CFRSearch.cfm?fr=820.30) and [DO-178C](https://www.rtca.org/).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*

## 5. Verification note

Links in this appendix were tested on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. Worked numbers are illustrative unless a source is named.

*Back to [Chapter 48. The Test That Passed Because It Was Wrong](2026-12-24-the-test-that-passed-because-it-was-wrong.md).*
