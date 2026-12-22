---
title: Quadratic Equations
chapter: 4
summary: What a quadratic equation is and its standard form ax² + bx + c = 0, how to tell whether an equation is quadratic, how to turn word problems into quadratic equations, roots and their link with zeroes of a polynomial, solving by factorisation (splitting the middle term), the quadratic formula, the discriminant b² − 4ac and the nature of roots, and situational problems on areas, ages, speeds, numbers and costs. NCERT Class 10 Mathematics, Chapter 4, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Mathematics, Class 10, Chapter 4, current rationalised book), in book order:

- ✅ 4.1 Introduction · the prayer hall problem (2x² + x − 300 = 0) · history: Babylonians, Euclid, Brahmagupta, Sridharacharya and Bhaskara II, Al-Khwarizmi, Abraham bar Hiyya Ha-Nasi
- ✅ 4.2 Quadratic Equations · definition and standard form · Example 1 (marbles; toys) · Example 2 (checking whether equations are quadratic) · remark on simplifying first
- ✅ 4.3 Solution of a Quadratic Equation by Factorisation · root of a quadratic equation · roots = zeroes of the polynomial · at most two roots · 2x² − 3x + 1 = 0 · Examples 3–6 (including the prayer hall)
- ✅ 4.4 Nature of Roots · quadratic formula · discriminant b² − 4ac · two distinct, two equal or no real roots · Examples 7–9 (including the pole in a circular park)
- ✅ 4.5 Summary
- ✅ All NCERT exercise questions solved (Exercise 4.1, 4.2, 4.3)

> **CBSE 2026-27:** This chapter is part of **Unit II Algebra** (20 marks for the whole unit). The syllabus covers: the standard form ax² + bx + c = 0 (a ≠ 0); solving quadratic equations (**only real roots**) by **factorisation** and by the **quadratic formula**; the relationship between the **discriminant** and the nature of roots; and situational problems from daily life. Solving by **completing the square** was removed in rationalisation and is not examined, and problems on equations *reducible* to quadratic equations are excluded.

## 4.1 Introduction

In Chapter 2 you studied quadratic polynomials such as ax² + bx + c (a ≠ 0). When such a polynomial is set **equal to zero**, we get a **quadratic equation**. Quadratic equations come up whenever a quantity is multiplied by itself, as in areas, or when two unknown quantities are multiplied together.

**The prayer hall problem.** A charity trust decides to build a prayer hall with a carpet area of **300 m²**. Its length is to be **one metre more than twice its breadth**. What should the length and breadth be?

Let the breadth be x m. Then the length is (2x + 1) m, and

area = length × breadth: (2x + 1) × x = 300

2x² + x = 300

**2x² + x − 300 = 0**

The breadth must be a number that satisfies this equation. We solve it later (Example 6).

**A little history.** Quadratic equations are very old:

- The **Babylonians** were among the first to solve them. They could find two positive numbers whose sum and product were given, which is the same as solving x² − px + q = 0.
- The Greek mathematician **Euclid** found the required lengths by a **geometric** method.
- **Brahmagupta** (C.E. 598–665) gave an explicit formula for solving equations of the form ax² + bx = c.
- **Sridharacharya** (C.E. 1025) obtained the formula now known as the **quadratic formula** by the method of completing the square, as quoted by **Bhaskara II**.
- The Arab mathematician **Al-Khwarizmi** (about C.E. 800) studied quadratic equations of several different types.
- **Abraham bar Hiyya Ha-Nasi**, in his book *Liber embadorum* published in Europe in C.E. 1145, gave complete solutions of different quadratic equations.

In this chapter you will learn to recognise quadratic equations, solve them by factorisation and by the formula, and use them in real situations.

## 4.2 Quadratic Equations

**Definition.** A **quadratic equation** in the variable x is an equation of the form

**ax² + bx + c = 0**, where a, b, c are real numbers and **a ≠ 0**.

For example, 2x² + x − 300 = 0 is a quadratic equation. So are 2x² − 3x + 1 = 0, 4x − 3x² + 2 = 0 and 1 − x² + 300 = 0.

- An expression ax² + bx + c (a ≠ 0) is a quadratic polynomial, so **p(x) = 0, where p(x) is a quadratic polynomial (degree 2), is a quadratic equation**.
- When the terms are written in **decreasing order of powers** (x² term, then x term, then the constant), the equation is in **standard form**: ax² + bx + c = 0.
- The condition a ≠ 0 matters: if a = 0, the x² term disappears and the equation is linear.

Quadratic equations appear in many situations, such as finding dimensions from an area, ages from a product, speeds from times, and so on. The next example shows how to write situations as quadratic equations.

**Example 1.** Represent each situation mathematically.

(i) John and Jivanti together have 45 marbles. Both of them lost 5 marbles each, and the product of the numbers of marbles they now have is 124. We want to know how many marbles each had to start with.

(ii) A cottage industry makes a certain number of toys in a day. The cost of producing each toy (in rupees) was found to be 55 minus the number of toys made that day. On a particular day the total cost of production was ₹750. We want to find the number of toys produced that day.

*Solution.*

(i) Let John have x marbles. Then Jivanti has 45 − x marbles.

After losing 5 each: John has x − 5 and Jivanti has (45 − x) − 5 = 40 − x.

Product: (x − 5)(40 − x) = 124

40x − x² − 200 + 5x = 124

−x² + 45x − 324 = 0

Multiplying by −1: **x² − 45x + 324 = 0**. The number of marbles John had satisfies this quadratic equation.

(ii) Let the number of toys made that day be x. Then the cost of each toy is ₹(55 − x).

Total cost: x(55 − x) = 750

55x − x² = 750

**x² − 55x + 750 = 0**. The number of toys satisfies this quadratic equation.

**Example 2.** Check whether each equation is quadratic.

(i) (x − 2)² + 1 = 2x − 3

(ii) x(x + 1) + 8 = (x + 2)(x − 2)

(iii) x(2x + 3) = x² + 1

(iv) (x + 2)³ = x³ − 4

*Solution.* Simplify each equation and look at the highest power of x that remains.

(i) LHS = x² − 4x + 4 + 1 = x² − 4x + 5. So x² − 4x + 5 = 2x − 3, that is **x² − 6x + 8 = 0**. This is of the form ax² + bx + c = 0 with a = 1 ≠ 0, so it **is a quadratic equation**.

(ii) LHS = x² + x + 8 and RHS = x² − 4. So x² + x + 8 = x² − 4, that is **x + 12 = 0**. The x² terms cancel, so this is a linear equation and **not a quadratic equation**.

(iii) LHS = 2x² + 3x. So 2x² + 3x = x² + 1, that is **x² + 3x − 1 = 0**. It **is a quadratic equation**.

(iv) LHS = x³ + 6x² + 12x + 8. So x³ + 6x² + 12x + 8 = x³ − 4, that is 6x² + 12x + 12 = 0, or **x² + 2x + 2 = 0**. It **is a quadratic equation**.

> **Remark:** Always simplify before deciding. In (ii) the equation *looks* quadratic but is not; in (iv) it *looks* cubic (it has x³ terms) but the x³ terms cancel and it is quadratic.

## 4.3 Solution of a Quadratic Equation by Factorisation

**Root of a quadratic equation.** A real number α is a **root** of the equation ax² + bx + c = 0 (a ≠ 0) if aα² + bα + c = 0. We also say that x = α is a **solution** of the equation, or that α **satisfies** it.

- The **zeroes** of the polynomial ax² + bx + c and the **roots** of the equation ax² + bx + c = 0 are the **same** numbers.
- A quadratic polynomial has **at most two zeroes** (Chapter 2). So a quadratic equation has **at most two roots**.

**Illustration.** Consider 2x² − 3x + 1 = 0. Putting x = 1: 2 − 3 + 1 = 0, so 1 is a root. To find all the roots, factorise the left side by **splitting the middle term**. We need two numbers whose sum is −3 (the coefficient of x) and whose product is 2 × 1 = 2 (a × c): these are −2 and −1.

2x² − 3x + 1 = 2x² − 2x − x + 1 = 2x(x − 1) − 1(x − 1) = (2x − 1)(x − 1)

So (2x − 1)(x − 1) = 0. A product of two numbers is zero only if one of them is zero, so 2x − 1 = 0 or x − 1 = 0, giving **x = 1/2 or x = 1**. The roots are 1/2 and 1, which are exactly the zeroes of 2x² − 3x + 1.

**Method (factorisation):**

1. Write the equation in standard form ax² + bx + c = 0.
2. Split the middle term bx into two terms whose coefficients add to b and multiply to a × c.
3. Group and factorise into two linear factors.
4. Put each factor equal to 0 and solve.
5. In a word problem, keep only the roots that make sense (lengths, numbers of objects and speeds cannot be negative).

**Example 3.** Find the roots of 2x² − 5x + 3 = 0 by factorisation.

*Solution.* Here a × c = 6 and b = −5. Two numbers with sum −5 and product 6 are −2 and −3.

2x² − 5x + 3 = 2x² − 2x − 3x + 3 = 2x(x − 1) − 3(x − 1) = (2x − 3)(x − 1)

So (2x − 3)(x − 1) = 0, which gives x = 3/2 or x = 1. The roots are **3/2 and 1**.

**Example 4.** Find the roots of 6x² − x − 2 = 0.

*Solution.* Here a × c = 6 × (−2) = −12 and b = −1. Two numbers with sum −1 and product −12 are −4 and 3.

6x² − x − 2 = 6x² + 3x − 4x − 2 = 3x(2x + 1) − 2(2x + 1) = (3x − 2)(2x + 1)

So 3x − 2 = 0 or 2x + 1 = 0, giving the roots **2/3 and −1/2**.

Check: 6 × (4/9) − 2/3 − 2 = 8/3 − 2/3 − 6/3 = 0 ✔; 6 × (1/4) + 1/2 − 2 = 3/2 + 1/2 − 2 = 0 ✔.

**Example 5.** Find the roots of 3x² − 2√6x + 2 = 0.

*Solution.* Here a × c = 6 and b = −2√6. Two numbers with sum −2√6 and product 6 are −√6 and −√6.

3x² − 2√6x + 2 = 3x² − √6x − √6x + 2 = √3x(√3x − √2) − √2(√3x − √2) = (√3x − √2)(√3x − √2)

(Here √6 = √3 × √2, 3 = √3 × √3 and 2 = √2 × √2.)

So (√3x − √2)² = 0, which gives √3x = √2, that is x = √2/√3 = √(2/3). Both factors give the same value, so the roots are **√(2/3) and √(2/3)**: a **repeated (equal) root**. (In simplest form √(2/3) = √6/3.)

**Example 6.** Find the dimensions of the prayer hall of Section 4.1.

*Solution.* The breadth x m satisfies 2x² + x − 300 = 0. Here a × c = −600 and b = 1; two numbers with sum 1 and product −600 are 25 and −24.

2x² + x − 300 = 2x² − 24x + 25x − 300 = 2x(x − 12) + 25(x − 12) = (x − 12)(2x + 25)

So x = 12 or x = −25/2. A breadth cannot be negative, so **x = 12**.

The hall is **12 m broad** and 2 × 12 + 1 = **25 m long**. Check: 25 × 12 = 300 m² ✔.

## 4.4 Nature of Roots

**The quadratic formula.** The roots of ax² + bx + c = 0 (a ≠ 0), when b² − 4ac ≥ 0, are given by

**x = (−b ± √(b² − 4ac)) / 2a**

that is, x = (−b + √(b² − 4ac))/2a and x = (−b − √(b² − 4ac))/2a. (The formula comes from the method of completing the square, which is not part of the current syllabus; you only need to know and use the formula.) It works for **every** quadratic equation, including those that are hard to factorise.

**How to use it:** write the equation in standard form, read off a, b, c with their signs, find b² − 4ac first, then substitute.

**The discriminant.** The number under the square root,

**D = b² − 4ac**,

decides whether the equation has real roots, and of what kind. It is called the **discriminant** of the equation, because it *discriminates* between the three possible cases:

| Value of D = b² − 4ac | Nature of roots | Roots |
|---|---|---|
| D > 0 | **two distinct real roots** | (−b + √D)/2a and (−b − √D)/2a |
| D = 0 | **two equal real roots** | −b/2a and −b/2a |
| D < 0 | **no real roots** | (no real number has a negative square) |

- If D > 0, √D is a positive real number, so adding and subtracting it gives two different real values.
- If D = 0, the formula gives x = −b/2a ± 0, so both roots equal −b/2a. We say the equation has **two equal real roots** (a repeated root).
- If D < 0, there is no real number whose square is D, so √D is not real and the equation has **no real roots**.

**Picture.** The roots of ax² + bx + c = 0 are the x-coordinates of the points where the graph of y = ax² + bx + c meets the x-axis (Chapter 2). The three cases are three ways a parabola can sit relative to the x-axis:

![Three parabolas: y = x² − 4x + 3 cuts the x-axis at 1 and 3 (D > 0), y = x² − 4x + 4 touches it at 2 (D = 0), y = x² − 4x + 5 stays above it (D < 0)](diagrams/c10-maths/ch04-discriminant-cases.svg)

For these three: x² − 4x + 3 has D = 16 − 12 = 4 > 0; x² − 4x + 4 has D = 16 − 16 = 0; x² − 4x + 5 has D = 16 − 20 = −4 < 0.

**Example 7.** Find the discriminant of 2x² − 4x + 3 = 0 and hence the nature of its roots.

*Solution.* a = 2, b = −4, c = 3. D = b² − 4ac = (−4)² − 4 × 2 × 3 = 16 − 24 = **−8**. Since D < 0, the equation has **no real roots**.

**Example 8.** A pole has to be put up at a point on the boundary of a circular park of diameter 13 m, so that the difference of its distances from two diametrically opposite fixed gates A and B on the boundary is 7 m. Is this possible? If so, at what distances from the two gates should the pole be put up?

*Solution.* Let P be the position of the pole and let its distance from gate B be x m, so BP = x. Then AP − BP = 7, so AP = x + 7. Also AB = 13 m, because A and B are ends of a diameter.

![Circular park with diameter AB = 13 m and the pole P on the boundary; AP = x + 7, BP = x and the angle APB is 90°](diagrams/c10-maths/ch04-pole-in-park.svg)

Since AB is a diameter, **∠APB = 90°** (the angle in a semicircle is a right angle). By Pythagoras' theorem in △APB:

AP² + BP² = AB²

(x + 7)² + x² = 13²

x² + 14x + 49 + x² = 169

2x² + 14x − 120 = 0

**x² + 7x − 60 = 0**

So the pole can be placed only if this equation has a real root that is positive. Here a = 1, b = 7, c = −60:

D = 7² − 4 × 1 × (−60) = 49 + 240 = 289 > 0

So the equation has two real roots and the situation **is possible**. By the formula:

x = (−7 ± √289)/2 = (−7 ± 17)/2, so x = 10/2 = 5 or x = −24/2 = −12.

A distance cannot be negative, so x = 5. Hence the pole must be put up on the boundary **5 m from gate B and 12 m from gate A**. (Check: 12 − 5 = 7 ✔ and 5² + 12² = 25 + 144 = 169 = 13² ✔. By symmetry, a point 5 m from A and 12 m from B also works if the difference is measured the other way.)

**Example 9.** Find the discriminant of 3x² − 2x + 1/3 = 0 and hence the nature of its roots. Find them if they are real.

*Solution.* a = 3, b = −2, c = 1/3. D = (−2)² − 4 × 3 × (1/3) = 4 − 4 = **0**. So the equation has **two equal real roots**, each equal to −b/2a = 2/6 = **1/3**.

(Check: 3 × (1/9) − 2/3 + 1/3 = 1/3 − 2/3 + 1/3 = 0 ✔. In fact the equation is 9x² − 6x + 1 = 0 times 1/3, and 9x² − 6x + 1 = (3x − 1)².)

## 4.5 Summary

- A **quadratic equation** in x has the form ax² + bx + c = 0, where a, b, c are real numbers and a ≠ 0. This is its **standard form**.
- A real number α is a **root** of ax² + bx + c = 0 if aα² + bα + c = 0. The roots of the equation are the zeroes of the polynomial ax² + bx + c, and there are at most two of them.
- If ax² + bx + c can be written as a product of two linear factors, the roots are found by putting each factor equal to zero (**factorisation**).
- **Quadratic formula:** the roots of ax² + bx + c = 0 are (−b ± √(b² − 4ac))/2a, provided b² − 4ac ≥ 0.
- **Discriminant D = b² − 4ac:** D > 0 gives two distinct real roots; D = 0 gives two equal real roots; D < 0 gives no real roots.
- In word problems, check each root against the situation and reject the ones that do not make sense.

## Key formulas

| Idea | Formula or rule |
|---|---|
| Standard form | ax² + bx + c = 0, a ≠ 0 |
| Splitting the middle term | find p, q with p + q = b and p × q = a × c |
| Quadratic formula | x = (−b ± √(b² − 4ac))/2a |
| Discriminant | D = b² − 4ac |
| Equal roots | D = 0; each root = −b/2a |
| Real roots exist | D ≥ 0 |

## Common mistakes

- Reading b and c without their signs: in 2x² − 6x + 3 = 0, b = −6, so −b = 6 and b² = 36.
- Forgetting to write the equation in standard form before reading a, b, c (for example, kx(x − 2) + 6 = 0 must first become kx² − 2kx + 6 = 0).
- Dividing both sides by x, which loses the root x = 0. Factorise instead.
- Keeping a negative length, age, speed or number of objects in the final answer.
- Calling an equation quadratic before simplifying: x(x + 1) + 8 = (x + 2)(x − 2) is actually linear.
- In "find k for equal roots" questions, keeping a value of k that makes the coefficient of x² zero.

## NCERT exercise solutions

### Exercise 4.1

**1.** Check whether each of the following is a quadratic equation.

(i) (x + 1)² = 2(x − 3)

(ii) x² − 2x = (−2)(3 − x)

(iii) (x − 2)(x + 1) = (x − 1)(x + 3)

(iv) (x − 3)(2x + 1) = x(x + 5)

(v) (2x − 1)(x − 3) = (x + 5)(x − 1)

(vi) x² + 3x + 1 = (x − 2)²

(vii) (x + 2)³ = 2x(x² − 1)

(viii) x³ − 4x² − x + 1 = (x − 2)³

(i) x² + 2x + 1 = 2x − 6, so **x² + 7 = 0**. Highest power 2 with a = 1 ≠ 0: **quadratic**.

(ii) x² − 2x = −6 + 2x, so **x² − 4x + 6 = 0**: **quadratic**.

(iii) LHS = x² − x − 2, RHS = x² + 2x − 3. So x² − x − 2 = x² + 2x − 3, that is **3x − 1 = 0** (the x² terms cancel): **not quadratic**.

(iv) LHS = 2x² − 5x − 3, RHS = x² + 5x. So **x² − 10x − 3 = 0**: **quadratic**.

(v) LHS = 2x² − 7x + 3, RHS = x² + 4x − 5. So **x² − 11x + 8 = 0**: **quadratic**.

(vi) RHS = x² − 4x + 4. So x² + 3x + 1 = x² − 4x + 4, that is **7x − 3 = 0**: **not quadratic**.

(vii) LHS = x³ + 6x² + 12x + 8, RHS = 2x³ − 2x. So x³ + 6x² + 12x + 8 = 2x³ − 2x, that is **x³ − 6x² − 14x − 8 = 0**. The highest power is 3: **not quadratic** (it is cubic).

(viii) RHS = x³ − 6x² + 12x − 8. So x³ − 4x² − x + 1 = x³ − 6x² + 12x − 8, that is **2x² − 13x + 9 = 0** (the x³ terms cancel): **quadratic**.

**2.** Represent each situation as a quadratic equation.

(i) The area of a rectangular plot is 528 m². The length of the plot (in metres) is one more than twice its breadth. We need the length and breadth.

Let the breadth be x m; the length is (2x + 1) m. Then x(2x + 1) = 528, so **2x² + x − 528 = 0**, where x is the breadth in metres.

(ii) The product of two consecutive positive integers is 306. We need the integers.

Let the integers be x and x + 1. Then x(x + 1) = 306, so **x² + x − 306 = 0**, where x is the smaller integer.

(iii) Rohan's mother is 26 years older than him. The product of their ages (in years) 3 years from now will be 360. We want Rohan's present age.

Let Rohan's present age be x years; his mother's is (x + 26) years. In 3 years they will be x + 3 and x + 29. So (x + 3)(x + 29) = 360, that is x² + 32x + 87 = 360, or **x² + 32x − 273 = 0**.

(iv) A train travels 480 km at a uniform speed. If the speed had been 8 km/h less, it would have taken 3 hours more for the same distance. We need the speed of the train.

Let the speed be x km/h. Time taken = 480/x hours. At (x − 8) km/h the time is 480/(x − 8) hours. So

480/(x − 8) − 480/x = 3

Multiply by x(x − 8): 480x − 480(x − 8) = 3x(x − 8)

3840 = 3x² − 24x

**x² − 8x − 1280 = 0**, where x is the speed in km/h.

### Exercise 4.2

**1.** Find the roots of each quadratic equation by factorisation.

(i) x² − 3x − 10 = 0

(ii) 2x² + x − 6 = 0

(iii) √2x² + 7x + 5√2 = 0

(iv) 2x² − x + 1/8 = 0

(v) 100x² − 20x + 1 = 0

(i) Sum −3, product −10: −5 and 2.

x² − 5x + 2x − 10 = x(x − 5) + 2(x − 5) = (x − 5)(x + 2) = 0.

**Roots: 5 and −2.**

(ii) a × c = −12, sum 1: 4 and −3.

2x² + 4x − 3x − 6 = 2x(x + 2) − 3(x + 2) = (2x − 3)(x + 2) = 0.

**Roots: 3/2 and −2.**

(iii) a × c = √2 × 5√2 = 10, sum 7: 5 and 2.

√2x² + 5x + 2x + 5√2 = x(√2x + 5) + √2(√2x + 5) = (√2x + 5)(x + √2) = 0.

So √2x = −5 or x = −√2. **Roots: −5/√2 (that is, −5√2/2) and −√2.**

(iv) Multiply by 8: 16x² − 8x + 1 = 0. a × c = 16, sum −8: −4 and −4.

16x² − 4x − 4x + 1 = 4x(4x − 1) − 1(4x − 1) = (4x − 1)² = 0.

**Roots: 1/4 and 1/4** (equal roots).

(v) a × c = 100, sum −20: −10 and −10.

100x² − 10x − 10x + 1 = 10x(10x − 1) − 1(10x − 1) = (10x − 1)² = 0.

**Roots: 1/10 and 1/10** (equal roots).

**2.** Solve the problems given in Example 1.

(i) Marbles: x² − 45x + 324 = 0. Sum −45, product 324: −36 and −9.

x² − 36x − 9x + 324 = x(x − 36) − 9(x − 36) = (x − 36)(x − 9) = 0, so x = 36 or x = 9.

If John had 36, Jivanti had 45 − 36 = 9; if John had 9, Jivanti had 36.

**John had 36 marbles and Jivanti 9, or John had 9 and Jivanti 36.** (Check: 31 × 4 = 124 ✔.)

(ii) Toys: x² − 55x + 750 = 0. Sum −55, product 750: −25 and −30.

x² − 25x − 30x + 750 = x(x − 25) − 30(x − 25) = (x − 25)(x − 30) = 0, so x = 25 or x = 30.

**The number of toys made that day was 25 or 30.** (Check: 25 toys at ₹30 each = ₹750 ✔; 30 toys at ₹25 each = ₹750 ✔.)

**3.** Find two numbers whose sum is 27 and product is 182.

Let one number be x; the other is 27 − x. Then x(27 − x) = 182, so x² − 27x + 182 = 0.

Sum −27, product 182: −13 and −14. (x − 13)(x − 14) = 0, so x = 13 or 14.

**The numbers are 13 and 14.**

**4.** Find two consecutive positive integers the sum of whose squares is 365.

Let the integers be x and x + 1. x² + (x + 1)² = 365, so 2x² + 2x + 1 = 365, that is 2x² + 2x − 364 = 0, or x² + x − 182 = 0.

Sum 1, product −182: 14 and −13. (x + 14)(x − 13) = 0, so x = 13 or x = −14.

x must be positive, so x = 13. **The integers are 13 and 14.** (Check: 169 + 196 = 365 ✔.)

**5.** The altitude of a right triangle is 7 cm less than its base. If the hypotenuse is 13 cm, find the other two sides.

Let the base be x cm; the altitude is (x − 7) cm. By Pythagoras' theorem:

x² + (x − 7)² = 13²

2x² − 14x + 49 = 169

2x² − 14x − 120 = 0, that is x² − 7x − 60 = 0.

Sum −7, product −60: −12 and 5. (x − 12)(x + 5) = 0, so x = 12 or x = −5.

A length cannot be negative, so x = 12. **Base = 12 cm, altitude = 12 − 7 = 5 cm.** (Check: 144 + 25 = 169 ✔.)

**6.** A cottage industry makes a certain number of pottery articles in a day. On a particular day, the cost of producing each article (in rupees) was 3 more than twice the number of articles made that day. If the total cost of production that day was ₹90, find the number of articles made and the cost of each article.

Let the number of articles be x; the cost of each is ₹(2x + 3). Then x(2x + 3) = 90, so 2x² + 3x − 90 = 0.

a × c = −180, sum 3: 15 and −12.

2x² + 15x − 12x − 90 = x(2x + 15) − 6(2x + 15) = (x − 6)(2x + 15) = 0, so x = 6 or x = −15/2.

The number of articles must be a positive whole number, so x = 6.

**6 articles were made, and each cost 2 × 6 + 3 = ₹15.** (Check: 6 × 15 = 90 ✔.)

### Exercise 4.3

**1.** Find the nature of the roots of each equation. If real roots exist, find them.

(i) 2x² − 3x + 5 = 0

(ii) 3x² − 4√3x + 4 = 0

(iii) 2x² − 6x + 3 = 0

(i) a = 2, b = −3, c = 5. D = 9 − 40 = −31 < 0. **No real roots.**

(ii) a = 3, b = −4√3, c = 4. D = (4√3)² − 4 × 3 × 4 = 48 − 48 = 0. **Two equal real roots**, each −b/2a = 4√3/6 = 2√3/3 = **2/√3**. So the roots are 2/√3 and 2/√3.

(iii) a = 2, b = −6, c = 3. D = 36 − 24 = 12 > 0. **Two distinct real roots:**

x = (6 ± √12)/4 = (6 ± 2√3)/4 = (3 ± √3)/2.

**Roots: (3 + √3)/2 and (3 − √3)/2.**

**2.** Find k so that each quadratic equation has two equal roots.

(i) 2x² + kx + 3 = 0

(ii) kx(x − 2) + 6 = 0

(i) Equal roots need D = 0: k² − 4 × 2 × 3 = 0, so k² = 24 and **k = ±2√6**.

(ii) Standard form: kx² − 2kx + 6 = 0, with a = k, b = −2k, c = 6. D = 4k² − 24k = 4k(k − 6) = 0, so k = 0 or k = 6. If k = 0 the equation becomes 6 = 0, which is not a quadratic equation (and is false). So **k = 6**. (Then 6x² − 12x + 6 = 0, that is 6(x − 1)² = 0, with equal roots 1 and 1.)

**3.** Is it possible to design a rectangular mango grove whose length is twice its breadth and whose area is 800 m²? If so, find its length and breadth.

Let the breadth be x m; the length is 2x m. Then 2x × x = 800, so 2x² = 800, that is x² − 400 = 0.

D = 0² − 4 × 1 × (−400) = 1600 > 0, so there are two real roots: x = ±√400 = ±20.

A breadth must be positive, so x = 20. **Yes, it is possible: breadth = 20 m, length = 40 m.** (Check: 40 × 20 = 800 ✔.)

**4.** Is the following situation possible? If so, find the present ages. The sum of the ages of two friends is 20 years. Four years ago, the product of their ages in years was 48.

Let one friend's age be x years; the other's is (20 − x) years. Four years ago their ages were x − 4 and 16 − x. So

(x − 4)(16 − x) = 48

16x − x² − 64 + 4x = 48

−x² + 20x − 112 = 0, that is x² − 20x + 112 = 0.

D = (−20)² − 4 × 1 × 112 = 400 − 448 = −48 < 0.

There are no real roots, so **the situation is not possible**.

**5.** Is it possible to design a rectangular park of perimeter 80 m and area 400 m²? If so, find its length and breadth.

Perimeter 80 m means length + breadth = 40 m. Let the length be x m; the breadth is (40 − x) m. Then

x(40 − x) = 400

40x − x² = 400

x² − 40x + 400 = 0.

D = 1600 − 1600 = 0, so there are two equal real roots, x = 40/2 = 20.

**Yes, it is possible: length = 20 m and breadth = 40 − 20 = 20 m**, so the park is in fact a square of side 20 m.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** For what values of k does kx² + 4x + 1 = 0 have real roots? For the value of k that gives equal roots, find the roots.

::: solve
Step: Here a = k, b = 4, c = 1, and k ≠ 0 for the equation to be quadratic.
Step: Real roots need D ≥ 0: 16 − 4k ≥ 0, so k ≤ 4.
Step: Combine: real roots for every k ≤ 4 except k = 0.
Step: Equal roots need D = 0, so k = 4. Then each root is −b/2a = −4/8 = −1/2. Check: 4x² + 4x + 1 = (2x + 1)².
Answer: For kx² + 4x + 1 = 0 we have a = k, b = 4 and c = 1, and k must not be 0, otherwise the equation is not quadratic. Real roots need D ≥ 0: D = 4² − 4 × k × 1 = 16 − 4k ≥ 0, which gives k ≤ 4. So the equation has real roots for all k ≤ 4, k ≠ 0. The roots are equal when D = 0, that is k = 4. Then the equation is 4x² + 4x + 1 = 0, or (2x + 1)² = 0, and both roots are −1/2.
:::

**Q2.** An aeroplane left 30 minutes later than its scheduled time. To reach its destination 1500 km away on time, it had to increase its usual speed by 100 km/h. Find its usual speed.

::: solve
Step: Let the usual speed be x km/h. Usual time = 1500/x hours; new time = 1500/(x + 100) hours.
Step: The new journey takes 30 minutes = 1/2 hour less: 1500/x − 1500/(x + 100) = 1/2.
Step: Multiply by 2x(x + 100): 3000 × 100 = x² + 100x, so x² + 100x − 300000 = 0.
Step: D = 10000 + 1200000 = 1210000, √D = 1100. x = (−100 ± 1100)/2 = 500 or −600; reject −600.
Answer: Let the usual speed be x km/h. Then the usual time is 1500/x hours and the time at the increased speed is 1500/(x + 100) hours. Since the plane saves half an hour, 1500/x − 1500/(x + 100) = 1/2. Multiplying by 2x(x + 100) gives 300000 = x² + 100x, so x² + 100x − 300000 = 0. Here D = 100² + 4 × 300000 = 1210000 and √D = 1100. So x = (−100 + 1100)/2 = 500 or x = −600, which is rejected because speed cannot be negative. The usual speed is 500 km/h.
:::

### Long answer question (5 marks)

**Q3.** The diagonal of a rectangular field is 60 m more than its shorter side. If the longer side is 30 m more than the shorter side, find the sides of the field. Use the discriminant to show first that such a field exists.

::: solve
Step: Let the shorter side be x m. Then the longer side is (x + 30) m and the diagonal is (x + 60) m.
Step: The diagonal is the hypotenuse of a right triangle: x² + (x + 30)² = (x + 60)².
Step: Expand: 2x² + 60x + 900 = x² + 120x + 3600, so x² − 60x − 2700 = 0.
Step: a = 1, b = −60, c = −2700. D = 3600 + 10800 = 14400 > 0, so real roots exist; √D = 120.
Step: x = (60 ± 120)/2 = 90 or −30. Reject −30. Sides 90 m and 120 m; diagonal 150 m.
Answer: Let the shorter side of the field be x metres. Then the longer side is (x + 30) m and the diagonal is (x + 60) m. The two sides and the diagonal form a right triangle with the diagonal as hypotenuse, so by Pythagoras' theorem x² + (x + 30)² = (x + 60)². Expanding, x² + x² + 60x + 900 = x² + 120x + 3600, which simplifies to x² − 60x − 2700 = 0.
Answer: Comparing with ax² + bx + c = 0, we have a = 1, b = −60 and c = −2700. The discriminant is D = b² − 4ac = 3600 + 10800 = 14400, which is positive, so the equation has two distinct real roots and a field of this kind can exist. Using the quadratic formula, x = (60 ± √14400)/2 = (60 ± 120)/2, so x = 90 or x = −30.
Answer: A length cannot be negative, so x = −30 is rejected and x = 90. Hence the shorter side is 90 m, the longer side is 90 + 30 = 120 m, and the diagonal is 90 + 60 = 150 m. Verification: 90² + 120² = 8100 + 14400 = 22500 = 150², so the answer is correct. The field measures 120 m by 90 m.
:::

## Practice questions

1. (1 mark) Find the discriminant of 3x² + 2x − 1 = 0.
2. (1 mark) If x = 2 is a root of x² + kx − 6 = 0, find k.
3. (2 marks) Is x(x + 3) = x² − 5 a quadratic equation? Justify.
4. (2 marks) Solve by factorisation: 6x² − 7x − 3 = 0.
5. (2 marks) Find the nature of the roots of 4x² − 12x + 9 = 0, and find the roots if they are real.
6. (3 marks) Solve x² − 4x − 1 = 0 using the quadratic formula.
7. (3 marks) The product of two consecutive odd positive integers is 143. Find the integers.
8. (3 marks) Find the value of k for which x² − 2(k + 1)x + k² = 0 has two equal real roots.
9. (5 marks) A train travels 360 km at a uniform speed. If the speed had been 5 km/h more, it would have taken 1 hour less for the same journey. Find the speed of the train.
10. (Case-based, 4 marks) A rectangular hall is 20 m long and 15 m wide. A carpet is laid on the floor leaving a strip of uniform width w m all around it, and the area of the carpet is 176 m².
(a) Write the quadratic equation in w. (1)
(b) Find its discriminant. (1)
(c) Find the width of the strip and the dimensions of the carpet. Also find the cost of the carpet at ₹250 per m². (2)

### Answers

1. D = 2² − 4 × 3 × (−1) = 4 + 12 = **16**.
2. 4 + 2k − 6 = 0, so **k = 1**.
3. x² + 3x = x² − 5 gives 3x + 5 = 0, which has degree 1. **Not quadratic.**
4. a × c = −18, sum −7: −9 and 2. 6x² − 9x + 2x − 3 = 3x(2x − 3) + 1(2x − 3) = (3x + 1)(2x − 3). **Roots −1/3 and 3/2.**
5. D = 144 − 144 = 0: **two equal real roots**, each 12/8 = **3/2**.
6. a = 1, b = −4, c = −1. D = 16 + 4 = 20. x = (4 ± √20)/2 = (4 ± 2√5)/2 = **2 + √5 and 2 − √5**.
7. Let them be x and x + 2: x² + 2x − 143 = 0, (x + 13)(x − 11) = 0, x = 11 (positive). **11 and 13.**
8. D = 4(k + 1)² − 4k² = 4(2k + 1) = 0, so **k = −1/2**.
9. Let the speed be x km/h: 360/x − 360/(x + 5) = 1, so 1800 = x(x + 5), x² + 5x − 1800 = 0, (x + 45)(x − 40) = 0. **Speed = 40 km/h** (9 h at 40 km/h; 8 h at 45 km/h).
10. (a) (20 − 2w)(15 − 2w) = 176, that is 4w² − 70w + 124 = 0, or **2w² − 35w + 62 = 0**. (b) D = 35² − 4 × 2 × 62 = 1225 − 496 = **729**. (c) w = (35 ± 27)/4 = 15.5 or 2. w = 15.5 would make 15 − 2w negative, so **w = 2 m**; the carpet is **16 m × 11 m**, and it costs 176 × 250 = **₹44,000**.
