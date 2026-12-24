# Chapter 84. The Roof That Held the Snow

Pull up a chair, and take a slow breath with me before we begin. Pick different exercises to work on, but do at least one breathwork exercise every day — it is more important to understand your body and what your body is telling you as you breathe than it is to understand any engineering or science mumbo-jumbo. Start with four-square box breathing if you like: four counts in, four held, four out, four held — or pick something like the 4-7-8 exercise: inhale as deeply and quickly as you can for four counts, hold for a full seven counts or maybe longer, then exhale as slowly as you can for eight counts. Try others and pick the one that suits you best — but the important thing about dreaming is that you should be working on your breathing habits during your waking state, so that you are not in as much of an oxygen-deprived state when you are sleeping. Sweeter dreams — probably the ones you cannot remember — depend upon healthy breathing habits, and you will not develop good habits without an element of careful practice and self-coaching that comes from being very familiar with the repetitions. So know your breath FIRST, before you get excited about other factoids, because your nice mood lighting and music over a comfortable chair make every idiotic carbon copy of an old bad idea look like the patentable idea of a genius — that is how tards fool themselves. So NO coffee for these dream narratives — just oxygen for the brain.

Before the dream, a word about where dreams come from. The mind takes the thing you left unresolved and keeps turning it after the lights go out — and the thing I had left unresolved was a roof holding a white weight and a truss with one triangle missing. It mattered because a truss is a shape made of triangles and every member is doing a job; the member you cut because it was in the way is the one the snow was counting on.

And then, right there next to my guns, with the roof truss drawings from the old house on my knees and the flashlight in my pocket, I must have drifted off.

In the dream, I was back in the attic of the old house on a January night with a flashlight, the furnace duct running under the rafters and the truss chords just above my head. The old carpenter — Joe, a man who had framed half the houses in the county — stood on the joist beside me and pointed at the gusset plate.

The roof sagged under a white weight. Through the roof sheathing I could see the snow piled a foot deep and still falling.

The truss was a web of triangles, top chord to bottom chord, webs in between. One triangle was missing. The missing triangle was the one I had cut.

I remembered cutting it — a web member that interfered with the new duct, so I took a saw and cut it and promised myself I would brace it later.

I looked at Joe. Joe looked at the cut end of the web and said, "That one was holding the snow."

The roof became a roof of cards. Each chord was a playing card and the gusset plates were flattened bottle caps, and the white weight came down through the cards one triangle at a time.

I woke up with a snort, my water untouched, a flashlight in my hand and the real attic hatch above the hallway.

I sat there for a long minute with the one question the dream left behind: which member is the one you cannot cut?

You see, the real demon in our line of work isn't the snow, and it isn't the old house. The demon is the missing triangle — the cut web member you meant to brace later, the truss altered because a duct needed somewhere to go. You can hold a hundred winters, but if a web member is cut without an engineered repair, if the permanent bracing is not there, if the gusset plate is carrying a load the design never asked of it, then the roof is not holding the snow. It's holding a hope.

That's the fountainhead of everything we do: a truss is triangles and the bracing makes the triangles real. If you want a roof that holds the snow, never cut a truss member, mark the bracing, and let an engineer design the repair before you touch a saw.

Now, do not flip past the appendix. **The appendix is the point of this whole exercise**, the serious engineering and scientific core the dream was only the door to. It comes in two parts. **Part One**, below, is the field math — eight tools from structural roof loads, trusses and bracing. **Part Two** is the full companion file: an expansive introduction to roof snow loads, wood trusses, gusset plates and permanent bracing, with a fully annotated bibliography. It is linked at the end of Part One and it is the main event.

---

## Appendix — Part One: The Field Math of Roof Loads and Trusses

Here is the hardware behind the story. When you are trying to decide whether a roof holds the snow and whether a member can be cut, these are the eight tools that keep you honest.

### 1. Dead, Snow and Wind Loads

A roof carries dead load (roof covering, sheathing, framing, ceiling, insulation) plus snow load plus wind (uplift or downward) plus live loads during construction or maintenance. For a wood-frame roof the dead load is usually 10–20 psf; the snow load is site-specific and is the dominant variable in the north. Design loads in the U.S. are specified by ASCE/SEI 7, and the building code (IBC/IRC) adopts the standard; the local ground snow load comes from the ASCE 7 hazard tool or the jurisdiction's map.

### 2. Roof Snow Load: p_f = 0.7 C_e C_t C_s p_g

ASCE 7 expresses the design flat-roof snow load as

$$p_f = 0.7\,C_e\,C_t\,C_s\,p_g$$

where $p_g$ is the ground snow load, $C_e$ the exposure factor (terrain, wind exposure, roof obstruction), $C_t$ the thermal factor (heated vs. unheated roof, insulation R-value), and $C_s$ the roof slope factor. For a warm roof with $C_t=1.0$, $C_e=1.0$, a slope factor $C_s=1.0$ (low-slope roof), a 40 psf ground load gives $p_f = 28$ psf — a plausible design number, and also the number the cut web member was quietly counting on.

### 3. Tributary Width and Member Load

Each truss or rafter carries the snow on the tributary width — half the span to the adjacent member on each side; a truss spaced 24 in o.c. with a 20 ft span carries $p_f \times 2\text{ ft}$ per linear foot of truss. A 28 psf snow load on a 24 in spacing is 56 lb/ft on the top chord; multiply by the truss span for the total and resolve into member forces with the method of joints.

### 4. Method of Joints and Two-Force Members

A pin-jointed truss member with loads only at its ends is a two-force member: the force is axial, tension or compression, along the line between the joints. For each joint, equilibrium requires $\sum F_x=0$ and $\sum F_y=0$; solve joint by joint starting from a support. For the roof geometry, the top chord is in compression under snow, the bottom chord in tension, and the webs take tension or compression depending on geometry; a cut web removes a triangle and turns a stable truss into a mechanism (or shifts the force paths into members not sized for them).

### 5. Gusset Plates and Connections

In a metal-plate-connected wood truss, the gusset plate transfers the axial force of each member into the chord through shear at the plate teeth (or through nails/bolts in a shop connection). The plate must have enough engaged tooth area and length for the member's force; the plate edge distance and the member geometry control the capacity. A cut web leaves a gusset plate carrying forces it was never analyzed for — the connection is the weak link before the member is.

### 6. Permanent Bracing

Trusses are designed assuming the permanent bracing: top-chord lateral bracing (sheathing or purlins), bottom-chord lateral bracing, and web bracing where specified. Bracing makes the triangles real by preventing the compression chords from buckling out of plane. Removing or failing to install the bracing can buckle a chord at a fraction of its compressive capacity, even when the truss's in-plane members are fine.

### 7. Euler Buckling of Compression Chords

The out-of-plane buckling capacity of a compression chord segment of length $L$, modulus $E$, moment of inertia $I$ and effective-length factor $K$ is

$$P_{cr}=\frac{\pi^2 E I}{(K L)^2}$$

Bracing reduces $L$ (and thus raises $P_{cr}$ by the square of the brace spacing); cutting a web changes the load path and can increase the unbraced length or the force in another chord. The $K$ factor depends on end restraint — another reason the bracing details are not optional.

### 8. Roof Pitch, Drift and the Design Record

The slope factor $C_s$ reduces the design snow load on steeper roofs (snow slides) but not on the low-slope roofs around here; roof step drifts, valley drifts and projections increase the local load. The design record for any alteration is: the original truss design/engineering, the load path before and after, the calculated member forces and connections, the repair designed and sealed by a licensed engineer, and the inspection that proves the repair matches the design. A cut member with no repair drawing is a missing triangle and a missing page.

---

## Part Two — The Main Appendix

The eight formulas above are the pocket card. The real appendix is a separate file: an expansive but constrained introduction to roof snow loads, wood trusses, gusset connections, permanent bracing and alteration repair, followed by a **fully annotated bibliography** of the standards, design manuals and current references, with links and notes.

👉 **[Open the full appendix and annotated bibliography →](2026-12-23-the-roof-that-held-the-snow-appendix.md)**

Start there. Do not stop at the card.
