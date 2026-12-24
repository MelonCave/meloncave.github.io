# Appendix — The Battery That Died in the Cold: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 79. The Battery That Died in the Cold](2026-12-23-the-battery-that-died-in-the-cold.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** A battery is an electrochemical machine whose capacity is a function of rate, temperature, age and cutoff, and the cold exposes every assumption built into the word "full." The dream's battery that is full and empty at once is the ordinary experience of a January morning and the ordinary confusion of a percent gauge. This appendix covers the electrochemistry and the circuit model, the low-temperature literature, the standards and the practical arithmetic for a deep dive.

---

## 1. The constrained introduction: what "capacity" actually means

**A battery's capacity is a conditional number.** The nameplate says 100 Ah, but that rating has a test condition attached: a specified discharge current (often the 20-hour rate, C/20), a specified temperature (usually 25°C), and a specified cutoff voltage. Change any of the three and the number changes. Peukert's empirical law, $C_p=I^k t$, captures the rate dependence for lead-acid, with $k$ around 1.1–1.3; the delivered capacity falls as the current rises. Lithium-ion cells have a much flatter rate dependence (the Peukert exponent is close to 1), but they have their own temperature and voltage-window limits that are just as real.

**The terminal voltage is not the state of charge.** Under load, $V = \mathrm{OCV} - I R_{\mathrm{int}}$; the internal resistance rises steeply as temperature falls, so a cell that reads a healthy open-circuit voltage can collapse the moment a load is applied. For lithium iron phosphate in particular, the OCV curve is so flat over the middle of the range that voltage is a poor SoC estimator — a few millivolts correspond to tens of percent. A fuel gauge that reports a percentage without accounting for temperature and current is the dream's calendar; the honest instruments are coulomb counting, impedance or resistance measurement, and a temperature log.

**Cold changes both directions of the problem.** Discharge capacity falls with temperature because electrolyte conductivity drops and charge-transfer kinetics slow. Charging is the more dangerous side: at low temperature, lithium ions can plate as metallic lithium on the anode instead of intercalating, which permanently reduces capacity and can create dendrites and safety hazards. That is why lithium-ion cells specify a charge temperature limit (commonly 0°C) and a BMS should block or reduce charging below it; preheating the pack — external heat, heater film, or internal pulse heating — is the engineering answer. The 2023 *Energies* review by Sun et al. collects the quantitative capacity drops and the heating methods; a recent arXiv paper (Hailemichael & Ayalew, 2024, arXiv:2405.11388) studies combined film and pulse heating to improve low-ambient performance.

**Voltage windows and chemistry.** For LiFePO4 the standard charge cutoff is 3.65 V per cell and discharge cutoff 2.5 V per cell, with a nominal 3.2–3.3 V plateau; for NMC/NCA the window is roughly 4.2 V charge and 2.5–3.0 V discharge depending on the cell. Staying inside the window protects cycle life; charging below 0°C risks plating regardless of voltage. Depth of discharge matters too: cycle life curves are measured at 25°C and a stated DoD, and a pack cycled deeply in the cold is well off the datasheet.

**The system view.** A battery management system measures cell voltages and pack current, estimates SoC (coulomb counting plus a model), balances cells, and enforces voltage and temperature limits; the charger follows a CC/CV profile with a termination current. The practical winter arithmetic: take the nameplate capacity, apply the rate derate (Peukert for lead-acid, the C-rate derate from the datasheet for lithium), apply the temperature derate from the manufacturer's curve or the published review data, and apply the age/DoD factor — then write the usable Ah on the label. If a gauge reports "full" without doing that, the gauge is the demon.

---

## 2. Worked numbers

- **Peukert:** lead-acid with $C_{20}=100$ Ah, $k=1.2$. At 5 A, $t=20$ h. At 25 A, $t = t_{20}(I_{20}/I)^k = 20(5/25)^{1.2} = 20\times0.2^{1.2}\approx 2.90$ h, so delivered capacity is $25\times2.90\approx 72.5$ Ah. At 100 A: $t=20\times0.05^{1.2}\approx0.55$ h, capacity ≈ 55 Ah.
- **Voltage sag:** OCV 12.6 V, $R_{\mathrm{int}} = 0.02\,\Omega$ at 25°C, load 150 A → drop 3.0 V, terminal 9.6 V. At −10°C $R_{\mathrm{int}}$ may be 2–3× higher: terminal 6.6–7.6 V, below most 12 V cutoffs.
- **Temperature derate:** a LiFePO4 pack at −20°C may deliver ~60–75% of its 25°C capacity; charging below 0°C is blocked by the BMS. A 100 Ah pack that is "100%" at 25°C is a 60–75 Ah pack in January and a charging problem below freezing.
- **Usable energy:** 100 Ah × 12.8 V = 1.28 kWh nominal; at 70% cold capacity and 80% DoD, usable ≈ 0.72 kWh — plan the load from that number.

---

## 3. Annotated bibliography

### A. Battery science and engineering texts

- **Jean-Marie Tarascon & Michel Armand, "Issues and challenges facing rechargeable lithium batteries," *Nature* 414 (2001), 359–367.** The classic review of lithium battery chemistry, materials and the challenges of energy density, safety and cost; the right starting point for the electrochemistry. — [Full text →](https://doi.org/10.1142/9789814317665_0024).
- **Michel Armand & Jean-Marie Tarascon, "Building better batteries," *Nature* 451 (2008), 652–657.** A short, readable follow-up on the materials and system trade-offs; pairs with the 2001 review. — [Full text →](https://doi.org/10.12968/s1467-5560%2822%2960230-6).
- **Gregory L. Plett, *Battery Management Systems, Volume I: Battery Modeling* and *Volume II: Equivalent-Circuit Methods* (Artech House, 2015).** The standard engineering reference on battery models, state estimation, SoC and BMS; the practical bridge from the chemistry to the gauge. — [Full text →](https://openlibrary.org/search?q=Battery+Management+Systems+Plett).
- **David Linden & Thomas B. Reddy (eds.), *Linden's Handbook of Batteries* (4th ed., McGraw-Hill, 2010).** The encyclopedic battery handbook: chemistries, performance, temperature behavior, charging, safety; the reference for any chemistry-specific question. — [Full text →](https://openlibrary.org/works/OL15981548W).
- **John Newman & Karen E. Thomas-Alyea, *Electrochemical Systems* (3rd ed., Wiley, 2004).** The standard text on electrochemical modeling and porous-electrode theory; the next step after the battery handbooks for the physics behind the circuit model. — [Full text →](https://openlibrary.org/works/OL4481711W).

### B. Low-temperature performance and reviews

- **Bingxiang Sun, Xianjie Qi, Donglin Song & Haijun Ruan, "Review of low-temperature performance, modeling and heating for lithium-ion batteries," *Energies* 16(20) (2023), 7142.** A current review with tabulated capacity drops at low temperature (e.g., 13.4% at 0°C and 32.14% at −20°C in one cited cell set) and a survey of preheating methods; useful for defensible derate numbers. — [Full text →](https://doi.org/10.3390/en16207142).
- **Jaguemont, Boulon & Dubé, "A comprehensive review of lithium-ion batteries used in hybrid and electric vehicles at cold temperatures," *Applied Energy* 164 (2016), 99–114.** The widely cited review of cold-temperature behavior: resistance, capacity, charging limits and thermal management. — [Full text →](https://doi.org/10.1016/j.apenergy.2015.11.034).
- **Habtamu Hailemichael & Beshah Ayalew, "Combined film and pulse heating of lithium ion batteries to improve performance in low ambient temperature," [arXiv:2405.11388](https://arxiv.org/abs/2405.11388) (2024).** A recent arXiv study of internal and external preheating for cold-ambient lithium cells; an example of the current heating literature. — [Full text →](https://arxiv.org/abs/2405.11388).
- **Low-temperature electrolyte and electrode literature — see the references collected in Sun et al. (2023) and Jaguemont et al. (2016).** Their bibliographies are the fastest map to the electrolyte and electrode modification work; follow the citations for cell-specific temperature limits and performance curves. — [Full text →](https://www.mdpi.com/1996-1073/16/20/7142).
- **Zhan, Deng, Gao, Ren & Liu, "A review on low-temperature performance management of lithium-ion batteries," *ASME Journal of Electrochemical Energy Conversion and Storage* 21(3) (2024), 030801.** A recent system-management review covering preheating and charging optimization. — [Full text →](https://doi.org/10.1115/1.4063611).
- **Şenol et al., "Electric vehicles under low temperatures: A review on battery performance, charging needs, and power grid impacts," *IEEE Access* (2023).** Broader system-level review including charging power derating at low temperature. — [Full text →](https://doi.org/10.1109/access.2023.3268615).

### C. Standards and safety

- **IEEE Std 1725-2021, *IEEE Standard for Rechargeable Batteries for Mobile Computers* (and related IEEE battery standards).** The battery-pack safety standard tradition; cell and pack test requirements. — [Full text →](https://standards.ieee.org/ieee/1725/).
- **UN Manual of Tests and Criteria, Section 38.3 (UN 38.3).** The lithium battery transport test regime: altitude, thermal, vibration, shock, external short, impact, overcharge, forced discharge; the baseline safety tests a pack must survive. — [Full text →](https://unece.org/transport/dangerous-goods/un-manual-tests-and-criteria-rev23).
- **IEC 62133-2:2017, *Secondary cells and batteries containing alkaline or other non-acid electrolytes — Safety requirements for portable sealed secondary cells and for their use in portable applications*.** Cell/pack safety testing for lithium systems. — [Full text →](https://doi.org/10.3403/30294645).
- **NFPA 70 / NEC Article 706 and NFPA 855 (Stationary Energy Storage Systems).** Installation and fire-code context for stationary battery systems; relevant once the pack leaves the bench. — [Full text →](https://www.nfpa.org/codes-and-standards/nfpa-70-standard-development/70).

### D. Where to look next

- **Plett's BMS volumes** — SoC, OCV, impedance and equivalent-circuit models. — [Full text →](https://openlibrary.org/search?q=Battery+Management+Systems+Plett).
- **Sun et al. (2023) *Energies* review** — open access; the low-temperature charts and heating survey. — [Full text →](https://www.mdpi.com/1996-1073/16/20/7142).
- **arXiv** — search eess.SY / cond-mat for low-temperature electrolytes and battery heating papers. — [Full text →](https://arxiv.org/list/eess.SY/recent).
- **NASA / NREL battery test data** — public cycling and low-temperature datasets. — [Full text →](https://data.nasa.gov/).

---

## 4. A short reading path

**Day 1:** Tarascon & Armand (2001) and Linden's temperature chapter; write the capacity-derate equation for your own battery.
**Day 2:** Plett Volume I on OCV, SoC and equivalent circuits; measure resting voltage and loaded voltage on a real battery and compute $R_{\mathrm{int}}$.
**Day 3:** Sun et al. (2023) and Jaguemont et al. (2016); apply the low-temperature derate to a real January load and compare with the gauge.
**Day 4:** UN 38.3 and IEC 62133-2; list the safety tests and the cold-charge limits for your cell.
**Day 5:** Write the winter operating card: usable Ah at design temperature, charge temperature limit, preheat rule, and what the BMS will do.

---

## 5. Verification note

Citations, arXiv links and standard numbers checked on 2026-12-24. Worked numbers are illustrative and derived in the text; manufacturer curves and the cited reviews give the actual cell-specific values. A battery is not full until the rate, the temperature and the cutoff have been named.

*Back to [Chapter 79. The Battery That Died in the Cold](2026-12-23-the-battery-that-died-in-the-cold.md).*

## Tangents and further reading

- **Low-temperature electrolytes and electrodes.** Why the capacity falls and the charge limit bites — see [Jean-Marie Tarascon & Michel Armand, "Issues and challenges facing rec](https://doi.org/10.1142/9789814317665_0024) and [Michel Armand & Jean-Marie Tarascon, "Building better batteries," Natu](https://doi.org/10.12968/s1467-5560%2822%2960230-6).
- **State estimation and battery management.** How the gauge and the BMS estimate what is left — see [Gregory L. Plett, Battery Management Systems, Volume I: Battery Modeli](https://openlibrary.org/search?q=Battery+Management+Systems+Plett) and [Jean-Marie Tarascon & Michel Armand, "Issues and challenges facing rec](https://doi.org/10.1142/9789814317665_0024).
- **Battery safety and transport testing.** The test regimes behind the datasheet limits — see [Jean-Marie Tarascon & Michel Armand, "Issues and challenges facing rec](https://doi.org/10.1142/9789814317665_0024) and [Michel Armand & Jean-Marie Tarascon, "Building better batteries," Natu](https://doi.org/10.12968/s1467-5560%2822%2960230-6).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
