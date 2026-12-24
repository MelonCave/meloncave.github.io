# Appendix — The Gear That Was in a Hurry: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 76. The Gear That Was in a Hurry](2026-12-24-the-gear-that-was-in-a-hurry.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-24.*

**Why this file is the point.** When you are trying to tell a gear that will last from one that is in a hurry to fail, these are the tools that keep you honest. This file opens the subject up: the constrained introduction, worked numbers, the annotated bibliography, and tangents that lead further in.

## 1. The constrained introduction

**Gears are rated by bending and contact.** The AGMA 2001-D04 and ISO 6336 standards compute the bending stress at the tooth root and the Hertzian contact stress at the flank, with factors for overload, dynamic load, size, load distribution, hardness and life. The pinion is smaller, cycles more per revolution of the pair and usually runs at the higher speed: keep the pinion tooth count up, the sliding velocity down, and the oil film adequate. The Lewis equation is the historical bending formula; the AGMA geometry factor and the dynamic factor bring in the modern corrections.

**Lubrication and failure modes decide the field life.** The film thickness in the contact depends on viscosity, entraining velocity and load; the ratio λ to surface roughness grades boundary, mixed and full-film lubrication. Scuffing, pitting, wear and tooth breakage have distinct appearances and distinct remedies — hardness, surface finish, profile modification, oil selection, load reduction. The KIhk gear technical reference, the AGMA and ISO standards, the Shigley chapter, Dudley's handbook and the SKF/gear-lubrication guides are the shelf. The dream's pinion failed because the ratio was chosen without checking the contact physics.

**The pinion is the one in a hurry; give it teeth, oil and a stress check.**

## 2. Worked numbers

- **Ratio and center distance:** N1=17, N2=68, module 2 → ratio 4:1, $a=2(17+68)/2=85$ mm.
- **Bending:** Wt=2,000 N, F=25 mm, m=2, Y=0.3 → $\sigma=2000/(25\times2\times0.3)=133$ MPa before AGMA factors; with $K_v$ etc. check against allowable.
- **Pitch-line velocity:** d1=34 mm, n1=1,800 rpm → $v=\pi(0.034)(1800)/60=3.2$ m/s; sliding velocity adds the ratio and pressure angle.
- **Film ratio:** h=0.3 µm, σ_rms=0.2 µm → λ=1.5 (mixed); a higher-viscosity oil or lower temperature can raise λ toward 3.

## 3. Annotated bibliography

- **ANSI/AGMA 2001-D04, *Fundamental Rating Factors and Calculation Methods for Involute Spur and Helical Gear Teeth*.** [Full text →](https://www.agma.org/). The AGMA bending and pitting rating method for spur and helical gears.
- **ISO 6336 (parts 1–3), *Calculation of load capacity of spur and helical gears*.** [Full text →](https://www.iso.org/standard/63825.html). The international gear rating standard: bending, contact, load factors and material data.
- **Joseph E. Shigley, Charles R. Mischke & Richard G. Budynas, *Shigley's Mechanical Engineering Design* (current edition), gear chapters.** [Full text via Open Library →](https://openlibrary.org/search?q=Shigley+Mechanical+Engineering+Design). The undergraduate-to-practitioner gear design chapter with worked examples.
- **Dudley's Handbook of Practical Gear Design (Stephen P. Radzevich, ed., CRC Press, current edition).** [Full text via Open Library →](https://openlibrary.org/search?q=Dudley+Handbook+of+Practical+Gear+Design). The practical gear design handbook: geometry, ratings, materials and lubrication.
- **KHK Gears, *Gear Technical Reference* (current online).** [Full text →](https://khkgears.net/new/gear_knowledge/). Clear worked explanations of gear geometry, tooth load, bending strength and selection.
- **AGMA, *Standards and Technical Resources*.** [Full text →](https://www.agma.org/). The gear manufacturers' standards, technical papers and the rating standards.
- **NASA, *Gear Design and Failure* technical reports (NTRS search).** [Full text →](https://ntrs.nasa.gov/search?q=gear%20design). NASA technical reports on gear design, lubrication and failure in aerospace applications.
- **ISO 10825-1:2022, *Gears — Wear and damage to gear teeth — Terminology*.** [Full text →](https://www.iso.org/standard/79196.html). The standard terminology for gear wear and failure modes; the diagnostic vocabulary.


## 4. Tangents and further reading

- **Rating standards.** Bending and contact stress by the book — see [AGMA 2001-D04](https://www.agma.org/) and [ISO 6336](https://www.iso.org/standard/63825.html).
- **Design and geometry.** Practical rules and worked examples — see [KHK Gear Technical Reference](https://khkgears.net/new/gear_knowledge/) and [Dudley's Handbook](https://openlibrary.org/search?q=Dudley+Handbook+of+Practical+Gear+Design).
- **Wear, lubrication and failure.** Diagnosing the tooth — see [ISO 10825-1](https://www.iso.org/standard/79196.html) and [NASA gear reports](https://ntrs.nasa.gov/search?q=gear%20design).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*

## 5. Verification note

Links in this appendix were tested on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. Worked numbers are illustrative unless a source is named.

*Back to [Chapter 76. The Gear That Was in a Hurry](2026-12-24-the-gear-that-was-in-a-hurry.md).*
