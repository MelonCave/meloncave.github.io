# Chapter 76. The Gear That Was in a Hurry

Pull up a chair, and take a slow breath with me before we start. Pick different ones to work on, but work on at least one breathwork exercise every day — it is more important to understand your body and what your body is telling you as you breathe than it is to understand any engineering or science mumbo-jumbo. Take the 4-7-8 exercise if you like: inhale as deeply and quickly as you can for four counts, hold for a full seven counts or maybe longer, then exhale as slowly as you can for eight counts; try four-square box breathing too and pick the one that suits you best. The important thing about dreaming is that you should be working on your breathing habits during your waking state, so that you are not in as much of an oxygen-deprived state when you are sleeping. Sweeter dreams — probably the ones you cannot remember — depend upon healthy breathing habits, and you will not develop good habits without careful practice and self-coaching that comes from being very familiar with the repetitions. So know your breath FIRST, before you get excited about other factoids, because your nice mood lighting and music over a comfortable chair make every idiotic carbon copy of an old bad idea look like the patentable idea of a genius — that is how tards fool themselves. So NO coffee for these dream narratives — just oxygen for the brain.

Before the dream, a word about where dreams come from. The mind keeps the unfinished gear train and turns it after hours — and what I had left unresolved was a gear pair that wore out in a month because the ratio was asked to do too much. It mattered because a gear is a contact problem: tooth load, pitch-line velocity, film thickness and the number of cycles decide whether the teeth polish or spall.

And then, right there next to my guns, with a gear drawing and a tooth-wear sample on my knee, I must have drifted off.

In the dream, I was back in the machine shop at the old plant, the one with the gear cutter in the corner and the oil can on the bench. A machinist named Sal held up two gears in a mesh.

The small gear had nine teeth. The big gear had sixty. The pair was supposed to run for ten years.

Sal turned the pair by hand and the teeth clicked. He said, "The pinion is in a hurry."

The pinion was running at high speed and the teeth were scuffing. The flank had a wear pattern like a river.

I asked how long it would last. Sal held up the wear sample and the sample said one month.

I looked at the drawing and the teeth count was a formula that nobody had asked about sliding velocity.

I woke up with a snort, my water untouched, the real gear drawing on the table and the worn pinion in the light.

I sat there for a long minute with the one question the dream left behind: which tooth failed first and why?

You see, the real demon in our line of work isn't the gear cutter, and it isn't the oil. The demon is the ratio chosen without the contact physics. You can cut a hundred gears, but if the pinion teeth are too few, the sliding velocity too high, the load too high and the lubrication too thin, then the gear pair is not a transmission. It's a wear test that was scheduled to fail.

That's the fountainhead of everything we do: a gear is a contact problem, and the pinion is the one in a hurry. If you want a gear train that lasts, check the bending and contact stresses, the sliding velocity and the film thickness, use enough teeth on the pinion, and select the lubrication — not just the ratio.

Now, do not flip past the appendix. **The appendix is the point of this whole exercise**, the serious engineering and scientific core the dream was only the door to. It comes in two parts. **Part One**, below, is the field math — 6 tools that keep you honest. **Part Two** is the full companion file: an expansive introduction to the subject and a fully annotated, hyperlinked bibliography with tangents. It is linked at the end of Part One.

---

## Appendix — Part One: The Field Math of Gears

Here is the hardware behind the story. When you are trying to tell a gear that will last from one that is in a hurry to fail, these are the tools that keep you honest.

### 1. The Gear Ratio and Center Distance

For external spur gears, the ratio is $i=N_2/N_1=\omega_1/\omega_2$; the center distance is $a=m(N_1+N_2)/2$ for module $m$ (or $a=(N_1+N_2)/(2P)$ in diametral pitch). The pinion is the smaller gear and usually the one that fails first; keep the pinion tooth count up (avoid below ~17 teeth for standard 20° spur gears unless profile-shifted).

### 2. Bending Stress: the Lewis Equation

The Lewis bending stress at the tooth root is $\sigma=W_t/(F m Y)$ with $W_t$ the tangential load, $F$ the face width, $m$ the module and $Y$ the Lewis form factor; the AGMA standard (2001-D04) adds the overload, size, load-distribution, dynamic and geometry factors: $\sigma=W_t K_o K_v K_s K_m K_B/(F m Y_J)$. The root fillet and the tooth thickness set the form factor.

### 3. Contact Stress: Hertz and Pitting

The Hertz contact stress at the pitch point is $\sigma_c=\sqrt{W_t K_o K_v K_s K_m/(F d_1 I)}$ (AGMA form, with geometry factor $I$ and elastic coefficient $Z_E$); the allowable contact stress determines pitting resistance. Surface hardness and the oil film decide whether the contact stress produces micro-pitting or scuffing.

### 4. Sliding Velocity and Lubrication

The pitch-line velocity is $v=\pi d n/60$; the sliding velocity at the mesh is $v_s=(v_1-v_2)\sin\alpha$ for contact angle $\alpha$ (plus the gear ratio terms); high sliding heats the oil and thins the film. The film thickness ratio $\lambda=h/\sigma_{rms}$ should exceed 1 (mixed) and ideally >3 (full film); the oil's viscosity grade and the operating temperature select $h$.

### 5. Gear Rating Standards: AGMA and ISO

ANSI/AGMA 2001-D04 (fundamental rating factors and calculation methods for involute spur and helical gears) and ISO 6336 (calculation of load capacity) give the allowable bending and contact stresses with the life, reliability, temperature and hardness factors; the rated power is the lesser of the bending and pitting limits at the design life.

### 6. Wear, Scoring and the Failure Modes

The common modes: pitting (surface fatigue from contact stress), scuffing/scoring (adhesive wear from oil-film breakdown and high sliding), wear (abrasive or adhesive), tooth breakage (bending fatigue or overload), plastic deformation. Each has a diagnostic appearance and a remedy — hardness, lubrication, profile modification, load reduction, tooth count.

---

## Part Two — The Main Appendix

The tools above are the card. The real appendix is a separate file: the constrained introduction, worked numbers, the fully annotated bibliography and the tangents with their own links.

👉 **[Open the full appendix and annotated bibliography →](2026-12-24-the-gear-that-was-in-a-hurry-appendix.md)**
