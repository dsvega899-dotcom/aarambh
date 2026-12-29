---
title: Continuity and Differentiability
chapter: 5
summary: Continuity of a function at a point and on its domain, left and right limits, the algebra of continuous functions and continuity of composite functions, differentiability and the fact that a differentiable function is continuous, the chain rule, derivatives of implicit functions and of sin⁻¹x, cos⁻¹x and tan⁻¹x, exponential and logarithmic functions and their derivatives, logarithmic differentiation, derivatives of functions in parametric form, and second order derivatives. NCERT Class 12 Mathematics, Chapter 5, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Mathematics Part I, Class 12, Chapter 5, current rationalised book), in book order:

- ✅ 5.1 Introduction · what the chapter adds to Class XI differentiation
- ✅ 5.2 Continuity · the step function with a jump (Fig 5.1) and the function whose value at 0 is "wrong" · left hand and right hand limits · Definition 1 (continuity at a point) · points of discontinuity · Definition 2 (continuous function) · continuity on a closed interval · Examples 1–15 (including 1/x with Tables 5.1–5.2, piecewise functions, every polynomial, the greatest integer function)
- ✅ 5.2.1 Algebra of continuous functions · Theorem 1 (sum, difference, product, quotient) with proof of the sum part · Remarks (λf, 1/f) · Examples 16–18 (rational functions, sin x, tan x) · Theorem 2 (composite functions) · Examples 19–20
- ✅ 5.3 Differentiability · derivative at a point, Table 5.3 of standard derivatives, algebra of derivatives · left hand and right hand derivatives · differentiability on [a, b] and (a, b) · Theorem 3 (differentiable ⇒ continuous) with proof · Corollary 1 · |x| is continuous but not differentiable at 0
- ✅ 5.3.1 Derivatives of composite functions · (2x + 1)³ two ways · Theorem 4 (chain rule) · chain rule for three functions · Example 21
- ✅ 5.3.2 Derivatives of implicit functions · explicit and implicit relations · Examples 22–23
- ✅ 5.3.3 Derivatives of inverse trigonometric functions · Example 24 (sin⁻¹x) · table for sin⁻¹x, cos⁻¹x, tan⁻¹x
- ✅ 5.4 Exponential and Logarithmic Functions · graphs of x, x², x³, x⁴ and 10ˣ · Definition 3 (exponential function) and its properties · the number e · Definition 4 (logarithm) · natural and common logarithms · properties of the log function · laws of logarithms · Example 25 · Theorem 5 (derivatives of eˣ and log x) · Example 26
- ✅ 5.5 Logarithmic Differentiation · the method for [u(x)]^v(x) · Remark (positivity) · Examples 27–30
- ✅ 5.6 Derivatives of Functions in Parametric Forms · dy/dx = (dy/dt)/(dx/dt) · Examples 31–34
- ✅ 5.7 Second Order Derivative · notations d²y/dx², f″(x), D²y, y″, y₂ · Examples 35–38
- ✅ Miscellaneous Examples 39–43
- ✅ Summary
- ✅ All NCERT exercise questions solved (Exercise 5.1, 5.2, 5.3, 5.4, 5.5, 5.6, 5.7, Miscellaneous Exercise on Chapter 5)

> **CBSE 2026-27:** This chapter is part of **Unit III Calculus** (35 marks for the whole unit, which also contains Application of Derivatives, Integrals, Application of Integrals and Differential Equations). The syllabus covers: **continuity and differentiability**, the **chain rule**, derivatives of **inverse trigonometric functions** like sin⁻¹x, cos⁻¹x and tan⁻¹x, derivatives of **implicit functions**, the concept of **exponential and logarithmic functions**, their derivatives, **logarithmic differentiation**, derivatives of functions in **parametric form**, and **second order derivatives**. Section 5.8 (Rolle's theorem and the Mean Value Theorem) with Exercise 5.8 was removed from the book in the 2023 rationalisation and is not examined; three worked examples (the chain-rule examples on tan(2x + 3) and sin(cos x²), and the derivative of tan⁻¹x), part of one miscellaneous example and one Miscellaneous Exercise question (on mathematical induction) were also removed, and the remaining examples and questions were renumbered. These notes follow the new numbering.

## 5.1 Introduction

In Class XI you learnt to differentiate polynomials and trigonometric functions, and you used the rules for sums, products and quotients. This chapter builds on that in three ways.

- It makes precise two ideas about a function: **continuity** (the graph has no break) and **differentiability** (the graph has a well-defined tangent, with no sharp corner). It also shows how the two are linked.
- It extends the list of functions we can differentiate: **inverse trigonometric functions**, **implicit functions**, **exponential and logarithmic functions**, and functions given through a **parameter**.
- It introduces powerful techniques: the **chain rule**, **logarithmic differentiation** and **second order derivatives**.

## 5.2 Continuity

**An informal picture.** Roughly speaking, a function is continuous if you can draw its graph **without lifting the pen** from the paper. Two functions show what can go wrong.

**First function.** Let f(x) = 1 if x ≤ 0 and f(x) = 2 if x > 0. It is defined at every real number. Near any point other than 0, the values of f stay close to each other. But at x = 0:

- as x comes towards 0 **from the left** (x < 0), f(x) stays equal to 1, so the **left hand limit** of f at 0 is 1;
- as x comes towards 0 **from the right** (x > 0), f(x) stays equal to 2, so the **right hand limit** of f at 0 is 2.

The two one-sided limits are different, so the graph **jumps** at 0 (Fig 5.1 in the book; left panel below). You must lift the pen to draw it.

**Second function.** Let g(x) = 1 if x ≠ 0 and g(x) = 2 if x = 0. Now the left hand limit and the right hand limit at 0 are both 1. But the **value** g(0) = 2 does not match them. Again the graph is broken at 0 (right panel).

![Left: the step function equal to 1 for x ≤ 0 and 2 for x > 0 jumps at 0. Right: a function equal to 1 everywhere except at 0, where its value is 2, so its limit at 0 does not match its value](diagrams/c12-maths/ch05-jump-and-point-discontinuity.svg)

So for the graph to be unbroken at x = c we need three things to agree: the left hand limit, the right hand limit and the value of the function at c. This leads to the formal definition.

**Definition 1 (continuity at a point).** Let f be a real function on a subset of the real numbers, and let c be a point in the domain of f. Then f is **continuous at c** if

**lim (x→c) f(x) = f(c)**

In detail, this asks that:

1. f is defined at c,
2. the limit of f(x) as x → c exists, that is, the left hand limit lim (x→c⁻) f(x) and the right hand limit lim (x→c⁺) f(x) both exist and are equal, and
3. this common limit equals f(c).

If the left hand limit, the right hand limit and the value f(c) are all equal, f is continuous at c. If f is **not** continuous at c, we say f is **discontinuous** at c, and c is a **point of discontinuity** of f.

**Definition 2 (continuous function).** A real function f is said to be **continuous** if it is continuous **at every point in its domain**.

**On a closed interval.** Suppose f is defined on [a, b]. Then f is continuous on [a, b] if:

- f is continuous at every point of the open interval (a, b),
- at the left end point a, f is **right continuous**: lim (x→a⁺) f(x) = f(a), and
- at the right end point b, f is **left continuous**: lim (x→b⁻) f(x) = f(b).

At an end point only one side of the limit makes sense, because the function is not defined on the other side.

> **Remark:** Continuity is asked only at points **of the domain**. If a function is not defined at c, the question "is f continuous at c?" does not arise. For example, 1/x is not defined at 0, so 0 is simply not a point where we test continuity.

**Example 1.** Check whether f(x) = 2x + 3 is continuous at x = 1.

*Solution.* f is defined at 1 and f(1) = 2 + 3 = 5. Also lim (x→1) (2x + 3) = 2(1) + 3 = 5. Since lim (x→1) f(x) = f(1), **f is continuous at x = 1**.

**Example 2.** Is f(x) = x² continuous at x = 0?

*Solution.* f(0) = 0 and lim (x→0) x² = 0. They are equal, so **f is continuous at x = 0**.

**Example 3.** Discuss the continuity of f(x) = |x| at x = 0.

*Solution.* Recall |x| = −x for x < 0 and |x| = x for x ≥ 0. So f(0) = 0.

- Left hand limit: lim (x→0⁻) (−x) = 0.
- Right hand limit: lim (x→0⁺) x = 0.

Both one-sided limits and f(0) equal 0, so **f is continuous at x = 0**.

**Example 4.** Show that f(x) = x³ + 3 for x ≠ 0, with f(0) = 1, is not continuous at x = 0.

*Solution.* f(0) = 1 is given. For x close to (but not equal to) 0, f(x) = x³ + 3, so lim (x→0) f(x) = 0 + 3 = 3. Since 3 ≠ 1 = f(0), the limit does not equal the value. **f is not continuous at x = 0**; 0 is its only point of discontinuity (at every c ≠ 0, f agrees with the polynomial x³ + 3 near c).

**Example 5.** Find the points where the constant function f(x) = k is continuous.

*Solution.* f is defined for every real number. At any real c, f(c) = k and lim (x→c) k = k. So the limit equals the value at every c, and **f is continuous at every real number**.

**Example 6.** Prove that the identity function f(x) = x is continuous.

*Solution.* At any real c, f(c) = c and lim (x→c) x = c. So f is continuous at every point of its domain ℝ; **the identity function is continuous**.

**Example 7.** Is f(x) = |x| a continuous function?

*Solution.* Write f(x) = −x for x < 0 and f(x) = x for x ≥ 0. The domain is ℝ. Take any point c.

- **c < 0:** for x near c, x < 0 too, so lim (x→c) f(x) = lim (−x) = −c = f(c). Continuous at c.
- **c > 0:** for x near c, f(x) = x, so lim (x→c) f(x) = c = f(c). Continuous at c.
- **c = 0:** shown in Example 3: continuous at 0.

So f is continuous at every point: **|x| is a continuous function**.

**Example 8.** Discuss the continuity of f(x) = x³ + x² − 1.

*Solution.* f is defined for all real x. At any real c, lim (x→c) (x³ + x² − 1) = c³ + c² − 1 = f(c). So **f is continuous at every real number**, that is, f is a continuous function.

**Example 9.** Discuss the continuity of f(x) = 1/x, x ≠ 0.

*Solution.* The domain is all non-zero reals. For any c ≠ 0, lim (x→c) 1/x = 1/c = f(c). So **f is continuous at every point of its domain**, and hence f is a continuous function.

This example deserves a closer look, because the graph of 1/x does break at 0. As x gets close to 0, 1/x becomes very large in size:

| x (from the right) | 1 | 0.3 | 0.2 | 0.1 | 0.01 | 0.001 | 10⁻ⁿ |
|---|---|---|---|---|---|---|---|
| f(x) = 1/x | 1 | 3.333… | 5 | 10 | 100 | 1000 | 10ⁿ |

| x (from the left) | −1 | −0.3 | −0.2 | −0.1 | −0.01 | −0.001 | −10⁻ⁿ |
|---|---|---|---|---|---|---|---|
| f(x) = 1/x | −1 | −3.333… | −5 | −10 | −100 | −1000 | −10ⁿ |

So 1/x grows without bound as x → 0⁺ and decreases without bound as x → 0⁻. Neither one-sided limit exists as a real number. But that does not make f discontinuous, because 0 is not in the domain of f. The break in the graph is at a point where the function is not even defined.

![Graph of y = 1/x in two branches; the break is at x = 0, which is not in the domain, so the function is continuous at every point of its domain](diagrams/c12-maths/ch05-reciprocal-function.svg)

**Example 10.** Discuss the continuity of f defined by f(x) = x + 2 if x ≤ 1 and f(x) = x − 2 if x > 1.

*Solution.* The domain is ℝ. Look at three kinds of points.

- **c < 1:** near c, f(x) = x + 2, a polynomial, so lim (x→c) f(x) = c + 2 = f(c). Continuous.
- **c > 1:** near c, f(x) = x − 2, so lim (x→c) f(x) = c − 2 = f(c). Continuous.
- **c = 1:** LHL = lim (x→1⁻) (x + 2) = 3; RHL = lim (x→1⁺) (x − 2) = −1. They are unequal, so the limit at 1 does not exist.

**f is discontinuous only at x = 1** (the graph jumps from height 3 down to −1 there; Fig 5.4 in the book).

**Example 11.** Find all points of discontinuity of f(x) = x + 2 if x < 1, f(x) = 0 if x = 1, f(x) = x − 2 if x > 1.

*Solution.* As in Example 10, f is continuous at every c < 1 (f = x + 2 there) and at every c > 1 (f = x − 2 there). At x = 1: LHL = 1 + 2 = 3, RHL = 1 − 2 = −1, and f(1) = 0. The one-sided limits are unequal, so **x = 1 is the only point of discontinuity**.

**Example 12.** Discuss the continuity of f(x) = x + 2 if x < 0 and f(x) = −x + 2 if x > 0.

*Solution.* f is **not defined at 0**, so its domain is ℝ − {0}. For c < 0, f(x) = x + 2 near c and lim f(x) = c + 2 = f(c); for c > 0, f(x) = −x + 2 near c and lim f(x) = −c + 2 = f(c). So f is continuous at every point of its domain: **f is a continuous function**. (Its graph has a gap at x = 0, but 0 is not in the domain.)

**Example 13.** Discuss the continuity of f(x) = x if x ≥ 0 and f(x) = x² if x < 0.

*Solution.* For c < 0, f(x) = x² near c, which is continuous; for c > 0, f(x) = x near c, which is continuous. At x = 0: f(0) = 0, LHL = lim (x→0⁻) x² = 0, RHL = lim (x→0⁺) x = 0. All three agree. **f is continuous at every real number.**

**Example 14.** Show that every polynomial function is continuous.

*Solution.* A polynomial function has the form p(x) = a₀ + a₁x + a₂x² + … + aₙxⁿ, where the aᵢ are real numbers and aₙ ≠ 0; it is defined for every real x. For any real c, by the rules of limits,

lim (x→c) p(x) = a₀ + a₁c + a₂c² + … + aₙcⁿ = p(c)

So p is continuous at every real c: **every polynomial function is continuous**.

**Example 15.** Find all points of discontinuity of the greatest integer function f(x) = [x], where [x] is the greatest integer less than or equal to x.

*Solution.* First recall the values: [2.7] = 2, [3] = 3, [−0.5] = −1, [−2] = −2.

- **c not an integer.** Choose an integer n with n < c < n + 1. For all x close enough to c we still have n < x < n + 1, so f(x) = n. Then lim (x→c) f(x) = n = f(c). Continuous at c.
- **c an integer.** Just to the left of c (c − 1 ≤ x < c), [x] = c − 1, so LHL = c − 1. Just to the right (c ≤ x < c + 1), [x] = c, so RHL = c. The one-sided limits differ.

**[x] is discontinuous at every integer and continuous at every other real number.**

![Graph of y = [x] as a staircase: a horizontal step from each integer n up to n + 1 with a filled dot at the left end and an open dot at the right end, so it jumps by 1 at each integer](diagrams/c12-maths/ch05-greatest-integer-step.svg)

### 5.2.1 Algebra of continuous functions

Just as limits can be added, subtracted, multiplied and divided, so can continuous functions.

**Theorem 1.** Suppose f and g are two real functions continuous at a real number c. Then

1. **f + g** is continuous at c,
2. **f − g** is continuous at c,
3. **f · g** is continuous at c,
4. **f/g** is continuous at c, provided **g(c) ≠ 0**.

*Proof of (1).* f + g is defined at c, since both f and g are. Using the sum rule for limits and the continuity of f and g at c:

lim (x→c) (f + g)(x) = lim (x→c) [f(x) + g(x)] = lim (x→c) f(x) + lim (x→c) g(x) = f(c) + g(c) = (f + g)(c)

So f + g is continuous at c. Parts (2), (3) and (4) are proved in exactly the same way, using the difference, product and quotient rules for limits (for (4) the condition g(c) ≠ 0 is needed so that the quotient rule applies and f/g is defined at c).

**Remarks.**

1. Take f(x) = λ, a constant function (continuous everywhere). Then by (3), **λ · g** is continuous wherever g is. In particular, with λ = −1, **−g** is continuous wherever g is.
2. Take f(x) = λ in (4). Then **λ/g** is continuous wherever g is continuous and g(x) ≠ 0. In particular **1/g** is continuous at every such point.

**Example 16.** Prove that every rational function is continuous.

*Solution.* A rational function has the form f(x) = p(x)/q(x), where p and q are polynomial functions and q(x) ≠ 0. Its domain is all real x except the zeros of q. Polynomials are continuous (Example 14), so by part (4) of Theorem 1, p/q is continuous at every x with q(x) ≠ 0, that is, at every point of its domain. **Every rational function is continuous.**

**Example 17.** Discuss the continuity of the sine function.

*Solution.* f(x) = sin x is defined for all real x. Take any real c and put x = c + h, so that x → c exactly when h → 0. Then

lim (x→c) sin x = lim (h→0) sin(c + h) = lim (h→0) [sin c cos h + cos c sin h]

= sin c × lim (h→0) cos h + cos c × lim (h→0) sin h = sin c × 1 + cos c × 0 = sin c = f(c)

So **sin x is continuous at every real number**: it is a continuous function.

> **Note:** In the same way one shows that **cos x** is continuous everywhere (do it in Exercise 5.1, Q22).

**Example 18.** Prove that f(x) = tan x is a continuous function.

*Solution.* tan x = sin x/cos x is defined for all real x with cos x ≠ 0, that is, for x ≠ (2n + 1)π/2, n ∈ ℤ. Both sin x and cos x are continuous (Example 17 and the note). By Theorem 1(4), their quotient is continuous wherever cos x ≠ 0, that is, at every point of the domain of tan. **tan x is a continuous function.**

**Composite functions.** For composites, continuity also carries over.

**Theorem 2.** Suppose f and g are real valued functions such that f ∘ g is defined at c. If **g is continuous at c** and **f is continuous at g(c)**, then **f ∘ g is continuous at c**.

(The book states this without proof.) In words: a continuous function of a continuous function is continuous.

**Example 19.** Show that f(x) = sin(x²) is a continuous function.

*Solution.* Write f = h ∘ g, where g(x) = x² and h(x) = sin x; then (h ∘ g)(x) = h(x²) = sin(x²). Both g (a polynomial) and h (Example 17) are continuous everywhere. So for every real c, g is continuous at c and h is continuous at g(c). By Theorem 2, **f = h ∘ g is continuous** at every real c.

**Example 20.** Show that f(x) = |1 − x + |x|| is continuous, where x is any real number.

*Solution.* Let g(x) = 1 − x + |x| and h(x) = |x|. Then (h ∘ g)(x) = h(1 − x + |x|) = |1 − x + |x|| = f(x).

- 1 − x is a polynomial and |x| is continuous (Example 7), so g, their sum, is continuous everywhere (Theorem 1).
- h(x) = |x| is continuous everywhere.

By Theorem 2, **f = h ∘ g is continuous** at every real number.

## 5.3 Differentiability

**Recall from Class XI.** The **derivative** of a real function f at a point c of its domain is

**f′(c) = lim (h→0) [f(c + h) − f(c)]/h**

provided this limit exists. The derivative of f at a general point x is f′(x) = lim (h→0) [f(x + h) − f(x)]/h, wherever the limit exists. It is also written d/dx (f(x)), or dy/dx when y = f(x). Finding the derivative is called **differentiation**.

**Table 5.3: standard derivatives (from Class XI)**

| f(x) | xⁿ | sin x | cos x | tan x |
|---|---|---|---|---|
| f′(x) | nxⁿ⁻¹ | cos x | −sin x | sec²x |

**Algebra of derivatives.** For differentiable functions u and v:

- **Sum and difference:** (u ± v)′ = u′ ± v′
- **Product (Leibnitz) rule:** (uv)′ = u′v + uv′
- **Quotient rule:** (u/v)′ = (u′v − uv′)/v², wherever v ≠ 0

**Left and right derivatives.** The limit in the definition of f′(c) can be approached from two sides:

- **left hand derivative**: Lf′(c) = lim (h→0⁻) [f(c + h) − f(c)]/h,
- **right hand derivative**: Rf′(c) = lim (h→0⁺) [f(c + h) − f(c)]/h.

f is **differentiable at c** exactly when both of these exist (as finite numbers) and are equal; their common value is f′(c). If they are unequal, or either fails to exist, f is not differentiable at c.

**Differentiability on intervals.**

- f is differentiable in the open interval (a, b) if it is differentiable at every point of (a, b).
- f is differentiable in the closed interval [a, b] if it is differentiable at every point of (a, b), has a **right hand derivative at a** and a **left hand derivative at b**. (At the end points only one side is available.)
- f is called a **differentiable function** if it is differentiable at every point of its domain.

**Theorem 3.** If a function f is differentiable at a point c, then it is also continuous at that point.

*Proof.* Since f is differentiable at c, f′(c) = lim (x→c) [f(x) − f(c)]/(x − c) exists. For x ≠ c we can write

f(x) − f(c) = {[f(x) − f(c)]/(x − c)} × (x − c)

Taking the limit as x → c,

lim (x→c) [f(x) − f(c)] = lim (x→c) {[f(x) − f(c)]/(x − c)} × lim (x→c) (x − c) = f′(c) × 0 = 0

So lim (x→c) f(x) = f(c), which means f is continuous at c. ∎

**Corollary 1.** Every differentiable function is continuous.

**The converse is false.** A function can be continuous at a point without being differentiable there. The standard example is f(x) = |x| at x = 0. It is continuous at 0 (Example 3), but

- Lf′(0) = lim (h→0⁻) (|h| − 0)/h = lim (h→0⁻) (−h)/h = **−1**,
- Rf′(0) = lim (h→0⁺) (|h| − 0)/h = lim (h→0⁺) h/h = **+1**.

The one-sided derivatives are unequal, so |x| is **not differentiable at 0**. Geometrically, the graph has a sharp corner at the origin, so no single tangent line fits there.

![Graph of y = |x|: two straight arms of slope −1 and +1 meeting at a sharp corner at the origin, so the function is continuous at 0 but not differentiable there](diagrams/c12-maths/ch05-modulus-corner.svg)

So: **differentiable ⇒ continuous**, but **continuous ⇏ differentiable**. Equivalently, if f is **not continuous** at c, it **cannot be differentiable** at c.

### 5.3.1 Derivatives of composite functions

**A motivating example.** Let f(x) = (2x + 1)³.

*Method 1 (expand).* (2x + 1)³ = 8x³ + 12x² + 6x + 1, so f′(x) = 24x² + 24x + 6 = 6(4x² + 4x + 1) = **6(2x + 1)²**.

*Method 2 (see it as a composite).* Put t = u(x) = 2x + 1 and v(t) = t³. Then f(x) = v(u(x)), that is, f = v ∘ u. Now

dv/dt = 3t² = 3(2x + 1)² and dt/dx = 2, and their product is 3(2x + 1)² × 2 = **6(2x + 1)²**,

which is exactly f′(x). So df/dx = (dv/dt) × (dt/dx). Method 1 would be hopeless for (2x + 1)¹⁰⁰; Method 2 is just as quick. This is the **chain rule**.

**Theorem 4 (Chain Rule).** Let f be a real valued function which is a composite of two functions u and v, that is, f = v ∘ u. Suppose t = u(x), and both dt/dx and dv/dt exist. Then

**df/dx = (dv/dt) · (dt/dx)**

(The proof is not part of the book.)

**Three functions.** If f = (w ∘ u) ∘ v, with t = v(x) and s = u(t), so that f = w(s), and all the derivatives below exist, then

**df/dx = (dw/ds) · (ds/dt) · (dt/dx)**

and the same idea extends to a chain of any length: differentiate the outermost function, then multiply by the derivative of the next one inside, and so on, down to the innermost.

**Example 21.** Find the derivative of f(x) = sin(x²).

*Solution.* f is a composite: f = v ∘ u with t = u(x) = x² and v(t) = sin t. Both are differentiable. By the chain rule,

df/dx = (dv/dt)(dt/dx) = cos t × 2x = **2x cos(x²)**.

*Shortcut (the way you will usually write it).* Treat x² as one block: d/dx [sin(x²)] = cos(x²) × d/dx (x²) = 2x cos(x²).

### 5.3.2 Derivatives of implicit functions

So far y was given **explicitly** in terms of x, in the form y = f(x). Compare two relations:

- x − y − π = 0. Here we can easily solve for y: y = x − π. We say y is given **explicitly** as a function of x.
- x + sin xy − y = 0. Here it is not easy to make y the subject. Still, for each x there is a y satisfying the relation, so the relation defines y as a function of x **implicitly**.

To find dy/dx for an implicit relation we do **not** need to solve for y. We differentiate **both sides with respect to x**, remembering that y is a function of x, so the chain rule gives, for example, d/dx (y²) = 2y (dy/dx) and d/dx (sin y) = cos y (dy/dx). Then we collect the dy/dx terms and solve for dy/dx.

**Example 22.** Find dy/dx if x − y = π.

*Solution.* Differentiate both sides with respect to x: d/dx (x) − d/dx (y) = d/dx (π), that is, 1 − dy/dx = 0. So **dy/dx = 1**. (Explicitly y = x − π, which gives the same answer.)

**Example 23.** Find dy/dx if y + sin y = cos x.

*Solution.* Differentiate both sides with respect to x, using the chain rule for sin y:

dy/dx + cos y · (dy/dx) = −sin x

(1 + cos y) dy/dx = −sin x

**dy/dx = −sin x/(1 + cos y)**, where 1 + cos y ≠ 0, that is, y ≠ (2n + 1)π.

### 5.3.3 Derivatives of inverse trigonometric functions

Recall from Chapter 2 that sin⁻¹x, cos⁻¹x, tan⁻¹x and the others are **continuous** functions on their domains (we use this without proof). We now find their derivatives, using implicit differentiation.

**Example 24.** Find the derivative of f(x) = sin⁻¹x, assuming it exists.

*Solution.* Let y = sin⁻¹x, where x ∈ [−1, 1] and y ∈ [−π/2, π/2]. Then x = sin y. Differentiate with respect to x:

1 = cos y · (dy/dx), so dy/dx = 1/cos y = 1/cos(sin⁻¹x).

This needs cos y ≠ 0, that is, y ≠ ±π/2, which means x ≠ ±1. For y ∈ (−π/2, π/2), cos y is **positive**, so cos y = √(1 − sin²y) = √(1 − x²). Hence

**d/dx (sin⁻¹x) = 1/√(1 − x²)**, for −1 < x < 1.

**The same method for cos⁻¹x and tan⁻¹x.**

- y = cos⁻¹x, y ∈ (0, π): x = cos y, so 1 = −sin y (dy/dx). Here sin y > 0, so sin y = √(1 − x²) and dy/dx = −1/√(1 − x²).
- y = tan⁻¹x, y ∈ (−π/2, π/2): x = tan y, so 1 = sec²y (dy/dx), and dy/dx = 1/sec²y = 1/(1 + tan²y) = 1/(1 + x²).

**Table: derivatives of inverse trigonometric functions**

| f(x) | sin⁻¹x | cos⁻¹x | tan⁻¹x |
|---|---|---|---|
| f′(x) | 1/√(1 − x²) | −1/√(1 − x²) | 1/(1 + x²) |
| Domain of f′ | (−1, 1) | (−1, 1) | ℝ |

> **Tip:** Many inverse trigonometric expressions become much simpler after a substitution such as x = tan θ, x = sin θ or x = cos θ, followed by a formula from Chapter 2. For example, for 0 < x < 1, cos⁻¹((1 − x²)/(1 + x²)) = 2 tan⁻¹x. Always check that the angle lands in the principal value range before you "cancel" an inverse function (see Exercise 5.3, Q9–15).

## 5.4 Exponential and Logarithmic Functions

**Why new functions?** Polynomial functions such as x, x², x³, x⁴ grow as x increases, and the higher the power, the faster the growth (for x > 1). The book compares their graphs with that of y = 10ˣ (Fig 5.9): **10ˣ overtakes and then grows much faster than every one of them**. Functions of this kind are called exponential functions. Their inverses are the logarithmic functions.

**Definition 3 (exponential function).** The **exponential function with positive base b > 1** is the function

**y = f(x) = bˣ**

The graph of y = 10ˣ is typical. Properties of an exponential function with base b > 1:

1. The **domain** is ℝ, the set of all real numbers.
2. The **range** is the set of all **positive** real numbers.
3. The point **(0, 1)** is always on the graph, since b⁰ = 1 for every b.
4. The function is **ever increasing**: as we move from left to right the graph rises.
5. For very large negative x, the value bˣ is very close to 0: the graph comes very close to the x-axis on the left but never meets it.

**Special bases.**

- With base 10, y = 10ˣ is called the **common exponential function**.
- The number **e = 1 + 1/1! + 1/2! + 1/3! + …** lies between 2 and 3 (e ≈ 2.718). The exponential function with base e, **y = eˣ**, is called the **natural exponential function**. It is the most important one in calculus.

**Logarithms.** Since bˣ is increasing and takes every positive value, for every positive real number a there is exactly one real x with bˣ = a. This x is the logarithm of a.

**Definition 4 (logarithm).** Let b > 1 be a real number. Then we say that the **logarithm of a to base b is x** if bˣ = a. We write

**log_b a = x if and only if bˣ = a**

- The logarithm to base **10** is the **common logarithm**.
- The logarithm to base **e** is the **natural logarithm**. In calculus, **log x always means the natural logarithm logₑ x** (some books write ln x).

Examples: log₂ 8 = 3 since 2³ = 8; log₁₀ 100 = 2 since 10² = 100; log₁₀ 0.1 = −1 since 10⁻¹ = 0.1.

**The logarithmic function.** For b > 1, the function log_b : ℝ⁺ → ℝ, given by x ↦ log_b x = y if bʸ = x, is the **logarithm function to base b**. The book shows the graphs for bases 2, e and 10 (Fig 5.10). Properties for any base b > 1:

1. The **domain** is the set of **positive** reals ℝ⁺; logarithms of zero or of negative numbers are not defined.
2. The **range** is the set of all real numbers.
3. The point **(1, 0)** is always on the graph, since log_b 1 = 0.
4. The function is **ever increasing**.
5. For x very close to 0, log x is a very large negative number: the graph comes very close to the y-axis but never meets it.
6. The graphs of **y = eˣ** and **y = log x** are **mirror images of each other in the line y = x** (Fig 5.11), because each function is the inverse of the other.

![Graphs of y = eˣ (through (0, 1)) and y = log x (through (1, 0)), which are mirror images of each other in the dashed line y = x](diagrams/c12-maths/ch05-exp-log-mirror.svg)

**Laws of logarithms.** Let b > 1 (and a > 1 for the base in rule 1) and let p, q, x, y be positive reals.

1. **Change of base:** log_a p = log_b p / log_b a.
   *Proof.* Let log_a p = α, log_b p = β and log_b a = γ. Then aᵅ = p, bᵝ = p and bᵞ = a. So p = aᵅ = (bᵞ)ᵅ = bᵞᵅ, and also p = bᵝ. Hence γα = β, that is, α = β/γ.
2. **Product rule:** log_b (pq) = log_b p + log_b q.
   *Proof.* Let log_b p = α and log_b q = β, so p = bᵅ and q = bᵝ. Then pq = bᵅ⁺ᵝ, so log_b (pq) = α + β.
3. **Power rule:** log_b pⁿ = n log_b p.
   *Proof.* Let log_b p = α, so p = bᵅ and pⁿ = bⁿᵅ. Hence log_b pⁿ = nα.
4. **Quotient rule:** log_b (x/y) = log_b x − log_b y.
   *Proof.* By rules 2 and 3, log_b (x/y) = log_b (x · y⁻¹) = log_b x + log_b y⁻¹ = log_b x − log_b y.

**Example 25.** Is it true that x = e^(log x) for all real x?

*Solution.* No. The domain of log is the set of positive reals, so e^(log x) is not even defined when x ≤ 0. For **x > 0** it is true: if log x = y, then by definition eʸ = x, that is, e^(log x) = x. **So x = e^(log x) holds for every positive real x, but not for all real x.**

**Theorem 5.** (1) The derivative of eˣ with respect to x is eˣ: **d/dx (eˣ) = eˣ**.
(2) The derivative of log x with respect to x is 1/x: **d/dx (log x) = 1/x**, for x > 0.

(The proofs are beyond the scope of the book and are omitted.)

**Useful consequence (using the chain rule):** d/dx (e^(g(x))) = e^(g(x)) · g′(x) and d/dx (log g(x)) = g′(x)/g(x), wherever g(x) > 0.

**Example 26.** Differentiate with respect to x: (i) e⁻ˣ (ii) sin(log x), x > 0 (iii) cos⁻¹(eˣ) (iv) e^(cos x).

*Solution.*

(i) Let y = e⁻ˣ. By the chain rule, dy/dx = e⁻ˣ × d/dx (−x) = **−e⁻ˣ**.

(ii) Let y = sin(log x). Then dy/dx = cos(log x) × d/dx (log x) = **cos(log x)/x**.

(iii) Let y = cos⁻¹(eˣ). Then dy/dx = −1/√(1 − (eˣ)²) × d/dx (eˣ) = **−eˣ/√(1 − e²ˣ)**. (This needs eˣ < 1, that is, x < 0.)

(iv) Let y = e^(cos x). Then dy/dx = e^(cos x) × (−sin x) = **−sin x · e^(cos x)**.

## 5.5 Logarithmic Differentiation

Some functions are awkward to differentiate directly:

- long products and quotients, such as √((x − 3)(x² + 4)/(3x² + 4x + 5));
- functions with a **variable in the exponent and the base**, such as xˣ, x^(sin x) or (log x)^(cos x). None of the rules d/dx(xⁿ) = nxⁿ⁻¹ (constant power) or d/dx(aˣ) = aˣ log a (constant base) applies to these.

The trick is to **take logarithms first**, which turns products into sums and powers into products, and then differentiate.

**The general case.** Let y = f(x) = [u(x)]^v(x). Taking logarithms (to base e):

log y = v(x) · log [u(x)]

Differentiate both sides with respect to x (chain rule on the left, product rule on the right):

(1/y) · dy/dx = v(x) · u′(x)/u(x) + v′(x) · log [u(x)]

So **dy/dx = y [ (v(x)/u(x)) · u′(x) + v′(x) · log u(x) ]**

> **Remark:** The method needs log y and log u(x) to make sense, so f(x) and u(x) must always be **positive**. (For a quotient like the one in Example 27, we work where every factor is positive.)

**Example 27.** Differentiate y = √[(x − 3)(x² + 4)/(3x² + 4x + 5)] with respect to x.

*Solution.* Take logarithms (for x > 3, every factor is positive):

log y = ½ [log(x − 3) + log(x² + 4) − log(3x² + 4x + 5)]

Differentiate with respect to x:

(1/y) dy/dx = ½ [1/(x − 3) + 2x/(x² + 4) − (6x + 4)/(3x² + 4x + 5)]

**dy/dx = ½ √[(x − 3)(x² + 4)/(3x² + 4x + 5)] · [1/(x − 3) + 2x/(x² + 4) − (6x + 4)/(3x² + 4x + 5)]**

**Example 28.** Differentiate aˣ with respect to x, where a is a positive constant.

*Solution.* Let y = aˣ. Then log y = x log a. Differentiating, (1/y) dy/dx = log a, so

**d/dx (aˣ) = aˣ log a**

*Alternative.* aˣ = e^(x log a), so d/dx (aˣ) = e^(x log a) × log a = aˣ log a. (For a = e this gives eˣ, as it should.)

**Example 29.** Differentiate x^(sin x), x > 0, with respect to x.

*Solution.* Let y = x^(sin x). Then log y = sin x · log x. Differentiating,

(1/y) dy/dx = cos x · log x + sin x · (1/x)

**dy/dx = x^(sin x) [sin x/x + cos x · log x]**

**Example 30.** Find dy/dx if yˣ + xʸ + xˣ = aᵇ.

*Solution.* Write u = yˣ, v = xʸ and w = xˣ. Then u + v + w = aᵇ (a constant), so

du/dx + dv/dx + dw/dx = 0 … (1)

- u = yˣ: log u = x log y, so (1/u) du/dx = log y + (x/y) dy/dx, giving du/dx = yˣ [log y + (x/y) dy/dx].
- v = xʸ: log v = y log x, so (1/v) dv/dx = (dy/dx) log x + y/x, giving dv/dx = xʸ [(y/x) + log x · dy/dx].
- w = xˣ: log w = x log x, so (1/w) dw/dx = log x + 1, giving dw/dx = xˣ (1 + log x).

Substitute in (1):

yˣ log y + x yˣ⁻¹ (dy/dx) + y xʸ⁻¹ + xʸ log x (dy/dx) + xˣ (1 + log x) = 0

(x yˣ⁻¹ + xʸ log x) dy/dx = −[yˣ log y + y xʸ⁻¹ + xˣ(1 + log x)]

**dy/dx = −[yˣ log y + y·xʸ⁻¹ + xˣ(1 + log x)] / [x·yˣ⁻¹ + xʸ log x]**

## 5.6 Derivatives of Functions in Parametric Forms

Sometimes x and y are both given in terms of a third variable t (or θ), called a **parameter**:

x = f(t), y = g(t)

Such a pair describes a relation between x and y in **parametric form**. Examples: x = a cos θ, y = a sin θ (a circle); x = at², y = 2at (a parabola).

To find dy/dx we do not need to eliminate the parameter. By the chain rule, dy/dt = (dy/dx)(dx/dt), so whenever dx/dt ≠ 0,

**dy/dx = (dy/dt)/(dx/dt) = g′(t)/f′(t)**, provided f′(t) ≠ 0.

**Example 31.** Find dy/dx if x = a cos θ, y = a sin θ.

*Solution.* dx/dθ = −a sin θ and dy/dθ = a cos θ. So dy/dx = (a cos θ)/(−a sin θ) = **−cot θ**.

**Example 32.** Find dy/dx if x = at², y = 2at.

*Solution.* dx/dt = 2at and dy/dt = 2a. So dy/dx = 2a/(2at) = **1/t**.

**Example 33.** Find dy/dx if x = a(θ + sin θ), y = a(1 − cos θ).

*Solution.* dx/dθ = a(1 + cos θ) and dy/dθ = a sin θ. So

dy/dx = a sin θ/[a(1 + cos θ)] = [2 sin(θ/2) cos(θ/2)]/[2 cos²(θ/2)] = **tan(θ/2)**.

> **Note:** The answer is in terms of the parameter only; we did not need x and y themselves. This is typical of the parametric method.

**Example 34.** Find dy/dx if x^(2/3) + y^(2/3) = a^(2/3).

*Solution.* A neat parametrisation is x = a cos³θ, y = a sin³θ. Check: x^(2/3) + y^(2/3) = a^(2/3)(cos²θ + sin²θ) = a^(2/3), so every such point lies on the curve.

dx/dθ = −3a cos²θ sin θ and dy/dθ = 3a sin²θ cos θ. So

dy/dx = (3a sin²θ cos θ)/(−3a cos²θ sin θ) = −sin θ/cos θ = −tan θ

Since y/x = tan³θ, tan θ = (y/x)^(1/3). Hence **dy/dx = −(y/x)^(1/3) = −∛(y/x)**.

(Implicit differentiation gives the same: (2/3)x^(−1/3) + (2/3)y^(−1/3) dy/dx = 0, so dy/dx = −y^(1/3)/x^(1/3). The parametric route is a good alternative when the implicit relation is messy.)

## 5.7 Second Order Derivative

If y = f(x), then dy/dx = f′(x) is again a function of x. If f′ is itself differentiable, we can differentiate it once more. The result is called the **second order derivative** of y with respect to x:

**d²y/dx² = d/dx (dy/dx)**

Other notations for the second derivative: **f″(x)**, **D²y**, **y″** and **y₂** (similarly y₁ or y′ for dy/dx). Third and higher order derivatives are defined in the same way, but we stop at the second order here.

> **Note:** d²y/dx² is not (dy/dx)². The first means "differentiate twice"; the second means "differentiate once and square".

**Example 35.** Find d²y/dx² if y = x³ + tan x.

*Solution.* dy/dx = 3x² + sec²x. Then d²y/dx² = 6x + 2 sec x · (sec x tan x) = **6x + 2 sec²x tan x**.

**Example 36.** If y = A sin x + B cos x, prove that d²y/dx² + y = 0.

*Solution.* dy/dx = A cos x − B sin x, and d²y/dx² = −A sin x − B cos x = −(A sin x + B cos x) = −y. Hence **d²y/dx² + y = 0**.

**Example 37.** If y = 3e²ˣ + 2e³ˣ, prove that d²y/dx² − 5 dy/dx + 6y = 0.

*Solution.* dy/dx = 6e²ˣ + 6e³ˣ = 6(e²ˣ + e³ˣ), and d²y/dx² = 12e²ˣ + 18e³ˣ. Then

d²y/dx² − 5 dy/dx + 6y = (12e²ˣ + 18e³ˣ) − (30e²ˣ + 30e³ˣ) + (18e²ˣ + 12e³ˣ) = 0 · e²ˣ + 0 · e³ˣ = **0**.

**Example 38.** If y = sin⁻¹x, show that (1 − x²) d²y/dx² − x dy/dx = 0.

*Solution.* dy/dx = 1/√(1 − x²), so √(1 − x²) · dy/dx = 1. Differentiate this with respect to x (product rule):

√(1 − x²) · d²y/dx² + dy/dx · (−x/√(1 − x²)) = 0

Multiply through by √(1 − x²): **(1 − x²) d²y/dx² − x dy/dx = 0**.

> **Tip:** Clearing the square root **before** the second differentiation, as here, keeps the algebra short. The same trick is used in Exercise 5.7 and in Miscellaneous Q22.

## Miscellaneous Examples

**Example 39.** Differentiate with respect to x: (i) √(3x + 2) + 1/√(2x² + 4) (ii) log₇(log x), x > 1.

*Solution.*

(i) Let y = (3x + 2)^(1/2) + (2x² + 4)^(−1/2). Then

dy/dx = ½(3x + 2)^(−1/2) · 3 + (−½)(2x² + 4)^(−3/2) · 4x = **3/(2√(3x + 2)) − 2x/(2x² + 4)^(3/2)**

valid for x > −2/3 (so that 3x + 2 > 0; 2x² + 4 is always positive).

(ii) By the change of base rule, y = log₇(log x) = log(log x)/log 7. So

dy/dx = (1/log 7) × (1/log x) × (1/x) = **1/(x log 7 · log x)**, x > 1.

**Example 40.** Differentiate with respect to x: (i) cos⁻¹(sin x) (ii) tan⁻¹(sin x/(1 + cos x)) (iii) sin⁻¹(2ˣ⁺¹/(1 + 4ˣ)).

*Solution.*

(i) Let y = cos⁻¹(sin x) = cos⁻¹(cos(π/2 − x)). When π/2 − x lies in [0, π] (that is, −π/2 ≤ x ≤ π/2), this equals π/2 − x. So **dy/dx = −1** (for −π/2 < x < π/2).

(ii) sin x/(1 + cos x) = [2 sin(x/2) cos(x/2)]/[2 cos²(x/2)] = tan(x/2). So y = tan⁻¹(tan(x/2)) = x/2 for −π < x < π, and **dy/dx = 1/2**.

(iii) 2ˣ⁺¹/(1 + 4ˣ) = 2 · 2ˣ/(1 + (2ˣ)²). Put 2ˣ = tan θ, with θ ∈ (0, π/2). Then

y = sin⁻¹(2 tan θ/(1 + tan²θ)) = sin⁻¹(sin 2θ) = 2θ = 2 tan⁻¹(2ˣ)

So dy/dx = 2 × 1/(1 + (2ˣ)²) × 2ˣ log 2 = **2ˣ⁺¹ log 2/(1 + 4ˣ)**.

> **Careful:** sin⁻¹(sin 2θ) = 2θ needs 2θ ≤ π/2, that is, 2ˣ ≤ 1, so the answer above holds for **x < 0**. For x > 0 we get y = π − 2 tan⁻¹(2ˣ) and the derivative is −2ˣ⁺¹ log 2/(1 + 4ˣ); at x = 0 the function is not differentiable.

**Example 41.** Find f′(x) if f(x) = (sin x)^(sin x) for all 0 < x < π.

*Solution.* Here sin x > 0. Let y = (sin x)^(sin x). Then log y = sin x · log(sin x), and

(1/y) dy/dx = cos x · log(sin x) + sin x · (cos x/sin x) = cos x (1 + log sin x)

**f′(x) = (sin x)^(sin x) · cos x · (1 + log sin x)**

**Example 42.** For a positive constant a, find dy/dx where y = a^(t + 1/t) and x = (t + 1/t)ᵃ.

*Solution.* (Take t > 0, so that t + 1/t > 0.)

dy/dt = a^(t + 1/t) · log a · d/dt (t + 1/t) = a^(t + 1/t) · log a · (1 − 1/t²)

dx/dt = a (t + 1/t)^(a − 1) · (1 − 1/t²)

So, for t ≠ 1 (where dx/dt ≠ 0),

**dy/dx = a^(t + 1/t) log a / [a (t + 1/t)^(a − 1)]**

**Example 43.** Differentiate sin²x with respect to e^(cos x).

*Solution.* Let u = sin²x and v = e^(cos x). We want du/dv = (du/dx)/(dv/dx).

du/dx = 2 sin x cos x and dv/dx = e^(cos x) · (−sin x). So

**du/dv = (2 sin x cos x)/(−sin x · e^(cos x)) = −2 cos x/e^(cos x)** (for sin x ≠ 0).

## Summary

- A real valued function is **continuous at a point** of its domain if the limit of the function at that point equals the value of the function there. A function is **continuous** if it is continuous on its whole domain.
- **Sum, difference, product and quotient** of continuous functions are continuous: if f and g are continuous, then f ± g, f · g and f/g (wherever g(x) ≠ 0) are continuous.
- **Every differentiable function is continuous, but the converse is not true** (|x| at 0).
- **Chain rule:** if f = v ∘ u, t = u(x), and both dt/dx and dv/dt exist, then df/dx = (dv/dt) · (dt/dx).
- **Standard derivatives** (in their domains): d/dx (sin⁻¹x) = 1/√(1 − x²), d/dx (cos⁻¹x) = −1/√(1 − x²), d/dx (tan⁻¹x) = 1/(1 + x²), d/dx (eˣ) = eˣ, d/dx (log x) = 1/x.
- **Logarithmic differentiation** is a powerful technique for functions of the form f(x) = [u(x)]^v(x). For it to make sense, f(x) and u(x) must be positive.

## Key formulas

| Idea | Formula or rule |
|---|---|
| Continuity at c | lim (x→c⁻) f(x) = lim (x→c⁺) f(x) = f(c) |
| Left hand derivative | Lf′(c) = lim (h→0⁻) [f(c + h) − f(c)]/h |
| Right hand derivative | Rf′(c) = lim (h→0⁺) [f(c + h) − f(c)]/h |
| Differentiable at c | Lf′(c) = Rf′(c) (both finite) |
| Chain rule | dy/dx = (dy/dt)(dt/dx) |
| Inverse trig | (sin⁻¹x)′ = 1/√(1 − x²), (cos⁻¹x)′ = −1/√(1 − x²), (tan⁻¹x)′ = 1/(1 + x²) |
| Exponential | (eˣ)′ = eˣ, (aˣ)′ = aˣ log a |
| Logarithm | (log x)′ = 1/x (x > 0), (log_a x)′ = 1/(x log a) |
| [u(x)]^v(x) | dy/dx = y [v′ log u + v u′/u] |
| Parametric form | dy/dx = (dy/dt)/(dx/dt), dx/dt ≠ 0 |
| Parametric second derivative | d²y/dx² = [d/dt (dy/dx)] ÷ (dx/dt) |
| Derivative of u with respect to v | du/dv = (du/dx)/(dv/dx) |
| Useful log facts | log (pq) = log p + log q, log (p/q) = log p − log q, log pⁿ = n log p, log_a p = log p/log a |

## Common mistakes

- Checking only that f(c) exists. Continuity needs the **left hand limit, right hand limit and f(c) all equal**.
- Calling a function "discontinuous" at a point that is **not in its domain** (like 1/x at 0, or tan x at π/2). Continuity is tested only at points of the domain.
- Thinking continuity implies differentiability. |x| is continuous at 0 but has a corner there.
- Forgetting the inner derivative in the chain rule: d/dx sin(x²) is 2x cos(x²), not cos(x²).
- In implicit differentiation, writing d/dx (y²) = 2y instead of 2y (dy/dx).
- Using the power rule on xˣ (writing x · xˣ⁻¹) or the exponential rule (writing xˣ log x). Neither base nor power is constant: use logarithms, and get xˣ(1 + log x).
- Writing d²y/dx² as (dy/dx)², or finding the parametric second derivative as (d²y/dt²)/(d²x/dt²). The correct route is d²y/dx² = d/dt (dy/dx) ÷ dx/dt.
- Cancelling sin⁻¹(sin θ) = θ without checking that θ lies in [−π/2, π/2] (and similarly for cos⁻¹ and tan⁻¹).
- Taking log of a quantity that can be negative or zero.

## NCERT exercise solutions

### Exercise 5.1

**1.** Prove that f(x) = 5x − 3 is continuous at x = 0, at x = −3 and at x = 5.

*Solution.* f is a polynomial, defined everywhere, and lim (x→c) (5x − 3) = 5c − 3 = f(c) for any c.

- At x = 0: lim (x→0) f(x) = −3 = f(0).
- At x = −3: lim (x→−3) f(x) = −15 − 3 = −18 = f(−3).
- At x = 5: lim (x→5) f(x) = 25 − 3 = 22 = f(5).

**Answer:** In each case the limit equals the value, so **f is continuous at x = 0, −3 and 5**.

**2.** Examine the continuity of f(x) = 2x² − 1 at x = 3.

*Solution.* f(3) = 2(9) − 1 = 17 and lim (x→3) (2x² − 1) = 17. **Answer:** **f is continuous at x = 3.**

**3.** Examine the following functions for continuity: (a) f(x) = x − 5 (b) f(x) = 1/(x − 5), x ≠ 5 (c) f(x) = (x² − 25)/(x + 5), x ≠ −5 (d) f(x) = |x − 5|.

*Solution.*

(a) For every real c, lim (x→c) (x − 5) = c − 5 = f(c). **Continuous at every real number.**

(b) The domain is ℝ − {5}. For every c ≠ 5, lim (x→c) 1/(x − 5) = 1/(c − 5) = f(c). **Continuous at every point of its domain**, so f is a continuous function.

(c) The domain is ℝ − {−5}. For c ≠ −5, f(x) = (x − 5)(x + 5)/(x + 5) = x − 5 near c, so lim (x→c) f(x) = c − 5 = f(c). **Continuous at every point of its domain.**

(d) f(x) = 5 − x for x < 5 and x − 5 for x ≥ 5. For c < 5: lim f(x) = 5 − c = f(c). For c > 5: lim f(x) = c − 5 = f(c). At c = 5: LHL = lim (x→5⁻) (5 − x) = 0, RHL = lim (x→5⁺) (x − 5) = 0, f(5) = 0. **Continuous at every real number.**

**4.** Prove that f(x) = xⁿ is continuous at x = n, where n is a positive integer.

*Solution.* f is a polynomial, defined everywhere. f(n) = nⁿ and lim (x→n) xⁿ = nⁿ. **Answer:** The limit equals the value, so **f is continuous at x = n**.

**5.** Let f(x) = x for x ≤ 1 and f(x) = 5 for x > 1. Is f continuous at x = 0? At x = 1? At x = 2?

*Solution.*

- At x = 0: near 0, f(x) = x, so lim (x→0) f(x) = 0 = f(0). Continuous.
- At x = 1: f(1) = 1. LHL = lim (x→1⁻) x = 1; RHL = lim (x→1⁺) 5 = 5. LHL ≠ RHL. Not continuous.
- At x = 2: near 2, f(x) = 5, so lim (x→2) f(x) = 5 = f(2). Continuous.

**Answer:** **Continuous at x = 0 and x = 2; not continuous at x = 1.**

**6.** Find all points of discontinuity of f(x) = 2x + 3 for x ≤ 2, f(x) = 2x − 3 for x > 2.

*Solution.* For c < 2, f = 2x + 3 near c (a polynomial): continuous. For c > 2, f = 2x − 3 near c: continuous. At x = 2: f(2) = 7, LHL = lim (x→2⁻) (2x + 3) = 7, RHL = lim (x→2⁺) (2x − 3) = 1. LHL ≠ RHL.

**Answer:** **x = 2 is the only point of discontinuity.**

**7.** Find all points of discontinuity of f(x) = |x| + 3 for x ≤ −3, f(x) = −2x for −3 < x < 3, f(x) = 6x + 2 for x ≥ 3.

*Solution.* On each open piece f is a continuous expression, so the only points to test are −3 and 3. Note that for x ≤ −3, |x| = −x, so f(x) = −x + 3 there.

- At x = −3: f(−3) = 3 + 3 = 6; LHL = lim (x→−3⁻) (−x + 3) = 6; RHL = lim (x→−3⁺) (−2x) = 6. All equal: continuous.
- At x = 3: f(3) = 20; LHL = lim (x→3⁻) (−2x) = −6; RHL = lim (x→3⁺) (6x + 2) = 20. LHL ≠ RHL: discontinuous.

**Answer:** **x = 3 is the only point of discontinuity.**

**8.** Find all points of discontinuity of f(x) = |x|/x for x ≠ 0, f(0) = 0.

*Solution.* For x < 0, |x|/x = −x/x = −1; for x > 0, |x|/x = 1. So f is constant (hence continuous) on each side. At x = 0: LHL = −1, RHL = 1, f(0) = 0. LHL ≠ RHL.

**Answer:** **x = 0 is the only point of discontinuity.**

**9.** Find all points of discontinuity of f(x) = x/|x| for x < 0, f(x) = −1 for x ≥ 0.

*Solution.* For x < 0, |x| = −x, so x/|x| = −1. Hence f(x) = −1 for **every** real x: f is a constant function, and constant functions are continuous everywhere.

**Answer:** **f has no point of discontinuity.**

**10.** Find all points of discontinuity of f(x) = x + 1 for x ≥ 1, f(x) = x² + 1 for x < 1.

*Solution.* Both pieces are polynomials, so only x = 1 needs testing. f(1) = 2; LHL = lim (x→1⁻) (x² + 1) = 2; RHL = lim (x→1⁺) (x + 1) = 2. All equal.

**Answer:** **f is continuous everywhere; no point of discontinuity.**

**11.** Find all points of discontinuity of f(x) = x³ − 3 for x ≤ 2, f(x) = x² + 1 for x > 2.

*Solution.* Test x = 2: f(2) = 8 − 3 = 5; LHL = 5; RHL = lim (x→2⁺) (x² + 1) = 5. All equal, and both pieces are polynomials.

**Answer:** **No point of discontinuity.**

**12.** Find all points of discontinuity of f(x) = x¹⁰ − 1 for x ≤ 1, f(x) = x² for x > 1.

*Solution.* Test x = 1: f(1) = 1 − 1 = 0; LHL = 0; RHL = lim (x→1⁺) x² = 1. LHL ≠ RHL.

**Answer:** **x = 1 is the only point of discontinuity.**

**13.** Is f(x) = x + 5 for x ≤ 1, f(x) = x − 5 for x > 1 a continuous function?

*Solution.* At x = 1: f(1) = 6, LHL = 6, RHL = lim (x→1⁺) (x − 5) = −4. LHL ≠ RHL, so f is discontinuous at 1 (it is continuous at every other point, being a polynomial on each side).

**Answer:** **No; f is not continuous (it is discontinuous at x = 1).**

**14.** Discuss the continuity of f(x) = 3 for 0 ≤ x ≤ 1, f(x) = 4 for 1 < x < 3, f(x) = 5 for 3 ≤ x ≤ 10.

*Solution.* The domain is [0, 10]. f is constant on each piece, so it is continuous at all points except possibly x = 1 and x = 3. (At the end points 0 and 10 the function is constant near them, so it is right continuous at 0 and left continuous at 10.)

- At x = 1: LHL = 3, RHL = 4. Discontinuous.
- At x = 3: LHL = 4, RHL = 5. Discontinuous.

**Answer:** **f is discontinuous at x = 1 and x = 3, and continuous at every other point of [0, 10].**

**15.** Discuss the continuity of f(x) = 2x for x < 0, f(x) = 0 for 0 ≤ x ≤ 1, f(x) = 4x for x > 1.

*Solution.* Test x = 0 and x = 1.

- At x = 0: f(0) = 0, LHL = lim (x→0⁻) 2x = 0, RHL = 0. Continuous.
- At x = 1: f(1) = 0, LHL = 0, RHL = lim (x→1⁺) 4x = 4. Discontinuous.

**Answer:** **x = 1 is the only point of discontinuity.**

**16.** Discuss the continuity of f(x) = −2 for x ≤ −1, f(x) = 2x for −1 < x ≤ 1, f(x) = 2 for x > 1.

*Solution.*

- At x = −1: f(−1) = −2, LHL = −2, RHL = lim (x→−1⁺) 2x = −2. Continuous.
- At x = 1: f(1) = 2, LHL = lim (x→1⁻) 2x = 2, RHL = 2. Continuous.

Elsewhere f is a polynomial on each piece. **Answer:** **f is continuous at every real number.**

**17.** Find the relationship between a and b so that f(x) = ax + 1 for x ≤ 3, f(x) = bx + 3 for x > 3 is continuous at x = 3.

*Solution.* f(3) = 3a + 1 = LHL. RHL = lim (x→3⁺) (bx + 3) = 3b + 3. For continuity, 3a + 1 = 3b + 3, so 3a − 3b = 2.

**Answer:** **a − b = 2/3, that is, a = b + 2/3.**

**18.** For what value of λ is f(x) = λ(x² − 2x) for x ≤ 0, f(x) = 4x + 1 for x > 0 continuous at x = 0? What about continuity at x = 1?

*Solution.* At x = 0: f(0) = λ(0) = 0 and LHL = 0, whatever λ is. RHL = lim (x→0⁺) (4x + 1) = 1. Since 0 ≠ 1 for every λ, f can never be continuous at 0.

At x = 1: near 1, f(x) = 4x + 1, so lim (x→1) f(x) = 5 = f(1), whatever λ is.

**Answer:** **There is no value of λ for which f is continuous at x = 0; f is continuous at x = 1 for every value of λ.**

**19.** Show that g(x) = x − [x] is discontinuous at all integral points. Here [x] is the greatest integer ≤ x.

*Solution.* Let n be any integer. g(n) = n − n = 0.

- LHL: for n − 1 ≤ x < n, [x] = n − 1, so g(x) = x − (n − 1). LHL = n − (n − 1) = 1.
- RHL: for n ≤ x < n + 1, [x] = n, so g(x) = x − n. RHL = n − n = 0.

LHL ≠ RHL. **Answer:** **g is discontinuous at every integer.** (At non-integers, [x] is constant nearby and g is continuous.)

**20.** Is f(x) = x² − sin x + 5 continuous at x = π?

*Solution.* x², sin x and 5 are all continuous, so f is continuous everywhere (Theorem 1). Directly: f(π) = π² − 0 + 5 = π² + 5, and lim (x→π) f(x) = π² − sin π + 5 = π² + 5.

**Answer:** **Yes, f is continuous at x = π.**

**21.** Discuss the continuity of: (a) f(x) = sin x + cos x (b) f(x) = sin x − cos x (c) f(x) = sin x · cos x.

*Solution.* sin x and cos x are both continuous at every real number (Example 17 and the note after it). By Theorem 1, their **sum**, **difference** and **product** are continuous at every real number. (For instance, in (a), lim (x→c) (sin x + cos x) = sin c + cos c.)

**Answer:** **(a), (b) and (c) are all continuous at every real number.**

**22.** Discuss the continuity of the cosine, cosecant, secant and cotangent functions.

*Solution.*

- **cos x:** at any real c, put x = c + h: lim (h→0) cos(c + h) = lim (h→0) (cos c cos h − sin c sin h) = cos c × 1 − sin c × 0 = cos c. So **cos x is continuous everywhere**.
- **cosec x = 1/sin x:** by the Remark after Theorem 1, 1/sin x is continuous wherever sin x ≠ 0. So **cosec x is continuous at every x ≠ nπ (n ∈ ℤ)**, that is, on its whole domain.
- **sec x = 1/cos x:** continuous wherever cos x ≠ 0, so **at every x ≠ (2n + 1)π/2**.
- **cot x = cos x/sin x:** continuous wherever sin x ≠ 0, so **at every x ≠ nπ**.

**Answer:** cos is continuous on ℝ; cosec and cot are continuous except at x = nπ, and sec is continuous except at x = (2n + 1)π/2 (n ∈ ℤ). These excluded points are exactly where the functions are not defined, so **all four are continuous functions on their domains**.

**23.** Find all points of discontinuity of f(x) = (sin x)/x for x < 0, f(x) = x + 1 for x ≥ 0.

*Solution.* For x < 0, (sin x)/x is a quotient of continuous functions with non-zero denominator: continuous. For x > 0, x + 1 is continuous. At x = 0: f(0) = 1; LHL = lim (x→0⁻) (sin x)/x = 1; RHL = lim (x→0⁺) (x + 1) = 1. All equal.

**Answer:** **f is continuous everywhere; it has no point of discontinuity.**

**24.** Determine whether f(x) = x² sin(1/x) for x ≠ 0, f(0) = 0 is a continuous function.

*Solution.* For x ≠ 0, x² and sin(1/x) are continuous (the second is a composite of continuous functions), so their product is continuous. At x = 0: since −1 ≤ sin(1/x) ≤ 1, we have −x² ≤ x² sin(1/x) ≤ x². Both −x² and x² tend to 0 as x → 0, so by the sandwich theorem lim (x→0) x² sin(1/x) = 0 = f(0) (from both sides).

**Answer:** **f is continuous at every real number.**

**25.** Examine the continuity of f(x) = sin x − cos x for x ≠ 0, f(0) = −1.

*Solution.* For x ≠ 0, sin x − cos x is continuous. At x = 0: lim (x→0) (sin x − cos x) = 0 − 1 = −1 = f(0) (both sides).

**Answer:** **f is continuous everywhere.**

**26.** Find k so that f(x) = k cos x/(π − 2x) for x ≠ π/2, f(π/2) = 3 is continuous at x = π/2.

*Solution.* Put x = π/2 + h, so h → 0 as x → π/2. Then cos x = cos(π/2 + h) = −sin h and π − 2x = −2h. So

lim (x→π/2) k cos x/(π − 2x) = lim (h→0) k(−sin h)/(−2h) = (k/2) lim (h→0) (sin h)/h = k/2

For continuity, k/2 = 3. **Answer: k = 6.**

**27.** Find k so that f(x) = kx² for x ≤ 2, f(x) = 3 for x > 2 is continuous at x = 2.

*Solution.* f(2) = 4k = LHL; RHL = 3. So 4k = 3. **Answer: k = 3/4.**

**28.** Find k so that f(x) = kx + 1 for x ≤ π, f(x) = cos x for x > π is continuous at x = π.

*Solution.* f(π) = kπ + 1 = LHL; RHL = lim (x→π⁺) cos x = cos π = −1. So kπ + 1 = −1, kπ = −2. **Answer: k = −2/π.**

**29.** Find k so that f(x) = kx + 1 for x ≤ 5, f(x) = 3x − 5 for x > 5 is continuous at x = 5.

*Solution.* f(5) = 5k + 1 = LHL; RHL = 15 − 5 = 10. So 5k + 1 = 10. **Answer: k = 9/5.**

**30.** Find a and b so that f(x) = 5 for x ≤ 2, f(x) = ax + b for 2 < x < 10, f(x) = 21 for x ≥ 10 is a continuous function.

*Solution.* f is continuous on each piece, so we need continuity at x = 2 and x = 10.

- At x = 2: f(2) = 5 = LHL; RHL = 2a + b. So 2a + b = 5 … (1)
- At x = 10: f(10) = 21 = RHL; LHL = 10a + b. So 10a + b = 21 … (2)

Subtract (1) from (2): 8a = 16, a = 2; then b = 5 − 4 = 1.

**Answer: a = 2, b = 1.** (Check: at x = 2, 2(2) + 1 = 5 ✔; at x = 10, 2(10) + 1 = 21 ✔.)

**31.** Show that f(x) = cos(x²) is a continuous function.

*Solution.* Let g(x) = x² and h(x) = cos x; both are continuous everywhere. Then (h ∘ g)(x) = cos(x²) = f(x). By Theorem 2, **f is continuous at every real number**.

**32.** Show that f(x) = |cos x| is a continuous function.

*Solution.* Let g(x) = cos x and h(x) = |x|, both continuous everywhere. Then (h ∘ g)(x) = |cos x| = f(x). By Theorem 2, **f is continuous everywhere**.

**33.** Examine whether sin |x| is a continuous function.

*Solution.* Let g(x) = |x| and h(x) = sin x, both continuous everywhere. Then (h ∘ g)(x) = sin |x|. By Theorem 2, **sin |x| is continuous at every real number**.

**34.** Find all points of discontinuity of f(x) = |x| − |x + 1|.

*Solution.* g(x) = |x| and k(x) = |x + 1| (a composite of x + 1 and |x|) are continuous everywhere, so their difference is continuous everywhere (Theorem 1).

Check at the critical points directly: f(x) = 1 for x < −1, f(x) = −2x − 1 for −1 ≤ x < 0, f(x) = −1 for x ≥ 0. At x = −1: LHL = 1, RHL = −2(−1) − 1 = 1 = f(−1). At x = 0: LHL = −1, RHL = −1 = f(0).

**Answer:** **f has no point of discontinuity.**

### Exercise 5.2

Differentiate the functions in Q1–8 with respect to x.

**1.** sin(x² + 5)

*Solution.* By the chain rule, d/dx sin(x² + 5) = cos(x² + 5) × d/dx (x² + 5) = **2x cos(x² + 5)**.

**2.** cos(sin x)

*Solution.* d/dx cos(sin x) = −sin(sin x) × d/dx (sin x) = **−cos x · sin(sin x)**.

**3.** sin(ax + b)

*Solution.* d/dx sin(ax + b) = cos(ax + b) × a = **a cos(ax + b)**.

**4.** sec(tan(√x))

*Solution.* Three layers: sec, tan, √. Working from outside in:

d/dx sec(tan √x) = sec(tan √x) tan(tan √x) × d/dx (tan √x) = sec(tan √x) tan(tan √x) × sec²(√x) × 1/(2√x)

**Answer: sec(tan √x) · tan(tan √x) · sec²(√x) / (2√x)**, x > 0.

**5.** sin(ax + b)/cos(cx + d)

*Solution.* By the quotient rule:

dy/dx = [a cos(ax + b) · cos(cx + d) − sin(ax + b) · (−c sin(cx + d))]/cos²(cx + d)

= [a cos(ax + b) cos(cx + d) + c sin(ax + b) sin(cx + d)]/cos²(cx + d)

**Answer: a cos(ax + b) sec(cx + d) + c sin(ax + b) tan(cx + d) sec(cx + d).**

**6.** cos x³ · sin²(x⁵)

*Solution.* By the product rule and the chain rule:

d/dx (cos x³) = −sin x³ × 3x², and d/dx sin²(x⁵) = 2 sin(x⁵) cos(x⁵) × 5x⁴ = 10x⁴ sin x⁵ cos x⁵.

dy/dx = cos x³ × 10x⁴ sin x⁵ cos x⁵ + sin²x⁵ × (−3x² sin x³)

**Answer: 10x⁴ sin x⁵ cos x⁵ cos x³ − 3x² sin x³ sin²x⁵.**

**7.** 2√(cot(x²))

*Solution.* dy/dx = 2 × 1/(2√(cot x²)) × d/dx (cot x²) = [1/√(cot x²)] × (−cosec²x²) × 2x = −2x cosec²x²/√(cot x²).

To simplify: cosec²x²/√(cot x²) = 1/[sin²x² · √(cos x²/sin x²)] = 1/[sin x² · √(sin x² cos x²)] = √2/[sin x² · √(sin 2x²)], using sin x² cos x² = ½ sin 2x².

**Answer: dy/dx = −2√2 x / (sin x² · √(sin 2x²))** (equivalently −2x cosec²x²/√(cot x²)).

**8.** cos(√x)

*Solution.* d/dx cos(√x) = −sin(√x) × 1/(2√x). **Answer: −sin(√x)/(2√x)**, x > 0.

**9.** Prove that f(x) = |x − 1|, x ∈ ℝ, is not differentiable at x = 1.

*Solution.* f(1) = 0, and f(1 + h) = |h|.

- Lf′(1) = lim (h→0⁻) [f(1 + h) − f(1)]/h = lim (h→0⁻) |h|/h = lim (h→0⁻) (−h)/h = −1.
- Rf′(1) = lim (h→0⁺) |h|/h = lim (h→0⁺) h/h = 1.

The left and right derivatives are unequal, so **f is not differentiable at x = 1** (though it is continuous there; its graph has a corner at (1, 0)).

**10.** Prove that the greatest integer function f(x) = [x], 0 < x < 3, is not differentiable at x = 1 and x = 2.

*Solution.* At x = 1: f(1) = 1.

- Lf′(1) = lim (h→0⁻) ([1 + h] − 1)/h. For small negative h, [1 + h] = 0, so the quotient is −1/h, which grows without bound (h < 0, so −1/h → +∞). The left derivative does not exist.
- Rf′(1) = lim (h→0⁺) ([1 + h] − 1)/h = (1 − 1)/h = 0.

Since Lf′(1) does not exist (in particular Lf′(1) ≠ Rf′(1)), f is not differentiable at 1.

At x = 2: f(2) = 2. For small negative h, [2 + h] = 1, so Lf′(2) = lim (h→0⁻) (1 − 2)/h = lim (h→0⁻) (−1/h), which does not exist; Rf′(2) = lim (h→0⁺) (2 − 2)/h = 0. So f is not differentiable at 2.

**Answer:** **[x] is not differentiable at x = 1 and x = 2.** (Quicker reason: [x] is not even continuous at integers (Example 15), and by Theorem 3 a function that is not continuous at a point cannot be differentiable there.)

### Exercise 5.3

Find dy/dx in each of Q1–15.

**1.** 2x + 3y = sin x

*Solution.* Differentiate with respect to x: 2 + 3 dy/dx = cos x. **Answer: dy/dx = (cos x − 2)/3.**

**2.** 2x + 3y = sin y

*Solution.* 2 + 3 dy/dx = cos y · dy/dx, so (cos y − 3) dy/dx = 2. **Answer: dy/dx = 2/(cos y − 3).**

**3.** ax + by² = cos y

*Solution.* a + 2by dy/dx = −sin y dy/dx, so (2by + sin y) dy/dx = −a. **Answer: dy/dx = −a/(2by + sin y).**

**4.** xy + y² = tan x + y

*Solution.* Using the product rule on xy:

y + x dy/dx + 2y dy/dx = sec²x + dy/dx

(x + 2y − 1) dy/dx = sec²x − y

**Answer: dy/dx = (sec²x − y)/(x + 2y − 1).**

**5.** x² + xy + y² = 100

*Solution.* 2x + (y + x dy/dx) + 2y dy/dx = 0, so (x + 2y) dy/dx = −(2x + y). **Answer: dy/dx = −(2x + y)/(x + 2y).**

**6.** x³ + x²y + xy² + y³ = 81

*Solution.* Differentiate term by term:

3x² + (2xy + x² dy/dx) + (y² + 2xy dy/dx) + 3y² dy/dx = 0

(x² + 2xy + 3y²) dy/dx = −(3x² + 2xy + y²)

**Answer: dy/dx = −(3x² + 2xy + y²)/(x² + 2xy + 3y²).**

**7.** sin²y + cos xy = k (a constant)

*Solution.* 2 sin y cos y dy/dx − sin xy · (y + x dy/dx) = 0

(sin 2y − x sin xy) dy/dx = y sin xy

**Answer: dy/dx = y sin xy/(sin 2y − x sin xy).**

**8.** sin²x + cos²y = 1

*Solution.* 2 sin x cos x − 2 cos y sin y dy/dx = 0, that is, sin 2x − sin 2y dy/dx = 0. **Answer: dy/dx = sin 2x/sin 2y.**

**9.** y = sin⁻¹(2x/(1 + x²))

*Solution.* Put x = tan θ, so θ = tan⁻¹x. Then 2x/(1 + x²) = 2 tan θ/(1 + tan²θ) = sin 2θ, and y = sin⁻¹(sin 2θ).

For −1 < x < 1, θ ∈ (−π/4, π/4), so 2θ ∈ (−π/2, π/2) and y = 2θ = 2 tan⁻¹x. Hence

**Answer: dy/dx = 2/(1 + x²)** (for −1 < x < 1, which is the case intended in the book).

(For |x| > 1, 2θ falls outside [−π/2, π/2]; then y = π − 2 tan⁻¹x for x > 1 or −π − 2 tan⁻¹x for x < −1, and dy/dx = −2/(1 + x²). At x = ±1 the function is not differentiable.)

**10.** y = tan⁻¹((3x − x³)/(1 − 3x²)), −1/√3 < x < 1/√3

*Solution.* Put x = tan θ. Then (3x − x³)/(1 − 3x²) = (3 tan θ − tan³θ)/(1 − 3 tan²θ) = tan 3θ. Since −1/√3 < x < 1/√3, θ ∈ (−π/6, π/6), so 3θ ∈ (−π/2, π/2) and y = tan⁻¹(tan 3θ) = 3θ = 3 tan⁻¹x.

**Answer: dy/dx = 3/(1 + x²).**

**11.** y = cos⁻¹((1 − x²)/(1 + x²)), 0 < x < 1

*Solution.* Put x = tan θ, θ ∈ (0, π/4). Then (1 − tan²θ)/(1 + tan²θ) = cos 2θ, with 2θ ∈ (0, π/2) ⊂ [0, π]. So y = cos⁻¹(cos 2θ) = 2θ = 2 tan⁻¹x.

**Answer: dy/dx = 2/(1 + x²).**

**12.** y = sin⁻¹((1 − x²)/(1 + x²)), 0 < x < 1

*Solution.* Put x = tan θ, θ ∈ (0, π/4). Then (1 − x²)/(1 + x²) = cos 2θ = sin(π/2 − 2θ), and π/2 − 2θ ∈ (0, π/2). So y = π/2 − 2θ = π/2 − 2 tan⁻¹x.

**Answer: dy/dx = −2/(1 + x²).**

**13.** y = cos⁻¹(2x/(1 + x²)), −1 < x < 1

*Solution.* Put x = tan θ, θ ∈ (−π/4, π/4). Then 2x/(1 + x²) = sin 2θ = cos(π/2 − 2θ), and π/2 − 2θ ∈ (0, π). So y = π/2 − 2θ = π/2 − 2 tan⁻¹x.

**Answer: dy/dx = −2/(1 + x²).**

**14.** y = sin⁻¹(2x√(1 − x²)), −1/√2 < x < 1/√2

*Solution.* Put x = sin θ, θ ∈ (−π/4, π/4), so √(1 − x²) = cos θ (positive). Then 2x√(1 − x²) = 2 sin θ cos θ = sin 2θ, with 2θ ∈ (−π/2, π/2). So y = 2θ = 2 sin⁻¹x.

**Answer: dy/dx = 2/√(1 − x²).**

**15.** y = sec⁻¹(1/(2x² − 1)), 0 < x < 1/√2

*Solution.* sec⁻¹(1/u) = cos⁻¹u, so y = cos⁻¹(2x² − 1). Put x = cos θ; since 0 < x < 1/√2, θ ∈ (π/4, π/2). Then 2x² − 1 = 2cos²θ − 1 = cos 2θ with 2θ ∈ (π/2, π) ⊂ [0, π]. So y = cos⁻¹(cos 2θ) = 2θ = 2 cos⁻¹x.

**Answer: dy/dx = −2/√(1 − x²).**

### Exercise 5.4

Differentiate the following with respect to x.

**1.** eˣ/sin x

*Solution.* By the quotient rule, dy/dx = (eˣ sin x − eˣ cos x)/sin²x. **Answer: eˣ(sin x − cos x)/sin²x**, x ≠ nπ, n ∈ ℤ.

**2.** e^(sin⁻¹x)

*Solution.* dy/dx = e^(sin⁻¹x) × d/dx (sin⁻¹x). **Answer: e^(sin⁻¹x)/√(1 − x²)**, x ∈ (−1, 1).

**3.** e^(x³)

*Solution.* dy/dx = e^(x³) × 3x². **Answer: 3x² e^(x³).**

**4.** sin(tan⁻¹ e⁻ˣ)

*Solution.* Three layers: sin, tan⁻¹ and e⁻ˣ.

dy/dx = cos(tan⁻¹ e⁻ˣ) × d/dx (tan⁻¹ e⁻ˣ) = cos(tan⁻¹ e⁻ˣ) × [1/(1 + (e⁻ˣ)²)] × (−e⁻ˣ)

**Answer: −e⁻ˣ cos(tan⁻¹ e⁻ˣ)/(1 + e⁻²ˣ).**

**5.** log(cos eˣ)

*Solution.* dy/dx = [1/cos eˣ] × (−sin eˣ) × eˣ. **Answer: −eˣ tan(eˣ)**, for eˣ ≠ (2n + 1)π/2 (and where cos eˣ > 0, so that the log is defined).

**6.** eˣ + e^(x²) + … + e^(x⁵)

*Solution.* Differentiate term by term: d/dx e^(xᵏ) = e^(xᵏ) · kxᵏ⁻¹.

**Answer: eˣ + 2x e^(x²) + 3x² e^(x³) + 4x³ e^(x⁴) + 5x⁴ e^(x⁵).**

**7.** √(e^(√x)), x > 0

*Solution.* √(e^(√x)) = e^(√x/2). So dy/dx = e^(√x/2) × d/dx (√x/2) = e^(√x/2) × 1/(4√x).

**Answer: √(e^(√x))/(4√x)** (= e^(√x)/(4√(x e^(√x)))), x > 0.

**8.** log(log x), x > 1

*Solution.* dy/dx = [1/log x] × (1/x). **Answer: 1/(x log x)**, x > 1.

**9.** cos x/log x, x > 0

*Solution.* By the quotient rule,

dy/dx = [−sin x · log x − cos x · (1/x)]/(log x)² = −(x sin x log x + cos x)/(x (log x)²)

**Answer: −(x log x · sin x + cos x)/(x (log x)²)**, x > 0, x ≠ 1.

**10.** cos(log x + eˣ), x > 0

*Solution.* dy/dx = −sin(log x + eˣ) × d/dx (log x + eˣ). **Answer: −(1/x + eˣ) sin(log x + eˣ)**, x > 0.

### Exercise 5.5

Differentiate the functions in Q1–11 with respect to x.

**1.** cos x · cos 2x · cos 3x

*Solution.* Let y = cos x cos 2x cos 3x. Taking logs (where the cosines are positive): log y = log cos x + log cos 2x + log cos 3x. Differentiating,

(1/y) dy/dx = −sin x/cos x − 2 sin 2x/cos 2x − 3 sin 3x/cos 3x = −(tan x + 2 tan 2x + 3 tan 3x)

**Answer: dy/dx = −cos x cos 2x cos 3x (tan x + 2 tan 2x + 3 tan 3x).**

**2.** √[(x − 1)(x − 2)/((x − 3)(x − 4)(x − 5))]

*Solution.* Take logs (for x > 5 all factors are positive):

log y = ½[log(x − 1) + log(x − 2) − log(x − 3) − log(x − 4) − log(x − 5)]

(1/y) dy/dx = ½[1/(x − 1) + 1/(x − 2) − 1/(x − 3) − 1/(x − 4) − 1/(x − 5)]

**Answer: dy/dx = ½ √[(x − 1)(x − 2)/((x − 3)(x − 4)(x − 5))] · [1/(x − 1) + 1/(x − 2) − 1/(x − 3) − 1/(x − 4) − 1/(x − 5)].**

**3.** (log x)^(cos x)

*Solution.* Let y = (log x)^(cos x) (x > 1). Then log y = cos x · log(log x), and

(1/y) dy/dx = −sin x · log(log x) + cos x · 1/(x log x)

**Answer: dy/dx = (log x)^(cos x) [cos x/(x log x) − sin x · log(log x)].**

**4.** xˣ − 2^(sin x)

*Solution.* Let u = xˣ and v = 2^(sin x), so y = u − v.

- log u = x log x, so (1/u) du/dx = log x + 1, and du/dx = xˣ(1 + log x).
- dv/dx = 2^(sin x) log 2 × cos x (derivative of aᵗ is aᵗ log a, with the chain rule).

**Answer: dy/dx = xˣ(1 + log x) − 2^(sin x) cos x · log 2.**

**5.** (x + 3)² · (x + 4)³ · (x + 5)⁴

*Solution.* log y = 2 log(x + 3) + 3 log(x + 4) + 4 log(x + 5), so

(1/y) dy/dx = 2/(x + 3) + 3/(x + 4) + 4/(x + 5)

dy/dx = (x + 3)²(x + 4)³(x + 5)⁴ [2/(x + 3) + 3/(x + 4) + 4/(x + 5)]

= (x + 3)(x + 4)²(x + 5)³ [2(x + 4)(x + 5) + 3(x + 3)(x + 5) + 4(x + 3)(x + 4)]

The bracket is 2(x² + 9x + 20) + 3(x² + 8x + 15) + 4(x² + 7x + 12) = 9x² + 70x + 133.

**Answer: dy/dx = (x + 3)(x + 4)²(x + 5)³(9x² + 70x + 133).**

**6.** (x + 1/x)ˣ + x^(1 + 1/x)

*Solution.* Let u = (x + 1/x)ˣ and v = x^(1 + 1/x) (x > 0).

- log u = x log(x + 1/x). (1/u) du/dx = log(x + 1/x) + x · (1 − 1/x²)/(x + 1/x) = log(x + 1/x) + (x² − 1)/(x² + 1).
- log v = (1 + 1/x) log x. (1/v) dv/dx = (−1/x²) log x + (1 + 1/x)(1/x) = (x + 1 − log x)/x².

**Answer: dy/dx = (x + 1/x)ˣ [(x² − 1)/(x² + 1) + log(x + 1/x)] + x^(1 + 1/x) · (x + 1 − log x)/x².**

**7.** (log x)ˣ + x^(log x)

*Solution.* Let u = (log x)ˣ and v = x^(log x) (x > 1).

- log u = x log(log x). (1/u) du/dx = log(log x) + x · 1/(x log x) = log(log x) + 1/log x. So du/dx = (log x)ˣ [1/log x + log(log x)] = (log x)^(x − 1) [1 + log x · log(log x)].
- log v = log x · log x = (log x)². (1/v) dv/dx = 2 log x/x. So dv/dx = 2 x^(log x) log x/x = 2 x^(log x − 1) log x.

**Answer: dy/dx = (log x)^(x − 1) [1 + log x · log(log x)] + 2x^(log x − 1) · log x.**

**8.** (sin x)ˣ + sin⁻¹√x

*Solution.* Let u = (sin x)ˣ (where sin x > 0) and v = sin⁻¹√x (0 < x < 1).

- log u = x log sin x. (1/u) du/dx = log sin x + x cot x.
- dv/dx = [1/√(1 − x)] × 1/(2√x) = 1/(2√(x − x²)).

**Answer: dy/dx = (sin x)ˣ (x cot x + log sin x) + 1/(2√(x − x²)).**

**9.** x^(sin x) + (sin x)^(cos x)

*Solution.* Let u = x^(sin x) and v = (sin x)^(cos x).

- From Example 29: du/dx = x^(sin x) [sin x/x + cos x log x].
- log v = cos x · log sin x. (1/v) dv/dx = −sin x log sin x + cos x · (cos x/sin x) = cos x cot x − sin x log sin x.

**Answer: dy/dx = x^(sin x) [sin x/x + cos x · log x] + (sin x)^(cos x) [cos x cot x − sin x · log sin x].**

**10.** x^(x cos x) + (x² + 1)/(x² − 1)

*Solution.* Let u = x^(x cos x) and v = (x² + 1)/(x² − 1).

- log u = x cos x · log x. (1/u) du/dx = (cos x − x sin x) log x + x cos x · (1/x) = cos x (1 + log x) − x sin x log x.
- dv/dx = [2x(x² − 1) − 2x(x² + 1)]/(x² − 1)² = −4x/(x² − 1)².

**Answer: dy/dx = x^(x cos x) [cos x (1 + log x) − x sin x · log x] − 4x/(x² − 1)².**

**11.** (x cos x)ˣ + (x sin x)^(1/x)

*Solution.* Let u = (x cos x)ˣ and v = (x sin x)^(1/x).

- log u = x [log x + log cos x]. (1/u) du/dx = log x + log cos x + x(1/x − tan x) = log(x cos x) + 1 − x tan x.
- log v = (1/x)[log x + log sin x]. (1/v) dv/dx = −(1/x²) log(x sin x) + (1/x)(1/x + cot x) = [1 + x cot x − log(x sin x)]/x².

**Answer: dy/dx = (x cos x)ˣ [1 − x tan x + log(x cos x)] + (x sin x)^(1/x) · [x cot x + 1 − log(x sin x)]/x².**

Find dy/dx in Q12–15.

**12.** xʸ + yˣ = 1

*Solution.* Let u = xʸ and v = yˣ; then du/dx + dv/dx = 0.

- log u = y log x: (1/u) du/dx = (dy/dx) log x + y/x, so du/dx = xʸ [log x · dy/dx + y/x].
- log v = x log y: (1/v) dv/dx = log y + (x/y) dy/dx, so dv/dx = yˣ [log y + (x/y) dy/dx].

Adding and collecting the dy/dx terms:

(xʸ log x + x yˣ⁻¹) dy/dx = −(y xʸ⁻¹ + yˣ log y)

**Answer: dy/dx = −(y·xʸ⁻¹ + yˣ log y)/(xʸ log x + x·yˣ⁻¹).**

**13.** yˣ = xʸ

*Solution.* Take logs: x log y = y log x. Differentiate:

log y + (x/y) dy/dx = (dy/dx) log x + y/x

(x/y − log x) dy/dx = y/x − log y

dy/dx = (y/x − log y)/(x/y − log x). Multiply top and bottom by xy:

**Answer: dy/dx = y(y − x log y)/[x(x − y log x)].**

**14.** (cos x)ʸ = (cos y)ˣ

*Solution.* Take logs: y log cos x = x log cos y. Differentiate:

(dy/dx) log cos x + y · (−sin x/cos x) = log cos y + x · (−sin y/cos y) dy/dx

(log cos x + x tan y) dy/dx = log cos y + y tan x

**Answer: dy/dx = (y tan x + log cos y)/(x tan y + log cos x).**

**15.** xy = e^(x − y)

*Solution.* Take logs: log x + log y = x − y. Differentiate:

1/x + (1/y) dy/dx = 1 − dy/dx

(1/y + 1) dy/dx = 1 − 1/x, that is, ((1 + y)/y) dy/dx = (x − 1)/x

**Answer: dy/dx = y(x − 1)/[x(y + 1)].**

**16.** Find the derivative of f(x) = (1 + x)(1 + x²)(1 + x⁴)(1 + x⁸) and hence find f′(1).

*Solution.* log f(x) = log(1 + x) + log(1 + x²) + log(1 + x⁴) + log(1 + x⁸) (all factors positive for x > −1). Differentiating,

f′(x) = (1 + x)(1 + x²)(1 + x⁴)(1 + x⁸) [1/(1 + x) + 2x/(1 + x²) + 4x³/(1 + x⁴) + 8x⁷/(1 + x⁸)]

At x = 1: f(1) = 2 × 2 × 2 × 2 = 16 and the bracket is 1/2 + 2/2 + 4/2 + 8/2 = 1/2 + 1 + 2 + 4 = 15/2.

**Answer: f′(1) = 16 × 15/2 = 120.**

**17.** Differentiate (x² − 5x + 8)(x³ + 7x + 9) in three ways: (i) by the product rule (ii) by expanding the product (iii) by logarithmic differentiation. Check that all give the same answer.

*Solution.* Let y = (x² − 5x + 8)(x³ + 7x + 9).

(i) **Product rule:** dy/dx = (2x − 5)(x³ + 7x + 9) + (x² − 5x + 8)(3x² + 7)

= (2x⁴ − 5x³ + 14x² − 17x − 45) + (3x⁴ − 15x³ + 31x² − 35x + 56) = **5x⁴ − 20x³ + 45x² − 52x + 11**.

(ii) **Expanding first:** y = x⁵ + 7x³ + 9x² − 5x⁴ − 35x² − 45x + 8x³ + 56x + 72 = x⁵ − 5x⁴ + 15x³ − 26x² + 11x + 72. So dy/dx = **5x⁴ − 20x³ + 45x² − 52x + 11**.

(iii) **Logarithmic differentiation:** log y = log(x² − 5x + 8) + log(x³ + 7x + 9) (working with absolute values where a factor is negative gives the same result). Then

(1/y) dy/dx = (2x − 5)/(x² − 5x + 8) + (3x² + 7)/(x³ + 7x + 9)

dy/dx = (2x − 5)(x³ + 7x + 9) + (3x² + 7)(x² − 5x + 8), which is the expression in (i), equal to **5x⁴ − 20x³ + 45x² − 52x + 11**.

**Answer:** All three methods give **dy/dx = 5x⁴ − 20x³ + 45x² − 52x + 11**.

**18.** If u, v and w are functions of x, show that d/dx (u · v · w) = (du/dx) v · w + u · (dv/dx) · w + u · v · (dw/dx) in two ways: first by repeated use of the product rule, second by logarithmic differentiation.

*Solution.* Let y = u · v · w.

**Method 1 (product rule twice).** Treat y = u · (vw):

dy/dx = (du/dx)(vw) + u · d/dx (vw) = (du/dx) vw + u [(dv/dx) w + v (dw/dx)]

= (du/dx) v w + u (dv/dx) w + u v (dw/dx).

**Method 2 (logarithmic differentiation).** For positive u, v, w: log y = log u + log v + log w. Differentiate:

(1/y) dy/dx = (1/u) du/dx + (1/v) dv/dx + (1/w) dw/dx

Multiply by y = uvw:

dy/dx = uvw [(1/u) du/dx + (1/v) dv/dx + (1/w) dw/dx] = (du/dx) v w + u (dv/dx) w + u v (dw/dx).

**Hence proved** by both methods.

### Exercise 5.6

If x and y are connected parametrically by the equations in Q1–10, find dy/dx without eliminating the parameter.

**1.** x = 2at², y = at⁴

*Solution.* dx/dt = 4at, dy/dt = 4at³. dy/dx = 4at³/(4at). **Answer: dy/dx = t²** (t ≠ 0).

**2.** x = a cos θ, y = b cos θ

*Solution.* dx/dθ = −a sin θ, dy/dθ = −b sin θ. dy/dx = (−b sin θ)/(−a sin θ). **Answer: dy/dx = b/a** (sin θ ≠ 0).

**3.** x = sin t, y = cos 2t

*Solution.* dx/dt = cos t, dy/dt = −2 sin 2t = −4 sin t cos t. dy/dx = −4 sin t cos t/cos t. **Answer: dy/dx = −4 sin t** (cos t ≠ 0).

**4.** x = 4t, y = 4/t

*Solution.* dx/dt = 4, dy/dt = −4/t². dy/dx = (−4/t²)/4. **Answer: dy/dx = −1/t².**

**5.** x = cos θ − cos 2θ, y = sin θ − sin 2θ

*Solution.* dx/dθ = −sin θ + 2 sin 2θ, dy/dθ = cos θ − 2 cos 2θ.

**Answer: dy/dx = (cos θ − 2 cos 2θ)/(2 sin 2θ − sin θ).**

**6.** x = a(θ − sin θ), y = a(1 + cos θ)

*Solution.* dx/dθ = a(1 − cos θ), dy/dθ = −a sin θ.

dy/dx = −sin θ/(1 − cos θ) = −[2 sin(θ/2) cos(θ/2)]/[2 sin²(θ/2)] = −cos(θ/2)/sin(θ/2).

**Answer: dy/dx = −cot(θ/2).**

**7.** x = sin³t/√(cos 2t), y = cos³t/√(cos 2t)

*Solution.* Use the quotient rule, with d/dt √(cos 2t) = −sin 2t/√(cos 2t):

dx/dt = [3 sin²t cos t · √(cos 2t) + sin³t · sin 2t/√(cos 2t)]/cos 2t = [3 sin²t cos t cos 2t + sin³t sin 2t]/(cos 2t)^(3/2)

dy/dt = [−3 cos²t sin t · √(cos 2t) + cos³t · sin 2t/√(cos 2t)]/cos 2t = [−3 cos²t sin t cos 2t + cos³t sin 2t]/(cos 2t)^(3/2)

Divide, and write sin 2t = 2 sin t cos t:

dy/dx = [−3 cos²t sin t cos 2t + 2 cos⁴t sin t]/[3 sin²t cos t cos 2t + 2 sin⁴t cos t]

Cancel sin t cos t from every term:

dy/dx = [2 cos³t − 3 cos t cos 2t]/[3 sin t cos 2t + 2 sin³t]

Numerator: 2 cos³t − 3 cos t (2 cos²t − 1) = 3 cos t − 4 cos³t = −cos 3t.
Denominator: 3 sin t (1 − 2 sin²t) + 2 sin³t = 3 sin t − 4 sin³t = sin 3t.

**Answer: dy/dx = −cos 3t/sin 3t = −cot 3t.**

**8.** x = a(cos t + log tan(t/2)), y = a sin t

*Solution.* d/dt log tan(t/2) = [1/tan(t/2)] × sec²(t/2) × ½ = 1/[2 sin(t/2) cos(t/2)] = 1/sin t. So

dx/dt = a(−sin t + 1/sin t) = a(1 − sin²t)/sin t = a cos²t/sin t, and dy/dt = a cos t.

dy/dx = a cos t × sin t/(a cos²t) = sin t/cos t. **Answer: dy/dx = tan t.**

**9.** x = a sec θ, y = b tan θ

*Solution.* dx/dθ = a sec θ tan θ, dy/dθ = b sec²θ. dy/dx = b sec²θ/(a sec θ tan θ) = (b/a) sec θ/tan θ = (b/a) × (1/cos θ) × (cos θ/sin θ).

**Answer: dy/dx = (b/a) cosec θ.**

**10.** x = a(cos θ + θ sin θ), y = a(sin θ − θ cos θ)

*Solution.* dx/dθ = a(−sin θ + sin θ + θ cos θ) = aθ cos θ; dy/dθ = a(cos θ − cos θ + θ sin θ) = aθ sin θ.

**Answer: dy/dx = aθ sin θ/(aθ cos θ) = tan θ.**

**11.** If x = √(a^(sin⁻¹t)) and y = √(a^(cos⁻¹t)), show that dy/dx = −y/x.

*Solution.* x = a^((sin⁻¹t)/2) and y = a^((cos⁻¹t)/2). Using d/dt (a^g) = a^g · log a · g′:

dx/dt = a^((sin⁻¹t)/2) · log a · 1/(2√(1 − t²)) = x log a/(2√(1 − t²))

dy/dt = a^((cos⁻¹t)/2) · log a · (−1/(2√(1 − t²))) = −y log a/(2√(1 − t²))

dy/dx = (dy/dt)/(dx/dt) = −y/x. **Hence proved.**

(Quick check: xy = a^((sin⁻¹t + cos⁻¹t)/2) = a^(π/4), a constant; differentiating xy = constant gives y + x dy/dx = 0, the same result.)

### Exercise 5.7

Find the second order derivatives of the functions in Q1–10.

**1.** x² + 3x + 2

*Solution.* y′ = 2x + 3, y″ = 2. **Answer: d²y/dx² = 2.**

**2.** x²⁰

*Solution.* y′ = 20x¹⁹, y″ = 380x¹⁸. **Answer: 380x¹⁸.**

**3.** x · cos x

*Solution.* y′ = cos x − x sin x. y″ = −sin x − (sin x + x cos x) = −2 sin x − x cos x. **Answer: −(x cos x + 2 sin x).**

**4.** log x

*Solution.* y′ = 1/x, y″ = −1/x². **Answer: −1/x²** (x > 0).

**5.** x³ log x

*Solution.* y′ = 3x² log x + x³ · (1/x) = 3x² log x + x². y″ = 6x log x + 3x² · (1/x) + 2x = 6x log x + 5x. **Answer: x(5 + 6 log x).**

**6.** eˣ sin 5x

*Solution.* y′ = eˣ sin 5x + 5eˣ cos 5x = eˣ(sin 5x + 5 cos 5x).
y″ = eˣ(sin 5x + 5 cos 5x) + eˣ(5 cos 5x − 25 sin 5x) = eˣ(10 cos 5x − 24 sin 5x).

**Answer: 2eˣ(5 cos 5x − 12 sin 5x).**

**7.** e⁶ˣ cos 3x

*Solution.* y′ = 6e⁶ˣ cos 3x − 3e⁶ˣ sin 3x = e⁶ˣ(6 cos 3x − 3 sin 3x).
y″ = 6e⁶ˣ(6 cos 3x − 3 sin 3x) + e⁶ˣ(−18 sin 3x − 9 cos 3x) = e⁶ˣ(27 cos 3x − 36 sin 3x).

**Answer: 9e⁶ˣ(3 cos 3x − 4 sin 3x).**

**8.** tan⁻¹x

*Solution.* y′ = 1/(1 + x²) = (1 + x²)⁻¹. y″ = −(1 + x²)⁻² × 2x. **Answer: −2x/(1 + x²)².**

**9.** log(log x)

*Solution.* y′ = 1/(x log x) = (x log x)⁻¹. y″ = −(x log x)⁻² × d/dx (x log x) = −(log x + 1)/(x log x)².

**Answer: −(1 + log x)/(x log x)²**, x > 1.

**10.** sin(log x)

*Solution.* y′ = cos(log x)/x. By the quotient rule,

y″ = [x · (−sin(log x)) · (1/x) − cos(log x) · 1]/x² = −[sin(log x) + cos(log x)]/x².

**Answer: −[sin(log x) + cos(log x)]/x².**

**11.** If y = 5 cos x − 3 sin x, prove that d²y/dx² + y = 0.

*Solution.* y′ = −5 sin x − 3 cos x, y″ = −5 cos x + 3 sin x = −(5 cos x − 3 sin x) = −y. So **d²y/dx² + y = 0**. Hence proved.

**12.** If y = cos⁻¹x, find d²y/dx² in terms of y alone.

*Solution.* y′ = −1/√(1 − x²) = −(1 − x²)^(−1/2). Then

y″ = −(−½)(1 − x²)^(−3/2) × (−2x) = −x/(1 − x²)^(3/2)

Now x = cos y with y ∈ (0, π), so √(1 − x²) = sin y (positive). Hence

d²y/dx² = −cos y/sin³y = −(cos y/sin y) × (1/sin²y).

**Answer: d²y/dx² = −cot y · cosec²y.**

**13.** If y = 3 cos(log x) + 4 sin(log x), show that x² y₂ + x y₁ + y = 0.

*Solution.* y₁ = −3 sin(log x)/x + 4 cos(log x)/x, so x y₁ = −3 sin(log x) + 4 cos(log x).

Differentiate both sides with respect to x:

x y₂ + y₁ = −3 cos(log x)/x − 4 sin(log x)/x = −[3 cos(log x) + 4 sin(log x)]/x = −y/x

Multiply by x: x² y₂ + x y₁ = −y, that is, **x² y₂ + x y₁ + y = 0**. Hence proved.

**14.** If y = Ae^(mx) + Be^(nx), show that d²y/dx² − (m + n) dy/dx + mny = 0.

*Solution.* y′ = mAe^(mx) + nBe^(nx), y″ = m²Ae^(mx) + n²Be^(nx). Then

y″ − (m + n)y′ + mny = Ae^(mx)[m² − (m + n)m + mn] + Be^(nx)[n² − (m + n)n + mn]

= Ae^(mx)[m² − m² − mn + mn] + Be^(nx)[n² − mn − n² + mn] = **0**. Hence proved.

**15.** If y = 500e⁷ˣ + 600e⁻⁷ˣ, show that d²y/dx² = 49y.

*Solution.* y′ = 3500e⁷ˣ − 4200e⁻⁷ˣ, y″ = 24500e⁷ˣ + 29400e⁻⁷ˣ = 49(500e⁷ˣ + 600e⁻⁷ˣ) = 49y. **Hence proved.**

**16.** If eʸ(x + 1) = 1, show that d²y/dx² = (dy/dx)².

*Solution.* eʸ = 1/(x + 1), so y = −log(x + 1). Then dy/dx = −1/(x + 1) and d²y/dx² = 1/(x + 1)².

(dy/dx)² = 1/(x + 1)² = d²y/dx². **Hence proved.**

**17.** If y = (tan⁻¹x)², show that (x² + 1)² y₂ + 2x(x² + 1) y₁ = 2.

*Solution.* y₁ = 2 tan⁻¹x/(1 + x²), so (1 + x²) y₁ = 2 tan⁻¹x. Differentiate both sides:

(1 + x²) y₂ + 2x y₁ = 2/(1 + x²)

Multiply by (1 + x²): **(x² + 1)² y₂ + 2x(x² + 1) y₁ = 2.** Hence proved.

### Miscellaneous Exercise on Chapter 5

Differentiate the functions in Q1–11 with respect to x.

**1.** (3x² − 9x + 5)⁹

*Solution.* By the chain rule, dy/dx = 9(3x² − 9x + 5)⁸ × (6x − 9) = 9(3x² − 9x + 5)⁸ × 3(2x − 3).

**Answer: 27(3x² − 9x + 5)⁸(2x − 3).**

**2.** sin³x + cos⁶x

*Solution.* dy/dx = 3 sin²x cos x + 6 cos⁵x (−sin x) = 3 sin²x cos x − 6 cos⁵x sin x.

**Answer: 3 sin x cos x (sin x − 2 cos⁴x).**

**3.** (5x)^(3 cos 2x)

*Solution.* Let y = (5x)^(3 cos 2x), x > 0. Then log y = 3 cos 2x · log 5x, and

(1/y) dy/dx = −6 sin 2x · log 5x + 3 cos 2x · (5/5x) = 3 cos 2x/x − 6 sin 2x log 5x

**Answer: dy/dx = (5x)^(3 cos 2x) [3 cos 2x/x − 6 sin 2x · log 5x].**

**4.** sin⁻¹(x√x), 0 ≤ x ≤ 1

*Solution.* y = sin⁻¹(x^(3/2)). Then

dy/dx = [1/√(1 − (x^(3/2))²)] × (3/2) x^(1/2) = (3/2)√x/√(1 − x³)

**Answer: dy/dx = (3/2) √(x/(1 − x³))**, for 0 ≤ x < 1 (at x = 1 the derivative does not exist).

**5.** cos⁻¹(x/2)/√(2x + 7), −2 < x < 2

*Solution.* By the quotient rule, with d/dx cos⁻¹(x/2) = −1/√(1 − x²/4) × ½ = −1/√(4 − x²) and d/dx √(2x + 7) = 1/√(2x + 7):

dy/dx = [−√(2x + 7)/√(4 − x²) − cos⁻¹(x/2) · 1/√(2x + 7)]/(2x + 7)

**Answer: dy/dx = −[1/(√(4 − x²) · √(2x + 7)) + cos⁻¹(x/2)/(2x + 7)^(3/2)].**

**6.** cot⁻¹[(√(1 + sin x) + √(1 − sin x))/(√(1 + sin x) − √(1 − sin x))], 0 < x < π/2

*Solution.* Write 1 ± sin x as perfect squares: 1 + sin x = (cos(x/2) + sin(x/2))² and 1 − sin x = (cos(x/2) − sin(x/2))². For 0 < x < π/2 we have 0 < x/2 < π/4, so cos(x/2) > sin(x/2) > 0, and

√(1 + sin x) = cos(x/2) + sin(x/2), √(1 − sin x) = cos(x/2) − sin(x/2)

The fraction becomes [2 cos(x/2)]/[2 sin(x/2)] = cot(x/2). Since x/2 ∈ (0, π/4) ⊂ (0, π), y = cot⁻¹(cot(x/2)) = x/2.

**Answer: dy/dx = 1/2.**

**7.** (log x)^(log x), x > 1

*Solution.* log y = log x · log(log x). Differentiating,

(1/y) dy/dx = (1/x) log(log x) + log x · 1/(x log x) = (1/x)[1 + log(log x)]

**Answer: dy/dx = (log x)^(log x) · [1 + log(log x)]/x.**

**8.** cos(a cos x + b sin x), for constants a and b

*Solution.* dy/dx = −sin(a cos x + b sin x) × (−a sin x + b cos x).

**Answer: dy/dx = (a sin x − b cos x) sin(a cos x + b sin x).**

**9.** (sin x − cos x)^(sin x − cos x), π/4 < x < 3π/4

*Solution.* In this interval sin x > cos x, so the base is positive. log y = (sin x − cos x) log(sin x − cos x). Differentiating,

(1/y) dy/dx = (cos x + sin x) log(sin x − cos x) + (sin x − cos x) · (cos x + sin x)/(sin x − cos x) = (cos x + sin x)[1 + log(sin x − cos x)]

**Answer: dy/dx = (sin x − cos x)^(sin x − cos x) (cos x + sin x)(1 + log(sin x − cos x)).**

**10.** xˣ + xᵃ + aˣ + aᵃ, for a > 0 and x > 0

*Solution.* d/dx (xˣ) = xˣ(1 + log x) (log differentiation); d/dx (xᵃ) = a xᵃ⁻¹ (power rule, a constant); d/dx (aˣ) = aˣ log a; aᵃ is a constant, so its derivative is 0.

**Answer: dy/dx = xˣ(1 + log x) + a xᵃ⁻¹ + aˣ log a.**

**11.** x^(x² − 3) + (x − 3)^(x²), x > 3

*Solution.* Let u = x^(x² − 3) and v = (x − 3)^(x²).

- log u = (x² − 3) log x: (1/u) du/dx = 2x log x + (x² − 3)/x.
- log v = x² log(x − 3): (1/v) dv/dx = 2x log(x − 3) + x²/(x − 3).

**Answer: dy/dx = x^(x² − 3) [(x² − 3)/x + 2x log x] + (x − 3)^(x²) [x²/(x − 3) + 2x log(x − 3)].**

**12.** Find dy/dx if y = 12(1 − cos t) and x = 10(t − sin t), −π/2 < t < π/2.

*Solution.* dx/dt = 10(1 − cos t), dy/dt = 12 sin t. So

dy/dx = 12 sin t/[10(1 − cos t)] = (6/5) × [2 sin(t/2) cos(t/2)]/[2 sin²(t/2)]

**Answer: dy/dx = (6/5) cot(t/2)** (t ≠ 0).

**13.** Find dy/dx if y = sin⁻¹x + sin⁻¹√(1 − x²), 0 < x < 1.

*Solution.* Put x = sin θ with θ ∈ (0, π/2). Then √(1 − x²) = cos θ = sin(π/2 − θ), and π/2 − θ ∈ (0, π/2), so sin⁻¹√(1 − x²) = π/2 − θ. Hence y = θ + π/2 − θ = π/2, a constant.

**Answer: dy/dx = 0.**

(Directly: dy/dx = 1/√(1 − x²) + [1/√(1 − (1 − x²))] × (−x/√(1 − x²)) = 1/√(1 − x²) − (1/x)(x/√(1 − x²)) = 0, using √(x²) = x for x > 0.)

**14.** If x√(1 + y) + y√(1 + x) = 0 for −1 < x < 1, prove that dy/dx = −1/(1 + x)².

*Solution.* x√(1 + y) = −y√(1 + x). Squaring: x²(1 + y) = y²(1 + x), so x² − y² + x²y − xy² = 0, that is,

(x − y)(x + y) + xy(x − y) = 0, or (x − y)(x + y + xy) = 0.

If x = y, the given equation becomes 2x√(1 + x) = 0, which holds only at x = 0, so x = y does not give a function on (−1, 1). Hence x + y + xy = 0, so y(1 + x) = −x and

y = −x/(1 + x)

(Check: then 1 + y = 1/(1 + x) and x√(1 + y) + y√(1 + x) = x/√(1 + x) − x/√(1 + x) = 0 ✔.) Differentiating by the quotient rule:

dy/dx = −[(1 + x) · 1 − x · 1]/(1 + x)² = **−1/(1 + x)²**. Hence proved.

**15.** If (x − a)² + (y − b)² = c² for some c > 0, prove that [1 + (dy/dx)²]^(3/2)/(d²y/dx²) is a constant independent of a and b.

*Solution.* Differentiate the equation: 2(x − a) + 2(y − b) dy/dx = 0, so

dy/dx = −(x − a)/(y − b), (y ≠ b)

Differentiate again (quotient rule):

d²y/dx² = −[(y − b) − (x − a) dy/dx]/(y − b)² = −[(y − b) + (x − a)²/(y − b)]/(y − b)² = −[(y − b)² + (x − a)²]/(y − b)³ = −c²/(y − b)³

Also 1 + (dy/dx)² = [(y − b)² + (x − a)²]/(y − b)² = c²/(y − b)², so [1 + (dy/dx)²]^(3/2) = c³/|y − b|³.

Therefore

[1 + (dy/dx)²]^(3/2)/(d²y/dx²) = [c³/|y − b|³] × [−(y − b)³/c²] = −c × (y − b)³/|y − b|³

This is **−c** on the upper half of the circle (y > b), and c on the lower half (y < b). Either way its value depends only on c (the radius), **not on a or b**. Hence proved. (The book's answer, taking (y − b)³ as positive, is −c.)

**16.** If cos y = x cos(a + y), with cos a ≠ ±1, prove that dy/dx = cos²(a + y)/sin a.

*Solution.* Here x = cos y/cos(a + y). Differentiate with respect to y:

dx/dy = [−sin y cos(a + y) + cos y sin(a + y)]/cos²(a + y) = sin((a + y) − y)/cos²(a + y) = sin a/cos²(a + y)

(using sin(A − B) = sin A cos B − cos A sin B). Since cos a ≠ ±1, sin a ≠ 0, so dx/dy ≠ 0 and

**dy/dx = 1/(dx/dy) = cos²(a + y)/sin a.** Hence proved.

**17.** If x = a(cos t + t sin t) and y = a(sin t − t cos t), find d²y/dx².

*Solution.* dx/dt = a(−sin t + sin t + t cos t) = at cos t, and dy/dt = a(cos t − cos t + t sin t) = at sin t. So

dy/dx = (at sin t)/(at cos t) = tan t

Now differentiate dy/dx with respect to x, using the chain rule through t:

d²y/dx² = d/dt (tan t) × dt/dx = sec²t × 1/(at cos t)

**Answer: d²y/dx² = sec³t/(at)**, 0 < t < π/2.

**18.** If f(x) = |x|³, show that f″(x) exists for all real x and find it.

*Solution.* f(x) = x³ for x ≥ 0 and f(x) = −x³ for x < 0.

*First derivative.* For x > 0, f′(x) = 3x²; for x < 0, f′(x) = −3x². At x = 0:

f′(0) = lim (h→0) [f(h) − f(0)]/h = lim (h→0) |h|³/h = lim (h→0) h|h| = 0 (from both sides).

So f′(x) = 3x² for x ≥ 0 and −3x² for x < 0, that is, **f′(x) = 3x|x|** for all x.

*Second derivative.* For x > 0, f″(x) = 6x; for x < 0, f″(x) = −6x. At x = 0:

f″(0) = lim (h→0) [f′(h) − f′(0)]/h = lim (h→0) 3h|h|/h = lim (h→0) 3|h| = 0 (from both sides).

So f″ exists at every real x. **Answer: f″(x) = 6x for x ≥ 0 and −6x for x < 0, that is, f″(x) = 6|x|.**

**19.** Using sin(A + B) = sin A cos B + cos A sin B and differentiation, obtain the sum formula for cosines.

*Solution.* Fix B and let A = x vary. Then for all x,

sin(x + B) = sin x cos B + cos x sin B

Differentiate both sides with respect to x (B is a constant):

cos(x + B) · 1 = cos x cos B − sin x sin B

Since this holds for every x, put x = A: **cos(A + B) = cos A cos B − sin A sin B**, the sum formula for cosines.

**20.** Does there exist a function which is continuous everywhere but not differentiable at exactly two points? Justify your answer.

*Solution.* **Yes.** Take f(x) = |x − 1| + |x − 2|.

- **Continuous everywhere:** |x − 1| and |x − 2| are continuous everywhere (composites of polynomials with |·|), so their sum is continuous (Theorem 1).
- **The formula piece by piece:** f(x) = 3 − 2x for x < 1; f(x) = 1 for 1 ≤ x ≤ 2; f(x) = 2x − 3 for x > 2. On each open piece f is a polynomial, so it is differentiable at every x other than 1 and 2.
- **At x = 1:** Lf′(1) = −2 (slope of 3 − 2x) and Rf′(1) = 0 (slope of the constant 1). Unequal: not differentiable.
- **At x = 2:** Lf′(2) = 0 and Rf′(2) = 2 (slope of 2x − 3). Unequal: not differentiable.

So f is continuous everywhere and fails to be differentiable at exactly two points, x = 1 and x = 2.

**21.** If

```
y = | f(x)  g(x)  h(x) |
    |  l     m     n   |
    |  a     b     c   |
```

where l, m, n, a, b, c are constants, prove that

```
dy/dx = | f′(x)  g′(x)  h′(x) |
        |  l      m      n    |
        |  a      b      c    |
```

*Solution.* Expand the determinant along the first row:

y = f(x)(mc − nb) − g(x)(lc − na) + h(x)(lb − ma)

The brackets are constants. Differentiate:

dy/dx = f′(x)(mc − nb) − g′(x)(lc − na) + h′(x)(lb − ma)

This is exactly the expansion, along the first row, of the determinant with first row f′(x), g′(x), h′(x) and the same second and third rows. **Hence proved.**

**22.** If y = e^(a cos⁻¹x), −1 ≤ x ≤ 1, show that (1 − x²) d²y/dx² − x dy/dx − a²y = 0.

*Solution.* dy/dx = e^(a cos⁻¹x) × a × (−1/√(1 − x²)) = −ay/√(1 − x²) (for −1 < x < 1).

So √(1 − x²) · dy/dx = −ay. Differentiate both sides with respect to x:

√(1 − x²) · d²y/dx² + dy/dx · (−x/√(1 − x²)) = −a dy/dx

Multiply through by √(1 − x²):

(1 − x²) d²y/dx² − x dy/dx = −a √(1 − x²) · dy/dx = −a(−ay) = a²y

Hence **(1 − x²) d²y/dx² − x dy/dx − a²y = 0**. Hence proved.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** Find the values of a and b for which f(x) = x² for x ≤ 1 and f(x) = ax + b for x > 1 is differentiable at x = 1.

::: solve
Step: A differentiable function must be continuous, so first match the limits at x = 1: f(1) = 1 and the right hand limit is a + b, so a + b = 1.
Step: Left hand derivative at 1: the slope of x², which is 2x = 2. Right hand derivative: the slope of ax + b, which is a.
Step: Differentiability needs Lf′(1) = Rf′(1), so a = 2.
Step: Then b = 1 − a = −1. Check: f(x) = 2x − 1 for x > 1 meets x² at (1, 1) with the same slope 2.
Answer: For f to be differentiable at x = 1 it must first be continuous there. The value and the left hand limit are both 1² = 1, and the right hand limit is a + b, so a + b = 1. Next, the left hand derivative is the slope of x² at 1, which is 2, and the right hand derivative is the slope of the line ax + b, which is a. Equating them gives a = 2, and then b = 1 − 2 = −1. So a = 2 and b = −1; the line y = 2x − 1 is in fact the tangent to y = x² at (1, 1).
:::

**Q2.** If y = log(x + √(x² + 1)), prove that (x² + 1) d²y/dx² + x dy/dx = 0.

::: solve
Step: By the chain rule, dy/dx = [1/(x + √(x² + 1))] × [1 + x/√(x² + 1)].
Step: The second bracket is (√(x² + 1) + x)/√(x² + 1), which cancels with the first, so dy/dx = 1/√(x² + 1).
Step: Clear the root: √(x² + 1) · dy/dx = 1. Differentiate: √(x² + 1) · d²y/dx² + (x/√(x² + 1)) · dy/dx = 0.
Step: Multiply by √(x² + 1) to get (x² + 1) d²y/dx² + x dy/dx = 0.
Answer: Using the chain rule, dy/dx = [1/(x + √(x² + 1))] × [1 + x/√(x² + 1)]. The second factor equals (√(x² + 1) + x)/√(x² + 1), which cancels with the first factor, leaving dy/dx = 1/√(x² + 1). So √(x² + 1) · dy/dx = 1. Differentiating this with the product rule gives √(x² + 1) · d²y/dx² + [x/√(x² + 1)] · dy/dx = 0. Multiplying throughout by √(x² + 1) gives (x² + 1) d²y/dx² + x dy/dx = 0, which is the required result.
:::

### Long answer question (5 marks)

**Q3.** A curve is given by x = a(θ − sin θ), y = a(1 − cos θ), where a > 0 and 0 < θ < 2π. (a) Find dy/dx and show that it equals cot(θ/2). (b) Find d²y/dx² and its value at θ = π/2. (c) At which point of this range is the tangent horizontal?

::: solve
Step: dx/dθ = a(1 − cos θ) and dy/dθ = a sin θ; both are valid and dx/dθ ≠ 0 for 0 < θ < 2π.
Step: dy/dx = sin θ/(1 − cos θ) = [2 sin(θ/2) cos(θ/2)]/[2 sin²(θ/2)] = cot(θ/2).
Step: d²y/dx² = d/dθ (cot(θ/2)) ÷ dx/dθ = [−½ cosec²(θ/2)]/[2a sin²(θ/2)] = −1/(4a sin⁴(θ/2)).
Step: At θ = π/2: sin(π/4) = 1/√2, so sin⁴(π/4) = 1/4 and d²y/dx² = −1/a.
Step: Horizontal tangent needs dy/dx = 0: cot(θ/2) = 0, so θ/2 = π/2, θ = π, giving the point (aπ, 2a).
Answer: (a) Differentiating with respect to the parameter, dx/dθ = a(1 − cos θ) and dy/dθ = a sin θ. For 0 < θ < 2π, cos θ ≠ 1, so dx/dθ ≠ 0 and dy/dx = (dy/dθ)/(dx/dθ) = sin θ/(1 − cos θ). Using sin θ = 2 sin(θ/2) cos(θ/2) and 1 − cos θ = 2 sin²(θ/2), this simplifies to cos(θ/2)/sin(θ/2) = cot(θ/2).
Answer: (b) The second derivative is not the ratio of second derivatives in θ. Instead, d²y/dx² = [d/dθ (dy/dx)] ÷ (dx/dθ). Here d/dθ cot(θ/2) = −½ cosec²(θ/2), and dx/dθ = a(1 − cos θ) = 2a sin²(θ/2). So d²y/dx² = −½ cosec²(θ/2)/(2a sin²(θ/2)) = −1/(4a sin⁴(θ/2)). At θ = π/2, sin(π/4) = 1/√2, so sin⁴(π/4) = 1/4 and d²y/dx² = −1/(4a × 1/4) = −1/a. It is negative, so the curve bends downwards there.
Answer: (c) The tangent is horizontal where dy/dx = 0, that is, cot(θ/2) = 0. With 0 < θ/2 < π this happens only at θ/2 = π/2, so θ = π. Then x = a(π − 0) = aπ and y = a(1 − (−1)) = 2a. So the tangent is horizontal at the highest point (aπ, 2a) of this arch of the curve (a cycloid).
:::

## Practice questions

1. (1 mark) Differentiate e^(3 log x) with respect to x, for x > 0.
2. (1 mark) Find k so that f(x) = (sin x)/x for x ≠ 0, f(0) = k, is continuous at x = 0.
3. (2 marks) Differentiate sin⁻¹(3x − 4x³) with respect to x, for −1/2 < x < 1/2.
4. (2 marks) If x² + y² = 25, find dy/dx at the point (3, 4).
5. (2 marks) Show that f(x) = |x − 2| is continuous but not differentiable at x = 2.
6. (3 marks) Find dy/dx if y = x^(1/x), x > 0.
7. (3 marks) If x = eᵗ cos t and y = eᵗ sin t, find dy/dx and its value at t = 0.
8. (3 marks) If y = eˣ cos x, prove that d²y/dx² − 2 dy/dx + 2y = 0.
9. (5 marks) Find the value of a for which the following function is continuous at x = 0: f(x) = (1 − cos 4x)/x² for x < 0; f(0) = a; f(x) = √x/(√(16 + √x) − 4) for x > 0.
10. (Case-based, 4 marks) A particle moves along a straight line so that its distance from a fixed point O after t seconds is s(t) = t³ − 6t² + 9t metres.
(a) Find its velocity ds/dt at t = 2 s. (1)
(b) Find its acceleration d²s/dt² at t = 2 s. (1)
(c) Find the times at which the particle is momentarily at rest, and its acceleration at those times. (2)

### Answers

1. For x > 0, e^(3 log x) = e^(log x³) = x³, so the derivative is **3x²**.
2. lim (x→0) (sin x)/x = 1, so continuity needs **k = 1**.
3. Put x = sin θ, θ ∈ (−π/6, π/6); then 3x − 4x³ = sin 3θ with 3θ ∈ (−π/2, π/2), so y = 3θ = 3 sin⁻¹x and **dy/dx = 3/√(1 − x²)**.
4. 2x + 2y dy/dx = 0, so dy/dx = −x/y = **−3/4** at (3, 4).
5. f(2) = 0 and both one-sided limits are 0, so f is continuous at 2. Lf′(2) = lim (h→0⁻) |h|/h = −1 and Rf′(2) = lim (h→0⁺) |h|/h = 1. These differ, so **f is not differentiable at 2**.
6. log y = (log x)/x, so (1/y) dy/dx = (1 − log x)/x². **dy/dx = x^(1/x) (1 − log x)/x².**
7. dx/dt = eᵗ(cos t − sin t), dy/dt = eᵗ(sin t + cos t), so **dy/dx = (cos t + sin t)/(cos t − sin t)** (= tan(π/4 + t)). At t = 0, **dy/dx = 1**.
8. y′ = eˣ(cos x − sin x), y″ = eˣ(cos x − sin x) + eˣ(−sin x − cos x) = −2eˣ sin x. Then y″ − 2y′ + 2y = −2eˣ sin x − 2eˣ cos x + 2eˣ sin x + 2eˣ cos x = **0**.
9. LHL = lim (x→0⁻) (1 − cos 4x)/x² = lim 2 sin²2x/x² = lim 8 (sin 2x/2x)² = 8. RHL: multiply by the conjugate, √x/(√(16 + √x) − 4) = √x(√(16 + √x) + 4)/(16 + √x − 16) = √(16 + √x) + 4 → 4 + 4 = 8. Both are 8, so continuity needs **a = 8**.
10. (a) ds/dt = 3t² − 12t + 9; at t = 2 it is 12 − 24 + 9 = **−3 m/s** (moving back towards O). (b) d²s/dt² = 6t − 12; at t = 2 it is **0 m/s²**. (c) At rest when 3t² − 12t + 9 = 0, that is, t² − 4t + 3 = 0, so **t = 1 s and t = 3 s**. Acceleration: at t = 1, 6 − 12 = **−6 m/s²**; at t = 3, 18 − 12 = **6 m/s²**.
