---
title: Wave Optics
chapter: 10
summary: Huygens principle, wave-based proofs of reflection and refraction, coherent and incoherent addition of waves, Young's double-slit experiment, single-slit diffraction and polarisation with Malus' law. NCERT Class 12 Physics, Chapter 10, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Physics Part II, Class 12, Chapter 10, current rationalised book), in book order:

- ✅ 10.1 Introduction · corpuscular vs wave model, Foucault's experiment, Young (1801), Maxwell, why light seems to travel in straight lines
- ✅ 10.2 Huygens Principle · wavefront, spherical and plane wavefronts, secondary wavelets, the "backwave" problem
- ✅ 10.3 Refraction and Reflection of Plane Waves using Huygens Principle
- ✅ 10.3.1 Refraction of a plane wave · Snell's law, refractive index n = c/v, wavelength in a medium, Example 10.1
- ✅ 10.3.2 Refraction at a rarer medium · critical angle, total internal reflection
- ✅ 10.3.3 Reflection of a plane wave by a plane surface · law of reflection, wavefronts through a prism, a convex lens and a concave mirror
- ✅ 10.4 Coherent and Incoherent Addition of Waves · water-trough experiment, constructive and destructive interference, I = 4I₀cos²(φ/2), average 2I₀ for incoherent sources
- ✅ 10.5 Interference of Light Waves and Young's Experiment · why two lamps give no fringes, Young's arrangement, positions of bright and dark fringes, fringe width
- ✅ 10.6 Diffraction
- ✅ 10.6.1 The single slit · minima at θ = nλ/a, secondary maxima near (n + ½)λ/a, central maximum, interference vs diffraction
- ✅ 10.6.2 Seeing the single slit diffraction pattern · razor-blade slit, foil double slit, energy conservation
- ✅ 10.7 Polarisation · transverse waves, polaroids, Malus' law, Example 10.2 (polaroid between crossed polaroids)
- ✅ Summary · Points to ponder
- ✅ All NCERT exercise questions solved (Exercises 10.1–10.6)

> **CBSE 2026-27:** This chapter is in **Unit VI – Optics** (with Chapter 9, Ray Optics). Units V + VI together carry **18 marks** of the 70-mark theory paper (Units I+II 16; III+IV 17; V+VI 18; VII+VIII 12; IX 7). The syllabus for this chapter covers wavefronts and Huygens principle; reflection and refraction of a plane wave at a plane surface using wavefronts (proof of the laws using Huygens principle); interference, coherent sources and sustained interference; Young's double-slit experiment and the expression for fringe width (final expression); and diffraction at a single slit with the width of the central maximum (qualitative). Section 10.7 (polarisation, polaroids, Malus' law) is part of the NCERT chapter and is covered fully here; check your school's copy of the current CBSE curriculum for whether it is assessed this year.

## 10.1 Introduction

**Two competing models of light.** For about two centuries, scientists argued over what light is.

- **Corpuscular (particle) model.** Descartes (1637) pictured light as a stream of tiny particles and was able to derive Snell's law with it. Newton developed the model further in his book *Opticks*, which is why it is usually linked with his name. A key prediction of this model: when light bends towards the normal on entering a denser medium (such as water from air), **its speed must be greater in the denser medium**.
- **Wave model.** Christiaan Huygens (1678) proposed that light is a wave. His model also explains reflection and refraction, but it predicts the opposite: when light bends towards the normal, **its speed must be smaller in the denser medium**.

**The decisive test.** In 1850, Foucault measured the speed of light in water and found it **less** than in air, exactly as the wave model predicts. This settled the speed question in favour of waves.

**Why the wave model was not accepted at once.**
1. Newton's great authority stood behind the particle picture.
2. Every known wave (sound, water waves) needs a medium, yet light travels through empty space (vacuum), for example from the Sun to the Earth. People found it hard to imagine a wave with nothing to wave in.

**Young's experiment (1801).** Thomas Young showed **interference** of light: two beams of light from the same source can combine to give alternate bright and dark bands. This is something only waves can do, so the experiment firmly established the wave nature of light. From such experiments, the wavelength of visible light turned out to be extremely small: yellow light has λ ≈ 0.6 μm (0.6 × 10⁻⁶ m).

**Why light seems to travel in straight lines.** Because λ is so tiny compared with the size of ordinary mirrors, lenses and obstacles, light behaves almost as if it travels in straight lines. This is the domain of **geometrical (ray) optics**. A **ray** is simply the path along which energy flows, in the limit λ → 0.

**Maxwell and electromagnetic waves.** The puzzle of how light crosses vacuum was solved by Maxwell. His equations of electricity and magnetism predicted **electromagnetic waves**, and the speed he calculated for them matched the measured speed of light. So light is an electromagnetic wave: oscillating electric and magnetic fields that need no material medium. (Later, Hertz produced such waves in the laboratory, and J.C. Bose and Marconi put them to practical use.)

**Plan of the chapter.** We first state Huygens principle and use it to derive the laws of reflection and refraction. Then we study **interference** (superposition of waves from two coherent sources, Young's experiment), **diffraction** (spreading and bending of light at a narrow slit), and **polarisation** (which shows light is a transverse wave).

> **About the scientists.** Christiaan Huygens (1629–1695) was a Dutch physicist, astronomer and mathematician, the founder of the wave theory of light. Thomas Young (1773–1829) was an English physicist, physician and Egyptologist who revived the wave theory and used interference to prove the wave nature of light.

## 10.2 Huygens Principle

**Wavefront.** Drop a stone in still water: circular ripples spread out. Each ripple crest is a curve on which every point of the water is moving in step, that is, all points have the **same phase**. In three dimensions, such a surface is called a wavefront.

> **Wavefront:** the locus of all points that oscillate in the same phase (a surface of constant phase).

**Key facts about wavefronts**

- The speed with which a wavefront moves outward from the source is the **speed of the wave**.
- Energy travels **perpendicular to the wavefront**. So a **ray is always normal to the wavefront** at every point.
- A **point source** emitting uniformly in all directions produces **spherical wavefronts**; the rays are radial lines (Fig. 10.1(a) of NCERT).
- Far away from the source, a small portion of a large sphere is almost flat. Such a portion is a **plane wavefront**, and the rays are parallel (Fig. 10.1(b)). Light from a distant star reaching the Earth is an example.
- (A line source, such as a long narrow slit, gives cylindrical wavefronts.)

**Huygens principle (a geometrical construction).** If we know the wavefront at one instant, we can find its shape at a later time τ:

1. **Every point on a wavefront acts as a fresh source of secondary disturbances.** These are called **secondary wavelets**. They spread out in all directions with the speed v of the wave in that medium.
2. After a time τ, each wavelet is a small sphere of radius vτ.
3. **The common tangent (forward envelope) drawn to all these wavelets is the new wavefront** at time τ.

**Spherical wave example (NCERT Fig. 10.2).** Let F₁F₂ be part of a spherical wavefront at t = 0, centred on the source O. From each point on F₁F₂ draw spheres of radius vτ. Their common forward tangent G₁G₂ is the new wavefront; it is a bigger sphere centred on O, with radius larger by vτ. So a spherical wave stays spherical as it spreads, as expected.

**The backwave problem.** The secondary wavelets are spheres, so they also have a common tangent *behind* the original wavefront (D₁D₂ in the NCERT figure). That would mean a wave travelling back towards the source, which is never observed. Huygens dealt with this by simply assuming the secondary wavelets have **zero amplitude in the backward direction** (largest amplitude straight ahead). This is an ad hoc (made-up-for-the-purpose) assumption, but a more rigorous wave theory justifies the absence of the backwave.

**Plane wave example (NCERT Fig. 10.3).** For a plane wavefront moving to the right, wavelets of radius vτ drawn from every point have a common tangent that is again a plane, parallel to the first and a distance vτ ahead. So a plane wave in a uniform medium stays plane, and its rays stay parallel.

## 10.3 Refraction and Reflection of Plane Waves using Huygens Principle

We now use Huygens construction to *derive* the laws of refraction and reflection, which in ray optics were simply taken as experimental facts.

### 10.3.1 Refraction of a plane wave

**Set-up.** Let PP′ be the plane surface separating medium 1 (above) and medium 2 (below). Let v₁ and v₂ be the speeds of light in them, and suppose v₂ < v₁ (medium 2 is optically denser).

![Huygens construction for refraction: the plane wavefront AB meets the surface at A; while the edge B travels BC = v₁τ in medium 1, the wavelet from A grows to radius AE = v₂τ in medium 2, and the tangent CE is the refracted wavefront, bent towards the normal](diagrams/c12-physics/ch10-huygens-refraction.svg)

**Construction.**
1. A plane wavefront AB falls on the surface at angle of incidence i (the angle between the incident ray and the normal; it is also the angle between wavefront AB and the surface). End A has just touched the surface.
2. Let τ be the time the other end B takes to reach the surface at C. Then **BC = v₁τ**.
3. During the same time τ, the secondary wavelet from A travels in medium 2 at speed v₂. So draw a sphere (in the figure, a circle) of radius **AE = v₂τ** centred at A, in medium 2.
4. From C, draw a tangent plane CE that touches this sphere at E. CE is the **refracted wavefront**: it is the forward envelope of wavelets started from every point between A and C (each wavelet started later the closer its point is to C, so the envelope is a plane through C).
5. AE is perpendicular to CE (the radius is perpendicular to a tangent), so AE is the refracted ray direction. The angle r between AE and the normal at A is the angle of refraction.

**Geometry.** Triangles ABC and AEC are right-angled (at B and at E) and share the hypotenuse AC.

- In triangle ABC, the angle at A between AB and AC equals i. So
  **sin i = BC/AC = v₁τ/AC** … (10.1)
- In triangle AEC, the angle at C between CE and CA equals r. So
  **sin r = AE/AC = v₂τ/AC** … (10.2)

Dividing:

**sin i / sin r = v₁/v₂** … (10.3)

**Refractive index.** If c is the speed of light in vacuum, the refractive indices of the two media are

**n₁ = c/v₁** … (10.4)    **n₂ = c/v₂** … (10.5)

(n is the **absolute refractive index**, the ratio of the speed in vacuum to the speed in the medium.) Putting v₁ = c/n₁ and v₂ = c/n₂ into (10.3):

**n₁ sin i = n₂ sin r** … (10.6)

This is **Snell's law of refraction**. Since sin i/sin r is a constant for a given pair of media, the ratio n₂₁ = n₂/n₁ = v₁/v₂ is the refractive index of medium 2 with respect to medium 1. Also, the incident ray, the normal and the refracted ray all lie in one plane (the plane of the figure), which is the other law of refraction.

**What happens to wavelength and frequency.** Let λ₁ and λ₂ be the wavelengths in the two media. The distance BC is the distance a crest moves in medium 1 in time τ, and AE is the distance moved in medium 2 in the same time. If BC = λ₁ (one wavelength, so τ = one period), then AE = λ₂ in the same time. Therefore

**λ₁/λ₂ = BC/AE = v₁/v₂** … (10.7)

So:
- Going into a denser medium (v₂ < v₁), the **wavelength decreases** in proportion to the speed.
- The **frequency ν = v/λ does not change**: ν = v₁/λ₁ = v₂/λ₂. Frequency is fixed by the source.

**Wave model vs particle model.** Since the ray bends towards the normal (r < i) when going into the denser medium, (10.3) needs v₂ < v₁. Light is slower in the denser medium, exactly what Foucault found. The corpuscular model predicts the opposite, so it fails here.

**Example 10.1**
(a) When monochromatic light falls on the boundary between two media, why do the reflected and refracted beams have the same frequency as the incident beam?
(b) When light goes from a rarer to a denser medium, its speed falls. Does the drop in speed mean the light now carries less energy?
(c) In the photon picture of light, what decides the intensity of a beam of light?

*Solution.*
(a) Reflection and refraction happen because the light interacts with the atoms of the medium. The atoms behave like oscillators: the incoming wave makes their charges vibrate **at the frequency of the incident light**, and these forced oscillators re-emit (scatter) light at that same frequency. Both the reflected and refracted light are built from this re-emitted light, so their frequency equals the incident frequency.
(b) No. The energy carried by a wave depends on its **amplitude**, not on the speed with which it travels. (A slower speed does not mean less energy.)
(c) For a given frequency, each photon carries a fixed energy hν. The intensity is therefore decided by the **number of photons crossing unit area per unit time**.

### 10.3.2 Refraction at a rarer medium

Now let light go from a denser to a rarer medium, so **v₂ > v₁** (for example glass to air).

- Repeat the same construction. Now the wavelet from A grows faster (AE = v₂τ > BC = v₁τ), so the refracted wavefront tilts the other way and the refracted ray **bends away from the normal**: **r > i**.
- Equation (10.3) still holds, so Snell's law n₁ sin i = n₂ sin r is still obeyed.

**Critical angle.** As i increases, r increases faster. At a certain angle of incidence i_c, the angle of refraction becomes 90° (the refracted ray grazes the surface). Putting r = 90° (sin r = 1) in Snell's law:

**sin i_c = n₂/n₁** … (10.8)

i_c is called the **critical angle**.

**Total internal reflection.** If i > i_c, Snell's law would need sin r > 1, which is impossible. No refracted wave forms; all the light is reflected back into the denser medium. This is **total internal reflection** (studied in detail in Chapter 9).

### 10.3.3 Reflection of a plane wave by a plane surface

**Construction.** Let a plane wavefront AB fall at angle i on a reflecting surface MN. Let v be the speed of the wave (the same before and after reflection, since the medium does not change).

1. End A touches the surface first. Let τ be the time end B takes to reach the surface at C, so **BC = vτ**.
2. During τ, the secondary wavelet from A spreads back into the same medium with the same speed v, so it becomes a sphere of radius **AE = vτ**, centred at A.
3. The tangent plane from C to this sphere, touching it at E, is the **reflected wavefront** CE.

**Proof of the law of reflection.** Triangles EAC and BAC are both right-angled (at E and at B), they share the hypotenuse AC, and AE = BC = vτ. So the triangles are **congruent** (RHS). Hence the angle that AB makes with the surface equals the angle that CE makes with the surface. Since the incident and reflected rays are perpendicular to these wavefronts, the angle of incidence equals the angle of reflection:

**i = r** (law of reflection)

**Wavefronts through optical devices (NCERT Fig. 10.7).** Once we know how wavefronts refract and reflect, we can see what prisms, lenses and mirrors do to a plane wave:

| Device | What happens to an incident plane wavefront | Result |
|---|---|---|
| **Thin prism** | The part of the wavefront passing through the thicker part of the prism spends longer in glass, where light is slower, so it falls behind. | The emerging wavefront is still plane but **tilted**: the beam is deviated (towards the base). |
| **Convex lens** | The central part of the wavefront passes through the thickest glass and is delayed the most. | The emerging wavefront is **spherical and converging**; it shrinks to the focus F. |
| **Concave mirror** | The central part of the wavefront reaches the mirror surface later and the edges earlier, after reflection. | The reflected wavefront is **spherical and converging** to the focus F. |

**Equal time for all rays.** Following wavefronts tells us something deeper: the **total time taken by light to go from an object point to its image point is the same along every ray**. For example, in a convex lens, the ray through the thick centre travels a shorter distance but more of it slowly in glass; a ray through the thin edge travels a longer path but mostly in fast air. The times come out exactly equal, which is why all rays meet in phase at the image.

## 10.4 Coherent and Incoherent Addition of Waves

**Superposition principle.** When two or more waves overlap in a medium, the resultant displacement at any point at any instant is the **vector sum** of the displacements due to each wave:

**y = y₁ + y₂ + …**

The way waves add depends on whether their phase difference stays fixed in time.

**Water-trough demonstration (NCERT Fig. 10.8).** Two needles S₁ and S₂ dip into a trough of water and are moved up and down **together** (in step, with the same frequency). Each produces circular ripples. Because the needles always move in step, the phase difference between them is constant: they are **coherent sources**. On the water surface you see a steady pattern: lines along which the water hardly moves (**nodal lines**) and lines along which it moves strongly (**antinodal lines**).

> **Coherent sources:** two sources whose phase difference does not change with time (normally they also have the same frequency).

**Where do waves add up and where do they cancel?** Let the displacement produced by each source at point P be of amplitude a, so

y₁ = a cos ωt  (from S₁) and, if the waves arrive in phase, y₂ = a cos ωt (from S₂).

**Constructive interference.** On the perpendicular bisector of S₁S₂, S₁P = S₂P, so the two waves arrive at the same time and in the same phase. The resultant is y = 2a cos ωt. Intensity is proportional to the square of amplitude, so if I₀ is the intensity due to one source,

I = (2a)² ∝ 4a² → **I = 4I₀**

More generally, the waves arrive in phase whenever the **path difference is a whole number of wavelengths**:

**S₁P − S₂P = nλ, n = 0, 1, 2, 3, …** … (10.9)

At such a point the intensity is **4I₀**. For example, if S₁P − S₂P = 2λ, one wave has gone exactly two extra cycles; the **phase difference** is 2 × 2π = 4π, which is equivalent to zero, so the waves reinforce (NCERT Fig. 10.9(a)).

**Path difference and phase difference.** A path difference of λ corresponds to a phase difference of 2π. So

**phase difference φ = (2π/λ) × path difference**

**Destructive interference.** If the path difference is 2.5λ, the phase difference is 2.5 × 2π = 5π, equivalent to π. Then y₁ = a cos ωt and y₂ = a cos(ωt + 5π) = −a cos ωt, so y = 0: the waves cancel (NCERT Fig. 10.9(b)). In general, the waves cancel whenever

**S₁P − S₂P = (n + ½)λ, n = 0, 1, 2, …** … (10.10)

and the intensity there is **zero**.

**Locus of constant path difference (NCERT Fig. 10.10).** The set of points for which S₁P − S₂P has a fixed value (0, ±λ, ±2λ, ±3λ …) forms a curve (a hyperbola, with S₁ and S₂ as foci). Along the curves for 0, ±λ, ±2λ … we get maxima (antinodal lines); midway between them, along the curves for ±λ/2, ±3λ/2 …, we get zeros (nodal lines). This is the pattern seen in the water trough.

**General phase difference φ.** Suppose at point P the two waves are

y₁ = a cos ωt and y₂ = a cos(ωt + φ)

Adding, using cos A + cos B = 2 cos[(A − B)/2] cos[(A + B)/2]:

y = y₁ + y₂ = **2a cos(φ/2) cos(ωt + φ/2)**

This is an oscillation of the same frequency with amplitude **2a cos(φ/2)**. The intensity is proportional to the square of the amplitude:

I ∝ 4a² cos²(φ/2), and since I₀ ∝ a²,

**I = 4I₀ cos²(φ/2)** … (10.11)

| Phase difference φ | Path difference | cos²(φ/2) | Intensity I |
|---|---|---|---|
| 0, ±2π, ±4π, … | 0, ±λ, ±2λ, … | 1 | **4I₀** (maximum) |
| ±π, ±3π, ±5π, … | ±λ/2, ±3λ/2, … | 0 | **0** (minimum) |
| ±π/2 | ±λ/4 | ½ | 2I₀ |
| ±2π/3 | ±λ/3 | ¼ | I₀ |

**Coherent sources give a stationary pattern.** If φ at each point stays constant in time, the intensity at each point stays fixed: bright places stay bright and dark places stay dark. This steady pattern is an **interference pattern**.

**Incoherent sources.** Now suppose the two sources do not keep a fixed phase relation: the phase difference φ(t) changes rapidly and randomly with time. Any detector (eye, camera) measures only the **time average** of the intensity. The average of cos²(φ/2) over all values taken by a randomly varying φ is ½. So

**⟨I⟩ = 4I₀ × ½ = 2I₀** … (10.12)

at **every** point. The intensities simply add (I₀ + I₀ = 2I₀) and there is no pattern. This is what happens when two separate bulbs light up a wall: the wall is just uniformly brighter. Such sources are **incoherent**, and their addition is called **incoherent addition**.

**Energy is conserved.** In an interference pattern, energy is only redistributed: the maxima get 4I₀ and the minima get 0, while the average over the pattern is 2I₀, the same as two incoherent sources would give.

## 10.5 Interference of Light Waves and Young's Experiment

**Why two lamps give no fringes (NCERT Fig. 10.11).** Suppose two sodium lamps illuminate two pinholes S₁ and S₂. We see no interference fringes on a screen, only uniform illumination. The reason lies in how light is emitted. Light comes from a huge number of atoms, each emitting short bursts; in an ordinary source the phase of the emitted light changes abruptly and randomly in times of the order of **10⁻¹⁰ s**. Two independent lamps therefore have a phase difference that keeps jumping about. As we saw in 10.4, the intensities then simply add (average 2I₀ everywhere). **Two independent sources of light are always incoherent.**

**Young's trick (NCERT Fig. 10.12).** Thomas Young made two coherent sources out of one:

1. A bright source illuminates a single pinhole **S**. Light spreads out from S as spherical waves.
2. These waves fall on two very close pinholes **S₁** and **S₂**, placed symmetrically with respect to S on a second opaque screen.
3. S₁ and S₂ act as two new sources. They are lit by the **same** wavefront from S, so whenever the phase of S jumps, the phases at S₁ and S₂ jump by the same amount. Their **phase difference stays constant**: S₁ and S₂ are **coherent**, just like the two needles moving together in the water trough.
4. The light from S₁ and S₂ overlaps on a screen GG′ at a distance D, and an interference pattern of bright and dark bands (**fringes**) appears.

(In modern versions, narrow parallel slits are used instead of pinholes, which gives straight-line fringes that are brighter.)

![Young's double-slit set-up: S lights two slits S₁ and S₂ a distance d apart; at a point P a distance x from the centre O of a screen at distance D, the path difference S₂P − S₁P is approximately xd/D, giving equally spaced bright and dark fringes](diagrams/c12-physics/ch10-ydse-geometry.svg)

**Path difference at a point P.** Let the slits be a distance **d** apart, the screen at a distance **D** from the slits, and O the point on the screen on the perpendicular bisector of S₁S₂. Take a point P on the screen at distance **x** from O (on the side of S₁). Then, by Pythagoras:

(S₂P)² = D² + (x + d/2)²
(S₁P)² = D² + (x − d/2)²

Subtracting:

(S₂P)² − (S₁P)² = (x + d/2)² − (x − d/2)² = **2xd**

Factorising the left side:

(S₂P − S₁P)(S₂P + S₁P) = 2xd ⇒ S₂P − S₁P = 2xd/(S₂P + S₁P)

In practice x and d are tiny compared with D (d is a fraction of a millimetre, D is about a metre), so S₂P + S₁P ≈ 2D. Hence

**path difference S₂P − S₁P ≈ xd/D**

**Positions of bright fringes.** Constructive interference (intensity 4I₀) needs a path difference nλ:

xd/D = nλ ⇒ **xₙ = nλD/d, n = 0, ±1, ±2, …** … (10.13)

**Positions of dark fringes.** Destructive interference (zero intensity) needs a path difference (n + ½)λ:

xd/D = (n + ½)λ ⇒ **xₙ = (n + ½)λD/d, n = 0, ±1, ±2, …** … (10.14)

**Fringe width.** The distance between two consecutive bright fringes (or two consecutive dark fringes) is

**β = xₙ₊₁ − xₙ = λD/d**

Important features:

- The fringes are **equally spaced**: β does not depend on n.
- The point O (x = 0, path difference zero) is always the centre of a **bright** fringe, the **central maximum**.
- Dark fringes lie exactly midway between bright fringes.
- β increases if λ or D increases, and decreases if the slit separation d increases. Since β ∝ λ, red light gives wider fringes than blue light.
- The angular separation of fringes is β/D = λ/d.

**Computer-simulated pattern (NCERT Fig. 10.13).** NCERT shows the fringe pattern calculated for two point sources with d = 0.025 mm, D = 5 cm and λ = 5 × 10⁻⁵ cm. Check of the fringe width with these values: β = λD/d = (5 × 10⁻⁷ m × 0.05 m)/(2.5 × 10⁻⁵ m) = **1 × 10⁻³ m = 1 mm**. The pattern shows equally spaced bright and dark bands.

**Energy.** The light is not destroyed at the dark fringes; the energy missing there appears in the bright fringes, where the intensity is 4I₀ instead of 2I₀.

## 10.6 Diffraction

**What it is.** Look closely at the shadow of an opaque object (say a razor blade) cast by a small source: near the edge of the geometrical shadow you see alternate dark and bright regions, just like interference fringes. Light has bent a little around the edge and entered the geometrical shadow. Bending and spreading of waves around obstacles and through openings is called **diffraction**.

- Diffraction is a general property of **all waves**: sound, water waves, electromagnetic waves, and even matter waves.
- We hardly notice it for light in daily life because the wavelength of light (about 0.4–0.7 μm) is very much smaller than most obstacles and openings. Diffraction is noticeable only when the opening or obstacle is not very large compared with λ.
- Diffraction sets limits on optics: it limits how fine a detail the eye, a telescope or a microscope can resolve.
- The colours you see on a CD are due to diffraction (from the closely spaced tracks).

### 10.6.1 The single slit

**Why the double-slit pattern needs a closer look.** In Young's experiment we treated each slit as a point source. But each real slit has a finite width, and light from a single slit of finite width also produces a pattern: a broad bright central band with weaker bands on either side. Let us see why.

**Set-up (NCERT Fig. 10.14).** A parallel beam of monochromatic light (a plane wave) falls normally on a single narrow slit LN of width **a**. A screen is placed far away (or at the focal plane of a lens). M is the midpoint of the slit. The straight line from M perpendicular to the slit meets the screen at C.

We want the intensity at a point P on the screen, where MP makes an angle **θ** with MC.

**Idea.** By Huygens principle, every point of the opening is a source of secondary wavelets, and since the incident wavefront is parallel to the slit, **all these sources are in phase**. We divide the slit into very many small parts, add their contributions at P with the proper phase differences, and get the resultant.

**Path difference across the slit.** Rays from the two edges L and N travel to the distant point P nearly parallel. The extra path of the ray from the far edge is

**NP − LP = NQ = a sin θ ≈ aθ** (for small θ)

where Q is the foot of the perpendicular from L on the ray NP. Points in between give path differences between 0 and aθ.

**Central maximum (θ = 0).** At C, θ = 0, the path difference from every part of the slit is zero. All the wavelets arrive in phase and add up: the intensity is **maximum**. This is the brightest point of the pattern.

**First minimum: θ = λ/a.** Choose θ such that the path difference between the two edges is exactly λ, that is aθ = λ. Divide the slit into two equal halves LM and MN, each of width a/2.
- For every point M₁ in LM, there is a point M₂ in MN with M₁M₂ = a/2.
- The path difference between the wavelets from M₁ and M₂ at P is (a/2)θ = **λ/2**.
- So the contributions from M₁ and M₂ are 180° out of phase and **cancel** each other.
- Pairing all points this way, the whole upper half cancels the whole lower half. The intensity at θ = λ/a is **zero**.

**Further minima.** In the same way, for θ = 2λ/a we split the slit into four quarters; the first pair of quarters cancels each other and so does the second pair. Generally, the intensity is zero at

**θ = nλ/a, n = ±1, ±2, ±3, …**  (minima)

**Secondary maxima: θ ≈ (n + ½)λ/a.** Take θ = 3λ/(2a), so the path difference across the slit is 3λ/2. Divide the slit into three equal parts. Across the first two-thirds of the slit the path difference is 2/3 × 3λ/2 = λ, so (as for the first minimum) these two thirds cancel each other. Only the remaining one third contributes at P. So there is light here, a maximum, but much weaker than the central one (only one-third of the slit contributes, and even within that third the contributions are not all in phase). Similarly, there are maxima near θ = 5λ/(2a) (one-fifth uncancelled), 7λ/(2a) and so on:

**θ ≈ (n + ½)λ/a, n = ±1, ±2, …**  (secondary maxima)

These maxima become **weaker and weaker as n increases**, since a smaller and smaller fraction of the slit is left uncancelled.

![Intensity pattern of a single slit: a tall central maximum between the first zeros at θ = ±λ/a (angular width 2λ/a), zeros at every θ = nλ/a, and much weaker secondary maxima near (n + ½)λ/a](diagrams/c12-physics/ch10-single-slit-intensity.svg)

**Width of the central maximum.** The central maximum extends from the first minimum on one side (θ = −λ/a) to the first minimum on the other (θ = +λ/a). So

**angular width of central maximum = 2λ/a**

and on a screen at distance D, its **linear width = 2λD/a**. Each secondary maximum has half this angular width (λ/a). Points to notice:

- A **narrower slit** (smaller a) gives a **wider** central maximum: light spreads more.
- A larger slit (a ≫ λ) gives a very narrow central band; light then goes nearly straight through, as ray optics assumes.
- Larger λ (red) gives wider bands than smaller λ (blue).

**Single slit vs double slit: comparing the patterns.**

| Feature | Double-slit interference | Single-slit diffraction |
|---|---|---|
| Origin | Superposition of two waves from two slits | Superposition of a continuous set of wavelets from different parts of one slit |
| Width of bright bands | All equal (β = λD/d) | Central maximum twice as wide as the others |
| Intensity of bright bands | All (nearly) equal | Falls off rapidly from the central maximum |
| Condition at θ = λ/(slit size) | Maximum (θ = λ/d: path difference λ) | Minimum (θ = λ/a) |

In a real double-slit experiment, each slit has a finite width a, so the observed pattern is a **superposition** of the double-slit interference pattern and the single-slit diffraction pattern of each slit: many fine, equally spaced interference fringes whose brightness is shaped (modulated) by the broad single-slit pattern.

**Interference or diffraction?** Physicists do not draw a sharp line between the two. Richard Feynman (Nobel Prize 1965), in his famous lectures, remarked that nobody has given a satisfactory definition of the difference; it is mainly a matter of usage. Roughly: when only a few sources (say two) are superposed, we call it interference; when a very large number (a continuous distribution) of sources are superposed, we call it diffraction.

### 10.6.2 Seeing the single slit diffraction pattern

You can see diffraction with simple things at home:

- **Razor-blade slit (NCERT Fig. 10.16).** Hold two razor blades so that their edges are parallel with a very narrow gap between them, forming a slit. Look through this slit, held close to the eye, at a clear-glass bulb whose straight filament is kept **parallel to the slit**. You see bright and dark bands on either side of the filament. Here the filament is the source, and the eye's lens focuses the pattern on the retina.
- **Colours.** The bands look coloured. The positions of the minima and maxima depend on λ (θ = nλ/a), so different colours are spread differently; **red bands are wider than blue ones**. With a red or blue filter in front, the bands become clearer, and you can see that the red pattern is wider.
- **Double slit at home.** Make two closely spaced parallel cuts with a blade in a piece of aluminium foil (such as the wrapping of medicine tablets). Use the reflection of the Sun in a shiny convex surface (for example a bicycle bell) as a small, nearly point source, and view it through the slits; you can see the double-slit fringes.
- **Do not use direct sunlight.** Looking at the Sun is dangerous for the eyes, and in any case it would give no fringes: the Sun is an extended source subtending about ½° at the Earth, and the patterns produced by its different points wash each other out.

**Energy conservation.** In both interference and diffraction, light energy is only **redistributed**. If it decreases in one region (dark fringe), it increases in another (bright fringe). No energy is gained or lost, which is consistent with the principle of conservation of energy.

## 10.7 Polarisation

**Transverse waves on a string.** Hold one end of a long string along the x-axis and move the other end up and down (along y) periodically. A wave travels along the string. If the displacement is along y,

**y(x, t) = a sin(kx − ωt)** … (10.15)

where a is the amplitude, **k = 2π/λ** … (10.16) is the angular wave number, and ω = 2πν is the angular frequency. Each point of the string moves along a straight line (the y-direction), perpendicular to the direction of propagation (x). Such a wave is **transverse**, and because the displacement stays along one line, it is called a **linearly polarised wave** (here, y-polarised). The string always lies in the x-y plane, so it is also called a **plane polarised** wave.

If instead we shake the end along z, we get a z-polarised wave:

**z(x, t) = a sin(kx − ωt)** … (10.17)

**A slit for a string.** If the string passes through a narrow vertical slit, only vibrations along the slit can get through; a horizontal vibration is blocked. Only transverse waves can be "filtered" like this. A longitudinal wave (such as sound in air) has no transverse direction to choose, so **polarisation is possible only for transverse waves**.

**Light is transverse; unpolarised light.** In light, the electric field **E** oscillates perpendicular to the direction of propagation. In the light from an ordinary source (a bulb, a sodium lamp, the Sun), the direction of **E** in the plane perpendicular to the beam changes randomly and very rapidly, since many atoms emit independently. Such light is **unpolarised**: it is a random mixture of all transverse directions, which can be resolved into two perpendicular components of equal average strength.

**Polaroids.** A polaroid is a thin plastic-like sheet in which long-chain molecules are aligned in one particular direction. The electric field component **along** the aligned molecules drives electrons along the chains and is **absorbed**. The component **perpendicular** to the chains passes through. This allowed direction is called the **pass-axis** of the polaroid.

**One polaroid.** When unpolarised light falls on a polaroid P₁:

- Only the component of **E** along the pass-axis gets through, so the emerging light is **linearly polarised** along the pass-axis.
- Its intensity is **half** that of the incident unpolarised light (on average, half of the randomly oriented light lies along each of two perpendicular directions).
- **Rotating P₁ alone has no effect** on the transmitted intensity, because the incident light has no preferred direction.

**Two polaroids.** Now place a second polaroid P₂ (the analyser) after P₁ and rotate one relative to the other.

- When their pass-axes are **parallel**, all the light from P₁ passes P₂.
- When the pass-axes are **perpendicular** (crossed polaroids), essentially **no light** passes.
- In between, the intensity varies smoothly.

Let I₀ be the intensity of the polarised light after P₁ and E₀ the amplitude of its electric field. If the pass-axis of P₂ makes angle θ with that of P₁, only the component E₀ cos θ along P₂'s axis passes. Intensity is proportional to the square of the amplitude, so

**I = I₀ cos²θ** … (10.18)  (**Malus' law**)

![Unpolarised light passes polaroid P₁ and emerges polarised along P₁'s axis with intensity I₀ (half the source intensity); polaroid P₂ at angle θ passes only the component E₀ cos θ, giving I = I₀ cos²θ](diagrams/c12-physics/ch10-polaroids-malus.svg)

**One full rotation of P₂.** As θ goes from 0 to 2π: I = I₀ at θ = 0, zero at θ = π/2, I₀ again at θ = π, zero at 3π/2, and I₀ at 2π. So there are **two maxima and two minima** in one full turn.

**Uses of polaroids.** Since polaroids can control the amount of light passing through them, they are used in **sunglasses**, **windowpanes**, **photographic cameras** and **3D movie cameras** (to send different polarised images to the two eyes).

**Example 10.2** A polaroid sheet is placed between two **crossed** polaroids and rotated. Describe how the intensity of the light coming out varies as it is rotated.

*Solution.* Let I₀ be the intensity of the polarised light after the first polaroid P₁. Let the middle polaroid P₂ make an angle θ with P₁; then P₃ (crossed with P₁) makes an angle (π/2 − θ) with P₂.

- After P₂ (Malus' law): I₂ = I₀ cos²θ
- After P₃: I₃ = I₂ cos²(π/2 − θ) = I₀ cos²θ sin²θ

Using sin 2θ = 2 sin θ cos θ:

**I₃ = (I₀/4) sin²2θ**

- θ = 0 or π/2 (P₂ parallel to P₁ or to P₃): I₃ = 0.
- θ = π/4: sin²2θ = 1, so I₃ is **maximum = I₀/4**.

So as the middle polaroid turns, the light through the crossed pair rises from zero to I₀/4 and back. In one full rotation of P₂ (2θ goes through 4π), sin²2θ has four maxima and four zeros. (Surprisingly, inserting a third sheet *between* two crossed polaroids lets light through, even though the crossed pair alone blocks it completely.)

## Points to ponder

1. Waves spread out in all directions, yet light seemed to travel in sharp straight rays. It took the work of Huygens, Young and Fresnel to show that the wave theory explains all the observed behaviour of light, including straight-line travel (since λ is very small).
2. When waves from different sources meet, their **amplitudes** (not intensities) add, so the result can be constructive or destructive, as Young's experiment shows.
3. Diffraction marks the limits of ray optics. Because of the wavelength of light, there is a limit to how close two objects can be and still be seen as separate through a microscope or telescope (or by the eye).
4. Interference and diffraction happen for longitudinal waves (like sound in air) too, but **polarisation** is possible only for **transverse** waves such as light.

## Summary

1. **Huygens principle:** every point on a wavefront is a source of secondary wavelets; the forward envelope (common tangent) of these wavelets after a time τ gives the new wavefront.
2. Applying this construction (with wavelets travelling at the speed of light in each medium, and ignoring the backwave) gives the **laws of reflection and refraction**: i = r, and n₁ sin i = n₂ sin r with n = c/v. Light is slower in a denser medium; its wavelength shrinks in the same ratio while its frequency stays the same.
3. When two or more sources light up the same point, the intensity is not just the sum of the separate intensities: an **interference term** must be added. This term survives the time-averaging only if the sources have the **same frequency and a constant phase difference** (coherent sources). For incoherent sources the intensities simply add.
4. In **Young's double-slit experiment**, two slits S₁ and S₂, a distance d apart, lit by the same source, act as coherent sources and give **equally spaced bright and dark fringes**; bright fringes at x = nλD/d, dark at (n + ½)λD/d, fringe width **β = λD/d**.
5. A **single slit** of width a gives a **diffraction pattern**: a bright central maximum, with intensity falling to **zero at θ = ±λ/a, ±2λ/a, …**, and successively weaker secondary maxima in between. The central maximum has angular width 2λ/a.
6. Natural light (from the Sun, a bulb) is **unpolarised**. A **polaroid** transmits only the component of **E** along its pass-axis, giving **linearly polarised** light. When this light passes through a second polaroid rotated through 2π, the intensity shows **two maxima and two minima**, following **I = I₀ cos²θ** (Malus' law).

## Key formulas

| Quantity | Formula | Notes |
|---|---|---|
| Snell's law (from Huygens) | sin i / sin r = v₁/v₂, n₁ sin i = n₂ sin r | n = c/v |
| Wavelength in a medium | λ₁/λ₂ = v₁/v₂; λ_medium = λ_vacuum / n | frequency unchanged |
| Critical angle | sin i_c = n₂/n₁ (n₁ > n₂) | total internal reflection for i > i_c |
| Phase difference | φ = (2π/λ) × path difference | λ ↔ 2π |
| Constructive interference | path difference = nλ | I = 4I₀ |
| Destructive interference | path difference = (n + ½)λ | I = 0 |
| Resultant intensity (coherent, equal) | I = 4I₀ cos²(φ/2) | incoherent: I = 2I₀ |
| YDSE path difference | S₂P − S₁P ≈ xd/D | x, d ≪ D |
| Bright fringes | xₙ = nλD/d | n = 0, ±1, ±2, … |
| Dark fringes | xₙ = (n + ½)λD/d | n = 0, ±1, ±2, … |
| Fringe width | β = λD/d; angular width λ/d | equally spaced |
| Single slit minima | θ = nλ/a (a sin θ = nλ) | n = ±1, ±2, … |
| Single slit secondary maxima | θ ≈ (n + ½)λ/a | weaker as n grows |
| Central maximum width | angular 2λ/a; linear 2λD/a | |
| Wave on a string | y = a sin(kx − ωt), k = 2π/λ | ω = 2πν |
| Polaroid on unpolarised light | I = I_unpolarised / 2 | independent of orientation |
| Malus' law | I = I₀ cos²θ | θ = angle between pass-axes |
| Polaroid between crossed polaroids | I = (I₀/4) sin²2θ | max I₀/4 at θ = 45° |

## Common mistakes

- **Saying frequency changes on refraction.** Frequency is fixed by the source; only speed and wavelength change (both by the factor 1/n going from vacuum into the medium).
- **Mixing up which model predicts what.** The wave model predicts light is **slower** in the denser medium (confirmed by Foucault); the corpuscular model predicted it is faster.
- **Adding intensities for coherent waves.** For coherent sources you add **amplitudes** first, then square: two equal coherent waves in phase give 4I₀, not 2I₀.
- **Forgetting the factor 2π/λ.** Phase difference = (2π/λ) × path difference. A path difference λ/3 means φ = 2π/3, not π/3.
- **Counting fringes wrongly.** The central bright fringe is n = 0, so the "fourth bright fringe" is at x = 4λD/d, and the "third dark fringe" is at (2 + ½)λD/d = 2.5β.
- **Using the double-slit condition for a single slit.** For a single slit, a sin θ = nλ gives **minima**, not maxima. For a double slit, d sin θ = nλ gives maxima.
- **Forgetting the central maximum is double width.** Angular width of the single-slit central maximum is 2λ/a, not λ/a.
- **Assuming the whole beam passes the first polaroid.** Unpolarised light loses half its intensity at the first polaroid whatever its orientation; Malus' law applies only to already polarised light.
- **Using cos θ instead of cos²θ in Malus' law.** Amplitude goes as cos θ; intensity goes as cos²θ.
- **Thinking two separate bulbs or lasers in a classroom give fringes.** Independent sources are incoherent; their phase difference changes randomly (about every 10⁻¹⁰ s for ordinary sources).

## NCERT exercise solutions

**10.1** Monochromatic light of wavelength 589 nm in air falls on the surface of water (refractive index 1.33). Find the wavelength, frequency and speed of (a) the reflected light and (b) the refracted light.

*Solution.* Take c = 3.0 × 10⁸ m s⁻¹ (speed in air ≈ speed in vacuum).

Frequency of the incident light:
ν = c/λ = (3.0 × 10⁸)/(589 × 10⁻⁹) = **5.09 × 10¹⁴ Hz**

(a) **Reflected light** travels back into the same medium (air), so nothing changes:
- wavelength = **589 nm**
- frequency = **5.09 × 10¹⁴ Hz**
- speed = **3.0 × 10⁸ m s⁻¹**

(b) **Refracted light** (in water). The frequency stays the same, while the speed and wavelength are divided by n:
- frequency = **5.09 × 10¹⁴ Hz**
- speed v = c/n = (3.0 × 10⁸)/1.33 = **2.26 × 10⁸ m s⁻¹**
- wavelength λ′ = λ/n = 589 nm/1.33 = **443 nm** (check: v/ν = 2.26 × 10⁸/5.09 × 10¹⁴ = 4.43 × 10⁻⁷ m)

**10.2** What is the shape of the wavefront in each case? (a) Light diverging from a point source. (b) Light emerging from a convex lens when a point source is placed at its focus. (c) The portion of the wavefront of light from a distant star intercepted by the Earth.

*Solution.*
(a) **Spherical.** A point source sends light equally in all directions; points at equal distance from it are in the same phase, so the wavefronts are spheres centred on the source (diverging).
(b) **Plane.** With the source at the focus, the lens makes the emerging rays parallel to the principal axis. Rays are normal to wavefronts, so the wavefronts are planes perpendicular to the axis.
(c) **Plane.** The wavefront from a star is spherical, but the star is so far away that the radius of the sphere is enormous. The small part reaching the Earth is practically flat, i.e. a plane wavefront.

**10.3** (a) The refractive index of glass is 1.5. What is the speed of light in glass? (Speed of light in vacuum = 3.0 × 10⁸ m s⁻¹.) (b) Is the speed of light in glass independent of colour? If not, which of red and violet travels more slowly in a glass prism?

*Solution.*
(a) v = c/n = (3.0 × 10⁸)/1.5 = **2.0 × 10⁸ m s⁻¹**
(b) **No.** The refractive index of glass depends on wavelength (this is dispersion), so the speed v = c/n is different for different colours. Glass has a larger refractive index for violet than for red (violet is deviated more by a prism). Since v = c/n, a larger n means a smaller speed. So **violet light travels more slowly** than red light in a glass prism.

**10.4** In a Young's double-slit experiment, the slits are 0.28 mm apart and the screen is 1.4 m away. The distance between the central bright fringe and the fourth bright fringe is 1.2 cm. Find the wavelength of the light used.

*Solution.* Given d = 0.28 mm = 0.28 × 10⁻³ m, D = 1.4 m, n = 4, x₄ = 1.2 cm = 1.2 × 10⁻² m.

Position of the nth bright fringe: xₙ = nλD/d, so

λ = xₙd/(nD) = (1.2 × 10⁻² × 0.28 × 10⁻³)/(4 × 1.4) = (3.36 × 10⁻⁶)/5.6

**λ = 6.0 × 10⁻⁷ m = 600 nm**

**10.5** In Young's double-slit experiment with monochromatic light of wavelength λ, the intensity at a point on the screen where the path difference is λ is K units. What is the intensity at a point where the path difference is λ/3?

*Solution.* Let each slit alone give intensity I₀. For two coherent waves with phase difference φ,

I = 4I₀ cos²(φ/2), with φ = (2π/λ) × path difference.

Path difference λ: φ = 2π, so I = 4I₀ cos²π = 4I₀. This is given as K, so **4I₀ = K**.

Path difference λ/3: φ = (2π/λ)(λ/3) = 2π/3, so

I′ = 4I₀ cos²(π/3) = 4I₀ × (½)² = 4I₀/4 = K/4

**Intensity = K/4 units**

**10.6** A beam of light containing two wavelengths, 650 nm and 520 nm, is used to obtain interference fringes in a Young's double-slit experiment. (a) Find the distance of the third bright fringe from the central maximum for the 650 nm light. (b) What is the least distance from the central maximum at which bright fringes of both wavelengths coincide?

*Solution.* The question does not give d and D, so we answer in terms of D/d (and then give a sample value).

(a) xₙ = nλD/d with n = 3, λ = 650 nm:

x₃ = 3 × 650 nm × D/d = **1950 nm × (D/d) = 1.95 × 10⁻⁶ (D/d) m**

(b) The bright fringes coincide where the nth bright fringe of 650 nm falls on the mth bright fringe of 520 nm:

n × 650 × D/d = m × 520 × D/d ⇒ 650n = 520m ⇒ 5n = 4m

The smallest whole-number solution is n = 4, m = 5. (The longer wavelength has wider fringes, so fewer of them fit in the same distance.) So the least distance is

x = 4 × 650 nm × D/d = 5 × 520 nm × D/d = **2600 nm × (D/d) = 2.6 × 10⁻⁶ (D/d) m**

*Sample numbers.* If, for example, d = 2 mm and D = 1.2 m, then D/d = 600, giving (a) x₃ = 1.95 × 10⁻⁶ × 600 = **1.17 mm** and (b) x = 2.6 × 10⁻⁶ × 600 = **1.56 mm**.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** Light travels from glass (n = 1.5) towards a glass–water boundary (water n = 1.33). Using the Huygens picture, explain why the refracted ray bends away from the normal, and find the critical angle for this boundary.

::: solve
Step: In glass v₁ = c/1.5; in water v₂ = c/1.33, which is larger. So the wavelet in water (radius v₂τ) is longer than BC = v₁τ in glass.
Step: The tangent from C to this larger wavelet tilts the refracted wavefront more, so r > i: the ray bends away from the normal, with sin i / sin r = v₁/v₂.
Step: At the critical angle r = 90°, so sin i_c = n₂/n₁ = 1.33/1.5 = 0.887, giving i_c ≈ 62.5°.
Answer: Water is optically rarer than glass, so light travels faster in it. During the time the far edge of the incident wavefront covers BC = v₁τ in glass, the wavelet from the first point covers a longer distance v₂τ in water, so the refracted wavefront, which is the tangent from C to this wavelet, is tilted more steeply and the refracted ray bends away from the normal (r > i). When r reaches 90°, sin i_c = n₂/n₁ = 1.33/1.5 = 0.887, so the critical angle is about 62.5°. For larger angles of incidence the light is totally internally reflected back into the glass.
:::

**Q2.** A Young's double-slit apparatus gives a fringe width of 1.2 mm in air. The whole apparatus is then immersed in water (n = 4/3). Find the new fringe width and explain the change.

::: solve
Step: Fringe width β = λD/d. Immersing in water changes neither d nor D, but the wavelength becomes λ′ = λ/n.
Step: So β′ = λ′D/d = β/n = 1.2 mm ÷ (4/3) = 1.2 × 3/4 = 0.9 mm.
Step: The fringes become narrower and closer together; the central fringe stays bright since the path difference there is still zero.
Answer: The fringe width is proportional to wavelength, β = λD/d. When the apparatus is immersed in water, the frequency of the light is unchanged but its speed and wavelength both fall by the factor n = 4/3, so λ′ = 3λ/4. With the same slit separation and screen distance, the new fringe width is β′ = β/n = 1.2 mm × 3/4 = 0.9 mm. The pattern therefore shrinks: fringes become narrower and more closely packed, but the central point is still a bright fringe because the two paths to it remain equal.
:::

### Long answer question (5 marks)

**Q3.** Two coherent sources each produce intensity I₀ at a point. (a) Show that the resultant intensity is I = 4I₀cos²(φ/2). (b) Use this to obtain the positions of bright and dark fringes and the fringe width in Young's double-slit experiment. (c) Show that energy is only redistributed, and explain why two independent lamps give no fringes.

::: solve
Step: Write y₁ = a cos ωt and y₂ = a cos(ωt + φ). Their sum is y = 2a cos(φ/2) cos(ωt + φ/2), an oscillation of amplitude 2a cos(φ/2).
Step: Intensity ∝ amplitude², and I₀ ∝ a², so I = 4I₀ cos²(φ/2): maximum 4I₀ when φ = 0, ±2π, …; zero when φ = ±π, ±3π, ….
Step: In YDSE, (S₂P)² − (S₁P)² = 2xd, and since S₂P + S₁P ≈ 2D, the path difference is xd/D, so φ = 2πxd/(λD).
Step: Bright: xd/D = nλ gives xₙ = nλD/d. Dark: xd/D = (n + ½)λ gives xₙ = (n + ½)λD/d. Spacing β = λD/d.
Step: Average of cos²(φ/2) across one fringe (or over random φ) is ½, giving ⟨I⟩ = 2I₀, the same as simple addition of intensities.
Answer: Let the waves from the two coherent sources at a point be y₁ = a cos ωt and y₂ = a cos(ωt + φ), where φ is their constant phase difference. Using the sum formula for cosines, y = 2a cos(φ/2) cos(ωt + φ/2). The resultant is a wave of the same frequency with amplitude 2a cos(φ/2). Since intensity is proportional to the square of the amplitude and I₀ ∝ a², we get I = 4I₀ cos²(φ/2). It is 4I₀ for φ = 0, ±2π, ±4π … and zero for φ = ±π, ±3π ….
Answer: In Young's experiment with slit separation d and screen distance D, consider a point P at height x above the centre O. From Pythagoras, (S₂P)² − (S₁P)² = (x + d/2)² − (x − d/2)² = 2xd. Because x and d are much smaller than D, S₂P + S₁P ≈ 2D, so the path difference is xd/D and φ = (2π/λ)(xd/D). Bright fringes need xd/D = nλ, giving xₙ = nλD/d; dark fringes need xd/D = (n + ½)λ, giving xₙ = (n + ½)λD/d. Consecutive bright (or dark) fringes are separated by β = λD/d, so the fringes are equally spaced and the centre O is bright.
Answer: Over one fringe width, cos²(φ/2) takes all values between 0 and 1 and averages ½, so the average intensity is 2I₀, exactly the sum of the two separate intensities. Energy lost from the dark fringes appears in the bright fringes; none is created or destroyed. Two independent lamps cannot show this pattern because the phase of light from an ordinary source changes randomly about every 10⁻¹⁰ s. Then φ at each point fluctuates rapidly, the time-averaged cos² term is ½ everywhere, and the screen shows a uniform intensity 2I₀ with no fringes.
:::

## Practice questions

1. (1 mark) What is the shape of the wavefront produced by a long, narrow illuminated slit (a line source)?
2. (1 mark) Two coherent waves of equal intensity I₀ meet with a phase difference of π/2. What is the resultant intensity?
3. (2 marks) Light of wavelength 500 nm in air enters glass of refractive index 1.5. Find its speed, wavelength and frequency in the glass.
4. (2 marks) In a double-slit experiment, d = 0.5 mm, D = 1.0 m and λ = 600 nm. Find the fringe width and the distance of the third dark fringe from the central bright fringe.
5. (2 marks) Why do two independent sodium lamps placed side by side not produce an interference pattern on a wall?
6. (3 marks) Light of wavelength 500 nm falls normally on a single slit of width 0.2 mm. The screen is 2 m away. Find (a) the angular position of the first minimum and (b) the linear width of the central maximum. What happens to the central maximum if the slit is made narrower?
7. (3 marks) Unpolarised light of intensity 32 W m⁻² falls on polaroid P₁. A second polaroid P₂ is placed after it with its pass-axis at 60° to that of P₁. Find the intensity after each polaroid. What will the intensity be after P₂ if P₁ alone is rotated?
8. (3 marks) Using Huygens construction, prove the law of reflection for a plane wave falling on a plane mirror.
9. (Case-based, 4 marks) A student places two polaroids A and B in a beam of sunlight and turns B until the field of view is completely dark. She then slips a third polaroid C between A and B. (a) What is the angle between the pass-axes of A and B? (b) If C makes 30° with A, what fraction of the intensity transmitted by A comes out of B? (c) At what angle of C is the output maximum, and what is that maximum? (d) Why is polarisation evidence that light is a transverse wave?
10. (5 marks) Explain the single-slit diffraction pattern: why there is a maximum at θ = 0, minima at θ = nλ/a and weaker maxima near (n + ½)λ/a. State two differences between this pattern and the double-slit interference pattern.

### Answers

1. **Cylindrical** wavefronts (coaxial cylinders with the slit as axis).
2. I = 4I₀ cos²(φ/2) = 4I₀ cos²(π/4) = 4I₀ × ½ = **2I₀**.
3. v = c/n = 3 × 10⁸/1.5 = **2.0 × 10⁸ m s⁻¹**; λ′ = 500 nm/1.5 = **333 nm**; ν = c/λ = 3 × 10⁸/(500 × 10⁻⁹) = **6.0 × 10¹⁴ Hz** (unchanged in glass).
4. β = λD/d = (600 × 10⁻⁹ × 1.0)/(0.5 × 10⁻³) = **1.2 × 10⁻³ m = 1.2 mm**. Dark fringes are at (n + ½)β; the third dark fringe has n = 2, so x = 2.5 × 1.2 mm = **3.0 mm**.
5. The light from each lamp comes from many atoms emitting independently; its phase changes randomly in times of about 10⁻¹⁰ s. The phase difference between the two lamps therefore keeps changing, so the interference term averages to zero and the intensities just add (2I₀ everywhere). The lamps are **incoherent**, so no stationary fringes form.
6. (a) θ = λ/a = (500 × 10⁻⁹)/(0.2 × 10⁻³) = **2.5 × 10⁻³ rad**. (b) Linear width = 2λD/a = 2 × 2.5 × 10⁻³ × 2 = **1.0 × 10⁻² m = 1.0 cm**. If the slit is made narrower, λ/a increases, so the central maximum becomes **wider** (and dimmer, as less light passes).
7. After P₁: I₁ = 32/2 = **16 W m⁻²** (half of unpolarised light). After P₂: I₂ = I₁ cos²60° = 16 × ¼ = **4 W m⁻²**. If P₁ alone is rotated, the angle between the pass-axes changes, so I₂ = 16 cos²θ **changes** (from 16 W m⁻² at θ = 0 to zero at 90°); only I₁ stays 16 W m⁻², since rotating a single polaroid in unpolarised light has no effect.
8. Let plane wavefront AB meet mirror MN at angle i, with A touching first. In time τ, B reaches the mirror at C: BC = vτ. In the same time the wavelet from A spreads back into the same medium to radius AE = vτ. The tangent CE from C to this wavelet is the reflected wavefront. Right triangles ABC and AEC share hypotenuse AC and have BC = AE, so they are congruent (RHS). Hence the angle of AB with the mirror equals that of CE with the mirror, and since rays are normal to wavefronts, **angle of incidence = angle of reflection**. Both rays and the normal lie in one plane.
9. (a) Darkness means A and B are **crossed**: their pass-axes are at **90°**. (b) Let I₀ be the intensity after A. After C: I₀ cos²30°; after B (at 60° to C): I₀ cos²30° cos²60° = I₀ × ¾ × ¼ = **3I₀/16** (equivalently (I₀/4) sin²60°). (c) Output (I₀/4) sin²2θ is maximum at **θ = 45°**, giving **I₀/4**. (d) Polaroids can block or pass light depending on orientation only if the vibrations are perpendicular to the direction of travel and have a direction in that plane; longitudinal waves have no such transverse direction, so they cannot be polarised. Hence light is **transverse**.
10. A parallel beam falls on a slit of width a; each point of the slit is an in-phase secondary source. At θ = 0 all wavelets travel equal paths and arrive in phase: **central maximum**. At angle θ the edge-to-edge path difference is a sin θ ≈ aθ. When aθ = λ, split the slit into two halves; each point in one half pairs with a point a/2 away in the other half, with path difference λ/2, so they cancel: **zero intensity at θ = λ/a**; likewise splitting into 2n parts gives zeros at θ = nλ/a. When aθ = 3λ/2, divide the slit into thirds: two thirds cancel and one third survives, giving a **weaker maximum** near 3λ/(2a); similarly near 5λ/(2a) with one fifth surviving, and so on, each weaker than the last. Differences: (i) in the double-slit pattern all bright fringes have equal width β = λD/d, while in the single-slit pattern the central maximum (2λ/a) is twice as wide as the others; (ii) double-slit bright fringes have nearly equal intensity, while single-slit maxima fall off rapidly in intensity away from the centre. (Also: at θ = λ/d a double slit gives a maximum, while at θ = λ/a a single slit gives a minimum.)
