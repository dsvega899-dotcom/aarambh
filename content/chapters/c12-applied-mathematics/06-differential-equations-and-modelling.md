---
title: Differential Equations and Modelling
chapter: 6
summary: Order and degree, general and particular solutions, forming differential equations, solving by direct integration and variable separation, and growth, decay, compounding, depreciation, cooling and marginal-cost models. CBSE Applied Mathematics Class 12, Unit III, every syllabus topic, with worked examples and exercises solved.
---
## Chapter coverage

Every topic of the CBSE 2026-27 syllabus for this unit (Applied Mathematics, code 241), in syllabus order:

- ✅ 6.1 What a differential equation is · definition, ordinary and partial differential equations, notation y′, y″ (CBSE syllabus 3.10)
- ✅ 6.2 Order and degree · order, degree (only when the equation is a polynomial in its derivatives), many solved examples (CBSE syllabus 3.10)
- ✅ 6.3 Solutions · general solution, particular solution, verifying that a function is a solution (CBSE syllabus 3.10, 3.11)
- ✅ 6.4 Formation of differential equations · eliminating one and two arbitrary constants; families of lines, circles, parabolas, y = Aeᵏˣ (CBSE syllabus 3.11)
- ✅ 6.5 Solving by direct integration · dy/dx = f(x), including second-order equations solved by integrating twice (CBSE syllabus 3.11)
- ✅ 6.6 Solving by variable separation · dy/dx = g(y) and dy/dx = f(x)g(y); particular solutions from initial conditions (CBSE syllabus 3.11)
- ✅ 6.7 Growth and decay models · dP/dt = kP, population growth, doubling time, radioactive decay and half-life, Newton's law of cooling (CBSE syllabus 3.11, applications)
- ✅ 6.8 Models in commerce and economics · continuous compounding, depreciation, sales decay, marginal cost, marginal revenue and marginal profit (CBSE syllabus 3.11, applications)
- ✅ Worked exercises with full solutions

> **CBSE 2026-27:** Unit III Calculus carries 15 marks for the whole unit, shared with the other calculus chapters (Chapters 4 and 5). For differential equations the syllabus asks only for order and degree, general and particular solutions, formation by eliminating arbitrary constants, and solution by **variable separation and direct integration only**. Other methods (homogeneous equations, integrating factors) are not prescribed for Applied Mathematics. Throughout this chapter **log x means the natural logarithm logₑ x** (also written ln x).

## 6.1 What is a differential equation?

### 6.1.1 Definition

An ordinary equation such as x² − 5x + 6 = 0 connects an unknown number x with known numbers. A **differential equation** connects an unknown **function** with one or more of its **derivatives**.

> **Definition.** An equation involving an independent variable, a dependent variable and one or more derivatives of the dependent variable with respect to the independent variable is called a **differential equation**.

Examples (x is the independent variable, y the dependent variable):

1. dy/dx = 3x² + 1
2. dy/dx = 0.05y
3. d²y/dx² + 4 dy/dx − 5y = 0
4. x dy/dx + y = eˣ
5. (dy/dx)² − 3x dy/dx + 2y = 0

In each one, the unknown thing we want is the function y = y(x), not a single number.

**Why do we care?** Very often in real life we know **how fast** a quantity changes rather than the quantity itself:

| Situation | What we know | Differential equation |
|---|---|---|
| Population growing in proportion to its size | rate of growth ∝ population | dP/dt = kP |
| Money in a bank compounded continuously at r% | rate of growth = r/100 × amount | dA/dt = (r/100)A |
| Machine losing value in proportion to its value | rate of fall ∝ value | dV/dt = −kV |
| Marginal cost of x units is 20 + 0.4x | derivative of total cost | dC/dx = 20 + 0.4x |
| Hot tea cooling in a room at 25°C | rate of cooling ∝ (T − 25) | dT/dt = −k(T − 25) |

Turning such a statement into an equation and solving it is called **mathematical modelling** with differential equations (Sections 6.7 and 6.8).

### 6.1.2 Notation

We often write the derivatives briefly:

| Long form | Short form | Read as |
|---|---|---|
| dy/dx | y′ or y₁ | first derivative |
| d²y/dx² | y″ or y₂ | second derivative |
| d³y/dx³ | y‴ or y₃ | third derivative |
| dⁿy/dxⁿ | y⁽ⁿ⁾ or yₙ | n-th derivative |

When time t is the independent variable we write dP/dt, dA/dt and so on.

### 6.1.3 Ordinary and partial differential equations

- If the dependent variable depends on **only one** independent variable, the derivatives are ordinary derivatives and the equation is an **ordinary differential equation (ODE)**. Example: dy/dx + 2y = x.
- If the dependent variable depends on **two or more** independent variables, partial derivatives (written with ∂) appear, and the equation is a **partial differential equation**. Example: ∂u/∂x + ∂u/∂y = 0, where u depends on both x and y.

In this course "differential equation" always means an **ordinary** differential equation.

## 6.2 Order and degree of a differential equation

### 6.2.1 Order

> **Order** of a differential equation = the order of the **highest-order derivative** that appears in it.

- dy/dx = 3x² + 1 → highest derivative dy/dx → order 1.
- d²y/dx² + 4 dy/dx − 5y = 0 → highest derivative d²y/dx² → order 2.
- (dy/dx)⁵ + d³y/dx³ = x → highest derivative d³y/dx³ → order 3 (the power 5 on dy/dx does not matter for order).

Order is a positive integer and is **always defined**.

### 6.2.2 Degree

> **Degree** of a differential equation = the **highest power (positive integer index)** of the highest-order derivative, **after the equation has been made a polynomial in the derivatives** y′, y″, y‴, …

So degree is defined **only when** the equation can be written as a polynomial in the derivatives. This means:

- no derivative may sit inside eˣ-type, log-type or trigonometric functions, such as e^(dy/dx) or sin(d²y/dx²);
- fractional powers or roots of derivatives must first be removed (by squaring, cubing, etc.);
- derivatives in a denominator must first be cleared by multiplying through.

The functions of x and y themselves may be anything: eˣ, log x, y² etc. do not stop the degree from being defined, because the condition is about the derivatives only.

**Method for degree**

1. Remove radicals/fractional powers of derivatives (raise both sides to a suitable power).
2. Clear any derivative from a denominator.
3. Check that every derivative now appears only with whole-number powers. If some derivative is trapped inside a non-polynomial function, write "degree not defined".
4. Read the power of the highest-order derivative: that is the degree.

### 6.2.3 Worked examples on order and degree

**Example 1.** Find the order and degree of each equation.

| Equation | Highest derivative | Order | Polynomial in derivatives? | Degree |
|---|---|---|---|---|
| dy/dx = 3x + 2 | dy/dx | 1 | Yes | 1 |
| d²y/dx² + 5 dy/dx + 6y = 0 | d²y/dx² | 2 | Yes | 1 |
| (d²y/dx²)³ + (dy/dx)⁴ + y = 0 | d²y/dx² | 2 | Yes | 3 |
| (d³y/dx³)² − 4(dy/dx)⁵ = eˣ | d³y/dx³ | 3 | Yes | 2 |
| (dy/dx)² + y² log x = 0 | dy/dx | 1 | Yes | 2 |
| y‴ + 2y″ + y′ = 0 | y‴ | 3 | Yes | 1 |
| d⁴y/dx⁴ + (d²y/dx²)³ = x | d⁴y/dx⁴ | 4 | Yes | 1 |
| d²y/dx² + e^(dy/dx) = 0 | d²y/dx² | 2 | No (e^(y′)) | not defined |
| y″ + sin(y′) = 0 | y″ | 2 | No (sin y′) | not defined |

Note the fourth and seventh rows: the degree is the power of the **highest-order** derivative, not the biggest power anywhere in the equation. In row 4, (dy/dx)⁵ has a larger power, but dy/dx is not the highest derivative, so the degree is 2.

**Example 2.** Find the order and degree of [1 + (dy/dx)²]^(3/2) = k d²y/dx².

*Solution.* The left side has the fractional power 3/2. Square both sides:

[1 + (dy/dx)²]³ = k² (d²y/dx²)²

Now the equation is a polynomial in the derivatives. Highest derivative d²y/dx², with power 2.
**Order 2, degree 2.**

**Example 3.** Find the order and degree of y = x dy/dx + a/(dy/dx).

*Solution.* A derivative is in the denominator. Multiply both sides by dy/dx:

y (dy/dx) = x (dy/dx)² + a

Highest derivative dy/dx, highest power 2. **Order 1, degree 2.**

**Example 4.** Find the order and degree of √(1 + dy/dx) = d²y/dx².

*Solution.* Square both sides: 1 + dy/dx = (d²y/dx²)². Highest derivative d²y/dx², power 2. **Order 2, degree 2.**

**Example 5.** Find the order and degree of (d²y/dx²)^(1/3) = dy/dx.

*Solution.* Cube both sides: d²y/dx² = (dy/dx)³. The highest derivative d²y/dx² now has power 1. **Order 2, degree 1.** (Students often wrongly answer 1/3 or 3. The degree is always a positive integer, and only after rationalising.)

**Example 6.** Find the order and degree of y = x dy/dx + √(1 + (dy/dx)²).

*Solution.* Isolate the root: y − x dy/dx = √(1 + (dy/dx)²). Square: (y − x y′)² = 1 + (y′)², i.e. y² − 2xy y′ + x²(y′)² = 1 + (y′)². The highest (and only) derivative is y′, highest power 2. **Order 1, degree 2.**

**Example 7.** Find the order and degree of d³y/dx³ + x² (d²y/dx²)³ + e^y = 0.

*Solution.* e^y is a function of y, not of a derivative, so the equation is a polynomial in the derivatives. Highest derivative d³y/dx³, power 1. **Order 3, degree 1.**

## 6.3 Solutions of a differential equation

### 6.3.1 What is a solution?

> A function y = φ(x) is a **solution** of a differential equation if, when y and its derivatives are substituted, the equation becomes true for all x in the domain (an identity).

For example, y = e^(2x) is a solution of dy/dx = 2y because dy/dx = 2e^(2x) = 2y. A solution is also called an **integral** or a **solution curve** (its graph).

### 6.3.2 General and particular solutions

- A **general solution** contains **arbitrary constants**, and the number of independent arbitrary constants equals the **order** of the equation. It represents a whole **family of curves**.
- A **particular solution** is obtained from the general solution by giving **definite values** to the arbitrary constants, usually from given conditions such as y(0) = 2. It contains no arbitrary constant and represents **one** curve of the family.

Conditions like "y = 2 when x = 0" are called **initial conditions**; a differential equation together with initial conditions is called an **initial value problem**. A first-order equation needs one condition, a second-order equation needs two (for example y(0) and y′(0)).

**Illustration.** The equation dy/dx = 2x (order 1) has general solution y = x² + C (one constant). Each value of C gives a parabola. If we also know the curve passes through (1, 3), then 3 = 1 + C, so C = 2, and the particular solution is y = x² + 2.

![General solution y = x² + C of dy/dx = 2x drawn for C = −2 to 3; the curve through (1, 3), C = 2, is the particular solution](diagrams/c12-applied-mathematics/ch06-solution-family.svg)

### 6.3.3 Verifying that a given function is a solution

**Method:** differentiate the given function as many times as the order of the equation, substitute into the left side (and right side), and simplify. If the two sides agree for all x, the function is a solution.

**Example 8.** Verify that y = e^(−3x) is a solution of d²y/dx² + dy/dx − 6y = 0.

*Solution.* y = e^(−3x), dy/dx = −3e^(−3x), d²y/dx² = 9e^(−3x).
LHS = 9e^(−3x) + (−3e^(−3x)) − 6e^(−3x) = (9 − 3 − 6)e^(−3x) = 0 = RHS. Verified.

**Example 9.** Verify that y = Ae^(2x) + Be^(3x) is the general solution of y″ − 5y′ + 6y = 0.

*Solution.* y′ = 2Ae^(2x) + 3Be^(3x), y″ = 4Ae^(2x) + 9Be^(3x).
y″ − 5y′ + 6y = (4 − 10 + 6)Ae^(2x) + (9 − 15 + 6)Be^(3x) = 0·Ae^(2x) + 0·Be^(3x) = 0. Verified.
The equation has order 2 and the function has 2 arbitrary constants A, B, so it is the general solution.

**Example 10.** Verify that y = √(1 + x²) satisfies dy/dx = xy/(1 + x²).

*Solution.* dy/dx = (1/(2√(1 + x²))) × 2x = x/√(1 + x²).
RHS = x√(1 + x²)/(1 + x²) = x/√(1 + x²) (because (1 + x²) = √(1 + x²) × √(1 + x²)). LHS = RHS. Verified.

**Example 11.** Show that y = x log x is a solution of x dy/dx − y = x (x > 0).

*Solution.* dy/dx = x × (1/x) + log x × 1 = 1 + log x.
x dy/dx − y = x(1 + log x) − x log x = x. Verified.

**Example 12.** Show that y = Cx + C² is a solution of (dy/dx)² + x dy/dx − y = 0 for every constant C.

*Solution.* dy/dx = C. LHS = C² + xC − (Cx + C²) = 0. Verified for every C. (Here the equation has order 1, degree 2, and the solution has one arbitrary constant.)

**Example 13.** Is y = x² a solution of dy/dx = y/x? Check.

*Solution.* dy/dx = 2x, while y/x = x²/x = x. Since 2x ≠ x (for x ≠ 0), y = x² is **not** a solution. (Checking can give a "no" answer too.)

## 6.4 Formation of differential equations

### 6.4.1 The idea

A family of curves such as y = Ae^(3x) (one curve for each value of A) can be described by a **single** differential equation that does not contain A. We get it by **eliminating the arbitrary constants**.

> **Rule.** If the equation of a family contains **n** arbitrary constants, differentiate it **n** times. From the n + 1 equations (the original and the n derivatives) eliminate all n constants. The result is a differential equation of **order n**.

So one constant gives a first-order equation, two constants give a second-order equation. The constants must be **independent** (for example, y = (A + B)x really has only one constant, A + B).

**Steps**

1. Write the family's equation and count the arbitrary constants (n).
2. Differentiate n times with respect to x.
3. Eliminate the constants using the equations obtained (by substitution, division, or solving for the constants).
4. Simplify; the answer must contain no arbitrary constant.

### 6.4.2 One arbitrary constant

**Example 14 (exponential family).** Form the differential equation of y = Ae^(kx) where k is a fixed number and A is arbitrary. Hence write it for y = Ae^(3x).

*Solution.* Differentiate: dy/dx = kAe^(kx) = k y. So the equation is **dy/dx = ky**. For k = 3: **dy/dx − 3y = 0**.
This is exactly the growth law of Section 6.7: quantities that change at a rate proportional to their size follow y = Ae^(kx).

**Example 15 (lines through the origin).** Form the differential equation of all straight lines through the origin.

*Solution.* Lines through (0, 0): y = mx (m arbitrary). dy/dx = m. Substitute m: y = x dy/dx, i.e. **x dy/dx − y = 0**.

**Example 16 (lines through a fixed point).** Form the differential equation of all lines through (1, 2).

*Solution.* y − 2 = m(x − 1). Differentiate: dy/dx = m. Eliminate m: **y − 2 = (x − 1) dy/dx**.

**Example 17 (circles with centre at the origin).** Form the differential equation of x² + y² = a².

*Solution.* Differentiate: 2x + 2y dy/dx = 0, so **x + y dy/dx = 0**. (The constant a disappeared on the first differentiation.)

**Example 18 (circles through the origin with centre on the x-axis).** Form the differential equation of this family.

*Solution.* Centre (a, 0), radius a: (x − a)² + y² = a², i.e. x² + y² = 2ax … (1).
Differentiate: 2x + 2y dy/dx = 2a, so a = x + y dy/dx … (2).
Put (2) in (1): x² + y² = 2x(x + y dy/dx) = 2x² + 2xy dy/dx.
Hence **2xy dy/dx = y² − x²**.

**Example 19 (parabolas, vertex at origin, axis along x-axis).** Form the differential equation of y² = 4ax.

*Solution.* Differentiate: 2y dy/dx = 4a. Put 4a = 2y dy/dx in y² = 4ax: y² = 2xy dy/dx. Divide by y (y ≠ 0): **2x dy/dx − y = 0**, i.e. 2x dy/dx = y.

**Example 20 (parabolas with axis along y-axis).** Form the differential equation of x² = 4ay.

*Solution.* Differentiate: 2x = 4a dy/dx, so 4a = 2x/(dy/dx). Substitute: x² = 2xy/(dy/dx), so x² dy/dx = 2xy, i.e. **x dy/dx = 2y**.

**Example 21 (rectangular hyperbolas).** Form the differential equation of xy = c.

*Solution.* Differentiate (product rule): y + x dy/dx = 0. Done: **x dy/dx + y = 0**.

### 6.4.3 Two arbitrary constants

**Example 22.** Form the differential equation of y = Ae^x + Be^(−x).

*Solution.* y′ = Ae^x − Be^(−x), y″ = Ae^x + Be^(−x) = y.
So **d²y/dx² − y = 0** (order 2, as expected for two constants).

**Example 23.** Form the differential equation of y = Ae^(2x) + Be^(3x).

*Solution.*
y = Ae^(2x) + Be^(3x) … (1)
y′ = 2Ae^(2x) + 3Be^(3x) … (2)
y″ = 4Ae^(2x) + 9Be^(3x) … (3)
(2) − 2×(1): y′ − 2y = Be^(3x) … (4)
(3) − 2×(2): y″ − 2y′ = 3Be^(3x) … (5)
From (4) and (5): y″ − 2y′ = 3(y′ − 2y), so **y″ − 5y′ + 6y = 0**. (Compare Example 9: this is the same equation, now built from the family.)

**Example 24 (all non-vertical lines).** Form the differential equation of y = mx + c (m, c arbitrary).

*Solution.* y′ = m, y″ = 0. So **d²y/dx² = 0**.

**Example 25.** Form the differential equation of y = ax² + bx.

*Solution.* y′ = 2ax + b, y″ = 2a. So a = y″/2 and b = y′ − 2ax = y′ − xy″.
Substitute: y = (y″/2)x² + (y′ − xy″)x = xy′ − (x²/2)y″.
Multiply by 2 and rearrange: **x² y″ − 2x y′ + 2y = 0**.

**Example 26.** Form the differential equation of y = eˣ(A + Bx).

*Solution.* Write ye^(−x) = A + Bx. Differentiate: (y′ − y)e^(−x) = B. Differentiate again: (y″ − y′)e^(−x) − (y′ − y)e^(−x) = 0, i.e. (y″ − 2y′ + y)e^(−x) = 0. Since e^(−x) ≠ 0: **y″ − 2y′ + y = 0**.

**Example 27 (ellipses with centre at origin and axes along the coordinate axes).** Form the differential equation of x²/a² + y²/b² = 1.

*Solution.* Differentiate: 2x/a² + 2yy′/b² = 0, so yy′/x = −b²/a² … (1), a constant.
Differentiate (1) with respect to x (quotient rule): [x(yy″ + (y′)²) − yy′]/x² = 0.
Hence **xy y″ + x (y′)² − y y′ = 0**.

| Family | Constants | Differential equation |
|---|---|---|
| y = Ae^(kx) | 1 | y′ = ky |
| y = mx | 1 | xy′ = y |
| x² + y² = a² | 1 | x + yy′ = 0 |
| x² + y² = 2ax | 1 | 2xyy′ = y² − x² |
| y² = 4ax | 1 | 2xy′ = y |
| x² = 4ay | 1 | xy′ = 2y |
| y = mx + c | 2 | y″ = 0 |
| y = Ae^x + Be^(−x) | 2 | y″ = y |
| y = Ae^(2x) + Be^(3x) | 2 | y″ − 5y′ + 6y = 0 |
| x²/a² + y²/b² = 1 | 2 | xyy″ + x(y′)² − yy′ = 0 |

## 6.5 Solving by direct integration: dy/dx = f(x)

### 6.5.1 Method

If the right side depends on x **only**, dy/dx = f(x), then y is simply an antiderivative of f:

> dy = f(x) dx  ⟹  **y = ∫ f(x) dx + C**

Only **one** constant C is added (the order is 1). For a second-order equation d²y/dx² = f(x), integrate twice; two constants appear.

### 6.5.2 Worked examples

**Example 28.** Solve dy/dx = 3x² + 4x − 5.

*Solution.* y = ∫(3x² + 4x − 5) dx = **x³ + 2x² − 5x + C**.

**Example 29.** Solve dy/dx = e^(2x) + 1/x (x > 0).

*Solution.* y = ∫e^(2x) dx + ∫(1/x) dx = **e^(2x)/2 + log x + C**.

**Example 30.** Solve dy/dx = x eˣ.

*Solution.* Integration by parts (u = x, dv = eˣ dx): ∫x eˣ dx = x eˣ − ∫eˣ dx = x eˣ − eˣ.
So **y = (x − 1)eˣ + C**.

**Example 31.** Solve (x² − 4) dy/dx = 1, x > 2.

*Solution.* dy/dx = 1/(x² − 4). Using ∫dx/(x² − a²) = (1/2a) log|(x − a)/(x + a)| with a = 2:
**y = (1/4) log|(x − 2)/(x + 2)| + C**.

**Example 32 (initial condition).** Solve dy/dx = 6x² − 2x, given y = 5 when x = 1.

*Solution.* y = 2x³ − x² + C. Put x = 1, y = 5: 5 = 2 − 1 + C, so C = 4. Particular solution: **y = 2x³ − x² + 4**.

**Example 33 (second order, integrate twice).** Solve d²y/dx² = 6x, given y(0) = 1 and y′(0) = 2.

*Solution.* Integrate once: dy/dx = 3x² + C₁. With y′(0) = 2: C₁ = 2.
Integrate again: y = x³ + 2x + C₂. With y(0) = 1: C₂ = 1.
Particular solution: **y = x³ + 2x + 1**. (Two conditions were needed because there were two constants.)

## 6.6 Solving by variable separation

### 6.6.1 Variables separable form

A first-order equation is **variables separable** if it can be written as

> dy/dx = f(x) · g(y)   (a function of x times a function of y)

Then all the y-terms can be moved to the side of dy and all the x-terms to the side of dx:

> dy/g(y) = f(x) dx  ⟹  **∫ dy/g(y) = ∫ f(x) dx + C**

Two special cases:

- **dy/dx = f(x)** (g(y) = 1): direct integration, Section 6.5.
- **dy/dx = g(y)** (f(x) = 1): ∫dy/g(y) = x + C.

**Steps**

1. Write the equation as dy/dx = f(x) g(y) (factorise if needed; use e^(x+y) = eˣ·e^y).
2. Separate: put dy with the y-terms and dx with the x-terms.
3. Integrate both sides; add **one** constant C (on one side only).
4. Simplify. With logarithms it is convenient to write the constant as log C (or log |C|), then remove logs.
5. If an initial condition is given, substitute it to find C and write the particular solution.

(While dividing by g(y) we assume g(y) ≠ 0; values with g(y) = 0, such as y = 0 in dy/dx = xy, give constant solutions which are usually already included when the constant is allowed to be 0.)

### 6.6.2 Equations of the form dy/dx = g(y)

**Example 34.** Solve dy/dx = 2y + 3.

*Solution.* dy/(2y + 3) = dx. Integrate: (1/2) log|2y + 3| = x + C₁, so log|2y + 3| = 2x + 2C₁.
Then |2y + 3| = e^(2C₁) e^(2x). Writing A = ±e^(2C₁): 2y + 3 = Ae^(2x), i.e. **y = (Ae^(2x) − 3)/2**.

**Example 35.** Solve dy/dx = y².

*Solution.* dy/y² = dx ⟹ ∫y^(−2) dy = ∫dx ⟹ −1/y = x + C ⟹ **y = −1/(x + C)**.

**Example 36.** Solve dy/dx = √y (y > 0).

*Solution.* y^(−1/2) dy = dx ⟹ 2√y = x + C. So **√y = (x + C)/2**, i.e. y = (x + C)²/4 (with x + C ≥ 0).

### 6.6.3 Equations of the form dy/dx = f(x)·g(y)

**Example 37.** Solve dy/dx = xy.

*Solution.* dy/y = x dx ⟹ log|y| = x²/2 + C₁ ⟹ |y| = e^(C₁) e^(x²/2). General solution: **y = Ae^(x²/2)** (A arbitrary).

**Example 38.** Solve dy/dx = e^(x − y).

*Solution.* e^(x − y) = eˣ · e^(−y). So dy/dx = eˣ/e^y ⟹ e^y dy = eˣ dx ⟹ **e^y = eˣ + C**.

**Example 39.** Solve dy/dx = e^(x + y).

*Solution.* dy/dx = eˣ e^y ⟹ e^(−y) dy = eˣ dx ⟹ −e^(−y) = eˣ + C₁ ⟹ **eˣ + e^(−y) = C** (C = −C₁).

**Example 40.** Solve (1 + x²) dy/dx = 2xy.

*Solution.* dy/y = 2x dx/(1 + x²). Integrate: log|y| = log(1 + x²) + log|C| (the integral of 2x/(1 + x²) is log(1 + x²) since the numerator is the derivative of the denominator).
So log|y| = log|C(1 + x²)|, giving **y = C(1 + x²)**.

**Example 41.** Solve x dy/dx = y log y (x > 0, y > 1).

*Solution.* dy/(y log y) = dx/x. For the left side put u = log y, du = dy/y: ∫du/u = log|u| = log(log y).
So log(log y) = log x + log C ⟹ log y = Cx ⟹ **y = e^(Cx)**.

**Example 42.** Solve x√(1 − y²) dx + y√(1 − x²) dy = 0 (|x| < 1, |y| < 1).

*Solution.* Divide by √(1 − x²)√(1 − y²):
x dx/√(1 − x²) + y dy/√(1 − y²) = 0.
Since ∫x dx/√(1 − x²) = −√(1 − x²) (substitute t = 1 − x²), integration gives −√(1 − x²) − √(1 − y²) = −C, i.e.
**√(1 − x²) + √(1 − y²) = C**.

**Example 43.** Solve (1 + x) dy − (1 + y) dx = 0 (x > −1, y > −1).

*Solution.* dy/(1 + y) = dx/(1 + x) ⟹ log(1 + y) = log(1 + x) + log C ⟹ **1 + y = C(1 + x)**. (A family of lines through (−1, −1).)

### 6.6.4 Particular solutions (initial value problems)

**Example 44.** Solve dy/dx = 2x e^(−y), given y = 0 when x = 0.

*Solution.* e^y dy = 2x dx ⟹ e^y = x² + C. At x = 0, y = 0: e⁰ = 0 + C, so C = 1.
e^y = x² + 1 ⟹ **y = log(x² + 1)**.

**Example 45.** Solve x dy/dx = 2y, y(1) = 3.

*Solution.* dy/y = 2 dx/x ⟹ log|y| = 2 log|x| + log|C| ⟹ y = Cx². With y(1) = 3: C = 3. **y = 3x²**.

**Example 46.** Solve 3y² dy/dx = 2x + 1, y(0) = 2.

*Solution.* 3y² dy = (2x + 1) dx ⟹ y³ = x² + x + C. At x = 0, y = 2: 8 = C. **y³ = x² + x + 8**.

**Example 47 (curve from its slope).** Find the curve through (1, 2) whose slope at any point (x, y) is x²/y².

*Solution.* dy/dx = x²/y² ⟹ y² dy = x² dx ⟹ y³/3 = x³/3 + C₁ ⟹ y³ = x³ + C.
Through (1, 2): 8 = 1 + C, C = 7. The curve: **y³ = x³ + 7**.

## 6.7 Growth and decay models

### 6.7.1 The law of natural growth and decay

Many quantities change at a rate **proportional to the amount present**:

> **dP/dt = kP**,  P(0) = P₀

- k > 0: **exponential growth** (population, bacteria, money with continuous interest).
- k < 0 (often written dN/dt = −kN with k > 0): **exponential decay** (radioactive substance, depreciation, drug in the blood, sales after advertising stops).

The constant k is the **relative (or continuous) rate of growth**: k = (dP/dt)/P. A 3% continuous growth rate means k = 0.03.

**Solving the model (variable separation).**
dP/P = k dt ⟹ log P = kt + C₁ (P > 0) ⟹ P = e^(C₁) e^(kt).
At t = 0, P = P₀, so e^(C₁) = P₀. Therefore

> **P(t) = P₀ e^(kt)**   (growth)    **N(t) = N₀ e^(−kt)**   (decay)

![Exponential growth P = P₀e^(kt) doubling every 2 time units, and exponential decay N = N₀e^(−kt) halving every 2 time units, drawn for P₀ = 1 and N₀ = 8](diagrams/c12-applied-mathematics/ch06-growth-decay.svg)

### 6.7.2 Doubling time and half-life

**Doubling time** T_d: time for P to become 2P₀. From 2P₀ = P₀e^(kT_d): e^(kT_d) = 2, so

> **T_d = (log 2)/k ≈ 0.6931/k**

**Half-life** T_½: time for a decaying quantity to fall to half. From N₀/2 = N₀e^(−kT_½):

> **T_½ = (log 2)/k ≈ 0.6931/k**

Both do **not** depend on the starting amount: a population with doubling time 50 years doubles every 50 years, whether it starts at 1 lakh or 10 lakh. Also, in every interval of length T_d the amount doubles again, so after n doubling times P = 2ⁿ P₀.

**Useful trick.** If P grows from P₀ to P₁ in time t₁, then e^(kt₁) = P₁/P₀, so

> P(t) = P₀ (P₁/P₀)^(t/t₁)

This avoids decimals when the ratio is nice (see Examples 50 and 56).

Values used (natural logs): log 2 = 0.6931, log 3 = 1.0986, log 10 = 2.3026, log 1.5 = 0.4055, log 1.25 = 0.2231.

### 6.7.3 Population and bacteria problems

**Example 48 (population doubles in 50 years — when will it triple?).** The population of a town grows at a rate proportional to the population present. If it doubles in 50 years, in how many years will it triple?

*Solution.* dP/dt = kP ⟹ P = P₀e^(kt).
Doubling: 2P₀ = P₀e^(50k) ⟹ k = (log 2)/50.
Tripling at time t: 3P₀ = P₀e^(kt) ⟹ kt = log 3 ⟹ t = log 3/k = 50 log 3/log 2 = 50 × 1.0986/0.6931.
**t ≈ 79.25 years.** (It triples about 29 years after it doubles.)

**Example 49 (bacteria).** A bacteria culture grows at a rate proportional to the number present. It grows from 500 to 1500 in 3 hours. Find (a) k, (b) the number after 5 hours, (c) when there will be 10,000 bacteria.

*Solution.* N = 500e^(kt). At t = 3: 1500 = 500e^(3k) ⟹ e^(3k) = 3.
(a) k = (log 3)/3 = 1.0986/3 ≈ **0.3662 per hour**.
(b) N(5) = 500 × e^(5k) = 500 × 3^(5/3) ≈ 500 × 6.2403 ≈ **3120 bacteria**.
(c) 10000 = 500e^(kt) ⟹ e^(kt) = 20 ⟹ t = log 20/k = 3 log 20/log 3 = 3 × 2.9957/1.0986 ≈ **8.18 hours**.

**Example 50 (prediction from census).** The population of a city was 20,000 in 2010 and 25,000 in 2020. Assuming the natural growth law, estimate the population in 2030 and the year when it will reach 40,000.

*Solution.* Let t = years after 2010. P = 20000 e^(kt); e^(10k) = 25000/20000 = 1.25.
In 2030 (t = 20): P = 20000 × (e^(10k))² = 20000 × 1.25² = **31,250**.
For P = 40000: e^(kt) = 2 ⟹ t = log 2/k = 10 log 2/log 1.25 = 10 × 0.6931/0.2231 ≈ 31.06 years, i.e. **during 2041**.

### 6.7.4 Radioactive decay

A radioactive substance decays at a rate proportional to the amount present: dN/dt = −kN, so N = N₀e^(−kt) and T_½ = log 2/k.

**Example 51.** Radium has a half-life of about 1600 years. What percentage of a given amount remains after 100 years?

*Solution.* k = log 2/1600 ≈ 0.000433 per year. N(100)/N₀ = e^(−100k) = e^(−(100/1600) log 2) = 2^(−1/16) ≈ 0.9576.
**About 95.76% remains** (only about 4.24% has decayed).

**Example 52.** 200 g of a radioactive substance has a half-life of 5 years. How much remains after 12 years?

*Solution.* N = 200 × (1/2)^(t/5) (each 5 years halves it). N(12) = 200 × 2^(−12/5) = 200 × 2^(−2.4) ≈ **37.89 g**.
(Check with k: k = log 2/5 = 0.1386; 200e^(−0.1386×12) gives the same 37.89 g.)

**Example 53 (half-life from data).** 10% of a radioactive substance disappears in 100 years. Find its half-life.

*Solution.* After 100 years, 90% remains: 0.9 = e^(−100k) ⟹ k = log(10/9)/100 = 0.10536/100 ≈ 0.0010536.
T_½ = log 2/k = 100 log 2/log(10/9) = 69.315/0.10536 ≈ **657.9 years**.

### 6.7.5 Newton's law of cooling

**Newton's law of cooling:** a body cools at a rate proportional to the **difference** between its temperature T and the constant surrounding temperature Tₛ:

> dT/dt = −k(T − Tₛ),  k > 0

This is separable: dT/(T − Tₛ) = −k dt ⟹ log(T − Tₛ) = −kt + C ⟹ **T − Tₛ = (T₀ − Tₛ)e^(−kt)**, where T₀ is the starting temperature. The **difference** T − Tₛ decays exponentially, and T approaches Tₛ but never goes below it.

**Example 54.** A cup of tea at 90°C is left in a room at 25°C. After 5 minutes it is at 70°C. When will it be at 50°C?

*Solution.* T − 25 = 65e^(−kt). At t = 5: 45 = 65e^(−5k) ⟹ k = (1/5) log(65/45) ≈ 0.07354 per minute.
For T = 50: 25 = 65e^(−kt) ⟹ t = log(65/25)/k = 5 log 2.6/log(13/9) = 5 × 0.9555/0.3677 ≈ **13.0 minutes**.
(After 10 minutes it would be 25 + 65 × (45/65)² ≈ 56.2°C.)

## 6.8 Differential equation models in commerce and economics

### 6.8.1 Continuous compounding of interest

If money is compounded **continuously** at r% per annum, the amount A grows at a rate equal to r/100 of itself at every instant:

> dA/dt = (r/100) A,  A(0) = P  ⟹  **A = P e^(rt/100)**

Facts that follow:

- **Doubling time:** t = 100 log 2/r ≈ 69.3/r years ("rule of 69").
- **Rate needed** to multiply money by m in t years: r = 100 log m/t.
- **Effective annual rate** of r% continuous: e^(r/100) − 1. For 8%: e^0.08 − 1 ≈ 8.33% per year.
- Continuous compounding always gives slightly more than annual compounding at the same nominal rate, because e^(r/100) > 1 + r/100.

**Example 55.** ₹10,000 is deposited at 8% per annum compounded continuously. Find (a) the amount after 5 years, (b) the time taken to double, (c) the continuous rate that would double money in 10 years. (Take e^0.4 = 1.4918.)

*Solution.* dA/dt = 0.08A ⟹ A = 10000e^(0.08t).
(a) A(5) = 10000e^(0.4) = 10000 × 1.4918 ≈ **₹14,918**.
(b) 2 = e^(0.08t) ⟹ t = log 2/0.08 = 0.6931/0.08 ≈ **8.66 years**.
(c) 2 = e^(10r/100) ⟹ r = 10 log 2 = **6.93% per annum**.

### 6.8.2 Depreciation

When an asset loses value at a rate proportional to its current value:

> dV/dt = −kV  ⟹  **V = V₀ e^(−kt)**

**Example 56.** A machine bought for ₹8,00,000 depreciates at a rate proportional to its value. After 3 years its value is ₹5,00,000. Find (a) its value after 6 years, (b) when it will be worth ₹2,00,000.

*Solution.* V = 800000e^(−kt); e^(−3k) = 500000/800000 = 5/8.
(a) V(6) = 800000 × (e^(−3k))² = 800000 × 25/64 = **₹3,12,500**.
(b) 200000 = 800000e^(−kt) ⟹ e^(kt) = 4. Since k = (1/3) log(8/5) ≈ 0.1567, t = 3 log 4/log 1.6 = 3 × 1.3863/0.4700 ≈ **8.85 years**.

### 6.8.3 Sales decay after advertising stops

**Example 57.** When a company stops advertising, its monthly sales S fall at a rate proportional to S. Sales were 50,000 units per month when the campaign stopped and 40,000 units three months later. Find (a) the sales after 6 months, (b) when sales fall to 25,000.

*Solution.* S = 50000e^(−kt), e^(−3k) = 40000/50000 = 0.8.
(a) S(6) = 50000 × 0.8² = **32,000 units**.
(b) 25000 = 50000e^(−kt) ⟹ t = log 2/k, with k = log 1.25/3 ≈ 0.0744. t = 3 log 2/log 1.25 ≈ **9.32 months**.

### 6.8.4 Marginal cost, marginal revenue and marginal profit

If C(x) is the total cost and R(x) the total revenue of x units, then

- **Marginal cost** MC = dC/dx, **marginal revenue** MR = dR/dx, **marginal profit** = dP/dx where P = R − C.

Giving the marginal function is the same as giving a differential equation dC/dx = f(x). It is solved by direct integration; the constant is fixed by an extra fact:

- For **cost**, the constant is the **fixed cost** C(0) (cost when nothing is produced).
- For **revenue**, R(0) = 0 (no sales, no revenue). Then the **demand (price) function** is p = R/x.
- For **profit**, P(0) = −(fixed cost).

**Example 58.** The marginal cost of producing x units is MC = 2 + 0.06x (₹) and the fixed cost is ₹500. Find the total cost function and the cost of producing 100 units.

*Solution.* dC/dx = 2 + 0.06x ⟹ C = 2x + 0.03x² + K. C(0) = 500 ⟹ K = 500.
**C(x) = 0.03x² + 2x + 500.** C(100) = 300 + 200 + 500 = **₹1,000**.

**Example 59.** The marginal revenue of a firm is MR = 20 − 4x. Find the total revenue function and the demand function.

*Solution.* R = ∫(20 − 4x) dx = 20x − 2x² + K. R(0) = 0 ⟹ K = 0. **R = 20x − 2x²**.
Since R = px: **p = R/x = 20 − 2x** (demand function).

**Example 60.** A firm's marginal profit is dP/dx = 50 − 0.2x and the fixed cost is ₹1,000 (so P(0) = −1000). Find the profit function, the output for maximum profit, the maximum profit and the break-even outputs.

*Solution.* P = 50x − 0.1x² + K; P(0) = −1000 ⟹ K = −1000. **P(x) = 50x − 0.1x² − 1000.**
Maximum: dP/dx = 0 ⟹ x = 250 (and d²P/dx² = −0.2 < 0). P(250) = 12500 − 6250 − 1000 = **₹5,250**.
Break-even (P = 0): 0.1x² − 50x + 1000 = 0 ⟹ x² − 500x + 10000 = 0 ⟹ x = [500 ± √(250000 − 40000)]/2 = (500 ± 458.26)/2 ⟹ **x ≈ 20.87 or x ≈ 479.13** units. The firm makes a profit for outputs between these two.

### 6.8.5 How to set up a model (summary of the modelling process)

1. **Identify variables**: what changes (P, A, V, T, C) and with respect to what (t, x).
2. **Translate the sentence into a rate equation**: "proportional to the amount" → dP/dt = kP; "proportional to the difference from room temperature" → dT/dt = −k(T − Tₛ); "marginal cost is f(x)" → dC/dx = f(x).
3. **Solve** by separation or direct integration.
4. **Use the given data** to find the constant of integration and the constant k.
5. **Answer the question** and interpret it in context (units, rounding, reasonableness).

## Summary

- A **differential equation** relates an unknown function with its derivatives; if only one independent variable is involved it is an **ordinary** differential equation.
- **Order** = order of the highest derivative (always defined). **Degree** = power of the highest derivative after making the equation a polynomial in derivatives; it is **not defined** if a derivative is inside eˣ, log, sin etc.
- A **general solution** has as many arbitrary constants as the order; a **particular solution** has none, found from initial conditions.
- To **verify** a solution: differentiate, substitute, simplify to an identity.
- To **form** a differential equation from a family with n constants: differentiate n times and eliminate the constants; the result has order n.
- **Direct integration**: dy/dx = f(x) ⟹ y = ∫f(x) dx + C.
- **Variable separation**: dy/dx = f(x)g(y) ⟹ ∫dy/g(y) = ∫f(x) dx + C. Add one constant only.
- **Growth/decay law** dP/dt = kP gives P = P₀e^(kt); doubling time and half-life = log 2/k.
- **Continuous compounding** A = Pe^(rt/100); **depreciation** V = V₀e^(−kt); **cooling** T − Tₛ = (T₀ − Tₛ)e^(−kt).
- **Marginal** functions are derivatives: integrate MC to get cost (constant = fixed cost), integrate MR to get revenue (R(0) = 0), then demand p = R/x.

## Key formulas

| Topic | Formula / rule |
|---|---|
| Order | order of highest derivative |
| Degree | power of highest derivative, equation polynomial in derivatives |
| Constants in general solution | number = order |
| Formation | n constants → differentiate n times → eliminate → order n |
| Direct integration | dy/dx = f(x) ⟹ y = ∫f(x) dx + C |
| dy/dx = g(y) | ∫dy/g(y) = x + C |
| Variable separation | dy/dx = f(x)g(y) ⟹ ∫dy/g(y) = ∫f(x) dx + C |
| Growth law | dP/dt = kP ⟹ P = P₀e^(kt) |
| Decay law | dN/dt = −kN ⟹ N = N₀e^(−kt) |
| Doubling time / half-life | T = log 2 / k ≈ 0.6931/k |
| Two-point form | P(t) = P₀(P₁/P₀)^(t/t₁) |
| Continuous compounding | A = Pe^(rt/100); doubling time = 100 log 2/r |
| Effective annual rate | e^(r/100) − 1 |
| Depreciation | V = V₀e^(−kt) |
| Newton's law of cooling | dT/dt = −k(T − Tₛ) ⟹ T = Tₛ + (T₀ − Tₛ)e^(−kt) |
| Cost from MC | C(x) = ∫MC dx, C(0) = fixed cost |
| Revenue from MR | R(x) = ∫MR dx, R(0) = 0; demand p = R/x |
| Useful logs | log 2 = 0.6931, log 3 = 1.0986, log 10 = 2.3026 |

## Common mistakes

- **Taking the biggest power anywhere as the degree.** The degree is the power of the **highest-order derivative** only: (y″)² + (y′)⁵ = 0 has degree 2, not 5.
- **Giving a degree when it is not defined.** For y″ + e^(y′) = 0 write "degree not defined"; do not write 1.
- **Forgetting to rationalise first.** (y″)^(1/3) = y′ has degree 1 (after cubing), not 1/3.
- **Thinking e^y or log x makes the degree undefined.** Only derivatives inside such functions matter.
- **Wrong number of constants.** A first-order equation's general solution has one constant; a second-order equation's has two. Do not add a constant on both sides after separating (two constants combine into one).
- **Leaving a constant in the formed equation.** The final differential equation must contain no arbitrary constant.
- **Separating wrongly.** dy/dx = x + y is **not** separable; e^(x + y) = eˣe^y **is**. Check that the right side really is a product f(x)g(y).
- **Dropping the absolute value or the constant when removing logs.** From log|y| = x² + C write y = Ae^(x²), not y = e^(x²) + C.
- **Using log₁₀ instead of logₑ.** In P = P₀e^(kt), k = log(P₁/P₀)/t uses the natural log (log 2 = 0.6931, not 0.3010).
- **Mixing up time units.** If k is per year, t must be in years; for half-life or doubling time state the unit.
- **Applying the cooling law to T instead of T − Tₛ.** It is the difference from the surroundings that decays exponentially.
- **Forgetting the fixed cost.** Integrating MC gives C(x) only up to a constant; the constant is the fixed cost, not zero. For revenue the constant is zero.

## Exercise solutions

**Exercise 1.** Find the order and degree: (i) (d²y/dx²)² + (dy/dx)³ = x, (ii) d³y/dx³ + e^(dy/dx) = 0, (iii) dy/dx − 4x = 0, (iv) (y‴)² + (y″)³ + (y′)⁴ + y⁵ = 0.

*Solution.*
(i) Highest derivative y″ with power 2 → **order 2, degree 2**.
(ii) Highest derivative y‴; but e^(y′) is not a polynomial in y′ → **order 3, degree not defined**.
(iii) **Order 1, degree 1**.
(iv) Highest derivative y‴ with power 2 → **order 3, degree 2**.

**Exercise 2.** Find the order and degree of (d²y/dx²)^(2/3) = 1 + 3 dy/dx.

*Solution.* Cube both sides: (d²y/dx²)² = (1 + 3 dy/dx)³. Now polynomial in derivatives; highest derivative y″ with power 2. **Order 2, degree 2.**

**Exercise 3.** Find the order and degree of dy/dx + 1/(dy/dx) = 4x.

*Solution.* Multiply by dy/dx: (dy/dx)² + 1 = 4x dy/dx. Highest derivative y′, power 2. **Order 1, degree 2.**

**Exercise 4.** Verify that y = Ae^(2x) + Be^(−x) is a solution of d²y/dx² − dy/dx − 2y = 0.

*Solution.* y′ = 2Ae^(2x) − Be^(−x), y″ = 4Ae^(2x) + Be^(−x).
y″ − y′ − 2y = (4 − 2 − 2)Ae^(2x) + (1 + 1 − 2)Be^(−x) = 0. **Verified.** (Two constants, order 2 → it is the general solution.)

**Exercise 5.** Verify that y = log(x² + 1) is the particular solution of dy/dx = 2x e^(−y) with y(0) = 0.

*Solution.* dy/dx = 2x/(x² + 1). RHS: 2x e^(−log(x² + 1)) = 2x/(x² + 1). Equal. At x = 0: y = log 1 = 0. **Verified.**

**Exercise 6.** Form the differential equation of the family y = Ae^(5x).

*Solution.* dy/dx = 5Ae^(5x) = 5y. **dy/dx − 5y = 0.**

**Exercise 7.** Form the differential equation of y = Ax² (A arbitrary).

*Solution.* dy/dx = 2Ax. From the family, A = y/x². So dy/dx = 2xy/x² = 2y/x, i.e. **x dy/dx = 2y**.

**Exercise 8.** Form the differential equation of y = ae^(3x) + be^(−2x).

*Solution.* y′ = 3ae^(3x) − 2be^(−2x), y″ = 9ae^(3x) + 4be^(−2x).
y′ + 2y = 5ae^(3x) and y″ + 2y′ = 15ae^(3x) = 3(y′ + 2y).
So y″ + 2y′ − 3y′ − 6y = 0: **y″ − y′ − 6y = 0**.

**Exercise 9.** Form the differential equation of circles of radius 3 with centres on the y-axis.

*Solution.* Family: x² + (y − b)² = 9 (b arbitrary, one constant).
Differentiate: 2x + 2(y − b)y′ = 0 ⟹ y − b = −x/y′.
Substitute: x² + x²/(y′)² = 9 ⟹ x²(y′)² + x² = 9(y′)².
**(x² − 9)(dy/dx)² + x² = 0** (order 1, degree 2).

**Exercise 10.** Form the differential equation of the parabolas (y − b)² = 4(x − a), a and b arbitrary.

*Solution.* Differentiate: 2(y − b)y′ = 4 ⟹ (y − b)y′ = 2 ⟹ y − b = 2/y′.
Differentiate again: y′ = −2y″/(y′)² ⟹ (y′)³ = −2y″.
**2 d²y/dx² + (dy/dx)³ = 0** (order 2, degree 1).

**Exercise 11.** Solve dy/dx = x² + eˣ − 1/x (x > 0).

*Solution.* Direct integration: **y = x³/3 + eˣ − log x + C**.

**Exercise 12.** Solve dy/dx = 4 − y (y < 4).

*Solution.* dy/(4 − y) = dx ⟹ −log(4 − y) = x + C₁ ⟹ 4 − y = e^(−C₁)e^(−x).
**y = 4 − Ae^(−x)** (A > 0). As x → ∞, y → 4.

**Exercise 13.** Solve dy/dx = e^(2x − 3y).

*Solution.* dy/dx = e^(2x)e^(−3y) ⟹ e^(3y) dy = e^(2x) dx ⟹ e^(3y)/3 = e^(2x)/2 + C₁.
Multiply by 6: **2e^(3y) = 3e^(2x) + C**.

**Exercise 14.** Solve (1 + x²) dy = 2x(1 + y) dx, given y(0) = 1.

*Solution.* dy/(1 + y) = 2x dx/(1 + x²) ⟹ log|1 + y| = log(1 + x²) + log|C| ⟹ 1 + y = C(1 + x²).
At x = 0, y = 1: 2 = C. **y = 2(1 + x²) − 1 = 2x² + 1.**
Check: dy/dx = 4x and 2x(1 + y)/(1 + x²) = 2x(2x² + 2)/(1 + x²) = 4x. ✓

**Exercise 15.** Solve y dy/dx = x eˣ, given y(0) = 2.

*Solution.* y dy = x eˣ dx ⟹ y²/2 = (x − 1)eˣ + C (by parts). At x = 0, y = 2: 2 = −1 + C ⟹ C = 3.
**y² = 2(x − 1)eˣ + 6.**

**Exercise 16.** Solve dy/dx = 2y/(x + 1), y(0) = 5.

*Solution.* dy/y = 2 dx/(x + 1) ⟹ log|y| = 2 log|x + 1| + log|C| ⟹ y = C(x + 1)². y(0) = 5 ⟹ C = 5. **y = 5(x + 1)².**

**Exercise 17.** Find the equation of the curve through (3, 4) whose slope at any point (x, y) is x/y.

*Solution.* dy/dx = x/y ⟹ y dy = x dx ⟹ y²/2 = x²/2 + C₁ ⟹ y² − x² = C. Through (3, 4): 16 − 9 = 7.
**y² − x² = 7** (a rectangular hyperbola).

**Exercise 18.** The population of a town was 20,000 in 2010 and 25,000 in 2020. If the rate of growth is proportional to the population, show that the population in 2030 will be 31,250 and find the doubling time.

*Solution.* P = 20000e^(kt), t in years from 2010. e^(10k) = 1.25 ⟹ k = log 1.25/10 = 0.02231 per year.
P(20) = 20000(1.25)² = 31,250. ✓
Doubling time = log 2/k = 10 log 2/log 1.25 = 6.931/0.2231 ≈ **31.06 years**.

**Exercise 19.** At what rate per cent per annum, compounded continuously, will ₹5,000 grow to ₹8,000 in 6 years?

*Solution.* dA/dt = (r/100)A ⟹ A = 5000e^(rt/100). 8000 = 5000e^(6r/100) ⟹ e^(0.06r) = 1.6 ⟹ 0.06r = log 1.6 = 0.4700.
r = 0.4700/0.06 ≈ **7.83% per annum**.

**Exercise 20.** 10% of a radioactive element decays in 100 years. Find (a) the decay constant, (b) the half-life.

*Solution.* N = N₀e^(−kt); 0.9N₀ = N₀e^(−100k).
(a) k = log(10/9)/100 = 0.10536/100 ≈ **0.001054 per year**.
(b) T_½ = log 2/k = 100 log 2/log(10/9) = 69.315/0.10536 ≈ **657.9 years**.

**Exercise 21.** A car worth ₹6,00,000 depreciates at a rate proportional to its value and is worth ₹4,80,000 after one year. Find its value after 3 years and the time in which its value halves.

*Solution.* V = 600000e^(−kt); e^(−k) = 480000/600000 = 0.8, so k = log 1.25 ≈ 0.2231 per year.
V(3) = 600000 × 0.8³ = 600000 × 0.512 = **₹3,07,200**.
Halving time = log 2/k = 0.6931/0.2231 ≈ **3.11 years**.

**Exercise 22.** The marginal cost of producing x units is MC = 0.03x² − 1.2x + 25 and the fixed cost is ₹1,000. Find the total cost function, and the total and average cost of 50 units.

*Solution.* C = 0.01x³ − 0.6x² + 25x + K; C(0) = 1000 ⟹ K = 1000.
**C(x) = 0.01x³ − 0.6x² + 25x + 1000.**
C(50) = 0.01(125000) − 0.6(2500) + 1250 + 1000 = 1250 − 1500 + 1250 + 1000 = **₹2,000**. Average cost = 2000/50 = **₹40 per unit**.

**Exercise 23.** The marginal revenue of a product is MR = 16 − x². Find the total revenue and demand functions.

*Solution.* R = 16x − x³/3 + K; R(0) = 0 ⟹ K = 0. **R(x) = 16x − x³/3.** Demand: **p = R/x = 16 − x²/3**.

**Exercise 24.** A body at 80°C is placed in a room at 20°C. After 10 minutes it is at 60°C. Using Newton's law of cooling, find its temperature after 20 minutes and the time when it reaches 30°C.

*Solution.* dT/dt = −k(T − 20) ⟹ T − 20 = 60e^(−kt). At t = 10: 40 = 60e^(−10k) ⟹ e^(−10k) = 2/3, k = log 1.5/10 ≈ 0.04055 per minute.
At t = 20: T − 20 = 60 × (2/3)² = 26.67 ⟹ **T ≈ 46.67°C**.
For T = 30: 10 = 60e^(−kt) ⟹ e^(kt) = 6 ⟹ t = 10 log 6/log 1.5 = 10 × 1.7918/0.4055 ≈ **44.2 minutes**.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** The population of a country grows at a rate proportional to its size and doubles in 50 years. Form the differential equation, solve it, and find in how many years the population will triple.

::: solve
Step: Let P be population at time t; growth proportional to size gives dP/dt = kP.
Step: Separate and integrate: dP/P = k dt, so log P = kt + C and P = P₀e^(kt).
Step: Doubling in 50 years: 2 = e^(50k), so k = log 2/50 ≈ 0.01386 per year.
Step: Tripling: 3 = e^(kt), so t = 50 log 3/log 2 = 50 × 1.0986/0.6931 ≈ 79.25 years.
Answer: Let P(t) be the population after t years. Since the rate of growth is proportional to the population, dP/dt = kP, k > 0. Separating the variables, dP/P = k dt; integrating, log P = kt + C, so P = P₀e^(kt), where P₀ is the initial population. As the population doubles in 50 years, 2P₀ = P₀e^(50k), giving k = (log 2)/50 ≈ 0.01386. For tripling, 3P₀ = P₀e^(kt), so t = (log 3)/k = 50 log 3/log 2 = 50 × 1.0986/0.6931 ≈ 79.25. Hence the population will triple in about 79 years.
:::

**Q2.** Rekha deposits ₹20,000 in a bank that compounds interest continuously at 6% per annum. Model the balance by a differential equation, find the amount after 10 years, and explain why it exceeds the amount under annual compounding.

::: solve
Step: Continuous compounding: dA/dt = 0.06A, with A(0) = 20000.
Step: Separating gives A = 20000e^(0.06t).
Step: After 10 years: A = 20000e^(0.6) ≈ ₹36,442.38.
Step: Annual compounding gives 20000(1.06)¹⁰ ≈ ₹35,816.95; continuous earns about ₹625 more because e^0.06 > 1.06.
Answer: With continuous compounding the balance grows at every instant at 6% of itself, so dA/dt = 0.06A with A(0) = 20000. Separating, dA/A = 0.06 dt; integrating, log A = 0.06t + C, so A = 20000e^(0.06t). After 10 years A = 20000e^(0.6) ≈ ₹36,442.38. Under annual compounding the amount would be 20000(1.06)¹⁰ ≈ ₹35,816.95. Continuous compounding gives about ₹625 more, because interest earned is added immediately and itself earns interest; mathematically e^(0.06) ≈ 1.0618 exceeds 1.06, so the effective yearly rate is about 6.18%.
:::

### Long answer question (5 marks)

**Q3.** In a laboratory culture, bacteria grow at a rate proportional to the number present. There are 1,000 bacteria at the start and 1,500 after 2 hours. (a) Form and solve the differential equation. (b) Find the number of bacteria after 6 hours. (c) Find when the count will reach 10,000. (d) State one reason why the model cannot hold for ever.

::: solve
Step: Let N(t) be the number after t hours: dN/dt = kN, N(0) = 1000.
Step: Separate and integrate: log N = kt + C, so N = 1000e^(kt).
Step: Use N(2) = 1500: e^(2k) = 1.5, k = (log 1.5)/2 ≈ 0.2027 per hour.
Step: N(6) = 1000(e^(2k))³ = 1000 × 1.5³ = 3375 bacteria.
Step: N = 10000: e^(kt) = 10, so t = 2 log 10/log 1.5 ≈ 11.36 hours.
Step: Unlimited growth is unrealistic: food, space and waste limit the culture eventually.
Answer: Let N(t) be the number of bacteria after t hours. Since the rate of growth is proportional to the number present, dN/dt = kN, where k > 0 is the growth constant, with the initial condition N(0) = 1000. Separating the variables gives dN/N = k dt.
Answer: Integrating, log N = kt + C, so N = Ae^(kt); the initial condition gives A = 1000, hence N = 1000e^(kt). Using N(2) = 1500, e^(2k) = 1.5 and k = (log 1.5)/2 = 0.4055/2 ≈ 0.2027 per hour. After 6 hours, N(6) = 1000e^(6k) = 1000(e^(2k))³ = 1000 × 1.5³ = 3375 bacteria. For the count to reach 10,000 we need 1000e^(kt) = 10000, i.e. e^(kt) = 10, so t = log 10/k = 2 log 10/log 1.5 = 2 × 2.3026/0.4055 ≈ 11.36 hours.
Answer: Thus the culture grows by a factor of 1.5 every 2 hours, reaching 3375 bacteria after 6 hours and 10,000 bacteria after about 11 hours 21 minutes. The model predicts growth without any limit, which cannot continue for ever: in a real culture the supply of nutrients and space is limited and waste products accumulate, so the growth rate eventually slows down. The exponential model is therefore reliable only over a limited period of time.
:::

## Practice questions

1. (1 mark) Write the order and degree of d⁴y/dx⁴ + (d²y/dx²)³ + y = 0.
2. (1 mark) How many arbitrary constants are there in (a) the general solution and (b) a particular solution of a third-order differential equation?
3. (1 mark) Write the general solution of dy/dx = e^(x + y).
4. (2 marks) Form the differential equation of the family of curves y = Ae^(2x) + Be^(−2x).
5. (2 marks) Solve dy/dx = (1 + x²)(1 + y), y > −1.
6. (3 marks) Solve the initial value problem dy/dx = 3x²y, y(0) = 2.
7. (3 marks) Find the order and degree of y = x dy/dx + √(4 + (dy/dx)²), and state whether degree is defined for d²y/dx² + log(dy/dx) = x.
8. (3 marks) At what continuous rate of interest will money double in 8 years? Take log 2 = 0.6931.
9. (5 marks) A firm's marginal revenue is MR = 100 − 2x and marginal cost is MC = 20 + 2x, and the fixed cost is ₹500. Find the total revenue, total cost and profit functions, the output for maximum profit and the maximum profit.
10. (Case-based, 4 marks) A 50 mg dose of a drug is injected into a patient. The drug leaves the bloodstream at a rate proportional to the amount present, and 32 mg remain after 2 hours.
    (a) Write the differential equation and its solution, and find the elimination constant k. (1 mark)
    (b) How much of the drug remains after 6 hours? (1 mark)
    (c) Find the half-life of the drug in the bloodstream. (2 marks)

### Answers

1. Highest derivative d⁴y/dx⁴ with power 1: **order 4, degree 1**.
2. (a) **3** (equal to the order); (b) **0** (particular solutions have no arbitrary constants).
3. e^(−y) dy = eˣ dx ⟹ −e^(−y) = eˣ + C₁ ⟹ **eˣ + e^(−y) = C**.
4. y′ = 2Ae^(2x) − 2Be^(−2x), y″ = 4Ae^(2x) + 4Be^(−2x) = 4y. **d²y/dx² − 4y = 0.**
5. dy/(1 + y) = (1 + x²) dx ⟹ **log(1 + y) = x + x³/3 + C**, i.e. 1 + y = Ae^(x + x³/3).
6. dy/y = 3x² dx ⟹ log|y| = x³ + C ⟹ y = Ae^(x³). y(0) = 2 ⟹ A = 2. **y = 2e^(x³).**
7. (y − xy′)² = 4 + (y′)² after squaring: **order 1, degree 2**. For y″ + log(y′) = x, the derivative y′ is inside log, so the equation is not a polynomial in derivatives: **order 2, degree not defined**.
8. A = Pe^(rt/100); 2 = e^(8r/100) ⟹ r = 100 log 2/8 = 69.31/8 ≈ **8.66% per annum**.
9. R = ∫(100 − 2x) dx = 100x − x² (R(0) = 0). C = ∫(20 + 2x) dx = 20x + x² + 500 (fixed cost 500). **Profit P = R − C = 80x − 2x² − 500.** dP/dx = 80 − 4x = 0 ⟹ **x = 20**; d²P/dx² = −4 < 0 so it is a maximum (equivalently MR = MC: 100 − 40 = 60 = 20 + 40). Maximum profit P(20) = 1600 − 800 − 500 = **₹300**.
10. (a) dA/dt = −kA ⟹ A = 50e^(−kt). 32 = 50e^(−2k) ⟹ e^(−2k) = 0.64 ⟹ e^(−k) = 0.8, so **k = log 1.25 ≈ 0.2231 per hour** and A = 50(0.8)ᵗ.
    (b) A(6) = 50 × 0.8⁶ = 50 × 0.262144 ≈ **13.11 mg**.
    (c) Half-life: 25 = 50e^(−kT) ⟹ T = log 2/k = 0.6931/0.2231 ≈ **3.11 hours** (about 3 hours 6 minutes).
