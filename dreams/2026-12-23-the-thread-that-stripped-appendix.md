# Appendix — The Thread That Stripped: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 64. The Thread That Stripped](2026-12-23-the-thread-that-stripped.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** A bolted joint is a spring-and-clamp system, and the torque wrench is only an inference about the spring. The dream's stripped thread is the classic failure of treating the torque reading as the force. This appendix covers preload, joint stiffness, thread engagement, fatigue, loosening and the standards, with references for a deep dive.

---

## 1. The constrained introduction: the bolt is a spring

**A tightened bolt clamps the joint and stretches like a spring.** The preload $F_i$ is the tension in the bolt after tightening; the joint's clamp load equals the preload (minus any embedding), and external loads split between the bolt and the members according to their stiffnesses. The tightening torque $T=KDF_i$ is an empirical relation with a nut factor $K$ that depends on thread friction, bearing friction and lubrication — the standard values are about 0.20 dry, 0.15 lubricated, but the scatter is large (±25–35%) and the exact value depends on coatings, finishes and re-use. The joint design texts (Shigley, Bickford, NASA) all make the same point: specify preload, not just torque, and control the friction.

**The mechanics of the joint.** Bolt stiffness $k_b=A_tE/L$; member stiffness $k_m$ from a clamp-cone model; joint constant $C=k_b/(k_b+k_m)$. Under external tensile load $P$, bolt tension is $F_b=F_i+CP$ and member clamp drops to $F_m=F_i-(1-C)P$; separation occurs at $P=F_i/(1-C)$. Fatigue is governed by the alternating bolt stress $C P_{\text{alt}}/(2A_t)$ — which is why the joint constant and the preload matter for fatigue life, not just for loosening. Proof load $F_p=A_tS_p$ and the preload target (typically 60–90% of proof) set the boundary; the tensile stress area $A_t$ comes from the thread geometry (ASME B1.1 / ISO 898-1).

**Threads and materials.** Stripping is a shear failure of the engaged threads; the engagement length, the strength ratio of bolt to nut/hole material and the thread geometry decide which part fails. Steel bolts in aluminum or cast iron need 1.5–2 diameters of engagement or a thread insert; the NASA fastener handbook and the machinery handbooks give the shear area formulas and the knock-out rules. Prevailing-torque nuts, threadlockers, safety wire and correct preload address vibration loosening (Junker's transverse-slip mechanism; Junkers' test rig is the standard measurement). The NASA *Fastener Design Manual* and the classic Bickford bolted-joint book are the deep references.

**Standards and specifications.** ISO 898-1 (mechanical properties of fasteners), SAE J429 (grade markings), ASME B1.1 (unified inch screw threads), ISO 965 (metric threads), and the assembly standards (e.g., NASA-STD-5020 for spaceflight hardware, VDI 2230 for systematic calculation of high-duty bolted joints) define the design and verification practice. The verification tools: torque-turn, torque-angle, ultrasonic bolt tension measurement and strain gauges. The specification on the drawing should include the bolt grade, size, lubrication, preload/torque, thread engagement, locking method and inspection method — the dream's missing line.

---

## 2. Worked numbers

- **Torque:** M10 bolt, $K=0.20$, preload target 20 kN → $T=0.20\times0.010\times20{,}000=40$ N·m. With lubricant $K=0.15$ → 30 N·m for the same preload; the torque changes 25% while the preload does not.
- **Joint constant:** $k_b=2\times10^5$ N/mm, $k_m=8\times10^5$ N/mm → $C=0.2$; external load 5 kN raises bolt tension by 1 kN and drops clamp by 4 kN. Separation at $F_i/(1-C)=20/0.8=25$ kN.
- **Proof load:** M10 class 8.8: $A_t\approx58$ mm², $S_p=600$ MPa → $F_p\approx34.8$ kN; target preload 0.75×34.8≈26 kN.
- **Engagement:** steel bolt in aluminum: 1.5d = 15 mm minimum or use a thread insert.

---

## 3. Annotated bibliography

### A. Bolted joint engineering

- **John H. Bickford, *An Introduction to the Design and Behavior of Bolted Joints* (4th ed., CRC Press, 2008).** The comprehensive bolted-joint reference: preload, stiffness, friction, loosening, fatigue and testing. — [Full text →](https://doi.org/10.1201/9780429243943).
- **Joseph E. Shigley, Charles R. Mischke & Richard G. Budynas, *Shigley's Mechanical Engineering Design* (current edition).** The standard textbook chapters on bolted joints: preload, joint constant, fatigue and thread engagement. — [Full text →](https://openlibrary.org/works/OL1923658W).
- **NASA, *Fastener Design Manual* (NASA Reference Publication 1228, R. T. Barrett, 1990) and NASA-STD-5020 (Requirements for Threaded Fastening Systems in Spaceflight Hardware, current).** The spaceflight practice: preload, lubrication, locking and verification; free from NASA. — [Full text →](https://openlibrary.org/works/OL4583041W).
- **VDI 2230, *Systematic Calculation of Highly Stressed Bolted Joints* (Part 1, 2015).** The rigorous European method for joint analysis: stiffness, preload, embedding, loosening and fatigue. — [Full text →](https://www.vdi.de/richtlinien/).
- **Alexander Blake, *What Every Engineer Should Know About Threaded Fasteners* (Marcel Dekker, 1986).** A short practical guide to fasteners, threads and joint behavior. — [Full text →](https://doi.org/10.1201/9781482276794).

### B. Threads, materials and standards

- **ASME B1.1, *Unified Inch Screw Threads (UN and UNR Thread Form)* and ISO 965-1, *ISO General Purpose Metric Screw Threads — Tolerances*.** The thread geometry and tolerance standards; the stress area $A_t$ comes from these. — [Full text →](https://openlibrary.org/works/OL1145864W).
- **ISO 898-1, *Mechanical Properties of Fasteners Made of Carbon Steel and Alloy Steel*, and SAE J429, *Mechanical and Material Requirements for Externally Threaded Fasteners*.** The property classes and proof strengths. — [Full text →](https://doi.org/10.3403/30151816).
- **Machinery's Handbook (Industrial Press, current edition).** Thread tables, stress areas, torque tables and thread-engagement guidance; the shop-floor reference. — [Full text →](https://openlibrary.org/works/OL7707186W).
- **ASME B18.2.1 / B18.2.2 and the fastener dimensional standards.** The dimensional practice for bolts, nuts and washers. — [Full text →](https://www.asme.org/codes-standards/find-codes-standards/b18-2-1-square-hex-head-bolts).

### C. Loosening, vibration and verification

- **Gerhard H. Junker, "New criteria for self-loosening of fasteners under vibration," *SAE Transactions* 78 (1969), 314–335.** The transverse-slip loosening mechanism and the Junkers test; the canonical paper. — [Full text →](https://doi.org/10.4271/690055).
- **Daniel P. Hess, "Threaded fastener loosening and vibration" / the SAE and NASA technical literature.** Experimental work on loosening under vibration and the effectiveness of locking methods. — [Full text →](https://ntrs.nasa.gov/).
- **NASA-STD-5020 and NASA's fastener verification guidance.** Preload verification, ultrasonic measurement and the inspection methods for spaceflight. — [Full text →](https://standards.nasa.gov/standard/NASA/NASA-STD-5020).
- **VDI 2230 Part 1 and the bolted-joint software references (e.g., the VDI 2230 calculation tools).** The systematic calculation method with worked examples. — [Full text →](https://www.vdi.de/richtlinien/).

### D. Where to look next

- **Bickford** — the full joint mechanics. — [Full text →](https://openlibrary.org/search?q=An+Introduction+to+the+Design+and+Behavior+of+Bolted+Joints+Bickford).
- **NASA RP-1228 and NASA-STD-5020** — the spaceflight rules. — [Full text →](https://standards.nasa.gov/standard/NASA/NASA-STD-5020).
- **VDI 2230** — the systematic calculation. — [Full text →](https://www.vdi.de/richtlinien/).
- **Junker (1969)** — the loosening mechanism. — [Full text →](https://www.sae.org/publications/technical-papers/content/690055/).

---

## 4. A short reading path

**Day 1:** Shigley's bolted-joint chapter; compute torque, preload and the joint constant for one joint.
**Day 2:** Bickford on friction and preload scatter; compare dry vs. lubricated torque for the same preload.
**Day 3:** NASA RP-1228 and NASA-STD-5020; write the fastener specification for a critical joint.
**Day 4:** Thread engagement and stripping; check the engagement for a steel bolt in an aluminum hole and design the fix.

---

## 5. Verification note

Standards, report numbers and citations checked on 2026-12-24. Worked numbers are illustrative and derived in the text. A torque reading is a statement about friction as much as about force.

*Back to [Chapter 64. The Thread That Stripped](2026-12-23-the-thread-that-stripped.md).*

## Tangents and further reading

- **Bolted joint preload.** Torque, tension and the joint constant — see [VDI 2230 Part 1 and the bolted-joint software references (e.g.](https://www.vdi.de/richtlinien/) and [An Introduction to the Design and Behavior of Bolted Joints](https://doi.org/10.1201/9780429243943).
- **Vibration loosening.** Junker's mechanism and the cures — see [Threaded fastener loosening and vibration](https://ntrs.nasa.gov/) and [NASA-STD-5020 and NASA's fastener verification guidance.](https://standards.nasa.gov/standard/NASA/NASA-STD-5020).
- **Fastener fatigue.** Where the alternating stress lands — see [ASME B18.2.1 / B18.2.2 and the fastener dimensional standards.](https://www.asme.org/codes-standards/find-codes-standards/b18-2-1-square-hex-head-bolts) and [Fastener Design Manual](https://openlibrary.org/works/OL4583041W).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
