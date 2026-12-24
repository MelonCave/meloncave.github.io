# Chapter 80. The Pump That Ran Dry

Pull up a chair, and take a slow breath with me before we begin. Pick different ones to work on as you go, but work on at least one breathwork exercise every day — it is more important to understand your body and what your body is telling you as you breathe than it is to understand any engineering or science mumbo-jumbo. Pick something like four-square box breathing to start: inhale for four counts, hold for four, exhale for four, and hold for four — then try the 4-7-8 exercise: inhale as deeply and quickly as you can for four counts, hold for a full seven counts or maybe longer, then exhale as slowly as you can for eight counts. You should try others and pick the one that suits you best — but the important thing about dreaming is that you should be working on your breathing habits during your waking state, so that you are not in as much of an oxygen-deprived state when you are sleeping. Sweeter dreams — probably the ones you cannot remember — depend upon healthy breathing habits, and you will not develop good habits without an element of careful practice and self-coaching that comes from being very familiar with the repetitions. So know your breath FIRST, before you get excited about other factoids, because your nice mood lighting and music over a comfortable chair make every idiotic carbon copy of an old bad idea look like the patentable idea of a genius — that is how tards fool themselves. So NO coffee for these dream narratives — just oxygen for the brain.

Before the dream, a word about where dreams come from. The mind keeps the unfinished case and works it after hours — and what I had left unresolved was a pump that pumped air while the gauge said the pressure was fine. It mattered because the pump curve and the well curve meet at one point, and the point moves when the water table drops; a pump is not a promise, it is a curve.

And then, right there next to my guns, with a pump curve sheet and a well log on my knee, I must have drifted off.

In the dream, I was back at the wellhead in the field behind the old house, the one with the slab and the pressure tank and the pump house that leaned. The pump was running.

The pump was pumping air. I could hear it pulling at the bottom of the well like a straw at the end of a glass.

The water table was a staircase going down, one step each time I looked. The pressure gauge said the pressure was fine.

The pressure tank was a balloon that never filled. I put my hand on it and it was cold and empty.

I asked the pump where the water was when the pump spun. It said, "Above me somewhere."

I woke up with a snort, my water untouched, the real pump curve open on the table and the well log beside it.

I sat there for a long minute with the one question the dream left behind: where is the water when the pump spins?

You see, the real demon in our line of work isn't the pump, and it isn't the well. The demon is the spinning pump — flow mistaken for water, a pressure gauge read as a level, a pump curve compared with nothing. You can run a hundred pumps, but if the static level and the dynamic level were never logged, if the well's drawdown was never measured against the pump curve, then the pump is not delivering. It's spinning.

That's the fountainhead of everything we do: the pump curve and the well curve meet at a point, and the point moves when the level drops. If you want water instead of noise, log the static and dynamic level, check NPSH, and size the pump to the well as it actually is.

Now, do not flip past the appendix. **The appendix is the point of this whole exercise**, the serious engineering and scientific core the dream was only the door to. It comes in two parts. **Part One**, below, is the field math — six tools from well hydraulics and pumps. **Part Two** is the full companion file with the expansive introduction and the fully annotated bibliography. It is linked at the end of Part One.

---

## Appendix — Part One: The Field Math of Wells and Pumps

Here is the hardware behind the story. When you are trying to tell a pumping well from a spinning pump, these are the tools that keep you honest.

### 1. Static and Dynamic Level, Drawdown, Specific Capacity

The static water level is the level when the pump is off; the pumping level drops by the drawdown $s=Q/S$ relation; specific capacity is $Q/s$ in gpm per foot of drawdown. A falling specific capacity over time is a warning about the aquifer, the well screen or the pump setting; the test is to measure the level while pumping at a steady rate and record the time.

### 2. The Pump Curve and the System Curve

A centrifugal pump's head-capacity curve gives head $H_p(Q)$ falling with flow; the system curve gives the required head $H_s(Q)=H_{\text{static}}+R Q^2$ (static lift plus friction). The operating point is where the two curves intersect; a throttled valve or a worn impeller moves the curve. The well's available drawdown sets the lower limit: if the pumping level approaches the pump intake, the pump cavitates or runs dry.

### 3. NPSH and Cavitation

Net positive suction head available: $\mathrm{NPSH}_a = (p_{\text{atm}}-p_v)/(\rho g) + z - h_f$ (pressure head plus elevation minus friction); the pump requires $\mathrm{NPSH}_r$ from its curve; margin $\mathrm{NPSH}_a-\mathrm{NPSH}_r>0.5$ m (or the manufacturer's margin). When the water level drops or the filter clogs, $\mathrm{NPSH}_a$ falls below $\mathrm{NPSH}_r$ and the impeller cavitates — noise, vibration, erosion, lost head.

### 4. The Pressure Tank's Boyle's-Law Drawdown

A diaphragm pressure tank stores water by compressing air: with precharge $P_0$, cut-in $P_1$, cut-out $P_2$, the drawdown volume is approximately $V_d=V_t\left(1/(1+P_1/P_a)-1/(1+P_2/P_a)\right)$? Write it properly with absolute pressures: $V_d=V_t\left(\frac{P_1/P_{\text{abs}1}-1}{...}\right)$ — the practical form is $V_d \approx V_t \frac{P_2-P_1}{(P_2+P_a)(1+P_1/P_a)}$? The standard rule: $V_d=V_t\left(\frac{1/P_1 - 1/P_2}{1/P_0 - 1/P_2}\right)$ with absolute pressures and precharge $P_0$; for a 20/40 switch and 0 precharge the drawdown is about 1/4 of tank volume. Check the tank precharge annually; a waterlogged tank cycles the pump every few seconds.

### 5. Pump Starts per Hour and Motor Sizing

A pressure tank's job is to limit pump starts: starts per hour ≈ $Q_{\text{pump}}/(4 V_d)$ (for a 1-minute run/1-minute off rule); more starts mean motor heat and contactor wear. Size the tank for the drawdown needed; a 20 gpm pump with 5 gallons of drawdown starts 60 times an hour — too many. The motor must be sized for the pump's absorbed power at the operating point plus service factor, and the electrical circuit for locked-rotor current.

### 6. The Well Log and the Test Record

Record: depth, casing diameter, static level, pumping level, yield (gpm), drawdown, recovery time, pump setting, pump model and curve, tank size and precharge, and the date of every measurement. The dream's gauge read pressure because pressure was the only thing measured; the level was in the log nobody opened.

---

## Part Two — The Main Appendix

The tools above are the card. The real appendix is a separate file: the constrained introduction to well hydraulics, pump curves, NPSH and pressure tanks, plus the fully annotated bibliography with links and notes.

👉 **[Open the full appendix and annotated bibliography →](2026-12-23-the-pump-that-ran-dry-appendix.md)**
