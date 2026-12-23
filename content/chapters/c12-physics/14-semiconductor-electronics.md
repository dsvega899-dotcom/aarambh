---
title: Semiconductor Electronics: Materials, Devices and Simple Circuits
chapter: 14
summary: Energy bands in metals, insulators and semiconductors, intrinsic and extrinsic (n- and p-type) semiconductors, the p-n junction, the junction diode and its I–V characteristic, and the diode as a half-wave and full-wave rectifier. NCERT Class 12 Physics, Chapter 14, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Physics Part II, Class 12, Chapter 14, current rationalised book), in book order:

- ✅ 14.1 Introduction · vacuum tubes versus solid-state devices
- ✅ 14.2 Classification of Metals, Conductors and Semiconductors · on the basis of conductivity · on the basis of energy bands (metals, insulators, semiconductors) · Example 14.1
- ✅ 14.3 Intrinsic Semiconductor · covalent bonds, holes, ne = nh = ni, I = Ie + Ih
- ✅ 14.4 Extrinsic Semiconductor · (i) n-type · (ii) p-type · energy bands of doped semiconductors · ne·nh = ni² · Example 14.2
- ✅ 14.5 p-n Junction · 14.5.1 p-n junction formation · Example 14.3
- ✅ 14.6 Semiconductor Diode · 14.6.1 forward bias · 14.6.2 reverse bias · V–I characteristic and dynamic resistance · Example 14.4
- ✅ 14.7 Application of Junction Diode as a Rectifier · half-wave · full-wave (centre-tap) · capacitor filter
- ✅ Summary · Points to ponder
- ✅ All NCERT exercise questions solved (Exercises 14.1–14.6)

> **CBSE 2026-27:** This chapter is the whole of **Unit IX, Electronic Devices**, which carries **7 marks** on its own in the 70-mark theory paper (Units I+II 16; III+IV 17; V+VI 18; VII+VIII 12; IX 7). The syllabus lists: energy bands in conductors, semiconductors and insulators (qualitative ideas only); intrinsic and extrinsic semiconductors (p- and n-type); the p-n junction; the semiconductor diode and its I–V characteristics in forward and reverse bias; and the junction diode as a rectifier. Transistors, logic gates, Zener diodes and optoelectronic junction devices (photodiode, LED, solar cell) were **removed** in the rationalised book and are not examined, so they are not covered here.

## 14.1 Introduction

Every electronic circuit is built from devices in which the flow of electrons can be **controlled**. Before 1948 these devices were almost all **vacuum tubes** (also called valves):

| Tube | Electrodes |
|---|---|
| Vacuum diode | 2: cathode and anode (plate) |
| Triode | 3: cathode, plate and grid |
| Tetrode | 4 |
| Pentode | 5 |

**How a vacuum tube works.** A heated cathode boils off electrons. The voltage between the electrodes controls how many of them travel across. The space between the electrodes must be evacuated, because otherwise the electrons would keep colliding with air molecules and lose their energy. Electrons can only travel from the cathode to the anode, never the other way, which is why these devices were called valves: current flows one way only.

**Drawbacks of vacuum tubes:**
- They are **bulky**.
- They use **a lot of power** (the cathode must be heated).
- They usually need **high voltages** (around 100 V).
- They have a **short life** and are **not very reliable**.

**The semiconductor revolution.** From the 1930s it was realised that certain solid semiconductors, and junctions made from them, let us control both the **number** and the **direction** of moving charge carriers. Small stimuli such as light, heat or a small applied voltage can change how many mobile charges are present. The important difference is that in a semiconductor the charge carriers are **supplied and moved inside the solid itself**, whereas a vacuum tube needs a hot cathode and an evacuated space. So semiconductor devices need no heating and no vacuum. They are:
- **small**,
- run on **low power** and **low voltage**,
- **long-lasting** and **highly reliable**.

The **transistor**, invented in 1948, started the age of solid-state electronics. Today almost every electronic gadget runs on semiconductor devices. Even the bulky cathode-ray-tube screens of old TVs and computers have been replaced by flat LCD panels driven by solid-state electronics.

This chapter covers the basic physics of semiconductors and the most basic device, the **p-n junction diode**, and how it is used to turn AC into DC.

## 14.2 Classification of Metals, Conductors and Semiconductors

### On the basis of conductivity

Solids can be sorted by their **resistivity ρ** or **conductivity σ = 1/ρ**:

| Class | Resistivity ρ (Ω m) | Conductivity σ (S m⁻¹) |
|---|---|---|
| **Metals** | 10⁻² to 10⁻⁸ (very low) | 10² to 10⁸ (very high) |
| **Semiconductors** | 10⁻⁵ to 10⁶ (in between) | 10⁵ to 10⁻⁶ (in between) |
| **Insulators** | 10¹¹ to 10¹⁹ (very high) | 10⁻¹¹ to 10⁻¹⁹ (very low) |

Resistivity alone is not the only way to tell these classes apart; there are other differences too, which the energy band picture explains.

**Types of semiconductors:**
1. **Elemental semiconductors:** silicon (Si) and germanium (Ge).
2. **Compound semiconductors:**
   - *Inorganic:* CdS, GaAs, CdSe, InP, etc.
   - *Organic:* anthracene, doped phthalocyanines, etc.
   - *Organic polymers:* polypyrrole, polyaniline, polythiophene, etc.

Most devices in use today are made of elemental Si or Ge and of inorganic compound semiconductors. Devices based on organic semiconductors and semiconducting polymers have been developed since about 1990, a sign of a promising future technology. This chapter deals only with **inorganic** semiconductors, mainly **Si and Ge**. The ideas, however, apply broadly to most semiconductors.

### On the basis of energy bands

**Why bands form.** In an isolated atom, each electron has a sharply defined energy level fixed by the atom. In a crystal, the atoms are packed close together (about 2 to 3 Å apart), so each electron feels the charges of the neighbouring atoms as well. Since every electron occupies a slightly different position in the crystal, no two of them see exactly the same surroundings, and so each has a slightly different energy. A huge number of such closely spaced levels, with practically continuous energy variation, forms an **energy band**.

- The band containing the **valence electrons** is the **valence band (VB)**.
- The band just above it is the **conduction band (CB)**.
- With no external energy, all valence electrons sit in the valence band.
- If the lowest level of the conduction band lies below the highest level of the valence band, electrons can easily move into the conduction band.
- Normally the conduction band is empty. When it overlaps the valence band, electrons move freely into it, as happens in **metals**.
- If there is a **gap** between the two bands, electrons in the valence band stay bound and no free electrons are available in the conduction band. That makes the material an **insulator**. However, some valence electrons may gain enough external energy to jump the gap into the conduction band. They then move freely and leave behind vacancies in the valence band, into which other valence electrons can move. This makes conduction possible through both the conduction band and the valence band.

**Counting states in a silicon crystal (Fig. 14.1 of NCERT).** Take a Si crystal with N atoms. Si has electron configuration ending in 3s² 3p², so its outermost shell (n = 3) has 4 electrons: 2 in s and 2 in p.

- Total outer (valence) electrons in the crystal = **4N**.
- The outer shell could hold at most 8 electrons per atom (2 s + 6 p), so the number of available outer states = **8N**.
- Depending on how far apart the atoms are, these 8N levels may merge into one continuous band or split into separate bands. At the actual interatomic spacing in a Si crystal, they split into **two bands of 4N states each**, separated by an **energy gap Eg**.
- The **lower band**, with 4N states, is completely filled by the 4N valence electrons at absolute zero: this is the **valence band**.
- The **upper band**, also with 4N states, is completely empty at absolute zero: this is the **conduction band**.
- The lowest energy in the conduction band is written **EC**; the highest energy in the valence band is **EV**.
- Just above EC and just below EV there are many closely spaced levels.
- **Eg = EC − EV** is the **band gap** (forbidden gap). Its size depends on the element and on the crystal structure.

The band gap decides the class of the solid. There are three cases (see the diagram).

![Energy band diagrams: in a metal the valence and conduction bands overlap so Eg is about zero; in an insulator a wide gap of more than 3 eV separates a full valence band from an empty conduction band; in a semiconductor the gap is small (less than 3 eV), so at room temperature a few electrons reach the conduction band and leave holes in the valence band](diagrams/c12-physics/ch14-energy-bands.svg)

**Case I – Metals.** Either the conduction band is partly filled and the valence band partly empty, or the two bands **overlap** (Eg ≈ 0). Electrons from the valence band can move into the conduction band with no extra energy. A large number of electrons are available for conduction, so **resistance is low and conductivity high**.

**Case II – Insulators.** There is a **large band gap, Eg > 3 eV**. No electrons are in the conduction band, so no conduction is possible. The gap is too wide for electrons to be thermally excited across it. Example: diamond (carbon), with Eg ≈ 5.4 eV.

**Case III – Semiconductors.** There is a **finite but small band gap, Eg < 3 eV**. Because the gap is small, at room temperature some valence electrons pick up enough thermal energy to jump across into the conduction band. These electrons, though few, can move in the conduction band. So the resistance of a semiconductor is far lower than that of an insulator, though not as low as a metal's.

Some band gaps to remember:

| Material | Band gap Eg | Class |
|---|---|---|
| Carbon (diamond) | 5.4 eV | insulator |
| Silicon | 1.1 eV | semiconductor |
| Germanium | 0.7 eV | semiconductor |
| Tin (Sn, also group IV) | 0 eV | metal |

These four elements all belong to group IV and C, Si and Ge have the same crystal structure, yet their behaviour is very different because of the band gap.

The NCERT text also notes that this band picture is a simplified, approximate one, but it is enough to see clearly why metals, insulators and (intrinsic and extrinsic) semiconductors differ.

> **Example 14.1.** C, Si and Ge all have the same lattice structure. Why is C an insulator, while Si and Ge are intrinsic semiconductors?

**Solution.** Each of these atoms has 4 bonding (valence) electrons, but they sit in different shells:

| Atom | Valence configuration | Shell of bonding electrons |
|---|---|---|
| C | 2s² 2p² | second (n = 2) |
| Si | 3s² 3p² | third (n = 3) |
| Ge | 4s² 4p² | fourth (n = 4) |

The further a shell is from the nucleus, the more loosely its electrons are held. So the energy needed to pull a bonding electron free (the ionisation energy, which here plays the role of Eg) is **highest for C, lower for Si and lowest for Ge**. In Ge and Si an appreciable number of electrons are freed at room temperature and are available for conduction, while in C their number is negligibly small. **Hence C behaves as an insulator, while Si and Ge are semiconductors.**

## 14.3 Intrinsic Semiconductor

**Crystal structure.** Ge and Si have a **diamond-like lattice**: every atom is surrounded by **four nearest neighbours**, arranged at the corners of a tetrahedron (NCERT Fig. 14.3). Each atom has four valence electrons. It **shares** one of its electrons with each of its four neighbours and receives one electron from each in return. Each shared pair is a **covalent bond** (also called a valence bond). The two shared electrons move back and forth between the two atoms, holding them together firmly.

A pure semiconductor like this, with no impurities, is called an **intrinsic semiconductor**.

**The ideal picture at low temperature (Fig. 14.4).** Drawn in two dimensions, every Si or Ge atom is joined by four covalent bonds and no bond is broken. All electrons are locked into bonds, none is free, and the crystal behaves like an insulator. This is the picture at very low temperature.

**What happens as temperature rises (Fig. 14.5).** Thermal energy breaks some of the covalent bonds:
- The electron that escapes from a broken bond becomes a **free electron** that can wander through the crystal and conduct.
- The electron leaves an empty place, a **vacancy**, in the bond. Because an electron (charge −q) has left a neutral region, the vacancy behaves as if it carries a charge **+q**. This vacancy with effective positive charge is called a **hole**.
- A hole behaves like an **apparent free particle with positive charge**.

In an intrinsic semiconductor, every free electron created leaves exactly one hole behind, so

**ne = nh = ni**   … (14.1)

where ne is the number density of free electrons, nh that of holes and **ni** is the **intrinsic carrier concentration**.

**How holes move.** A hole is a missing electron, yet it seems to move. Suppose a hole exists at site 1. An electron from a covalent bond at a neighbouring site 2 can jump into it. The hole at site 1 is filled, but now a hole appears at site 2. In effect, the hole has moved from site 1 to site 2, while an electron has moved the opposite way. Note that this electron was **not** a free conduction electron; it was a bound valence electron that hopped from bond to bond.

When an electric field is applied:
- **Free electrons** move opposite to the field and give an electron current **Ie**.
- **Holes** move towards the **negative** potential (along the field) and give a **hole current Ih**.

Both currents point the same way in the conventional sense, so the total current is

**I = Ie + Ih**   … (14.2)

**Generation and recombination.** Thermal energy keeps creating electron-hole pairs (generation). At the same time, free electrons keep meeting holes and filling them (**recombination**). In **equilibrium**, the **rate of generation equals the rate of recombination**, so ne and nh stay constant at a given temperature.

**Band picture of an intrinsic semiconductor (Fig. 14.6).**
- **At T = 0 K:** the valence band is completely full and the conduction band completely empty. The intrinsic semiconductor behaves like an **insulator**.
- **At T > 0 K:** thermal energy lifts some electrons from the valence band into the conduction band, leaving an equal number of holes in the valence band. Both carriers conduct.

## 14.4 Extrinsic Semiconductor

**Why dope?** The conductivity of an intrinsic semiconductor depends on temperature, and at room temperature it is **very low**. With such low and temperature-sensitive conductivity, no useful electronic device can be made from pure Si or Ge. So we deliberately add a **small amount of a suitable impurity** to increase the conductivity many times. Such a material is an **extrinsic semiconductor**, or **impurity semiconductor**.

- Adding the impurity is called **doping**.
- The impurity atoms are called **dopants**. A doped semiconductor is an extrinsic semiconductor.
- The amount added is tiny, of the order of **parts per million (ppm)**.

**Condition on the dopant.** The dopant must not distort the original pure crystal lattice. It should take the place of only a very few host atoms, so its **size must be nearly the same** as that of the Si or Ge atom.

Since Si and Ge belong to **group IV** of the periodic table, two kinds of dopants are used:
- **Pentavalent** (valency 5; group V): arsenic (As), antimony (Sb), phosphorus (P), etc.
- **Trivalent** (valency 3; group III): indium (In), boron (B), aluminium (Al), etc.

### (i) n-type semiconductor

Dope Si or Ge with a **pentavalent** element (NCERT Fig. 14.7).

- The dopant atom takes the place of one Si atom.
- **Four** of its five valence electrons form covalent bonds with the four Si neighbours.
- The **fifth electron** has no bond to join. It stays only weakly bound to its parent dopant atom, because the other four electrons and the bonds around shield it from the nucleus.
- The energy needed to free it is tiny: about **0.01 eV for Ge** and **0.05 eV for Si**. Compare this with the band gaps of about **0.72 eV for Ge** and **1.1 eV for Si**.
- So **even at room temperature** practically every fifth electron is set free and wanders through the lattice. The dopant atom left behind is a **positive ion**, fixed in the lattice.

Because each such dopant **donates** one free electron, it is called a **donor impurity**.

**Carrier numbers in n-type material.**
- The number of electrons provided by the donors depends on the **doping level** and **not on temperature**, and it is far larger than the number of intrinsic electrons.
- Intrinsic generation still makes some electron-hole pairs. But with so many extra electrons around, holes are filled much faster: the **rate of recombination of holes increases**, so the hole concentration falls **below** its intrinsic value.
- With proper doping, therefore,

**ne ≫ nh**   … (14.3)

In an n-type semiconductor, **electrons are the majority carriers** and **holes are the minority carriers**. It is called "n-type" because the main carriers are negative.

### (ii) p-type semiconductor

Dope Si or Ge with a **trivalent** element such as Al, B or In (NCERT Fig. 14.8).

- The dopant has **one valence electron fewer** than Si or Ge.
- It forms covalent bonds with **three** of its Si neighbours, but has no electron to offer the **fourth** bond. That bond has a **vacancy, i.e. a hole**.
- An electron from a neighbouring Si bond can easily jump in to complete the fourth bond. The trivalent atom then holds an extra electron and becomes a **negatively charged ion**, fixed in the lattice. The hole moves to the place the electron came from, and is now free to move through the crystal.
- Each such dopant therefore provides one hole that can accept electrons, so it is called an **acceptor impurity**.

**Carrier numbers in p-type material.**
- Every acceptor atom gives one hole, in addition to the intrinsic holes.
- Intrinsic electrons are reduced, because the large number of holes **increases the recombination** of electrons.
- So, with proper doping,

**nh ≫ ne**   … (14.4)

In a p-type semiconductor, **holes are the majority carriers** and **electrons are the minority carriers**.

**Charge neutrality.** Both n-type and p-type materials remain **electrically neutral overall**. In n-type material every extra free electron is balanced by a positive donor ion; in p-type material every extra hole is balanced by a negative acceptor ion. Doping adds carriers but no net charge.

### Energy bands of extrinsic semiconductors

Doping changes the band picture (NCERT Fig. 14.9). In addition to the intrinsic carriers, the dopant creates an extra energy level inside the forbidden gap.

**n-type (Si with donors):**
- The **donor level ED** lies **slightly below the bottom of the conduction band EC**.
- The fifth electron of a donor needs only a very small energy to move from ED into the conduction band.
- At room temperature **most donor atoms are ionised**, while only a tiny fraction of the Si atoms (of the order of 10⁻¹²) are ionised. So nearly all conduction electrons come from the donors.

**p-type (Si with acceptors):**
- The **acceptor level EA** lies **slightly above the top of the valence band EV**.
- An electron from the valence band can jump to EA with a very small energy, ionising the acceptor and leaving a **hole in the valence band**.
- At room temperature most acceptor atoms are ionised, so the valence band holds many holes. As in n-type material, the thermally generated electron-hole pairs are a small part of the total.

### The law of mass action

In thermal equilibrium, the electron and hole concentrations of a semiconductor obey

**ne · nh = ni²**   … (14.5)

This holds for intrinsic and extrinsic material alike. In an extrinsic semiconductor, raising one carrier concentration by doping automatically lowers the other, so that their product stays equal to ni² (which depends only on the material and temperature).

**Why the band picture still matters.** Semiconductor conductivity depends on the band gap, and also on the presence of impurity levels close to the band edges. In a heavily doped semiconductor the impurity-provided carriers far outnumber the intrinsic ones, and the semiconductor behaves according to its type (n or p).

> **Example 14.2.** A pure Si crystal contains 5 × 10²⁸ atoms per m³. It is doped with arsenic at a level of 1 ppm (one As atom per million Si atoms). Given ni = 1.5 × 10¹⁶ m⁻³, find the number densities of electrons and holes.

**Solution.**

Step 1: Arsenic is pentavalent, so each As atom donates one free electron. The donor density is

ND = (5 × 10²⁸) × (1/10⁶) = **5 × 10²² m⁻³**

Step 2: Thermally generated electrons (about ni = 1.5 × 10¹⁶ m⁻³) are negligible next to this, so

ne ≈ ND = **5 × 10²² m⁻³**

Step 3: Use the mass-action law, ne·nh = ni²:

nh = ni²/ne = (1.5 × 10¹⁶)² / (5 × 10²²) = (2.25 × 10³²)/(5 × 10²²) = **4.5 × 10⁹ m⁻³**

So doping with only 1 ppm of As raises the electron density by a factor of about 3 × 10⁶ above ni, and pushes the hole density down far below ni. Electrons outnumber holes by roughly 10¹³ to 1: the crystal is strongly n-type.

## 14.5 p-n Junction

A **p-n junction** is the basic building block of all semiconductor devices, including diodes and transistors. To use semiconductor devices well, we must understand what happens inside a junction: how it forms, and how it behaves when an external voltage (called a **bias**) is applied.

### 14.5.1 p-n junction formation

**How it is made.** Take a thin wafer of p-type silicon (p-Si). By adding a precisely controlled small amount of a **pentavalent** impurity into one part of it, that part is converted into n-type silicon (n-Si). The wafer now has a p-region and an n-region with a **p-n junction** between them, all in one continuous crystal. (Several processes exist for doing this.)

Two important processes take place when the junction forms: **diffusion** and **drift**.

**Step 1 – Diffusion.** The n-side has a high concentration of electrons and the p-side a high concentration of holes. Charge carriers spread from where they are more concentrated to where they are less concentrated, just as any particles do. So:
- **Electrons diffuse from the n-side to the p-side** (n → p).
- **Holes diffuse from the p-side to the n-side** (p → n).
This flow across the junction is the **diffusion current**.

**Step 2 – Space-charge (depletion) region.**
- When an electron leaves the n-side, it leaves behind an **ionised donor**, a **positive** charge locked in the lattice. It cannot move. So a layer of **positive** charge builds up on the **n-side** of the junction.
- When a hole leaves the p-side (or an electron arriving from the n-side fills a hole), it leaves behind an **ionised acceptor**, a **negative** fixed charge. So a layer of **negative** charge builds up on the **p-side** of the junction.
- This double layer of immobile ions on either side of the junction is called the **space-charge region**. Since it has been emptied of free carriers (electrons and holes), it is also called the **depletion region**.
- Its thickness is of the order of **one-tenth of a micrometre** (about 10⁻⁷ m).

**Step 3 – Electric field and drift.** The positive layer on the n-side and the negative layer on the p-side set up an **electric field directed from the n-side to the p-side** across the junction. This field acts on any carrier that wanders into the region:
- An electron on the p-side near the junction is pushed **to the n-side**.
- A hole on the n-side near the junction is pushed **to the p-side**.
Motion of carriers due to an electric field is called **drift**, and the resulting current is the **drift current**. It is **opposite in direction** to the diffusion current.

**Step 4 – Equilibrium.**
- At first the diffusion current is large and the drift current small.
- As diffusion goes on, the space charge on both sides grows, the field strengthens, and the drift current increases.
- This continues until **diffusion current = drift current**.
- The junction is now in **equilibrium**, and there is **no net current** across it.

**Barrier potential.** Because the n-region has lost electrons and the p-region has gained them, a **potential difference** develops across the junction: the n-side is at a higher potential than the p-side. Its polarity is such that it **opposes further flow** of electrons from n to p (and holes from p to n). This potential difference is called the **barrier potential V₀**.

![A p-n junction in equilibrium: holes on the p-side, free electrons on the n-side, and between them a depletion region containing fixed negative acceptor ions on the p-side and fixed positive donor ions on the n-side; the electric field in the depletion region points from n to p, and the potential graph rises across the depletion region from the p-side to the n-side by the barrier potential V₀](diagrams/c12-physics/ch14-pn-junction-depletion.svg)

> **Example 14.3.** Can we make a p-n junction simply by taking a slab of p-type semiconductor and pressing it against a slab of n-type semiconductor?

**Solution.** **No.** However flat we make a slab, its surface roughness is much larger than the spacing between atoms in the crystal, which is only about 2 to 3 Å. So two separate slabs can never be in continuous contact at the atomic level. The "junction" would be full of gaps and would act as a **discontinuity** for the flowing charge carriers instead of a smooth crystal boundary. A true p-n junction must be formed within a single continuous crystal, for example by converting part of a p-type wafer into n-type by adding a pentavalent impurity.

## 14.6 Semiconductor Diode

A **semiconductor diode** is a p-n junction with **metallic contacts** at its two ends so that an external voltage can be applied. It is therefore a **two-terminal** device.

**Circuit symbol (NCERT Fig. 14.12).** The symbol is a triangle (arrowhead) pointing at a bar:
- The **arrowhead side is the p-side** (anode); the **bar is the n-side** (cathode).
- The arrow shows the **direction of conventional current** when the diode is **forward biased**.

An external voltage V across the diode changes the equilibrium barrier potential. What happens depends on which way it is connected.

### 14.6.1 p-n junction diode under forward bias

**Connection.** The **p-side** is connected to the **positive** terminal of the battery and the **n-side** to the **negative** terminal (NCERT Fig. 14.13). This is **forward bias**.

**Where the voltage drops.** The depletion region has no free charges, so its resistance is very high compared with that of the p- and n-regions. Therefore almost all of the applied voltage V appears **across the depletion region**; the drop across the bulk p- and n-sides is negligible.

**Effect on the barrier.**
- In forward bias, the applied voltage **opposes the built-in barrier potential V₀**.
- The **depletion layer becomes narrower**.
- The **effective barrier height becomes (V₀ − V)**.

**How the current builds up.**
- If V is small, the barrier is lowered only slightly below its equilibrium value. Only the few carriers in the highest energy levels can get over it, so the current is small.
- If V is increased significantly, the barrier falls a lot, many more carriers have enough energy to cross, and the **current increases sharply**.

**Minority carrier injection (NCERT Fig. 14.14).**
- Electrons from the n-side cross the depletion region into the p-side, where they are **minority carriers**.
- Holes from the p-side cross into the n-side, where they too are **minority carriers**.
- This process is called **minority carrier injection**.
- Right at the edges of the junction, the minority carrier concentration becomes much larger than it is far from the junction. Because of this **concentration gradient**, the injected electrons diffuse through the p-side away from the junction, and the injected holes diffuse through the n-side.

**Total forward current** = (hole diffusion current) + (conventional current due to electron diffusion). Its magnitude is usually in **milliamperes (mA)**.

### 14.6.2 p-n junction diode under reverse bias

**Connection.** The **n-side** is connected to the **positive** terminal and the **p-side** to the **negative** terminal (NCERT Fig. 14.15). This is **reverse bias**.

**Effect on the barrier.**
- Again almost all the applied voltage drops across the depletion region.
- Now the applied voltage is in the **same direction as the barrier potential**.
- The **barrier height increases** and the **depletion region widens**, because the electric field across the junction becomes stronger.
- The **effective barrier height becomes (V₀ + V)**.

**What current flows.**
- The higher barrier stops electrons going from n to p and holes going from p to n. The **diffusion current drops enormously**.
- But the field across the junction is now such that any **minority carrier** that drifts close to the junction (an electron on the p-side, a hole on the n-side) is **swept across** to the other side, where it is a majority carrier.
- This **drift current** is of the order of a **few microamperes (μA)**. It is small because minority carriers are few.
- It hardly depends on the applied voltage: even a small reverse voltage is enough to sweep all the available minority carriers across. The current is limited **not by the voltage** but by **how many minority carriers** exist on either side of the junction.

**Breakdown.** The reverse current stays almost independent of voltage up to a critical reverse voltage called the **breakdown voltage, Vbr**. When V reaches Vbr, the reverse current **increases sharply**; even a tiny further rise in voltage causes a large change in current. If this current is not kept below the rated value (specified by the manufacturer) by the external circuit, the diode **overheats and is destroyed**. The same thing can happen in forward bias if the forward current is allowed to exceed its rated value.

### V–I characteristic of a diode

**Circuits used (NCERT Fig. 14.16 (a), (b)).**
- The diode is connected to a battery through a **potentiometer (rheostat)** so that the voltage across it can be varied.
- A **voltmeter** across the diode measures V.
- In **forward bias**, a **milliammeter** measures the current (currents are in mA).
- In **reverse bias**, a **microammeter** is used, because the current is only a few μA.
- The voltage is changed step by step and the current noted each time. Plotting I against V gives the characteristic (NCERT Fig. 14.16 (c)).

![Typical V–I characteristic of a silicon junction diode: in forward bias the current stays almost zero until the cut-in voltage of about 0.7 V and then rises steeply (mA scale); in reverse bias only a tiny, almost constant reverse saturation current flows (μA scale) until the breakdown voltage Vbr, where the reverse current increases sharply. Note the different scales on the two sides](diagrams/c12-physics/ch14-diode-iv-characteristic.svg)

**What the graph shows.**

**Forward bias:**
- At first the current increases **very slowly**, almost negligibly, as V rises.
- Once V crosses a certain value, the current increases **very rapidly** (exponentially), even for a small further increase in voltage.
- This voltage is called the **threshold voltage** or **cut-in voltage**: about **0.2 V for germanium** and about **0.7 V for silicon** diodes.

**Reverse bias:**
- The current is **very small (about a μA)** and stays almost **constant** as the reverse voltage changes. It is called the **reverse saturation current**.
- At a very high reverse voltage, the **breakdown voltage**, the current suddenly increases. A general-purpose diode is not used beyond the reverse saturation region (it is never meant to be run into breakdown).

**Dynamic resistance.** The V–I graph is not a straight line, so a diode does not obey Ohm's law and has no single fixed resistance. Instead, at a given operating point we define the **dynamic resistance** (or a.c. resistance) as the ratio of a small change in voltage to the small change in current it produces:

**rd = ΔV/ΔI**   … (14.6)

**Key conclusion.** A p-n junction diode lets current flow essentially **in one direction only**: freely in forward bias, hardly at all in reverse bias. Its **forward resistance is low** and its **reverse resistance is very high**. This one-way property is exactly what is needed to convert AC into DC (rectification), discussed in the next section.

> **Example 14.4.** The V–I characteristic of a silicon diode (NCERT Fig. 14.17) passes through these points: in forward bias, I = 10 mA at V = 0.7 V and I = 20 mA at V = 0.8 V; in reverse bias, I = −1 μA at V = −10 V. Find the resistance of the diode (a) at ID = 15 mA and (b) at VD = −10 V.

**Solution.**

(a) The point I = 15 mA lies between the two forward-bias points, so the curve there can be treated as a straight line through (0.7 V, 10 mA) and (0.8 V, 20 mA). The forward (dynamic) resistance is

rfb = ΔV/ΔI = (0.8 − 0.7) V / (20 − 10) mA = 0.1 V / (10 × 10⁻³ A) = **10 Ω**

(b) In the reverse region the current is almost constant at about 1 μA. At V = −10 V,

rrb = V/I = 10 V / (1 × 10⁻⁶ A) = **1.0 × 10⁷ Ω**

The reverse resistance is a million times the forward resistance, which is why the diode acts as a one-way valve for current.

## 14.7 Application of Junction Diode as a Rectifier

From the V–I characteristic, a diode lets current pass **only when it is forward biased**. So if an **alternating voltage** is applied across a diode, current flows only during those parts of each cycle in which the diode is forward biased. This property is used to convert AC into a **one-directional (DC)** voltage. A circuit that does this is called a **rectifier**.

### Half-wave rectifier

**Circuit (NCERT Fig. 14.18 (a)).** The AC mains is fed to the primary of a **transformer**. The **secondary** provides the desired AC voltage between its terminals **A** and **B**. A single **diode** and a **load resistor RL** are connected in series across the secondary.

**Working.**
- **Positive half-cycle** (A positive with respect to B): the diode is **forward biased** and conducts. Current flows through RL, and a voltage appears across it.
- **Negative half-cycle** (A negative): the diode is **reverse biased** and does not conduct. The reverse saturation current is so small that it can be taken as zero for practical purposes. No current flows through RL and the output is zero.
- In the next positive half-cycle the output appears again, and so on.

**Output (NCERT Fig. 14.18 (b)).** The output voltage is still varying, but it is always in **one direction**: it has been **rectified**. Because only one half of each input cycle appears at the output, the circuit is called a **half-wave rectifier**. The output has the **same frequency as the input** (one pulse per input cycle).

**Precaution.** The **reverse breakdown voltage** of the diode must be **sufficiently higher than the peak AC voltage** at the secondary. Otherwise, during the negative half-cycle, the diode could be driven into reverse breakdown and damaged.

### Full-wave rectifier

**Circuit (NCERT Fig. 14.19 (a)).**
- The transformer secondary has a connection at its exact middle, the **centre tap** (such a transformer is called a **centre-tap transformer**).
- The **p-sides of two diodes D₁ and D₂** are connected to the two ends A and B of the secondary.
- The **n-sides of the two diodes are joined together**.
- The output is taken across the load RL, connected between this **common point of the diodes** and the **centre tap**.

Because of the centre tap, each diode rectifies only **half the total secondary voltage**. Each diode conducts for only half the cycle, but they work on **alternate half-cycles**.

![(a) Half-wave rectifier: a transformer secondary, one diode D and a load resistor RL in series, giving output only in the positive half-cycles. (b) Full-wave centre-tap rectifier: diodes D1 and D2 from the two ends A and B of the secondary, joined at X, with RL between X and the centre tap C; current flows through RL in the same direction in both half-cycles. Right: the AC input and the half-wave and full-wave outputs](diagrams/c12-physics/ch14-rectifiers.svg)

**Working.**
- **First half-cycle:** suppose at some instant A is **positive** with respect to the centre tap. Since B is at the opposite end of the coil, its voltage is then **negative** (out of phase). So **D₁ is forward biased and conducts**, while D₂ is reverse biased and does not. The output current, and the output voltage across RL, come from D₁.
- **Next half-cycle:** A becomes **negative** and B **positive**. Now **D₁ does not conduct but D₂ does**. The output current and voltage across RL now come from D₂.
- In both half-cycles the current passes through RL **in the same direction** (from the diodes' common point towards the centre tap).

**Output (NCERT Fig. 14.19 (b)).** There is an output pulse during **both** half-cycles of the input, all in the same direction. That is why it is called a **full-wave rectifier**. It is obviously a **more efficient** way of getting rectified voltage than the half-wave circuit. Since there are two output pulses per input cycle, the output pulses repeat at **twice the input frequency**.

**Variation without a centre tap.** A full-wave rectifier can also be built with **four diodes**, in which case a centre-tap transformer is not needed.

### Filter: smoothing the rectified output

The output of either rectifier is **pulsating**: it is one-directional but rises and falls. To get a steady DC voltage we must remove the AC part (the **ripple**). A circuit that does this is called a **filter**.

**Capacitor input filter (NCERT Fig. 14.20).** A capacitor C is connected **across the load RL**.
- While the rectified voltage is rising, the capacitor **charges up**. With no load connected, it would stay charged at the **peak value** of the rectified output.
- With a load present, the capacitor **discharges through RL** between peaks, and the voltage across it starts to fall.
- In the next half-cycle of rectified output, the capacitor is charged back up to the peak value.
- The result is a voltage that stays close to the peak, with only a small dip (ripple) between peaks.

**Time constant.** How fast the capacitor's voltage falls depends on the **inverse of the product C·RL**, the **time constant**. To keep the voltage from falling much, the time constant must be **large**, so a **large capacitance** is used. Capacitor input filters therefore use large capacitors. The output voltage with such a filter is **close to the peak voltage** of the rectified output. This type of filter is the most widely used in power supplies.

## Points to ponder

1. **Bands are spread over the whole crystal.** The energy bands (EC, EV) of a semiconductor are not located at any particular place in the crystal: they describe the whole solid. The energies are averages over the crystal. When we draw EC or EV as straight horizontal lines, these simply mark the **bottom of the conduction band** and the **top of the valence band**.
2. **Doping in compounds.** In elemental semiconductors such as Si or Ge, n-type or p-type behaviour is produced by adding dopants, which can be thought of as defects in the crystal. In **compound semiconductors**, a change in the **stoichiometric ratio** itself can change the type. For example, in ideal GaAs the ratio of Ga to As is exactly 1 : 1, but a **Ga-rich** or an **As-rich** sample departs from this ratio (for instance something like Ga₁.₁As₀.₉ or Ga₀.₉As₁.₁). In general, such defects strongly control the properties of semiconductors.

## Summary

1. Semiconductors are the basic materials of today's solid-state devices: diodes, transistors and integrated circuits.
2. Whether a solid is a metal, an insulator or a semiconductor is decided by its lattice structure and the atomic structure of its elements.
3. **Metals** have very low resistivity (high conductivity), **insulators** very high resistivity (low conductivity), and **semiconductors** have values in between.
4. Semiconductors may be **elemental** (Si, Ge) or **compound** (GaAs, CdS, etc.).
5. A **pure** semiconductor is **intrinsic**. Its carriers (electrons and holes) are produced only by thermal excitation, and their numbers are equal: ne = nh = ni. A hole behaves as a positive charge carrier.
6. Adding a suitable impurity (**doping**) gives an **extrinsic** semiconductor, which is either **n-type** or **p-type**.
7. In n-type material **ne ≫ nh**; in p-type material **nh ≫ ne**.
8. **Pentavalent** dopants (As, Sb, P) give **n-type** material (donors). **Trivalent** dopants (B, Al, In) give **p-type** material (acceptors).
9. In all cases **ne·nh = ni²**. Doped semiconductors remain **electrically neutral** overall.
10. Conduction is decided by the **energy gap Eg** between the top of the valence band (EV) and the bottom of the conduction band (EC). Electrons that reach the conduction band can move and conduct.
11. **Insulators:** Eg > 3 eV. **Semiconductors:** Eg roughly 0.2 eV to 3 eV. **Metals:** Eg ≈ 0 (bands overlap or the conduction band is partly filled).
12. The **p-n junction** is the key to all semiconductor devices. When it forms, diffusion of majority carriers creates a **depletion layer** of fixed ions and a **barrier potential** across the junction.
13. **Forward bias** (p-side to +) **lowers** the barrier and a large current (mA) flows. **Reverse bias** (n-side to +) **raises** the barrier and only a very small current (μA) flows. So a diode passes current mainly in one direction. Its V–I graph shows a cut-in voltage (≈ 0.7 V for Si, ≈ 0.2 V for Ge) and, in reverse, a nearly constant saturation current up to breakdown.
14. Diodes are used to **rectify** AC into one-directional voltage (half-wave and full-wave rectifiers). A **capacitor filter** smooths this into a nearly steady DC voltage.

## Key formulas

| Quantity | Formula | Notes |
|---|---|---|
| Resistivity and conductivity | σ = 1/ρ | ρ in Ω m, σ in S m⁻¹ |
| Band gap | Eg = EC − EV | insulator > 3 eV; semiconductor < 3 eV; metal ≈ 0 |
| Intrinsic semiconductor | ne = nh = ni | (14.1) |
| Total current | I = Ie + Ih | (14.2) |
| n-type | ne ≫ nh; ne ≈ ND | (14.3) |
| p-type | nh ≫ ne; nh ≈ NA | (14.4) |
| Mass-action law | ne·nh = ni² | (14.5), in thermal equilibrium |
| Donor (or acceptor) density from doping | ND = (atoms per m³) × (doping fraction) | 1 ppm = 1/10⁶ |
| Barrier height under bias | forward: V₀ − V; reverse: V₀ + V | |
| Dynamic resistance | rd = ΔV/ΔI | (14.6) |
| Cut-in voltage | ≈ 0.7 V (Si), ≈ 0.2 V (Ge) | |
| Output ripple frequency | half-wave: f; full-wave: 2f | f = input frequency |
| Peak of AC | V₀ = √2 × Vrms | for a sinusoidal supply |

## Common mistakes

- **"n-type material is negatively charged."** Wrong. Both n-type and p-type semiconductors are electrically **neutral**. The extra electrons in n-type material are balanced by positive donor ions.
- **Mixing up donors and acceptors.** Pentavalent (group V: P, As, Sb) → donor → **n-type**. Trivalent (group III: B, Al, In) → acceptor → **p-type**.
- **Thinking holes are real particles.** A hole is the absence of an electron in a bond. It behaves like a positive charge, and its movement is really bound electrons hopping in the opposite direction.
- **Getting the field direction in the depletion region wrong.** The fixed positive ions are on the n-side and the negative ions on the p-side, so the field points **from n to p**, and the n-side is at the **higher** potential.
- **Saying the depletion region contains no charge.** It contains no **free** carriers, but it is full of **fixed ions**. That is why it is also called the space-charge region.
- **Thinking reverse current grows with reverse voltage.** Below breakdown, the reverse current is nearly **constant** (saturation). It is limited by the number of minority carriers, not by the voltage.
- **Forgetting that forward and reverse graphs use different scales.** Forward current is in mA, reverse current in μA.
- **Applying Ohm's law to a diode.** The V–I graph is non-linear, so use rd = ΔV/ΔI over a small range, not V/I at an arbitrary point (except for an approximate reverse resistance in the flat region, as NCERT does).
- **Rectifier frequency.** A half-wave output repeats at the input frequency (50 Hz for 50 Hz mains); a full-wave output repeats at **twice** the input frequency (100 Hz).
- **Assuming a full-wave centre-tap rectifier puts the whole secondary voltage across each half.** Each diode works on only **half** the secondary voltage.
- **Adding deleted topics.** Zener diodes, LEDs, photodiodes, solar cells, transistors and logic gates are not in the current syllabus for this chapter.

## NCERT exercise solutions

**14.1** In an **n-type** silicon crystal, which statement is correct?
(a) Electrons are majority carriers and trivalent atoms are the dopants.
(b) Electrons are minority carriers and pentavalent atoms are the dopants.
(c) Holes are minority carriers and pentavalent atoms are the dopants.
(d) Holes are majority carriers and trivalent atoms are the dopants.

**Solution.** n-type silicon is made by doping with a **pentavalent** impurity (P, As, Sb). Each dopant atom donates a free electron, so electrons become the **majority** carriers. The extra electrons increase recombination with holes, so holes become the **minority** carriers. Check the options: (a) has the wrong dopant; (b) wrongly calls electrons minority carriers; (d) describes p-type material. Only (c) is fully correct.

**Answer: (c) holes are minority carriers and pentavalent atoms are the dopants.**

**14.2** Which of the statements in Exercise 14.1 is true for a **p-type** semiconductor?

**Solution.** p-type material is made by doping with a **trivalent** impurity (B, Al, In). Each trivalent atom leaves one covalent bond incomplete and so creates a hole that can accept an electron. Holes therefore become the **majority** carriers and electrons the minority carriers. Options (a), (b) and (c) mention either electrons as majority carriers or pentavalent dopants, so they describe n-type material or are wrong.

**Answer: (d) holes are majority carriers and trivalent atoms are the dopants.**

**14.3** Carbon, silicon and germanium each have four valence electrons. They are characterised by valence and conduction bands separated by energy gaps (Eg)C, (Eg)Si and (Eg)Ge respectively. Which statement is true?
(a) (Eg)Si < (Eg)Ge < (Eg)C
(b) (Eg)C < (Eg)Ge > (Eg)Si
(c) (Eg)C > (Eg)Si > (Eg)Ge
(d) (Eg)C = (Eg)Si = (Eg)Ge

**Solution.** The four valence electrons of C, Si and Ge are in the second, third and fourth shells respectively. The further out the shell, the more loosely the electrons are bound, and the smaller the energy needed to free them. So the band gap decreases from C to Si to Ge. Numerically, (Eg)C ≈ 5.4 eV (diamond, an insulator), (Eg)Si ≈ 1.1 eV and (Eg)Ge ≈ 0.7 eV.

**Answer: (c) (Eg)C > (Eg)Si > (Eg)Ge.**

**14.4** In an **unbiased** p-n junction, holes diffuse from the p-region to the n-region because
(a) free electrons in the n-region attract them;
(b) they move across the junction due to the potential difference;
(c) the hole concentration in the p-region is greater than in the n-region;
(d) all of the above.

**Solution.** Diffusion always happens from a region of **higher concentration to a region of lower concentration**; it does not need any force or field. The p-region has a very high hole concentration and the n-region very few holes, so holes diffuse from p to n. Option (a) is wrong because diffusion is not caused by attraction. Option (b) is wrong because the junction potential actually **opposes** the diffusion of holes (it drives the drift current in the opposite direction). So (d) is also wrong.

**Answer: (c) the hole concentration in the p-region is greater than in the n-region.**

**14.5** When a **forward bias** is applied to a p-n junction, it
(a) raises the potential barrier;
(b) reduces the majority carrier current to zero;
(c) lowers the potential barrier;
(d) none of the above.

**Solution.** In forward bias, the p-side is connected to the positive terminal and the n-side to the negative terminal. The applied voltage V opposes the built-in barrier potential V₀, so the effective barrier height falls to (V₀ − V) and the depletion layer becomes narrower. More majority carriers can now cross, so the majority (diffusion) current **increases** strongly; it certainly does not fall to zero. Raising the barrier is what reverse bias does.

**Answer: (c) it lowers the potential barrier.**

**14.6** In a half-wave rectifier, the input frequency is 50 Hz. What is the output frequency? What is the output frequency of a full-wave rectifier for the same input frequency?

**Solution.**

*Half-wave rectifier.* The diode conducts only during the positive half of each input cycle. So in each input cycle (1/50 s = 0.02 s) there is exactly **one** output pulse. The output therefore repeats with period 0.02 s:

f(output) = f(input) = **50 Hz**

*Full-wave rectifier.* The two diodes conduct on alternate half-cycles, giving an output pulse in **each** half-cycle. So there are **two** output pulses per input cycle; the output repeats every 0.01 s:

f(output) = 2 × f(input) = 2 × 50 = **100 Hz**

**Answer: half-wave output frequency = 50 Hz; full-wave output frequency = 100 Hz.**

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** Explain how the depletion region and the barrier potential form at a p-n junction, and why the net current across an unbiased junction is zero.

::: solve
Step: The n-side has many free electrons and the p-side many holes, so electrons diffuse n → p and holes diffuse p → n (diffusion current).
Step: Departing electrons leave fixed positive donor ions on the n-side; departing holes leave fixed negative acceptor ions on the p-side. This ion layer, emptied of free carriers, is the depletion region.
Step: The ions set up a field from n to p, which drifts minority carriers across in the opposite direction (drift current).
Step: Diffusion falls and drift grows until they are equal; the n-side is then at a higher potential than the p-side by V₀.
Answer: When the junction forms, electrons diffuse from the n-side to the p-side and holes from p to n because of the concentration difference. They leave behind immobile positive donor ions on the n-side and negative acceptor ions on the p-side, forming a thin layer (about 0.1 μm) with no free carriers, the depletion region. These ions create an electric field from n to p, which drives a drift current opposite to the diffusion current. As charge builds up, drift rises until it equals diffusion. The resulting potential difference V₀, with the n-side higher, is the barrier potential, and in this equilibrium the net current is zero.
:::

**Q2.** A silicon sample with 5 × 10²⁸ atoms m⁻³ is doped with boron at a level of one boron atom per 10⁷ silicon atoms. Taking ni = 1.5 × 10¹⁶ m⁻³, find the hole and electron densities and state the type of the semiconductor.

::: solve
Step: Boron is trivalent, so each B atom is an acceptor giving one hole: NA = (5 × 10²⁸)/10⁷ = 5 × 10²¹ m⁻³.
Step: NA is far larger than ni (1.5 × 10¹⁶ m⁻³), so nh ≈ NA = 5 × 10²¹ m⁻³.
Step: Mass-action law: ne = ni²/nh = (1.5 × 10¹⁶)²/(5 × 10²¹) = 2.25 × 10³²/5 × 10²¹ = 4.5 × 10¹⁰ m⁻³.
Step: Since nh ≫ ne, holes are majority carriers.
Answer: Boron is a trivalent acceptor, so the acceptor density is NA = 5 × 10²⁸/10⁷ = 5 × 10²¹ m⁻³. This is about 3 × 10⁵ times the intrinsic concentration, so practically all holes come from the dopant: nh ≈ 5 × 10²¹ m⁻³. In equilibrium ne·nh = ni², so ne = (1.5 × 10¹⁶)²/(5 × 10²¹) = 4.5 × 10¹⁰ m⁻³, far below ni, because the many holes increase recombination. Holes outnumber electrons by about 10¹¹ to 1, so the sample is a p-type semiconductor with holes as majority carriers.
:::

### Long answer question (5 marks)

**Q3.** With a labelled circuit diagram, explain how a p-n junction diode can be used as a full-wave rectifier. Draw the input and output waveforms, state the output frequency for a 50 Hz input, and explain how a capacitor filter makes the output closer to steady DC.

::: solve
Step: Principle: a diode conducts only in forward bias, so it lets current through in one direction only.
Step: Circuit: centre-tap transformer; ends A and B feed the p-sides of D₁ and D₂; the n-sides are joined at X; load RL between X and the centre tap.
Step: Half-cycle 1: A positive, B negative, so D₁ conducts and current flows through RL from X to the centre tap.
Step: Half-cycle 2: A negative, B positive, so D₂ conducts and current again flows through RL from X to the centre tap.
Step: Output pulses come in every half-cycle, so the frequency is 2 × 50 = 100 Hz.
Step: A large capacitor across RL charges to the peak and discharges slowly through RL (large C·RL), filling the gaps between pulses.
Answer: A junction diode conducts easily when forward biased and practically not at all when reverse biased, so it can turn alternating voltage into one-directional voltage. In the full-wave rectifier the AC is applied to the primary of a centre-tap transformer. The two ends of the secondary, A and B, are connected to the p-sides of diodes D₁ and D₂. Their n-sides are joined at a common point X, and the load resistor RL is connected between X and the centre tap C. Each diode receives half of the secondary voltage.
Answer: During the half-cycle in which A is positive relative to C, B is negative, so D₁ is forward biased and conducts while D₂ is reverse biased. Current flows from A through D₁ to X, then through RL to C. In the next half-cycle A is negative and B positive, so D₂ conducts and D₁ is off. Current now flows from B through D₂ to X and again through RL from X to C, in the same direction as before. The input waveform is a sine wave; the output is a series of positive humps, one in every half-cycle. For a 50 Hz input there are two humps per cycle, so the output frequency is 100 Hz, twice that of a half-wave rectifier.
Answer: The rectified output is unidirectional but pulsating. A capacitor connected across RL smooths it. As the voltage rises the capacitor charges to the peak value; as the rectified voltage falls the capacitor discharges slowly through RL and keeps the load voltage up until the next hump recharges it. The fall between peaks depends on the time constant C·RL, so a large capacitance keeps the ripple small and the output close to the peak value. Because the full-wave output refills the capacitor twice per cycle, its ripple is smaller than a half-wave circuit's for the same C and RL.
:::

## Practice questions

1. (1 mark) Name one pentavalent and one trivalent impurity used for doping silicon, and the type of semiconductor each produces.
2. (1 mark) What is the approximate cut-in voltage of a germanium diode and of a silicon diode?
3. (2 marks) Why can an intrinsic semiconductor not be used directly to make useful devices? How does doping help?
4. (2 marks) Distinguish between drift current and diffusion current at a p-n junction.
5. (2 marks) The forward current of a diode rises from 10 mA to 30 mA when the voltage across it rises from 0.70 V to 0.75 V. Find its dynamic resistance in this range.
6. (3 marks) Draw the energy band diagrams of a metal, an insulator and a semiconductor and use them to explain the difference in their conductivities.
7. (3 marks) A sample of pure semiconductor has ni = 1.5 × 10¹⁶ m⁻³. It is doped with donors so that ne = 2 × 10²¹ m⁻³. Find nh. If the material has 5 × 10²⁸ atoms m⁻³, what fraction of its atoms have been replaced by donors?
8. (3 marks) Explain why the reverse current of a junction diode is very small and nearly independent of the reverse voltage. What happens at the breakdown voltage?
9. (5 marks) Describe a half-wave rectifier with a circuit diagram and waveforms. A half-wave rectifier is fed from a transformer secondary giving 12 V rms. Find the peak voltage across the load if the diode is ideal, and estimate it if the diode is a silicon diode with a 0.7 V drop.
10. (Case-based, 4 marks) A student builds a mobile charger using a step-down transformer, two silicon diodes and a centre-tapped secondary, followed by a large capacitor across the output. (a) Which rectifier circuit has been built? (b) If the mains frequency is 50 Hz, what is the frequency of the ripple at the output? (c) Why must the reverse breakdown voltage of each diode be higher than the peak secondary voltage? (d) What happens to the ripple if a capacitor of larger capacitance is used?

### Answers

1. Pentavalent: phosphorus, arsenic or antimony → **n-type**. Trivalent: boron, aluminium or indium → **p-type**.
2. Germanium: about **0.2 V**; silicon: about **0.7 V**.
3. In a pure semiconductor the number of free carriers at room temperature is very small (so conductivity is very low) and depends strongly on temperature. Doping with a few ppm of a suitable impurity adds a large number of carriers whose number is fixed by the doping level, not by temperature. This raises the conductivity many times and lets us choose whether electrons (n-type) or holes (p-type) carry the current.
4. **Diffusion current** is caused by a difference in concentration: majority carriers move from where they are many to where they are few (electrons n → p, holes p → n). **Drift current** is caused by the electric field in the depletion region: minority carriers near the junction are swept across (electrons p → n, holes n → p). The two are in opposite directions and are equal at equilibrium.
5. rd = ΔV/ΔI = (0.75 − 0.70) V / (30 − 10) × 10⁻³ A = 0.05/0.020 = **2.5 Ω**.
6. Metal: valence and conduction bands overlap (or conduction band partly filled), Eg ≈ 0, so many electrons are free → high conductivity. Insulator: full valence band, empty conduction band and a wide gap Eg > 3 eV; thermal energy cannot lift electrons across → almost no conduction. Semiconductor: small gap Eg < 3 eV (Si 1.1 eV); at room temperature some electrons cross into the conduction band, leaving holes in the valence band; both carry current → intermediate conductivity that rises with temperature. (Diagram as in the energy-band figure above.)
7. nh = ni²/ne = (1.5 × 10¹⁶)²/(2 × 10²¹) = 2.25 × 10³²/(2 × 10²¹) = **1.125 × 10¹¹ m⁻³** (≈ 1.1 × 10¹¹ m⁻³). Since ne ≈ ND, the fraction of atoms replaced = (2 × 10²¹)/(5 × 10²⁸) = **4 × 10⁻⁸**, i.e. 1 donor per 2.5 × 10⁷ atoms (0.04 ppm).
8. In reverse bias the barrier rises to (V₀ + V), so majority carriers cannot diffuse across; the only current is the drift of **minority carriers** (electrons on the p-side, holes on the n-side) swept across by the junction field. Minority carriers are very few, so the current is only a few μA. Even a small reverse voltage sweeps all of them across, so increasing the voltage does not increase the current: it is limited by the number of minority carriers, hence it is nearly constant (reverse saturation current). At the breakdown voltage Vbr the reverse current suddenly rises sharply; unless it is limited by the external circuit, the diode overheats and is destroyed.
9. Circuit: transformer secondary, a diode and a load RL in series. In the positive half-cycle the diode is forward biased and current flows through RL; in the negative half-cycle it is reverse biased and the output is zero. Output: positive half-sine humps separated by gaps, at the same frequency as the input. Peak secondary voltage = √2 × 12 = **16.97 V ≈ 17 V**. With an ideal diode, the peak load voltage ≈ **17 V**. With a silicon diode (0.7 V drop), peak load voltage ≈ 16.97 − 0.7 ≈ **16.3 V**.
10. (a) A **full-wave (centre-tap) rectifier** with a **capacitor input filter**. (b) The full-wave output has two pulses per input cycle, so the ripple frequency is 2 × 50 = **100 Hz**. (c) In each half-cycle one diode is reverse biased; if the peak reverse voltage across it reached the breakdown voltage, a large reverse current would flow and the diode could be destroyed, and the rectifier would stop working as a one-way valve. (d) A larger C gives a larger time constant C·RL, so the capacitor discharges more slowly between peaks: the **ripple becomes smaller** and the output stays closer to the peak voltage.
