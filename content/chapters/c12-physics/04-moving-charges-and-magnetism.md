---
title: Moving Charges and Magnetism
chapter: 4
summary: Lorentz force, motion of charges in a magnetic field, Biot–Savart law, field of a circular loop, Ampère's circuital law, solenoid, force between parallel currents and the ampere, torque on a current loop, magnetic dipole and the moving coil galvanometer. NCERT Class 12 Physics, Chapter 4, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Physics Part I, Class 12, Chapter 4, current rationalised book), in book order:

- ✅ 4.1 Introduction · Oersted's discovery · conventions for fields into and out of the page
- ✅ 4.2 Magnetic Force · 4.2.1 Sources and fields · 4.2.2 Magnetic field, Lorentz force · 4.2.3 Magnetic force on a current-carrying conductor · Example 4.1 · Example 4.2
- ✅ 4.3 Motion in a Magnetic Field · circular and helical paths, pitch · Example 4.3
- ✅ 4.4 Magnetic Field due to a Current Element, Biot–Savart Law · comparison with Coulomb's law · Example 4.5 (the current book has no Example 4.4)
- ✅ 4.5 Magnetic Field on the Axis of a Circular Current Loop · field at the centre · right-hand thumb rule · Example 4.6 · Example 4.7
- ✅ 4.6 Ampère's Circuital Law · field of a long straight wire · Example 4.8
- ✅ 4.7 The Solenoid · B = μ₀nI · Example 4.9
- ✅ 4.8 Force between Two Parallel Currents, the Ampere · definition of the ampere · Example 4.10
- ✅ 4.9 Torque on Current Loop, Magnetic Dipole · 4.9.1 Torque on a rectangular current loop in a uniform magnetic field · 4.9.2 Circular current loop as a magnetic dipole · Example 4.11 · Example 4.12
- ✅ 4.10 The Moving Coil Galvanometer · current and voltage sensitivity · conversion to ammeter and voltmeter · Example 4.13
- ✅ Summary · table of physical quantities · Points to ponder
- ✅ All NCERT exercise questions solved (Exercises 4.1–4.13)

> **CBSE 2026-27:** This chapter is in **Unit III, Magnetic Effects of Current and Magnetism** (Chapters 4 and 5). Units III and IV together carry **17 marks** out of a theory total of 70 (Units I+II 16; III+IV 17; V+VI 18; VII+VIII 12; IX 7). The syllabus for this chapter covers: the idea of a magnetic field and Oersted's experiment; the Biot–Savart law and its use for a circular loop; Ampère's law and its use for an infinitely long straight wire; the straight solenoid (only a qualitative treatment is listed, though NCERT also derives B = μ₀nI and uses it in the exercises); force on a moving charge in uniform magnetic and electric fields; force on a current-carrying conductor in a uniform field; force between two parallel currents and the definition of the ampere; torque on a current loop in a uniform field; a current loop as a magnetic dipole and its dipole moment; and the moving coil galvanometer, its current sensitivity and its conversion into an ammeter and a voltmeter. The velocity selector, cyclotron and toroid were removed in rationalisation and are not examined.

## 4.1 Introduction

Electricity and magnetism were studied as two separate subjects for a long time. The link between them was found in **1820** by the Danish physicist **Hans Christian Oersted**. During a lecture demonstration he noticed that a magnetic compass needle placed near a wire swung away from its north–south direction whenever a current was switched on in the wire.

Careful study of this effect shows:

- The deflection grows with the current and falls off as the needle is moved away from the wire.
- If tiny compass needles (or iron filings) are placed all round a long straight current-carrying wire, they line up along **concentric circles** centred on the wire. So the magnetic field of a straight current is made of circles around it.
- Reversing the current reverses the direction in which the needles point.

So **a moving charge (a current) produces a magnetic field.** This started a burst of work. In **1864** James Clerk Maxwell joined the laws of electricity and magnetism into one set of equations and realised that light itself is an electromagnetic wave. Hertz later produced and detected radio waves, and by the end of the nineteenth century J. C. Bose and G. Marconi had generated them too. Modern technology, from motors to radio, rests on this unification.

In this chapter we study two linked questions: (i) what force does a magnetic field exert on a moving charge or a current, and (ii) how do currents produce magnetic fields? At the end we use these ideas in the moving coil galvanometer.

**Drawing convention.** Many figures need fields or currents that are perpendicular to the page:

| Symbol | Meaning |
|---|---|
| ⊙ (dot, like the tip of an arrow coming at you) | field or current coming **out of** the page |
| ⊗ (cross, like the tail feathers of an arrow going away) | field or current going **into** the page |

## 4.2 Magnetic Force

### 4.2.1 Sources and fields

Recall the idea of an electric field: a charge Q sets up a field **E** in the space around it, and any other charge q placed there feels a force **F** = q**E**. The field is the "middle-man" through which one charge acts on another. A field can also carry energy and momentum and takes time to travel, so it is more than a book-keeping device.

Magnetism works the same way. **A moving charge or a current sets up a magnetic field B** in the space around it, in addition to its electric field. This field then exerts a force on any other moving charge or current in that region.

Important features:

- **B is a vector field**: at each point it has a magnitude and a direction, and it can change with position (and with time).
- **Magnetic fields obey the superposition principle**, just like electric fields: the field of several sources is the vector sum of the fields each source would make alone.

### 4.2.2 Magnetic field, Lorentz force

Suppose a point charge q moves with velocity **v** at a place where there is an electric field **E** and a magnetic field **B**. The total force on it is the **Lorentz force**:

**F = q[E + v × B] = F_electric + F_magnetic**

The electric part q**E** we already know. The magnetic part, **F_magnetic = q(v × B)**, has some striking features:

1. **It depends on q, v and B.** A negative charge feels a force opposite to that on a positive charge with the same velocity.
2. **It is a cross product**, so the force is perpendicular to both **v** and **B**. Its magnitude is **qvB sin θ**, where θ is the angle between **v** and **B**.
3. **It vanishes if v is parallel or antiparallel to B** (sin θ = 0), and it is greatest (qvB) when **v** ⊥ **B**.
4. **It vanishes for a charge at rest** (v = 0). Only moving charges feel a magnetic force.
5. The direction follows the right-hand rule for a cross product (or Fleming's left-hand rule for a positive charge): turn **v** into **B** through the smaller angle; a right-handed screw turned that way advances along **v** × **B**.

**Unit of magnetic field.** From F = qvB (with v ⊥ B), B = F/(qv). The SI unit is the **tesla (T)**, named after Nikola Tesla:

**1 T = 1 N / (1 C × 1 m s⁻¹) = 1 N s C⁻¹ m⁻¹**

So 1 tesla is the field in which a 1 C charge moving at 1 m s⁻¹ at right angles to the field feels a force of 1 N. This is a very large field. A smaller non-SI unit is the **gauss: 1 G = 10⁻⁴ T**. The earth's magnetic field is only about **3.6 × 10⁻⁵ T**.

**Dimensions of B:** [B] = [F]/([q][v]) = [MLT⁻²]/([AT][LT⁻¹]) = **[MT⁻²A⁻¹]**.

### 4.2.3 Magnetic force on a current-carrying conductor

A current is just a stream of moving charges, so a wire carrying current in a magnetic field feels a force equal to the sum of the Lorentz forces on its moving carriers.

**Derivation.** Take a straight rod of length l and uniform cross-section A carrying a steady current I, placed in a uniform field **B**.

- Let there be n mobile charge carriers per unit volume, each of charge q, drifting with average velocity **v_d**.
- Number of carriers in the rod = n × (volume) = n A l.
- Force on each carrier = q(**v_d** × **B**).
- Total force: **F** = (n A l) q (**v_d** × **B**).

The current density is j = nq v_d, and the current is I = jA = nqAv_d. Let **l** be a vector of length l pointing in the direction of the current (the direction of **v_d** for positive carriers). Then n A l q **v_d** = (nqv_d A) **l** = I **l**, so

**F = I l × B**

with magnitude **F = IlB sin θ**, θ being the angle between the wire and the field. The force is perpendicular to both the wire and **B**.

- If the field is not uniform or the wire is not straight, split the wire into small straight elements d**l**, find I d**l** × **B** for each, and add (integrate): **F = Σ I dl × B**.
- The force does not depend on whether the carriers are positive or negative: for electrons both q and **v_d** reverse, so q**v_d** stays the same in direction as I**l**.

**Example 4.1** A straight wire of mass 200 g and length 1.5 m carries a current of 2 A. It hangs in mid-air, supported only by a uniform horizontal magnetic field B. Find B. (The earth's field, about 4 × 10⁻⁵ T, may be ignored.)

*Solution.* For the wire to float, the upward magnetic force must balance its weight. With **B** horizontal and perpendicular to the wire, the force IlB is vertical.

IlB = mg ⇒ B = mg/(Il) = (0.200 × 9.8)/(2 × 1.5) = 1.96/3.0 = **0.65 T**

The earth's field is about 10⁴ times smaller than this, so ignoring it is justified. The field must point so that **l** × **B** is upward. For example, if the current flows east, a field pointing north works, because (east) × (north) = up.

**Example 4.2** A magnetic field points along +y. A charged particle moves along +x. Which way is the Lorentz force for (a) an electron (negative charge) and (b) a proton (positive charge)?

*Solution.* **v** is along x̂ and **B** along ŷ, so **v** × **B** points along x̂ × ŷ = ẑ.

(a) Electron: q is negative, so **F** = q(**v** × **B**) points along **−z**.
(b) Proton: q is positive, so **F** points along **+z**.

## 4.3 Motion in a Magnetic Field

The magnetic force is always perpendicular to the velocity. Therefore:

- **It does no work** (power = **F** · **v** = 0).
- **It cannot change the speed or kinetic energy** of the particle; it can only change the **direction** of motion. (Compare: an electric field can do work and change the speed.)

**Case 1: v perpendicular to B.** The force qvB has constant magnitude and always points at right angles to **v**. That is exactly the condition for **uniform circular motion**: the magnetic force supplies the centripetal force.

mv²/r = qvB ⇒ **r = mv/(qB)**

- Faster or heavier particles move on bigger circles; stronger fields and larger charges give smaller circles.
- **Angular frequency:** ω = v/r = **qB/m**.
- **Frequency:** ν = ω/(2π) = **qB/(2πm)**; **period:** T = 2πm/(qB).

The striking result is that **ω, ν and T do not depend on the speed (or energy) of the particle.** A faster particle runs on a proportionally bigger circle and takes the same time per turn. This independence is the working principle of the cyclotron, a machine for accelerating charged particles, and ν = qB/(2πm) is called the **cyclotron frequency**.

**Case 2: v at an angle to B.** Split **v** into v∥ (along **B**) and v⊥ (perpendicular to **B**).

- The component v∥ feels no force (it is parallel to **B**), so it stays constant: the particle drifts steadily along the field.
- The component v⊥ gives circular motion in the plane perpendicular to **B**, of radius r = mv⊥/(qB) and the same frequency ω = qB/m.
- The combined path is a **helix** wound around the field direction.

The **pitch** p of the helix is the distance moved along **B** in one revolution:

**p = v∥ T = 2πm v∥/(qB)**

The radius of the helix is r = mv⊥/(qB). If the field is not uniform, the radius and pitch change along the path, but the particle still spirals around the field lines. For a positive charge in a field pointing into the page, the circle is traversed anticlockwise; a negative charge goes the other way.

![(a) A positive charge moving perpendicular to a field directed into the page: the force qv × B always points to the centre, giving a circle of radius r = mv/(qB). (b) When the velocity has a component along B, the path becomes a helix whose pitch is p = v∥T](diagrams/c12-physics/ch04-circular-helical-motion.svg)

**Example 4.3** An electron (mass 9 × 10⁻³¹ kg, charge 1.6 × 10⁻¹⁹ C) moves at 3 × 10⁷ m s⁻¹ at right angles to a magnetic field of 6 × 10⁻⁴ T. Find the radius of its path, its frequency of revolution and its kinetic energy in keV. (1 eV = 1.6 × 10⁻¹⁹ J.)

*Solution.*

Radius: r = mv/(qB) = (9 × 10⁻³¹ × 3 × 10⁷)/(1.6 × 10⁻¹⁹ × 6 × 10⁻⁴) = (2.7 × 10⁻²³)/(9.6 × 10⁻²³) = 0.28 m = **28 cm**

Frequency: ν = v/(2πr) = qB/(2πm) = (1.6 × 10⁻¹⁹ × 6 × 10⁻⁴)/(2π × 9 × 10⁻³¹) ≈ 1.7 × 10⁷ Hz = **17 MHz**

Kinetic energy: E = ½mv² = ½ × 9 × 10⁻³¹ × 9 × 10¹⁴ = 4.05 × 10⁻¹⁶ J = (4.05 × 10⁻¹⁶)/(1.6 × 10⁻¹⁶) keV ≈ **2.5 keV**

(Here 1 keV = 1.6 × 10⁻¹⁶ J.)

## 4.4 Magnetic Field due to a Current Element, Biot–Savart Law

Every magnetic field we know comes from currents (or moving charges) and from the intrinsic magnetic moments of particles. Here we find the field produced by a steady current.

Divide a current-carrying wire into tiny pieces. A piece of length dl carrying current I is called a **current element**, written as the vector I d**l** (d**l** points along the current). Let **r** be the displacement vector from the element to the field point P, and let θ be the angle between d**l** and **r**.

**Biot–Savart law:** the field d**B** at P due to the element is

**dB = (μ₀/4π) · I (dl × r)/r³**

Its magnitude is

**|dB| = (μ₀/4π) · I dl sin θ / r²**

and its direction is that of d**l** × **r**: perpendicular to the plane containing d**l** and **r**, given by the right-hand screw rule.

Here μ₀ is a constant called the **permeability of free space (vacuum)**:

**μ₀/4π = 10⁻⁷ T m A⁻¹, i.e. μ₀ = 4π × 10⁻⁷ T m A⁻¹**

The field of the whole wire is the vector sum (integral) of the contributions of all its elements.

**Biot–Savart law compared with Coulomb's law**

| Feature | Coulomb's law (electric field of a charge) | Biot–Savart law (magnetic field of a current element) |
|---|---|---|
| Distance dependence | inverse square, 1/r² | inverse square, 1/r² |
| Range | long range | long range |
| Superposition | obeyed | obeyed |
| Linearity in source | field ∝ charge q | field ∝ I dl |
| Nature of source | a **scalar** (charge) | a **vector** (I d**l**) |
| Direction of field | **along** the line joining source and point | **perpendicular** to the plane of d**l** and **r** |
| Angle dependence | none | contains sin θ; **zero on the line of the element** (θ = 0 or 180°) |

**Link between ε₀ and μ₀.** The constant in Coulomb's law is 1/(4πε₀) and that in the Biot–Savart law is μ₀/4π. Their ratio has the dimensions of a speed squared:

(1/4πε₀)/(μ₀/4π) = 1/(ε₀μ₀) = c²

where c is the speed of light in vacuum. So **c = 1/√(ε₀μ₀)**. This is a sign that electricity, magnetism and light are tied together; the connection is taken up again in the chapter on electromagnetic waves. Since c is known exactly and μ₀ is assigned its value, ε₀ follows from this relation. Check: 1/√(8.85 × 10⁻¹² × 4π × 10⁻⁷) ≈ 3.0 × 10⁸ m s⁻¹.

**Example 4.5** A current element Δ**l** = Δx **î** of length Δx = 1 cm sits at the origin and carries a current I = 10 A. Find the magnetic field at a point 0.5 m away on the y-axis.

*Solution.* Since the element is tiny compared with the distance, use the Biot–Savart law directly with dl = Δx = 10⁻² m, r = 0.5 m, and θ = 90° (the element is along x, the point is along y).

|dB| = (μ₀/4π) · I dl sin 90°/r² = 10⁻⁷ × 10 × 10⁻²/(0.5)² = 10⁻⁸/0.25 = **4 × 10⁻⁸ T**

Direction: d**l** × **r** is along **î** × **ĵ** = **k̂**, so the field points along the **+z axis**.

## 4.5 Magnetic Field on the Axis of a Circular Current Loop

Consider a circular loop of radius R carrying a steady current I. Put the loop in the y–z plane with its centre O at the origin, so that its axis is the x-axis. We want the field at a point P on the axis at distance x from the centre.

![A circular loop seen edge-on. The element dl at the top carries current out of the page; r joins it to the axial point P. The field dB at P is perpendicular to r and splits into an axial part dBₓ and a perpendicular part dB⊥; the dB⊥ parts from diametrically opposite elements cancel](diagrams/c12-physics/ch04-circular-loop-axis.svg)

**Derivation.**

1. Take a small element d**l** of the loop. Every element is perpendicular to the line joining it to P (d**l** is tangent to the circle and lies in the y–z plane, while **r** lies in the plane formed by the axis and the radius to the element; the two are at right angles). So θ = 90° and sin θ = 1.

2. The distance from any element to P is the same: r² = x² + R².

3. By the Biot–Savart law, the magnitude of the field of one element is

 dB = (μ₀/4π) · I dl/(x² + R²)

4. d**B** is perpendicular to both d**l** and **r**, so it is tilted away from the axis. Split it into an axial part dBₓ (along the x-axis) and a part dB⊥ perpendicular to the axis.

5. **Symmetry:** for every element there is a diametrically opposite element whose dB⊥ is equal and opposite. All perpendicular parts cancel. Only the axial parts add up.

6. The angle between d**B** and the axis equals the angle between **r** and the plane of the loop. From the geometry, cos of the angle between d**B** and the x-axis = R/r, so

 dBₓ = dB · R/r = (μ₀/4π) · I dl · R/(x² + R²)^(3/2)

7. Add over the whole loop. Everything except dl is the same for all elements, and Σ dl = 2πR (the circumference):

 Bₓ = (μ₀/4π) · I R · 2πR/(x² + R²)^(3/2)

**B = μ₀ I R² / [2 (x² + R²)^(3/2)]**, directed along the axis.

**Field at the centre (x = 0):**

**B₀ = μ₀I/(2R)**

For a coil of N closely wound turns, every turn adds the same contribution, so the fields are multiplied by N: at the centre **B₀ = μ₀NI/(2R)**.

**Direction: right-hand thumb rule.** Curl the fingers of the right hand around the loop in the direction of the current; the stretched thumb then points along the magnetic field on the axis (and at the centre).

**Field-line pattern.** The field lines of a current loop are closed curves. Near the wire they are nearly circles around the wire; through the loop they run along the axis. The face of the loop from which the field lines come out behaves like the north pole of a magnet, and the face they enter behaves like a south pole. Looking at a face, an **anticlockwise** current makes that face a **north** pole and a **clockwise** current makes it a **south** pole. This is the first hint that a current loop is a small magnet (Section 4.9).

**Example 4.6** A straight wire carrying 12 A is bent into a semicircular arc of radius 2.0 cm, the straight parts of the wire lying along the diameter line on either side. Consider the field B at the centre of the arc. (a) What field do the straight segments give? (b) How does the semicircle's contribution compare with that of a full circular loop? (c) Would the answer change if the arc were bent the opposite way (same radius, on the other side of the straight line)?

*Solution.*

(a) Every element d**l** of the straight parts lies along the line through the centre, so d**l** is parallel (or antiparallel) to **r**. Then d**l** × **r** = 0, and the **straight segments contribute nothing**.

(b) Every element of the semicircle gives a field at the centre in the same direction, perpendicular to the plane of the wire, just as for a full loop. But there is only half the length of wire, so the field is **half** that of a full loop:

B = ½ × μ₀I/(2R) = μ₀I/(4R) = (4π × 10⁻⁷ × 12)/(4 × 2.0 × 10⁻²) = **1.9 × 10⁻⁴ T**

It resembles the full loop in direction (normal to the plane, given by the right-hand thumb rule) and differs only in magnitude. If the current goes round the arc clockwise as you look at the page, the field points into the page.

(c) If the arc is bent the other way, the current now goes round the centre in the opposite sense. The magnitude stays **1.9 × 10⁻⁴ T**, but the **direction reverses** (into the page becomes out of the page).

**Example 4.7** A tightly wound coil has 100 turns, each of radius 10 cm, and carries a current of 1 A. Find the magnetic field at its centre.

*Solution.* Since the coil is tightly wound, each turn may be taken as a circle of the same radius.

B = μ₀NI/(2R) = (4π × 10⁻⁷ × 100 × 1)/(2 × 0.10) = 2π × 10⁻⁴ ≈ **6.28 × 10⁻⁴ T**

## 4.6 Ampère's Circuital Law

The Biot–Savart law gives the field of any current, but the sums can be hard. When the current arrangement is highly symmetric, a second law makes the job much easier.

**Statement.** Take any closed curve (a "loop", called an **Amperian loop**) in space. The line integral of **B** around this closed curve equals μ₀ times the total current passing through the surface bounded by the curve:

**∮ B · dl = μ₀ I_e**

where I_e is the net current **enclosed** (threading the surface).

Meaning of the terms:

- Imagine the closed curve as the boundary of an open surface (like the rim of a soap film or a bowl). Divide the boundary into small elements d**l**. For each element take B · dl = B dl cos θ (the tangential component of **B** times the length) and add them all round the curve.
- **Sign of the current (right-hand rule):** curl the fingers of the right hand in the direction in which the boundary is traversed; the thumb then gives the positive direction of current. Currents threading the surface in that direction count as positive, opposite ones as negative.
- Currents outside the loop do affect **B** at points on the loop, but they contribute nothing to the total ∮ **B** · d**l**.

**Using Ampère's law.** It is useful when we can choose a closed curve on which, piece by piece, the field is either:

1. **tangential** to the curve and of constant magnitude, so that B · dl adds to B × (length); or
2. **normal** to the curve, so that B · dl = 0; or
3. **zero**.

Then, if L is the length of the part of the curve where **B** is tangential and constant, **BL = μ₀I_e**, and B follows at once. Ampère's law can be derived from the Biot–Savart law (much as Gauss's law can be derived from Coulomb's law), so the two always agree; Ampère's law is simply more convenient where there is symmetry. For a circular loop's centre, for instance, there is no suitable curve, and Biot–Savart must be used.

**Field of an infinitely long straight wire.**

1. Let the wire carry current I. By symmetry (the wire looks the same from every direction around it), the field at a distance r can depend only on r, and the field lines are circles centred on the wire, as Oersted's compass needles showed.
2. Take as Amperian loop a circle of radius r centred on the wire, in a plane perpendicular to it. On this circle **B** is tangential and has the same magnitude everywhere.
3. ∮ **B** · d**l** = B × 2πr. The current enclosed is I.
4. Ampère's law: B (2πr) = μ₀I, so

**B = μ₀I/(2πr)**

Facts about this result:

- The field at every point of a circle around the wire has the same magnitude: **cylindrical symmetry**. B depends only on the distance r from the wire.
- The field lines are **circles** around the wire; the field is everywhere tangent to them.
- B ∝ 1/r: it falls off inversely with distance (not as 1/r²).
- The same answer can be obtained, with more effort, from the Biot–Savart law.

**Right-hand rule for a straight wire:** grasp the wire in the right hand with the extended thumb along the current; the fingers curl in the direction of the magnetic field lines. (Notice the roles of thumb and fingers are swapped compared with the rule for the axis of a loop: for a straight wire the thumb is the current; for a loop the curled fingers are the current and the thumb is the field.)

> **André-Marie Ampère (1775–1836)** was a French physicist and mathematician. Hearing of Oersted's discovery, he quickly showed that two parallel currents attract or repel each other, worked out the laws connecting currents and magnetic fields, and proposed that all magnetism comes from tiny circulating currents. The SI unit of current is named after him.

**Example 4.8** A long straight wire of circular cross-section of radius a carries a steady current I, spread uniformly over its cross-section. Find the magnetic field (a) outside the wire (r > a) and (b) inside the wire (r < a).

*Solution.* By symmetry the field lines are circles around the axis of the wire, and B depends only on r. In each case take a circular Amperian loop of radius r, coaxial with the wire; on it **B** is tangential and constant, so ∮ **B** · d**l** = B (2πr).

(a) **Outside (r > a):** the loop encloses the whole current I.

B (2πr) = μ₀I ⇒ **B = μ₀I/(2πr)**, so **B ∝ 1/r**.

(b) **Inside (r < a):** the loop encloses only part of the current. Since the current is uniform, the enclosed current is in proportion to the enclosed area:

I_e = I × (πr²)/(πa²) = I r²/a²

B (2πr) = μ₀ I r²/a² ⇒ **B = μ₀ I r/(2πa²)**, so **B ∝ r**.

At the surface (r = a) both formulas give μ₀I/(2πa), so B is continuous there. A graph of B against r rises as a straight line from zero at the axis to its maximum μ₀I/(2πa) at the surface, and then falls off as 1/r outside. This example has exactly the symmetry that makes Ampère's law easy to use.

## 4.7 The Solenoid

A **solenoid** is a long insulated wire wound in the form of a helix (a coil of many turns) on a cylindrical former. In this section we consider a **long solenoid**, one whose length is large compared with its radius.

**What the field looks like.**

- If the turns are closely wound, each turn can be treated as a circular loop, and the total field is the vector sum of the fields of all the turns.
- Between two neighbouring turns, the field lines circle each wire and largely cancel, since adjacent wires carry current in the same direction.
- **Inside** the solenoid, near its middle, the fields of all the turns add up and the field is **strong, uniform and parallel to the axis**.
- **Outside**, near the middle, the field is very **weak**. For an ideal (very long, tightly wound) solenoid the field outside is taken as **zero**.
- The field pattern of a finite solenoid looks like that of a bar magnet: one end acts as a north pole, the other as a south pole (find which by the right-hand thumb rule applied to the current in the turns).

**Field inside a long solenoid using Ampère's law.**

1. Let the solenoid have n turns per unit length and carry current I.
2. Choose a rectangular Amperian loop abcd: side ab of length h runs **inside** the solenoid, parallel to the axis; side cd runs **outside**, parallel to the axis; sides bc and da are perpendicular to the axis.
3. Along ab, **B** is along the path and uniform: contribution = Bh.
4. Along bc and da, **B** is perpendicular to the path inside the solenoid, and outside it is zero: contribution = 0.
5. Along cd (outside), B = 0: contribution = 0.
6. So ∮ **B** · d**l** = Bh.
7. Current enclosed: the loop is threaded by all the turns in length h, i.e. nh turns, each carrying I. So I_e = nhI.
8. Ampère's law: Bh = μ₀ nh I, giving

**B = μ₀ n I**

The direction is along the axis, given by the right-hand thumb rule (curl the fingers along the current in the turns; the thumb points along **B** inside).

Points to note:

- B does not depend on the radius of the solenoid or on where you are inside it (well away from the ends): the field inside is uniform.
- B can be made large by increasing n or I. Placing a soft iron core inside makes the field much larger still (Chapter 5).
- Solenoids are used wherever a known, uniform magnetic field is needed, and to make electromagnets.

**Example 4.9** A solenoid is 0.5 m long, has radius 1 cm and 500 turns, and carries a current of 5 A. Find the magnitude of the magnetic field inside it.

*Solution.* Turns per unit length: n = 500/0.5 = 1000 turns m⁻¹. Length/radius = 0.5/0.01 = 50, so the solenoid is "long" (l ≫ a) and the long-solenoid formula can be used.

B = μ₀nI = 4π × 10⁻⁷ × 10³ × 5 = 2π × 10⁻³ ≈ **6.28 × 10⁻³ T**

## 4.8 Force between Two Parallel Currents, the Ampere

We have seen that (i) a current produces a magnetic field and (ii) a current placed in a magnetic field feels a force. Put the two together: two current-carrying wires must exert forces on each other.

![Two long parallel wires a and b, distance d apart, carrying currents in the same direction. The field of a is into the page at b, and the field of b is out of the page at a; the resulting forces pull the wires towards each other, with F/L = μ₀IₐI_b/(2πd)](diagrams/c12-physics/ch04-parallel-currents.svg)

**Derivation.** Take two long, straight, parallel wires a and b, a distance d apart, carrying currents Iₐ and I_b in the same direction.

1. Wire a produces at every point of wire b a field of the same magnitude (from Ampère's law):

 Bₐ = μ₀Iₐ/(2πd)

 By the right-hand rule its direction at b is perpendicular to the plane of the wires (in the figure, into the page).

2. A length L of wire b carries current I_b at right angles to Bₐ, so it feels a force of magnitude

 F_ba = I_b L Bₐ = **μ₀ Iₐ I_b L/(2πd)**

 (F_ba means the force on b due to a.)

3. Using **F** = I_b **L** × **Bₐ**, this force points **towards wire a**.

4. In the same way, the field of b at a, B_b = μ₀I_b/(2πd), exerts on a length L of wire a a force F_ab of the same magnitude, directed **towards wire b**. So **F_ab = −F_ba**: the forces are equal and opposite, in agreement with Newton's third law (for steady currents).

5. Force per unit length:

**f = F/L = μ₀ Iₐ I_b/(2πd)**

**Rule:** **parallel currents (same direction) attract; antiparallel currents (opposite directions) repel.** This is the reverse of the rule for charges, where like charges repel.

**Definition of the ampere.** Using μ₀ = 4π × 10⁻⁷ T m A⁻¹, put Iₐ = I_b = 1 A and d = 1 m into f = μ₀IₐI_b/(2πd):

f = (4π × 10⁻⁷ × 1 × 1)/(2π × 1) = 2 × 10⁻⁷ N m⁻¹

So, as defined in the textbook (adopted in 1946):

**One ampere is that steady current which, when maintained in each of two very long, straight, parallel conductors of negligible cross-section placed one metre apart in vacuum, produces between them a force of 2 × 10⁻⁷ newton per metre of length.**

The **coulomb** then follows: **1 C is the charge that flows through a wire in 1 s when the current is 1 A.**

This is a theoretical definition. In practice the earth's magnetic field must be cancelled and very long wires replaced by carefully designed coils, using an instrument called a **current balance**. (In 2019 the SI units were redefined by fixing the value of the elementary charge e; for board answers, give the NCERT definition above.)

**Newton's third law and fields.** For steady currents the forces between the wires are equal and opposite, as shown above. When currents or charges change with time, the forces between two moving charges need not be equal and opposite. Newton's third law then holds only when the momentum carried by the electromagnetic field is also counted.

**Example 4.10** At a certain place the horizontal component of the earth's magnetic field is 3.0 × 10⁻⁵ T and points from geographic south to north. A very long straight conductor carrying a steady current of 1 A lies on a horizontal table. Find the force per unit length on it when the current flows (a) from east to west, (b) from south to north.

*Solution.* Force per unit length: f = IB sin θ, where θ is the angle between the current and **B**.

(a) Current east to west is perpendicular to the south-to-north field, so θ = 90°:

f = IB = 1 × 3 × 10⁻⁵ = **3 × 10⁻⁵ N m⁻¹**

Direction: take x̂ = east, ŷ = north, ẑ = up. The current is along −x̂ and **B** along +ŷ, so **l** × **B** is along (−x̂) × ŷ = −ẑ: the force is **vertically downward**. (Check with Fleming's left-hand rule: field forward/north, current to the left/west, thrust down.)

(b) Current south to north is parallel to the field, θ = 0°, so f = IB sin 0° = **0**.

Note: the force is much too small to notice. (If the vertical component of the earth's field is also considered, it gives an additional horizontal force in case (a), and in case (b) the force is no longer zero; the question asks only about the horizontal component.)

## 4.9 Torque on Current Loop, Magnetic Dipole

### 4.9.1 Torque on a rectangular current loop in a uniform magnetic field

A current loop in a **uniform** field feels **no net force**, but it does feel a **torque** that tends to turn it. This is the principle of electric motors and meters.

Take a rectangular loop with sides of length a and b, carrying current I, in a uniform field **B**. The loop can turn about an axis through its centre that is parallel to the two sides of length a and perpendicular to **B**, so the sides of length a always stay perpendicular to **B** as the loop turns. The area of the loop is A = ab.

**Case 1: field in the plane of the loop.** Let **B** be parallel to the two sides of length b and perpendicular to the two sides of length a.

- The two sides of length b are parallel (or antiparallel) to **B**: they feel **no force**.
- Each side of length a is perpendicular to **B** and feels a force of magnitude F = IaB. The currents in these two sides are opposite, so the forces are equal and opposite, one into the page and one out of it.
- The net force is zero, but the two forces are not along the same line: they form a **couple**. Their perpendicular separation is b.

Torque: τ = IaB × b = I(ab)B = **IAB**

The couple turns the loop so as to bring its plane perpendicular to **B**.

**Case 2: normal to the loop at angle θ to the field.** Now let the normal to the plane of the loop make an angle θ with **B** (Case 1 is θ = 90°).

- The forces on the two sides of length b are equal, opposite and **along the same line** (both along the rotation axis direction). They cancel and give no torque.
- The forces on the sides of length a are still F = IaB each, equal and opposite, perpendicular to **B**. Their lines of action are now separated by a perpendicular distance b sin θ (each has a lever arm (b/2) sin θ about the axis).

τ = IaB × (b/2) sin θ + IaB × (b/2) sin θ = **IAB sin θ**

As θ → 0 the perpendicular distance between the forces → 0, and so does the torque: the plane of the loop is then perpendicular to the field, and the loop is in equilibrium.

**Vector form: magnetic moment.** Define the **magnetic moment** of the loop:

**m = I A**

where **A** is the area vector: magnitude equal to the area of the loop, direction normal to its plane given by the right-hand thumb rule (fingers along the current, thumb along **A**). Then the torque is

**τ = m × B**, with magnitude **τ = mB sin θ**

This has exactly the same form as the torque on an electric dipole in a uniform electric field, **τ** = **p** × **E**.

- **SI unit of m:** A m² (ampere metre²), also written J T⁻¹. **Dimensions:** [L²A].
- **N turns:** a coil of N closely wound turns has **m = N I A** and τ = NIAB sin θ.
- **Equilibrium positions:** τ = 0 when **m** is parallel to **B** (θ = 0) or antiparallel (θ = 180°).
 - θ = 0 (**m** along **B**) is **stable**: a small twist produces a torque that brings the loop back.
 - θ = 180° (**m** opposite to **B**) is **unstable**: a small twist grows.
- **No net force in a uniform field:** the forces on opposite sides cancel in pairs. (In a non-uniform field there can be a net force.)

### 4.9.2 Circular current loop as a magnetic dipole

We found the field on the axis of a circular loop of radius R:

B = μ₀IR²/[2(x² + R²)^(3/2)]

**Far from the loop (x ≫ R)**, R² can be neglected beside x², so

B ≈ μ₀IR²/(2x³)

The loop's area is A = πR² and its magnetic moment has magnitude m = IπR². Writing IR² = m/π:

**B = μ₀ m/(2π x³)** (on the axis, along **m**)

Compare this with the field of an **electric dipole** on its axis at large distance: **E** = **p**/(2πε₀x³). The two have the same form. The magnetic result follows from the electric one by the replacements:

| Electric dipole | Magnetic dipole (current loop) |
|---|---|
| 1/ε₀ | μ₀ |
| **p** (electric dipole moment) | **m** (magnetic moment) |
| **E** | **B** |

The same substitution works at a point on the **perpendicular bisector** (the equatorial line, in the plane of the loop) at large distance: just as E = −**p**/(4πε₀x³) there, the loop gives **B ≈ −μ₀ m/(4π x³)**, i.e. magnitude μ₀m/(4πx³), directed opposite to **m**. (This result can also be proved, but the derivation is not needed here.)

**Conclusion: a planar current loop behaves, at large distances, like a magnetic dipole of moment m = IA.** Its field falls as 1/x³, like that of an electric dipole.

There is an important difference from electricity. Electric charges (monopoles) exist, and an electric dipole is a pair of equal and opposite charges. No **magnetic monopole** (isolated north or south pole) has ever been found. So the simplest magnetic element is a **current loop**, not a pair of poles. (Particles such as electrons and protons also carry intrinsic magnetic moments that cannot be explained as circulating currents; these are beyond this chapter.)

**Example 4.11** A closely wound circular coil of 100 turns and radius 10 cm carries a current of 3.2 A. (a) Find the field at its centre. (b) Find its magnetic moment. The coil stands in a vertical plane and can turn about a horizontal axis along one of its diameters. A uniform horizontal field of 2 T is present; at first the axis of the coil points along the field. The coil then turns through 90° under the action of the field. (c) Find the torque on the coil at the start and at the end. (d) Find the angular speed of the coil after it has turned through 90°, if its moment of inertia is 0.1 kg m².

*Solution.*

(a) B = μ₀NI/(2R) = (4π × 10⁻⁷ × 100 × 3.2)/(2 × 0.1) = **2.0 × 10⁻³ T** (more precisely 2.01 × 10⁻³ T).

(b) m = NIA = NIπR² = 100 × 3.2 × π × (0.1)² = 10.05 ≈ **10 A m²**. Its direction is along the axis of the coil, given by the right-hand thumb rule.

(c) τ = mB sin θ.
- At the start, the axis (and **m**) is along **B**: θ = 0, so **τ = 0**.
- At the end (θ = 90°): τ = mB = 10 × 2 = **20 N m**.

(Note: as stated, a coil starting exactly at θ = 0 feels no torque. It needs a tiny initial displacement; the question takes the turning through 90° as given.)

(d) By Newton's second law for rotation, I_m (dω/dt) = −mB sin θ (I_m = moment of inertia). Multiply by ω = dθ/dt and integrate; this is the same as the work–energy theorem: the work done by the magnetic torque in turning from θ = 0 to θ = 90° goes into rotational kinetic energy.

Work done by the field = mB (cos 0° − cos 90°) = mB = 10 × 2 = 20 J

½ I_m ω² = 20 ⇒ ω² = (2 × 20)/0.1 = 400 ⇒ **ω = 20 s⁻¹ (rad s⁻¹)**

**Example 4.12** (a) A current-carrying circular loop lies flat on a smooth horizontal table. Can a uniform magnetic field be arranged so that the loop spins about a vertical axis (turns around itself on the table)? (b) A current loop sits in a uniform external field and is free to turn. What is its orientation of stable equilibrium? Show that in this orientation the flux of the total field (external field plus the loop's own field) through the loop is a maximum. (c) A loop of irregular shape carrying current is placed in an external magnetic field. If the wire is flexible, why does it take the shape of a circle?

*Solution.*

(a) **No.** The loop lies flat, so its magnetic moment **m** is vertical. The torque **τ** = **m** × **B** is always perpendicular to **m**, i.e. horizontal. A horizontal torque can only tip the loop about a horizontal axis; it can never turn the loop about the vertical axis.

(b) **Stable equilibrium is when the area vector A (and so m) of the loop points along the external field B.** In this orientation, the field produced by the loop itself, at points inside the loop, is in the same direction as the external field. So the two add, and the flux of the total field through the loop is the largest possible.

(c) The external field pulls the loop into the orientation where **A** is along **B**, i.e. where the flux is a maximum (as in part (b)). For a flexible wire of fixed length, the flux is largest when the enclosed area is largest, and of all closed shapes of a given perimeter the **circle encloses the greatest area**. So the loop takes up a circular shape.

## 4.10 The Moving Coil Galvanometer

A **galvanometer** is an instrument used to detect and measure small currents. The **moving coil galvanometer (MCG)** is its most common form.

![Top view of a moving coil galvanometer. Concave pole pieces N and S and a soft-iron core make the field radial in the gap; the two vertical sides of the coil (current out at one side, in at the other) feel equal and opposite forces, forming a couple, and the coil's plane is always along the field](diagrams/c12-physics/ch04-galvanometer-radial-field.svg)

**Construction.**

- A **coil** of many turns of fine insulated wire, wound on a light frame, is free to rotate about a fixed axis (the suspension or a pivot).
- It sits between the poles of a strong permanent magnet whose pole pieces are made **concave (cylindrical)**.
- A **soft-iron cylindrical core** is fixed inside the coil. The concave poles and the core together make the field in the gap **radial** (directed along radii of the core) and stronger.
- A **spring** (or the twist of the suspension wire) provides a restoring torque. A **pointer** attached to the coil moves over a scale.

**Working.**

1. When a current I flows through the coil, the magnetic torque on it is τ = NIAB sin θ (Section 4.9.1).
2. Because the field is **radial**, the plane of the coil always lies along the field lines, whatever its position. So the normal to the coil is always perpendicular to **B**: sin θ = 1, and

 **τ = NIAB**

 (N = number of turns, A = area of each turn, B = field in the gap).

3. The coil turns. The spring is twisted by an angle φ and produces a restoring torque **kφ**, where k is the **torsional constant** of the spring (torque per unit twist, unit N m rad⁻¹).
4. The coil comes to rest when the two torques balance:

 **kφ = NIAB ⇒ φ = (NAB/k) I**

5. So the deflection φ is **proportional to the current**: the scale can be **linear** (evenly divided). The radial field is what makes this so.

**Why a galvanometer cannot be used directly as an ammeter.**

- It is very sensitive: it shows full-scale deflection for a current of the order of microamperes (μA), so it cannot handle ordinary circuit currents.
- It has a fairly large resistance G. Connected in series, it would itself change the current it is meant to measure.

**Conversion into an ammeter.** Connect a small resistance r_s, called a **shunt**, **in parallel** with the galvanometer coil.

- Most of the current passes through the shunt; only a small, fixed fraction passes through the coil.
- The combined resistance is G r_s/(G + r_s). If G ≫ r_s, this is about **r_s**, which is very small, so the ammeter hardly disturbs the circuit.
- The scale is then recalibrated to read the total current. The shunt needed for a range I (full-scale coil current I_g) follows from equal p.d. across the parallel pair: I_g G = (I − I_g) r_s, so **r_s = I_g G/(I − I_g)**.

**Current sensitivity** is the deflection per unit current:

**φ/I = NAB/k**

It can be raised, for example, by increasing the number of turns N (or B or A, or by using a weaker spring). Manufacturers often state it in divisions per microampere or similar.

**Conversion into a voltmeter.** Connect a **large resistance R in series** with the galvanometer.

- The voltmeter is connected **in parallel** across the element whose p.d. is to be measured. It must draw very little current, so its total resistance should be very large.
- Total resistance = G + R ≈ R (large). The current through it is proportional to the voltage across it, so the scale can be marked in volts.
- For a range V (full-scale coil current I_g): I_g (G + R) = V, so **R = V/I_g − G**.

**Voltage sensitivity** is the deflection per unit voltage:

**φ/V = (NAB/k) · (I/V) = (NAB/k) · (1/R)**

where R is the resistance of the instrument.

**A subtle point.** Increasing current sensitivity does not necessarily increase voltage sensitivity. Suppose N is doubled: φ/I doubles. But doubling the number of turns roughly doubles the length of wire and hence the resistance R, so φ/V = (NAB/k)(1/R) stays about the same. So the changes that make a good ammeter are not the same as those that make a good voltmeter.

**Example 4.13** In a circuit, a 3.00 V cell of negligible internal resistance drives current through a 3.00 Ω resistor and a current-measuring instrument in series. Find the current if the instrument is (a) a galvanometer of resistance R_G = 60.00 Ω; (b) the same galvanometer converted to an ammeter with a shunt r_s = 0.02 Ω; (c) an ideal ammeter of zero resistance.

*Solution.*

(a) Total resistance = 3.00 + 60.00 = 63.00 Ω. I = 3.00/63.00 = **0.048 A**.

(b) Resistance of the shunted galvanometer = (60.00 × 0.02)/(60.00 + 0.02) ≈ 0.02 Ω (it is essentially r_s). Total = 3.00 + 0.02 = 3.02 Ω. I = 3.00/3.02 = **0.99 A**.

(c) Total resistance = 3.00 Ω. I = 3.00/3.00 = **1.00 A**.

The bare galvanometer would reduce the current more than twenty-fold, giving a useless reading. The shunted version reads within 1% of the true value.

## Summary

1. A charge q moving with velocity **v** in fields **E** and **B** feels the **Lorentz force F = q(E + v × B)**. The magnetic part is perpendicular to **v**, so it does **no work**.
2. A straight conductor of length l carrying current I in a uniform field **B** feels **F = I l × B**. For any wire, add I d**l** × **B** over its elements.
3. In a uniform **B**, a charge moving perpendicular to the field goes round a circle of radius r = mv/(qB) with angular frequency **ω = qB/m**, the cyclotron frequency, which is the same for all speeds. A velocity component along **B** turns the circle into a **helix** of pitch 2πmv∥/(qB).
4. **Biot–Savart law:** a current element I d**l** produces d**B** = (μ₀/4π) I (d**l** × **r**)/r³ at displacement **r**. Here μ₀ = 4π × 10⁻⁷ T m A⁻¹ is the permeability of free space. The field is perpendicular to both d**l** and **r** and falls as 1/r².
5. On the axis of a circular loop of radius R, at distance x from the centre: **B = μ₀IR²/[2(x² + R²)^(3/2)]**; at the centre, **B = μ₀I/(2R)**.
6. **Ampère's circuital law:** ∮ **B** · d**l** = μ₀I_e for any closed curve. Where **B** is tangential and constant along length L of the curve (and zero or normal elsewhere), it reduces to **BL = μ₀I_e**.
7. A long straight wire carrying I produces **B = μ₀I/(2πr)** at distance r; the field lines are circles around the wire.
8. Inside a long solenoid with n turns per unit length: **B = μ₀nI**, uniform and along the axis; the field outside is nearly zero.
9. **Parallel currents attract, antiparallel currents repel**; force per unit length = μ₀IₐI_b/(2πd). This is used to define the ampere.
10. A planar coil of N turns, area A, current I has magnetic moment **m = NIA** (direction by the right-hand rule). In a uniform field it feels **τ = m × B** and **no net force**. Far away it acts as a **magnetic dipole**, with axial field μ₀m/(2πx³).
11. In a **moving coil galvanometer**, the coil's torque NIAB (radial field) balances the spring's kφ, so **φ = (NAB/k)I**. A small **shunt in parallel** converts it into an ammeter; a large **resistance in series** converts it into a voltmeter.

**Table of physical quantities (from the NCERT summary)**

| Quantity | Symbol | Nature | Dimensions | Unit | Remark |
|---|---|---|---|---|---|
| Permeability of free space | μ₀ | scalar | [MLT⁻²A⁻²] | T m A⁻¹ | μ₀/4π = 10⁻⁷ |
| Magnetic field | **B** | vector | [MT⁻²A⁻¹] | T (tesla) | 10⁴ G (gauss) = 1 T |
| Magnetic moment | **m** | vector | [L²A] | A m² or J T⁻¹ | |
| Torsional constant | k | scalar | [ML²T⁻²] | N m rad⁻¹ | appears in the MCG |

**Points to ponder**

1. Electric field lines begin on positive charges and end on negative charges (or go to infinity). Magnetic field lines have no beginning or end: they always form **closed loops**, because there are no magnetic monopoles.
2. Everything in this chapter is for **steady currents** (not changing with time). For time-varying currents, Newton's third law between two currents holds only if the momentum of the electromagnetic field is included.
3. The magnetic part of the Lorentz force depends on velocity. In a frame moving along with the charge, it disappears and only an electric force remains. This does not mean any frame is special; it shows that electric and magnetic fields are two faces of one thing, and that the split depends on the observer.
4. **Ampère's circuital law can be derived from the Biot–Savart law**, just as Gauss's law can be derived from Coulomb's law. It is not a separate new law, but it is much easier to use when there is symmetry.

## Key formulas

| Quantity | Formula | Notes |
|---|---|---|
| Lorentz force | **F** = q(**E** + **v** × **B**) | magnetic part qvB sin θ, does no work |
| Force on a straight conductor | **F** = I **l** × **B**; F = IlB sin θ | θ = angle between wire and field |
| Radius in uniform B | r = mv/(qB) = mv⊥/(qB) | v ⊥ B |
| Cyclotron (angular) frequency | ω = qB/m; ν = qB/(2πm); T = 2πm/(qB) | independent of speed |
| Pitch of helix | p = v∥T = 2πmv∥/(qB) | |
| Biot–Savart law | dB = (μ₀/4π) I dl sin θ/r² | direction of d**l** × **r** |
| Axis of circular loop | B = μ₀NIR²/[2(x² + R²)^(3/2)] | N turns |
| Centre of circular loop | B = μ₀NI/(2R) | semicircle: μ₀I/(4R) |
| Ampère's law | ∮ **B** · d**l** = μ₀I_e | |
| Long straight wire | B = μ₀I/(2πr) | inside a uniform thick wire: μ₀Ir/(2πa²) |
| Long solenoid | B = μ₀nI | n = turns per metre |
| Force between parallel currents | F/L = μ₀I₁I₂/(2πd) | like currents attract |
| Magnetic moment of coil | m = NIA | unit A m² |
| Torque on coil | **τ** = **m** × **B**; τ = NIAB sin θ | net force zero in uniform B |
| Dipole field (far) | axis: μ₀m/(2πx³); equator: μ₀m/(4πx³) | |
| MCG | kφ = NIAB; φ = (NAB/k)I | radial field |
| Current sensitivity | φ/I = NAB/k | |
| Voltage sensitivity | φ/V = NAB/(kR) | |
| Shunt for ammeter | r_s = I_g G/(I − I_g) | parallel |
| Series resistance for voltmeter | R = V/I_g − G | series |
| Constants | μ₀ = 4π × 10⁻⁷ T m A⁻¹; μ₀/4π = 10⁻⁷; 1 G = 10⁻⁴ T | c = 1/√(ε₀μ₀) |

## Common mistakes

- **Using v instead of v⊥.** In F = qvB sin θ and r = mv⊥/(qB), only the part of the velocity perpendicular to **B** matters. A charge moving along the field feels no force at all.
- **Thinking a magnetic field can speed up a charge.** The magnetic force does no work; the speed and kinetic energy stay constant. Only the direction changes.
- **Forgetting the sign of the charge.** For an electron, the force is opposite to the direction of **v** × **B**.
- **Mixing up the two right-hand rules.** Straight wire: thumb = current, fingers = field. Circular loop/solenoid: fingers = current, thumb = field (on the axis).
- **Using μ₀I/(2πr) for a loop or μ₀I/(2R) for a wire.** The first is for a long straight wire at distance r; the second is for the centre of a circular loop of radius R. Note the extra π in the wire formula.
- **Forgetting N.** Multiply by the number of turns for coils: B = μ₀NI/(2R), m = NIA, τ = NIAB sin θ.
- **Using total turns instead of turns per metre in B = μ₀nI.** n = N/L. In multi-layer solenoids, count all layers.
- **Wrong angle in the torque formula.** In τ = mB sin θ, θ is between the **normal** (area vector) and **B**, not between the plane of the coil and **B**. If the plane makes angle α with **B**, then θ = 90° − α.
- **Saying parallel currents repel** (by analogy with like charges). Like currents **attract**.
- **Shunt in series or voltmeter resistance in parallel.** Ammeter: small shunt in **parallel**. Voltmeter: large resistance in **series**.
- **Converting units carelessly:** cm → m, gauss → tesla (1 G = 10⁻⁴ T), mass in g → kg.

## NCERT exercise solutions

Take μ₀/4π = 10⁻⁷ T m A⁻¹ throughout.

**4.1** A circular coil has 100 turns of wire, each of radius 8.0 cm, and carries a current of 0.40 A. Find the magnetic field at the centre of the coil.

*Solution.* N = 100, R = 8.0 cm = 0.08 m, I = 0.40 A.

B = μ₀NI/(2R) = (4π × 10⁻⁷ × 100 × 0.40)/(2 × 0.08) = (5.027 × 10⁻⁵)/0.16 = **3.1 × 10⁻⁴ T** (more exactly 3.14 × 10⁻⁴ T)

Direction: along the axis of the coil, given by the right-hand thumb rule.

**4.2** A long straight wire carries a current of 35 A. Find the magnetic field at a point 20 cm from the wire.

*Solution.* B = μ₀I/(2πr) = 2 × 10⁻⁷ × I/r = 2 × 10⁻⁷ × 35/0.20 = **3.5 × 10⁻⁵ T**

The field lines are circles around the wire; the field at the point is tangent to the circle of radius 20 cm through it.

**4.3** A long straight wire lying horizontally carries a current of 50 A from north to south. Find the magnitude and direction of the field at a point 2.5 m east of the wire.

*Solution.* Magnitude:

B = 2 × 10⁻⁷ × I/r = 2 × 10⁻⁷ × 50/2.5 = **4 × 10⁻⁶ T**

Direction: take x̂ = east, ŷ = north, ẑ = vertically up. The current is along −ŷ, and the point lies along +x̂ from the wire. The field direction is (current direction) × (unit vector from wire to point) = (−ŷ) × x̂ = ẑ. So the field at the point is **vertically upward**. (Check with the right-hand grip rule: thumb pointing south, the fingers come up on the east side of the wire.)

**4.4** A horizontal overhead power line carries a current of 90 A from east to west. Find the magnitude and direction of the field due to it 1.5 m below the line.

*Solution.* Magnitude:

B = 2 × 10⁻⁷ × 90/1.5 = **1.2 × 10⁻⁵ T**

Direction: current along −x̂ (west), point along −ẑ (below the line). (−x̂) × (−ẑ) = x̂ × ẑ = −ŷ. The field is directed **towards the south**.

**4.5** A wire carrying a current of 8 A is placed at 30° to a uniform magnetic field of 0.15 T. Find the magnetic force per unit length on it.

*Solution.* F/l = IB sin θ = 8 × 0.15 × sin 30° = 8 × 0.15 × 0.5 = **0.6 N m⁻¹**

The force is perpendicular to the plane containing the wire and the field.

**4.6** A 3.0 cm long wire carrying 10 A is placed inside a solenoid, perpendicular to its axis. The field inside the solenoid is 0.27 T. Find the magnetic force on the wire.

*Solution.* The field inside the solenoid is along its axis, so the wire is perpendicular to **B** (θ = 90°).

F = IlB sin 90° = 10 × 0.03 × 0.27 = **8.1 × 10⁻² N**

Direction: perpendicular to both the wire and the solenoid's axis, given by Fleming's left-hand rule (or **l** × **B**).

**4.7** Two long straight parallel wires A and B are 4.0 cm apart and carry currents of 8.0 A and 5.0 A in the same direction. Find the force on a 10 cm section of wire A.

*Solution.* F = μ₀IₐI_b L/(2πd) = 2 × 10⁻⁷ × 8.0 × 5.0 × 0.10/0.04

F = (2 × 10⁻⁷ × 40 × 0.10)/0.04 = (8 × 10⁻⁷)/0.04 = **2 × 10⁻⁵ N**

Since the currents are in the same direction, the force is **attractive**: it acts on A at right angles to the wires, pointing towards B.

**4.8** A closely wound solenoid 80 cm long has 5 layers of windings of 400 turns each. Its diameter is 1.8 cm and it carries a current of 8.0 A. Estimate the magnitude of B inside the solenoid near its centre.

*Solution.* Total turns N = 5 × 400 = 2000. Length l = 0.80 m.

n = N/l = 2000/0.80 = 2500 turns m⁻¹

B = μ₀nI = 4π × 10⁻⁷ × 2500 × 8.0 = **2.5 × 10⁻² T** (more exactly 2.51 × 10⁻² T)

The diameter is not needed: since l (80 cm) ≫ diameter (1.8 cm), this is a long solenoid, and the field inside near the centre does not depend on its radius.

**4.9** A square coil of side 10 cm has 20 turns and carries a current of 12 A. It is suspended vertically, and the normal to its plane makes an angle of 30° with a uniform horizontal field of 0.80 T. Find the torque on the coil.

*Solution.* A = (0.10)² = 1.0 × 10⁻² m², N = 20, I = 12 A, B = 0.80 T, θ = 30° (between the normal and **B**).

τ = NIAB sin θ = 20 × 12 × 1.0 × 10⁻² × 0.80 × 0.5 = **0.96 N m**

**4.10** Two moving coil meters M₁ and M₂ have springs with the same torsional constant. Their data are: M₁: R₁ = 10 Ω, N₁ = 30, A₁ = 3.6 × 10⁻³ m², B₁ = 0.25 T. M₂: R₂ = 14 Ω, N₂ = 42, A₂ = 1.8 × 10⁻³ m², B₂ = 0.50 T. Find the ratio of (a) the current sensitivity and (b) the voltage sensitivity of M₂ to M₁.

*Solution.* Current sensitivity = NAB/k; voltage sensitivity = NAB/(kR). Here k₁ = k₂.

(a) Ratio of current sensitivities:

(N₂A₂B₂)/(N₁A₁B₁) = (42 × 1.8 × 10⁻³ × 0.50)/(30 × 3.6 × 10⁻³ × 0.25) = (3.78 × 10⁻²)/(2.7 × 10⁻²) = **1.4**

(b) Ratio of voltage sensitivities:

(N₂A₂B₂/R₂)/(N₁A₁B₁/R₁) = 1.4 × (R₁/R₂) = 1.4 × (10/14) = **1**

So M₂ is 1.4 times more sensitive as a current meter, but the two are equally sensitive as voltmeters, because M₂'s larger resistance cancels its advantage.

**4.11** In a chamber, a uniform magnetic field of 6.5 G (1 G = 10⁻⁴ T) is maintained. An electron is shot into the field with a speed of 4.8 × 10⁶ m s⁻¹ normal to the field. Explain why its path must be a circle. Find the radius of the circular orbit. (e = 1.6 × 10⁻¹⁹ C, mₑ = 9.1 × 10⁻³¹ kg)

*Solution.* **Why a circle:** the magnetic force −e(**v** × **B**) is always perpendicular to the velocity, so it does no work and the speed stays constant. Since **v** ⊥ **B**, the force has the constant magnitude evB and always points at right angles to the motion, in the plane perpendicular to **B**. A force of constant magnitude that is always perpendicular to the velocity is a centripetal force, so the electron moves in a circle.

**Radius:** B = 6.5 G = 6.5 × 10⁻⁴ T.

evB = mv²/r ⇒ r = mv/(eB) = (9.1 × 10⁻³¹ × 4.8 × 10⁶)/(1.6 × 10⁻¹⁹ × 6.5 × 10⁻⁴)

r = (4.368 × 10⁻²⁴)/(1.04 × 10⁻²²) = 4.2 × 10⁻² m = **4.2 cm**

**4.12** In Exercise 4.11, find the frequency of revolution of the electron in its circular orbit. Does the answer depend on the speed of the electron? Explain.

*Solution.* ν = eB/(2πmₑ) = (1.6 × 10⁻¹⁹ × 6.5 × 10⁻⁴)/(2π × 9.1 × 10⁻³¹) = (1.04 × 10⁻²²)/(5.718 × 10⁻³⁰)

ν ≈ 1.82 × 10⁷ Hz ≈ **18 MHz**

**No, it does not depend on the speed.** From r = mv/(eB), the time for one revolution is T = 2πr/v = 2πm/(eB): the speed cancels. A faster electron moves on a proportionally larger circle and takes exactly the same time per turn. (This holds as long as the speed is small compared with the speed of light.)

**4.13** (a) A circular coil of 30 turns and radius 8.0 cm carries a current of 6.0 A. It hangs vertically in a uniform horizontal field of 1.0 T, and the normal to the coil makes an angle of 60° with the field. Find the counter-torque that must be applied to stop the coil from turning. (b) Would the answer change if the circular coil were replaced by a planar coil of some irregular shape enclosing the same area, all other details unchanged?

*Solution.*

(a) Area A = πR² = π × (0.08)² = 2.011 × 10⁻² m².

m = NIA = 30 × 6.0 × 2.011 × 10⁻² = 3.62 A m²

τ = mB sin θ = 3.62 × 1.0 × sin 60° = 3.62 × 0.866 = **3.1 N m**

A counter-torque of 3.1 N m, opposite to this magnetic torque, would keep the coil from turning.

(b) **No.** The torque τ = NIAB sin θ depends only on the area of the coil, not on its shape. Any plane loop of the same area, with the same N, I, B and θ, feels the same torque.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** A proton and an alpha particle (charge 2e, mass about 4 times that of a proton) are accelerated to the same kinetic energy and then enter the same uniform magnetic field at right angles to it. Show how the radii of their circular paths compare, and say which completes a revolution sooner.

::: solve
Step: For v ⊥ B, qvB = mv²/r gives r = mv/(qB). Writing momentum through kinetic energy K: mv = √(2mK), so r = √(2mK)/(qB).
Step: For the proton: r_p = √(2m K)/(eB). For the alpha particle: r_α = √(2 × 4m × K)/(2eB) = 2√(2mK)/(2eB) = √(2mK)/(eB).
Step: So r_p/r_α = 1. Periods: T = 2πm/(qB), so T_α/T_p = (4m/2e)/(m/e) = 2.
Answer: The radius of a charged particle's circle in a magnetic field is r = √(2mK)/(qB) when its kinetic energy is K. For the alpha particle the mass is four times larger, which doubles √m, but the charge is also doubled, so the two effects cancel exactly. Both particles therefore move on circles of the **same radius**. Their periods, T = 2πm/(qB), do differ: the alpha particle's m/q is twice the proton's, so its period is twice as long. The **proton completes a revolution sooner**, in half the time taken by the alpha particle.
:::

**Q2.** A galvanometer has a coil resistance of 50 Ω and gives full-scale deflection for a current of 2 mA. Explain how you would convert it into (a) an ammeter of range 0–2 A and (b) a voltmeter of range 0–10 V, finding the resistance needed in each case.

::: solve
Step: Ammeter: shunt r_s in parallel. At full scale the coil takes I_g = 2 mA and the shunt (I − I_g); equal p.d. gives I_g G = (I − I_g) r_s.
Step: r_s = (2 × 10⁻³ × 50)/(1.998) = 0.1/1.998 ≈ 0.050 Ω.
Step: Voltmeter: put R in series so that I_g (G + R) = V. R = 10/(2 × 10⁻³) − 50 = 5000 − 50 = 4950 Ω.
Answer: To make an ammeter of range 0–2 A, a very small resistance of about **0.050 Ω** is connected **in parallel** with the coil. Then only 2 mA of the 2 A goes through the coil and the rest bypasses it, and the meter's total resistance is tiny, so it barely changes the circuit current. To make a voltmeter of range 0–10 V, a large resistance of **4950 Ω** is connected **in series** with the coil, giving a total of 5000 Ω. At 10 V exactly 2 mA flows, giving full-scale deflection, and the meter draws very little current from the circuit.
:::

### Long answer question (5 marks)

**Q3.** Derive an expression for the torque on a rectangular current loop placed in a uniform magnetic field, and write it in vector form. Using this, explain the working of a moving coil galvanometer and why its pole pieces are concave with a soft-iron core. A galvanometer coil has 50 turns of area 4.0 cm² each in a radial field of 0.20 T, and its spring constant is 1.0 × 10⁻⁶ N m rad⁻¹. Find its current sensitivity and the deflection for 50 μA.

::: solve
Step: Rectangle of sides a, b, current I; sides a stay perpendicular to B. Each side a feels IaB; the two forces are equal, opposite and not collinear, so they form a couple.
Step: With the normal at θ to B, forces on sides b are collinear and cancel. The couple's arm is b sin θ, so τ = IabB sin θ = IAB sin θ.
Step: With m = NIA along the normal (right-hand rule), τ = m × B. Net force in a uniform field is zero.
Step: In a radial field the coil's plane always lies along B, so sin θ = 1 and τ = NIAB. The spring balances it: kφ = NIAB, so φ = (NAB/k) I.
Step: Current sensitivity φ/I = (50 × 4.0 × 10⁻⁴ × 0.20)/(1.0 × 10⁻⁶) = 4.0 × 10³ rad A⁻¹.
Step: Deflection for 50 μA: φ = 4.0 × 10³ × 50 × 10⁻⁶ = 0.20 rad ≈ 11.5°.
Answer: Consider a rectangular loop with sides a and b carrying current I in a uniform field B, free to turn about an axis parallel to the sides of length a. The sides of length a, always perpendicular to the field, each feel a force IaB; these are equal and opposite but act along different lines and so form a couple. The forces on the other two sides are equal, opposite and collinear and cancel. When the normal to the loop makes an angle θ with B, the arm of the couple is b sin θ, so τ = IabB sin θ = IAB sin θ. For N turns, defining the magnetic moment m = NIA along the normal, the torque in vector form is τ = m × B, and the net force is zero.
Answer: In a moving coil galvanometer the coil sits between concave pole pieces with a soft-iron cylinder inside it. This makes the field radial and stronger, so whatever the coil's position its plane lies along the field and the torque is always NIAB. A spring supplies a restoring torque kφ. At rest, kφ = NIAB, so φ = (NAB/k)I: the deflection is directly proportional to the current and the scale can be uniform. The soft iron also concentrates the field, raising B and hence sensitivity.
Answer: For the given coil, the current sensitivity is φ/I = NAB/k = (50 × 4.0 × 10⁻⁴ × 0.20)/(1.0 × 10⁻⁶) = 4.0 × 10³ rad per ampere. A current of 50 μA therefore produces a deflection φ = 4.0 × 10³ × 5.0 × 10⁻⁵ = 0.20 rad, which is about 11.5°.
:::

## Practice questions

1. (1 mark) Express a magnetic field of 1 tesla in gauss.
2. (1 mark) State two situations in which a charged particle moving in a magnetic field feels no magnetic force.
3. (2 marks) An electron moves with speed 2 × 10⁶ m s⁻¹ at an angle of 30° to a uniform magnetic field of 0.05 T. Find the magnitude of the magnetic force on it.
4. (2 marks) An electron and a proton enter the same uniform magnetic field at right angles to it with the same velocity. Which one moves on the larger circle, and by roughly what factor? Do they circle in the same sense? (mₚ = 1.67 × 10⁻²⁷ kg, mₑ = 9.1 × 10⁻³¹ kg)
5. (2 marks) Two long parallel wires 10 cm apart carry currents of 5 A and 10 A in opposite directions. Find the magnetic field at the point midway between them and the force per unit length between the wires. Is the force attractive or repulsive?
6. (3 marks) A proton moving at 4 × 10⁵ m s⁻¹ enters a uniform field of 0.5 T with its velocity at 60° to the field. Find the radius and the pitch of its helical path. (mₚ = 1.67 × 10⁻²⁷ kg, e = 1.6 × 10⁻¹⁹ C)
7. (3 marks) Two concentric coplanar circular coils P and Q have radii 10 cm and 20 cm. P has 20 turns carrying 2 A and Q has 40 turns carrying 1 A. Find the field at the common centre when the currents are (a) in the same sense, (b) in opposite senses.
8. (3 marks) A galvanometer of resistance 30 Ω gives full-scale deflection at 1 mA. Find the resistance needed, and how it is connected, to convert it into (a) a voltmeter of range 0–3 V, (b) an ammeter of range 0–1 A.
9. (5 marks) Using Ampère's circuital law, find the magnetic field inside and outside a long straight wire of radius a carrying a current I spread uniformly over its cross-section. Sketch how B varies with distance r from the axis. For a = 2 mm and I = 10 A, find B at r = 1 mm, r = 2 mm and r = 4 mm.
10. (Case-based, 4 marks) A small electric motor uses a square coil of side 5 cm with 50 turns, carrying 0.4 A, placed in a uniform magnetic field of 0.25 T. The coil can rotate about an axis in its plane perpendicular to the field. (i) Find the magnetic moment of the coil. (ii) What is the maximum torque on it? (iii) Find the torque when the plane of the coil makes an angle of 30° with the field. (iv) What is the net force on the coil?

### Answers

1. 1 T = **10⁴ G**, since 1 G = 10⁻⁴ T.
2. Any two of: (i) the particle moves **parallel or antiparallel to B** (sin θ = 0); (ii) the particle is **at rest** (v = 0); (iii) the particle is uncharged. In each case q(**v** × **B**) = 0.
3. F = evB sin θ = 1.6 × 10⁻¹⁹ × 2 × 10⁶ × 0.05 × sin 30° = 1.6 × 10⁻¹⁹ × 2 × 10⁶ × 0.05 × 0.5 = **8 × 10⁻¹⁵ N**, perpendicular to both **v** and **B**.
4. r = mv/(qB); the charges have equal magnitude and v and B are the same, so r ∝ m. The **proton** moves on the larger circle, larger by mₚ/mₑ = 1.67 × 10⁻²⁷/9.1 × 10⁻³¹ ≈ **1835 times**. Because the charges have opposite signs, the forces are opposite, so they circle in **opposite senses**.
5. Each wire is 0.05 m from the midpoint. B₁ = 2 × 10⁻⁷ × 5/0.05 = 2 × 10⁻⁵ T; B₂ = 2 × 10⁻⁷ × 10/0.05 = 4 × 10⁻⁵ T. For opposite currents, the fields at the midpoint point the same way (check with the right-hand rule), so B = **6 × 10⁻⁵ T**, perpendicular to the plane of the wires. Force per unit length = 2 × 10⁻⁷ × 5 × 10/0.10 = **1 × 10⁻⁴ N m⁻¹**, **repulsive** (opposite currents repel).
6. v⊥ = v sin 60° = 4 × 10⁵ × 0.866 = 3.46 × 10⁵ m s⁻¹; v∥ = v cos 60° = 2 × 10⁵ m s⁻¹.
 Radius r = mv⊥/(qB) = (1.67 × 10⁻²⁷ × 3.46 × 10⁵)/(1.6 × 10⁻¹⁹ × 0.5) ≈ **7.2 × 10⁻³ m (7.2 mm)**.
 Period T = 2πm/(qB) = (2π × 1.67 × 10⁻²⁷)/(8 × 10⁻²⁰) ≈ 1.31 × 10⁻⁷ s.
 Pitch p = v∥T = 2 × 10⁵ × 1.31 × 10⁻⁷ ≈ **2.6 × 10⁻² m (2.6 cm)**.
7. B_P = μ₀N_PI_P/(2R_P) = μ₀ × 20 × 2/(2 × 0.10) = 200μ₀; B_Q = μ₀ × 40 × 1/(2 × 0.20) = 100μ₀. Both are along the common axis.
 (a) Same sense: B = 300μ₀ = 300 × 4π × 10⁻⁷ ≈ **3.8 × 10⁻⁴ T**.
 (b) Opposite senses: B = 200μ₀ − 100μ₀ = 100μ₀ ≈ **1.3 × 10⁻⁴ T**, in the direction of P's field.
8. (a) Voltmeter: series resistance R = V/I_g − G = 3/(1 × 10⁻³) − 30 = 3000 − 30 = **2970 Ω in series**.
 (b) Ammeter: shunt r_s = I_g G/(I − I_g) = (1 × 10⁻³ × 30)/(1 − 0.001) ≈ **0.030 Ω in parallel**.
9. By symmetry the field lines are circles coaxial with the wire and B depends only on r. Take a circular Amperian loop of radius r: ∮ **B** · d**l** = B(2πr).
 Outside (r ≥ a): enclosed current = I, so B = μ₀I/(2πr) (falls as 1/r).
 Inside (r < a): enclosed current = I r²/a², so B = μ₀Ir/(2πa²) (rises linearly with r).
 Sketch: a straight line from B = 0 at the axis to a peak μ₀I/(2πa) at r = a, then a 1/r curve falling away outside.
 With a = 2 × 10⁻³ m, I = 10 A:
 r = 1 mm (inside): B = 2 × 10⁻⁷ × 10 × 10⁻³/(2 × 10⁻³)² = (2 × 10⁻⁹)/(4 × 10⁻⁶) = **5 × 10⁻⁴ T**.
 r = 2 mm (surface): B = 2 × 10⁻⁷ × 10/(2 × 10⁻³) = **1 × 10⁻³ T** (the maximum).
 r = 4 mm (outside): B = 2 × 10⁻⁷ × 10/(4 × 10⁻³) = **5 × 10⁻⁴ T**.
10. (i) A = (0.05)² = 2.5 × 10⁻³ m²; m = NIA = 50 × 0.4 × 2.5 × 10⁻³ = **0.05 A m²**.
 (ii) Maximum torque (normal ⊥ B, i.e. plane of coil along B): τ_max = mB = 0.05 × 0.25 = **1.25 × 10⁻² N m**.
 (iii) If the plane makes 30° with **B**, the normal makes θ = 60° with **B**: τ = mB sin 60° = 1.25 × 10⁻² × 0.866 ≈ **1.08 × 10⁻² N m**.
 (iv) **Zero**: in a uniform field the forces on opposite sides cancel, so there is only a torque and no net force.
