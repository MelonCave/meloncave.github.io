# Appendix — The Feedback Loop That Sang: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 96. The Feedback Loop That Sang](2026-12-23-the-feedback-loop-that-sang.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** Feedback is how a system corrects itself, and stability is the condition under which the correction does not become an oscillation. The dream's hunting thermostat — full on, full off, overshoot hot and cold — is the textbook symptom of gain without damping and a delay in the loop. This appendix covers transfer functions, PID, stability margins, delay and digital control, with references for a deep dive.

---

## 1. The constrained introduction: a loop, a gain and a phase

**Feedback control compares a measurement with a reference and acts on the error.** The canonical block diagram has a controller $C(s)$, a plant $G(s)$, a sensor $H(s)$ and a summing junction with negative feedback; the loop gain is $L(s)=C(s)G(s)H(s)$, and the closed-loop response is governed by $1+L(s)=0$. Stability means all roots of the characteristic equation lie in the left half-plane (continuous time) or inside the unit circle (discrete time). The classical frequency-domain tools — Bode plots, Nyquist criterion, gain and phase margins — read stability and robustness from the loop's frequency response; the state-space tools (controllability, observability, pole placement, LQR, Kalman filtering) handle multivariable and modern design. The standard texts (Ogata, Nise, Franklin-Powell-Emami-Naeini, Åström & Murray) cover both.

**PID is the workhorse and its terms have clear roles.** Proportional action $K_p$ gives speed and reduces steady error but raises overshoot; integral action $K_i$ eliminates steady-state error but adds phase lag and can wind up under saturation; derivative action $K_d$ adds damping and anticipation but amplifies measurement noise, so practical PID uses a filtered derivative and setpoint weighting. Tuning rules (Ziegler-Nichols, Cohen-Coon, Dahlin) are starting points; the real design uses the model and the margins (phase margin ≥ 45–60°, gain margin ≥ 6–10 dB), plus anti-windup and bumpless transfer. The dream's thermostat was an on-off controller with hysteresis (a bang-bang controller) and a long sensor/pipe delay: it will hunt by design unless the deadband and the cycle timing are set.

**Delay is the enemy of gain.** A transport delay $T_d$ contributes phase lag $-\omega T_d$ that grows linearly with frequency; every real loop has delay from sensing, computation, actuation and transport (the pipe of cold water). The phase margin limits the bandwidth to roughly $1/(3T_d)$ for a well-damped loop; pushing the gain higher for faster response eats the margin and the loop rings. The remedies are physical (move the sensor, shorten the pipe, reduce inertia) and algorithmic (Smith predictor, model predictive control, feedforward), and the modern MPC literature is the systematic answer for constrained multivariable loops with delay.

**Discrete-time and practical design.** Sampling a continuous loop introduces a half-sample delay and aliasing; the sample rate should be at least 10–30× the desired bandwidth for a well-behaved digital loop, and the z-domain design must check the same margins. Practical issues — actuator saturation, rate limits, noise, quantization, sensor faults, mode switching — are where the textbook loop meets the hallway; the robustness analysis (small-gain, structured singular value) is the formal answer. The reference shelf: Ogata and Franklin et al. for classical and state-space; Åström & Murray for the modern networked/embedded view; Skogestad & Postlethwaite for robustness.

---

## 2. Worked numbers

- **Second-order overshoot:** $\zeta=0.3$ → $M_p=\exp(-\pi\cdot0.3/\sqrt{1-0.09})\approx0.37$ (37% overshoot); $\zeta=0.7$ → ≈4.6%. The dream's room is around $\zeta\approx0.2$–$0.3$.
- **Delay and bandwidth:** delay 30 s → usable crossover $\omega_c\lesssim1/(3\times30)=0.011$ rad/s (period ~9 min); pushing the gain for a 2-minute response will ring.
- **Gain margin:** if at the phase crossover (∠L = −180°) the loop magnitude is 0.25 (−12 dB), the gain margin is 12 dB; a 4× gain increase takes it to the stability edge.

---

## 3. Annotated bibliography

### A. Control textbooks

- **Katsuhiko Ogata, *Modern Control Engineering* (5th ed., Pearson, 2010).** The classic: transfer functions, transient and steady-state response, Routh–Hurwitz, root locus, Bode, Nyquist, PID and state space; generous worked examples. — [Full text →](https://openlibrary.org/works/OL2717669W).
- **Norman S. Nise, *Control Systems Engineering* (current edition, Wiley).** The practical undergraduate text with MATLAB examples and clear margin explanations. — [Full text →](https://openlibrary.org/works/OL3505210W).
- **Gene F. Franklin, J. David Powell & Abbas Emami-Naeini, *Feedback Control of Dynamic Systems* (current edition, Pearson).** A rigorous and readable treatment of classical and state-space design. — [Full text →](https://openlibrary.org/works/OL2716594W).
- **Karl Johan Åström & Richard M. Murray, *Feedback Systems: An Introduction for Scientists and Engineers* (Princeton, 2008; 2nd ed. free online).** The modern systems view: feedback, stability, PID, frequency domain, state space and robustness; the best free reference. — [Full text →](https://doi.org/10.5860/choice.46-2107).
- **Sigurd Skogestad & Ian Postlethwaite, *Multivariable Feedback Control: Analysis and Design* (2nd ed., Wiley, 2005).** The rigorous robustness and multivariable design text; the deep end. — [Full text →](https://openlibrary.org/works/OL2537626W).

### B. PID and practical tuning

- **Karl Johan Åström & Tore Hägglund, *PID Controllers: Theory, Design, and Tuning* (2nd ed., ISA, 1995).** The definitive PID book: structure, tuning, anti-windup, limitations. — [Full text →](https://openlibrary.org/works/OL3332630W).
- **Aidan O'Dwyer, *Handbook of PI and PID Controller Tuning Rules* (3rd ed., Imperial College Press, 2009).** The compendium of tuning rules and their origins; a reference for the practitioner. — [Full text →](https://doi.org/10.1142/p424).
- **The Åström & Murray free online edition** and the control-education resources at Caltech (CDS 101/110 notes).** The teaching path; free online. — [Full text →](https://fbswiki.org/).

### C. Delay, digital and modern control

- **J. E. Marshall, *Control of Time-Delay Systems* (IEE, 1979) and the Smith predictor literature.** The classical treatment of loop delay and the compensation methods. — [Full text →](https://openlibrary.org/works/OL6398589W).
- **Graham C. Goodwin, Stefan F. Graebe & Mario E. Salgado, *Control System Design* (Prentice Hall, 2001).** The unifying design view including delay, sampling and robustness. — [Full text →](https://openlibrary.org/works/OL21156172W).
- **John G. Truxal / the classical servomechanism literature.** The historical engineering view of the loop and the margins; useful perspective on "why the loop sings." — [Full text →](https://openlibrary.org/search?q=Truxal+Automatic+Feedback+Control+Systems).
- **IEEE Control Systems Magazine and the IFAC proceedings (current).** The current research and application literature; useful for networked and embedded control. — [Full text →](https://ieeexplore.ieee.org/xpl/RecentIssue.jsp?punumber=37).

### D. Where to look next

- **Åström & Murray, *Feedback Systems*** — free online; the best starting text. — [Full text →](https://fbswiki.org/).
- **Ogata / Franklin et al.** — the classical design and worked problems. — [Full text →](https://openlibrary.org/search?q=Modern+Control+Engineering+Ogata).
- **Åström & Hägglund** — PID tuning and anti-windup. — [Full text →](https://openlibrary.org/search?q=PID+Controllers+Astrom+Hagglund).
- **Skogestad & Postlethwaite** — robustness and the multivariable case. — [Full text →](https://openlibrary.org/search?q=Multivariable+Feedback+Control+Skogestad+Postlethwaite).

---

## 4. A short reading path

**Day 1:** Åström & Murray chapters 1–3; model a first-order plant and close a proportional loop.
**Day 2:** Second-order response and PID; simulate $\zeta=0.3$ vs 0.7 and tune $K_p$, $K_i$, $K_d$ in a spreadsheet.
**Day 3:** Bode and Nyquist; compute phase and gain margins for a loop with a delay.
**Day 4:** Discrete-time and practical issues: sample rate, anti-windup, saturation; re-check one loop at the real sample rate.

---

## 5. Verification note

Citations and textbook editions checked on 2026-12-24. Worked numbers are illustrative and derived in the text. A loop with gain and delay and no damping does not control; it sings.

*Back to [Chapter 96. The Feedback Loop That Sang](2026-12-23-the-feedback-loop-that-sang.md).*

## Tangents and further reading

- **PID tuning.** Gain, damping and the phase margin — see [Handbook of PI and PID Controller Tuning Rules](https://doi.org/10.1142/p424) and [PID Controllers: Theory, Design, and Tuning](https://openlibrary.org/works/OL3332630W).
- **Time delay.** The pipe that makes the loop sing — see [Control of Time-Delay Systems](https://openlibrary.org/works/OL6398589W) and [IEEE Control Systems Magazine and the IFAC proceedings (current).](https://ieeexplore.ieee.org/xpl/RecentIssue.jsp?punumber=37).
- **Feedback theory.** From block diagram to stability theorem — see [Multivariable Feedback Control: Analysis and Design](https://openlibrary.org/works/OL2537626W) and [Feedback Systems: An Introduction for Scientists and Engineers](https://doi.org/10.5860/choice.46-2107).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
