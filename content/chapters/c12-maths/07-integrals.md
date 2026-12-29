---
title: Integrals
chapter: 7
summary: Integration as the inverse process of differentiation, indefinite integrals and their properties, the standard integrals, integration by substitution, by trigonometric identities, by partial fractions and by parts, the special integrals of types 1/(x² ± a²), 1/√(x² ± a²), 1/√(a² − x²), (px + q)/(ax² + bx + c), √(a² ± x²), √(x² − a²), the definite integral, the area function and the two fundamental theorems of calculus, definite integrals by substitution and the properties P0–P7 of definite integrals. NCERT Class 12 Mathematics, Chapter 7, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Mathematics Part II, Class 12, Chapter 7, current rationalised book), in book order:

- ✅ 7.1 Introduction · differentiation and integration as inverse processes · the two problems that lead to integral calculus (finding a function from its derivative; finding areas)
- ✅ 7.2 Integration as an Inverse Process of Differentiation · anti-derivative (primitive) · indefinite integral and the constant of integration · the symbols and terms used · table of 13 standard formulae
- ✅ 7.2.1 Some properties of indefinite integral · properties (I)–(V) · Examples 1–4
- ✅ 7.3 Methods of Integration · 7.3.1 Integration by substitution · ∫tan x, ∫cot x, ∫sec x, ∫cosec x · Examples 5–6 · 7.3.2 Integration using trigonometric identities · Example 7
- ✅ 7.4 Integrals of Some Particular Functions · six special integrals with proofs · the forms 1/(ax² + bx + c), 1/√(ax² + bx + c), (px + q)/(ax² + bx + c), (px + q)/√(ax² + bx + c) · Examples 8–10
- ✅ 7.5 Integration by Partial Fractions · table of five forms of partial fractions · Examples 11–16
- ✅ 7.6 Integration by Parts · the rule and how to choose the first function · Examples 17–21 · 7.6.1 Integral of the type ∫eˣ[f(x) + f′(x)] dx · Example 22 · 7.6.2 Integrals of some more types (√(x² − a²), √(x² + a²), √(a² − x²), √(ax² + bx + c)) · Examples 23–24
- ✅ 7.7 Definite Integral · notation, limits of integration
- ✅ 7.8 Fundamental Theorem of Calculus · 7.8.1 Area function · 7.8.2 First fundamental theorem · 7.8.3 Second fundamental theorem · steps for evaluating · Example 25
- ✅ 7.9 Evaluation of Definite Integrals by Substitution · Examples 26–27
- ✅ 7.10 Some Properties of Definite Integrals · P0–P7 with proofs · Examples 28–34
- ✅ Miscellaneous Examples 35–42
- ✅ Summary
- ✅ All NCERT exercise questions solved (Exercise 7.1, 7.2, 7.3, 7.4, 7.5, 7.6, 7.7, 7.8, 7.9, 7.10 and the Miscellaneous Exercise on Chapter 7)

> **CBSE 2026-27:** This chapter is part of **Unit III Calculus** (35 marks for the whole unit, together with Continuity and Differentiability, Applications of Derivatives, Applications of the Integrals and Differential Equations). The syllabus covers: integration as the inverse process of differentiation; integration of a variety of functions **by substitution, by partial fractions and by parts**; evaluation of simple integrals of the types ∫dx/(x² ± a²), ∫dx/√(x² ± a²), ∫dx/√(a² − x²), ∫dx/(ax² + bx + c), ∫dx/√(ax² + bx + c), ∫(px + q)/(ax² + bx + c) dx, ∫(px + q)/√(ax² + bx + c) dx, ∫√(a² ± x²) dx, ∫√(x² − a²) dx and ∫√(ax² + bx + c) dx; the **fundamental theorem of calculus (without proof)**; basic **properties of definite integrals** and evaluation of definite integrals. The **definite integral as the limit of a sum** (old Section 7.7.1 and old Exercise 7.8), the geometrical interpretation of the indefinite integral, and the comparison between differentiation and integration were removed in the 2023 rationalisation and are not examined. Because of this, the old Exercises 7.9, 7.10 and 7.11 are now numbered **7.8, 7.9 and 7.10**, and the Miscellaneous Exercise now has **40** questions.

## 7.1 Introduction

Differential calculus starts from a function and finds its derivative. **Integral calculus** goes the other way, and grew out of two kinds of problems:

1. **The inverse problem.** Given the derivative of a function, find the function itself. For example, if the velocity of a particle is known at every instant, find its position.
2. **The area problem.** Find the area of a region bounded by the graphs of functions, under certain conditions.

The first problem leads to the **indefinite integral** and the second to the **definite integral**; together they form integral calculus. The two are tied together by a remarkable result called the **Fundamental Theorem of Calculus**, which turns the definite integral into an everyday tool for science, engineering, economics and many other subjects.

In this chapter we restrict ourselves to indefinite and definite integrals, their basic properties and the main methods of integration.

## 7.2 Integration as an Inverse Process of Differentiation

Integration undoes differentiation. Instead of being given a function and asked for its derivative, we are given a derivative and asked for an original function. Such an original function is called an **anti-derivative** (or **primitive**).

For instance, we know

- d/dx (sin x) = cos x
- d/dx (x³/3) = x²
- d/dx (eˣ) = eˣ

So sin x is an anti-derivative of cos x, x³/3 is an anti-derivative of x², and eˣ is an anti-derivative of eˣ.

**Anti-derivatives are not unique.** Since the derivative of a constant is zero, d/dx (sin x + C) = cos x for every real number C. So cos x has infinitely many anti-derivatives: sin x, sin x + 1, sin x − √2, sin x + π, and so on. Similarly x³/3 + C and eˣ + C, for any constant C, are anti-derivatives of x² and eˣ.

**Any two anti-derivatives differ by a constant.** Suppose g and h are both anti-derivatives of f on an interval I, so g′(x) = h′(x) = f(x). Then d/dx [g(x) − h(x)] = 0 on I. A function whose derivative is zero at every point of an interval is constant there (a consequence of the Mean Value Theorem). So g(x) − h(x) = C, that is, g(x) = h(x) + C.

This means: **if F is one anti-derivative of f, then the whole family of anti-derivatives of f is F(x) + C, C ∈ ℝ**, and C is called an **arbitrary constant** (or **parameter**). Choosing different values of C picks out different members of the family.

**Definition (indefinite integral).** If d/dx F(x) = f(x) on an interval I, we write

**∫ f(x) dx = F(x) + C**

and call it the **indefinite integral** of f with respect to x. It stands for the whole family of anti-derivatives of f.

The words and symbols used:

| Symbol or term | Meaning |
|---|---|
| ∫ f(x) dx | integral of f with respect to x |
| f(x) in ∫ f(x) dx | **integrand** |
| x in ∫ f(x) dx | **variable of integration** |
| integrate | find the integral |
| an integral of f | a function F with F′(x) = f(x) |
| integration | the process of finding the integral |
| constant of integration | any real number C, treated as a constant function |

**Standard formulae.** Every derivative formula you know gives an integral formula, read in the reverse direction:

| | Derivative | Integral (anti-derivative) |
|---|---|---|
| (i) | d/dx (xⁿ⁺¹/(n + 1)) = xⁿ | ∫ xⁿ dx = xⁿ⁺¹/(n + 1) + C, n ≠ −1; in particular ∫ dx = x + C |
| (ii) | d/dx (sin x) = cos x | ∫ cos x dx = sin x + C |
| (iii) | d/dx (−cos x) = sin x | ∫ sin x dx = −cos x + C |
| (iv) | d/dx (tan x) = sec²x | ∫ sec²x dx = tan x + C |
| (v) | d/dx (−cot x) = cosec²x | ∫ cosec²x dx = −cot x + C |
| (vi) | d/dx (sec x) = sec x tan x | ∫ sec x tan x dx = sec x + C |
| (vii) | d/dx (−cosec x) = cosec x cot x | ∫ cosec x cot x dx = −cosec x + C |
| (viii) | d/dx (sin⁻¹x) = 1/√(1 − x²) | ∫ dx/√(1 − x²) = sin⁻¹x + C |
| (ix) | d/dx (−cos⁻¹x) = 1/√(1 − x²) | ∫ dx/√(1 − x²) = −cos⁻¹x + C |
| (x) | d/dx (tan⁻¹x) = 1/(1 + x²) | ∫ dx/(1 + x²) = tan⁻¹x + C |
| (xi) | d/dx (eˣ) = eˣ | ∫ eˣ dx = eˣ + C |
| (xii) | d/dx (log │x│) = 1/x | ∫ (1/x) dx = log │x│ + C |
| (xiii) | d/dx (aˣ/log a) = aˣ | ∫ aˣ dx = aˣ/log a + C (a > 0, a ≠ 1) |

> **Note:** In practice we do not specify the interval each time; a formula is understood to hold on any interval where the functions involved are defined. In (viii) and (ix), sin⁻¹x and −cos⁻¹x are both anti-derivatives of the same function, which is fine because sin⁻¹x + cos⁻¹x = π/2 is a constant. Throughout, "log" means the natural logarithm (base e).

### 7.2.1 Some properties of indefinite integral

**(I) Differentiation and integration undo each other** (up to a constant):

d/dx ∫ f(x) dx = f(x), and ∫ f′(x) dx = f(x) + C.

*Reason.* If F is an anti-derivative of f, then d/dx ∫ f(x) dx = d/dx [F(x) + C] = F′(x) = f(x). For the second statement, f is itself an anti-derivative of f′, so ∫ f′(x) dx = f(x) + C.

**(II) Two indefinite integrals with the same derivative represent the same family of curves**, so they are **equivalent**.

*Reason.* If d/dx ∫ f(x) dx − d/dx ∫ g(x) dx = 0, then ∫ f(x) dx − ∫ g(x) dx = C, a constant. So the two families {F(x) + C₁} and {G(x) + C₂} are the same set of functions; we write ∫ f(x) dx = ∫ g(x) dx.

> **Remark:** For this reason the statement "∫ f(x) dx = ∫ g(x) dx" really means that the two families are the same, not that two particular functions are equal.

**(III) The integral of a sum is the sum of the integrals:**

∫ [f(x) + g(x)] dx = ∫ f(x) dx + ∫ g(x) dx.

*Reason.* By (I), the derivative of the left side is f(x) + g(x), and the derivative of the right side is also f(x) + g(x). By (II) the two sides are equivalent.

**(IV) A constant factor can be taken out:** for any real number k,

∫ k f(x) dx = k ∫ f(x) dx.

*Reason.* Both sides have derivative k f(x).

**(V) Linearity.** Combining (III) and (IV), for functions f₁, f₂, …, fₙ and real numbers k₁, k₂, …, kₙ:

∫ [k₁f₁(x) + k₂f₂(x) + … + kₙfₙ(x)] dx = k₁∫ f₁(x) dx + k₂∫ f₂(x) dx + … + kₙ∫ fₙ(x) dx.

**Finding an anti-derivative by inspection.** We look for a function whose derivative is the given function, using the derivative formulas we know.

**Example 1.** Write an anti-derivative of each function by inspection: (i) cos 2x (ii) 3x² + 4x³ (iii) 1/x, x ≠ 0.

*Solution.*

(i) We want a function whose derivative is cos 2x. Since d/dx (sin 2x) = 2 cos 2x, we have cos 2x = (1/2) d/dx (sin 2x) = d/dx ((1/2) sin 2x). An anti-derivative is **(1/2) sin 2x**.

(ii) d/dx (x³ + x⁴) = 3x² + 4x³. An anti-derivative is **x³ + x⁴**.

(iii) For x > 0, d/dx (log x) = 1/x. For x < 0, d/dx [log (−x)] = (1/(−x)) × (−1) = 1/x. Combining the two, d/dx (log |x|) = 1/x, so an anti-derivative is **log |x|**.

**Example 2.** Find (i) ∫ (x³ − 1)/x² dx (ii) ∫ (x^(2/3) + 1) dx (iii) ∫ (x^(3/2) + 2eˣ − 1/x) dx.

*Solution.*

(i) (x³ − 1)/x² = x − x⁻². So ∫ (x − x⁻²) dx = x²/2 − x⁻¹/(−1) + C = **x²/2 + 1/x + C**.

(ii) ∫ x^(2/3) dx + ∫ dx = x^(5/3)/(5/3) + x + C = **(3/5) x^(5/3) + x + C**.

(iii) ∫ x^(3/2) dx + 2∫ eˣ dx − ∫ (1/x) dx = x^(5/2)/(5/2) + 2eˣ − log |x| + C = **(2/5) x^(5/2) + 2eˣ − log |x| + C**.

**Example 3.** Find (i) ∫ (sin x + cos x) dx (ii) ∫ cosec x (cosec x + cot x) dx (iii) ∫ (1 − sin x)/cos²x dx.

*Solution.*

(i) ∫ sin x dx + ∫ cos x dx = **−cos x + sin x + C**.

(ii) ∫ (cosec²x + cosec x cot x) dx = **−cot x − cosec x + C**.

(iii) (1 − sin x)/cos²x = 1/cos²x − (sin x/cos x)(1/cos x) = sec²x − tan x sec x. So the integral is **tan x − sec x + C**.

**Example 4.** Find the anti-derivative F of f(x) = 4x³ − 6 for which F(0) = 3.

*Solution.* An anti-derivative of 4x³ − 6 is x⁴ − 6x, so F(x) = x⁴ − 6x + C for some constant C. Using F(0) = 3: 0 − 0 + C = 3, so C = 3. Hence **F(x) = x⁴ − 6x + 3**.

> **Remarks:** (i) If F is an anti-derivative of f, so is F + C. Given one extra condition, such as the value of F at one point, exactly one member of the family is fixed, as in Example 4. (ii) Sometimes the anti-derivative cannot be written in terms of elementary functions at all (polynomial, log, exponential, trigonometric and inverse trigonometric functions and their combinations). For example, ∫ e^(−x²) dx cannot be expressed in this way, even though the function e^(−x²) has anti-derivatives.

## 7.3 Methods of Integration

Direct inspection only works when we can recognise the integrand as a known derivative. For harder integrands we try to **reduce the integral to a standard form**. The main methods are:

1. Integration by **substitution**
2. Integration using **partial fractions**
3. Integration **by parts**

Rewriting with **trigonometric identities** is also very useful.

![Flowchart for choosing a method: first look for a standard form, then for a function together with its derivative (substitution), then a factorisable rational function (partial fractions), then a quadratic in the denominator or under a root (complete the square), then a product of two different kinds of function (by parts); otherwise rewrite with identities and try again](diagrams/c12-maths/ch07-method-flowchart.svg)

### 7.3.1 Integration by substitution

Changing the independent variable x to t by putting **x = g(t)** often turns a given integral into a standard one.

Let I = ∫ f(x) dx. Put x = g(t), so that dx/dt = g′(t). We write **dx = g′(t) dt**. Then

**I = ∫ f(x) dx = ∫ f(g(t)) g′(t) dt.**

*Why it works:* by the chain rule, d/dt ∫ f(x) dx = (d/dx ∫ f(x) dx) × dx/dt = f(x) g′(t) = f(g(t)) g′(t). So both sides have the same derivative with respect to t.

In practice it is usually easier to spot a function **u = g(x) whose derivative g′(x) is also present** in the integrand, and to put t = g(x), dt = g′(x) dx. There is no fixed rule for choosing the substitution; experience and practice help. After integrating in t, always **substitute back** to get the answer in x.

**Example 5.** Integrate with respect to x: (i) sin mx (ii) 2x sin (x² + 1) (iii) tan⁴√x sec²√x / √x (iv) sin (tan⁻¹x)/(1 + x²).

*Solution.*

(i) Put mx = t, so m dx = dt, dx = dt/m.
∫ sin mx dx = (1/m) ∫ sin t dt = −(1/m) cos t + C = **−(1/m) cos mx + C**.

(ii) The derivative of x² + 1 is 2x. Put x² + 1 = t, so 2x dx = dt.
∫ 2x sin (x² + 1) dx = ∫ sin t dt = −cos t + C = **−cos (x² + 1) + C**.

(iii) The derivative of √x is 1/(2√x). Put √x = t, so dx/(2√x) = dt, that is dx/√x = 2 dt.
∫ tan⁴√x sec²√x dx/√x = 2∫ tan⁴t sec²t dt. Put tan t = u, sec²t dt = du: 2∫ u⁴ du = (2/5)u⁵ + C = **(2/5) tan⁵√x + C**.

(iv) The derivative of tan⁻¹x is 1/(1 + x²). Put tan⁻¹x = t, dx/(1 + x²) = dt.
∫ sin t dt = −cos t + C = **−cos (tan⁻¹x) + C**.

**Four standard integrals found by substitution.**

(i) **∫ tan x dx = log |sec x| + C.**
∫ tan x dx = ∫ sin x/cos x dx. Put cos x = t, so −sin x dx = dt. Then ∫ tan x dx = −∫ dt/t = −log |t| + C = −log |cos x| + C = log |sec x| + C.

(ii) **∫ cot x dx = log |sin x| + C.**
∫ cos x/sin x dx. Put sin x = t, cos x dx = dt: ∫ dt/t = log |t| + C = log |sin x| + C.

(iii) **∫ sec x dx = log |sec x + tan x| + C.**
Multiply and divide by (sec x + tan x): ∫ sec x (sec x + tan x)/(sec x + tan x) dx. Put sec x + tan x = t; then dt = (sec x tan x + sec²x) dx = sec x (tan x + sec x) dx. So the integral is ∫ dt/t = log |t| + C = log |sec x + tan x| + C.

(iv) **∫ cosec x dx = log |cosec x − cot x| + C.**
Multiply and divide by (cosec x + cot x) and put cosec x + cot x = t, so dt = −cosec x (cosec x + cot x) dx. Then ∫ cosec x dx = −∫ dt/t = −log |cosec x + cot x| + C. Since (cosec x + cot x)(cosec x − cot x) = cosec²x − cot²x = 1, we have −log |cosec x + cot x| = log |cosec x − cot x|. So ∫ cosec x dx = log |cosec x − cot x| + C.

**Example 6.** Find (i) ∫ sin³x cos²x dx (ii) ∫ sin x/sin (x + a) dx (iii) ∫ 1/(1 + tan x) dx.

*Solution.*

(i) Write sin³x cos²x = sin²x cos²x sin x = (1 − cos²x) cos²x sin x. Put cos x = t, so −sin x dx = dt.
∫ sin³x cos²x dx = −∫ (1 − t²) t² dt = −∫ (t² − t⁴) dt = −t³/3 + t⁵/5 + C = **−(1/3) cos³x + (1/5) cos⁵x + C**.

(ii) Put x + a = t, dx = dt. Then sin x = sin (t − a) = sin t cos a − cos t sin a.
∫ sin (t − a)/sin t dt = ∫ (cos a − cot t sin a) dt = t cos a − sin a log |sin t| + C₁
= (x + a) cos a − sin a log |sin (x + a)| + C₁ = **x cos a − sin a log |sin (x + a)| + C**, where C = C₁ + a cos a is another arbitrary constant.

(iii) 1/(1 + tan x) = cos x/(cos x + sin x). Write the numerator as half of [(cos x + sin x) + (cos x − sin x)]:
∫ cos x/(cos x + sin x) dx = (1/2) ∫ dx + (1/2) ∫ (cos x − sin x)/(cos x + sin x) dx.
In the second integral put cos x + sin x = t, (cos x − sin x) dx = dt: it equals log |t|.
So the answer is **x/2 + (1/2) log |cos x + sin x| + C**.

### 7.3.2 Integration using trigonometric identities

When the integrand is a power or a product of trigonometric functions, we first rewrite it with identities so that it becomes a sum of functions we can integrate. The identities used most are:

- cos²x = (1 + cos 2x)/2, sin²x = (1 − cos 2x)/2
- 2 sin A cos B = sin (A + B) + sin (A − B)
- 2 cos A cos B = cos (A + B) + cos (A − B)
- 2 sin A sin B = cos (A − B) − cos (A + B)
- sin 3x = 3 sin x − 4 sin³x, cos 3x = 4 cos³x − 3 cos x
- 1 + tan²x = sec²x, 1 + cot²x = cosec²x

**Example 7.** Find (i) ∫ cos²x dx (ii) ∫ sin 2x cos 3x dx (iii) ∫ sin³x dx.

*Solution.*

(i) ∫ cos²x dx = ∫ (1 + cos 2x)/2 dx = (1/2)∫ dx + (1/2)∫ cos 2x dx = **x/2 + (1/4) sin 2x + C**.

(ii) sin 2x cos 3x = (1/2)[sin 5x + sin (2x − 3x)] = (1/2)[sin 5x − sin x].
∫ sin 2x cos 3x dx = (1/2)[−cos 5x/5 + cos x] + C = **−(1/10) cos 5x + (1/2) cos x + C**.

(iii) From sin 3x = 3 sin x − 4 sin³x, sin³x = (3 sin x − sin 3x)/4.
∫ sin³x dx = (3/4)∫ sin x dx − (1/4)∫ sin 3x dx = **−(3/4) cos x + (1/12) cos 3x + C**.

*Another way:* ∫ sin³x dx = ∫ (1 − cos²x) sin x dx. Put cos x = t, −sin x dx = dt: −∫ (1 − t²) dt = −t + t³/3 + C = **−cos x + (1/3) cos³x + C**.

> **Remark:** The two answers to (iii) look different, but using cos 3x = 4cos³x − 3cos x they are the same: −(3/4)cos x + (1/12)(4cos³x − 3cos x) = −cos x + (1/3)cos³x. Two correct answers to an indefinite integral may differ by a constant (here they happen to be identical); always check by differentiating if you are unsure.

## 7.4 Integrals of Some Particular Functions

Six special integrals occur again and again. We first prove them and then use them to handle any integrand with a quadratic ax² + bx + c in the denominator or under a square root.

| | Integral | Result |
|---|---|---|
| (1) | ∫ dx/(x² − a²) | (1/2a) log │(x − a)/(x + a)│ + C |
| (2) | ∫ dx/(a² − x²) | (1/2a) log │(a + x)/(a − x)│ + C |
| (3) | ∫ dx/(x² + a²) | (1/a) tan⁻¹(x/a) + C |
| (4) | ∫ dx/√(x² − a²) | log │x + √(x² − a²)│ + C |
| (5) | ∫ dx/√(a² − x²) | sin⁻¹(x/a) + C |
| (6) | ∫ dx/√(x² + a²) | log │x + √(x² + a²)│ + C |

**Proofs.**

(1) 1/(x² − a²) = 1/((x − a)(x + a)) = (1/2a) [(x + a) − (x − a)]/((x − a)(x + a)) = (1/2a) [1/(x − a) − 1/(x + a)].
So ∫ dx/(x² − a²) = (1/2a) [log |x − a| − log |x + a|] + C = (1/2a) log |(x − a)/(x + a)| + C.

(2) 1/(a² − x²) = (1/2a) [(a + x) + (a − x)]/((a + x)(a − x)) = (1/2a) [1/(a − x) + 1/(a + x)].
∫ dx/(a − x) = −log |a − x|, so ∫ dx/(a² − x²) = (1/2a) [−log |a − x| + log |a + x|] + C = (1/2a) log |(a + x)/(a − x)| + C.

> **Note:** The way the fraction is split in (1) and (2) is itself the method of partial fractions, studied in Section 7.5.

(3) Put x = a tan θ, dx = a sec²θ dθ. Then x² + a² = a² sec²θ, and
∫ dx/(x² + a²) = ∫ a sec²θ dθ/(a² sec²θ) = (1/a) ∫ dθ = θ/a + C = (1/a) tan⁻¹(x/a) + C.

(4) Put x = a sec θ, dx = a sec θ tan θ dθ. Then √(x² − a²) = a tan θ, and
∫ dx/√(x² − a²) = ∫ a sec θ tan θ dθ/(a tan θ) = ∫ sec θ dθ = log |sec θ + tan θ| + C₁
= log |x/a + √(x²/a² − 1)| + C₁ = log |x + √(x² − a²)| − log |a| + C₁ = log |x + √(x² − a²)| + C, with C = C₁ − log |a|.

(5) Put x = a sin θ, dx = a cos θ dθ. Then √(a² − x²) = a cos θ, and
∫ dx/√(a² − x²) = ∫ a cos θ dθ/(a cos θ) = ∫ dθ = θ + C = sin⁻¹(x/a) + C.

(6) Put x = a tan θ, dx = a sec²θ dθ. Then √(x² + a²) = a sec θ, and
∫ dx/√(x² + a²) = ∫ a sec²θ dθ/(a sec θ) = ∫ sec θ dθ = log |sec θ + tan θ| + C₁ = log |x/a + √(x²/a² + 1)| + C₁ = log |x + √(x² + a²)| + C.

**Integrands with a general quadratic.** The six results above lead to four more types.

(7) **∫ dx/(ax² + bx + c).** Complete the square:

ax² + bx + c = a [x² + (b/a)x + c/a] = a [(x + b/2a)² + (c/a − b²/4a²)].

Put x + b/2a = t, dx = dt, and write c/a − b²/4a² = ± k² (according to its sign). The integral becomes (1/a) ∫ dt/(t² ± k²), which is of type (1) or (3).

(8) **∫ dx/√(ax² + bx + c).** Completing the square in the same way reduces it to type (4), (5) or (6).

(9) **∫ (px + q)/(ax² + bx + c) dx.** Find constants A and B with

px + q = A · d/dx (ax² + bx + c) + B = A(2ax + b) + B,

by comparing the coefficients of x and the constant terms. Then the integral splits into A ∫ (2ax + b)/(ax² + bx + c) dx = A log |ax² + bx + c| and B ∫ dx/(ax² + bx + c), which is type (7).

(10) **∫ (px + q)/√(ax² + bx + c) dx.** Split px + q exactly as in (9). The first part gives A ∫ (2ax + b)/√(ax² + bx + c) dx = 2A √(ax² + bx + c) (substitute t = ax² + bx + c), and the second part is type (8).

**Example 8.** Find (i) ∫ dx/(x² − 16) (ii) ∫ dx/√(2x − x²).

*Solution.*

(i) x² − 16 = x² − 4². By formula (1): ∫ dx/(x² − 16) = **(1/8) log |(x − 4)/(x + 4)| + C**.

(ii) 2x − x² = −(x² − 2x + 1) + 1 = 1 − (x − 1)². Put x − 1 = t, dx = dt:
∫ dt/√(1 − t²) = sin⁻¹t + C = **sin⁻¹(x − 1) + C**.

**Example 9.** Find (i) ∫ dx/(x² − 6x + 13) (ii) ∫ dx/(3x² + 13x − 10) (iii) ∫ dx/√(5x² − 2x).

*Solution.*

(i) x² − 6x + 13 = (x − 3)² + 4 = (x − 3)² + 2². Put x − 3 = t:
∫ dt/(t² + 2²) = (1/2) tan⁻¹(t/2) + C = **(1/2) tan⁻¹((x − 3)/2) + C**.

(ii) 3x² + 13x − 10 = 3 [x² + (13/3)x − 10/3] = 3 [(x + 13/6)² − 169/36 − 120/36] = 3 [(x + 13/6)² − (17/6)²].
So the integral is (1/3) ∫ dx/((x + 13/6)² − (17/6)²). By formula (1) with t = x + 13/6 and a = 17/6:
= (1/3) × (1/(2 × 17/6)) log |(x + 13/6 − 17/6)/(x + 13/6 + 17/6)| + C₁ = (1/17) log |(x − 2/3)/(x + 5)| + C₁
= (1/17) log |(3x − 2)/(x + 5)| + (1/17) log (1/3) + C₁ = **(1/17) log |(3x − 2)/(x + 5)| + C**, where C = C₁ + (1/17) log (1/3).

(iii) 5x² − 2x = 5 [x² − (2/5)x] = 5 [(x − 1/5)² − (1/5)²]. So
∫ dx/√(5x² − 2x) = (1/√5) ∫ dx/√((x − 1/5)² − (1/5)²). By formula (4):
= **(1/√5) log |x − 1/5 + √(x² − (2/5)x)| + C**.

**Example 10.** Find (i) ∫ (x + 2)/(2x² + 6x + 5) dx (ii) ∫ (x + 3)/√(5 − 4x − x²) dx.

*Solution.*

(i) d/dx (2x² + 6x + 5) = 4x + 6. Write x + 2 = A(4x + 6) + B. Comparing: 4A = 1 and 6A + B = 2, so A = 1/4 and B = 1/2.

∫ (x + 2)/(2x² + 6x + 5) dx = (1/4) ∫ (4x + 6)/(2x² + 6x + 5) dx + (1/2) ∫ dx/(2x² + 6x + 5) = (1/4) I₁ + (1/2) I₂.

I₁: put 2x² + 6x + 5 = t, (4x + 6) dx = dt, so I₁ = log |2x² + 6x + 5| + C₁.

I₂ = (1/2) ∫ dx/(x² + 3x + 5/2) = (1/2) ∫ dx/((x + 3/2)² + (1/2)²) = (1/2) × (1/(1/2)) tan⁻¹((x + 3/2)/(1/2)) + C₂ = tan⁻¹(2x + 3) + C₂.

So the integral is **(1/4) log |2x² + 6x + 5| + (1/2) tan⁻¹(2x + 3) + C**.

(ii) d/dx (5 − 4x − x²) = −4 − 2x. Write x + 3 = A(−4 − 2x) + B. Comparing: −2A = 1 and −4A + B = 3, so A = −1/2 and B = 1.

∫ (x + 3)/√(5 − 4x − x²) dx = −(1/2) ∫ (−4 − 2x)/√(5 − 4x − x²) dx + ∫ dx/√(5 − 4x − x²).

First part: put 5 − 4x − x² = t, (−4 − 2x) dx = dt: −(1/2) ∫ dt/√t = −(1/2) × 2√t = −√(5 − 4x − x²).

Second part: 5 − 4x − x² = 9 − (x + 2)², so ∫ dx/√(3² − (x + 2)²) = sin⁻¹((x + 2)/3).

So the integral is **−√(5 − 4x − x²) + sin⁻¹((x + 2)/3) + C**.

## 7.5 Integration by Partial Fractions

A **rational function** is a ratio P(x)/Q(x) of two polynomials with Q(x) ≠ 0, for example (2x − 1)/(x² + x − 6).

- It is **proper** if the degree of P(x) is less than the degree of Q(x), and **improper** otherwise.
- An improper rational function can always be reduced by long division: P(x)/Q(x) = T(x) + P₁(x)/Q(x), where T(x) is a polynomial (easy to integrate) and P₁(x)/Q(x) is proper.

So we only need to integrate **proper** rational functions. Here we take only those whose denominator factorises into linear factors and quadratic factors x² + bx + c that cannot be factorised further. Such a function can be written as a sum of simpler fractions, its **partial fractions**, each of which we can integrate. The constants A, B, C, … are found by clearing denominators and either comparing coefficients or putting convenient values of x.

| No. | Form of the rational function | Form of the partial fractions |
|---|---|---|
| 1 | (px + q)/((x − a)(x − b)), a ≠ b | A/(x − a) + B/(x − b) |
| 2 | (px + q)/(x − a)² | A/(x − a) + B/(x − a)² |
| 3 | (px² + qx + r)/((x − a)(x − b)(x − c)) | A/(x − a) + B/(x − b) + C/(x − c) |
| 4 | (px² + qx + r)/((x − a)²(x − b)) | A/(x − a) + B/(x − a)² + C/(x − b) |
| 5 | (px² + qx + r)/((x − a)(x² + bx + c)) | A/(x − a) + (Bx + C)/(x² + bx + c) |

In form 5, x² + bx + c is a quadratic that **cannot be factorised** over the reals.

**Example 11.** Find ∫ dx/((x + 1)(x + 2)).

*Solution.* Write 1/((x + 1)(x + 2)) = A/(x + 1) + B/(x + 2). Then 1 = A(x + 2) + B(x + 1). Comparing coefficients: A + B = 0 and 2A + B = 1, so A = 1 and B = −1.

∫ dx/((x + 1)(x + 2)) = ∫ dx/(x + 1) − ∫ dx/(x + 2) = log |x + 1| − log |x + 2| + C = **log |(x + 1)/(x + 2)| + C**.

> **Remark:** Here the equation 1 = A(x + 2) + B(x + 1) is an **identity**, true for every x, which is why we may compare coefficients (or put x = −1 and x = −2 directly).

**Example 12.** Find ∫ (x² + 1)/(x² − 5x + 6) dx.

*Solution.* The integrand is improper (both degrees are 2). Dividing:

(x² + 1)/(x² − 5x + 6) = 1 + (5x − 5)/(x² − 5x + 6) = 1 + (5x − 5)/((x − 2)(x − 3)).

Let (5x − 5)/((x − 2)(x − 3)) = A/(x − 2) + B/(x − 3), so 5x − 5 = A(x − 3) + B(x − 2). Comparing: A + B = 5 and 3A + 2B = 5, giving A = −5 and B = 10.

∫ (x² + 1)/(x² − 5x + 6) dx = ∫ dx − 5 ∫ dx/(x − 2) + 10 ∫ dx/(x − 3) = **x − 5 log |x − 2| + 10 log |x − 3| + C**.

**Example 13.** Find ∫ (3x − 2)/((x + 1)²(x + 3)) dx.

*Solution.* (3x − 2)/((x + 1)²(x + 3)) = A/(x + 1) + B/(x + 1)² + C/(x + 3), so

3x − 2 = A(x + 1)(x + 3) + B(x + 3) + C(x + 1)².

Comparing coefficients of x², x and the constants:

A + C = 0, 4A + B + 2C = 3, 3A + 3B + C = −2.

Solving: A = 11/4, B = −5/2, C = −11/4. (Quick check with x = −1: −5 = 2B, so B = −5/2 ✔; x = −3: −11 = 4C, so C = −11/4 ✔.)

∫ = (11/4) ∫ dx/(x + 1) − (5/2) ∫ dx/(x + 1)² − (11/4) ∫ dx/(x + 3)
= **(11/4) log |(x + 1)/(x + 3)| + 5/(2(x + 1)) + C**.

**Example 14.** Find ∫ x²/((x² + 1)(x² + 4)) dx.

*Solution.* Put x² = y for the purpose of splitting only: y/((y + 1)(y + 4)) = A/(y + 1) + B/(y + 4), so y = A(y + 4) + B(y + 1). Comparing: A + B = 1 and 4A + B = 0, so A = −1/3 and B = 4/3. Hence

x²/((x² + 1)(x² + 4)) = −(1/3) × 1/(x² + 1) + (4/3) × 1/(x² + 4).

∫ = −(1/3) tan⁻¹x + (4/3) × (1/2) tan⁻¹(x/2) + C = **−(1/3) tan⁻¹x + (2/3) tan⁻¹(x/2) + C**.

> **Remark:** Putting x² = y here is only an algebraic trick to find the partial fractions; it is not a substitution in the integral. We integrate in x.

**Example 15.** Find ∫ (3 sin φ − 2) cos φ/(5 − cos²φ − 4 sin φ) dφ.

*Solution.* Put sin φ = t, cos φ dφ = dt. The denominator becomes 5 − (1 − t²) − 4t = t² − 4t + 4 = (t − 2)². So the integral is

∫ (3t − 2)/(t − 2)² dt.

Write (3t − 2)/(t − 2)² = A/(t − 2) + B/(t − 2)², so 3t − 2 = A(t − 2) + B, giving A = 3 and B = 4.

∫ = 3 ∫ dt/(t − 2) + 4 ∫ dt/(t − 2)² = 3 log |t − 2| − 4/(t − 2) + C = 3 log (2 − sin φ) + 4/(2 − sin φ) + C.

(Since 2 − sin φ is always positive, |sin φ − 2| = 2 − sin φ.) **Answer: 3 log (2 − sin φ) + 4/(2 − sin φ) + C.**

**Example 16.** Find ∫ (x² + x + 1)/((x² + 1)(x + 2)) dx.

*Solution.* Here x² + 1 cannot be factorised, so use form 5:

(x² + x + 1)/((x² + 1)(x + 2)) = A/(x + 2) + (Bx + C)/(x² + 1), giving x² + x + 1 = A(x² + 1) + (Bx + C)(x + 2).

Comparing: A + B = 1, 2B + C = 1, A + 2C = 1. Solving: A = 3/5, B = 2/5, C = 1/5.

∫ = (3/5) ∫ dx/(x + 2) + (1/5) ∫ 2x/(x² + 1) dx + (1/5) ∫ dx/(x² + 1)
= **(3/5) log |x + 2| + (1/5) log (x² + 1) + (1/5) tan⁻¹x + C**.

## 7.6 Integration by Parts

This method integrates **products** of functions. Let u and v be differentiable functions of x. By the product rule,

d/dx (uv) = u (dv/dx) + v (du/dx).

Integrating both sides: uv = ∫ u (dv/dx) dx + ∫ v (du/dx) dx, that is

∫ u (dv/dx) dx = uv − ∫ v (du/dx) dx. … (1)

Now let u = f(x) and dv/dx = g(x), so v = ∫ g(x) dx. Then (1) becomes the **rule of integration by parts**:

**∫ f(x) g(x) dx = f(x) ∫ g(x) dx − ∫ [f′(x) ∫ g(x) dx] dx**

In words: *the integral of the product of two functions = (first function) × (integral of the second function) − integral of [(derivative of the first function) × (integral of the second function)].*

Here f is called the **first function** and g the **second function**.

**Example 17.** Find ∫ x cos x dx.

*Solution.* Take f(x) = x (first) and g(x) = cos x (second):

∫ x cos x dx = x ∫ cos x dx − ∫ [d/dx (x) ∫ cos x dx] dx = x sin x − ∫ sin x dx = **x sin x + cos x + C**.

*What if we choose the other way?* With f(x) = cos x and g(x) = x:
∫ x cos x dx = cos x (x²/2) + ∫ sin x (x²/2) dx. The new integral ∫ x² sin x dx has a **higher** power of x and is harder. So the choice of the first function matters.

> **Remarks:**
> (i) Integration by parts is not useful for every product. For example, for ∫ √x sin x dx no choice of first function ever leads to an integral we can finish, because there is no elementary function whose derivative is √x sin x.
> (ii) When we integrate the second function we do not add a constant. If we wrote ∫ cos x dx = sin x + k in Example 17, the k-terms would cancel: x(sin x + k) − ∫ (sin x + k) dx = x sin x + kx + cos x − kx + C. So it is unnecessary.
> (iii) Usually, if one function is a power of x (or a polynomial), we take it as the first function, because differentiating it makes it simpler. But if the other function is an inverse trigonometric function or a logarithm, that one is taken as the first function, because we know its derivative but not easily its integral.
> A common memory aid for the order of preference for the first function is **ILATE**: Inverse trigonometric, Logarithmic, Algebraic, Trigonometric, Exponential.

**Example 18.** Find ∫ log x dx.

*Solution.* We do not know a function whose derivative is log x, so we write log x = (log x) × 1 and take log x as the first function and 1 as the second:

∫ log x · 1 dx = log x ∫ 1 dx − ∫ [(d/dx log x) ∫ 1 dx] dx = x log x − ∫ (1/x) x dx = **x log x − x + C**.

**Example 19.** Find ∫ x eˣ dx.

*Solution.* First function x, second eˣ:
∫ x eˣ dx = x eˣ − ∫ 1 · eˣ dx = **x eˣ − eˣ + C**.

**Example 20.** Find ∫ x sin⁻¹x/√(1 − x²) dx.

*Solution.* Take sin⁻¹x as the first function and x/√(1 − x²) as the second. First find the integral of the second: put t = 1 − x², dt = −2x dx:

∫ x/√(1 − x²) dx = −(1/2) ∫ dt/√t = −√t = −√(1 − x²).

So ∫ x sin⁻¹x/√(1 − x²) dx = sin⁻¹x × (−√(1 − x²)) − ∫ (1/√(1 − x²)) × (−√(1 − x²)) dx
= −√(1 − x²) sin⁻¹x + ∫ dx = **x − √(1 − x²) sin⁻¹x + C**.

**Example 21.** Find ∫ eˣ sin x dx.

*Solution.* Take eˣ as the first function and sin x as the second, and call the integral I:

I = eˣ(−cos x) + ∫ eˣ cos x dx.

Apply the rule again to ∫ eˣ cos x dx, keeping eˣ as the first function:

∫ eˣ cos x dx = eˣ sin x − ∫ eˣ sin x dx = eˣ sin x − I.

So I = −eˣ cos x + eˣ sin x − I, that is 2I = eˣ(sin x − cos x), and

**I = (eˣ/2)(sin x − cos x) + C**.

(Taking sin x as the first function both times gives the same result. The integral "comes back", and we solve for it like an equation.)

### 7.6.1 Integral of the type ∫ eˣ [f(x) + f′(x)] dx

Let I = ∫ eˣ [f(x) + f′(x)] dx = ∫ eˣ f(x) dx + ∫ eˣ f′(x) dx.

In the first integral take f(x) as the first function and eˣ as the second:

∫ eˣ f(x) dx = f(x) eˣ − ∫ f′(x) eˣ dx.

Substituting back, the two ∫ eˣ f′(x) dx terms cancel:

**∫ eˣ [f(x) + f′(x)] dx = eˣ f(x) + C**

So whenever the integrand is eˣ times (a function + its derivative), the answer is simply eˣ times that function.

**Example 22.** Find (i) ∫ eˣ (tan⁻¹x + 1/(1 + x²)) dx (ii) ∫ (x² + 1) eˣ/(x + 1)² dx.

*Solution.*

(i) Here f(x) = tan⁻¹x and f′(x) = 1/(1 + x²). So the integral is **eˣ tan⁻¹x + C**.

(ii) Rewrite the fraction: (x² + 1)/(x + 1)² = (x² − 1 + 2)/(x + 1)² = (x − 1)/(x + 1) + 2/(x + 1)².
With f(x) = (x − 1)/(x + 1), f′(x) = [(x + 1) − (x − 1)]/(x + 1)² = 2/(x + 1)². So the integrand is eˣ[f(x) + f′(x)] and the integral is **eˣ (x − 1)/(x + 1) + C**.

### 7.6.2 Integrals of some more types

Integration by parts also gives three important results:

(i) **∫ √(x² − a²) dx = (x/2) √(x² − a²) − (a²/2) log |x + √(x² − a²)| + C**

(ii) **∫ √(x² + a²) dx = (x/2) √(x² + a²) + (a²/2) log |x + √(x² + a²)| + C**

(iii) **∫ √(a² − x²) dx = (x/2) √(a² − x²) + (a²/2) sin⁻¹(x/a) + C**

**Proof of (i).** Let I = ∫ √(x² − a²) · 1 dx. Take √(x² − a²) as the first function and 1 as the second:

I = x √(x² − a²) − ∫ (x/√(x² − a²)) × x dx = x √(x² − a²) − ∫ x²/√(x² − a²) dx.

Write x² = (x² − a²) + a²:

∫ x²/√(x² − a²) dx = ∫ √(x² − a²) dx + a² ∫ dx/√(x² − a²) = I + a² log |x + √(x² − a²)|.

So I = x √(x² − a²) − I − a² log |x + √(x² − a²)|, that is 2I = x √(x² − a²) − a² log |x + √(x² − a²)|, which gives (i).

(ii) and (iii) are proved in exactly the same way (for (ii) write x² = (x² + a²) − a², and for (iii) write x² = a² − (a² − x²) and use ∫ dx/√(a² − x²) = sin⁻¹(x/a)).

**∫ √(ax² + bx + c) dx.** Completing the square, ax² + bx + c = a[(x + b/2a)² + (c/a − b²/4a²)], and the integral reduces to one of the three forms above.

**Example 23.** Find ∫ √(x² + 2x + 5) dx.

*Solution.* x² + 2x + 5 = (x + 1)² + 4 = (x + 1)² + 2². Put x + 1 = y, dx = dy, and use (ii) with a = 2:

∫ √(y² + 2²) dy = (y/2) √(y² + 4) + (4/2) log |y + √(y² + 4)| + C

= **((x + 1)/2) √(x² + 2x + 5) + 2 log |x + 1 + √(x² + 2x + 5)| + C**.

**Example 24.** Find ∫ √(3 − 2x − x²) dx.

*Solution.* 3 − 2x − x² = 4 − (x² + 2x + 1) = 2² − (x + 1)². Put x + 1 = y and use (iii) with a = 2:

∫ √(2² − y²) dy = (y/2) √(4 − y²) + (4/2) sin⁻¹(y/2) + C

= **((x + 1)/2) √(3 − 2x − x²) + 2 sin⁻¹((x + 1)/2) + C**.

## 7.7 Definite Integral

So far every integral has been **indefinite**: its answer is a family of functions with an arbitrary constant. A **definite integral** has a single numerical value. It is written

**∫ₐᵇ f(x) dx**

where **a** is the **lower limit** and **b** the **upper limit** of integration, and [a, b] is the interval of integration.

The definite integral can be introduced in two ways: as the **limit of a sum** (not part of the current book), or, when f has an anti-derivative F on [a, b], as the number **F(b) − F(a)**. The Fundamental Theorem of Calculus (Section 7.8) shows that the two ways agree, and it is the second way that we use for evaluation.

## 7.8 Fundamental Theorem of Calculus

### 7.8.1 Area function

Let f be continuous on [a, b] with f(x) ≥ 0. The area of the region bounded by the curve y = f(x), the x-axis and the lines x = a and x = b is ∫ₐᵇ f(x) dx.

Now let x be any point of [a, b] and look at the area from a up to x only. This area depends on x, so it is a function of x. It is called the **area function** and written

**A(x) = ∫ₐˣ f(x) dx**

(the letter used inside the integral does not matter; we often write ∫ₐˣ f(t) dt to avoid confusion with the upper limit).

![The curve y = f(x) above the x-axis; the orange region from a to x is the area function A(x), and the whole shaded region from a to b is the definite integral of f from a to b](diagrams/c12-maths/ch07-area-under-curve.svg)

### 7.8.2 First fundamental theorem of integral calculus

**Theorem 1.** Let f be a continuous function on the closed interval [a, b] and let A(x) = ∫ₐˣ f(t) dt be the area function. Then

**A′(x) = f(x)** for all x ∈ [a, b].

*Idea (not a formal proof).* When x increases by a small amount h, the area grows by a thin strip of width h and height about f(x). So A(x + h) − A(x) ≈ f(x) × h, and [A(x + h) − A(x)]/h → f(x) as h → 0. In words: **the rate at which the area grows is the height of the curve**. So the area function is an anti-derivative of f. (The theorem is in the syllabus without proof.)

### 7.8.3 Second fundamental theorem of integral calculus

**Theorem 2.** Let f be continuous on [a, b] and let F be any anti-derivative of f on [a, b]. Then

**∫ₐᵇ f(x) dx = [F(x)]ₐᵇ = F(b) − F(a).**

*Why it is reasonable.* By Theorem 1, A(x) is an anti-derivative of f, so A(x) = F(x) + C for some constant C. At x = a the area is zero: 0 = A(a) = F(a) + C, so C = −F(a). At x = b: ∫ₐᵇ f(x) dx = A(b) = F(b) − F(a).

> **Remarks:**
> (i) In words: the definite integral of f from a to b equals (the value of an anti-derivative at the upper limit b) minus (its value at the lower limit a).
> (ii) This theorem is very useful because it lets us evaluate a definite integral directly, without having to find the limit of a sum.
> (iii) The key step is to find a function whose derivative is the integrand. This shows the deep link between differentiation and integration.
> (iv) For ∫ₐᵇ f(x) dx, f must be well defined and continuous on [a, b]. For example, ∫₋₂³ x(x² − 1)^(1/2) dx cannot be evaluated this way, because x(x² − 1)^(1/2) is not defined for −1 < x < 1, which is part of [−2, 3].

**Steps for evaluating ∫ₐᵇ f(x) dx:**

1. Find the indefinite integral ∫ f(x) dx = F(x). There is no need to keep the constant C, because F(b) + C − [F(a) + C] = F(b) − F(a).
2. Work out F(b) − F(a) = [F(x)]ₐᵇ. This is the value of the definite integral.

**Example 25.** Evaluate (i) ∫₂³ x² dx (ii) ∫₄⁹ √x/(30 − x^(3/2))² dx (iii) ∫₁² x/((x + 1)(x + 2)) dx (iv) ∫₀^(π/4) sin³2t cos 2t dt.

*Solution.*

(i) ∫ x² dx = x³/3 = F(x). So ∫₂³ x² dx = F(3) − F(2) = 27/3 − 8/3 = **19/3**.

(ii) First find the indefinite integral. Put 30 − x^(3/2) = t, so −(3/2)√x dx = dt, that is √x dx = −(2/3) dt:
∫ √x/(30 − x^(3/2))² dx = −(2/3) ∫ dt/t² = (2/3)(1/t) = (2/3) × 1/(30 − x^(3/2)) = F(x).
F(9) − F(4) = (2/3)[1/(30 − 27) − 1/(30 − 8)] = (2/3)[1/3 − 1/22] = (2/3)(19/66) = **19/99**.

(iii) Partial fractions: x/((x + 1)(x + 2)) = −1/(x + 1) + 2/(x + 2). So F(x) = −log |x + 1| + 2 log |x + 2|.
F(2) − F(1) = (−log 3 + 2 log 4) − (−log 2 + 2 log 3) = −3 log 3 + 4 log 2 + log 2 = 5 log 2 − 3 log 3 = **log (32/27)**.

(iv) Put sin 2t = u, 2 cos 2t dt = du: ∫ sin³2t cos 2t dt = (1/2) ∫ u³ du = u⁴/8 = (1/8) sin⁴2t = F(t).
F(π/4) − F(0) = (1/8)(sin⁴(π/2) − sin⁴0) = (1/8)(1 − 0) = **1/8**.

## 7.9 Evaluation of Definite Integrals by Substitution

To evaluate ∫ₐᵇ f(x) dx by substitution:

1. Ignoring the limits for the moment, choose a substitution y = f(x) (or x = g(y)) that turns the integral into a known form.
2. Integrate with respect to the new variable, without the constant of integration.
3. **Either** substitute back to x and use the original limits, **or** (usually quicker) change the limits to the corresponding values of the new variable and evaluate directly.

**Example 26.** Evaluate ∫₋₁¹ 5x⁴ √(x⁵ + 1) dx.

*Solution.* Put t = x⁵ + 1, dt = 5x⁴ dx. When x = −1, t = 0; when x = 1, t = 2. So

∫₋₁¹ 5x⁴ √(x⁵ + 1) dx = ∫₀² √t dt = [(2/3) t^(3/2)]₀² = (2/3)(2√2) = **4√2/3**.

**Example 27.** Evaluate ∫₀¹ tan⁻¹x/(1 + x²) dx.

*Solution.* Put t = tan⁻¹x, dt = dx/(1 + x²). When x = 0, t = 0; when x = 1, t = π/4. So

∫₀¹ tan⁻¹x/(1 + x²) dx = ∫₀^(π/4) t dt = [t²/2]₀^(π/4) = (1/2)(π²/16) = **π²/32**.

## 7.10 Some Properties of Definite Integrals

These properties make many definite integrals much easier to evaluate. In the proofs, F is an anti-derivative of f.

**P0.** ∫ₐᵇ f(x) dx = ∫ₐᵇ f(t) dt. *The letter used for the variable does not matter.* (Put x = t.)

**P1.** ∫ₐᵇ f(x) dx = −∫ᵦᵃ f(x) dx. In particular, **∫ₐᵃ f(x) dx = 0**.
*Proof.* ∫ₐᵇ f(x) dx = F(b) − F(a) = −[F(a) − F(b)] = −∫ᵦᵃ f(x) dx. With b = a, I = −I, so I = 0.

**P2.** ∫ₐᵇ f(x) dx = ∫ₐᶜ f(x) dx + ∫_c^b f(x) dx (c is any point; usually a < c < b).
*Proof.* Right side = [F(c) − F(a)] + [F(b) − F(c)] = F(b) − F(a) = left side. This is how we deal with functions defined in pieces, like |x − 1|.

**P3.** ∫ₐᵇ f(x) dx = ∫ₐᵇ f(a + b − x) dx.
*Proof.* In the right side put t = a + b − x, dt = −dx. When x = a, t = b; when x = b, t = a. So ∫ₐᵇ f(a + b − x) dx = −∫ᵦᵃ f(t) dt = ∫ₐᵇ f(t) dt (by P1) = ∫ₐᵇ f(x) dx (by P0).

**P4.** ∫₀ᵃ f(x) dx = ∫₀ᵃ f(a − x) dx. (This is P3 with lower limit 0. It is the most used property: reflect the interval about its midpoint.)

**P5.** ∫₀^(2a) f(x) dx = ∫₀ᵃ f(x) dx + ∫₀ᵃ f(2a − x) dx.
*Proof.* By P2, ∫₀^(2a) f(x) dx = ∫₀ᵃ f(x) dx + ∫ₐ^(2a) f(x) dx. In the second integral put t = 2a − x, dx = −dt; x = a gives t = a and x = 2a gives t = 0. So ∫ₐ^(2a) f(x) dx = −∫ₐ⁰ f(2a − t) dt = ∫₀ᵃ f(2a − t) dt = ∫₀ᵃ f(2a − x) dx.

**P6.** ∫₀^(2a) f(x) dx = 2∫₀ᵃ f(x) dx if f(2a − x) = f(x), and ∫₀^(2a) f(x) dx = 0 if f(2a − x) = −f(x).
*Proof.* Use P5: if f(2a − x) = f(x), the two integrals in P5 are equal; if f(2a − x) = −f(x), they cancel.

**P7.** (i) ∫₋ₐᵃ f(x) dx = 2∫₀ᵃ f(x) dx if f is an **even** function, that is f(−x) = f(x).
(ii) ∫₋ₐᵃ f(x) dx = 0 if f is an **odd** function, that is f(−x) = −f(x).
*Proof.* By P2, ∫₋ₐᵃ f(x) dx = ∫₋ₐ⁰ f(x) dx + ∫₀ᵃ f(x) dx. In the first integral put x = −t, dx = −dt: ∫₋ₐ⁰ f(x) dx = −∫ₐ⁰ f(−t) dt = ∫₀ᵃ f(−x) dx. Hence ∫₋ₐᵃ f(x) dx = ∫₀ᵃ [f(x) + f(−x)] dx, which equals 2∫₀ᵃ f(x) dx when f is even and 0 when f is odd.

![Left: an even function, where the areas on both sides of the y-axis are equal, so the integral from −a to a is twice the integral from 0 to a. Right: an odd function, where the area above the axis on one side cancels the equal area below the axis on the other side, so the integral from −a to a is zero](diagrams/c12-maths/ch07-even-odd-symmetry.svg)

**Example 28.** Evaluate ∫₋₁² |x³ − x| dx.

*Solution.* x³ − x = x(x − 1)(x + 1). Its sign: x³ − x ≥ 0 on [−1, 0], x³ − x ≤ 0 on [0, 1], and x³ − x ≥ 0 on [1, 2]. So by P2,

∫₋₁² |x³ − x| dx = ∫₋₁⁰ (x³ − x) dx + ∫₀¹ (x − x³) dx + ∫₁² (x³ − x) dx

= [x⁴/4 − x²/2]₋₁⁰ + [x²/2 − x⁴/4]₀¹ + [x⁴/4 − x²/2]₁²

= −(1/4 − 1/2) + (1/2 − 1/4) + (4 − 2) − (1/4 − 1/2) = 1/4 + 1/4 + 9/4 = **11/4**.

![The graph of y = |x³ − x| from −1 to 2: the part of y = x³ − x below the axis between 0 and 1 is flipped up, giving three humps of areas 1/4, 1/4 and 9/4, total 11/4](diagrams/c12-maths/ch07-modulus-x3-minus-x.svg)

**Example 29.** Evaluate ∫_(−π/4)^(π/4) sin²x dx.

*Solution.* sin²(−x) = sin²x, so sin²x is even. By P7(i):

∫_(−π/4)^(π/4) sin²x dx = 2∫₀^(π/4) sin²x dx = 2∫₀^(π/4) (1 − cos 2x)/2 dx = [x − (1/2) sin 2x]₀^(π/4) = π/4 − 1/2 = **π/4 − 1/2**.

**Example 30.** Evaluate ∫₀^π x sin x/(1 + cos²x) dx.

*Solution.* Let I be the integral. By P4, replace x by π − x; since sin (π − x) = sin x and cos²(π − x) = cos²x:

I = ∫₀^π (π − x) sin x/(1 + cos²x) dx = π∫₀^π sin x/(1 + cos²x) dx − I.

So 2I = π∫₀^π sin x/(1 + cos²x) dx. Put cos x = t, −sin x dx = dt; x = 0 gives t = 1 and x = π gives t = −1:

2I = −π∫₁⁻¹ dt/(1 + t²) = π∫₋₁¹ dt/(1 + t²) = π[tan⁻¹1 − tan⁻¹(−1)] = π(π/4 + π/4) = π²/2.

So **I = π²/4**.

**Example 31.** Evaluate ∫₋₁¹ sin⁵x cos⁴x dx.

*Solution.* Let f(x) = sin⁵x cos⁴x. Then f(−x) = (−sin x)⁵ cos⁴x = −f(x), so f is odd. By P7(ii), the integral is **0**.

**Example 32.** Evaluate ∫₀^(π/2) sin⁴x/(sin⁴x + cos⁴x) dx.

*Solution.* Let I be the integral. By P4 (sin (π/2 − x) = cos x, cos (π/2 − x) = sin x):

I = ∫₀^(π/2) cos⁴x/(cos⁴x + sin⁴x) dx.

Adding the two forms: 2I = ∫₀^(π/2) (sin⁴x + cos⁴x)/(sin⁴x + cos⁴x) dx = ∫₀^(π/2) dx = π/2. So **I = π/4**.

**Example 33.** Evaluate ∫_(π/6)^(π/3) dx/(1 + √tan x).

*Solution.* 1/(1 + √tan x) = √cos x/(√cos x + √sin x). Let I = ∫_(π/6)^(π/3) √cos x/(√cos x + √sin x) dx.

By P3 with a + b = π/6 + π/3 = π/2, replace x by π/2 − x:

I = ∫_(π/6)^(π/3) √sin x/(√sin x + √cos x) dx.

Adding: 2I = ∫_(π/6)^(π/3) dx = π/3 − π/6 = π/6. So **I = π/12**.

**Example 34.** Evaluate ∫₀^(π/2) log sin x dx.

*Solution.* Let I = ∫₀^(π/2) log sin x dx. By P4, I = ∫₀^(π/2) log cos x dx. Adding:

2I = ∫₀^(π/2) (log sin x + log cos x) dx = ∫₀^(π/2) log (sin x cos x) dx = ∫₀^(π/2) log ((sin 2x)/2) dx

= ∫₀^(π/2) log sin 2x dx − (π/2) log 2.

In ∫₀^(π/2) log sin 2x dx put 2x = t, dx = dt/2; the limits become 0 and π:

∫₀^(π/2) log sin 2x dx = (1/2)∫₀^π log sin t dt = (1/2) × 2∫₀^(π/2) log sin t dt = I

(by P6, since sin (π − t) = sin t). So 2I = I − (π/2) log 2, which gives **I = −(π/2) log 2**.

## Miscellaneous Examples

**Example 35.** Find ∫ cos 6x √(1 + sin 6x) dx.

*Solution.* Put t = 1 + sin 6x, dt = 6 cos 6x dx:

∫ cos 6x √(1 + sin 6x) dx = (1/6) ∫ t^(1/2) dt = (1/6)(2/3) t^(3/2) + C = **(1/9)(1 + sin 6x)^(3/2) + C**.

**Example 36.** Find ∫ (x⁴ − x)^(1/4)/x⁵ dx.

*Solution.* Take x⁴ out of the bracket: (x⁴ − x)^(1/4) = x (1 − 1/x³)^(1/4). So the integrand is (1 − 1/x³)^(1/4)/x⁴.

Put t = 1 − 1/x³ = 1 − x⁻³, dt = 3x⁻⁴ dx = (3/x⁴) dx:

∫ (1 − 1/x³)^(1/4) (1/x⁴) dx = (1/3) ∫ t^(1/4) dt = (1/3)(4/5) t^(5/4) + C = **(4/15)(1 − 1/x³)^(5/4) + C**.

**Example 37.** Find ∫ x⁴/((x − 1)(x² + 1)) dx.

*Solution.* The degree of the numerator (4) exceeds that of the denominator (3). Since (x − 1)(x² + 1) = x³ − x² + x − 1 and (x + 1)(x³ − x² + x − 1) = x⁴ − 1,

x⁴/((x − 1)(x² + 1)) = (x + 1) + 1/((x − 1)(x² + 1)).

Partial fractions: 1/((x − 1)(x² + 1)) = A/(x − 1) + (Bx + C)/(x² + 1), so 1 = A(x² + 1) + (Bx + C)(x − 1). Comparing: A + B = 0, C − B = 0, A − C = 1, giving A = 1/2, B = C = −1/2.

∫ = ∫ (x + 1) dx + (1/2) ∫ dx/(x − 1) − (1/2) ∫ x/(x² + 1) dx − (1/2) ∫ dx/(x² + 1)

= **x²/2 + x + (1/2) log |x − 1| − (1/4) log (x² + 1) − (1/2) tan⁻¹x + C**.

**Example 38.** Find ∫ [log (log x) + 1/(log x)²] dx.

*Solution.* Let I = ∫ log (log x) dx + ∫ dx/(log x)².

In the first integral take log (log x) as the first function and 1 as the second:

∫ log (log x) · 1 dx = x log (log x) − ∫ x × (1/(x log x)) dx = x log (log x) − ∫ dx/log x.

Now ∫ dx/log x = ∫ (1/log x) · 1 dx = x/log x − ∫ x × (−1/(x (log x)²)) dx = x/log x + ∫ dx/(log x)².

So I = x log (log x) − x/log x − ∫ dx/(log x)² + ∫ dx/(log x)² = **x log (log x) − x/log x + C**.

**Example 39.** Find ∫ [√cot x + √tan x] dx.

*Solution.* √cot x + √tan x = √tan x (1 + cot x). Put tan x = t², so sec²x dx = 2t dt, that is dx = 2t dt/(1 + t⁴). Then

I = ∫ t (1 + 1/t²) × 2t/(1 + t⁴) dt = 2∫ (t² + 1)/(t⁴ + 1) dt = 2∫ (1 + 1/t²)/(t² + 1/t²) dt.

Put t − 1/t = y, so (1 + 1/t²) dt = dy and t² + 1/t² = y² + 2:

I = 2∫ dy/(y² + (√2)²) = (2/√2) tan⁻¹(y/√2) + C = √2 tan⁻¹((t − 1/t)/√2) + C = √2 tan⁻¹((t² − 1)/(√2 t)) + C

= **√2 tan⁻¹((tan x − 1)/√(2 tan x)) + C**.

**Example 40.** Find ∫ sin 2x cos 2x/√(9 − cos⁴2x) dx.

*Solution.* Put cos²2x = t, so dt = 2 cos 2x (−2 sin 2x) dx = −4 sin 2x cos 2x dx:

I = −(1/4) ∫ dt/√(9 − t²) = −(1/4) sin⁻¹(t/3) + C = **−(1/4) sin⁻¹((1/3) cos²2x) + C**.

**Example 41.** Evaluate ∫₋₁^(3/2) |x sin πx| dx.

*Solution.* On [−1, 1], x and sin πx have the same sign (both ≤ 0 on [−1, 0] and both ≥ 0 on [0, 1]), so x sin πx ≥ 0. On [1, 3/2], x > 0 but sin πx ≤ 0, so x sin πx ≤ 0. Hence

∫₋₁^(3/2) |x sin πx| dx = ∫₋₁¹ x sin πx dx − ∫₁^(3/2) x sin πx dx.

By parts, ∫ x sin πx dx = −(x cos πx)/π + (sin πx)/π².

∫₋₁¹ x sin πx dx = [−(x cos πx)/π + (sin πx)/π²]₋₁¹ = (1/π) − (−1/π) = 2/π.

∫₁^(3/2) x sin πx dx = [−(x cos πx)/π + (sin πx)/π²]₁^(3/2) = (0 − 1/π²) − (1/π) = −1/π² − 1/π.

So the integral = 2/π + 1/π² + 1/π = **3/π + 1/π²**.

**Example 42.** Evaluate ∫₀^π x dx/(a²cos²x + b²sin²x), where a, b > 0.

*Solution.* Let I be the integral. By P4, replacing x by π − x (cos²(π − x) = cos²x, sin²(π − x) = sin²x):

I = ∫₀^π (π − x) dx/(a²cos²x + b²sin²x) = π∫₀^π dx/(a²cos²x + b²sin²x) − I.

So 2I = π∫₀^π dx/(a²cos²x + b²sin²x). The integrand f satisfies f(π − x) = f(x), so by P6, 2I = 2π∫₀^(π/2) dx/(a²cos²x + b²sin²x), that is

I = π [∫₀^(π/4) dx/(a²cos²x + b²sin²x) + ∫_(π/4)^(π/2) dx/(a²cos²x + b²sin²x)].

In the first, divide by cos²x and put tan x = t: ∫₀¹ dt/(a² + b²t²) = (1/ab) tan⁻¹(bt/a) from 0 to 1 = (1/ab) tan⁻¹(b/a).

In the second, divide by sin²x and put cot x = u (du = −cosec²x dx; x = π/4 gives u = 1, x = π/2 gives u = 0): ∫₀¹ du/(a²u² + b²) = (1/ab) tan⁻¹(au/b) from 0 to 1 = (1/ab) tan⁻¹(a/b).

Since tan⁻¹(b/a) + tan⁻¹(a/b) = π/2 for a, b > 0, I = π × (1/ab) × (π/2) = **π²/(2ab)**.

## Summary

- Integration is the inverse process of differentiation. If d/dx F(x) = f(x), then ∫ f(x) dx = F(x) + C; F is an anti-derivative (primitive) of f and C is the constant of integration. Any two anti-derivatives of f differ by a constant.
- Properties: ∫ [f(x) + g(x)] dx = ∫ f(x) dx + ∫ g(x) dx; ∫ k f(x) dx = k ∫ f(x) dx; more generally the integral is linear.
- **Some standard integrals:** ∫ xⁿ dx = xⁿ⁺¹/(n + 1) + C (n ≠ −1); ∫ dx = x + C; ∫ cos x dx = sin x + C; ∫ sin x dx = −cos x + C; ∫ sec²x dx = tan x + C; ∫ cosec²x dx = −cot x + C; ∫ sec x tan x dx = sec x + C; ∫ cosec x cot x dx = −cosec x + C; ∫ dx/√(1 − x²) = sin⁻¹x + C (or −cos⁻¹x + C); ∫ dx/(1 + x²) = tan⁻¹x + C; ∫ eˣ dx = eˣ + C; ∫ aˣ dx = aˣ/log a + C; ∫ (1/x) dx = log |x| + C.
- **Integration by partial fractions:** a proper rational function P(x)/Q(x) is split into simpler fractions according to the five forms in the table of Section 7.5 (an improper one is first divided out).
- **Integration by substitution:** a change of variable reduces the integral to a basic one. Results obtained this way: ∫ tan x dx = log |sec x| + C; ∫ cot x dx = log |sin x| + C; ∫ sec x dx = log |sec x + tan x| + C; ∫ cosec x dx = log |cosec x − cot x| + C.
- **Integrals of some special functions:** ∫ dx/(x² − a²) = (1/2a) log |(x − a)/(x + a)| + C; ∫ dx/(a² − x²) = (1/2a) log |(a + x)/(a − x)| + C; ∫ dx/(x² + a²) = (1/a) tan⁻¹(x/a) + C; ∫ dx/√(x² − a²) = log |x + √(x² − a²)| + C; ∫ dx/√(a² − x²) = sin⁻¹(x/a) + C; ∫ dx/√(x² + a²) = log |x + √(x² + a²)| + C.
- **Integration by parts:** ∫ f₁(x) f₂(x) dx = f₁(x) ∫ f₂(x) dx − ∫ [f₁′(x) ∫ f₂(x) dx] dx. Also ∫ eˣ [f(x) + f′(x)] dx = eˣ f(x) + C.
- **Some special types:** ∫ √(x² − a²) dx = (x/2)√(x² − a²) − (a²/2) log |x + √(x² − a²)| + C; ∫ √(x² + a²) dx = (x/2)√(x² + a²) + (a²/2) log |x + √(x² + a²)| + C; ∫ √(a² − x²) dx = (x/2)√(a² − x²) + (a²/2) sin⁻¹(x/a) + C.
- Integrals of the types ∫ dx/(ax² + bx + c), ∫ dx/√(ax² + bx + c) are reduced to standard forms by completing the square; for ∫ (px + q)/(ax² + bx + c) dx and ∫ (px + q)/√(ax² + bx + c) dx write px + q = A · d/dx (ax² + bx + c) + B.
- **First fundamental theorem:** the area function A(x) = ∫ₐˣ f(x) dx satisfies A′(x) = f(x) for all x ∈ [a, b].
- **Second fundamental theorem:** if f is continuous on [a, b] and F is an anti-derivative of f, then ∫ₐᵇ f(x) dx = [F(x)]ₐᵇ = F(b) − F(a).

**Historical note.** The ideas behind integration are very old. The Greek mathematicians Eudoxus and Archimedes found areas and volumes by the **method of exhaustion**, filling a region with more and more simple shapes. In the seventeenth century **Isaac Newton** and **Gottfried Wilhelm Leibniz**, working independently, discovered that finding areas is the reverse of finding rates of change: the Fundamental Theorem of Calculus. Leibniz introduced the symbol ∫ (a long S, for *summa*, "sum") and the notation dx, which we still use; the name "integral" was suggested by **Jacob Bernoulli** around 1690. In the nineteenth century **Augustin-Louis Cauchy** and **Bernhard Riemann** gave the definite integral a precise, rigorous definition.

## Key formulas

| Idea | Formula or rule |
|---|---|
| Indefinite integral | ∫ f(x) dx = F(x) + C, where F′(x) = f(x) |
| Power rule | ∫ xⁿ dx = xⁿ⁺¹/(n + 1) + C, n ≠ −1; ∫ (1/x) dx = log │x│ + C |
| Linear argument | if ∫ f(x) dx = F(x) + C, then ∫ f(ax + b) dx = (1/a) F(ax + b) + C |
| Function and its derivative | ∫ f′(x)/f(x) dx = log │f(x)│ + C; ∫ [f(x)]ⁿ f′(x) dx = [f(x)]ⁿ⁺¹/(n + 1) + C |
| tan, cot | ∫ tan x dx = log │sec x│ + C; ∫ cot x dx = log │sin x│ + C |
| sec, cosec | ∫ sec x dx = log │sec x + tan x│ + C; ∫ cosec x dx = log │cosec x − cot x│ + C |
| 1/(x² − a²), 1/(a² − x²) | (1/2a) log │(x − a)/(x + a)│ + C; (1/2a) log │(a + x)/(a − x)│ + C |
| 1/(x² + a²) | (1/a) tan⁻¹(x/a) + C |
| 1/√(a² − x²) | sin⁻¹(x/a) + C |
| 1/√(x² ± a²) | log │x + √(x² ± a²)│ + C |
| √(a² − x²) | (x/2)√(a² − x²) + (a²/2) sin⁻¹(x/a) + C |
| √(x² ± a²) | (x/2)√(x² ± a²) ± (a²/2) log │x + √(x² ± a²)│ + C |
| (px + q) over a quadratic | px + q = A · d/dx (ax² + bx + c) + B |
| By parts | ∫ f g dx = f ∫ g dx − ∫ [f′ ∫ g dx] dx (choose f by ILATE) |
| eˣ type | ∫ eˣ [f(x) + f′(x)] dx = eˣ f(x) + C |
| Fundamental theorem | ∫ₐᵇ f(x) dx = F(b) − F(a) |
| P3 / P4 | ∫ₐᵇ f(x) dx = ∫ₐᵇ f(a + b − x) dx; ∫₀ᵃ f(x) dx = ∫₀ᵃ f(a − x) dx |
| P6 | ∫₀^(2a) f = 2∫₀ᵃ f if f(2a − x) = f(x); 0 if f(2a − x) = −f(x) |
| P7 | ∫₋ₐᵃ f = 2∫₀ᵃ f if f is even; 0 if f is odd |

## Common mistakes

- Forgetting the **constant C** in an indefinite integral (and, the other way round, carrying C into a definite integral, where it always cancels).
- Writing ∫ (1/x) dx = log x instead of **log |x|**, or using the power rule for n = −1.
- Forgetting to divide by the coefficient of x: ∫ cos 3x dx = (1/3) sin 3x + C, not sin 3x + C.
- After a substitution, leaving the answer in t, or forgetting to change dx into dt (∫ 2x sin x² dx needs 2x dx = dt).
- In a definite integral by substitution, changing the variable but **not the limits** (or changing the limits and then also substituting back).
- Applying partial fractions to an **improper** fraction without dividing first (Example 12, Exercise 7.5 Q6 and Q12).
- Using A/(x − a) + B/(x − b) for a repeated factor (x − a)²; you need A/(x − a) + B/(x − a)² (and (Bx + C) on top of an irreducible quadratic).
- Choosing the wrong first function in integration by parts (for x eˣ take x first; for x log x take log x first).
- Mixing up the signs in ∫ √(x² − a²) dx (minus before the log term) and ∫ √(x² + a²) dx (plus).
- With |f(x)| in a definite integral, not splitting the interval at the points where f(x) changes sign.
- Using P7 when the limits are not symmetric (−a to a), or calling a function odd/even without checking f(−x).

## NCERT exercise solutions

In every indefinite integral below, C is an arbitrary constant. Every answer has been checked by differentiating it.

### Exercise 7.1

Find an anti-derivative (or integral) of each function by the method of inspection (Questions 1–5).

**1.** sin 2x

d/dx (cos 2x) = −2 sin 2x, so sin 2x = d/dx (−(1/2) cos 2x). **An anti-derivative is −(1/2) cos 2x.**

**2.** cos 3x

d/dx (sin 3x) = 3 cos 3x, so cos 3x = d/dx ((1/3) sin 3x). **An anti-derivative is (1/3) sin 3x.**

**3.** e^(2x)

d/dx (e^(2x)) = 2e^(2x), so e^(2x) = d/dx ((1/2) e^(2x)). **An anti-derivative is (1/2) e^(2x).**

**4.** (ax + b)²

d/dx (ax + b)³ = 3a(ax + b)², so (ax + b)² = d/dx [(ax + b)³/(3a)]. **An anti-derivative is (1/(3a))(ax + b)³.**

**5.** sin 2x − 4e^(3x)

d/dx (−(1/2) cos 2x − (4/3) e^(3x)) = sin 2x − 4e^(3x). **An anti-derivative is −(1/2) cos 2x − (4/3) e^(3x).**

Find the following integrals (Questions 6–20).

**6.** ∫ (4e^(3x) + 1) dx

= 4 × e^(3x)/3 + x + C = **(4/3) e^(3x) + x + C**.

**7.** ∫ x²(1 − 1/x²) dx

= ∫ (x² − 1) dx = **x³/3 − x + C**.

**8.** ∫ (ax² + bx + c) dx

= **ax³/3 + bx²/2 + cx + C**.

**9.** ∫ (2x² + eˣ) dx

= **(2/3)x³ + eˣ + C**.

**10.** ∫ (√x − 1/√x)² dx

(√x − 1/√x)² = x − 2 + 1/x. So the integral is **x²/2 − 2x + log |x| + C**.

**11.** ∫ (x³ + 5x² − 4)/x² dx

= ∫ (x + 5 − 4x⁻²) dx = x²/2 + 5x − 4x⁻¹/(−1) + C = **x²/2 + 5x + 4/x + C**.

**12.** ∫ (x³ + 3x + 4)/√x dx

= ∫ (x^(5/2) + 3x^(1/2) + 4x^(−1/2)) dx = x^(7/2)/(7/2) + 3x^(3/2)/(3/2) + 4x^(1/2)/(1/2) + C = **(2/7)x^(7/2) + 2x^(3/2) + 8√x + C**.

**13.** ∫ (x³ − x² + x − 1)/(x − 1) dx

x³ − x² + x − 1 = x²(x − 1) + (x − 1) = (x − 1)(x² + 1). So the integrand is x² + 1 and the integral is **x³/3 + x + C**.

**14.** ∫ (1 − x)√x dx

= ∫ (x^(1/2) − x^(3/2)) dx = **(2/3)x^(3/2) − (2/5)x^(5/2) + C**.

**15.** ∫ √x (3x² + 2x + 3) dx

= ∫ (3x^(5/2) + 2x^(3/2) + 3x^(1/2)) dx = 3 × (2/7)x^(7/2) + 2 × (2/5)x^(5/2) + 3 × (2/3)x^(3/2) + C = **(6/7)x^(7/2) + (4/5)x^(5/2) + 2x^(3/2) + C**.

**16.** ∫ (2x − 3 cos x + eˣ) dx

= **x² − 3 sin x + eˣ + C**.

**17.** ∫ (2x² − 3 sin x + 5√x) dx

= (2/3)x³ + 3 cos x + 5 × (2/3)x^(3/2) + C = **(2/3)x³ + 3 cos x + (10/3)x^(3/2) + C**.

**18.** ∫ sec x (sec x + tan x) dx

= ∫ (sec²x + sec x tan x) dx = **tan x + sec x + C**.

**19.** ∫ sec²x/cosec²x dx

sec²x/cosec²x = sin²x/cos²x = tan²x = sec²x − 1. So the integral is **tan x − x + C**.

**20.** ∫ (2 − 3 sin x)/cos²x dx

= ∫ (2 sec²x − 3 tan x sec x) dx = **2 tan x − 3 sec x + C**.

**21.** The anti-derivative of (√x + 1/√x) equals
(A) (1/3)x^(1/3) + 2x^(1/2) + C (B) (2/3)x^(2/3) + (1/2)x² + C (C) (2/3)x^(3/2) + 2x^(1/2) + C (D) (3/2)x^(3/2) + (1/2)x^(1/2) + C

∫ (x^(1/2) + x^(−1/2)) dx = x^(3/2)/(3/2) + x^(1/2)/(1/2) + C = (2/3)x^(3/2) + 2x^(1/2) + C. **Answer: (C).**

**22.** If d/dx f(x) = 4x³ − 3/x⁴ and f(2) = 0, then f(x) is
(A) x⁴ + 1/x³ − 129/8 (B) x³ + 1/x⁴ + 129/8 (C) x⁴ + 1/x³ + 129/8 (D) x³ + 1/x⁴ − 129/8

f(x) = ∫ (4x³ − 3x⁻⁴) dx = x⁴ − 3x⁻³/(−3) + C = x⁴ + 1/x³ + C. Using f(2) = 0: 16 + 1/8 + C = 0, so C = −129/8. Hence f(x) = x⁴ + 1/x³ − 129/8. **Answer: (A).**

### Exercise 7.2

Integrate the functions in Questions 1–37.

**1.** 2x/(1 + x²)

Put 1 + x² = t, 2x dx = dt: ∫ dt/t = log |t| + C = **log (1 + x²) + C**.

**2.** (log x)²/x

Put log x = t, dx/x = dt: ∫ t² dt = t³/3 + C = **(1/3)(log x)³ + C**.

**3.** 1/(x + x log x)

1/(x + x log x) = 1/(x(1 + log x)). Put 1 + log x = t, dx/x = dt: ∫ dt/t = **log |1 + log x| + C**.

**4.** sin x sin (cos x)

Put cos x = t, −sin x dx = dt: −∫ sin t dt = cos t + C = **cos (cos x) + C**.

**5.** sin (ax + b) cos (ax + b)

= (1/2) sin 2(ax + b). Put 2(ax + b) = t, 2a dx = dt: (1/(4a)) ∫ sin t dt = −(1/(4a)) cos t + C = **−(1/(4a)) cos 2(ax + b) + C**.
(Equivalently, putting sin (ax + b) = t gives (1/(2a)) sin²(ax + b) + C; the two answers differ only by a constant.)

**6.** √(ax + b)

Put ax + b = t, a dx = dt: (1/a) ∫ t^(1/2) dt = (1/a)(2/3)t^(3/2) + C = **(2/(3a))(ax + b)^(3/2) + C**.

**7.** x √(x + 2)

Put x + 2 = t, so x = t − 2 and dx = dt: ∫ (t − 2)√t dt = ∫ (t^(3/2) − 2t^(1/2)) dt = (2/5)t^(5/2) − (4/3)t^(3/2) + C
= **(2/5)(x + 2)^(5/2) − (4/3)(x + 2)^(3/2) + C**.

**8.** x √(1 + 2x²)

Put 1 + 2x² = t, 4x dx = dt: (1/4) ∫ t^(1/2) dt = (1/4)(2/3)t^(3/2) + C = **(1/6)(1 + 2x²)^(3/2) + C**.

**9.** (4x + 2) √(x² + x + 1)

Put x² + x + 1 = t, (2x + 1) dx = dt, so (4x + 2) dx = 2 dt: 2∫ t^(1/2) dt = (4/3)t^(3/2) + C = **(4/3)(x² + x + 1)^(3/2) + C**.

**10.** 1/(x − √x)

1/(x − √x) = 1/(√x(√x − 1)). Put √x − 1 = t, dx/(2√x) = dt, so dx/√x = 2 dt: 2∫ dt/t = **2 log |√x − 1| + C**.

**11.** x/√(x + 4), x > 0

Put x + 4 = t, x = t − 4, dx = dt: ∫ (t − 4)/√t dt = ∫ (t^(1/2) − 4t^(−1/2)) dt = (2/3)t^(3/2) − 8t^(1/2) + C
= **(2/3)(x + 4)^(3/2) − 8√(x + 4) + C** (which can also be written (2/3)√(x + 4) (x − 8) + C).

**12.** (x³ − 1)^(1/3) x⁵

Put x³ − 1 = t, so 3x² dx = dt and x³ = t + 1. Then x⁵ dx = x³ · x² dx = (t + 1) dt/3:
(1/3) ∫ t^(1/3)(t + 1) dt = (1/3) ∫ (t^(4/3) + t^(1/3)) dt = (1/3)[(3/7)t^(7/3) + (3/4)t^(4/3)] + C
= **(1/7)(x³ − 1)^(7/3) + (1/4)(x³ − 1)^(4/3) + C**.

**13.** x²/(2 + 3x³)³

Put 2 + 3x³ = t, 9x² dx = dt: (1/9) ∫ t⁻³ dt = (1/9)(t⁻²/(−2)) + C = **−1/(18(2 + 3x³)²) + C**.

**14.** 1/(x (log x)^m), x > 0, m ≠ 1

Put log x = t, dx/x = dt: ∫ t^(−m) dt = t^(1−m)/(1 − m) + C = **(log x)^(1−m)/(1 − m) + C**.

**15.** x/(9 − 4x²)

Put 9 − 4x² = t, −8x dx = dt: −(1/8) ∫ dt/t = **−(1/8) log |9 − 4x²| + C**.

**16.** e^(2x + 3)

Put 2x + 3 = t, 2 dx = dt: (1/2) ∫ eᵗ dt = **(1/2) e^(2x + 3) + C**.

**17.** x/e^(x²)

= x e^(−x²). Put −x² = t, −2x dx = dt: −(1/2) ∫ eᵗ dt = **−(1/2) e^(−x²) + C** (that is, −1/(2e^(x²)) + C).

**18.** e^(tan⁻¹x)/(1 + x²)

Put tan⁻¹x = t, dx/(1 + x²) = dt: ∫ eᵗ dt = **e^(tan⁻¹x) + C**.

**19.** (e^(2x) − 1)/(e^(2x) + 1)

Divide numerator and denominator by eˣ: (eˣ − e⁻ˣ)/(eˣ + e⁻ˣ). Put eˣ + e⁻ˣ = t, (eˣ − e⁻ˣ) dx = dt: ∫ dt/t = **log (eˣ + e⁻ˣ) + C**.

**20.** (e^(2x) − e^(−2x))/(e^(2x) + e^(−2x))

Put e^(2x) + e^(−2x) = t, 2(e^(2x) − e^(−2x)) dx = dt: (1/2) ∫ dt/t = **(1/2) log (e^(2x) + e^(−2x)) + C**.

**21.** tan²(2x − 3)

= sec²(2x − 3) − 1. ∫ sec²(2x − 3) dx = (1/2) tan (2x − 3). So the integral is **(1/2) tan (2x − 3) − x + C**.

**22.** sec²(7 − 4x)

Put 7 − 4x = t, −4 dx = dt: −(1/4) ∫ sec²t dt = **−(1/4) tan (7 − 4x) + C**.

**23.** sin⁻¹x/√(1 − x²)

Put sin⁻¹x = t, dx/√(1 − x²) = dt: ∫ t dt = **(1/2)(sin⁻¹x)² + C**.

**24.** (2 cos x − 3 sin x)/(6 cos x + 4 sin x)

The denominator is 2(3 cos x + 2 sin x), and d/dx (3 cos x + 2 sin x) = 2 cos x − 3 sin x, which is the numerator. Put 3 cos x + 2 sin x = t:
(1/2) ∫ dt/t = **(1/2) log |2 sin x + 3 cos x| + C**.

**25.** 1/(cos²x (1 − tan x)²)

= sec²x/(1 − tan x)². Put 1 − tan x = t, −sec²x dx = dt: −∫ t⁻² dt = 1/t + C = **1/(1 − tan x) + C**.

**26.** cos √x/√x

Put √x = t, dx/(2√x) = dt: 2∫ cos t dt = **2 sin √x + C**.

**27.** √(sin 2x) cos 2x

Put sin 2x = t, 2 cos 2x dx = dt: (1/2) ∫ t^(1/2) dt = (1/2)(2/3)t^(3/2) + C = **(1/3)(sin 2x)^(3/2) + C**.

**28.** cos x/√(1 + sin x)

Put 1 + sin x = t, cos x dx = dt: ∫ t^(−1/2) dt = 2√t + C = **2√(1 + sin x) + C**.

**29.** cot x log sin x

Put log sin x = t, (cos x/sin x) dx = cot x dx = dt: ∫ t dt = **(1/2)(log sin x)² + C**.

**30.** sin x/(1 + cos x)

Put 1 + cos x = t, −sin x dx = dt: −∫ dt/t = **−log |1 + cos x| + C**.

**31.** sin x/(1 + cos x)²

Put 1 + cos x = t, −sin x dx = dt: −∫ t⁻² dt = 1/t + C = **1/(1 + cos x) + C**.

**32.** 1/(1 + cot x)

1/(1 + cot x) = sin x/(sin x + cos x) = (1/2)[(sin x + cos x) + (sin x − cos x)]/(sin x + cos x) = 1/2 + (1/2)(sin x − cos x)/(sin x + cos x).
In the second part put sin x + cos x = t, (cos x − sin x) dx = dt, so ∫ (sin x − cos x)/(sin x + cos x) dx = −log |sin x + cos x|.
Integral = **x/2 − (1/2) log |sin x + cos x| + C**.

**33.** 1/(1 − tan x)

1/(1 − tan x) = cos x/(cos x − sin x) = (1/2)[(cos x − sin x) + (cos x + sin x)]/(cos x − sin x) = 1/2 + (1/2)(cos x + sin x)/(cos x − sin x).
Put cos x − sin x = t, −(sin x + cos x) dx = dt, so ∫ (cos x + sin x)/(cos x − sin x) dx = −log |cos x − sin x|.
Integral = **x/2 − (1/2) log |cos x − sin x| + C**.

**34.** √tan x/(sin x cos x)

Multiply top and bottom by cos x: √tan x/(sin x cos x) = √tan x sec²x/tan x = sec²x/√tan x. Put tan x = t, sec²x dx = dt: ∫ t^(−1/2) dt = 2√t + C = **2√tan x + C**.

**35.** (1 + log x)²/x

Put 1 + log x = t, dx/x = dt: ∫ t² dt = **(1/3)(1 + log x)³ + C**.

**36.** (x + 1)(x + log x)²/x

Put x + log x = t, (1 + 1/x) dx = ((x + 1)/x) dx = dt: ∫ t² dt = **(1/3)(x + log x)³ + C**.

**37.** x³ sin (tan⁻¹x⁴)/(1 + x⁸)

Put x⁴ = t, 4x³ dx = dt: (1/4) ∫ sin (tan⁻¹t)/(1 + t²) dt. Now put tan⁻¹t = u, dt/(1 + t²) = du: (1/4) ∫ sin u du = −(1/4) cos u + C = **−(1/4) cos (tan⁻¹x⁴) + C**.

**38.** ∫ (10x⁹ + 10ˣ log 10)/(x¹⁰ + 10ˣ) dx equals
(A) 10ˣ − x¹⁰ + C (B) 10ˣ + x¹⁰ + C (C) (10ˣ − x¹⁰)⁻¹ + C (D) log (10ˣ + x¹⁰) + C

The numerator is exactly the derivative of x¹⁰ + 10ˣ. Put x¹⁰ + 10ˣ = t: ∫ dt/t = log |t| + C = log (10ˣ + x¹⁰) + C. **Answer: (D).**

**39.** ∫ dx/(sin²x cos²x) equals
(A) tan x + cot x + C (B) tan x − cot x + C (C) tan x cot x + C (D) tan x − cot 2x + C

1/(sin²x cos²x) = (sin²x + cos²x)/(sin²x cos²x) = sec²x + cosec²x. So the integral is tan x − cot x + C. **Answer: (B).**

### Exercise 7.3

Find the integrals of the functions in Questions 1–22.

**1.** sin²(2x + 5)

sin²(2x + 5) = (1 − cos (4x + 10))/2. Integral = **x/2 − (1/8) sin (4x + 10) + C**.

**2.** sin 3x cos 4x

= (1/2)[sin 7x + sin (3x − 4x)] = (1/2)(sin 7x − sin x). Integral = (1/2)[−cos 7x/7 + cos x] + C = **−(1/14) cos 7x + (1/2) cos x + C**.

**3.** cos 2x cos 4x cos 6x

cos 2x cos 4x = (1/2)(cos 6x + cos 2x). So the integrand = (1/2)(cos²6x + cos 2x cos 6x)
= (1/2)[(1 + cos 12x)/2 + (cos 8x + cos 4x)/2] = (1/4)(1 + cos 4x + cos 8x + cos 12x).
Integral = **(1/4)[x + (sin 4x)/4 + (sin 8x)/8 + (sin 12x)/12] + C**.

**4.** sin³(2x + 1)

= (1 − cos²(2x + 1)) sin (2x + 1). Put cos (2x + 1) = t, −2 sin (2x + 1) dx = dt: −(1/2) ∫ (1 − t²) dt = −(1/2)(t − t³/3) + C
= **−(1/2) cos (2x + 1) + (1/6) cos³(2x + 1) + C**.

**5.** sin³x cos³x

= sin³x cos²x cos x = sin³x (1 − sin²x) cos x. Put sin x = t, cos x dx = dt: ∫ (t³ − t⁵) dt = **(1/4) sin⁴x − (1/6) sin⁶x + C**.

**6.** sin x sin 2x sin 3x

2 sin 2x sin 3x = cos x − cos 5x, so the integrand = (1/2) sin x (cos x − cos 5x) = (1/2)[sin x cos x − sin x cos 5x].
sin x cos x = (1/2) sin 2x and sin x cos 5x = (1/2)(sin 6x − sin 4x). So the integrand = (1/4)[sin 2x − sin 6x + sin 4x].
Integral = (1/4)[−cos 2x/2 + cos 6x/6 − cos 4x/4] + C = **−(1/8) cos 2x − (1/16) cos 4x + (1/24) cos 6x + C**.

**7.** sin 4x sin 8x

= (1/2)[cos (4x − 8x) − cos 12x] = (1/2)(cos 4x − cos 12x). Integral = **(1/8) sin 4x − (1/24) sin 12x + C**.

**8.** (1 − cos x)/(1 + cos x)

= 2 sin²(x/2)/(2 cos²(x/2)) = tan²(x/2) = sec²(x/2) − 1. Integral = **2 tan (x/2) − x + C**.

**9.** cos x/(1 + cos x)

= [2 cos²(x/2) − 1]/(2 cos²(x/2)) = 1 − (1/2) sec²(x/2). Integral = **x − tan (x/2) + C**.

**10.** sin⁴x

sin⁴x = ((1 − cos 2x)/2)² = (1/4)(1 − 2 cos 2x + cos²2x) = (1/4)(1 − 2 cos 2x + (1 + cos 4x)/2) = 3/8 − (1/2) cos 2x + (1/8) cos 4x.
Integral = **(3/8)x − (1/4) sin 2x + (1/32) sin 4x + C**.

**11.** cos⁴2x

cos⁴2x = ((1 + cos 4x)/2)² = (1/4)(1 + 2 cos 4x + (1 + cos 8x)/2) = 3/8 + (1/2) cos 4x + (1/8) cos 8x.
Integral = **(3/8)x + (1/8) sin 4x + (1/64) sin 8x + C**.

**12.** sin²x/(1 + cos x)

= (1 − cos²x)/(1 + cos x) = (1 − cos x)(1 + cos x)/(1 + cos x) = 1 − cos x. Integral = **x − sin x + C**.

**13.** (cos 2x − cos 2α)/(cos x − cos α)

cos 2x − cos 2α = (2cos²x − 1) − (2cos²α − 1) = 2(cos x − cos α)(cos x + cos α). So the integrand = 2(cos x + cos α), and the integral is **2 sin x + 2x cos α + C**.

**14.** (cos x − sin x)/(1 + sin 2x)

1 + sin 2x = sin²x + cos²x + 2 sin x cos x = (sin x + cos x)². Put sin x + cos x = t, (cos x − sin x) dx = dt: ∫ dt/t² = −1/t + C = **−1/(sin x + cos x) + C**.

**15.** tan³2x sec 2x

= tan²2x · sec 2x tan 2x = (sec²2x − 1) sec 2x tan 2x. Put sec 2x = t, 2 sec 2x tan 2x dx = dt: (1/2) ∫ (t² − 1) dt = (1/2)(t³/3 − t) + C
= **(1/6) sec³2x − (1/2) sec 2x + C**.

**16.** tan⁴x

tan⁴x = tan²x (sec²x − 1) = tan²x sec²x − tan²x = tan²x sec²x − sec²x + 1.
∫ tan²x sec²x dx = tan³x/3 (put tan x = t). Integral = **(1/3) tan³x − tan x + x + C**.

**17.** (sin³x + cos³x)/(sin²x cos²x)

= sin x/cos²x + cos x/sin²x = tan x sec x + cot x cosec x. Integral = **sec x − cosec x + C**.

**18.** (cos 2x + 2 sin²x)/cos²x

cos 2x + 2 sin²x = (1 − 2 sin²x) + 2 sin²x = 1, so the integrand is sec²x and the integral is **tan x + C**.

**19.** 1/(sin x cos³x)

1/(sin x cos³x) = (sin²x + cos²x)/(sin x cos³x) = sin x/cos³x + 1/(sin x cos x) = tan x sec²x + sec²x/tan x.
(For the last step, 1/(sin x cos x) = (1/cos²x)/(sin x/cos x) = sec²x/tan x.) Put tan x = t, sec²x dx = dt: ∫ (t + 1/t) dt = t²/2 + log |t| + C
= **(1/2) tan²x + log |tan x| + C**.

**20.** cos 2x/(cos x + sin x)²

cos 2x = cos²x − sin²x = (cos x + sin x)(cos x − sin x), so the integrand = (cos x − sin x)/(cos x + sin x). Put cos x + sin x = t, (cos x − sin x) dx = dt:
∫ dt/t = **log |cos x + sin x| + C**.

**21.** sin⁻¹(cos x)

cos x = sin (π/2 − x), and for 0 ≤ x ≤ π the angle π/2 − x lies in [−π/2, π/2], so sin⁻¹(cos x) = π/2 − x. Integral = ∫ (π/2 − x) dx = **(π/2)x − x²/2 + C**.

**22.** 1/(cos (x − a) cos (x − b))

Multiply and divide by sin (a − b), and write a − b = (x − b) − (x − a):
sin (a − b) = sin (x − b) cos (x − a) − cos (x − b) sin (x − a). So

1/(cos (x − a) cos (x − b)) = (1/sin (a − b)) × [sin (x − b) cos (x − a) − cos (x − b) sin (x − a)]/(cos (x − a) cos (x − b)) = (1/sin (a − b)) [tan (x − b) − tan (x − a)].

Integral = (1/sin (a − b)) [−log |cos (x − b)| + log |cos (x − a)|] + C = **(1/sin (a − b)) log |cos (x − a)/cos (x − b)| + C**.

**23.** ∫ (sin²x − cos²x)/(sin²x cos²x) dx is equal to
(A) tan x + cot x + C (B) tan x + cosec x + C (C) −tan x + cot x + C (D) tan x + sec x + C

(sin²x − cos²x)/(sin²x cos²x) = 1/cos²x − 1/sin²x = sec²x − cosec²x. The integral is tan x + cot x + C. **Answer: (A).**

**24.** ∫ eˣ(1 + x)/cos²(eˣ x) dx equals
(A) −cot (xeˣ) + C (B) tan (xeˣ) + C (C) tan (eˣ) + C (D) cot (eˣ) + C

Put xeˣ = t; then (eˣ + xeˣ) dx = eˣ(1 + x) dx = dt. The integral is ∫ sec²t dt = tan t + C = tan (xeˣ) + C. **Answer: (B).**

### Exercise 7.4

Integrate the functions in Questions 1–23.

**1.** 3x²/(x⁶ + 1)

Put x³ = t, 3x² dx = dt: ∫ dt/(t² + 1) = tan⁻¹t + C = **tan⁻¹(x³) + C**.

**2.** 1/√(1 + 4x²)

Put 2x = t, 2 dx = dt: (1/2) ∫ dt/√(1 + t²) = (1/2) log |t + √(t² + 1)| + C = **(1/2) log |2x + √(4x² + 1)| + C**.

**3.** 1/√((2 − x)² + 1)

Put 2 − x = t, −dx = dt: −∫ dt/√(t² + 1) = −log |t + √(t² + 1)| + C = **−log |2 − x + √(x² − 4x + 5)| + C**.

**4.** 1/√(9 − 25x²)

Put 5x = t, 5 dx = dt: (1/5) ∫ dt/√(3² − t²) = (1/5) sin⁻¹(t/3) + C = **(1/5) sin⁻¹(5x/3) + C**.

**5.** 3x/(1 + 2x⁴)

Put √2 x² = t, 2√2 x dx = dt, so 3x dx = (3/(2√2)) dt: (3/(2√2)) ∫ dt/(1 + t²) = **(3/(2√2)) tan⁻¹(√2 x²) + C**.

**6.** x²/(1 − x⁶)

Put x³ = t, 3x² dx = dt: (1/3) ∫ dt/(1 − t²) = (1/3) × (1/2) log |(1 + t)/(1 − t)| + C = **(1/6) log |(1 + x³)/(1 − x³)| + C**.

**7.** (x − 1)/√(x² − 1)

= x/√(x² − 1) − 1/√(x² − 1). For the first part put x² − 1 = t, 2x dx = dt: (1/2) ∫ t^(−1/2) dt = √(x² − 1).
Integral = **√(x² − 1) − log |x + √(x² − 1)| + C**.

**8.** x²/√(x⁶ + a⁶)

Put x³ = t, 3x² dx = dt: (1/3) ∫ dt/√(t² + (a³)²) = (1/3) log |t + √(t² + a⁶)| + C = **(1/3) log |x³ + √(x⁶ + a⁶)| + C**.

**9.** sec²x/√(tan²x + 4)

Put tan x = t, sec²x dx = dt: ∫ dt/√(t² + 2²) = **log |tan x + √(tan²x + 4)| + C**.

**10.** 1/√(x² + 2x + 2)

x² + 2x + 2 = (x + 1)² + 1. Put x + 1 = t: ∫ dt/√(t² + 1) = **log |x + 1 + √(x² + 2x + 2)| + C**.

**11.** 1/(9x² + 6x + 5)

9x² + 6x + 5 = (3x + 1)² + 4. Put 3x + 1 = t, 3 dx = dt: (1/3) ∫ dt/(t² + 2²) = (1/3)(1/2) tan⁻¹(t/2) + C = **(1/6) tan⁻¹((3x + 1)/2) + C**.

**12.** 1/√(7 − 6x − x²)

7 − 6x − x² = 7 − (x² + 6x + 9) + 9 = 16 − (x + 3)². Put x + 3 = t: ∫ dt/√(4² − t²) = **sin⁻¹((x + 3)/4) + C**.

**13.** 1/√((x − 1)(x − 2))

(x − 1)(x − 2) = x² − 3x + 2 = (x − 3/2)² − 1/4 = (x − 3/2)² − (1/2)². Put x − 3/2 = t: ∫ dt/√(t² − (1/2)²) = log |t + √(t² − 1/4)| + C
= **log |x − 3/2 + √(x² − 3x + 2)| + C**.

**14.** 1/√(8 + 3x − x²)

8 + 3x − x² = 8 − (x² − 3x + 9/4) + 9/4 = 41/4 − (x − 3/2)². Put x − 3/2 = t: ∫ dt/√((√41/2)² − t²) = sin⁻¹(t/(√41/2)) + C
= **sin⁻¹((2x − 3)/√41) + C**.

**15.** 1/√((x − a)(x − b))

(x − a)(x − b) = x² − (a + b)x + ab = (x − (a + b)/2)² − ((a + b)²/4 − ab) = (x − (a + b)/2)² − ((a − b)/2)².
Put x − (a + b)/2 = t: ∫ dt/√(t² − ((a − b)/2)²) = log |t + √(t² − ((a − b)/2)²)| + C
= **log |x − (a + b)/2 + √((x − a)(x − b))| + C**.

**16.** (4x + 1)/√(2x² + x − 3)

d/dx (2x² + x − 3) = 4x + 1, the numerator. Put 2x² + x − 3 = t, (4x + 1) dx = dt: ∫ t^(−1/2) dt = 2√t + C = **2√(2x² + x − 3) + C**.

**17.** (x + 2)/√(x² − 1)

= x/√(x² − 1) + 2/√(x² − 1). The first part gives √(x² − 1) (put x² − 1 = t). Integral = **√(x² − 1) + 2 log |x + √(x² − 1)| + C**.

**18.** (5x − 2)/(1 + 2x + 3x²)

d/dx (3x² + 2x + 1) = 6x + 2. Write 5x − 2 = A(6x + 2) + B: 6A = 5 and 2A + B = −2, so A = 5/6 and B = −11/3.

∫ = (5/6) ∫ (6x + 2)/(3x² + 2x + 1) dx − (11/3) ∫ dx/(3x² + 2x + 1).

First part: (5/6) log |3x² + 2x + 1|.
Second: 3x² + 2x + 1 = 3[(x + 1/3)² + 2/9] = 3[(x + 1/3)² + (√2/3)²], so ∫ dx/(3x² + 2x + 1) = (1/3) × (3/√2) tan⁻¹((x + 1/3)/(√2/3)) = (1/√2) tan⁻¹((3x + 1)/√2).

Integral = **(5/6) log |3x² + 2x + 1| − (11/(3√2)) tan⁻¹((3x + 1)/√2) + C**.

**19.** (6x + 7)/√((x − 5)(x − 4))

(x − 5)(x − 4) = x² − 9x + 20, with derivative 2x − 9. Write 6x + 7 = A(2x − 9) + B: 2A = 6 and −9A + B = 7, so A = 3 and B = 34.

∫ = 3 ∫ (2x − 9)/√(x² − 9x + 20) dx + 34 ∫ dx/√(x² − 9x + 20).

First part: 3 × 2√(x² − 9x + 20) = 6√(x² − 9x + 20).
Second: x² − 9x + 20 = (x − 9/2)² − (1/2)², so ∫ dx/√(x² − 9x + 20) = log |x − 9/2 + √(x² − 9x + 20)|.

Integral = **6√(x² − 9x + 20) + 34 log |x − 9/2 + √(x² − 9x + 20)| + C**.

**20.** (x + 2)/√(4x − x²)

d/dx (4x − x²) = 4 − 2x. Write x + 2 = A(4 − 2x) + B: −2A = 1 and 4A + B = 2, so A = −1/2 and B = 4.

First part: −(1/2) ∫ (4 − 2x)/√(4x − x²) dx = −(1/2) × 2√(4x − x²) = −√(4x − x²).
Second: 4x − x² = 4 − (x − 2)², so 4 ∫ dx/√(2² − (x − 2)²) = 4 sin⁻¹((x − 2)/2).

Integral = **−√(4x − x²) + 4 sin⁻¹((x − 2)/2) + C**.

**21.** (x + 2)/√(x² + 2x + 3)

x + 2 = (1/2)(2x + 2) + 1.
First part: (1/2) ∫ (2x + 2)/√(x² + 2x + 3) dx = √(x² + 2x + 3).
Second: x² + 2x + 3 = (x + 1)² + (√2)², so ∫ dx/√((x + 1)² + 2) = log |x + 1 + √(x² + 2x + 3)|.

Integral = **√(x² + 2x + 3) + log |x + 1 + √(x² + 2x + 3)| + C**.

**22.** (x + 3)/(x² − 2x − 5)

x + 3 = (1/2)(2x − 2) + 4.
First part: (1/2) ∫ (2x − 2)/(x² − 2x − 5) dx = (1/2) log |x² − 2x − 5|.
Second: x² − 2x − 5 = (x − 1)² − (√6)², so 4 ∫ dx/((x − 1)² − (√6)²) = 4 × (1/(2√6)) log |(x − 1 − √6)/(x − 1 + √6)|.

Integral = **(1/2) log |x² − 2x − 5| + (2/√6) log |(x − 1 − √6)/(x − 1 + √6)| + C**.

**23.** (5x + 3)/√(x² + 4x + 10)

5x + 3 = (5/2)(2x + 4) − 7.
First part: (5/2) ∫ (2x + 4)/√(x² + 4x + 10) dx = (5/2) × 2√(x² + 4x + 10) = 5√(x² + 4x + 10).
Second: x² + 4x + 10 = (x + 2)² + (√6)², so −7 ∫ dx/√((x + 2)² + 6) = −7 log |x + 2 + √(x² + 4x + 10)|.

Integral = **5√(x² + 4x + 10) − 7 log |x + 2 + √(x² + 4x + 10)| + C**.

**24.** ∫ dx/(x² + 2x + 2) equals
(A) x tan⁻¹(x + 1) + C (B) tan⁻¹(x + 1) + C (C) (x + 1) tan⁻¹x + C (D) tan⁻¹x + C

x² + 2x + 2 = (x + 1)² + 1, so the integral is tan⁻¹(x + 1) + C. **Answer: (B).**

**25.** ∫ dx/√(9x − 4x²) equals
(A) (1/9) sin⁻¹((9x − 8)/8) + C (B) (1/2) sin⁻¹((8x − 9)/9) + C (C) (1/3) sin⁻¹((9x − 8)/8) + C (D) (1/2) sin⁻¹((9x − 8)/9) + C

9x − 4x² = 4[(9/4)x − x²] = 4[(9/8)² − (x − 9/8)²]. So
∫ dx/√(9x − 4x²) = (1/2) ∫ dx/√((9/8)² − (x − 9/8)²) = (1/2) sin⁻¹((x − 9/8)/(9/8)) + C = (1/2) sin⁻¹((8x − 9)/9) + C. **Answer: (B).**

### Exercise 7.5

Integrate the rational functions in Questions 1–21.

**1.** x/((x + 1)(x + 2))

x/((x + 1)(x + 2)) = A/(x + 1) + B/(x + 2), x = A(x + 2) + B(x + 1). Put x = −1: A = −1. Put x = −2: −2 = −B, B = 2.
Integral = −log |x + 1| + 2 log |x + 2| + C = **log |(x + 2)²/(x + 1)| + C**.

**2.** 1/(x² − 9)

1/((x − 3)(x + 3)) = A/(x − 3) + B/(x + 3), 1 = A(x + 3) + B(x − 3). x = 3: A = 1/6; x = −3: B = −1/6.
Integral = (1/6) log |x − 3| − (1/6) log |x + 3| + C = **(1/6) log |(x − 3)/(x + 3)| + C**.

**3.** (3x − 1)/((x − 1)(x − 2)(x − 3))

3x − 1 = A(x − 2)(x − 3) + B(x − 1)(x − 3) + C(x − 1)(x − 2).
x = 1: 2 = 2A, A = 1. x = 2: 5 = −B, B = −5. x = 3: 8 = 2C, C = 4.
Integral = **log |x − 1| − 5 log |x − 2| + 4 log |x − 3| + C**.

**4.** x/((x − 1)(x − 2)(x − 3))

x = A(x − 2)(x − 3) + B(x − 1)(x − 3) + C(x − 1)(x − 2).
x = 1: 1 = 2A, A = 1/2. x = 2: 2 = −B, B = −2. x = 3: 3 = 2C, C = 3/2.
Integral = **(1/2) log |x − 1| − 2 log |x − 2| + (3/2) log |x − 3| + C**.

**5.** 2x/(x² + 3x + 2)

x² + 3x + 2 = (x + 1)(x + 2). 2x = A(x + 2) + B(x + 1). x = −1: A = −2. x = −2: −4 = −B, B = 4.
Integral = **4 log |x + 2| − 2 log |x + 1| + C**.

**6.** (1 − x²)/(x(1 − 2x))

The fraction is improper (both degrees 2). The denominator is x − 2x². Dividing: (1 − x²) = (1/2)(x − 2x²) + (1 − x/2), so

(1 − x²)/(x(1 − 2x)) = 1/2 + (2 − x)/(2x(1 − 2x)).

Now (2 − x)/(x(1 − 2x)) = A/x + B/(1 − 2x), 2 − x = A(1 − 2x) + Bx. x = 0: A = 2. x = 1/2: 3/2 = B/2, B = 3.
So the integrand = 1/2 + (1/2)[2/x + 3/(1 − 2x)] = 1/2 + 1/x + (3/2)/(1 − 2x).

Integral = x/2 + log |x| + (3/2) × (log |1 − 2x|)/(−2) + C = **x/2 + log |x| − (3/4) log |1 − 2x| + C**.

**7.** x/((x² + 1)(x − 1))

x/((x² + 1)(x − 1)) = A/(x − 1) + (Bx + C)/(x² + 1), x = A(x² + 1) + (Bx + C)(x − 1).
x = 1: 1 = 2A, A = 1/2. Coefficient of x²: 0 = A + B, B = −1/2. Constant: 0 = A − C, C = 1/2.
Integral = (1/2) log |x − 1| − (1/2) ∫ x/(x² + 1) dx + (1/2) ∫ dx/(x² + 1)
= **(1/2) log |x − 1| − (1/4) log (x² + 1) + (1/2) tan⁻¹x + C**.

**8.** x/((x − 1)²(x + 2))

x = A(x − 1)(x + 2) + B(x + 2) + C(x − 1)².
x = 1: 1 = 3B, B = 1/3. x = −2: −2 = 9C, C = −2/9. Coefficient of x²: 0 = A + C, A = 2/9.
Integral = (2/9) log |x − 1| − 1/(3(x − 1)) − (2/9) log |x + 2| + C = **(2/9) log |(x − 1)/(x + 2)| − 1/(3(x − 1)) + C**.

**9.** (3x + 5)/(x³ − x² − x + 1)

x³ − x² − x + 1 = x²(x − 1) − (x − 1) = (x − 1)(x² − 1) = (x − 1)²(x + 1).
3x + 5 = A(x − 1)(x + 1) + B(x + 1) + C(x − 1)².
x = 1: 8 = 2B, B = 4. x = −1: 2 = 4C, C = 1/2. Coefficient of x²: 0 = A + C, A = −1/2.
Integral = −(1/2) log |x − 1| − 4/(x − 1) + (1/2) log |x + 1| + C = **(1/2) log |(x + 1)/(x − 1)| − 4/(x − 1) + C**.

**10.** (2x − 3)/((x² − 1)(2x + 3))

= (2x − 3)/((x − 1)(x + 1)(2x + 3)) = A/(x − 1) + B/(x + 1) + C/(2x + 3), with
2x − 3 = A(x + 1)(2x + 3) + B(x − 1)(2x + 3) + C(x − 1)(x + 1).
x = 1: −1 = 10A, A = −1/10. x = −1: −5 = −2B, B = 5/2. x = −3/2: −6 = (5/4)C, C = −24/5.
∫ C/(2x + 3) dx = (C/2) log |2x + 3| = −(12/5) log |2x + 3|.
Integral = **−(1/10) log |x − 1| + (5/2) log |x + 1| − (12/5) log |2x + 3| + C**.

**11.** 5x/((x + 1)(x² − 4))

= 5x/((x + 1)(x − 2)(x + 2)) = A/(x + 1) + B/(x − 2) + C/(x + 2).
5x = A(x − 2)(x + 2) + B(x + 1)(x + 2) + C(x + 1)(x − 2).
x = −1: −5 = −3A, A = 5/3. x = 2: 10 = 12B, B = 5/6. x = −2: −10 = 4C, C = −5/2.
Integral = **(5/3) log |x + 1| + (5/6) log |x − 2| − (5/2) log |x + 2| + C**.

**12.** (x³ + x + 1)/(x² − 1)

Improper: dividing, x³ + x + 1 = x(x² − 1) + (2x + 1), so the integrand = x + (2x + 1)/(x² − 1).
(2x + 1)/((x − 1)(x + 1)) = A/(x − 1) + B/(x + 1): x = 1 gives 3 = 2A, A = 3/2; x = −1 gives −1 = −2B, B = 1/2.
Integral = **x²/2 + (3/2) log |x − 1| + (1/2) log |x + 1| + C**.

**13.** 2/((1 − x)(1 + x²))

2/((1 − x)(1 + x²)) = A/(1 − x) + (Bx + C)/(1 + x²), 2 = A(1 + x²) + (Bx + C)(1 − x).
x = 1: 2 = 2A, A = 1. Coefficient of x²: 0 = A − B, B = 1. Constant: 2 = A + C, C = 1.
Integral = ∫ dx/(1 − x) + ∫ x/(1 + x²) dx + ∫ dx/(1 + x²) = **−log |1 − x| + (1/2) log (1 + x²) + tan⁻¹x + C**.

**14.** (3x − 1)/(x + 2)²

3x − 1 = A(x + 2) + B, so A = 3 and 2A + B = −1, B = −7.
Integral = 3 ∫ dx/(x + 2) − 7 ∫ dx/(x + 2)² = **3 log |x + 2| + 7/(x + 2) + C**.

**15.** 1/(x⁴ − 1)

x⁴ − 1 = (x − 1)(x + 1)(x² + 1). Write 1/(x⁴ − 1) = A/(x − 1) + B/(x + 1) + (Cx + D)/(x² + 1).
1 = A(x + 1)(x² + 1) + B(x − 1)(x² + 1) + (Cx + D)(x² − 1).
x = 1: 1 = 4A, A = 1/4. x = −1: 1 = −4B, B = −1/4. Coefficient of x³: 0 = A + B + C, C = 0. Constant: 1 = A − B − D, D = −1/2.
Integral = **(1/4) log |(x − 1)/(x + 1)| − (1/2) tan⁻¹x + C**.

**16.** 1/(x(xⁿ + 1)) [Hint: multiply numerator and denominator by xⁿ⁻¹ and put xⁿ = t]

1/(x(xⁿ + 1)) = xⁿ⁻¹/(xⁿ(xⁿ + 1)). Put xⁿ = t, nxⁿ⁻¹ dx = dt: (1/n) ∫ dt/(t(t + 1)).
1/(t(t + 1)) = 1/t − 1/(t + 1), so the integral = (1/n)[log |t| − log |t + 1|] + C = **(1/n) log |xⁿ/(xⁿ + 1)| + C**.

**17.** cos x/((1 − sin x)(2 − sin x)) [Hint: put sin x = t]

Put sin x = t, cos x dx = dt: ∫ dt/((1 − t)(2 − t)).
1/((1 − t)(2 − t)) = A/(1 − t) + B/(2 − t), 1 = A(2 − t) + B(1 − t). t = 1: A = 1. t = 2: B = −1.
∫ = −log |1 − t| + log |2 − t| + C = **log |(2 − sin x)/(1 − sin x)| + C**.

**18.** (x² + 1)(x² + 2)/((x² + 3)(x² + 4))

Put x² = y (only for splitting): (y + 1)(y + 2)/((y + 3)(y + 4)) = (y² + 3y + 2)/(y² + 7y + 12) = 1 − (4y + 10)/((y + 3)(y + 4)).
(4y + 10)/((y + 3)(y + 4)) = A/(y + 3) + B/(y + 4): y = −3 gives A = −2; y = −4 gives −6 = −B, B = 6.
So the integrand = 1 + 2/(x² + 3) − 6/(x² + 4).
Integral = x + 2 × (1/√3) tan⁻¹(x/√3) − 6 × (1/2) tan⁻¹(x/2) + C = **x + (2/√3) tan⁻¹(x/√3) − 3 tan⁻¹(x/2) + C**.

**19.** 2x/((x² + 1)(x² + 3))

Put x² = t, 2x dx = dt: ∫ dt/((t + 1)(t + 3)). Since 1/((t + 1)(t + 3)) = (1/2)[1/(t + 1) − 1/(t + 3)]:
Integral = (1/2) log |(t + 1)/(t + 3)| + C = **(1/2) log ((x² + 1)/(x² + 3)) + C**.

**20.** 1/(x(x⁴ − 1))

Multiply top and bottom by x³: x³/(x⁴(x⁴ − 1)). Put x⁴ = t, 4x³ dx = dt: (1/4) ∫ dt/(t(t − 1)).
1/(t(t − 1)) = 1/(t − 1) − 1/t, so the integral = (1/4) log |(t − 1)/t| + C = **(1/4) log |(x⁴ − 1)/x⁴| + C**.

**21.** 1/(eˣ − 1) [Hint: put eˣ = t]

Put eˣ = t, eˣ dx = dt, so dx = dt/t: ∫ dt/(t(t − 1)) = ∫ [1/(t − 1) − 1/t] dt = log |(t − 1)/t| + C = **log |(eˣ − 1)/eˣ| + C**.

**22.** ∫ x dx/((x − 1)(x − 2)) equals
(A) log |(x − 1)²/(x − 2)| + C (B) log |(x − 2)²/(x − 1)| + C (C) log |((x − 1)/(x − 2))²| + C (D) log |(x − 1)(x − 2)| + C

x/((x − 1)(x − 2)) = A/(x − 1) + B/(x − 2): x = 1 gives A = −1; x = 2 gives B = 2. Integral = −log |x − 1| + 2 log |x − 2| + C = log |(x − 2)²/(x − 1)| + C. **Answer: (B).**

**23.** ∫ dx/(x(x² + 1)) equals
(A) log |x| − (1/2) log (x² + 1) + C (B) log |x| + (1/2) log (x² + 1) + C (C) −log |x| + (1/2) log (x² + 1) + C (D) (1/2) log |x| + log (x² + 1) + C

1/(x(x² + 1)) = A/x + (Bx + C)/(x² + 1), 1 = A(x² + 1) + (Bx + C)x: A = 1, A + B = 0 so B = −1, C = 0. Integral = log |x| − (1/2) log (x² + 1) + C. **Answer: (A).**

### Exercise 7.6

Integrate the functions in Questions 1–22.

**1.** x sin x

First function x, second sin x: x(−cos x) − ∫ 1 × (−cos x) dx = **−x cos x + sin x + C**.

**2.** x sin 3x

x(−cos 3x/3) − ∫ (−cos 3x/3) dx = **−(x cos 3x)/3 + (sin 3x)/9 + C**.

**3.** x² eˣ

First x², second eˣ: x²eˣ − ∫ 2x eˣ dx = x²eˣ − 2(xeˣ − eˣ) + C = **eˣ(x² − 2x + 2) + C**.

**4.** x log x

First log x, second x: (log x)(x²/2) − ∫ (1/x)(x²/2) dx = **(x²/2) log x − x²/4 + C**.

**5.** x log 2x

First log 2x (derivative 1/x), second x: (x²/2) log 2x − ∫ (1/x)(x²/2) dx = **(x²/2) log 2x − x²/4 + C**.

**6.** x² log x

First log x, second x²: (x³/3) log x − ∫ (1/x)(x³/3) dx = **(x³/3) log x − x³/9 + C**.

**7.** x sin⁻¹x

First sin⁻¹x, second x: (x²/2) sin⁻¹x − (1/2) ∫ x²/√(1 − x²) dx.
Now x²/√(1 − x²) = [1 − (1 − x²)]/√(1 − x²) = 1/√(1 − x²) − √(1 − x²), so
∫ x²/√(1 − x²) dx = sin⁻¹x − [(x/2)√(1 − x²) + (1/2) sin⁻¹x] = (1/2) sin⁻¹x − (x/2)√(1 − x²).
Integral = (x²/2) sin⁻¹x − (1/4) sin⁻¹x + (x/4)√(1 − x²) + C = **((2x² − 1)/4) sin⁻¹x + (x/4)√(1 − x²) + C**.

**8.** x tan⁻¹x

First tan⁻¹x, second x: (x²/2) tan⁻¹x − (1/2) ∫ x²/(1 + x²) dx = (x²/2) tan⁻¹x − (1/2) ∫ [1 − 1/(1 + x²)] dx
= (x²/2) tan⁻¹x − x/2 + (1/2) tan⁻¹x + C = **((x² + 1)/2) tan⁻¹x − x/2 + C**.

**9.** x cos⁻¹x

First cos⁻¹x (derivative −1/√(1 − x²)), second x: (x²/2) cos⁻¹x + (1/2) ∫ x²/√(1 − x²) dx.
Using the result of Q7, ∫ x²/√(1 − x²) dx = (1/2) sin⁻¹x − (x/2)√(1 − x²). So the integral = (x²/2) cos⁻¹x + (1/4) sin⁻¹x − (x/4)√(1 − x²) + C₁.
Since sin⁻¹x = π/2 − cos⁻¹x, this is (x²/2) cos⁻¹x − (1/4) cos⁻¹x − (x/4)√(1 − x²) + (π/8 + C₁):
**((2x² − 1)/4) cos⁻¹x − (x/4)√(1 − x²) + C**.

**10.** (sin⁻¹x)²

Write it as (sin⁻¹x)² × 1. First (sin⁻¹x)², second 1:
x (sin⁻¹x)² − ∫ 2 sin⁻¹x × x/√(1 − x²) dx.
For ∫ sin⁻¹x × x/√(1 − x²) dx take sin⁻¹x first; ∫ x/√(1 − x²) dx = −√(1 − x²). So it equals −√(1 − x²) sin⁻¹x + ∫ dx = −√(1 − x²) sin⁻¹x + x.
Integral = **x (sin⁻¹x)² + 2√(1 − x²) sin⁻¹x − 2x + C**.

**11.** x cos⁻¹x/√(1 − x²)

First cos⁻¹x, second x/√(1 − x²), whose integral is −√(1 − x²):
cos⁻¹x × (−√(1 − x²)) − ∫ (−1/√(1 − x²))(−√(1 − x²)) dx = −√(1 − x²) cos⁻¹x − x + C = **−(√(1 − x²) cos⁻¹x + x) + C**.

**12.** x sec²x

First x, second sec²x: x tan x − ∫ tan x dx = **x tan x + log |cos x| + C**.

**13.** tan⁻¹x

tan⁻¹x × 1, first tan⁻¹x: x tan⁻¹x − ∫ x/(1 + x²) dx = **x tan⁻¹x − (1/2) log (1 + x²) + C**.

**14.** x (log x)²

First (log x)², second x: (x²/2)(log x)² − ∫ 2 log x × (1/x) × (x²/2) dx = (x²/2)(log x)² − ∫ x log x dx.
From Q4, ∫ x log x dx = (x²/2) log x − x²/4. So the integral = **(x²/2)(log x)² − (x²/2) log x + x²/4 + C**.

**15.** (x² + 1) log x

First log x, second x² + 1: (x³/3 + x) log x − ∫ (1/x)(x³/3 + x) dx = (x³/3 + x) log x − ∫ (x²/3 + 1) dx
= **(x³/3 + x) log x − x³/9 − x + C**.

**16.** eˣ(sin x + cos x)

With f(x) = sin x, f′(x) = cos x, this is eˣ[f(x) + f′(x)]. Integral = **eˣ sin x + C**.

**17.** x eˣ/(1 + x)²

x/(1 + x)² = [(1 + x) − 1]/(1 + x)² = 1/(1 + x) − 1/(1 + x)². With f(x) = 1/(1 + x), f′(x) = −1/(1 + x)². So the integral = **eˣ/(1 + x) + C**.

**18.** eˣ (1 + sin x)/(1 + cos x)

(1 + sin x)/(1 + cos x) = [1 + 2 sin (x/2) cos (x/2)]/(2 cos²(x/2)) = (1/2) sec²(x/2) + tan (x/2).
With f(x) = tan (x/2), f′(x) = (1/2) sec²(x/2). So the integral = **eˣ tan (x/2) + C**.

**19.** eˣ (1/x − 1/x²)

With f(x) = 1/x, f′(x) = −1/x². Integral = **eˣ/x + C**.

**20.** (x − 3)eˣ/(x − 1)³

(x − 3)/(x − 1)³ = [(x − 1) − 2]/(x − 1)³ = 1/(x − 1)² − 2/(x − 1)³. With f(x) = 1/(x − 1)², f′(x) = −2/(x − 1)³. Integral = **eˣ/(x − 1)² + C**.

**21.** e^(2x) sin x

Let I = ∫ e^(2x) sin x dx. Take sin x first and e^(2x) second:
I = sin x × e^(2x)/2 − ∫ cos x × e^(2x)/2 dx = (1/2)e^(2x) sin x − (1/2)[cos x × e^(2x)/2 + ∫ sin x × e^(2x)/2 dx]
= (1/2)e^(2x) sin x − (1/4)e^(2x) cos x − (1/4) I.
So (5/4) I = (e^(2x)/4)(2 sin x − cos x), and **I = (e^(2x)/5)(2 sin x − cos x) + C**.

**22.** sin⁻¹(2x/(1 + x²))

Put x = tan θ: 2x/(1 + x²) = 2 tan θ/(1 + tan²θ) = sin 2θ, so sin⁻¹(2x/(1 + x²)) = 2θ = 2 tan⁻¹x (for |x| ≤ 1).
∫ 2 tan⁻¹x dx = 2[x tan⁻¹x − (1/2) log (1 + x²)] + C = **2x tan⁻¹x − log (1 + x²) + C**.

**23.** ∫ x² e^(x³) dx equals
(A) (1/3)e^(x³) + C (B) (1/3)e^(x²) + C (C) (1/2)e^(x³) + C (D) (1/2)e^(x²) + C

Put x³ = t, 3x² dx = dt: (1/3) ∫ eᵗ dt = (1/3)e^(x³) + C. **Answer: (A).**

**24.** ∫ eˣ sec x (1 + tan x) dx equals
(A) eˣ cos x + C (B) eˣ sec x + C (C) eˣ sin x + C (D) eˣ tan x + C

eˣ sec x (1 + tan x) = eˣ (sec x + sec x tan x) = eˣ [f(x) + f′(x)] with f(x) = sec x. Integral = eˣ sec x + C. **Answer: (B).**

### Exercise 7.7

Integrate the functions in Questions 1–9.

**1.** √(4 − x²)

Use ∫ √(a² − x²) dx with a = 2: **(x/2)√(4 − x²) + 2 sin⁻¹(x/2) + C**.

**2.** √(1 − 4x²)

√(1 − 4x²) = 2√((1/2)² − x²). With a = 1/2:
2[(x/2)√(1/4 − x²) + (1/8) sin⁻¹(2x)] + C = **(x/2)√(1 − 4x²) + (1/4) sin⁻¹(2x) + C**.
(Since 2 × (x/2)√(1/4 − x²) = x × (1/2)√(1 − 4x²).)

**3.** √(x² + 4x + 6)

x² + 4x + 6 = (x + 2)² + (√2)². Use ∫ √(y² + a²) dy with y = x + 2, a² = 2:
**((x + 2)/2)√(x² + 4x + 6) + log |x + 2 + √(x² + 4x + 6)| + C**.

**4.** √(x² + 4x + 1)

x² + 4x + 1 = (x + 2)² − (√3)². Use ∫ √(y² − a²) dy with a² = 3:
**((x + 2)/2)√(x² + 4x + 1) − (3/2) log |x + 2 + √(x² + 4x + 1)| + C**.

**5.** √(1 − 4x − x²)

1 − 4x − x² = 5 − (x + 2)² = (√5)² − (x + 2)². Use ∫ √(a² − y²) dy with a² = 5:
**((x + 2)/2)√(1 − 4x − x²) + (5/2) sin⁻¹((x + 2)/√5) + C**.

**6.** √(x² + 4x − 5)

x² + 4x − 5 = (x + 2)² − 3². With a = 3:
**((x + 2)/2)√(x² + 4x − 5) − (9/2) log |x + 2 + √(x² + 4x − 5)| + C**.

**7.** √(1 + 3x − x²)

1 + 3x − x² = 1 + 9/4 − (x − 3/2)² = (√13/2)² − (x − 3/2)². With a² = 13/4:
((x − 3/2)/2)√(1 + 3x − x²) + (13/8) sin⁻¹((x − 3/2)/(√13/2)) + C
= **((2x − 3)/4)√(1 + 3x − x²) + (13/8) sin⁻¹((2x − 3)/√13) + C**.

**8.** √(x² + 3x)

x² + 3x = (x + 3/2)² − (3/2)². With a² = 9/4:
((x + 3/2)/2)√(x² + 3x) − (9/8) log |x + 3/2 + √(x² + 3x)| + C
= **((2x + 3)/4)√(x² + 3x) − (9/8) log |x + 3/2 + √(x² + 3x)| + C**.

**9.** √(1 + x²/9)

√(1 + x²/9) = (1/3)√(x² + 9). With a = 3:
(1/3)[(x/2)√(x² + 9) + (9/2) log |x + √(x² + 9)|] + C = **(x/6)√(x² + 9) + (3/2) log |x + √(x² + 9)| + C**.

**10.** ∫ √(1 + x²) dx is equal to
(A) (x/2)√(1 + x²) + (1/2) log |x + √(1 + x²)| + C (B) (2/3)(1 + x²)^(3/2) + C (C) (2/3)x(1 + x²)^(3/2) + C (D) (x²/2)√(1 + x²) + (1/2)x² log |x + √(1 + x²)| + C

By the formula for ∫ √(x² + a²) dx with a = 1: (x/2)√(1 + x²) + (1/2) log |x + √(1 + x²)| + C. **Answer: (A).**

**11.** ∫ √(x² − 8x + 7) dx is equal to
(A) (1/2)(x − 4)√(x² − 8x + 7) + 9 log |x − 4 + √(x² − 8x + 7)| + C
(B) (1/2)(x + 4)√(x² − 8x + 7) + 9 log |x + 4 + √(x² − 8x + 7)| + C
(C) (1/2)(x − 4)√(x² − 8x + 7) − 3√2 log |x − 4 + √(x² − 8x + 7)| + C
(D) (1/2)(x − 4)√(x² − 8x + 7) − (9/2) log |x − 4 + √(x² − 8x + 7)| + C

x² − 8x + 7 = (x − 4)² − 3². With a = 3: ((x − 4)/2)√(x² − 8x + 7) − (9/2) log |x − 4 + √(x² − 8x + 7)| + C. **Answer: (D).**

### Exercise 7.8

Evaluate the definite integrals in Questions 1–20. (Every value has been checked numerically.)

**1.** ∫₋₁¹ (x + 1) dx

[x²/2 + x]₋₁¹ = (1/2 + 1) − (1/2 − 1) = 3/2 + 1/2 = **2**.

**2.** ∫₂³ (1/x) dx

[log x]₂³ = log 3 − log 2 = **log (3/2)**.

**3.** ∫₁² (4x³ − 5x² + 6x + 9) dx

F(x) = x⁴ − (5/3)x³ + 3x² + 9x. F(2) = 16 − 40/3 + 12 + 18 = 98/3; F(1) = 1 − 5/3 + 3 + 9 = 34/3. Value = 98/3 − 34/3 = **64/3**.

**4.** ∫₀^(π/4) sin 2x dx

[−(1/2) cos 2x]₀^(π/4) = −(1/2)(cos (π/2) − cos 0) = −(1/2)(0 − 1) = **1/2**.

**5.** ∫₀^(π/2) cos 2x dx

[(1/2) sin 2x]₀^(π/2) = (1/2)(sin π − sin 0) = **0**.

**6.** ∫₄⁵ eˣ dx

[eˣ]₄⁵ = **e⁵ − e⁴ = e⁴(e − 1)**.

**7.** ∫₀^(π/4) tan x dx

[log |sec x|]₀^(π/4) = log √2 − log 1 = **(1/2) log 2**.

**8.** ∫_(π/6)^(π/4) cosec x dx

[log |cosec x − cot x|]_(π/6)^(π/4) = log (√2 − 1) − log (2 − √3) = **log ((√2 − 1)/(2 − √3))**.

**9.** ∫₀¹ dx/√(1 − x²)

[sin⁻¹x]₀¹ = sin⁻¹1 − sin⁻¹0 = **π/2**.

**10.** ∫₀¹ dx/(1 + x²)

[tan⁻¹x]₀¹ = π/4 − 0 = **π/4**.

**11.** ∫₂³ dx/(x² − 1)

[(1/2) log |(x − 1)/(x + 1)|]₂³ = (1/2)[log (2/4) − log (1/3)] = (1/2) log ((1/2) × 3) = **(1/2) log (3/2)**.

**12.** ∫₀^(π/2) cos²x dx

∫₀^(π/2) (1 + cos 2x)/2 dx = [x/2 + (sin 2x)/4]₀^(π/2) = π/4 + 0 = **π/4**.

**13.** ∫₂³ x/(x² + 1) dx

[(1/2) log (x² + 1)]₂³ = (1/2)(log 10 − log 5) = **(1/2) log 2**.

**14.** ∫₀¹ (2x + 3)/(5x² + 1) dx

Split: ∫ 2x/(5x² + 1) dx = (1/5) log (5x² + 1), and ∫ 3/(5x² + 1) dx = (3/5) ∫ dx/(x² + (1/√5)²) = (3/5)√5 tan⁻¹(√5 x) = (3/√5) tan⁻¹(√5 x).
Value = [(1/5) log (5x² + 1) + (3/√5) tan⁻¹(√5 x)]₀¹ = **(1/5) log 6 + (3/√5) tan⁻¹√5**.

**15.** ∫₀¹ x e^(x²) dx

Put x² = t, 2x dx = dt; x = 0 → t = 0, x = 1 → t = 1: (1/2) ∫₀¹ eᵗ dt = (1/2)[eᵗ]₀¹ = **(e − 1)/2**.

**16.** ∫₁² 5x²/(x² + 4x + 3) dx

Divide: 5x² = 5(x² + 4x + 3) − (20x + 15), so the integrand = 5 − (20x + 15)/((x + 1)(x + 3)).
(20x + 15)/((x + 1)(x + 3)) = A/(x + 1) + B/(x + 3): x = −1 gives −5 = 2A, A = −5/2; x = −3 gives −45 = −2B, B = 45/2.
So the integrand = 5 + (5/2)/(x + 1) − (45/2)/(x + 3), and
∫₁² = [5x + (5/2) log (x + 1) − (45/2) log (x + 3)]₁² = 5 + (5/2) log (3/2) − (45/2) log (5/4)
= **5 − (5/2)[9 log (5/4) − log (3/2)]** (≈ 0.9929).

**17.** ∫₀^(π/4) (2 sec²x + x³ + 2) dx

[2 tan x + x⁴/4 + 2x]₀^(π/4) = 2 + (π/4)⁴/4 + π/2 = **2 + π/2 + π⁴/1024**.

**18.** ∫₀^π (sin²(x/2) − cos²(x/2)) dx

sin²(x/2) − cos²(x/2) = −cos x. ∫₀^π (−cos x) dx = [−sin x]₀^π = **0**.

**19.** ∫₀² (6x + 3)/(x² + 4) dx

= 3 ∫₀² 2x/(x² + 4) dx + 3 ∫₀² dx/(x² + 4) = [3 log (x² + 4) + (3/2) tan⁻¹(x/2)]₀²
= 3 log 8 − 3 log 4 + (3/2)(π/4) = **3 log 2 + 3π/8**.

**20.** ∫₀¹ (x eˣ + sin (πx/4)) dx

∫ x eˣ dx = eˣ(x − 1) and ∫ sin (πx/4) dx = −(4/π) cos (πx/4).
Value = [eˣ(x − 1) − (4/π) cos (πx/4)]₀¹ = [0 − (4/π)(1/√2)] − [−1 − 4/π] = **1 + 4/π − 2√2/π**.

**21.** ∫₁^√3 dx/(1 + x²) equals (A) π/3 (B) 2π/3 (C) π/6 (D) π/12

[tan⁻¹x]₁^√3 = π/3 − π/4 = π/12. **Answer: (D).**

**22.** ∫₀^(2/3) dx/(4 + 9x²) equals (A) π/6 (B) π/12 (C) π/24 (D) π/4

∫ dx/(4 + 9x²) = (1/9) ∫ dx/(x² + (2/3)²) = (1/9)(3/2) tan⁻¹(3x/2) = (1/6) tan⁻¹(3x/2). Value = (1/6)(tan⁻¹1 − 0) = π/24. **Answer: (C).**

### Exercise 7.9

Evaluate the integrals in Questions 1–8 using substitution.

**1.** ∫₀¹ x/(x² + 1) dx

Put x² + 1 = t, 2x dx = dt; x = 0 → t = 1, x = 1 → t = 2: (1/2) ∫₁² dt/t = (1/2)[log t]₁² = **(1/2) log 2**.

**2.** ∫₀^(π/2) √(sin φ) cos⁵φ dφ

cos⁵φ = (1 − sin²φ)² cos φ. Put sin φ = t, cos φ dφ = dt; φ = 0 → t = 0, φ = π/2 → t = 1:
∫₀¹ t^(1/2)(1 − t²)² dt = ∫₀¹ (t^(1/2) − 2t^(5/2) + t^(9/2)) dt = [(2/3)t^(3/2) − (4/7)t^(7/2) + (2/11)t^(11/2)]₀¹
= 2/3 − 4/7 + 2/11 = (154 − 132 + 42)/231 = **64/231**.

**3.** ∫₀¹ sin⁻¹(2x/(1 + x²)) dx

Put x = tan θ, dx = sec²θ dθ; x = 0 → θ = 0, x = 1 → θ = π/4. For these θ, sin⁻¹(2 tan θ/(1 + tan²θ)) = sin⁻¹(sin 2θ) = 2θ.
∫₀^(π/4) 2θ sec²θ dθ = 2[θ tan θ − ∫ tan θ dθ]₀^(π/4) = 2[θ tan θ + log cos θ]₀^(π/4) = 2[π/4 + log (1/√2)] = **π/2 − log 2**.

**4.** ∫₀² x √(x + 2) dx

Put x + 2 = t², dx = 2t dt; x = 0 → t = √2, x = 2 → t = 2:
∫_√2^2 (t² − 2) t × 2t dt = ∫_√2^2 (2t⁴ − 4t²) dt = [(2/5)t⁵ − (4/3)t³]_√2^2
= (64/5 − 32/3) − ((2/5)(4√2) − (4/3)(2√2)) = 32/15 − (8√2/5 − 8√2/3) = 32/15 + 16√2/15 = **(16√2/15)(√2 + 1)**.

**5.** ∫₀^(π/2) sin x/(1 + cos²x) dx

Put cos x = t, −sin x dx = dt; x = 0 → t = 1, x = π/2 → t = 0: −∫₁⁰ dt/(1 + t²) = [tan⁻¹t]₀¹ = **π/4**.

**6.** ∫₀² dx/(x + 4 − x²)

4 + x − x² = 4 + 1/4 − (x − 1/2)² = (√17/2)² − (x − 1/2)². Put x − 1/2 = t; x = 0 → t = −1/2, x = 2 → t = 3/2:
∫ dt/((√17/2)² − t²) = (1/(2 × √17/2)) log |(√17/2 + t)/(√17/2 − t)| = (1/√17) log |(√17 + 2t)/(√17 − 2t)|.
Value = (1/√17)[log ((√17 + 3)/(√17 − 3)) − log ((√17 − 1)/(√17 + 1))] = (1/√17) log [((√17 + 3)(√17 + 1))/((√17 − 3)(√17 − 1))]
= (1/√17) log ((20 + 4√17)/(20 − 4√17)) = (1/√17) log ((5 + √17)/(5 − √17)).
Rationalising, (5 + √17)/(5 − √17) = (5 + √17)²/8 = (42 + 10√17)/8 = (21 + 5√17)/4. **Value = (1/√17) log ((21 + 5√17)/4)** (≈ 0.568).

**7.** ∫₋₁¹ dx/(x² + 2x + 5)

x² + 2x + 5 = (x + 1)² + 2². Put x + 1 = t; x = −1 → 0, x = 1 → 2: ∫₀² dt/(t² + 4) = [(1/2) tan⁻¹(t/2)]₀² = (1/2)(π/4) = **π/8**.

**8.** ∫₁² (1/x − 1/(2x²)) e^(2x) dx

Put 2x = t, dx = dt/2; x = 1 → t = 2, x = 2 → t = 4. Then 1/x = 2/t and 1/(2x²) = 2/t²:
∫₂⁴ (2/t − 2/t²) eᵗ (dt/2) = ∫₂⁴ eᵗ (1/t − 1/t²) dt. With f(t) = 1/t, f′(t) = −1/t², this is ∫ eᵗ[f + f′] dt = eᵗ/t.
Value = [eᵗ/t]₂⁴ = e⁴/4 − e²/2 = **e²(e² − 2)/4**.

**9.** The value of ∫_(1/3)^1 (x − x³)^(1/3)/x⁴ dx is (A) 6 (B) 0 (C) 3 (D) 4

(x − x³)^(1/3) = x(1/x² − 1)^(1/3), so the integrand = (1/x² − 1)^(1/3)/x³. Put 1/x² − 1 = t, −(2/x³) dx = dt; x = 1/3 → t = 8, x = 1 → t = 0:
−(1/2) ∫₈⁰ t^(1/3) dt = (1/2) ∫₀⁸ t^(1/3) dt = (1/2)(3/4)[t^(4/3)]₀⁸ = (3/8)(16) = 6. **Answer: (A).**

**10.** If f(x) = ∫₀ˣ t sin t dt, then f′(x) is (A) cos x + x sin x (B) x sin x (C) x cos x (D) sin x + x cos x

By the first fundamental theorem, the derivative of ∫₀ˣ g(t) dt is g(x). So f′(x) = x sin x. (Directly: f(x) = [−t cos t + sin t]₀ˣ = −x cos x + sin x, and f′(x) = −cos x + x sin x + cos x = x sin x.) **Answer: (B).**

### Exercise 7.10

By using the properties of definite integrals, evaluate the integrals in Questions 1–19.

**1.** ∫₀^(π/2) cos²x dx

Let I be the integral. By P4, I = ∫₀^(π/2) cos²(π/2 − x) dx = ∫₀^(π/2) sin²x dx. Adding: 2I = ∫₀^(π/2) (sin²x + cos²x) dx = π/2. So **I = π/4**.

**2.** ∫₀^(π/2) √sin x/(√sin x + √cos x) dx

By P4, I = ∫₀^(π/2) √cos x/(√cos x + √sin x) dx. Adding: 2I = ∫₀^(π/2) 1 dx = π/2, so **I = π/4**.

**3.** ∫₀^(π/2) sin^(3/2)x/(sin^(3/2)x + cos^(3/2)x) dx

By P4, I = ∫₀^(π/2) cos^(3/2)x/(cos^(3/2)x + sin^(3/2)x) dx. Adding: 2I = π/2, so **I = π/4**.

**4.** ∫₀^(π/2) cos⁵x/(sin⁵x + cos⁵x) dx

By P4, I = ∫₀^(π/2) sin⁵x/(cos⁵x + sin⁵x) dx. Adding: 2I = π/2, so **I = π/4**.

**5.** ∫₋₅⁵ |x + 2| dx

x + 2 ≤ 0 on [−5, −2] and x + 2 ≥ 0 on [−2, 5]. By P2:
∫₋₅⁻² −(x + 2) dx + ∫₋₂⁵ (x + 2) dx = −[x²/2 + 2x]₋₅⁻² + [x²/2 + 2x]₋₂⁵ = −[(2 − 4) − (25/2 − 10)] + [(25/2 + 10) − (2 − 4)] = 9/2 + 49/2 = **29**.

**6.** ∫₂⁸ |x − 5| dx

x − 5 ≤ 0 on [2, 5] and ≥ 0 on [5, 8]:
∫₂⁵ (5 − x) dx + ∫₅⁸ (x − 5) dx = [5x − x²/2]₂⁵ + [x²/2 − 5x]₅⁸ = (25/2 − 8) + (−8 + 25/2) = 9/2 + 9/2 = **9**.

**7.** ∫₀¹ x(1 − x)ⁿ dx

By P4, I = ∫₀¹ (1 − x)(1 − (1 − x))ⁿ dx = ∫₀¹ (1 − x)xⁿ dx = ∫₀¹ (xⁿ − xⁿ⁺¹) dx = 1/(n + 1) − 1/(n + 2) = **1/((n + 1)(n + 2))**.

**8.** ∫₀^(π/4) log (1 + tan x) dx

By P4, I = ∫₀^(π/4) log (1 + tan (π/4 − x)) dx. Now tan (π/4 − x) = (1 − tan x)/(1 + tan x), so 1 + tan (π/4 − x) = 2/(1 + tan x).
I = ∫₀^(π/4) [log 2 − log (1 + tan x)] dx = (π/4) log 2 − I. So 2I = (π/4) log 2 and **I = (π/8) log 2**.

**9.** ∫₀² x √(2 − x) dx

By P4, I = ∫₀² (2 − x)√x dx = ∫₀² (2x^(1/2) − x^(3/2)) dx = [(4/3)x^(3/2) − (2/5)x^(5/2)]₀² = (4/3)(2√2) − (2/5)(4√2) = 8√2/3 − 8√2/5 = **16√2/15**.

**10.** ∫₀^(π/2) (2 log sin x − log sin 2x) dx

2 log sin x − log sin 2x = 2 log sin x − log 2 − log sin x − log cos x = log sin x − log cos x − log 2.
By P4, ∫₀^(π/2) log sin x dx = ∫₀^(π/2) log cos x dx, so those two parts cancel. I = −∫₀^(π/2) log 2 dx = **−(π/2) log 2 = (π/2) log (1/2)**.

**11.** ∫_(−π/2)^(π/2) sin²x dx

sin²x is even, so by P7, I = 2∫₀^(π/2) sin²x dx = 2 × (π/4) = **π/2** (∫₀^(π/2) sin²x dx = π/4 as in Q1).

**12.** ∫₀^π x/(1 + sin x) dx

By P4 (sin (π − x) = sin x), I = ∫₀^π (π − x)/(1 + sin x) dx = π∫₀^π dx/(1 + sin x) − I. So 2I = π∫₀^π dx/(1 + sin x).
1/(1 + sin x) = (1 − sin x)/cos²x = sec²x − sec x tan x, with anti-derivative tan x − sec x = (sin x − 1)/cos x = −cos x/(1 + sin x). The form F(x) = −cos x/(1 + sin x) is continuous on [0, π], so ∫₀^π dx/(1 + sin x) = F(π) − F(0) = 1 − (−1) = 2.
So 2I = 2π and **I = π**.

**13.** ∫_(−π/2)^(π/2) sin⁷x dx

sin⁷(−x) = −sin⁷x, so the integrand is odd. By P7, **I = 0**.

**14.** ∫₀^(2π) cos⁵x dx

Since cos⁵(2π − x) = cos⁵x, P6 gives I = 2∫₀^π cos⁵x dx. Since cos⁵(π − x) = −cos⁵x, P6 again gives ∫₀^π cos⁵x dx = 0. So **I = 0**.

**15.** ∫₀^(π/2) (sin x − cos x)/(1 + sin x cos x) dx

By P4, I = ∫₀^(π/2) (cos x − sin x)/(1 + cos x sin x) dx = −I. So 2I = 0 and **I = 0**.

**16.** ∫₀^π log (1 + cos x) dx

By P4 (cos (π − x) = −cos x), I = ∫₀^π log (1 − cos x) dx. Adding: 2I = ∫₀^π log (1 − cos²x) dx = ∫₀^π log sin²x dx = 2∫₀^π log sin x dx.
So I = ∫₀^π log sin x dx = 2∫₀^(π/2) log sin x dx (by P6, since sin (π − x) = sin x) = 2 × (−(π/2) log 2) (Example 34) = **−π log 2**.

**17.** ∫₀ᵃ √x/(√x + √(a − x)) dx

By P4, I = ∫₀ᵃ √(a − x)/(√(a − x) + √x) dx. Adding: 2I = ∫₀ᵃ 1 dx = a, so **I = a/2**.

**18.** ∫₀⁴ |x − 1| dx

∫₀¹ (1 − x) dx + ∫₁⁴ (x − 1) dx = [x − x²/2]₀¹ + [x²/2 − x]₁⁴ = 1/2 + (4 − (−1/2)) = 1/2 + 9/2 = **5**.

**19.** Show that ∫₀ᵃ f(x)g(x) dx = 2∫₀ᵃ f(x) dx, if f and g satisfy f(x) = f(a − x) and g(x) + g(a − x) = 4.

Let I = ∫₀ᵃ f(x)g(x) dx. By P4, I = ∫₀ᵃ f(a − x)g(a − x) dx = ∫₀ᵃ f(x)g(a − x) dx (since f(a − x) = f(x)).
Adding the two forms: 2I = ∫₀ᵃ f(x)[g(x) + g(a − x)] dx = ∫₀ᵃ 4f(x) dx. Hence **I = 2∫₀ᵃ f(x) dx**. Hence proved.

**20.** The value of ∫_(−π/2)^(π/2) (x³ + x cos x + tan⁵x + 1) dx is (A) 0 (B) 2 (C) π (D) 1

x³, x cos x and tan⁵x are odd functions, so by P7 their integrals over [−π/2, π/2] are 0. What remains is ∫_(−π/2)^(π/2) 1 dx = π. **Answer: (C).**

**21.** The value of ∫₀^(π/2) log ((4 + 3 sin x)/(4 + 3 cos x)) dx is (A) 2 (B) 3/4 (C) 0 (D) −2

By P4, I = ∫₀^(π/2) log ((4 + 3 cos x)/(4 + 3 sin x)) dx = −I. So 2I = 0 and I = 0. **Answer: (C).**

### Miscellaneous Exercise on Chapter 7

Integrate the functions in Questions 1–23.

**1.** 1/(x − x³)

x − x³ = x(1 − x)(1 + x). Write 1/(x(1 − x)(1 + x)) = A/x + B/(1 − x) + C/(1 + x), so 1 = A(1 − x)(1 + x) + Bx(1 + x) + Cx(1 − x).
x = 0: A = 1. x = 1: 1 = 2B, B = 1/2. x = −1: 1 = −2C, C = −1/2.
Integral = log |x| − (1/2) log |1 − x| − (1/2) log |1 + x| + C = **(1/2) log |x²/(1 − x²)| + C**.

**2.** 1/(√(x + a) + √(x + b))

Rationalise: multiply top and bottom by √(x + a) − √(x + b). The denominator becomes (x + a) − (x + b) = a − b. So the integrand = (√(x + a) − √(x + b))/(a − b), and
Integral = **(2/(3(a − b)))[(x + a)^(3/2) − (x + b)^(3/2)] + C**.

**3.** 1/(x √(ax − x²)) [Hint: put x = a/t]

Put x = a/t, dx = −(a/t²) dt. Then ax − x² = a²/t − a²/t² = (a²/t²)(t − 1), so x√(ax − x²) = (a/t)(a/t)√(t − 1) = (a²/t²)√(t − 1).
The integral becomes ∫ (−a/t²) dt/((a²/t²)√(t − 1)) = −(1/a) ∫ (t − 1)^(−1/2) dt = −(2/a)√(t − 1) + C = −(2/a)√(a/x − 1) + C = **−(2/a)√((a − x)/x) + C**.

**4.** 1/(x² (x⁴ + 1)^(3/4))

(x⁴ + 1)^(3/4) = x³(1 + 1/x⁴)^(3/4), so the integrand = 1/(x⁵ (1 + x⁻⁴)^(3/4)).
Put 1 + x⁻⁴ = t, −4x⁻⁵ dx = dt: −(1/4) ∫ t^(−3/4) dt = −(1/4) × 4t^(1/4) + C = **−(1 + 1/x⁴)^(1/4) + C**.

**5.** 1/(x^(1/2) + x^(1/3)) [Hint: 1/(x^(1/2) + x^(1/3)) = 1/(x^(1/3)(1 + x^(1/6))); put x = t⁶]

Put x = t⁶, dx = 6t⁵ dt. Then x^(1/2) + x^(1/3) = t³ + t² = t²(t + 1).
∫ 6t⁵ dt/(t²(t + 1)) = 6 ∫ t³/(t + 1) dt = 6 ∫ (t² − t + 1 − 1/(t + 1)) dt = 2t³ − 3t² + 6t − 6 log |1 + t| + C
= **2√x − 3x^(1/3) + 6x^(1/6) − 6 log (1 + x^(1/6)) + C**.

**6.** 5x/((x + 1)(x² + 9))

5x/((x + 1)(x² + 9)) = A/(x + 1) + (Bx + C)/(x² + 9), so 5x = A(x² + 9) + (Bx + C)(x + 1).
x = −1: −5 = 10A, A = −1/2. Coefficient of x²: 0 = A + B, B = 1/2. Constant: 0 = 9A + C, C = 9/2.
Integral = −(1/2) log |x + 1| + (1/2) ∫ x/(x² + 9) dx + (9/2) ∫ dx/(x² + 9)
= **−(1/2) log |x + 1| + (1/4) log (x² + 9) + (3/2) tan⁻¹(x/3) + C**.

**7.** sin x/sin (x − a)

Put x − a = t, dx = dt: sin (t + a)/sin t = (sin t cos a + cos t sin a)/sin t = cos a + sin a cot t.
∫ = t cos a + sin a log |sin t| + C = **(x − a) cos a + sin a log |sin (x − a)| + C**.

**8.** (e^(5 log x) − e^(4 log x))/(e^(3 log x) − e^(2 log x))

e^(k log x) = xᵏ, so the integrand = (x⁵ − x⁴)/(x³ − x²) = x⁴(x − 1)/(x²(x − 1)) = x². Integral = **x³/3 + C**.

**9.** cos x/√(4 − sin²x)

Put sin x = t, cos x dx = dt: ∫ dt/√(2² − t²) = **sin⁻¹((sin x)/2) + C**.

**10.** (sin⁸x − cos⁸x)/(1 − 2 sin²x cos²x)

Numerator = (sin⁴x − cos⁴x)(sin⁴x + cos⁴x) = (sin²x − cos²x)(sin²x + cos²x)(sin⁴x + cos⁴x) = (sin²x − cos²x)(sin⁴x + cos⁴x).
Denominator: 1 − 2 sin²x cos²x = (sin²x + cos²x)² − 2 sin²x cos²x = sin⁴x + cos⁴x.
So the integrand = sin²x − cos²x = −cos 2x, and the integral is **−(1/2) sin 2x + C**.

**11.** 1/(cos (x + a) cos (x + b))

Multiply and divide by sin (a − b), and write a − b = (x + a) − (x + b): sin (a − b) = sin (x + a) cos (x + b) − cos (x + a) sin (x + b). So
integrand = (1/sin (a − b)) [tan (x + a) − tan (x + b)].
Integral = (1/sin (a − b)) [−log |cos (x + a)| + log |cos (x + b)|] + C = **(1/sin (a − b)) log |cos (x + b)/cos (x + a)| + C**.

**12.** x³/√(1 − x⁸)

Put x⁴ = t, 4x³ dx = dt: (1/4) ∫ dt/√(1 − t²) = **(1/4) sin⁻¹(x⁴) + C**.

**13.** eˣ/((1 + eˣ)(2 + eˣ))

Put eˣ = t, eˣ dx = dt: ∫ dt/((1 + t)(2 + t)) = ∫ [1/(1 + t) − 1/(2 + t)] dt = log |(1 + t)/(2 + t)| + C = **log ((1 + eˣ)/(2 + eˣ)) + C**.

**14.** 1/((x² + 1)(x² + 4))

Since (x² + 4) − (x² + 1) = 3, 1/((x² + 1)(x² + 4)) = (1/3)[1/(x² + 1) − 1/(x² + 4)].
Integral = (1/3) tan⁻¹x − (1/3)(1/2) tan⁻¹(x/2) + C = **(1/3) tan⁻¹x − (1/6) tan⁻¹(x/2) + C**.

**15.** cos³x e^(log sin x)

e^(log sin x) = sin x, so the integrand = cos³x sin x. Put cos x = t, −sin x dx = dt: −∫ t³ dt = **−(1/4) cos⁴x + C**.

**16.** e^(3 log x) (x⁴ + 1)⁻¹

e^(3 log x) = x³, so the integrand = x³/(x⁴ + 1). Put x⁴ + 1 = t, 4x³ dx = dt: **(1/4) log (x⁴ + 1) + C**.

**17.** f′(ax + b) [f(ax + b)]ⁿ

Put f(ax + b) = t; then a f′(ax + b) dx = dt. So the integral = (1/a) ∫ tⁿ dt = **[f(ax + b)]ⁿ⁺¹/(a(n + 1)) + C**, n ≠ −1.

**18.** 1/√(sin³x sin (x + α))

sin (x + α) = sin x cos α + cos x sin α = sin x (cos α + cot x sin α). So sin³x sin (x + α) = sin⁴x (cos α + cot x sin α) and
integrand = 1/(sin²x √(cos α + cot x sin α)) = cosec²x/√(cos α + cot x sin α).
Put cos α + cot x sin α = t, −cosec²x sin α dx = dt: −(1/sin α) ∫ t^(−1/2) dt = −(2/sin α)√t + C
= −(2/sin α)√(cos α + cot x sin α) + C = **−(2/sin α)√(sin (x + α)/sin x) + C**.

**19.** √((1 − √x)/(1 + √x))

Put x = cos²θ (0 < θ < π/2), dx = −2 sin θ cos θ dθ, √x = cos θ. Then (1 − cos θ)/(1 + cos θ) = tan²(θ/2), so the root is tan (θ/2).
∫ tan (θ/2)(−2 sin θ cos θ) dθ. Now tan (θ/2) × 2 sin θ cos θ = (sin (θ/2)/cos (θ/2)) × 4 sin (θ/2) cos (θ/2) cos θ = 4 sin²(θ/2) cos θ = 2(1 − cos θ) cos θ = 2 cos θ − 1 − cos 2θ.
So the integral = −∫ (2 cos θ − 1 − cos 2θ) dθ = −2 sin θ + θ + (1/2) sin 2θ + C = −2 sin θ + θ + sin θ cos θ + C.
With cos θ = √x, sin θ = √(1 − x), θ = cos⁻¹√x:
Integral = **−2√(1 − x) + cos⁻¹√x + √(x(1 − x)) + C**.

**20.** (2 + sin 2x)/(1 + cos 2x) × eˣ

(2 + sin 2x)/(1 + cos 2x) = (2 + 2 sin x cos x)/(2 cos²x) = sec²x + tan x. With f(x) = tan x, f′(x) = sec²x, the integrand is eˣ[f(x) + f′(x)].
Integral = **eˣ tan x + C**.

**21.** (x² + x + 1)/((x + 1)²(x + 2))

(x² + x + 1)/((x + 1)²(x + 2)) = A/(x + 1) + B/(x + 1)² + C/(x + 2), so x² + x + 1 = A(x + 1)(x + 2) + B(x + 2) + C(x + 1)².
x = −1: 1 = B. x = −2: 3 = C. Coefficient of x²: 1 = A + C, A = −2.
Integral = **−2 log |x + 1| − 1/(x + 1) + 3 log |x + 2| + C**.

**22.** tan⁻¹√((1 − x)/(1 + x))

Put x = cos 2θ, dx = −2 sin 2θ dθ. Then (1 − cos 2θ)/(1 + cos 2θ) = tan²θ, so tan⁻¹√(...) = θ = (1/2) cos⁻¹x. The integral is therefore
(1/2) ∫ cos⁻¹x dx = (1/2)[x cos⁻¹x − ∫ x × (−1/√(1 − x²)) dx] = (1/2)[x cos⁻¹x − √(1 − x²)] + C.
**Answer: (1/2)[x cos⁻¹x − √(1 − x²)] + C.**

**23.** √(x² + 1) [log (x² + 1) − 2 log x]/x⁴

log (x² + 1) − 2 log x = log ((x² + 1)/x²) = log (1 + 1/x²), and √(x² + 1) = x√(1 + 1/x²) (x > 0). So the integrand = (1/x³)√(1 + 1/x²) log (1 + 1/x²).
Put 1 + 1/x² = t, −(2/x³) dx = dt: −(1/2) ∫ √t log t dt.
By parts (log t first): ∫ t^(1/2) log t dt = (2/3)t^(3/2) log t − ∫ (1/t)(2/3)t^(3/2) dt = (2/3)t^(3/2) log t − (4/9)t^(3/2).
So the integral = −(1/3)t^(3/2) log t + (2/9)t^(3/2) + C = **−(1/3)(1 + 1/x²)^(3/2) [log (1 + 1/x²) − 2/3] + C**.

Evaluate the definite integrals in Questions 24–31.

**24.** ∫_(π/2)^π eˣ (1 − sin x)/(1 − cos x) dx

(1 − sin x)/(1 − cos x) = (1 − 2 sin (x/2) cos (x/2))/(2 sin²(x/2)) = (1/2) cosec²(x/2) − cot (x/2).
With f(x) = −cot (x/2), f′(x) = (1/2) cosec²(x/2), so the integrand is eˣ[f(x) + f′(x)] with anti-derivative −eˣ cot (x/2).
Value = [−eˣ cot (x/2)]_(π/2)^π = −e^π cot (π/2) + e^(π/2) cot (π/4) = 0 + e^(π/2) = **e^(π/2)**.

**25.** ∫₀^(π/4) sin x cos x/(cos⁴x + sin⁴x) dx

Divide top and bottom by cos⁴x: tan x sec²x/(1 + tan⁴x). Put tan²x = t, 2 tan x sec²x dx = dt; x = 0 → t = 0, x = π/4 → t = 1:
(1/2) ∫₀¹ dt/(1 + t²) = (1/2)[tan⁻¹t]₀¹ = **π/8**.

**26.** ∫₀^(π/2) cos²x/(cos²x + 4 sin²x) dx

Write cos²x = (1/3)[4(cos²x + sin²x) − (cos²x + 4 sin²x)] = (1/3)[4 − (cos²x + 4 sin²x)]. Then
I = (4/3) ∫₀^(π/2) dx/(cos²x + 4 sin²x) − (1/3)(π/2).
For J = ∫₀^(π/2) dx/(cos²x + 4 sin²x), divide by cos²x and put tan x = t (t runs from 0 to ∞): J = ∫₀^∞ dt/(1 + 4t²) = (1/2)[tan⁻¹2t]₀^∞ = (1/2)(π/2) = π/4. (This is the case a = 1, b = 2 of π/(2ab), worked out in Example 42.)
So I = (4/3)(π/4) − π/6 = π/3 − π/6 = **π/6**.

**27.** ∫_(π/6)^(π/3) (sin x + cos x)/√(sin 2x) dx

sin 2x = 1 − (sin x − cos x)². Put sin x − cos x = t, (cos x + sin x) dx = dt. At x = π/6, t = 1/2 − √3/2 = −(√3 − 1)/2; at x = π/3, t = (√3 − 1)/2.
∫ dt/√(1 − t²) from −(√3 − 1)/2 to (√3 − 1)/2 = sin⁻¹((√3 − 1)/2) − sin⁻¹(−(√3 − 1)/2) = **2 sin⁻¹((√3 − 1)/2)**.

**28.** ∫₀¹ dx/(√(1 + x) − √x)

Rationalise: 1/(√(1 + x) − √x) = (√(1 + x) + √x)/((1 + x) − x) = √(1 + x) + √x.
Value = [(2/3)(1 + x)^(3/2) + (2/3)x^(3/2)]₀¹ = (2/3)(2√2 + 1) − (2/3)(1 + 0) = **4√2/3**.

**29.** ∫₀^(π/4) (sin x + cos x)/(9 + 16 sin 2x) dx

Put sin x − cos x = t, (cos x + sin x) dx = dt, and sin 2x = 1 − t². Then 9 + 16 sin 2x = 25 − 16t². At x = 0, t = −1; at x = π/4, t = 0.
∫₋₁⁰ dt/(25 − 16t²) = (1/16) ∫₋₁⁰ dt/((5/4)² − t²) = (1/16) × (1/(2 × 5/4)) [log |(5/4 + t)/(5/4 − t)|]₋₁⁰ = (1/40)[log 1 − log (1/9)] = (1/40) log 9 = **(1/20) log 3**.

**30.** ∫₀^(π/2) sin 2x tan⁻¹(sin x) dx

sin 2x = 2 sin x cos x. Put sin x = t, cos x dx = dt; limits 0 to 1: I = 2∫₀¹ t tan⁻¹t dt.
By parts: ∫ t tan⁻¹t dt = (t²/2) tan⁻¹t − (1/2) ∫ t²/(1 + t²) dt = (t²/2) tan⁻¹t − (1/2)(t − tan⁻¹t) = ((t² + 1)/2) tan⁻¹t − t/2.
I = 2[((t² + 1)/2) tan⁻¹t − t/2]₀¹ = 2[(2/2)(π/4) − 1/2] = **π/2 − 1**.

**31.** ∫₁⁴ [|x − 1| + |x − 2| + |x − 3|] dx

On [1, 4], x − 1 ≥ 0, so ∫₁⁴ |x − 1| dx = [(x − 1)²/2]₁⁴ = 9/2.
∫₁⁴ |x − 2| dx = ∫₁² (2 − x) dx + ∫₂⁴ (x − 2) dx = 1/2 + 2 = 5/2.
∫₁⁴ |x − 3| dx = ∫₁³ (3 − x) dx + ∫₃⁴ (x − 3) dx = 2 + 1/2 = 5/2.
Value = 9/2 + 5/2 + 5/2 = **19/2**.

Prove the results in Questions 32–37.

**32.** ∫₁³ dx/(x²(x + 1)) = 2/3 + log (2/3)

1/(x²(x + 1)) = A/x + B/x² + C/(x + 1), so 1 = Ax(x + 1) + B(x + 1) + Cx². x = 0: B = 1. x = −1: C = 1. Coefficient of x²: A + C = 0, A = −1.
∫₁³ = [−log x − 1/x + log (x + 1)]₁³ = [log ((x + 1)/x) − 1/x]₁³ = (log (4/3) − 1/3) − (log 2 − 1) = log (4/6) + 2/3 = **2/3 + log (2/3)**. Hence proved.

**33.** ∫₀¹ x eˣ dx = 1

∫ x eˣ dx = x eˣ − eˣ. Value = [eˣ(x − 1)]₀¹ = 0 − (−1) = **1**. Hence proved.

**34.** ∫₋₁¹ x¹⁷ cos⁴x dx = 0

f(x) = x¹⁷ cos⁴x gives f(−x) = (−x)¹⁷ cos⁴(−x) = −x¹⁷ cos⁴x = −f(x), so f is odd. By P7, the integral over [−1, 1] is **0**. Hence proved.

**35.** ∫₀^(π/2) sin³x dx = 2/3

sin³x = (3 sin x − sin 3x)/4. Value = (1/4)[−3 cos x + (cos 3x)/3]₀^(π/2) = (1/4)[(0 + 0) − (−3 + 1/3)] = (1/4)(8/3) = **2/3**. Hence proved.

**36.** ∫₀^(π/4) 2 tan³x dx = 1 − log 2

tan³x = tan x (sec²x − 1) = tan x sec²x − tan x. So 2∫₀^(π/4) tan³x dx = 2[tan²x/2 − log |sec x|]₀^(π/4) = 2[1/2 − log √2] = 1 − 2 × (1/2) log 2 = **1 − log 2**. Hence proved.

**37.** ∫₀¹ sin⁻¹x dx = π/2 − 1

∫ sin⁻¹x dx = x sin⁻¹x − ∫ x/√(1 − x²) dx = x sin⁻¹x + √(1 − x²). Value = [x sin⁻¹x + √(1 − x²)]₀¹ = (π/2 + 0) − (0 + 1) = **π/2 − 1**. Hence proved.

Choose the correct answer in Questions 38–40.

**38.** ∫ dx/(eˣ + e⁻ˣ) is equal to
(A) tan⁻¹(eˣ) + C (B) tan⁻¹(e⁻ˣ) + C (C) log (eˣ − e⁻ˣ) + C (D) log (eˣ + e⁻ˣ) + C

1/(eˣ + e⁻ˣ) = eˣ/(e^(2x) + 1). Put eˣ = t, eˣ dx = dt: ∫ dt/(1 + t²) = tan⁻¹(eˣ) + C. **Answer: (A).**

**39.** ∫ cos 2x/(sin x + cos x)² dx is equal to
(A) −1/(sin x + cos x) + C (B) log |sin x + cos x| + C (C) log |sin x − cos x| + C (D) 1/(sin x + cos x)²

cos 2x/(sin x + cos x)² = (cos x − sin x)(cos x + sin x)/(cos x + sin x)² = (cos x − sin x)/(cos x + sin x). Put sin x + cos x = t: ∫ dt/t = log |sin x + cos x| + C. **Answer: (B).**

**40.** If f(a + b − x) = f(x), then ∫ₐᵇ x f(x) dx is equal to
(A) ((a + b)/2) ∫ₐᵇ f(b − x) dx (B) ((a + b)/2) ∫ₐᵇ f(b + x) dx (C) ((b − a)/2) ∫ₐᵇ f(x) dx (D) ((a + b)/2) ∫ₐᵇ f(x) dx

Let I = ∫ₐᵇ x f(x) dx. By P3, I = ∫ₐᵇ (a + b − x) f(a + b − x) dx = ∫ₐᵇ (a + b − x) f(x) dx = (a + b)∫ₐᵇ f(x) dx − I.
So 2I = (a + b)∫ₐᵇ f(x) dx, that is I = ((a + b)/2) ∫ₐᵇ f(x) dx. **Answer: (D).**

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** Find ∫ (3x + 1)/((x − 1)²(x + 3)) dx.

::: solve
Step: The denominator has a repeated linear factor, so write (3x + 1)/((x − 1)²(x + 3)) = A/(x − 1) + B/(x − 1)² + C/(x + 3).
Step: Clear denominators: 3x + 1 = A(x − 1)(x + 3) + B(x + 3) + C(x − 1)². Put x = 1: 4 = 4B, so B = 1.
Step: Put x = −3: −8 = 16C, so C = −1/2. Compare x² coefficients: A + C = 0, so A = 1/2.
Step: Integrate term by term: (1/2) log |x − 1| − 1/(x − 1) − (1/2) log |x + 3| + C.
Answer: Because (x − 1) is repeated, the partial fractions are A/(x − 1) + B/(x − 1)² + C/(x + 3). Clearing denominators, 3x + 1 = A(x − 1)(x + 3) + B(x + 3) + C(x − 1)². Putting x = 1 gives B = 1, putting x = −3 gives C = −1/2, and comparing the x² terms gives A = 1/2. Since ∫ dx/(x − 1)² = −1/(x − 1), integrating each fraction gives (1/2) log |(x − 1)/(x + 3)| − 1/(x − 1) + C.
:::

**Q2.** Using a property of definite integrals, evaluate ∫₀^π x sin x cos²x dx.

::: solve
Step: Let I be the integral. By P4, since sin (π − x) = sin x and cos²(π − x) = cos²x, I = ∫₀^π (π − x) sin x cos²x dx.
Step: Add the two forms of I: 2I = π∫₀^π sin x cos²x dx.
Step: Put cos x = t, −sin x dx = dt; the limits 0, π become 1, −1. So ∫₀^π sin x cos²x dx = ∫₋₁¹ t² dt = 2/3.
Step: So 2I = 2π/3 and I = π/3.
Answer: Let I = ∫₀^π x sin x cos²x dx. By the property ∫₀ᵃ f(x) dx = ∫₀ᵃ f(a − x) dx with a = π, and because sin (π − x) = sin x and cos²(π − x) = cos²x, we get I = ∫₀^π (π − x) sin x cos²x dx. Adding this to the original form removes x from the integrand: 2I = π∫₀^π sin x cos²x dx. Substituting cos x = t changes the limits from 0 and π to 1 and −1, and the integral becomes ∫₋₁¹ t² dt = 2/3. Hence 2I = 2π/3, so I = π/3.
:::

### Long answer question (5 marks)

**Q3.** Evaluate ∫₀^π x sin x/(1 + sin x) dx.

::: solve
Step: Let I be the integral. By P4, with sin (π − x) = sin x, I = ∫₀^π (π − x) sin x/(1 + sin x) dx.
Step: Adding the two forms: 2I = π∫₀^π sin x/(1 + sin x) dx = π∫₀^π [1 − 1/(1 + sin x)] dx.
Step: 1/(1 + sin x) = (1 − sin x)/cos²x = sec²x − sec x tan x, with anti-derivative tan x − sec x = −cos x/(1 + sin x), which is continuous on [0, π].
Step: ∫₀^π dx/(1 + sin x) = [−cos x/(1 + sin x)]₀^π = 1 − (−1) = 2.
Step: So 2I = π(π − 2) and I = π(π − 2)/2 = π²/2 − π.
Answer: Let I = ∫₀^π x sin x/(1 + sin x) dx. The factor x makes a direct anti-derivative awkward, so we use the property ∫₀ᵃ f(x) dx = ∫₀ᵃ f(a − x) dx with a = π. Since sin (π − x) = sin x, the integral becomes I = ∫₀^π (π − x) sin x/(1 + sin x) dx. Adding the original and the new form, the x-terms cancel and we get 2I = π∫₀^π sin x/(1 + sin x) dx.
Answer: To evaluate the remaining integral, write sin x/(1 + sin x) = 1 − 1/(1 + sin x). The first part gives ∫₀^π 1 dx = π. For the second, multiply the top and bottom of 1/(1 + sin x) by 1 − sin x to get (1 − sin x)/cos²x = sec²x − sec x tan x. Its anti-derivative is tan x − sec x, which simplifies to −cos x/(1 + sin x). This form is continuous on the whole of [0, π] (there is no trouble at x = π/2), so we may use the second fundamental theorem: [−cos x/(1 + sin x)]₀^π = (−(−1)/1) − (−1/1) = 1 + 1 = 2.
Answer: Therefore ∫₀^π sin x/(1 + sin x) dx = π − 2, and 2I = π(π − 2). Hence I = π(π − 2)/2 = π²/2 − π, which is about 1.79. As a check, the integrand is never negative on [0, π] and is at most π/2, so a value between 0 and π × π/2 ≈ 4.93 is reasonable. The key idea is that P4 replaces x by π − x, and adding the two forms removes the troublesome factor x.
:::

## Practice questions

1. (1 mark) Find ∫ (2x + 3)/(x² + 3x + 1) dx.
2. (1 mark) Evaluate ∫₋π^π sin³x cos²x dx.
3. (2 marks) Find ∫ dx/(x² + 4x + 8).
4. (2 marks) Find ∫ x e^(2x) dx.
5. (3 marks) Find ∫ x²/((x − 1)(x − 2)) dx.
6. (3 marks) Find ∫ √(x² − 6x + 13) dx.
7. (3 marks) Evaluate ∫₀³ |x² − 3x + 2| dx.
8. (5 marks) Find ∫ (x + 2)/√(x² + 5x + 6) dx.
9. (5 marks) Evaluate ∫₀^(π/2) log (tan x + cot x) dx.
10. (Case-based, 4 marks) Water flows into a tank at the rate r(t) = 3t² + 2t litres per minute, where t is the time in minutes after a tap is opened. The tank already holds 5 litres at t = 0.
(a) How much water flows in during the first 2 minutes? (1)
(b) How much flows in between t = 2 and t = 4? (1)
(c) Find the volume V(t) in the tank at time t, and the time at which it holds 17 litres. (2)

### Answers

1. The numerator is the derivative of the denominator, so the integral is **log |x² + 3x + 1| + C**.
2. sin³x cos²x is odd (sin³(−x) = −sin³x), and the limits are symmetric, so by P7 the value is **0**.
3. x² + 4x + 8 = (x + 2)² + 2², so the integral is **(1/2) tan⁻¹((x + 2)/2) + C**.
4. By parts with x first: x e^(2x)/2 − ∫ e^(2x)/2 dx = **(x/2 − 1/4) e^(2x) + C**.
5. Divide first: x² = (x − 1)(x − 2) + (3x − 2), so the integrand = 1 + (3x − 2)/((x − 1)(x − 2)) = 1 − 1/(x − 1) + 4/(x − 2). Integral = **x − log |x − 1| + 4 log |x − 2| + C**.
6. x² − 6x + 13 = (x − 3)² + 2². Using ∫ √(y² + a²) dy: **((x − 3)/2)√(x² − 6x + 13) + 2 log |x − 3 + √(x² − 6x + 13)| + C**.
7. x² − 3x + 2 = (x − 1)(x − 2) is ≥ 0 on [0, 1] and [2, 3] and ≤ 0 on [1, 2]. The three pieces give 5/6, 1/6 and 5/6. **Value = 11/6.**
8. x + 2 = (1/2)(2x + 5) − 1/2. The first part gives √(x² + 5x + 6); for the second, x² + 5x + 6 = (x + 5/2)² − (1/2)². Integral = **√(x² + 5x + 6) − (1/2) log |x + 5/2 + √(x² + 5x + 6)| + C**.
9. tan x + cot x = 1/(sin x cos x), so the integrand = −log sin x − log cos x. Each of ∫₀^(π/2) log sin x dx and ∫₀^(π/2) log cos x dx equals −(π/2) log 2 (Example 34 and P4). **Value = π log 2.**
10. (a) ∫₀² (3t² + 2t) dt = [t³ + t²]₀² = **12 litres**. (b) [t³ + t²]₂⁴ = 80 − 12 = **68 litres**. (c) V(t) = ∫ (3t² + 2t) dt = t³ + t² + C with V(0) = 5, so **V(t) = t³ + t² + 5**. V(t) = 17 gives t³ + t² − 12 = 0, that is (t − 2)(t² + 3t + 6) = 0; the quadratic has no real roots, so **t = 2 minutes**.
