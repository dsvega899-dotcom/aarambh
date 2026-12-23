---
title: Electromagnetic Waves
chapter: 8
summary: Displacement current and the Ampere–Maxwell law, how accelerated charges make electromagnetic waves, their transverse nature and speed, and the electromagnetic spectrum from radio waves to gamma rays. NCERT Class 12 Physics, Chapter 8, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Physics Part I, Class 12, Chapter 8, current rationalised book), in book order:

- ✅ 8.1 Introduction · Maxwell's prediction, Hertz, J.C. Bose and Marconi
- ✅ 8.2 Displacement Current · the three-surface argument (Fig. 8.1), fields between the plates (Fig. 8.2), Ampere–Maxwell law · Box: Maxwell's equations in vacuum · Box: James Clerk Maxwell
- ✅ 8.3 Electromagnetic Waves
- ✅ 8.3.1 Sources of electromagnetic waves · Box: Heinrich Rudolf Hertz
- ✅ 8.3.2 Nature of electromagnetic waves · plane wave along z (Fig. 8.3), c = 1/√(μ₀ε₀), speed in a medium · Example 8.1 · Example 8.2
- ✅ 8.4 Electromagnetic Spectrum · spectrum chart · Table 8.1
- ✅ 8.4.1 Radio waves · 8.4.2 Microwaves · 8.4.3 Infrared waves · 8.4.4 Visible rays · 8.4.5 Ultraviolet rays · 8.4.6 X-rays · 8.4.7 Gamma rays
- ✅ Summary · Points to ponder
- ✅ All NCERT exercise questions solved (Exercises 8.1–8.10)

> **CBSE 2026-27:** This chapter is the whole of **Unit V (Electromagnetic Waves)**. Units V and VI (Optics) together carry **18 marks** out of the 70-mark theory paper (Units I+II 16; III+IV 17; V+VI 18; VII+VIII 12; IX 7). The syllabus for this chapter is: the basic idea of displacement current, electromagnetic waves and their characteristics, their transverse nature (qualitative idea only), and the electromagnetic spectrum (radio waves, microwaves, infrared, visible, ultraviolet, X-rays, gamma rays) with elementary facts about their uses. Expect 1-mark questions on the spectrum and uses, 2–3 mark questions on displacement current and wave properties, and short numericals using c = νλ and E₀ = cB₀.

## 8.1 Introduction

In the chapters on moving charges and electromagnetic induction you met two linked ideas:

- an **electric current produces a magnetic field** (Biot–Savart law, Ampere's circuital law), and
- a **magnetic field that changes with time produces an electric field** (Faraday's law: a changing magnetic flux induces an emf).

James Clerk Maxwell asked whether the reverse of the second statement is also true: **does an electric field that changes with time produce a magnetic field?** He showed that it must. While checking Ampere's circuital law in a situation where the current changes with time (a charging capacitor), he found that the law as it stood gave contradictory answers. To remove the contradiction he added a new term to the law, a current-like quantity produced by a changing electric field. He called it the **displacement current**.

With this extra term in place, Maxwell collected the laws of electricity and magnetism into one complete set, now called **Maxwell's equations**. Together with the **Lorentz force** formula (which tells how fields push on charges), they contain all the basic laws of electromagnetism.

The most striking result of Maxwell's equations is that they allow **electromagnetic waves**: travelling patterns of electric and magnetic fields that vary together in space and time. Maxwell calculated their speed from purely electrical and magnetic constants and got a value very close to the **speed of light, about 3 × 10⁸ m/s**, which had already been measured by optical methods. From this agreement he concluded that **light itself is an electromagnetic wave**. In this way, electricity, magnetism and optics became one subject.

The prediction was confirmed in the laboratory by **Heinrich Hertz** in the late 1880s, who produced and detected electromagnetic waves a few metres long. A few years later (about seven years after Hertz) **Jagadish Chandra Bose**, working in Calcutta, produced and observed much shorter electromagnetic waves, with wavelengths from about **25 mm down to 5 mm**. At about the same time **Guglielmo Marconi** in Italy sent electromagnetic waves over distances of many kilometres, starting the age of wireless communication.

This chapter covers: why the displacement current is needed, how electromagnetic waves are produced, what their main properties are, and the whole **electromagnetic spectrum**, from gamma rays to radio waves, with the main uses of each part. (The detailed mathematics of Maxwell's equations is beyond this course; the treatment here is descriptive.)

## 8.2 Displacement Current

### The problem with Ampere's law

Recall **Ampere's circuital law**: the line integral of the magnetic field around any closed loop equals μ₀ times the current passing through any surface bounded by that loop:

**∮ B · dl = μ₀ i**

The important words are "**any** surface bounded by the loop". For a steady current in a long wire, it does not matter which surface you pick: the same current crosses all of them. Maxwell tested the law where the current is **not steady**.

**Set-up (Fig. 8.1 of NCERT).** A parallel plate capacitor is being charged by a current i(t) that varies with time. Take a point P near the wire that feeds the left plate, outside the capacitor. Draw a circular loop of radius r through P, centred on the wire and in a plane perpendicular to it. By symmetry, the magnetic field B at every point of the loop has the same magnitude and points along the loop (tangential), so

∮ B · dl = B (2πr)

Now apply Ampere's law using three different surfaces, all bounded by this same loop:

1. **A flat disc (surface S₁).** The wire passes straight through it, so the current crossing it is i. Ampere's law gives B (2πr) = μ₀ i(t), so **B = μ₀ i / (2πr)**, which is not zero.
2. **A pot-shaped surface (surface S₂).** Keep the same rim (the loop) but stretch the surface into a bowl whose bottom lies in the gap between the capacitor plates, never touching either plate. No wire passes through this surface: charges arrive at the plate and stop there, so **no conduction current crosses the gap**. Ampere's law now gives B (2πr) = 0, so B = 0 at P.
3. **A "tiffin box" surface.** A cylinder-like surface with the loop as its rim and a flat lid between the plates. Again no conduction current crosses it, so again B = 0 at P.

The same field at the same point P cannot be both non-zero and zero. So **Ampere's law, as written, is incomplete when currents change with time.** Something must be missing on the right-hand side, something that is present in the gap between the plates.

![A capacitor being charged by current i(t). The circular loop through P bounds a flat surface S₁ pierced by the wire, and a pot-shaped surface S₂ whose bottom lies between the plates where there is no conduction current but a growing electric field E; the B arrow follows the right-hand rule for current flowing to the right](diagrams/c12-physics/ch08-displacement-current.svg)

### Finding the missing term

What is present between the plates? An **electric field**, and it is **changing**, because the charge on the plates is changing.

Let the plates have area A and let the charge on the plates at time t be Q (+Q on one plate, −Q on the other). The field between the plates is uniform and perpendicular to them:

E = σ/ε₀ = Q / (ε₀A)

Outside the plates (in the ideal capacitor) E is practically zero.

Now find the **electric flux Φ_E** through the pot-shaped surface S₂. The field lines cross only the flat bottom of the pot (area A, between the plates), and they cross it at right angles. So

Φ_E = E × A = (Q / (ε₀A)) × A = **Q / ε₀**

(You can also see this from Gauss's law: the flux linked with the charge Q on the plate is Q/ε₀.)

As the capacitor charges, Q changes, so the flux changes:

dΦ_E/dt = (1/ε₀) dQ/dt

But dQ/dt is exactly the current i flowing in the wire onto the plate. Therefore

**ε₀ (dΦ_E/dt) = i**

So the quantity ε₀ dΦ_E/dt, calculated for the surface between the plates, has the units of current and is **numerically equal to the conduction current** in the wire. If we add this term to the right-hand side of Ampere's law, then:

- for the flat surface S₁: conduction current = i, changing flux term = 0 (no E field there), total = i;
- for the pot surface S₂: conduction current = 0, changing flux term = ε₀ dΦ_E/dt = i, total = i.

Every surface now gives the **same total current i**, so every surface gives the same non-zero B at P. The contradiction is gone.

### The Ampere–Maxwell law

Maxwell named the new term the **displacement current**:

**i_d = ε₀ (dΦ_E/dt)**

The ordinary current carried by moving charges is now called the **conduction current**, i_c. The **total current** is

i = i_c + i_d = i_c + ε₀ (dΦ_E/dt)

and Ampere's law becomes the **Ampere–Maxwell law**:

**∮ B · dl = μ₀ i_c + μ₀ε₀ (dΦ_E/dt)**

Key points about the displacement current:

- It is **not** a flow of charges. It is the name given to the term ε₀ dΦ_E/dt, which acts as a **source of magnetic field** in exactly the same way as a conduction current does.
- It has the **same unit as current (ampere)**, because ε₀ (C² N⁻¹ m⁻²) × flux per second (N m² C⁻¹ s⁻¹) = C s⁻¹ = A.
- **Outside the capacitor plates** (in the wire): only conduction current, i_c = i and i_d = 0.
- **Inside the capacitor** (in the gap): only displacement current, i_c = 0 and i_d = i.
- In steady (dc) conditions, when nothing changes, the electric flux is constant, i_d = 0, and the law reduces to the old Ampere's law.

### Fields inside the capacitor (Fig. 8.2)

Inside the gap, at a point M, the electric field E points from the positive plate to the negative plate (perpendicular to the plates). The displacement current produces a magnetic field there too. The field lines of B are **circles around the axis**, lying in planes **parallel to the plates**, exactly like the field around a wire. If the loop through M has the same radius as the loop through P and encloses the whole plate area, the magnetic field at M (just inside the gap) has the **same value** as at P outside. NCERT notes that this can be, and has been, checked experimentally.

For a capacitor with circular plates of radius R and uniform field between them, a loop of radius r < R inside the gap encloses only the fraction r²/R² of the total flux, so it encloses displacement current i_d (r²/R²). Applying the Ampere–Maxwell law:

B (2πr) = μ₀ i (r²/R²), so **B = μ₀ i r / (2πR²)** for r < R, and B = μ₀ i/(2πr) for r ≥ R.

So B grows linearly from zero on the axis to its largest value at the plate edge, then falls off as 1/r outside, just as for a thick wire. (You will use this in Exercise 8.2.)

### Why the displacement current matters

1. **It makes the laws consistent.** Ampere's law now gives one answer whichever surface you choose.
2. **A changing electric field produces a magnetic field.** Even in a region with no conduction current at all, a time-varying electric field produces a magnetic field around it.
3. **Symmetry with Faraday's law.** Faraday's law says a changing magnetic flux produces an electric field; the Ampere–Maxwell law says a changing electric flux produces a magnetic field. The two laws now look like mirror images. (They are still not perfectly symmetric, because magnetic "charges" or monopoles have never been found, so there is no magnetic counterpart of conduction current.)
4. **It makes electromagnetic waves possible.** A changing E produces a changing B, which (by Faraday) produces a changing E, and so on. Each field keeps regenerating the other, and the disturbance travels through space as a wave. This is why the displacement current is the key to the whole chapter.

### Box: Maxwell's equations in vacuum

These four laws, together with the Lorentz force, summarise classical electromagnetism (Φ_B is magnetic flux, Φ_E electric flux, Q the enclosed charge, i_c the conduction current):

| Law | Equation | Physical meaning |
|---|---|---|
| 1. Gauss's law for electricity | ∮ E · dA = Q/ε₀ | Electric flux through a closed surface equals enclosed charge / ε₀ |
| 2. Gauss's law for magnetism | ∮ B · dA = 0 | Net magnetic flux through a closed surface is zero: no isolated magnetic poles |
| 3. Faraday's law | ∮ E · dl = −dΦ_B/dt | A changing magnetic flux produces an electric field (induced emf) |
| 4. Ampere–Maxwell law | ∮ B · dl = μ₀ i_c + μ₀ε₀ dΦ_E/dt | Conduction current and changing electric flux both produce magnetic field |

### Box: James Clerk Maxwell (1831–1879)

Maxwell was a Scottish physicist, born in Edinburgh, and one of the greatest physicists of the nineteenth century. In the kinetic theory of gases he worked out how the speeds of gas molecules are distributed at a given temperature (the Maxwell distribution). His most important work was to unify the laws of electricity and magnetism into a single set of equations, which predicted electromagnetic waves and showed that light is one of them. Interestingly, he did not accept that electricity is made of discrete particles, an idea that was accepted later with the discovery of the electron.

## 8.3 Electromagnetic Waves

### 8.3.1 Sources of electromagnetic waves

Which charges produce electromagnetic waves?

- A **charge at rest** produces only a static electric field. No wave.
- A **charge moving with constant velocity** (a steady current) produces a magnetic field that does not change with time. No wave.
- An **accelerated charge** produces electromagnetic waves. This is the basic rule: **accelerated charges radiate**.

The simplest example is a **charge oscillating to and fro** at some frequency ν (an oscillating charge is continually accelerating). It produces an electric field that oscillates in time. By the Ampere–Maxwell law this changing electric field produces a changing magnetic field; by Faraday's law the changing magnetic field produces a changing electric field; and so on. The oscillating E and B fields keep regenerating each other and **travel outward through space** as an electromagnetic wave.

Important facts about the source:

- The **frequency of the wave equals the frequency of oscillation of the charge**. A charge oscillating at ν emits waves of frequency ν.
- The **energy carried by the wave comes from the source**, that is, from whatever keeps the charge accelerating (for example, the circuit driving an antenna).
- An oscillating **electric dipole** (two equal and opposite charges whose separation or charge oscillates, like the current surging up and down a straight antenna) is a basic source of electromagnetic waves.

**Why the first experiments used radio waves and not light.** If light is an electromagnetic wave, why not test the theory by making light with an electric circuit? Because the frequencies are far too high. Yellow light has a frequency of about **6 × 10¹⁴ Hz**, while even modern electronic circuits can reach only about **10¹¹ Hz**. So the only practical test was to make waves of much lower frequency, in the radio region, with oscillating electric circuits.

**Hertz's experiment (1887).** Hertz used a spark-gap oscillator: a high voltage made sparks jump across a small gap between two metal balls (attached to metal plates), so that charge surged back and forth very rapidly across the gap. This oscillating charge radiated electromagnetic waves a few metres long. A separate loop of wire with its own small gap, placed some distance away, showed sparks when the waves reached it, which proved that energy had travelled through space as a wave. Hertz confirmed that these waves behaved as Maxwell predicted.

### Box: Heinrich Rudolf Hertz (1857–1894)

A German physicist, Hertz was the first person to broadcast and receive radio waves. He produced electromagnetic waves, sent them through space, and measured their wavelength and speed. He showed that, like light and heat radiation, they could be reflected and refracted, and that they vibrated in the same way, confirming that light is electromagnetic. He also discovered the **photoelectric effect** (studied in Chapter 11). The SI unit of frequency, the hertz, is named after him.

### 8.3.2 Nature of electromagnetic waves

Maxwell's equations show that in an electromagnetic wave travelling through free space:

- **E and B are perpendicular to each other**, and
- **both are perpendicular to the direction in which the wave travels.**

So electromagnetic waves are **transverse waves**. This fits what we saw for the capacitor: E between the plates is perpendicular to the plates, while the magnetic field produced by the displacement current runs in circles parallel to the plates, so E and B there are perpendicular too.

**A plane wave travelling along z (Fig. 8.3).** Consider a plane electromagnetic wave moving in the +z direction, with the electric field along x and the magnetic field along y. Both fields vary sinusoidally with z at any instant, and with t at any point:

**E_x = E₀ sin(kz − ωt)**

**B_y = B₀ sin(kz − ωt)**

Here:

- E₀ and B₀ are the **amplitudes** of the electric and magnetic fields;
- **k = 2π/λ** is the **propagation constant** (wave number), λ being the wavelength;
- **ω = 2πν** is the angular frequency.

Points to notice:

1. E and B **oscillate in phase**: both reach their maxima together and both are zero together.
2. The direction of travel is the direction of the vector **E × B**. With E along x and B along y, x̂ × ŷ = ẑ, so the wave moves along +z, as stated.
3. This wave is **linearly polarised**: E always stays along the x-axis (it oscillates in one fixed plane, the x–z plane).
4. The wave does **not need any material medium**. The fields themselves oscillate, so electromagnetic waves travel through vacuum, unlike sound waves.

![A plane electromagnetic wave moving along +z: the electric field (red) oscillates along x and the magnetic field (blue) along y, in phase, with E × B along the direction of travel; one wavelength λ is marked](diagrams/c12-physics/ch08-plane-wave.svg)

**Speed of the wave.** The pattern sin(kz − ωt) moves along z with speed ω/k. Maxwell's equations require

ω = ck, where **c = 1/√(μ₀ε₀)**

Since ω = 2πν and k = 2π/λ, ω/k = νλ, so the speed of the wave is

**c = νλ = ω/k**

Putting in the values of μ₀ (4π × 10⁻⁷ T m A⁻¹) and ε₀ (8.854 × 10⁻¹² C² N⁻¹ m⁻²) gives c ≈ 3.00 × 10⁸ m/s. This is the **speed of light in vacuum**, worked out from electricity and magnetism alone. This match is the reason we say light is an electromagnetic wave.

**Ratio of the field amplitudes.** Maxwell's equations also show that the amplitudes are linked through the speed:

**B₀ = E₀/c**, or **E₀/B₀ = c** (and at every instant E = cB)

Because c is huge, B in an electromagnetic wave is numerically very small compared with E (in SI units). For example, E₀ = 300 V/m goes with B₀ = 10⁻⁶ T.

**Speed in a material medium.** In a medium of permittivity ε and permeability μ, light travels with speed

**v = 1/√(με)**

So the speed of light depends on the electric and magnetic properties of the medium. In optics you will see that the **refractive index** of one medium with respect to another is the ratio of the speeds of light in them. Taking ε = ε_r ε₀ and μ = μ_r μ₀, the refractive index relative to vacuum is n = c/v = √(μ_r ε_r).

**The speed of light in vacuum is the same for all wavelengths.** Measurements of the speed of electromagnetic waves over a very wide range of wavelengths agree to within a few metres per second out of 3 × 10⁸ m/s. The constancy of c is so well established that it is now used to **define the standard of length** (the metre is defined from the distance light travels in vacuum in a fixed tiny time).

**Electromagnetic waves carry energy.** A wave can carry energy from one place to another without carrying matter. Sunlight carries energy from the Sun to the Earth, which is what keeps the Earth warm and drives life on it. Radio and TV signals carry energy from the transmitting antenna to your receiver. In a region where the fields are E and B, energy is stored in the electric field (energy density ½ε₀E², as you learnt for capacitors) and in the magnetic field (energy density B²/(2μ₀), as you learnt for inductors); as the wave travels, this stored energy travels with it.

#### Example 8.1

**Question (restated).** A plane electromagnetic wave of frequency 25 MHz travels through free space along the x-direction. At a certain point and instant, the electric field is E = 6.3 ĵ V/m. Find the magnetic field B at that point and instant.

**Solution.**

- Magnitude: B = E/c = 6.3 / (3 × 10⁸) = **2.1 × 10⁻⁸ T**.
- Direction: E is along y (ĵ) and the wave moves along x (î). The direction of travel must be along E × B. We need ĵ × (direction of B) = î. Since ĵ × k̂ = î, B must be along **+z**.

So **B = 2.1 × 10⁻⁸ k̂ T**.

(The frequency is not needed for this part; it would only be needed to find the wavelength, λ = c/ν = 3 × 10⁸ / 25 × 10⁶ = 12 m.)

#### Example 8.2

**Question (restated).** The magnetic field of a plane electromagnetic wave is B_y = 2 × 10⁻⁷ sin(0.5 × 10³ x + 1.5 × 10¹¹ t) T.
(a) Find the wavelength and frequency of the wave.
(b) Write an expression for its electric field.

**Solution.** Compare with B_y = B₀ sin(kx + ωt): B₀ = 2 × 10⁻⁷ T, k = 0.5 × 10³ m⁻¹ = 500 m⁻¹, ω = 1.5 × 10¹¹ rad/s.

(a) Wavelength: λ = 2π/k = 2π/500 = 1.257 × 10⁻² m ≈ **1.26 cm**.
Frequency: ν = ω/2π = 1.5 × 10¹¹ / (2π) = 2.39 × 10¹⁰ Hz ≈ **23.9 GHz**.
(Check: ω/k = 1.5 × 10¹¹ / 500 = 3 × 10⁸ m/s = c, as it must be for a wave in vacuum.)

(b) Amplitude of E: E₀ = cB₀ = 3 × 10⁸ × 2 × 10⁻⁷ = **60 V/m**.

Direction: the form (kx + ωt) means the wave travels along the **−x** direction. B is along y. E must be perpendicular to both x and y, so it is along z, and E × B must point along −x. Taking E along +z: k̂ × ĵ = −î. ✓

So **E_z = 60 sin(0.5 × 10³ x + 1.5 × 10¹¹ t) V/m**, i.e. E = 6 × 10¹ sin(0.5 × 10³ x + 1.5 × 10¹¹ t) k̂ V/m.

(The wavelength, about 1.26 cm, places this wave in the microwave region.)

## 8.4 Electromagnetic Spectrum

When Maxwell predicted electromagnetic waves, the only ones known were **visible light** and the radiations just beyond its two ends, **infrared** and **ultraviolet**, which had been detected only a little earlier. By the end of the nineteenth century, **X-rays** had been discovered, and soon afterwards **gamma rays**. Radio waves were made by Hertz and then put to use. We now know that all of these are electromagnetic waves. They travel at the same speed c in vacuum and **differ only in frequency (or wavelength)**.

Arranged in order of wavelength (or frequency), they form the **electromagnetic spectrum**. It covers an enormous range, from gamma rays of wavelength about 10⁻¹² m or less to radio waves of wavelength about 10⁶ m. The regions are named partly by how the waves are produced and detected, and **there are no sharp boundaries between them**: neighbouring regions overlap. For example, some X-rays and some ultraviolet rays have the same wavelength; the name depends on how they are produced.

![The electromagnetic spectrum on a logarithmic wavelength scale, from gamma rays below 10⁻³ nm through X-rays, ultraviolet, the narrow visible band (400–700 nm), infrared and microwaves to radio waves above 0.1 m; frequency and photon energy increase to the left](diagrams/c12-physics/ch08-em-spectrum.svg)

**Table 8.1: Different types of electromagnetic waves** (in decreasing order of wavelength)

| Type | Wavelength range | Produced by | Detected by |
|---|---|---|---|
| Radio | > 0.1 m | Rapid acceleration and deceleration of electrons in aerials (antennas) | Receiver's aerials |
| Microwave | 0.1 m to 1 mm | Klystron valve or magnetron valve | Point-contact diodes |
| Infrared | 1 mm to 700 nm | Vibration of atoms and molecules | Thermopiles, bolometer, infrared photographic film |
| Light (visible) | 700 nm to 400 nm | Electrons in atoms emitting light when they move from a higher to a lower energy level | The eye, photocells, photographic film |
| Ultraviolet | 400 nm to 1 nm | Inner-shell electrons in atoms moving from one energy level to a lower level | Photocells, photographic film |
| X-rays | 1 nm to 10⁻³ nm | X-ray tubes or inner-shell electrons | Photographic film, Geiger tubes, ionisation chamber |
| Gamma rays | < 10⁻³ nm | Radioactive decay of the nucleus | Photographic film, Geiger tubes, ionisation chamber |

**How to remember the order** (longest wavelength first): **R**adio – **M**icrowave – **I**nfrared – **V**isible – **U**ltraviolet – **X**-rays – **G**amma. Frequency and photon energy increase in the same order.

### 8.4.1 Radio waves

- **Produced by** the accelerated motion of charges in conducting wires (antennas), driven by oscillating circuits.
- **Frequency range:** roughly from **500 kHz to about 1000 MHz** (wavelength from hundreds of metres down to about 0.3 m and below).
- **Uses (communication):**
  - **AM (amplitude modulated) radio band:** 530 kHz to 1710 kHz.
  - **Short-wave bands:** higher frequencies, up to about 54 MHz, used for long-distance radio.
  - **Television (TV) waves:** 54 MHz to 890 MHz.
  - **FM (frequency modulated) radio band:** 88 MHz to 108 MHz.
  - **Cellular phones** use radio waves in the **UHF (ultra high frequency)** band to carry voice messages.

### 8.4.2 Microwaves

- Microwaves are **short-wavelength radio waves**, with frequencies in the **gigahertz (GHz)** range.
- **Produced by** special vacuum tubes called **klystrons**, **magnetrons**, and by **Gunn diodes**.
- **Uses:**
  - **Radar systems** in aircraft navigation. Their short wavelength lets them be sent as a narrow beam and reflected from objects such as aircraft, so position can be found.
  - **Speed guns** used by traffic police to measure the speed of fast balls (in cricket and tennis) and vehicles, also based on radar.
  - **Microwave ovens.** The frequency of the microwaves is chosen to match the **resonant frequency of water molecules**, so the waves transfer energy efficiently to the water in food. The water molecules gain kinetic energy, the temperature of the food rises, and the food is cooked. The container (glass, porcelain) has little water and is hardly heated by the microwaves directly.

### 8.4.3 Infrared waves

- **Produced by** hot bodies and by the vibration of atoms and molecules. Infrared lies just beyond the red end of the visible spectrum (lower frequency, longer wavelength than red light).
- Infrared waves are often called **heat waves**. The reason: water molecules (and many other molecules) in most materials readily absorb infrared. When they absorb it, their thermal motion increases, so the material heats up and its temperature rises.
- **Uses and effects:**
  - **Infrared lamps** in physical therapy (to warm tissues and relieve pain).
  - **Greenhouse effect:** the Earth's surface absorbs incoming sunlight and re-emits energy as infrared. Greenhouse gases such as carbon dioxide and water vapour trap this infrared radiation, which keeps the Earth's average temperature warm.
  - **Earth satellites** carry infrared detectors, used both for military purposes and to watch the growth of crops.
  - **Electronic devices** (for example, semiconductor light-emitting diodes) produce infrared; these are used in the **remote controls** of TVs, video recorders and hi-fi systems.

### 8.4.4 Visible rays

- The most familiar part of the spectrum, and the only part our eyes can detect.
- **Frequency:** about **4 × 10¹⁴ Hz to about 7 × 10¹⁴ Hz**; **wavelength:** about **700 nm to 400 nm** (red at the long-wavelength end, violet at the short end).
- Visible light that falls on or is emitted by objects gives us information about the world around us. Our eyes are sensitive to this range.
- Different animals are sensitive to different ranges. For example, **snakes can detect infrared waves**, and the visible range of many **insects extends well into the ultraviolet**.

### 8.4.5 Ultraviolet rays

- **Wavelength range:** from about **4 × 10⁻⁷ m (400 nm) down to 6 × 10⁻¹⁰ m (0.6 nm)**.
- **Produced by** special lamps and by very hot bodies. **The Sun is an important source.**
- **Effects:** ultraviolet light in large quantities is harmful to humans. Exposure produces more **melanin**, which tans the skin. UV is **absorbed by ordinary glass**, so you do not get tanned or sunburnt through a glass window.
- **Welders** wear special glass goggles or face masks with glass windows to protect their eyes from the large amount of UV produced by welding arcs.
- **The ozone layer:** most of the Sun's UV is absorbed by the **ozone layer** in the atmosphere at an altitude of about **40–50 km**. This layer protects us. **Depletion of the ozone layer by chlorofluorocarbons (CFCs)**, gases used earlier in refrigerators and sprays, is a serious international concern.
- **Uses:**
  - **LASIK** (Laser-Assisted in situ Keratomileusis) eye surgery. Because of its short wavelength, UV radiation can be focused into very narrow beams, which suits such high-precision work.
  - **UV lamps** are used to **kill germs in water purifiers**.

### 8.4.6 X-rays

- **Wavelength range:** from about **10⁻⁸ m (10 nm) down to 10⁻¹³ m (10⁻⁴ nm)**. This region lies beyond ultraviolet (and overlaps with it).
- **Produced by** bombarding a metal target with **high-energy electrons** (in an X-ray tube).
- **Uses:**
  - **Medical diagnosis:** X-rays pass easily through soft tissue but are absorbed more by bones, so they reveal fractures and other problems.
  - **Treatment of certain forms of cancer** (radiotherapy).
- **Caution:** X-rays damage or destroy living tissues and organisms, so unnecessary or over-exposure must be avoided.

### 8.4.7 Gamma rays

- They lie at the **upper frequency end** of the spectrum, with **wavelengths from about 10⁻¹⁰ m to less than 10⁻¹⁴ m**.
- **Produced in nuclear reactions** and **emitted by radioactive nuclei**.
- **Use:** in medicine, to **destroy cancer cells**.

### The spectrum at a glance: uses

| Region | Typical use |
|---|---|
| Radio waves | AM/FM radio, TV broadcast, cellular phones |
| Microwaves | Radar, speed guns, microwave ovens |
| Infrared | Physiotherapy lamps, remote controls, satellite crop monitoring, greenhouse effect |
| Visible | Vision, photography |
| Ultraviolet | LASIK eye surgery, killing germs in water purifiers |
| X-rays | Medical diagnosis, cancer treatment |
| Gamma rays | Destroying cancer cells, nuclear studies |

### Points to ponder (in your own words)

1. **All EM waves travel at the same speed c in vacuum.** So the basic difference between one kind of EM wave and another is its **wavelength (or frequency)**. This difference changes how the waves **interact with matter**: visible light is absorbed by the eye's pigments, infrared sets molecules vibrating, X-rays pass through flesh, and so on.
2. **The wavelength of radiation is often related to the size of the system that emits it.** Gamma rays, the shortest waves, come from tiny nuclei (about 10⁻¹⁴–10⁻¹⁵ m across). X-rays come from heavy atoms. Radio waves are produced by electrons in circuits and antennas, and a transmitting antenna radiates most efficiently at wavelengths roughly comparable to its own size.
3. **Why infrared is "heat".** Infrared can make whole atoms and molecules vibrate, which raises the internal energy and hence the **temperature** of the absorbing body. This is why infrared waves are called heat waves.
4. **Our eyes and the Sun.** The human eye is most sensitive to wavelengths near the middle of the Sun's emission spectrum (yellow-green). Our eyes evolved under sunlight, so they became most sensitive where the Sun's light is strongest.

## Summary

1. Maxwell found that Ampere's circuital law gives contradictory results when currents change with time (for example, while a capacitor charges). He removed the contradiction by adding a **displacement current**, i_d = ε₀ dΦ_E/dt, produced by a changing electric field. It is a source of magnetic field in just the same way as a conduction current. The corrected law is the **Ampere–Maxwell law**: ∮ B · dl = μ₀ i_c + μ₀ε₀ dΦ_E/dt.
2. **Accelerated charges produce electromagnetic waves.** A charge oscillating harmonically at frequency ν produces EM waves of the same frequency ν. An oscillating **electric dipole** is a basic source.
3. **Hertz in 1887** produced and detected EM waves a few metres long in the laboratory, confirming Maxwell's theory. Later J.C. Bose made millimetre waves and Marconi sent waves over long distances.
4. In an EM wave, **E and B oscillate sinusoidally, in phase, perpendicular to each other and to the direction of propagation** (transverse wave). For a wave along z: E_x = E₀ sin(kz − ωt), B_y = B₀ sin(kz − ωt), with k = 2π/λ and ω = 2πν. The amplitudes satisfy **E₀/B₀ = c**, and the wave travels along E × B.
5. The speed of EM waves in vacuum is **c = 1/√(μ₀ε₀) ≈ 3 × 10⁸ m/s**, the same as the measured speed of light, so light is an EM wave. In a medium, v = 1/√(με). Also c = νλ = ω/k. EM waves carry energy and need no medium.
6. The **electromagnetic spectrum** extends from gamma rays (wavelength about 10⁻¹² m and below) to radio waves (about 10⁶ m): gamma rays, X-rays, ultraviolet, visible light, infrared, microwaves and radio waves, in order of increasing wavelength. The regions have no sharp boundaries; they differ in how they are produced, detected and used.

## Key formulas

| Quantity | Formula | Notes |
|---|---|---|
| Displacement current | i_d = ε₀ dΦ_E/dt | Unit: ampere |
| For a parallel plate capacitor | i_d = ε₀A dE/dt = C dV/dt = dQ/dt | Equals the conduction current in the leads |
| Ampere–Maxwell law | ∮ B · dl = μ₀ (i_c + ε₀ dΦ_E/dt) | Reduces to Ampere's law in steady conditions |
| B inside circular-plate capacitor (r < R) | B = μ₀ i_d r / (2πR²) | Outside (r ≥ R): B = μ₀ i_d /(2πr) |
| Plane wave along z | E_x = E₀ sin(kz − ωt), B_y = B₀ sin(kz − ωt) | E, B in phase |
| Wave number, angular frequency | k = 2π/λ, ω = 2πν | |
| Speed in vacuum | c = 1/√(μ₀ε₀) = ω/k = νλ ≈ 3 × 10⁸ m/s | Same for all wavelengths |
| Field amplitude ratio | E₀ = cB₀ (also E = cB at each instant) | |
| Speed in a medium | v = 1/√(με) | n = c/v = √(μ_r ε_r) |
| Direction of travel | along E × B | |
| Energy densities | u_E = ½ε₀E², u_B = B²/(2μ₀) | Equal in an EM wave |
| Photon energy (used in Ex. 8.9) | E = hν = hc/λ | hc ≈ 1.24 × 10⁻⁶ eV m |

## Common mistakes

- **Thinking displacement current is a flow of charge.** No charge crosses the gap of a capacitor. Displacement current is the term ε₀ dΦ_E/dt; it is called a current only because it produces a magnetic field and has the unit ampere.
- **Saying there is no magnetic field between the plates of a charging capacitor.** There is one, produced by the displacement current. It is zero only in steady (dc, fully charged) conditions.
- **Forgetting that the displacement current exists only while E changes.** For a capacitor connected to a steady battery, once charged, i_c = i_d = 0.
- **Getting the direction of B wrong.** Use "E × B points along the direction of travel". For a wave written as sin(kx + ωt) the travel is along −x, not +x.
- **Writing B₀ = cE₀.** It is the other way: E₀ = cB₀, so B₀ is much smaller in number.
- **Treating EM waves as longitudinal.** They are transverse: both E and B are perpendicular to the direction of travel.
- **Thinking different EM waves travel at different speeds in vacuum.** All travel at c; they differ only in frequency and wavelength. (In a material medium the speed can depend on wavelength, which causes dispersion.)
- **Saying a charge moving with constant velocity radiates.** Only accelerated charges radiate EM waves.
- **Mixing up the order of the spectrum.** Remember: increasing wavelength is gamma → X → UV → visible → IR → microwave → radio; frequency and photon energy go the opposite way.
- **Unit slips:** 1 nm = 10⁻⁹ m, 1 Å = 10⁻¹⁰ m, 1 MHz = 10⁶ Hz, 1 GHz = 10⁹ Hz. Convert before using c = νλ.

## NCERT exercise solutions

**8.1** A parallel plate capacitor has circular plates of radius 12 cm, separated by 5.0 cm (Fig. 8.5 of NCERT). It is being charged by an external source that supplies a constant current of 0.15 A.
(a) Find the capacitance and the rate at which the potential difference between the plates is changing.
(b) Find the displacement current across the plates.
(c) Is Kirchhoff's first rule (junction rule) valid at each plate of the capacitor? Explain.

*Solution.* Given R = 12 cm = 0.12 m, d = 5.0 cm = 0.05 m, i = 0.15 A, ε₀ = 8.85 × 10⁻¹² C² N⁻¹ m⁻².

(a) Plate area A = πR² = 3.1416 × (0.12)² = 4.524 × 10⁻² m².

C = ε₀A/d = (8.85 × 10⁻¹² × 4.524 × 10⁻²) / 0.05 = **8.01 × 10⁻¹² F ≈ 8.0 pF**.

Since Q = CV, dQ/dt = C dV/dt, and dQ/dt = i:

dV/dt = i/C = 0.15 / (8.01 × 10⁻¹²) = **1.87 × 10¹⁰ V s⁻¹**.

(Some answer keys print C = 80.1 pF and dV/dt = 1.87 × 10⁹ V s⁻¹. Working with the given data, C comes to 8.0 pF; the two printed numbers are consistent with each other but both are off by a factor of 10.)

(b) The displacement current between the plates equals the rate of change of charge on the plates, which equals the conduction current:

i_d = ε₀ dΦ_E/dt = ε₀ A dE/dt = ε₀A (1/(ε₀A)) dQ/dt = dQ/dt = **0.15 A**.

(c) **Yes**, Kirchhoff's first rule holds at each plate, **provided "current" means the sum of conduction and displacement currents**. At the left plate, 0.15 A of conduction current flows in from the wire, and 0.15 A of displacement current "flows out" into the gap; at the right plate, 0.15 A of displacement current arrives from the gap and 0.15 A of conduction current leaves through the wire. The total current is continuous everywhere. If only conduction current were counted, current would appear to stop at the plate and the rule would fail.

**8.2** A parallel plate capacitor (Fig. 8.6 of NCERT) made of circular plates of radius R = 6.0 cm has capacitance C = 100 pF. It is connected to a 230 V ac supply of angular frequency 300 rad s⁻¹.
(a) What is the rms value of the conduction current?
(b) Is the conduction current equal to the displacement current?
(c) Find the amplitude of B at a point 3.0 cm from the axis between the plates.

*Solution.* Given R = 0.06 m, C = 100 × 10⁻¹² F = 10⁻¹⁰ F, V_rms = 230 V, ω = 300 rad/s, r = 0.03 m.

(a) Capacitive reactance X_C = 1/(ωC) = 1/(300 × 10⁻¹⁰) = 3.33 × 10⁷ Ω.

I_rms = V_rms/X_C = V_rms ωC = 230 × 300 × 10⁻¹⁰ = **6.9 × 10⁻⁶ A = 6.9 μA**.

(b) **Yes.** Between the plates the displacement current is ε₀ dΦ_E/dt = C dV/dt = dQ/dt, which is exactly the conduction current in the leads at every instant (we proved this in 8.2). So i_d = i_c, and its rms value is also 6.9 μA.

(c) Inside the gap, a circle of radius r < R encloses displacement current i_d (r²/R²). By the Ampere–Maxwell law:

B (2πr) = μ₀ i_d r²/R², so B = μ₀ r i_d / (2πR²).

The amplitude of B corresponds to the peak current i₀ = √2 × I_rms = 1.414 × 6.9 × 10⁻⁶ = 9.76 × 10⁻⁶ A.

B₀ = (4π × 10⁻⁷ × 0.03 × 9.76 × 10⁻⁶) / (2π × (0.06)²)
= (2 × 10⁻⁷ × 0.03 × 9.76 × 10⁻⁶) / 0.0036
= **1.63 × 10⁻¹¹ T**.

(The rms value would be 1.15 × 10⁻¹¹ T. The field is tiny, which is why it is hard to detect directly.)

**8.3** What physical quantity is the same for X-rays of wavelength 10⁻¹⁰ m, red light of wavelength 6800 Å and radio waves of wavelength 500 m?

*Solution.* All three are electromagnetic waves, so in vacuum they all travel with the **same speed, c = 3 × 10⁸ m/s**. Their wavelengths and frequencies are different (ν = c/λ: 3 × 10¹⁸ Hz, 4.4 × 10¹⁴ Hz and 6 × 10⁵ Hz respectively), but **the speed in vacuum is the same**.

**8.4** A plane electromagnetic wave travels in vacuum along the z-direction. What can you say about the directions of its electric and magnetic field vectors? If the frequency of the wave is 30 MHz, what is its wavelength?

*Solution.* An EM wave is transverse, so **E and B both lie in the x–y plane** (perpendicular to z) and are **perpendicular to each other**, with E × B along +z. For example, E along x and B along y.

λ = c/ν = (3 × 10⁸) / (30 × 10⁶) = **10 m**.

**8.5** A radio can tune in to any station in the 7.5 MHz to 12 MHz band. What is the corresponding wavelength band?

*Solution.* λ = c/ν.

- At 7.5 MHz: λ = 3 × 10⁸ / 7.5 × 10⁶ = 40 m.
- At 12 MHz: λ = 3 × 10⁸ / 12 × 10⁶ = 25 m.

The wavelength band is **25 m to 40 m** (higher frequency gives the shorter wavelength).

**8.6** A charged particle oscillates about its mean equilibrium position with a frequency of 10⁹ Hz. What is the frequency of the electromagnetic waves produced by the oscillator?

*Solution.* An oscillating charge radiates EM waves at the frequency of its own oscillation. So the frequency of the waves is **10⁹ Hz** (1 GHz; wavelength 0.3 m, at the boundary of radio and microwave).

**8.7** The amplitude of the magnetic field part of a harmonic electromagnetic wave in vacuum is B₀ = 510 nT. What is the amplitude of the electric field part of the wave?

*Solution.* E₀ = cB₀ = 3 × 10⁸ × 510 × 10⁻⁹ = **153 N/C** (153 V/m).

**8.8** Suppose the electric field amplitude of an electromagnetic wave is E₀ = 120 N/C and its frequency is ν = 50.0 MHz.
(a) Determine B₀, ω, k and λ.
(b) Find expressions for E and B.

*Solution.*

(a)
- B₀ = E₀/c = 120 / (3 × 10⁸) = **4.0 × 10⁻⁷ T = 400 nT**.
- ω = 2πν = 2 × 3.1416 × 50 × 10⁶ = **3.14 × 10⁸ rad/s**.
- k = ω/c = 3.14 × 10⁸ / 3 × 10⁸ = **1.05 rad/m**.
- λ = c/ν = 3 × 10⁸ / 50 × 10⁶ = **6.0 m** (check: 2π/k = 6.28/1.047 = 6.0 m ✓).

(b) Choose the wave to travel along +x with E along y; then B must be along z (since ĵ × k̂ = î):

**E = 120 sin(1.05 x − 3.14 × 10⁸ t) ĵ N/C**

**B = 4.0 × 10⁻⁷ sin(1.05 x − 3.14 × 10⁸ t) k̂ T**

(Any other choice of mutually perpendicular axes, with E × B along the direction of travel, is equally correct.)

**8.9** The terminology of different parts of the electromagnetic spectrum is given in the text. Use the formula E = hν (for the energy of a quantum, or photon, of radiation) and obtain the photon energy in eV for the different parts of the spectrum. How are the different scales of photon energies that you obtain related to the sources of electromagnetic radiation?

*Solution.* Photon energy E = hν = hc/λ. In eV:

E (eV) = hc/(λe) = (6.63 × 10⁻³⁴ × 3 × 10⁸) / (1.6 × 10⁻¹⁹ × λ) = **1.24 × 10⁻⁶ / λ (λ in metres)**.

So a photon of wavelength 1 m has energy 1.24 × 10⁻⁶ eV, and every time λ falls by a factor of 10, E rises by a factor of 10. Using the wavelength ranges of Table 8.1:

| Region | Wavelength range | Photon energy |
|---|---|---|
| Radio | > 0.1 m | < 1.24 × 10⁻⁵ eV (about 10⁻⁶ eV at 1 m) |
| Microwave | 0.1 m to 1 mm | 1.24 × 10⁻⁵ eV to 1.24 × 10⁻³ eV |
| Infrared | 1 mm to 700 nm | 1.24 × 10⁻³ eV to 1.78 eV |
| Visible | 700 nm to 400 nm | 1.78 eV to 3.11 eV |
| Ultraviolet | 400 nm to 1 nm | 3.11 eV to 1.24 × 10³ eV (1.24 keV) |
| X-rays | 1 nm to 10⁻³ nm | 1.24 keV to 1.24 × 10⁶ eV (1.24 MeV) |
| Gamma rays | < 10⁻³ nm | > 1.24 MeV |

**Link with the sources.** The energy of the photons a source emits tells us the **spacing of the energy levels** in that source:

- **Radio waves and microwaves** (about 10⁻⁶–10⁻³ eV): emitted by electrons accelerated in circuits and antennas, and by very closely spaced levels such as molecular rotation levels.
- **Infrared** (about 10⁻³ eV to 1.7 eV): energy steps of **vibrating atoms and molecules**.
- **Visible and ultraviolet** (a few eV to hundreds of eV): energy jumps of the **outer electrons in atoms**.
- **X-rays** (keV): jumps of **inner-shell electrons in heavy atoms**, or high-energy electrons stopped by a target.
- **Gamma rays** (MeV): energy levels inside the **nucleus**.

So the larger the energy spacing in the emitting system, the higher the photon energy (and the shorter the wavelength) of the radiation.

**8.10** In a plane electromagnetic wave, the electric field oscillates sinusoidally at a frequency of 2.0 × 10¹⁰ Hz with an amplitude of 48 V m⁻¹.
(a) What is the wavelength of the wave?
(b) What is the amplitude of the oscillating magnetic field?
(c) Show that the average energy density of the E field equals the average energy density of the B field. [c = 3 × 10⁸ m s⁻¹]

*Solution.*

(a) λ = c/ν = 3 × 10⁸ / 2.0 × 10¹⁰ = **1.5 × 10⁻² m = 1.5 cm** (microwave region).

(b) B₀ = E₀/c = 48 / (3 × 10⁸) = **1.6 × 10⁻⁷ T**.

(c) Energy density in the electric field: u_E = ½ε₀E². Energy density in the magnetic field: u_B = B²/(2μ₀).

At any instant in the wave, B = E/c, so

u_B = B²/(2μ₀) = E²/(2μ₀c²).

But c² = 1/(μ₀ε₀), so 1/(μ₀c²) = ε₀. Therefore

u_B = ½ε₀E² = u_E.

The two energy densities are equal **at every instant**, so their **averages are also equal**. Since E = E₀ sin(kz − ωt) and the average of sin² over a cycle is ½:

average u_E = ¼ε₀E₀² and average u_B = B₀²/(4μ₀) = ¼ε₀E₀².

**Numerical check:** ¼ε₀E₀² = ¼ × 8.85 × 10⁻¹² × (48)² = 5.1 × 10⁻⁹ J m⁻³, and B₀²/(4μ₀) = (1.6 × 10⁻⁷)² / (4 × 4π × 10⁻⁷) = 5.1 × 10⁻⁹ J m⁻³. **Equal**, as shown. So in an EM wave the energy is shared equally between the electric and magnetic fields.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** Show that the displacement current between the plates of a charging parallel plate capacitor is equal to the conduction current in the connecting wires. Why is this needed for Ampere's law?

::: solve
Step: Let the plate area be A and the charge be Q. The field in the gap is E = Q/(ε₀A), perpendicular to the plates.
Step: Electric flux through the gap: Φ_E = EA = Q/ε₀.
Step: Displacement current: i_d = ε₀ dΦ_E/dt = ε₀ × (1/ε₀) dQ/dt = dQ/dt.
Step: dQ/dt is the rate at which charge arrives on the plate through the wire, which is the conduction current i_c. So i_d = i_c.
Answer: Between the plates the field is E = Q/(ε₀A), so the electric flux through the gap is Φ_E = Q/ε₀. The displacement current is i_d = ε₀ dΦ_E/dt = dQ/dt, and dQ/dt is exactly the conduction current bringing charge to the plate. Hence i_d = i_c. This equality is essential because Ampere's law must give the same magnetic field whichever surface is drawn on a given loop. A surface pierced by the wire carries i_c, while a surface passing through the gap carries only i_d. Because the two are equal, the total current, and so the magnetic field, is the same for every surface.
:::

**Q2.** Hertz could not test Maxwell's theory with visible light, and modern antennas for mobile phones are only a few centimetres long while AM radio masts are tens of metres tall. Explain both facts using the frequencies and wavelengths involved.

::: solve
Step: Yellow light has ν ≈ 6 × 10¹⁴ Hz; electronic circuits can oscillate only up to about 10¹¹ Hz, so circuits cannot make light.
Step: An oscillating charge radiates at its own frequency, so Hertz had to work with frequencies a circuit could reach: radio waves a few metres long.
Step: An antenna radiates best at wavelengths comparable to its own size.
Step: AM at about 1 MHz has λ = 300 m; a mobile phone at about 1 GHz has λ = 0.3 m. So AM masts are large and phone antennas small.
Answer: An oscillating charge radiates waves of its own frequency. Visible light has a frequency near 6 × 10¹⁴ Hz, far above the roughly 10¹¹ Hz that electrical circuits can reach, so no circuit can drive charges fast enough to emit light. Hertz therefore produced and detected waves of radio frequency, a few metres long. Antenna size follows from the fact that a transmitting antenna works most efficiently at wavelengths comparable to its length. AM radio near 1 MHz has λ ≈ 300 m, so it needs tall masts, while mobile phones near 1 GHz have λ ≈ 30 cm, so a short antenna is enough.
:::

### Long answer question (5 marks)

**Q3.** Explain how Maxwell discovered the inconsistency in Ampere's circuital law and how he removed it. Write the Ampere–Maxwell law. Then explain how a changing electric field leads to electromagnetic waves, and state the main properties of these waves, including their speed.

::: solve
Step: Apply ∮B·dl = μ₀i to a loop around the wire feeding a charging capacitor. A flat surface gives B ≠ 0; a pot-shaped surface through the gap gives B = 0. Contradiction.
Step: In the gap there is a changing field E = Q/(ε₀A), so Φ_E = Q/ε₀ and ε₀ dΦ_E/dt = dQ/dt = i.
Step: Define displacement current i_d = ε₀ dΦ_E/dt. Law: ∮B·dl = μ₀i_c + μ₀ε₀ dΦ_E/dt. Every surface now gives the same B.
Step: Changing E produces changing B (Ampere–Maxwell); changing B produces changing E (Faraday). The fields sustain each other and travel as a wave; accelerated charges are the source.
Step: Properties: transverse; E ⊥ B ⊥ direction of travel; in phase; E₀ = cB₀; c = 1/√(μ₀ε₀) ≈ 3 × 10⁸ m/s; need no medium; carry energy.
Answer: Ampere's law states that ∮B·dl equals μ₀ times the current through any surface bounded by the loop. Maxwell applied it to a loop around the wire that charges a capacitor. A flat surface crossed by the wire gives a non-zero field, but a pot-shaped surface whose bottom lies between the plates is crossed by no conduction current and gives zero. The same field cannot have two values, so the law was incomplete for time-varying currents.
Answer: Between the plates the field is E = Q/(ε₀A), so the electric flux is Φ_E = Q/ε₀ and ε₀ dΦ_E/dt = dQ/dt, which equals the current in the wire. Maxwell called ε₀ dΦ_E/dt the displacement current and added it to the conduction current, giving the Ampere–Maxwell law: ∮B·dl = μ₀i_c + μ₀ε₀ dΦ_E/dt. Now every surface gives the same total current and the same magnetic field, and a changing electric field becomes a source of magnetic field.
Answer: This term, together with Faraday's law, makes waves possible. An accelerated charge sets up a changing electric field, which produces a changing magnetic field, which in turn produces a changing electric field, so the disturbance travels outward. In such a wave E and B oscillate in phase, at right angles to each other and to the direction of travel, so the wave is transverse and moves along E × B. Their amplitudes obey E₀ = cB₀. The speed is c = 1/√(μ₀ε₀) ≈ 3 × 10⁸ m/s, equal to the measured speed of light, so light is an electromagnetic wave. The waves need no medium and carry energy.
:::

## Practice questions

1. **(1 mark)** Name the part of the electromagnetic spectrum used in LASIK eye surgery.
2. **(1 mark)** An electromagnetic wave has a wavelength of 3 mm in vacuum. Find its frequency and name the region it belongs to.
3. **(2 marks)** The magnetic field amplitude of a plane EM wave in vacuum is 4 × 10⁻⁸ T. Find the amplitude of its electric field. If the electric field is along +x and the wave travels along +z, along which axis is B?
4. **(2 marks)** Give two reasons why microwaves, and not long radio waves, are used in aircraft radar.
5. **(3 marks)** The potential difference across a 2 μF capacitor is increasing at the rate of 5 × 10³ V/s. Find the displacement current between its plates. What is the conduction current in the connecting wires at that instant? Give a reason.
6. **(3 marks)** Light of frequency 5 × 10¹⁴ Hz enters a non-magnetic medium of relative permittivity 4. Find (a) its speed in the medium, (b) the refractive index of the medium, (c) its wavelength in the medium and in vacuum.
7. **(3 marks)** Arrange the following in increasing order of frequency and give one use of each: microwaves, X-rays, infrared, gamma rays, radio waves.
8. **(5 marks)** A parallel plate capacitor with circular plates of radius 5 cm is being charged by a current of 2 A. Using the Ampere–Maxwell law, derive an expression for the magnetic field inside the gap at a distance r from the axis (r < R). Calculate B at r = 2 cm and at r = 10 cm from the axis. Sketch how B varies with r.
9. **(4 marks, case-based)** A household microwave oven works at 2.45 GHz. Food placed inside on a porcelain plate gets hot within a minute, but the plate stays almost cool. (a) Find the wavelength of the microwaves. (b) Why does the food heat up? (c) Why does the dry porcelain plate stay comparatively cool? (d) Name one device that produces microwaves.
10. **(3 marks)** The electric field of an EM wave in vacuum is E_x = 30 sin(2 × 10⁷ z − 6 × 10¹⁵ t) V/m (z in m, t in s). Find (a) the speed and direction of travel, (b) the wavelength and frequency, (c) the amplitude and direction of the magnetic field. To which part of the spectrum does it belong?

### Answers

1. **Ultraviolet** rays (narrow, precisely focused UV laser beams).
2. ν = c/λ = 3 × 10⁸ / (3 × 10⁻³) = **10¹¹ Hz (100 GHz)**. It lies in the **microwave** region (0.1 m to 1 mm).
3. E₀ = cB₀ = 3 × 10⁸ × 4 × 10⁻⁸ = **12 V/m**. The direction of travel is along E × B. With E along x̂ we need x̂ × (direction of B) = ẑ, and x̂ × ŷ = ẑ, so **B is along +y**.
4. (i) Their short wavelength (centimetres) lets them be sent as a **narrow, directed beam**, so the direction of the target can be found accurately. (ii) Short waves are **reflected well by objects the size of aircraft**, whereas long radio waves (hundreds of metres) would bend round such objects. (They also pass through the atmosphere easily.)
5. i_d = ε₀ dΦ_E/dt = C dV/dt = 2 × 10⁻⁶ × 5 × 10³ = **1 × 10⁻² A = 10 mA**. The conduction current in the wires is also **10 mA**, because the displacement current in the gap always equals the rate of change of charge on the plates, dQ/dt = C dV/dt, which is the conduction current. Total current is continuous around the circuit.
6. Non-magnetic means μ_r = 1. (a) v = c/√(μ_r ε_r) = 3 × 10⁸/√4 = **1.5 × 10⁸ m/s**. (b) n = c/v = **2**. (c) Frequency does not change on entering a medium. In vacuum: λ₀ = c/ν = 3 × 10⁸/5 × 10¹⁴ = **6 × 10⁻⁷ m = 600 nm**. In the medium: λ = v/ν = 1.5 × 10⁸/5 × 10¹⁴ = **3 × 10⁻⁷ m = 300 nm** (= λ₀/n).
7. Increasing frequency: **radio waves < microwaves < infrared < X-rays < gamma rays**. Uses: radio waves, AM/FM broadcasting and mobile phones; microwaves, radar and microwave ovens; infrared, TV remote controls and physiotherapy lamps; X-rays, detecting bone fractures; gamma rays, destroying cancer cells.
8. Inside the gap the field is uniform, so a circle of radius r < R encloses the fraction r²/R² of the electric flux and therefore a displacement current i (r²/R²). By symmetry B is tangential and constant in magnitude on the circle, so ∮B·dl = B(2πr) = μ₀ i r²/R², giving **B = μ₀ i r /(2πR²)**. At r = 2 cm: B = (4π × 10⁻⁷ × 2 × 0.02)/(2π × 0.05²) = (2 × 10⁻⁷ × 2 × 0.02)/0.0025 = **3.2 × 10⁻⁶ T**. At r = 10 cm (> R) the circle encloses the whole displacement current, so B = μ₀ i /(2πr) = 2 × 10⁻⁷ × 2/0.10 = **4.0 × 10⁻⁶ T**. Graph: B rises linearly from 0 on the axis to a maximum μ₀i/(2πR) = 8.0 × 10⁻⁶ T at r = R, then falls as 1/r outside.
9. (a) λ = c/ν = 3 × 10⁸/2.45 × 10⁹ = **0.122 m ≈ 12.2 cm**. (b) The microwave frequency is chosen to match a resonant frequency of **water molecules**, which absorb the energy efficiently; their kinetic energy, and hence the temperature of the food, rises. (c) Dry porcelain contains almost no water, so it absorbs very little microwave energy; it warms only slightly by contact with the hot food. (d) A **magnetron** (also klystron or Gunn diode).
10. Compare with E₀ sin(kz − ωt): k = 2 × 10⁷ m⁻¹, ω = 6 × 10¹⁵ rad/s. (a) Speed = ω/k = 6 × 10¹⁵/2 × 10⁷ = **3 × 10⁸ m/s**, along **+z** (form kz − ωt). (b) λ = 2π/k = 6.283/2 × 10⁷ = **3.14 × 10⁻⁷ m ≈ 314 nm**; ν = ω/2π = 6 × 10¹⁵/6.283 = **9.55 × 10¹⁴ Hz**. (c) B₀ = E₀/c = 30/3 × 10⁸ = **1 × 10⁻⁷ T**, along **y** (so that E × B = x̂ × ŷ = ẑ): B_y = 1 × 10⁻⁷ sin(2 × 10⁷ z − 6 × 10¹⁵ t) T. A wavelength of 314 nm lies in the **ultraviolet** region.
