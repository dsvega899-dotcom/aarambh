---
title: Electromagnetic Induction
chapter: 6
summary: Faraday's and Henry's experiments, magnetic flux, Faraday's law, Lenz's law, motional emf, mutual and self-inductance, magnetic energy and the AC generator. NCERT Class 12 Physics, Chapter 6, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Physics Part I, Class 12, Chapter 6, current rationalised book), in book order:

- ✅ 6.1 Introduction
- ✅ 6.2 The Experiments of Faraday and Henry · Experiment 6.1 (magnet and coil) · Experiment 6.2 (coil and coil) · Experiment 6.3 (tapping key, stationary coils)
- ✅ 6.3 Magnetic Flux · Eqs. 6.1 and 6.2 · the weber
- ✅ 6.4 Faraday's Law of Induction · Eqs. 6.3 and 6.4 · Example 6.1 · Example 6.2 · Example 6.3
- ✅ 6.5 Lenz's Law and Conservation of Energy · the bar-magnet argument · open circuits · the perpetual-motion argument · Example 6.4 · Example 6.5
- ✅ 6.6 Motional Electromotive Force · ε = Blv from flux and from the Lorentz force · the induced electric field · Example 6.6 · Example 6.7
- ✅ 6.7 Inductance · flux linkage, the henry and its dimensions
- ✅ 6.7.1 Mutual inductance · coaxial solenoids, M₁₂ = M₂₁ · Example 6.8
- ✅ 6.7.2 Self-inductance · L of a solenoid, back emf, energy ½LI² · two coils together · Example 6.9 (magnetic energy density)
- ✅ 6.8 AC Generator · ε = NBAω sin ωt · Example 6.10
- ✅ Summary · Points to ponder
- ✅ All NCERT exercise questions solved (Exercises 6.1–6.8)

> **CBSE 2026-27:** This chapter is in **Unit IV: Electromagnetic Induction and Alternating Currents** (together with Chapter 7). Units III and IV together carry **17 marks** out of 70 in the theory paper (Units I+II 16; III+IV 17; V+VI 18; VII+VIII 12; IX 7). The syllabus for this chapter lists electromagnetic induction, Faraday's laws, induced emf and current, Lenz's law, and self and mutual induction. Motional emf and the AC generator are part of the NCERT chapter and are needed for numericals, so study them too. The parts dropped during rationalisation (the quantitative energy study of a sliding rod and eddy currents) are not included here.

## 6.1 Introduction

In the previous two chapters you saw that **an electric current produces a magnetic field** (Oersted, Ampère). A natural question followed: can a magnetic field produce a current? Around 1830, Michael Faraday in England and Joseph Henry in the USA showed, independently, that the answer is yes, but only when the magnetic field through a circuit is **changing**. A steady field through a stationary loop gives no current.

The production of an emf (and hence a current, if the circuit is closed) by a changing magnetic field is called **electromagnetic induction**.

Why does it matter? Nearly all the electricity we use comes from generators that work on this principle. Transformers, induction furnaces, electric guitar pickups, metal detectors, bicycle dynamos and card readers all depend on it. Electromagnetic induction is not just a laboratory curiosity; it is the basis of modern electrical engineering.

## 6.2 The Experiments of Faraday and Henry

Faraday and Henry did a series of simple experiments. Each one used a coil connected to a **galvanometer** G, a sensitive meter that shows even a small current and its direction.

### Experiment 6.1: a magnet and a coil

A coil C₁ is connected to a galvanometer. A bar magnet is brought near it.

- When the **north pole is pushed towards** the coil, the galvanometer pointer deflects. The deflection lasts **only while the magnet moves**.
- When the magnet is **held still**, even very close to or inside the coil, there is **no deflection**.
- When the north pole is **pulled away**, the pointer deflects in the **opposite** direction.
- If the **south pole** is used instead, every deflection is reversed compared with the north pole.
- Moving the magnet **faster** gives a **larger** deflection.
- Keeping the magnet fixed and moving the **coil** towards or away from it gives the same results.

**Conclusion:** what matters is the **relative motion** between magnet and coil. A current flows in the coil only while there is relative motion.

### Experiment 6.2: a current-carrying coil replaces the magnet

The bar magnet is replaced by a second coil C₂ joined to a battery. The steady current in C₂ gives it a steady magnetic field, like a bar magnet.

- Moving C₂ towards C₁ deflects the galvanometer connected to C₁; moving it away deflects it the other way.
- Moving C₁ while C₂ stays fixed gives the same effect.
- The deflection lasts only as long as one coil moves relative to the other.

**Conclusion:** again, the **relative motion** of the two coils induces a current.

### Experiment 6.3: no motion at all

Faraday then showed that motion is not essential. Two coils C₁ and C₂ are kept **stationary**. C₁ is connected to a galvanometer. C₂ is connected to a battery through a **tapping key** K (a push switch).

- At the instant the key is **pressed** (current in C₂ starts and rises), the galvanometer gives a **momentary** deflection, and the pointer returns to zero.
- If the key is **held down** (steady current), there is **no** deflection.
- At the instant the key is **released** (current in C₂ falls to zero), there is a momentary deflection in the **opposite** direction.
- Putting an **iron rod** along the common axis of the coils makes the deflection **much larger**, because iron greatly strengthens the magnetic field.

**Conclusion:** a current is induced whenever the magnetic field through a coil **changes**, whether the change comes from motion or from a changing current. The common feature of all three experiments is a **change in magnetic flux**, which is the idea of the next section.

## 6.3 Magnetic Flux

Magnetic flux is defined in the same way as electric flux in Chapter 1.

For a plane area **A** placed in a **uniform** magnetic field **B**, the magnetic flux through it is

**Φ_B = B · A = BA cos θ** (Eq. 6.1)

where θ is the angle between **B** and the **area vector A** (the area vector has magnitude equal to the area and points along the normal to the surface).

- θ = 0° (field along the normal, surface "facing" the field): Φ_B = BA, the maximum.
- θ = 90° (field lying in the plane of the surface): Φ_B = 0.
- θ = 180°: Φ_B = −BA.

If the field is **not uniform** or the surface is **curved**, divide the surface into tiny elements ΔA₁, ΔA₂, … Over each element the field is nearly constant, say **B**ᵢ. Then

**Φ_B = B₁ · ΔA₁ + B₂ · ΔA₂ + … = Σ Bᵢ · ΔAᵢ** (Eq. 6.2)

In the limit of very small elements this sum becomes the surface integral ∫ **B** · d**A**.

**Points to note**

- Magnetic flux is a **scalar** (it is a dot product), though it can be positive or negative.
- SI unit: **weber (Wb)**. 1 Wb = 1 T m². (So the tesla can also be written as Wb m⁻².)
- Dimensions: [B][A] = [M T⁻² A⁻¹][L²] = **[M L² T⁻² A⁻¹]**.
- Picture flux as the "number of field lines" passing through the surface.

## 6.4 Faraday's Law of Induction

From his experiments Faraday concluded that an emf appears in a coil whenever the magnetic flux through it changes. Stated as a law:

**The magnitude of the induced emf in a circuit equals the time rate of change of magnetic flux through the circuit.**

In equation form,

**ε = −dΦ_B/dt** (Eq. 6.3)

The minus sign gives the **direction** of the emf and of the current it drives; it is the content of Lenz's law (Section 6.5).

For a **closely wound coil of N turns**, the same flux passes through each turn and the emfs of the turns add:

**ε = −N dΦ_B/dt** (Eq. 6.4)

The product NΦ_B is called the **flux linkage** of the coil.

If the circuit is closed and has resistance R, the induced current is I = |ε|/R.

### Ways of changing the flux

Since Φ_B = BA cos θ, the induced emf can be produced by changing any one (or more) of the three factors:

1. **Change B**: move a magnet towards or away from the coil, or change the current in a nearby coil (Experiments 6.1, 6.2, 6.3).
2. **Change A**: change the area of the loop inside the field, for example by stretching or squashing it, or by pulling it into or out of a field region (Section 6.6, motional emf).
3. **Change θ**: rotate the coil in the field (Section 6.8, the AC generator).

In Experiments 6.1 and 6.2, moving the magnet or coil changes the field at the coil, so Φ_B changes. In Experiment 6.3, the switching current in C₂ changes the field it produces, and hence the flux through C₁. In every case the galvanometer deflects only while Φ_B is changing.

### Example 6.1

*Question (in brief):* For the set-up of Experiment 6.2 (a battery-driven coil C₂ moved towards a coil C₁ joined to a galvanometer): (a) What would you do to get a large deflection of the galvanometer? (b) How would you show that a current is induced if no galvanometer were available?

**Solution**

(a) A large deflection needs a large rate of change of flux through C₁. So:
- Place a **soft iron rod inside coil C₂**; it greatly strengthens the field of C₂.
- Connect C₂ to a **powerful battery** so its current, and hence its field, is large.
- Move the arrangement **rapidly** towards C₁, so the flux changes quickly.

(b) Replace the galvanometer by a **small bulb**, such as a torch bulb. When the coils move quickly relative to each other, the bulb **glows momentarily**, showing that a current has been induced.

Remember: a measuring instrument is needed only to detect a current; any device that responds to current will do.

### Example 6.2

*Question (in brief):* A square loop of side 10 cm and resistance 0.5 Ω is held vertically in the east–west plane. A uniform field of 0.10 T acts across the plane in the north-east direction. The field is reduced to zero at a steady rate in 0.70 s. Find the magnitudes of the induced emf and current during this time.

**Solution**

The loop lies in the east–west vertical plane, so its normal points north (or south). The field points north-east, so it makes **θ = 45°** with the normal.

Area A = (0.10 m)² = 1.0 × 10⁻² m².

Initial flux:
Φ = BA cos 45° = 0.10 × 1.0 × 10⁻² × (1/√2) = **7.07 × 10⁻⁴ Wb** (about 7.1 × 10⁻⁴ Wb).

Final flux = 0.

Since the field falls steadily, the rate of change is constant:

|ε| = ΔΦ/Δt = 7.07 × 10⁻⁴ Wb / 0.70 s = 1.01 × 10⁻³ V ≈ **1.0 mV**

Current: I = |ε|/R = 1.0 × 10⁻³ V / 0.5 Ω = **2 × 10⁻³ A = 2 mA**

(The Earth's field also passes through the loop, but it does not change, so it produces no emf.)

### Example 6.3

*Question (in brief):* A circular coil of radius 10 cm, 500 turns and resistance 2 Ω has its plane perpendicular to the horizontal component of the Earth's field, 3.0 × 10⁻⁵ T. It is turned about its vertical diameter through 180° in 0.25 s. Estimate the induced emf and current.

**Solution**

Area of one turn: A = πr² = π × (0.10)² = 3.14 × 10⁻² m².

At the start the plane is perpendicular to the field, so the normal is along the field: θ = 0°. Flux through one turn: Φᵢ = BA cos 0° = BA.

After turning through 180°, the normal points opposite to the field: θ = 180°. Flux: Φ_f = BA cos 180° = −BA.

Change of flux linkage for N turns:
|ΔΦ| = N × 2BA = 500 × 2 × 3.0 × 10⁻⁵ × 3.14 × 10⁻² = **9.4 × 10⁻⁴ Wb**

Average emf:
|ε| = N |ΔΦ_B|/Δt = 9.42 × 10⁻⁴ / 0.25 = **3.8 × 10⁻³ V**

Current:
I = ε/R = 3.77 × 10⁻³ / 2 = **1.9 × 10⁻³ A**

These are **average** values. The actual emf at each instant depends on how fast the coil is turning at that instant; if it turns non-uniformly, the instantaneous emf varies.

## 6.5 Lenz's Law and Conservation of Energy

In 1834 the German physicist Heinrich Friedrich Lenz gave a rule for finding the **direction** of the induced current. **Lenz's law** says:

**The induced emf has such a polarity that the current it drives (in a closed circuit) opposes the change in magnetic flux that produced it.**

This is what the minus sign in ε = −dΦ_B/dt expresses. Note carefully: the induced current opposes the **change** in flux, not the flux itself. If the flux is increasing, the induced current makes its own field opposite to the original field; if the flux is decreasing, the induced current makes its own field in the same direction as the original field, trying to keep the flux from falling.

![A bar magnet with its north pole moving towards a coil: the flux through the coil increases, so the induced current flows anticlockwise as seen from the magnet, making the near face of the coil a north pole that repels the magnet](diagrams/c12-physics/ch06-lenz-magnet-coil.svg)

### Applying Lenz's law: the bar magnet and coil

Go back to Experiment 6.1.

**North pole moving towards the coil.** The field of the magnet points out of its north pole, so it enters the coil. As the magnet approaches, the flux through the coil **increases**. The induced current must oppose this increase, so it produces a field pointing back towards the magnet. To do this the current flows **anticlockwise as seen by an observer on the magnet's side**. The face of the coil nearest the magnet then acts as a **north pole**, and like poles **repel**. The coil pushes back against the approaching magnet.

**North pole moving away.** Now the flux through the coil **decreases**. The induced current tries to keep the flux up, so it flows **clockwise as seen from the magnet**. The near face of the coil becomes a **south pole**, which **attracts** the receding north pole, again opposing the motion.

With a south pole, everything is reversed.

**Open circuit.** If the coil is not a closed circuit, no current flows, but an **emf is still induced** across its ends. Its polarity is found the same way: imagine the circuit closed, find the direction the current would take, and the end from which that current would leave the coil into the outside circuit is at the higher potential.

### Lenz's law is a consequence of energy conservation

Suppose, for argument's sake, that the induced current flowed the **other** way. With the north pole approaching, the near face of the coil would become a **south pole**. It would **attract** the magnet, the magnet would speed up, this would increase the rate of change of flux, the induced current would grow, the attraction would grow, and so on. A small initial push would make the magnet's kinetic energy grow without limit, with nothing supplying the energy. That would be a **perpetual-motion machine**, which violates the **law of conservation of energy**. So this cannot happen.

With the correct (Lenz) direction, the coil **repels** the approaching magnet. To keep the magnet moving, you must push against this repulsion, that is, **do mechanical work**. That work is what appears as **electrical energy** in the circuit, and it is finally dissipated as **Joule heat** in the coil. Lenz's law is therefore the statement of energy conservation for electromagnetic induction.

### Example 6.4

*Question (in brief):* Three loops, (i) a rectangular loop abcd, (ii) a triangular loop abc and (iii) an irregular loop abcd, are each moving across the edge of a region of uniform magnetic field. The field is perpendicular to the plane of the loops, pointing away from the reader (into the page). Loop (i) is moving **into** the field; loops (ii) and (iii) are moving **out of** it. Find the direction of the induced current in each loop using Lenz's law.

**Solution**

(i) **Rectangular loop entering the field.** More of its area enters the field, so the flux (into the page) **increases**. The induced current must create a field **out of the page** inside the loop, so it circulates **anticlockwise as seen by the reader**. In the lettering of the figure, the current goes along **bcdab**.

(ii) **Triangular loop leaving the field.** The flux (into the page) **decreases**. The induced current must support it, making a field **into the page** inside the loop, so it circulates **clockwise as seen by the reader**: along **bacb**.

(iii) **Irregular loop leaving the field.** Again the flux **decreases**, so the current is **clockwise**: along **cdabc**.

**Note:** while a loop is **entirely inside** or **entirely outside** the field region, the flux through it does not change, so **no current** is induced.

### Example 6.5

*Question (in brief):* (a) A closed loop is kept fixed between the poles of very strong permanent magnets. Can a large current be induced? (b) A closed loop moves at right angles to the uniform electric field between the plates of a large charged capacitor. Is a current induced (i) when the loop is wholly inside the plates, (ii) when it is partly outside? (c) A rectangular loop and a circular loop are pulled out of a uniform magnetic field region at the same constant speed v. In which loop will the induced emf stay constant while it leaves the field? (d) A closed loop connected to a capacitor has magnets moving near it as shown in the NCERT figure. Predict the polarity of the capacitor.

**Solution**

(a) **No.** However strong the field, a current is induced only when the flux **changes**. A stationary loop in a constant field has constant flux, so no emf and no current.

(b) **No current in either case.** Electromagnetic induction is caused by a changing **magnetic** flux. Moving a loop through an **electric** field (whether it is wholly or partly between the plates) produces no change in magnetic flux, so no current is induced.

(c) **Only the rectangular loop** gives a constant emf. When a rectangle leaves the field with one side parallel to the boundary, the length of loop crossing the boundary stays the same (the side length), so the area inside the field falls at a **constant rate**, and so does the flux. For a circle, the length of the chord on the boundary keeps changing (small at first, largest at the diameter, small again), so the rate of change of area, and hence the emf, **varies**.

(d) Applying Lenz's law to the moving magnets in the figure, the induced current in the loop flows so as to carry positive charge onto plate A. **Plate A becomes positive with respect to plate B.** (Method: find whether the flux through the loop is increasing or decreasing, find the sense of the opposing current, and follow it round the loop to the plate it reaches first.)

## 6.6 Motional Electromotive Force

So far the flux changed because B changed. Now consider a conductor **moving** through a field that is **uniform and constant in time**. The emf produced this way is called **motional emf**.

### Set-up

Take a rectangular conducting frame PQRS lying in a plane perpendicular to a uniform magnetic field **B** (into the page). The arm PQ can slide along the other two arms without friction. Let:

- RS = l be the width of the frame (this is also the length of PQ between the rails);
- RQ = x be the distance from the fixed end RS to the sliding arm PQ.

The arm PQ is moved towards RS (to the left) at a constant speed v. PQRS is a closed circuit whose enclosed area, lx, keeps changing.

![Rectangular frame PQRS in a uniform field B pointing into the page; the arm PQ slides left with speed v, the force qvB on positive charges in PQ points towards Q, and the induced current flows clockwise, P to Q in the arm](diagrams/c12-physics/ch06-motional-emf.svg)

### Derivation from Faraday's law

The flux through the loop is

Φ_B = B × (area) = **Blx**

Only x changes with time. As PQ moves towards RS, x decreases, so dx/dt = −v. By Faraday's law,

ε = −dΦ_B/dt = −d(Blx)/dt = −Bl (dx/dt) = −Bl(−v)

**ε = Blv** (Eq. 6.5)

This emf, produced by moving a conductor in a magnetic field, is the **motional emf**. It is set up across the ends of the moving rod PQ, which acts like a battery in the circuit.

**Direction:** as PQ moves left, the area and the flux (into the page) decrease. By Lenz's law the induced current tries to maintain the flux, so it produces a field into the page inside the loop: the current flows **clockwise**, that is, from P to Q in the moving arm and back from Q through R and S to P in the fixed part.

### Explanation using the Lorentz force

The same result can be obtained without using flux at all.

- Every charge q in the rod PQ moves with the rod at velocity **v** in the field **B**. It experiences the magnetic Lorentz force **F** = q(**v** × **B**). Since **v** ⟂ **B**, its magnitude is **qvB**.
- With v to the left and B into the page, this force on a positive charge points **along the rod towards Q** (it is the same for all charges in PQ, regardless of their position along it).
- The work done by this force in carrying the charge from P to Q is
  W = force × distance = (qvB) × l = **qvBl**
- emf is the work done per unit charge in taking it round the circuit, so
  ε = W/q = **Blv**

This agrees with Eq. 6.5. So positive charges pile up at Q and negative ones at P: **Q becomes the positive end** of this "battery". (NCERT remarks that this argument is not fully rigorous, but it shows clearly where the emf comes from.)

**Why this matters.** For a moving rod, the emf comes from the **magnetic force** on moving charges. But Faraday's law also works when the conductor is **stationary** and the field changes (Experiment 6.3). In that case v = 0, and the force on a charge is F = q(**E** + **v** × **B**) = q**E**. The charges move only if there is an **electric field**. Hence a **changing magnetic field produces an electric field** in space. This induced electric field is what drives the current in a stationary coil. It is a deep result: electric and magnetic fields are linked, and Faraday's law covers both cases (moving conductor in a steady field, and steady conductor in a changing field).

### Example 6.6

*Question (in brief):* A metal rod 1 m long rotates at 50 rev/s about an axis through one end, perpendicular to the rod. The other end slides on a circular metal ring of radius 1 m, centred on the axis. A uniform field of 1 T, parallel to the axis, is present everywhere. Find the emf between the centre and the ring.

**Solution (Method 1: add up the motional emf of small pieces)**

Different parts of the rod move at different speeds. Take a small element of length dr at distance r from the axis. Its speed is v = ωr, and it moves perpendicular to both itself and **B**. So the emf across it is

dε = Bv dr = Bωr dr

All these emfs are in series along the rod, so the total emf is

ε = ∫₀ᴿ Bωr dr = **½ BωR²**

Here B = 1 T, R = 1 m, ω = 2π × 50 = 100π rad/s:

ε = ½ × 1 × 100π × 1² = 50π ≈ **157 V**

**Solution (Method 2: rate of sweeping out area)**

Imagine the circuit completed: from the centre O along the rod to a point P on the ring, along the ring, and back to O through a resistor R. As the rod turns through angle θ, the area of the sector OPQ swept between the rod and the starting line is ½R²θ. The flux through the circuit is Φ = B × ½R²θ, so

|ε| = dΦ/dt = ½BR² (dθ/dt) = ½BR²ω = **157 V** (same result)

Note: the emf ½BωR² depends only on B, ω and R.

### Example 6.7

*Question (in brief):* A wheel has 10 metal spokes, each 0.5 m long. It rotates at 120 rev/min in a plane perpendicular to the horizontal component of the Earth's field, H_E = 0.4 G. Find the emf between the axle and the rim (1 G = 10⁻⁴ T).

**Solution**

ω = 120 rev/min = 2 rev/s = 2π × 2 = **4π rad/s**

B = H_E = 0.4 G = 0.4 × 10⁻⁴ T; R = 0.5 m.

Each spoke behaves like the rotating rod of Example 6.6:

ε = ½ωBR² = ½ × 4π × 0.4 × 10⁻⁴ × (0.5)² = **6.28 × 10⁻⁵ V**

**The number of spokes does not matter.** Each spoke has the same emf between axle and rim, and all spokes join the same two points (axle and rim), so they are connected in **parallel**. Emfs in parallel do not add.

## 6.7 Inductance

When a current I flows in a coil, the flux it produces through itself, or through a neighbouring coil, is **proportional to I**:

Φ_B ∝ I

so for a fixed geometry, dΦ_B/dt ∝ dI/dt. For a closely wound coil of N turns, the same flux links every turn, and the **flux linkage NΦ_B** is proportional to the current:

**NΦ_B ∝ I**, and the constant of proportionality is called the **inductance**.

**Facts about inductance**

- It depends only on the **geometry** of the coil(s) (number of turns, area, length, separation and orientation) and on the **magnetic properties of the material** inside (the permeability). In this way it is like capacitance, which depends on plate area, separation and the dielectric.
- It is a **scalar**.
- **SI unit: henry (H)**, named after Joseph Henry, who discovered electromagnetic induction in the USA independently of Faraday. From ε = −L dI/dt, 1 H = 1 V s A⁻¹ = 1 Wb A⁻¹.
- **Dimensions: [M L² T⁻² A⁻²]**. (Flux has dimensions [M L² T⁻² A⁻¹]; divide by current.)

There are two kinds: **mutual inductance** (flux of one coil linking another) and **self-inductance** (flux of a coil linking itself).

### 6.7.1 Mutual inductance

Consider two **long coaxial solenoids**, each of length l.

- Inner solenoid S₁: radius r₁, n₁ turns per unit length, total turns N₁ = n₁l.
- Outer solenoid S₂: radius r₂ (> r₁), n₂ turns per unit length, total turns N₂ = n₂l.

**Current in the outer coil, flux through the inner coil.** Let a current I₂ flow in S₂. Inside S₂ it produces a uniform field

B₂ = μ₀n₂I₂

This field passes through every turn of S₁, whose area is πr₁². The flux linkage of S₁ is

N₁Φ₁ = (n₁l)(πr₁²)(μ₀n₂I₂) = μ₀n₁n₂πr₁²l I₂

Writing N₁Φ₁ = M₁₂I₂ (Eq. 6.9), where M₁₂ is the **mutual inductance of S₁ with respect to S₂**,

**M₁₂ = μ₀n₁n₂πr₁²l** (Eq. 6.10)

**Current in the inner coil, flux through the outer coil.** Now let I₁ flow in S₁ and find the flux linkage of S₂. The field of S₁, B₁ = μ₀n₁I₁, exists only inside S₁ (the field of a long solenoid outside it is negligible). So although each turn of S₂ has area πr₂², the flux through it is only B₁ × πr₁². The flux linkage of S₂ is

N₂Φ₂ = (n₂l)(πr₁²)(μ₀n₁I₁) = M₂₁I₁ (Eq. 6.11)

**M₂₁ = μ₀n₁n₂πr₁²l** (Eq. 6.12)

**Result:** M₁₂ = M₂₁ = M. The mutual inductance of a pair of coils is the same whichever coil carries the current. (We neglected edge effects, assuming l ≫ r₂.) This equality is true in general for any pair of coils, not just this one, and it is useful because often one of the two calculations is much easier than the other.

**Effect of a core.** If the space inside is filled with a material of relative permeability μᵣ,

**M = μᵣμ₀n₁n₂πr₁²l**

**Mutual inductance also depends on the separation and relative orientation** of the two coils: it is largest when they are close and coaxial, and small when they are far apart or their axes are perpendicular.

**Induced emf.** If I₂ changes with time, the flux through coil 1 changes, and from Faraday's law

**ε₁ = −d(N₁Φ₁)/dt = −M dI₂/dt** (Eq. 6.13)

So a **changing current in one coil induces an emf in the neighbouring coil**. This is exactly what Faraday saw in Experiment 6.3.

**Definition:** the mutual inductance of two coils is numerically equal to the emf induced in one coil when the current in the other changes at the rate of 1 A s⁻¹ (or equal to the flux linkage of one when unit current flows in the other).

### Example 6.8

*Question (in brief):* Two concentric circular coils lie in the same plane. The small inner coil has radius r₁, the large outer coil has radius r₂, with r₁ ≪ r₂. Find their mutual inductance.

**Solution**

Let a current I₂ flow in the **outer** coil. The field at its centre is

B₂ = μ₀I₂/(2r₂)

Because r₁ ≪ r₂, the inner coil is tiny, so B₂ can be taken as **uniform** over its whole area πr₁². The flux through the inner coil is

Φ₁ = πr₁²B₂ = (μ₀πr₁²I₂)/(2r₂)

Since Φ₁ = M₁₂I₂,

**M₁₂ = (μ₀πr₁²)/(2r₂)**

And because M₁₂ = M₂₁, this is also M₂₁.

Notice the trick: computing the flux of the small coil through the large coil directly would be very hard (the field of the small coil varies over the big area), but we never need to, because M₂₁ = M₁₂.

### 6.7.2 Self-inductance

A coil can induce an emf **in itself**. When the current in a coil changes, its own flux changes, and an emf is induced in the same coil. This is **self-induction**.

For a coil of N turns carrying current I,

**NΦ_B = LI**

where **L** is the **self-inductance** (or simply inductance) of the coil. When I changes,

**ε = −d(NΦ_B)/dt = −L dI/dt** (Eq. 6.14)

By Lenz's law, the self-induced emf **always opposes the change in current**: it opposes a rising current and tries to sustain a falling one.

**Definition:** the self-inductance of a coil is numerically equal to the emf induced in it when the current through it changes at 1 A s⁻¹ (or to its flux linkage per unit current).

#### Self-inductance of a long solenoid

Take a long solenoid of length l, cross-sectional area A and n turns per unit length (total N = nl). Current I produces a field inside

B = μ₀nI

Flux linkage:

NΦ_B = (nl)(μ₀nI)(A) = μ₀n²Al I

So

**L = μ₀n²Al** (Eq. 6.15)

If the solenoid is filled with a material of relative permeability μᵣ (for example a soft iron core),

**L = μᵣμ₀n²Al** (Eq. 6.16)

Since n²Al = N²A/l, L grows with the **square of the number of turns** and with the area, and an iron core (μᵣ large) increases it enormously.

#### Back emf and stored energy

The self-induced emf is also called the **back emf**, because it opposes any change in current. To build up a current in an inductor from zero, the source must do work against this back emf. This work is stored as **magnetic potential energy** in the inductor's field.

Let the current at some instant be I, increasing at the rate dI/dt. The back emf has magnitude L dI/dt. The rate at which the source does work against it (ignoring resistance) is

dW/dt = |ε| I = L I (dI/dt)

So dW = L I dI. The total work to raise the current from 0 to I is

W = ∫ dW = ∫₀ᴵ L I dI

**W = ½ L I²** (Eq. 6.17)

This energy is stored in the magnetic field of the inductor and is given back when the current falls.

**Analogy with mechanics.** The expression ½LI² is like the kinetic energy ½mv² of a moving body. Just as mass opposes a change in velocity, inductance opposes a change in current. So **L is the electrical analogue of mass**: it is a kind of **"electrical inertia"**. A current in an inductor cannot change suddenly, just as the velocity of a massive body cannot.

#### Two coils together

If two coils are near each other and both carry currents, the flux linkage of coil 1 has two parts: one from its own current and one from the current in coil 2:

N₁Φ₁ = M₁₁I₁ + M₁₂I₂

Here M₁₁ is just the self-inductance L₁ of coil 1. Faraday's law then gives

**ε₁ = −L₁ dI₁/dt − M₁₂ dI₂/dt**

The total emf in coil 1 is the sum of its self-induced emf and the mutually induced emf.

### Example 6.9

*Question (in brief):* (a) Express the magnetic energy stored in a solenoid in terms of the field B, the area A and the length l. (b) Compare this magnetic energy with the electrostatic energy stored in a capacitor.

**Solution**

(a) The energy stored is U_B = ½LI².

For a solenoid, B = μ₀nI, so I = B/(μ₀n). Also L = μ₀n²Al. Substituting:

U_B = ½ (μ₀n²Al) × (B/(μ₀n))² = ½ × μ₀n²Al × B²/(μ₀²n²)

**U_B = B²Al/(2μ₀)**

(b) Al is the volume of the solenoid, where the field exists. The **magnetic energy per unit volume** (magnetic energy density) is

**u_B = U_B/(Al) = B²/(2μ₀)** (Eq. 6.18)

For a parallel-plate capacitor, Chapter 2 gave the electrostatic energy density

u_E = ½ε₀E²

**Comparison:** in both cases the energy density is **proportional to the square of the field strength**. Although these formulas were derived for a solenoid and a parallel-plate capacitor, they hold **generally**, for any region of space where a magnetic or an electric field exists.

## 6.8 AC Generator

Electromagnetic induction is used on a huge scale to produce **alternating current (ac)**. The modern ac generator was developed by **Nikola Tesla**. Today a single generator in a power station can have an output of around 100 MW.

### Principle

In this device the flux through a coil is changed by **changing its orientation** in a magnetic field. If the area vector **A** of the coil makes angle θ with **B**, the effective area facing the field is A cos θ. Rotating the coil continuously changes θ, and so the flux, and so an emf is induced. This is the "change θ" method of Section 6.4. The generator converts **mechanical energy into electrical energy**.

### Construction

- **Armature (coil):** a coil of N turns, each of area A, mounted on a **rotor shaft**.
- **Field:** a uniform magnetic field **B**, provided by magnets (pole pieces N and S).
- **Axis of rotation:** perpendicular to **B**. The coil is turned by some external mechanical means (water, steam, wind, a hand crank, pedals).
- **Slip rings and brushes:** the two ends of the coil are joined to two metal **slip rings** that turn with the shaft. Two fixed carbon or metal **brushes** press against the rings and connect the rotating coil to the external circuit (the load).

![Schematic of an AC generator: a coil rotating about an axis perpendicular to the field between N and S poles, its ends joined through slip rings and brushes to a load, and the resulting sinusoidal emf ε = NBAω sin ωt with peak value ε₀ = NBAω](diagrams/c12-physics/ch06-ac-generator.svg)

### Expression for the emf

Let the coil rotate at constant angular speed ω, and take θ = 0 at t = 0 (area vector along **B**). At time t,

θ = ωt

The flux through one turn is

Φ_B = BA cos θ = BA cos ωt

By Faraday's law, the emf in the N-turn coil is

ε = −N dΦ_B/dt = −NBA × d(cos ωt)/dt = −NBA(−ω sin ωt)

**ε = NBAω sin ωt** (Eq. 6.19)

The **maximum (peak) emf** occurs when sin ωt = ±1:

**ε₀ = NBAω**, so **ε = ε₀ sin ωt** (Eq. 6.20)

Since ω = 2πν, where ν is the frequency of rotation,

**ε = ε₀ sin 2πνt** (Eq. 6.21)

### How the emf varies during one rotation

| Angle θ = ωt | Position of coil | Flux | Rate of change of flux | emf |
|---|---|---|---|---|
| 0° | plane of coil ⟂ **B** (area vector ∥ **B**) | maximum, BA | zero | **0** |
| 90° | plane of coil ∥ **B** | zero | maximum | **+ε₀** (maximum) |
| 180° | plane ⟂ **B** again (area vector reversed) | −BA (maximum magnitude) | zero | **0** |
| 270° | plane ∥ **B** again | zero | maximum (opposite sense) | **−ε₀** |
| 360° | back to start | BA | zero | 0 |

Key idea: the emf is **largest when the flux is zero** and **zero when the flux is largest**, because the emf depends on how fast the flux is changing, not on its value. At 90° and 270° the coil sides cut across the field lines most rapidly.

The polarity of the emf reverses every half turn, so the current in the external circuit reverses direction periodically: it is an **alternating current**. The emf varies **sinusoidally** with time, between +ε₀ and −ε₀, completing one cycle per rotation.

### Generators in practice

- In **hydroelectric** generators, falling water turns the turbine that rotates the coil.
- In **thermal** generators, steam produced by burning coal or other fuels turns the turbine.
- In **nuclear** power stations, heat from nuclear fission produces the steam.
- Modern large generators produce up to about **500 MW**. In most of them the **electromagnets rotate** while the coils (the armature) remain **stationary**; only the relative motion matters.
- The frequency of mains ac is **50 Hz in India** (and 60 Hz in the USA).

### Example 6.10

*Question (in brief):* A student pedals a stationary bicycle whose pedals are coupled to a 100-turn coil of area 0.10 m². The coil turns at half a revolution per second in a uniform field of 0.01 T perpendicular to its axis of rotation. Find the maximum voltage generated.

**Solution**

N = 100, A = 0.10 m², B = 0.01 T, ν = 0.5 Hz, so ω = 2πν = π rad/s.

ε₀ = NBAω = 100 × 0.01 × 0.10 × 2π × 0.5

ε₀ = 0.1 × π = **0.314 V**

So a person pedalling at this rate produces only a fraction of a volt; to make useful power, generators use strong fields, many turns and fast rotation. (NCERT encourages you to think about other ways of generating electricity in this spirit.)

## Summary

1. **Magnetic flux** through a surface of area A in a uniform field B is Φ_B = **B** · **A** = BA cos θ, where θ is the angle between **B** and the normal to the surface. Its SI unit is the weber (1 Wb = 1 T m²).
2. **Faraday's law:** the emf induced in a coil equals the rate of change of magnetic flux linked with it. For N closely wound turns, ε = −N dΦ_B/dt. Flux can be changed by changing B, the area A, or the angle θ.
3. **Lenz's law:** the induced emf (and current) always has a direction that opposes the change in flux causing it. This is why there is a minus sign in Faraday's law, and it follows from conservation of energy.
4. A rod of length l moving with speed v perpendicular to a uniform field B (and to its own length) has a **motional emf** ε = Blv across its ends. It can be explained by the Lorentz force on the free charges in the rod.
5. A **changing magnetic field** produces an **electric field**; this is how an emf arises in a stationary conductor.
6. **Inductance** is the flux linkage per unit current: NΦ = LI (self) or N₁Φ₁ = MI₂ (mutual). It depends on the geometry and the medium. Unit: henry (H); dimensions [M L² T⁻² A⁻²].
7. A changing current in one coil induces an emf in a neighbouring coil: ε₁ = −M dI₂/dt. The **mutual inductance** is symmetric, M₁₂ = M₂₁. For coaxial solenoids M = μ₀n₁n₂πr₁²l (multiply by μᵣ for a core).
8. A changing current in a coil induces a **back emf** in the coil itself: ε = −L dI/dt. For a long solenoid with a core of relative permeability μᵣ, **L = μᵣμ₀n²Al**. The energy stored in an inductor is **½LI²**, and the magnetic energy density is **B²/(2μ₀)**.
9. In an **AC generator**, a coil of N turns and area A rotating at angular speed ω in a field B produces ε = NBAω sin ωt, an alternating emf of peak value ε₀ = NBAω. Mechanical energy is converted into electrical energy.

### Points to ponder

1. Electricity and magnetism are deeply connected. A current (moving charges) produces a magnetic field; conversely, a magnet moving relative to a circuit produces an emf and, in a closed circuit, a current.
2. In a **closed** circuit the induced current flows in the direction that conservation of energy demands (Lenz's law). In an **open** circuit there is still an emf across its ends; Faraday's law tells us how this emf is linked to the rate of change of flux.
3. There is a striking symmetry: a **moving charge in a steady magnetic field** feels a force (motional emf), and a **stationary charge in a changing magnetic field** also feels a force (induced electric field). Both give the same Faraday's law. This hints that the theory of relativity lies behind Faraday's law: what one observer calls a magnetic effect, another moving observer may see partly as an electric effect.

## Key formulas

| Quantity | Formula | Notes |
|---|---|---|
| Magnetic flux (uniform B) | Φ_B = **B** · **A** = BA cos θ | θ between **B** and normal; unit Wb = T m² |
| Magnetic flux (general) | Φ_B = Σ **B**ᵢ · Δ**A**ᵢ → ∫ **B** · d**A** | scalar |
| Faraday's law | ε = −dΦ_B/dt; for N turns ε = −N dΦ_B/dt | minus sign = Lenz's law |
| Induced current | I = ε/R (magnitudes) | R = resistance of circuit |
| Charge flowing | q = NΔΦ_B/R (magnitudes) | independent of how fast the flux changes |
| Motional emf (straight rod) | ε = Blv | l, v, B mutually perpendicular |
| Rod rotating about one end | ε = ½BωR² = ½BR²(2πν) | spokes of a wheel are in parallel |
| Mutual inductance | N₁Φ₁ = MI₂; ε₁ = −M dI₂/dt | M₁₂ = M₂₁ |
| M of coaxial solenoids | M = μᵣμ₀n₁n₂πr₁²l | r₁ = radius of inner solenoid |
| M of concentric coils (r₁ ≪ r₂) | M = μ₀πr₁²/(2r₂) | Example 6.8 |
| Self-inductance | NΦ_B = LI; ε = −L dI/dt | back emf |
| L of long solenoid | L = μᵣμ₀n²Al = μᵣμ₀N²A/l | grows as N² |
| Two coils | ε₁ = −L₁ dI₁/dt − M₁₂ dI₂/dt | |
| Energy in an inductor | U = ½LI² | like ½mv² |
| Magnetic energy density | u_B = B²/(2μ₀) | compare u_E = ½ε₀E² |
| AC generator | ε = NBAω sin ωt = ε₀ sin 2πνt | ε₀ = NBAω |
| Units | 1 Wb = 1 T m²; 1 H = 1 Wb A⁻¹ = 1 V s A⁻¹ | [L] = [M L² T⁻² A⁻²] |

## Common mistakes

- **Thinking a strong field alone induces a current.** Only a **change** in flux induces an emf. A loop at rest in a huge constant field has no induced current.
- **Using θ as the angle with the plane.** In Φ = BA cos θ, θ is the angle between **B** and the **normal** (area vector). If the field lies in the plane of the loop, Φ = 0, not BA.
- **Forgetting the factor 2 when a coil is flipped.** Turning a coil through 180° changes its flux from +BA to −BA, a change of **2BA** per turn (Example 6.3).
- **Forgetting N.** For a coil of N turns, use the flux linkage NΦ.
- **Saying the induced current opposes the flux.** It opposes the **change** in flux. If the flux is decreasing, the induced field is in the **same** direction as the original field.
- **Adding emfs of parallel spokes.** All spokes of a wheel join axle to rim, so they are in parallel; the emf is that of one spoke (Example 6.7).
- **Using ε = Blv for a rotating rod.** Different points move at different speeds; integrate (or use average speed ωR/2) to get ½BωR².
- **Using r₂ instead of r₁ in M for coaxial solenoids.** The flux of the inner solenoid exists only within radius r₁, so M = μ₀n₁n₂π**r₁**²l in both directions.
- **Confusing peak emf position in a generator.** The emf is maximum when the coil's **plane is parallel** to B (flux zero) and zero when the plane is perpendicular to B (flux maximum).
- **Mixing up rev/s and rad/s.** ω = 2πν; 120 rev/min = 2 rev/s = 4π rad/s.
- **Gauss to tesla.** 1 G = 10⁻⁴ T.
- **Thinking an open circuit has no emf.** An emf is still induced across the open ends; only the current is zero.

## NCERT exercise solutions

**6.1** Predict the direction of the induced current in each of the six situations shown in NCERT Fig. 6.15 (a) to (f). (The figures show bar magnets moving towards or away from coils, coils whose current is changed by a rheostat or a key, and a loop placed with field lines in its plane.)

*Method used for every part:* (1) find the direction of the field through the loop; (2) decide whether the flux is increasing or decreasing; (3) the induced current produces a field opposing an increase or supporting a decrease; (4) use the right-hand rule to turn that field into a sense of circulation, and read it off with the letters on the figure. A handy form: the face of a coil towards an approaching pole becomes a like pole; the face towards a receding pole becomes an unlike pole.

(a) A magnet's south pole moves towards the coil. The face of the coil nearest it must become a **south** pole to repel it, so the current is **clockwise as seen from the magnet**. In the figure's lettering, the current flows along **q → r → p → q** (qrpq).

(b) A magnet is moving between two coils, approaching one and receding from the other. In the coil being approached, the near face becomes a like pole (repulsion); in the coil being left behind, the near face becomes an unlike pole (attraction). This gives current along **p → r → q** in coil pq and along **y → x → z** in coil xyz.

(c) Two coaxial loops; the current in one loop is being **increased** (rheostat setting changed). The flux through the second loop increases, so its induced current flows **opposite** to the current in the first loop. In the figure this is along **y → z → x → y** (yzxy).

(d) Similar arrangement, with the current in the primary changing the other way; the induced current is along **z → y → x → z** (zyxz).

(e) At the instant the key is pressed, current in the left coil grows from zero, so the flux through the right coil increases and the induced current opposes it: it flows along **x → r → y → x** (xryx). (When the key is released, it would flow the other way.)

(f) The field lines of the current-carrying wire lie **in the plane of the loop**, so the flux through the loop is zero and stays zero. **No current is induced.**

**6.2** Use Lenz's law to find the direction of the induced current in NCERT Fig. 6.16 when (a) a wire of irregular shape is pulled into a circular loop, (b) a circular loop is pulled into a narrow straight wire.

(a) For a given length of wire, a **circle encloses the largest area**. As the irregular loop becomes circular, its area and hence the flux through it **increase**. The induced current flows so as to produce a field opposite to the applied field inside the loop. In the figure this is along **a → d → c → b** (adcb).

(b) As the circle is squeezed into a narrow wire, its area falls towards zero, so the flux **decreases**. The induced current flows so as to produce a field in the same direction as the applied field, trying to keep the flux up. In the figure this is along **a′ → d′ → c′ → b′** (a′d′c′b′).

**6.3** A long solenoid with 15 turns per cm has a small loop of area 2.0 cm² placed inside it, normal to its axis. The current in the solenoid changes steadily from 2.0 A to 4.0 A in 0.1 s. Find the emf induced in the loop while the current changes.

*Given:* n = 15 turns/cm = 1500 turns/m; A = 2.0 cm² = 2.0 × 10⁻⁴ m²; dI/dt = (4.0 − 2.0)/0.1 = 20 A s⁻¹.

Field inside the solenoid: B = μ₀nI. The loop is normal to the axis, so the flux through it is Φ = BA = μ₀nIA.

|ε| = dΦ/dt = μ₀nA (dI/dt)
= 4π × 10⁻⁷ × 1500 × 2.0 × 10⁻⁴ × 20
= 7.54 × 10⁻⁶ V

**Induced emf ≈ 7.5 × 10⁻⁶ V (7.5 μV).**

**6.4** A rectangular wire loop of sides 8 cm and 2 cm, with a small cut in it, moves out of a region of uniform magnetic field of 0.3 T directed normal to the loop. Find the emf across the cut if the velocity (1 cm s⁻¹) is normal to (a) the longer side, (b) the shorter side. How long does the induced voltage last in each case?

While the loop is leaving the field, only one side cuts across the boundary; the emf is ε = Blv, where l is the side **parallel** to the boundary (perpendicular to v).

v = 1 cm/s = 0.01 m/s; B = 0.3 T.

(a) Velocity normal to the **longer** side, so the longer side (l = 8 cm = 0.08 m) is the one along the boundary:
ε = 0.3 × 0.08 × 0.01 = **2.4 × 10⁻⁴ V**
The loop has to move a distance equal to its shorter side (2 cm) to leave completely:
time = 2 cm ÷ 1 cm s⁻¹ = **2 s**

(b) Velocity normal to the **shorter** side (l = 2 cm = 0.02 m):
ε = 0.3 × 0.02 × 0.01 = **6 × 10⁻⁵ V**
The loop must move 8 cm to leave the field:
time = 8 cm ÷ 1 cm s⁻¹ = **8 s**

(Check: in both cases the total flux change is the same, BA = 0.3 × 0.08 × 0.02 = 4.8 × 10⁻⁴ Wb, and emf × time = 4.8 × 10⁻⁴ V s in each case.)

**6.5** A metal rod 1.0 m long rotates at 400 rad s⁻¹ about an axis normal to the rod through one end. The other end touches a circular metal ring. A uniform field of 0.5 T parallel to the axis is present everywhere. Find the emf between the centre and the ring.

The rod is like the spoke in Example 6.6, with R = 1.0 m, ω = 400 rad/s, B = 0.5 T.

ε = ½BωR² = ½ × 0.5 × 400 × (1.0)² = **100 V**

(Alternatively: average speed of the rod = ωR/2 = 200 m/s, so ε = B × l × v_avg = 0.5 × 1.0 × 200 = 100 V.)

**6.6** A horizontal straight wire 10 m long, running east–west, falls at 5.0 m s⁻¹ at right angles to the horizontal component of the Earth's field, 0.30 × 10⁻⁴ Wb m⁻². (a) What is the instantaneous emf induced in the wire? (b) What is its direction? (c) Which end of the wire is at the higher potential?

(a) The wire (east–west), its velocity (vertically down) and the horizontal field (south to north) are mutually perpendicular, so

ε = Blv = 0.30 × 10⁻⁴ × 10 × 5.0 = **1.5 × 10⁻³ V**

(b) Use the force on a positive charge, **F** = q(**v** × **B**). Take east = x, north = y, up = z. Then **v** = −v ẑ (down) and **B** = B ŷ (north).
**v** × **B** ∝ (−ẑ) × ŷ = −(ẑ × ŷ) = −(−x̂) = +x̂, i.e. towards the **east**.
So positive charges are pushed east: the emf is directed **from west to east** along the wire.

(c) Positive charge accumulates at the east end, so the **eastern end is at the higher potential**.

**6.7** The current in a circuit falls from 5.0 A to 0.0 A in 0.1 s. If the average induced emf is 200 V, estimate the self-inductance of the circuit.

|ε| = L |ΔI/Δt|

ΔI/Δt = (0 − 5.0)/0.1 = −50 A s⁻¹, magnitude 50 A s⁻¹.

L = |ε| ÷ |ΔI/Δt| = 200 ÷ 50 = **4 H**

**6.8** A pair of adjacent coils has a mutual inductance of 1.5 H. The current in one coil changes from 0 to 20 A in 0.5 s. What is the change in flux linkage with the other coil?

Flux linkage of the second coil: NΦ = MI.

Δ(NΦ) = M ΔI = 1.5 × (20 − 0) = **30 Wb**

(The time 0.5 s is not needed for the change in flux linkage; it would give the average induced emf, M ΔI/Δt = 1.5 × 20/0.5 = 60 V.)

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** A bar magnet is dropped, north pole downwards, along the vertical axis of a fixed horizontal copper ring. Explain why the magnet falls with an acceleration less than g both while it approaches the ring and after it has passed through. What changes if the ring has a narrow cut in it?

::: solve
Step: As the magnet approaches from above, the downward flux through the ring increases; after it passes, the downward flux through the ring decreases.
Step: By Lenz's law the induced current opposes each change: while approaching, the top face of the ring becomes a north pole and repels the falling north pole.
Step: After the magnet passes, its south pole (top end) is receding below; the lower face of the ring becomes a north pole and attracts that south pole upwards.
Step: Both forces act upwards, so the net acceleration is less than g. With a cut, an emf still appears but no current flows, so there is no magnetic force and the magnet falls freely.
Answer: The falling magnet changes the flux through the ring, so a current is induced. By Lenz's law this current always opposes the motion that causes it. While the north pole approaches, the upper face of the ring acts as a north pole and repels it; after the magnet passes, the ring's lower face acts as a north pole and attracts the departing south pole back up. In both stages the magnetic force on the magnet is upward, so its acceleration is below g. If the ring is cut, an emf is induced but no current flows, so no opposing force acts and the magnet falls with acceleration g.
:::

**Q2.** An air-cored solenoid is 0.50 m long, has 500 turns and a cross-sectional area of 4.0 cm². Find (a) its self-inductance, (b) the magnetic energy stored when it carries 2.0 A, and (c) the average back emf if this current is switched off uniformly in 10 ms.

::: solve
Step: n = N/l = 500/0.50 = 1000 turns per metre; A = 4.0 × 10⁻⁴ m².
Step: L = μ₀n²Al = 4π × 10⁻⁷ × (1000)² × 4.0 × 10⁻⁴ × 0.50 = 2.51 × 10⁻⁴ H.
Step: U = ½LI² = ½ × 2.51 × 10⁻⁴ × (2.0)² = 5.03 × 10⁻⁴ J.
Step: |ε| = L ΔI/Δt = 2.51 × 10⁻⁴ × (2.0/0.010) = 2.51 × 10⁻⁴ × 200 = 5.0 × 10⁻² V.
Answer: The solenoid has 1000 turns per metre, so its self-inductance is L = μ₀n²Al ≈ 2.5 × 10⁻⁴ H (0.25 mH). With a current of 2.0 A, the energy stored in its magnetic field is ½LI² ≈ 5.0 × 10⁻⁴ J. When the current is cut off uniformly in 10 ms, the rate of change of current is 200 A s⁻¹, so the average back emf is L × 200 ≈ 5.0 × 10⁻² V (about 50 mV). By Lenz's law this emf acts in the direction of the original current, trying to keep it flowing.
:::

### Long answer question (5 marks)

**Q3.** Describe the principle and construction of an AC generator and derive the expression for the emf it produces. A generator coil of 50 turns, each of area 0.020 m², rotates at 3000 revolutions per minute about an axis perpendicular to a uniform field of 0.25 T. Find the peak emf, and the emf at the instant when the plane of the coil makes an angle of 30° with the field.

::: solve
Step: Principle: rotating a coil in a uniform field changes the angle between its area vector and B, so the flux BA cos θ changes and an emf is induced (Faraday's law).
Step: Construction: an N-turn armature coil on a shaft between magnetic poles, axis perpendicular to B, ends joined to slip rings; fixed brushes connect the rings to the load.
Step: With θ = ωt, flux per turn is BA cos ωt; so ε = −N d(BA cos ωt)/dt = NBAω sin ωt = ε₀ sin ωt, with ε₀ = NBAω.
Step: 3000 rpm = 50 rev/s, so ω = 2π × 50 = 314 rad/s; ε₀ = 50 × 0.25 × 0.020 × 314 = 78.5 V.
Step: Plane at 30° to B means the area vector is at θ = 60° to B, so ε = ε₀ sin 60° = 78.5 × 0.866 ≈ 68 V.
Answer: An AC generator works on electromagnetic induction. When a coil rotates in a magnetic field, the angle θ between its area vector and the field keeps changing, so the flux through it, BA cos θ, changes continuously and an emf is induced. The machine converts the mechanical energy used to turn the coil into electrical energy.
Answer: It consists of an armature coil of N turns, each of area A, mounted on a rotor shaft between the poles of a strong magnet, with the axis of rotation perpendicular to the field B. The two ends of the coil are joined to slip rings that rotate with it, and fixed brushes pressing on the rings lead the current to the external circuit. If the coil turns at constant angular speed ω and θ = 0 at t = 0, the flux per turn is Φ = BA cos ωt. Faraday's law gives ε = −N dΦ/dt = NBAω sin ωt, which we write as ε = ε₀ sin ωt with peak value ε₀ = NBAω. The emf is zero when the plane of the coil is perpendicular to B (flux maximum) and largest when the plane is parallel to B (flux zero); it reverses every half turn, giving alternating current of frequency equal to the rotation frequency.
Answer: For the given coil, 3000 rpm is 50 rev/s, so ω = 100π ≈ 314 rad/s. The peak emf is ε₀ = 50 × 0.25 × 0.020 × 314 ≈ 78.5 V. When the plane of the coil makes 30° with B, its normal makes 60° with B, so the instantaneous emf is ε₀ sin 60° ≈ 68 V. The output alternates at 50 Hz, the mains frequency in India.
:::

## Practice questions

1. (1 mark) Write the SI unit of self-inductance and express it in terms of the base units kg, m, s and A.
2. (1 mark) A circular loop is placed so that its plane is parallel to a uniform magnetic field. What is the magnetic flux through it?
3. (2 marks) The flux through a coil varies with time as Φ = (5t² + 3t + 2) mWb, with t in seconds. Find the magnitude of the induced emf at t = 2 s.
4. (2 marks) The current in a 40 mH inductor falls from 4 A to 1 A in 2 ms. Find the average self-induced emf and state its direction relative to the current.
5. (2 marks) Why does a spark often appear across the contacts of a switch when a circuit containing a large inductor is switched off?
6. (3 marks) A copper rod 0.40 m long rotates at 10 rev/s about an axis through one end, perpendicular to the rod, in a uniform field of 0.50 T parallel to the axis. Find the emf between the ends of the rod.
7. (3 marks) A coil of 200 turns and area 50 cm² is placed with its plane perpendicular to a field of 0.20 T. It is turned through 180° in 0.10 s. The coil's total resistance is 10 Ω. Find the average induced emf, the average current and the charge that flows.
8. (3 marks) Two coaxial solenoids are each 0.50 m long. The inner one has radius 1.0 cm and 2000 turns per metre; the outer has 1000 turns per metre. Find their mutual inductance. What would it become if an iron core of μᵣ = 400 filled the inner solenoid?
9. (5 marks) Derive the expression for the motional emf in a straight conductor moving perpendicular to a uniform magnetic field, using (i) Faraday's law and (ii) the Lorentz force. A rod 25 cm long slides at 4.0 m/s on rails in a field of 0.50 T perpendicular to the plane of the rails; the circuit resistance is 0.50 Ω. Find the emf and the current.
10. (Case-based, 4 marks) An electric guitar pickup has a small permanent magnet wound with a coil of about 4000 turns. The magnet magnetises the steel string just above it. When the string vibrates, the magnetised part of the string moves towards and away from the coil, and a small emf is produced in the coil and sent to an amplifier.
    (i) Why is an emf induced in the coil only while the string vibrates?
    (ii) Would this pickup work with nylon strings? Why?
    (iii) How is the frequency of the induced emf related to the vibration of the string?
    (iv) If the flux through each turn changes by 2.0 × 10⁻⁷ Wb in 1.0 ms, find the average emf.

### Answers

1. The henry (H). From ε = L dI/dt, 1 H = 1 V s A⁻¹ = 1 kg m² s⁻² A⁻² (dimensions [M L² T⁻² A⁻²]).
2. **Zero**, because the area vector is perpendicular to B (θ = 90°, cos 90° = 0).
3. dΦ/dt = (10t + 3) mWb s⁻¹. At t = 2 s: 10 × 2 + 3 = 23 mWb s⁻¹. So |ε| = **23 mV = 0.023 V**.
4. |ε| = L |ΔI/Δt| = 0.040 × (3/0.002) = 0.040 × 1500 = **60 V**. The current is decreasing, so by Lenz's law the emf acts **in the same direction as the current**, trying to keep it from falling.
5. Opening the switch makes the current fall to zero in a very short time, so dI/dt is very large. The back emf L dI/dt is then very large (it tries to keep the current going). This large voltage appears across the small gap between the separating contacts, ionises the air and produces a spark. The energy ½LI² stored in the inductor is released in the spark.
6. ω = 2π × 10 = 20π rad/s. ε = ½BωR² = ½ × 0.50 × 20π × (0.40)² = 0.8π ≈ **2.5 V**.
7. A = 50 × 10⁻⁴ = 5.0 × 10⁻³ m². Change of flux linkage = 2NBA = 2 × 200 × 0.20 × 5.0 × 10⁻³ = 0.40 Wb. Average emf = 0.40/0.10 = **4.0 V**. Average current = 4.0/10 = **0.40 A**. Charge = I × Δt = 0.40 × 0.10 = **0.040 C** (equal to ΔΦ_total/R = 0.40/10).
8. M = μ₀n₁n₂πr₁²l = 4π × 10⁻⁷ × 2000 × 1000 × π × (0.010)² × 0.50 ≈ **3.9 × 10⁻⁴ H** (0.39 mH). With the iron core, M = μᵣ × this = 400 × 3.95 × 10⁻⁴ ≈ **0.16 H**.
9. (i) Let the rod of length l slide on rails so that the enclosed area is lx. Flux Φ = Blx; as the rod moves, |dx/dt| = v, so |ε| = dΦ/dt = Blv. (ii) Each free charge q in the rod moves with velocity v in field B and feels a force qvB along the rod. Work done in moving it along the length l is qvBl, so emf = work per unit charge = Blv. Numerically, ε = 0.50 × 0.25 × 4.0 = **0.50 V**, and I = 0.50/0.50 = **1.0 A**. The direction of the current is such that the field it produces inside the circuit opposes the change in flux (Lenz's law).
10. (i) Only a **changing** flux induces an emf. When the string is at rest, the flux through the coil is constant; when it vibrates, the magnetised string moves closer and farther, so the flux changes. (ii) **No.** Nylon is not magnetised by the magnet, so its vibration does not change the flux through the coil, and no emf is produced. (iii) The flux rises and falls once in each vibration, so the emf alternates at the **same frequency** as the string's vibration; this is why the amplified sound has the pitch of the note played. (iv) |ε| = NΔΦ/Δt = 4000 × 2.0 × 10⁻⁷ / 1.0 × 10⁻³ = **0.80 V**.
