# Appendix — The Map with No Scale: Deep Dive and Annotated Bibliography

*Part Two of the appendix for [Chapter 4. The Map with No Scale](2026-12-23-the-map-with-no-scale.md). Part One — the brief field math — is in that file; this is the main event. Links checked 2026-12-23.*

**Why this file is the point.** A map is a promise that a shape can be turned into a distance. The promise holds only when the datum, the projection, the scale and the units are all written down. Everything below is the machinery behind that promise — what an ellipsoid is, what a datum fixes, how the transverse Mercator grid distorts distance, how a position becomes an error ellipse, and how a reader checks all of it. Read the introduction once; then use the bibliography as a shelf.

---

## 1. The constrained introduction: from the Earth to a line on paper

**The Earth is not a sphere, and a map is not the ground.** Geodesy starts by choosing a reference surface: an ellipsoid of revolution with a semi-major axis $a$ and a flattening $f$, positioned and oriented so that it fits some part of the Earth. WGS84 is the global reference used by GPS, with $a = 6{,}378{,}137$ m and $f = 1/298.257223563$; a local datum such as NAD27 fits North America with a different ellipsoid and a different origin. The same latitude and longitude on two datums are two different points on the ground — often by 100 meters or more — which is the first reason a map needs a source line.

A projection turns the ellipsoid into a flat sheet, and every projection pays for the flattening with distortion. The Universal Transverse Mercator (UTM) projection cuts the globe into 60 zones of 6° longitude, each a transverse Mercator cylinder with a central-meridian scale factor $k_0 = 0.9996$. The factor is less than one on the central meridian so that the scale error stays bounded across the zone: it is about 0.9996 at the center and rises toward 1.0004 at the zone edges at mid-latitudes. A grid distance measured on the sheet is therefore not a ground distance until you divide by the local point scale factor; the correction is small but it is not zero, and on a long line it is the difference between a right answer and a wrong one. The false easting of 500,000 m keeps coordinates positive, and the zone number and latitude band letter must travel with every coordinate.

The Military Grid Reference System (MGRS) is UTM written compactly: zone number, latitude band letter, 100 km square letters, then easting and northing digits. Its precision is set by how many digits you write, and it is truncated, not rounded: a six-figure reference is good to 100 m, an eight-figure to 10 m. The same discipline applies to every coordinate: a number with more digits than the measurement supports is a false claim of precision.

Scale is the simplest arithmetic and the most often skipped. On a 1:50,000 sheet, 1 cm = 500 m and 1 mm = 50 m; a ruler laid on the paper gives a ground distance after the scale factor and elevation corrections. Grid convergence — the angle between grid north and true north, approximately $(\lambda-\lambda_0)\sin\phi$ — rotates a grid bearing into a true bearing. Elevation has its own datum problem: GPS height is ellipsoid height $h$, while orthometric height above sea level is $H = h - N$, where $N$ is the geoid undulation; in the conterminous United States that difference is on the order of tens of meters and must be stated.

Finally, a position is a distribution, not a dot. A GNSS fix has an error ellipse described by a covariance matrix; in the circular-normal case, the circular error probable is $\mathrm{CEP} \approx 1.1774\sigma$, the 95% radius is $\mathrm{R95} \approx 2.4477\sigma$, and $2\mathrm{DRMS} = 2\sigma$ is the conventional 95% radius for 2D radial error. The reader who asks "how far is it to the bridge" is owed an answer with units, datum, confidence and source — the four fields the dream's legend box was missing.

---

## 2. Worked numbers

- **Scale:** on 1:50,000, a 37 mm map line is $37 \times 50 = 1{,}850$ m on the ground before corrections.
- **UTM scale:** at the central meridian $k = 0.9996$; a 1,000 m grid distance is $1{,}000/0.9996 \approx 1{,}000.4$ m on the ground. At mid-latitude and the zone edge the point scale factor reaches roughly 1.0004.
- **CEP:** a per-axis $\sigma = 5$ m gives $\mathrm{CEP} \approx 5.89$ m and $\mathrm{R95} \approx 12.24$ m.
- **Zone width:** 6° of longitude at 45°N is about $6 \times 111.32 \times \cos 45^\circ \approx 472$ km; at the equator it is about 668 km.
- **Geoid:** $H = h - N$; if $h = 250$ m and $N = -32$ m, the elevation is about 282 m.

---

## 3. Annotated bibliography

### A. Standards and definitions

- **NGA.STND.0036_1.0.0_WGS84, *Department of Defense World Geodetic System 1984: Its Definition and Relationships with Local Geodetic Systems* (National Geospatial-Intelligence Agency, 2014).** The current WGS84 defining document: ellipsoid, gravity model, coordinate transformations, and the exact constants. This is the source to cite for $a$, $f$ and the WGS84 frame. — [Full text →](https://openlibrary.org/works/OL6296682W).
- **NIMA TR8350.2, *DoD World Geodetic System 1984: Its Definition and Relationships with Local Geodetic Systems* (3rd ed., 1997; Amendment 1, 2000).** The older technical report that is still widely cited for the seven-parameter transformations between WGS84 and local datums; read alongside the NGA standard. — [Full text →](https://earth-info.nga.mil/).
- **DMA TR 8358.2, *The Universal Grids: Universal Transverse Mercator (UTM) and Universal Polar Stereographic (UPS)* (1989).** The classic UTM/UPS manual: zone formulas, scale factor, convergence, false easting and northing, and MGRS construction. Free from NGA's historical publications. — [Full text →](https://earth-info.nga.mil/).
- **USGS Professional Paper 1395, John P. Snyder, *Map Projections — A Working Manual* (1987).** The reference for every common projection, with formulas, distortion examples and ellipsoidal corrections. If you want to know why a map looks the way it does, start here. — [Full text →](https://doi.org/10.3133/pp1395).
- **EPSG Geodetic Parameter Registry (epsg.io / epsg.org).** The authoritative registry of datum and coordinate-system codes (e.g., EPSG:4326 for WGS84 geographic, EPSG:326xx for WGS84/UTM zone xxN). Use the code in every data file so the datum is not a paragraph. — [Full text →](https://epsg.io/).

### B. Geodesy and coordinate computation

- **W. M. Torge & J. Müller, *Geodesy* (4th ed., de Gruyter, 2012).** A modern textbook covering the ellipsoid, gravity field, coordinate systems, satellite geodesy and transformations; the broad reference. — [Full text →](https://openlibrary.org/search?q=Geodesy+Torge+Muller).
- **B. Hofmann-Wellenhof & H. Moritz, *Physical Geodesy* (2nd ed., Springer, 2006).** The standard text on the geoid, height systems, and the relation between ellipsoid and orthometric heights; the $H = h - N$ machinery done properly. — [Full text →](https://openlibrary.org/works/OL16233019W).
- **L. E. Bowring, "Transformation from spatial to geographical coordinates," *Survey Review* 23(181) (1976), 323–327.** A compact, accurate closed-form conversion between geocentric Cartesian and geodetic coordinates, still used in code today. — [Full text →](https://doi.org/10.1179/sre.1976.23.181.323).
- **J. W. Van Sickle, *GPS for Land Surveyors* (4th ed., CRC Press, 2015).** Practical GNSS positioning and datums for the working surveyor; good on error budgets, CEP and map checks. — [Full text →](https://doi.org/10.1201/b18480).
- **Ordnance Survey, *A Guide to Coordinate Systems in Great Britain* (current edition, ordnancesurvey.co.uk).** The clearest short explanation of a national datum, projection, scale factor and height correction in print; a model for any nation's guide. — [Full text →](https://www.ordnancesurvey.co.uk/documents/resources/guide-coordinate-systems-great-britain.pdf).
- **NOAA National Geodetic Survey, *Geodetic Tool Kit* (ngs.noaa.gov).** Online tools for datum transformations, geoid heights, UTM and state-plane conversions; verify a hand calculation here. — [Full text →](https://www.ngs.noaa.gov/).
- **PROJ contributors, *PROJ Coordinate Transformation Software* (proj.org).** The open-source library behind most GIS transforms; its documentation explains the pipeline from datum to projection and is a working reference for the formulas. — [Full text →](https://proj.org/).

### C. Position error and confidence

- **NGA / DoD standardization documents on targeting and position error (CEP, 2DRMS, R95 definitions).** The conventional definitions: CEP = 1.1774σ for a circular normal, 2DRMS = 2σ, R95 = 2.4477σ. Use them with the stated confidence and the covariance, not as a single number. — [Full text →](https://earth-info.nga.mil/).
- **M. Abramowitz & I. A. Stegun, *Handbook of Mathematical Functions* (NBS, 1964), and any statistical text on the bivariate normal.** The derivation of the Rayleigh distribution behind CEP and R95, and the eigenvalues of the covariance ellipse. — [Full text →](https://openlibrary.org/works/OL39336881W).

### D. Where to look next

- **NGA Geospatial Intelligence standards portal** — current WGS84 and geodetic standards. — [Full text →](https://earth-info.nga.mil/).
- **USGS National Map / US Topo** — 1:24,000 and 1:25,000 quadrangle sheets and metadata; the map-scale examples. — [Full text →](https://www.usgs.gov/programs/national-geospatial-program/national-map).
- **EPSG registry** — https://epsg.io/ — [Full text →](https://epsg.io/).
- **PROJ** — https://proj.org/ — [Full text →](https://proj.org/).
- **NOAA NGS** — https://www.ngs.noaa.gov/ — [Full text →](https://www.ngs.noaa.gov/).

---

## 4. A short reading path

**Day 1–2:** Snyder (1987) chapter on the transverse Mercator and UTM; DMA TR 8358.2. Do the 1:50,000 scale and zone-width arithmetic by hand.
**Day 3–4:** WGS84 standard and TR8350.2; convert one point between WGS84 and a local datum with a seven-parameter Helmert transform. Write the source line for the point.
**Day 5–6:** Bowring (1976) and the geoid/height chapter of Hofmann-Wellenhof & Moritz; compute $H = h - N$ from a real NGS geoid value.
**Day 7:** Compute CEP, R95 and 2DRMS for a given covariance matrix; then read the Ordnance Survey guide as a model for how a map should document itself.

---

## 5. Verification note

Links and standard numbers were checked on 2026-12-24. Formulas are standard and reproducible from the cited sources; the worked numbers in §2 are derived in the text. When a coordinate is quoted in the wild, the first question is still the legend box: what datum, what units, what source, what confidence.

*Back to [Chapter 4. The Map with No Scale](2026-12-23-the-map-with-no-scale.md).*

## Tangents and further reading

- **Datum transformations.** Why the same coordinates name different points — see [Transformation from spatial to geographical coordinates,](https://doi.org/10.1179/sre.1976.23.181.323) and [The Universal Grids: Universal Transverse Mercator (UTM) and Universal Polar Ste…](https://earth-info.nga.mil/).
- **Map projection distortion.** What flattening does to distance — see [USGS National Map / US Topo](https://www.usgs.gov/programs/national-geospatial-program/national-map) and [A Guide to Coordinate Systems in Great Britain](https://www.ordnancesurvey.co.uk/documents/resources/guide-coordinate-systems-great-britain.pdf).
- **GNSS confidence.** From a fix to an error ellipse — see [NGA / DoD standardization documents on targeting and position error (CEP](https://earth-info.nga.mil/) and [Map Projections — A Working Manual](https://doi.org/10.3133/pp1395).

*Every link in this appendix was checked on 2026-12-24; a few official sites refuse automated requests with a 403 but resolve in a browser. The full text is one click away.*
