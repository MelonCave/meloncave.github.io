# Chapter 79. The Battery That Died in the Cold

Pull up a chair, and take a slow breath with me before we begin. Pick different ones to work on as you go, but work on at least one breathwork exercise every day — it is more important to understand your body and what your body is telling you as you breathe than it is to understand any engineering or science mumbo-jumbo. Pick something like four-square box breathing to start: inhale for four counts, hold for four, exhale for four, and hold for four — then try the 4-7-8 exercise: inhale as deeply and quickly as you can for four counts, hold for a full seven counts or maybe longer, then exhale as slowly as you can for eight counts. You should try others and pick the one that suits you best — but the important thing about dreaming is that you should be working on your breathing habits during your waking state, so that you are not in as much of an oxygen-deprived state when you are sleeping. Sweeter dreams — probably the ones you cannot remember — depend upon healthy breathing habits, and you will not develop good habits without an element of careful practice and self-coaching that comes from being very familiar with the repetitions. So know your breath FIRST, before you get excited about other factoids, because your nice mood lighting and music over a comfortable chair make every idiotic carbon copy of an old bad idea look like the patentable idea of a genius — that is how tards fool themselves. So NO coffee for these dream narratives — just oxygen for the brain.

Before the dream, a word about where dreams come from. The mind keeps the unfinished question and works it after hours — and the question I had left open was what a full battery means when the cold takes away part of the capacity and the load takes the rest. It mattered because a fuel gauge is a promise about a stored quantity, and a battery is a thing whose capacity is a function of rate and temperature, not a number stamped on the case.

And then, right there next to my guns, with the load tester on the bench and the battery charger's red light glowing in the dark, I must have drifted off.

In the dream, I was back in the unheated garage at the old house on a January morning, the kind where the air hurts your teeth. The battery sat on the bench with the charger on it, and the neighbor — old man Petrie, who still had the truck he bought in 1979 — stood beside it with the load tester in his hand.

The charger said the battery was full. The voltmeter said 12.8 volts resting. The load tester said the battery was empty.

The battery was full and empty at once.

I asked the gauge what the temperature was. The gauge did not have a temperature; the cold in the garage was a thing without a number, and the fuel gauge was a little calendar with a needle pointing at December.

I turned the calendar to July and the battery said full. I turned it back to January and the battery said empty.

I asked old man Petrie what a full battery was in the cold. He smiled and said, "It depends how you ask her."

I put the load on the battery and the voltage sagged like a horse lying down. The needle on the tester went into a red zone that had no numbers.

I woke up with a snort, my water untouched, the real load tester on the shelf and the battery still on the bench.

I sat there for a long minute with the one question the dream left behind: what is a full battery in the cold?

You see, the real demon in our line of work isn't the dead battery, and it isn't the charger. The demon is the calendar gauge — counting a capacity that the temperature and the load take away, trusting a state-of-charge reading that never asked the thermometer or the amp draw. You can charge a hundred batteries, but if the nameplate capacity is treated as a stamp instead of a function of rate and temperature, then the gauge is not a measurement. It's a wish with a needle.

That's the fountainhead of everything we do: capacity is a function of rate and temperature, not a stamp. If you want a battery you can count on in January, derate it, log the temperature, and measure the load before you trust the gauge.

Now, do not flip past the appendix. **The appendix is the point of this whole exercise**, the serious engineering and scientific core the dream was only the door to. It comes in two parts. **Part One**, below, is the field math — eight tools from battery electrochemistry and winter operation. **Part Two** is the full companion file: an expansive introduction to battery capacity, Peukert's law, internal resistance, cold-weather charging and battery management, with a fully annotated bibliography. It is linked at the end of Part One and it is the main event.

---

## Appendix — Part One: The Field Math of Batteries in the Cold

Here is the hardware behind the story. When you are trying to tell whether a battery is full, empty, or simply cold, these are the eight tools that keep you honest.

### 1. Peukert's Law and the Rate-Dependent Capacity

Lead-acid capacity falls faster than linearly with discharge rate; Peukert's empirical law writes the delivered capacity as

$$C_p = I^k t$$

where $I$ is the discharge current, $t$ the time to the cutoff voltage, $k$ the Peukert exponent (about $1.1$–$1.3$ for lead-acid; near $1.0$–$1.05$ for lithium-ion cells), and $C_p$ a constant for the battery. A battery rated 100 Ah at 20 hours (5 A) delivers far less at 100 A; the "100 Ah" is a statement at a stated rate, not a stamp.

### 2. Internal Resistance and Voltage Sag

The terminal voltage under load is the open-circuit voltage minus the internal drop:

$$V = \mathrm{OCV} - I R_{\mathrm{int}}$$

and $R_{\mathrm{int}}$ rises sharply as temperature falls (electrolyte conductivity drops, charge-transfer kinetics slow). That is why a rested 12.8 V battery that looks "full" can fall below the cutoff the instant the starter or the load draws current. Measure $R_{\mathrm{int}}$ or the sag at a known load; do not infer capacity from resting voltage alone.

### 3. Temperature Dependence and the Arrhenius Effect

Electrochemical rates follow an Arrhenius-type dependence, $k = A\exp(-E_a/RT)$, so cold slows the reaction and the ionic conductivity of the electrolyte. The modern lithium-ion review literature quantifies the effect: capacity falls with temperature, and at low temperature the charge acceptance drops much faster than discharge — charging a cold lithium cell risks lithium plating. For LiFePO4, the standard charge cutoff is 3.65 V per cell and the discharge cutoff 2.5 V per cell, but those limits are at room temperature; many cells specify no charging below 0°C, and the BMS should enforce it.

### 4. State of Charge and the OCV Curve

For most lithium chemistries the open-circuit voltage is a flat plateau over the middle of the state-of-charge range, so voltage alone is a poor SoC indicator — a few millivolts per percent. Coulomb counting (integrating current) tracks charge but drifts with sensor offset; a full charge resets the estimate. LiFePO4's flat plateau (around 3.2–3.3 V) is the classic example; the calendar gauge in the dream is what you get when you trust a voltage reading to mean a capacity.

### 5. CC/CV Charging and the Cold Charge Limit

Lithium-ion charging is constant-current until the cell reaches its limit voltage, then constant-voltage while the current tapers; charging is terminated when the current falls below a cutoff (often C/20–C/50). At low temperature the charge acceptance collapses and lithium metal can plate on the anode, permanently reducing capacity and creating a safety hazard. The BMS reduces or blocks charging below its low-temperature limit (commonly 0°C for charge, with discharge allowed colder), and preheating the pack is the engineering answer.

### 6. Depth of Discharge and Cycle Life

Cycle life is a function of depth of discharge (DoD), temperature, charge rate and the voltage window; a battery cycled to 80% DoD typically gets far fewer cycles than one cycled to 30%. Manufacturers' cycle-life curves are measured at 25°C, 1C charge and a specified DoD; the cold-weather user is off the data sheet. Plan the usable capacity from the cycle-life curve, not from the nameplate.

### 7. The Worked Winter Derate

A 100 Ah lead-acid battery rated at the 20-hour rate (5 A) and discharged at 25 A has $k\approx1.2$: relative to the 20-hour capacity, the delivered capacity at 25 A is roughly $(5/25)^{k-1} = 0.2^{0.2} \approx 0.72$ — about 72 Ah available to the same cutoff. At −10°C, another derate of roughly 20–30% on top. For lithium, the energy available at −20°C can be 60–75% of room-temperature capacity while the charge limit may block charging entirely until the pack warms. The number to write on the wall is the usable Ah at the expected temperature and load, not the nameplate.

### 8. BMS, Fuel Gauging and Logging

A battery management system measures cell voltages and pack current, estimates SoC with coulomb counting plus a model, balances the cells and enforces temperature and voltage limits. A fuel gauge that reports percent without temperature and current is the dream's calendar; a log of pack voltage, current, temperature and estimated SoC over time is the evidence. Log the temperature, log the load, and derate before you trust the percent.

---

## Part Two — The Main Appendix

The eight formulas above are the pocket card. The real appendix is a separate file: an expansive but constrained introduction to battery capacity, Peukert's law, internal resistance, low-temperature electrochemistry and battery management, followed by a **fully annotated bibliography** of the textbooks, standards and current review/arXiv literature, with links and notes.

👉 **[Open the full appendix and annotated bibliography →](2026-12-23-the-battery-that-died-in-the-cold-appendix.md)**

Start there. Do not stop at the card.
