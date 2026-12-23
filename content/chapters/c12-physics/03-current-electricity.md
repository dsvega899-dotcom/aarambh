---
title: Current Electricity
chapter: 3
summary: Electric current, drift of electrons, Ohm's law and resistivity, temperature dependence, electrical power, cells and emf, cells in series and parallel, Kirchhoff's rules and the Wheatstone bridge. NCERT Class 12 Physics, Chapter 3, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Physics Part I, Class 12, Chapter 3, current rationalised book), in book order:

- ✅ 3.1 Introduction
- ✅ 3.2 Electric Current
- ✅ 3.3 Electric Currents in Conductors
- ✅ 3.4 Ohm's Law (resistance, resistivity, current density, j = σE)
- ✅ 3.5 Drift of Electrons and the Origin of Resistivity · Example 3.1 (drift speed in copper) · Example 3.2 (five conceptual questions)
- ✅ 3.5.1 Mobility
- ✅ 3.6 Limitations of Ohm's Law
- ✅ 3.7 Resistivity of Various Materials
- ✅ 3.8 Temperature Dependence of Resistivity · Example 3.3 (nichrome toaster) · Example 3.4 (platinum resistance thermometer)
- ✅ 3.9 Electrical Energy, Power (including power transmission)
- ✅ 3.10 Cells, emf, Internal Resistance
- ✅ 3.11 Cells in Series and in Parallel
- ✅ 3.12 Kirchhoff's Rules · Example 3.5 (cube of resistors) · Example 3.6 (two-source network)
- ✅ 3.13 Wheatstone Bridge · Example 3.7 (unbalanced bridge)
- ✅ Summary (with the table of physical quantities) · Points to ponder
- ✅ All NCERT exercise questions solved (Exercises 3.1–3.9)

> **CBSE 2026-27:** This chapter is Unit II (Current Electricity). Units I and II (Electrostatics + Current Electricity) together carry **16 marks** out of the 70-mark theory paper (Units I+II 16; III+IV 17; V+VI 18; VII+VIII 12; IX 7). The syllabus for this unit covers: electric current, flow of charges in a metallic conductor, drift velocity, mobility and their relation with current; Ohm's law; V–I characteristics (linear and non-linear); electrical energy and power; resistivity and conductivity; temperature dependence of resistance; internal resistance, potential difference and emf of a cell; combination of cells in series and parallel; Kirchhoff's rules; Wheatstone bridge. The metre bridge, potentiometer, colour code of resistors and series/parallel combination of resistors as a separate topic are **not** in the current rationalised chapter, so they are not taught here.

## 3.1 Introduction

In the first two chapters, charges were either at rest or their motion did not matter. Electrostatics is the physics of charges that stay put. In this chapter the charges **move**, and their motion is called an **electric current**.

Currents are everywhere. A lightning bolt is a short, violent burst of charge flowing from a cloud to the ground (or between clouds). That flow is not steady. By contrast, a torch bulb glowing from its cells, or a wall clock ticking on a battery, has a **steady current**: charge flows smoothly and at a constant rate. This chapter builds the basic laws of such steady currents, explains where resistance comes from at the level of electrons, and then gives the tools (Kirchhoff's rules) to analyse any circuit made of cells and resistors.

## 3.2 Electric Current

Picture a small flat surface held across the path along which charges are moving. Positive charges may cross it in one direction and negative charges in the other. Suppose in a time interval t, a net positive charge q⁺ crosses in the "forward" direction and a net negative charge q⁻ crosses in the same forward direction. The **net charge** that has crossed in the forward direction is q = q⁺ − q⁻. (Negative charge moving backwards counts the same as positive charge moving forwards.)

If q is proportional to t, the current is steady and is defined as

**I = q / t**

If the flow is not steady, we look at a very small interval Δt. If ΔQ is the net charge crossing in the interval from t to t + Δt, the current at time t is the limit

**I(t) = lim (Δt → 0) ΔQ/Δt**

**Unit:** the SI unit of current is the **ampere (A)**. It is one of the SI base units; its formal definition uses the magnetic effect of currents (next chapter). 1 A = 1 C s⁻¹.

**Typical sizes of currents:**

| Situation | Order of current |
|---|---|
| Lightning stroke | tens of thousands of amperes |
| Household appliances | about one to a few amperes |
| Signals in our nerves | microamperes (10⁻⁶ A) |

Even though we draw an arrow to show which way a current flows, **current is a scalar**: two currents meeting at a junction simply add arithmetically, not like vectors.

## 3.3 Electric Currents in Conductors

A charge placed in an electric field feels a force, and if it is free to move, it moves and forms a current. In nature, free charges are found in the ionosphere and in some solutions and gases. Inside atoms, electrons and nuclei are held together, so most charges are bound.

What makes a material a **conductor** is that some of its charges are free to move through the whole body:

- In **metals** (solid conductors), the positive ions are fixed at lattice sites. Some electrons (roughly one per atom in copper) are not tied to any atom; these **free electrons** carry the current.
- In **electrolytic solutions**, both positive and negative ions can move and both carry current.

This chapter deals with solid metallic conductors.

**No field applied.** Free electrons are in rapid thermal motion. They keep colliding with the fixed ions. After a collision an electron comes out with the same speed as before but in a random direction. Because the directions are random, if you average over all electrons, the average velocity is zero. Equal numbers cross any surface in either direction, so there is **no net current**.

**Field applied (the cylinder picture).** Imagine a metal cylinder of radius R. At one end we place a thin circular disc carrying charge +Q spread uniformly, and at the other end a similar disc with −Q. This sets up an electric field inside, directed from the +Q end to the −Q end. Free electrons are pushed towards the +Q end and move to neutralise the charges. While they move, a current flows. But very soon the end charges are neutralised, the field disappears and the current stops.

So a single setup like this gives only a brief current. **To keep a steady current, the end charges must be continuously replenished**, that is, something must keep removing the electrons that arrive at one end and feeding them back at the other. A cell or battery does exactly this job (Section 3.10). The rest of the chapter assumes such a source is present.

## 3.4 Ohm's Law

In 1828 G.S. Ohm found experimentally that, for a conductor such as a metal wire kept under fixed physical conditions, the current I through it is proportional to the potential difference V across its ends:

V ∝ I, or **V = R I**

The constant R is the **resistance** of the conductor. Its SI unit is the **ohm (Ω)**: 1 Ω = 1 V/A.

### How R depends on the size of the conductor

Take a rectangular slab of length l and cross-sectional area A, carrying current I with potential difference V; so R = V/I.

**Effect of length.** Place two identical slabs end to end, so the total length is 2l but the area is still A. The same current I flows through both. Each slab needs a potential difference V to drive I, so the combination needs 2V. Its resistance is 2V/I = 2R. Doubling length doubles resistance, so **R ∝ l**.

**Effect of area.** Now imagine the original slab cut lengthwise into two halves, each of length l and area A/2. With the full voltage V across the slab, current I flows in total, so each half carries I/2 with the same V across it. Each half's resistance is V/(I/2) = 2R. Halving area doubles resistance, so **R ∝ 1/A**.

Putting both together:

**R = ρ l / A**

The constant ρ (rho) depends only on the **material** (and its temperature), not on the shape. It is called the **resistivity**. Its SI unit is the **ohm metre (Ω m)**. Ohm's law can then be written as

V = I ρ l / A

### Current density and the microscopic form of Ohm's law

The **current density** j is the current per unit area taken normal to the flow:

**j = I / A** (SI unit A m⁻²)

Now, with a uniform field E inside the conductor of length l, V = E l. Substituting I = jA into V = Iρl/A gives

E l = j ρ l, so **E = ρ j**, or equivalently **j = σ E**, where **σ = 1/ρ** is the **conductivity** (SI unit S m⁻¹, siemens per metre).

In vector form, **j** = σ**E**. This is the "local" or microscopic version of Ohm's law: at each point of the material the current density is proportional to the field there. Ohm's law is obeyed whenever ρ (or σ) does not depend on E.

## 3.5 Drift of Electrons and the Origin of Resistivity

![Zigzag path of a free electron colliding with fixed ions: with an electric field E applied, its net displacement P to P′ is opposite to E, while conventional current is along E](diagrams/c12-physics/ch03-electron-drift.svg)

### The picture with no field

Consider N free electrons in a metal. The i-th electron has velocity **v**ᵢ just after its latest collision. Their directions are random, so

(1/N) Σ **v**ᵢ = 0

The average velocity is zero: no drift, no current.

### Switching on a field E

Every electron now feels a force −e**E**, so it accelerates with

**a** = −e**E**/m

where m is the electron's mass. Consider the i-th electron at some instant t. Let tᵢ be the time elapsed since its last collision, and **v**ᵢ its velocity just after that collision. Its velocity now is

**V**ᵢ = **v**ᵢ − (e**E**/m) tᵢ

Collisions keep resetting the motion, so each electron's extra velocity builds up only until its next collision. Averaging over all N electrons:

- the average of **v**ᵢ is zero (random directions);
- the average of tᵢ is called the **relaxation time τ**, the mean time between successive collisions (in metals, of the order of 10⁻¹⁴ s).

So the average velocity of electrons, called the **drift velocity**, is

**v_d = −(e**E**/m) τ**

The minus sign shows the electrons drift **opposite to E**. Its size is **|v_d| = eEτ/m**. Note that the electrons do not keep speeding up: each collision wipes out the directed velocity gained, so on average they move with a constant drift velocity. This is a key idea: a steady current needs a steady field, not a force that keeps increasing speed.

### From drift velocity to current

Take a plane area A inside the conductor, normal to **E**. Let n be the number of free electrons per unit volume. In a small time Δt, every electron within a distance |v_d|Δt on the appropriate side of A crosses it (these lie in a cylinder of volume A|v_d|Δt). The number crossing is n A |v_d| Δt, each with charge −e. As **E** points one way and electrons go the other way, the charge carried in the direction of **E** is positive and equals e n A |v_d| Δt. Thus

I Δt = n e A |v_d| Δt, so **I = n e A |v_d|**

Substituting |v_d| = eEτ/m:

I = (n e² τ A / m) E, and so the current density is

**j = I/A = (n e² τ / m) E**

Comparing with j = σE:

**σ = n e² τ / m** and **ρ = 1/σ = m / (n e² τ)**

This is a beautiful result: Ohm's law arises from a simple picture of electrons drifting between collisions, and the **resistivity depends on n (how many carriers) and τ (how often they collide)**. Since neither n nor τ depends on E, ρ is independent of E, which is exactly Ohm's law. In vector form, **j** = (ne²τ/m)**E**.

**Example 3.1.** (a) A copper wire with cross-section 1.0 × 10⁻⁷ m² carries 1.5 A. Assuming each copper atom gives one free electron, estimate the average drift speed. Take density of copper 9.0 × 10³ kg m⁻³ and atomic mass 63.5 u. (b) Compare this drift speed with (i) the thermal speed of copper atoms at room temperature (300 K), and (ii) the speed at which the electric field travels along the wire to set up the drift (about 3.0 × 10⁸ m/s).

**Solution.** (a) First find n.

Moles per m³ = (9.0 × 10³ kg)/(63.5 × 10⁻³ kg mol⁻¹) = 1.417 × 10⁵ mol.

Atoms (and free electrons) per m³: n = 1.417 × 10⁵ × 6.0 × 10²³ ≈ **8.5 × 10²⁸ m⁻³**.

Then |v_d| = I/(n e A) = 1.5 / (8.5 × 10²⁸ × 1.6 × 10⁻¹⁹ × 1.0 × 10⁻⁷)
= 1.5 / (1.36 × 10³) ≈ **1.1 × 10⁻³ m s⁻¹ = 1.1 mm s⁻¹**.

(b) (i) The thermal speed of a copper atom of mass M at temperature T is of order √(k_B T / M).
M = 63.5 × 1.66 × 10⁻²⁷ kg ≈ 1.05 × 10⁻²⁵ kg; k_B T = 1.38 × 10⁻²³ × 300 = 4.14 × 10⁻²¹ J.
√(4.14 × 10⁻²¹ / 1.05 × 10⁻²⁵) ≈ √(3.9 × 10⁴) ≈ **2 × 10² m s⁻¹**.
Ratio v_d / v_thermal ≈ 1.1 × 10⁻³ / 2 × 10² ≈ 5 × 10⁻⁶, i.e. **about 10⁻⁵**. The drift is tiny compared with random thermal motion.

(ii) Ratio v_d / (speed of field) = 1.1 × 10⁻³ / 3.0 × 10⁸ ≈ 3.7 × 10⁻¹², i.e. the drift speed is **smaller by a factor of the order of 10⁻¹¹ or less**. The field (the "signal") travels almost at the speed of light, while electrons crawl at about a millimetre per second.

**Example 3.2.** Answer these conceptual questions.
(a) Electrons drift only a few mm per second. Why then does a lamp light up almost the instant we close the switch?
(b) The field accelerates electrons, so why do they settle down to a steady drift speed?
(c) If drift speed is small and the electron's charge is tiny, how can we get large currents?
(d) When electrons drift in a metal from lower to higher potential, do all free electrons move in the same direction?
(e) Are electron paths between collisions straight lines (i) without a field, (ii) with a field?

**Solution.**
(a) Closing the switch sets up the electric field throughout the whole circuit almost instantly (it spreads at nearly the speed of light). Free electrons are already present everywhere in the wire, including inside the filament. So electrons at every point start drifting at once; current begins in the filament immediately. No electron needs to travel from the switch to the lamp.
(b) Between collisions each electron gains velocity opposite to E. But at every collision it loses this directed velocity and starts afresh in a random direction. On average, the speed gained in one relaxation time τ is all it keeps, giving a constant average drift velocity eEτ/m.
(c) Because the number of free electrons per unit volume is enormous, about 10²⁹ m⁻³. Since I = neAv_d, a huge n makes up for a small v_d and small e.
(d) No. Each electron still has a large random thermal velocity in every direction. The drift velocity is only a small common velocity superimposed on these random velocities. It is only the average that points from lower to higher potential.
(e) (i) Without a field, an electron moves freely between collisions, so its path is a straight line. (ii) With a field it is accelerated by a constant force in a fixed direction, so in general the path between collisions is **curved** (like a projectile's parabola).

### 3.5.1 Mobility

Conductivity comes from moving charges. In metals and semiconductors the carriers are electrons; in some semiconductors there are also positive carriers (holes, studied in Chapter 14); in electrolytes, positive and negative ions.

How "easily" a carrier moves in a field is measured by its **mobility μ**, defined as the magnitude of drift velocity per unit electric field:

**μ = |v_d| / E**

Since |v_d| = eEτ/m, for electrons

**μ = eτ / m**

where τ is the average collision time for electrons. **SI unit of mobility: m² V⁻¹ s⁻¹** (from (m/s)/(V/m)); a commonly used practical unit is cm² V⁻¹ s⁻¹ (= 10⁻⁴ m² V⁻¹ s⁻¹). Mobility is taken as **positive**. Using it, the current can be written I = neAμE, and the conductivity as σ = neμ.

## 3.6 Limitations of Ohm's Law

Ohm's law fits a wide class of materials, but it is **not a basic law of nature**. Materials and devices that do not obey it are very important in electronics. The ways in which the simple proportionality V ∝ I fails are of three kinds:

**(a) V stops being proportional to I.** For a "good" conductor, the V–I graph is a straight line through the origin over the usual range, but at large currents it bends away from the straight line. (Heating changes the resistance; strong fields can also cause departure.)

**(b) The relation depends on the sign of V.** If a voltage V gives current I, reversing V (same magnitude) does **not** just give −I of the same size. A semiconductor **diode** is the standard example: in one direction (forward) the current rises steeply once V passes a small value; in the reverse direction only a tiny current flows until a large reverse voltage is reached. NCERT's graph for a diode uses different scales for the positive and negative axes to show this.

**(c) The relation is not unique.** For the same current I there can be more than one value of V. A material like **gallium arsenide (GaAs)** shows this: as V increases, I first rises, then falls over a range (a region of negative slope), then rises again. So the curve "folds back" and one current corresponds to several voltages.

Materials that follow V = RI with constant R are **ohmic**; others are **non-ohmic**. Note that the equation R = V/I can still be used to *define* a resistance at any point for any device, but only for ohmic conductors is it a constant.

## 3.7 Resistivity of Various Materials

Materials are grouped into three classes according to resistivity, which increases in this order:

| Class | Typical resistivity | Examples |
|---|---|---|
| **Metals (conductors)** | low, about 10⁻⁸ Ω m to 10⁻⁶ Ω m | silver, copper, aluminium |
| **Semiconductors** | in between metals and insulators | silicon, germanium |
| **Insulators** | very high: 10¹⁸ times that of metals, or more | ceramic, rubber, plastics |

Key facts NCERT emphasises:
- The resistivity of a semiconductor **decreases** as its temperature rises (unlike metals).
- The resistivity of a semiconductor is changed greatly by adding small amounts of suitable impurities. This is the basis of semiconductor devices used in electronics.

Since insulators can be 10¹⁸ or more times as resistive as metals, resistivity spans an enormous range across common materials, wider than almost any other physical property.

## 3.8 Temperature Dependence of Resistivity

The resistivity of every material depends on temperature, and different classes behave differently.

**Metals.** Over a limited range of temperature, the resistivity of a metal is given approximately by

**ρ_T = ρ₀ [1 + α (T − T₀)]**

where ρ_T is the resistivity at temperature T, ρ₀ at a reference temperature T₀, and **α is the temperature coefficient of resistivity**. Rearranging, α = (ρ_T − ρ₀)/[ρ₀(T − T₀)]: the fractional change in resistivity per degree. Its dimension is (temperature)⁻¹, unit °C⁻¹ or K⁻¹. For metals **α is positive** (resistivity rises with temperature). Because R = ρl/A and thermal expansion of l and A is tiny, the same formula holds for resistance: **R_T = R₀[1 + α(T − T₀)]**.

The linear formula means a graph of ρ_T against T is a straight line. For **copper**, the graph is close to a straight line over a wide range at ordinary temperatures, but at **low temperatures** it curves away (it is not linear there). Far from the reference temperature the linear formula should not be trusted.

**Alloys.** Some alloys, such as **nichrome** (an alloy of nickel, iron and chromium), have a very **weak dependence** of resistivity on temperature: the graph of ρ against absolute temperature rises only slightly. **Manganin** and **constantan** behave similarly. Because their resistance hardly changes with temperature (and their resistivity is fairly high), they are widely used for **wire-bound standard resistors**.

**Semiconductors.** For semiconductors (and insulators), the resistivity **decreases** with increasing temperature, and quite steeply. Their α is therefore negative over typical ranges.

**Explaining these trends with ρ = m/(ne²τ).**
- In a **metal**, n (number of free electrons per unit volume) hardly depends on temperature. But as temperature rises, the electrons move faster and the ions vibrate more, so collisions become more frequent and **τ decreases**. Smaller τ means larger ρ. So a metal's resistivity increases with temperature.
- In **insulators and semiconductors**, n itself **increases** with temperature (more electrons are freed by thermal energy). This increase more than compensates for the decrease in τ, so ρ **decreases** as temperature rises.

**Example 3.3.** A toaster element is made of nichrome. With a negligibly small current, its resistance at room temperature (27.0 °C) is 75.3 Ω. On a 230 V supply the current settles, after a few seconds, to a steady 2.68 A. Find the steady temperature of the element, using an average temperature coefficient of resistance for nichrome of 1.70 × 10⁻⁴ °C⁻¹ over the range involved.

**Solution.** Hot (steady) resistance: R₂ = 230 V / 2.68 A ≈ 85.8 Ω.
Use R₂ = R₁[1 + α(T₂ − T₁)] with R₁ = 75.3 Ω, T₁ = 27.0 °C:
T₂ − T₁ = (R₂ − R₁)/(αR₁) = (85.8 − 75.3)/(1.70 × 10⁻⁴ × 75.3) = 10.5/(1.280 × 10⁻²) ≈ 820 °C.
So T₂ = 820 + 27.0 = **847 °C** (about 850 °C).
The element heats up when switched on, its resistance rises, and so the current falls from its first value to the steady value. (Keeping R₂ unrounded gives about 849 °C; the answer is only as good as the "average" α.)

**Example 3.4.** A platinum resistance thermometer has a resistance of 5 Ω at the ice point (0 °C) and 5.23 Ω at the steam point (100 °C). In a hot bath its resistance is 5.795 Ω. Find the bath's temperature.

**Solution.** First find α from the two fixed points:
α = (R₁₀₀ − R₀)/(R₀ × 100) = (5.23 − 5)/(5 × 100) = 0.23/500 = **4.6 × 10⁻⁴ °C⁻¹**.
Then for the bath, R_t = R₀(1 + αt):
t = (R_t − R₀)/(R₀ α) = (5.795 − 5)/(5 × 4.6 × 10⁻⁴) = 0.795/(2.3 × 10⁻³) ≈ **345.65 °C**.

## 3.9 Electrical Energy, Power

Consider a conductor with ends A and B carrying a steady current I from A to B. Let V(A) and V(B) be the potentials of A and B. Since current flows from A to B, V(A) > V(B), and the potential difference across the conductor is V = V(A) − V(B) > 0.

In a time Δt, a charge ΔQ = IΔt passes from A to B. Its potential energy at A was ΔQ·V(A), and at B it is ΔQ·V(B). The change in potential energy is

ΔU_pot = ΔQ[V(B) − V(A)] = −ΔQ V = −I V Δt < 0

So the charges lose potential energy IVΔt. If they moved without collisions, energy conservation would make their kinetic energy rise by the same amount, ΔK = IVΔt, and they would keep speeding up. But in a conductor they move with a **steady drift velocity**, so their average kinetic energy does not change. Where does the energy go? Through **collisions** with the ions, it is handed to the lattice: the ions vibrate more strongly, and the conductor **heats up**.

Energy dissipated in time Δt: **ΔW = I V Δt**

Power (energy dissipated per unit time):

**P = ΔW/Δt = I V**

Using Ohm's law V = IR:

**P = I² R = V² / R**

This is called the **ohmic loss** or Joule heating in a resistor of resistance R carrying current I. It is what makes the filament of a bulb glow and a heater coil red-hot.

**Who supplies this power?** An external source, such as a cell, which converts its **chemical energy** into electrical energy at the rate needed. A resistor connected across a cell gets hot at the expense of the chemicals in the cell.

### Power transmission: why high voltages?

Electrical power is carried from a power station to homes and factories through transmission cables, which have some resistance R_c. Suppose a device needs power P and is supplied at voltage V, so the current in the cables is I = P/V. The power wasted as heat in the cables is

**P_c = I² R_c = P² R_c / V²**

For a fixed power P, the wasted power is **inversely proportional to V²**. Raising the transmission voltage by 10 times cuts the cable loss by 100 times. That is why power is transmitted over long distances at very **high voltages**. At the destination, **transformers** (Chapter 7) step the voltage down to safe values for use. High-voltage lines are dangerous, which is why they carry warning signs and are kept away from people.

## 3.10 Cells, emf, Internal Resistance

A **cell** (electrolytic cell) is the simple device that keeps a steady current flowing. It has two electrodes, the **positive electrode P** and the **negative electrode N**, dipped in an **electrolyte**. The electrodes exchange charge with the electrolyte by chemical reactions.

- The positive electrode P sets up a potential difference V₊ (V₊ > 0) between itself and the electrolyte right next to it. P is at a higher potential than this electrolyte.
- The negative electrode N develops a negative potential −V₋ (V₋ ≥ 0) relative to the electrolyte next to it.

When no current flows (open circuit), the electrolyte has the same potential throughout. So the potential difference between P and N is V₊ − (−V₋) = V₊ + V₋. This is called the **electromotive force (emf)** of the cell, ε:

**ε = V₊ + V₋ > 0**

In words, **the emf is the potential difference between the positive and negative electrodes when no current is drawn** (open circuit). Despite its name, emf is a potential difference, not a force; the name is historical. In the cell symbol, the **long thin line is the positive terminal** and the short thick line the negative terminal.

**Cell with a resistor.** Connect a resistor R across the cell. Current I flows from P through R to N in the outside circuit, and **inside the cell** it flows from N to P through the electrolyte. The electrolyte has a finite resistance r, called the **internal resistance** of the cell. The potential difference V across the terminals when current flows is

**V = ε − I r**

(the part Ir is "used up" inside the cell). Across the external resistor, V = IR. Combining, IR = ε − Ir, so

**I = ε / (R + r)**

Consequences:
- The terminal voltage V is **less than ε** when the cell supplies current. Only when I = 0 does V equal ε, which is why a voltmeter drawing negligible current reads the emf.
- The **maximum current** is drawn when R = 0 (terminals shorted): **I_max = ε/r**. In practice the internal resistance limits how much current a cell can deliver.
- Dry cells have fairly large internal resistance; secondary cells such as a **car battery** have very small r, so they can deliver large currents (needed for the starter motor).
- When a cell is being **charged** (current forced into the positive terminal), the terminal voltage is V = ε + Ir, larger than ε.

## 3.11 Cells in Series and in Parallel

![(a) Two cells in series: the positive of one joined to the negative of the next, equivalent emf ε₁ + ε₂ and internal resistance r₁ + r₂; (b) two cells in parallel between B₁ and B₂, with equivalent emf (ε₁r₂ + ε₂r₁)/(r₁ + r₂) and internal resistance r₁r₂/(r₁ + r₂)](diagrams/c12-physics/ch03-cells-series-parallel.svg)

Cells, like resistors, can be combined. We want the **single equivalent cell** (emf ε_eq, internal resistance r_eq) that behaves exactly like the combination.

### Series combination

Two cells: cell 1 (ε₁, r₁) between points A and B, cell 2 (ε₂, r₂) between B and C. The positive terminal of cell 1 is at A, its negative terminal is joined at B to the positive terminal of cell 2, and the negative terminal of cell 2 is at C. The same current I flows through both (inside them, from the negative to the positive terminal).

For each cell the terminal voltage is emf minus Ir:

V_AB = V(A) − V(B) = ε₁ − I r₁
V_BC = V(B) − V(C) = ε₂ − I r₂

Adding: V_AC = V(A) − V(C) = (ε₁ + ε₂) − I(r₁ + r₂)

Compare with a single cell between A and C: V_AC = ε_eq − I r_eq. So

**ε_eq = ε₁ + ε₂ and r_eq = r₁ + r₂**

**If a cell is reversed** (say the two negative terminals are joined at B), then V_BC = −ε₂ − Ir₂ and the result becomes **ε_eq = ε₁ − ε₂** (with ε₁ > ε₂), while r_eq = r₁ + r₂ still.

**Rule for n cells in series:** the equivalent emf is the **algebraic sum** of the emfs (counting a reversed cell as negative), and the equivalent internal resistance is the **sum** of the internal resistances.

### Parallel combination

Now join both positive terminals at a point B₁ and both negative terminals at B₂. Currents I₁ (from cell 1) and I₂ (from cell 2) leave B₁ and combine into the external current I:

I = I₁ + I₂

Both cells share the same terminal voltage V = V(B₁) − V(B₂):

V = ε₁ − I₁ r₁, so I₁ = (ε₁ − V)/r₁
V = ε₂ − I₂ r₂, so I₂ = (ε₂ − V)/r₂

Adding:

I = (ε₁/r₁ + ε₂/r₂) − V(1/r₁ + 1/r₂)

Solve for V:

V = (ε₁r₂ + ε₂r₁)/(r₁ + r₂) − I · r₁r₂/(r₁ + r₂)

Comparing with V = ε_eq − I r_eq:

**ε_eq = (ε₁r₂ + ε₂r₁)/(r₁ + r₂)** and **r_eq = r₁r₂/(r₁ + r₂)**

These can be written neatly as

**1/r_eq = 1/r₁ + 1/r₂** and **ε_eq/r_eq = ε₁/r₁ + ε₂/r₂**

If one cell is connected the other way round (its negative terminal at B₁), simply replace its ε by −ε.

**Rule for n cells in parallel:** 1/r_eq = Σ (1/rᵢ) and ε_eq/r_eq = Σ (εᵢ/rᵢ).

**Useful special case (not in NCERT's text but follows directly):** n identical cells (ε, r) in parallel give ε_eq = ε and r_eq = r/n: the emf does not increase, but the internal resistance drops, so more current can be drawn.

## 3.12 Kirchhoff's Rules

Real circuits often contain several cells and resistors connected in complicated ways (networks). Simple series–parallel reduction is not always possible. **Gustav Robert Kirchhoff** gave two rules that work for any network.

**Before applying the rules (conventions):**
1. Choose a current, with an assumed direction, in each branch. If the answer comes out negative, the actual current flows the other way; the magnitude is still right.
2. Going through a resistor **along** the assumed current, the potential **drops** by IR (so add −IR); going against the current, it rises (add +IR).
3. Going through a cell from its **negative to positive** terminal, the potential **rises** by ε (add +ε); going from positive to negative, add −ε. This is true whatever the direction of the current in the cell. (Internal resistances are treated as resistors.)

![(a) Junction rule: total current entering a junction equals total current leaving it, I₁ + I₂ = I₃ + I₄; (b) Loop rule: going round a closed loop containing a cell ε and resistors R₁, R₂, the potential changes add to zero, ε − IR₁ − IR₂ = 0](diagrams/c12-physics/ch03-kirchhoff-rules.svg)

**(a) Junction rule.** At any junction, **the sum of currents entering equals the sum of currents leaving**. Equivalently, the algebraic sum of currents at a junction is zero.

*Why:* this is **conservation of charge**. With steady currents, charge does not pile up at a junction or anywhere else; whatever flows in each second must flow out. The rule applies equally to a point on a wire with one current in and one out (they must be equal) and does not depend on how the wires are bent or oriented.

**(b) Loop rule.** **The algebraic sum of changes in potential around any closed loop (containing resistors and cells) is zero.**

*Why:* the electrostatic potential at a point has one definite value. If you start at a point and come back to it along any closed path, you must return to the same potential, so the total change is zero. (This reflects the conservative nature of the electrostatic field, i.e. energy conservation.)

**How to use them:** write junction equations to reduce the number of unknown currents, then write loop equations for as many independent loops as there are remaining unknowns, and solve the simultaneous equations.

**Example 3.5.** Twelve resistors of 1 Ω each form the edges of a cube. A 10 V battery of negligible internal resistance is connected across two diagonally opposite corners of the cube. Find the equivalent resistance of the network and the current in each edge.

**Solution.** Call the corner joined to the battery's positive terminal A and the opposite corner C′. The network is **symmetric**: the three edges leaving A are equivalent, so they carry equal currents, say I each. (Total current from the battery = 3I.)

At each of the three corners next to A, the incoming current I splits equally into the **two** remaining edges from that corner (again by symmetry), so each of the **six middle edges** carries I/2.

Each of the three edges arriving at C′ receives I/2 + I/2 from two middle edges, so carries I.

Apply the loop rule along a path from A to C′ through the battery: A → (first edge, I) → (middle edge, I/2) → (last edge, I) → C′ → back through the battery to A:

−I(1) − (I/2)(1) − I(1) + 10 = 0, so (5/2)I = 10, giving **I = 4 A**.

Total current = 3I = **12 A**. Equivalent resistance R_eq = 10 V / 12 A = **5/6 Ω**.

Currents: **4 A** in each of the three edges at A, **2 A** in each of the six middle edges, **4 A** in each of the three edges at C′.

The point of the example: symmetry combined with Kirchhoff's rules turns a hard 12-resistor network into a one-line loop equation.

**Example 3.6.** Find the current in each branch of the network below.

*The network (NCERT Fig. 3.17), described in words:* points A, B, C, D and E.
- Branch **CA** contains a **10 V** cell in series with **1 Ω**; the positive terminal of the cell faces A (the cell drives current from C to A).
- **AB** has **4 Ω**; **AD** has **4 Ω**; **BC** has **2 Ω**; **CD** has **2 Ω**.
- Branch **D–E–B** contains a **5 V** cell (negligible resistance), positive terminal towards B.

**Solution.** Assign currents using the junction rule from the start, so only three unknowns remain:
- I₁ in branch CA (from C to A, through the 10 V cell);
- at A it splits: I₂ along AB and I₁ − I₂ along AD;
- I₃ along DEB (from D to B through the 5 V cell);
- at B: I₂ + I₃ flows along BC (B to C);
- at C, I₂ + I₃ arrives and I₁ leaves through CA, so I₂ + I₃ − I₁ flows from C to D along CD. (Check at D: (I₁ − I₂) + (I₂ + I₃ − I₁) = I₃ leaves along DEB. ✓)

Loop rule:

*Loop ADCA:* A→D drop 4(I₁ − I₂); D→C against the CD current, rise 2(I₂ + I₃ − I₁); C→A through the 10 V cell (− to +), rise 10, and through 1 Ω along I₁, drop I₁.
10 − 4(I₁ − I₂) + 2(I₂ + I₃ − I₁) − I₁ = 0 → **7I₁ − 6I₂ − 2I₃ = 10** … (1)

*Loop ABCA:* 10 − 4I₂ − 2(I₂ + I₃) − I₁ = 0 → **I₁ + 6I₂ + 2I₃ = 10** … (2)

*Loop BCDEB:* B→C drop 2(I₂ + I₃); C→D along CD current, drop 2(I₂ + I₃ − I₁); D→E→B through the 5 V cell (− to +), rise 5.
5 − 2(I₂ + I₃) − 2(I₂ + I₃ − I₁) = 0 → **2I₁ − 4I₂ − 4I₃ = −5** … (3)

Solving: adding (1) and (2): 8I₁ = 20, so **I₁ = 2.5 A**.
Put into (2): 6I₂ + 2I₃ = 7.5. Put into (3): −4I₂ − 4I₃ = −10, i.e. I₂ + I₃ = 2.5.
From these: 6I₂ + 2(2.5 − I₂) = 7.5 → 4I₂ = 2.5 → **I₂ = 5/8 A = 0.625 A**, and **I₃ = 15/8 A = 1⅞ A**.

Branch currents:

| Branch | Current |
|---|---|
| AB | 5/8 A |
| CA | 2½ A |
| DEB | 1⅞ A |
| AD | I₁ − I₂ = 1⅞ A |
| CD | I₂ + I₃ − I₁ = 0 A |
| BC | I₂ + I₃ = 2½ A |

**Check with another loop** (one not used above), loop ADEBA: A→D drop 4 × 15/8 = 7.5 V; D→E→B rise 5 V; B→A against I₂, rise 4 × 5/8 = 2.5 V. Total: −7.5 + 5 + 2.5 = 0 ✓. The loop rule holds for this loop too, as it must. (Zero current in CD means D and C are at the same potential.)

## 3.13 Wheatstone Bridge

![Wheatstone bridge: four resistors R₁ (AD), R₂ (AB), R₃ (DC) and R₄ (BC) with a source across A and C and a galvanometer G between D and B; the bridge is balanced (I_g = 0) when R₂/R₁ = R₄/R₃](diagrams/c12-physics/ch03-wheatstone-bridge.svg)

A **Wheatstone bridge** is an arrangement of four resistors R₁, R₂, R₃, R₄ as the four sides of a quadrilateral ABCD (a "diamond"). A source of emf is connected across one pair of diagonally opposite points (A and C); this diagonal is the **battery arm**. A galvanometer G (a sensitive current detector) is connected across the other pair (B and D); this is the **galvanometer arm**. For the derivation take:

- R₁ between A and D, R₂ between A and B,
- R₃ between D and C, R₄ between B and C.

Usually some current I_g flows through the galvanometer. The bridge is called **balanced** when the resistances are such that **I_g = 0**.

**Balance condition.** With I_g = 0, the junction rule at D and B gives: the current I₁ in R₁ continues entirely into R₃ (I₃ = I₁), and the current I₂ in R₂ continues into R₄ (I₄ = I₂).

Loop ADBA (going A→D→B→A, with no current in DB):
−I₁R₁ + 0 + I₂R₂ = 0 … (i)

Loop CBDC (going C→B→D→C):
I₂R₄ + 0 − I₁R₃ = 0 … (ii)

From (i): I₂/I₁ = R₁/R₂. From (ii): I₂/I₁ = R₃/R₄. Therefore R₁/R₂ = R₃/R₄, i.e.

**R₂/R₁ = R₄/R₃**

This is the **balance condition** of the Wheatstone bridge. (Physically: with I_g = 0, points B and D must be at the same potential, so the fall of potential from A to D equals that from A to B.)

**Use: measuring an unknown resistance.** Put the unknown resistance as R₄. Keep R₁ and R₂ fixed (they are called the **ratio arms**) and vary the known resistance R₃ until the galvanometer shows zero deflection. Then

**R₄ = R₃ (R₂/R₁)**

This is a **null method**: we look for zero current, so the galvanometer's own calibration and resistance do not affect the result, which makes the method accurate.

**Example 3.7.** In a Wheatstone bridge ABCD, the arms have resistances AB = 100 Ω, BC = 10 Ω, CD = 5 Ω and DA = 60 Ω. A galvanometer of resistance 15 Ω is connected across BD. A potential difference of 10 V (negligible internal resistance) is kept across AC. Find the current through the galvanometer.

**Solution.** First check balance: AB/BC = 100/10 = 10, but DA/CD = 60/5 = 12. Not equal, so I_g ≠ 0.

Let I₁ flow along AB, I₂ along AD, and I_g from B to D through the galvanometer. Junction rule: BC carries I₁ − I_g (B to C), DC carries I₂ + I_g (D to C).

*Mesh BADB:* 100I₁ + 15I_g − 60I₂ = 0, i.e. **20I₁ + 3I_g − 12I₂ = 0** … (a)

*Mesh BCDB:* −10(I₁ − I_g) + 5(I₂ + I_g) + 15I_g = 0 → 10I₁ − 5I₂ − 30I_g = 0, i.e. **2I₁ − 6I_g − I₂ = 0** … (b)

*Mesh ADCEA (through the source):* 60I₂ + 5(I₂ + I_g) = 10 → 65I₂ + 5I_g = 10, i.e. **13I₂ + I_g = 2** … (c)

From (b): I₂ = 2I₁ − 6I_g. Put into (a): 20I₁ + 3I_g − 24I₁ + 72I_g = 0 → −4I₁ + 75I_g = 0 → I₁ = 18.75 I_g.
Then I₂ = 37.5I_g − 6I_g = 31.5 I_g.
Put into (c): 13 × 31.5 I_g + I_g = 2 → 410.5 I_g = 2 → I_g = 4.87 × 10⁻³ A.

**I_g ≈ 4.87 mA** (flowing from B to D). For completeness, I₁ ≈ 91.4 mA and I₂ ≈ 153.5 mA.

## Summary

1. **Current** through a surface is the net charge crossing it per unit time: I = q/t for steady flow, I = dQ/dt in general. SI unit: ampere.
2. A **steady current** needs a closed circuit and a source (cell or battery) that keeps carrying charge from lower to higher potential energy. The work done by the source per unit charge is its **emf**.
3. **Ohm's law:** for many materials, especially metals, V ∝ I, so V = RI with R constant. R = V/I defines resistance; its unit is the ohm (1 Ω = 1 V A⁻¹).
4. Resistance of a uniform conductor: **R = ρl/A**. The resistivity ρ is a property of the material and its temperature; unit Ω m. Conductivity σ = 1/ρ.
5. **Current density** j = I/A. The microscopic form of Ohm's law is **j** = σ**E** (or **E** = ρ**j**).
6. In a field, free electrons gain a small average velocity opposite to **E**, the **drift velocity v_d = −eEτ/m**, where τ is the relaxation time. Current I = neA|v_d|.
7. From the drift picture, **ρ = m/(ne²τ)**. Resistivity depends on the number density n of free electrons and on τ.
8. **Mobility** μ = |v_d|/E = eτ/m (unit m² V⁻¹ s⁻¹).
9. **Ohm's law is not universal.** V may not be proportional to I (strong currents), the relation may depend on the sign of V (diode), or may not be unique (GaAs).
10. Metals have low resistivity (about 10⁻⁸ to 10⁻⁶ Ω m), insulators very high (10¹⁸ times more or greater), semiconductors in between. Semiconductor resistivity falls with temperature and is strongly changed by impurities.
11. For metals over a limited range, **ρ_T = ρ₀[1 + α(T − T₀)]** with α > 0, because τ falls as temperature rises. Alloys like nichrome, manganin and constantan change very little with temperature. In semiconductors n rises with temperature, so ρ falls.
12. **Power** dissipated in a resistor: P = VI = I²R = V²/R. In transmission lines the loss P²R_c/V² is reduced by using high voltages.
13. A cell of emf ε and internal resistance r: terminal voltage **V = ε − Ir** while supplying current; **I = ε/(R + r)**. Cells in **series**: ε_eq = ε₁ + ε₂ (algebraic), r_eq = r₁ + r₂. Cells in **parallel**: 1/r_eq = 1/r₁ + 1/r₂ and ε_eq/r_eq = ε₁/r₁ + ε₂/r₂.
14. **Kirchhoff's junction rule** (charge conservation): currents in = currents out at a junction. **Loop rule** (single-valued potential): the algebraic sum of potential changes round a closed loop is zero.
15. **Wheatstone bridge** is balanced (no galvanometer current) when **R₂/R₁ = R₄/R₃**; this null method lets an unknown resistance be found from three known ones.

### Physical quantities of this chapter (NCERT's summary table, rearranged)

| Quantity | Symbol | Dimensions | SI unit | Remark |
|---|---|---|---|---|
| Electric current | I | [A] | A | SI base unit |
| Charge | Q, q | [T A] | C | |
| Potential difference / potential | V | [M L² T⁻³ A⁻¹] | V | work per unit charge |
| Electromotive force | ε | [M L² T⁻³ A⁻¹] | V | open-circuit p.d. of a cell |
| Resistance | R | [M L² T⁻³ A⁻²] | Ω | R = V/I |
| Resistivity | ρ | [M L³ T⁻³ A⁻²] | Ω m | R = ρl/A |
| Electrical conductivity | σ | [M⁻¹ L⁻³ T³ A²] | S m⁻¹ | σ = 1/ρ |
| Electric field | E | [M L T⁻³ A⁻¹] | V m⁻¹ | |
| Drift speed | v_d | [L T⁻¹] | m s⁻¹ | v_d = eEτ/m |
| Relaxation time | τ | [T] | s | |
| Current density | j | [L⁻² A] | A m⁻² | j = I/A |
| Mobility | μ | [M⁻¹ T² A] | m² V⁻¹ s⁻¹ | μ = v_d/E |

### Points to ponder

1. **Current is a scalar.** It has a direction of flow, shown by an arrow, but currents meeting at a junction add as ordinary numbers, not as vectors. This also follows from its definition (charge per time, both scalars). The current *density* **j**, however, is a vector.
2. **V = IR is not Ohm's law by itself.** Any device can be given R = V/I at a point. Ohm's law is the statement that this R is **constant**, i.e. I is proportional to V, or that ρ does not depend on the applied field.
3. Even a good conductor like silver follows Ohm's law only over a range: for very strong fields, departures appear.
4. The **drift velocity** is produced only by the applied field. The random thermal velocities and the velocities after collisions average out to zero and contribute nothing to the current.
5. The relation **j = ρv** (here ρ means charge density, not resistivity) must be applied to **each kind of carrier separately**. In a conductor the total current density comes from the moving electrons, even though the total charge density (electrons plus fixed positive ions) is zero.
6. **Kirchhoff's junction rule** is based on charge conservation, and the currents only depend on the circuit's connections, not on how the wires are bent or which way they point.

## Key formulas

| Quantity | Formula | Notes |
|---|---|---|
| Current | I = q/t; I = lim ΔQ/Δt | 1 A = 1 C s⁻¹ |
| Ohm's law | V = IR | R constant for ohmic conductors |
| Resistance | R = ρl/A | ρ in Ω m |
| Conductivity | σ = 1/ρ | S m⁻¹ |
| Current density | j = I/A; **j** = σ**E** | A m⁻² |
| Drift velocity | v_d = −eEτ/m (magnitude eEτ/m) | opposite to **E** for electrons |
| Current and drift | I = neA v_d | n = free electrons per m³ |
| Conductivity (micro) | σ = ne²τ/m; ρ = m/(ne²τ) | |
| Mobility | μ = v_d/E = eτ/m; σ = neμ | m² V⁻¹ s⁻¹ |
| Temperature dependence | ρ_T = ρ₀[1 + α(T − T₀)]; R_T = R₀[1 + α(T − T₀)] | α > 0 for metals |
| Power | P = VI = I²R = V²/R | watt |
| Transmission loss | P_c = P²R_c/V² | reduce by raising V |
| Cell (discharging) | V = ε − Ir; I = ε/(R + r) | I_max = ε/r |
| Cell (charging) | V = ε + Ir | |
| Series cells | ε_eq = ε₁ ± ε₂; r_eq = r₁ + r₂ | |
| Parallel cells | ε_eq = (ε₁r₂ + ε₂r₁)/(r₁ + r₂); r_eq = r₁r₂/(r₁ + r₂) | |
| Wheatstone balance | R₂/R₁ = R₄/R₃ | I_g = 0 |

## Common mistakes

- **Treating drift speed as the speed of the signal.** Drift is about 10⁻³–10⁻⁴ m/s; the field that starts the current travels at nearly 3 × 10⁸ m/s. A lamp lights instantly because electrons everywhere start drifting together.
- **Forgetting the minus sign** in v_d = −eEτ/m. Electrons drift opposite to **E**; conventional current is along **E**.
- **Confusing resistance and resistivity.** R depends on shape (l, A); ρ does not. Stretching a wire changes R but not ρ.
- **Using α for metals in a semiconductor question.** Semiconductors have resistivity that falls with temperature.
- **Writing V = ε − Ir while the cell is being charged.** During charging current enters at the positive terminal, so V = ε + Ir.
- **Taking emf as a force.** Emf is a potential difference (volts), measured with no current drawn.
- **Adding internal resistances in parallel cells.** In parallel, the reciprocals add: 1/r_eq = 1/r₁ + 1/r₂.
- **Sign errors in Kirchhoff's loop rule.** Fix one direction of travel; across a resistor along the assumed current write −IR; across a cell from − to + write +ε regardless of current direction. A negative answer just means the current is reversed.
- **Using P = I²R and P = V²/R carelessly.** With R fixed both are fine; but when comparing appliances on the same supply (same V), use P = V²/R, and for elements in series (same I), use P = I²R.
- **Assuming a bridge is balanced** without checking R₂/R₁ = R₄/R₃. If it is not, the galvanometer arm must be included in the Kirchhoff equations (Example 3.7).

## NCERT exercise solutions

**3.1** A car battery has emf 12 V and internal resistance 0.4 Ω. What is the largest current it can supply?

The current is largest when the external resistance is zero (terminals shorted): I_max = ε/r.

I_max = 12 V / 0.4 Ω = **30 A**.

**3.2** A battery of emf 10 V and internal resistance 3 Ω is connected to a resistor. If the current in the circuit is 0.5 A, find the resistance of the resistor and the terminal voltage of the battery while the circuit is closed.

I = ε/(R + r) → 0.5 = 10/(R + 3) → R + 3 = 20 → **R = 17 Ω**.

Terminal voltage V = ε − Ir = 10 − 0.5 × 3 = 10 − 1.5 = **8.5 V**. (Check: V = IR = 0.5 × 17 = 8.5 V ✓.)

**3.3** At room temperature (27.0 °C) a heating element has resistance 100 Ω. At what temperature will its resistance be 117 Ω? The temperature coefficient of the resistor material is 1.70 × 10⁻⁴ °C⁻¹.

R_T = R₀[1 + α(T − T₀)] with R₀ = 100 Ω at T₀ = 27.0 °C.

117 = 100[1 + 1.70 × 10⁻⁴ (T − 27)]
1.17 − 1 = 1.70 × 10⁻⁴ (T − 27)
T − 27 = 0.17 / (1.70 × 10⁻⁴) = 1000 °C

**T = 1027 °C**.

**3.4** A wire 15 m long with uniform cross-section 6.0 × 10⁻⁷ m² is found to have a resistance of 5.0 Ω when a negligibly small current is passed through it. What is the resistivity of its material at that temperature?

(The current is kept tiny so the wire does not heat up and change its resistance.)

ρ = RA/l = (5.0 Ω × 6.0 × 10⁻⁷ m²)/(15 m) = 30 × 10⁻⁷/15 = **2.0 × 10⁻⁷ Ω m**.

**3.5** A silver wire has resistance 2.1 Ω at 27.5 °C and 2.7 Ω at 100 °C. Find the temperature coefficient of resistivity of silver.

α = (R₂ − R₁)/[R₁(T₂ − T₁)] = (2.7 − 2.1)/[2.1 × (100 − 27.5)] = 0.6/(2.1 × 72.5) = 0.6/152.25

**α ≈ 0.0039 °C⁻¹ (3.9 × 10⁻³ °C⁻¹)**.

(Taking the reference resistance at 27.5 °C, as is natural here, gives this value. Thermal expansion of the wire is negligible, so the coefficient of resistance equals that of resistivity.)

**3.6** A nichrome heating element on a 230 V supply first draws 3.2 A, and after a few seconds settles to a steady 2.8 A. Room temperature is 27.0 °C, and the average temperature coefficient of resistance of nichrome over this range is 1.70 × 10⁻⁴ °C⁻¹. Find the steady temperature of the element.

At switch-on the element is still at room temperature:
R₁ = 230/3.2 = 71.875 Ω ≈ 71.9 Ω (at 27.0 °C)

At steady state:
R₂ = 230/2.8 = 82.14 Ω ≈ 82.1 Ω

T₂ − T₁ = (R₂ − R₁)/(αR₁) = (82.14 − 71.875)/(1.70 × 10⁻⁴ × 71.875) = 10.27/(1.222 × 10⁻²) ≈ 840 °C

T₂ = 840 + 27 = **867 °C** (about 867 °C).

**3.7** Find the current in each branch of the network in NCERT Fig. 3.20.

*The network:* a quadrilateral ABCD with **AB = 10 Ω**, **BC = 5 Ω**, **CD = 10 Ω**, **DA = 5 Ω**, and a diagonal **BD = 5 Ω**. The other diagonal pair A and C is connected through a **10 V** source in series with **10 Ω** (positive side towards A, so current leaves the source at A and returns at C).

*Assign currents (junction rule used directly):*
- I₁ along AB, I₂ along AD; total current from the source I = I₁ + I₂;
- I₃ along BD (from B to D);
- then BC carries I₁ − I₃ (B to C) and DC carries I₂ + I₃ (D to C).

*Loop ABDA:* −10I₁ − 5I₃ + 5I₂ = 0 → **2I₁ + I₃ − I₂ = 0** … (1)

*Loop BCDB:* −5(I₁ − I₃) + 10(I₂ + I₃) + 5I₃ = 0 → −5I₁ + 10I₂ + 20I₃ = 0 → **I₁ = 2I₂ + 4I₃** … (2)

*Loop through the source, A→B→C→(source)→A:* −10I₁ − 5(I₁ − I₃) − 10(I₁ + I₂) + 10 = 0 → 25I₁ + 10I₂ − 5I₃ = 10 → **5I₁ + 2I₂ − I₃ = 2** … (3)

*Solve:* From (1), I₂ = 2I₁ + I₃. Put into (2): I₁ = 4I₁ + 2I₃ + 4I₃ → −3I₁ = 6I₃ → I₃ = −I₁/2. Then I₂ = 2I₁ − I₁/2 = 1.5I₁.
Put into (3): 5I₁ + 3I₁ + 0.5I₁ = 2 → 8.5I₁ = 2 → I₁ = 4/17 A.

So I₂ = 6/17 A and I₃ = −2/17 A.

| Branch | Current |
|---|---|
| AB | **4/17 A** (≈ 0.24 A) |
| AD | **6/17 A** (≈ 0.35 A) |
| BC | I₁ − I₃ = **6/17 A** |
| DC | I₂ + I₃ = **4/17 A** |
| BD | **2/17 A, from D to B** (the minus sign reverses the assumed direction) |
| Source branch (total) | I₁ + I₂ = **10/17 A** (≈ 0.59 A) |

*Check:* the potential drop from A to C must be the same along either side. Along A→D→C it is 5(6/17) + 10(4/17) = 70/17 V; along A→B→C it is 10(4/17) + 5(6/17) = 70/17 V. Equal, as they must be. Also, the source branch: 10 − 10 × (10/17) = 70/17 V ✓.

**3.8** A storage battery of emf 8.0 V and internal resistance 0.5 Ω is being charged from a 120 V dc supply through a series resistor of 15.5 Ω. What is the battery's terminal voltage during charging? Why is the series resistor used?

During charging, the battery opposes the supply, so the net emf driving current is 120 − 8.0 = 112 V. Total resistance = 15.5 + 0.5 = 16.0 Ω.

I = 112/16 = **7.0 A**

Current enters the battery at its positive terminal, so its terminal voltage is

V = ε + Ir = 8.0 + 7.0 × 0.5 = **11.5 V**.

(Check: drop across series resistor = 7 × 15.5 = 108.5 V; 108.5 + 11.5 = 120 V ✓.)

**Purpose of the series resistor:** without it, the current would be 112/0.5 = 224 A, which would overheat and damage the battery and the supply. The series resistor **limits the charging current** to a safe value.

**3.9** The free-electron density of copper (Example 3.1) is 8.5 × 10²⁸ m⁻³. How long does an electron take to drift from one end of a 3.0 m wire to the other? The wire's cross-section is 2.0 × 10⁻⁶ m² and it carries 3.0 A.

Drift speed: v_d = I/(neA) = 3.0/(8.5 × 10²⁸ × 1.6 × 10⁻¹⁹ × 2.0 × 10⁻⁶)
= 3.0/(2.72 × 10⁴) ≈ 1.1 × 10⁻⁴ m s⁻¹

Time: t = l/v_d = 3.0/(1.1 × 10⁻⁴) ≈ **2.7 × 10⁴ s** (about **7.5 hours**).

This shows how slow the drift is, yet the current (and the effect of closing a switch) is established almost instantly all along the wire.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** Starting from the motion of free electrons between collisions, derive the relation between current and drift velocity, and hence show that the resistivity of a metal is ρ = m/(ne²τ). Use it to explain why a metal's resistivity rises with temperature.

::: solve
Step: In field E each electron accelerates at −eE/m; between collisions its velocity is vᵢ − (eE/m)tᵢ. Averaging, vᵢ averages to zero and tᵢ to τ, so v_d = −eEτ/m.
Step: In time Δt, electrons within a cylinder of length v_dΔt and area A cross the area: charge neAv_dΔt, so I = neAv_d.
Step: j = I/A = (ne²τ/m)E. Comparing with j = σE gives σ = ne²τ/m and ρ = m/(ne²τ).
Step: In metals n hardly changes with temperature, but τ falls as collisions become more frequent, so ρ rises.
Answer: Free electrons accelerate opposite to the field but lose their directed velocity at every collision, so on average they drift with v_d = −eEτ/m, τ being the mean time between collisions. Counting the electrons crossing an area A in time Δt gives I = neAv_d. Substituting v_d gives j = (ne²τ/m)E, which has the form j = σE, so σ = ne²τ/m and ρ = m/(ne²τ). In a metal the number density n is practically fixed. Raising the temperature makes ions vibrate more and electrons collide more often, so τ decreases and the resistivity increases.
:::

**Q2.** Two cells, one of emf 2.0 V and internal resistance 0.4 Ω and the other of emf 1.5 V and internal resistance 0.2 Ω, are connected in parallel (positive to positive) across a 1.0 Ω resistor. Find the current in the resistor and in each cell. Explain why connecting unequal cells in parallel is not good practice.

::: solve
Step: ε_eq = (ε₁r₂ + ε₂r₁)/(r₁ + r₂) = (2.0 × 0.2 + 1.5 × 0.4)/0.6 = 1.0/0.6 ≈ 1.67 V.
Step: r_eq = r₁r₂/(r₁ + r₂) = 0.08/0.6 ≈ 0.133 Ω.
Step: I = ε_eq/(R + r_eq) = 1.667/1.133 ≈ 1.47 A; terminal voltage V = IR ≈ 1.47 V.
Step: I₁ = (2.0 − 1.47)/0.4 ≈ 1.32 A; I₂ = (1.5 − 1.47)/0.2 ≈ 0.15 A; sum 1.47 A ✓.
Answer: The pair acts like one cell of emf about 1.67 V and internal resistance about 0.133 Ω, so the 1.0 Ω resistor carries about 1.47 A and the terminal voltage is about 1.47 V. The 2.0 V cell supplies about 1.32 A and the 1.5 V cell only about 0.15 A. Unequal cells in parallel share the load unevenly, and if the external resistance is large (or the circuit is open), the stronger cell drives current backwards through the weaker one, draining it uselessly and heating both.
:::

### Long answer question (5 marks)

**Q3.** What is a Wheatstone bridge? Using Kirchhoff's rules, derive its balance condition. A bridge has ratio arms R₁ = 10 Ω and R₂ = 100 Ω, and balance is obtained when the known arm R₃ is 4.7 Ω. Find the unknown R₄. Explain why the null method gives an accurate result.

::: solve
Step: Four resistors form ABCD: R₁ (AD), R₂ (AB), R₃ (DC), R₄ (BC). A cell is across A and C; a galvanometer across B and D.
Step: At balance I_g = 0, so by the junction rule R₃ carries the same current I₁ as R₁, and R₄ the same current I₂ as R₂.
Step: Loop ADBA: −I₁R₁ + I₂R₂ = 0, so I₂/I₁ = R₁/R₂.
Step: Loop CBDC: I₂R₄ − I₁R₃ = 0, so I₂/I₁ = R₃/R₄. Equating gives R₂/R₁ = R₄/R₃.
Step: R₄ = R₃ × R₂/R₁ = 4.7 × 100/10 = 47 Ω.
Answer: A Wheatstone bridge is a network of four resistances arranged as the sides of a quadrilateral ABCD. A source of emf is connected across one diagonal, A and C, and a sensitive galvanometer across the other, B and D. In general some current flows through the galvanometer, but for one particular relation between the four resistances this current becomes zero, and the bridge is then said to be balanced.
Answer: To find that relation, put I_g = 0. The junction rule at D and B tells us the current I₁ through R₁ passes unchanged through R₃, and the current I₂ through R₂ passes unchanged through R₄. The loop rule applied to loop ADBA, where the galvanometer contributes nothing, gives I₁R₁ = I₂R₂. Applied to loop CBDC it gives I₂R₄ = I₁R₃. Dividing one equation by the other removes the currents and leaves R₂/R₁ = R₄/R₃. Physically, B and D are then at the same potential. With R₁ = 10 Ω, R₂ = 100 Ω and balance at R₃ = 4.7 Ω, the unknown is R₄ = 4.7 × 100/10 = 47 Ω.
Answer: The method is accurate because it is a null method. We only have to detect the absence of current, not measure a current, so the galvanometer's calibration and its own resistance do not enter the result, and neither does the exact emf of the cell or its internal resistance. The answer depends only on the three known resistances. Choosing a large ratio R₂/R₁ also lets a small, precisely known R₃ measure a larger unknown resistance.
:::

## Practice questions

1. (1 mark) State the SI unit of mobility of charge carriers.
2. (1 mark) Why are manganin and constantan used to make standard resistance coils?
3. (2 marks) A uniform wire is stretched so that its length doubles while its volume stays the same. How do its resistance and resistivity change?
4. (2 marks) A cell gives 1.5 V on open circuit. When a resistor is connected across it, the current is 0.2 A and the terminal voltage falls to 1.4 V. Find the internal resistance of the cell and the external resistance.
5. (2 marks) A car battery and a dry cell can have similar emf, yet only the car battery can run the starter motor, which needs a very large current. Explain why.
6. (3 marks) A copper wire of cross-section 1.0 mm² carries 2.0 A. The free-electron density is 8.5 × 10²⁸ m⁻³ and the electric field in the wire is 2.5 × 10⁻² V m⁻¹. Find (a) the drift speed, (b) the mobility of electrons, (c) the relaxation time. (m = 9.1 × 10⁻³¹ kg, e = 1.6 × 10⁻¹⁹ C)
7. (3 marks) A copper coil has resistance 20 Ω at 20 °C. Taking α = 3.9 × 10⁻³ °C⁻¹, find its resistance at 70 °C. Would a silicon sample show a rise or a fall in resistance over the same range? Why?
8. (3 marks) A town needs 100 kW delivered through lines of total resistance 0.5 Ω. Find the power lost in the lines if the power is sent at (a) 250 V, (b) 25 kV. What do you conclude?
9. (5 marks) Two cells, ε₁ = 6 V with r₁ = 1 Ω and ε₂ = 4 V with r₂ = 2 Ω, are connected in parallel (positive to positive) across a 3 Ω resistor. Using Kirchhoff's rules, find the current through each cell and through the resistor. Interpret the sign of the current in the 4 V cell.
10. (Case-based, 4 × 1 mark) An electric kettle is rated 1000 W, 220 V. Its heating coil is made of nichrome. Assume its resistance stays at the hot value. (i) What is the resistance of the coil when working? (ii) What current does it draw? (iii) If the supply voltage drops to 200 V, what power does it use? (iv) How much energy (in kWh) does it use in 15 minutes at the rated voltage?

### Answers

1. **m² V⁻¹ s⁻¹** (since μ = v_d/E = (m s⁻¹)/(V m⁻¹)).
2. Their resistivity is fairly high and changes **very little with temperature** (small α), so a coil's resistance stays nearly constant as it warms up.
3. Volume constant: if l → 2l, then A → A/2. R = ρl/A becomes ρ(2l)/(A/2) = 4ρl/A, so **resistance becomes 4 times**. **Resistivity does not change**; it depends only on the material and temperature.
4. Drop inside the cell = ε − V = 1.5 − 1.4 = 0.1 V = Ir, so **r = 0.1/0.2 = 0.5 Ω**. External resistance **R = V/I = 1.4/0.2 = 7 Ω**.
5. The maximum current a cell can give is ε/r. A car battery (lead accumulator) has a very small internal resistance, so ε/r is large (hundreds of amperes). A dry cell has a much larger internal resistance, so it can give only a small current; most of its emf would be lost inside the cell.
6. (a) v_d = I/(neA) = 2.0/(8.5 × 10²⁸ × 1.6 × 10⁻¹⁹ × 1.0 × 10⁻⁶) ≈ **1.5 × 10⁻⁴ m s⁻¹**. (b) μ = v_d/E = 1.47 × 10⁻⁴/2.5 × 10⁻² ≈ **5.9 × 10⁻³ m² V⁻¹ s⁻¹**. (c) τ = μm/e = 5.88 × 10⁻³ × 9.1 × 10⁻³¹/1.6 × 10⁻¹⁹ ≈ **3.3 × 10⁻¹⁴ s**.
7. R = 20[1 + 3.9 × 10⁻³ × (70 − 20)] = 20 × 1.195 = **23.9 Ω**. A silicon sample would show a **fall** in resistance, because heating frees more charge carriers (n increases), which outweighs the decrease in relaxation time.
8. (a) I = P/V = 100000/250 = 400 A; loss = I²R = 400² × 0.5 = **80 000 W = 80 kW** (almost as much as is delivered!). (b) I = 100000/25000 = 4 A; loss = 4² × 0.5 = **8 W**. Raising the voltage 100 times cuts the loss 10⁴ times, so power is transmitted at high voltage and stepped down by transformers near the users.
9. Let I₁ and I₂ flow out of the positive terminals of the 6 V and 4 V cells; the resistor carries I₁ + I₂. Loop with cell 1 and resistor: 6 − 1·I₁ − 3(I₁ + I₂) = 0 → 4I₁ + 3I₂ = 6. Loop with cell 2 and resistor: 4 − 2I₂ − 3(I₁ + I₂) = 0 → 3I₁ + 5I₂ = 4. Solving: I₁ = (6 × 5 − 3 × 4)/(4 × 5 − 3 × 3) = 18/11 ≈ **1.64 A**; I₂ = (4 × 4 − 3 × 6)/11 = −2/11 ≈ **−0.18 A**. Current in the resistor = 16/11 ≈ **1.45 A** (terminal voltage 3 × 16/11 ≈ 4.36 V). The negative I₂ means current actually flows **into** the positive terminal of the 4 V cell: the 6 V cell is **charging** it, because the common terminal voltage (4.36 V) exceeds its emf. (Check with the parallel-cell formula: ε_eq = (6 × 2 + 4 × 1)/3 = 16/3 V, r_eq = 2/3 Ω, I = (16/3)/(3 + 2/3) = 16/11 A ✓.)
10. (i) R = V²/P = 220²/1000 = **48.4 Ω**. (ii) I = P/V = 1000/220 ≈ **4.55 A**. (iii) P = V²/R = 200²/48.4 ≈ **826 W**. (iv) E = 1 kW × 0.25 h = **0.25 kWh** (= 9 × 10⁵ J).
