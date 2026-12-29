---
title: Application of Integrals
chapter: 8
summary: Using definite integrals to find areas of regions bounded by simple curves, the x-axis or y-axis and two ordinates; vertical and horizontal strips; areas of regions lying below the x-axis or crossing it; the area of a circle and of an ellipse; areas under lines, parabolas, polynomial and trigonometric curves. NCERT Class 12 Mathematics, Chapter 8, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Mathematics Part II, Class 12, Chapter 8, current rationalised book), in book order:

- ✅ 8.1 Introduction · why elementary geometry cannot find areas bounded by curves · definite integral as the tool
- ✅ 8.2 Area under Simple Curves · elementary vertical strip, dA = y dx · area under y = f(x) between x = a and x = b · horizontal strips and the area between x = g(y), the y-axis and y = c, y = d · Remark on curves lying below the x-axis and curves crossing the x-axis (A = |A₁| + A₂) · Example 1 (area of the circle x² + y² = a², by vertical and by horizontal strips) · Example 2 (area of the ellipse x²/a² + y²/b² = 1, both ways) · Remark: vertical or horizontal strips, preferably vertical
- ✅ Miscellaneous Examples · Example 3 (line y = 3x + 2, x-axis, x = −1, x = 1) · Example 4 (y = cos x from 0 to 2π)
- ✅ Summary · Historical Note
- ✅ All NCERT exercise questions solved (Exercise 8.1, Miscellaneous Exercise on Chapter 8)

> **CBSE 2026-27:** This chapter is part of **Unit III Calculus** (35 marks for the whole unit, which also contains Continuity and Differentiability, Application of Derivatives, Integrals and Differential Equations). The syllabus covers **applications of integrals in finding the area under simple curves, especially lines, circles, parabolas and ellipses (in standard form only)**. In the 2023 rationalisation NCERT removed the sub-section on the area of the region bounded by a curve and a line, the whole section "Area between Two Curves" (old 8.3) and their exercises (old Exercise 8.2 and most of the old Exercise 8.1 and Miscellaneous Exercise); they are not part of the current book.

## 8.1 Introduction

In geometry you have learnt formulas for the areas of triangles, rectangles, trapeziums and circles. All of these figures are bounded by straight lines, or by a circle whose area was found by a special argument. For a region bounded by a general **curve**, such as a parabola or the graph of sin x, there is no such formula.

In Chapter 7 you studied the **definite integral**: first as the limit of a sum, and then as something you can evaluate easily with the **fundamental theorem of calculus**: if F′(x) = f(x), then ∫ₐᵇ f(x) dx = F(b) − F(a).

The limit-of-a-sum idea is exactly what is needed for areas: cut the region into a very large number of very thin strips, add up the areas of the strips, and let the strips become infinitely thin. The sum becomes a definite integral.

In this chapter we use this idea to find:

- the area **under simple curves** (the region between a curve, the x-axis and two vertical lines);
- areas bounded by **lines** and by arcs of **circles, parabolas and ellipses**, with the equations of these curves in **standard form** only.

The standard forms you will meet:

| Curve | Standard equation | Useful facts |
|---|---|---|
| Circle, centre O, radius a | x² + y² = a² | symmetric about both axes; meets the axes at (±a, 0), (0, ±a) |
| Parabola opening right | y² = 4ax (a > 0) | symmetric about the x-axis; vertex O |
| Parabola opening up | x² = 4ay (a > 0) | symmetric about the y-axis; vertex O |
| Ellipse, centre O | x²/a² + y²/b² = 1 | symmetric about both axes; meets the axes at (±a, 0), (0, ±b) |

One integral from Chapter 7 is used again and again:

**∫ √(a² − x²) dx = (x/2)√(a² − x²) + (a²/2) sin⁻¹(x/a) + C**

## 8.2 Area under Simple Curves

**The area under a curve.** Let y = f(x) be a continuous curve that stays **above** the x-axis for a ≤ x ≤ b. We want the area of the region bounded by the curve, the **x-axis** and the two vertical lines (**ordinates**) x = a and x = b.

Imagine the region cut into a very large number of thin **vertical strips**. Take a typical strip at a point x:

- its height is y = f(x),
- its width is a tiny amount dx,
- so its area is (almost exactly) **dA = y dx**. This is called the **elementary area**.

Adding the areas of all the strips from x = a to x = b and letting the width dx shrink to 0 gives, by the definition of the definite integral,

**A = ∫ₐᵇ dA = ∫ₐᵇ y dx = ∫ₐᵇ f(x) dx**

**Using horizontal strips.** Sometimes it is easier to describe a curve as x = g(y). Then for the region bounded by the curve x = g(y), the **y-axis** and the horizontal lines y = c and y = d, cut the region into thin **horizontal strips**. A typical strip at height y has length x = g(y) and thickness dy, so its area is dA = x dy, and

**A = ∫ x dy = ∫ g(y) dy, with y running from c to d.**

![Left: region under y = f(x) between x = a and x = b split into vertical strips of width dx and height y. Right: region between x = g(y) and the y-axis from y = c to y = d split into horizontal strips of thickness dy and length x](diagrams/c12-maths/ch08-vertical-horizontal-strips.svg)

**Remark (curves below the x-axis).**

- If the curve lies **below** the x-axis between x = a and x = b, then f(x) < 0 there, and ∫ₐᵇ f(x) dx comes out **negative**. An area cannot be negative, so we take only its **numerical value**: **A = |∫ₐᵇ f(x) dx|**.
- If part of the curve is below the x-axis and part is above (it crosses the axis at x = c, say), work out the two pieces **separately**. If A₁ = ∫ₐᶜ f(x) dx < 0 (the part below) and A₂ = ∫ (from c to b) f(x) dx > 0 (the part above), then the total area is

**A = |A₁| + A₂**

![Left: a curve lying below the x-axis between a and b, whose integral is negative. Right: a curve crossing the x-axis at c, with A₁ below the axis and A₂ above it](diagrams/c12-maths/ch08-curve-below-axis.svg)

If you simply integrate across the crossing point, the negative part cancels part of the positive part and the answer is too small (it can even be 0). Always find where the curve crosses the axis first.

**How to find an area: steps**

1. Draw a rough sketch of the curve(s) and shade the required region.
2. Decide whether vertical strips (integrate in x) or horizontal strips (integrate in y) are simpler. NCERT prefers vertical strips where possible.
3. Find the limits: the x-values (or y-values) where the region starts and ends, including points where the curve cuts an axis.
4. Use symmetry where you can: for a circle or ellipse centred at O, find the area in the first quadrant and multiply by 4.
5. Integrate, take the numerical value of any part below the axis, and add.
6. Write the answer in **square units** (sq units).

**Example 1.** Find the area enclosed by the circle x² + y² = a².

*Solution.* The circle has centre O(0, 0) and radius a, and it is symmetric about both axes. So

whole area = 4 × (area of the region AOBA in the first quadrant),

where A = (a, 0) and B = (0, a).

![Circle x² + y² = a² with A(a, 0), B(0, a), A′, B′; the first-quadrant region AOBA is shaded, with a vertical strip (left) and a horizontal strip (right)](diagrams/c12-maths/ch08-ex1-circle.svg)

*Using vertical strips.* In the first quadrant y ≥ 0, so from x² + y² = a² we get y = √(a² − x²). The region AOBA runs from x = 0 to x = a, and a vertical strip has area y dx. So

area AOBA = ∫₀ᵃ y dx = ∫₀ᵃ √(a² − x²) dx

= [(x/2)√(a² − x²) + (a²/2) sin⁻¹(x/a)] from 0 to a

= [(a/2) × 0 + (a²/2) sin⁻¹1] − [0 + (a²/2) sin⁻¹0]

= (a²/2)(π/2) = **πa²/4**.

Whole area = 4 × πa²/4 = **πa² square units**.

*Using horizontal strips.* In the first quadrant x = √(a² − y²), and the region runs from y = 0 to y = a. A horizontal strip has area x dy, so

area AOBA = ∫₀ᵃ x dy = ∫₀ᵃ √(a² − y²) dy = [(y/2)√(a² − y²) + (a²/2) sin⁻¹(y/a)] from 0 to a = (a²/2)(π/2) = πa²/4.

Whole area = 4 × πa²/4 = **πa²**, the same as before. (This proves by calculus the familiar formula for the area of a circle.)

**Example 2.** Find the area enclosed by the ellipse x²/a² + y²/b² = 1.

*Solution.* The ellipse is symmetric about both axes and meets them at A(a, 0), A′(−a, 0), B(0, b) and B′(0, −b). So

whole area ABA′B′A = 4 × (area of the region AOBA in the first quadrant).

![Ellipse x²/a² + y²/b² = 1 with A(a, 0), B(0, b), A′, B′; the first-quadrant region AOBA is shaded, with a vertical strip (left) and a horizontal strip (right)](diagrams/c12-maths/ch08-ex2-ellipse.svg)

*Using vertical strips.* From the equation, y² = b²(1 − x²/a²) = (b²/a²)(a² − x²). In the first quadrant y ≥ 0, so

y = (b/a)√(a² − x²).

area AOBA = ∫₀ᵃ y dx = (b/a) ∫₀ᵃ √(a² − x²) dx

= (b/a)[(x/2)√(a² − x²) + (a²/2) sin⁻¹(x/a)] from 0 to a

= (b/a) × (a²/2) × (π/2) = **πab/4**.

Whole area = 4 × πab/4 = **πab square units**.

*Using horizontal strips.* Solving for x in the first quadrant: x = (a/b)√(b² − y²), with y from 0 to b.

area AOBA = ∫₀ᵇ x dy = (a/b) ∫₀ᵇ √(b² − y²) dy = (a/b)[(y/2)√(b² − y²) + (b²/2) sin⁻¹(y/b)] from 0 to b = (a/b)(b²/2)(π/2) = πab/4.

Whole area = **πab**, as before. (When a = b the ellipse is a circle of radius a and πab becomes πa², as in Example 1.)

**Remark.** These examples show that we may use **either vertical strips or horizontal strips**; both give the same area. From now on we use whichever is convenient, and **most preferably vertical strips**.

*Now try Exercise 8.1 (solutions below).*

## Miscellaneous Examples

**Example 3.** Find the area of the region bounded by the line y = 3x + 2, the x-axis and the ordinates x = −1 and x = 1.

*Solution.* First find where the line meets the x-axis: 3x + 2 = 0 gives **x = −2/3**.

- For −1 ≤ x < −2/3, 3x + 2 < 0: the line is **below** the x-axis (at x = −1, y = −1).
- For −2/3 < x ≤ 1, 3x + 2 > 0: the line is **above** the x-axis (at x = 1, y = 5).

![The line y = 3x + 2 between x = −1 and x = 1: a small triangle of area 1/6 below the x-axis and a larger triangle of area 25/6 above it, meeting at C(−2/3, 0)](diagrams/c12-maths/ch08-ex3-line.svg)

So the region has two parts, and we find each separately. Using ∫(3x + 2) dx = 3x²/2 + 2x:

Part below the axis: ∫ from −1 to −2/3 of (3x + 2) dx = [3x²/2 + 2x] from −1 to −2/3 = (2/3 − 4/3) − (3/2 − 2) = −2/3 + 1/2 = −1/6. Its area is |−1/6| = **1/6**.

Part above the axis: ∫ from −2/3 to 1 of (3x + 2) dx = (3/2 + 2) − (−2/3) = 7/2 + 2/3 = **25/6**.

Required area = 1/6 + 25/6 = 26/6 = **13/3 square units**.

(Check with geometry: the two parts are triangles with areas ½ × (1/3) × 1 = 1/6 and ½ × (5/3) × 5 = 25/6. Note that ∫ from −1 to 1 of (3x + 2) dx = 4, which is **wrong** as an area because the negative part has been subtracted.)

**Example 4.** Find the area bounded by the curve y = cos x between x = 0 and x = 2π.

*Solution.* On [0, 2π], cos x = 0 at x = π/2 and x = 3π/2.

- cos x ≥ 0 on [0, π/2] (area A₁ above the axis),
- cos x ≤ 0 on [π/2, 3π/2] (area A₂ below the axis),
- cos x ≥ 0 on [3π/2, 2π] (area A₃ above the axis).

![Graph of y = cos x from 0 to 2π, with the parts above the x-axis (areas 1 and 1) shaded blue and the part below (area 2) shaded red](diagrams/c12-maths/ch08-ex4-cos.svg)

A₁ = ∫₀^(π/2) cos x dx = [sin x] from 0 to π/2 = 1 − 0 = 1

A₂ = |∫ from π/2 to 3π/2 of cos x dx| = |sin(3π/2) − sin(π/2)| = |−1 − 1| = 2

A₃ = ∫ from 3π/2 to 2π of cos x dx = sin 2π − sin(3π/2) = 0 − (−1) = 1

Required area = A₁ + A₂ + A₃ = 1 + 2 + 1 = **4 square units**.

(Directly, ∫₀^(2π) cos x dx = 0, which shows again why the pieces must be taken separately.)

*Now try the Miscellaneous Exercise (solutions below).*

## Summary

- The area of the region bounded by the curve **y = f(x)**, the **x-axis** and the lines **x = a** and **x = b** (b > a) is
  **Area = ∫ₐᵇ y dx = ∫ₐᵇ f(x) dx** (for a curve on or above the x-axis).
- The area of the region bounded by the curve **x = φ(y)**, the **y-axis** and the lines **y = c** and **y = d** (d > c) is
  **Area = ∫ x dy = ∫ φ(y) dy, from y = c to y = d** (for a curve on or to the right of the y-axis).
- If the curve is below the x-axis, take the absolute value of the integral; if it crosses the axis, split the region at the crossing points and add the absolute values of the pieces.

**Historical note (in brief).** The idea behind integration is very old. The Greek mathematicians **Eudoxus** (about 440 B.C.) and **Archimedes** (about 300 B.C.) found areas and volumes by the **method of exhaustion**: they filled a curved region with more and more simple pieces whose total area could be computed, which is the same idea as adding thin strips. In the 17th century, after work by Kepler, Cavalieri, Fermat, Descartes, Wallis and others, **Newton** and **Leibnitz** independently built calculus and saw that integration (finding areas) and differentiation (finding slopes) are inverse processes, the fundamental theorem of calculus. The symbol ∫, a long "S" for *summa* (sum), is due to Leibnitz. The modern, rigorous treatment of the integral through limits was given by **A. L. Cauchy** in the early 19th century.

## Key formulas

| Situation | Area |
|---|---|
| y = f(x) ≥ 0, x-axis, x = a to x = b | ∫ₐᵇ f(x) dx |
| x = g(y) ≥ 0, y-axis, y = c to y = d | ∫ g(y) dy, y from c to d |
| curve below the x-axis on [a, b] | │∫ₐᵇ f(x) dx│ |
| curve crosses the x-axis at c | │∫ₐᶜ f(x) dx│ + │∫ (c to b) f(x) dx│ |
| circle x² + y² = a² | πa² (first quadrant: πa²/4) |
| ellipse x²/a² + y²/b² = 1 | πab (first quadrant: πab/4) |
| standard integral | ∫ √(a² − x²) dx = (x/2)√(a² − x²) + (a²/2) sin⁻¹(x/a) + C |
| useful values | ∫₀ᵃ √(a² − x²) dx = πa²/4; ∫₀^π sin x dx = 2; ∫₀^(π/2) cos x dx = 1 |

## Common mistakes

- Integrating straight across a point where the curve crosses the x-axis. For y = x³ from −2 to 1 this gives −15/4 instead of the true area 17/4.
- Giving a negative number as an area. An area is always positive; take the absolute value of each negative piece.
- Forgetting to multiply by 4 (or 2) after using symmetry, or using symmetry when the region is **not** symmetric.
- Mixing up a and b in an ellipse: for x²/4 + y²/9 = 1, a = 2 (along x) and b = 3 (along y); the area is still πab = 6π.
- Using the wrong variable: if a region is bounded by the **y-axis** and horizontal lines y = c, y = d, integrate x = g(y) with respect to y.
- Writing ∫₀ᵃ √(a² − x²) dx = a²π/2. The correct value is πa²/4 (because sin⁻¹1 = π/2 and there is a factor a²/2).
- Leaving out the units. Write "square units" (or cm², m² when the data have units).

## NCERT exercise solutions

### Exercise 8.1

**1.** Find the area of the region bounded by the ellipse x²/16 + y²/9 = 1.

*Solution.* Here a² = 16 and b² = 9, so a = 4, b = 3. The ellipse meets the axes at (±4, 0) and (0, ±3) and is symmetric about both axes, so

area = 4 × (area in the first quadrant).

In the first quadrant y = (3/4)√(16 − x²), 0 ≤ x ≤ 4.

![Left: ellipse x²/16 + y²/9 = 1 through (±4, 0), (0, ±3). Right: ellipse x²/4 + y²/9 = 1 through (±2, 0), (0, ±3). The first-quadrant part is shaded darker in each](diagrams/c12-maths/ch08-ex81-ellipses.svg)

Area = 4 ∫₀⁴ (3/4)√(16 − x²) dx = 3 ∫₀⁴ √(16 − x²) dx

= 3 [(x/2)√(16 − x²) + (16/2) sin⁻¹(x/4)] from 0 to 4

= 3 [(0 + 8 sin⁻¹1) − (0 + 8 sin⁻¹0)] = 3 × 8 × (π/2) = **12π square units**.

(Check: πab = π × 4 × 3 = 12π ✔.)

**2.** Find the area of the region bounded by the ellipse x²/4 + y²/9 = 1.

*Solution.* Here a = 2 (along the x-axis) and b = 3 (along the y-axis). The ellipse meets the axes at (±2, 0) and (0, ±3) and is symmetric about both axes (see the right panel of the figure above).

From the equation, y²/9 = 1 − x²/4 = (4 − x²)/4, so in the first quadrant y = (3/2)√(4 − x²), 0 ≤ x ≤ 2.

Area = 4 ∫₀² (3/2)√(4 − x²) dx = 6 ∫₀² √(4 − x²) dx

= 6 [(x/2)√(4 − x²) + (4/2) sin⁻¹(x/2)] from 0 to 2

= 6 [(0 + 2 × π/2) − 0] = 6π.

**Area = 6π square units.** (Check: πab = π × 2 × 3 = 6π ✔.)

**3.** Choose the correct answer. The area lying in the first quadrant and bounded by the circle x² + y² = 4 and the lines x = 0 and x = 2 is
(A) π (B) π/2 (C) π/3 (D) π/4

*Solution.* The circle has centre O and radius 2. In the first quadrant y = √(4 − x²), and the region runs from x = 0 to x = 2; it is a quarter of the disc.

![Left: quarter disc of x² + y² = 4 in the first quadrant, area π. Right: region between the y-axis and the parabola y² = 4x from y = 0 to y = 3, area 9/4](diagrams/c12-maths/ch08-ex81-q3-q4.svg)

Area = ∫₀² √(4 − x²) dx = [(x/2)√(4 − x²) + 2 sin⁻¹(x/2)] from 0 to 2 = (0 + 2 × π/2) − 0 = π.

(Check: ¼ × π × 2² = π ✔.) **Answer: (A) π.**

**4.** Choose the correct answer. The area of the region bounded by the curve y² = 4x, the y-axis and the line y = 3 is
(A) 2 (B) 9/4 (C) 9/3 (D) 9/2

*Solution.* The parabola y² = 4x has its vertex at O and opens to the right. The region is bounded on the left by the y-axis, on the right by the parabola and above by y = 3; below, it ends at O (y = 0). It is easiest to use **horizontal strips**: on the parabola x = y²/4, and y runs from 0 to 3. The line y = 3 meets the parabola at (9/4, 3).

Area = ∫₀³ x dy = ∫₀³ (y²/4) dy = [y³/12] from 0 to 3 = 27/12 = **9/4**.

**Answer: (B) 9/4.**

### Miscellaneous Exercise on Chapter 8

**1.** Find the area under the given curves and given lines:
(i) y = x², x = 1, x = 2 and the x-axis
(ii) y = x⁴, x = 1, x = 5 and the x-axis

*Solution.* Both curves are on or above the x-axis (an even power is never negative), so the area is just the integral.

![Left: region under y = x² from x = 1 to x = 2, area 7/3. Right: region under y = x⁴ from x = 1 to x = 5, area 3124/5](diagrams/c12-maths/ch08-misc-q1.svg)

(i) Area = ∫₁² x² dx = [x³/3] from 1 to 2 = 8/3 − 1/3 = **7/3 square units**.

(ii) Area = ∫₁⁵ x⁴ dx = [x⁵/5] from 1 to 5 = 3125/5 − 1/5 = **3124/5 square units** (= 624.8).

**2.** Sketch the graph of y = |x + 3| and evaluate ∫ from −6 to 0 of |x + 3| dx.

*Solution.* By the definition of modulus,

|x + 3| = x + 3 when x + 3 ≥ 0, that is x ≥ −3; and |x + 3| = −(x + 3) when x < −3.

So the graph is made of two straight lines that meet at (−3, 0) and form a "V". A table of values:

| x | −6 | −5 | −4 | −3 | −2 | −1 | 0 |
|---|---|---|---|---|---|---|---|
| y = │x + 3│ | 3 | 2 | 1 | 0 | 1 | 2 | 3 |

![Graph of y = |x + 3|, a V shape with vertex (−3, 0) passing through (−6, 3) and (0, 3); the two shaded triangles from x = −6 to x = 0 each have area 9/2](diagrams/c12-maths/ch08-misc-q2-modulus.svg)

Split the integral at x = −3:

∫ from −6 to 0 of |x + 3| dx = ∫ from −6 to −3 of −(x + 3) dx + ∫ from −3 to 0 of (x + 3) dx

First part: −[(x + 3)²/2] from −6 to −3 = −[0 − 9/2] = 9/2.

Second part: [(x + 3)²/2] from −3 to 0 = 9/2 − 0 = 9/2.

**∫ from −6 to 0 of |x + 3| dx = 9/2 + 9/2 = 9.** (This is the area of the two shaded triangles, each with base 3 and height 3.)

**3.** Find the area bounded by the curve y = sin x between x = 0 and x = 2π.

*Solution.* On [0, π], sin x ≥ 0 (curve above the x-axis); on [π, 2π], sin x ≤ 0 (curve below the axis).

![Graph of y = sin x from 0 to 2π: the arch from 0 to π above the axis (area 2) and the arch from π to 2π below the axis (area 2)](diagrams/c12-maths/ch08-misc-q3-sin.svg)

A₁ = ∫₀^π sin x dx = [−cos x] from 0 to π = −cos π + cos 0 = 1 + 1 = 2.

A₂ = |∫ from π to 2π of sin x dx| = |[−cos x] from π to 2π| = |−cos 2π + cos π| = |−1 − 1| = 2.

Required area = A₁ + A₂ = **4 square units**. (Note ∫₀^(2π) sin x dx = 0, which is not the area.)

**4.** Choose the correct answer. The area bounded by the curve y = x³, the x-axis and the ordinates x = −2 and x = 1 is
(A) −9 (B) −15/4 (C) 15/4 (D) 17/4

*Solution.* x³ < 0 for x < 0 and x³ > 0 for x > 0, so the curve crosses the x-axis at x = 0. Split there.

![Left: y = x³ from x = −2 to x = 1, area 4 below the axis and 1/4 above. Right: y = x|x| from x = −1 to x = 1, area 1/3 below and 1/3 above](diagrams/c12-maths/ch08-misc-q4-q5.svg)

∫ from −2 to 0 of x³ dx = [x⁴/4] from −2 to 0 = 0 − 16/4 = −4, so this part has area 4.

∫₀¹ x³ dx = [x⁴/4] from 0 to 1 = 1/4.

Area = 4 + 1/4 = **17/4**. **Answer: (D).**

(Option (B), −15/4, is what you get by integrating straight from −2 to 1; it is negative and cannot be an area.)

**5.** Choose the correct answer. The area bounded by the curve y = x|x|, the x-axis and the ordinates x = −1 and x = 1 is given by
(A) 0 (B) 1/3 (C) 2/3 (D) 4/3
[Hint: y = x² if x > 0 and y = −x² if x < 0.]

*Solution.* For x ≥ 0, |x| = x, so y = x² (above the axis). For x < 0, |x| = −x, so y = −x² (below the axis). See the right panel of the figure above.

Part below the axis: ∫ from −1 to 0 of (−x²) dx = −[x³/3] from −1 to 0 = −[0 − (−1/3)] = −1/3, so its area is 1/3.

Part above the axis: ∫₀¹ x² dx = 1/3.

Area = 1/3 + 1/3 = **2/3**. **Answer: (C).**

(x|x| is an odd function, so ∫ from −1 to 1 of x|x| dx = 0, which is option (A) and is wrong as an area.)

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** Using integration, find the area of the region bounded by the curve y = x² − 4x and the x-axis.

::: solve
Step: The curve meets the x-axis where x² − 4x = x(x − 4) = 0, that is at x = 0 and x = 4.
Step: For 0 < x < 4, x > 0 and x − 4 < 0, so y < 0: the region lies below the x-axis.
Step: ∫₀⁴ (x² − 4x) dx = [x³/3 − 2x²] from 0 to 4 = 64/3 − 32 = −32/3.
Step: The area is the numerical value: |−32/3| = 32/3 square units.
Answer: The parabola y = x² − 4x = x(x − 4) cuts the x-axis at x = 0 and x = 4, and between these points y is negative, so the bounded region lies entirely below the x-axis. Using vertical strips, ∫₀⁴ (x² − 4x) dx = [x³/3 − 2x²] from 0 to 4 = 64/3 − 32 = −32/3. The integral is negative only because the region is below the axis; an area is always positive, so we take its numerical value. The required area is 32/3 square units.
:::

**Q2.** Find the area of the region in the first quadrant bounded by the parabola x² = 4y, the y-axis and the lines y = 1 and y = 4.

::: solve
Step: The region is bounded by the y-axis and horizontal lines, so use horizontal strips of area x dy.
Step: In the first quadrant x ≥ 0, so x² = 4y gives x = 2√y; y runs from 1 to 4.
Step: Area = ∫₁⁴ 2√y dy = 2 × (2/3)[y^(3/2)] from 1 to 4 = (4/3)(8 − 1).
Step: Area = 28/3 square units.
Answer: The parabola x² = 4y opens upwards with vertex O. The region lies between the y-axis (x = 0) and the parabola, from y = 1 to y = 4, so horizontal strips are natural: a strip at height y has length x = 2√y (first quadrant) and thickness dy. Hence the area is ∫₁⁴ 2√y dy = (4/3)[y^(3/2)] from 1 to 4 = (4/3)(4^(3/2) − 1) = (4/3)(8 − 1) = 28/3 square units.
:::

### Long answer question (5 marks)

**Q3.** Using integration, find the area of the region enclosed by the ellipse 4x² + 9y² = 36. Also find the area of the part of this region that lies in the first quadrant, and check your answer with the formula πab.

::: solve
Step: Divide by 36: x²/9 + y²/4 = 1, so a = 3 (along x) and b = 2 (along y); the ellipse meets the axes at (±3, 0), (0, ±2).
Step: In the first quadrant y = (2/3)√(9 − x²), 0 ≤ x ≤ 3. By symmetry in both axes, total area = 4 × first-quadrant area.
Step: First-quadrant area = (2/3)∫₀³ √(9 − x²) dx = (2/3)[(x/2)√(9 − x²) + (9/2) sin⁻¹(x/3)] from 0 to 3.
Step: = (2/3)(9/2)(π/2) = 3π/2. Total area = 4 × 3π/2 = 6π.
Step: Check: πab = π × 3 × 2 = 6π, which agrees.
Answer: Dividing 4x² + 9y² = 36 by 36 puts the ellipse in standard form x²/9 + y²/4 = 1. So a = 3 and b = 2: the ellipse has centre O and meets the axes at (±3, 0) and (0, ±2). It is symmetric about both coordinate axes, so its area is four times the area of the part in the first quadrant.
Answer: In the first quadrant y ≥ 0, so y² = (4/9)(9 − x²) gives y = (2/3)√(9 − x²) for 0 ≤ x ≤ 3. Using vertical strips, the first-quadrant area is (2/3)∫₀³ √(9 − x²) dx = (2/3)[(x/2)√(9 − x²) + (9/2) sin⁻¹(x/3)] from 0 to 3 = (2/3)[(0 + (9/2)(π/2)) − 0] = (2/3)(9π/4) = 3π/2 square units.
Answer: Hence the area enclosed by the whole ellipse is 4 × 3π/2 = 6π square units (about 18.85 square units), and the part in the first quadrant has area 3π/2 square units. As a check, the general result of Example 2 gives the area of x²/a² + y²/b² = 1 as πab = π × 3 × 2 = 6π, which matches. Horizontal strips, with x = (3/2)√(4 − y²) and y from 0 to 2, give the same answer.
:::

## Practice questions

1. (1 mark) Find the area bounded by the line y = 2x, the x-axis and the ordinates x = 0 and x = 3.
2. (1 mark) Write the area of the region bounded by y = cos x, the x-axis and the lines x = 0 and x = π/2.
3. (2 marks) Find the area of the region bounded by y = √x, the x-axis and the lines x = 0 and x = 4.
4. (2 marks) Find the area of the region bounded by the curve x = y², the y-axis and the lines y = 1 and y = 2.
5. (2 marks) Find the area bounded by y = |x|, the x-axis and the lines x = −2 and x = 1.
6. (3 marks) Find the area of the region bounded by y = x² − 1, the x-axis and the lines x = 0 and x = 2.
7. (3 marks) Using integration, find the area of the region in the first quadrant enclosed by the circle x² + y² = 9.
8. (3 marks) Find the area bounded by the curve y = x³ − x and the x-axis between x = −1 and x = 1.
9. (5 marks) Using integration, find the area of the ellipse x²/36 + y²/16 = 1.
10. (Case-based, 4 marks) A resort is building a swimming pool whose boundary, in metres, is the ellipse x²/100 + y²/25 = 1, with the origin at the centre of the pool.
(a) Write y as a function of x for the part of the boundary in the first quadrant. (1)
(b) Write the integral that gives the area of the pool. (1)
(c) Find the area of the pool, and the cost of tiling its floor at ₹200 per m² (take π = 3.1416). (2)

### Answers

1. Area = ∫₀³ 2x dx = [x²] from 0 to 3 = **9 square units**.
2. ∫₀^(π/2) cos x dx = [sin x] from 0 to π/2 = **1 square unit**.
3. ∫₀⁴ √x dx = (2/3)[x^(3/2)] from 0 to 4 = (2/3)(8) = **16/3 square units**.
4. Horizontal strips: ∫₁² y² dy = [y³/3] from 1 to 2 = 8/3 − 1/3 = **7/3 square units**.
5. ∫ from −2 to 0 of (−x) dx + ∫₀¹ x dx = 2 + 1/2 = **5/2 square units**.
6. The curve cuts the x-axis at x = 1 and is below it on (0, 1). ∫₀¹ (x² − 1) dx = 1/3 − 1 = −2/3, area 2/3; ∫₁² (x² − 1) dx = (8/3 − 2) − (1/3 − 1) = 4/3. Total = 2/3 + 4/3 = **2 square units**.
7. ∫₀³ √(9 − x²) dx = [(x/2)√(9 − x²) + (9/2) sin⁻¹(x/3)] from 0 to 3 = (9/2)(π/2) = **9π/4 square units**.
8. y = x(x − 1)(x + 1) is positive on (−1, 0) and negative on (0, 1). ∫ from −1 to 0 of (x³ − x) dx = 1/4 and ∫₀¹ (x³ − x) dx = −1/4. Area = 1/4 + 1/4 = **1/2 square unit**.
9. a = 6, b = 4; first quadrant y = (2/3)√(36 − x²). Area = 4 × (2/3)∫₀⁶ √(36 − x²) dx = (8/3)[(x/2)√(36 − x²) + 18 sin⁻¹(x/6)] from 0 to 6 = (8/3)(18)(π/2) = **24π square units** (= πab ✔).
10. (a) **y = (1/2)√(100 − x²)**, 0 ≤ x ≤ 10. (b) **Area = 4 ∫₀¹⁰ (1/2)√(100 − x²) dx**. (c) = 2[(x/2)√(100 − x²) + 50 sin⁻¹(x/10)] from 0 to 10 = 2 × 50 × π/2 = **50π m² ≈ 157.08 m²**; cost = 157.08 × 200 ≈ **₹31,416**.
