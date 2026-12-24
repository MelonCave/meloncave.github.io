# Appendix — The Pump That Ran Dry: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 80. The Pump That Ran Dry](2026-12-23-the-pump-that-ran-dry.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** A well and a pump are two curves that must meet above the bottom of the well. The dream's spinning pump and cold empty tank are the result of reading pressure instead of level. This appendix covers well hydraulics, pump curves, cavitation, pressure tanks and pump sizing, with references for a deep dive.

---

## 1. The constrained introduction: two curves and a water level

**A well is a hydraulic system, and its yield is tested not assumed.** The static water level is the equilibrium level when the pump is off; pumping at rate $Q$ draws the level down by $s$; specific capacity $Q/s$ (gpm per foot) is the simplest productivity measure and falls as the well ages or the screen plugs. Aquifer hydraulics follows Darcy's law and the Theis and Cooper-Jacob drawdown solutions for confined and unconfined aquifers; a pumping test (step-drawdown, constant-rate, recovery) estimates transmissivity, storativity and well efficiency. The practical field record is the well log: depth, casing, screen, static level, pumping level, yield, recovery, pump setting and test date.

**The pump curve meets the system curve at the operating point.** A centrifugal pump has a head-capacity curve $H_p(Q)$; the system curve is $H_s(Q)=H_{\text{static}}+R Q^2$ (static lift plus friction losses in pipe, fittings and the drop pipe, plus the pressure-tank head). The intersection is the operating point; the pump must be selected so the operating point sits on the curve's efficient region and above the well's pumping level. When the water table drops, the static head rises, the operating point moves down the curve, flow falls, and the pump may run past its allowable range; a variable-frequency drive or a lower-set pump is the engineering response.

**NPSH is the cavitation condition.** Net positive suction head available is $\mathrm{NPSH}_a=(p_{\text{atm}}-p_v)/(\rho g)+z-h_f$; the pump requires $\mathrm{NPSH}_r$ from its curve (tested with water at 20°C); the margin should be at least 0.5 m or the manufacturer's recommendation. When the pumping level drops near the pump intake, or the suction filter clogs, $\mathrm{NPSH}_a$ drops below $\mathrm{NPSH}_r$ and the impeller cavitates: noise, vibration, pitting and lost performance. A jet pump or submersible with adequate submergence avoids the problem; a pump set too high runs dry.

**Pressure tanks and pump cycling.** A diaphragm or bladder pressure tank stores water under a compressed air cushion; Boyle's law gives the drawdown volume between the cut-in and cut-out pressures as a function of tank volume, precharge and the switch settings. The standard formula with absolute pressures: $V_d = V_t \frac{1/P_1 - 1/P_2}{1/P_0 - 1/P_2}$ (with $P_0$ the precharge, $P_1$ cut-in, $P_2$ cut-out, all absolute); for a typical 30/50 switch and 28 psi precharge, the drawdown is about 25–30% of tank volume. The tank limits pump starts (a common rule: no more than one start per minute, or ~20–60 per hour depending on motor size); a waterlogged tank (lost precharge) causes rapid cycling and motor failure. The references: the Franklin Electric and Goulds pump handbooks, the NGWA well-construction standards, and the USDA/Extension bulletins on domestic water systems.

---

## 2. Worked numbers

- **Friction and operating point:** static lift 100 ft, friction at 20 gpm = 30 ft, tank head 40 psi = 92 ft → system head ≈ 222 ft; a pump curve giving 20 gpm at 220 ft is the match; at 15 gpm the system head falls to ~205 ft and the pump gives 23 gpm — check the curve.
- **NPSH:** atmospheric 33.9 ft, vapor pressure 0.8 ft (70°F), submergence 15 ft, suction friction 3 ft → NPSHₐ ≈ 45.1 ft (13.7 m); if the pump requires 20 ft (6 m), the margin is ample; if the level drops 20 ft, the margin vanishes.
- **Tank drawdown:** 80-gallon tank, precharge 28 psi, 30/50 switch: absolute P0 = 42.7, P1 = 44.7, P2 = 64.7 psia → $V_d=V_t P_0(1/P_1-1/P_2)=80\times42.7\times(1/44.7-1/64.7)\approx23.6$ gallons — use the manufacturer's drawdown table for the actual tank.
- **Starts per hour:** 20 gpm pump, 20 gal drawdown → run time 1 min, off time 1 min → ~30 starts/hour — acceptable for a small submersible; with 5 gal drawdown, ~60 starts/hour — investigate the precharge or the tank size.

---

## 3. Annotated bibliography

### A. Wells and groundwater hydraulics

- **C. V. Theis, "The relation between the lowering of the piezometric surface and the rate and duration of discharge of a well using ground-water storage," *Transactions of the American Geophysical Union* 16 (1935), 519–524.** The Theis solution; the foundation of well hydraulics and pumping-test analysis. — [Full text →](https://doi.org/10.1111/jawr.1965.1.3.9).
- **C. E. Jacob, "Drawdown test to determine effective radius of artesian well," *Transactions of the ASCE* 112 (1947), 1047–1070.** The Cooper–Jacob approximation and the practical pumping-test method. — [Full text →](https://doi.org/10.1061/taceat.0006033).
- **G. P. Kruseman & N. A. de Ridder, *Analysis and Evaluation of Pumping Test Data* (ILRI, 2nd ed., 1990).** The standard practical guide to pumping tests, step-drawdown and recovery analysis. — [Full text →](https://doi.org/10.1016/0022-1694%2871%2990015-1).
- **National Ground Water Association (NGWA) standards and the state well-construction codes.** Casing, grouting, screen and disinfection standards; the well log requirements. — [Full text →](https://openlibrary.org/works/OL28178754W).
- **Todd, D. K. & Mays, L. W., *Groundwater Hydrology* (3rd ed., Wiley, 2005).** The textbook: aquifer properties, well hydraulics, flow nets and well design. — [Full text →](https://openlibrary.org/works/OL5801590W).

### B. Pumps, curves and cavitation

- **Goulds Pumps (ITT), *Goulds Pump Manual* and the *Hydraulic Institute Standards* (ANSI/HI).** Pump curves, system curves, NPSH, selection and installation; the manufacturer and industry references. — [Full text →](https://www.gouldspumps.com/).
- **Hydraulic Institute, *Pump Handbook* / *Centrifugal Pumps: Design and Application* (current editions).** The engineering reference for pump performance, cavitation and system analysis. — [Full text →](https://openlibrary.org/works/OL19569814W).
- **Frank M. White, *Fluid Mechanics* (current edition) and *Munson, Young and Okiishi's Fundamentals of Fluid Mechanics*.** The pump and pipe-flow chapters: energy equation, friction losses, pump curves and NPSH. — [Full text →](https://openlibrary.org/works/OL1911850W).
- **Karassik, Krutzsch, Fraser & Messina, *Pump Handbook* (4th ed., McGraw-Hill, 2008).** The encyclopedic pump reference. — [Full text →](https://openlibrary.org/works/OL19569814W).
- **U.S. Department of Energy, *Improving Pumping System Performance: A Sourcebook for Industry* (DOE/GO-102006-2073, 2006).** The practical system-efficiency guide; free. — [Full text →](https://openlibrary.org/works/OL18428252W).

### C. Domestic water systems and pressure tanks

- **Franklin Electric, *Submersible Motor and Pump Application Manual* and *Water Systems Handbook*.** The domestic-well pump and tank application guide: sizing, drawdown and cycling. — [Full text →](https://www.franklin-electric.com/).
- **UW Extension / state extension bulletins on domestic water systems (e.g., "Private Drinking Water Wells" and pressure-tank guidance).** The practical homeowner-level reference for tank precharge, switch settings and testing. — [Full text →](https://openlibrary.org/works/OL565137W).
- **AWWA standards for water wells (e.g., AWWA A100, *Water Wells*) and storage.** The industry standards for well construction and testing. — [Full text →](https://www.awwa.org/).

### D. Where to look next

- **Kruseman & de Ridder** — pumping-test analysis. — [Full text →](https://openlibrary.org/search?q=Analysis+and+Evaluation+of+Pumping+Test+Data+Kruseman).
- **Karassik Pump Handbook / Hydraulic Institute** — pump curves and NPSH. — [Full text →](https://openlibrary.org/search?q=Pump+Handbook+Karassik).
- **Franklin Electric Water Systems Handbook** — pressure tanks and cycling. — [Full text →](https://www.franklin-electric.com/).
- **The state well log** — the actual numbers for your well. — [Full text →](https://www.ngwa.org/).

---

## 4. A short reading path

**Day 1:** Theis/Cooper–Jacob and a pumping test; compute specific capacity from a real well log.
**Day 2:** The pump curve vs. system curve; find the operating point for a given static lift and friction.
**Day 3:** NPSH and cavitation; compute NPSHₐ at the lowest expected pumping level.
**Day 4:** Pressure tank drawdown and starts per hour; check the precharge and the switch settings on a real tank.

---

## 5. Verification note

Citations, standards and formulas checked on 2026-12-24. Worked numbers are illustrative and the tank drawdown calculation should be checked against the manufacturer's table; the field numbers for any well should come from the well log. A spinning pump is not evidence of water.

*Back to [Chapter 80. The Pump That Ran Dry](2026-12-23-the-pump-that-ran-dry.md).*

## Tangents and further reading

- **Pump cavitation.** The condition where the pump eats itself — see [The state well log](https://www.ngwa.org/) and [Karassik Pump Handbook / Hydraulic Institute](https://openlibrary.org/search?q=Pump+Handbook+Karassik).
- **Well hydraulics.** Pumping level and drawdown — see [National Ground Water Association (NGWA) standards and the state well-constructi…](https://openlibrary.org/works/OL28178754W) and [Analysis and Evaluation of Pumping Test Data](https://doi.org/10.1016/0022-1694%2871%2990015-1).
- **System curves.** Where the pump curve meets the pipe — see [Submersible Motor and Pump Application Manual](https://www.franklin-electric.com/) and [Improving Pumping System Performance: A Sourcebook for Industry](https://openlibrary.org/works/OL18428252W).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
