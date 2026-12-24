# Appendix — The Bearing That Died at the Same Hour: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 44. The Bearing That Died at the Same Hour](2026-12-23-the-bearing-that-died-at-the-same-hour.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** A bearing failure is a small machine with a big statistical tail: the physics of contact fatigue, the distribution of failure times, and the maintenance schedule that produced all those 2:14s. The dream's row of bearings that all die at the same hour is the textbook signature of a shared cause — or of a failure-time distribution that was never fitted. This appendix gives the reliability mathematics, the bearing-life standards, the lubrication and condition-monitoring background, and the current literature for a deep dive.

---

## 1. The constrained introduction: distributions, bearings and the 2:14 pattern

**Reliability starts by treating failure time as a random variable.** The Weibull distribution, introduced by Waloddi Weibull for fatigue and widely adopted after his 1951 paper, has two parameters: characteristic life $\eta$ (the time by which 63.2% of units fail) and shape $\beta$ (the slope of the Weibull plot). The shape parameter is the diagnosis: $\beta<1$ means infant mortality (defects dying early), $\beta=1$ means constant-hazard random failures, $\beta>1$ means wear-out. Fit the line to the data and the mechanism says its name. The 2:14 failure pattern in the dream — identical times, no scatter — produces an almost vertical Weibull plot: either an extremely high $\beta$ wear-out cliff or, more likely, a common cause with a clock attached (a shift, a maintenance interval, a temperature cycle, a lubrication schedule). The first job is to plot the times; the second is to ask what else happens at 2:14.

**Rolling-bearing life has its own standard vocabulary.** The basic rating life is $L_{10}=(C/P)^p$ in millions of revolutions, with $p=3$ for ball bearings and $p=10/3$ for roller bearings; ISO 281 defines the rating life and adds a life-modification factor for lubrication and contamination, and a reliability factor $a_1$ for probabilities other than 90%. L10 is a property of a population, not a prediction for the one bearing on the bench. The physics behind it is contact fatigue: subsurface shear stress cycles under rotating contact produce spalling after a number of cycles that depends on load, speed and lubrication. Lubrication enters through the film ratio $\lambda = h/\sigma$ (film thickness over composite roughness): above about 3 the surfaces are fully separated, between 1 and 3 the regime is mixed, and below 1 the surfaces are in boundary contact. The same bearing at the same load fails differently at different $\lambda$, and the difference shows up in the Weibull slope.

**The bench diagnosis is a competing-risks problem.** A row of identical bearings failing at the same hour can be: a lot defect (infant mortality clustered by lot), a shared lube starvation (maintenance schedule), an installation or alignment error (same technician), a duty-cycle or load event (same process step), or a genuine wear-out cliff. The tools are the failure-time plot, the failure-mode inspection (spalling, fretting, brinelling, cage wear, discoloration from heat), the lubricant analysis, the vibration spectrum (bearing defect frequencies BPFO, BPFI, BSF and FTF from the geometry and running speed), and a check of the time record against the plant's clocks and schedules. Fitting a single Weibull to mixed causes flatters the fit and hides the mechanism; fit subpopulations or a mixture when the physical evidence suggests two causes.

**Condition monitoring and RUL.** The modern literature has moved from population statistics to per-bearing health indicators and remaining-useful-life prediction: vibration features (RMS, kurtosis, envelope-demodulated defect frequencies), temperature, oil debris and current signatures fed into statistical or deep models. Recent reviews (Song et al., 2024, *Measurement Science and Technology*; Chen et al., 2023, *Mechanical Systems and Signal Processing*) catalogue the data-driven methods and the public datasets (e.g., the NASA IMS bearing dataset, the PRONOSTIA/FEMTO dataset, the Paderborn dataset). A recent arXiv example, Wang et al. (2023), arXiv:2311.16192, uses a multi-input autoregressive model on vibration signals for bearing RUL. The engineering caution is the same as in the dream: a model trained on one duty cycle may not transfer, and a health indicator is only as good as the sensor and the baseline. Fit the Weibull, check the physics, then let the model help.

---

## 2. Worked numbers

- **Bearing L10:** a ball bearing with $C=8{,}000$ N dynamic rating and equivalent load $P=2{,}000$ N: $L_{10}=(8000/2000)^3=64$ million revolutions. At 1,500 rpm that is $64\times10^6/(1500\times60)\approx711$ hours for the 10% failure point. For a roller bearing with $p=10/3$: $(4)^{10/3}\approx101.6$ million revolutions.
- **Weibull from three points:** failures at $t = 100, 200, 400$ h with median ranks $F \approx 0.2, 0.5, 0.8$; plotting $\ln\ln(1/(1-F))$ vs $\ln t$ gives a slope near 1 — random failures, not wear-out. A set of failures all at $t=300$ h gives an almost vertical slope — look for a common cause.
- **Film ratio:** $h = 0.2\ \mu\text{m}$, $\sigma_1=\sigma_2=0.1\ \mu\text{m}$ → $\sigma=0.141\ \mu\text{m}$, $\lambda=1.41$ — mixed lubrication; a dry sump or a hot oil will push it below 1 and change the failure mode.
- **Defect frequency (ball bearing, $n$ balls, ball diameter $d$, pitch diameter $D$, contact angle $\alpha$, shaft speed $f_r$):** $\mathrm{BPFO}=\frac{n f_r}{2}\left(1-\frac{d}{D}\cos\alpha\right)$, $\mathrm{BPFI}=\frac{n f_r}{2}\left(1+\frac{d}{D}\cos\alpha\right)$. Use them on the spectrum before you replace the part.

---

## 3. Annotated bibliography

### A. Weibull and life-data analysis

- **Waloddi Weibull, "A statistical distribution function of wide applicability," *Journal of Applied Mechanics* 18(3) (1951), 293–297.** The paper that made the Weibull distribution standard; short, empirical, and worth reading for the original argument. — [Full text →](https://doi.org/10.1115/1.4010337).
- **Robert B. Abernethy, *The New Weibull Handbook* (5th ed., 2006).** The practitioner's handbook: plotting, median ranks, confidence intervals, competing risks, warranty analysis, and the "Weibull slope as a diagnostic" method; the most direct companion to the dream. — [Full text →](https://openlibrary.org/works/OL2537172W).
- **William Q. Meeker & Luis A. Escobar, *Statistical Methods for Reliability Data* (Wiley, 1998; 2nd ed. with Francisco Pascual, 2022).** The rigorous textbook: likelihood, censoring, accelerated life tests, degradation data, Bayesian methods and R packages; the reference for doing the statistics properly. — [Full text →](https://openlibrary.org/works/OL2725526W).
- **Wayne Nelson, *Accelerated Testing: Statistical Models, Test Plans, and Data Analyses* (Wiley, 2004).** Accelerated life testing and the models (Arrhenius, inverse power, Coffin-Manson) behind it; essential for translating bench failures to field life. — [Full text →](https://doi.org/10.2307/2290612).
- **NIST/SEMATECH, *e-Handbook of Statistical Methods*, §8.1.6 (Weibull analysis) and §8.1.5 (accelerated life testing).** Free online reference with worked examples and plots; a quick check on formulas and software. — [Full text →](https://www.itl.nist.gov/div898/handbook/).
- **ReliaSoft, *Weibull++ / Life Data Analysis Reference* (current online).** Software documentation that doubles as a clear tutorial on median ranks, mixture models and confidence bounds; useful when the sample is small. — [Full text →](https://openlibrary.org/works/OL33754471W).

### B. Bearing life and lubrication

- **ISO 281:2007, *Rolling bearings — Dynamic load ratings and rating life*.** The standard definition of $L_{10}$, the life modification factor $a_{\mathrm{ISO}}$, and the reliability factor $a_1$; the primary citation for the L10 formula. — [Full text →](https://doi.org/10.3403/30129168).
- **Tedric A. Harris & Michael N. Kotzalas, *Rolling Bearing Analysis* (5th ed., CRC Press, 2006; two volumes).** The comprehensive engineering text: contact stresses, load distribution, lubrication, fatigue life, vibration and failure modes. — [Full text →](https://openlibrary.org/works/OL4465430W).
- **SKF, *Rolling Bearings* catalogue (current edition, skf.com).** The manufacturer's engineering data: ratings, life equations, lubrication selection, film ratio and installation practice; a practical cross-check on ISO 281. — [Full text →](https://openlibrary.org/works/OL17780646W).
- **D. Dowson & G. R. Higginson, *Elasto-Hydrodynamic Lubrication* (Pergamon, 1966; revised 1977).** The classic EHL theory behind the film thickness $h$ and the $\lambda$ ratio in the appendix. — [Full text →](https://openlibrary.org/works/OL6669357W).
- **ASME/Shigley — Richard G. Budynas & J. Keith Nisbett, *Shigley's Mechanical Engineering Design* (11th ed., McGraw-Hill, 2020).** The undergraduate-to-practitioner bearing-life chapter: L10, equivalent loads, reliability factors and lubrication; a good first calculation before the standard. — [Full text →](https://openlibrary.org/works/OL1923658W).
- **ISO 10816 / ISO 20816 series, *Mechanical vibration — Evaluation of machine vibration by measurements on non-rotating parts*.** Vibration severity limits and measurement guidance for condition monitoring; the standard behind "the machine is running smooth." — [Full text →](https://doi.org/10.3403/01434911u).

### C. Condition monitoring and remaining useful life

- **Jiaxian Chen, Ruyi Huang, Zhuyun Chen, Wentao Mao & Weihua Li, "Transfer learning algorithms for bearing remaining useful life prediction: A comprehensive review from an industrial application perspective," *Mechanical Systems and Signal Processing* (2023), DOI 10.1016/j.ymssp.2023.110239.** A review of transfer-learning RUL methods for bearings; useful for the cross-machine generalization problem. — [Full text →](https://doi.org/10.1016/j.ymssp.2023.110239).
- **Liuyang Song, Tianjiao Lin, Ye Jin, Shengkai Zhao, Ye Li & Huaqing Wang, "Advancements in bearing remaining useful life prediction methods: a comprehensive review," *Measurement Science and Technology* 35 (2024), 092003.** A recent survey organizing physics-based, statistical and data-driven RUL methods and the public datasets. — [Full text →](https://doi.org/10.1088/1361-6501/ad5223).
- **Junliang Wang, Qinghua Zhang, Guanhua Zhu & Guoxi Sun, "Utilizing multiple inputs autoregressive models for bearing remaining useful life prediction," [arXiv:2311.16192](https://arxiv.org/abs/2311.16192) (2023).** A recent example of a deep autoregressive model on vibration signals, evaluated on the PRONOSTIA/FEMTO dataset; shows the state of the data-driven approach and its generalization limits. — [Full text →](https://arxiv.org/abs/2311.16192).
- **Hai Qiu, Jay Lee, Jing Lin & Gang Yu, "Wavelet filter-based weak signature detection method and its application on rolling element bearing prognostics," *Journal of Sound and Vibration* 289 (2006), 1066–1090.** A classic condition-monitoring paper on extracting bearing defect signatures; good background on envelope analysis and health indicators. — [Full text →](https://doi.org/10.1016/j.jsv.2005.03.007).
- **NASA Prognostics Center of Excellence, *Bearing Data Set* (IMS) and *PRONOSTIA/FEMTO* datasets.** Public run-to-failure bearing datasets for testing RUL methods; the common benchmark behind the recent deep-learning literature. — [Full text →](https://data.nasa.gov/).

### D. Where to look next

- **ISO 281 and the SKF catalogue** — the life equations with real numbers. — [Full text →](https://www.skf.com/group/products/rolling-bearings).
- **NIST/SEMATECH e-Handbook** — https://www.itl.nist.gov/div898/handbook/ — [Full text →](https://www.itl.nist.gov/div898/handbook/).
- **NASA Prognostics data** — [Full text →](https://data.nasa.gov/).
- **arXiv eess.SP / cs.LG** — search "bearing remaining useful life" for the current monthly output. — [Full text →](https://arxiv.org/list/eess.SP/recent).

---

## 4. A short reading path

**Day 1:** Abernethy's plotting chapters; plot the seven 2:14 failures and estimate the slope by hand.
**Day 2:** Meeker & Escobar on likelihood, censoring and Weibull confidence intervals; refit the sample with confidence bounds.
**Day 3:** ISO 281 and Shigley's bearing chapter; compute L10 for a real bearing and check the film ratio $\lambda$.
**Day 4:** Harris & Kotzalas on failure modes; inspect the dream's failure mode and list competing causes with a dated test for each.
**Day 5:** Song et al. (2024) and one RUL paper; compare the data-driven prediction with the Weibull baseline and write down when each would be trusted.

---

## 5. Verification note

Formulas, standards and citations checked on 2026-12-24. The L10 and film-ratio numbers in §2 are derived in the text; Weibull examples are illustrative. When seven identical parts fail at the same hour, the data have already told you that they are not seven independent parts.

*Back to [Chapter 44. The Bearing That Died at the Same Hour](2026-12-23-the-bearing-that-died-at-the-same-hour.md).*

## Tangents and further reading

- **Weibull diagnostics.** The slope that names the mechanism — see [The New Weibull Handbook](https://openlibrary.org/works/OL2537172W) and [ISO 281 and the SKF catalogue](https://www.skf.com/group/products/rolling-bearings).
- **Bearing life standards.** L10, load and lubrication — see [Rolling bearings — Dynamic load ratings and rating life](https://doi.org/10.3403/30129168) and [Advancements in bearing remaining useful life prediction methods: a comprehensiv…](https://doi.org/10.1088/1361-6501/ad5223).
- **Remaining useful life.** Condition monitoring and prediction — see [Transfer learning algorithms for bearing remaining useful life prediction: A com…](https://doi.org/10.1016/j.ymssp.2023.110239) and [Utilizing multiple inputs autoregressive models for bearing remaining useful lif…](https://arxiv.org/abs/2311.16192).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
