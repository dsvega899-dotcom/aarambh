---
title: Electrochemistry
chapter: 2
summary: Galvanic cells, electrode potentials and the standard hydrogen electrode, the Nernst equation, cell emf and Gibbs energy, conductivity and molar conductivity, Kohlrausch's law, electrolysis and Faraday's laws, batteries, fuel cells and corrosion. NCERT Class 12 Chemistry, Chapter 2, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Chemistry Part I, Class 12, Chapter 2, current rationalised book), in book order:

- ✅ 2.1 Electrochemical Cells (Daniell cell, effect of an opposing external potential)
- ✅ 2.2 Galvanic Cells (half-cells, electrode potential, cell representation, emf) · Intext 2.1–2.3
- ✅ 2.2.1 Measurement of Electrode Potential (standard hydrogen electrode, Table 2.1 of standard electrode potentials)
- ✅ 2.3 Nernst Equation · Example 2.1 (emf of a Mg–Ag cell)
- ✅ 2.3.1 Equilibrium Constant from Nernst Equation · Example 2.2 (K for Cu + 2Ag⁺)
- ✅ 2.4 Electrochemical Cell and Gibbs Energy of the Reaction · Example 2.3 (ΔrG° of the Daniell cell) · Intext 2.4–2.6
- ✅ 2.5 Conductance of Electrolytic Solutions (resistance, resistivity, conductance, conductivity, Table 2.2)
- ✅ 2.5.1 Measurement of the Conductivity of Ionic Solutions (conductivity cell, cell constant, Wheatstone bridge, molar conductivity, Table 2.3) · Example 2.4 · Example 2.5
- ✅ 2.5.2 Variation of Conductivity and Molar Conductivity with Concentration (strong electrolytes, Debye–Hückel–Onsager equation, weak electrolytes, Kohlrausch's law and its applications, Table 2.4) · Examples 2.6–2.9 · Intext 2.7–2.9
- ✅ 2.6 Electrolytic Cells and Electrolysis (Faraday's laws) · Example 2.10
- ✅ 2.6.1 Products of Electrolysis (molten and aqueous NaCl, overpotential, H₂SO₄) · Intext 2.10–2.12
- ✅ 2.7 Batteries: 2.7.1 Primary Batteries (dry cell, mercury cell) · 2.7.2 Secondary Batteries (lead storage battery, nickel–cadmium cell)
- ✅ 2.8 Fuel Cells · Intext 2.13–2.14
- ✅ 2.9 Corrosion (mechanism of rusting, prevention) · Intext 2.15
- ✅ Summary
- ✅ All NCERT intext questions answered (Intext 2.1–2.15)
- ✅ All NCERT exercise questions solved (Exercises 2.1–2.18)

> **CBSE 2026-27:** This chapter is **Unit II (Electrochemistry)** and carries **9 marks** in the 70-mark theory paper. The syllabus lists: redox reactions, emf of a cell, standard electrode potential, Nernst equation and its application to chemical cells, relation between Gibbs energy change and emf of a cell, conductance in electrolytic solutions, specific and molar conductivity, variation of conductivity with concentration, Kohlrausch's law, electrolysis and laws of electrolysis (elementary idea), dry cell, electrolytic cells and galvanic cells, lead accumulator, fuel cells and corrosion. Everything in the current NCERT chapter is taught below. Ideas that go beyond the book, such as transport numbers or a detailed theory of overpotential, are not part of the syllabus and are not taught here; overpotential is used only at the level the book uses it.

**Constants used throughout (as NCERT uses them):** F = 96487 C mol⁻¹, R = 8.314 J K⁻¹ mol⁻¹, T = 298 K, and 2.303RT/F = 0.059 V at 298 K.

## Introduction: what electrochemistry is about

**Electrochemistry** is the study of how electricity is produced from chemical reactions that happen on their own (spontaneous reactions), and how electricity is used to make reactions happen that would not happen on their own (non-spontaneous reactions).

It matters both in theory and in daily life:

- Cells and batteries in phones, torches, cars and watches all run on spontaneous redox reactions.
- Many metals (sodium, magnesium, aluminium) and chemicals (sodium hydroxide, chlorine, fluorine) are made industrially by **electrolysis**.
- Electrochemical methods are cleaner than many chemical routes, so they are important for green chemistry.
- Even the transmission of signals along our nerves to the brain, and from cell to cell, has an electrochemical origin.

The link between chemical energy and electrical energy runs in both directions. A spontaneous reaction can give electrical work, and electrical work can drive a non-spontaneous reaction. This chapter studies both directions, and the **conductance** of solutions of electrolytes, which tells us how ions carry current.

## 2.1 Electrochemical Cells

An **electrochemical cell** is a device in which chemical energy and electrical energy are interconverted. There are two kinds:

| Galvanic (voltaic) cell | Electrolytic cell |
|---|---|
| Converts chemical energy of a **spontaneous** redox reaction into electrical energy | Uses electrical energy to drive a **non-spontaneous** reaction |
| ΔrG < 0 for the cell reaction | ΔrG > 0 for the reaction being driven |
| Anode is negative, cathode is positive | Anode is positive (joined to + of the source), cathode is negative |
| Example: Daniell cell, dry cell, lead storage battery (while discharging) | Example: electrolysis of molten NaCl, electroplating, lead storage battery (while charging) |

In both kinds of cell, **oxidation happens at the anode and reduction at the cathode**. That definition never changes; only the signs of the electrodes differ.

### The Daniell cell

You studied in Class XI that a zinc rod dipped in copper sulphate solution slowly gets coated with copper, while the blue colour fades:

Zn(s) + Cu²⁺(aq) → Zn²⁺(aq) + Cu(s)

The electrons pass directly from zinc atoms to Cu²⁺ ions, and the energy is lost as heat. If we separate the two halves so that the electrons must travel through a wire, the same reaction gives an electric current. This arrangement is the **Daniell cell**.

![Daniell cell: zinc rod in ZnSO₄ solution (anode, negative) and copper rod in CuSO₄ solution (cathode, positive), joined by a wire through a voltmeter and by a salt bridge. Electrons flow from Zn to Cu in the wire; conventional current flows from Cu to Zn.](diagrams/c12-chemistry/ch02-daniell-cell.svg)

- **Left half:** a zinc rod in zinc sulphate solution. Zinc is oxidised: Zn(s) → Zn²⁺(aq) + 2e⁻. This electrode is the **anode** and is **negative**, because electrons are released into it.
- **Right half:** a copper rod in copper sulphate solution. Cu²⁺ ions are reduced: Cu²⁺(aq) + 2e⁻ → Cu(s). This electrode is the **cathode** and is **positive**.
- **Wire:** electrons flow from zinc to copper. Conventional current flows the opposite way, from copper to zinc, in the external circuit.
- **Salt bridge:** an inverted U-tube filled with a gel (agar-agar or gelatine) containing an inert electrolyte such as KCl or KNO₃. It completes the circuit by letting ions move between the two solutions, and keeps each solution electrically neutral. Without it, positive charge would build up in the zinc beaker and negative charge in the copper beaker, and the current would stop almost at once.

When the concentrations of Zn²⁺ and Cu²⁺ are both 1 mol dm⁻³ (unit concentration), the Daniell cell gives a potential difference of **1.1 V**.

### Effect of an external opposing potential

Suppose we connect an external voltage source to the Daniell cell so that it **opposes** the cell's own potential, and we slowly increase the external potential E_ext:

| External potential | What happens |
|---|---|
| E_ext < 1.1 V | The cell still works as a galvanic cell. Electrons flow from Zn to Cu, current from Cu to Zn. Zinc dissolves and copper deposits. |
| E_ext = 1.1 V | No current flows and no reaction takes place. The cell is balanced. |
| E_ext > 1.1 V | The cell now works as an **electrolytic cell**. Electrons flow from Cu to Zn and current from Zn to Cu. Zinc is **deposited** at the zinc electrode and copper **dissolves** at the copper electrode. |

So the same device can be a galvanic cell or an electrolytic cell, depending on whether the external potential is smaller or larger than the cell's own potential. When the external potential is larger, the reaction runs in reverse: Zn²⁺(aq) + Cu(s) → Zn(s) + Cu²⁺(aq), a non-spontaneous reaction driven by electrical energy.

## 2.2 Galvanic Cells

A **galvanic cell** is an electrochemical cell that converts the chemical energy of a spontaneous redox reaction into electrical energy. In such a device, the Gibbs energy of the spontaneous reaction is converted into electrical work, which can run a motor, a heater, a fan, a geyser and so on.

The Daniell cell is one galvanic cell. In general, any redox reaction can be split into two **half-reactions**, each taking place in a separate container called a **half-cell** or **redox couple**:

- Cu²⁺ + 2e⁻ → Cu(s) (reduction half-reaction)
- Zn(s) → Zn²⁺ + 2e⁻ (oxidation half-reaction)

A half-cell consists of a metallic electrode dipped in an electrolyte. Each half-cell is represented by its oxidised and reduced forms, written as **oxidised form/reduced form**, for example Cu²⁺/Cu and Zn²⁺/Zn.

### Electrode potential

At each electrode–electrolyte interface, there is a tendency for metal ions from the solution to deposit on the metal (trying to make the electrode positive), or for metal atoms to go into solution as ions (leaving electrons behind and making the electrode negative). At equilibrium there is a **separation of charge** between the metal and the solution. Depending on which tendency wins, the electrode becomes positively or negatively charged relative to the solution.

The potential difference that develops between the electrode and the electrolyte is called the **electrode potential**.

- When the concentrations of all species in the half-cell are **unity** (1 M for ions, 1 bar for gases) at the specified temperature, the electrode potential is called the **standard electrode potential**, E°.
- By IUPAC convention, electrode potentials are written as **reduction potentials** (standard reduction potentials). For example, E°(Cu²⁺/Cu) refers to Cu²⁺ + 2e⁻ → Cu.

### Anode, cathode and cell potential

- The half-cell where **oxidation** takes place is the **anode**. It has a negative potential with respect to the solution.
- The half-cell where **reduction** takes place is the **cathode**. It has a positive potential with respect to the solution.

So there is a potential difference between the two electrodes. When the switch is closed, electrons flow from the negative electrode (anode) to the positive electrode (cathode), and conventional current flows from cathode to anode in the outer circuit.

The potential difference between the two electrodes of a galvanic cell is the **cell potential**, measured in **volts**. It equals the difference between the electrode potentials (reduction potentials) of the cathode and the anode. When **no current is drawn** through the cell, this potential difference is called the **electromotive force (emf)** of the cell.

### Representing a cell (cell notation)

The convention for writing a galvanic cell:

1. The **anode** (oxidation half) is written on the **left** and the **cathode** (reduction half) on the **right**.
2. A single vertical line **|** separates the metal from its electrolyte (a phase boundary).
3. A double vertical line **||** stands for the salt bridge between the two electrolytes.
4. Concentrations (or pressures) are written in brackets where needed.

Under this convention, the emf of the cell is positive and is given by

**E_cell = E_right − E_left = E_cathode − E_anode**

**Illustration.** For the reaction Cu(s) + 2Ag⁺(aq) → Cu²⁺(aq) + 2Ag(s):

- Cathode (reduction): 2Ag⁺(aq) + 2e⁻ → 2Ag(s)
- Anode (oxidation): Cu(s) → Cu²⁺(aq) + 2e⁻
- Cell: **Cu(s) | Cu²⁺(aq) || Ag⁺(aq) | Ag(s)**
- E_cell = E(Ag⁺/Ag) − E(Cu²⁺/Cu)

For the Daniell cell: **Zn(s) | Zn²⁺(aq) || Cu²⁺(aq) | Cu(s)**, and E°cell = E°(Cu²⁺/Cu) − E°(Zn²⁺/Zn) = 0.34 − (−0.76) = **1.10 V**.

### 2.2.1 Measurement of Electrode Potential

The potential of a **single** half-cell cannot be measured. A voltmeter can only measure a **difference** between two electrodes. So we choose one electrode as a reference, assign it a potential of zero, and measure every other electrode against it. The reference chosen is the **standard hydrogen electrode (SHE)**.

![Standard hydrogen electrode: a platinum foil coated with platinum black dips in a solution of H⁺ ions of 1 M concentration, and pure hydrogen gas at 1 bar bubbles over it. Its standard potential is defined as 0.00 V at all temperatures.](diagrams/c12-chemistry/ch02-standard-hydrogen-electrode.svg)

**Construction of the SHE:**

- A **platinum electrode coated with platinum black** (finely divided platinum, which has a large surface and adsorbs hydrogen) dips into an **acidic solution** in which the H⁺ concentration is 1 M (more exactly, the activity of H⁺ is unity).
- **Pure hydrogen gas at 1 bar** is bubbled through the solution over the platinum surface.
- Platinum itself does not react. It only provides a surface for the reaction and conducts electrons. It is an **inert electrode**.

The half-reaction is **H⁺(aq) + e⁻ → ½H₂(g)** (or 2H⁺ + 2e⁻ → H₂), and the electrode is represented as **Pt(s) | H₂(g) | H⁺(aq)**.

By convention, **E°(SHE) = 0 at all temperatures**.

**Measuring an unknown electrode potential.** Set up a cell with the SHE as the anode (left) and the electrode under study as the cathode (right):

Pt(s) | H₂(g, 1 bar) | H⁺(aq, 1 M) || M²⁺(aq, 1 M) | M(s)

E°cell = E°_right − E°_left = E°(M²⁺/M) − 0 = E°(M²⁺/M)

So the measured emf of this cell directly gives the standard electrode potential of the electrode on the right.

**Two worked illustrations from the book:**

1. **Copper.** In Pt(s) | H₂(g, 1 bar) | H⁺(aq, 1 M) || Cu²⁺(aq, 1 M) | Cu(s), the measured emf is **0.34 V**, and copper is the positive electrode. So E°(Cu²⁺/Cu) = **+0.34 V**. The positive value means Cu²⁺ ions are reduced more easily than H⁺ ions; equivalently, **H₂ can reduce Cu²⁺ to Cu**, but copper cannot release H₂ from acids. The cell reaction is H₂(g) + Cu²⁺(aq) → 2H⁺(aq) + Cu(s).
2. **Zinc.** In Pt(s) | H₂(g, 1 bar) | H⁺(aq, 1 M) || Zn²⁺(aq, 1 M) | Zn(s), the measured emf is **−0.76 V**. So E°(Zn²⁺/Zn) = **−0.76 V**. The negative value means the reaction as written does not go; instead the reverse happens: zinc is oxidised and H⁺ is reduced. **Zinc dissolves in dilute acids, giving H₂**: Zn(s) + 2H⁺(aq) → Zn²⁺(aq) + H₂(g).

**Inert electrodes.** When neither the oxidised nor the reduced form of a couple is a solid that can be used as an electrode, an inert metal such as platinum or gold is used. It takes no part in the reaction; it only provides a surface for the reaction and a path for electrons. Platinum is used in the hydrogen electrode (H⁺/H₂) and in the bromine electrode **Pt(s) | Br₂(aq) | Br⁻(aq)** (Br₂ + 2e⁻ → 2Br⁻).

### Table 2.1: Standard electrode potentials at 298 K

Ions are in aqueous solution at 1 M, gases at 1 bar, and solids and liquids in their pure form. The reactions are all written as reductions.

| Reaction (oxidised form + ne⁻ → reduced form) | E° / V |
|---|---|
| F₂(g) + 2e⁻ → 2F⁻ | **+2.87** |
| Co³⁺ + e⁻ → Co²⁺ | +1.81 |
| H₂O₂ + 2H⁺ + 2e⁻ → 2H₂O | +1.78 |
| MnO₄⁻ + 8H⁺ + 5e⁻ → Mn²⁺ + 4H₂O | +1.51 |
| Au³⁺ + 3e⁻ → Au(s) | +1.40 |
| Cl₂(g) + 2e⁻ → 2Cl⁻ | +1.36 |
| Cr₂O₇²⁻ + 14H⁺ + 6e⁻ → 2Cr³⁺ + 7H₂O | +1.33 |
| O₂(g) + 4H⁺ + 4e⁻ → 2H₂O | +1.23 |
| MnO₂(s) + 4H⁺ + 2e⁻ → Mn²⁺ + 2H₂O | +1.23 |
| Br₂ + 2e⁻ → 2Br⁻ | +1.09 |
| NO₃⁻ + 4H⁺ + 3e⁻ → NO(g) + 2H₂O | +0.97 |
| 2Hg²⁺ + 2e⁻ → Hg₂²⁺ | +0.92 |
| Ag⁺ + e⁻ → Ag(s) | +0.80 |
| Hg₂²⁺ + 2e⁻ → 2Hg(l) | +0.79 |
| Fe³⁺ + e⁻ → Fe²⁺ | +0.77 |
| O₂(g) + 2H⁺ + 2e⁻ → H₂O₂ | +0.68 |
| I₂ + 2e⁻ → 2I⁻ | +0.54 |
| Cu⁺ + e⁻ → Cu(s) | +0.52 |
| Cu²⁺ + 2e⁻ → Cu(s) | +0.34 |
| AgCl(s) + e⁻ → Ag(s) + Cl⁻ | +0.22 |
| AgBr(s) + e⁻ → Ag(s) + Br⁻ | +0.10 |
| **2H⁺ + 2e⁻ → H₂(g)** | **0.00** |
| Pb²⁺ + 2e⁻ → Pb(s) | −0.13 |
| Sn²⁺ + 2e⁻ → Sn(s) | −0.14 |
| Ni²⁺ + 2e⁻ → Ni(s) | −0.25 |
| Cd²⁺ + 2e⁻ → Cd(s) | −0.40 |
| Fe²⁺ + 2e⁻ → Fe(s) | −0.44 |
| Cr³⁺ + 3e⁻ → Cr(s) | −0.74 |
| Zn²⁺ + 2e⁻ → Zn(s) | −0.76 |
| 2H₂O + 2e⁻ → H₂(g) + 2OH⁻ | −0.83 |
| Al³⁺ + 3e⁻ → Al(s) | −1.66 |
| Mg²⁺ + 2e⁻ → Mg(s) | −2.36 |
| Na⁺ + e⁻ → Na(s) | −2.71 |
| Ca²⁺ + 2e⁻ → Ca(s) | −2.87 |
| K⁺ + e⁻ → K(s) | −2.93 |
| Li⁺ + e⁻ → Li(s) | **−3.05** |

**How to read the table:**

- **Going up the table**, E° becomes more positive: the **oxidised form** on the left is a **stronger oxidising agent**. F₂, at the top, is the strongest oxidising agent; F⁻ is the weakest reducing agent.
- **Going down the table**, E° becomes more negative: the **reduced form** on the right is a **stronger reducing agent**. Lithium, at the bottom (E° = −3.05 V), is the most powerful reducing agent in aqueous solution; Li⁺ is the weakest oxidising agent.
- A **positive E°** means the oxidised form is reduced more easily than H⁺; the reduced form is a weaker reducing agent than H₂.
- A **negative E°** means the reduced form is a stronger reducing agent than H₂; such a metal can displace H₂ from acids.
- A species with higher E° can oxidise the reduced form of any couple below it. For example, Cl₂ (1.36 V) oxidises Br⁻ (1.09 V) and I⁻ (0.54 V), but I₂ cannot oxidise Br⁻.

**Uses of electrochemical cells beyond producing electricity.** Galvanic cells are used to measure the **pH** of solutions, solubility products, equilibrium constants and other thermodynamic properties, and in **potentiometric titrations**.

**Intext Question 2.1** How would you determine the standard electrode potential of the system Mg²⁺|Mg?

**Answer** Set up a galvanic cell in which a magnesium electrode dips in a 1 M solution of a magnesium salt (such as MgSO₄), and connect it through a salt bridge to a standard hydrogen electrode:

Mg(s) | Mg²⁺(aq, 1 M) || H⁺(aq, 1 M) | H₂(g, 1 bar) | Pt(s)

Measure the emf with a voltmeter (drawing no current). The voltmeter shows that electrons flow from magnesium to the SHE, so magnesium is the anode (negative) and the SHE the cathode. The measured emf is 2.36 V.

E°cell = E°(SHE) − E°(Mg²⁺/Mg) → 2.36 = 0 − E°(Mg²⁺/Mg) → **E°(Mg²⁺/Mg) = −2.36 V**.

**Intext Question 2.2** Can you store copper sulphate solutions in a zinc pot?

**Answer** **No.** Zinc has a lower (more negative) reduction potential than copper, so zinc is a stronger reducing agent and will displace copper from the solution:

Zn(s) + CuSO₄(aq) → ZnSO₄(aq) + Cu(s)

E°cell = E°(Cu²⁺/Cu) − E°(Zn²⁺/Zn) = 0.34 − (−0.76) = +1.10 V. The positive emf shows the reaction is spontaneous, so the zinc pot would be eaten away and copper would deposit inside it.

**Intext Question 2.3** Consult the table of standard electrode potentials and suggest three substances that can oxidise ferrous ions under suitable conditions.

**Answer** Fe²⁺ is oxidised to Fe³⁺: Fe²⁺ → Fe³⁺ + e⁻, for which E°(Fe³⁺/Fe²⁺) = +0.77 V. Any substance whose standard reduction potential is higher than +0.77 V can oxidise Fe²⁺ (the cell emf E°(oxidant) − 0.77 V would then be positive). Suitable choices:

- **Chlorine**, Cl₂ (E° = 1.36 V): Cl₂ + 2Fe²⁺ → 2Cl⁻ + 2Fe³⁺, E°cell = 0.59 V
- **Bromine**, Br₂ (E° = 1.09 V): Br₂ + 2Fe²⁺ → 2Br⁻ + 2Fe³⁺, E°cell = 0.32 V
- **Acidified potassium permanganate**, MnO₄⁻/H⁺ (E° = 1.51 V): MnO₄⁻ + 8H⁺ + 5Fe²⁺ → Mn²⁺ + 4H₂O + 5Fe³⁺, E°cell = 0.74 V

Acidified dichromate (1.33 V), hydrogen peroxide in acid (1.78 V) and oxygen in acid (1.23 V) would also work.

## 2.3 Nernst Equation

So far we assumed all concentrations are 1 M. In practice they are not. **Nernst** showed how the electrode potential depends on concentration.

For an electrode reaction

Mⁿ⁺(aq) + ne⁻ → M(s)

the electrode potential at any concentration, measured with respect to the SHE, is

**E(Mⁿ⁺/M) = E°(Mⁿ⁺/M) − (RT/nF) ln ( [M] / [Mⁿ⁺] )**

The concentration of a pure solid M is taken as unity, so

**E(Mⁿ⁺/M) = E°(Mⁿ⁺/M) − (RT/nF) ln ( 1 / [Mⁿ⁺] )**

Here:

- E° = standard electrode potential
- R = gas constant = 8.314 J K⁻¹ mol⁻¹
- F = Faraday constant = 96487 C mol⁻¹ (charge on one mole of electrons)
- T = temperature in kelvin
- n = number of electrons in the electrode reaction
- [Mⁿ⁺] = concentration of the ion

Since ln(1/[Mⁿ⁺]) = −ln[Mⁿ⁺], the equation can also be written E = E° + (RT/nF) ln[Mⁿ⁺]. So raising the ion concentration raises the electrode potential: a more concentrated solution of Mⁿ⁺ is reduced more easily.

### Nernst equation for the Daniell cell

For Zn(s) | Zn²⁺(aq) || Cu²⁺(aq) | Cu(s):

E(cathode) = E°(Cu²⁺/Cu) − (RT/2F) ln (1/[Cu²⁺])
E(anode) = E°(Zn²⁺/Zn) − (RT/2F) ln (1/[Zn²⁺])

E_cell = E(cathode) − E(anode)
= E°(Cu²⁺/Cu) − E°(Zn²⁺/Zn) − (RT/2F) [ln (1/[Cu²⁺]) − ln (1/[Zn²⁺])]

**E_cell = E°cell − (RT/2F) ln ( [Zn²⁺] / [Cu²⁺] )**

This tells us:

- E_cell depends on the concentrations of **both** Cu²⁺ and Zn²⁺.
- E_cell **increases** when [Cu²⁺] increases and **decreases** when [Zn²⁺] increases.

Converting the natural logarithm to base 10 (ln x = 2.303 log x) and putting R = 8.314 J K⁻¹ mol⁻¹, F = 96487 C mol⁻¹ and T = 298 K:

2.303RT/F = 2.303 × 8.314 × 298 / 96487 = 0.0591 V ≈ **0.059 V**

So at 298 K:

**E_cell = E°cell − (0.059/2) log ( [Zn²⁺] / [Cu²⁺] )**

### General form

For a general cell reaction

aA + bB → cC + dD (n electrons transferred)

**E_cell = E°cell − (RT/nF) ln Q**, where **Q = [C]ᶜ[D]ᵈ / ([A]ᵃ[B]ᵇ)** is the reaction quotient.

At 298 K: **E_cell = E°cell − (0.059/n) log Q**

Rules for Q: pure solids and pure liquids are left out (taken as 1); gases enter as partial pressures in bar; ions enter as molar concentrations.

**Example 2.1** Represent the cell in which the following reaction takes place:

Mg(s) + 2Ag⁺(0.0001 M) → Mg²⁺(0.130 M) + 2Ag(s)

Calculate its E_cell if E°cell = 3.17 V.

**Solution** Magnesium is oxidised (anode, left) and Ag⁺ is reduced (cathode, right). The cell is

**Mg(s) | Mg²⁺(0.130 M) || Ag⁺(0.0001 M) | Ag(s)**

Two electrons are transferred (n = 2). By the Nernst equation:

E_cell = E°cell − (0.059/2) log ( [Mg²⁺] / [Ag⁺]² )
= 3.17 − (0.059/2) log ( 0.130 / (0.0001)² )
= 3.17 − 0.0295 × log (1.30 × 10⁷)
= 3.17 − 0.0295 × 7.114
= 3.17 − 0.21

**E_cell = 2.96 V**

The very low Ag⁺ concentration lowers the emf below its standard value.

### 2.3.1 Equilibrium Constant from Nernst Equation

When the Daniell cell runs, Zn²⁺ builds up and Cu²⁺ is used up, so by the Nernst equation E_cell keeps falling. After a long time the reaction reaches **equilibrium**, the voltmeter reads zero and no more current flows. At equilibrium **E_cell = 0** and the reaction quotient becomes the equilibrium constant:

0 = E°cell − (2.303RT/2F) log ( [Zn²⁺] / [Cu²⁺] ) at equilibrium

E°cell = (2.303RT/2F) log Kc, where Kc = [Zn²⁺]/[Cu²⁺] at equilibrium.

At 298 K: E°cell = (0.059/2) log Kc

For the Daniell cell, E°cell = 1.1 V:

log Kc = (1.1 × 2)/0.059 = 37.288 → **Kc ≈ 2 × 10³⁷** at 298 K.

Such a huge K means the reaction Zn + Cu²⁺ → Zn²⁺ + Cu goes practically to completion.

In general:

**E°cell = (2.303RT/nF) log Kc**, and at 298 K, **log Kc = n E°cell / 0.059**

This equation is very useful: measuring E°cell gives K for reactions whose K is too large or too small to measure by finding concentrations directly.

**Example 2.2** Calculate the equilibrium constant of the reaction

Cu(s) + 2Ag⁺(aq) → Cu²⁺(aq) + 2Ag(s), E°cell = 0.46 V

**Solution** n = 2.

log Kc = n E°cell / 0.059 = (2 × 0.46)/0.059 = 0.92/0.059 = 15.59

Kc = antilog 15.59 = **3.92 × 10¹⁵**

## 2.4 Electrochemical Cell and Gibbs Energy of the Reaction

**Electrical work** done in one second equals the electrical potential multiplied by the total charge passed. To get the **maximum** work from a galvanic cell, the charge must be passed **reversibly** (infinitely slowly, against an opposing potential almost equal to the cell's emf). This reversible work equals the decrease in Gibbs energy.

If the emf of the cell is E and nF is the amount of charge passed (n moles of electrons, each mole carrying F coulombs), then:

**ΔrG = −nF E_cell**

The minus sign shows that a positive emf corresponds to a negative ΔrG, i.e. a **spontaneous** reaction.

**Intensive and extensive.** E_cell is an **intensive** property (it does not depend on how much material reacts), but ΔrG is **extensive** (it depends on n, the amount reacting). For the Daniell cell:

- Zn(s) + Cu²⁺(aq) → Zn²⁺(aq) + Cu(s): ΔrG = −2F E_cell
- 2Zn(s) + 2Cu²⁺(aq) → 2Zn²⁺(aq) + 2Cu(s): ΔrG = −4F E_cell

The emf is the same in both cases, but ΔrG doubles when the equation is doubled.

**Standard state.** If all the reacting species are at unit concentration, E_cell = E°cell and

**ΔrG° = −nF E°cell**

Since ΔrG° is also related to the equilibrium constant by ΔrG° = −RT ln K, we can find ΔrG° from E°cell, and K from either. Putting the two together:

−nF E°cell = −RT ln K → E°cell = (RT/nF) ln K = (2.303RT/nF) log K, which is the same result as in Section 2.3.1.

| Sign of E°cell | Sign of ΔrG° | K | Reaction |
|---|---|---|---|
| Positive | Negative | K > 1 | Spontaneous (as written) |
| Zero | Zero | K = 1 | At equilibrium |
| Negative | Positive | K < 1 | Non-spontaneous; reverse reaction is spontaneous |

**Example 2.3** The standard electrode potential for the Daniell cell is 1.1 V. Calculate the standard Gibbs energy for the reaction:

Zn(s) + Cu²⁺(aq) → Zn²⁺(aq) + Cu(s)

**Solution** n = 2, F = 96487 C mol⁻¹, E°cell = 1.1 V.

ΔrG° = −nF E°cell = −2 × 96487 C mol⁻¹ × 1.1 V = −212271 J mol⁻¹ (1 C × 1 V = 1 J)

**ΔrG° = −212.27 kJ mol⁻¹**

**Intext Question 2.4** Calculate the potential of hydrogen electrode in contact with a solution whose pH is 10.

**Answer** For the hydrogen electrode, H⁺ + e⁻ → ½H₂(g), with p(H₂) = 1 bar and E° = 0:

E(H⁺/H₂) = E° − (0.059/1) log ( p(H₂)^½ / [H⁺] ) = 0 − 0.059 log (1/[H⁺]) = −0.059 × pH

At pH 10, [H⁺] = 10⁻¹⁰ M:

E = −0.059 × 10 = **−0.59 V**

**Intext Question 2.5** Calculate the emf of the cell in which the following reaction takes place:

Ni(s) + 2Ag⁺(0.002 M) → Ni²⁺(0.160 M) + 2Ag(s). Given that E°cell = 1.05 V.

**Answer** n = 2.

E_cell = E°cell − (0.059/2) log ( [Ni²⁺] / [Ag⁺]² )
= 1.05 − 0.0295 log ( 0.160 / (0.002)² )
= 1.05 − 0.0295 log (4.0 × 10⁴)
= 1.05 − 0.0295 × 4.602
= 1.05 − 0.136

**E_cell = 0.914 V**

**Intext Question 2.6** The cell in which the following reaction occurs:

2Fe³⁺(aq) + 2I⁻(aq) → 2Fe²⁺(aq) + I₂(s) has E°cell = 0.236 V at 298 K.

Calculate the standard Gibbs energy and the equilibrium constant of the cell reaction.

**Answer** Two electrons are transferred (2I⁻ → I₂ + 2e⁻), so n = 2.

ΔrG° = −nF E°cell = −2 × 96487 × 0.236 = −45542 J mol⁻¹ = **−45.54 kJ mol⁻¹**

log K = n E°cell / 0.059 = (2 × 0.236)/0.059 = 8.0

**K = 1 × 10⁸** (If 2.303RT/F is taken as 0.0591 V, log K = 7.99 and K ≈ 9.6 × 10⁷; the two are the same to the precision of the data.)

## 2.5 Conductance of Electrolytic Solutions

Before studying how solutions conduct, recall the basic electrical terms (familiar from physics):

- **Resistance (R):** measured in ohms (Ω). In SI base units, 1 Ω = 1 kg m² s⁻³ A⁻². It is measured with a Wheatstone bridge.
- For a conductor of length l and uniform cross-sectional area A:

**R ∝ l/A, or R = ρ l/A**

The constant **ρ (rho)** is the **resistivity** (formerly *specific resistance*). Its SI unit is the **ohm metre (Ω m)**; the ohm centimetre (Ω cm) is also used. 1 Ω m = 100 Ω cm, or 1 Ω cm = 0.01 Ω m. Physically, the resistivity is the resistance of a substance one metre long with a cross-section of one square metre.

- **Conductance (G)** is the reciprocal of resistance:

**G = 1/R = A/(ρl) = κ A/l**

Its SI unit is the **siemens (S)**, which equals ohm⁻¹ (also written mho, ℧).

- **Conductivity (κ, kappa)** is the reciprocal of resistivity: **κ = 1/ρ**. Its SI unit is **S m⁻¹**, but it is very often quoted in **S cm⁻¹**. Conductivity is the conductance of a material 1 m long with a cross-section of 1 m² (or 1 cm long and 1 cm² in cm units). Note: 1 S cm⁻¹ = 100 S m⁻¹.

The conductivity of materials varies enormously, depending on the nature of the material, temperature and pressure. Materials are classified as **conductors**, **insulators** and **semiconductors**.

### Table 2.2: Conductivity of some materials at 298.15 K (approximate)

| Material | Conductivity κ / S m⁻¹ |
|---|---|
| **Conductors** | |
| Copper | about 5.9 × 10⁷ |
| Silver | about 6.2 × 10⁷ |
| Gold | about 4.5 × 10⁷ |
| Sodium | about 2.1 × 10⁷ |
| Iron | about 1.0 × 10⁷ |
| **Aqueous solutions** | |
| 0.1 M HCl | 3.91 |
| 0.01 M KCl | 0.14 |
| 0.01 M NaCl | 0.12 |
| 0.1 M CH₃COOH | 0.047 |
| 0.01 M CH₃COOH | 0.016 |
| Pure water | 3.5 × 10⁻⁵ |
| **Semiconductors** | |
| Germanium | about 2.0 |
| Silicon | about 1.5 × 10⁻² |
| Copper(II) oxide | about 1 × 10⁻⁷ |
| **Insulators** | |
| Glass | about 1.0 × 10⁻¹⁶ |
| Teflon | about 1.0 × 10⁻¹⁸ |

(Metals conduct about 10²³ to 10²⁵ times better than insulators. Note how strong acids conduct far better than equally concentrated weak acids, and how pure water barely conducts.)

### Metallic (electronic) conductance

In metals, current is carried by electrons moving through the solid. **Electronic conductance** depends on:

1. the nature and structure of the metal;
2. the number of valence electrons per atom;
3. temperature: it **decreases** as temperature rises (the vibrating ions scatter electrons more).

As electrons enter at one end and leave at the other, the metal itself undergoes **no chemical change**.

### Electrolytic (ionic) conductance

**Pure water** conducts only slightly, because it contains very few ions (from its slight self-ionisation, H₂O ⇌ H⁺ + OH⁻). Its conductivity is just 3.5 × 10⁻⁵ S m⁻¹. When electrolytes are dissolved in water, they supply ions, and the conductivity rises enormously. The conduction of electricity by ions in solution is called **ionic or electrolytic conductance**. The ions move towards the electrodes, and chemical changes take place at the electrodes.

The conductivity of an electrolytic (ionic) solution depends on:

1. the **nature of the electrolyte** added (strong or weak, number and charges of ions);
2. the **size of the ions and their solvation** (a heavily solvated ion moves slowly);
3. the **nature of the solvent and its viscosity** (a more viscous solvent slows the ions);
4. the **concentration** of the electrolyte;
5. the **temperature**: ionic conductance **increases** with temperature (ions move faster and the solvent becomes less viscous). This is the opposite of metals.

Passing a direct current through an ionic solution for a long time changes its composition because of electrochemical reactions at the electrodes (Section 2.6).

### 2.5.1 Measurement of the Conductivity of Ionic Solutions

The resistance of a solution is measured with a **Wheatstone bridge**, with two important changes from the physics laboratory method:

1. **Alternating current (AC) is used, not DC.** Passing DC would cause electrolysis: the composition of the solution would change and gases formed at the electrodes would change the resistance (and polarise the electrodes). AC reverses many times per second, so no net chemical change takes place.
2. **A special vessel, the conductivity cell, holds the solution.** It has two platinum electrodes coated with platinum black (to reduce polarisation), each of area A, fixed at a distance l apart.

The resistance of the solution between the electrodes is

R = ρ l/A = l/(κA)

The quantity **l/A** is fixed for a given cell and is called the **cell constant, G\***. Its unit is **m⁻¹** (or cm⁻¹).

**G\* = l/A = R κ**

The cell constant could in principle be found from l and A, but these are hard to measure accurately. Instead, the cell is filled with a solution of **known conductivity** (usually a standard KCl solution, whose conductivity is accurately known at various concentrations and temperatures), its resistance R is measured, and G\* = Rκ is calculated.

Once G\* is known, the conductivity of any other solution placed in the same cell is

**κ = G\*/R = (cell constant)/(measured resistance)**

**The bridge circuit.** The bridge has a source of AC (a few hundred to a few thousand Hz), two fixed resistances R₃ and R₄, a variable resistance R₁ and the conductivity cell of unknown resistance R₂. A detector (headphones or another electronic device) replaces the galvanometer. R₁ is adjusted until **no current flows through the detector** (silence in the headphones). Then

**R₂ = R₁R₄/R₃**

Modern conductivity meters read the conductivity or resistance of a solution directly, but they work on the same principle.

### Molar conductivity

Different electrolytes may be compared fairly only if we account for how much electrolyte is in the solution. So we define **molar conductivity**:

**Λₘ = κ/c**

where c is the concentration. Its meaning: the conductivity of a solution containing one mole of electrolyte, per unit concentration.

**Units:**

- If κ is in S m⁻¹ and c in mol m⁻³, then **Λₘ is in S m² mol⁻¹**.
- 1 mol m⁻³ = 1000 (L/m³) × molarity (mol/L). So

Λₘ (S m² mol⁻¹) = κ (S m⁻¹) / [1000 L m⁻³ × molarity (mol L⁻¹)]

- If κ is in S cm⁻¹ and c in mol cm⁻³, then Λₘ is in S cm² mol⁻¹. Since 1 L = 1000 cm³:

**Λₘ (S cm² mol⁻¹) = κ (S cm⁻¹) × 1000 (cm³ L⁻¹) / molarity (mol L⁻¹)**

- Conversion: **1 S m² mol⁻¹ = 10⁴ S cm² mol⁻¹**, or **1 S cm² mol⁻¹ = 10⁻⁴ S m² mol⁻¹**.

### Table 2.3: Molar conductivity of KCl solutions at 298.15 K

| c / mol L⁻¹ | c / mol m⁻³ | κ / S cm⁻¹ | κ / S m⁻¹ | Λₘ / S cm² mol⁻¹ | Λₘ / S m² mol⁻¹ |
|---|---|---|---|---|---|
| 1.000 | 1000 | 0.1113 | 11.13 | 111.3 | 111.3 × 10⁻⁴ |
| 0.100 | 100.0 | 0.0129 | 1.29 | 129.0 | 129.0 × 10⁻⁴ |
| 0.010 | 10.00 | 0.00141 | 0.141 | 141.0 | 141.0 × 10⁻⁴ |

Check one row: for 0.100 M, Λₘ = κ × 1000/c = 0.0129 × 1000/0.100 = 129 S cm² mol⁻¹ ✓. Notice already that κ falls on dilution but Λₘ rises; this is explained in Section 2.5.2.

**Example 2.4** Resistance of a conductivity cell filled with 0.1 mol L⁻¹ KCl solution is 100 Ω. If the resistance of the same cell when filled with 0.02 mol L⁻¹ KCl solution is 520 Ω, calculate the conductivity and molar conductivity of the 0.02 mol L⁻¹ KCl solution. The conductivity of 0.1 mol L⁻¹ KCl solution is 1.29 S m⁻¹.

**Solution** *Cell constant:* G\* = κ R = 1.29 S m⁻¹ × 100 Ω = **129 m⁻¹ = 1.29 cm⁻¹**

*Conductivity of 0.02 M KCl:* κ = G\*/R = 129 m⁻¹ / 520 Ω = **0.248 S m⁻¹**

*Concentration:* c = 0.02 mol L⁻¹ = 1000 × 0.02 mol m⁻³ = 20 mol m⁻³

*Molar conductivity:* Λₘ = κ/c = 0.248 S m⁻¹ / 20 mol m⁻³ = **124 × 10⁻⁴ S m² mol⁻¹**

Alternatively, in cm units: κ = 1.29 cm⁻¹ / 520 Ω = 0.248 × 10⁻² S cm⁻¹, and Λₘ = κ × 1000/c = 0.248 × 10⁻² × 1000 / 0.02 = **124 S cm² mol⁻¹**.

**Example 2.5** The electrical resistance of a column of 0.05 mol L⁻¹ NaOH solution of diameter 1 cm and length 50 cm is 5.55 × 10³ ohm. Calculate its resistivity, conductivity and molar conductivity.

**Solution** *Area of cross-section:* A = πr² = 3.14 × (0.5 cm)² = 0.785 cm² = 0.785 × 10⁻⁴ m²; l = 50 cm = 0.5 m.

*Resistivity:* R = ρl/A → ρ = RA/l = (5.55 × 10³ Ω × 0.785 cm²)/50 cm = **87.1 Ω cm** (= 0.871 Ω m)

*Conductivity:* κ = 1/ρ = 1/87.1 = **0.01148 S cm⁻¹** (= 1.148 S m⁻¹)

*Molar conductivity:* Λₘ = κ × 1000/c = 0.01148 × 1000/0.05 = **229.6 S cm² mol⁻¹** (= 229.6 × 10⁻⁴ S m² mol⁻¹)

(Keeping more digits, A = 0.7854 cm² gives ρ = 87.18 Ω cm and Λₘ = 229.4 S cm² mol⁻¹. Either answer, about 229 to 230 S cm² mol⁻¹, is correct to the data given.)

### 2.5.2 Variation of Conductivity and Molar Conductivity with Concentration

Both conductivity and molar conductivity change with the concentration of the electrolyte, but in **opposite directions**:

- **Conductivity always decreases with dilution**, for both weak and strong electrolytes. Conductivity is the conductance of a unit volume (1 cm³) of solution placed between electrodes 1 cm apart with 1 cm² area. On dilution, the **number of ions per unit volume** that carry current decreases, so κ falls.
- **Molar conductivity increases with dilution.** Λₘ relates to the whole of one mole of electrolyte, and on dilution the total volume V containing that one mole increases. The increase in V more than makes up for the decrease in κ.

**Another way to see Λₘ.** Molar conductivity is the conductance of the volume V of solution that contains **one mole** of electrolyte, kept between two large electrodes a unit distance apart, of area A large enough to hold all of it. Then, since l = 1,

G = κA/l = κA, and the volume is V = A × l = A

so **Λₘ = κV**

On dilution, κ falls but V rises faster, so Λₘ increases.

**Limiting molar conductivity.** When the concentration approaches zero (infinite dilution), the molar conductivity reaches a limiting value called the **limiting molar conductivity, Λ°ₘ** (molar conductivity at zero concentration). How Λₘ approaches Λ°ₘ is very different for strong and weak electrolytes.

![Λₘ against √c at 298 K. For KCl, a strong electrolyte, the plot is nearly a straight line, and extending it to c = 0 gives Λ°ₘ ≈ 150 S cm² mol⁻¹. For acetic acid, a weak electrolyte, Λₘ stays small at ordinary concentrations and shoots up steeply only near zero concentration, so Λ°ₘ (390.5) cannot be found by extrapolation.](diagrams/c12-chemistry/ch02-molar-conductivity-vs-root-c.svg)

### Strong electrolytes

For strong electrolytes, Λₘ increases **slowly** with dilution. A plot of Λₘ against c^½ (the square root of concentration) is nearly a straight line, and is represented by the **Debye–Hückel–Onsager** equation:

**Λₘ = Λ°ₘ − A c^½**

- The **intercept** of the line (extended to c^½ = 0) gives **Λ°ₘ**.
- The **slope** is −A. The constant **A** depends on the type of electrolyte at a given temperature, for a given solvent, that is, on the charges on the cation and anion produced on dissociation. NaCl, CaCl₂ and MgSO₄ are known as **1-1, 2-1 and 2-2 electrolytes** respectively. All electrolytes of one particular type have the same value of A.

**Why Λₘ rises with dilution for a strong electrolyte:** a strong electrolyte is already almost fully dissociated even at moderate concentrations, so the number of ions does not change much on dilution. But in a concentrated solution, each ion is surrounded by an "atmosphere" of oppositely charged ions that drags on it (interionic attraction). On dilution the ions are farther apart, these attractions weaken, and the ions move faster. So Λₘ rises gradually, approaching Λ°ₘ.

**Example 2.6** The molar conductivity of KCl solutions at different concentrations at 298 K is given below:

| c / mol L⁻¹ | Λₘ / S cm² mol⁻¹ |
|---|---|
| 0.000198 | 148.61 |
| 0.000309 | 148.29 |
| 0.000521 | 147.81 |
| 0.000989 | 147.09 |

Show that a plot between Λₘ and c^½ is a straight line. Determine the values of Λ°ₘ and A for KCl.

**Solution** Take the square root of each concentration:

| c^½ / (mol L⁻¹)^½ | Λₘ / S cm² mol⁻¹ |
|---|---|
| 0.01407 | 148.61 |
| 0.01758 | 148.29 |
| 0.02283 | 147.81 |
| 0.03145 | 147.09 |

Plotting Λₘ (y-axis) against c^½ (x-axis) gives points that lie on a straight line. Check the slope between successive pairs: (148.29 − 148.61)/(0.01758 − 0.01407) = −0.32/0.00351 ≈ −91; (147.09 − 148.61)/(0.03145 − 0.01407) = −1.52/0.01738 ≈ −87.5. The slope is nearly constant, confirming a straight line.

Extending the line to c^½ = 0, the intercept is **Λ°ₘ ≈ 150.0 S cm² mol⁻¹**.

A = −slope = **87.46 S cm² mol⁻¹/(mol L⁻¹)^½** (a least-squares fit of the four points gives intercept 149.8 and slope −87.4, the same within the accuracy of the data).

### Weak electrolytes

Weak electrolytes such as acetic acid have a **lower degree of dissociation** at higher concentrations. For such electrolytes Λₘ changes very sharply with dilution, **especially near low concentrations**. The reason is different from strong electrolytes: on dilution, the **degree of dissociation increases**, so the **number of ions** in the total volume containing 1 mol of electrolyte increases.

Λₘ of a weak electrolyte rises steeply near zero concentration, so **Λ°ₘ cannot be obtained by extrapolating the plot to zero concentration**. At infinite dilution (c → 0) the electrolyte dissociates completely (α = 1), but at such low concentrations the conductivity is so small that it cannot be measured accurately. Λ°ₘ for weak electrolytes is found using **Kohlrausch's law** (below).

At any concentration c, if α is the degree of dissociation, Λₘ is approximately proportional to the number of ions formed, and at infinite dilution all the electrolyte is ionised. So:

**α = Λₘ / Λ°ₘ**

For a weak acid HA ⇌ H⁺ + A⁻, with initial concentration c:

| | HA | H⁺ | A⁻ |
|---|---|---|---|
| Initial | c | 0 | 0 |
| At equilibrium | c(1 − α) | cα | cα |

**Ka = [H⁺][A⁻]/[HA] = cα²/(1 − α) = c Λₘ² / [Λ°ₘ (Λ°ₘ − Λₘ)]**

### Kohlrausch's law of independent migration of ions

Kohlrausch examined Λ°ₘ values for a number of strong electrolytes and noticed regularities. For example, the difference in Λ°ₘ between the potassium and sodium salts of the same anion is always the same:

Λ°ₘ(KCl) − Λ°ₘ(NaCl) = Λ°ₘ(KBr) − Λ°ₘ(NaBr) = Λ°ₘ(KI) − Λ°ₘ(NaI) ≈ **23.4 S cm² mol⁻¹**

Similarly, the difference between the bromide and chloride of the same cation is constant. This could only be true if each ion contributes a fixed amount to Λ°ₘ, whatever the other ion is. This led to **Kohlrausch's law of independent migration of ions**:

> The limiting molar conductivity of an electrolyte can be represented as the sum of the individual contributions of the anion and the cation of the electrolyte.

If λ°(Na⁺) and λ°(Cl⁻) are the limiting molar conductivities of the sodium and chloride ions:

**Λ°ₘ(NaCl) = λ°(Na⁺) + λ°(Cl⁻)**

In general, if an electrolyte on dissociation gives ν₊ cations and ν₋ anions:

**Λ°ₘ = ν₊ λ°₊ + ν₋ λ°₋**

where λ°₊ and λ°₋ are the limiting molar conductivities of the cation and anion. (Check of the 23.4 value from Table 2.4: λ°(K⁺) − λ°(Na⁺) = 73.5 − 50.1 = 23.4 S cm² mol⁻¹ ✓.)

### Table 2.4: Limiting molar conductivity of some ions in water at 298 K

| Ion | λ° / S cm² mol⁻¹ | Ion | λ° / S cm² mol⁻¹ |
|---|---|---|---|
| H⁺ | 349.6 | OH⁻ | 199.1 |
| Na⁺ | 50.1 | Cl⁻ | 76.3 |
| K⁺ | 73.5 | Br⁻ | 78.1 |
| Ca²⁺ | 119.0 | CH₃COO⁻ | 40.9 |
| Mg²⁺ | 106.0 | SO₄²⁻ | 160.0 |

H⁺ and OH⁻ have unusually high values because they move by a "proton hopping" (relay) mechanism through hydrogen-bonded water, rather than by the ion physically moving all the way.

**Example 2.7** Calculate Λ°ₘ for CaCl₂ and MgSO₄ from the data given in Table 2.4.

**Solution** By Kohlrausch's law:

Λ°ₘ(CaCl₂) = λ°(Ca²⁺) + 2λ°(Cl⁻) = 119.0 + 2 × 76.3 = 119.0 + 152.6 = **271.6 S cm² mol⁻¹**

Λ°ₘ(MgSO₄) = λ°(Mg²⁺) + λ°(SO₄²⁻) = 106.0 + 160.0 = **266 S cm² mol⁻¹**

### Applications of Kohlrausch's law

**1. Finding Λ°ₘ of a weak electrolyte** (which cannot be found by extrapolation) from Λ°ₘ values of strong electrolytes that can be measured.

**Example 2.8** Λ°ₘ for NaCl, HCl and NaAc are 126.4, 425.9 and 91.0 S cm² mol⁻¹ respectively. Calculate Λ° for HAc.

**Solution** (Ac stands for the acetate ion, CH₃COO⁻.)

Λ°ₘ(HAc) = λ°(H⁺) + λ°(Ac⁻)
= [λ°(H⁺) + λ°(Cl⁻)] + [λ°(Na⁺) + λ°(Ac⁻)] − [λ°(Na⁺) + λ°(Cl⁻)]
= Λ°ₘ(HCl) + Λ°ₘ(NaAc) − Λ°ₘ(NaCl)
= 425.9 + 91.0 − 126.4

**Λ°ₘ(HAc) = 390.5 S cm² mol⁻¹**

**2. Finding the degree of dissociation α and the dissociation constant Ka of a weak electrolyte**, using α = Λₘ/Λ°ₘ and Ka = cα²/(1 − α).

**Example 2.9** The conductivity of 0.001028 mol L⁻¹ acetic acid is 4.95 × 10⁻⁵ S cm⁻¹. Calculate its dissociation constant if Λ°ₘ for acetic acid is 390.5 S cm² mol⁻¹.

**Solution** Λₘ = κ × 1000/c = (4.95 × 10⁻⁵ S cm⁻¹ × 1000 cm³ L⁻¹)/(0.001028 mol L⁻¹) = **48.15 S cm² mol⁻¹**

α = Λₘ/Λ°ₘ = 48.15/390.5 = **0.1233**

Ka = cα²/(1 − α) = (0.001028 × 0.1233²)/(1 − 0.1233) = (0.001028 × 0.01520)/0.8767

**Ka = 1.78 × 10⁻⁵ mol L⁻¹**

**Intext Question 2.7** Why does the conductivity of a solution decrease with dilution?

**Answer** Conductivity is the conductance of **unit volume** of the solution (1 cm³ between electrodes 1 cm apart and of 1 cm² area). Current is carried by the ions present in that volume. When a solution is diluted, the **number of ions per unit volume decreases** (for a weak electrolyte, the extra dissociation on dilution does not make up for this). With fewer charge carriers in each cm³, the conductivity falls.

**Intext Question 2.8** Suggest a way to determine the Λ°ₘ value of water.

**Answer** Water is a very weak electrolyte (H₂O ⇌ H⁺ + OH⁻), so its Λ°ₘ cannot be found by extrapolation. Use Kohlrausch's law with the Λ°ₘ values of strong electrolytes HCl, NaOH and NaCl, which can be measured:

Λ°ₘ(H₂O) = λ°(H⁺) + λ°(OH⁻) = Λ°ₘ(HCl) + Λ°ₘ(NaOH) − Λ°ₘ(NaCl)

From Table 2.4: Λ°ₘ(HCl) = 349.6 + 76.3 = 425.9; Λ°ₘ(NaOH) = 50.1 + 199.1 = 249.2; Λ°ₘ(NaCl) = 50.1 + 76.3 = 126.4.

Λ°ₘ(H₂O) = 425.9 + 249.2 − 126.4 = **548.7 S cm² mol⁻¹** (= 349.6 + 199.1).

**Intext Question 2.9** The molar conductivity of 0.025 mol L⁻¹ methanoic acid is 46.1 S cm² mol⁻¹. Calculate its degree of dissociation and dissociation constant. Given λ°(H⁺) = 349.6 S cm² mol⁻¹ and λ°(HCOO⁻) = 54.6 S cm² mol⁻¹.

**Answer** Λ°ₘ(HCOOH) = λ°(H⁺) + λ°(HCOO⁻) = 349.6 + 54.6 = 404.2 S cm² mol⁻¹

α = Λₘ/Λ°ₘ = 46.1/404.2 = **0.114**

Ka = cα²/(1 − α) = (0.025 × 0.1141²)/(1 − 0.1141) = (0.025 × 0.01302)/0.8859

**Ka = 3.67 × 10⁻⁴ mol L⁻¹**

## 2.6 Electrolytic Cells and Electrolysis

In an **electrolytic cell**, an external source of voltage drives a chemical reaction that would not happen on its own. The process is called **electrolysis**.

**A simple electrolytic cell: copper electrodes in CuSO₄ solution.** Two copper strips dip into an aqueous solution of copper sulphate. When a DC voltage is applied:

- At the **cathode** (connected to the negative terminal), Cu²⁺ ions are reduced and copper deposits:
  Cu²⁺(aq) + 2e⁻ → Cu(s)
- At the **anode** (connected to the positive terminal), copper metal is oxidised and goes into solution:
  Cu(s) → Cu²⁺(aq) + 2e⁻

The net result is that copper is transferred from anode to cathode, and the concentration of CuSO₄ stays the same. This is the basis of **electrolytic refining of copper**: an impure copper anode dissolves, and pure copper deposits on the cathode. Many other metals (Na, Mg, Al and so on) are produced on a large scale by electrolysis of their molten salts, and many important chemicals (NaOH, Cl₂ and others) are made by electrolysis of aqueous solutions. **Electroplating**, the coating of one metal with a thin layer of another, is also electrolysis.

### Quantitative aspects: Faraday's laws of electrolysis

**Michael Faraday** (1791–1867) was the first scientist to describe the quantitative aspects of electrolysis. After extensive work on electrolysis of solutions and melts, he stated two laws in 1833–34.

**Faraday's first law of electrolysis:** The amount of chemical reaction that occurs at any electrode during electrolysis by a current is **proportional to the quantity of electricity** passed through the electrolyte (solution or melt).

m ∝ Q, i.e. **m = Z Q = Z I t**

where m is the mass deposited or liberated, Q the charge in coulombs, I the current in amperes and t the time in seconds. Z is the **electrochemical equivalent**: the mass deposited by 1 coulomb of charge.

**Faraday's second law of electrolysis:** The amounts of different substances liberated by the **same quantity of electricity** passing through the electrolytic solution are **proportional to their chemical equivalent weights** (atomic mass of the metal ÷ number of electrons required to reduce its cation).

For cells in series carrying the same charge: m₁/m₂ = E₁/E₂, where E = equivalent weight.

**Charge and moles of electrons.** In Faraday's time there was no constant-current source, so the charge was measured with a coulometer. Today we know:

- **Q = I × t** (coulombs = amperes × seconds)
- Charge on one electron = 1.6021 × 10⁻¹⁹ C
- Charge on one mole of electrons = Nₐ × 1.6021 × 10⁻¹⁹ C = 6.02 × 10²³ mol⁻¹ × 1.6021 × 10⁻¹⁹ C = **96487 C mol⁻¹**

This quantity of electricity is called **one Faraday (1 F)**. For approximate calculations, 1 F ≈ 96500 C mol⁻¹.

**How many faradays for one mole of a substance?** Read it from the electrode reaction:

| Electrode reaction | Electrons per ion | Charge to deposit 1 mol of metal |
|---|---|---|
| Ag⁺(aq) + e⁻ → Ag(s) | 1 | 1 F |
| Mg²⁺(l) + 2e⁻ → Mg(s) | 2 | 2 F |
| Al³⁺(l) + 3e⁻ → Al(s) | 3 | 3 F |

So the general relation is: **moles of substance = Q/(nF)**, and **mass = (Q/nF) × molar mass = (I t × M)/(n F)**.

**Example 2.10** A solution of CuSO₄ is electrolysed for 10 minutes with a current of 1.5 amperes. What is the mass of copper deposited at the cathode?

**Solution** t = 10 min = 600 s, I = 1.5 A.

Q = I × t = 1.5 A × 600 s = **900 C**

Cathode reaction: Cu²⁺(aq) + 2e⁻ → Cu(s). So 2F (2 × 96487 C) deposit 1 mol (63.5 g) of copper.

Mass of Cu = (63.5 g mol⁻¹ × 900 C)/(2 × 96487 C mol⁻¹) = 57150/192974

**Mass of copper deposited = 0.296 g** (about 0.2962 g)

### 2.6.1 Products of Electrolysis

What forms at each electrode depends on:

1. **the nature of the material being electrolysed** (molten or in solution, and which ions are present);
2. **the type of electrodes**: an **inert electrode** (platinum, gold) does not take part in the reaction and acts only as a source or sink of electrons; a **reactive electrode** takes part (for example, a copper anode dissolves, as in copper refining);
3. **the different oxidising and reducing species present** in the cell and their **standard electrode potentials**;
4. some electrochemical processes, though feasible, are so **slow kinetically** that at lower voltages they do not seem to occur at all. An extra potential, the **overpotential**, must then be applied, which makes such a process more difficult to occur.

**Molten NaCl.** Only Na⁺ and Cl⁻ ions are present.

- Cathode: Na⁺ + e⁻ → Na(l)
- Anode: Cl⁻ → ½Cl₂(g) + e⁻

**Products: sodium metal at the cathode, chlorine gas at the anode.** (This is how sodium is made industrially.)

**Aqueous NaCl (brine).** Now water can also be oxidised or reduced, so there are competing reactions at each electrode.

*At the cathode*, either Na⁺ or water (H⁺) can be reduced:

- Na⁺(aq) + e⁻ → Na(s), E° = −2.71 V
- H⁺(aq) + e⁻ → ½H₂(g), E° = 0.00 V

The reaction with the **higher E°** is preferred, so **H₂ is liberated**. The H⁺ ions come from the dissociation of water (H₂O(l) → H⁺(aq) + OH⁻(aq)), so the net cathode reaction is

H₂O(l) + e⁻ → ½H₂(g) + OH⁻(aq)

*At the anode*, either Cl⁻ or water can be oxidised:

- Cl⁻(aq) → ½Cl₂(g) + e⁻, for which E°(Cl₂/Cl⁻) = 1.36 V
- 2H₂O(l) → O₂(g) + 4H⁺(aq) + 4e⁻, for which E°(O₂/H₂O) = 1.23 V

The reaction with the **lower E°** (more easily oxidised species) should be preferred, so water ought to be oxidised. But oxygen evolution has a large **overpotential** (it is kinetically slow), so in practice **Cl₂ is liberated**.

*Net reaction:*

**NaCl(aq) + H₂O(l) → Na⁺(aq) + OH⁻(aq) + ½H₂(g) + ½Cl₂(g)**

**Products: H₂ at the cathode, Cl₂ at the anode, and NaOH in solution.** (This is the industrial basis of making caustic soda and chlorine from brine.)

**Electrolysis of sulphuric acid** (with inert electrodes). At the anode, two oxidations compete:

- 2H₂O(l) → O₂(g) + 4H⁺(aq) + 4e⁻, E° = +1.23 V
- 2SO₄²⁻(aq) → S₂O₈²⁻(aq) + 2e⁻, E° = +1.96 V

For **dilute** sulphuric acid, reaction (1) is preferred and **O₂** is liberated at the anode. At **higher concentrations** of H₂SO₄, reaction (2), giving the peroxodisulphate ion S₂O₈²⁻, is preferred. At the cathode, H⁺ is reduced to H₂.

**Rule of thumb for aqueous electrolysis:**

| Electrode | Competing species | Usually wins |
|---|---|---|
| Cathode | Metal ion (Mⁿ⁺) vs water/H⁺ | The one with the higher E° (Cu²⁺, Ag⁺ deposit; Na⁺, K⁺, Mg²⁺, Al³⁺ do not, so H₂ forms) |
| Anode (inert) | Anion vs water | Lower E° is easier to oxidise, but overpotential changes the result: Cl⁻ gives Cl₂ from concentrated chloride solutions; SO₄²⁻ and NO₃⁻ are not oxidised in dilute solution, so O₂ forms |
| Anode (reactive, e.g. Cu, Ag) | The anode metal itself | The metal dissolves |

**Intext Question 2.10** If a current of 0.5 ampere flows through a metallic wire for 2 hours, then how many electrons would flow through the wire?

**Answer** Q = I × t = 0.5 A × (2 × 60 × 60 s) = 0.5 × 7200 = **3600 C**

Charge on one electron = 1.602 × 10⁻¹⁹ C, so

Number of electrons = 3600/(1.602 × 10⁻¹⁹) = **2.25 × 10²²**

(Equivalently: 96487 C is carried by 6.022 × 10²³ electrons, so 3600 C is carried by 6.022 × 10²³ × 3600/96487 = 2.25 × 10²² electrons.)

**Intext Question 2.11** Suggest a list of metals that are extracted electrolytically.

**Answer** Highly reactive metals with very negative reduction potentials, which cannot be obtained by chemical reduction with carbon, are extracted by electrolysis of their **molten** compounds: **sodium, potassium, lithium, magnesium, calcium and aluminium** (in general, the alkali metals, the alkaline earth metals and aluminium). For example, Na from molten NaCl and Al from Al₂O₃ dissolved in molten cryolite.

**Intext Question 2.12** Consider the reaction: Cr₂O₇²⁻ + 14H⁺ + 6e⁻ → 2Cr³⁺ + 7H₂O. What is the quantity of electricity in coulombs needed to reduce 1 mol of Cr₂O₇²⁻?

**Answer** One mole of Cr₂O₇²⁻ needs 6 mol of electrons (each Cr goes from +6 to +3, and there are two Cr atoms).

Q = 6 F = 6 × 96487 C = **578922 C** (≈ 5.79 × 10⁵ C)

## 2.7 Batteries

Any battery (strictly, a battery is two or more cells joined in series, but the word is also used for a single cell) is basically a galvanic cell in which the chemical energy of a redox reaction is converted into electrical energy. For practical use, a battery should be **reasonably light and compact**, and its **voltage should not vary appreciably during use**.

There are mainly two types of batteries: **primary** and **secondary**.

### 2.7.1 Primary Batteries

In a **primary battery**, the reaction occurs only once. After use over a period of time, the battery becomes dead and **cannot be reused (recharged)** again.

**The dry cell (Leclanché cell)** is the most familiar example, used in torches, transistor radios and clocks.

*Construction:*

- **Anode:** the **zinc container** itself.
- **Cathode:** a **carbon (graphite) rod** placed in the centre, surrounded by **powdered manganese dioxide and carbon**.
- **Electrolyte:** a moist **paste of ammonium chloride (NH₄Cl) and zinc chloride (ZnCl₂)** fills the space between the electrodes. (It is not truly dry; the paste is moist.)

*Electrode reactions:*

- Anode: **Zn(s) → Zn²⁺ + 2e⁻**
- Cathode: **MnO₂ + NH₄⁺ + e⁻ → MnO(OH) + NH₃**

In the cathode reaction, manganese is **reduced from the +4 oxidation state to the +3 state**. The **ammonia** produced does not escape as gas; it forms a complex with Zn²⁺ to give **[Zn(NH₃)₄]²⁺**.

The cell has a potential of nearly **1.5 V**. It has a short shelf-life, because the acidic NH₄Cl slowly corrodes the zinc container even when the cell is not in use.

**The mercury cell** is suitable for low-current devices such as **hearing aids and watches**.

*Construction:*

- **Anode:** **zinc–mercury amalgam**.
- **Cathode:** a **paste of HgO (mercury(II) oxide) and carbon**.
- **Electrolyte:** a **paste of KOH and ZnO**.

*Electrode reactions:*

- Anode: **Zn(Hg) + 2OH⁻ → ZnO(s) + H₂O + 2e⁻**
- Cathode: **HgO + H₂O + 2e⁻ → Hg(l) + 2OH⁻**
- Overall: **Zn(Hg) + HgO(s) → ZnO(s) + Hg(l)**

The cell potential is about **1.35 V** and **remains constant during its life**. The reason: the overall reaction **does not involve any ion in solution** whose concentration changes during the cell's life. Only solids and a liquid (Zn, HgO, ZnO, Hg) appear in the overall equation, so by the Nernst equation E stays equal to E°. (OH⁻ is produced at the cathode and consumed at the anode in equal amounts.)

### 2.7.2 Secondary Batteries

A **secondary cell**, after use, **can be recharged** by passing current through it in the **opposite direction**, so that it can be used again. A good secondary cell can undergo a large number of discharging and charging cycles.

**The lead storage battery** is the most important secondary cell. It is commonly used in **automobiles and inverters**.

*Construction:*

- **Anode:** **lead (Pb)**.
- **Cathode:** a **grid of lead packed with lead dioxide (PbO₂)**.
- **Electrolyte:** a **38% solution of sulphuric acid**.

*Reactions while the battery is in use (discharging):*

- Anode: **Pb(s) + SO₄²⁻(aq) → PbSO₄(s) + 2e⁻**
- Cathode: **PbO₂(s) + SO₄²⁻(aq) + 4H⁺(aq) + 2e⁻ → PbSO₄(s) + 2H₂O(l)**
- Overall: **Pb(s) + PbO₂(s) + 2H₂SO₄(aq) → 2PbSO₄(s) + 2H₂O(l)**

Oxidation states: at the anode Pb goes from 0 to +2; at the cathode Pb goes from +4 to +2. Both electrodes become coated with PbSO₄ and sulphuric acid is used up, so the **density of the acid falls** as the battery discharges. (Checking the acid's density with a hydrometer tells how far the battery is charged.)

*Recharging:* passing current in the reverse direction converts PbSO₄ on the anode back into Pb and on the cathode back into PbO₂, and regenerates H₂SO₄:

**2PbSO₄(s) + 2H₂O(l) → Pb(s) + PbO₂(s) + 2H₂SO₄(aq)**

During charging, the cell works as an electrolytic cell.

**The nickel–cadmium cell** is another important secondary cell. It has a **longer life than the lead storage cell** but is **more expensive to manufacture**. The overall reaction during discharge is:

**Cd(s) + 2Ni(OH)₃(s) → CdO(s) + 2Ni(OH)₂(s) + H₂O(l)**

Cadmium is the anode (oxidised from 0 to +2) and nickel(III) hydroxide is reduced to nickel(II) hydroxide at the cathode.

| Cell | Anode | Cathode | Electrolyte | Voltage | Type |
|---|---|---|---|---|---|
| Dry (Leclanché) cell | Zn container | Graphite rod in MnO₂ + C | Moist NH₄Cl + ZnCl₂ paste | ≈ 1.5 V | Primary |
| Mercury cell | Zn–Hg amalgam | HgO + C paste | KOH + ZnO paste | ≈ 1.35 V (constant) | Primary |
| Lead storage battery | Pb | PbO₂ on Pb grid | 38% H₂SO₄ | ≈ 2 V per cell (12 V for six cells) | Secondary |
| Nickel–cadmium cell | Cd | Ni(OH)₃ | Alkaline (KOH) | ≈ 1.2 V | Secondary |

(The voltages of the lead and Ni–Cd cells are standard values added for comparison.)

## 2.8 Fuel Cells

Production of electricity by thermal plants is not very efficient and is a major source of pollution. In a thermal plant, the chemical energy (heat of combustion) of fossil fuels such as coal, gas or oil is first used to turn water into high-pressure steam, which then runs a turbine to produce electricity. Each conversion step wastes energy.

A galvanic cell converts chemical energy **directly** into electrical energy and is highly efficient. It is possible to make cells in which reactants are **fed continuously** to the electrodes and products are **removed continuously** from the electrolyte compartment. Galvanic cells designed to convert the energy of combustion of fuels such as **hydrogen, methane, methanol** and so on directly into electrical energy are called **fuel cells**.

**The hydrogen–oxygen fuel cell** is one of the most successful. It was used to supply electrical power in the **Apollo space programme**, and the water produced was used for drinking by the astronauts.

![Hydrogen–oxygen fuel cell: H₂ is fed to the porous carbon anode and O₂ to the porous carbon cathode, both containing a Pt or Pd catalyst, with concentrated aqueous NaOH or KOH between them. Electrons flow from the anode to the cathode through the external load, and OH⁻ ions move through the electrolyte from cathode to anode.](diagrams/c12-chemistry/ch02-h2-o2-fuel-cell.svg)

*Construction:* hydrogen and oxygen are **bubbled through porous carbon electrodes** into a **concentrated aqueous sodium hydroxide** solution. **Catalysts** such as finely divided **platinum or palladium** are incorporated into the electrodes to increase the rate of the electrode reactions.

*Electrode reactions:*

- Cathode: **O₂(g) + 2H₂O(l) + 4e⁻ → 4OH⁻(aq)**
- Anode: **2H₂(g) + 4OH⁻(aq) → 4H₂O(l) + 4e⁻**
- Overall: **2H₂(g) + O₂(g) → 2H₂O(l)**

The cell **runs continuously as long as the reactants are supplied**.

**Advantages of fuel cells:**

- **High efficiency:** about **70%**, compared with about **40%** for thermal power plants.
- **Pollution free:** the only product of the H₂–O₂ cell is water.
- They run continuously as long as fuel is supplied, unlike a battery, which must be replaced or recharged.

Fuel cells for automobiles and other uses are being developed on an experimental basis. Their main drawbacks today are the high cost of the catalysts (Pt, Pd) and the difficulty of producing, storing and transporting hydrogen.

**Box (reading): the hydrogen economy.** At present, most of our energy comes from fossil fuels, which are limited and pollute the air. Hydrogen burns to give only water, so it is an ideal clean fuel. The idea of a "hydrogen economy" is to produce hydrogen (ideally by electrolysis of water using solar or other renewable electricity), transport and store it, and use it in fuel cells or engines to provide energy. Electrochemistry is therefore central to this plan.

**Intext Question 2.13** Write the chemistry of recharging the lead storage battery, highlighting all the materials that are involved during recharging.

**Answer** A lead storage battery has a lead anode, a lead grid packed with PbO₂ as the cathode, and 38% H₂SO₄ as electrolyte. On discharge, both electrodes become coated with **PbSO₄** and H₂SO₄ is used up. To recharge, an external DC source is connected so that current flows in the **reverse** direction; the cell then works as an electrolytic cell, and the discharge reactions are reversed:

- At the electrode that was the anode (now the cathode, negative plate): **PbSO₄(s) + 2e⁻ → Pb(s) + SO₄²⁻(aq)**
- At the electrode that was the cathode (now the anode, positive plate): **PbSO₄(s) + 2H₂O(l) → PbO₂(s) + SO₄²⁻(aq) + 4H⁺(aq) + 2e⁻**
- Overall: **2PbSO₄(s) + 2H₂O(l) → Pb(s) + PbO₂(s) + 2H₂SO₄(aq)**

Materials involved: **lead sulphate** (converted back), **water** (consumed), **lead** and **lead dioxide** (regenerated), and **sulphuric acid** (regenerated, so the acid's density rises back to its original value).

**Intext Question 2.14** Suggest two materials other than hydrogen that can be used as fuels in fuel cells.

**Answer** **Methane (CH₄)** and **methanol (CH₃OH)**. (Ethanol and natural gas, which is mainly methane, are also used.) For example, in a methanol fuel cell, the overall reaction is 2CH₃OH + 3O₂ → 2CO₂ + 4H₂O.

## 2.9 Corrosion

**Corrosion** is the slow destruction of a metal surface by the action of its surroundings, in which the metal is coated with oxides or other salts. Familiar examples:

- **rusting of iron** (a reddish-brown coating),
- **tarnishing of silver** (a black coating of silver sulphide),
- the **green coating on copper and bronze** (basic copper carbonate).

Corrosion causes enormous damage to buildings, bridges, ships and all objects made of metals, especially iron. Every year we lose crores of rupees because of it.

In corrosion, a **metal is oxidised by the loss of electrons to oxygen**, forming oxides. Corrosion of iron (rusting) occurs in the presence of **water and air**. The chemistry of corrosion is quite complex, but it may be considered essentially as an **electrochemical phenomenon**.

### Mechanism of rusting

![Rusting of iron. Under a water drop, a spot on the iron acts as the anode where Fe is oxidised to Fe²⁺. Electrons released travel through the metal to another spot, which acts as the cathode, where O₂ is reduced in the presence of H⁺. Fe²⁺ moves through the water and is oxidised by air to hydrated ferric oxide, rust.](diagrams/c12-chemistry/ch02-rusting-mechanism.svg)

At a particular spot on an object made of iron, **oxidation** takes place and that spot behaves as the **anode**:

Anode: **2Fe(s) → 2Fe²⁺ + 4e⁻**, E°(Fe²⁺/Fe) = −0.44 V

The electrons released at the anode move **through the metal** and go to another spot on the metal, where oxygen is reduced in the presence of H⁺. This spot behaves as the **cathode**:

Cathode: **O₂(g) + 4H⁺(aq) + 4e⁻ → 2H₂O(l)**, E°(H⁺/O₂/H₂O) = +1.23 V

The H⁺ ions are believed to come from **carbonic acid (H₂CO₃)**, formed when **carbon dioxide** from the air dissolves in water (H₂O + CO₂ ⇌ H₂CO₃ ⇌ H⁺ + HCO₃⁻). Hydrogen ions from other acidic oxides dissolved from the atmosphere (SO₂, NO₂) also contribute.

Overall reaction:

**2Fe(s) + O₂(g) + 4H⁺(aq) → 2Fe²⁺(aq) + 2H₂O(l)**

E°cell = 1.23 V − (−0.44 V) = **1.67 V**, so the process is spontaneous.

The **ferrous ions** formed are further oxidised by atmospheric oxygen to **ferric ions**, which come out as rust in the form of **hydrated ferric oxide (Fe₂O₃·xH₂O)**, with the production of more hydrogen ions:

2Fe²⁺(aq) + 2H₂O(l) + ½O₂(g) → Fe₂O₃(s) + 4H⁺(aq)

and Fe₂O₃ + xH₂O → Fe₂O₃·xH₂O (rust)

Why water and air are both needed: water acts as the electrolyte (connecting anode and cathode spots and dissolving CO₂ to give H⁺), and oxygen is the oxidising agent at the cathode. **Salt water** (near the sea) or acidic rain makes rusting faster, because the extra ions increase the conductivity of the water film.

### Prevention of corrosion

Prevention of corrosion is of prime importance. It saves money and also prevents accidents such as a bridge collapse or the failure of a key component due to corrosion.

1. **Barrier protection:** prevent the surface of the metal from coming in contact with the atmosphere. This is done by covering the surface with **paint**, or with some **chemicals (e.g. bisphenol)**, or with grease or oil.
2. **Covering with other metals:** coat the surface with a metal such as **tin (Sn)** or **zinc (Zn)**. Coating iron with zinc is called **galvanisation**. Zinc protects iron even if the coating is scratched, because zinc (E° = −0.76 V) is more easily oxidised than iron (−0.44 V), so zinc corrodes in preference. Tin (E° = −0.14 V) protects only as long as its coating is unbroken; once scratched, iron (more reactive than tin) corrodes even faster.
3. **Sacrificial electrode (cathodic protection):** connect the iron object to a block of a more reactive metal such as **magnesium or zinc**. This metal is **oxidised preferentially** (it "sacrifices" itself) and gives electrons to the iron, so the iron behaves as a cathode and is saved. Used for underground pipelines, ship hulls and water tanks. The sacrificial block is replaced from time to time.

**Intext Question 2.15** Explain how rusting of iron is envisaged as setting up of an electrochemical cell.

**Answer** A film of water containing dissolved CO₂ (which gives H⁺ through H₂CO₃) and O₂ on an iron surface acts as the electrolyte of a tiny galvanic cell.

- At one spot, iron is oxidised, and this spot acts as the **anode**: 2Fe(s) → 2Fe²⁺(aq) + 4e⁻ (E° = −0.44 V).
- The electrons travel **through the metal** (the external circuit of the cell) to another spot, which acts as the **cathode**, where oxygen is reduced: O₂(g) + 4H⁺(aq) + 4e⁻ → 2H₂O(l) (E° = +1.23 V).
- Overall: 2Fe(s) + O₂(g) + 4H⁺(aq) → 2Fe²⁺(aq) + 2H₂O(l), E°cell = 1.67 V (spontaneous).
- The Fe²⁺ ions move through the water film and are oxidised by air to Fe³⁺, which deposits as rust: 2Fe²⁺ + 2H₂O + ½O₂ → Fe₂O₃ + 4H⁺, then Fe₂O₃·xH₂O.

Since we have an anode, a cathode, an electrolyte and an electron path, rusting is a set of many such small electrochemical cells working on the iron surface.

## Summary

1. **Electrochemistry** deals with converting the chemical energy of spontaneous reactions into electrical energy (galvanic cells) and using electrical energy to drive non-spontaneous reactions (electrolytic cells).
2. In a **galvanic cell**, oxidation occurs at the **anode (negative)** and reduction at the **cathode (positive)**; a **salt bridge** completes the circuit. The **Daniell cell** (Zn | Zn²⁺ || Cu²⁺ | Cu) gives **1.1 V** at unit concentrations. If an opposing external voltage exceeds 1.1 V, the cell becomes an electrolytic cell and the reaction reverses.
3. The **electrode potential** is the potential difference between an electrode and its electrolyte; at unit concentrations (1 M, 1 bar) it is the **standard electrode potential E°**, written as a **reduction potential**.
4. A single electrode potential cannot be measured; it is measured against the **standard hydrogen electrode**, Pt(s) | H₂(g, 1 bar) | H⁺(aq, 1 M), whose E° is taken as **zero at all temperatures**.
5. Cell notation: anode on the left, cathode on the right, | for a phase boundary, || for the salt bridge. **E_cell = E_right − E_left = E_cathode − E_anode**.
6. Higher E° means a stronger oxidising agent (F₂, +2.87 V); lower E° means a stronger reducing agent (Li, −3.05 V).
7. **Nernst equation:** E(Mⁿ⁺/M) = E° − (RT/nF) ln(1/[Mⁿ⁺]); for a cell, **E_cell = E°cell − (0.059/n) log Q** at 298 K.
8. At equilibrium E_cell = 0, giving **E°cell = (2.303RT/nF) log Kc**, i.e. **log Kc = nE°cell/0.059** at 298 K.
9. **ΔrG = −nF E_cell** and **ΔrG° = −nF E°cell = −RT ln K**. Positive E_cell means negative ΔrG and a spontaneous reaction. E_cell is intensive; ΔrG is extensive.
10. **Resistance** R = ρl/A; **conductance** G = 1/R (siemens); **conductivity** κ = 1/ρ (S m⁻¹ or S cm⁻¹). Electronic conductance falls with temperature; ionic conductance rises with temperature.
11. Conductivity is measured with a **conductivity cell** in an AC Wheatstone bridge. **Cell constant G\* = l/A = Rκ**, found using standard KCl.
12. **Molar conductivity Λₘ = κ/c**; in practical units Λₘ (S cm² mol⁻¹) = κ (S cm⁻¹) × 1000/M. 1 S m² mol⁻¹ = 10⁴ S cm² mol⁻¹.
13. On dilution, **κ decreases** (fewer ions per unit volume) but **Λₘ increases** (Λₘ = κV, and V grows faster).
14. For **strong electrolytes**, **Λₘ = Λ°ₘ − A c^½** (Debye–Hückel–Onsager); Λ°ₘ is found by extrapolating the straight-line plot. A depends on the charge type (1-1, 2-1, 2-2).
15. For **weak electrolytes**, Λₘ rises steeply at low concentration because α increases; Λ°ₘ cannot be found by extrapolation. **α = Λₘ/Λ°ₘ** and **Ka = cα²/(1 − α)**.
16. **Kohlrausch's law:** Λ°ₘ = ν₊λ°₊ + ν₋λ°₋. It gives Λ°ₘ of weak electrolytes, e.g. Λ°(HAc) = Λ°(HCl) + Λ°(NaAc) − Λ°(NaCl) = 390.5 S cm² mol⁻¹.
17. **Faraday's first law:** m = ZIt. **Second law:** for the same charge, masses ∝ equivalent weights. **1 F = 96487 C mol⁻¹** = charge on 1 mol of electrons. Mass deposited = ItM/(nF).
18. **Products of electrolysis** depend on the state of the electrolyte, the electrodes, the E° values of competing species and **overpotential**. Molten NaCl gives Na and Cl₂; aqueous NaCl gives H₂, Cl₂ and NaOH; dilute H₂SO₄ gives H₂ and O₂.
19. **Primary cells** (dry cell, 1.5 V; mercury cell, 1.35 V constant) cannot be recharged; **secondary cells** (lead storage battery, Ni–Cd cell) can.
20. **Fuel cells** convert the energy of combustion of fuels such as H₂, CH₄ and CH₃OH directly into electricity, with about 70% efficiency and no pollution (H₂–O₂ cell gives only water).
21. **Corrosion** is an electrochemical process: Fe is oxidised at anodic spots, O₂ is reduced at cathodic spots (E°cell = 1.67 V), and Fe²⁺ is further oxidised to rust, Fe₂O₃·xH₂O. It is prevented by barrier coatings, coating with Zn or Sn (galvanisation), and sacrificial electrodes (Mg, Zn).

## Key formulas

| Quantity | Formula | Notes |
|---|---|---|
| Cell emf | E°cell = E°cathode − E°anode = E°right − E°left | reduction potentials only |
| Nernst (electrode) | E = E° − (RT/nF) ln(1/[Mⁿ⁺]) | Mⁿ⁺ + ne⁻ → M |
| Nernst (cell) | E_cell = E°cell − (RT/nF) ln Q = E°cell − (0.059/n) log Q | at 298 K |
| Hydrogen electrode | E = −0.059 pH | p(H₂) = 1 bar |
| Equilibrium constant | E°cell = (2.303RT/nF) log Kc; log Kc = nE°cell/0.059 | at 298 K |
| Gibbs energy | ΔrG = −nFE_cell; ΔrG° = −nFE°cell = −2.303RT log K | 1 C × 1 V = 1 J |
| Resistance | R = ρl/A | ρ in Ω m or Ω cm |
| Conductance | G = 1/R = κA/l | siemens, S = Ω⁻¹ |
| Conductivity | κ = 1/ρ = G\*/R | S m⁻¹; 1 S cm⁻¹ = 100 S m⁻¹ |
| Cell constant | G\* = l/A = Rκ | m⁻¹ or cm⁻¹ |
| Wheatstone bridge balance | R₂ = R₁R₄/R₃ | AC source, headphone detector |
| Molar conductivity | Λₘ = κ/c; Λₘ = κ × 1000/M (S cm² mol⁻¹) | 1 S m² mol⁻¹ = 10⁴ S cm² mol⁻¹ |
| Debye–Hückel–Onsager | Λₘ = Λ°ₘ − A c^½ | strong electrolytes |
| Kohlrausch's law | Λ°ₘ = ν₊λ°₊ + ν₋λ°₋ | infinite dilution |
| Degree of dissociation | α = Λₘ/Λ°ₘ | weak electrolytes |
| Dissociation constant | Ka = cα²/(1 − α) = cΛₘ²/[Λ°ₘ(Λ°ₘ − Λₘ)] | weak electrolytes |
| Charge | Q = It | coulombs |
| Faraday's first law | m = ZQ = ZIt | Z = electrochemical equivalent |
| Mass deposited | m = ItM/(nF) | n = electrons per ion |
| Faraday's second law | m₁/m₂ = E₁/E₂ (same Q) | E = M/n |
| Faraday constant | 1 F = 96487 C mol⁻¹ ≈ 96500 C mol⁻¹ | = Nₐ × e |

## Common mistakes

- **Using oxidation potentials in E°cell = E°cathode − E°anode.** Both values in this formula are **reduction potentials** from the table. Do not change the sign of the anode value first and then subtract again.
- **Multiplying E° by the stoichiometric coefficient.** E° is intensive. When a half-reaction is doubled (2Ag⁺ + 2e⁻ → 2Ag), E° stays +0.80 V. Only ΔG and n change.
- **Writing Q upside down in the Nernst equation.** Q = [products]/[reactants] for the cell reaction as written, with solids and liquids omitted. For Daniell, Q = [Zn²⁺]/[Cu²⁺], not the reverse.
- **Forgetting n.** In 0.059/n, n is the number of electrons in the balanced overall reaction (2 for Daniell, 6 for 2Cr + 3Cd²⁺).
- **Confusing the signs of the electrodes.** In a galvanic cell, the anode is negative; in an electrolytic cell, the anode is positive. Oxidation is always at the anode in both.
- **Unit slips in Λₘ.** Use Λₘ = κ × 1000/M only when κ is in S cm⁻¹; the answer is in S cm² mol⁻¹. If κ is in S m⁻¹, convert c to mol m⁻³ (multiply molarity by 1000) and the answer is in S m² mol⁻¹.
- **Saying conductivity increases on dilution.** **Conductivity decreases**; **molar conductivity increases**.
- **Trying to extrapolate a weak electrolyte's plot to get Λ°ₘ.** It does not work; use Kohlrausch's law.
- **Forgetting the factor 2 for ions like Cl⁻ in CaCl₂** when using Kohlrausch's law: Λ°(CaCl₂) = λ°(Ca²⁺) + 2λ°(Cl⁻).
- **Using minutes or hours in Q = It.** Time must be in **seconds** to get coulombs.
- **Predicting Na at the cathode or O₂ at the anode for aqueous NaCl.** Water is reduced at the cathode (H₂), and overpotential makes Cl₂, not O₂, the anode product.
- **Thinking the mercury cell voltage falls as it is used.** No ion appears in its overall reaction, so its voltage stays constant at about 1.35 V.
- **Calling tin plating "sacrificial protection".** Tin is less reactive than iron; only zinc or magnesium protect iron sacrificially.

## NCERT exercise solutions

**2.1** Arrange the following metals in the order in which they displace each other from the solution of their salts: Al, Cu, Fe, Mg and Zn.

A metal with a lower (more negative) standard reduction potential is a stronger reducing agent and displaces metals with higher E° from their salt solutions. From Table 2.1:

Mg (−2.36 V) < Al (−1.66 V) < Zn (−0.76 V) < Fe (−0.44 V) < Cu (+0.34 V)

Order of displacing ability: **Mg > Al > Zn > Fe > Cu**. Magnesium can displace all the others; copper cannot displace any of them.

**2.2** Given the standard electrode potentials, K⁺/K = −2.93 V, Ag⁺/Ag = 0.80 V, Hg²⁺/Hg = 0.79 V, Mg²⁺/Mg = −2.37 V, Cr³⁺/Cr = −0.74 V. Arrange these metals in their increasing order of reducing power.

The lower the reduction potential, the stronger the reducing agent (the more easily the metal loses electrons). Arranging from highest E° (weakest reducing agent) to lowest E° (strongest):

Ag (0.80) > Hg (0.79) > Cr (−0.74) > Mg (−2.37) > K (−2.93)

Increasing order of reducing power: **Ag < Hg < Cr < Mg < K**

**2.3** Depict the galvanic cell in which the reaction Zn(s) + 2Ag⁺(aq) → Zn²⁺(aq) + 2Ag(s) takes place. Further show: (i) which of the electrodes is negatively charged? (ii) the carriers of the current in the cell; (iii) individual reaction at each electrode.

Cell: **Zn(s) | Zn²⁺(aq) || Ag⁺(aq) | Ag(s)**

(A zinc rod dips into ZnSO₄ solution, a silver rod into AgNO₃ solution, the two solutions are joined by a salt bridge, and the rods by a wire through a voltmeter.)

(i) The **zinc electrode (anode)** is negatively charged, because zinc is oxidised there and releases electrons into the rod.

(ii) In the external circuit, current is carried by **electrons**, which flow from the zinc electrode to the silver electrode (conventional current flows from silver to zinc). Inside the cell, current is carried by **ions**: Zn²⁺, Ag⁺ and the anions in the two solutions, and the ions of the salt bridge (e.g. K⁺ and NO₃⁻), which move to keep the solutions neutral.

(iii) Anode (oxidation): **Zn(s) → Zn²⁺(aq) + 2e⁻**
Cathode (reduction): **Ag⁺(aq) + e⁻ → Ag(s)** (written ×2: 2Ag⁺ + 2e⁻ → 2Ag)

E°cell = 0.80 − (−0.76) = 1.56 V.

**2.4** Calculate the standard cell potentials of galvanic cells in which the following reactions take place:
(i) 2Cr(s) + 3Cd²⁺(aq) → 2Cr³⁺(aq) + 3Cd
(ii) Fe²⁺(aq) + Ag⁺(aq) → Fe³⁺(aq) + Ag(s)
Calculate the ΔrG° and equilibrium constant of the reactions.

**(i)** Cr is oxidised (anode); Cd²⁺ is reduced (cathode). E°(Cr³⁺/Cr) = −0.74 V, E°(Cd²⁺/Cd) = −0.40 V. Electrons transferred: 2Cr → 2Cr³⁺ + 6e⁻, so n = 6.

E°cell = E°cathode − E°anode = −0.40 − (−0.74) = **+0.34 V**

ΔrG° = −nFE°cell = −6 × 96487 × 0.34 = −196833 J mol⁻¹ = **−196.8 kJ mol⁻¹**

log K = nE°cell/0.059 = (6 × 0.34)/0.059 = 34.58

**K = antilog 34.58 = 3.8 × 10³⁴**

**(ii)** Fe²⁺ is oxidised (anode, Fe³⁺/Fe²⁺ couple, E° = 0.77 V); Ag⁺ is reduced (cathode, E° = 0.80 V). n = 1.

E°cell = 0.80 − 0.77 = **+0.03 V**

ΔrG° = −1 × 96487 × 0.03 = −2894.6 J mol⁻¹ = **−2.89 kJ mol⁻¹**

log K = (1 × 0.03)/0.059 = 0.508

**K = antilog 0.508 = 3.22**

(A small E° gives a K close to 1: the reaction does not go far.)

**2.5** Write the Nernst equation and emf of the following cells at 298 K:
(i) Mg(s) | Mg²⁺(0.001 M) || Cu²⁺(0.0001 M) | Cu(s)
(ii) Fe(s) | Fe²⁺(0.001 M) || H⁺(1 M) | H₂(g)(1 bar) | Pt(s)
(iii) Sn(s) | Sn²⁺(0.050 M) || H⁺(0.020 M) | H₂(g)(1 bar) | Pt(s)
(iv) Pt(s) | Br⁻(0.010 M) | Br₂(l) || H⁺(0.030 M) | H₂(g)(1 bar) | Pt(s)

**(i)** Reaction: Mg(s) + Cu²⁺(aq) → Mg²⁺(aq) + Cu(s), n = 2.
E°cell = E°(Cu²⁺/Cu) − E°(Mg²⁺/Mg) = 0.34 − (−2.36) = 2.70 V

Nernst: **E_cell = E°cell − (0.059/2) log ([Mg²⁺]/[Cu²⁺])**
= 2.70 − 0.0295 log (0.001/0.0001) = 2.70 − 0.0295 log 10 = 2.70 − 0.0295

**E_cell = 2.67 V** (If E°(Mg²⁺/Mg) is taken as −2.37 V, as in Exercise 2.2, E°cell = 2.71 V and E_cell = 2.68 V.)

**(ii)** Reaction: Fe(s) + 2H⁺(aq) → Fe²⁺(aq) + H₂(g), n = 2.
E°cell = 0 − (−0.44) = 0.44 V

Nernst: **E_cell = E°cell − (0.059/2) log ([Fe²⁺] p(H₂)/[H⁺]²)**
= 0.44 − 0.0295 log (0.001 × 1/1²) = 0.44 − 0.0295 × (−3) = 0.44 + 0.0885

**E_cell = 0.53 V** (0.5285 V)

**(iii)** Reaction: Sn(s) + 2H⁺(aq) → Sn²⁺(aq) + H₂(g), n = 2.
E°cell = 0 − (−0.14) = 0.14 V

Nernst: **E_cell = E°cell − (0.059/2) log ([Sn²⁺] p(H₂)/[H⁺]²)**
= 0.14 − 0.0295 log (0.050/(0.020)²) = 0.14 − 0.0295 log 125 = 0.14 − 0.0295 × 2.097 = 0.14 − 0.062

**E_cell = 0.078 V**

**(iv)** Left electrode (anode): 2Br⁻ → Br₂(l) + 2e⁻; right electrode (cathode): 2H⁺ + 2e⁻ → H₂(g).
Reaction: 2Br⁻(aq) + 2H⁺(aq) → Br₂(l) + H₂(g), n = 2.
E°cell = E°(H⁺/H₂) − E°(Br₂/Br⁻) = 0 − 1.09 = −1.09 V

Nernst: **E_cell = E°cell − (0.059/2) log (1/([Br⁻]²[H⁺]²))**
= −1.09 − 0.0295 log [1/((0.010)² × (0.030)²)]
= −1.09 − 0.0295 log [1/(1.0 × 10⁻⁴ × 9.0 × 10⁻⁴)]
= −1.09 − 0.0295 log (1.11 × 10⁷) = −1.09 − 0.0295 × 7.046 = −1.09 − 0.208

**E_cell = −1.298 V ≈ −1.30 V**

The negative emf means the cell reaction as written is **not spontaneous**. In practice the reverse reaction takes place: the electrode written on the right acts as the anode (H₂ is oxidised) and bromine is reduced, with emf +1.30 V.

**2.6** In the button cells widely used in watches and other devices the following reaction takes place:
Zn(s) + Ag₂O(s) + H₂O(l) → Zn²⁺(aq) + 2Ag(s) + 2OH⁻(aq)
Determine ΔrG° and E° for the reaction.

Zinc is oxidised (anode): Zn → Zn²⁺ + 2e⁻, E°(Zn²⁺/Zn) = −0.76 V.
Silver (in Ag₂O, oxidation state +1) is reduced (cathode): Ag₂O + H₂O + 2e⁻ → 2Ag + 2OH⁻; its potential is taken as that of Ag⁺/Ag = +0.80 V.
n = 2.

E°cell = 0.80 − (−0.76) = **1.56 V**

ΔrG° = −nFE°cell = −2 × 96487 × 1.56 = −301039 J mol⁻¹ = **−3.01 × 10⁵ J mol⁻¹ (−301 kJ mol⁻¹)**

**2.7** Define conductivity and molar conductivity for the solution of an electrolyte. Discuss their variation with concentration.

**Conductivity (κ):** the reciprocal of resistivity, κ = 1/ρ. It is the conductance of a solution of unit length and unit cross-sectional area, i.e. the conductance of 1 cm³ (or 1 m³) of solution between electrodes 1 cm (or 1 m) apart, each of area 1 cm² (or 1 m²). Unit: S m⁻¹ (or S cm⁻¹).

**Molar conductivity (Λₘ):** the conductivity of a solution divided by its molar concentration, Λₘ = κ/c. It is the conductance of the volume V of solution containing **one mole** of electrolyte, kept between two electrodes with area of cross-section A and a unit distance apart: Λₘ = κV. Unit: S m² mol⁻¹ (or S cm² mol⁻¹).

**Variation with concentration:**

- **Conductivity decreases with decrease in concentration** (on dilution), for both strong and weak electrolytes, because the number of ions per unit volume that carry the current decreases.
- **Molar conductivity increases with decrease in concentration**, because the total volume V containing one mole of electrolyte increases, and this increase more than offsets the fall in κ. In addition:
  - For a **strong electrolyte**, Λₘ increases slowly, because interionic attractions weaken on dilution. Λₘ = Λ°ₘ − Ac^½ (a straight line against c^½), and extrapolating to c = 0 gives Λ°ₘ.
  - For a **weak electrolyte**, Λₘ increases steeply on dilution, especially at low concentrations, because the degree of dissociation increases, so many more ions form. Λ°ₘ cannot be obtained by extrapolation; it is found using Kohlrausch's law.

**2.8** The conductivity of 0.20 M solution of KCl at 298 K is 0.0248 S cm⁻¹. Calculate its molar conductivity.

Λₘ = κ × 1000/M = (0.0248 S cm⁻¹ × 1000 cm³ L⁻¹)/(0.20 mol L⁻¹)

**Λₘ = 124 S cm² mol⁻¹** (= 124 × 10⁻⁴ S m² mol⁻¹)

**2.9** The resistance of a conductivity cell containing 0.001 M KCl solution at 298 K is 1500 Ω. What is the cell constant if conductivity of 0.001 M KCl solution at 298 K is 0.146 × 10⁻³ S cm⁻¹?

G\* = R × κ = 1500 Ω × 0.146 × 10⁻³ S cm⁻¹

**Cell constant = 0.219 cm⁻¹** (= 21.9 m⁻¹)

**2.10** The conductivity of sodium chloride at 298 K has been determined at different concentrations and the results are given below:

| Concentration / M | 0.001 | 0.010 | 0.020 | 0.050 | 0.100 |
|---|---|---|---|---|---|
| 10² × κ / S m⁻¹ | 1.237 | 11.85 | 23.15 | 55.53 | 106.74 |

Calculate Λₘ for all concentrations and draw a plot between Λₘ and c^½. Find the value of Λ°ₘ.

Λₘ = κ/c, with c in mol m⁻³ (= 1000 × molarity). For 0.001 M: c = 1 mol m⁻³, κ = 1.237 × 10⁻² S m⁻¹, so Λₘ = 1.237 × 10⁻² S m² mol⁻¹ = 123.7 S cm² mol⁻¹. Similarly for the others:

| c / M | c / mol m⁻³ | κ / S m⁻¹ | Λₘ / S m² mol⁻¹ | Λₘ / S cm² mol⁻¹ | c^½ / M^½ |
|---|---|---|---|---|---|
| 0.001 | 1 | 1.237 × 10⁻² | 123.7 × 10⁻⁴ | **123.7** | 0.0316 |
| 0.010 | 10 | 11.85 × 10⁻² | 118.5 × 10⁻⁴ | **118.5** | 0.1000 |
| 0.020 | 20 | 23.15 × 10⁻² | 115.8 × 10⁻⁴ | **115.8** | 0.1414 |
| 0.050 | 50 | 55.53 × 10⁻² | 111.1 × 10⁻⁴ | **111.1** | 0.2236 |
| 0.100 | 100 | 106.74 × 10⁻² | 106.7 × 10⁻⁴ | **106.7** | 0.3162 |

Plotting Λₘ (y-axis) against c^½ (x-axis) gives a nearly straight line, falling as c^½ increases, as expected for a strong electrolyte. Extending the line to c^½ = 0, the intercept gives

**Λ°ₘ(NaCl) ≈ 124 S cm² mol⁻¹** (about 124.0 by reading the graph; a least-squares line through all five points gives an intercept of 124.7 S cm² mol⁻¹ and a slope of about −59 S cm² mol⁻¹ M^−½, so A ≈ 59).

**2.11** Conductivity of 0.00241 M acetic acid is 7.896 × 10⁻⁵ S cm⁻¹. Calculate its molar conductivity. If Λ°ₘ for acetic acid is 390.5 S cm² mol⁻¹, what is its dissociation constant?

Λₘ = κ × 1000/M = (7.896 × 10⁻⁵ × 1000)/0.00241 = **32.76 S cm² mol⁻¹**

α = Λₘ/Λ°ₘ = 32.76/390.5 = 0.0839

Ka = cα²/(1 − α) = (0.00241 × 0.0839²)/(1 − 0.0839) = (0.00241 × 0.007039)/0.9161

**Ka = 1.85 × 10⁻⁵ mol L⁻¹**

**2.12** How much charge is required for the following reductions:
(i) 1 mol of Al³⁺ to Al? (ii) 1 mol of Cu²⁺ to Cu? (iii) 1 mol of MnO₄⁻ to Mn²⁺?

(i) Al³⁺ + 3e⁻ → Al. Charge = 3F = 3 × 96487 = **2.89 × 10⁵ C** (289461 C)

(ii) Cu²⁺ + 2e⁻ → Cu. Charge = 2F = 2 × 96487 = **1.93 × 10⁵ C** (192974 C)

(iii) MnO₄⁻ + 8H⁺ + 5e⁻ → Mn²⁺ + 4H₂O (Mn goes from +7 to +2). Charge = 5F = 5 × 96487 = **4.82 × 10⁵ C** (482435 C)

**2.13** How much electricity in terms of Faraday is required to produce
(i) 20.0 g of Ca from molten CaCl₂? (ii) 40.0 g of Al from molten Al₂O₃?

(i) Ca²⁺ + 2e⁻ → Ca. 1 mol Ca (40 g) needs 2 F.
Moles of Ca = 20.0/40 = 0.5 mol. Electricity = 0.5 × 2 F = **1 F** (= 96487 C)

(ii) Al³⁺ + 3e⁻ → Al. 1 mol Al (27 g) needs 3 F.
Moles of Al = 40.0/27 = 1.481 mol. Electricity = 1.481 × 3 F = **4.44 F** (= 4.29 × 10⁵ C)

**2.14** How much electricity is required in coulomb for the oxidation of
(i) 1 mol of H₂O to O₂? (ii) 1 mol of FeO to Fe₂O₃?

(i) 2H₂O → O₂ + 4H⁺ + 4e⁻. Oxygen goes from −2 to 0, so each H₂O loses 2 electrons. For 1 mol H₂O, charge = 2F = 2 × 96487 = **1.93 × 10⁵ C**

(ii) 2FeO → Fe₂O₃ (iron goes from +2 to +3), i.e. Fe²⁺ → Fe³⁺ + e⁻. For 1 mol FeO, charge = 1F = **96487 C** (≈ 9.65 × 10⁴ C)

**2.15** A solution of Ni(NO₃)₂ is electrolysed between platinum electrodes using a current of 5 amperes for 20 minutes. What mass of Ni is deposited at the cathode?

Q = I × t = 5 A × (20 × 60) s = **6000 C**

Ni²⁺ + 2e⁻ → Ni. 2 × 96487 C deposit 1 mol Ni (58.7 g).

Mass of Ni = (58.7 × 6000)/(2 × 96487) = 352200/192974

**Mass of Ni = 1.825 g**

**2.16** Three electrolytic cells A, B, C containing solutions of ZnSO₄, AgNO₃ and CuSO₄, respectively are connected in series. A steady current of 1.5 amperes was passed through them until 1.45 g of Ag were deposited at the cathode of cell B. How long did the current flow? What mass of copper and zinc were deposited?

*Charge passed (from silver):* Ag⁺ + e⁻ → Ag; 108 g of Ag needs 96487 C.

Q = (96487 × 1.45)/108 = **1295.4 C**

*Time:* t = Q/I = 1295.4/1.5 = **863.6 s ≈ 14.4 min**

Since the cells are in series, the same charge (1295.4 C, i.e. 1.45/108 = 0.01343 mol of electrons) passes through each.

*Copper:* Cu²⁺ + 2e⁻ → Cu. Moles of Cu = 0.01343/2 = 0.006713 mol. Mass = 0.006713 × 63.5 = **0.426 g**

*Zinc:* Zn²⁺ + 2e⁻ → Zn. Moles of Zn = 0.006713 mol. Mass = 0.006713 × 65.4 = **0.439 g**

(Check with Faraday's second law: m(Cu)/m(Ag) = (63.5/2)/(108/1) → m(Cu) = 1.45 × 31.75/108 = 0.426 g ✓.)

**2.17** Using the standard electrode potentials given in Table 2.1, predict if the reaction between the following is feasible:
(i) Fe³⁺(aq) and I⁻(aq) (ii) Ag⁺(aq) and Cu(s) (iii) Fe³⁺(aq) and Br⁻(aq) (iv) Ag(s) and Fe³⁺(aq) (v) Br₂(aq) and Fe²⁺(aq)

A reaction is feasible if E°cell = E°(species reduced) − E°(species oxidised) is positive (then ΔrG° is negative).

| Pair | Reaction considered | E°cell / V | Feasible? |
|---|---|---|---|
| (i) Fe³⁺ + I⁻ | 2Fe³⁺ + 2I⁻ → 2Fe²⁺ + I₂ | 0.77 − 0.54 = **+0.23** | **Yes** |
| (ii) Ag⁺ + Cu | 2Ag⁺ + Cu → 2Ag + Cu²⁺ | 0.80 − 0.34 = **+0.46** | **Yes** |
| (iii) Fe³⁺ + Br⁻ | 2Fe³⁺ + 2Br⁻ → 2Fe²⁺ + Br₂ | 0.77 − 1.09 = **−0.32** | **No** |
| (iv) Ag + Fe³⁺ | Ag + Fe³⁺ → Ag⁺ + Fe²⁺ | 0.77 − 0.80 = **−0.03** | **No** |
| (v) Br₂ + Fe²⁺ | Br₂ + 2Fe²⁺ → 2Br⁻ + 2Fe³⁺ | 1.09 − 0.77 = **+0.32** | **Yes** |

**2.18** Predict the products of electrolysis in each of the following:
(i) An aqueous solution of AgNO₃ with silver electrodes.
(ii) An aqueous solution of AgNO₃ with platinum electrodes.
(iii) A dilute solution of H₂SO₄ with platinum electrodes.
(iv) An aqueous solution of CuCl₂ with platinum electrodes.

**(i) AgNO₃(aq), silver electrodes.** Ions present: Ag⁺, NO₃⁻, and H⁺, OH⁻ from water.
- Cathode: Ag⁺ (E° = 0.80 V) is reduced in preference to H₂O: **Ag⁺(aq) + e⁻ → Ag(s)**. Silver deposits.
- Anode: the silver anode itself is oxidised more easily than water or NO₃⁻: **Ag(s) → Ag⁺(aq) + e⁻**. The anode dissolves.
- Result: silver is transferred from anode to cathode; the concentration of AgNO₃ remains unchanged.

**(ii) AgNO₃(aq), platinum electrodes.**
- Cathode: **Ag⁺(aq) + e⁻ → Ag(s)**; silver deposits.
- Anode: Pt is inert; NO₃⁻ is not oxidised, so water is oxidised: **2H₂O(l) → O₂(g) + 4H⁺(aq) + 4e⁻**. Oxygen is evolved.
- Result: Ag at the cathode, O₂ at the anode, and the solution becomes acidic (HNO₃ forms).

**(iii) Dilute H₂SO₄, platinum electrodes.**
- Cathode: **2H⁺(aq) + 2e⁻ → H₂(g)**
- Anode: in dilute solution water is oxidised rather than SO₄²⁻ (E° 1.23 V versus 1.96 V for S₂O₈²⁻ formation): **2H₂O(l) → O₂(g) + 4H⁺(aq) + 4e⁻**
- Result: **H₂ at the cathode and O₂ at the anode** (in the volume ratio 2 : 1); in effect water is electrolysed and the acid gradually becomes more concentrated.

**(iv) CuCl₂(aq), platinum electrodes.**
- Cathode: Cu²⁺ (E° = +0.34 V) is reduced in preference to water: **Cu²⁺(aq) + 2e⁻ → Cu(s)**. Copper deposits.
- Anode: although water (1.23 V) should be oxidised before Cl⁻ (1.36 V), the overpotential for O₂ evolution makes chloride oxidation win: **2Cl⁻(aq) → Cl₂(g) + 2e⁻**.
- Result: **Cu at the cathode, Cl₂ at the anode.**

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** Calculate the emf of the cell Zn(s) | Zn²⁺(0.01 M) || Cu²⁺(1.0 M) | Cu(s) at 298 K, given E°cell = 1.10 V. Find ΔrG for the reaction and explain why the emf differs from E°cell.

::: solve
Step: Cell reaction: Zn + Cu²⁺ → Zn²⁺ + Cu, with n = 2 and Q = [Zn²⁺]/[Cu²⁺] = 0.01/1.0 = 10⁻².
Step: E_cell = 1.10 − (0.059/2) log 10⁻² = 1.10 + 0.059 = 1.159 V ≈ 1.16 V.
Step: ΔrG = −nFE_cell = −2 × 96487 × 1.159 = −2.237 × 10⁵ J mol⁻¹ ≈ −224 kJ mol⁻¹.
Step: Q < 1 shifts the reaction forward (Le Chatelier), so E rises above E°.
Answer: For the reaction Zn + Cu²⁺ → Zn²⁺ + Cu, two electrons are transferred and the reaction quotient is [Zn²⁺]/[Cu²⁺] = 0.01. By the Nernst equation, E_cell = 1.10 − 0.0295 × log 0.01 = 1.10 + 0.059 = 1.159 V, about 1.16 V. Then ΔrG = −nFE_cell = −2 × 96487 × 1.159 ≈ −224 kJ mol⁻¹, more negative than ΔrG° (−212 kJ mol⁻¹). The emf is higher than E°cell because the product ion Zn²⁺ is dilute while the reactant Cu²⁺ is concentrated, so the reaction has a greater tendency to go forward.
:::

**Q2.** When brine (concentrated aqueous NaCl) is electrolysed with inert electrodes, hydrogen and chlorine are formed instead of sodium and oxygen. Explain this using electrode potentials, and write the net reaction.

::: solve
Step: Cathode choices: Na⁺ + e⁻ → Na (E° = −2.71 V) or H⁺ + e⁻ → ½H₂ (E° = 0.00 V); the higher E° wins, so H₂ forms.
Step: Water supplies the H⁺: H₂O + e⁻ → ½H₂ + OH⁻, leaving OH⁻ in solution.
Step: Anode choices: Cl⁻ → ½Cl₂ + e⁻ (1.36 V) or 2H₂O → O₂ + 4H⁺ + 4e⁻ (1.23 V); O₂ should form, but its overpotential is high.
Step: Net: NaCl + H₂O → Na⁺ + OH⁻ + ½H₂ + ½Cl₂.
Answer: At the cathode, both Na⁺ and water can be reduced. Reduction of H⁺ (E° = 0.00 V) is far easier than reduction of Na⁺ (E° = −2.71 V), so hydrogen gas is liberated and OH⁻ ions are left behind. At the anode, oxidation of water to oxygen (1.23 V) should be slightly easier than oxidation of Cl⁻ (1.36 V), but oxygen evolution is kinetically very slow and needs a large overpotential. So chloride ions are oxidised and chlorine is evolved. The net change is NaCl + H₂O → Na⁺ + OH⁻ + ½H₂ + ½Cl₂, which gives sodium hydroxide in solution.
:::

### Long answer question (5 marks)

**Q3.** Define molar conductivity and explain how it varies with concentration for strong and weak electrolytes. Why can Λ°ₘ of a weak electrolyte not be found by extrapolation? State Kohlrausch's law. Given Λ°ₘ for HCl, NaAc and NaCl as 425.9, 91.0 and 126.4 S cm² mol⁻¹, and the conductivity of 0.01 M acetic acid as 1.63 × 10⁻⁴ S cm⁻¹, find the degree of dissociation and Ka of acetic acid.

::: solve
Step: Λₘ = κ/c; in practical units Λₘ = κ × 1000/M (S cm² mol⁻¹).
Step: Strong electrolytes: Λₘ = Λ°ₘ − Ac^½, a gentle linear rise on dilution as interionic attraction weakens.
Step: Weak electrolytes: α rises sharply on dilution, so Λₘ shoots up near c = 0 and the curve cannot be extended to the axis.
Step: Kohlrausch: Λ°(HAc) = Λ°(HCl) + Λ°(NaAc) − Λ°(NaCl) = 425.9 + 91.0 − 126.4 = 390.5 S cm² mol⁻¹.
Step: Λₘ = 1.63 × 10⁻⁴ × 1000/0.01 = 16.3; α = 16.3/390.5 = 0.0417; Ka = 0.01 × 0.0417²/(1 − 0.0417) = 1.82 × 10⁻⁵.
Answer: Molar conductivity is the conductivity of a solution divided by its molar concentration, Λₘ = κ/c. It is the conductance of the whole volume of solution that contains one mole of electrolyte, placed between electrodes a unit distance apart. In practical units, Λₘ in S cm² mol⁻¹ equals κ in S cm⁻¹ multiplied by 1000 and divided by the molarity. On dilution, conductivity falls because there are fewer ions per unit volume. Molar conductivity rises, however, because the volume containing one mole grows faster than κ falls.
Answer: For a strong electrolyte such as KCl, the electrolyte is already almost fully ionised, and Λₘ rises only slowly as the interionic attractions weaken. The Debye–Hückel–Onsager equation Λₘ = Λ°ₘ − Ac^½ describes this, so a plot against c^½ is a straight line whose intercept gives Λ°ₘ. For a weak electrolyte such as acetic acid, the degree of dissociation itself grows on dilution, so Λₘ increases very steeply at low concentrations. The curve is almost vertical close to zero concentration, where the conductivity is too small to measure accurately, so it cannot be extrapolated to the axis.
Answer: Kohlrausch's law states that the limiting molar conductivity of an electrolyte equals the sum of the limiting molar conductivities of its cation and anion, each multiplied by the number of ions formed. Applying it, Λ°(HAc) = Λ°(HCl) + Λ°(NaAc) − Λ°(NaCl) = 390.5 S cm² mol⁻¹. For 0.01 M acetic acid, Λₘ = 1.63 × 10⁻⁴ × 1000/0.01 = 16.3 S cm² mol⁻¹. So α = 16.3/390.5 = 0.0417, about 4% ionised, and Ka = cα²/(1 − α) = 0.01 × (0.0417)²/0.958 ≈ 1.82 × 10⁻⁵ mol L⁻¹, which is the accepted value for acetic acid.
:::

## Practice questions

1. (1 mark) What is the standard electrode potential of the standard hydrogen electrode, and at what temperature does that value hold?
2. (1 mark) Give the SI unit of the cell constant and of molar conductivity.
3. (2 marks) Why is alternating current, and not direct current, used to measure the resistance of an electrolytic solution?
4. (2 marks) How many coulombs are needed to deposit 2.7 g of aluminium from molten Al₂O₃? (Al = 27 g mol⁻¹)
5. (2 marks) A hydrogen electrode dipped in a solution at 298 K shows a potential of −0.177 V against the SHE. Find the pH of the solution.
6. (3 marks) Calculate E°cell and the equilibrium constant at 298 K for Cu(s) + 2Fe³⁺(aq) → Cu²⁺(aq) + 2Fe²⁺(aq). (E°(Fe³⁺/Fe²⁺) = 0.77 V, E°(Cu²⁺/Cu) = 0.34 V)
7. (3 marks) A conductivity cell filled with 0.01 M KCl (κ = 0.00141 S cm⁻¹) has a resistance of 150 Ω. The same cell filled with 0.005 M solution of an electrolyte X has a resistance of 400 Ω. Find the cell constant, the conductivity of X and its molar conductivity.
8. (3 marks) Explain why the voltage of a mercury cell stays constant during its life, while that of a dry cell gradually drops. Write the overall reaction of the mercury cell.
9. (5 marks) Describe the lead storage battery: its electrodes, electrolyte and the reactions at each electrode during discharge and recharge. How many grams of H₂SO₄ are consumed when the battery delivers one faraday of charge? (H₂SO₄ = 98 g mol⁻¹)
10. (Case-based, 4 × 1 mark) An iron water pipe runs underground through moist soil. Engineers bury blocks of magnesium alongside it and connect them to the pipe with a wire. (i) Which metal acts as the anode? (ii) Write the reaction at the cathode on the iron surface if the soil water is acidic. (iii) Why must the magnesium blocks be replaced from time to time? (iv) Would tin blocks work instead of magnesium? Give a reason.

### Answers

1. **E° = 0.00 V**, by convention, and this value is assigned **at all temperatures**.
2. Cell constant: **m⁻¹** (cm⁻¹ is also common). Molar conductivity: **S m² mol⁻¹** (S cm² mol⁻¹ is also common).
3. Direct current would cause **electrolysis**: products would form at the electrodes, the concentration of the solution would change and the electrodes would become polarised, so the resistance would keep changing. AC reverses direction many times a second, so there is no net chemical change and the measured resistance is that of the unchanged solution.
4. Al³⁺ + 3e⁻ → Al. Moles of Al = 2.7/27 = 0.1 mol; charge = 0.1 × 3 × 96487 = **2.89 × 10⁴ C** (28946 C, i.e. 0.3 F).
5. E = −0.059 pH → −0.177 = −0.059 × pH → **pH = 3.0**.
6. E°cell = 0.77 − 0.34 = **0.43 V**; n = 2; log K = 2 × 0.43/0.059 = 14.58; **K ≈ 3.8 × 10¹⁴**. The reaction is spontaneous and goes nearly to completion (this is why FeCl₃ solution is used to etch copper).
7. G\* = Rκ = 150 × 0.00141 = **0.2115 cm⁻¹**. κ(X) = G\*/R = 0.2115/400 = **5.29 × 10⁻⁴ S cm⁻¹**. Λₘ = κ × 1000/M = 5.2875 × 10⁻⁴ × 1000/0.005 = **105.8 S cm² mol⁻¹**.
8. Mercury cell overall: **Zn(Hg) + HgO(s) → ZnO(s) + Hg(l)**. No ion in solution appears in this equation, so by the Nernst equation no concentration term changes as the cell is used, and E stays at about 1.35 V. In a dry cell, the reactions consume NH₄⁺ and produce Zn²⁺ and NH₃ in the paste; these concentration changes (and the build-up of products around the electrodes) make the voltage fall gradually.
9. Anode: Pb; cathode: a lead grid packed with PbO₂; electrolyte: 38% H₂SO₄. Discharge: anode Pb + SO₄²⁻ → PbSO₄ + 2e⁻; cathode PbO₂ + SO₄²⁻ + 4H⁺ + 2e⁻ → PbSO₄ + 2H₂O; overall Pb + PbO₂ + 2H₂SO₄ → 2PbSO₄ + 2H₂O. Recharge: 2PbSO₄ + 2H₂O → Pb + PbO₂ + 2H₂SO₄ (PbSO₄ + 2e⁻ → Pb + SO₄²⁻ at the negative plate; PbSO₄ + 2H₂O → PbO₂ + SO₄²⁻ + 4H⁺ + 2e⁻ at the positive plate). The overall equation uses 2 mol H₂SO₄ for 2 mol of electrons, so **1 F consumes 1 mol H₂SO₄ = 98 g**.
10. (i) **Magnesium** (E° = −2.36 V, more easily oxidised than iron) is the anode; Mg → Mg²⁺ + 2e⁻. (ii) **O₂ + 4H⁺ + 4e⁻ → 2H₂O** on the iron, which is now the cathode. (iii) Magnesium is used up as it is oxidised (it is a **sacrificial anode**), so the blocks waste away. (iv) **No.** Tin (E° = −0.14 V) is less reactive than iron (−0.44 V); iron would become the anode and would corrode faster.
