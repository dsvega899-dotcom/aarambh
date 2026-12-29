---
title: Integration and its Applications
chapter: 5
summary: Anti-derivatives, standard integrals, substitution, partial fractions, integration by parts, definite integrals and their properties, area under simple curves, and cost, revenue, consumer surplus and producer surplus. CBSE Applied Mathematics Class 12, Unit III, every syllabus topic, with worked examples and exercises solved.
---
## Chapter coverage

Every topic of the CBSE 2026-27 syllabus for this unit (Applied Mathematics, code 241), in syllabus order:

- ✅ 5.1 Integration as the reverse process of differentiation · anti-derivative, notation ∫f(x) dx, integrand, constant of integration (CBSE syllabus 3.6)
- ✅ 5.2 Standard formulas and properties of indefinite integrals · xⁿ, 1/x, eˣ, aˣ, (ax + b)ⁿ, e^(ax+b), 1/(x² − a²), 1/(a² − x²), 1/√(x² ± a²), sum, difference and constant-multiple rules (CBSE syllabus 3.6)
- ✅ 5.3 Indefinite integral as a family of curves · geometric meaning, finding the particular curve through a point (CBSE syllabus 3.7)
- ✅ 5.4 Integration by substitution · f(ax + b), f′(x)/f(x), [f(x)]ⁿ f′(x), e^f(x) f′(x), completing the square (CBSE syllabus 3.7)
- ✅ 5.5 Integration by partial fractions · proper and improper fractions, distinct linear factors, repeated linear factor, quadratic factor (CBSE syllabus 3.7)
- ✅ 5.6 Integration by parts · formula, ILATE order, ∫eˣ[f(x) + f′(x)] dx (CBSE syllabus 3.7)
- ✅ 5.7 Definite integral as area under a curve · Fundamental Theorem of Calculus, evaluation, substitution in definite integrals (CBSE syllabus 3.8)
- ✅ 5.8 Properties of definite integrals · P0 to P6 with proofs and uses (CBSE syllabus 3.8)
- ✅ 5.9 Area under simple curves · lines and parabolas, regions below the x-axis (CBSE syllabus 3.8)
- ✅ 5.10 Cost and revenue from marginal functions · total cost, fixed cost, average cost, total revenue, demand function, profit (CBSE syllabus 3.9)
- ✅ 5.11 Consumer surplus and producer surplus · equilibrium price and quantity, regions on the graph, worked market examples (CBSE syllabus 3.9)
- ✅ Worked exercises with full solutions

> **CBSE 2026-27:** Unit III Calculus carries 15 marks, shared between Chapter 4, this chapter and Chapter 6. Only **non-trigonometric** integrals are asked: algebraic, exponential and logarithmic functions. Areas are only of simple curves (straight lines and parabolas) bounded by the curve, the x-axis and ordinates. The applications asked are consumer surplus and producer surplus (and the cost and revenue functions they use). Throughout this chapter **log x means the natural logarithm** (base e), as in all CBSE calculus.

## 5.1 Integration as the reverse process of differentiation

### 5.1.1 The idea of an anti-derivative

In Chapter 4 you started with a function and found its derivative. Integration asks the opposite question: **if the derivative is known, what was the function?**

For example, the derivative of x³ is 3x². So if someone tells you "the derivative of a function is 3x²", one possible function is x³. We say x³ is an **anti-derivative** (or **primitive**) of 3x².

**Definition.** A function F(x) is called an anti-derivative of f(x) on an interval if F′(x) = f(x) for every x in that interval.

A business example shows why this matters. A firm usually knows its marginal cost (the extra cost of one more unit) from its records. To find the total cost function, it has to undo differentiation, because marginal cost is the derivative of total cost. This is exactly integration.

### 5.1.2 Why there is a constant of integration

The derivatives of x³, x³ + 5, x³ − 7 and x³ + 100 are all 3x², because the derivative of a constant is zero. So 3x² has infinitely many anti-derivatives, and they differ only by a constant.

This is a general fact. If F′(x) = f(x) and G′(x) = f(x) on an interval, then (G − F)′(x) = 0, so G − F is a constant. Hence **all anti-derivatives of f(x) are given by F(x) + C**, where F is any one anti-derivative and C is an arbitrary real constant.

### 5.1.3 Notation and vocabulary

The whole family of anti-derivatives is written

**∫ f(x) dx = F(x) + C**

and read "the integral of f(x) with respect to x". It is called the **indefinite integral**, because C is not fixed.

| Symbol or word | Meaning |
|---|---|
| ∫ | integral sign (an elongated S, for "sum") |
| f(x) | the **integrand**, the function being integrated |
| dx | shows that x is the **variable of integration** |
| F(x) | one anti-derivative of f(x) |
| C | the **constant of integration**, any real number |
| integrate | find the indefinite integral |

So ∫3x² dx = x³ + C. The check is always: **differentiate your answer; you must get the integrand back.**

### 5.1.4 Differentiation and integration compared

| Differentiation | Integration |
|---|---|
| Starts with a function, gives its rate of change | Starts with a rate of change, gives back the function |
| Answer is unique | Answer is a family, F(x) + C |
| d/dx (sum) = sum of derivatives | ∫(sum) = sum of integrals |
| Geometrically: slope of the tangent | Geometrically: family of curves (5.3) or area (5.7) |
| Economics: total cost → marginal cost | Economics: marginal cost → total cost |

Both are linear operations, and each undoes the other (up to the constant).

## 5.2 Standard formulas and properties of indefinite integrals

### 5.2.1 Formulas obtained by reversing derivatives

Every standard integral comes from a derivative you already know. Read the table from right to left.

| Derivative you know | Standard integral |
|---|---|
| d/dx [xⁿ⁺¹/(n + 1)] = xⁿ, n ≠ −1 | ∫xⁿ dx = xⁿ⁺¹/(n + 1) + C, n ≠ −1 |
| d/dx (x) = 1 | ∫1 dx = x + C |
| d/dx (log│x│) = 1/x | ∫(1/x) dx = log│x│ + C, x ≠ 0 |
| d/dx (eˣ) = eˣ | ∫eˣ dx = eˣ + C |
| d/dx (aˣ/log a) = aˣ | ∫aˣ dx = aˣ/log a + C, a > 0, a ≠ 1 |
| d/dx [(ax + b)ⁿ⁺¹/(a(n + 1))] = (ax + b)ⁿ | ∫(ax + b)ⁿ dx = (ax + b)ⁿ⁺¹/(a(n + 1)) + C, n ≠ −1 |
| d/dx [(1/a) log│ax + b│] = 1/(ax + b) | ∫dx/(ax + b) = (1/a) log│ax + b│ + C |
| d/dx [e^(ax+b)/a] = e^(ax+b) | ∫e^(ax+b) dx = (1/a) e^(ax+b) + C |

**Why 1/x needs the modulus.** For x > 0, d/dx (log x) = 1/x. For x < 0, log(−x) is defined and d/dx log(−x) = (1/(−x)) × (−1) = 1/x. Both cases are covered by log|x|.

**Why n = −1 is excluded.** The power rule would give x⁰/0, which is meaningless. The case n = −1 is exactly ∫(1/x) dx = log|x| + C.

**Power rule in words:** raise the power by one and divide by the new power. It works for every rational power: ∫√x dx = ∫x^(1/2) dx = (2/3)x^(3/2) + C, and ∫(1/x²) dx = ∫x⁻² dx = x⁻¹/(−1) + C = −1/x + C.

### 5.2.2 Special algebraic integrals

These six results appear very often. The first two are proved in 5.5 by partial fractions; the next two can be checked by differentiation, as shown below.

| Integrand | Integral |
|---|---|
| 1/(x² − a²) | (1/2a) log│(x − a)/(x + a)│ + C |
| 1/(a² − x²) | (1/2a) log│(a + x)/(a − x)│ + C |
| 1/√(x² + a²) | log│x + √(x² + a²)│ + C |
| 1/√(x² − a²) | log│x + √(x² − a²)│ + C |
| 1/(x² + a²) | (1/a) tan⁻¹(x/a) + C (reference only) |
| 1/√(a² − x²) | sin⁻¹(x/a) + C (reference only) |

The last two have algebraic integrands but inverse trigonometric answers. They are listed so that you recognise them; because this course keeps to non-trigonometric integrals, the worked examples in this chapter use the log-type results.

**Check of the third result.** Let y = log|x + √(x² + a²)|. Then

dy/dx = [1 + x/√(x² + a²)] ÷ [x + √(x² + a²)] = [(√(x² + a²) + x)/√(x² + a²)] ÷ [x + √(x² + a²)] = 1/√(x² + a²). ✔

The fourth is checked in the same way with −a² in place of a².

### 5.2.3 Properties of indefinite integrals

1. **Integration and differentiation undo each other.** d/dx [∫f(x) dx] = f(x), and ∫f′(x) dx = f(x) + C.
2. **Equal derivatives give the same family.** If two indefinite integrals have the same derivative, they are the same family of curves; any two members differ by a constant.
3. **Sum and difference rule.** ∫[f(x) ± g(x)] dx = ∫f(x) dx ± ∫g(x) dx.
4. **Constant multiple rule.** ∫k f(x) dx = k ∫f(x) dx, for any constant k.
5. **Combined (linearity).** ∫[k₁f₁(x) + k₂f₂(x) + … + kₙfₙ(x)] dx = k₁∫f₁ dx + k₂∫f₂ dx + … + kₙ∫fₙ dx.

Reason for property 3: d/dx [∫f dx ± ∫g dx] = f ± g, so the right side is an anti-derivative of f ± g. Property 4 is proved the same way. Only one constant C is written at the end, because the sum of several arbitrary constants is again an arbitrary constant.

**Warning.** There is no product rule or quotient rule for integration: ∫f(x)g(x) dx is not ∫f dx × ∫g dx. Products need substitution (5.4) or parts (5.6), and quotients need simplification, substitution or partial fractions.

### 5.2.4 Worked examples

**Example 1.** Find ∫(3x² − 4x + 5) dx.

Solution: Integrate term by term.

∫3x² dx − ∫4x dx + ∫5 dx = 3(x³/3) − 4(x²/2) + 5x + C = **x³ − 2x² + 5x + C**.

Check: d/dx (x³ − 2x² + 5x) = 3x² − 4x + 5. ✔

**Example 2.** Find ∫(√x + 1/√x) dx.

Solution: Write as powers: ∫(x^(1/2) + x^(−1/2)) dx = x^(3/2)/(3/2) + x^(1/2)/(1/2) + C = **(2/3)x^(3/2) + 2√x + C**.

**Example 3.** Find ∫(x³ + 5x² − 4)/x² dx.

Solution: Divide each term by x²: (x³ + 5x² − 4)/x² = x + 5 − 4x⁻².

∫(x + 5 − 4x⁻²) dx = x²/2 + 5x − 4(x⁻¹/(−1)) + C = **x²/2 + 5x + 4/x + C**.

**Example 4.** Find ∫(2eˣ + 3/x − 5ˣ) dx.

Solution: = 2eˣ + 3 log|x| − 5ˣ/log 5 + C.

**Example 5.** Find (a) ∫(2x + 3)⁵ dx, (b) ∫e^(3x−2) dx, (c) ∫dx/(4x + 1).

Solution:

(a) Here a = 2, n = 5: (2x + 3)⁶/(2 × 6) + C = **(2x + 3)⁶/12 + C**.

(b) Here a = 3: **(1/3) e^(3x−2) + C**.

(c) Here a = 4: **(1/4) log|4x + 1| + C**.

**Example 6.** Find (a) ∫dx/(x² − 16), (b) ∫dx/(9 − x²), (c) ∫dx/√(x² + 25), (d) ∫dx/√(4x² − 9).

Solution:

(a) a = 4: (1/8) log|(x − 4)/(x + 4)| + C.

(b) a = 3: (1/6) log|(3 + x)/(3 − x)| + C.

(c) a = 5: log|x + √(x² + 25)| + C.

(d) First take 2 out of the root: √(4x² − 9) = 2√(x² − 9/4). So the integral is (1/2)∫dx/√(x² − (3/2)²) = (1/2) log|x + √(x² − 9/4)| + C. Since x + √(x² − 9/4) = (2x + √(4x² − 9))/2, the factor 1/2 inside the log only changes the constant, so the answer can also be written **(1/2) log|2x + √(4x² − 9)| + C**.

**Example 7.** Find ∫(x + 1)²/x dx.

Solution: Expand first: (x² + 2x + 1)/x = x + 2 + 1/x.

∫(x + 2 + 1/x) dx = **x²/2 + 2x + log|x| + C**.

**Example 8.** Find ∫(eˣ + e⁻ˣ)² dx.

Solution: (eˣ + e⁻ˣ)² = e²ˣ + 2 + e⁻²ˣ (because eˣ × e⁻ˣ = 1).

∫(e²ˣ + 2 + e⁻²ˣ) dx = **e²ˣ/2 + 2x − e⁻²ˣ/2 + C**.

## 5.3 Indefinite integral as a family of curves

### 5.3.1 Geometric meaning

Since ∫2x dx = x² + C, the indefinite integral of 2x is not one curve but the family of parabolas y = x² + C. Choosing C = 0, 2, −2 gives three members of this family.

Two features describe every such family y = F(x) + C:

- **Each member is a vertical shift of every other.** Changing C slides the graph up or down without changing its shape.
- **At any fixed x, all members have the same slope.** The slope is dy/dx = f(x), which does not depend on C. So the tangents to all members at the same x are **parallel**.

In words, ∫f(x) dx is the collection of all curves whose slope at every point x is f(x).

![The family y = x² + C for C = −2, 0 and 2. The tangents at x = 1 are all parallel with slope 2, and the blue curve (C = 2) is the one member that passes through (1, 3).](diagrams/c12-applied-mathematics/ch05-family-of-curves.svg)

### 5.3.2 Finding the particular curve

To pick one member of the family, we need one extra piece of information, called an **initial condition**: a point (x₁, y₁) the curve passes through, or the value of the function at one x. Method:

1. Integrate to get y = F(x) + C.
2. Substitute x = x₁, y = y₁ and solve for C.
3. Write the particular curve with the value of C.

### 5.3.3 Worked examples

**Example 9.** Find the curve whose slope at every point (x, y) is 2x and which passes through (1, 3).

Solution: dy/dx = 2x, so y = x² + C. At (1, 3): 3 = 1 + C, so C = 2. The curve is **y = x² + 2**, the blue curve in the diagram.

**Example 10.** The slope of the tangent to a curve at (x, y) is 3x² − 4. The curve passes through (2, 1). Find its equation.

Solution: y = ∫(3x² − 4) dx = x³ − 4x + C.

At (2, 1): 1 = 8 − 8 + C, so C = 1.

Required curve: **y = x³ − 4x + 1**.

**Example 11.** If f′(x) = eˣ + 2x and f(0) = 3, find f(x).

Solution: f(x) = eˣ + x² + C. Put x = 0: 3 = e⁰ + 0 + C = 1 + C, so C = 2.

**f(x) = eˣ + x² + 2**.

**Example 12.** If f′(x) = 1/x + 4 for x > 0 and f(1) = 6, find f(x).

Solution: f(x) = log x + 4x + C. At x = 1: 6 = 0 + 4 + C, so C = 2. **f(x) = log x + 4x + 2**.

**Example 13.** f″(x) = 6x, f′(1) = 4 and f(0) = 2. Find f(x).

Solution: Integrate twice, fixing a constant each time.

f′(x) = 3x² + C₁. Using f′(1) = 4: 3 + C₁ = 4, so C₁ = 1.

f(x) = ∫(3x² + 1) dx = x³ + x + C₂. Using f(0) = 2: C₂ = 2.

**f(x) = x³ + x + 2**.

## 5.4 Integration by substitution

### 5.4.1 The method

Many integrands are "a function of some inner expression, multiplied by the derivative of that inner expression". A change of variable turns them into standard forms.

If we put x = g(t) (or equivalently t = some expression in x), then dx = g′(t) dt and

**∫f(x) dx = ∫f(g(t)) g′(t) dt.**

This is the chain rule read backwards. Steps:

1. Choose t = the inner expression (often the one whose derivative is also present).
2. Find dt/dx and write dx (or the matching part of the integrand) in terms of dt.
3. Rewrite the whole integral in t only. No x should remain.
4. Integrate in t, then substitute back to get the answer in x.

### 5.4.2 Standard results that come from substitution

| Form | Substitution | Result |
|---|---|---|
| ∫f(ax + b) dx | t = ax + b, dx = dt/a | (1/a) F(ax + b) + C |
| ∫f′(x)/f(x) dx | t = f(x) | log│f(x)│ + C |
| ∫[f(x)]ⁿ f′(x) dx, n ≠ −1 | t = f(x) | [f(x)]ⁿ⁺¹/(n + 1) + C |
| ∫e^f(x) f′(x) dx | t = f(x) | e^f(x) + C |
| ∫f′(x)/√f(x) dx | t = f(x) | 2√f(x) + C |

**Proof of the second result.** Put t = f(x), so dt = f′(x) dx. Then ∫f′(x)/f(x) dx = ∫dt/t = log|t| + C = log|f(x)| + C. The rule to remember: **if the numerator is the derivative of the denominator, the integral is log of the denominator.**

**Completing the square.** An integrand like 1/(x² + bx + c) or 1/√(x² + bx + c) is turned into a special form of 5.2.2 by writing x² + bx + c = (x + b/2)² + (c − b²/4) and putting t = x + b/2.

### 5.4.3 Worked examples

**Example 14.** Find ∫2x(x² + 1)⁴ dx.

Solution: Put t = x² + 1, dt = 2x dx.

∫t⁴ dt = t⁵/5 + C = **(x² + 1)⁵/5 + C**.

**Example 15.** Find ∫x²/(x³ + 5) dx.

Solution: Put t = x³ + 5, dt = 3x² dx, so x² dx = dt/3.

(1/3)∫dt/t = (1/3) log|t| + C = **(1/3) log|x³ + 5| + C**.

**Example 16.** Find ∫x e^(x²) dx.

Solution: Put t = x², dt = 2x dx, so x dx = dt/2.

(1/2)∫eᵗ dt = **(1/2) e^(x²) + C**.

**Example 17.** Find ∫(log x)²/x dx.

Solution: Put t = log x, dt = (1/x) dx.

∫t² dt = t³/3 + C = **(log x)³/3 + C**.

**Example 18.** Find ∫eˣ/(eˣ + 3) dx.

Solution: The numerator eˣ is the derivative of the denominator eˣ + 3, which is always positive. So the integral is **log(eˣ + 3) + C**.

**Example 19.** Find ∫x√(x + 2) dx.

Solution: Put t = x + 2, so x = t − 2 and dx = dt.

∫(t − 2)√t dt = ∫(t^(3/2) − 2t^(1/2)) dt = (2/5)t^(5/2) − 2(2/3)t^(3/2) + C

= **(2/5)(x + 2)^(5/2) − (4/3)(x + 2)^(3/2) + C**.

**Example 20.** Find ∫dx/(x log x), x > 1.

Solution: Put t = log x, dt = dx/x. ∫dt/t = log|t| + C = **log|log x| + C**.

**Example 21.** Find ∫(2x + 3)/(x² + 3x + 7) dx.

Solution: d/dx (x² + 3x + 7) = 2x + 3, which is the numerator. The quadratic has discriminant 9 − 28 < 0, so it is always positive. Answer: **log(x² + 3x + 7) + C**.

**Example 22.** Find ∫e^(√x)/√x dx.

Solution: Put t = √x, dt = dx/(2√x), so dx/√x = 2 dt.

2∫eᵗ dt = **2e^(√x) + C**.

**Example 23.** Find ∫dx/(x² + 6x + 5).

Solution: Complete the square: x² + 6x + 5 = (x + 3)² − 9 + 5 = (x + 3)² − 2².

Put t = x + 3: ∫dt/(t² − 2²) = (1/4) log|(t − 2)/(t + 2)| + C = **(1/4) log|(x + 1)/(x + 5)| + C**.

**Example 24.** Find ∫dx/√(x² + 4x + 13).

Solution: x² + 4x + 13 = (x + 2)² + 9 = (x + 2)² + 3².

Put t = x + 2: ∫dt/√(t² + 3²) = log|t + √(t² + 9)| + C = **log|x + 2 + √(x² + 4x + 13)| + C**.

## 5.5 Integration by partial fractions

### 5.5.1 Proper and improper rational functions

A **rational function** is P(x)/Q(x), where P and Q are polynomials and Q(x) ≠ 0.

- It is **proper** if degree of P < degree of Q, for example (x + 3)/(x² + x − 2).
- It is **improper** if degree of P ≥ degree of Q, for example x²/(x² − 3x + 2).

An improper fraction is first divided out (long division) to give **polynomial + proper fraction**. The proper fraction is then split into **partial fractions**, simple fractions whose integrals are logs or powers.

### 5.5.2 Forms of partial fractions

Factorise the denominator, then use this table. A, B, C are constants to be found.

| Factor in the denominator | Partial fractions to write |
|---|---|
| distinct linear: (x − a)(x − b) | A/(x − a) + B/(x − b) |
| three distinct linear: (x − a)(x − b)(x − c) | A/(x − a) + B/(x − b) + C/(x − c) |
| repeated linear: (x − a)²(x − b) | A/(x − a) + B/(x − a)² + C/(x − b) |
| irreducible quadratic: (x − a)(x² + bx + c) | A/(x − a) + (Bx + C)/(x² + bx + c) |

**Finding the constants.** Multiply both sides by the full denominator to get an identity between polynomials. Then either
- put convenient values of x (the roots of each linear factor make terms vanish), or
- compare coefficients of equal powers of x on both sides.

Each linear partial fraction integrates to a log: ∫A/(x − a) dx = A log|x − a|. A squared term integrates by the power rule: ∫B/(x − a)² dx = −B/(x − a).

### 5.5.3 Proof of the result for 1/(x² − a²)

1/(x² − a²) = 1/((x − a)(x + a)) = A/(x − a) + B/(x + a).

So 1 = A(x + a) + B(x − a). Put x = a: A = 1/(2a). Put x = −a: B = −1/(2a).

∫dx/(x² − a²) = (1/2a)[log|x − a| − log|x + a|] + C = **(1/2a) log|(x − a)/(x + a)| + C**.

In the same way, 1/(a² − x²) = (1/2a)[1/(a − x) + 1/(a + x)], and since ∫dx/(a − x) = −log|a − x|, we get **∫dx/(a² − x²) = (1/2a) log|(a + x)/(a − x)| + C**.

### 5.5.4 Worked examples

**Example 25 (distinct linear factors).** Find ∫(x + 3)/((x − 1)(x + 2)) dx.

Solution: Let (x + 3)/((x − 1)(x + 2)) = A/(x − 1) + B/(x + 2).

Then x + 3 = A(x + 2) + B(x − 1).

Put x = 1: 4 = 3A, so A = 4/3. Put x = −2: 1 = −3B, so B = −1/3.

∫ = (4/3) log|x − 1| − (1/3) log|x + 2| + C.

**Example 26 (three distinct linear factors).** Find ∫dx/(x(x + 1)(x + 2)).

Solution: 1 = A(x + 1)(x + 2) + Bx(x + 2) + Cx(x + 1).

x = 0: 1 = 2A, A = 1/2. x = −1: 1 = −B, B = −1. x = −2: 1 = 2C, C = 1/2.

∫ = **(1/2) log|x| − log|x + 1| + (1/2) log|x + 2| + C**.

**Example 27 (repeated linear factor).** Find ∫(3x + 5)/(x³ − x² − x + 1) dx.

Solution: Factorise: x³ − x² − x + 1 = x²(x − 1) − (x − 1) = (x − 1)(x² − 1) = (x − 1)²(x + 1).

Let (3x + 5)/((x − 1)²(x + 1)) = A/(x − 1) + B/(x − 1)² + C/(x + 1).

3x + 5 = A(x − 1)(x + 1) + B(x + 1) + C(x − 1)².

x = 1: 8 = 2B, B = 4. x = −1: 2 = 4C, C = 1/2.

Compare x² coefficients: 0 = A + C, so A = −1/2.

∫ = −(1/2) log|x − 1| − 4/(x − 1) + (1/2) log|x + 1| + C = **(1/2) log|(x + 1)/(x − 1)| − 4/(x − 1) + C**.

**Example 28 (improper fraction).** Find ∫x²/((x − 1)(x − 2)) dx.

Solution: Numerator and denominator both have degree 2, so divide. (x − 1)(x − 2) = x² − 3x + 2, and

x²/(x² − 3x + 2) = 1 + (3x − 2)/((x − 1)(x − 2)).

Now (3x − 2) = A(x − 2) + B(x − 1). x = 1: 1 = −A, A = −1. x = 2: 4 = B.

∫ = **x − log|x − 1| + 4 log|x − 2| + C**.

**Example 29 (substitution, then partial fractions).** Find ∫eˣ/((eˣ + 1)(eˣ + 2)) dx.

Solution: Put t = eˣ, dt = eˣ dx: ∫dt/((t + 1)(t + 2)).

1/((t + 1)(t + 2)) = 1/(t + 1) − 1/(t + 2) (check: put t = −1 and t = −2).

∫ = log(t + 1) − log(t + 2) + C = **log[(eˣ + 1)/(eˣ + 2)] + C**.

**Example 30 (quadratic factors handled by substitution).** Find ∫2x/((x² + 1)(x² + 3)) dx.

Solution: The factors x² + 1 and x² + 3 cannot be split into real linear factors. But the numerator is 2x dx, so put t = x², dt = 2x dx:

∫dt/((t + 1)(t + 3)) and 1/((t + 1)(t + 3)) = (1/2)[1/(t + 1) − 1/(t + 3)].

∫ = (1/2)[log(t + 1) − log(t + 3)] + C = **(1/2) log[(x² + 1)/(x² + 3)] + C**.

## 5.6 Integration by parts

### 5.6.1 The formula and where it comes from

For two functions u and v of x, the product rule says d/dx (uv) = u (dv/dx) + v (du/dx). Integrate both sides:

uv = ∫u (dv/dx) dx + ∫v (du/dx) dx. Rearranging, and writing v = ∫g dx for the "second" function g:

**∫u·g dx = u ∫g dx − ∫[ (du/dx) × (∫g dx) ] dx**

In words: **integral of a product = first × integral of second − integral of (derivative of first × integral of second).**

Notes:
- The constant of integration is added only at the end. Adding it while finding ∫g dx does not change the final answer.
- Integrate by parts again if the new integral is still a product.

### 5.6.2 Choosing the first function: ILATE

Choose as **first function** (the one you differentiate) the one that comes earlier in this list:

| Letter | Type | Example |
|---|---|---|
| I | Inverse functions | (not in this syllabus) |
| L | Logarithmic | log x |
| A | Algebraic | x, x², √x |
| T | Trigonometric | (not in this syllabus) |
| E | Exponential | eˣ, e²ˣ, 2ˣ |

So for x eˣ take x first; for x log x take log x first. For ∫log x dx alone, write it as ∫(log x) × 1 dx and take log x first.

### 5.6.3 The special form ∫eˣ[f(x) + f′(x)] dx

**Result: ∫eˣ[f(x) + f′(x)] dx = eˣ f(x) + C.**

Proof: Split as ∫eˣ f(x) dx + ∫eˣ f′(x) dx. In the first integral, take f(x) as the first function:

∫eˣ f(x) dx = f(x) eˣ − ∫f′(x) eˣ dx.

Adding ∫eˣ f′(x) dx, the two integrals cancel, leaving eˣ f(x) + C.

A quicker check: d/dx [eˣ f(x)] = eˣ f(x) + eˣ f′(x). ✔

To use it, rewrite the bracket as "some function + its derivative".

### 5.6.4 Worked examples

**Example 31.** Find ∫x eˣ dx.

Solution: First x (A), second eˣ (E).

= x eˣ − ∫1 × eˣ dx = x eˣ − eˣ + C = **(x − 1)eˣ + C**.

**Example 32.** Find ∫x log x dx, x > 0.

Solution: First log x (L), second x (A).

= log x × (x²/2) − ∫(1/x)(x²/2) dx = (x²/2) log x − ∫(x/2) dx = **(x²/2) log x − x²/4 + C**.

**Example 33.** Find ∫log x dx.

Solution: ∫(log x) × 1 dx = log x × x − ∫(1/x) × x dx = **x log x − x + C**.

**Example 34 (parts twice).** Find ∫x² e²ˣ dx.

Solution: First x², second e²ˣ (∫e²ˣ dx = e²ˣ/2).

= x²(e²ˣ/2) − ∫2x(e²ˣ/2) dx = (x²/2)e²ˣ − ∫x e²ˣ dx.

Again by parts: ∫x e²ˣ dx = x(e²ˣ/2) − ∫(e²ˣ/2) dx = (x/2)e²ˣ − e²ˣ/4.

So ∫x² e²ˣ dx = (x²/2)e²ˣ − (x/2)e²ˣ + e²ˣ/4 + C = **e²ˣ(x²/2 − x/2 + 1/4) + C**.

**Example 35.** Find ∫(log x)² dx.

Solution: ∫(log x)² × 1 dx = x(log x)² − ∫2(log x)(1/x) × x dx = x(log x)² − 2∫log x dx.

Using Example 33: = **x(log x)² − 2x log x + 2x + C**.

**Example 36 (the eˣ form).** Find ∫eˣ(1/x − 1/x²) dx.

Solution: Take f(x) = 1/x, then f′(x) = −1/x². The bracket is f + f′. Answer: **eˣ/x + C**.

**Example 37.** Find ∫x eˣ/(1 + x)² dx.

Solution: Rewrite the algebraic part: x/(1 + x)² = (1 + x − 1)/(1 + x)² = 1/(1 + x) − 1/(1 + x)².

With f(x) = 1/(1 + x), f′(x) = −1/(1 + x)². So the integral is **eˣ/(1 + x) + C**.

**Example 38.** Find ∫eˣ(log x + 1/x) dx.

Solution: f(x) = log x, f′(x) = 1/x. Answer: **eˣ log x + C**.

## 5.7 Definite integral as area under a curve

### 5.7.1 The idea

Let f(x) ≥ 0 be continuous on [a, b]. Consider the region bounded by the curve y = f(x), the x-axis and the ordinates (vertical lines) x = a and x = b. To find its area:

- Divide [a, b] into n equal strips of width h = (b − a)/n.
- Approximate each strip by a rectangle whose height is the value of f in that strip.
- Add the areas of the rectangles. This sum is close to the area.
- As n increases without limit (h → 0), the sum approaches the exact area.

This limiting value is called the **definite integral of f from a to b**, written **∫ₐᵇ f(x) dx**. Here a is the **lower limit** and b the **upper limit**. The definite integral is a **number**, not a family of functions.

### 5.7.2 Fundamental Theorem of Calculus

**First form (area function).** Define A(x) = ∫ₐˣ f(t) dt, the area from a up to a variable point x. Then A′(x) = f(x). Reason: increasing x by a small h adds a thin strip of area about f(x) × h, so [A(x + h) − A(x)]/h → f(x). So the area function is an anti-derivative of f.

**Second form (evaluation).** If F is any anti-derivative of f on [a, b], then

**∫ₐᵇ f(x) dx = [F(x)]ₐᵇ = F(b) − F(a).**

Reason: A(x) and F(x) are both anti-derivatives of f, so A(x) = F(x) + C. Since A(a) = 0, C = −F(a). Putting x = b gives A(b) = F(b) − F(a).

**The constant of integration does not matter** in a definite integral: [F(x) + C]ₐᵇ = (F(b) + C) − (F(a) + C) = F(b) − F(a). So it is never written.

### 5.7.3 Steps to evaluate ∫ₐᵇ f(x) dx

1. Find an anti-derivative F(x) (without C).
2. Write [F(x)]ₐᵇ.
3. Compute F(b) − F(a), upper limit first.

**Substitution in a definite integral.** When you put t = g(x), change the limits too: the new lower limit is g(a) and the new upper limit is g(b). Then there is no need to return to x.

### 5.7.4 Worked examples

**Example 39.** Evaluate ∫₁² (3x² + 2x) dx.

Solution: [x³ + x²]₁² = (8 + 4) − (1 + 1) = **10**.

**Example 40.** Evaluate ∫₀¹ e²ˣ dx.

Solution: [e²ˣ/2]₀¹ = e²/2 − 1/2 = **(e² − 1)/2** ≈ 3.19.

**Example 41.** Evaluate ∫₁ᵉ log x dx.

Solution: [x log x − x]₁ᵉ = (e × 1 − e) − (1 × 0 − 1) = 0 + 1 = **1**.

**Example 42.** Evaluate ∫₀¹ x eˣ dx.

Solution: [(x − 1)eˣ]₀¹ = (0 × e) − (−1 × 1) = **1**.

**Example 43 (substitution, limits changed).** Evaluate ∫₀³ x√(x² + 16) dx.

Solution: Put t = x² + 16, dt = 2x dx. When x = 0, t = 16; when x = 3, t = 25.

∫ = (1/2)∫₁₆²⁵ t^(1/2) dt = (1/2)(2/3)[t^(3/2)]₁₆²⁵ = (1/3)(125 − 64) = **61/3**.

**Example 44.** Evaluate ∫₀¹ x/(x² + 1) dx.

Solution: Put t = x² + 1, dt = 2x dx; x = 0 → t = 1, x = 1 → t = 2.

(1/2)∫₁² dt/t = (1/2)[log t]₁² = **(1/2) log 2** ≈ 0.347.

**Example 45.** Evaluate ∫₁ᵉ (log x)/x dx.

Solution: Put t = log x, dt = dx/x; x = 1 → t = 0, x = e → t = 1.

∫₀¹ t dt = [t²/2]₀¹ = **1/2**.

**Example 46.** Evaluate ∫₂³ dx/(x² − 1).

Solution: Using the special form with a = 1:

(1/2)[log|(x − 1)/(x + 1)|]₂³ = (1/2)[log(2/4) − log(1/3)] = (1/2) log[(1/2) × 3] = **(1/2) log(3/2)** ≈ 0.203.

**Example 47.** Evaluate ∫₁² dx/(x(x + 1)).

Solution: 1/(x(x + 1)) = 1/x − 1/(x + 1).

[log x − log(x + 1)]₁² = [log(x/(x + 1))]₁² = log(2/3) − log(1/2) = **log(4/3)** ≈ 0.288.

## 5.8 Properties of definite integrals

These properties often turn a hard integral into an easy one. Learn each with its use.

| Property | Statement | Typical use |
|---|---|---|
| P0 | ∫ₐᵇ f(x) dx = ∫ₐᵇ f(t) dt | the letter used for the variable does not matter |
| P1 | ∫ₐᵇ f(x) dx = −∫ᵦᵃ f(x) dx; in particular ∫ₐᵃ f(x) dx = 0 | swapping limits changes the sign |
| P2 | ∫ₐᵇ f(x) dx = ∫ₐᶜ f(x) dx + ∫ᶜᵇ f(x) dx | modulus functions, functions defined in pieces |
| P3 | ∫ₐᵇ f(x) dx = ∫ₐᵇ f(a + b − x) dx | "add the integral to itself" problems |
| P4 | ∫₀ᵃ f(x) dx = ∫₀ᵃ f(a − x) dx | special case of P3 with lower limit 0 |
| P5 | ∫₀²ᵃ f(x) dx = 2∫₀ᵃ f(x) dx if f(2a − x) = f(x), and 0 if f(2a − x) = −f(x) | symmetry about x = a |
| P6 | ∫₋ₐᵃ f(x) dx = 2∫₀ᵃ f(x) dx if f is even; = 0 if f is odd | symmetric limits −a to a |

Also, from the linearity of integration: ∫ₐᵇ [f(x) ± g(x)] dx = ∫ₐᵇ f(x) dx ± ∫ₐᵇ g(x) dx and ∫ₐᵇ k f(x) dx = k∫ₐᵇ f(x) dx.

Recall: f is **even** if f(−x) = f(x) (for example x², x⁴, |x|), and **odd** if f(−x) = −f(x) (for example x, x³, x⁵).

### 5.8.1 Proofs

- **P1:** ∫ₐᵇ f dx = F(b) − F(a) = −[F(a) − F(b)] = −∫ᵦᵃ f dx. Putting b = a gives F(a) − F(a) = 0.
- **P2:** RHS = [F(c) − F(a)] + [F(b) − F(c)] = F(b) − F(a) = LHS. (c may be any point, even outside [a, b].)
- **P3:** Put x = a + b − t, dx = −dt. When x = a, t = b; when x = b, t = a. So ∫ₐᵇ f(x) dx = −∫ᵦᵃ f(a + b − t) dt = ∫ₐᵇ f(a + b − t) dt, which equals ∫ₐᵇ f(a + b − x) dx by P0.
- **P4:** P3 with a = 0 and b = a.
- **P5:** By P2, ∫₀²ᵃ f = ∫₀ᵃ f + ∫ₐ²ᵃ f. In the second, put x = 2a − t: it becomes ∫₀ᵃ f(2a − t) dt. So ∫₀²ᵃ f(x) dx = ∫₀ᵃ [f(x) + f(2a − x)] dx, which gives both cases.
- **P6:** By P2, ∫₋ₐᵃ f = ∫₋ₐ⁰ f + ∫₀ᵃ f. In the first, put x = −t: ∫₋ₐ⁰ f(x) dx = ∫₀ᵃ f(−t) dt. So ∫₋ₐᵃ f(x) dx = ∫₀ᵃ [f(x) + f(−x)] dx. If f is even this is 2∫₀ᵃ f; if f is odd the bracket is 0.

### 5.8.2 Worked examples

**Example 48 (P2 with modulus).** Evaluate ∫₋₂³ |x − 1| dx.

Solution: x − 1 < 0 for x < 1 and ≥ 0 for x ≥ 1. Split at x = 1:

∫₋₂¹ (1 − x) dx + ∫₁³ (x − 1) dx = [x − x²/2]₋₂¹ + [x²/2 − x]₁³

= (1/2 − (−4)) + (3/2 − (−1/2)) = 9/2 + 2 = **13/2**.

Check: the graph of |x − 1| forms two triangles, areas (1/2)(3)(3) = 4.5 and (1/2)(2)(2) = 2. ✔

**Example 49 (P4).** Evaluate ∫₀¹ x(1 − x)⁹ dx.

Solution: Expanding (1 − x)⁹ is long. By P4, replace x by 1 − x:

∫₀¹ (1 − x)x⁹ dx = ∫₀¹ (x⁹ − x¹⁰) dx = 1/10 − 1/11 = **1/110**.

**Example 50 (P4, adding the integral to itself).** Evaluate I = ∫₀³ √x/(√x + √(3 − x)) dx.

Solution: By P4, I = ∫₀³ √(3 − x)/(√(3 − x) + √x) dx.

Add the two forms: 2I = ∫₀³ (√x + √(3 − x))/(√x + √(3 − x)) dx = ∫₀³ 1 dx = 3.

So **I = 3/2**.

**Example 51 (P3).** Evaluate I = ∫₂⁸ √(10 − x)/(√x + √(10 − x)) dx.

Solution: Here a + b = 10. By P3, replacing x by 10 − x: I = ∫₂⁸ √x/(√(10 − x) + √x) dx.

Adding: 2I = ∫₂⁸ 1 dx = 6, so **I = 3**.

**Example 52 (P6).** Evaluate (a) ∫₋₁¹ (x³ + x⁵ − 3x) dx, (b) ∫₋₂² (x² + x³) dx.

Solution:

(a) x³ + x⁵ − 3x is odd (each term is odd), so the integral is **0**.

(b) Split: x² is even, x³ is odd. ∫₋₂² x² dx = 2∫₀² x² dx = 2(8/3) = 16/3, and ∫₋₂² x³ dx = 0. Total **16/3**.

**Example 53 (P4 with a root).** Evaluate ∫₀² x√(2 − x) dx.

Solution: By P4: ∫₀² (2 − x)√x dx = ∫₀² (2x^(1/2) − x^(3/2)) dx = [(4/3)x^(3/2) − (2/5)x^(5/2)]₀²

= (4/3)(2√2) − (2/5)(4√2) = 8√2/3 − 8√2/5 = **16√2/15** ≈ 1.508.

## 5.9 Area under simple curves

### 5.9.1 The rules

**Rule 1.** If f(x) ≥ 0 on [a, b], the area bounded by y = f(x), the x-axis and the ordinates x = a, x = b is

**A = ∫ₐᵇ f(x) dx = ∫ₐᵇ y dx.**

**Rule 2.** If f(x) ≤ 0 on [a, b] (curve below the x-axis), the integral comes out negative. Area is always positive, so

**A = |∫ₐᵇ f(x) dx|.**

**Rule 3.** If the curve crosses the x-axis at c between a and b, split the interval at c, find each part separately, and **add the absolute values**:

A = |∫ₐᶜ f(x) dx| + |∫ᶜᵇ f(x) dx|.

The definite integral gives the **net (signed) area**: parts above the axis count positive, parts below count negative. The geometric area adds both as positive amounts.

**Method for any area question.**
1. Sketch the curve; find where it meets the x-axis (solve f(x) = 0).
2. Shade the region; note which parts lie above and below the axis.
3. Set up one integral for each part, evaluate, take absolute values, and add.
4. Write the answer in square units.

![The curve y = x² − 1 from x = 0 to x = 2. The red part lies below the x-axis, so its integral is −2/3 but its area is 2/3; the blue part above has area 4/3. The total area is 2 square units, while the net integral is only 2/3.](diagrams/c12-applied-mathematics/ch05-area-above-below-axis.svg)

### 5.9.2 Worked examples

**Example 54 (straight line).** Find the area bounded by y = 2x + 1, the x-axis and the lines x = 1 and x = 3.

Solution: On [1, 3], 2x + 1 > 0. A = ∫₁³ (2x + 1) dx = [x² + x]₁³ = 12 − 2 = **10 square units**.

Check by geometry: the region is a trapezium with parallel sides 3 and 7 and width 2, area (1/2)(3 + 7)(2) = 10. ✔

**Example 55 (parabola).** Find the area bounded by y = x², the x-axis and the ordinates x = 0, x = 3.

Solution: A = ∫₀³ x² dx = [x³/3]₀³ = **9 square units**.

**Example 56 (parabola cut by the x-axis).** Find the area enclosed between y = 4 − x² and the x-axis.

Solution: 4 − x² = 0 gives x = ±2, and the curve is above the axis between them. The curve is symmetric (even function), so

A = 2∫₀² (4 − x²) dx = 2[4x − x³/3]₀² = 2(8 − 8/3) = **32/3 square units**.

**Example 57 (region below the axis).** Find the area bounded by y = x² − 4x and the x-axis.

Solution: x² − 4x = x(x − 4) = 0 at x = 0 and x = 4. For 0 < x < 4 the curve is below the axis (try x = 2: y = −4).

∫₀⁴ (x² − 4x) dx = [x³/3 − 2x²]₀⁴ = 64/3 − 32 = −32/3. Area = |−32/3| = **32/3 square units**.

**Example 58 (curve crossing the axis).** Find the area bounded by y = x² − 1, the x-axis and the lines x = 0 and x = 2.

Solution: x² − 1 = 0 at x = 1 (in the interval). Below the axis on [0, 1], above on [1, 2].

∫₀¹ (x² − 1) dx = [x³/3 − x]₀¹ = 1/3 − 1 = −2/3, area 2/3.

∫₁² (x² − 1) dx = [x³/3 − x]₁² = (8/3 − 2) − (1/3 − 1) = 2/3 + 2/3 = 4/3.

Total area = 2/3 + 4/3 = **2 square units**. (The single integral ∫₀² (x² − 1) dx = 2/3 would be wrong as an area.)

**Example 59 (sideways parabola).** Find the area of the region in the first quadrant bounded by the parabola y² = 9x, the x-axis and the line x = 4.

Solution: In the first quadrant y ≥ 0, so y = 3√x.

A = ∫₀⁴ 3√x dx = 3 × (2/3)[x^(3/2)]₀⁴ = 2 × 8 = **16 square units**.

(The parabola is symmetric about the x-axis, so the whole region enclosed by y² = 9x and x = 4 has area 32 square units.)

## 5.10 Cost and revenue from marginal functions

### 5.10.1 Total cost from marginal cost

Let C(x) be the **total cost** of producing x units. The **marginal cost** is MC = dC/dx. Integrating reverses this:

**C(x) = ∫MC dx + k**

- The constant k is fixed by one known value of C. The most common is the **fixed cost** F (overhead cost when nothing is produced): **C(0) = F**.
- If the anti-derivative is a polynomial with no constant term, then k equals the fixed cost directly. If it is not (for example with e^(ax)), k ≠ F; you must solve C(0) = F.
- **Variable cost** = C(x) − F. **Average cost** AC = C(x)/x.
- **Extra cost of raising output from a to b units** = C(b) − C(a) = **∫ₐᵇ MC dx**. The fixed cost cancels, so it is not needed.

### 5.10.2 Total revenue and the demand function from marginal revenue

Let R(x) be the **total revenue** from selling x units at price p per unit, so R(x) = p × x. The **marginal revenue** is MR = dR/dx. Then

**R(x) = ∫MR dx + k, with k found from R(0) = 0** (no sales, no revenue).

Since R = p x, the **demand function** (price as a function of quantity) is **p = R(x)/x**.

### 5.10.3 Profit

Profit P(x) = R(x) − C(x), and marginal profit = MR − MC. Profit is greatest where MR = MC (with the second-derivative test from Chapter 4). The change in profit from a to b units is ∫ₐᵇ (MR − MC) dx.

### 5.10.4 Worked examples

**Example 60.** The marginal cost of producing x units is MC = 3x² − 10x + 15 (₹). The fixed cost is ₹400. Find the total cost and average cost functions, and the cost of producing 10 units.

Solution:

C(x) = ∫(3x² − 10x + 15) dx = x³ − 5x² + 15x + k.

C(0) = 400 gives k = 400. So **C(x) = x³ − 5x² + 15x + 400**.

AC = C(x)/x = **x² − 5x + 15 + 400/x**.

C(10) = 1000 − 500 + 150 + 400 = **₹1,050** (average cost ₹105 per unit).

**Example 61 (exponential marginal cost).** MC = 10e^(0.2x) and the fixed cost is ₹100. Find C(x), and the increase in cost when output rises from 5 to 10 units.

Solution: ∫10e^(0.2x) dx = 10 × e^(0.2x)/0.2 = 50e^(0.2x). So C(x) = 50e^(0.2x) + k.

C(0) = 50 + k = 100, so k = 50 (not 100!). **C(x) = 50e^(0.2x) + 50**.

Increase = ∫₅¹⁰ 10e^(0.2x) dx = [50e^(0.2x)]₅¹⁰ = 50(e² − e) = 50(7.3891 − 2.7183) ≈ **₹233.54**.

**Example 62.** MC = 6x + 4. Find the extra cost of increasing output from 4 to 6 units.

Solution: ∫₄⁶ (6x + 4) dx = [3x² + 4x]₄⁶ = (108 + 24) − (48 + 16) = **₹68**.

**Example 63 (cost given at a level other than zero).** MC = 2x + 5, and the total cost of 10 units is ₹300. Find C(x) and the fixed cost.

Solution: C(x) = x² + 5x + k. C(10) = 100 + 50 + k = 300, so k = 150.

**C(x) = x² + 5x + 150**, fixed cost = C(0) = **₹150**.

**Example 64.** MR = 20 − 4x. Find the total revenue and demand functions.

Solution: R(x) = 20x − 2x² + k. R(0) = 0 gives k = 0.

**R(x) = 20x − 2x²**, and demand **p = R/x = 20 − 2x**.

**Example 65.** MR = 16 − x². Find R(x) and the demand function.

Solution: R(x) = 16x − x³/3 (k = 0 since R(0) = 0). Demand: **p = 16 − x²/3**.

**Example 66 (constant is not zero).** MR = 6/(x + 2)². Find R(x) and the demand function.

Solution: ∫6(x + 2)⁻² dx = −6/(x + 2) + k. R(0) = 0 gives −3 + k = 0, so k = 3.

R(x) = 3 − 6/(x + 2) = (3x + 6 − 6)/(x + 2) = **3x/(x + 2)**. Demand: **p = 3/(x + 2)**.

**Example 67 (profit).** MR = 100 − 6x, MC = 4x + 10 and the fixed cost is ₹50. Find the profit function and the maximum profit.

Solution: R(x) = 100x − 3x² (R(0) = 0). C(x) = 2x² + 10x + 50.

P(x) = R − C = 90x − 5x² − 50.

P′(x) = 90 − 10x = 0 gives x = 9 (same as MR = MC: 100 − 54 = 46 = 36 + 10). P″(x) = −10 < 0, so it is a maximum.

Maximum profit P(9) = 810 − 405 − 50 = **₹355**.

## 5.11 Consumer surplus and producer surplus

### 5.11.1 Demand, supply and market equilibrium

- The **demand function** p = D(x) gives the price at which consumers will buy x units. It is **decreasing**: lower prices, more buyers.
- The **supply function** p = S(x) gives the price at which producers will supply x units. It is **increasing**: higher prices, more supply.
- The market is in **equilibrium** where demand equals supply: **D(x) = S(x)**. The solution x₀ is the **equilibrium quantity** and p₀ = D(x₀) = S(x₀) is the **equilibrium price**. Only positive solutions are economically meaningful.

### 5.11.2 Consumer surplus

Many consumers would have been willing to pay **more** than the market price. The buyer of an early unit would have paid D(x) for it, which is higher than p₀.

- Total amount consumers are **willing** to pay for x₀ units = ∫₀^x₀ D(x) dx (area under the demand curve).
- Amount they **actually** pay = p₀ × x₀ (area of the rectangle of height p₀ and width x₀).

**Consumer surplus: CS = ∫₀^x₀ D(x) dx − p₀x₀**

On the graph, CS is the area **below the demand curve and above the line p = p₀**, from x = 0 to x = x₀. It measures the benefit consumers gain from the market price being lower than what they would pay.

### 5.11.3 Producer surplus

Producers would have been willing to supply early units at the lower price S(x), but every unit is sold at p₀.

- Amount producers **actually receive** = p₀x₀.
- Minimum amount they would **accept** = ∫₀^x₀ S(x) dx (area under the supply curve).

**Producer surplus: PS = p₀x₀ − ∫₀^x₀ S(x) dx**

On the graph, PS is the area **above the supply curve and below the line p = p₀**, from x = 0 to x = x₀.

**Total surplus** (gain to society from trade) = CS + PS = ∫₀^x₀ [D(x) − S(x)] dx, the area between the demand and supply curves up to x₀.

**If the demand law is given as x in terms of p**, first rewrite it as p = D(x) before using the formula.

### 5.11.4 Worked examples

**Example 68 (linear market, drawn below).** Demand p = 40 − 2x and supply p = 10 + x. Find the equilibrium, the consumer surplus and the producer surplus.

Solution:

Equilibrium: 40 − 2x = 10 + x gives 3x = 30, **x₀ = 10**, and p₀ = 40 − 20 = **20**. So p₀x₀ = 200.

CS = ∫₀¹⁰ (40 − 2x) dx − 200 = [40x − x²]₀¹⁰ − 200 = (400 − 100) − 200 = **100**.

PS = 200 − ∫₀¹⁰ (10 + x) dx = 200 − [10x + x²/2]₀¹⁰ = 200 − (100 + 50) = **50**.

Check by geometry: CS is a triangle with base 10 and height 40 − 20 = 20, area 100 ✔; PS is a triangle with base 10 and height 20 − 10 = 10, area 50 ✔. Total surplus = ∫₀¹⁰ (30 − 3x) dx = 300 − 150 = 150 = 100 + 50 ✔.

![Consumer and producer surplus for demand p = 40 − 2x and supply p = 10 + x. They meet at E(10, 20). The blue triangle above p₀ = 20 and below the demand line is CS = 100; the yellow triangle below p₀ and above the supply line is PS = 50.](diagrams/c12-applied-mathematics/ch05-consumer-producer-surplus.svg)

**Example 69 (quadratic demand and supply).** Demand p = 28 − x² and supply p = x² + 2x + 4. Find the equilibrium, CS and PS.

Solution:

Equilibrium: 28 − x² = x² + 2x + 4 → 2x² + 2x − 24 = 0 → x² + x − 12 = 0 → (x + 4)(x − 3) = 0.

Rejecting x = −4: **x₀ = 3**, p₀ = 28 − 9 = **19**, p₀x₀ = 57.

CS = ∫₀³ (28 − x²) dx − 57 = [28x − x³/3]₀³ − 57 = (84 − 9) − 57 = **18**.

PS = 57 − ∫₀³ (x² + 2x + 4) dx = 57 − [x³/3 + x² + 4x]₀³ = 57 − (9 + 9 + 12) = **27**.

**Example 70 (demand with a log integral).** The demand function is p = 20/(x + 1). Find the consumer surplus when the quantity sold is 3 units.

Solution: x₀ = 3, p₀ = 20/4 = 5, p₀x₀ = 15.

∫₀³ 20/(x + 1) dx = 20[log(x + 1)]₀³ = 20 log 4 ≈ 20 × 1.3863 = 27.73.

CS = 20 log 4 − 15 ≈ **12.73**.

**Example 71 (exponential demand).** The demand function is p = 50e^(−x/10). Find CS when 10 units are sold.

Solution: p₀ = 50e⁻¹ ≈ 18.394, so p₀x₀ ≈ 183.94.

∫₀¹⁰ 50e^(−x/10) dx = [−500e^(−x/10)]₀¹⁰ = 500(1 − e⁻¹) ≈ 316.06.

CS = 500(1 − e⁻¹) − 500e⁻¹ = 500 − 1000e⁻¹ ≈ **132.12**.

**Example 72 (producer surplus only).** The supply function is p = 3 + x². Find the producer surplus when the market price is ₹19.

Solution: 3 + x² = 19 gives x₀ = 4 (positive root). p₀x₀ = 76.

∫₀⁴ (3 + x²) dx = [3x + x³/3]₀⁴ = 12 + 64/3 = 100/3.

PS = 76 − 100/3 = **128/3 ≈ 42.67**.

## Summary

- Integration reverses differentiation. F is an anti-derivative of f if F′ = f; all anti-derivatives are F(x) + C.
- ∫f(x) dx (indefinite integral) is a family of curves, each a vertical shift of the others, all with the same slope f(x) at each x. An initial condition fixes C and gives one particular curve.
- Standard results come from reversing known derivatives: power rule (n ≠ −1), ∫dx/x = log|x|, ∫eˣ dx = eˣ, ∫aˣ dx = aˣ/log a, and the forms with ax + b.
- Integration is linear: integrate term by term and take constants outside. There is no product rule.
- Substitution changes the variable to reach a standard form; f′/f integrates to log|f|.
- Partial fractions split a proper rational function; divide first if it is improper. Distinct linear, repeated linear and quadratic factors each have their own form.
- Integration by parts: ∫u g dx = u∫g dx − ∫(u′ ∫g dx) dx, with u chosen by ILATE. ∫eˣ[f + f′] dx = eˣ f + C.
- The definite integral ∫ₐᵇ f dx is the limit of sums of rectangle areas; by the Fundamental Theorem it equals F(b) − F(a). No constant is needed. With substitution, change the limits.
- Properties P0 to P6 (sign change, splitting, a + b − x, even and odd functions) simplify many definite integrals.
- Area under y = f(x) from a to b is ∫ₐᵇ y dx when the curve is above the axis; parts below the axis are taken with a positive sign.
- C(x) = ∫MC dx + k with C(0) = fixed cost; R(x) = ∫MR dx with R(0) = 0; demand p = R/x.
- At equilibrium D(x₀) = S(x₀) = p₀. CS = ∫₀^x₀ D dx − p₀x₀ (above p₀, under demand); PS = p₀x₀ − ∫₀^x₀ S dx (below p₀, above supply).

## Key formulas

| Topic | Formula |
|---|---|
| Power rule | ∫xⁿ dx = xⁿ⁺¹/(n + 1) + C, n ≠ −1 |
| Reciprocal | ∫(1/x) dx = log│x│ + C |
| Exponentials | ∫eˣ dx = eˣ + C; ∫aˣ dx = aˣ/log a + C |
| Linear inner function | ∫(ax + b)ⁿ dx = (ax + b)ⁿ⁺¹/(a(n + 1)) + C; ∫e^(ax+b) dx = e^(ax+b)/a + C; ∫dx/(ax + b) = (1/a) log│ax + b│ + C |
| Special forms | ∫dx/(x² − a²) = (1/2a) log│(x − a)/(x + a)│ + C; ∫dx/(a² − x²) = (1/2a) log│(a + x)/(a − x)│ + C |
| Root forms | ∫dx/√(x² ± a²) = log│x + √(x² ± a²)│ + C |
| Log rule | ∫f′(x)/f(x) dx = log│f(x)│ + C |
| Power of a function | ∫[f(x)]ⁿ f′(x) dx = [f(x)]ⁿ⁺¹/(n + 1) + C |
| By parts | ∫u g dx = u∫g dx − ∫[u′ ∫g dx] dx (ILATE) |
| eˣ form | ∫eˣ[f(x) + f′(x)] dx = eˣ f(x) + C |
| Fundamental Theorem | ∫ₐᵇ f(x) dx = F(b) − F(a) |
| Properties | ∫ₐᵇ f = −∫ᵦᵃ f; ∫ₐᵇ f = ∫ₐᶜ f + ∫ᶜᵇ f; ∫ₐᵇ f(x) dx = ∫ₐᵇ f(a + b − x) dx; ∫₀ᵃ f(x) dx = ∫₀ᵃ f(a − x) dx |
| Even / odd | ∫₋ₐᵃ f = 2∫₀ᵃ f (even), 0 (odd) |
| Area | A = ∫ₐᵇ y dx (curve above axis); A = │∫ₐᵇ y dx│ (below) |
| Total cost | C(x) = ∫MC dx + k, C(0) = fixed cost; AC = C/x |
| Total revenue | R(x) = ∫MR dx + k, R(0) = 0; demand p = R/x |
| Equilibrium | D(x₀) = S(x₀) = p₀ |
| Consumer surplus | CS = ∫₀^x₀ D(x) dx − p₀x₀ |
| Producer surplus | PS = p₀x₀ − ∫₀^x₀ S(x) dx |

## Common mistakes

- **Forgetting + C** in an indefinite integral. It is part of the answer, and examiners deduct for it.
- **Using the power rule for n = −1.** ∫x⁻¹ dx = log|x| + C, not x⁰/0.
- **Dropping the modulus** in log|x| when x can be negative.
- **Forgetting to divide by a** in ∫(ax + b)ⁿ dx or ∫e^(ax+b) dx. Differentiate your answer to check.
- **Integrating a product as the product of integrals.** ∫x eˣ dx is not (x²/2)eˣ; it needs parts.
- **Leaving x in the integral** after a substitution, or forgetting to replace dx by dt.
- **Not changing the limits** after substituting in a definite integral, or changing them and then also substituting back.
- **Splitting an improper fraction into partial fractions directly.** Divide first when degree of numerator ≥ degree of denominator.
- **Missing the 1/(x − a)² term** for a repeated factor (x − a)².
- **Wrong choice in parts**, for example taking eˣ as the first function in ∫x eˣ dx, which makes the integral harder.
- **Subtracting in the wrong order**: always F(upper) − F(lower).
- **Taking the integral as the area when the curve goes below the axis.** Split at the crossing points and add absolute values.
- **Assuming k = fixed cost** when the anti-derivative of MC has its own constant term (for example 50e^(0.2x) has value 50 at x = 0).
- **Forgetting R(0) = 0** when finding total revenue, so the demand function comes out wrong.
- **Swapping CS and PS formulas.** CS uses demand and subtracts p₀x₀ at the end; PS uses supply and starts with p₀x₀.
- **Keeping a negative root** of the equilibrium equation. Quantity cannot be negative.

## Exercise solutions

**1.** Find ∫(x³ + 2x − 5)/√x dx.

Solution: Divide each term by x^(1/2): x^(5/2) + 2x^(1/2) − 5x^(−1/2).

∫ = x^(7/2)/(7/2) + 2x^(3/2)/(3/2) − 5x^(1/2)/(1/2) + C = **(2/7)x^(7/2) + (4/3)x^(3/2) − 10√x + C**.

**2.** Find ∫[3ˣ + e^(2x+1) + (3x − 2)⁴] dx.

Solution: ∫3ˣ dx = 3ˣ/log 3; ∫e^(2x+1) dx = e^(2x+1)/2; ∫(3x − 2)⁴ dx = (3x − 2)⁵/(3 × 5).

Answer: **3ˣ/log 3 + (1/2)e^(2x+1) + (1/15)(3x − 2)⁵ + C**.

**3.** Find f(x) if f′(x) = 4x³ − 6/x² and f(1) = 5.

Solution: f(x) = ∫(4x³ − 6x⁻²) dx = x⁴ − 6x⁻¹/(−1) + C = x⁴ + 6/x + C.

f(1) = 1 + 6 + C = 5, so C = −2. **f(x) = x⁴ + 6/x − 2**.

**4.** The slope of the tangent at any point (x, y) of a curve is 3√x. The curve passes through (4, 20). Find its equation.

Solution: y = ∫3x^(1/2) dx = 3 × (2/3)x^(3/2) + C = 2x^(3/2) + C.

At (4, 20): 20 = 2 × 8 + C, so C = 4. Curve: **y = 2x^(3/2) + 4**.

**5.** Find ∫x²/(1 + x³)³ dx.

Solution: Put t = 1 + x³, dt = 3x² dx, so x² dx = dt/3.

(1/3)∫t⁻³ dt = (1/3)(t⁻²/(−2)) + C = **−1/(6(1 + x³)²) + C**.

**6.** Find ∫dx/(x² − 4x + 3).

Solution: x² − 4x + 3 = (x − 2)² − 1. Put t = x − 2:

∫dt/(t² − 1²) = (1/2) log|(t − 1)/(t + 1)| + C = **(1/2) log|(x − 3)/(x − 1)| + C**.

**7.** Find ∫dx/√(x² − 6x + 5).

Solution: x² − 6x + 5 = (x − 3)² − 4 = (x − 3)² − 2². Put t = x − 3:

∫dt/√(t² − 2²) = log|t + √(t² − 4)| + C = **log|x − 3 + √(x² − 6x + 5)| + C**.

**8.** Find ∫(2x + 1)/((x + 1)(x − 2)) dx.

Solution: 2x + 1 = A(x − 2) + B(x + 1).

x = −1: −1 = −3A, A = 1/3. x = 2: 5 = 3B, B = 5/3.

∫ = **(1/3) log|x + 1| + (5/3) log|x − 2| + C**.

**9.** Find ∫(x² + 1)/(x² − 5x + 6) dx.

Solution: Improper, so divide: (x² + 1)/(x² − 5x + 6) = 1 + (5x − 5)/((x − 2)(x − 3)).

5x − 5 = A(x − 3) + B(x − 2). x = 2: 5 = −A, A = −5. x = 3: 10 = B.

∫ = **x − 5 log|x − 2| + 10 log|x − 3| + C**.

**10.** Find ∫x/((x − 1)²(x + 2)) dx.

Solution: x = A(x − 1)(x + 2) + B(x + 2) + C(x − 1)².

x = 1: 1 = 3B, B = 1/3. x = −2: −2 = 9C, C = −2/9. Coefficient of x²: 0 = A + C, A = 2/9.

∫ = (2/9) log|x − 1| − (1/3)(1/(x − 1)) − (2/9) log|x + 2| + C

= **(2/9) log|(x − 1)/(x + 2)| − 1/(3(x − 1)) + C**.

**11.** Find ∫x³ log x dx.

Solution: First log x, second x³ (∫x³ dx = x⁴/4).

= (x⁴/4) log x − ∫(1/x)(x⁴/4) dx = (x⁴/4) log x − ∫(x³/4) dx = **(x⁴/4) log x − x⁴/16 + C**.

**12.** Find ∫x² eˣ dx.

Solution: = x² eˣ − ∫2x eˣ dx = x² eˣ − 2[(x − 1)eˣ] + C (using ∫x eˣ dx = (x − 1)eˣ)

= **eˣ(x² − 2x + 2) + C**.

**13.** Find ∫eˣ (x − 1)/(x + 1)³ dx.

Solution: (x − 1)/(x + 1)³ = (x + 1 − 2)/(x + 1)³ = 1/(x + 1)² − 2/(x + 1)³.

With f(x) = 1/(x + 1)², f′(x) = −2/(x + 1)³. So the bracket is f + f′, and the integral is **eˣ/(x + 1)² + C**.

**14.** Evaluate ∫₁⁴ (√x + 1/√x) dx.

Solution: [(2/3)x^(3/2) + 2√x]₁⁴ = (16/3 + 4) − (2/3 + 2) = 14/3 + 2 = **20/3**.

**15.** Evaluate ∫₀¹ x² e^(x³) dx.

Solution: Put t = x³, dt = 3x² dx; x = 0 → t = 0, x = 1 → t = 1.

(1/3)∫₀¹ eᵗ dt = (1/3)(e − 1) = **(e − 1)/3** ≈ 0.573.

**16.** Evaluate ∫₀¹ dx/((x + 1)(x + 2)).

Solution: 1/((x + 1)(x + 2)) = 1/(x + 1) − 1/(x + 2).

[log((x + 1)/(x + 2))]₀¹ = log(2/3) − log(1/2) = **log(4/3)** ≈ 0.288.

**17.** Evaluate ∫₋₁² |x³ − x| dx.

Solution: x³ − x = x(x − 1)(x + 1). Sign: ≥ 0 on [−1, 0], ≤ 0 on [0, 1], ≥ 0 on [1, 2].

∫₋₁⁰ (x³ − x) dx = [x⁴/4 − x²/2]₋₁⁰ = 0 − (1/4 − 1/2) = 1/4.

∫₀¹ (x − x³) dx = 1/2 − 1/4 = 1/4.

∫₁² (x³ − x) dx = (4 − 2) − (1/4 − 1/2) = 9/4.

Total = 1/4 + 1/4 + 9/4 = **11/4**.

**18.** Evaluate I = ∫₀⁵ ⁴√(x + 4)/(⁴√(x + 4) + ⁴√(9 − x)) dx.

Solution: By P4, replace x by 5 − x: x + 4 becomes 9 − x and 9 − x becomes x + 4.

I = ∫₀⁵ ⁴√(9 − x)/(⁴√(9 − x) + ⁴√(x + 4)) dx.

Adding: 2I = ∫₀⁵ 1 dx = 5, so **I = 5/2**.

**19.** Find the area bounded by y = x² + 2, the x-axis and the lines x = 1 and x = 2.

Solution: The curve is above the x-axis.

A = ∫₁² (x² + 2) dx = [x³/3 + 2x]₁² = (8/3 + 4) − (1/3 + 2) = 7/3 + 2 = **13/3 square units**.

**20.** The marginal cost of a product is MC = 50 + x/50 and the fixed cost is ₹300. Find (a) the total cost function, (b) the total and average cost of 100 units, (c) the extra cost of increasing output from 100 to 200 units.

Solution:

(a) C(x) = 50x + x²/100 + k, C(0) = 300 → **C(x) = 50x + x²/100 + 300**.

(b) C(100) = 5000 + 100 + 300 = **₹5,400**; average cost = 5400/100 = **₹54**.

(c) ∫₁₀₀²⁰⁰ (50 + x/50) dx = [50x + x²/100]₁₀₀²⁰⁰ = (10000 + 400) − (5000 + 100) = **₹5,300**.

**21.** The marginal revenue is MR = 25 − 2x − x². Find the total revenue and the demand function.

Solution: R(x) = 25x − x² − x³/3 + k; R(0) = 0 → k = 0.

**R(x) = 25x − x² − x³/3**; demand **p = R/x = 25 − x − x²/3**.

**22.** The demand function is p = 18 − 2x − x². Find the consumer surplus when x₀ = 2.

Solution: p₀ = 18 − 4 − 4 = 10, p₀x₀ = 20.

∫₀² (18 − 2x − x²) dx = [18x − x² − x³/3]₀² = 36 − 4 − 8/3 = 88/3.

CS = 88/3 − 20 = **28/3 ≈ 9.33**.

**23.** The supply function is p = (x + 2)². Find the producer surplus when the price is 25.

Solution: (x + 2)² = 25 → x + 2 = 5 (positive) → x₀ = 3. p₀x₀ = 75.

∫₀³ (x + 2)² dx = [(x + 2)³/3]₀³ = (125 − 8)/3 = 39.

PS = 75 − 39 = **36**.

**24. (Case-based)** In a local market for cotton bags, demand is p = 56 − x² and supply is p = x²/3 + 8 (x in hundreds of bags, p in ₹). (a) Find the equilibrium. (b) Find CS. (c) Find PS.

Solution:

(a) 56 − x² = x²/3 + 8 → (4/3)x² = 48 → x² = 36 → **x₀ = 6**, p₀ = 56 − 36 = **₹20**. p₀x₀ = 120.

(b) CS = ∫₀⁶ (56 − x²) dx − 120 = [56x − x³/3]₀⁶ − 120 = (336 − 72) − 120 = **144**.

(c) PS = 120 − ∫₀⁶ (x²/3 + 8) dx = 120 − [x³/9 + 8x]₀⁶ = 120 − (24 + 48) = **48**.

Consumers gain three times as much surplus as producers in this market.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** A firm's marginal cost is MC = 6x + 8 (₹ per unit) and its fixed cost is ₹500. Find the total cost of producing 10 units, and explain why integration of MC alone cannot tell the firm its fixed cost.

::: solve
Step: Integrate the marginal cost: C(x) = ∫(6x + 8) dx = 3x² + 8x + k.
Step: Integration only recovers C up to a constant, because the derivative of any constant is zero; the fixed cost is lost in MC.
Step: Use the extra information C(0) = 500, so k = 500 and C(x) = 3x² + 8x + 500.
Step: C(10) = 300 + 80 + 500 = ₹880.
Answer: Since MC = dC/dx, we have C(x) = ∫(6x + 8) dx = 3x² + 8x + k. The fixed cost does not change with output, so its derivative is zero and it disappears from the marginal cost; integrating MC can only return it as an unknown constant k. It must be supplied separately as C(0) = 500, which gives k = 500. Hence C(x) = 3x² + 8x + 500, and the cost of 10 units is C(10) = 300 + 80 + 500 = ₹880.
:::

**Q2.** Evaluate ∫₀³ (x² − 2x) dx and also find the area bounded by y = x² − 2x, the x-axis and the lines x = 0 and x = 3. Explain why the two answers differ.

::: solve
Step: ∫₀³ (x² − 2x) dx = [x³/3 − x²]₀³ = 9 − 9 = 0.
Step: The curve meets the x-axis at x = 0 and x = 2; it is below the axis on (0, 2) and above it on (2, 3).
Step: ∫₀² (2x − x²) dx = 4 − 8/3 = 4/3, and ∫₂³ (x² − 2x) dx = 0 − (−4/3) = 4/3.
Step: Area = 4/3 + 4/3 = 8/3 square units.
Answer: The definite integral is [x³/3 − x²]₀³ = 9 − 9 = 0. However, y = x(x − 2) is negative for 0 < x < 2 and positive for 2 < x < 3. The part below the axis contributes −4/3 to the integral and the part above contributes +4/3, so they cancel. The integral measures signed area. For the geometric area each part is taken as positive: 4/3 + 4/3 = 8/3 square units. So an area must be found by splitting at x = 2.
:::

### Long answer question (5 marks)

**Q3.** For a commodity, the demand function is p = 60 − 2x − x² and the supply function is p = 3x + 24, where x is in thousands of units and p in ₹. Find the equilibrium price and quantity, the consumer surplus and the producer surplus. Interpret the results and state the total surplus.

::: solve
Step: Equilibrium: 60 − 2x − x² = 3x + 24, so x² + 5x − 36 = 0, (x + 9)(x − 4) = 0, x₀ = 4.
Step: p₀ = 3(4) + 24 = 36, so p₀x₀ = 144.
Step: ∫₀⁴ (60 − 2x − x²) dx = 240 − 16 − 64/3 = 608/3; CS = 608/3 − 144 = 176/3 ≈ 58.67.
Step: ∫₀⁴ (3x + 24) dx = 24 + 96 = 120; PS = 144 − 120 = 24.
Step: Total surplus = 176/3 + 24 = 248/3 ≈ 82.67.
Answer: At equilibrium, quantity demanded equals quantity supplied, so 60 − 2x − x² = 3x + 24. This gives x² + 5x − 36 = 0, that is (x + 9)(x − 4) = 0. A negative quantity is meaningless, so the equilibrium quantity is x₀ = 4 thousand units and the equilibrium price is p₀ = 3(4) + 24 = ₹36. Consumers therefore spend p₀x₀ = 144.
Answer: Consumer surplus is CS = ∫₀⁴ (60 − 2x − x²) dx − p₀x₀ = [60x − x² − x³/3]₀⁴ − 144 = (240 − 16 − 64/3) − 144 = 608/3 − 144 = 176/3 ≈ 58.67. Producer surplus is PS = p₀x₀ − ∫₀⁴ (3x + 24) dx = 144 − [3x²/2 + 24x]₀⁴ = 144 − (24 + 96) = 24. On a graph, CS is the region under the demand curve and above the line p = 36, and PS is the region under p = 36 and above the supply line, both from x = 0 to x = 4.
Answer: Consumers would have been willing to pay about 58.67 (in ₹ thousand, since x is in thousands) more than they actually paid, while producers receive 24 more than the minimum they would have accepted. The total surplus is 176/3 + 24 = 248/3 ≈ 82.67, which also equals ∫₀⁴ [(60 − 2x − x²) − (3x + 24)] dx, the area between the two curves up to the equilibrium. Here consumers gain more than twice as much as producers from trading at the equilibrium price.
:::

## Practice questions

1. (1 mark) Find ∫(1/x + eˣ) dx.
2. (1 mark) Without integrating, write the value of ∫₋₃³ x⁵ dx and give the reason.
3. (2 marks) Find ∫(4x + 3)/(2x² + 3x + 1) dx.
4. (2 marks) The marginal revenue is MR = 12 − 6x. Find the total revenue function and the demand function.
5. (3 marks) Find ∫dx/(x² − 7x + 10).
6. (3 marks) Find ∫(log x)/x² dx.
7. (3 marks) Find the area bounded by y = x² + 1, the x-axis and the ordinates x = 0 and x = 3.
8. (3 marks) Find the equation of the curve through (0, 1) whose slope at any point is 2e²ˣ + 1.
9. (5 marks) Evaluate ∫₀¹ x² eˣ dx.
10. (Case-based, 1 + 1 + 2 marks) A shop sells handmade notebooks. Demand is p = 48 − x² and supply is p = x² + 2x + 8 (x in hundreds, p in ₹). (a) Find the equilibrium quantity and price. (b) Find the consumer surplus. (c) Find the producer surplus.

### Answers

1. **log|x| + eˣ + C**.
2. **0**, because x⁵ is an odd function ((−x)⁵ = −x⁵), and by P6 ∫₋ₐᵃ f(x) dx = 0 for odd f.
3. The derivative of 2x² + 3x + 1 is 4x + 3, the numerator. So the integral is **log|2x² + 3x + 1| + C**.
4. R(x) = 12x − 3x² + k, R(0) = 0 → k = 0. **R(x) = 12x − 3x²**, demand **p = R/x = 12 − 3x**.
5. x² − 7x + 10 = (x − 2)(x − 5). 1 = A(x − 5) + B(x − 2): x = 2 gives A = −1/3; x = 5 gives B = 1/3.
∫ = (1/3) log|x − 5| − (1/3) log|x − 2| + C = **(1/3) log|(x − 5)/(x − 2)| + C**.
6. First log x, second x⁻² (∫x⁻² dx = −1/x).
= log x × (−1/x) − ∫(1/x)(−1/x) dx = −(log x)/x + ∫x⁻² dx = −(log x)/x − 1/x + C = **−(1 + log x)/x + C**.
7. The curve is above the axis. A = ∫₀³ (x² + 1) dx = [x³/3 + x]₀³ = 9 + 3 = **12 square units**.
8. y = ∫(2e²ˣ + 1) dx = e²ˣ + x + C. At (0, 1): 1 = 1 + 0 + C, so C = 0. Curve: **y = e²ˣ + x**.
9. By parts twice: ∫x² eˣ dx = x² eˣ − 2∫x eˣ dx = x² eˣ − 2(x − 1)eˣ = eˣ(x² − 2x + 2).
[eˣ(x² − 2x + 2)]₀¹ = e(1 − 2 + 2) − 1 × (0 − 0 + 2) = **e − 2** ≈ 0.718.
10. (a) 48 − x² = x² + 2x + 8 → 2x² + 2x − 40 = 0 → x² + x − 20 = 0 → (x + 5)(x − 4) = 0 → **x₀ = 4** (400 notebooks), **p₀ = 48 − 16 = ₹32**; p₀x₀ = 128.
(b) CS = ∫₀⁴ (48 − x²) dx − 128 = [48x − x³/3]₀⁴ − 128 = 192 − 64/3 − 128 = **128/3 ≈ 42.67**.
(c) ∫₀⁴ (x² + 2x + 8) dx = 64/3 + 16 + 32 = 208/3. PS = 128 − 208/3 = **176/3 ≈ 58.67**.
