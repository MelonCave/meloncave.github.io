# Appendix — The Signal That Was Only the Medium: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 99. The Signal That Was Only the Medium](2026-12-24-the-signal-that-was-only-the-medium.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-24.*

**Why this file is the point.** Here is the hardware behind the story. When you are trying to turn the question into a number, these are the tools that keep you honest. This file opens the subject up: the constrained introduction, worked numbers, the annotated bibliography, and tangents that lead further in.

## 1. The constrained introduction

**What this appendix is for.** The appendix covers H = −Σp log2 p (a fair coin is 1 bit), the capacity C = B log2(1 + SNR), source coding, the Hamming distance and the repetition and CRC codes, the Nyquist rate fs ≥ 2 f_max and aliasing, quantisation SNR = 6.02n + 1.76 dB, lossless against lossy compression, latency, and a worked link budget. The chapters below lay out the mechanism, the arithmetic and the primary literature so the reader can check the claim and go deeper. The bibliography is hyperlinked and annotated; the tangents section groups the references by the question a reader might be asking next. Where the subject has a standard or a regulator, the standard is cited first, because the definition is where the argument starts.

## 2. Worked numbers

- **Terms and units — h = −σp log2 p (a fair coin is 1 bit):** write the definition and the governing relation with units; check the limiting case.
- **Worked case — the capacity c = b log2(1 + snr):** plug in plausible numbers, keep the units, and state the result with its uncertainty.
- **Sensitivity:** vary the largest input by ±20% and record how the answer moves; if it flips the conclusion, the input is the thing to measure next.


## 3. Annotated bibliography

- **NIST, information technology and metrology resources.** [Full text →](https://www.nist.gov/). Information technology and measurement standards.
- **IEEE, information theory and communications resources.** [Full text →](https://www.ieee.org/). IEEE communications and information theory literature.
- **Shannon, *A Mathematical Theory of Communication* (1948).** [Full text →](https://ieeexplore.ieee.org/document/6773024). The founding paper of information theory.
- **NIST/SEMATECH, *e-Handbook of Statistical Methods*.** [Full text →](https://www.itl.nist.gov/div898/handbook/). Statistics for signals and noise.
- **Open Library search — H = −Σp log2 p (a fair coin is 1 bit)** [Full text →](https://openlibrary.org/search?q=H+%3D+%E2%88%92%CE%A3p+log2+p+%28a+fair+coin+is+1+bit%29). Open Library records and editions related to H = −Σp log2 p (a fair coin is 1 bit).
- **Open Library search — the capacity C = B log2(1 + SNR)** [Full text →](https://openlibrary.org/search?q=the+capacity+C+%3D+B+log2%281+%2B+SNR%29). Open Library records and editions related to the capacity C = B log2(1 + SNR).


## 4. Tangents and further reading

- **Primary sources and standards.** Start with the authoritative source and the governing standard used in the field. — see [NIST, information technology and metrology resources.](https://www.nist.gov/) and [IEEE, information theory and communications resources.](https://www.ieee.org/).
- **The mechanism and the math.** Follow the definitions, the governing equation and the worked case in the appendix. — see [IEEE, information theory and communications resources.](https://www.ieee.org/) and [Shannon, *A Mathematical Theory of Communication* (1948).](https://ieeexplore.ieee.org/document/6773024).
- **Going deeper.** Use the library and search trail to read the wider literature. — see [Shannon, *A Mathematical Theory of Communication* (1948).](https://ieeexplore.ieee.org/document/6773024) and [NIST/SEMATECH, *e-Handbook of Statistical Methods*.](https://www.itl.nist.gov/div898/handbook/).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*

## 5. Verification note

Links in this appendix were tested on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. Worked numbers are illustrative unless a source is named.

*Back to [Chapter 99. The Signal That Was Only the Medium](2026-12-24-the-signal-that-was-only-the-medium.md).*
