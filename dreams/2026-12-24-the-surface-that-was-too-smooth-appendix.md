# Appendix — The Surface That Was Too Smooth: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 66. The Surface That Was Too Smooth](2026-12-24-the-surface-that-was-too-smooth.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-24.*

**Why this file is the point.** When you are trying to specify a surface by what it must do rather than by how shiny it looks, these are the tools that keep you honest. This file opens the subject up: the constrained introduction, worked numbers, the annotated bibliography, and tangents that lead further in.

## 1. The constrained introduction

**Surface texture is a functional parameter.** The standard nomenclature (ASME B46.1, ISO 4287 and ISO 25178 for areal parameters) describes roughness, waviness and lay; Ra is the most quoted average and the least functional number on a drawing. The bearing area curve (Abbott–Firestone) and the functional parameters in ISO 13565-2 (Rk, Rpk, Rvk) describe the plateau that carries load and the valleys that retain lubricant; skewness and kurtosis describe the shape of the height distribution. A sealing or sliding surface can be too smooth: a mirror has no reservoir for oil, and a plateau with valleys is the design target.

**The measurement is part of the specification.** Stylus instruments, optical interferometers and confocal microscopes measure different aspects of the surface; the cutoff wavelength, sampling length, tip radius and filter must be stated with the number, and the instrument must be calibrated against a certified roughness standard. The NIST surface-metrology program and the NPL/PTB good-practice guides are the references; ASME B46.1 and ISO 4287/4288/25178 are the standards. The dream's lapped shaft failed because the specification had no functional lower bound: the surface was smoother than the oil could survive.

**Write the function, then the parameter.** A surface is a range with a job, not a race to zero Ra.

## 2. Worked numbers

- **Cutoff:** turned surface, expected Ra 0.8 µm → choose λc=0.8 mm, sampling length 5×λc=4 mm; reported as Ra 0.8 µm at λc=0.8 mm.
- **Skewness:** plateau surface Rsk negative (valleys dominant) with Rku >3 → oil-retaining; a ground surface with positive Rsk (peaks) wears in.
- **Bearing ratio:** at 10% material ratio the plateau carries the load; at 80% the valleys hold lubricant — check both ends of the Abbott curve.
- **Uncertainty:** stylus tip 2 µm on a 0.8 µm Ra surface distorts peaks; use a 0.5 µm tip or an optical profiler and state the method.

## 3. Annotated bibliography

- **ASME B46.1-2019, *Surface Texture (Surface Roughness, Waviness, and Lay)*.** [Full text →](https://www.asme.org/codes-standards/find-codes-standards/b46-1-surface-texture-surface-roughness-waviness-lay). The U.S. standard for surface texture parameters, cutoff and specification.
- **ISO 4287:1997 and ISO 4288:1996, *Geometrical product specifications — Surface texture: Profile method*.** [Full text →](https://www.iso.org/standard/10132.html). The profile parameters (Ra, Rz, Rsk, Rku) and the rules for measurement and cutoff.
- **ISO 25178-2:2021, *Geometrical product specifications — Surface texture: Areal — Terms, definitions and surface texture parameters*.** [Full text →](https://www.iso.org/standard/74591.html). The areal parameters (Sa, Sq, Sz, Sk) and the 3D surface texture framework.
- **NIST, *Surface and Nanoscale Metrology* program.** [Full text →](https://www.nist.gov/pml/weights-and-measures). Measurement science, calibration standards and the reference instruments for surface texture.
- **National Physical Laboratory (NPL), *Surface Texture Measurement* good-practice guides.** [Full text →](https://www.npl.co.uk/). The practical measurement guides: stylus, optical and calibration practice.
- **Digital Metrology Solutions, *Surface Texture* resources and the Abbott–Firestone curve guides.** [Full text →](https://www.digitalmetrology.com/). The functional parameter interpretation and the bearing area curve.
- **Taylor Hobson, *Surface Finish Measurement* technical resources.** [Full text →](https://www.taylor-hobson.com/). Instrument practice and the metrology of roughness and form.
- **David J. Whitehouse, *Handbook of Surface and Nanometrology* (2nd ed., CRC Press, 2011).** [Full text via Open Library →](https://openlibrary.org/search?q=Handbook+of+Surface+and+Nanometrology+Whitehouse). The comprehensive reference on surface metrology and function.


## 4. Tangents and further reading

- **The standards and parameters.** What Ra, Rz, Sa and Sk actually mean — see [ASME B46.1](https://www.asme.org/codes-standards/find-codes-standards/b46-1-surface-texture-surface-roughness-waviness-lay) and [ISO 25178-2](https://www.iso.org/standard/74591.html).
- **Functional surfaces and the bearing area.** Why smoother is sometimes worse — see [Digital Metrology](https://www.digitalmetrology.com/) and [Whitehouse, Handbook of Surface and Nanometrology](https://openlibrary.org/search?q=Handbook+of+Surface+and+Nanometrology+Whitehouse).
- **Measurement practice and calibration.** Stylus, optical and the uncertainty — see [NIST Surface Metrology](https://www.nist.gov/pml/weights-and-measures) and [NPL guides](https://www.npl.co.uk/).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*

## 5. Verification note

Links in this appendix were tested on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. Worked numbers are illustrative unless a source is named.

*Back to [Chapter 66. The Surface That Was Too Smooth](2026-12-24-the-surface-that-was-too-smooth.md).*
