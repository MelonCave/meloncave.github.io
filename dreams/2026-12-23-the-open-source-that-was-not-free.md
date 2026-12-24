# Chapter 39. The Open Source That Was Not Free

Pull up a chair, and take a slow breath with me before we begin. Pick different exercises to work on, but do at least one breathwork exercise every day — it is more important to understand your body and what your body is telling you as you breathe than it is to understand any engineering or science mumbo-jumbo. Start with four-square box breathing if you like: four counts in, four held, four out, four held — or pick something like the 4-7-8 exercise: inhale as deeply and quickly as you can for four counts, hold for a full seven counts or maybe longer, then exhale as slowly as you can for eight counts. Try others and pick the one that suits you best — but the important thing about dreaming is that you should be working on your breathing habits during your waking state, so that you are not in as much of an oxygen-deprived state when you are sleeping. Sweeter dreams — probably the ones you cannot remember — depend upon healthy breathing habits, and you will not develop good habits without an element of careful practice and self-coaching that comes from being very familiar with the repetitions. So know your breath FIRST, before you get excited about other factoids, because your nice mood lighting and music over a comfortable chair make every idiotic carbon copy of an old bad idea look like the patentable idea of a genius — that is how tards fool themselves. So NO coffee for these dream narratives — just oxygen for the brain.

Before the dream, a word about where dreams come from. The mind keeps the obligation you did not read and works it after hours — and the obligation I had left unresolved was a library downloaded for free that carried a clause waiting for the ship date. It mattered because the license is the product, and the free download is a promise whose terms are in a file nobody opened.

And then, right there next to my guns, with a printed license file and a red pencil on my knee, I must have drifted off.

In the dream, I was back at the old desk in the back room, the one with the terminal glowing green and the stack of manuals beside it. I downloaded a library for free.

The library installed itself in a folder and the folder had a clause in it. The clause said: "Not effective until the product ships."

I worked for months and the product was ready on a Friday. On the ship date the clause appeared in the hold and it said, "You promised."

I asked the clause what I promised. It said, "Read me."

I read the first line and the first line was the name of the license, and the license had my own name in the contributor list.

I woke up with a snort, my water untouched, the terminal cursor blinking and the dependency file open to a license I had never read.

I sat there for a long minute with the one question the dream left behind: what did I promise when I used the free thing?

You see, the real demon in our line of work isn't the license itself, and it isn't the library author. The demon is the free download — the obligation you did not read, the copyleft term, the patent grant, the attribution requirement, the version you never recorded. You can depend on a hundred packages, but if the license is not read, if the obligations are not recorded, if the version and the source are not pinned, then the free thing is not free. It's a promise waiting on the ship date.

That's the fountainhead of everything we do: the license is the product. If you want to ship without a hold on the build, read the license, record the version, and keep the notice file with the product.

Now, do not flip past the appendix. **The appendix is the point of this whole exercise**, the serious engineering and scientific core the dream was only the door to. It comes in two parts. **Part One**, below, is the field math — six tools from open-source licensing and compliance. **Part Two** is the full companion file with the expansive introduction and the fully annotated bibliography. It is linked at the end of Part One.

---

## Appendix — Part One: The Field Math of Open-Source Licenses

Here is the hardware behind the story. When you are trying to ship a product that uses free software, these are the tools that keep you honest.

### 1. Permissive vs. Copyleft Licenses

Permissive licenses (MIT, BSD-2/3, Apache-2.0) require attribution and (for Apache-2.0) a patent grant and notice of changes; copyleft licenses (GPLv2, GPLv3, LGPL, AGPL) require that derivative works be licensed under the same terms when distributed. The obligations attach to distribution, not use; the compliance question is what you ship and under what terms. Read the license of every dependency before it enters the build.

### 2. Apache-2.0's Patent Grant and Termination

Apache-2.0 §3 grants a patent license from contributors, and §4 imposes attribution and NOTICE requirements; §5 terminates the patent grant if you initiate patent litigation alleging the work infringes. The patent grant is a real benefit and the termination is a real sword; the NOTICE file and attribution must travel with the distribution.

### 3. GPLv3 and AGPLv3 Obligations

GPLv3 requires source code for the derivative when distributed, install information for user products (§6), and it adds the anti-tivoization and patent terms; AGPLv3 §13 extends the source obligation to users interacting with the software over a network. The obligations are triggered by distribution (or network interaction for AGPL); the compliance program is the source offer, the license texts, the notices and the build script.

### 4. Contributor License Agreements and Copyright

Contributions are owned by their authors unless assigned; a project should have a CLA or DCO to make rights and provenance clear. The chain of title matters when a company needs to relicense or defend the code. Record who contributed what, under what terms and when; the commit history and the DCO sign-off are the evidence.

### 5. Standards-Essential Patents and FRAND

A standards-essential patent (SEP) is a patent that must be practiced to implement a standard; standards bodies require holders to commit to license on fair, reasonable and non-discriminatory (FRAND) terms. Reading the standards-body IPR policy and the FRAND commitment before relying on a standard is part of the diligence; the open-source license does not automatically grant SEP rights.

### 6. The SBOM and License Compliance Program

A software bill of materials (SBOM — SPDX, CycloneDX) lists the components and versions; the compliance program scans them for license obligations, records the approved-use and the exceptions, and builds the notice file. The one rule: pin the version, record the license, keep the notice. The ship date is the audit; the SBOM is the answer.

---

## Part Two — The Main Appendix

The tools above are the card. The real appendix is a separate file: the constrained introduction to open-source licensing, patent grants, CLA/F RAND and compliance programs, plus the fully annotated bibliography with links and notes.

👉 **[Open the full appendix and annotated bibliography →](2026-12-23-the-open-source-that-was-not-free-appendix.md)**
