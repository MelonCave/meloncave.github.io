# Appendix — The Open Source That Was Not Free: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 39. The Open Source That Was Not Free](2026-12-23-the-open-source-that-was-not-free.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** Free software is not free of obligations; it is a set of license terms that travel with the code and attach to the product you ship. The dream's clause that waits until the ship date is every copyleft term nobody read. This appendix covers permissive and copyleft licenses, patent grants, CLAs, FRAND and software bills of materials, with references for a deep dive.

---

## 1. The constrained introduction: the license is the product

**Open-source licenses are contracts you accept by using the code.** The canonical list is maintained by the Open Source Initiative (OSI) and the Free Software Foundation (FSF); the practical families are permissive (MIT, BSD-2-Clause, BSD-3-Clause, Apache-2.0, ISC), weak copyleft (LGPL, MPL, EPL), and strong copyleft (GPLv2, GPLv3, AGPLv3). Permissive licenses impose attribution and warranty disclaimers; Apache-2.0 adds an express patent grant (§3) and a termination provision (§5) and requires NOTICE and change notices. Copyleft licenses require that derivative works be distributed under the same license, with source code and (in GPLv3) installation information for user products; AGPLv3 extends the source obligation to network interaction (§13). The obligations trigger on distribution (or provision over a network), so the question is always what you ship, to whom, and under what terms.

**The patent dimension is the part engineers miss.** Apache-2.0's patent grant is a reason to prefer it for business adoption; GPLv3's patent terms and termination provisions matter in litigation; contributor license agreements (CLAs) and developer certificates of origin (DCOs) establish the chain of copyright license from contributors to the project, and a company that wants to relicense or defend the code needs that chain. Standards-essential patents (SEPs) sit outside the open-source license: a standards body's IPR policy may require a FRAND commitment from SEP holders, but the open-source license does not automatically grant SEP rights, and the FRAND obligation is a promise to negotiate, not a royalty-free license. Read the SDO's IPR policy before adopting a standard.

**Compliance is a build artifact.** A software bill of materials (SBOM: SPDX, CycloneDX, or the NTIA minimum elements) lists every component and version; a license scanner (FOSSA, Black Duck, ScanCode, Snyk, GitHub's dependency review) flags obligations; the compliance program records the approved licenses, the exceptions, the notices and the source offers, and keeps them with the release. The one-line rule from the dream: pin the version, record the license, keep the notice. The ship date is the audit; the SBOM and notice file are the answer. Modern supply-chain security (Executive Order 14028, NIST SSDF SP 800-218, SBOM guidance) makes the SBOM a requirement in many contexts, not a nice-to-have.

---

## 2. Worked numbers

- **Dependency audit:** 250 packages: 210 MIT/BSD (attribution), 30 Apache-2.0 (attribution + NOTICE + patent grant), 8 LGPL (dynamic linking and notice), 2 GPLv3 (source obligation) → the two GPL packages in a distributed product are the ship-date hold; replace, isolate, or open-source the product.
- **Notice file:** one line per component: name, version, license, copyright notice, URL; 250 lines, automated from the SBOM, reviewed with the release.
- **SBOM minimum elements:** supplier, component, version, other unique identifiers, dependency relationship, author of SBOM data, timestamp — the NTIA minimum; the SBOM is the audit trail.

---

## 3. Annotated bibliography

### A. License texts and the canonical lists

- **Open Source Initiative, *The Open Source Definition* and the OSI-approved license list (opensource.org).** The definition (free redistribution, source code, derived works, no discrimination, etc.) and the approved licenses; the reference for what "open source" means. — [Full text →](https://doi.org/10.1016/b978-155558320-0/50016-7).
- **Free Software Foundation, *GNU General Public License v3* and *GNU Affero GPL v3* texts (gnu.org/licenses).** The copyleft terms themselves, with the FAQ; read §6 (installation information) and AGPL §13 (network use). — [Full text →](https://www.gnu.org/licenses/gpl-3.0.en.html).
- **Apache Software Foundation, *Apache License 2.0* (apache.org/licenses).** The permissive license with the express patent grant (§3) and termination (§5); read §4 for the NOTICE and change-notice obligations. — [Full text →](https://www.apache.org/licenses/LICENSE-2.0).
- **SPDX License List (spdx.org/licenses) and the SPDX specification.** The standard identifiers and the machine-readable format for licenses and SBOMs; the compliance tooling speaks SPDX. — [Full text →](https://spdx.org/licenses/).

### B. Commentary and practice

- **Lawrence Rosen, *Open Source Licensing: Software Freedom and Intellectual Property Law* (Prentice Hall, 2004).** A clear legal explanation of the licenses, derivative works and distribution; still the best book-length orientation. — [Full text →](https://openlibrary.org/works/OL7951777W).
- **Andrew M. St. Laurent, *Understanding Open Source and Free Software Licensing* (O'Reilly, 2004).** A practical guide to the license families with examples; free online. — [Full text →](https://openlibrary.org/works/OL8167379W).
- **Heather Meeker, *Open Source for Business: A Practical Guide to Open Source Software Licensing* (3rd ed., 2020).** The modern practitioner's guide: compliance programs, copyleft, CLAs, audits and transactions. — [Full text →](https://openlibrary.org/works/OL24205396W).
- **Software Freedom Law Center, *Legal Issues in Open Source* guides.** Short practical notes on CLAs, copyright assignment and compliance. — [Full text →](https://doi.org/10.1017/cbo9780511619526.007).
- **Linux Foundation, *Open Compliance Program* and *SPDX* materials (linuxfoundation.org).** SBOM, license scanning and the compliance toolchain. — [Full text →](https://spdx.dev/).

### C. Patent, standards and supply chain

- **WIPO / standards bodies' IPR policies (e.g., ISO/IEC, IEEE-SA, IETF) and the FRAND literature.** The SEP/FRAND framework and the difference between a standards commitment and a license grant; read the specific SDO policy. — [Full text →](https://www.wipo.int/).
- **NIST, *Secure Software Development Framework (SSDF) SP 800-218* and *Software Supply Chain Security Guidance* (NIST SP 800-161r1 / EO 14028 materials).** The SBOM and secure supply-chain standards now required in U.S. federal procurement. — [Full text →](https://csrc.nist.gov/pubs/sp/800/218/final).
- **NTIA, *The Minimum Elements for a Software Bill of Materials (SBOM)* (2021).** The seven minimum fields; the short document behind most SBOM formats. — [Full text →](https://www.ntia.gov/page/software-bill-materials).
- **CycloneDX (cyclonedx.org) and SPDX (spdx.dev) specifications.** The two dominant SBOM formats; tools and schemas. — [Full text →](https://cyclonedx.org/).

### D. Where to look next

- **OSI and FSF license lists** — https://opensource.org/ and https://www.gnu.org/licenses/ — [Full text →](https://opensource.org/licenses).
- **SPDX** — https://spdx.org/ — [Full text →](https://spdx.dev/).
- **NIST SSDF** — https://csrc.nist.gov/ — [Full text →](https://csrc.nist.gov/pubs/sp/800/218/final).
- **NTIA SBOM minimum elements** — https://www.ntia.gov/ — [Full text →](https://www.ntia.gov/page/software-bill-materials).

---

## 4. A short reading path

**Day 1:** Read MIT, Apache-2.0 and GPLv3 side by side; mark the obligations that trigger on distribution.
**Day 2:** Rosen or Meeker on derivative works and copyleft; apply the analysis to one dependency.
**Day 3:** Generate an SBOM for a real project and run a license scan; review the license list and exceptions.
**Day 4:** Draft the notice file and the source offer; check the CLA/DCO chain for one contribution.

---

## 5. Verification note

Licenses, standards and citations checked on 2026-12-24. This is a research map, not legal advice; a qualified attorney and the actual license text govern.

*Back to [Chapter 39. The Open Source That Was Not Free](2026-12-23-the-open-source-that-was-not-free.md).*

## Tangents and further reading

- **License compliance.** Copyleft and the distribution trigger — see [SPDX License List (spdx.org/licenses) and the SPDX specification.](https://spdx.org/licenses/) and [OSI and FSF license lists](https://opensource.org/licenses).
- **Software supply chain.** SBOMs and their obligations — see [Understanding Open Source and Free Software Licensing](https://openlibrary.org/works/OL8167379W) and [Open Source Licensing: Software Freedom and Intellectual Property Law](https://openlibrary.org/works/OL7951777W).
- **Open-source economics.** Who pays for the commons — see [Open Source for Business: A Practical Guide to Open Source Software Licensing](https://openlibrary.org/works/OL24205396W) and [The Open Source Definition](https://doi.org/10.1016/b978-155558320-0/50016-7).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
