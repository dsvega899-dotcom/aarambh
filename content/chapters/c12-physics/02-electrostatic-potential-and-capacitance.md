---
title: Electrostatic Potential and Capacitance
chapter: 2
summary: Electrostatic potential and potential energy, potential of a point charge, dipole and charge systems, equipotential surfaces, conductors, dielectrics and polarisation, capacitors, their combinations and stored energy. NCERT Class 12 Physics, Chapter 2, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Physics Part I, Class 12, Chapter 2, current rationalised book), in book order:

- ✅ 2.1 Introduction · conservative nature of the electrostatic force, potential energy difference, zero of potential energy at infinity
- ✅ 2.2 Electrostatic Potential · definition, unit (volt), potential difference
- ✅ 2.3 Potential due to a Point Charge · derivation of V = Q/(4πε₀r), V–r and E–r graphs · Example 2.1
- ✅ 2.4 Potential due to an Electric Dipole · derivation of V = p cos θ/(4πε₀r²), axial and equatorial values, comparison with a single charge
- ✅ 2.5 Potential due to a System of Charges · superposition, continuous distributions, uniformly charged spherical shell · Example 2.2 · Example 2.3
- ✅ 2.6 Equipotential Surfaces · point charge, uniform field, dipole, two equal positive charges
- ✅ 2.6.1 Relation between field and potential · E = −dV/dl
- ✅ 2.7 Potential Energy of a System of Charges · two charges, three charges · Example 2.4
- ✅ 2.8 Potential Energy in an External Field
- ✅ 2.8.1 Potential energy of a single charge · electron volt
- ✅ 2.8.2 Potential energy of a system of two charges in an external field · Example 2.5
- ✅ 2.8.3 Potential energy of a dipole in an external field · U = −**p**·**E** · Example 2.6
- ✅ 2.9 Electrostatics of Conductors · six key results, electrostatic shielding · Example 2.7
- ✅ 2.10 Dielectrics and Polarisation · polar and non-polar molecules, polarisation P, susceptibility, surface bound charge
- ✅ 2.11 Capacitors and Capacitance · C = Q/V, farad, dielectric strength, symbols
- ✅ 2.12 The Parallel Plate Capacitor · C = ε₀A/d, fringing, size of a 1 F capacitor
- ✅ 2.13 Effect of Dielectric on Capacitance · dielectric constant K, permittivity · Example 2.8
- ✅ 2.14 Combination of Capacitors
- ✅ 2.14.1 Capacitors in series
- ✅ 2.14.2 Capacitors in parallel · Example 2.9
- ✅ 2.15 Energy Stored in a Capacitor · U = Q²/(2C) = ½CV² = ½QV, energy density ½ε₀E² · Example 2.10
- ✅ Summary · Points to ponder
- ✅ All NCERT exercise questions solved (Exercises 2.1–2.11)

> **CBSE 2026-27:** This chapter belongs to **Unit I: Electrostatics** (together with Chapter 1, Electric Charges and Fields). Units I and II (Current Electricity) together carry **16 marks** out of the 70-mark theory paper (Units I+II 16; III+IV 17; V+VI 18; VII+VIII 12; IX 7). The syllabus for this chapter covers: electric potential and potential difference; potential due to a point charge, a dipole and a system of charges; equipotential surfaces; potential energy of a system of two point charges and of an electric dipole in an electrostatic field; conductors and insulators, free and bound charges inside a conductor; dielectrics and electric polarisation; capacitors and capacitance; series and parallel combination of capacitors; capacitance of a parallel plate capacitor with and without a dielectric medium between the plates; and energy stored in a capacitor (the CBSE syllabus lists this as formulae only, but the NCERT derivation is given below because it is easy and helps understanding).

## 2.1 Introduction

In mechanics you met two forces that are **conservative**: the spring force and the gravitational force. For a conservative force, the work done in taking a body from one point to another depends only on the two end points, not on the route. Because of this, we can define a **potential energy**. When we raise a stone against gravity, the work we do is stored as gravitational potential energy; when the stone falls back, that energy turns into kinetic energy. The total mechanical energy stays constant.

The Coulomb force between two charges at rest behaves in exactly the same way. Like gravity, it acts along the line joining the two bodies and falls off as 1/r². So the electrostatic force is also conservative, and we can define an **electrostatic potential energy**.

**Setting up the idea.** Place a charge Q at the origin O. It creates a field **E** everywhere around it. Now bring a small test charge q (take Q and q both positive) from a point R to a point P that is nearer to Q. Because Q pushes q away with a repulsive force q**E**, we must apply an external force **F**ₑₓₜ that is equal and opposite to it: **F**ₑₓₜ = −q**E**.

Two conditions are assumed:

1. The test charge q is so small that it does not disturb the charges producing the field. (In reality, the source charges are held in place by some unspecified force.)
2. The charge is moved very slowly (no acceleration), so the external force just balances the electric force at each instant and no kinetic energy is gained.

The work done by the external force from R to P is

W_RP = ∫ from R to P of **F**ₑₓₜ · d**r** = −∫ from R to P of q**E** · d**r**

This work is done against the electrostatic force and gets stored as potential energy. When q reaches P, it has gained potential energy equal to W_RP. If the external force is removed at P, the electric force pushes q back and this stored energy turns into kinetic energy.

Since the work depends only on the end points, we write

**ΔU = U_P − U_R = W_RP**

The work done by the electrostatic field itself in the same move is −W_RP. So the potential energy difference is the work done by an external force in moving the charge (without acceleration) from R to P, which equals the negative of the work done by the electric field.

**Only differences matter.** Equation ΔU = W_RP fixes only the *difference* of potential energy. If we add the same constant α to U at every point, U_P − U_R is unchanged. So we have freedom to choose where U is zero. The convenient choice is **U = 0 at infinity**. With R taken at infinity,

**U_P = W_∞P** = work done by an external force in bringing the charge q from infinity to P, slowly.

## 2.2 Electrostatic Potential

The work W_RP above is proportional to the test charge q: double q and the force doubles, so the work doubles. It is therefore useful to divide by q. The result depends only on the field (that is, on the source charges) and on the positions of R and P, not on the test charge. This "work per unit test charge" is the **electrostatic potential** V.

Potential difference between P and R:

**V_P − V_R = (U_P − U_R)/q**

Here V_P and V_R are the potentials at P and R. As with potential energy, only differences of potential are physically meaningful. Choosing V = 0 at infinity, we get the definition:

> **Electrostatic potential at a point** is the work done by an external force in bringing a **unit positive charge** from infinity to that point, without acceleration (so that it gains no kinetic energy).

So, V_P = W_∞P / q.

Equivalently, the work done by an external force in bringing a charge q from infinity to a point P equals qV_P, and this is the potential energy of q at P.

- Potential is a **scalar**.
- **SI unit:** volt (V). **1 V = 1 J C⁻¹.** The potential at a point is 1 volt if 1 joule of work is needed to bring 1 coulomb of positive charge from infinity to it.
- Dimensions: [M L² T⁻³ A⁻¹].
- Potential difference V_P − V_R is the work done per unit positive charge in carrying it from R to P against the field.

Picture this as NCERT's Fig. 2.3: a unit positive test charge is carried from far away (infinity) along any path to P against the repulsion of a positive source charge Q; the work done is V_P.

## 2.3 Potential due to a Point Charge

Take a point charge Q at the origin (assume Q > 0 first). We want V at a point P at distance r from Q.

Bring a unit positive test charge from infinity to P along the radial line. Since the work is path-independent, the radial path is as good as any. At an intermediate point P′ at distance r′ from Q, the electric force on the unit charge is

F = Q/(4πε₀r′²), directed radially outward (along r̂′).

The external force must be equal and opposite. Moving from r′ to r′ + Δr′, the work done by the external force is

ΔW = −[Q/(4πε₀r′²)] Δr′

(The negative sign appears because the charge moves inward, so Δr′ is negative, and the work done against the repulsion comes out positive.)

Total work from r′ = ∞ to r′ = r:

W = −∫ from ∞ to r of Q/(4πε₀r′²) dr′ = [Q/(4πε₀r′)] from ∞ to r = Q/(4πε₀r)

So the potential due to a point charge is

**V(r) = Q/(4πε₀r) = (1/4πε₀)·(Q/r)**

Notes:

- The result holds for **any sign of Q**. For a negative Q, V is negative: an external force has to do negative work (the charge is pulled in by attraction), i.e. we must hold it back.
- V depends only on r, so it is the same at all points on a sphere centred on Q: the potential of a point charge is **spherically symmetric**.
- The same formula gives the potential **outside a uniformly charged spherical shell**, at distance r from its centre, because outside the shell the field is the same as that of a point charge at the centre.

**Graphs (NCERT Fig. 2.4).** If you plot both V and E against r for a positive point charge, V falls as 1/r while |E| falls faster, as 1/r². Both curves fall from very large values near the charge towards zero far away, but the E curve drops more steeply. (Quick check: at r = 2r₀, V is half its value at r₀, while E is a quarter.)

### Example 2.1

**Question (restated):** (a) Find the potential at a point P that is 9 cm from a charge of 4 × 10⁻⁷ C. (b) From this, find the work needed to bring a charge of 2 × 10⁻⁹ C from infinity to P. Does the answer depend on the path?

**Solution:**

(a) V = (1/4πε₀)(Q/r) = 9 × 10⁹ × (4 × 10⁻⁷)/(0.09) = (3600)/(0.09) V

**V = 4 × 10⁴ V**

(b) W = qV = 2 × 10⁻⁹ × 4 × 10⁴ = **8 × 10⁻⁵ J**

No, the work does not depend on the path. The electrostatic force is conservative, so for any route from infinity to P the work is the same. (Any path can be broken into tiny radial and tiny circular-arc pieces; the arc pieces need no work because the force is radial, and the radial pieces always add up to the same total.)

## 2.4 Potential due to an Electric Dipole

An electric dipole is a pair of charges +q and −q separated by a small distance 2a. Its **dipole moment** **p** has magnitude p = q × 2a and points from −q to +q.

Put the centre of the dipole at the origin. Let P be a point at distance r from the centre, with the line OP making angle θ with **p**. Let r₁ be the distance of P from +q and r₂ its distance from −q.

By superposition, the potential at P is

V = (1/4πε₀)(q/r₁ − q/r₂)

**Finding r₁ and r₂.** From the geometry (cosine rule),

r₁² = r² + a² − 2ar cos θ
r₂² = r² + a² + 2ar cos θ

For a point far away compared to the dipole size (r ≫ a), keep only terms of first order in a/r:

r₁² ≈ r²(1 − 2a cos θ/r), r₂² ≈ r²(1 + 2a cos θ/r)

Taking the inverse square root and using the binomial approximation (1 + x)ⁿ ≈ 1 + nx for small x:

1/r₁ ≈ (1/r)(1 + a cos θ/r)
1/r₂ ≈ (1/r)(1 − a cos θ/r)

Substituting:

V = (q/4πε₀)·(1/r)·(2a cos θ/r) = (2qa cos θ)/(4πε₀r²)

Since p = 2qa,

**V = p cos θ/(4πε₀r²) = (**p**·r̂)/(4πε₀r²)**, valid for r ≫ a

where r̂ is the unit vector along the position vector OP. This is exact for an **ideal (point) dipole**, where a → 0 and q → ∞ with p fixed.

**Special cases:**

| Position of P | θ | Potential |
|---|---|---|
| On the axis, on the +q side | 0° | V = +p/(4πε₀r²) |
| On the axis, on the −q side | 180° | V = −p/(4πε₀r²) |
| On the equatorial plane | 90° | **V = 0** |

**How a dipole differs from a single charge:**

1. The dipole potential depends not only on r but also on the angle θ between **p** and the position vector. It is not spherically symmetric; it is axially symmetric (unchanged if you rotate about the dipole axis).
2. At large distances the dipole potential falls off as **1/r²**, faster than the 1/r of a single charge. (The field of a dipole likewise falls as 1/r³, versus 1/r² for a single charge.)

## 2.5 Potential due to a System of Charges

Suppose charges q₁, q₂, …, qₙ are at distances r₁P, r₂P, …, rₙP from a point P. Potential is a scalar and the work done in bringing a unit charge is the sum of the works done against each charge's field separately (this is the **superposition principle**). So

**V = (1/4πε₀)(q₁/r₁P + q₂/r₂P + … + qₙ/rₙP) = (1/4πε₀) Σ qᵢ/rᵢP**

This is an **algebraic** sum: signs of charges matter, but no directions are involved. That makes potential much easier to compute than field.

**Continuous distribution.** For a charge distribution with volume charge density ρ(**r**), divide it into small volume elements ΔV, each holding charge ρΔV, and add up their contributions:

V = (1/4πε₀) ∫ ρ dV / r, where r is the distance of each element from P.

**Uniformly charged spherical shell** (charge q, radius R). Using the field results from Chapter 1:

- **Outside (r ≥ R):** V = q/(4πε₀r), as if all the charge were at the centre.
- **Inside (r ≤ R):** the field is zero, so no work is needed to move a test charge inside. The potential is therefore **constant** inside and equal to its value on the surface: **V = q/(4πε₀R)**.

### Example 2.2

**Question (restated):** Charges 3 × 10⁻⁸ C and −2 × 10⁻⁸ C are 15 cm apart. At what point(s) on the line joining them is the potential zero? Take V = 0 at infinity.

**Solution:** Put the positive charge at the origin O and the negative charge at x = 15 cm on the x-axis.

*Point between the charges,* at distance x (in metres) from O:

(1/4πε₀)[3 × 10⁻⁸/x − 2 × 10⁻⁸/(0.15 − x)] = 0

⇒ 3/x = 2/(0.15 − x) ⇒ 3(0.15 − x) = 2x ⇒ 0.45 = 5x ⇒ **x = 0.09 m = 9 cm**

*Point outside, beyond the negative charge,* at distance x from O (x > 15 cm):

3/x = 2/(x − 0.15) ⇒ 3x − 0.45 = 2x ⇒ **x = 0.45 m = 45 cm**

(There is no zero to the left of the positive charge: there a point is always closer to the bigger positive charge, so the positive term wins.)

**Answer: V = 0 at 9 cm and at 45 cm from the positive charge, both on the side of the negative charge.**

The formula for V used here assumed V = 0 at infinity, which is why the question states that choice.

### Example 2.3

NCERT Fig. 2.8 shows (a) the radial field lines of a positive point charge, with point P nearer to the charge than point Q on the same line, and (b) the inward field lines of a negative point charge, with point A nearer to the charge than point B.

**Question (restated):** (a) What are the signs of V_P − V_Q and V_B − V_A? (b) What is the sign of the potential energy difference of a small negative charge between Q and P, and between A and B? (c) What is the sign of the work done by the field in moving a small positive charge from Q to P? (d) What is the sign of the work done by an external agency in moving a small negative charge from B to A? (e) Does the kinetic energy of a small negative charge rise or fall as it goes from B to A?

**Solution:**

(a) For a point charge, V ∝ 1/r. With the positive charge, P is closer, so V_P > V_Q: **V_P − V_Q is positive.** With the negative charge, V = −(constant)/r, so the potential is more negative closer in. A is closer, so V_A is more negative than V_B, i.e. V_B > V_A: **V_B − V_A is positive.**

(b) Potential energy of a charge q is qV. For a small negative charge, the higher the potential, the lower the energy. Since V_P > V_Q, a negative charge has U_Q > U_P, so **U_Q − U_P is positive** (equivalently, a negative charge is attracted towards the positive charge, so it has less energy at P). Since V_A < V_B, it has U_A > U_B, so **U_A − U_B is positive.**

(c) Moving a positive charge from Q to P (towards the positive source) is against the repulsion. An external agent has to do positive work, so **the field does negative work.**

(d) Moving a negative charge from B to A means pushing it towards the negative source charge against repulsion. **The external agency does positive work.**

(e) On the way from B to A the negative charge is repelled by the source, so it slows down: **its kinetic energy decreases.**

## 2.6 Equipotential Surfaces

An **equipotential surface** is a surface on which the potential has the same value at every point.

**Point charge.** V = q/(4πε₀r) depends only on r, so each equipotential surface is a **sphere centred on the charge**. The field lines are radial, starting at a positive charge (or ending on a negative one), so they cross each sphere **at right angles**.

**This is true in general:** for any charge configuration, the field at a point is perpendicular to the equipotential surface through that point.

*Reason:* If the field had a component along the surface, then moving a small test charge along the surface against that component would need work. But moving between two points at the same potential needs no work at all. So the field can have no component along the surface: **E is normal to the equipotential surface at every point.**

Because no work is done along it, **the work done in moving a charge on an equipotential surface is zero.**

**Uniform field.** For a uniform field **E** along the x-axis, the equipotential surfaces are **planes perpendicular to the x-axis** (parallel to the y–z plane). The potential decreases in the direction of **E**.

![Equipotential surfaces (dashed blue) and field lines (red arrows). (a) For a positive point charge the equipotentials are concentric spheres and the field lines are radial; for equal steps in V the spheres get farther apart as you move out. (b) In a uniform field the equipotentials are equally spaced parallel planes perpendicular to E, and V falls in the direction of E.](diagrams/c12-physics/ch02-equipotentials-point-charge-uniform-field.svg)

**Dipole and two equal positive charges (NCERT Fig. 2.11).**

- For a **dipole**, the equipotentials near each charge are almost spheres around that charge; farther out they are distorted, closed surfaces. The plane that bisects the dipole at right angles (the equatorial plane) is the **zero-potential** surface. Surfaces on the +q side have positive potential, those on the −q side negative.
- For **two identical positive charges**, the equipotentials near each charge surround that charge alone; at larger distances a single surface encloses both, and very far away the surfaces become almost spheres (the pair then looks like a single charge 2q).

![Computed field lines (red) and equipotential surfaces (dashed blue) in a plane containing the charges. (a) An electric dipole: lines leave +q and end on −q, and the equatorial plane is the V = 0 surface. (b) Two equal positive charges: lines leave both charges and bend apart in the middle; far away the equipotentials approach spheres. In both, field lines cross equipotentials at right angles.](diagrams/c12-physics/ch02-equipotentials-dipole-two-charges.svg)

**Two equipotential surfaces never intersect.** If they did, the point of intersection would have two different potentials, which is impossible. (It would also have two different field directions, normal to each surface.)

### 2.6.1 Relation between field and potential

Consider two equipotential surfaces A and B very close to each other, with potentials V and V + δV (take δV > 0, so B is at higher potential). Let δl be the perpendicular distance between them. The field **E** is normal to both surfaces and points in the direction of decreasing potential, i.e. from B towards A.

Move a unit positive charge from A to B along the normal, against the field. The work done by the external force is |**E**| δl. This work equals the potential difference V_B − V_A = δV. So

|**E**| δl = δV

Since δV > 0 when we move opposite to **E**, we write

**E = −δV/δl**, and in the limit, **E = −dV/dl**

and in magnitude **|E| = |δV|/δl**.

Two important conclusions:

1. **The electric field points in the direction in which the potential decreases most steeply.**
2. **Its magnitude equals the change in potential per unit displacement normal to the equipotential surface.** So where equipotentials (drawn for equal steps of V) are crowded together, the field is strong; where they are spread out, it is weak.

For a uniform field along x, this gives E = −dV/dx, or for two points a distance d apart along the field, **V = Ed** (the familiar result for the potential difference between two points in a uniform field).

## 2.7 Potential Energy of a System of Charges

**Two charges.** Consider charges q₁ and q₂ at positions **r₁** and **r₂**, separated by r₁₂. We assemble them by bringing them one at a time from infinity (where they do not interact) and ask how much work is needed.

- Bringing q₁ first: no other charge exists yet, so no field opposes it. **Work = 0.**
- q₁ now produces a potential V₁ = q₁/(4πε₀r₁P) at any point P. Bringing q₂ from infinity to **r₂** needs work q₂ × (potential of q₁ at **r₂**) = q₂q₁/(4πε₀r₁₂).

The total work is stored as the potential energy of the pair:

**U = q₁q₂/(4πε₀r₁₂)**

The same answer comes if q₂ is brought first and then q₁. In fact, because the force is conservative, the energy depends only on the final arrangement and not on how it was built.

Sign of U:

- q₁q₂ > 0 (like charges): U > 0. Work must be done to push them together against repulsion. If released, they fly apart.
- q₁q₂ < 0 (unlike charges): U < 0. They attract; it takes work to separate them, i.e. to bring them to infinity where U = 0.

**Three charges** q₁, q₂, q₃ at **r₁**, **r₂**, **r₃**:

- Bring q₁: work 0.
- Bring q₂: work q₁q₂/(4πε₀r₁₂).
- Bring q₃: now both q₁ and q₂ are present, so work = q₃ × [q₁/(4πε₀r₁₃) + q₂/(4πε₀r₂₃)].

Adding:

**U = (1/4πε₀)[q₁q₂/r₁₂ + q₁q₃/r₁₃ + q₂q₃/r₂₃]**

Again, the order of assembly does not matter. **General rule:** the potential energy of a system of point charges is the sum of the energies of **every pair**, each pair counted once:

**U = (1/4πε₀) Σ (over all pairs i < j) qᵢqⱼ/rᵢⱼ**

### Example 2.4

Four charges are placed at the corners of a square ABCD of side d (NCERT Fig. 2.15): +q at A, −q at B, +q at C and −q at D (so neighbouring corners have opposite charges).

**Question (restated):** (a) How much work is needed to assemble this arrangement? (b) A charge q₀ is then brought to the centre E of the square, with the four charges held fixed. How much extra work is needed?

**Solution:**

(a) Count all six pairs. Each side of the square joins opposite charges; each diagonal (length d√2) joins like charges.

- Four sides: 4 × [(+q)(−q)/(4πε₀d)] = −4q²/(4πε₀d)
- Two diagonals (A–C both +q, B–D both −q): 2 × [q²/(4πε₀d√2)] = √2 q²/(4πε₀d)

Check by building it step by step (write k = q²/(4πε₀d)):

- +q at A: work 0
- −q at B (next to A): work = −k
- +q at C (next to B, diagonal from A): work = k(−1 + 1/√2)
- −q at D (next to A and C, diagonal from B): work = (−q)(1/4πε₀)[q/d + q/d − q/(d√2)] = k(−2 + 1/√2)

Sum = k(−1 − 1 − 2 + 2/√2) = k(√2 − 4), the same as the pair count.

**W = U = (q²/4πε₀d)(√2 − 4) = −(q²/4πε₀d)(4 − √2) ≈ −2.59 q²/(4πε₀d)**

The work is negative: the arrangement has less energy than the separated charges, because the attracting (unlike) pairs are closer than the repelling (like) pairs.

(b) The extra work equals q₀ × (potential at E due to the four charges). E is at the same distance d/√2 from all four corners, and the charges add to +q − q + q − q = 0, so the potential at E is zero.

**Extra work = 0.**

## 2.8 Potential Energy in an External Field

### 2.8.1 Potential energy of a single charge

In Section 2.7 the field was produced by the charges themselves. Now suppose a charge sits in a field **E** produced by *other*, external charges that we do not count as part of our system. These external sources are usually unknown, but their effect is fully described by **E** and the corresponding potential V(**r**). We assume the charge we place does not disturb those sources (true if q is small, or if the sources are held in place by unspecified forces).

By the definition of potential, the work needed to bring q from infinity to point P at position **r** is qV(**r**). So

**Potential energy of q in an external field = qV(r)**

where V(**r**) is the external potential at that point.

**Electron volt.** If an electron (charge e = 1.6 × 10⁻¹⁹ C) is accelerated through a potential difference ΔV = 1 V, it gains energy qΔV = 1.6 × 10⁻¹⁹ J. This amount is called **1 electron volt**:

**1 eV = 1.6 × 10⁻¹⁹ J**

Units built on it (keV, MeV, GeV) are widely used in atomic, nuclear and particle physics.

### 2.8.2 Potential energy of a system of two charges in an external field

Now place two charges q₁ (at **r₁**) and q₂ (at **r₂**) in an external field. Assemble them:

- Bring q₁ from infinity to **r₁**: work = q₁V(**r₁**) (against the external field only).
- Bring q₂ to **r₂**: work against the external field = q₂V(**r₂**), plus work against the field of q₁ = q₁q₂/(4πε₀r₁₂).

Total:

**U = q₁V(r₁) + q₂V(r₂) + q₁q₂/(4πε₀r₁₂)**

### Example 2.5

**Question (restated):** (a) Find the electrostatic potential energy of two charges, 7 μC at (−9 cm, 0, 0) and −2 μC at (9 cm, 0, 0), with no external field. (b) How much work is needed to separate them to infinite distance? (c) The same pair is now placed in an external field E = A(1/r²) with A = 9 × 10⁵ (SI units, so that the corresponding potential is V = A/r in volts with r in metres). Find the electrostatic potential energy of the configuration.

**Solution:**

(a) Separation r₁₂ = 18 cm = 0.18 m.

U = (1/4πε₀)(q₁q₂/r₁₂) = 9 × 10⁹ × (7 × 10⁻⁶)(−2 × 10⁻⁶)/0.18 = −0.126/0.18

**U = −0.7 J**

(b) At infinite separation U = 0. Work needed = U_final − U_initial = 0 − (−0.7) = **0.7 J**.

(c) The external potential is V(r) = A/r, so each charge is at r = 0.09 m from the origin.

- q₁V(r₁) = 7 × 10⁻⁶ × (9 × 10⁵/0.09) = 7 × 10⁻⁶ × 10⁷ = 70 J
- q₂V(r₂) = −2 × 10⁻⁶ × 10⁷ = −20 J
- Mutual energy = −0.7 J

U = 70 − 20 − 0.7 = **49.3 J**

### 2.8.3 Potential energy of a dipole in an external field

Place a dipole (charges +q and −q, separation 2a, moment **p**) in a **uniform** field **E**, with **p** making angle θ with **E** (NCERT Fig. 2.16).

From Chapter 1: in a uniform field the net force on the dipole is zero, but it feels a torque

**τ = p × E**, magnitude τ = pE sin θ

which tends to turn **p** towards **E**.

Now suppose an external torque τₑₓₜ just balances this torque and turns the dipole slowly (no angular acceleration) from angle θ₀ to θ₁. The work done by the external torque is

W = ∫ from θ₀ to θ₁ of τₑₓₜ dθ = ∫ from θ₀ to θ₁ of pE sin θ dθ = pE(cos θ₀ − cos θ₁)

This work is stored as potential energy. So the potential energy at angle θ, relative to angle θ₀, is

U(θ) = pE(cos θ₀ − cos θ)

We are free to choose where U = 0. Taking **θ₀ = π/2** (dipole perpendicular to the field) gives

**U(θ) = −pE cos θ = −p·E**

| Orientation | θ | U | Equilibrium |
|---|---|---|---|
| **p** along **E** | 0° | −pE (minimum) | stable |
| **p** perpendicular to **E** | 90° | 0 | (torque is maximum, pE) |
| **p** opposite to **E** | 180° | +pE (maximum) | unstable |

Work to rotate a dipole from θ₁ to θ₂: W = U(θ₂) − U(θ₁) = pE(cos θ₁ − cos θ₂). For example, turning it from 0° to 180° needs **2pE**.

**Second way of seeing it.** Apply the two-charge formula of 2.8.2 to the charges +q (at **r₁**) and −q (at **r₂**):

U′(θ) = q[V(**r₁**) − V(**r₂**)] − q²/(4πε₀ × 2a)

In a uniform field, the potential difference between the two ends equals −E times the separation measured along the field: V(**r₁**) − V(**r₂**) = −E × 2a cos θ. So

U′(θ) = −pE cos θ − q²/(4πε₀ × 2a)

The last term is a constant (the self-energy of the dipole, i.e. the work needed to form it), and does not depend on θ. Since only changes of energy matter, it can be dropped, giving U(θ) = −pE cos θ again.

### Example 2.6

**Question (restated):** Each molecule of a substance has a permanent dipole moment of 10⁻²⁹ C m. One mole of it is fully polarised (all dipoles aligned) at low temperature by a strong field of 10⁶ V m⁻¹. The field direction is suddenly turned through 60°. Estimate the heat released as the dipoles realign with the new field direction. (Assume 100% polarisation.)

**Solution:** Number of molecules in one mole N = 6 × 10²³.

Total dipole moment = Np = 6 × 10²³ × 10⁻²⁹ = 6 × 10⁻⁶ C m.

Just after the field is turned, the dipoles still point in the old direction, i.e. at θ = 60° to the new field. Finally they line up with it (θ = 0°).

- Initial energy U_i = −NpE cos 60° = −6 × 10⁻⁶ × 10⁶ × 0.5 = −3 J
- Final energy U_f = −NpE cos 0° = −6 × 10⁻⁶ × 10⁶ × 1 = −6 J

Change ΔU = U_f − U_i = −3 J, i.e. the system loses 3 J of energy.

**Heat released ≈ 3 J** (the lost potential energy appears as heat as the dipoles turn and settle).

## 2.9 Electrostatics of Conductors

Conductors (such as metals) contain **free charge carriers**: in metals these are the outer (valence) electrons, which leave their atoms and wander through the solid, while the positive ions stay fixed in a lattice. In electrolytic conductors both positive and negative ions move. With no external field, the free electrons move randomly and there is no net drift. In an external field, they drift opposite to the field until the charges rearrange so as to stop any further motion. This **static** final state leads to the following important results.

**1. Inside a conductor, the electrostatic field is zero.**

This applies to a neutral or a charged conductor, and even with an external field present. In the static state the free charges are at rest, so the net force on them, and hence the net field in the bulk of the conductor, must be zero. If any field remained, the free electrons would keep drifting and the situation would not be static. So an external field drives charges around until the field they produce cancels the external field everywhere inside.

**2. At the surface of a charged conductor, the electrostatic field is normal to the surface at every point.**

If **E** had a component along the surface, free charges on the surface would feel a force and move along it. In the static state they do not move, so the tangential component must be zero. (The field just outside a conductor can be non-zero, but only normal to the surface.)

**3. In the static situation, the interior of a conductor can hold no excess charge.**

Take any small volume element inside the conductor and draw a small closed surface S around it. Since E = 0 at all points inside, the electric flux through S is zero, and by Gauss's law the net charge enclosed is zero. This holds for every small element, however small, so there is no net charge anywhere inside. **Any excess charge on a conductor resides on its surface.**

**4. The electrostatic potential is constant throughout the volume of a conductor and has the same value (as inside) on its surface.**

Since E = 0 inside and E has no tangential component on the surface, no work is needed to move a small test charge inside the conductor or along its surface. So there is no potential difference between any two points inside or on the surface. If the conductor is charged, its potential is not zero, but it is the same everywhere: **the surface of a conductor is an equipotential surface.**

**5. Electric field at the surface of a charged conductor: E = (σ/ε₀) n̂**

Here σ is the local surface charge density and n̂ is the unit vector along the outward normal.

*Derivation (pill-box, NCERT Fig. 2.17).* Choose a small, flat cylinder (pill box) of cross-section area δS, standing across the surface, with half inside and half just outside the conductor. Inside, E = 0. Just outside, **E** is normal to the surface. So:

- the inner flat face has no flux (E = 0 there);
- the curved side contributes nothing (E is either zero inside or parallel to the side outside);
- the outer flat face gives flux ±|E| δS.

The charge enclosed is σ δS. Gauss's law gives

|E| δS = σ δS/ε₀ ⇒ **E = σ/ε₀**

If σ > 0, **E** points outward along the normal; if σ < 0, inward.

**6. Electrostatic shielding.**

Consider a conductor with a cavity that contains no charge. Whatever the size and shape of the cavity, whatever the charge on the conductor, and whatever external field it sits in, **the electric field inside the cavity is zero.** (NCERT Fig. 2.18.) We already know this for the simplest case, a charged spherical shell, where the field inside is zero; the result holds for any cavity in any conductor. It is proved using the facts above (no field inside the conducting material, constant potential), and the result is called **electrostatic shielding**: the cavity is protected from external electric influences.

Uses: sensitive instruments are protected from outside electric effects by enclosing them in metal boxes. A practical consequence is that, during a thunderstorm with lightning, it is safer to stay inside a car (a metal body) than to stand under a tree or in an open field.

(Remember from Points to ponder: the shielding works only one way. Charges placed inside the cavity do produce fields outside the conductor.)

NCERT Fig. 2.19 sums up the properties of a conductor in a picture: E = 0 inside; the surface charge sits on the outer surface; just outside, E is normal to the surface with magnitude σ/ε₀; the whole conductor is at one potential.

### Example 2.7

**Questions (restated) and answers:**

**(a)** A comb that has been run through dry hair picks up small bits of paper. Why? What changes if the hair is wet, or on a rainy day?

The comb becomes charged by friction with the hair. The charged comb polarises the neutral bits of paper: it induces a net dipole moment in them, with the opposite charge on the nearer side. The non-uniform field of the comb then attracts the nearer (opposite) charge more strongly than it repels the farther charge, so there is a net pull. When the hair is wet, or on a rainy day, the friction between hair and comb is reduced and, more importantly, any charge that does form leaks away through the moisture to the ground. So the comb stays (nearly) uncharged and does not attract the paper.

**(b)** Ordinary rubber is an insulator, but aircraft tyres are made of slightly conducting rubber. Why?

During landing, the tyres rub against the runway and get charged by friction. If the rubber were a perfect insulator, this charge would build up and could produce a spark, which could start a fire. Slightly conducting rubber lets the charge flow to the ground safely.

**(c)** Trucks carrying inflammable material usually have a metal rope (or chain) touching the ground as they move. Why?

A moving vehicle gets charged by friction with the air and road. The metal rope conducts this charge to earth continuously, so no large charge builds up and there is no risk of a spark igniting the load.

**(d)** A bird can sit on a bare high-voltage line without harm, but a man standing on the ground who touches the same line gets a fatal shock. Why?

The bird touches only the line; both its feet are at (practically) the same potential, so there is no potential difference across its body and no current flows through it. The man touches the line with his hand while his feet are at ground potential. There is a large potential difference across his body, so a large current flows through him to the earth.

## 2.10 Dielectrics and Polarisation

**Dielectrics** are non-conducting substances. Unlike conductors, they have (practically) no free charge carriers. So how do they respond to a field?

**Conductor vs dielectric in an external field (NCERT Fig. 2.20).**

- **Conductor:** free charges move until the induced field exactly cancels the external field **E₀** inside. Net field inside = 0.
- **Dielectric:** charges cannot move freely. But the field stretches or reorients the molecules, so that each acquires (or aligns) a dipole moment. The combined effect is induced charge on the dielectric's surface, and the field of these induced charges **opposes** the external field. Unlike in a conductor, it does not cancel it fully; it only **reduces** it. How much the field is reduced depends on the material.

**Non-polar and polar molecules (NCERT Fig. 2.21).**

- **Non-polar molecule:** the centre of positive charge and the centre of negative charge coincide, so there is no permanent dipole moment. Examples: oxygen (O₂), hydrogen (H₂). In an external field, the positive and negative charges are pushed in opposite directions and their centres separate slightly: the molecule gets an **induced dipole moment** along the field. The material is said to be polarised. For small fields the induced moment is proportional to the field. Such substances are called **linear isotropic dielectrics**.
- **Polar molecule:** the two centres are separated even without a field, so the molecule has a **permanent dipole moment**. Examples: HCl, water (H₂O). With no field, thermal agitation keeps these dipoles randomly oriented, so the total dipole moment of the material is zero. A field tends to line them up with it (torque p × E), while thermal motion opposes the alignment. The net result is a dipole moment along the field. How strong this is depends on temperature and field strength.

So whether the molecules are polar or non-polar, a dielectric in an external field develops a **net dipole moment** (NCERT Fig. 2.22).

**Polarisation P** is the dipole moment per unit volume. For linear isotropic dielectrics

**P = χₑ E**

where χₑ is a constant of the material called its **electric susceptibility**.

**Why polarisation gives surface charge (NCERT Fig. 2.23).** Take a rectangular slab of dielectric in a uniform external field **E₀** that is perpendicular to two of its faces. The slab gets uniformly polarised: every small volume carries a dipole moment along the field. Inside, the positive end of one dipole sits right next to the negative end of the next, so their charges cancel and there is **no net charge in the volume**. But at the two faces perpendicular to the field, the cancellation fails: the face where the field leaves the slab carries uncancelled positive ends, a surface charge **+σₚ**, and the face where the field enters carries uncancelled negative ends, **−σₚ**. These are **bound charges** (not free to move), and their field points opposite to **E₀**, which is why the field inside the dielectric is reduced. (For a uniformly polarised slab, the size of σₚ equals the polarisation P.)

## 2.11 Capacitors and Capacitance

A **capacitor** is a system of two conductors separated by an insulator (NCERT Fig. 2.24). The conductors carry charges Q₁ and Q₂ and are at potentials V₁ and V₂. In practice the two conductors carry **equal and opposite** charges, Q and −Q, so the net charge is zero. We then say "the charge on the capacitor is Q" and call V = V₁ − V₂ the potential difference between the conductors.

**Capacitance.** The field in the region between the conductors is proportional to Q (by Coulomb's law and superposition: doubling every charge doubles the field at every point). The potential difference V is the work done per unit charge against this field in going from one conductor to the other, so V is also proportional to Q. The ratio Q/V is therefore a constant:

**C = Q/V**

C is called the **capacitance** of the capacitor. It does not depend on Q or V. It depends only on the **geometry** (shape, size, separation of the conductors) and on the **insulating medium** between them. (Later we see that a dielectric between the plates increases C.)

**SI unit:** farad (F). **1 F = 1 C V⁻¹.** A farad is a very large unit; practical capacitors have capacitances like

- 1 μF = 10⁻⁶ F, 1 nF = 10⁻⁹ F, 1 pF = 10⁻¹² F.

**Why a large capacitance is useful.** For a given charge, a capacitor with larger C has a smaller potential difference V = Q/C. A large V means a strong field between the conductors, and a strong enough field can ionise the surrounding air (or the medium), letting charge leak away and defeating the purpose of storing it. The largest field a medium can withstand without breaking down (becoming conducting) is its **dielectric strength**. **For air it is about 3 × 10⁶ V m⁻¹.** For a separation of about 1 cm, this corresponds to a potential difference of about 3 × 10⁴ V. So to store a large charge without the potential difference getting too high, the capacitance must be large.

**Symbols.** A capacitor is drawn as two parallel lines of equal length (a fixed capacitor); a variable capacitor is the same symbol with an arrow across it.

## 2.12 The Parallel Plate Capacitor

A **parallel plate capacitor** is two large flat conducting plates, each of area A, separated by a small distance d (NCERT Fig. 2.25). The gap is filled with vacuum (or, almost the same, air). Plate 1 carries charge Q and plate 2 carries −Q.

Since d² is much smaller than A (the plates are large compared to the gap), we can treat the plates as infinite sheets with uniform surface charge densities:

σ = Q/A on plate 1, −σ on plate 2.

Using the result for an infinite sheet (field σ/2ε₀ on each side, from Chapter 1):

- **Outer region I** (outside plate 1): the two plates' fields are equal and opposite. **E = σ/(2ε₀) − σ/(2ε₀) = 0.**
- **Outer region II** (outside plate 2): similarly **E = 0.**
- **Inner region** (between the plates): the two fields add. **E = σ/(2ε₀) + σ/(2ε₀) = σ/ε₀ = Q/(ε₀A)**, directed from the positive plate to the negative plate.

The field is uniform between the plates, so the potential difference is

V = Ed = Qd/(ε₀A)

Capacitance:

**C = Q/V = ε₀A/d**

C is proportional to plate area and inversely proportional to separation, and depends on the medium (here vacuum).

**Fringing.** Near the edges of real (finite) plates, the field lines bend outwards and the field is not uniform; this is called **fringing**. Because the edge region is small compared with the whole plate when A ≫ d², we ignore it, and C = ε₀A/d is then a very good approximation.

**How big is a farad? (NCERT numbers)** For A = 1 m² and d = 1 mm:

C = 8.85 × 10⁻¹² × 1/10⁻³ F = **8.85 × 10⁻⁹ F** (about 9 nF)

To get C = 1 F with d = 1 cm, you would need A = Cd/ε₀ = (1 × 10⁻²)/(8.85 × 10⁻¹²) ≈ **1.1 × 10⁹ m²**, a square plate of side about **30 km**. This shows how huge 1 F is for ordinary geometries.

## 2.13 Effect of Dielectric on Capacitance

**With vacuum** between the plates (plate charge density ±σ), the field is E₀ = σ/ε₀, V₀ = E₀d and C₀ = ε₀A/d.

**Now fill the gap completely with a dielectric.** The field polarises the dielectric. As explained in 2.10, this creates bound surface charges on the dielectric: a density **−σₚ** on the face next to the positive plate and **+σₚ** on the face next to the negative plate. The field of these bound charges points opposite to the original field. Inside the dielectric the field becomes

E = (σ − σₚ)/ε₀ (the problem is like two plates with net charge densities ±(σ − σₚ))

and the potential difference

V = Ed = (σ − σₚ)d/ε₀

For a linear dielectric, σₚ is proportional to E₀, i.e. to σ. So (σ − σₚ) is also proportional to σ, and we write

**σ − σₚ = σ/K**

where K (> 1) is a constant of the dielectric called its **dielectric constant**. Then

V = σd/(ε₀K) = Qd/(Aε₀K)

**C = Q/V = Kε₀A/d = K C₀**

So **filling the space between the plates with a dielectric increases the capacitance K times.**

**Permittivity and dielectric constant.** The product ε₀K is called the **permittivity of the medium**, written ε:

**ε = ε₀K**, so K = ε/ε₀

- For vacuum K = 1 and ε = ε₀ (permittivity of free space).
- K is a pure number (no units). It is also called the **relative permittivity** εᵣ.
- **Definition by capacitance:** the dielectric constant of a substance is the factor (greater than 1) by which the capacitance increases from its vacuum value when the dielectric completely fills the space between the plates.
- In terms of field: with the same plate charge, the field inside the dielectric is **E = E₀/K**.

Although these results were derived for a parallel plate capacitor, they hold for any kind of capacitor: filling it with a dielectric multiplies its capacitance by K.

![A parallel plate capacitor (plate charges ±σ, separation d) with a dielectric slab of thickness t and dielectric constant K in the gap. The field polarises the slab, giving bound charge −σp on the face next to the positive plate and +σp on the face next to the negative plate. The field is E₀ = σ/ε₀ in the air gaps but only E₀/K inside the slab, so the potential difference falls and the capacitance rises.](diagrams/c12-physics/ch02-parallel-plate-dielectric-slab.svg)

### Example 2.8

**Question (restated):** A slab of dielectric constant K has the same area as the plates of a parallel plate capacitor but a thickness of (3/4)d, where d is the plate separation. By what factor does the capacitance change when the slab is put between the plates?

**Solution:** Let the plates carry ±σ and let V₀ = E₀d be the potential difference with no dielectric, where E₀ = σ/ε₀.

With the slab in place:

- In the air gaps (total thickness d − 3d/4 = d/4), the field is still E₀.
- Inside the slab (thickness 3d/4), the field is E₀/K.

V = E₀(d/4) + (E₀/K)(3d/4) = E₀d(1/4 + 3/(4K)) = V₀(K + 3)/(4K)

The charge Q is unchanged, so C = Q/V, and

C/C₀ = V₀/V = **4K/(K + 3)**

**Answer: the capacitance becomes 4K/(K + 3) times its value without the slab.** (Check: for K = 1, i.e. no real dielectric, the factor is 4/4 = 1. As K → ∞ the factor tends to 4, as if the gap were only d/4.)

**General result (useful for problems):** a slab of thickness t (< d) and dielectric constant K inside a parallel plate capacitor gives

**C = ε₀A / [d − t + t/K] = ε₀A / [d − t(1 − 1/K)]**

(Putting t = 3d/4 gives Example 2.8. Putting t = d gives Kε₀A/d. Notice the position of the slab in the gap does not matter, only its thickness.)

## 2.14 Combination of Capacitors

Several capacitors (C₁, C₂, …, Cₙ) can be joined to get an effective (equivalent) capacitance C.

![Two capacitors joined to a battery of voltage V. (a) In series, the same charge Q sits on each capacitor, the voltages add (V = V₁ + V₂), and 1/C = 1/C₁ + 1/C₂. (b) In parallel, the same voltage V is across each capacitor, the charges add (Q = Q₁ + Q₂), and C = C₁ + C₂. The long thin line of the battery symbol is its positive terminal.](diagrams/c12-physics/ch02-capacitors-series-parallel.svg)

### 2.14.1 Capacitors in series

Two capacitors are in series when one plate of C₁ is joined to one plate of C₂, and the other two plates are connected to the two terminals of the supply (NCERT Fig. 2.26).

Let the left plate of C₁ receive charge Q from the supply. It induces −Q on the right plate of C₁. The conductor joining C₁'s right plate to C₂'s left plate was neutral and is isolated, so it must stay neutral overall: if its C₁ end has −Q, its C₂ end has +Q. This in turn induces −Q on the right plate of C₂. So **each capacitor in series carries the same charge Q.**

The total potential drop V across the combination is the sum of the drops across each:

V = V₁ + V₂ = Q/C₁ + Q/C₂

The equivalent capacitance C is the one that stores the same Q for the same V, i.e. V/Q = 1/C:

**1/C = 1/C₁ + 1/C₂**

For n capacitors in series (NCERT Fig. 2.27), all carry the same Q and

V = V₁ + V₂ + … + Vₙ = Q(1/C₁ + 1/C₂ + … + 1/Cₙ)

**1/C = 1/C₁ + 1/C₂ + … + 1/Cₙ**

Points to note:

- The equivalent capacitance is **smaller than the smallest** individual capacitance.
- The voltage divides in **inverse ratio** of capacitances: the smallest capacitor gets the largest share (V₁ : V₂ = C₂ : C₁ for two).
- For n equal capacitors C in series: C_eq = C/n.

### 2.14.2 Capacitors in parallel

In parallel (NCERT Fig. 2.28 a), one plate of each capacitor is joined to one terminal of the supply and the other plate of each to the other terminal. So **each capacitor has the same potential difference V across it.** The charges may differ:

Q₁ = C₁V, Q₂ = C₂V

The total charge drawn from the supply is

Q = Q₁ + Q₂ = (C₁ + C₂)V

So the equivalent capacitance C = Q/V is

**C = C₁ + C₂**

For n capacitors in parallel (Fig. 2.28 b):

Q = Q₁ + Q₂ + … + Qₙ = (C₁ + C₂ + … + Cₙ)V

**C = C₁ + C₂ + … + Cₙ**

Points to note:

- The equivalent capacitance is **larger than the largest** individual capacitance.
- Charge divides in **direct ratio** of capacitances.
- Parallel connection is like increasing the plate area.

| | Series | Parallel |
|---|---|---|
| Same for each capacitor | charge Q | potential difference V |
| Shared (adds up) | V = V₁ + V₂ + … | Q = Q₁ + Q₂ + … |
| Equivalent capacitance | 1/C = Σ 1/Cᵢ | C = Σ Cᵢ |
| C_eq compared with members | less than the smallest | more than the largest |

(Compare with resistors in the next chapter: the rules are swapped.)

### Example 2.9

**Question (restated):** Four capacitors, each of 10 μF, are connected to a 500 V supply as in NCERT Fig. 2.29: C₁, C₂ and C₃ are in series with one another, and this series chain is connected in parallel with C₄ across the supply. Find (a) the equivalent capacitance of the network and (b) the charge on each capacitor. (The charge on a capacitor means the charge on its higher-potential plate; the other plate carries an equal negative charge.)

**Solution:**

(a) C₁, C₂, C₃ in series:

1/C′ = 1/10 + 1/10 + 1/10 = 3/10 ⇒ C′ = 10/3 μF

C′ is in parallel with C₄:

C = C′ + C₄ = 10/3 + 10 = 40/3 μF ≈ **13.3 μF**

(b) The full 500 V is across C₄ and also across the series chain.

- Charge on C₄: Q₄ = C₄V = 10 × 10⁻⁶ × 500 = **5.0 × 10⁻³ C**
- The series chain has the same charge on each member: Q = C′V = (10/3) × 10⁻⁶ × 500 = **1.7 × 10⁻³ C** (more precisely 1.67 × 10⁻³ C) on each of C₁, C₂ and C₃.

Voltage across each of C₁, C₂, C₃ = Q/C = 1.67 × 10⁻³/(10 × 10⁻⁶) ≈ 167 V (they are equal, so the 500 V splits equally into three).

## 2.15 Energy Stored in a Capacitor

Charging a capacitor means moving charge from one conductor to the other, against the growing potential difference. This needs work, which is stored as electrostatic potential energy in the capacitor (in the field between the plates).

**Derivation (NCERT Fig. 2.30).** Suppose at some stage the two conductors carry charges Q′ and −Q′. The potential difference is then V′ = Q′/C. Now transfer a further small charge δQ′ from conductor 2 to conductor 1. The work needed is

δW = V′ δQ′ = (Q′/C) δQ′

(Strictly, V′ changes slightly during the transfer, but for very small δQ′ this effect is negligible.)

Start with uncharged conductors (Q′ = 0) and keep transferring charge until the charges are Q and −Q. The total work is

W = ∫ from 0 to Q of (Q′/C) dQ′ = Q²/(2C)

(You can also see this from the average voltage: the voltage rises uniformly from 0 to V while charge Q is moved, so W = Q × (average V) = Q × V/2.)

This work is stored as electrostatic energy U. Using Q = CV, the three equivalent forms are:

**U = Q²/(2C) = ½CV² = ½QV**

**Where is the energy stored? Energy density.** For a parallel plate capacitor (area A, separation d, charge Q, σ = Q/A, E = σ/ε₀):

U = Q²/(2C) = (σA)² × d/(2ε₀A) = (σ²/2ε₀) × Ad

Since σ = ε₀E,

U = (½ε₀E²) × (Ad)

But Ad is the volume of the region between the plates, where the field exists. So the energy stored **per unit volume**, the **energy density**, is

**u = ½ε₀E²**

We derived this for a parallel plate capacitor, but the result is **general**: wherever there is an electric field E (in vacuum), it holds energy ½ε₀E² per unit volume. In this view, the energy of a charged capacitor is stored in the electric field between its plates.

### Example 2.10

**Question (restated):** (a) A 900 pF capacitor is charged by a 100 V battery. How much electrostatic energy does it store? (b) It is then disconnected from the battery and joined to another 900 pF capacitor that is uncharged. How much energy does the combined system store now?

**Solution:**

(a) Q = CV = 900 × 10⁻¹² × 100 = 9 × 10⁻⁸ C

U = ½CV² = ½QV = ½ × 9 × 10⁻⁸ × 100 = **4.5 × 10⁻⁶ J**

(b) After connection, the charge 9 × 10⁻⁸ C is shared between the two capacitors. The plates joined together are at the same potential, so in the final state both capacitors have the same voltage. Since they are equal, each gets half the charge: Q/2 = 4.5 × 10⁻⁸ C, and the common voltage is

V′ = (Q/2)/C = 4.5 × 10⁻⁸/(900 × 10⁻¹²) = 50 V

Energy of the system:

U′ = 2 × [½ × (Q/2) × V′] = 2 × ½ × 4.5 × 10⁻⁸ × 50 = **2.25 × 10⁻⁶ J**

(Equivalently, the combination is 1800 pF in parallel at 50 V: ½ × 1800 × 10⁻¹² × 50² = 2.25 × 10⁻⁶ J.)

**Where did the other half go?** The energy drops from 4.5 μJ to 2.25 μJ, a loss of half. While charge flows from one capacitor to the other through the connecting wires, it moves with transient currents; the energy is lost as **heat** in the wires and as **electromagnetic radiation**. (Charge is conserved; energy of the capacitors is not.)

## Summary

1. The electrostatic force is **conservative**. The work done by an external force (equal and opposite to the electric force) in moving a charge q slowly from R to P equals U_P − U_R, the change in its potential energy.
2. The **potential** at a point is the work done per unit positive charge by an external agent in bringing a charge from infinity to that point. Only potential differences are physically meaningful, so V can be shifted by any constant; the usual choice is V = 0 at infinity. Then a charge q at a point of potential V has energy qV.
3. A **point charge** Q gives V = Q/(4πε₀r) at distance r. The same formula works outside a uniformly charged spherical shell; inside the shell, V is constant at Q/(4πε₀R).
4. A **dipole** gives V = (**p**·r̂)/(4πε₀r²) at large distance r. It depends on direction, is zero on the equatorial plane, and falls as 1/r².
5. For several charges, the potentials **add algebraically** (superposition).
6. An **equipotential surface** has the same potential everywhere. For a point charge these are concentric spheres; for a uniform field, parallel planes normal to the field. **E** is always normal to equipotentials and points in the direction of steepest decrease of V: E = −dV/dl. No work is done in moving a charge along an equipotential.
7. The **potential energy of a system of point charges** is the work needed to assemble them from infinity: U = (1/4πε₀) Σ qᵢqⱼ/rᵢⱼ over all pairs.
8. In an **external field**, a charge has energy qV(**r**); two charges have q₁V(**r₁**) + q₂V(**r₂**) + q₁q₂/(4πε₀r₁₂); a dipole in a uniform field has U = −**p**·**E** (taking U = 0 when **p** ⊥ **E**).
9. **Conductors in electrostatics:** E = 0 inside; just outside, E is normal to the surface with magnitude σ/ε₀; no excess charge inside (it lies on the surface); V is the same throughout the conductor and on its surface; an empty cavity inside a conductor has zero field (electrostatic shielding).
10. **Dielectrics** have no free charges but get **polarised** in a field (induced dipoles in non-polar molecules, alignment of permanent dipoles in polar molecules). Polarisation P (dipole moment per unit volume) = χₑE. The bound surface charges reduce the field inside.
11. **Capacitance** C = Q/V depends only on geometry and the medium. SI unit: farad (1 F = 1 C V⁻¹).
12. **Parallel plate capacitor** (vacuum): C = ε₀A/d. Field inside σ/ε₀, zero outside (ignoring fringing).
13. Filling the gap with a **dielectric** of constant K multiplies C by K: C = Kε₀A/d. Permittivity ε = Kε₀.
14. **Series:** 1/C = 1/C₁ + 1/C₂ + … (same Q). **Parallel:** C = C₁ + C₂ + … (same V).
15. **Energy stored:** U = Q²/(2C) = ½QV = ½CV². This energy is in the field, with **energy density u = ½ε₀E²**.

## Points to ponder

1. **"Charges at rest."** Electrostatics talks about forces between charges at rest; yet a charge feeling a force should move. The understanding is that each charge is held in place by some other, unspecified force that balances the net Coulomb force on it.
2. **A capacitor confines its field.** Its geometry keeps the field lines inside a small region. So even though the field may be strong, the potential difference between the two conductors stays small.
3. **Field jumps, potential does not.** Across the surface of a charged spherical shell, E jumps from 0 (inside) to σ/ε₀ (just outside, along the normal). The potential, however, is continuous, equal to q/(4πε₀R) on the surface.
4. **A dipole in a field oscillates.** The torque **p** × **E** makes a dipole swing about the direction of **E**. It finally settles along **E** only if some dissipative (damping) mechanism removes its energy.
5. **No self-potential at the charge's own location.** The potential of a point charge at its own position is not defined (it would be infinite).
6. **In qV(r), V is external.** In the expression qV(**r**) for the energy of a charge q, V(**r**) is the potential due to the external charges only, not due to q itself (which, by point 5, would be infinite there).
7. **Shielding is one-way.** A cavity in a conductor is protected from outside fields. But if charges are placed inside the cavity, the outside is not shielded from their effect.

## Key formulas

| Quantity | Formula | Remarks |
|---|---|---|
| Potential energy difference | U_P − U_R = W_RP = −∫ q**E**·d**r** (R to P) | work by external agent, no acceleration |
| Potential difference | V_P − V_R = (U_P − U_R)/q | 1 V = 1 J C⁻¹ |
| Point charge | V = Q/(4πε₀r) | 1/(4πε₀) = 9 × 10⁹ N m² C⁻² |
| Dipole (r ≫ a) | V = p cos θ/(4πε₀r²) | 0 on equatorial plane |
| System of charges | V = (1/4πε₀) Σ qᵢ/rᵢ | algebraic sum |
| Charged spherical shell | V = q/(4πε₀r) (r ≥ R); q/(4πε₀R) (r ≤ R) | constant inside |
| Field from potential | E = −dV/dl; uniform field V = Ed | E towards decreasing V |
| Two charges | U = q₁q₂/(4πε₀r₁₂) | |
| Three charges | U = (1/4πε₀)(q₁q₂/r₁₂ + q₂q₃/r₂₃ + q₁q₃/r₁₃) | sum over pairs |
| Charge in external field | U = qV(**r**) | 1 eV = 1.6 × 10⁻¹⁹ J |
| Two charges in external field | U = q₁V(**r₁**) + q₂V(**r₂**) + q₁q₂/(4πε₀r₁₂) | |
| Dipole in uniform field | τ = pE sin θ; U = −pE cos θ = −**p**·**E** | work 0° → 180° = 2pE |
| Field at conductor surface | E = σ/ε₀, along the normal | |
| Polarisation | P = χₑE | linear isotropic dielectric |
| Capacitance | C = Q/V | 1 F = 1 C V⁻¹ |
| Parallel plate (vacuum) | C₀ = ε₀A/d | ε₀ = 8.85 × 10⁻¹² C² N⁻¹ m⁻² |
| Full dielectric | C = Kε₀A/d = KC₀; E = E₀/K; ε = Kε₀ | |
| Slab of thickness t | C = ε₀A/(d − t + t/K) | |
| Series | 1/C = 1/C₁ + 1/C₂ + … | same Q |
| Parallel | C = C₁ + C₂ + … | same V |
| Energy stored | U = Q²/(2C) = ½CV² = ½QV | |
| Energy density | u = ½ε₀E² | J m⁻³ |

## Common mistakes

- **Adding potentials as vectors.** Potential is a scalar: add qᵢ/rᵢ with signs, never with directions. Only the field needs vector addition.
- **Thinking V = 0 means E = 0 (or the reverse).** At the midpoint of a dipole V = 0 but E ≠ 0. At the centre of two equal like charges E = 0 but V ≠ 0. Inside a charged conductor E = 0 but V is not zero, it equals the surface value.
- **Forgetting the sign of the charge in U = qV.** A negative charge has lower energy at higher potential.
- **Using U = −pE cos θ without saying where U = 0.** It is zero when **p** ⊥ **E**. Work to rotate is the difference of U values, W = pE(cos θ₁ − cos θ₂).
- **Counting pairs twice** in U = Σ qᵢqⱼ/(4πε₀rᵢⱼ). Three charges have 3 pairs, four charges have 6 pairs.
- **Mixing up series and parallel rules** (they are opposite to those for resistors). In series, charge is the same; in parallel, voltage is the same.
- **Dielectric inserted with or without the battery.** With the battery connected, V stays fixed and Q rises K times; energy rises K times. With the battery disconnected, Q stays fixed and V falls K times; energy falls K times.
- **Using ε₀ in a medium.** Inside a dielectric, replace ε₀ by ε = Kε₀.
- **Forgetting unit conversions:** pF = 10⁻¹² F, μF = 10⁻⁶ F, cm → m before using formulas.
- **Assuming energy is conserved when two capacitors are joined.** Charge is conserved; some energy is always lost as heat and radiation if the capacitors are at different voltages.

## NCERT exercise solutions

**2.1** Charges of 5 × 10⁻⁸ C and −3 × 10⁻⁸ C are 16 cm apart. At what point(s) on the line joining them is the electric potential zero? Take the potential at infinity as zero.

**Solution:** Put the positive charge at O and the negative charge at x = 16 cm.

*Between the charges,* at distance x (cm) from the positive charge:

5 × 10⁻⁸/x = 3 × 10⁻⁸/(16 − x) ⇒ 5(16 − x) = 3x ⇒ 80 = 8x ⇒ **x = 10 cm**

*Outside, beyond the negative charge* (x > 16 cm):

5/x = 3/(x − 16) ⇒ 5x − 80 = 3x ⇒ **x = 40 cm**

(Beyond the positive charge, the larger positive charge is always nearer, so V can never be zero there.)

**Answer: V = 0 at 10 cm and at 40 cm from the positive charge, on the side of the negative charge.**

**2.2** A regular hexagon of side 10 cm has a charge of 5 μC at each vertex. Find the potential at the centre.

**Solution:** A regular hexagon is made of six equilateral triangles meeting at the centre, so each vertex is at a distance equal to the side, r = 10 cm = 0.1 m, from the centre.

V = 6 × (1/4πε₀)(q/r) = 6 × 9 × 10⁹ × 5 × 10⁻⁶/0.1 = 6 × 4.5 × 10⁵ V

**V = 2.7 × 10⁶ V**

**2.3** Two charges 2 μC and −2 μC are at points A and B, 6 cm apart. (a) Identify an equipotential surface of the system. (b) What is the direction of the electric field at every point on this surface?

**Solution:**

(a) The plane through the midpoint of AB and perpendicular to AB. Every point on it is equidistant from A and B, so the contributions +kq/r and −kq/r cancel: **this plane is an equipotential surface with V = 0.**

(b) The field is everywhere normal to an equipotential surface. So on this plane **E is perpendicular to the plane, parallel to AB, pointing from A to B** (from the positive charge towards the negative charge).

**2.4** A spherical conductor of radius 12 cm has a charge of 1.6 × 10⁻⁷ C spread uniformly over its surface. Find the electric field (a) inside the sphere, (b) just outside it, (c) at a point 18 cm from its centre.

**Solution:**

(a) Inside a conductor (and inside a uniformly charged spherical shell) the field is zero: **E = 0.**

(b) Just outside, r = R = 0.12 m:

E = (1/4πε₀)(q/R²) = 9 × 10⁹ × 1.6 × 10⁻⁷/(0.12)² = 1440/0.0144 = **1.0 × 10⁵ N C⁻¹**, radially outward.

(c) At r = 0.18 m:

E = 9 × 10⁹ × 1.6 × 10⁻⁷/(0.18)² = 1440/0.0324 ≈ **4.4 × 10⁴ N C⁻¹**, radially outward.

**2.5** A parallel plate capacitor with air between the plates has capacitance 8 pF. What will its capacitance be if the plate separation is halved and the gap is filled with a substance of dielectric constant 6?

**Solution:** C₀ = ε₀A/d = 8 pF.

New capacitance C = Kε₀A/(d/2) = 2K × (ε₀A/d) = 2 × 6 × 8 pF

**C = 96 pF**

**2.6** Three capacitors, each of 9 pF, are connected in series. (a) What is the total capacitance? (b) What is the potential difference across each if the combination is connected to a 120 V supply?

**Solution:**

(a) 1/C = 1/9 + 1/9 + 1/9 = 3/9 ⇒ **C = 3 pF**

(b) In series each capacitor carries the same charge Q = CV = 3 × 10⁻¹² × 120 = 3.6 × 10⁻¹⁰ C. Since all are equal, V on each = Q/C₁ = 3.6 × 10⁻¹⁰/(9 × 10⁻¹²) = **40 V** (the 120 V divides equally).

**2.7** Capacitors of 2 pF, 3 pF and 4 pF are connected in parallel. (a) What is the total capacitance? (b) Find the charge on each if the combination is connected to a 100 V supply.

**Solution:**

(a) C = 2 + 3 + 4 = **9 pF**

(b) Each has V = 100 V across it, so Q = CᵢV:

- 2 pF: Q = 2 × 10⁻¹² × 100 = **2 × 10⁻¹⁰ C**
- 3 pF: Q = **3 × 10⁻¹⁰ C**
- 4 pF: Q = **4 × 10⁻¹⁰ C**

(Total 9 × 10⁻¹⁰ C = 9 pF × 100 V, as expected.)

**2.8** In a parallel plate capacitor with air between the plates, each plate has area 6 × 10⁻³ m² and the plates are 3 mm apart. Find its capacitance. If it is connected to a 100 V supply, what charge is on each plate?

**Solution:**

C = ε₀A/d = 8.85 × 10⁻¹² × 6 × 10⁻³/(3 × 10⁻³) = 17.7 × 10⁻¹² F

**C ≈ 17.7 pF (about 18 pF)**

Q = CV = 17.7 × 10⁻¹² × 100 = **1.77 × 10⁻⁹ C** (about 1.8 × 10⁻⁹ C). One plate carries +1.77 × 10⁻⁹ C and the other −1.77 × 10⁻⁹ C.

**2.9** In the capacitor of Exercise 2.8, a 3 mm thick mica sheet (dielectric constant 6) is inserted between the plates, filling the gap. Explain what happens (a) while the voltage supply stays connected, (b) after the supply has been disconnected.

**Solution:** With mica filling the gap, C′ = KC = 6 × 17.7 pF ≈ **106 pF** in both cases.

(a) **Supply connected:** the potential difference is held at 100 V. The charge rises to

Q′ = C′V = 106.2 × 10⁻¹² × 100 ≈ **1.06 × 10⁻⁸ C** (six times the earlier charge; the extra charge flows in from the supply).

(b) **Supply disconnected:** the charge on the plates cannot change, Q = 1.77 × 10⁻⁹ C. The potential difference falls to

V′ = Q/C′ = 1.77 × 10⁻⁹/(106.2 × 10⁻¹²) ≈ **16.7 V** (one-sixth of 100 V).

**2.10** A 12 pF capacitor is connected to a 50 V battery. How much electrostatic energy is stored in it?

**Solution:**

U = ½CV² = ½ × 12 × 10⁻¹² × (50)² = 6 × 10⁻¹² × 2500

**U = 1.5 × 10⁻⁸ J**

**2.11** A 600 pF capacitor is charged by a 200 V supply. It is then disconnected and connected to another uncharged 600 pF capacitor. How much electrostatic energy is lost in the process?

**Solution:**

Initial energy: U₁ = ½CV² = ½ × 600 × 10⁻¹² × (200)² = 300 × 10⁻¹² × 4 × 10⁴ = 1.2 × 10⁻⁵ J

Charge Q = CV = 600 × 10⁻¹² × 200 = 1.2 × 10⁻⁷ C. After connection this charge spreads over the combination of 1200 pF (two equal capacitors in parallel), so the common voltage is

V′ = Q/(2C) = 1.2 × 10⁻⁷/(1200 × 10⁻¹²) = 100 V

Final energy: U₂ = ½ × 1200 × 10⁻¹² × (100)² = 6 × 10⁻⁶ J

Energy lost = U₁ − U₂ = 1.2 × 10⁻⁵ − 0.6 × 10⁻⁵ = **6 × 10⁻⁶ J** (half the initial energy, lost as heat and radiation during the flow of charge).

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** A 10 pF air-filled parallel plate capacitor is charged to 100 V. A dielectric slab of K = 5 is then slid in to fill the gap completely. Find the final stored energy (a) if the battery stays connected, (b) if the battery was disconnected first. Explain why the two answers differ.

::: solve
Step: Initial energy U₀ = ½C₀V² = ½ × 10 × 10⁻¹² × 100² = 5 × 10⁻⁸ J; charge Q₀ = C₀V = 10⁻⁹ C. With the slab, C = KC₀ = 50 pF.
Step: Battery connected: V stays 100 V, so U = ½CV² = ½ × 50 × 10⁻¹² × 10⁴ = 2.5 × 10⁻⁷ J, five times U₀.
Step: Battery disconnected: Q stays 10⁻⁹ C, so U = Q²/(2C) = 10⁻¹⁸/(10⁻¹⁰) = 1.0 × 10⁻⁸ J, one-fifth of U₀.
Answer: With the battery connected the energy rises to 2.5 × 10⁻⁷ J; with it disconnected the energy falls to 1.0 × 10⁻⁸ J. The difference comes from what is held fixed. A connected battery keeps V fixed, so it pushes extra charge (4 × 10⁻⁹ C) onto the plates and does work on the system, raising the stored energy K times. An isolated capacitor keeps Q fixed; the field pulls the slab in and does work on it, so the stored energy drops K times, since U = Q²/2C and C has become K times larger.
:::

**Q2.** Three equipotential planes, at 10 V, 20 V and 30 V, are parallel to the y–z plane and spaced 2 cm apart, with the potential increasing along +x. Find the electric field, and the work done by the field when a −2 μC charge moves from the 30 V plane to the 10 V plane. Does the path matter?

::: solve
Step: Field is normal to the equipotentials, i.e. along the x-axis, and points towards decreasing potential, i.e. along −x.
Step: Magnitude: |E| = |ΔV|/Δl = 10 V/0.02 m = 500 V m⁻¹. So E = 500 V m⁻¹ along −x (uniform, since spacing is equal).
Step: Work by field from A (30 V) to B (10 V): W = q(V_A − V_B) = (−2 × 10⁻⁶)(30 − 10) = −4 × 10⁻⁵ J.
Answer: The field is uniform, 500 V m⁻¹, directed along −x, because E always points from higher to lower potential and its size is the potential change per unit normal distance (10 V per 2 cm). The field does −4 × 10⁻⁵ J of work on the −2 μC charge: a negative charge moving towards lower potential gains potential energy, so an external agent must supply that energy. Since the electrostatic force is conservative, this answer depends only on the start and end potentials and is the same for every path between the two planes.
:::

### Long answer question (5 marks)

**Q3.** Derive the capacitance of a parallel plate capacitor and the energy it stores, and show that the energy can be regarded as stored in the field with density ½ε₀E². Apply your results to a capacitor with plates of area 2 × 10⁻² m², separation 1 mm, connected to 200 V.

::: solve
Step: Plates of area A carry ±Q, so σ = Q/A. Treating them as large sheets, fields add between the plates and cancel outside: E = σ/ε₀ inside, zero outside (fringing ignored).
Step: The field is uniform, so V = Ed = Qd/(ε₀A), giving C = Q/V = ε₀A/d.
Step: Charging by moving small charges δQ′ against V′ = Q′/C needs work (Q′/C)δQ′; integrating from 0 to Q gives U = Q²/(2C) = ½CV².
Step: Substituting Q = σA = ε₀EA and C = ε₀A/d: U = (½ε₀E²)(Ad); Ad is the volume holding the field, so u = ½ε₀E².
Step: Numbers: C = 8.85 × 10⁻¹² × 0.02/10⁻³ = 177 pF; Q = 3.54 × 10⁻⁸ C; E = 200/10⁻³ = 2 × 10⁵ V m⁻¹.
Step: U = ½ × 1.77 × 10⁻¹⁰ × 200² = 3.54 × 10⁻⁶ J; u = ½ × 8.85 × 10⁻¹² × (2 × 10⁵)² = 0.177 J m⁻³; u × Ad = 0.177 × 2 × 10⁻⁵ = 3.54 × 10⁻⁶ J.
Answer: For two large plates of area A and separation d carrying ±Q, each plate acts as a sheet producing a field σ/2ε₀. Between the plates the two fields point the same way and add to σ/ε₀; outside they cancel. Because this field is uniform, the potential difference is simply Ed = Qd/(ε₀A), so the capacitance C = Q/V = ε₀A/d depends only on the area, the gap and the medium.
Answer: To charge the capacitor, charge is moved bit by bit from one plate to the other against a potential difference that grows in proportion to the charge already moved. Adding up the work Q′δQ′/C from zero to Q gives U = Q²/2C, which can also be written ½CV² or ½QV. Writing Q = ε₀EA and C = ε₀A/d turns this into U = ½ε₀E² × Ad. Since Ad is exactly the volume where the field exists, it is natural to say the energy is stored in the field, with energy density ½ε₀E², a result that holds for any electrostatic field in vacuum.
Answer: For A = 2 × 10⁻² m², d = 1 mm and V = 200 V, the capacitance is 177 pF and each plate holds 3.54 × 10⁻⁸ C. The field between the plates is 2 × 10⁵ V m⁻¹, well below the 3 × 10⁶ V m⁻¹ breakdown strength of air. The stored energy from ½CV² is 3.54 × 10⁻⁶ J, and the energy density 0.177 J m⁻³ multiplied by the 2 × 10⁻⁵ m³ volume gives the same 3.54 × 10⁻⁶ J, confirming the field picture.
:::

## Practice questions

1. (1 mark) Why can two equipotential surfaces never cross each other?
2. (1 mark) A hollow metal sphere of radius 10 cm carries a charge of 2 nC. What are the electric field and the potential at its centre?
3. (2 marks) A point charge of 5 nC is fixed in air. How much work is needed to move a 1 nC charge from a point 30 cm away to a point 15 cm away from it?
4. (2 marks) A short dipole has moment 4 × 10⁻⁹ C m. Find the potential at a distance of 20 cm from its centre (a) on its axis on the positive-charge side, (b) along a line at 60° to the axis, (c) on its equatorial line.
5. (2 marks) An electron is accelerated from rest through a potential difference of 500 V. Find its kinetic energy in eV and in joules, and its final speed (mass of electron 9.1 × 10⁻³¹ kg).
6. (3 marks) Capacitors of 3 μF and 6 μF are joined in series, and this pair is joined in parallel with a 2 μF capacitor. The network is connected to a 12 V battery. Find the equivalent capacitance, the charge on each capacitor, the voltage across the 3 μF capacitor, and the total energy stored.
7. (3 marks) Charges +1 μC, +1 μC and −2 μC sit at the corners of an equilateral triangle of side 10 cm. Find the electrostatic potential energy of the system. How much work is needed to separate the charges to infinity?
8. (3 marks) A dipole of moment 2 × 10⁻⁸ C m is in a uniform field of 5 × 10⁴ N C⁻¹. Find (a) the maximum torque on it, (b) the torque when it makes 30° with the field, (c) the work needed to turn it from the stable position to a position perpendicular to the field.
9. (5 marks) Derive an expression for the capacitance of a parallel plate capacitor (plate area A, separation d) when a dielectric slab of thickness t (< d) and dielectric constant K is placed between the plates. Use it to find the capacitance for A = 0.02 m², d = 4 mm, t = 2 mm, K = 4, and compare with the value without the slab.
10. (Case-based, 4 marks) A heart defibrillator stores energy in a 50 μF capacitor charged to 2.0 kV and then discharges it through the patient's chest in about 2 ms. (a) How much energy is stored? (b) What charge flows? (c) What is the average power delivered during the 2 ms pulse? (d) To what voltage must the same capacitor be charged to store 200 J?

### Answers

1. If two equipotential surfaces crossed, every point on the line of intersection would have two different potentials at the same time, which is impossible. Also, the field there would have to be normal to both surfaces, giving two directions of E at one point, which cannot be.
2. Inside a conductor E = 0, so **E = 0 at the centre**. The potential is constant inside and equal to the surface value: V = 9 × 10⁹ × 2 × 10⁻⁹/0.1 = **180 V**.
3. V(30 cm) = 9 × 10⁹ × 5 × 10⁻⁹/0.3 = 150 V; V(15 cm) = 300 V. W = q(V_final − V_initial) = 1 × 10⁻⁹ × (300 − 150) = **1.5 × 10⁻⁷ J**.
4. V = p cos θ/(4πε₀r²). p/(4πε₀r²) = 9 × 10⁹ × 4 × 10⁻⁹/(0.2)² = 36/0.04 = 900 V. (a) θ = 0°: **900 V**. (b) θ = 60°: 900 × 0.5 = **450 V**. (c) θ = 90°: **0 V**.
5. KE = eV = **500 eV** = 500 × 1.6 × 10⁻¹⁹ = **8 × 10⁻¹⁷ J**. v = √(2KE/m) = √(2 × 8 × 10⁻¹⁷/9.1 × 10⁻³¹) ≈ **1.33 × 10⁷ m s⁻¹**.
6. Series pair: 1/C′ = 1/3 + 1/6 = 1/2 ⇒ C′ = 2 μF. Total C = 2 + 2 = **4 μF**. Charge on 2 μF: 2 × 12 = **24 μC**. Charge on each of 3 μF and 6 μF (same, in series): C′V = 2 × 12 = **24 μC**. Voltage on 3 μF = 24/3 = **8 V** (and 4 V on the 6 μF; 8 + 4 = 12 V). Energy = ½CV² = ½ × 4 × 10⁻⁶ × 144 = **2.88 × 10⁻⁴ J**.
7. Pairs: (+1, +1): +1; (+1, −2) twice: −2 each. U = (9 × 10⁹/0.1)(1 − 2 − 2) × 10⁻¹² = 9 × 10¹⁰ × (−3 × 10⁻¹²) = **−0.27 J**. Work to separate them to infinity (where U = 0) = 0 − (−0.27) = **+0.27 J**.
8. pE = 2 × 10⁻⁸ × 5 × 10⁴ = 1 × 10⁻³. (a) τ_max = pE = **1 × 10⁻³ N m** (at 90°). (b) τ = pE sin 30° = **5 × 10⁻⁴ N m**. (c) W = pE(cos 0° − cos 90°) = **1 × 10⁻³ J**.
9. Plate charge density σ gives E₀ = σ/ε₀ in the air (total thickness d − t) and E₀/K in the slab (thickness t). V = E₀(d − t) + E₀t/K = (Q/ε₀A)(d − t + t/K). So **C = Q/V = ε₀A/(d − t + t/K)**. Numbers: d − t + t/K = 4 − 2 + 0.5 = 2.5 mm. C = 8.85 × 10⁻¹² × 0.02/(2.5 × 10⁻³) = **7.08 × 10⁻¹¹ F ≈ 70.8 pF**. Without slab: 8.85 × 10⁻¹² × 0.02/(4 × 10⁻³) = **44.3 pF**. The slab raises C by a factor 1.6.
10. (a) U = ½CV² = ½ × 50 × 10⁻⁶ × (2000)² = **100 J**. (b) Q = CV = 50 × 10⁻⁶ × 2000 = **0.1 C**. (c) P = U/t = 100/(2 × 10⁻³) = **5 × 10⁴ W (50 kW)**. (d) U ∝ V², so for twice the energy V = 2000 × √2 ≈ **2.83 kV**.
