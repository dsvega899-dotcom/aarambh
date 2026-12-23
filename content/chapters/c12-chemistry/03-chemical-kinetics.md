---
title: Chemical Kinetics
chapter: 3
summary: Rate of reaction (average and instantaneous), rate law, rate constant, order and molecularity, integrated rate equations and half-life for zero and first order reactions, pseudo first order reactions, the Arrhenius equation, activation energy, catalysts and collision theory. NCERT Class 12 Chemistry, Chapter 3, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Chemistry Part I, Class 12, Chapter 3, current rationalised book), in book order:

- ✅ Introduction (what kinetics studies and why it matters)
- ✅ 3.1 Rate of a Chemical Reaction (average and instantaneous rate, rate in terms of each species, units) · Example 3.1 (hydrolysis of butyl chloride, average rates) · Example 3.2 (decomposition of N₂O₅ in CCl₄) · Intext 3.1–3.2
- ✅ 3.2 Factors Influencing Rate of a Reaction
- ✅ 3.2.1 Dependence of Rate on Concentration
- ✅ 3.2.2 Rate Expression and Rate Constant (rate law, initial-rate data for 2NO + O₂, rate laws that do not follow the equation)
- ✅ 3.2.3 Order of a Reaction (units of rate constant) · Example 3.3 (overall order) · Example 3.4 (order from units of k)
- ✅ 3.2.4 Molecularity of a Reaction (elementary and complex reactions, rate determining step, mechanism of H₂O₂ decomposition) · Intext 3.3–3.4
- ✅ 3.3 Integrated Rate Equations
- ✅ 3.3.1 Zero Order Reactions (derivation, plot, NH₃ on platinum, HI on gold)
- ✅ 3.3.2 First Order Reactions (derivation, plots, gas-phase form) · Example 3.5 (N₂O₅, concentrations) · Example 3.6 (N₂O₅, pressures)
- ✅ 3.3.3 Half-Life of a Reaction (zero and first order) · Example 3.7 · Example 3.8 (99.9% completion = 10 half-lives) · Table of integrated rate laws
- ✅ Pseudo first order reactions (hydrolysis of ester, inversion of cane sugar) · Example 3.9 (methyl acetate) · Intext 3.5–3.6
- ✅ 3.4 Temperature Dependence of the Rate of a Reaction (Arrhenius equation, activation energy, activated complex, Maxwell–Boltzmann distribution, two-temperature form) · Example 3.10 · Example 3.11
- ✅ 3.4.1 Effect of Catalyst
- ✅ 3.5 Collision Theory of Chemical Reactions (collision frequency, effective collisions, steric factor) · Intext 3.7–3.9
- ✅ Summary
- ✅ All NCERT intext questions answered (3.1–3.9)
- ✅ All NCERT exercise questions solved (Exercises 3.1–3.30)

> **CBSE 2026-27:** This chapter is **Unit III (Chemical Kinetics)** and carries **7 marks** in the 70-mark theory paper. The syllabus lists: rate of a reaction (average and instantaneous); factors affecting rate of reaction (concentration, temperature, catalyst); order and molecularity of a reaction; rate law and specific rate constant; integrated rate equations and half-life (**only for zero and first order reactions**); concept of collision theory (**elementary idea, no mathematical treatment**); activation energy; Arrhenius equation. Integrated equations for second or higher order reactions, and the mathematical derivation of collision frequency, are **not** in the syllabus. Pseudo first order reactions are not listed as a separate syllabus line, but the idea is used in NCERT exercise questions (3.8, 3.25), so it is explained briefly here.

## Introduction

Chemistry asks three big questions about any reaction:

1. **Is it feasible?** Thermodynamics answers this. A reaction with ΔG < 0 (at constant T and p) can occur.
2. **How far does it go?** The equilibrium constant answers this.
3. **How fast does it go, and by what path?** This is the subject of **chemical kinetics**.

Thermodynamics alone cannot tell you the speed. For example, the conversion of diamond into graphite has a negative ΔG, so it is feasible, yet it is so slow that a diamond ring does not turn into pencil lead in your lifetime. On the other hand, mixing solutions of silver nitrate and sodium chloride gives a white precipitate of AgCl instantly.

The word *kinetics* comes from the Greek *kinesis*, meaning movement. **Chemical kinetics** is the branch of chemistry that studies **reaction rates**, the **factors that affect them** (concentration, temperature, pressure, catalyst) and the **mechanism** (the step-by-step path) by which reactants change into products.

Why does this matter? Knowing the rate lets chemists:

- choose conditions that make a useful reaction (say, a medicine or fertiliser) fast enough to be economical;
- slow down unwanted reactions (food spoiling, rusting, decay of medicines);
- understand how a reaction actually happens at the level of molecules.

Reactions span an enormous range of speeds:

| Speed | Example |
|---|---|
| Very fast (fraction of a second) | ionic reactions such as AgNO₃ + NaCl → AgCl↓ + NaNO₃ |
| Moderate (minutes to hours) | inversion of cane sugar, hydrolysis of starch |
| Very slow (years) | rusting of iron, conversion of diamond to graphite |

In this chapter we deal mainly with reactions of **moderate** speed, which can be followed in a laboratory.

## 3.1 Rate of a Chemical Reaction

The **rate of a reaction** is the change in concentration of a reactant or a product **per unit time**. It can be expressed as:

- the rate of **decrease** in concentration of any one reactant, or
- the rate of **increase** in concentration of any one product.

Take the simple reaction **R → P**, in which one mole of reactant R gives one mole of product P. Let [R]₁ and [P]₁ be the molar concentrations at time t₁, and [R]₂ and [P]₂ at a later time t₂.

Δt = t₂ − t₁, Δ[R] = [R]₂ − [R]₁, Δ[P] = [P]₂ − [P]₁

(Square brackets [ ] always mean **molar concentration**, mol L⁻¹.)

Rate of disappearance of R = **−Δ[R]/Δt**

Rate of appearance of P = **+Δ[P]/Δt**

Since [R] falls with time, Δ[R] is negative; the minus sign is put in front so that the **rate is always a positive quantity**. Both expressions give the same number for R → P, and this number is the **average rate**, r_av:

**r_av = −Δ[R]/Δt = Δ[P]/Δt**

### Units of rate

Rate = concentration ÷ time, so with concentration in mol L⁻¹ and time in seconds the unit is **mol L⁻¹ s⁻¹**. Minutes or hours may also be used (mol L⁻¹ min⁻¹, mol L⁻¹ h⁻¹). For **gaseous reactions**, concentration is proportional to partial pressure, so rate may be expressed in **atm s⁻¹** (or bar min⁻¹ and so on).

### Average rate and instantaneous rate

The average rate depends on the time interval chosen, because a reaction usually **slows down** as reactants are used up. The rate at a particular instant is called the **instantaneous rate**. It is obtained by making the interval extremely small (Δt → 0):

**r_inst = −d[R]/dt = d[P]/dt**

Graphically, if [R] is plotted against t, the average rate between t₁ and t₂ is the (negative) slope of the straight line (chord) joining the two points, while the instantaneous rate at time t is the (negative) slope of the **tangent** to the curve at that point.

![Concentration of reactant R against time: the average rate between t₁ and t₂ is the negative slope of the red chord, the instantaneous rate at a point is the negative slope of the green tangent drawn there](diagrams/c12-chemistry/ch03-average-instantaneous-rate.svg)

For a product, the curve of [P] against t rises and then levels off; the instantaneous rate is the (positive) slope of its tangent.

### Hydrolysis of butyl chloride: working with real data

Consider the hydrolysis of butyl chloride:

C₄H₉Cl + H₂O → C₄H₉OH + HCl

Its concentration was measured at different times (NCERT's table, also used in Example 3.1):

| t / s | 0 | 50 | 100 | 150 | 200 | 300 | 400 | 700 | 800 |
|---|---|---|---|---|---|---|---|---|---|
| [C₄H₉Cl] / mol L⁻¹ | 0.100 | 0.0905 | 0.0820 | 0.0741 | 0.0671 | 0.0549 | 0.0439 | 0.0210 | 0.017 |

**Example 3.1** From the concentrations of C₄H₉Cl (butyl chloride) at different times given above, calculate the average rate of the reaction during the different intervals of time.

**Solution**

r_av = −([C₄H₉Cl]₂ − [C₄H₉Cl]₁)/(t₂ − t₁). For the first interval: −(0.0905 − 0.100)/(50 − 0) = 0.0095/50 = 1.90 × 10⁻⁴ mol L⁻¹ s⁻¹. Doing the same for each interval:

| t₁ / s | t₂ / s | [C₄H₉Cl]₁ | [C₄H₉Cl]₂ | r_av × 10⁴ / mol L⁻¹ s⁻¹ |
|---|---|---|---|---|
| 0 | 50 | 0.100 | 0.0905 | 1.90 |
| 50 | 100 | 0.0905 | 0.0820 | 1.70 |
| 100 | 150 | 0.0820 | 0.0741 | 1.58 |
| 150 | 200 | 0.0741 | 0.0671 | 1.40 |
| 200 | 300 | 0.0671 | 0.0549 | 1.22 |
| 300 | 400 | 0.0549 | 0.0439 | 1.10 |
| 400 | 700 | 0.0439 | 0.0210 | 0.76 |
| 700 | 800 | 0.0210 | 0.017 | 0.40 |

The average rate keeps **falling** from 1.90 × 10⁻⁴ to 0.40 × 10⁻⁴ mol L⁻¹ s⁻¹ because the concentration of butyl chloride keeps falling.

**Instantaneous rate from the graph.** If these points are plotted and a tangent is drawn at t = 600 s, the tangent passes (approximately) through [C₄H₉Cl] = 0.037 mol L⁻¹ at 400 s and 0.0165 mol L⁻¹ at 800 s. So

r_inst (at 600 s) = −(0.0165 − 0.037)/(800 − 400) = 0.0205/400 = **5.12 × 10⁻⁵ mol L⁻¹ s⁻¹**

The instantaneous rate at t = 0 (the **initial rate**) is found the same way, from the slope of the tangent at t = 0.

### Rate when the stoichiometric coefficients are not all 1

In Hg(l) + Cl₂(g) → HgCl₂(s), one mole of each species is involved, so

Rate = −Δ[Hg]/Δt = −Δ[Cl₂]/Δt = Δ[HgCl₂]/Δt

But in **2HI(g) → H₂(g) + I₂(g)**, two moles of HI disappear for every mole of H₂ or I₂ formed. HI therefore disappears **twice as fast** as H₂ appears. To get one single value for "the rate of reaction", each rate is **divided by the coefficient** of that species:

Rate = −½ Δ[HI]/Δt = Δ[H₂]/Δt = Δ[I₂]/Δt

Similarly, for **5Br⁻(aq) + BrO₃⁻(aq) + 6H⁺(aq) → 3Br₂(aq) + 3H₂O(l)**:

Rate = −⅕ Δ[Br⁻]/Δt = −Δ[BrO₃⁻]/Δt = −⅙ Δ[H⁺]/Δt = ⅓ Δ[Br₂]/Δt = ⅓ Δ[H₂O]/Δt

**General rule.** For a reaction **aA + bB → cC + dD**,

**Rate = −(1/a) d[A]/dt = −(1/b) d[B]/dt = +(1/c) d[C]/dt = +(1/d) d[D]/dt**

Reactants carry a minus sign, products a plus sign, and each term is divided by its coefficient. (Water is the solvent in the bromide reaction and its concentration barely changes, so in practice it is not used to follow the rate; the formula is shown for completeness.)

**Example 3.2** The decomposition of N₂O₅ in CCl₄ at 318 K has been studied by monitoring the concentration of N₂O₅ in the solution. Initially the concentration of N₂O₅ is 2.33 mol L⁻¹, and after 184 minutes it is reduced to 2.08 mol L⁻¹. The reaction takes place according to the equation

2N₂O₅(g) → 4NO₂(g) + O₂(g)

Calculate the average rate of this reaction in terms of hours, minutes and seconds. What is the rate of production of NO₂ during this period?

**Solution**

Average rate = −½ Δ[N₂O₅]/Δt = −½ × (2.08 − 2.33) mol L⁻¹ / 184 min = ½ × 0.25/184

= **6.79 × 10⁻⁴ mol L⁻¹ min⁻¹**

In hours: 6.79 × 10⁻⁴ × 60 = **4.07 × 10⁻² mol L⁻¹ h⁻¹**

In seconds: 6.79 × 10⁻⁴ / 60 = **1.13 × 10⁻⁵ mol L⁻¹ s⁻¹**

Rate of production of NO₂: since Rate = ¼ Δ[NO₂]/Δt,

Δ[NO₂]/Δt = 4 × 6.79 × 10⁻⁴ = **2.72 × 10⁻³ mol L⁻¹ min⁻¹** (= 0.163 mol L⁻¹ h⁻¹ = 4.53 × 10⁻⁵ mol L⁻¹ s⁻¹).

**Intext Question 3.1** For the reaction R → P, the concentration of a reactant changes from 0.03 M to 0.02 M in 25 minutes. Calculate the average rate of reaction using units of time both in minutes and seconds.

**Answer** r_av = −Δ[R]/Δt = −(0.02 − 0.03)/25 = 0.01/25 = **4 × 10⁻⁴ mol L⁻¹ min⁻¹**. In seconds: 4 × 10⁻⁴/60 = **6.67 × 10⁻⁶ mol L⁻¹ s⁻¹**.

**Intext Question 3.2** In a reaction, 2A → Products, the concentration of A decreases from 0.5 mol L⁻¹ to 0.4 mol L⁻¹ in 10 minutes. Calculate the rate during this interval.

**Answer** Rate = −½ Δ[A]/Δt = −½ × (0.4 − 0.5)/10 = ½ × 0.01 = **5 × 10⁻³ mol L⁻¹ min⁻¹**. (The rate of disappearance of A itself is twice this, 1 × 10⁻² mol L⁻¹ min⁻¹.)

## 3.2 Factors Influencing Rate of a Reaction

The rate of a reaction depends on:

1. **Concentration** of reactants (pressure, for gases);
2. **Temperature**;
3. **Catalyst**.

(Two other factors, often mentioned in board answers, are the **nature of the reactants** (ionic reactions are fast, reactions needing many bonds broken are slow) and the **surface area** of a solid reactant (powder reacts faster than lumps), and for some reactions the presence of **light**.) This section deals with concentration. Temperature and catalyst come in Section 3.4.

### 3.2.1 Dependence of Rate on Concentration

At a fixed temperature, the rate of a reaction depends on the concentrations of one or more reactants (and sometimes of products). The way it depends is written as a **rate law** or **rate expression**. In most reactions the rate **falls with time** because the reactant concentrations fall (as we saw for butyl chloride). In general, **the rate increases when the concentration of the reactants is increased**.

### 3.2.2 Rate Expression and Rate Constant

For a general reaction **aA + bB → cC + dD**, experiments show that the rate is proportional to the concentrations of the reactants, each raised to some power:

Rate ∝ [A]ˣ[B]ʸ

**Rate = k[A]ˣ[B]ʸ**

or, in differential form, **−d[R]/dt = k[A]ˣ[B]ʸ**

- This equation is called the **rate law** (or **rate equation**, **rate expression**): it relates the rate to the **molar concentrations of the reactants, each raised to some power, which may or may not equal its stoichiometric coefficient**.
- **k** is the **rate constant** (also called the **specific reaction rate** or **velocity constant**). Putting [A] = [B] = 1 mol L⁻¹ gives Rate = k, so **k is the rate of the reaction when every reactant concentration is unity**. k is constant at a given temperature; it changes with temperature (Section 3.4) and with a catalyst, but not with concentration.

**The powers x and y must be found by experiment.** They cannot be read from the balanced equation.

**Example from initial rates: 2NO(g) + O₂(g) → 2NO₂(g).** The initial rate of formation of NO₂ was measured for different starting concentrations:

| Experiment | Initial [NO] / mol L⁻¹ | Initial [O₂] / mol L⁻¹ | Initial rate of formation of NO₂ / mol L⁻¹ s⁻¹ |
|---|---|---|---|
| 1 | 0.30 | 0.30 | 0.096 |
| 2 | 0.60 | 0.30 | 0.384 |
| 3 | 0.30 | 0.60 | 0.192 |
| 4 | 0.60 | 0.60 | 0.768 |

- Experiments 1 and 2: [O₂] fixed, [NO] doubled → rate becomes 0.384/0.096 = **4 times** = 2². So the rate depends on **[NO]²**.
- Experiments 1 and 3: [NO] fixed, [O₂] doubled → rate becomes 0.192/0.096 = **2 times** = 2¹. So the rate depends on **[O₂]¹**.
- Experiment 4 confirms: both doubled → 2² × 2 = 8 times (0.768/0.096 = 8 ✓).

**Rate = k[NO]²[O₂]**, i.e. −d[R]/dt = k[NO]²[O₂].

Here the powers happen to equal the coefficients in the balanced equation. That is not true in general. NCERT gives these experimentally found rate laws:

| Reaction | Experimental rate expression |
|---|---|
| CHCl₃ + Cl₂ → CCl₄ + HCl | Rate = k[CHCl₃][Cl₂]^½ |
| CH₃COOC₂H₅ + H₂O → CH₃COOH + C₂H₅OH | Rate = k[CH₃COOC₂H₅]¹[H₂O]⁰ |

In the first, the power of [Cl₂] is ½, although its coefficient is 1. In the second, the power of [H₂O] is 0 (with water in large excess), although its coefficient is 1. So:

> **The rate law is an experimental fact. The exponents x and y may or may not equal the stoichiometric coefficients a and b, and they cannot be predicted from the balanced equation.**

### 3.2.3 Order of a Reaction

In Rate = k[A]ˣ[B]ʸ:

- **x** is the **order with respect to A**; **y** is the **order with respect to B**.
- The **overall order of the reaction** is **x + y**: *the sum of the powers of the concentration terms of the reactants in the experimentally determined rate law*.

The order can be **0, 1, 2, 3 or even a fraction**. (It can even be negative with respect to some species, as in Example 3.3(b).)

- **Zero order** reaction: the rate does not depend on the concentration of any reactant, e.g. some photochemical and surface reactions (Section 3.3.1).
- **First order**, **second order**, **third order**: the sum of the powers is 1, 2 or 3.

**Elementary and complex reactions.** A balanced equation rarely tells us how the molecules actually meet and react.

- A reaction that takes place in **one single step** is an **elementary reaction**.
- A reaction that takes place through **a sequence of elementary steps** is a **complex reaction**. The sequence of steps is called the **mechanism** of the reaction. The steps may be consecutive (one after another), reverse (the step can go back) or side reactions (giving by-products).

For an elementary reaction, the order equals the number of molecules taking part; for a complex reaction the order is fixed by the mechanism and must be found experimentally.

**Units of the rate constant.** For a general reaction aA + bB → cC + dD with Rate = k[A]ˣ[B]ʸ and x + y = n,

k = Rate/[A]ˣ[B]ʸ, units = (mol L⁻¹ s⁻¹)/(mol L⁻¹)ⁿ = **(mol L⁻¹)¹⁻ⁿ s⁻¹** = **mol¹⁻ⁿ Lⁿ⁻¹ s⁻¹**

| Reaction | Order (n) | Units of rate constant |
|---|---|---|
| Zero order | 0 | (mol L⁻¹ s⁻¹)/(mol L⁻¹)⁰ = **mol L⁻¹ s⁻¹** |
| First order | 1 | (mol L⁻¹ s⁻¹)/(mol L⁻¹)¹ = **s⁻¹** |
| Second order | 2 | (mol L⁻¹ s⁻¹)/(mol L⁻¹)² = **mol⁻¹ L s⁻¹** |
| Third order | 3 | (mol L⁻¹ s⁻¹)/(mol L⁻¹)³ = **mol⁻² L² s⁻¹** |

So the unit of k tells you the order, and the order tells you the unit. For gaseous reactions with pressure in atm, the units become atm¹⁻ⁿ s⁻¹.

**Example 3.3** Calculate the overall order of a reaction which has the rate expression
(a) Rate = k[A]^½[B]^(3/2)
(b) Rate = k[A]^(3/2)[B]⁻¹

**Solution**
(a) Order = ½ + 3/2 = **2**, i.e. second order.
(b) Order = 3/2 + (−1) = **½**, i.e. half order.

**Example 3.4** Identify the reaction order from each of the following rate constants.
(i) k = 2.3 × 10⁻⁵ L mol⁻¹ s⁻¹
(ii) k = 3 × 10⁻⁴ s⁻¹

**Solution**
(i) The unit of a second order rate constant is L mol⁻¹ s⁻¹, so this is a **second order** reaction.
(ii) The unit of a first order rate constant is s⁻¹, so this is a **first order** reaction.

### 3.2.4 Molecularity of a Reaction

The **molecularity** of an **elementary reaction** is the **number of reacting species (atoms, ions or molecules) that must collide simultaneously** for the reaction to occur.

| Molecularity | Meaning | Example |
|---|---|---|
| Unimolecular | one species | NH₄NO₂ → N₂ + 2H₂O |
| Bimolecular | two species collide | 2HI → H₂ + I₂ |
| Termolecular (trimolecular) | three species collide at once | 2NO + O₂ → 2NO₂ |

Reactions of molecularity greater than three are **very rare** (practically unknown) because the chance of more than three molecules colliding at the same instant, with the right energy and orientation, is extremely small.

**Complex reactions and the rate determining step.** Consider the reaction

KClO₃ + 6FeSO₄ + 3H₂SO₄ → KCl + 3Fe₂(SO₄)₃ + 3H₂O

The equation involves ten molecules, but experimentally this is a **second order** reaction. Ten molecules can never collide together, so the reaction must go through several steps. The order shows that the reaction **does not happen in one step**: some steps are fast and some are slow. **The overall rate is controlled by the slowest step**, called the **rate determining step** (just as a queue moves only as fast as its slowest counter).

**Example: decomposition of H₂O₂ catalysed by iodide ion in alkaline medium.**

2H₂O₂ →(I⁻, alkaline medium) 2H₂O + O₂

Experimental rate law: **Rate = −d[H₂O₂]/dt = k[H₂O₂][I⁻]**

So the reaction is first order in H₂O₂, first order in I⁻ and second order overall. The accepted mechanism has two steps:

Step 1: H₂O₂ + I⁻ → H₂O + IO⁻ (**slow**)
Step 2: H₂O₂ + IO⁻ → H₂O + I⁻ + O₂ (fast)

Adding them gives the overall equation (IO⁻ cancels, I⁻ is given back). Both steps are bimolecular elementary reactions. Step 1, being slow, is the **rate determining step**, and its rate law k[H₂O₂][I⁻] is exactly the experimental rate law. The species **IO⁻** is formed in one step and used up in the next: it is a **reaction intermediate**, and it does not appear in the overall equation. I⁻ is a catalyst: it is used in step 1 and regenerated in step 2.

**Order versus molecularity.** This is a very common board question.

| Point | Order | Molecularity |
|---|---|---|
| Definition | sum of the powers of the concentration terms in the experimental rate law | number of reacting species colliding simultaneously in an elementary step |
| How found | experimentally | theoretically, from the mechanism (step) |
| Values | 0, 1, 2, 3, fractional (even negative for a species) | always a whole number: 1, 2 or 3; never zero or fractional |
| Applies to | elementary and complex reactions | elementary reactions only; for a complex reaction, each step has its own molecularity and "molecularity of the overall reaction" has no meaning |
| For a complex reaction | given by the slowest (rate determining) step | – |

**Intext Question 3.3** For a reaction, A + B → Product, the rate law is given by r = k[A]^½[B]². What is the order of the reaction?

**Answer** Order = ½ + 2 = **5/2 (2.5)**. (The unit of its rate constant would be mol^(−3/2) L^(3/2) s⁻¹.)

**Intext Question 3.4** The conversion of molecules X to Y follows second order kinetics. If concentration of X is increased to three times, how will it affect the rate of formation of Y?

**Answer** Rate = k[X]². If [X] becomes 3[X], the new rate = k(3[X])² = 9k[X]². The rate of formation of Y becomes **9 times**.

## 3.3 Integrated Rate Equations

The rate law tells us the rate at given concentrations, but the rate itself is hard to measure directly: one would have to draw a tangent to a concentration–time graph. Concentrations, on the other hand, are easy to measure at different times. So we **integrate** the differential rate equation to get a direct relation between **concentration and time**. This **integrated rate equation** also lets us find k from a few measurements. The integrated forms differ for each order; we study only **zero** and **first** order reactions (as the syllabus requires).

### 3.3.1 Zero Order Reactions

In a **zero order** reaction the rate is **proportional to the zeroth power of the reactant concentration**, i.e. it does not depend on concentration at all. For R → P:

Rate = −d[R]/dt = k[R]⁰ = k

So d[R] = −k dt. Integrating both sides:

[R] = −kt + I (I is the constant of integration)

At t = 0, [R] = [R]₀ (initial concentration), so I = [R]₀. Hence

**[R] = −kt + [R]₀**

Rearranging:

**k = ([R]₀ − [R])/t**

The zero order equation [R] = −kt + [R]₀ has the form y = mx + c. A plot of **[R] against t is a straight line with slope −k and intercept [R]₀**. The concentration falls **linearly** with time and reaches zero at t = [R]₀/k.

**Examples of zero order reactions.** Zero order reactions are uncommon and occur under special conditions. Many enzyme-catalysed reactions and reactions on **metal surfaces** are of this type.

1. **Decomposition of gaseous ammonia on a hot platinum surface** at high pressure:

   2NH₃(g) →(1130 K, Pt catalyst) N₂(g) + 3H₂(g)

   Rate = k[NH₃]⁰ = k

   At high pressure the platinum surface is completely covered (saturated) with ammonia molecules. Only the molecules sitting on the surface can react, and their number stays fixed. Raising the pressure further does not put more molecules on the surface, so the rate stays constant: **zero order**. (At low pressure, when the surface is not saturated, the reaction is not zero order.)

2. **Thermal decomposition of HI on a gold surface**: 2HI(g) →(Au) H₂(g) + I₂(g), zero order for the same reason.

3. Photochemical reactions such as H₂(g) + Cl₂(g) →(hν) 2HCl(g), whose rate depends on the intensity of light, not on concentrations (this one is often quoted as zero order).

### 3.3.2 First Order Reactions

In a **first order** reaction the rate is proportional to the **first power** of the reactant concentration. For R → P:

Rate = −d[R]/dt = k[R]

Separating variables: d[R]/[R] = −k dt

Integrating: **ln[R] = −kt + I**

At t = 0, [R] = [R]₀, so I = ln[R]₀. Therefore

**ln[R] = −kt + ln[R]₀**

ln([R]/[R]₀) = −kt, or

**k = (1/t) ln([R]₀/[R])**

**Two-time form.** At time t₁, ln[R]₁ = −kt₁ + ln[R]₀; at t₂, ln[R]₂ = −kt₂ + ln[R]₀. Subtracting:

ln[R]₁ − ln[R]₂ = k(t₂ − t₁), so **k = ln([R]₁/[R]₂)/(t₂ − t₁)**

**Exponential form.** Taking antilogarithms of ln[R] = −kt + ln[R]₀:

**[R] = [R]₀ e⁻ᵏᵗ**

The reactant concentration **decays exponentially**: it falls quickly at first and then more and more slowly, approaching zero but never quite reaching it.

**In common logarithms** (log₁₀; ln x = 2.303 log x), which is how most calculations are done:

**k = (2.303/t) log([R]₀/[R])**

or **log([R]₀/[R]) = kt/2.303**

**Graphs for first order reactions.**

- ln[R] against t is a **straight line with slope −k and intercept ln[R]₀**.
- log([R]₀/[R]) against t is a **straight line through the origin with slope k/2.303**.
- [R] against t is an exponential decay curve.

![First order reaction: (a) ln[R] against t is a straight line of slope −k with intercept ln[R]₀; (b) log([R]₀/[R]) against t is a straight line through the origin with slope k/2.303](diagrams/c12-chemistry/ch03-first-order-linear-plots.svg)

These straight-line plots are the standard test: if ln[R] (or log[R]) against t is linear, the reaction is first order; if [R] against t is linear, it is zero order.

**Examples of first order reactions.**

1. Hydrogenation of ethene: C₂H₄(g) + H₂(g) → C₂H₆(g), Rate = k[C₂H₄].
2. **All natural and artificial radioactive decay** of unstable nuclei, for example
   ²²⁶₈₈Ra → ⁴₂He + ²²²₈₆Rn, Rate = k[Ra]
3. Decomposition of N₂O₅: 2N₂O₅ → 4NO₂ + O₂ (first order in N₂O₅).
4. Decomposition of N₂O: N₂O → N₂ + O (first order in N₂O).

**Example 3.5** The initial concentration of N₂O₅ in the following first order reaction N₂O₅(g) → 2NO₂(g) + ½O₂(g) was 1.24 × 10⁻² mol L⁻¹ at 318 K. The concentration of N₂O₅ after 60 minutes was 0.20 × 10⁻² mol L⁻¹. Calculate the rate constant of the reaction at 318 K.

**Solution**

For a first order reaction, k = (2.303/t) log([R]₀/[R])

k = (2.303/60 min) × log(1.24 × 10⁻²/0.20 × 10⁻²) = (2.303/60) × log 6.2

= (2.303/60) × 0.7924 min⁻¹ = **0.0304 min⁻¹** (= 5.07 × 10⁻⁴ s⁻¹)

### First order gas-phase reactions in terms of pressure

For a gas-phase reaction followed in a closed vessel of fixed volume, it is easier to measure the **total pressure** than concentrations. Consider the typical first order gas-phase reaction

A(g) → B(g) + C(g)

Let p_i be the initial pressure of A and p_t the total pressure at time t. If the pressure of A falls by x atm,

| | A(g) | B(g) | C(g) |
|---|---|---|---|
| At t = 0 | p_i | 0 | 0 |
| At time t | p_i − x | x | x |

Total pressure p_t = (p_i − x) + x + x = p_i + x, so **x = p_t − p_i**.

Pressure of A at time t: p_A = p_i − x = p_i − (p_t − p_i) = **2p_i − p_t**

Since pressure is proportional to concentration (at fixed V and T), [R]₀/[R] can be replaced by p_i/p_A:

**k = (2.303/t) log(p_i/p_A) = (2.303/t) log[p_i/(2p_i − p_t)]**

Always work out the relation for p_A afresh from the stoichiometry of the given reaction, as Example 3.6 shows.

**Example 3.6** The following data were obtained during the first order thermal decomposition of N₂O₅(g) at constant volume:

2N₂O₅(g) → 2N₂O₄(g) + O₂(g)

| S. No. | Time / s | Total pressure / atm |
|---|---|---|
| 1 | 0 | 0.5 |
| 2 | 100 | 0.512 |

Calculate the rate constant.

**Solution**

Let the pressure of N₂O₅ fall by 2x atm (2 mol of N₂O₅ give 2 mol N₂O₄ and 1 mol O₂):

| | 2N₂O₅(g) | 2N₂O₄(g) | O₂(g) |
|---|---|---|---|
| At t = 0 | 0.5 atm | 0 | 0 |
| At time t | 0.5 − 2x | 2x | x |

p_t = (0.5 − 2x) + 2x + x = 0.5 + x, so x = p_t − p_i = p_t − 0.5.

p_(N₂O₅) = 0.5 − 2x = 0.5 − 2(p_t − 0.5) = 1.5 − 2p_t

At t = 100 s: p_(N₂O₅) = 1.5 − 2 × 0.512 = 0.476 atm.

k = (2.303/t) log(p_i/p_A) = (2.303/100 s) × log(0.5/0.476) = (2.303/100) × log 1.0504

= (2.303/100) × 0.02136 s⁻¹ = **4.92 × 10⁻⁴ s⁻¹**

(The book, using a more heavily rounded logarithm, quotes about 4.98 × 10⁻⁴ s⁻¹; either value is accepted. The careful value with log 1.0504 = 0.02136 is 4.92 × 10⁻⁴ s⁻¹.)

### 3.3.3 Half-Life of a Reaction

The **half-life (t½)** of a reaction is the **time in which the concentration of a reactant is reduced to one half of its initial concentration**.

**Zero order.** From k = ([R]₀ − [R])/t, put t = t½ and [R] = [R]₀/2:

k = ([R]₀ − [R]₀/2)/t½, so **t½ = [R]₀/2k**

For a zero order reaction, **t½ is directly proportional to the initial concentration** and inversely proportional to k. Double the starting concentration, and the half-life doubles.

**First order.** From k = (2.303/t) log([R]₀/[R]), put t = t½ and [R] = [R]₀/2:

k = (2.303/t½) log 2 = (2.303 × 0.3010)/t½ = 0.693/t½

**t½ = 0.693/k**

For a first order reaction, **t½ is constant and independent of the initial concentration**. Whether you start with 1 mol L⁻¹ or 0.01 mol L⁻¹, half of it goes in the same time. So [R] falls to ½, ¼, ⅛ … of [R]₀ after t½, 2t½, 3t½ … and after n half-lives the fraction left is (½)ⁿ. Radioactive half-lives are the best-known example.

![Concentration against time: (a) zero order, a straight line of slope −k with t½ = [R]₀/2k; (b) first order, an exponential decay in which every half-life t½ = 0.693/k is the same](diagrams/c12-chemistry/ch03-zero-first-order-concentration-time.svg)

**Example 3.7** A first order reaction is found to have a rate constant k = 5.5 × 10⁻¹⁴ s⁻¹. Find the half-life of the reaction.

**Solution** t½ = 0.693/k = 0.693/(5.5 × 10⁻¹⁴ s⁻¹) = **1.26 × 10¹³ s**.

**Example 3.8** Show that in a first order reaction, the time required for completion of 99.9% is 10 times the half-life (t½) of the reaction.

**Solution**

When 99.9% is complete, [R] = [R]₀ − 0.999[R]₀ = 0.001[R]₀.

t = (2.303/k) log([R]₀/[R]) = (2.303/k) log([R]₀/0.001[R]₀) = (2.303/k) log 10³ = (2.303 × 3)/k = 6.909/k

t½ = 0.693/k, so t/t½ = 6.909/0.693 = **10** (9.97, i.e. 10 to three significant figures). Hence t(99.9%) = 10 t½.

**Summary of integrated rate laws (zero and first order)**

| Order | Reaction type | Differential rate law | Integrated rate law | Straight-line plot | Half-life | Units of k |
|---|---|---|---|---|---|---|
| 0 | R → P | d[R]/dt = −k | kt = [R]₀ − [R] | [R] vs t (slope −k) | [R]₀/2k | conc time⁻¹, e.g. mol L⁻¹ s⁻¹ |
| 1 | R → P | d[R]/dt = −k[R] | [R] = [R]₀e⁻ᵏᵗ, or kt = ln([R]₀/[R]) | ln[R] vs t (slope −k) | ln 2/k = 0.693/k | time⁻¹, e.g. s⁻¹ |

### Pseudo first order reactions

The order of a reaction sometimes changes with conditions. Some reactions involve two reactants and should really be second order, but they behave as **first order** because **one reactant is present in such large excess that its concentration hardly changes** during the reaction. Such reactions are called **pseudo first order reactions**.

**Example: acid hydrolysis of ethyl acetate.**

CH₃COOC₂H₅ + H₂O →(H⁺) CH₃COOH + C₂H₅OH

Suppose 0.01 mol of ethyl acetate is hydrolysed in 10 mol of water.

| | CH₃COOC₂H₅ | H₂O | CH₃COOH | C₂H₅OH |
|---|---|---|---|---|
| t = 0 | 0.01 mol | 10 mol | 0 | 0 |
| t (complete) | 0 mol | 9.99 mol | 0.01 mol | 0.01 mol |

The ester changes from 0.01 to 0 (100% change), but water changes only from 10 to 9.99 mol (a 0.1% change). The concentration of water stays practically constant, so

Rate = k′[CH₃COOC₂H₅][H₂O], and since [H₂O] is constant, **Rate = k[CH₃COOC₂H₅]**, where **k = k′[H₂O]**.

The reaction is second order in principle but **first order in practice**.

**Example: inversion of cane sugar.**

C₁₂H₂₂O₁₁ (cane sugar) + H₂O →(H⁺) C₆H₁₂O₆ (glucose) + C₆H₁₂O₆ (fructose)

Rate = k[C₁₂H₂₂O₁₁], again pseudo first order because water is in large excess. (It is called "inversion" because the direction of rotation of plane-polarised light changes from dextro to laevo as the reaction proceeds.)

**Example 3.9** Hydrolysis of methyl acetate in aqueous solution has been studied by titrating the liberated acetic acid against sodium hydroxide. The concentration of the ester at different times is given below.

| t / min | 0 | 30 | 60 | 90 |
|---|---|---|---|---|
| C / mol L⁻¹ | 0.8500 | 0.8004 | 0.7538 | 0.7096 |

Show that it follows a pseudo first order reaction, as the concentration of water remains nearly constant (55 mol L⁻¹) during the course of the reaction. What is the value of k′ in the equation Rate = k′[CH₃COOCH₃][H₂O]?

**Solution**

For a pseudo first order reaction, k = (2.303/t) log(C₀/C), with C₀ = 0.8500 mol L⁻¹.

| t / min | C / mol L⁻¹ | log(C₀/C) | k / min⁻¹ |
|---|---|---|---|
| 30 | 0.8004 | 0.0261 | 2.004 × 10⁻³ |
| 60 | 0.7538 | 0.0522 | 2.002 × 10⁻³ |
| 90 | 0.7096 | 0.0784 | 2.006 × 10⁻³ |

k comes out constant, so the reaction is (pseudo) first order. Mean k = **2.004 × 10⁻³ min⁻¹**.

Since k = k′[H₂O], k′ = k/[H₂O] = 2.004 × 10⁻³ min⁻¹ / 55 mol L⁻¹ = **3.64 × 10⁻⁵ mol⁻¹ L min⁻¹**.

**Intext Question 3.5** A first order reaction has a rate constant 1.15 × 10⁻³ s⁻¹. How long will 5 g of this reactant take to reduce to 3 g?

**Answer** For first order, the ratio of amounts equals the ratio of concentrations.

t = (2.303/k) log([R]₀/[R]) = (2.303/1.15 × 10⁻³) × log(5/3) = 2002.6 × 0.2218 = **444 s** (about 7.4 min).

**Intext Question 3.6** Time required to decompose SO₂Cl₂ to half of its initial amount is 60 minutes. If the decomposition is a first order reaction, calculate the rate constant of the reaction.

**Answer** k = 0.693/t½ = 0.693/60 min = **1.155 × 10⁻² min⁻¹** (= 1.925 × 10⁻⁴ s⁻¹).

## 3.4 Temperature Dependence of the Rate of a Reaction

Most chemical reactions go faster at higher temperature. Food cooks faster in a pressure cooker (higher boiling point of water), milk lasts longer in a refrigerator, and a glow-stick shines brighter (but for a shorter time) in hot water.

**Rule of thumb:** for a chemical reaction, **a 10 K (10 °C) rise in temperature nearly doubles the rate constant**. The ratio k(T + 10)/k(T) is called the **temperature coefficient** and usually lies between 2 and 3.

### The Arrhenius equation

The temperature dependence of the rate constant is described accurately by the **Arrhenius equation**:

**k = A e^(−Eₐ/RT)**

- **A** = **Arrhenius factor**, also called the **frequency factor** or **pre-exponential factor**. It is a constant specific to the reaction and has the same units as k.
- **Eₐ** = **activation energy**, in J mol⁻¹ (or kJ mol⁻¹).
- **R** = gas constant = 8.314 J K⁻¹ mol⁻¹; T = absolute temperature.

### Activation energy and the activated complex

According to Arrhenius, a reaction can take place only when a molecule of reactant gains enough energy to form an **unstable intermediate**, the **activated complex**, which then breaks up to form products. Consider

H₂(g) + I₂(g) → 2HI(g)

As H₂ and I₂ approach, the H–H and I–I bonds start to break while two new H–I bonds start to form. At the top of the energy path there is a short-lived arrangement with all four atoms loosely joined (H₂···I₂, the activated complex). It exists only for a very short time and then breaks up to give two molecules of HI.

The **energy required to form this intermediate activated complex** is the **activation energy, Eₐ**. In a potential-energy diagram, Eₐ is the height of the energy barrier above the reactants. A reaction releases energy if the products lie lower than the reactants (exothermic, ΔH < 0), but **even an exothermic reaction must first climb the barrier**. That is why a match does not light until it is struck: striking supplies the activation energy.

![Potential energy against reaction coordinate: reactants climb an energy barrier Eₐ to the activated complex and then fall to the products; a catalyst gives a lower barrier Eₐ′ but the same ΔH](diagrams/c12-chemistry/ch03-energy-profile-catalyst.svg)

The same diagram applies to the reverse reaction: its activation energy is Eₐ(reverse) = Eₐ(forward) − ΔH. For an exothermic reaction the reverse barrier is larger.

### Why temperature increases the rate: Maxwell–Boltzmann distribution

In a sample of gas, not all molecules have the same kinetic energy. Using statistics, **Ludwig Boltzmann and James Clerk Maxwell** worked out how the kinetic energy is distributed. A plot of the **fraction of molecules (N_E/N_T)** having a given kinetic energy **E**, against E, is the **Maxwell–Boltzmann distribution curve**:

- It starts at zero, rises to a peak and then falls off slowly at high energy.
- The **peak** corresponds to the **most probable kinetic energy**, the energy possessed by the largest fraction of molecules.
- Only a small fraction of molecules have very high or very low energies.

When the temperature is raised (from t to t + 10):

- the **peak shifts towards higher energy** and becomes **lower**, and the curve **broadens**: more molecules now have high energies;
- the **total area under the curve stays the same**, because it represents the total number of molecules, which is unchanged.

![Maxwell–Boltzmann distribution of kinetic energy at temperatures t and t + 10: at the higher temperature the curve flattens and shifts right, and the shaded area beyond Eₐ (molecules able to react) becomes larger](diagrams/c12-chemistry/ch03-maxwell-boltzmann-two-temperatures.svg)

Only molecules with energy **equal to or greater than Eₐ** can react. The fraction of such molecules is the area under the curve to the right of Eₐ. On raising the temperature by 10 K, this shaded area roughly **doubles**, so the number of effective collisions and hence the **rate roughly doubles**. That is the molecular explanation of the "doubling for 10 K" rule.

**Meaning of e^(−Eₐ/RT).** In the Arrhenius equation, the factor **e^(−Eₐ/RT)** is the **fraction of molecules that have kinetic energy equal to or greater than Eₐ**. Raising T or lowering Eₐ makes this fraction larger, so k becomes larger. As Eₐ → 0 or T → ∞, e^(−Eₐ/RT) → 1 and k → A.

### Logarithmic form and the Arrhenius plot

Taking natural logarithms of k = A e^(−Eₐ/RT):

**ln k = −Eₐ/RT + ln A**

This is the equation of a straight line (y = mx + c) with y = ln k and x = 1/T. A plot of **ln k against 1/T is a straight line with slope −Eₐ/R and intercept ln A**. So Eₐ and A can both be found from rate constants measured at several temperatures. (Using log k, the slope is −Eₐ/(2.303R).)

![Arrhenius plot: ln k against 1/T is a straight line with slope −Eₐ/R and intercept ln A](diagrams/c12-chemistry/ch03-arrhenius-plot.svg)

### Rate constants at two temperatures

At T₁: ln k₁ = −Eₐ/RT₁ + ln A

At T₂: ln k₂ = −Eₐ/RT₂ + ln A

(A is taken as constant over this range.) Subtracting the first from the second:

ln k₂ − ln k₁ = Eₐ/RT₁ − Eₐ/RT₂

ln(k₂/k₁) = (Eₐ/R)(1/T₁ − 1/T₂)

**log(k₂/k₁) = [Eₐ/(2.303R)] × [(T₂ − T₁)/(T₁T₂)]**

This is the most-used formula of the chapter. With R = 8.314 J K⁻¹ mol⁻¹, Eₐ comes out in J mol⁻¹.

**Example 3.10** The rate constants of a reaction at 500 K and 700 K are 0.02 s⁻¹ and 0.07 s⁻¹ respectively. Calculate the values of Eₐ and A.

**Solution**

log(k₂/k₁) = [Eₐ/(2.303R)] × [(T₂ − T₁)/(T₁T₂)]

log(0.07/0.02) = [Eₐ/(2.303 × 8.314 J K⁻¹ mol⁻¹)] × [(700 − 500)/(700 × 500)]

log 3.5 = 0.544 = Eₐ × 5.714 × 10⁻⁴ / 19.15

Eₐ = 0.544 × 19.15/5.714 × 10⁻⁴ = **18 230 J mol⁻¹ ≈ 18.23 kJ mol⁻¹**

For A, use k = A e^(−Eₐ/RT) at 500 K:

0.02 = A e^(−18230/(8.314 × 500)) = A e^(−4.385)

A = 0.02/e^(−4.385) = 0.02 × 80.3 = **1.61 s⁻¹** (same unit as k). Using 700 K gives the same value, a useful check.

**Example 3.11** The first order rate constant for the decomposition of ethyl iodide by the reaction C₂H₅I(g) → C₂H₄(g) + HI(g) at 600 K is 1.60 × 10⁻⁵ s⁻¹. Its energy of activation is 209 kJ mol⁻¹. Calculate the rate constant of the reaction at 700 K.

**Solution**

log k₂ − log k₁ = [Eₐ/(2.303R)] × [(T₂ − T₁)/(T₁T₂)]

log k₂ = log(1.60 × 10⁻⁵) + [209 000/(2.303 × 8.314)] × [(700 − 600)/(700 × 600)]

= (−4.796) + 10 915 × 2.381 × 10⁻⁴ = −4.796 + 2.599 = −2.197

k₂ = antilog(−2.197) = **6.36 × 10⁻³ s⁻¹**

A 100 K rise has increased k about 400 times, because Eₐ is large.

### 3.4.1 Effect of Catalyst

A **catalyst** is a substance that **alters the rate of a reaction without itself undergoing any permanent chemical change**. For example, MnO₂ speeds up the decomposition of potassium chlorate:

2KClO₃ →(MnO₂) 2KCl + 3O₂

The MnO₂ is recovered unchanged in mass and composition at the end. (A substance that **reduces** the rate is called an **inhibitor**, not a catalyst. A substance that increases the activity of a catalyst is a **promoter**.)

**How a catalyst works: intermediate complex theory.** The catalyst takes part in the reaction by forming **temporary bonds with the reactants**, giving an **intermediate complex**. This complex has only a short existence and **decomposes to give the products and regenerate the catalyst**. In effect the catalyst provides **an alternate pathway (reaction mechanism) with a lower activation energy** (Eₐ′ < Eₐ in the energy diagram above). With a lower barrier, a larger fraction of molecules has enough energy (e^(−Eₐ′/RT) > e^(−Eₐ/RT)), so the rate increases.

**Important features of a catalyst:**

1. **A small amount of catalyst can catalyse a large amount of reactants**, because it is regenerated each cycle.
2. **A catalyst does not alter the Gibbs energy, ΔG, of a reaction.** The reactants and products are the same, so the energy difference between them (and ΔH) is unchanged. The catalyst only lowers the hill between them.
3. **It catalyses only spontaneous reactions** (ΔG < 0). It cannot make a non-spontaneous reaction happen.
4. **It does not change the equilibrium constant**; it helps equilibrium to be **reached faster** by lowering the activation energy of the forward and the backward reactions by the **same amount**, so both are speeded up equally.

## 3.5 Collision Theory of Chemical Reactions

The Arrhenius equation tells us how k depends on T, but not *why* molecules react. **Collision theory**, developed by **Max Trautz and William Lewis (1916–18)**, gives a molecular picture, based on the kinetic theory of gases.

**Assumptions:**

1. Reactant molecules are treated as **hard spheres**.
2. **A reaction occurs only when molecules collide** with each other.
3. The number of collisions per second per unit volume of the reaction mixture is the **collision frequency, Z**.

**Two barriers to reaction.** Not every collision produces products. A collision is **effective** only if both conditions are met:

1. **Energy barrier (threshold energy).** The colliding molecules must have a combined energy **at least equal to a certain minimum, the threshold energy**. **Activation energy = threshold energy − energy the molecules already possess.** Molecules with energy ≥ threshold energy are the ones counted by the factor e^(−Eₐ/RT).
2. **Orientation barrier.** The molecules must collide with the **proper orientation**, so that the old bonds can break and the new ones form at the right atoms.

**Example of orientation.** In the formation of methanol from bromomethane:

CH₃Br + OH⁻ → CH₃OH + Br⁻

The OH⁻ must strike the carbon atom from the side **opposite to the bromine** (back-side attack). If OH⁻ hits the bromine end, or the H atoms, no product forms however energetic the collision. Only a properly oriented collision leads to the formation of CH₃OH and Br⁻.

**Rate expression from collision theory.** For a bimolecular elementary reaction A + B → Products:

**Rate = Z_AB e^(−Eₐ/RT)**

where Z_AB is the collision frequency of A and B, and e^(−Eₐ/RT) is the fraction of molecules with energy ≥ Eₐ. Comparing with the Arrhenius equation (k = A e^(−Eₐ/RT)), the factor **A is related to the collision frequency**.

Even this over-estimates the rate for most reactions, because it ignores orientation. Introducing the **probability or steric factor, P**, which accounts for the fraction of collisions with proper orientation:

**Rate = P Z_AB e^(−Eₐ/RT)**

**Effective collisions** are those in which the molecules have **sufficient kinetic energy (≥ threshold) and proper orientation**. Only these lead to products. Thus collision theory says that the rate depends on the collision frequency **and** on the fraction of collisions that are effective.

**Limitation.** Collision theory treats atoms and molecules as hard spheres and ignores their structure. It works well for simple molecules but is less satisfactory for complex molecules. (Only the elementary idea of collision theory is in the syllabus; no derivation of Z_AB is needed.)

**Intext Question 3.7** What will be the effect of temperature on rate constant?

**Answer** The rate constant **increases** with temperature. For most reactions, k nearly **doubles for every 10 K rise** in temperature. Quantitatively the dependence is given by the Arrhenius equation, k = A e^(−Eₐ/RT): as T increases, Eₐ/RT decreases, so e^(−Eₐ/RT) (the fraction of molecules with energy ≥ Eₐ) increases and k increases.

**Intext Question 3.8** The rate of the chemical reaction doubles for an increase of 10 K in absolute temperature from 298 K. Calculate Eₐ.

**Answer** k₂/k₁ = 2, T₁ = 298 K, T₂ = 308 K.

log 2 = [Eₐ/(2.303 × 8.314)] × [10/(298 × 308)]

Eₐ = 2.303 × 8.314 × 0.3010 × 298 × 308/10 = **52 900 J mol⁻¹ ≈ 52.9 kJ mol⁻¹**

**Intext Question 3.9** The activation energy for the reaction 2HI(g) → H₂ + I₂(g) is 209.5 kJ mol⁻¹ at 581 K. Calculate the fraction of molecules of reactants having energy equal to or greater than activation energy.

**Answer** Fraction x = e^(−Eₐ/RT), so log x = −Eₐ/(2.303RT).

log x = −209 500/(2.303 × 8.314 × 581) = −18.832

x = antilog(−18.832) = **1.47 × 10⁻¹⁹**

So only about 1 molecule in 7 × 10¹⁸ has enough energy to react at this temperature.

## Summary

1. **Chemical kinetics** studies the rates of reactions, the factors affecting them and their mechanisms. Thermodynamics tells whether a reaction is feasible; kinetics tells how fast it goes.
2. **Rate of reaction** = change in concentration of a reactant or product per unit time. For aA + bB → cC + dD, Rate = −(1/a)d[A]/dt = −(1/b)d[B]/dt = (1/c)d[C]/dt = (1/d)d[D]/dt. Unit: mol L⁻¹ s⁻¹ (atm s⁻¹ for gases).
3. **Average rate** = −Δ[R]/Δt over an interval (slope of a chord); **instantaneous rate** = −d[R]/dt at an instant (slope of the tangent).
4. Rate depends on **concentration, temperature and catalyst** (also nature of reactants, surface area, light).
5. **Rate law:** Rate = k[A]ˣ[B]ʸ, found **experimentally**; x and y need not equal the stoichiometric coefficients. **k** is the rate constant, the rate at unit concentrations; it depends on temperature and catalyst, not on concentration.
6. **Order** = x + y, the sum of the powers in the rate law; it may be 0, 1, 2, 3 or fractional. Units of k: (mol L⁻¹)¹⁻ⁿ s⁻¹.
7. **Molecularity** = number of species colliding simultaneously in an **elementary** step; always 1, 2 or 3. For a **complex** reaction, the order is set by the slowest, **rate determining step**; molecularity of the overall reaction has no meaning.
8. **Zero order:** [R] = [R]₀ − kt; k = ([R]₀ − [R])/t; t½ = [R]₀/2k. Examples: NH₃ on hot Pt at high pressure, HI on gold.
9. **First order:** k = (2.303/t) log([R]₀/[R]); [R] = [R]₀e⁻ᵏᵗ; t½ = 0.693/k, independent of [R]₀. Examples: radioactive decay, N₂O₅ decomposition, hydrogenation of ethene. For a gas reaction A(g) → B(g) + C(g), k = (2.303/t) log[p_i/(2p_i − p_t)].
10. **Pseudo first order** reactions are bimolecular reactions that behave as first order because one reactant (usually water) is in large excess: hydrolysis of esters, inversion of cane sugar.
11. A 10 K rise nearly doubles k. **Arrhenius equation:** k = A e^(−Eₐ/RT); ln k = ln A − Eₐ/RT; log(k₂/k₁) = [Eₐ/(2.303R)][(T₂ − T₁)/(T₁T₂)].
12. **Activation energy** is the energy needed to form the **activated complex**. e^(−Eₐ/RT) is the fraction of molecules with energy ≥ Eₐ. The **Maxwell–Boltzmann** curve flattens and shifts to higher energy as T rises, increasing the fraction above Eₐ.
13. A **catalyst** provides an alternate path of **lower Eₐ**; it does not change ΔG, ΔH or K, catalyses only spontaneous reactions, and speeds up forward and backward reactions equally.
14. **Collision theory:** Rate = P Z_AB e^(−Eₐ/RT). Only **effective collisions** (enough energy and proper orientation) lead to products.

## Key formulas

| Quantity | Formula | Notes |
|---|---|---|
| Average rate | r_av = −Δ[R]/Δt = Δ[P]/Δt | mol L⁻¹ s⁻¹ |
| Instantaneous rate | r = −d[R]/dt = d[P]/dt | slope of tangent |
| Rate with coefficients | Rate = −(1/a)d[A]/dt = (1/c)d[C]/dt | divide by coefficient |
| Rate law | Rate = k[A]ˣ[B]ʸ | order n = x + y |
| Units of k | (mol L⁻¹)¹⁻ⁿ s⁻¹ | zero: mol L⁻¹ s⁻¹; first: s⁻¹; second: mol⁻¹ L s⁻¹ |
| Zero order | [R] = [R]₀ − kt; k = ([R]₀ − [R])/t | t½ = [R]₀/2k |
| First order | k = (2.303/t) log([R]₀/[R]); [R] = [R]₀e⁻ᵏᵗ | t½ = 0.693/k |
| First order, two times | k = 2.303 log([R]₁/[R]₂)/(t₂ − t₁) | |
| First order, gas A → B + C | k = (2.303/t) log[p_i/(2p_i − p_t)] | rederive p_A for other stoichiometry |
| Fraction left after n half-lives | (½)ⁿ | first order only |
| Pseudo first order | k = k′[H₂O] | water in excess |
| Arrhenius | k = A e^(−Eₐ/RT); ln k = ln A − Eₐ/RT | plot ln k vs 1/T, slope −Eₐ/R |
| Two temperatures | log(k₂/k₁) = [Eₐ/(2.303R)][(T₂ − T₁)/(T₁T₂)] | R = 8.314 J K⁻¹ mol⁻¹ |
| Fraction with E ≥ Eₐ | x = e^(−Eₐ/RT) | |
| Collision theory | Rate = P Z_AB e^(−Eₐ/RT) | P = steric factor |

## Common mistakes

- **Forgetting to divide by the stoichiometric coefficient.** In 2N₂O₅ → 4NO₂ + O₂, the rate of reaction is −½ d[N₂O₅]/dt, not −d[N₂O₅]/dt.
- **Reading the order from the balanced equation.** The order comes from experiment. For 2H₂O₂ → 2H₂O + O₂ (with I⁻), the order is 2 because Rate = k[H₂O₂][I⁻], not because of the coefficient 2.
- **Calling molecularity zero or fractional.** Only order can be zero or fractional. Molecularity is always a whole number (1, 2 or 3) and applies only to elementary steps.
- **Mixing ln and log.** k = (1/t) ln([R]₀/[R]) = (2.303/t) log([R]₀/[R]). Never use 2.303 with ln.
- **Inverting the ratio.** It is log([R]₀/[R]) (initial over remaining), which is positive. log([R]/[R]₀) gives a negative k.
- **Using percentage reacted instead of remaining.** If 30% has reacted, [R] = 70% of [R]₀, so the ratio is 100/70, not 100/30.
- **Wrong pressure of reactant in gas problems.** Write the stoichiometry table each time. For A → B + C, p_A = 2p_i − p_t; for 2N₂O₅ → 2N₂O₄ + O₂, p_A = 3p_i − 2p_t.
- **Using °C in the Arrhenius equation.** T must be in kelvin. Also, take Eₐ in J mol⁻¹ when R = 8.314 J K⁻¹ mol⁻¹.
- **Saying a catalyst changes ΔH, ΔG or the equilibrium constant.** It changes only the path and Eₐ (and so the time taken to reach equilibrium).
- **Thinking zero order means "no reaction".** A zero order reaction proceeds at a constant rate, independent of concentration.
- **Writing the half-life of a zero order reaction as constant.** Only first order half-lives are independent of [R]₀; zero order t½ = [R]₀/2k changes with [R]₀.

## NCERT exercise solutions

**3.1** From the rate expression for the following reactions, determine their order of reaction and the dimensions of the rate constants.
(i) 3NO(g) → N₂O(g); Rate = k[NO]²
(ii) H₂O₂(aq) + 3I⁻(aq) + 2H⁺ → 2H₂O(l) + I₃⁻; Rate = k[H₂O₂][I⁻]
(iii) CH₃CHO(g) → CH₄(g) + CO(g); Rate = k[CH₃CHO]^(3/2)
(iv) C₂H₅Cl(g) → C₂H₄(g) + HCl(g); Rate = k[C₂H₅Cl]

Units of k = (mol L⁻¹ s⁻¹)/(mol L⁻¹)ⁿ.

| | Order | Units of k |
|---|---|---|
| (i) | 2 | (mol L⁻¹ s⁻¹)/(mol L⁻¹)² = **mol⁻¹ L s⁻¹** |
| (ii) | 1 + 1 = 2 | **mol⁻¹ L s⁻¹** |
| (iii) | 3/2 | (mol L⁻¹ s⁻¹)/(mol L⁻¹)^(3/2) = **mol^(−½) L^½ s⁻¹** |
| (iv) | 1 | **s⁻¹** |

(Note how in (i) and (ii) the order has nothing to do with the coefficients 3 or 1 + 3 + 2.)

**3.2** For the reaction 2A + B → A₂B, the rate = k[A][B]² with k = 2.0 × 10⁻⁶ mol⁻² L² s⁻¹. Calculate the initial rate of the reaction when [A] = 0.1 mol L⁻¹, [B] = 0.2 mol L⁻¹. Calculate the rate of reaction after [A] is reduced to 0.06 mol L⁻¹.

Initial rate = k[A][B]² = 2.0 × 10⁻⁶ × 0.1 × (0.2)² = **8.0 × 10⁻⁹ mol L⁻¹ s⁻¹**.

When [A] falls to 0.06, A used = 0.1 − 0.06 = 0.04 mol L⁻¹. From the equation, 2 mol A react with 1 mol B, so B used = 0.04/2 = 0.02 mol L⁻¹, and [B] = 0.2 − 0.02 = 0.18 mol L⁻¹.

Rate = 2.0 × 10⁻⁶ × 0.06 × (0.18)² = 2.0 × 10⁻⁶ × 0.06 × 0.0324 = **3.89 × 10⁻⁹ mol L⁻¹ s⁻¹**.

**3.3** The decomposition of NH₃ on platinum surface is zero order reaction. What are the rates of production of N₂ and H₂ if k = 2.5 × 10⁻⁴ mol L⁻¹ s⁻¹?

2NH₃ → N₂ + 3H₂. Rate = −½ d[NH₃]/dt = d[N₂]/dt = ⅓ d[H₂]/dt.

Zero order: Rate = k[NH₃]⁰ = k = 2.5 × 10⁻⁴ mol L⁻¹ s⁻¹.

Rate of production of N₂ = d[N₂]/dt = **2.5 × 10⁻⁴ mol L⁻¹ s⁻¹**
Rate of production of H₂ = d[H₂]/dt = 3 × 2.5 × 10⁻⁴ = **7.5 × 10⁻⁴ mol L⁻¹ s⁻¹**

(Some prints give the unit of k as mol⁻¹ L s⁻¹; for a zero order reaction the correct unit is mol L⁻¹ s⁻¹.)

**3.4** The decomposition of dimethyl ether leads to the formation of CH₄, H₂ and CO and the reaction rate is given by Rate = k[CH₃OCH₃]^(3/2). The rate of reaction is followed by increase in pressure in a closed vessel, so the rate can also be expressed in terms of the partial pressure of dimethyl ether, i.e., Rate = k(p_CH₃OCH₃)^(3/2). If the pressure is measured in bar and time in minutes, then what are the units of rate and rate constants?

CH₃OCH₃(g) → CH₄(g) + H₂(g) + CO(g)

Rate = change of pressure per unit time: unit **bar min⁻¹**.

k = Rate/(p)^(3/2) = (bar min⁻¹)/(bar)^(3/2) = **bar^(−½) min⁻¹**.

**3.5** Mention the factors that affect the rate of a chemical reaction.

1. **Concentration of reactants** (pressure for gases): rate generally increases with concentration, as given by the rate law.
2. **Temperature**: rate increases with temperature, nearly doubling for every 10 K rise (Arrhenius equation).
3. **Catalyst**: lowers the activation energy by giving an alternate path, so the rate increases.
4. **Nature of reactants**: ionic reactions are very fast; reactions needing many covalent bonds to be broken are slower.
5. **Surface area** of solid reactants: finely divided solids react faster.
6. **Radiation (light)**: photochemical reactions such as H₂ + Cl₂ → 2HCl go faster in light.

**3.6** A reaction is second order with respect to a reactant. How is the rate of reaction affected if the concentration of the reactant is (i) doubled (ii) reduced to half?

Rate = k[A]².
(i) [A] → 2[A]: Rate′ = k(2[A])² = 4k[A]², so the rate becomes **4 times**.
(ii) [A] → [A]/2: Rate′ = k([A]/2)² = ¼ k[A]², so the rate becomes **one-fourth**.

**3.7** What is the effect of temperature on the rate constant of a reaction? How can this effect of temperature on rate constant be represented quantitatively?

The rate constant **increases with rise in temperature**; for most reactions it becomes nearly **double for every 10 K rise**. This is because at higher temperature a larger fraction of molecules has energy equal to or greater than the activation energy (the Maxwell–Boltzmann curve shifts to higher energies), so there are more effective collisions.

Quantitatively it is represented by the **Arrhenius equation**:

k = A e^(−Eₐ/RT), or ln k = ln A − Eₐ/RT

where A is the frequency factor and Eₐ the activation energy. For two temperatures:

log(k₂/k₁) = [Eₐ/(2.303R)] × [(T₂ − T₁)/(T₁T₂)]

A graph of ln k against 1/T is a straight line of slope −Eₐ/R.

**3.8** In a pseudo first order hydrolysis of ester in water, the following results were obtained:

| t / s | 0 | 30 | 60 | 90 |
|---|---|---|---|---|
| [Ester] / mol L⁻¹ | 0.55 | 0.31 | 0.17 | 0.085 |

(i) Calculate the average rate of reaction between the time interval 30 to 60 seconds.
(ii) Calculate the pseudo first order rate constant for the hydrolysis of ester.

(i) r_av = −Δ[Ester]/Δt = −(0.17 − 0.31)/(60 − 30) = 0.14/30 = **4.67 × 10⁻³ mol L⁻¹ s⁻¹**.

(ii) k = (2.303/t) log([R]₀/[R]), with [R]₀ = 0.55:

| t / s | [Ester] | log(0.55/[Ester]) | k / s⁻¹ |
|---|---|---|---|
| 30 | 0.31 | 0.2490 | 1.91 × 10⁻² |
| 60 | 0.17 | 0.5099 | 1.96 × 10⁻² |
| 90 | 0.085 | 0.8110 | 2.08 × 10⁻² |

Average pseudo first order rate constant **k ≈ 1.98 × 10⁻² s⁻¹**.

**3.9** A reaction is first order in A and second order in B.
(i) Write the differential rate equation.
(ii) How is the rate affected on increasing the concentration of B three times?
(iii) How is the rate affected when the concentrations of both A and B are doubled?

(i) **−d[R]/dt = k[A][B]²** (rate = k[A]¹[B]²).
(ii) [B] → 3[B]: Rate′ = k[A](3[B])² = 9k[A][B]². The rate becomes **9 times**.
(iii) Both doubled: Rate′ = k(2[A])(2[B])² = 8k[A][B]². The rate becomes **8 times**.

**3.10** In a reaction between A and B, the initial rate of reaction (r₀) was measured for different initial concentrations of A and B as given below:

| | Exp. 1 | Exp. 2 | Exp. 3 |
|---|---|---|---|
| A / mol L⁻¹ | 0.20 | 0.20 | 0.40 |
| B / mol L⁻¹ | 0.30 | 0.10 | 0.05 |
| r₀ / mol L⁻¹ s⁻¹ | 5.07 × 10⁻⁵ | 5.07 × 10⁻⁵ | 1.43 × 10⁻⁴ |

What is the order of the reaction with respect to A and B?

Let r₀ = k[A]ˣ[B]ʸ.

Exp. 1: 5.07 × 10⁻⁵ = k(0.20)ˣ(0.30)ʸ … (1)
Exp. 2: 5.07 × 10⁻⁵ = k(0.20)ˣ(0.10)ʸ … (2)
Exp. 3: 1.43 × 10⁻⁴ = k(0.40)ˣ(0.05)ʸ … (3)

Divide (1) by (2): 1 = (0.30/0.10)ʸ = 3ʸ, so **y = 0**.

Divide (3) by (2), with y = 0: 1.43 × 10⁻⁴/5.07 × 10⁻⁵ = (0.40/0.20)ˣ → 2.82 = 2ˣ

x = log 2.82/log 2 = 0.4502/0.3010 = 1.496 ≈ **1.5**

Order with respect to A = **1.5**, with respect to B = **zero**. (Rate = k[A]^(3/2)[B]⁰; overall order 1.5.)

**3.11** The following results have been obtained during the kinetic studies of the reaction 2A + B → C + D:

| Experiment | [A] / mol L⁻¹ | [B] / mol L⁻¹ | Initial rate of formation of D / mol L⁻¹ min⁻¹ |
|---|---|---|---|
| I | 0.1 | 0.1 | 6.0 × 10⁻³ |
| II | 0.3 | 0.2 | 7.2 × 10⁻² |
| III | 0.3 | 0.4 | 2.88 × 10⁻¹ |
| IV | 0.4 | 0.1 | 2.40 × 10⁻² |

Determine the rate law and the rate constant for the reaction.

Let Rate = k[A]ˣ[B]ʸ.

III ÷ II ([A] fixed at 0.3): 2.88 × 10⁻¹/7.2 × 10⁻² = 4 = (0.4/0.2)ʸ = 2ʸ, so **y = 2**.

IV ÷ I ([B] fixed at 0.1): 2.40 × 10⁻²/6.0 × 10⁻³ = 4 = (0.4/0.1)ˣ = 4ˣ, so **x = 1**.

Rate law: **Rate = k[A][B]²** (third order overall).

From Exp. I: k = 6.0 × 10⁻³/(0.1 × 0.1²) = 6.0 × 10⁻³/10⁻³ = **6.0 mol⁻² L² min⁻¹**. (Experiments II, III and IV give the same value, 6.0, confirming the rate law.)

**3.12** The reaction between A and B is first order with respect to A and zero order with respect to B. Fill in the blanks in the following table:

| Experiment | [A] / mol L⁻¹ | [B] / mol L⁻¹ | Initial rate / mol L⁻¹ min⁻¹ |
|---|---|---|---|
| I | 0.1 | 0.1 | 2.0 × 10⁻² |
| II | – | 0.2 | 4.0 × 10⁻² |
| III | 0.4 | 0.4 | – |
| IV | – | 0.2 | 2.0 × 10⁻² |

Rate = k[A][B]⁰ = k[A].

From I: k = 2.0 × 10⁻²/0.1 = **0.2 min⁻¹**.

- II: [A] = Rate/k = 4.0 × 10⁻²/0.2 = **0.2 mol L⁻¹**
- III: Rate = 0.2 × 0.4 = **8.0 × 10⁻² mol L⁻¹ min⁻¹**
- IV: [A] = 2.0 × 10⁻²/0.2 = **0.1 mol L⁻¹**

**3.13** Calculate the half-life of a first order reaction from their rate constants given below:
(i) 200 s⁻¹ (ii) 2 min⁻¹ (iii) 4 years⁻¹

t½ = 0.693/k.
(i) 0.693/200 = **3.47 × 10⁻³ s**
(ii) 0.693/2 = **0.347 min** (≈ 20.8 s)
(iii) 0.693/4 = **0.173 years**

**3.14** The half-life for radioactive decay of ¹⁴C is 5730 years. An archaeological artifact containing wood had only 80% of the ¹⁴C found in a living tree. Estimate the age of the sample.

Radioactive decay is first order. k = 0.693/5730 = 1.209 × 10⁻⁴ year⁻¹.

t = (2.303/k) log([R]₀/[R]) = (2.303/1.209 × 10⁻⁴) × log(100/80) = 19 042 × 0.0969

**t ≈ 1845 years** (about 1.8 × 10³ years).

**3.15** The experimental data for decomposition of N₂O₅, 2N₂O₅ → 4NO₂ + O₂, in gas phase at 318 K are given below:

| t / s | 0 | 400 | 800 | 1200 | 1600 | 2000 | 2400 | 2800 | 3200 |
|---|---|---|---|---|---|---|---|---|---|
| 10² × [N₂O₅] / mol L⁻¹ | 1.63 | 1.36 | 1.14 | 0.93 | 0.78 | 0.64 | 0.53 | 0.43 | 0.35 |

(i) Plot [N₂O₅] against t. (ii) Find the half-life period for the reaction. (iii) Draw a graph between log[N₂O₅] and t. (iv) What is the rate law? (v) Calculate the rate constant. (vi) Calculate the half-life period from k and compare it with (ii).

(i) Plotting [N₂O₅] (y-axis) against t (x-axis) gives a smooth curve that falls steeply at first and then flattens: an **exponential decay**, typical of a first order reaction.

(ii) Half of the initial concentration = 1.63 × 10⁻²/2 = 0.815 × 10⁻² mol L⁻¹. Reading the curve, this concentration is reached at about **t½ ≈ 1450–1500 s** (it lies between the values at 1200 s and 1600 s; interpolation gives about 1500 s).

(iii) Values of log[N₂O₅] (with [N₂O₅] in mol L⁻¹):

| t / s | 0 | 400 | 800 | 1200 | 1600 | 2000 | 2400 | 2800 | 3200 |
|---|---|---|---|---|---|---|---|---|---|
| log[N₂O₅] | −1.788 | −1.866 | −1.943 | −2.032 | −2.108 | −2.194 | −2.276 | −2.367 | −2.456 |

Plotting log[N₂O₅] against t gives a **straight line** with a negative slope.

(iv) Since log[N₂O₅] against t is linear, the reaction is **first order**: **Rate = k[N₂O₅]**.

(v) Slope of the line (best fit) = −2.08 × 10⁻⁴ s⁻¹ = −k/2.303, so

k = 2.303 × 2.08 × 10⁻⁴ = **4.80 × 10⁻⁴ s⁻¹**

(Check with two points: (−2.456 + 1.788)/3200 = −2.09 × 10⁻⁴ s⁻¹, giving k ≈ 4.81 × 10⁻⁴ s⁻¹.)

(vi) t½ = 0.693/k = 0.693/4.80 × 10⁻⁴ = **1444 s** (≈ 1440 s). This agrees closely with the graphical value from (ii); the small difference is due to reading the graph.

**3.16** The rate constant for a first order reaction is 60 s⁻¹. How much time will it take to reduce the initial concentration of the reactant to its 1/16th value?

t = (2.303/k) log([R]₀/[R]) = (2.303/60) × log 16 = 0.03838 × 1.204 = **4.62 × 10⁻² s**.

(Shortcut: 1/16 = (½)⁴, so t = 4t½ = 4 × 0.693/60 = 4.62 × 10⁻² s.)

**3.17** During nuclear explosion, one of the products is ⁹⁰Sr with half-life of 28.1 years. If 1 μg of ⁹⁰Sr was absorbed in the bones of a newly born baby instead of calcium, how much of it will remain after 10 years and 60 years if it is not lost metabolically?

k = 0.693/28.1 = 2.466 × 10⁻² year⁻¹.

**After 10 years:** log([R]₀/[R]) = kt/2.303 = (2.466 × 10⁻² × 10)/2.303 = 0.1071
[R]₀/[R] = antilog 0.1071 = 1.280, so [R] = 1/1.280 = **0.781 μg**.

**After 60 years:** log([R]₀/[R]) = (2.466 × 10⁻² × 60)/2.303 = 0.6425
[R]₀/[R] = antilog 0.6425 = 4.39, so [R] = 1/4.39 = **0.228 μg**.

**3.18** For a first order reaction, show that time required for 99% completion is twice the time required for the completion of 90% of reaction.

99% completion: [R] = 0.01[R]₀. t₉₉ = (2.303/k) log(100/1) = (2.303/k) × 2

90% completion: [R] = 0.10[R]₀. t₉₀ = (2.303/k) log(100/10) = (2.303/k) × 1

t₉₉/t₉₀ = 2/1, so **t₉₉ = 2 × t₉₀**. Hence proved.

**3.19** A first order reaction takes 40 min for 30% decomposition. Calculate t½.

After 30% decomposition, 70% remains: [R] = 0.70[R]₀.

k = (2.303/40) log(100/70) = (2.303/40) × 0.1549 = 8.92 × 10⁻³ min⁻¹

t½ = 0.693/k = 0.693/8.92 × 10⁻³ = **77.7 min**.

**3.20** For the decomposition of azoisopropane to hexane and nitrogen at 543 K, the following data are obtained.

| t / s | 0 | 360 | 720 |
|---|---|---|---|
| P / mm Hg | 35.0 | 54.0 | 63.0 |

Calculate the rate constant.

(CH₃)₂CHN=NCH(CH₃)₂(g) → N₂(g) + C₆H₁₄(g)

| | Azoisopropane | N₂ | C₆H₁₄ |
|---|---|---|---|
| t = 0 | p_i | 0 | 0 |
| t | p_i − x | x | x |

p_t = p_i + x, so x = p_t − p_i and p_A = p_i − x = 2p_i − p_t.

k = (2.303/t) log[p_i/(2p_i − p_t)], with p_i = 35.0 mm Hg, 2p_i = 70.0 mm Hg.

At t = 360 s: p_A = 70.0 − 54.0 = 16.0 mm Hg.
k = (2.303/360) log(35.0/16.0) = (2.303/360) × 0.3400 = **2.175 × 10⁻³ s⁻¹**

At t = 720 s: p_A = 70.0 − 63.0 = 7.0 mm Hg.
k = (2.303/720) log(35.0/7.0) = (2.303/720) × 0.6990 = **2.236 × 10⁻³ s⁻¹**

Average k = (2.175 + 2.236)/2 × 10⁻³ = **2.20 × 10⁻³ s⁻¹**.

**3.21** The following data were obtained during the first order thermal decomposition of SO₂Cl₂ at a constant volume: SO₂Cl₂(g) → SO₂(g) + Cl₂(g)

| Experiment | Time / s | Total pressure / atm |
|---|---|---|
| 1 | 0 | 0.5 |
| 2 | 100 | 0.6 |

Calculate the rate of the reaction when total pressure is 0.65 atm.

As in 3.20 (one gas → two gases), p_(SO₂Cl₂) = 2p_i − p_t.

At t = 100 s: p_(SO₂Cl₂) = 2 × 0.5 − 0.6 = 0.4 atm.

k = (2.303/100) log(0.5/0.4) = (2.303/100) × 0.0969 = **2.23 × 10⁻³ s⁻¹**

When p_t = 0.65 atm: p_(SO₂Cl₂) = 2 × 0.5 − 0.65 = 0.35 atm.

Rate = k × p_(SO₂Cl₂) = 2.23 × 10⁻³ s⁻¹ × 0.35 atm = **7.8 × 10⁻⁴ atm s⁻¹**.

**3.22** The rate constant for the decomposition of N₂O₅ at various temperatures is given below:

| T / °C | 0 | 20 | 40 | 60 | 80 |
|---|---|---|---|---|---|
| 10⁵ × k / s⁻¹ | 0.0787 | 1.70 | 25.7 | 178 | 2140 |

Draw a graph between ln k and 1/T and calculate the values of A and Eₐ. Predict the rate constant at 30 °C and 50 °C.

Convert to kelvin and compute 1/T and ln k:

| T / K | 273 | 293 | 313 | 333 | 353 |
|---|---|---|---|---|---|
| 10³/T / K⁻¹ | 3.663 | 3.413 | 3.195 | 3.003 | 2.833 |
| k / s⁻¹ | 7.87 × 10⁻⁷ | 1.70 × 10⁻⁵ | 2.57 × 10⁻⁴ | 1.78 × 10⁻³ | 2.14 × 10⁻² |
| ln k | −14.06 | −10.98 | −8.27 | −6.33 | −3.84 |

The plot of ln k (y-axis) against 1/T (x-axis) is a **straight line** with negative slope.

Slope (best-fit line) ≈ −1.21 × 10⁴ K = −Eₐ/R

**Eₐ** = 1.21 × 10⁴ K × 8.314 J K⁻¹ mol⁻¹ ≈ 1.006 × 10⁵ J mol⁻¹ ≈ **100.6 kJ mol⁻¹** (about 1.0 × 10² kJ mol⁻¹)

Intercept ln A ≈ 30.3, so **A ≈ 1.4 × 10¹³ s⁻¹**.

From the line (or from k = A e^(−Eₐ/RT)):

- At 30 °C (303 K, 10³/T = 3.300): ln k ≈ −9.65, so **k ≈ 6.4 × 10⁻⁵ s⁻¹**
- At 50 °C (323 K, 10³/T = 3.096): ln k ≈ −7.18, so **k ≈ 7.6 × 10⁻⁴ s⁻¹**

(Answers read from a hand-drawn graph will differ slightly; values close to these are correct.)

**3.23** The rate constant for the decomposition of hydrocarbons is 2.418 × 10⁻⁵ s⁻¹ at 546 K. If the energy of activation is 179.9 kJ/mol, what will be the value of pre-exponential factor?

k = A e^(−Eₐ/RT), so log A = log k + Eₐ/(2.303RT).

Eₐ/(2.303RT) = 179 900/(2.303 × 8.314 × 546) = 17.208

log A = log(2.418 × 10⁻⁵) + 17.208 = −4.617 + 17.208 = 12.592

A = antilog 12.592 = **3.9 × 10¹² s⁻¹**.

**3.24** Consider a certain reaction A → Products with k = 2.0 × 10⁻² s⁻¹. Calculate the concentration of A remaining after 100 s if the initial concentration of A is 1.0 mol L⁻¹.

The unit s⁻¹ shows a first order reaction.

log([A]₀/[A]) = kt/2.303 = (2.0 × 10⁻² × 100)/2.303 = 0.8684

[A]₀/[A] = antilog 0.8684 = 7.39, so [A] = 1.0/7.39 = **0.135 mol L⁻¹**.

(Equivalently [A] = [A]₀e⁻ᵏᵗ = 1.0 × e⁻² = 0.135 mol L⁻¹.)

**3.25** Sucrose decomposes in acid solution into glucose and fructose according to the first order rate law, with t½ = 3.00 hours. What fraction of sample of sucrose remains after 8 hours?

k = 0.693/3.00 h = 0.231 h⁻¹.

log([R]₀/[R]) = kt/2.303 = (0.231 × 8)/2.303 = 0.8024

[R]₀/[R] = antilog 0.8024 = 6.345, so [R]/[R]₀ = 1/6.345 = **0.158**.

About **15.8%** of the sucrose remains. (Check: (½)^(8/3) = 0.157.)

**3.26** The decomposition of hydrocarbon follows the equation k = (4.5 × 10¹¹ s⁻¹) e^(−28000 K/T). Calculate Eₐ.

Comparing with k = A e^(−Eₐ/RT): Eₐ/R = 28 000 K.

Eₐ = 28 000 K × 8.314 J K⁻¹ mol⁻¹ = 232 792 J mol⁻¹ = **232.8 kJ mol⁻¹**.

**3.27** The rate constant for the first order decomposition of H₂O₂ is given by the following equation: log k = 14.34 − 1.25 × 10⁴ K/T. Calculate Eₐ for this reaction and at what temperature will its half-period be 256 minutes?

Arrhenius in log form: log k = log A − Eₐ/(2.303RT). Comparing: Eₐ/(2.303R) = 1.25 × 10⁴ K.

Eₐ = 1.25 × 10⁴ × 2.303 × 8.314 = 239 339 J mol⁻¹ = **239.3 kJ mol⁻¹**.

For t½ = 256 min = 256 × 60 = 15 360 s:
k = 0.693/15 360 = 4.51 × 10⁻⁵ s⁻¹, so log k = −4.346.

−4.346 = 14.34 − 1.25 × 10⁴/T → 1.25 × 10⁴/T = 18.686

T = 1.25 × 10⁴/18.686 = **669 K** (about 396 °C).

**3.28** The decomposition of A into product has value of k as 4.5 × 10³ s⁻¹ at 10 °C and energy of activation 60 kJ mol⁻¹. At what temperature would k be 1.5 × 10⁴ s⁻¹?

T₁ = 283 K, k₁ = 4.5 × 10³ s⁻¹, k₂ = 1.5 × 10⁴ s⁻¹, Eₐ = 60 000 J mol⁻¹.

log(k₂/k₁) = [Eₐ/(2.303R)] (1/T₁ − 1/T₂)

log(1.5 × 10⁴/4.5 × 10³) = log 3.333 = 0.5229

0.5229 = [60 000/(2.303 × 8.314)] × (1/283 − 1/T₂) = 3133.6 × (1/283 − 1/T₂)

1/283 − 1/T₂ = 1.669 × 10⁻⁴ → 1/T₂ = 3.5336 × 10⁻³ − 1.669 × 10⁻⁴ = 3.3667 × 10⁻³

T₂ = **297 K** (about 24 °C).

**3.29** The time required for 10% completion of a first order reaction at 298 K is equal to that required for its 25% completion at 308 K. If the value of A is 4 × 10¹⁰ s⁻¹, calculate k at 318 K and Eₐ.

For a first order reaction, t = (2.303/k) log([R]₀/[R]).

At 298 K (10% complete, 90% left): t = (2.303/k₂₉₈) log(100/90) = (2.303/k₂₉₈) × 0.04576
At 308 K (25% complete, 75% left): t = (2.303/k₃₀₈) log(100/75) = (2.303/k₃₀₈) × 0.1249

The times are equal, so k₃₀₈/k₂₉₈ = 0.1249/0.04576 = 2.730.

log 2.730 = [Eₐ/(2.303 × 8.314)] × [(308 − 298)/(298 × 308)]

0.4362 = Eₐ × 1.0895 × 10⁻⁴/19.147

Eₐ = **76 660 J mol⁻¹ ≈ 76.7 kJ mol⁻¹**

k at 318 K: log k = log A − Eₐ/(2.303RT) = log(4 × 10¹⁰) − 76 660/(2.303 × 8.314 × 318)

= 10.602 − 12.591 = −1.989

k = antilog(−1.989) = **1.0 × 10⁻² s⁻¹** (1.02 × 10⁻² s⁻¹).

**3.30** The rate of a reaction quadruples when the temperature changes from 293 K to 313 K. Calculate the energy of activation of the reaction assuming that it does not change with temperature.

k₂/k₁ = 4, T₁ = 293 K, T₂ = 313 K.

log 4 = [Eₐ/(2.303 × 8.314)] × [(313 − 293)/(293 × 313)]

0.6021 = Eₐ × 20/(19.147 × 91 709)

Eₐ = 0.6021 × 19.147 × 91 709/20 = **52 860 J mol⁻¹ ≈ 52.86 kJ mol⁻¹**.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** A first order reaction has k = 0.0693 min⁻¹. Show that its half-life does not depend on the initial concentration, and find the time needed for 75% of the reactant to be used up. How would the answer change if the reaction were zero order with the same starting concentration and half-life?

::: solve
Step: Put [R] = [R]₀/2 in k = (2.303/t) log([R]₀/[R]): t½ = 2.303 log 2/k = 0.693/k; [R]₀ cancels out.
Step: t½ = 0.693/0.0693 = 10 min.
Step: 75% used means 25% left = (½)², so t = 2t½ = 20 min (check: (2.303/0.0693) log 4 = 20.0 min).
Step: Zero order falls linearly; if 50% goes in 10 min, 75% goes in 15 min, since equal amounts react in equal times.
Answer: For a first order reaction, substituting [R] = [R]₀/2 into the integrated equation gives t½ = 0.693/k, in which the initial concentration cancels, so the half-life is the same whatever the starting amount. Here t½ = 0.693/0.0693 min⁻¹ = 10 min. When 75% has reacted, one quarter remains, which is two half-lives, so the time is 20 min. In a zero order reaction the concentration falls by equal amounts in equal times, so if half goes in 10 min, the next quarter goes in only 5 more minutes, and 75% is used up in 15 min.
:::

**Q2.** The decomposition of H₂O₂ in the presence of I⁻ has the balanced equation 2H₂O₂ → 2H₂O + O₂ but the rate law Rate = k[H₂O₂][I⁻]. Explain how a two-step mechanism accounts for this, and use it to distinguish between order and molecularity.

::: solve
Step: Step 1 (slow): H₂O₂ + I⁻ → H₂O + IO⁻; Step 2 (fast): H₂O₂ + IO⁻ → H₂O + I⁻ + O₂. Adding them gives the overall equation.
Step: The slow step controls the rate, so Rate = k[H₂O₂][I⁻]: first order in each, second order overall.
Step: Each step is bimolecular (molecularity 2); IO⁻ is an intermediate and I⁻ is a catalyst (regenerated).
Step: Order is experimental and refers to the whole reaction; molecularity is theoretical and refers to one elementary step.
Answer: The reaction occurs in two elementary steps. In the slow step H₂O₂ reacts with I⁻ to give water and the intermediate IO⁻; in the fast step IO⁻ reacts with another H₂O₂ to give water, oxygen and I⁻ again. The slowest step decides the rate, so the rate law is that of step 1, k[H₂O₂][I⁻], which does not follow the coefficient 2 of H₂O₂ in the balanced equation. The order (2) is found by experiment and describes the overall reaction, while the molecularity (2 for each step) is the number of species colliding in an elementary step and is always a whole number.
:::

### Long answer question (5 marks)

**Q3.** State the Arrhenius equation and explain the meaning of each term. Using the Maxwell–Boltzmann distribution, explain why the rate of a reaction increases with temperature and why a catalyst increases the rate. The rate constant of a reaction triples when the temperature is raised from 300 K to 320 K. Calculate Eₐ and the factor by which k increases from 300 K to 340 K.

::: solve
Step: Arrhenius: k = A e^(−Eₐ/RT); ln k = ln A − Eₐ/RT; e^(−Eₐ/RT) is the fraction of molecules with energy ≥ Eₐ.
Step: Raising T flattens the Maxwell–Boltzmann curve and shifts it to higher energy, so the area beyond Eₐ grows.
Step: A catalyst gives a new path with lower Eₐ, so at the same T a larger area lies beyond the new Eₐ.
Step: log 3 = [Eₐ/(2.303 × 8.314)] × [20/(300 × 320)] gives Eₐ = 43 850 J mol⁻¹ ≈ 43.9 kJ mol⁻¹.
Step: k(340)/k(300) = exp[(Eₐ/R)(1/300 − 1/340)] = exp(2.068) ≈ 7.9.
Answer: The Arrhenius equation is k = A e^(−Eₐ/RT). Here k is the rate constant, A is the frequency or pre-exponential factor (a constant for the reaction, related to how often molecules collide, with the same units as k), Eₐ is the activation energy, the energy needed to form the activated complex, R is the gas constant and T the absolute temperature. The factor e^(−Eₐ/RT) is the fraction of molecules having energy equal to or greater than Eₐ. In logarithmic form, ln k = ln A − Eₐ/RT, so ln k plotted against 1/T is a straight line with slope −Eₐ/R.
Answer: In any sample the molecules have a spread of kinetic energies described by the Maxwell–Boltzmann curve, which rises to a peak at the most probable energy and then tails off. Only molecules in the tail beyond Eₐ can react on collision. When the temperature rises, the curve broadens and its peak moves to higher energy while the total area stays the same, so the shaded area beyond Eₐ increases; for a 10 K rise it roughly doubles, and so does the rate. A catalyst does not change the curve at all. Instead it provides an alternate pathway with a lower activation energy, so the vertical line marking Eₐ moves to the left and many more molecules now have enough energy. It leaves ΔH, ΔG and the equilibrium constant unchanged.
Answer: For the numerical, log(k₂/k₁) = [Eₐ/(2.303R)][(T₂ − T₁)/(T₁T₂)]. With k₂/k₁ = 3, log 3 = 0.4771 = Eₐ × 20/(19.147 × 96 000), giving Eₐ ≈ 43 850 J mol⁻¹, about 43.9 kJ mol⁻¹. From 300 K to 340 K, ln(k₂/k₁) = (43 850/8.314)(1/300 − 1/340) = 2.068, so k increases by a factor of about 7.9. The rate grows much faster than the temperature itself because of the exponential term.
:::

## Practice questions

1. (1 mark) Write the unit of the rate constant of a zero order reaction when concentration is in mol L⁻¹ and time in seconds.
2. (1 mark) Why can the molecularity of a reaction never be zero or fractional?
3. (2 marks) For the reaction N₂(g) + 3H₂(g) → 2NH₃(g), write the rate of reaction in terms of each species. If NH₃ is formed at 4 × 10⁻⁴ mol L⁻¹ s⁻¹, at what rate is H₂ used up?
4. (2 marks) A zero order reaction has [R]₀ = 0.50 mol L⁻¹ and k = 0.010 mol L⁻¹ s⁻¹. Find its half-life and the time needed for the reaction to go to completion.
5. (2 marks) Give two reasons why every collision between reactant molecules does not lead to a reaction.
6. (3 marks) A first order reaction is 20% complete in 15 min. How long will it take to be 75% complete?
7. (3 marks) A reaction has Eₐ = 50 kJ mol⁻¹. By what factor does its rate constant increase when the temperature rises from 300 K to 310 K? Comment on the "doubling" rule.
8. (Case-based, 4 × 1 mark) A medicine loses its potency by a first order reaction. At 25 °C its half-life is 100 days. The medicine is considered usable until its potency falls to 90% of the original. (i) Find the rate constant. (ii) Find the shelf life at 25 °C. (iii) Why is the storage advice "store in a cool place"? (iv) Will a bigger tablet (more drug) have a longer half-life? Why?
9. (5 marks) For the reaction A + B → products, the following initial-rate data were obtained: Exp. 1: [A] = 0.1, [B] = 0.1 mol L⁻¹, rate = 2.0 × 10⁻³ mol L⁻¹ s⁻¹; Exp. 2: [A] = 0.2, [B] = 0.1, rate = 8.0 × 10⁻³; Exp. 3: [A] = 0.1, [B] = 0.3, rate = 6.0 × 10⁻³. Find the order with respect to A and B, write the rate law, find k with units and the rate when [A] = 0.3 and [B] = 0.2 mol L⁻¹.

### Answers

1. **mol L⁻¹ s⁻¹**.
2. Molecularity is the number of species that actually collide in an elementary step. A collision needs at least one whole particle, and particles cannot be counted in fractions, so molecularity is always 1, 2 or 3.
3. Rate = −d[N₂]/dt = −⅓ d[H₂]/dt = ½ d[NH₃]/dt. Rate of reaction = ½ × 4 × 10⁻⁴ = 2 × 10⁻⁴ mol L⁻¹ s⁻¹, so −d[H₂]/dt = 3 × 2 × 10⁻⁴ = **6 × 10⁻⁴ mol L⁻¹ s⁻¹**.
4. t½ = [R]₀/2k = 0.50/(2 × 0.010) = **25 s**. Completion: [R] = 0, so t = [R]₀/k = 0.50/0.010 = **50 s**.
5. (i) The colliding molecules may not have energy equal to or greater than the threshold energy (energy barrier). (ii) They may not collide with the proper orientation for old bonds to break and new bonds to form (orientation barrier). Only collisions overcoming both are effective.
6. 80% remains after 15 min: k = (2.303/15) log(100/80) = 1.488 × 10⁻² min⁻¹. For 75% completion, 25% remains: t = (2.303/1.488 × 10⁻²) log 4 = **93.2 min**.
7. log(k₂/k₁) = [50 000/(2.303 × 8.314)] × [10/(300 × 310)] = 0.2808, so k₂/k₁ = **1.91**. The rate nearly doubles, as the rule of thumb says, for a reaction of moderate Eₐ (around 50 kJ mol⁻¹); for larger Eₐ the increase is greater, for smaller Eₐ it is less.
8. (i) k = 0.693/100 = **6.93 × 10⁻³ day⁻¹**. (ii) t = (2.303/6.93 × 10⁻³) log(100/90) = **15.2 days**. (iii) Lower temperature gives a smaller rate constant (Arrhenius), so the decomposition is slower and the medicine lasts longer. (iv) **No**: for a first order reaction t½ = 0.693/k is independent of the initial amount.
9. Exp. 2 ÷ Exp. 1: [A] doubled, rate ×4 → order in A = **2**. Exp. 3 ÷ Exp. 1: [B] tripled, rate ×3 → order in B = **1**. Rate law: **Rate = k[A]²[B]** (third order overall). k = 2.0 × 10⁻³/(0.1² × 0.1) = **2.0 mol⁻² L² s⁻¹**. Rate at [A] = 0.3, [B] = 0.2: 2.0 × 0.09 × 0.2 = **3.6 × 10⁻² mol L⁻¹ s⁻¹**.
