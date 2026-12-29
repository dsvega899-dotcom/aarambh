---
title: Differential Equations
chapter: 9
summary: What a differential equation is, its order and degree, general and particular solutions and how to verify them, and the three methods for first order, first degree equations: separation of variables, homogeneous equations (substitution y = vx or x = vy) and linear equations dy/dx + Py = Q or dx/dy + P₁x = Q₁ (integrating factor), with applications to curves, growth and compound interest. NCERT Class 12 Mathematics, Chapter 9, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Mathematics Part II, Class 12, Chapter 9, current rationalised book), in book order:

- ✅ 9.1 Introduction · equations involving derivatives · where differential equations are used
- ✅ 9.2 Basic Concepts · definition · ordinary and partial differential equations · notation y′, y″, y‴, yₙ · 9.2.1 Order of a differential equation · 9.2.2 Degree of a differential equation (defined only for equations polynomial in the derivatives) · Example 1
- ✅ 9.3 General and Particular Solutions of a Differential Equation · solution, general solution (arbitrary constants), particular solution · y = a sin(x + b) and 2 sin(x + π/4) for y″ + y = 0 · Examples 2–3
- ✅ 9.4 Methods of Solving First Order, First Degree Differential Equations · 9.4.1 Differential equations with variables separable (Examples 4–9, including compound interest) · 9.4.2 Homogeneous differential equations (homogeneous functions, degree, y = vx and x = vy; Examples 10–13) · 9.4.3 Linear differential equations (integrating factor, both forms; Examples 14–18)
- ✅ Miscellaneous Examples 19–22
- ✅ Summary · Historical Note
- ✅ All NCERT exercise questions solved (Exercise 9.1, 9.2, 9.3, 9.4, 9.5, Miscellaneous Exercise on Chapter 9)

> **CBSE 2026-27:** This chapter is part of **Unit III Calculus** (35 marks for the whole unit). The syllabus covers: **definition, order and degree, general and particular solutions** of a differential equation; solution by the method of **separation of variables**; solutions of **homogeneous** differential equations of first order and first degree; and solutions of **linear** differential equations of the type **dy/dx + Py = Q**, where P and Q are functions of x or constants, and **dx/dy + Px = Q**, where P and Q are functions of y or constants. The section **"Formation of a differential equation whose general solution is given"** (with its exercise and the related examples and miscellaneous questions) was removed in the 2023 rationalisation and is not examined.

## 9.1 Introduction

In earlier chapters you learnt to differentiate functions and, in Chapter 7, to integrate them. For instance, if

dy/dx = g(x),

then y = ∫ g(x) dx = G(x) + C, where G is an antiderivative of g and C is an arbitrary constant. An equation such as dy/dx = g(x), which contains a **derivative** of an unknown function, is called a **differential equation**. Solving it means finding the unknown function.

Differential equations are one of the main languages of science. Whenever we know how fast something changes (its rate of change) and want to know the quantity itself, we get a differential equation: the growth of money in a bank, the growth of bacteria or population, radioactive decay, cooling of a body, motion of a particle, the shape of a curve whose slope is known, and so on. They are used in physics, chemistry, biology, geology, economics and many other subjects.

In this chapter we study:

- the basic ideas: order, degree, general and particular solutions;
- three methods for solving differential equations of **first order and first degree**: separation of variables, homogeneous equations and linear equations;
- some applications.

## 9.2 Basic Concepts

Equations you have met so far, such as

x² − 3x + 3 = 0, sin x + cos x = 0, x + y = 7,

contain only the variables themselves. Now look at

**x (dy/dx) + y = 0**

This equation contains the variables x and y **and** the derivative dy/dx of y with respect to x. It is a differential equation.

**Definition.** An equation involving the **derivative(s)** of a dependent variable with respect to one or more independent variables is called a **differential equation**.

- If the derivatives are with respect to **only one** independent variable, it is an **ordinary differential equation**. Example: 2 d²y/dx² + (dy/dx)³ = 0.
- If the derivatives are with respect to more than one independent variable (partial derivatives), it is a **partial differential equation**. These are beyond our syllabus.

In this chapter "differential equation" always means an **ordinary** differential equation.

**Notation.** We write

dy/dx = y′, d²y/dx² = y″, d³y/dx³ = y‴.

For higher derivatives so many dashes are clumsy, so the n-th derivative dⁿy/dxⁿ is written as **yₙ** (for example y₄ = d⁴y/dx⁴).

### 9.2.1 Order of a differential equation

**Definition.** The **order** of a differential equation is the order of the **highest order derivative** of the dependent variable (with respect to the independent variable) that occurs in the equation.

| Equation | Highest derivative | Order |
|---|---|---|
| dy/dx = eˣ | dy/dx | 1 |
| d²y/dx² + y = 0 | d²y/dx² | 2 |
| d³y/dx³ + x²(d²y/dx²)³ = 0 | d³y/dx³ | 3 |

The order of a differential equation is always a **positive integer**.

### 9.2.2 Degree of a differential equation

The degree is defined only when the equation is a **polynomial equation in its derivatives** y′, y″, y‴, … . (It does not matter how y or x appear; only the derivatives must occur as positive integer powers, not inside sin, cos, e^( ), log, square roots and so on.)

Consider:

(a) d³y/dx³ + 2(d²y/dx²)² − dy/dx + y = 0

(b) (dy/dx)² + (dy/dx) − sin²y = 0

(c) dy/dx + sin(dy/dx) = 0

Equation (a) is a polynomial in y‴, y″ and y′. Equation (b) is a polynomial in y′ (the term sin²y does not matter, because y itself is not a derivative). Equation (c) is **not** a polynomial in y′, because of the term sin(dy/dx), so its degree is **not defined**.

**Definition.** If a differential equation is a polynomial equation in its derivatives, its **degree** is the **highest power** (positive integer only) of the **highest order derivative** occurring in it.

So (a) has order 3 and degree 1 (the power of y‴ is 1), (b) has order 1 and degree 2, and the degree of (c) is not defined.

**Note.** The order and the degree (if defined) of a differential equation are always **positive integers**.

**How to find order and degree:**

1. Find the highest order derivative: that gives the **order**.
2. Check that every derivative appears only with positive integer powers (clear fractional powers or radicals first if possible). If a derivative is inside sin, cos, tan, e^( ), log etc., the **degree is not defined**.
3. Otherwise the power of the highest order derivative is the **degree**.

**Example 1.** Find the order and degree, if defined, of each differential equation:

(i) dy/dx − cos x = 0

(ii) xy (d²y/dx²) + x(dy/dx)² − y (dy/dx) = 0

(iii) y‴ + y² + e^(y′) = 0

*Solution.*

(i) The highest derivative is dy/dx, so the **order is 1**. The equation is a polynomial in y′ and the highest power of y′ is 1, so the **degree is 1**.

(ii) The highest derivative is d²y/dx², so the **order is 2**. The equation is a polynomial in y″ and y′; the power of y″ is 1, so the **degree is 1**. (The square on dy/dx does not matter, since dy/dx is not the highest order derivative.)

(iii) The highest derivative is y‴, so the **order is 3**. The term e^(y′) is not a polynomial in y′, so the **degree is not defined**.

*Now try Exercise 9.1 (solutions below).*

## 9.3 General and Particular Solutions of a Differential Equation

For an ordinary equation such as x² + 1 = 0, a solution is a **number** that satisfies it. For a differential equation, a solution is a **function**.

**Definition.** A function y = φ(x) is a **solution** of a differential equation if, when y and its derivatives are replaced by φ(x) and its derivatives, the equation is satisfied (both sides become identically equal).

**Illustration.** Consider

d²y/dx² + y = 0.

Try y = φ(x) = a sin(x + b), where a, b ∈ ℝ. Then φ′(x) = a cos(x + b) and φ″(x) = −a sin(x + b). So

φ″(x) + φ(x) = −a sin(x + b) + a sin(x + b) = 0.

The equation is satisfied, so y = a sin(x + b) is a solution, **for every choice of a and b**. If we choose a = 2 and b = π/4, we get

y = φ₁(x) = 2 sin(x + π/4),

which is also a solution.

- A solution that contains **arbitrary constants** (also called parameters; here a and b) is called the **general solution** (or primitive). Normally the general solution of an equation of order n contains **n** arbitrary constants.
- A solution **free from arbitrary constants**, obtained by giving particular values to the constants, is called a **particular solution**. Here y = 2 sin(x + π/4) is a particular solution.

The values of the constants are usually fixed by extra information, called **initial conditions** or **boundary conditions**, such as "y = 1 when x = 0" or "the curve passes through (1, 2)".

![The general solution y³ = 3x² + C of dy/dx = 2x/y² is a family of curves, one for each C (grey); the particular solution y³ = 3x² + 15 (blue) is the one that passes through (−2, 3)](diagrams/c12-maths/ch09-solution-family.svg)

Geometrically, the general solution is a **family of curves**; a particular solution is **one member** of the family (see Example 8 for the curves in the figure).

**To verify that a function is a solution:** differentiate it as many times as the order of the equation, substitute into the left side (and right side), and simplify until both sides agree.

**Example 2.** Verify that y = e^(−3x) is a solution of d²y/dx² + dy/dx − 6y = 0.

*Solution.* y = e^(−3x), so dy/dx = −3e^(−3x) and d²y/dx² = 9e^(−3x).

LHS = 9e^(−3x) + (−3e^(−3x)) − 6e^(−3x) = (9 − 3 − 6)e^(−3x) = 0 = RHS.

So **y = e^(−3x) is a solution** of the given equation.

**Example 3.** Verify that y = a cos x + b sin x, where a, b ∈ ℝ, is a solution of d²y/dx² + y = 0.

*Solution.* y = a cos x + b sin x, so dy/dx = −a sin x + b cos x and

d²y/dx² = −a cos x − b sin x.

LHS = (−a cos x − b sin x) + (a cos x + b sin x) = 0 = RHS.

So the given function is a solution. (It has two arbitrary constants and the equation has order 2, so it is the general solution.)

*Now try Exercise 9.2 (solutions below).*

## 9.4 Methods of Solving First Order, First Degree Differential Equations

A differential equation of **first order and first degree** can be written as

**dy/dx = F(x, y)**

(or as dx/dy = G(x, y)). We study three types: equations with **variables separable**, **homogeneous** equations and **linear** equations.

![Flowchart: for dy/dx = F(x, y), test whether it can be written as g(x)·h(y) (variables separable), whether F is homogeneous of degree 0 (put y = vx), or whether it is linear dy/dx + Py = Q (use the integrating factor)](diagrams/c12-maths/ch09-method-flowchart.svg)

### 9.4.1 Differential equations with variables separable

If F(x, y) can be written as a product **g(x) · h(y)**, where g is a function of x only and h is a function of y only, then the equation

dy/dx = h(y) · g(x)

is said to have **variables separable**. If h(y) ≠ 0, we can bring all the y's to one side and all the x's to the other:

(1/h(y)) dy = g(x) dx.

Integrating both sides,

∫ (1/h(y)) dy = ∫ g(x) dx,

that is **H(y) = G(x) + C**, where H(y) and G(x) are antiderivatives of 1/h(y) and g(x), and C is an arbitrary constant. This is the general solution. (Only **one** constant is needed: constants from the two sides combine into one.)

**Example 4.** Find the general solution of dy/dx = (x + 1)/(2 − y), y ≠ 2.

*Solution.* Separating the variables: (2 − y) dy = (x + 1) dx.

Integrating: ∫(2 − y) dy = ∫(x + 1) dx

2y − y²/2 = x²/2 + x + C₁

Multiplying by 2: 4y − y² = x² + 2x + 2C₁, that is

**x² + y² + 2x − 4y + C = 0**, where C = 2C₁ is an arbitrary constant.

This is the general solution (a family of circles centred at (−1, 2)).

**Example 5.** Find the general solution of dy/dx = (1 + y²)/(1 + x²).

*Solution.* 1 + y² is never 0, so we may divide by it:

dy/(1 + y²) = dx/(1 + x²)

Integrating: **tan⁻¹y = tan⁻¹x + C**, the general solution.

**Example 6.** Find the particular solution of dy/dx = −4xy², given that y = 1 when x = 0.

*Solution.* For y ≠ 0, separate the variables: dy/y² = −4x dx.

Integrating: ∫ y⁻² dy = −4 ∫ x dx

−1/y = −2x² + C, so y = 1/(2x² − C).

Put x = 0, y = 1: 1 = 1/(0 − C), so C = −1.

**Particular solution: y = 1/(2x² + 1).**

**Example 7.** Find the equation of the curve passing through (1, 1) whose differential equation is x dy = (2x² + 1) dx, x ≠ 0.

*Solution.* dy = ((2x² + 1)/x) dx = (2x + 1/x) dx.

Integrating: y = x² + log|x| + C. This is the family of solution curves.

The curve passes through (1, 1): 1 = 1 + log 1 + C = 1 + 0 + C, so C = 0.

**The curve is y = x² + log|x|.**

**Example 8.** Find the equation of a curve passing through (−2, 3), given that the slope of the tangent to the curve at any point (x, y) is 2x/y².

*Solution.* The slope of the tangent is dy/dx, so dy/dx = 2x/y². Separating: y² dy = 2x dx.

Integrating: y³/3 = x² + C.

Through (−2, 3): 27/3 = 4 + C, so 9 = 4 + C and C = 5.

So y³/3 = x² + 5, that is y³ = 3x² + 15, or **y = (3x² + 15)^(1/3)**. (This is the blue curve in the figure in Section 9.3.)

**Example 9.** In a bank, the principal increases continuously at the rate of 5% per year. In how many years does ₹1000 double itself?

*Solution.* Let P be the principal (in ₹) at time t years. "Increases continuously at 5% per year" means the rate of increase is 5% of the principal at that moment:

dP/dt = (5/100) × P = P/20.

Separating: dP/P = dt/20. Integrating: log P = t/20 + C₁, so P = e^(C₁) e^(t/20) = C e^(t/20), where C = e^(C₁).

At t = 0, P = 1000, so C = 1000. Hence **P = 1000 e^(t/20)**.

Let the money double in t years: 2000 = 1000 e^(t/20), so e^(t/20) = 2, t/20 = logₑ 2 and

**t = 20 logₑ 2 years** (about 20 × 0.6931 ≈ 13.86 years).

*Now try Exercise 9.3 (solutions below).*

### 9.4.2 Homogeneous differential equations

**Homogeneous functions.** Look at these functions and what happens when x and y are replaced by λx and λy (λ any non-zero constant):

| Function | F(λx, λy) | Conclusion |
|---|---|---|
| F₁(x, y) = y² + 2xy | λ²y² + 2λ²xy = λ² F₁(x, y) | homogeneous of degree 2 |
| F₂(x, y) = 2x − 3y | 2λx − 3λy = λ¹ F₂(x, y) | homogeneous of degree 1 |
| F₃(x, y) = cos(y²/x²) | cos(λ²y²/λ²x²) = λ⁰ F₃(x, y) | homogeneous of degree 0 |
| F₄(x, y) = sin x + cos y | sin λx + cos λy | **not** of the form λⁿF₄: not homogeneous |

**Definition.** A function F(x, y) is a **homogeneous function of degree n** if F(λx, λy) = λⁿ F(x, y) for every non-zero constant λ.

Equivalently, a homogeneous function of degree n can be written as

F(x, y) = xⁿ g(y/x) or F(x, y) = yⁿ h(x/y).

For example, F₁ = x²(y²/x² + 2y/x) = x² g(y/x), and also F₁ = y²(1 + 2x/y) = y² h(x/y). Similarly F₂ = x(2 − 3y/x) and F₃ = x⁰ cos(y²/x²). But sin x + cos y cannot be written as xⁿ g(y/x) for any n.

**Definition.** A differential equation of the form **dy/dx = F(x, y)** is called **homogeneous** if F(x, y) is a homogeneous function of **degree zero**.

**Method of solution.** If F is homogeneous of degree 0, then F(x, y) = x⁰ g(y/x) = g(y/x), so the equation is

dy/dx = g(y/x).

1. Substitute **y = vx**, where v is a function of x. Then by the product rule **dy/dx = v + x (dv/dx)**.
2. The equation becomes v + x dv/dx = g(v), that is x dv/dx = g(v) − v.
3. Now the variables separate: dv/(g(v) − v) = dx/x.
4. Integrate: ∫ dv/(g(v) − v) = ∫ (1/x) dx + C.
5. Replace v by **y/x** to get the general solution.

**Note.** If the homogeneous equation is given in the form **dx/dy = F(x, y)**, with F homogeneous of degree 0, it is easier to substitute **x = vy** (that is v = x/y). Then **dx/dy = v + y (dv/dy)**, and we proceed in the same way, writing dx/dy = h(x/y).

**To test whether dy/dx = F(x, y) is homogeneous:** replace x by λx and y by λy in F; if you get λ⁰F(x, y), it is homogeneous. A quick check: in a ratio of two polynomials, every term of the numerator and of the denominator must have the **same total degree**.

**Example 10.** Show that the differential equation (x − y) dy/dx = x + 2y is homogeneous and solve it.

*Solution.* dy/dx = (x + 2y)/(x − y) = F(x, y). Then

F(λx, λy) = (λx + 2λy)/(λx − λy) = λ⁰ F(x, y),

so F is homogeneous of degree 0 and the equation is **homogeneous**.

Put y = vx, dy/dx = v + x dv/dx:

v + x dv/dx = (1 + 2v)/(1 − v)

x dv/dx = (1 + 2v)/(1 − v) − v = (1 + 2v − v + v²)/(1 − v) = (v² + v + 1)/(1 − v)

Separating: (v − 1)/(v² + v + 1) dv = −dx/x.

Write v − 1 = ½(2v + 1) − 3/2. Then

∫ (v − 1)/(v² + v + 1) dv = ½ ∫ (2v + 1)/(v² + v + 1) dv − (3/2) ∫ dv/((v + ½)² + (√3/2)²)

= ½ log|v² + v + 1| − (3/2) × (2/√3) tan⁻¹((2v + 1)/√3)

= ½ log|v² + v + 1| − √3 tan⁻¹((2v + 1)/√3).

So ½ log|v² + v + 1| − √3 tan⁻¹((2v + 1)/√3) = −log|x| + C₁.

Bring the log terms together: ½ log|v² + v + 1| + ½ log x² = √3 tan⁻¹((2v + 1)/√3) + C₁, that is

½ log|(v² + v + 1)x²| = √3 tan⁻¹((2v + 1)/√3) + C₁.

Now v = y/x, so (v² + v + 1)x² = y² + xy + x² and (2v + 1)/√3 = (x + 2y)/(√3 x). Multiplying by 2:

**log|x² + xy + y²| = 2√3 tan⁻¹((x + 2y)/(√3 x)) + C**, where C = 2C₁. This is the general solution.

**Example 11.** Show that x cos(y/x) dy/dx = y cos(y/x) + x is homogeneous and solve it.

*Solution.* dy/dx = (y cos(y/x) + x)/(x cos(y/x)) = F(x, y). Replacing x, y by λx, λy, the λ's cancel inside y/x and in the ratio, so F(λx, λy) = λ⁰ F(x, y): the equation is **homogeneous**.

Put y = vx:

v + x dv/dx = (v cos v + 1)/cos v = v + 1/cos v

x dv/dx = 1/cos v, so cos v dv = dx/x.

Integrating: sin v = log|x| + log|C|, that is sin(y/x) = log|Cx|.

**General solution: sin(y/x) = log|Cx|.**

**Example 12.** Show that 2y e^(x/y) dx + (y − 2x e^(x/y)) dy = 0 is homogeneous, and find its particular solution given that x = 0 when y = 1.

*Solution.* Here it is convenient to write dx/dy:

dx/dy = (2x e^(x/y) − y)/(2y e^(x/y)) = F(x, y).

F(λx, λy) = (2λx e^(x/y) − λy)/(2λy e^(x/y)) = λ⁰ F(x, y), so the equation is **homogeneous**.

Since it is of the form dx/dy = h(x/y), put **x = vy**, dx/dy = v + y dv/dy:

v + y dv/dy = (2v e^v − 1)/(2e^v) = v − 1/(2e^v)

y dv/dy = −1/(2e^v), so 2e^v dv = −dy/y.

Integrating: 2e^v = −log|y| + C, that is **2e^(x/y) + log|y| = C** (general solution).

Put x = 0, y = 1: 2e⁰ + log 1 = C, so C = 2.

**Particular solution: 2e^(x/y) + log|y| = 2.**

**Example 13.** Show that the family of curves for which the slope of the tangent at any point (x, y) is (x² + y²)/(2xy) is given by x² − y² = cx.

*Solution.* dy/dx = (x² + y²)/(2xy). Numerator and denominator are both of degree 2, so the right side is homogeneous of degree 0. Put y = vx:

v + x dv/dx = (1 + v²)/(2v)

x dv/dx = (1 + v² − 2v²)/(2v) = (1 − v²)/(2v)

Separating: 2v dv/(1 − v²) = dx/x.

Integrating: −log|1 − v²| = log|x| + log|C₁|, so log|(1 − v²) C₁ x| = 0 and (1 − v²) x = ±1/C₁.

With v = y/x: (1 − y²/x²) x = (x² − y²)/x = c (writing c for ±1/C₁).

**Hence x² − y² = cx**, as required.

*Now try Exercise 9.4 (solutions below).*

### 9.4.3 Linear differential equations

**Definition.** A differential equation of the form

**dy/dx + Py = Q**,

where P and Q are constants or functions of **x only**, is called a **first order linear differential equation**. (It is "linear" because y and dy/dx occur only to the first power and are not multiplied together.)

Examples: dy/dx + y = sin x; dy/dx + (1/x) y = eˣ; dy/dx + (1/(x log x)) y = 1/x.

**The other form.** An equation of the form **dx/dy + P₁x = Q₁**, where P₁ and Q₁ are constants or functions of **y only**, is also a first order linear differential equation (now x is the dependent variable). Examples: dx/dy + x = cos y; dx/dy + (−2/y) x = y²e^(−y).

**Finding the solution.** Start with dy/dx + Py = Q. Multiply both sides by a function g(x) (to be chosen):

g (dy/dx) + P g y = Q g.

We choose g so that the left side becomes the derivative of the product y·g. Since d/dx (y g) = g (dy/dx) + y g′, we need

P g = g′, that is g′/g = P.

Integrating, log g = ∫ P dx, so **g(x) = e^(∫P dx)**. This function is called the **integrating factor (I.F.)** of the equation.

With this choice the equation becomes d/dx (y e^(∫P dx)) = Q e^(∫P dx). Integrating both sides with respect to x:

**y · e^(∫P dx) = ∫ (Q · e^(∫P dx)) dx + C**, that is y = e^(−∫P dx) [∫ (Q e^(∫P dx)) dx + C],

which is the general solution.

**Steps for solving a first order linear differential equation:**

1. Write the equation in the form dy/dx + Py = Q and read off P and Q (functions of x or constants). Divide by the coefficient of dy/dx first if needed.
2. Find the integrating factor **I.F. = e^(∫P dx)**. (Use e^(log f(x)) = f(x) to simplify; no constant is needed here.)
3. Write the solution as **y · (I.F.) = ∫ (Q × I.F.) dx + C**.

If the equation is in the form dx/dy + P₁x = Q₁ (P₁, Q₁ functions of y or constants), then **I.F. = e^(∫P₁ dy)** and the solution is **x · (I.F.) = ∫ (Q₁ × I.F.) dy + C**.

**Example 14.** Find the general solution of dy/dx − y = cos x.

*Solution.* This is dy/dx + Py = Q with P = −1, Q = cos x. I.F. = e^(∫−1 dx) = **e^(−x)**.

Solution: y e^(−x) = ∫ e^(−x) cos x dx + C. … (1)

Let I = ∫ e^(−x) cos x dx. Integrating by parts (cos x as the first function):

I = cos x (−e^(−x)) − ∫ (−sin x)(−e^(−x)) dx = −e^(−x) cos x − ∫ e^(−x) sin x dx

= −e^(−x) cos x − [sin x (−e^(−x)) − ∫ cos x (−e^(−x)) dx]

= −e^(−x) cos x + e^(−x) sin x − I.

So 2I = e^(−x)(sin x − cos x), and I = e^(−x)(sin x − cos x)/2.

From (1): y e^(−x) = e^(−x)(sin x − cos x)/2 + C, so

**y = (sin x − cos x)/2 + Ceˣ.**

**Example 15.** Find the general solution of x dy/dx + 2y = x², x ≠ 0.

*Solution.* Divide by x: dy/dx + (2/x) y = x. So P = 2/x, Q = x.

I.F. = e^(∫2/x dx) = e^(2 log|x|) = e^(log x²) = **x²**.

Solution: y · x² = ∫ x · x² dx + C = x⁴/4 + C.

**y = x²/4 + C x⁻²**, the general solution.

**Example 16.** Find the general solution of y dx − (x + 2y²) dy = 0.

*Solution.* Solving for dy/dx would not give a linear equation in y, so write dx/dy:

dx/dy = (x + 2y²)/y, that is **dx/dy − (1/y) x = 2y**.

This is dx/dy + P₁x = Q₁ with P₁ = −1/y, Q₁ = 2y. I.F. = e^(∫−1/y dy) = e^(−log y) = **1/y** (taking y > 0).

Solution: x · (1/y) = ∫ 2y · (1/y) dy + C = 2y + C.

**x = 2y² + Cy.**

**Example 17.** Find the particular solution of dy/dx + y cot x = 2x + x² cot x (x ≠ 0), given that y = 0 when x = π/2.

*Solution.* P = cot x, Q = 2x + x² cot x. I.F. = e^(∫cot x dx) = e^(log sin x) = **sin x**.

Solution: y sin x = ∫ (2x + x² cot x) sin x dx + C = ∫ 2x sin x dx + ∫ x² cos x dx + C.

Integrate the second integral by parts (x² as the first function):

∫ x² cos x dx = x² sin x − ∫ 2x sin x dx.

So y sin x = ∫ 2x sin x dx + x² sin x − ∫ 2x sin x dx + C = x² sin x + C,

that is **y = x² + C cosec x** (general solution).

Put x = π/2, y = 0: 0 = π²/4 + C × 1, so C = −π²/4.

**Particular solution: y = x² − (π²/4) cosec x.**

**Example 18.** Find the equation of a curve passing through (0, 1), if the slope of the tangent to the curve at any point (x, y) equals the sum of the x-coordinate and the product of the x-coordinate and the y-coordinate of that point.

*Solution.* dy/dx = x + xy, that is **dy/dx − xy = x**. Linear with P = −x, Q = x.

I.F. = e^(∫−x dx) = **e^(−x²/2)**.

Solution: y e^(−x²/2) = ∫ x e^(−x²/2) dx + C. Put t = −x²/2, dt = −x dx: ∫ x e^(−x²/2) dx = −∫ eᵗ dt = −e^(−x²/2).

So y e^(−x²/2) = −e^(−x²/2) + C, that is y = −1 + C e^(x²/2).

Through (0, 1): 1 = −1 + C, so C = 2.

**The curve is y = 2e^(x²/2) − 1** (or y + 1 = 2e^(x²/2)).

*Now try Exercise 9.5 (solutions below).*

## Miscellaneous Examples

**Example 19.** Verify that y = c₁e^(ax) cos bx + c₂e^(ax) sin bx, where c₁ and c₂ are arbitrary constants, is a solution of d²y/dx² − 2a dy/dx + (a² + b²)y = 0.

*Solution.* y = e^(ax)(c₁ cos bx + c₂ sin bx). By the product rule,

dy/dx = a e^(ax)(c₁ cos bx + c₂ sin bx) + e^(ax)(−bc₁ sin bx + bc₂ cos bx)

= e^(ax)[(ac₁ + bc₂) cos bx + (ac₂ − bc₁) sin bx].

Differentiating again in the same way:

d²y/dx² = e^(ax)[(a(ac₁ + bc₂) + b(ac₂ − bc₁)) cos bx + (a(ac₂ − bc₁) − b(ac₁ + bc₂)) sin bx]

= e^(ax)[(a²c₁ − b²c₁ + 2abc₂) cos bx + (a²c₂ − b²c₂ − 2abc₁) sin bx].

Now form d²y/dx² − 2a dy/dx + (a² + b²)y and collect the coefficients (after taking out e^(ax)):

Coefficient of cos bx: (a²c₁ − b²c₁ + 2abc₂) − 2a(ac₁ + bc₂) + (a² + b²)c₁ = a²c₁ − b²c₁ + 2abc₂ − 2a²c₁ − 2abc₂ + a²c₁ + b²c₁ = 0.

Coefficient of sin bx: (a²c₂ − b²c₂ − 2abc₁) − 2a(ac₂ − bc₁) + (a² + b²)c₂ = a²c₂ − b²c₂ − 2abc₁ − 2a²c₂ + 2abc₁ + a²c₂ + b²c₂ = 0.

So the left side is e^(ax)(0 · cos bx + 0 · sin bx) = 0 = RHS, and the **given function is a solution**.

**Example 20.** Find the particular solution of log(dy/dx) = 3x + 4y, given that y = 0 when x = 0.

*Solution.* log(dy/dx) = 3x + 4y means dy/dx = e^(3x + 4y) = e^(3x) · e^(4y). Separate:

e^(−4y) dy = e^(3x) dx.

Integrating: −e^(−4y)/4 = e^(3x)/3 + C. Multiply by 12: 4e^(3x) + 3e^(−4y) + 12C = 0.

Put x = 0, y = 0: 4 + 3 + 12C = 0, so 12C = −7.

**Particular solution: 4e^(3x) + 3e^(−4y) − 7 = 0.**

**Example 21.** Solve (x dy − y dx) y sin(y/x) = (y dx + x dy) x cos(y/x).

*Solution.* Collect the dy and dx terms:

(xy sin(y/x) − x² cos(y/x)) dy = (xy cos(y/x) + y² sin(y/x)) dx

dy/dx = (xy cos(y/x) + y² sin(y/x))/(xy sin(y/x) − x² cos(y/x)).

Dividing numerator and denominator by x², the right side is a function of y/x only, so the equation is **homogeneous**. Put y = vx:

v + x dv/dx = (v cos v + v² sin v)/(v sin v − cos v)

x dv/dx = (v cos v + v² sin v − v² sin v + v cos v)/(v sin v − cos v) = 2v cos v/(v sin v − cos v).

Separating: ((v sin v − cos v)/(v cos v)) dv = 2 dx/x, that is (tan v − 1/v) dv = 2 dx/x.

Integrating: log|sec v| − log|v| = 2 log|x| + log|C₁|, so log|sec v/(v x²)| = log|C₁| and sec v = C v x² (C = ±C₁).

With v = y/x: sec(y/x) = C (y/x) x², that is

**sec(y/x) = Cxy** (equivalently xy cos(y/x) = constant).

**Example 22.** Solve (tan⁻¹y − x) dy = (1 + y²) dx.

*Solution.* Write dx/dy:

dx/dy = (tan⁻¹y − x)/(1 + y²), that is **dx/dy + (1/(1 + y²)) x = tan⁻¹y/(1 + y²)**.

This is linear in x: P₁ = 1/(1 + y²), Q₁ = tan⁻¹y/(1 + y²). I.F. = e^(∫dy/(1 + y²)) = **e^(tan⁻¹y)**.

Solution: x e^(tan⁻¹y) = ∫ (tan⁻¹y/(1 + y²)) e^(tan⁻¹y) dy + C.

Put t = tan⁻¹y, dt = dy/(1 + y²): ∫ t eᵗ dt = t eᵗ − eᵗ = eᵗ(t − 1).

So x e^(tan⁻¹y) = e^(tan⁻¹y)(tan⁻¹y − 1) + C, that is

**x = (tan⁻¹y − 1) + C e^(−tan⁻¹y).**

*Now try the Miscellaneous Exercise (solutions below).*

## Summary

- An equation involving derivatives of the dependent variable with respect to the independent variable(s) is a **differential equation**.
- The **order** of a differential equation is the order of the highest order derivative occurring in it.
- The **degree** of a differential equation is defined only if it is a polynomial equation in its derivatives.
- The **degree** (when defined) is the highest power (positive integer only) of the highest order derivative in it.
- A function that satisfies a differential equation is a **solution**. A solution containing as many arbitrary constants as the order of the equation is the **general solution**; a solution free from arbitrary constants is a **particular solution**.
- The **variable separable** method is used when the variables can be separated completely: dy/dx = g(x)h(y) gives ∫ dy/h(y) = ∫ g(x) dx + C.
- A differential equation that can be written as dy/dx = f(x, y) or dx/dy = g(x, y), where f(x, y) and g(x, y) are **homogeneous functions of degree zero**, is a **homogeneous differential equation**; solve it with y = vx (or x = vy).
- A differential equation of the form **dy/dx + Py = Q**, where P and Q are constants or functions of x only, is a **first order linear differential equation**; its solution is y · (I.F.) = ∫ (Q × I.F.) dx + C, with I.F. = e^(∫P dx). Similarly for dx/dy + P₁x = Q₁.

**Historical note (in brief).** Differential equations grew up together with calculus in the late 17th century. **G. W. Leibnitz** found the method of **separation of variables** and the method of reducing **homogeneous** equations to separable ones (both around 1691), and the method of solving **first order linear** equations (1694). The **Bernoulli** brothers, Jacob and John, and later **Euler** and many others developed the subject, finding methods for many special types. Today differential equations are a basic tool in almost every branch of science and engineering.

## Key formulas

| Idea | Formula or rule |
|---|---|
| Order | order of the highest derivative present |
| Degree | power of the highest order derivative, if the equation is a polynomial in the derivatives (else not defined) |
| General solution of an n-th order equation | contains n arbitrary constants |
| Variables separable | dy/dx = g(x)h(y) ⇒ ∫ dy/h(y) = ∫ g(x) dx + C |
| Homogeneous function of degree n | F(λx, λy) = λⁿ F(x, y) |
| Homogeneous equation | dy/dx = g(y/x): put y = vx, dy/dx = v + x dv/dx |
| Homogeneous, other form | dx/dy = h(x/y): put x = vy, dx/dy = v + y dv/dy |
| Linear in y | dy/dx + Py = Q; I.F. = e^(∫P dx); y·I.F. = ∫ Q·I.F. dx + C |
| Linear in x | dx/dy + P₁x = Q₁; I.F. = e^(∫P₁ dy); x·I.F. = ∫ Q₁·I.F. dy + C |
| Useful | e^(log f) = f; e^(−log f) = 1/f; e^(k log x) = xᵏ |
| Growth or decay | dy/dt = ky ⇒ y = y₀ e^(kt) |

## Common mistakes

- Taking the degree from a lower derivative: in y″ + (y′)³ = 0 the degree is 1 (power of y″), not 3.
- Giving a degree when a derivative sits inside sin, cos, e^( ) or log: then the degree is **not defined**.
- Forgetting the constant C, or adding a constant on both sides of a separated equation (one constant is enough).
- Dropping the modulus in log|x| too early, or forgetting that log|C| can be used as a convenient form of the constant.
- In a homogeneous equation, substituting y = vx but writing dy/dx = v instead of **v + x dv/dx**.
- Finding the integrating factor without first making the coefficient of dy/dx equal to 1 (for x dy/dx + 2y = x², P is 2/x, not 2).
- Using I.F. = e^(∫P dx) when the equation is linear in **x** (dx/dy + P₁x = Q₁); then integrate with respect to y.
- Putting in the initial condition before integrating, or not substituting it at all when a particular solution is asked.

## NCERT exercise solutions

### Exercise 9.1

In each of Questions 1 to 10, determine the order and degree (if defined) of the differential equation.

**1.** d⁴y/dx⁴ + sin(y‴) = 0

The highest derivative is d⁴y/dx⁴, so the **order is 4**. The term sin(y‴) is not a polynomial in y‴, so the **degree is not defined**.

**2.** y′ + 5y = 0

Highest derivative y′: **order 1**. Polynomial in y′, power of y′ is 1: **degree 1**.

**3.** (ds/dt)⁴ + 3s (d²s/dt²) = 0

Highest derivative d²s/dt²: **order 2**. It is a polynomial in the derivatives and d²s/dt² appears to the power 1: **degree 1**. (The fourth power is on ds/dt, which is not the highest derivative.)

**4.** (d²y/dx²)² + cos(dy/dx) = 0

Highest derivative d²y/dx²: **order 2**. The term cos(dy/dx) is not a polynomial in dy/dx: **degree not defined**.

**5.** d²y/dx² = cos 3x + sin 3x

Highest derivative d²y/dx²: **order 2**. Polynomial in y″ with power 1: **degree 1**. (The right side contains only x, not derivatives.)

**6.** (y‴)² + (y″)³ + (y′)⁴ + y⁵ = 0

Highest derivative y‴: **order 3**. Its highest power is 2: **degree 2**.

**7.** y‴ + 2y″ + y′ = 0

Highest derivative y‴: **order 3**; its power is 1: **degree 1**.

**8.** y′ + y = eˣ

Highest derivative y′: **order 1**; power 1: **degree 1**.

**9.** y″ + (y′)² + 2y = 0

Highest derivative y″: **order 2**; power of y″ is 1: **degree 1**.

**10.** y″ + 2y′ + sin y = 0

Highest derivative y″: **order 2**; power 1: **degree 1**. (sin y is allowed: y itself is not a derivative.)

**11.** The degree of the differential equation (d²y/dx²)³ + (dy/dx)² + sin(dy/dx) + 1 = 0 is
(A) 3 (B) 2 (C) 1 (D) not defined

The term sin(dy/dx) means the equation is not a polynomial in dy/dx, so the degree is not defined. **Answer: (D).** (Its order is 2.)

**12.** The order of the differential equation 2x² (d²y/dx²) − 3 (dy/dx) + y = 0 is
(A) 2 (B) 1 (C) 0 (D) not defined

The highest derivative is d²y/dx². **Answer: (A) 2.**

### Exercise 9.2

In each of Questions 1 to 10, verify that the given function (explicit or implicit) is a solution of the corresponding differential equation.

**1.** y = eˣ + 1 : y″ − y′ = 0

y′ = eˣ and y″ = eˣ. LHS = eˣ − eˣ = 0 = RHS. **Verified.**

**2.** y = x² + 2x + C : y′ − 2x − 2 = 0

y′ = 2x + 2. LHS = 2x + 2 − 2x − 2 = 0 = RHS. **Verified.**

**3.** y = cos x + C : y′ + sin x = 0

y′ = −sin x. LHS = −sin x + sin x = 0 = RHS. **Verified.**

**4.** y = √(1 + x²) : y′ = xy/(1 + x²)

y′ = (1/(2√(1 + x²))) × 2x = x/√(1 + x²). Multiply top and bottom by √(1 + x²):

y′ = x√(1 + x²)/(1 + x²) = xy/(1 + x²) = RHS. **Verified.**

**5.** y = Ax : xy′ = y (x ≠ 0)

y′ = A, so LHS = x × A = Ax = y = RHS. **Verified.**

**6.** y = x sin x : xy′ = y + x√(x² − y²) (x ≠ 0 and x > y or x < −y)

y′ = sin x + x cos x, so LHS = x sin x + x² cos x.

RHS = x sin x + x√(x² − x² sin²x) = x sin x + x√(x² cos²x) = x sin x + x · x cos x = x sin x + x² cos x.

So LHS = RHS. **Verified.** (Here √(x² cos²x) is taken as x cos x, which is correct where x cos x ≥ 0; the condition x² > y² in the question keeps the square root real.)

**7.** xy = log y + C : y′ = y²/(1 − xy) (xy ≠ 1)

Differentiate both sides with respect to x: y + x y′ = (1/y) y′.

Collect the y′ terms: y′/y − x y′ = y, that is y′ (1 − xy)/y = y.

So y′ = **y²/(1 − xy)** = RHS. **Verified.**

**8.** y − cos y = x : (y sin y + cos y + x) y′ = y

Differentiate: y′ + sin y · y′ = 1, so y′ = 1/(1 + sin y).

From the given relation x = y − cos y, so y sin y + cos y + x = y sin y + cos y + y − cos y = y(1 + sin y).

LHS = y(1 + sin y) × 1/(1 + sin y) = y = RHS. **Verified.**

**9.** x + y = tan⁻¹y : y² y′ + y² + 1 = 0

Differentiate: 1 + y′ = y′/(1 + y²). So y′(1/(1 + y²) − 1) = 1, that is y′ (−y²/(1 + y²)) = 1, and

y′ = −(1 + y²)/y².

LHS = y² × (−(1 + y²)/y²) + y² + 1 = −1 − y² + y² + 1 = 0 = RHS. **Verified.**

**10.** y = √(a² − x²), x ∈ (−a, a) : x + y (dy/dx) = 0 (y ≠ 0)

dy/dx = −2x/(2√(a² − x²)) = −x/√(a² − x²).

LHS = x + √(a² − x²) × (−x/√(a² − x²)) = x − x = 0 = RHS. **Verified.**

**11.** The number of arbitrary constants in the general solution of a differential equation of fourth order is
(A) 0 (B) 2 (C) 3 (D) 4

The general solution of an equation of order n has n arbitrary constants. **Answer: (D) 4.**

**12.** The number of arbitrary constants in the particular solution of a differential equation of third order is
(A) 3 (B) 2 (C) 1 (D) 0

A particular solution is free from arbitrary constants. **Answer: (D) 0.**

### Exercise 9.3

For each of the differential equations in Questions 1 to 10, find the general solution.

**1.** dy/dx = (1 − cos x)/(1 + cos x)

*Solution.* Using 1 − cos x = 2 sin²(x/2) and 1 + cos x = 2 cos²(x/2):

dy/dx = tan²(x/2) = sec²(x/2) − 1.

So dy = (sec²(x/2) − 1) dx. Integrating (∫ sec²(x/2) dx = 2 tan(x/2)):

**y = 2 tan(x/2) − x + C.**

**2.** dy/dx = √(4 − y²), −2 < y < 2

*Solution.* Separating: dy/√(4 − y²) = dx. Integrating: sin⁻¹(y/2) = x + C.

So y/2 = sin(x + C), that is **y = 2 sin(x + C)**.

**3.** dy/dx + y = 1, y ≠ 1

*Solution.* dy/dx = 1 − y, so dy/(1 − y) = dx.

Integrating: −log|1 − y| = x + C₁, so |1 − y| = e^(−C₁) e^(−x) and 1 − y = ±e^(−C₁) e^(−x).

Writing A = ∓e^(−C₁) (an arbitrary non-zero constant): **y = 1 + Ae^(−x).**

**4.** sec²x tan y dx + sec²y tan x dy = 0

*Solution.* Divide by tan x tan y: (sec²x/tan x) dx + (sec²y/tan y) dy = 0.

Each fraction has the form f′/f, so integrating: log|tan x| + log|tan y| = log|C|.

log|tan x tan y| = log|C|, so **tan x · tan y = C.**

**5.** (eˣ + e⁻ˣ) dy − (eˣ − e⁻ˣ) dx = 0

*Solution.* dy = ((eˣ − e⁻ˣ)/(eˣ + e⁻ˣ)) dx. The numerator is the derivative of the denominator, so

**y = log(eˣ + e⁻ˣ) + C** (eˣ + e⁻ˣ > 0, so no modulus is needed).

**6.** dy/dx = (1 + x²)(1 + y²)

*Solution.* dy/(1 + y²) = (1 + x²) dx. Integrating:

**tan⁻¹y = x + x³/3 + C.**

**7.** y log y dx − x dy = 0

*Solution.* Separate: dy/(y log y) = dx/x. For the left side put t = log y, dt = dy/y: ∫ dt/t = log|t|.

log|log y| = log|x| + log|C|, so log y = Cx and **y = e^(Cx)**.

**8.** x⁵ (dy/dx) = −y⁵

*Solution.* Separate: y⁻⁵ dy = −x⁻⁵ dx. Integrating:

−y⁻⁴/4 = x⁻⁴/4 + C₁, so x⁻⁴ + y⁻⁴ = −4C₁.

**x⁻⁴ + y⁻⁴ = C.**

**9.** dy/dx = sin⁻¹x

*Solution.* y = ∫ sin⁻¹x dx. Integrate by parts (sin⁻¹x as the first function, 1 as the second):

∫ sin⁻¹x dx = x sin⁻¹x − ∫ x/√(1 − x²) dx = x sin⁻¹x + √(1 − x²) + C

(because ∫ x/√(1 − x²) dx = −√(1 − x²)).

**y = x sin⁻¹x + √(1 − x²) + C.**

**10.** eˣ tan y dx + (1 − eˣ) sec²y dy = 0

*Solution.* Divide by (1 − eˣ) tan y:

(eˣ/(1 − eˣ)) dx + (sec²y/tan y) dy = 0.

Integrating: −log|1 − eˣ| + log|tan y| = log|C|, so log|tan y/(1 − eˣ)| = log|C|.

**tan y = C(1 − eˣ).**

For each of the differential equations in Questions 11 to 14, find a particular solution satisfying the given condition.

**11.** (x³ + x² + x + 1) dy/dx = 2x² + x; y = 1 when x = 0

*Solution.* Factorise: x³ + x² + x + 1 = x²(x + 1) + (x + 1) = (x + 1)(x² + 1). So

dy = ((2x² + x)/((x + 1)(x² + 1))) dx.

Partial fractions: (2x² + x)/((x + 1)(x² + 1)) = A/(x + 1) + (Bx + D)/(x² + 1), so 2x² + x = A(x² + 1) + (Bx + D)(x + 1).

- x = −1: 2 − 1 = 2A, so A = 1/2.
- Coefficient of x²: 2 = A + B, so B = 3/2.
- Constant term: 0 = A + D, so D = −1/2.

So dy = [ (1/2)/(x + 1) + (3/2)·x/(x² + 1) − (1/2)·1/(x² + 1) ] dx. Integrating:

y = (1/2) log|x + 1| + (3/4) log(x² + 1) − (1/2) tan⁻¹x + C

= (1/4) log[(x + 1)²(x² + 1)³] − (1/2) tan⁻¹x + C.

Put x = 0, y = 1: 1 = (1/4) log 1 − 0 + C, so C = 1.

**y = (1/4) log[(x + 1)²(x² + 1)³] − (1/2) tan⁻¹x + 1.**

**12.** x(x² − 1) dy/dx = 1; y = 0 when x = 2

*Solution.* dy = dx/(x(x − 1)(x + 1)). Partial fractions:

1/(x(x − 1)(x + 1)) = A/x + B/(x − 1) + D/(x + 1).

Cover-up rule: A = 1/((0 − 1)(0 + 1)) = −1; B = 1/(1 × 2) = 1/2; D = 1/((−1)(−2)) = 1/2.

y = −log|x| + (1/2) log|x − 1| + (1/2) log|x + 1| + C = (1/2) log|(x² − 1)/x²| + C.

Put x = 2, y = 0: 0 = (1/2) log(3/4) + C, so C = −(1/2) log(3/4).

**y = (1/2) log((x² − 1)/x²) − (1/2) log(3/4)**, which can also be written y = (1/2) log(4(x² − 1)/(3x²)).

**13.** cos(dy/dx) = a (a ∈ ℝ); y = 1 when x = 0

*Solution.* dy/dx = cos⁻¹a, a constant. So y = x cos⁻¹a + C.

Put x = 0, y = 1: C = 1. So y − 1 = x cos⁻¹a, that is (y − 1)/x = cos⁻¹a.

**cos((y − 1)/x) = a** (equivalently y = x cos⁻¹a + 1; this needs |a| ≤ 1).

**14.** dy/dx = y tan x; y = 1 when x = 0

*Solution.* dy/y = tan x dx. Integrating: log|y| = log|sec x| + log|C|, so y = C sec x.

Put x = 0, y = 1: 1 = C × 1, C = 1. **y = sec x.**

**15.** Find the equation of a curve passing through (0, 0) whose differential equation is y′ = eˣ sin x.

*Solution.* y = ∫ eˣ sin x dx. Let I = ∫ eˣ sin x dx. Integrating by parts twice (sin x and then cos x as first function):

I = sin x · eˣ − ∫ cos x · eˣ dx = eˣ sin x − [cos x · eˣ + ∫ sin x · eˣ dx] = eˣ sin x − eˣ cos x − I.

So 2I = eˣ(sin x − cos x) and y = eˣ(sin x − cos x)/2 + C.

Through (0, 0): 0 = (0 − 1)/2 + C, so C = 1/2.

**2y = eˣ(sin x − cos x) + 1**, that is 2y − 1 = eˣ(sin x − cos x).

**16.** For the differential equation xy (dy/dx) = (x + 2)(y + 2), find the solution curve passing through (1, −1).

*Solution.* Separate: (y/(y + 2)) dy = ((x + 2)/x) dx, that is (1 − 2/(y + 2)) dy = (1 + 2/x) dx.

Integrating: y − 2 log|y + 2| = x + 2 log|x| + C.

Through (1, −1): −1 − 2 log 1 = 1 + 2 log 1 + C, so C = −2.

y − 2 log|y + 2| = x + 2 log|x| − 2, so y − x + 2 = 2 log|x| + 2 log|y + 2|.

**y − x + 2 = log[x²(y + 2)²].**

**17.** Find the equation of a curve passing through (0, −2), given that at any point (x, y) on the curve, the product of the slope of its tangent and the y-coordinate of the point equals the x-coordinate of the point.

*Solution.* The condition is y (dy/dx) = x. Separate: y dy = x dx. Integrating: y²/2 = x²/2 + C, so y² − x² = 2C.

Through (0, −2): 4 − 0 = 2C.

**y² − x² = 4.** (This is a rectangular hyperbola; the curve through (0, −2) is its lower branch.)

**18.** At any point (x, y) of a curve, the slope of the tangent is twice the slope of the line segment joining the point of contact to the point (−4, −3). Find the equation of the curve, given that it passes through (−2, 1).

*Solution.* The slope of the tangent is dy/dx. The slope of the segment from (x, y) to (−4, −3) is (y + 3)/(x + 4). So

dy/dx = 2(y + 3)/(x + 4).

Separate: dy/(y + 3) = 2 dx/(x + 4). Integrating: log|y + 3| = 2 log|x + 4| + log|C|, so y + 3 = C(x + 4)².

Through (−2, 1): 4 = C × 4, so C = 1.

**(x + 4)² = y + 3**, a parabola with vertex (−4, −3).

![The parabola y + 3 = (x + 4)² with the point P(−2, 1): the tangent at P has slope 4 and the chord from P to (−4, −3) has slope 2](diagrams/c12-maths/ch09-tangent-twice-chord.svg)

(Check at (−2, 1): tangent slope = 2(x + 4) = 4; chord slope = (1 + 3)/(−2 + 4) = 2; and 4 = 2 × 2 ✔.)

**19.** The volume of a spherical balloon being inflated changes at a constant rate. If initially its radius is 3 units and after 3 seconds it is 6 units, find the radius of the balloon after t seconds.

*Solution.* Let r be the radius and V = (4/3)πr³ the volume at time t. "Volume changes at a constant rate" means dV/dt = k, a constant:

d/dt((4/3)πr³) = k, so (4/3)π d(r³) = k dt.

Integrating: (4/3)πr³ = kt + C.

At t = 0, r = 3: (4/3)π × 27 = C, so C = 36π.

At t = 3, r = 6: (4/3)π × 216 = 3k + 36π, so 288π = 3k + 36π and k = 84π.

So (4/3)πr³ = 84πt + 36π. Multiply by 3/(4π): r³ = 63t + 27.

**r = (63t + 27)^(1/3)** units.

**20.** In a bank, principal increases continuously at the rate of r% per year. Find the value of r if ₹100 doubles itself in 10 years (logₑ 2 = 0.6931).

*Solution.* Let p be the principal at time t years: dp/dt = (r/100) p. Separate: dp/p = (r/100) dt.

Integrating: log p = rt/100 + C₁, so p = A e^(rt/100).

At t = 0, p = 100: A = 100. So p = 100 e^(rt/100).

At t = 10, p = 200: 200 = 100 e^(10r/100), so e^(r/10) = 2, r/10 = logₑ 2 = 0.6931.

**r = 6.931**, so the rate is about **6.93% per year**.

**21.** In a bank, principal increases continuously at the rate of 5% per year. An amount of ₹1000 is deposited. Find its value after 10 years (e^0.5 = 1.648).

*Solution.* dp/dt = (5/100) p = p/20, so dp/p = dt/20 and log p = t/20 + C₁, p = A e^(t/20).

At t = 0, p = 1000: A = 1000. So p = 1000 e^(t/20).

At t = 10: p = 1000 e^(10/20) = 1000 e^0.5 = 1000 × 1.648 = **₹1648**.

**22.** In a culture, the bacteria count is 1,00,000. The number increased by 10% in 2 hours. In how many hours will the count reach 2,00,000, if the rate of growth of bacteria is proportional to the number present?

*Solution.* Let y be the number of bacteria at time t hours. Then dy/dt = ky (k a constant). Separate: dy/y = k dt, so log y = kt + C₁ and y = y₀ e^(kt), where y₀ = 1,00,000 (the count at t = 0).

After 2 hours the count is 1,00,000 + 10% of it = 1,10,000:

1,10,000 = 1,00,000 e^(2k), so e^(2k) = 11/10 and k = (1/2) log(11/10).

Let the count be 2,00,000 after t hours: 2,00,000 = 1,00,000 e^(kt), so kt = log 2 and

t = log 2/k = **2 log 2 / log(11/10) hours** (about 14.5 hours).

**23.** The general solution of dy/dx = e^(x + y) is
(A) eˣ + e⁻ʸ = C (B) eˣ + eʸ = C (C) e⁻ˣ + eʸ = C (D) e⁻ˣ + e⁻ʸ = C

*Solution.* dy/dx = eˣ · eʸ, so e⁻ʸ dy = eˣ dx. Integrating: −e⁻ʸ = eˣ + C₁, so eˣ + e⁻ʸ = −C₁ = C.

**Answer: (A) eˣ + e⁻ʸ = C.**

### Exercise 9.4

In each of Questions 1 to 10, show that the given differential equation is homogeneous and solve it.

**1.** (x² + xy) dy = (x² + y²) dx

*Solution.* dy/dx = (x² + y²)/(x² + xy) = F(x, y). F(λx, λy) = λ²(x² + y²)/(λ²(x² + xy)) = λ⁰F(x, y), so it is **homogeneous**.

Put y = vx, dy/dx = v + x dv/dx:

v + x dv/dx = (1 + v²)/(1 + v), so x dv/dx = (1 + v² − v − v²)/(1 + v) = (1 − v)/(1 + v).

Separate: ((1 + v)/(1 − v)) dv = dx/x. Since (1 + v)/(1 − v) = −1 + 2/(1 − v):

−v − 2 log|1 − v| = log|x| − log|C|.

With v = y/x: −y/x − 2 log|(x − y)/x| = log|x| − log|C|, that is −y/x − 2 log|x − y| + 2 log|x| − log|x| = −log|C|.

So log|Cx/(x − y)²| = y/x, which gives Cx/(x − y)² = e^(y/x), or

**(x − y)² = Cx e^(−y/x).**

**2.** y′ = (x + y)/x

*Solution.* F(x, y) = (x + y)/x, and F(λx, λy) = λ(x + y)/(λx) = λ⁰F: **homogeneous**.

Put y = vx: v + x dv/dx = 1 + v, so x dv/dx = 1 and dv = dx/x.

Integrating: v = log|x| + C, that is y/x = log|x| + C.

**y = x log|x| + Cx.**

**3.** (x − y) dy − (x + y) dx = 0

*Solution.* dy/dx = (x + y)/(x − y). F(λx, λy) = λ⁰F: **homogeneous**.

Put y = vx: v + x dv/dx = (1 + v)/(1 − v), so x dv/dx = (1 + v − v + v²)/(1 − v) = (1 + v²)/(1 − v).

Separate: ((1 − v)/(1 + v²)) dv = dx/x, that is (1/(1 + v²) − v/(1 + v²)) dv = dx/x.

Integrating: tan⁻¹v − (1/2) log(1 + v²) = log|x| + C.

With v = y/x: tan⁻¹(y/x) − (1/2) log((x² + y²)/x²) = log|x| + C, that is tan⁻¹(y/x) − (1/2) log(x² + y²) + log|x| = log|x| + C.

**tan⁻¹(y/x) = (1/2) log(x² + y²) + C.**

**4.** (x² − y²) dx + 2xy dy = 0

*Solution.* dy/dx = −(x² − y²)/(2xy) = (y² − x²)/(2xy). Every term has degree 2, so F(λx, λy) = λ⁰F: **homogeneous**.

Put y = vx: v + x dv/dx = (v² − 1)/(2v), so x dv/dx = (v² − 1 − 2v²)/(2v) = −(1 + v²)/(2v).

Separate: (2v/(1 + v²)) dv = −dx/x. Integrating: log(1 + v²) = −log|x| + log|C|, so (1 + v²) x = C.

With v = y/x: ((x² + y²)/x²) x = C, that is **x² + y² = Cx.**

**5.** x² (dy/dx) = x² − 2y² + xy

*Solution.* dy/dx = (x² − 2y² + xy)/x². Every term has degree 2, so F(λx, λy) = λ⁰F: **homogeneous**.

Put y = vx: v + x dv/dx = 1 − 2v² + v, so x dv/dx = 1 − 2v².

Separate: dv/(1 − 2v²) = dx/x, that is (1/2) dv/((1/√2)² − v²) = dx/x.

Using ∫ dv/(a² − v²) = (1/(2a)) log|(a + v)/(a − v)| with a = 1/√2:

(1/2) × (√2/2) log|(1/√2 + v)/(1/√2 − v)| = log|x| + C, that is (1/(2√2)) log|(1 + √2 v)/(1 − √2 v)| = log|x| + C.

With v = y/x:

**(1/(2√2)) log|(x + √2 y)/(x − √2 y)| = log|x| + C.**

**6.** x dy − y dx = √(x² + y²) dx

*Solution.* dy/dx = (y + √(x² + y²))/x. For λ > 0, F(λx, λy) = (λy + λ√(x² + y²))/(λx) = λ⁰F: **homogeneous**.

Put y = vx (take x > 0): v + x dv/dx = v + √(1 + v²), so x dv/dx = √(1 + v²).

Separate: dv/√(1 + v²) = dx/x. Integrating: log|v + √(1 + v²)| = log|x| + log|C|, so v + √(1 + v²) = Cx.

With v = y/x: (y + √(x² + y²))/x = Cx, that is

**y + √(x² + y²) = Cx².**

**7.** {x cos(y/x) + y sin(y/x)} y dx = {y sin(y/x) − x cos(y/x)} x dy

*Solution.* dy/dx = y(x cos(y/x) + y sin(y/x)) / (x(y sin(y/x) − x cos(y/x))). Replacing x, y by λx, λy leaves y/x unchanged and multiplies the top and bottom by λ², so F(λx, λy) = λ⁰F: **homogeneous**.

Put y = vx. Dividing the top and bottom by x²:

v + x dv/dx = (v cos v + v² sin v)/(v sin v − cos v)

x dv/dx = (v cos v + v² sin v − v² sin v + v cos v)/(v sin v − cos v) = 2v cos v/(v sin v − cos v).

Separate: ((v sin v − cos v)/(v cos v)) dv = 2 dx/x, that is (tan v − 1/v) dv = 2 dx/x.

Integrating: log|sec v| − log|v| = 2 log|x| + log|C₁|, so sec v = C₁ v x² (absorbing signs into C₁).

With v = y/x: sec(y/x) = C₁ (y/x) x² = C₁xy, that is 1/cos(y/x) = C₁xy.

**xy cos(y/x) = C** (where C = 1/C₁).

**8.** x (dy/dx) − y + x sin(y/x) = 0

*Solution.* dy/dx = (y − x sin(y/x))/x. F(λx, λy) = λ⁰F: **homogeneous**.

Put y = vx: v + x dv/dx = v − sin v, so x dv/dx = −sin v.

Separate: cosec v dv = −dx/x. Integrating: log|cosec v − cot v| = −log|x| + log|C|, so x(cosec v − cot v) = C.

That is x(1 − cos v)/sin v = C, and with v = y/x:

**x[1 − cos(y/x)] = C sin(y/x).**

**9.** y dx + x log(y/x) dy − 2x dy = 0

*Solution.* dy/dx = −y/(x log(y/x) − 2x) = y/(2x − x log(y/x)). F(λx, λy) = λy/(λ(2x − x log(y/x))) = λ⁰F: **homogeneous**.

Put y = vx: v + x dv/dx = v/(2 − log v), so

x dv/dx = v/(2 − log v) − v = (v − 2v + v log v)/(2 − log v) = v(log v − 1)/(2 − log v).

Separate: ((2 − log v)/(v(log v − 1))) dv = dx/x.

Put t = log v − 1, so dt = dv/v and 2 − log v = 1 − t:

∫ ((1 − t)/t) dt = log|t| − t.

So log|log v − 1| − (log v − 1) = log|x| + C₂, that is log|(log v − 1)/x| = log v + C₃ (C₃ = C₂ − 1).

So |(log v − 1)/x| = e^(C₃) v = e^(C₃) y/x, and therefore log v − 1 = Cy (C = ±e^(C₃)).

**Cy = log|y/x| − 1.**

**10.** (1 + e^(x/y)) dx + e^(x/y)(1 − x/y) dy = 0

*Solution.* dx/dy = −e^(x/y)(1 − x/y)/(1 + e^(x/y)) = F(x, y). Replacing x, y by λx, λy does not change x/y, so F(λx, λy) = λ⁰F: **homogeneous**, of the form dx/dy = h(x/y).

Put x = vy, dx/dy = v + y dv/dy:

v + y dv/dy = −e^v(1 − v)/(1 + e^v)

y dv/dy = (−e^v + v e^v − v − v e^v)/(1 + e^v) = −(v + e^v)/(1 + e^v).

Separate: ((1 + e^v)/(v + e^v)) dv = −dy/y. The numerator is the derivative of v + e^v, so

log|v + e^v| = −log|y| + log|C|, that is y(v + e^v) = C.

With v = x/y: **x + y e^(x/y) = C.**

For each of the differential equations in Questions 11 to 15, find the particular solution satisfying the given condition.

**11.** (x + y) dy + (x − y) dx = 0; y = 1 when x = 1

*Solution.* dy/dx = (y − x)/(x + y), homogeneous (degree 0). Put y = vx:

v + x dv/dx = (v − 1)/(1 + v), so x dv/dx = (v − 1 − v − v²)/(1 + v) = −(1 + v²)/(1 + v).

Separate: ((1 + v)/(1 + v²)) dv = −dx/x, that is (1/(1 + v²) + v/(1 + v²)) dv = −dx/x.

Integrating: tan⁻¹v + (1/2) log(1 + v²) = −log|x| + C.

With v = y/x: tan⁻¹(y/x) + (1/2) log((x² + y²)/x²) + log|x| = C, that is tan⁻¹(y/x) + (1/2) log(x² + y²) = C.

At x = 1, y = 1: π/4 + (1/2) log 2 = C.

So tan⁻¹(y/x) + (1/2) log(x² + y²) = π/4 + (1/2) log 2. Multiplying by 2:

**log(x² + y²) + 2 tan⁻¹(y/x) = π/2 + log 2.**

**12.** x² dy + (xy + y²) dx = 0; y = 1 when x = 1

*Solution.* dy/dx = −(xy + y²)/x², homogeneous. Put y = vx:

v + x dv/dx = −v − v², so x dv/dx = −2v − v² = −v(v + 2).

Separate: dv/(v(v + 2)) = −dx/x. Since 1/(v(v + 2)) = (1/2)(1/v − 1/(v + 2)):

(1/2) log|v/(v + 2)| = −log|x| + log|C|, so v/(v + 2) = K/x² (K = ±C²).

With v = y/x: y/(y + 2x) = K/x², that is x²y = K(y + 2x).

At x = 1, y = 1: 1 = K × 3, K = 1/3. So 3x²y = y + 2x.

**y + 2x = 3x²y.**

**13.** [x sin²(y/x) − y] dx + x dy = 0; y = π/4 when x = 1

*Solution.* dy/dx = (y − x sin²(y/x))/x, homogeneous. Put y = vx:

v + x dv/dx = v − sin²v, so x dv/dx = −sin²v.

Separate: −cosec²v dv = dx/x. Integrating: cot v = log|x| + C.

At x = 1, y = π/4 (so v = π/4): cot(π/4) = 1 = 0 + C, C = 1.

cot(y/x) = log|x| + 1 = log|x| + log e, so **cot(y/x) = log|ex|.**

**14.** dy/dx − y/x + cosec(y/x) = 0; y = 0 when x = 1

*Solution.* dy/dx = y/x − cosec(y/x), homogeneous. Put y = vx:

v + x dv/dx = v − cosec v, so x dv/dx = −cosec v, that is sin v dv = −dx/x.

Integrating: −cos v = −log|x| − C, so cos v = log|x| + C.

At x = 1, y = 0: cos 0 = 1 = 0 + C, C = 1.

cos(y/x) = log|x| + 1, that is **cos(y/x) = log|ex|.**

**15.** 2xy + y² − 2x² (dy/dx) = 0; y = 2 when x = 1

*Solution.* dy/dx = (2xy + y²)/(2x²), homogeneous. Put y = vx:

v + x dv/dx = (2v + v²)/2 = v + v²/2, so x dv/dx = v²/2.

Separate: 2 dv/v² = dx/x. Integrating: −2/v = log|x| + C, that is −2x/y = log|x| + C.

At x = 1, y = 2: −1 = 0 + C, C = −1. So −2x/y = log|x| − 1, giving

**y = 2x/(1 − log|x|)** (x ≠ 0, x ≠ e).

**16.** A homogeneous differential equation of the form dx/dy = h(x/y) can be solved by making the substitution
(A) y = vx (B) v = yx (C) x = vy (D) x = v

*Solution.* For dx/dy = h(x/y) we put x/y = v, that is x = vy (see the Note in 9.4.2). **Answer: (C).**

**17.** Which of the following is a homogeneous differential equation?
(A) (4x + 6y + 5) dy − (3y + 2x + 4) dx = 0
(B) (xy) dx − (x³ + y³) dy = 0
(C) (x³ + 2y²) dx + 2xy dy = 0
(D) y² dx + (x² − xy − y²) dy = 0

*Solution.* Write each as dy/dx = F(x, y) and check the degrees:

(A) F = (3y + 2x + 4)/(4x + 6y + 5): the constants 4 and 5 have degree 0 while the other terms have degree 1, so it is not homogeneous.

(B) F = xy/(x³ + y³): F(λx, λy) = λ⁻¹F, degree −1, not 0. Not homogeneous (as a differential equation).

(C) F = −(x³ + 2y²)/(2xy): x³ has degree 3 but 2y² has degree 2. Not homogeneous.

(D) F = −y²/(x² − xy − y²): every term has degree 2, so F(λx, λy) = λ⁰F. **Homogeneous.**

**Answer: (D).**

### Exercise 9.5

For each of the differential equations in Questions 1 to 12, find the general solution.

**1.** dy/dx + 2y = sin x

*Solution.* Linear with P = 2, Q = sin x. I.F. = e^(∫2 dx) = **e^(2x)**.

y e^(2x) = ∫ e^(2x) sin x dx + C. Let I = ∫ e^(2x) sin x dx. By parts, taking sin x and then cos x as the first function:

I = sin x · (e^(2x)/2) − ∫ cos x · (e^(2x)/2) dx = (e^(2x) sin x)/2 − (1/2)[cos x · (e^(2x)/2) + ∫ sin x · (e^(2x)/2) dx]

= (e^(2x) sin x)/2 − (e^(2x) cos x)/4 − I/4.

So (5/4) I = e^(2x)(2 sin x − cos x)/4, and I = e^(2x)(2 sin x − cos x)/5.

y e^(2x) = e^(2x)(2 sin x − cos x)/5 + C, so

**y = (2 sin x − cos x)/5 + Ce^(−2x).**

**2.** dy/dx + 3y = e^(−2x)

*Solution.* P = 3, Q = e^(−2x). I.F. = **e^(3x)**.

y e^(3x) = ∫ e^(−2x) e^(3x) dx + C = ∫ eˣ dx + C = eˣ + C.

**y = e^(−2x) + Ce^(−3x).**

**3.** dy/dx + y/x = x²

*Solution.* P = 1/x, Q = x². I.F. = e^(∫dx/x) = e^(log x) = **x** (x > 0).

y · x = ∫ x² · x dx + C = x⁴/4 + C.

**xy = x⁴/4 + C.**

**4.** dy/dx + (sec x) y = tan x (0 ≤ x < π/2)

*Solution.* P = sec x, Q = tan x. I.F. = e^(∫sec x dx) = e^(log(sec x + tan x)) = **sec x + tan x**.

y(sec x + tan x) = ∫ tan x (sec x + tan x) dx + C = ∫ (sec x tan x + tan²x) dx + C

= ∫ (sec x tan x + sec²x − 1) dx + C = sec x + tan x − x + C.

**y(sec x + tan x) = sec x + tan x − x + C.**

**5.** cos²x (dy/dx) + y = tan x (0 ≤ x < π/2)

*Solution.* Divide by cos²x: dy/dx + (sec²x) y = sec²x tan x. P = sec²x, Q = sec²x tan x.

I.F. = e^(∫sec²x dx) = **e^(tan x)**.

y e^(tan x) = ∫ sec²x tan x e^(tan x) dx + C. Put t = tan x, dt = sec²x dx:

∫ t eᵗ dt = t eᵗ − eᵗ = (t − 1)eᵗ.

So y e^(tan x) = (tan x − 1) e^(tan x) + C, that is

**y = (tan x − 1) + Ce^(−tan x).**

**6.** x (dy/dx) + 2y = x² log x

*Solution.* Divide by x: dy/dx + (2/x) y = x log x. I.F. = e^(2 log x) = **x²**.

y x² = ∫ x³ log x dx + C. By parts (log x first): ∫ x³ log x dx = (x⁴/4) log x − ∫ (x⁴/4)(1/x) dx = (x⁴/4) log x − x⁴/16.

So y x² = (x⁴/16)(4 log x − 1) + C.

**y = (x²/16)(4 log x − 1) + Cx⁻².**

**7.** x log x (dy/dx) + y = (2/x) log x

*Solution.* Divide by x log x: dy/dx + y/(x log x) = 2/x². So P = 1/(x log x), Q = 2/x².

I.F. = e^(∫dx/(x log x)) = e^(log(log x)) = **log x** (put t = log x to integrate).

y log x = ∫ (2/x²) log x dx + C. By parts (log x first, x⁻² second):

∫ log x · x⁻² dx = log x · (−1/x) − ∫ (1/x)(−1/x) dx = −(log x)/x − 1/x.

So y log x = 2(−(log x)/x − 1/x) + C:

**y log x = −(2/x)(1 + log|x|) + C.**

**8.** (1 + x²) dy + 2xy dx = cot x dx (x ≠ 0)

*Solution.* Divide by (1 + x²) dx: dy/dx + (2x/(1 + x²)) y = cot x/(1 + x²).

I.F. = e^(∫2x/(1 + x²) dx) = e^(log(1 + x²)) = **1 + x²**.

y(1 + x²) = ∫ (cot x/(1 + x²))(1 + x²) dx + C = ∫ cot x dx + C = log|sin x| + C.

**y(1 + x²) = log|sin x| + C**, that is y = (1 + x²)⁻¹ log|sin x| + C(1 + x²)⁻¹.

**9.** x (dy/dx) + y − x + xy cot x = 0 (x ≠ 0)

*Solution.* Divide by x: dy/dx + (1/x + cot x) y = 1. So P = 1/x + cot x, Q = 1.

I.F. = e^(∫(1/x + cot x) dx) = e^(log x + log sin x) = e^(log(x sin x)) = **x sin x**.

y x sin x = ∫ x sin x dx + C = −x cos x + sin x + C (by parts).

Divide by x sin x:

**y = 1/x − cot x + C/(x sin x).**

**10.** (x + y) (dy/dx) = 1

*Solution.* This is not linear in y, but dx/dy = x + y, that is **dx/dy − x = y**, which is linear in x with P₁ = −1, Q₁ = y.

I.F. = e^(∫−1 dy) = **e^(−y)**.

x e^(−y) = ∫ y e^(−y) dy + C = −y e^(−y) − e^(−y) + C (by parts).

So x = −y − 1 + Ceʸ, that is **x + y + 1 = Ceʸ.**

**11.** y dx + (x − y²) dy = 0

*Solution.* dx/dy = (y² − x)/y, that is **dx/dy + (1/y) x = y**. Linear in x: P₁ = 1/y, Q₁ = y.

I.F. = e^(∫dy/y) = e^(log y) = **y**.

x y = ∫ y · y dy + C = y³/3 + C.

**x = y²/3 + C/y.**

**12.** (x + 3y²) (dy/dx) = y (y > 0)

*Solution.* dx/dy = (x + 3y²)/y, that is **dx/dy − (1/y) x = 3y**. P₁ = −1/y, Q₁ = 3y.

I.F. = e^(−log y) = **1/y**.

x/y = ∫ 3y · (1/y) dy + C = 3y + C.

**x = 3y² + Cy.**

For each of the differential equations in Questions 13 to 15, find a particular solution satisfying the given condition.

**13.** dy/dx + 2y tan x = sin x; y = 0 when x = π/3

*Solution.* P = 2 tan x, Q = sin x. I.F. = e^(2∫tan x dx) = e^(2 log sec x) = **sec²x**.

y sec²x = ∫ sin x sec²x dx + C = ∫ sec x tan x dx + C = sec x + C.

At x = π/3, y = 0: 0 = sec(π/3) + C = 2 + C, so C = −2.

y sec²x = sec x − 2. Multiplying by cos²x:

**y = cos x − 2 cos²x.**

**14.** (1 + x²) dy/dx + 2xy = 1/(1 + x²); y = 0 when x = 1

*Solution.* Divide by 1 + x²: dy/dx + (2x/(1 + x²)) y = 1/(1 + x²)². I.F. = **1 + x²**.

y(1 + x²) = ∫ (1/(1 + x²)²)(1 + x²) dx + C = ∫ dx/(1 + x²) + C = tan⁻¹x + C.

At x = 1, y = 0: 0 = π/4 + C, so C = −π/4.

**y(1 + x²) = tan⁻¹x − π/4.**

**15.** dy/dx − 3y cot x = sin 2x; y = 2 when x = π/2

*Solution.* P = −3 cot x, Q = sin 2x. I.F. = e^(−3∫cot x dx) = e^(−3 log sin x) = 1/sin³x = **cosec³x**.

y cosec³x = ∫ sin 2x cosec³x dx + C = ∫ (2 sin x cos x)/sin³x dx + C = 2∫ cot x cosec x dx + C = −2 cosec x + C.

At x = π/2, y = 2: 2 × 1 = −2 × 1 + C, so C = 4.

y cosec³x = 4 − 2 cosec x. Multiply by sin³x:

**y = 4 sin³x − 2 sin²x.**

**16.** Find the equation of a curve passing through the origin, given that the slope of the tangent to the curve at any point (x, y) equals the sum of the coordinates of the point.

*Solution.* dy/dx = x + y, that is **dy/dx − y = x**. I.F. = **e^(−x)**.

y e^(−x) = ∫ x e^(−x) dx + C = −x e^(−x) − e^(−x) + C, so y = −x − 1 + Ceˣ.

Through (0, 0): 0 = 0 − 1 + C, C = 1. So y = eˣ − x − 1.

**x + y + 1 = eˣ.**

**17.** Find the equation of a curve passing through (0, 2), given that the sum of the coordinates of any point on the curve exceeds the magnitude of the slope of the tangent to the curve at that point by 5.

*Solution.* Following NCERT, write the condition as x + y = dy/dx + 5, that is

**dy/dx − y = x − 5.** Linear with P = −1, Q = x − 5; I.F. = **e^(−x)**.

y e^(−x) = ∫ (x − 5) e^(−x) dx + C. By parts: ∫ (x − 5)e^(−x) dx = −(x − 5)e^(−x) − e^(−x) = (4 − x)e^(−x).

So y = 4 − x + Ceˣ. Through (0, 2): 2 = 4 + C, C = −2.

**y = 4 − x − 2eˣ.**

(Honest note: on this curve dy/dx = −1 − 2eˣ is negative and x + y − 5 = −1 − 2eˣ, so the curve satisfies dy/dx = x + y − 5, which is the equation NCERT intends. Read literally with the modulus, |dy/dx| = x + y − 5 would need x + y ≥ 5, which fails at (0, 2); the book's answer is y = 4 − x − 2eˣ.)

**18.** The integrating factor of the differential equation x (dy/dx) − y = 2x² is
(A) e⁻ˣ (B) e⁻ʸ (C) 1/x (D) x

*Solution.* Divide by x: dy/dx − (1/x) y = 2x. P = −1/x, so I.F. = e^(−log x) = 1/x. **Answer: (C) 1/x.**

**19.** The integrating factor of the differential equation (1 − y²) (dx/dy) + yx = ay (−1 < y < 1) is
(A) 1/(y² − 1) (B) 1/√(y² − 1) (C) 1/(1 − y²) (D) 1/√(1 − y²)

*Solution.* Divide by 1 − y²: dx/dy + (y/(1 − y²)) x = ay/(1 − y²). This is linear in x with P₁ = y/(1 − y²).

∫ y/(1 − y²) dy = −(1/2) log(1 − y²), so I.F. = e^(−(1/2) log(1 − y²)) = 1/√(1 − y²).

**Answer: (D) 1/√(1 − y²).**

### Miscellaneous Exercise on Chapter 9

**1.** For each of the differential equations given below, indicate its order and degree (if defined).

(i) d²y/dx² + 5x (dy/dx)² − 6y = log x

(ii) (dy/dx)³ − 4(dy/dx)² + 7y = sin x

(iii) d⁴y/dx⁴ − sin(d³y/dx³) = 0

*Solution.*

(i) Highest derivative d²y/dx², with power 1: **order 2, degree 1**. (log x involves only x.)

(ii) Only dy/dx occurs; its highest power is 3: **order 1, degree 3**.

(iii) Highest derivative d⁴y/dx⁴: **order 4**. The term sin(d³y/dx³) is not a polynomial in the derivatives: **degree not defined**.

**2.** For each of the exercises given below, verify that the given function (implicit or explicit) is a solution of the corresponding differential equation.

(i) xy = aeˣ + be⁻ˣ + x² : x (d²y/dx²) + 2 (dy/dx) − xy + x² − 2 = 0

(ii) y = eˣ(a cos x + b sin x) : d²y/dx² − 2 (dy/dx) + 2y = 0

(iii) y = x sin 3x : d²y/dx² + 9y − 6 cos 3x = 0

(iv) x² = 2y² log y : (x² + y²)(dy/dx) − xy = 0

*Solution.*

(i) Differentiate xy = aeˣ + be⁻ˣ + x² with respect to x: y + x y′ = aeˣ − be⁻ˣ + 2x.

Differentiate again: y′ + y′ + x y″ = aeˣ + be⁻ˣ + 2, that is x y″ + 2y′ = aeˣ + be⁻ˣ + 2.

From the given relation, aeˣ + be⁻ˣ = xy − x². So x y″ + 2y′ = xy − x² + 2, which gives

x y″ + 2y′ − xy + x² − 2 = 0. **Verified.**

(ii) y = eˣ(a cos x + b sin x).

y′ = eˣ(a cos x + b sin x) + eˣ(−a sin x + b cos x) = eˣ[(a + b) cos x + (b − a) sin x].

y″ = eˣ[(a + b) cos x + (b − a) sin x] + eˣ[−(a + b) sin x + (b − a) cos x] = eˣ[2b cos x − 2a sin x].

y″ − 2y′ + 2y = eˣ[2b cos x − 2a sin x − 2(a + b) cos x − 2(b − a) sin x + 2a cos x + 2b sin x]

= eˣ[(2b − 2a − 2b + 2a) cos x + (−2a − 2b + 2a + 2b) sin x] = 0. **Verified.**

(iii) y = x sin 3x. y′ = sin 3x + 3x cos 3x. y″ = 3 cos 3x + 3 cos 3x − 9x sin 3x = 6 cos 3x − 9x sin 3x.

y″ + 9y − 6 cos 3x = 6 cos 3x − 9x sin 3x + 9x sin 3x − 6 cos 3x = 0. **Verified.**

(iv) Differentiate x² = 2y² log y: 2x = 2[2y log y + y² × (1/y)] y′ = (4y log y + 2y) y′.

So y′ = x/(y(2 log y + 1)).

Also x² + y² = 2y² log y + y² = y²(2 log y + 1). So

(x² + y²) y′ − xy = y²(2 log y + 1) × x/(y(2 log y + 1)) − xy = xy − xy = 0. **Verified.**

**3.** Prove that x² − y² = c(x² + y²)² is the general solution of the differential equation (x³ − 3xy²) dx = (y³ − 3x²y) dy, where c is a parameter.

*Solution.* dy/dx = (x³ − 3xy²)/(y³ − 3x²y). Every term has degree 3, so the equation is homogeneous. Put y = vx (dividing top and bottom by x³):

v + x dv/dx = (1 − 3v²)/(v³ − 3v)

x dv/dx = (1 − 3v² − v⁴ + 3v²)/(v³ − 3v) = (1 − v⁴)/(v³ − 3v).

Separate: ((v³ − 3v)/(1 − v⁴)) dv = dx/x.

Put w = v², so v dv = dw/2 and (v³ − 3v) dv = (v² − 3) v dv = (w − 3) dw/2, while 1 − v⁴ = (1 − w)(1 + w). Partial fractions:

(w − 3)/((1 − w)(1 + w)) = −1/(1 − w) − 2/(1 + w)

(check: −(1 + w) − 2(1 − w) = w − 3 ✔). So

∫ ((v³ − 3v)/(1 − v⁴)) dv = (1/2)[log|1 − w| − 2 log|1 + w|] = (1/2) log(|1 − v²|/(1 + v²)²).

Hence (1/2) log(|1 − v²|/(1 + v²)²) = log|x| + log|C₁|, so (1 − v²)/(1 + v²)² = c′x² for a constant c′.

With v = y/x: ((x² − y²)/x²) × (x⁴/(x² + y²)²) = c′x², that is x²(x² − y²)/(x² + y²)² = c′x².

So x² − y² = c′(x² + y²)². This is the given relation with c = c′, so **x² − y² = c(x² + y²)² is the general solution.**

(Alternatively, differentiate x² − y² = c(x² + y²)², eliminate c using the relation itself, and simplify to (x³ − 3xy²) dx = (y³ − 3x²y) dy.)

**4.** Find the general solution of dy/dx + √((1 − y²)/(1 − x²)) = 0.

*Solution.* dy/dx = −√(1 − y²)/√(1 − x²), so dy/√(1 − y²) = −dx/√(1 − x²).

Integrating: sin⁻¹y = −sin⁻¹x + C.

**sin⁻¹x + sin⁻¹y = C.**

**5.** Show that the general solution of dy/dx + (y² + y + 1)/(x² + x + 1) = 0 is given by (x + y + 1) = A(1 − x − y − 2xy), where A is a parameter.

*Solution.* Separate: dy/(y² + y + 1) + dx/(x² + x + 1) = 0.

Since y² + y + 1 = (y + 1/2)² + (√3/2)², ∫ dy/(y² + y + 1) = (2/√3) tan⁻¹((2y + 1)/√3), and similarly for x. So

(2/√3) tan⁻¹((2y + 1)/√3) + (2/√3) tan⁻¹((2x + 1)/√3) = C₁, that is

tan⁻¹((2x + 1)/√3) + tan⁻¹((2y + 1)/√3) = C (C = √3 C₁/2).

Use tan⁻¹p + tan⁻¹q = tan⁻¹((p + q)/(1 − pq)):

(p + q) = (2x + 2y + 2)/√3 and 1 − pq = 1 − (2x + 1)(2y + 1)/3 = (3 − 4xy − 2x − 2y − 1)/3 = (2 − 2x − 2y − 4xy)/3.

So (p + q)/(1 − pq) = (2(x + y + 1)/√3) × (3/(2(1 − x − y − 2xy))) = √3(x + y + 1)/(1 − x − y − 2xy).

Hence tan⁻¹[√3(x + y + 1)/(1 − x − y − 2xy)] = C, so √3(x + y + 1)/(1 − x − y − 2xy) = tan C, that is

**x + y + 1 = A(1 − x − y − 2xy)**, where A = (tan C)/√3 is a parameter. Shown.

**6.** Find the equation of the curve passing through (0, π/4) whose differential equation is sin x cos y dx + cos x sin y dy = 0.

*Solution.* Divide by cos x cos y: tan x dx + tan y dy = 0.

Integrating: log|sec x| + log|sec y| = log|C|, so sec x · sec y = C.

At (0, π/4): sec 0 · sec(π/4) = 1 × √2 = C.

sec x sec y = √2, that is **cos y = sec x/√2** (equivalently √2 cos x cos y = 1).

**7.** Find the particular solution of (1 + e^(2x)) dy + (1 + y²) eˣ dx = 0, given that y = 1 when x = 0.

*Solution.* Separate: dy/(1 + y²) = −eˣ dx/(1 + e^(2x)).

For the right side put t = eˣ, dt = eˣ dx: ∫ eˣ dx/(1 + e^(2x)) = ∫ dt/(1 + t²) = tan⁻¹(eˣ).

So tan⁻¹y = −tan⁻¹(eˣ) + C.

At x = 0, y = 1: π/4 = −π/4 + C, so C = π/2.

**tan⁻¹y + tan⁻¹(eˣ) = π/2.** (Since tan⁻¹(eˣ) + tan⁻¹(e⁻ˣ) = π/2, this is the same as y = e⁻ˣ.)

**8.** Solve y e^(x/y) dx = (x e^(x/y) + y²) dy (y ≠ 0).

*Solution.* Move the x e^(x/y) dy term to the left:

e^(x/y)(y dx − x dy) = y² dy, so e^(x/y) · (y dx − x dy)/y² = dy.

But (y dx − x dy)/y² = d(x/y). So e^(x/y) d(x/y) = dy, that is d(e^(x/y)) = dy.

Integrating: **e^(x/y) = y + C.**

(One can also put x = vy: the equation becomes e^v dv = dy, with the same answer.)

**9.** Find the particular solution of (x − y)(dx + dy) = dx − dy, given that y = −1 when x = 0. (Hint: put x − y = t.)

*Solution.* Put x − y = t, so dx − dy = dt and dy = dx − dt, which gives dx + dy = 2dx − dt. The equation becomes

t(2dx − dt) = dt, that is 2t dx = (1 + t) dt, so 2 dx = (1 + 1/t) dt.

Integrating: 2x = t + log|t| + C. With t = x − y: 2x = x − y + log|x − y| + C, that is x + y = log|x − y| + C.

At x = 0, y = −1: −1 = log 1 + C, so C = −1.

**log|x − y| = x + y + 1.**

**10.** Solve [e^(−2√x)/√x − y/√x] (dx/dy) = 1 (x ≠ 0).

*Solution.* dy/dx = e^(−2√x)/√x − y/√x, that is **dy/dx + (1/√x) y = e^(−2√x)/√x**. Linear with P = 1/√x.

I.F. = e^(∫x^(−1/2) dx) = **e^(2√x)**.

y e^(2√x) = ∫ (e^(−2√x)/√x) e^(2√x) dx + C = ∫ x^(−1/2) dx + C = 2√x + C.

**y e^(2√x) = 2√x + C.**

**11.** Find a particular solution of dy/dx + y cot x = 4x cosec x (x ≠ 0), given that y = 0 when x = π/2.

*Solution.* P = cot x, Q = 4x cosec x. I.F. = e^(log sin x) = **sin x**.

y sin x = ∫ 4x cosec x · sin x dx + C = ∫ 4x dx + C = 2x² + C.

At x = π/2, y = 0: 0 = 2(π²/4) + C, so C = −π²/2.

**y sin x = 2x² − π²/2.**

**12.** Find a particular solution of (x + 1) dy/dx = 2e^(−y) − 1, given that y = 0 when x = 0.

*Solution.* Separate: dy/(2e^(−y) − 1) = dx/(x + 1). Multiply the left fraction by eʸ/eʸ: eʸ dy/(2 − eʸ) = dx/(x + 1).

Integrating (the numerator eʸ is minus the derivative of 2 − eʸ): −log|2 − eʸ| = log|x + 1| + log|C|, so (2 − eʸ)(x + 1) = K (a constant).

At x = 0, y = 0: (2 − 1)(1) = K, K = 1. So 2 − eʸ = 1/(x + 1), eʸ = 2 − 1/(x + 1) = (2x + 1)/(x + 1).

**y = log|(2x + 1)/(x + 1)|**, x ≠ −1.

**13.** The general solution of the differential equation (y dx − x dy)/y = 0 is
(A) xy = C (B) x = Cy² (C) y = Cx (D) y = Cx²

*Solution.* y dx = x dy, so dy/y = dx/x. Integrating: log|y| = log|x| + log|C|, so y = Cx. **Answer: (C).**

**14.** The general solution of a differential equation of the type dx/dy + P₁x = Q₁ is
(A) y e^(∫P₁dy) = ∫ (Q₁ e^(∫P₁dy)) dy + C
(B) y · e^(∫P₁dx) = ∫ (Q₁ e^(∫P₁dx)) dx + C
(C) x e^(∫P₁dy) = ∫ (Q₁ e^(∫P₁dy)) dy + C
(D) x e^(∫P₁dx) = ∫ (Q₁ e^(∫P₁dx)) dx + C

*Solution.* Here x is the dependent variable and y the independent one, so I.F. = e^(∫P₁ dy) and the solution is x · I.F. = ∫ Q₁ · I.F. dy + C. **Answer: (C).**

**15.** The general solution of the differential equation eˣ dy + (y eˣ + 2x) dx = 0 is
(A) x eʸ + x² = C (B) x eʸ + y² = C (C) y eˣ + x² = C (D) y eʸ + x² = C

*Solution.* Divide by eˣ dx: dy/dx + y = −2x e⁻ˣ. Linear with P = 1, I.F. = eˣ.

y eˣ = ∫ (−2x e⁻ˣ) eˣ dx + C = −x² + C, so y eˣ + x² = C. (Or note eˣ dy + y eˣ dx = d(y eˣ).) **Answer: (C).**

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** Find the general solution of the differential equation (1 + x²) dy/dx + y = tan⁻¹x.

::: solve
Step: Divide by 1 + x²: dy/dx + y/(1 + x²) = tan⁻¹x/(1 + x²). This is linear with P = 1/(1 + x²).
Step: I.F. = e^(∫dx/(1 + x²)) = e^(tan⁻¹x).
Step: y e^(tan⁻¹x) = ∫ (tan⁻¹x/(1 + x²)) e^(tan⁻¹x) dx + C. Put t = tan⁻¹x: ∫ t eᵗ dt = (t − 1)eᵗ.
Step: So y e^(tan⁻¹x) = (tan⁻¹x − 1) e^(tan⁻¹x) + C, giving y = tan⁻¹x − 1 + Ce^(−tan⁻¹x).
Answer: Dividing by 1 + x² puts the equation in the linear form dy/dx + Py = Q with P = 1/(1 + x²) and Q = tan⁻¹x/(1 + x²). The integrating factor is e^(∫P dx) = e^(tan⁻¹x). So y e^(tan⁻¹x) = ∫ (tan⁻¹x/(1 + x²)) e^(tan⁻¹x) dx + C. Substituting t = tan⁻¹x, dt = dx/(1 + x²), the integral becomes ∫ t eᵗ dt = t eᵗ − eᵗ. Hence y e^(tan⁻¹x) = (tan⁻¹x − 1)e^(tan⁻¹x) + C, and the general solution is y = tan⁻¹x − 1 + Ce^(−tan⁻¹x).
:::

**Q2.** Show that the differential equation x (dy/dx) = y + x tan(y/x) is homogeneous and solve it.

::: solve
Step: dy/dx = y/x + tan(y/x) = F(x, y); replacing x, y by λx, λy leaves F unchanged, so F is homogeneous of degree 0.
Step: Put y = vx: v + x dv/dx = v + tan v, so x dv/dx = tan v.
Step: Separate: cot v dv = dx/x. Integrate: log|sin v| = log|x| + log|C|.
Step: So sin v = Cx, that is sin(y/x) = Cx.
Answer: Writing the equation as dy/dx = y/x + tan(y/x) = F(x, y), we see that F(λx, λy) = λy/(λx) + tan(λy/λx) = λ⁰F(x, y), so F is homogeneous of degree zero and the equation is homogeneous. Substituting y = vx and dy/dx = v + x dv/dx gives v + x dv/dx = v + tan v, so x dv/dx = tan v. Separating the variables, cot v dv = dx/x, and integrating, log|sin v| = log|x| + log|C|. Hence sin v = Cx, and the general solution is sin(y/x) = Cx.
:::

### Long answer question (5 marks)

**Q3.** Show that the differential equation x² (dy/dx) = y² + 2xy is homogeneous. Find its general solution, and the particular solution for which y = 1 when x = 1.

::: solve
Step: dy/dx = (y² + 2xy)/x²; all terms have degree 2, so F(λx, λy) = λ⁰F: homogeneous.
Step: Put y = vx: v + x dv/dx = v² + 2v, so x dv/dx = v² + v = v(v + 1).
Step: Separate and use partial fractions: (1/v − 1/(v + 1)) dv = dx/x, so log|v/(v + 1)| = log|x| + log|C|.
Step: v/(v + 1) = Cx gives y/(x + y) = Cx, the general solution.
Step: At (1, 1): 1/2 = C. So 2y = x(x + y), that is y(2 − x) = x², y = x²/(2 − x).
Answer: The equation can be written dy/dx = (y² + 2xy)/x² = F(x, y). Every term in the numerator and denominator has degree 2, so F(λx, λy) = λ²(y² + 2xy)/(λ²x²) = λ⁰F(x, y). Thus F is homogeneous of degree zero and the differential equation is homogeneous.
Answer: Put y = vx, so dy/dx = v + x dv/dx. Then v + x dv/dx = v² + 2v, which gives x dv/dx = v² + v = v(v + 1). Separating the variables and using 1/(v(v + 1)) = 1/v − 1/(v + 1), we get (1/v − 1/(v + 1)) dv = dx/x. Integrating, log|v| − log|v + 1| = log|x| + log|C|, that is v/(v + 1) = Cx. Replacing v by y/x, v/(v + 1) = y/(x + y), so the general solution is y/(x + y) = Cx, or y = Cx(x + y).
Answer: For the particular solution, put x = 1 and y = 1: 1/(1 + 1) = C, so C = 1/2. Then y/(x + y) = x/2, that is 2y = x² + xy, or y(2 − x) = x². Hence the particular solution is y = x²/(2 − x), x ≠ 2. Check: dy/dx = (4x − x²)/(2 − x)², and (y² + 2xy)/x² = (x² + 2x(2 − x))/(2 − x)² = (4x − x²)/(2 − x)², so the equation is satisfied.
:::

## Practice questions

1. (1 mark) Write the order and degree of (d²y/dx²)³ + (dy/dx)⁴ + y = 0.
2. (1 mark) How many arbitrary constants are there in the general solution of a differential equation of order 3?
3. (1 mark) Find the integrating factor of dy/dx + (3/x) y = x² (x > 0).
4. (2 marks) Find the general solution of dy/dx = e^(x − y).
5. (2 marks) Verify that y = e^(2x) + e^(−2x) is a solution of d²y/dx² − 4y = 0.
6. (3 marks) Solve dy/dx + y = e^(−x).
7. (3 marks) Find the particular solution of dy/dx = 2x(1 + y²), given that y = 1 when x = 0.
8. (3 marks) Show that dy/dx = y/x + x/y is homogeneous and solve it.
9. (5 marks) Find the particular solution of (x² − 1) dy/dx + 2xy = 2/(x² − 1), |x| < 1, given that y = 0 when x = 0.
10. (Case-based, 4 marks) A cup of tea at 90 °C is left in a room at 25 °C. By Newton's law of cooling, the rate of fall of its temperature T (°C) is proportional to the excess of T over the room temperature: dT/dt = −k(T − 25), where t is in minutes and k > 0. After 10 minutes the tea is at 60 °C.
(a) Which method solves this differential equation, and what is its order and degree? (1)
(b) Find T in terms of t and k. (1)
(c) Find k, and the temperature of the tea after 20 minutes. (2)

### Answers

1. Highest derivative d²y/dx²: **order 2**; its power is 3: **degree 3**.
2. **3** (the general solution of an n-th order equation has n arbitrary constants).
3. I.F. = e^(∫3/x dx) = e^(3 log x) = **x³**.
4. eʸ dy = eˣ dx, so **eʸ = eˣ + C**.
5. y′ = 2e^(2x) − 2e^(−2x), y″ = 4e^(2x) + 4e^(−2x) = 4y, so y″ − 4y = 0 ✔.
6. I.F. = eˣ; y eˣ = ∫ e^(−x) eˣ dx = x + C, so **y = (x + C)e^(−x)**.
7. dy/(1 + y²) = 2x dx, so tan⁻¹y = x² + C; at (0, 1), C = π/4. **y = tan(x² + π/4)**.
8. F(λx, λy) = λ⁰F, homogeneous. y = vx: x dv/dx = 1/v, so v dv = dx/x and v²/2 = log|x| + C. **y² = 2x² log|x| + Cx²** (C a new constant).
9. Divide by x² − 1: dy/dx + (2x/(x² − 1)) y = 2/(x² − 1)²; I.F. = x² − 1 (up to sign). y(x² − 1) = ∫ 2/(x² − 1) dx = log|(x − 1)/(x + 1)| + C. At x = 0, y = 0: 0 = log 1 + C, C = 0. **y = (1/(x² − 1)) log|(x − 1)/(x + 1)|**.
10. (a) **Variables separable**; **order 1, degree 1**. (b) dT/(T − 25) = −k dt, so log(T − 25) = −kt + C; at t = 0, T = 90, so **T = 25 + 65e^(−kt)**. (c) 60 = 25 + 65e^(−10k) gives e^(−10k) = 7/13, so **k = (1/10) log(13/7) ≈ 0.0619 per minute**; after 20 minutes T = 25 + 65(7/13)² = 25 + 3185/169 ≈ **43.8 °C**.
