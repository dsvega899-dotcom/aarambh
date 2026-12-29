---
title: Three Dimensional Geometry
chapter: 11
summary: Direction cosines and direction ratios of a line (including a line through two points), the vector and Cartesian equations of a line through a point parallel to a given vector, the angle between two lines, skew lines, and the shortest distance between two skew lines and between two parallel lines. NCERT Class 12 Mathematics, Chapter 11, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Mathematics Part II, Class 12, Chapter 11, current rationalised book), in book order:

- ✅ 11.1 Introduction · link with Class XI coordinates and Chapter 10 vectors · what the chapter studies
- ✅ 11.2 Direction Cosines and Direction Ratios of a Line · direction angles α, β, γ and direction cosines l, m, n of a directed line · two sets of direction cosines for an undirected line · lines not through the origin · direction ratios (direction numbers) · relation l² + m² + n² = 1 · l, m, n from direction ratios
- ✅ 11.2.1 Direction cosines of a line passing through two points · direction ratios x₂ − x₁, y₂ − y₁, z₂ − z₁ · Examples 1–5 · Exercise 11.1
- ✅ 11.3 Equation of a Line in Space · 11.3.1 Equation of a line through a given point and parallel to a given vector b⃗ (vector form r⃗ = a⃗ + λb⃗, parametric form, Cartesian form, form with direction cosines) · Example 6
- ✅ 11.4 Angle between Two Lines · cos θ in terms of direction ratios and direction cosines · sin θ · conditions for perpendicular and parallel lines · vector form · Examples 7–8
- ✅ 11.5 Shortest Distance between Two Lines · skew lines (the room illustration) · line of shortest distance · 11.5.1 Distance between two skew lines (vector and Cartesian forms) · Example 9 · 11.5.2 Distance between parallel lines · Example 10 · Exercise 11.2
- ✅ Miscellaneous Exercise on Chapter 11
- ✅ Summary
- ✅ All NCERT exercise questions solved (Exercise 11.1, Exercise 11.2 and Miscellaneous Exercise on Chapter 11)

> **CBSE 2026-27:** This chapter is part of **Unit IV Vectors and Three-Dimensional Geometry** (**14 marks** for the whole unit, shared with Chapter 10). The syllabus covers: **direction cosines and direction ratios of a line joining two points**; the **Cartesian equation and vector equation of a line**; **skew lines**; the **shortest distance between two lines**; and the **angle between two lines**. In the 2023 rationalisation NCERT removed all the material on **planes** (equations of a plane in its different forms, coplanarity of two lines, angle between two planes, angle between a line and a plane, distance of a point from a plane) and the separate sub-section on the two-point form of a line; these are not in the current book and are not examined.

## 11.1 Introduction

In Class XI you met three-dimensional coordinates: every point of space is described by an ordered triple (x, y, z) measured along three mutually perpendicular axes, and you learnt the distance and section formulas for such points. In Chapter 10 you studied vectors, including direction cosines, dot products and cross products.

This chapter puts the two together. Vectors make many results in solid geometry short and clean, so we use both the **vector** form and the **Cartesian** (coordinate) form of each result. We study:

- the **direction cosines** and **direction ratios** of a line, including the line joining two points;
- the **equation of a line** in space;
- the **angle between two lines**;
- **skew lines** and the **shortest distance** between two lines.

## 11.2 Direction Cosines and Direction Ratios of a Line

**Direction cosines of a directed line.** In Chapter 10 a vector OP⃗ made angles with the axes, and their cosines were its direction cosines. The same idea applies to a line.

Suppose a line L passes through the origin O, and we choose a direction along it. Let it make angles **α, β, γ** with the positive x-, y- and z-axes. These are its **direction angles**, and

**l = cos α, m = cos β, n = cos γ**

are the **direction cosines** of the directed line L.

![A line through O making angles α, β, γ with the positive x-, y- and z-axes; P(x, y, z) is a point on it at distance r from O, so x = l r, y = m r, z = n r](diagrams/c12-maths/ch11-direction-angles.svg)

**Reversing the direction.** If we choose the opposite direction along L, the angles become π − α, π − β, π − γ, and the cosines change sign. So the direction cosines become **−l, −m, −n**.

So a line on which no direction has been chosen has **two sets** of direction cosines, (l, m, n) and (−l, −m, −n). To have a single set, we must fix the direction of the line.

**Lines not through the origin.** If a line does not pass through the origin, draw the line through O parallel to it. Parallel lines (with the same direction chosen) make the same angles with the axes, so they have the same direction cosines. We take the direction cosines of the given line to be those of this parallel line through O.

> **Remark:** Parallel lines have the same set of direction cosines (or the negatives of it).

**Direction ratios.** Any three numbers **a, b, c proportional to the direction cosines** l, m, n are called **direction ratios** of the line. So if a, b, c are direction ratios, then a = λl, b = λm, c = λn for some non-zero λ.

> **Note:** Some authors call direction ratios **direction numbers**. A line has infinitely many sets of direction ratios (any non-zero multiple of one set is another set), but only two sets of direction cosines (one set once the direction is fixed).

**The relation l² + m² + n² = 1.** Let P(x, y, z) be a point on the line through O, with OP = r. Drop a perpendicular PA from P to the x-axis. In the right triangle OAP, OA = x and ∠POA = α, so x = r cos α = l r. In the same way y = m r and z = n r. Then

x² + y² + z² = r²(l² + m² + n²)

But x² + y² + z² = OP² = r². Dividing by r²:

**l² + m² + n² = 1**

**Direction cosines from direction ratios.** Let a, b, c be direction ratios, so l/a = m/b = n/c = k (say). Then l = ka, m = kb, n = kc, and l² + m² + n² = 1 gives k²(a² + b² + c²) = 1, so k = ±1/√(a² + b² + c²). Therefore

**l = ± a/√(a² + b² + c²), m = ± b/√(a² + b² + c²), n = ± c/√(a² + b² + c²)**

where the **same sign** (+ or −) is taken in all three, according to the direction chosen.

### 11.2.1 Direction cosines of a line passing through two points

A line through two given points is unique, so its direction cosines can be found from the points.

Let P(x₁, y₁, z₁) and Q(x₂, y₂, z₂) be two points, and let the line be directed from P to Q, with direction cosines l, m, n. Draw perpendiculars from P and Q to the xy-plane, and through P draw a line parallel to the x-axis. The angle between PQ and this line is α (the angle of PQ with the x-axis). By looking at the right triangle formed with this parallel line, the horizontal step from P to Q in the x-direction is x₂ − x₁, so

cos α = (x₂ − x₁)/PQ

Similarly cos β = (y₂ − y₁)/PQ and cos γ = (z₂ − z₁)/PQ. Hence the direction cosines of the line segment from P to Q are

**(x₂ − x₁)/PQ, (y₂ − y₁)/PQ, (z₂ − z₁)/PQ**

where PQ = √((x₂ − x₁)² + (y₂ − y₁)² + (z₂ − z₁)²).

In particular, **x₂ − x₁, y₂ − y₁, z₂ − z₁ are direction ratios** of the line joining P and Q. (This is just the vector PQ⃗ = (x₂ − x₁)î + (y₂ − y₁)ĵ + (z₂ − z₁)k̂ of Chapter 10.)

> **Note:** To test whether three points A, B, C are **collinear**, find direction ratios of AB and of BC. If they are proportional, the lines AB and BC are parallel; since they share the point B, A, B, C lie on one line.

**Example 1.** A line makes angles 90°, 60° and 30° with the positive x-, y- and z-axes. Find its direction cosines.

*Solution.* l = cos 90° = 0, m = cos 60° = 1/2, n = cos 30° = √3/2. The direction cosines are **0, 1/2, √3/2**. (Check: 0 + 1/4 + 3/4 = 1.)

**Example 2.** A line has direction ratios 2, −1, −2. Find its direction cosines.

*Solution.* √(a² + b² + c²) = √(4 + 1 + 4) = 3. So the direction cosines are **2/3, −1/3, −2/3** (or, for the opposite direction, −2/3, 1/3, 2/3).

**Example 3.** Find the direction cosines of the line through (−2, 4, −5) and (1, 2, 3).

*Solution.* Direction ratios: 1 − (−2) = 3, 2 − 4 = −2, 3 − (−5) = 8. The distance between the points is √(9 + 4 + 64) = √77. Direction cosines: **3/√77, −2/√77, 8/√77**.

**Example 4.** Find the direction cosines of the x-, y- and z-axes.

*Solution.* The x-axis makes angles 0°, 90°, 90° with the x-, y-, z-axes, so its direction cosines are cos 0°, cos 90°, cos 90° = **1, 0, 0**. Likewise the y-axis has direction cosines **0, 1, 0** and the z-axis has **0, 0, 1**.

**Example 5.** Show that A(2, 3, −4), B(1, −2, 3) and C(3, 8, −11) are collinear.

*Solution.* Direction ratios of AB: 1 − 2, −2 − 3, 3 + 4 = −1, −5, 7.

Direction ratios of BC: 3 − 1, 8 + 2, −11 − 3 = 2, 10, −14.

Since 2/(−1) = 10/(−5) = −14/7 = −2, the direction ratios of BC are −2 times those of AB, so AB ∥ BC. They share the point B, so **A, B and C are collinear**.

## 11.3 Equation of a Line in Space

A line in space is fixed completely if we know

- **one point on it and its direction**, or
- **two points on it**.

The current book develops the first case; the second reduces to it, because the direction of the line through A and B is given by AB⃗.

### 11.3.1 Equation of a line through a given point and parallel to a given vector b⃗

**Vector form.** Let the line pass through the point A with position vector a⃗ and be parallel to the vector b⃗. Let P be any point on the line, with position vector r⃗.

![The line through A (position vector a⃗) parallel to b⃗: for any point P on it, AP⃗ = λb⃗, so r⃗ = a⃗ + λb⃗](diagrams/c12-maths/ch11-line-through-point.svg)

Since P is on the line, AP⃗ is parallel to b⃗, so AP⃗ = λb⃗ for some real number λ. But AP⃗ = OP⃗ − OA⃗ = r⃗ − a⃗. Hence

**r⃗ = a⃗ + λb⃗**

Every value of λ gives a point on the line, and every point of the line comes from some λ. This is the **vector equation of the line**; λ is called a **parameter**.

**Cartesian form.** Let A be (x₁, y₁, z₁), P be (x, y, z), and let b⃗ = aî + bĵ + ck̂, so a, b, c are direction ratios of the line. Substituting r⃗ = xî + yĵ + zk̂ and a⃗ = x₁î + y₁ĵ + z₁k̂ in r⃗ = a⃗ + λb⃗ and comparing components:

**x = x₁ + λa, y = y₁ + λb, z = z₁ + λc**

These are the **parametric equations** of the line. Eliminating λ (each of the three gives λ):

**(x − x₁)/a = (y − y₁)/b = (z − z₁)/c**

This is the **Cartesian equation** of the line through (x₁, y₁, z₁) with direction ratios a, b, c.

**With direction cosines.** If l, m, n are the direction cosines of the line, the Cartesian equation is

**(x − x₁)/l = (y − y₁)/m = (z − z₁)/n**

> **Remarks:**
> - In the Cartesian form, the numbers **under** x, y, z are direction ratios of the line, and the numbers **subtracted from** x, y, z give a point on it. Always make the coefficients of x, y and z equal to 1 before reading them (for example (1 − x)/3 must be written (x − 1)/(−3)).
> - A zero in a denominator means the corresponding numerator is zero: for instance x/1 = y/0 = z/0 means y = 0, z = 0 (the x-axis).
> - If b⃗ is a **unit** vector, then |λ| equals the distance AP, because |AP⃗| = |λ||b⃗| = |λ|.
> - To pass from Cartesian form to vector form: a⃗ = x₁î + y₁ĵ + z₁k̂, b⃗ = aî + bĵ + ck̂; and back again by reading off the components.

**Example 6.** Find the vector and the Cartesian equations of the line through (5, 2, −4) parallel to 3î + 2ĵ − 8k̂.

*Solution.* Here a⃗ = 5î + 2ĵ − 4k̂ and b⃗ = 3î + 2ĵ − 8k̂.

Vector equation: **r⃗ = 5î + 2ĵ − 4k̂ + λ(3î + 2ĵ − 8k̂)**.

Writing r⃗ = xî + yĵ + zk̂: (x − 5)î + (y − 2)ĵ + (z + 4)k̂ = λ(3î + 2ĵ − 8k̂). Eliminating λ:

Cartesian equation: **(x − 5)/3 = (y − 2)/2 = (z + 4)/(−8)**.

## 11.4 Angle between Two Lines

Let L₁ and L₂ be two lines with direction ratios a₁, b₁, c₁ and a₂, b₂, c₂. If they pass through the origin, the angle between them is the angle between the vectors OP⃗ and OQ⃗ along them. If they do not pass through the origin, we draw lines through the origin parallel to them and measure the angle between those. Either way, the angle depends only on the **directions**.

The vectors b⃗₁ = a₁î + b₁ĵ + c₁k̂ and b⃗₂ = a₂î + b₂ĵ + c₂k̂ lie along the lines. By the dot product, the angle θ between the lines satisfies

**cos θ = |a₁a₂ + b₁b₂ + c₁c₂| / (√(a₁² + b₁² + c₁²) √(a₂² + b₂² + c₂²))**

The absolute value gives the **acute** angle between the lines. (Two lines form two pairs of angles, θ and π − θ; we report the acute one.)

Using sin θ = √(1 − cos²θ) and simplifying with Lagrange's identity, one also gets

**sin θ = √((a₁b₂ − a₂b₁)² + (b₁c₂ − b₂c₁)² + (c₁a₂ − c₂a₁)²) / (√(a₁² + b₁² + c₁²) √(a₂² + b₂² + c₂²))**

(the numerator is |b⃗₁ × b⃗₂|, so this is just sin θ = |b⃗₁ × b⃗₂|/(|b⃗₁||b⃗₂|)).

**With direction cosines.** If the lines have direction cosines l₁, m₁, n₁ and l₂, m₂, n₂, the denominators are 1, so

**cos θ = |l₁l₂ + m₁m₂ + n₁n₂|**, and sin θ = √((l₁m₂ − l₂m₁)² + (m₁n₂ − m₂n₁)² + (n₁l₂ − n₂l₁)²).

**Special cases.**

- **Perpendicular lines** (θ = 90°): **a₁a₂ + b₁b₂ + c₁c₂ = 0** (or l₁l₂ + m₁m₂ + n₁n₂ = 0).
- **Parallel lines** (θ = 0): **a₁/a₂ = b₁/b₂ = c₁/c₂** (direction ratios proportional).

**Vector form.** If the lines are r⃗ = a⃗₁ + λb⃗₁ and r⃗ = a⃗₂ + μb⃗₂, the acute angle θ between them is given by

**cos θ = |b⃗₁ · b⃗₂| / (|b⃗₁| |b⃗₂|)**

Only the direction vectors b⃗₁, b⃗₂ matter; the points a⃗₁, a⃗₂ play no part.

**Example 7.** Find the angle between the lines r⃗ = 3î + 2ĵ − 4k̂ + λ(î + 2ĵ + 2k̂) and r⃗ = 5î − 2ĵ + μ(3î + 2ĵ + 6k̂).

*Solution.* b⃗₁ = î + 2ĵ + 2k̂, b⃗₂ = 3î + 2ĵ + 6k̂. b⃗₁ · b⃗₂ = 3 + 4 + 12 = 19, |b⃗₁| = 3, |b⃗₂| = 7.

cos θ = 19/21, so **θ = cos⁻¹(19/21)**.

**Example 8.** Find the angle between the lines (x + 3)/3 = (y − 1)/5 = (z + 3)/4 and (x + 1)/1 = (y − 4)/1 = (z − 5)/2.

*Solution.* Direction ratios: 3, 5, 4 and 1, 1, 2.

cos θ = |3·1 + 5·1 + 4·2| / (√(9 + 25 + 16) √(1 + 1 + 4)) = 16/(√50 √6) = 16/(5√2 · √6) = 16/(10√3) = 8/(5√3) = 8√3/15.

**θ = cos⁻¹(8√3/15).**

## 11.5 Shortest Distance between Two Lines

In a plane, two different lines either **meet** or are **parallel**. In space there is a third possibility.

**Skew lines.** Two lines in space that are **neither parallel nor intersecting** are called **skew lines**. Skew lines do not lie in one plane (they are **non-coplanar**).

Look around a room shaped like a cuboid. Take an edge along the ceiling on one side and an edge along the floor on another side, running in a different direction. They are not parallel, and they never meet — one is always above the other.

![A cuboid room: an edge of the ceiling and an edge of the floor running in a different direction are skew lines — not parallel, never meeting and not in one plane](diagrams/c12-maths/ch11-skew-lines-room.svg)

**Angle between skew lines.** It is the angle between two intersecting lines drawn through any point (say the origin) parallel to the two skew lines. So the formula of Section 11.4 still applies.

**Shortest distance.** Of all the segments joining a point of one line to a point of the other, the shortest one is the **shortest distance** between the lines. For two skew lines, this shortest segment PQ is **perpendicular to both lines**; the line PQ is called the **line of shortest distance**.

- If two lines **intersect**, the shortest distance between them is **0**.
- If two lines are **parallel**, the shortest distance is the perpendicular distance between them.

### 11.5.1 Distance between two skew lines

Let the skew lines be

l₁: r⃗ = a⃗₁ + λb⃗₁ and l₂: r⃗ = a⃗₂ + μb⃗₂.

Let S (position vector a⃗₁) be on l₁ and T (position vector a⃗₂) be on l₂, so ST⃗ = a⃗₂ − a⃗₁. Let PQ be the common perpendicular, with P on l₁ and Q on l₂.

![Two skew lines l₁ (through S, direction b⃗₁) and l₂ (through T, direction b⃗₂); PQ is perpendicular to both and its length d is the shortest distance; ST⃗ = a⃗₂ − a⃗₁](diagrams/c12-maths/ch11-shortest-distance.svg)

PQ⃗ is perpendicular to both b⃗₁ and b⃗₂, so it is parallel to b⃗₁ × b⃗₂. The unit vector along it is

n̂ = (b⃗₁ × b⃗₂)/|b⃗₁ × b⃗₂|.

The shortest distance d = PQ is the length of the projection of ST⃗ on this common perpendicular. (Moving from S to T, the only part of the trip that is not along l₁ or l₂ is the part along n̂.) So d = |ST⃗ · n̂|, that is,

**d = |(b⃗₁ × b⃗₂) · (a⃗₂ − a⃗₁)| / |b⃗₁ × b⃗₂|**

**Cartesian form.** For the lines

l₁: (x − x₁)/a₁ = (y − y₁)/b₁ = (z − z₁)/c₁ and l₂: (x − x₂)/a₂ = (y − y₂)/b₂ = (z − z₂)/c₂,

the shortest distance is

```
    | x₂ − x₁   y₂ − y₁   z₂ − z₁ |
    |   a₁        b₁        c₁    |
    |   a₂        b₂        c₂    |
d = ─────────────────────────────────────────────────────────────── (take the absolute value)
    √((b₁c₂ − b₂c₁)² + (c₁a₂ − c₂a₁)² + (a₁b₂ − a₂b₁)²)
```

The determinant in the numerator is exactly (a⃗₂ − a⃗₁) · (b⃗₁ × b⃗₂) written in components, and the denominator is |b⃗₁ × b⃗₂|.

> **Note:** If this numerator is 0 (and the lines are not parallel), then d = 0 and the lines **intersect**. So the formula also tests whether two lines meet.

**Example 9.** Find the shortest distance between l₁: r⃗ = î + ĵ + λ(2î − ĵ + k̂) and l₂: r⃗ = 2î + ĵ − k̂ + μ(3î − 5ĵ + 2k̂).

*Solution.* a⃗₁ = î + ĵ, b⃗₁ = 2î − ĵ + k̂, a⃗₂ = 2î + ĵ − k̂, b⃗₂ = 3î − 5ĵ + 2k̂.

a⃗₂ − a⃗₁ = î + 0ĵ − k̂.

```
            | î    ĵ   k̂ |
b⃗₁ × b⃗₂ =  | 2   −1   1 |   = î(−2 + 5) − ĵ(4 − 3) + k̂(−10 + 3) = 3î − ĵ − 7k̂
            | 3   −5   2 |
```

|b⃗₁ × b⃗₂| = √(9 + 1 + 49) = √59, and (b⃗₁ × b⃗₂) · (a⃗₂ − a⃗₁) = 3 + 0 + 7 = 10.

**d = 10/√59 units.**

### 11.5.2 Distance between parallel lines

If l₁ and l₂ are parallel, they have a common direction b⃗:

l₁: r⃗ = a⃗₁ + λb⃗ and l₂: r⃗ = a⃗₂ + μb⃗.

Here b⃗₁ × b⃗₂ = 0⃗, so the formula of 11.5.1 cannot be used. Instead, let S (a⃗₁) be on l₁ and T (a⃗₂) on l₂, and let N be the foot of the perpendicular from T to l₁. If θ is the angle between ST⃗ and b⃗, then the distance is d = TN = |ST⃗| sin θ.

![Two parallel lines l₁ and l₂ with common direction b⃗; S on l₁ and T on l₂; TN ⊥ l₁ has length d = |ST⃗| sin θ](diagrams/c12-maths/ch11-parallel-lines.svg)

Now |b⃗ × ST⃗| = |b⃗||ST⃗| sin θ = |b⃗| d. Therefore

**d = |b⃗ × (a⃗₂ − a⃗₁)| / |b⃗|**

**Example 10.** Find the distance between the parallel lines l₁: r⃗ = î + 2ĵ − 4k̂ + λ(2î + 3ĵ + 6k̂) and l₂: r⃗ = 3î + 3ĵ − 5k̂ + μ(2î + 3ĵ + 6k̂).

*Solution.* b⃗ = 2î + 3ĵ + 6k̂, |b⃗| = 7. a⃗₂ − a⃗₁ = 2î + ĵ − k̂.

```
                   | î   ĵ    k̂ |
b⃗ × (a⃗₂ − a⃗₁) =  | 2   3    6 |   = î(−3 − 6) − ĵ(−2 − 12) + k̂(2 − 6) = −9î + 14ĵ − 4k̂
                   | 2   1   −1 |
```

|b⃗ × (a⃗₂ − a⃗₁)| = √(81 + 196 + 16) = √293.

**d = √293/7 units.**

## Summary

- The **direction cosines** of a line are the cosines of the angles it makes with the positive coordinate axes.
- If l, m, n are the direction cosines of a line, then **l² + m² + n² = 1**.
- The direction cosines of the line joining P(x₁, y₁, z₁) and Q(x₂, y₂, z₂) are (x₂ − x₁)/PQ, (y₂ − y₁)/PQ, (z₂ − z₁)/PQ, where PQ = √((x₂ − x₁)² + (y₂ − y₁)² + (z₂ − z₁)²).
- **Direction ratios** are any three numbers proportional to the direction cosines of a line.
- If a, b, c are direction ratios of a line, its direction cosines are ±a/√(a² + b² + c²), ±b/√(a² + b² + c²), ±c/√(a² + b² + c²) (same sign throughout).
- **Skew lines** are lines in space that are neither parallel nor intersecting; they lie in different planes.
- The **angle between skew lines** is the angle between two intersecting lines drawn through any point (preferably the origin) parallel to each of them.
- If l₁, m₁, n₁ and l₂, m₂, n₂ are the direction cosines of two lines and θ is the acute angle between them, then cos θ = |l₁l₂ + m₁m₂ + n₁n₂|.
- If a₁, b₁, c₁ and a₂, b₂, c₂ are direction ratios of two lines and θ is the acute angle between them, then cos θ = |a₁a₂ + b₁b₂ + c₁c₂| / (√(a₁² + b₁² + c₁²) √(a₂² + b₂² + c₂²)).
- The vector equation of the line through the point with position vector a⃗ and parallel to b⃗ is r⃗ = a⃗ + λb⃗.
- The equation of the line through (x₁, y₁, z₁) with direction cosines l, m, n is (x − x₁)/l = (y − y₁)/m = (z − z₁)/n (and with direction ratios a, b, c, (x − x₁)/a = (y − y₁)/b = (z − z₁)/c).
- If r⃗ = a⃗₁ + λb⃗₁ and r⃗ = a⃗₂ + μb⃗₂ are two lines, the acute angle θ between them is given by cos θ = |b⃗₁ · b⃗₂|/(|b⃗₁||b⃗₂|).
- The shortest distance between the skew lines r⃗ = a⃗₁ + λb⃗₁ and r⃗ = a⃗₂ + μb⃗₂ is |(b⃗₁ × b⃗₂) · (a⃗₂ − a⃗₁)|/|b⃗₁ × b⃗₂|; in Cartesian form it is the absolute value of the 3 × 3 determinant above divided by √((b₁c₂ − b₂c₁)² + (c₁a₂ − c₂a₁)² + (a₁b₂ − a₂b₁)²).
- The distance between the parallel lines r⃗ = a⃗₁ + λb⃗ and r⃗ = a⃗₂ + μb⃗ is |b⃗ × (a⃗₂ − a⃗₁)|/|b⃗|.

## Key formulas

| Idea | Formula or rule |
|---|---|
| Direction cosines | l = cos α, m = cos β, n = cos γ; l² + m² + n² = 1 |
| From direction ratios a, b, c | l = ±a/√(a² + b² + c²), and so on (same sign) |
| Line through two points | direction ratios x₂ − x₁, y₂ − y₁, z₂ − z₁ |
| Collinear points A, B, C | direction ratios of AB and BC proportional |
| Line: vector form | r⃗ = a⃗ + λb⃗ |
| Line: Cartesian form | (x − x₁)/a = (y − y₁)/b = (z − z₁)/c |
| Line: parametric form | x = x₁ + λa, y = y₁ + λb, z = z₁ + λc |
| Angle between lines | cos θ = │a₁a₂ + b₁b₂ + c₁c₂│/(√(a₁² + b₁² + c₁²)√(a₂² + b₂² + c₂²)) = │b⃗₁ · b⃗₂│/(│b⃗₁││b⃗₂│) |
| Perpendicular lines | a₁a₂ + b₁b₂ + c₁c₂ = 0 |
| Parallel lines | a₁/a₂ = b₁/b₂ = c₁/c₂ |
| Shortest distance (skew) | d = │(b⃗₁ × b⃗₂) · (a⃗₂ − a⃗₁)│/│b⃗₁ × b⃗₂│ |
| Lines intersect | (b⃗₁ × b⃗₂) · (a⃗₂ − a⃗₁) = 0 (and not parallel) |
| Distance (parallel lines) | d = │b⃗ × (a⃗₂ − a⃗₁)│/│b⃗│ |

## Common mistakes

- Reading direction ratios before making the coefficients of x, y, z equal to 1: (1 − x)/3 = (7y − 14)/(2p) must first become (x − 1)/(−3) = (y − 2)/(2p/7).
- Reading the point with the wrong sign: (x + 3)/3 passes through x = −3, not x = 3.
- Using a⃗₁ or a⃗₂ (points) instead of b⃗₁, b⃗₂ (directions) in the angle formula.
- Forgetting the absolute value in the shortest-distance formula and giving a negative distance.
- Using the skew-line formula for parallel lines: there b⃗₁ × b⃗₂ = 0⃗ and the formula breaks down; use |b⃗ × (a⃗₂ − a⃗₁)|/|b⃗|.
- Thinking that direction ratios must satisfy a² + b² + c² = 1; only direction cosines do.
- Mixing signs when converting direction ratios to direction cosines: the same sign must be used for all three.

## NCERT exercise solutions

### Exercise 11.1

**1.** A line makes angles 90°, 135° and 45° with the x-, y- and z-axes respectively. Find its direction cosines.

*Solution.* l = cos 90° = 0, m = cos 135° = −1/√2, n = cos 45° = 1/√2.

**Direction cosines: 0, −1/√2, 1/√2.** (Check: 0 + 1/2 + 1/2 = 1.)

**2.** Find the direction cosines of a line that makes equal angles with the coordinate axes.

*Solution.* Let the angle with each axis be α, so l = m = n = cos α. Then l² + m² + n² = 1 gives 3cos²α = 1, so cos α = ±1/√3.

**Direction cosines: 1/√3, 1/√3, 1/√3 or −1/√3, −1/√3, −1/√3** (that is, ±(1/√3, 1/√3, 1/√3)).

**3.** A line has direction ratios −18, 12, −4. What are its direction cosines?

*Solution.* √((−18)² + 12² + (−4)²) = √(324 + 144 + 16) = √484 = 22.

Direction cosines: −18/22, 12/22, −4/22, that is **−9/11, 6/11, −2/11** (or 9/11, −6/11, 2/11 for the opposite direction).

**4.** Show that the points (2, 3, 4), (−1, −2, 1) and (5, 8, 7) are collinear.

*Solution.* Call them A, B, C.

Direction ratios of AB: −1 − 2, −2 − 3, 1 − 4 = −3, −5, −3.

Direction ratios of BC: 5 + 1, 8 + 2, 7 − 1 = 6, 10, 6.

Since 6/(−3) = 10/(−5) = 6/(−3) = −2, the direction ratios are proportional, so AB ∥ BC. As B is common, **A, B, C are collinear**.

**5.** Find the direction cosines of the sides of the triangle with vertices (3, 5, −4), (−1, 1, 2) and (−5, −5, −2).

*Solution.* Let A(3, 5, −4), B(−1, 1, 2), C(−5, −5, −2).

**Side AB:** direction ratios −1 − 3, 1 − 5, 2 + 4 = −4, −4, 6. AB = √(16 + 16 + 36) = √68 = 2√17. Direction cosines: −4/(2√17), −4/(2√17), 6/(2√17) = **−2/√17, −2/√17, 3/√17**.

**Side BC:** direction ratios −5 + 1, −5 − 1, −2 − 2 = −4, −6, −4. BC = √(16 + 36 + 16) = √68 = 2√17. Direction cosines: **−2/√17, −3/√17, −2/√17**.

**Side CA:** direction ratios 3 + 5, 5 + 5, −4 + 2 = 8, 10, −2. CA = √(64 + 100 + 4) = √168 = 2√42. Direction cosines: **4/√42, 5/√42, −1/√42**.

(Each side directed as written; reversing a side changes all three signs.)

### Exercise 11.2

**1.** Show that the three lines with direction cosines (12/13, −3/13, −4/13), (4/13, 12/13, 3/13) and (3/13, −4/13, 12/13) are mutually perpendicular.

*Solution.* Two lines are perpendicular when l₁l₂ + m₁m₂ + n₁n₂ = 0.

Lines 1 and 2: (12·4 + (−3)·12 + (−4)·3)/169 = (48 − 36 − 12)/169 = 0.

Lines 2 and 3: (4·3 + 12·(−4) + 3·12)/169 = (12 − 48 + 36)/169 = 0.

Lines 1 and 3: (12·3 + (−3)(−4) + (−4)·12)/169 = (36 + 12 − 48)/169 = 0.

All three sums are 0, so **the lines are mutually perpendicular**.

**2.** Show that the line through (1, −1, 2) and (3, 4, −2) is perpendicular to the line through (0, 3, 2) and (3, 5, 6).

*Solution.* Direction ratios of the first line: 3 − 1, 4 + 1, −2 − 2 = 2, 5, −4. Of the second: 3 − 0, 5 − 3, 6 − 2 = 3, 2, 4.

a₁a₂ + b₁b₂ + c₁c₂ = 6 + 10 − 16 = 0, so **the lines are perpendicular**.

**3.** Show that the line through (4, 7, 8) and (2, 3, 4) is parallel to the line through (−1, −2, 1) and (1, 2, 5).

*Solution.* Direction ratios: 2 − 4, 3 − 7, 4 − 8 = −2, −4, −4; and 1 + 1, 2 + 2, 5 − 1 = 2, 4, 4.

−2/2 = −4/4 = −4/4 = −1, so the direction ratios are proportional and **the lines are parallel**.

**4.** Find the equation of the line through (1, 2, 3) parallel to the vector 3î + 2ĵ − 2k̂.

*Solution.* a⃗ = î + 2ĵ + 3k̂, b⃗ = 3î + 2ĵ − 2k̂.

**r⃗ = î + 2ĵ + 3k̂ + λ(3î + 2ĵ − 2k̂)** (Cartesian form: (x − 1)/3 = (y − 2)/2 = (z − 3)/(−2)).

**5.** Find the vector and Cartesian equations of the line through the point with position vector 2î − ĵ + 4k̂ in the direction î + 2ĵ − k̂.

*Solution.* Vector form: **r⃗ = 2î − ĵ + 4k̂ + λ(î + 2ĵ − k̂)**.

The point is (2, −1, 4) and the direction ratios are 1, 2, −1, so the Cartesian form is **(x − 2)/1 = (y + 1)/2 = (z − 4)/(−1)**.

**6.** Find the Cartesian equation of the line through (−2, 4, −5) parallel to the line (x + 3)/3 = (y − 4)/5 = (z + 8)/6.

*Solution.* Parallel lines have the same direction ratios, here 3, 5, 6. The required line is

**(x + 2)/3 = (y − 4)/5 = (z + 5)/6**.

**7.** The Cartesian equation of a line is (x − 5)/3 = (y + 4)/7 = (z − 6)/2. Write its vector form.

*Solution.* It passes through (5, −4, 6) and has direction ratios 3, 7, 2. So

**r⃗ = 5î − 4ĵ + 6k̂ + λ(3î + 7ĵ + 2k̂)**.

**8.** Find the angle between each pair of lines.

(i) r⃗ = 2î − 5ĵ + k̂ + λ(3î + 2ĵ + 6k̂) and r⃗ = 7î − 6k̂ + μ(î + 2ĵ + 2k̂)

(ii) r⃗ = 3î + ĵ − 2k̂ + λ(î − ĵ − 2k̂) and r⃗ = 2î − ĵ − 56k̂ + μ(3î − 5ĵ − 4k̂)

*Solution.*

(i) b⃗₁ = 3î + 2ĵ + 6k̂, b⃗₂ = î + 2ĵ + 2k̂. b⃗₁ · b⃗₂ = 3 + 4 + 12 = 19, |b⃗₁| = 7, |b⃗₂| = 3.

cos θ = 19/21, so **θ = cos⁻¹(19/21)**.

(ii) b⃗₁ = î − ĵ − 2k̂, b⃗₂ = 3î − 5ĵ − 4k̂. b⃗₁ · b⃗₂ = 3 + 5 + 8 = 16, |b⃗₁| = √6, |b⃗₂| = √50 = 5√2.

cos θ = 16/(√6 × 5√2) = 16/(5√12) = 16/(10√3) = 8/(5√3), so **θ = cos⁻¹(8/(5√3))** (= cos⁻¹(8√3/15)).

**9.** Find the angle between each pair of lines.

(i) (x − 2)/2 = (y − 1)/5 = (z + 3)/(−3) and (x + 2)/(−1) = (y − 4)/8 = (z − 5)/4

(ii) x/2 = y/2 = z/1 and (x − 5)/4 = (y − 2)/1 = (z − 3)/8

*Solution.*

(i) Direction ratios 2, 5, −3 and −1, 8, 4. Sum of products: −2 + 40 − 12 = 26. Magnitudes: √(4 + 25 + 9) = √38 and √(1 + 64 + 16) = 9.

cos θ = 26/(9√38), so **θ = cos⁻¹(26/(9√38))**.

(ii) Direction ratios 2, 2, 1 and 4, 1, 8. Sum of products: 8 + 2 + 8 = 18. Magnitudes: 3 and 9.

cos θ = 18/27 = 2/3, so **θ = cos⁻¹(2/3)**.

**10.** Find p so that the lines (1 − x)/3 = (7y − 14)/(2p) = (z − 3)/2 and (7 − 7x)/(3p) = (y − 5)/1 = (6 − z)/5 are at right angles.

*Solution.* First write each line in standard form (coefficients of x, y, z equal to 1):

Line 1: (x − 1)/(−3) = (y − 2)/(2p/7) = (z − 3)/2, direction ratios −3, 2p/7, 2.

Line 2: (x − 1)/(−3p/7) = (y − 5)/1 = (z − 6)/(−5), direction ratios −3p/7, 1, −5.

Perpendicular: (−3)(−3p/7) + (2p/7)(1) + (2)(−5) = 0, that is 9p/7 + 2p/7 − 10 = 0, so 11p/7 = 10 and **p = 70/11**.

**11.** Show that the lines (x − 5)/7 = (y + 2)/(−5) = z/1 and x/1 = y/2 = z/3 are perpendicular.

*Solution.* Direction ratios 7, −5, 1 and 1, 2, 3. Sum of products: 7 − 10 + 3 = 0. So **the lines are perpendicular**.

**12.** Find the shortest distance between r⃗ = (î + 2ĵ + k̂) + λ(î − ĵ + k̂) and r⃗ = 2î − ĵ − k̂ + μ(2î + ĵ + 2k̂).

*Solution.* a⃗₁ = î + 2ĵ + k̂, b⃗₁ = î − ĵ + k̂, a⃗₂ = 2î − ĵ − k̂, b⃗₂ = 2î + ĵ + 2k̂.

a⃗₂ − a⃗₁ = î − 3ĵ − 2k̂.

```
            | î    ĵ   k̂ |
b⃗₁ × b⃗₂ =  | 1   −1   1 |   = î(−2 − 1) − ĵ(2 − 2) + k̂(1 + 2) = −3î + 0ĵ + 3k̂
            | 2    1   2 |
```

|b⃗₁ × b⃗₂| = √(9 + 9) = 3√2. (b⃗₁ × b⃗₂) · (a⃗₂ − a⃗₁) = −3 + 0 − 6 = −9.

d = |−9|/(3√2) = 3/√2 = **3√2/2 units**.

**13.** Find the shortest distance between (x + 1)/7 = (y + 1)/(−6) = (z + 1)/1 and (x − 3)/1 = (y − 5)/(−2) = (z − 7)/1.

*Solution.* Point (x₁, y₁, z₁) = (−1, −1, −1), direction 7, −6, 1; point (x₂, y₂, z₂) = (3, 5, 7), direction 1, −2, 1.

x₂ − x₁, y₂ − y₁, z₂ − z₁ = 4, 6, 8.

Numerator determinant:

```
| 4    6   8 |
| 7   −6   1 |   = 4(−6 + 2) − 6(7 − 1) + 8(−14 + 6) = −16 − 36 − 64 = −116
| 1   −2   1 |
```

Denominator: b₁c₂ − b₂c₁ = −6 + 2 = −4; c₁a₂ − c₂a₁ = 1 − 7 = −6; a₁b₂ − a₂b₁ = −14 + 6 = −8. √(16 + 36 + 64) = √116.

d = |−116|/√116 = √116 = **2√29 units**.

**14.** Find the shortest distance between r⃗ = î + 2ĵ + 3k̂ + λ(î − 3ĵ + 2k̂) and r⃗ = 4î + 5ĵ + 6k̂ + μ(2î + 3ĵ + k̂).

*Solution.* a⃗₂ − a⃗₁ = 3î + 3ĵ + 3k̂.

```
            | î    ĵ   k̂ |
b⃗₁ × b⃗₂ =  | 1   −3   2 |   = î(−3 − 6) − ĵ(1 − 4) + k̂(3 + 6) = −9î + 3ĵ + 9k̂
            | 2    3   1 |
```

|b⃗₁ × b⃗₂| = √(81 + 9 + 81) = √171 = 3√19. (b⃗₁ × b⃗₂) · (a⃗₂ − a⃗₁) = −27 + 9 + 27 = 9.

d = 9/(3√19) = **3/√19 units**.

**15.** Find the shortest distance between r⃗ = (1 − t)î + (t − 2)ĵ + (3 − 2t)k̂ and r⃗ = (s + 1)î + (2s − 1)ĵ − (2s + 1)k̂.

*Solution.* Separate the constant part and the parameter part:

Line 1: r⃗ = (î − 2ĵ + 3k̂) + t(−î + ĵ − 2k̂), so a⃗₁ = î − 2ĵ + 3k̂, b⃗₁ = −î + ĵ − 2k̂.

Line 2: r⃗ = (î − ĵ − k̂) + s(î + 2ĵ − 2k̂), so a⃗₂ = î − ĵ − k̂, b⃗₂ = î + 2ĵ − 2k̂.

a⃗₂ − a⃗₁ = 0î + ĵ − 4k̂.

```
            | î    ĵ    k̂ |
b⃗₁ × b⃗₂ =  | −1   1   −2 |   = î(−2 + 4) − ĵ(2 + 2) + k̂(−2 − 1) = 2î − 4ĵ − 3k̂
            |  1   2   −2 |
```

|b⃗₁ × b⃗₂| = √(4 + 16 + 9) = √29. (b⃗₁ × b⃗₂) · (a⃗₂ − a⃗₁) = 0 − 4 + 12 = 8.

d = **8/√29 units**.

### Miscellaneous Exercise on Chapter 11

**1.** Find the angle between the lines whose direction ratios are a, b, c and b − c, c − a, a − b.

*Solution.* Sum of products of direction ratios:

a(b − c) + b(c − a) + c(a − b) = ab − ac + bc − ab + ca − bc = 0.

So cos θ = 0 and **θ = 90°**: the lines are perpendicular (for any a, b, c not all zero and not all equal).

**2.** Find the equation of the line through the origin parallel to the x-axis.

*Solution.* The line through the origin parallel to the x-axis is the x-axis itself. Its direction cosines are 1, 0, 0 and it passes through (0, 0, 0). So its equation is

**x/1 = y/0 = z/0**, that is y = 0 and z = 0. In vector form: **r⃗ = λî**.

**3.** Find k so that the lines (x − 1)/(−3) = (y − 2)/(2k) = (z − 3)/2 and (x − 1)/(3k) = (y − 1)/1 = (z − 6)/(−5) are perpendicular.

*Solution.* Direction ratios −3, 2k, 2 and 3k, 1, −5. Perpendicular:

(−3)(3k) + (2k)(1) + (2)(−5) = 0, that is −9k + 2k − 10 = 0, so −7k = 10 and **k = −10/7**.

**4.** Find the shortest distance between r⃗ = 6î + 2ĵ + 2k̂ + λ(î − 2ĵ + 2k̂) and r⃗ = −4î − k̂ + μ(3î − 2ĵ − 2k̂).

*Solution.* a⃗₁ = 6î + 2ĵ + 2k̂, b⃗₁ = î − 2ĵ + 2k̂, a⃗₂ = −4î − k̂, b⃗₂ = 3î − 2ĵ − 2k̂.

a⃗₂ − a⃗₁ = −10î − 2ĵ − 3k̂.

```
            | î    ĵ    k̂ |
b⃗₁ × b⃗₂ =  | 1   −2    2 |   = î(4 + 4) − ĵ(−2 − 6) + k̂(−2 + 6) = 8î + 8ĵ + 4k̂
            | 3   −2   −2 |
```

|b⃗₁ × b⃗₂| = √(64 + 64 + 16) = 12. (b⃗₁ × b⃗₂) · (a⃗₂ − a⃗₁) = −80 − 16 − 12 = −108.

d = |−108|/12 = **9 units**.

**5.** Find the vector equation of the line through (1, 2, −4) that is perpendicular to both (x − 8)/3 = (y + 19)/(−16) = (z − 10)/7 and (x − 15)/3 = (y − 29)/8 = (z − 5)/(−5).

*Solution.* The given lines have directions b⃗₁ = 3î − 16ĵ + 7k̂ and b⃗₂ = 3î + 8ĵ − 5k̂. A direction perpendicular to both is b⃗₁ × b⃗₂:

```
| î     ĵ    k̂ |
| 3   −16    7 |   = î(80 − 56) − ĵ(−15 − 21) + k̂(24 + 48) = 24î + 36ĵ + 72k̂ = 12(2î + 3ĵ + 6k̂)
| 3     8   −5 |
```

So the required line has direction 2î + 3ĵ + 6k̂ (check: 6 − 48 + 42 = 0 and 6 + 24 − 30 = 0) and passes through (1, 2, −4):

**r⃗ = î + 2ĵ − 4k̂ + λ(2î + 3ĵ + 6k̂)**, or in Cartesian form (x − 1)/2 = (y − 2)/3 = (z + 4)/6.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** Find λ so that the lines (1 − x)/3 = (y − 2)/(2λ) = (z − 3)/2 and (x − 1)/(3λ) = (y − 1)/1 = (6 − z)/7 are perpendicular.

::: solve
Step: Rewrite both lines with x, y, z having coefficient 1: (x − 1)/(−3) = (y − 2)/(2λ) = (z − 3)/2 and (x − 1)/(3λ) = (y − 1)/1 = (z − 6)/(−7).
Step: Read the direction ratios: −3, 2λ, 2 and 3λ, 1, −7.
Step: Perpendicular lines need a₁a₂ + b₁b₂ + c₁c₂ = 0: (−3)(3λ) + (2λ)(1) + (2)(−7) = 0.
Step: −9λ + 2λ − 14 = 0 gives −7λ = 14, so λ = −2.
Answer: The equations must first be put in standard form, because the coefficients of x and z are not 1. (1 − x)/3 becomes (x − 1)/(−3) and (6 − z)/7 becomes (z − 6)/(−7). The direction ratios are then −3, 2λ, 2 for the first line and 3λ, 1, −7 for the second. For perpendicular lines the sum of the products of corresponding direction ratios is zero: −9λ + 2λ − 14 = 0, so −7λ = 14 and λ = −2. With λ = −2 the direction ratios are −3, −4, 2 and −6, 1, −7, and 18 − 4 − 14 = 0 confirms it.
:::

**Q2.** Show that the lines r⃗ = (î + ĵ − k̂) + λ(3î − ĵ) and r⃗ = (4î − k̂) + μ(2î + 3k̂) intersect, and find their point of intersection.

::: solve
Step: a⃗₁ = î + ĵ − k̂, b⃗₁ = 3î − ĵ; a⃗₂ = 4î − k̂, b⃗₂ = 2î + 3k̂. The directions are not proportional, so the lines are not parallel.
Step: b⃗₁ × b⃗₂ = −3î − 9ĵ + 2k̂ and a⃗₂ − a⃗₁ = 3î − ĵ. Their dot product is −9 + 9 + 0 = 0, so the shortest distance is 0.
Step: Equate the general points: 1 + 3λ = 4 + 2μ, 1 − λ = 0, −1 = −1 + 3μ.
Step: These give λ = 1 and μ = 0, which satisfy the first equation (4 = 4). The point is (4, 0, −1).
Answer: The direction vectors 3î − ĵ and 2î + 3k̂ are not multiples of each other, so the lines are not parallel. For non-parallel lines, the shortest distance is |(b⃗₁ × b⃗₂) · (a⃗₂ − a⃗₁)|/|b⃗₁ × b⃗₂|. Here b⃗₁ × b⃗₂ = −3î − 9ĵ + 2k̂ and a⃗₂ − a⃗₁ = 3î − ĵ, and their dot product is −9 + 9 + 0 = 0. So the shortest distance is zero and the lines intersect. Equating the general points (1 + 3λ, 1 − λ, −1) and (4 + 2μ, 0, −1 + 3μ) gives λ = 1 and μ = 0, so the lines meet at (4, 0, −1).
:::

### Long answer question (5 marks)

**Q3.** Find the shortest distance between the lines r⃗ = (3î + 8ĵ + 3k̂) + λ(3î − ĵ + k̂) and r⃗ = (−3î − 7ĵ + 6k̂) + μ(−3î + 2ĵ + 4k̂). Also find the angle between them and write both lines in Cartesian form.

::: solve
Step: Read off the points and directions; then a⃗₂ − a⃗₁ = (−3 − 3)î + (−7 − 8)ĵ + (6 − 3)k̂ = −6î − 15ĵ + 3k̂.
Step: b⃗₁ × b⃗₂ from rows î ĵ k̂ / 3 −1 1 / −3 2 4: î(−4 − 2) − ĵ(12 + 3) + k̂(6 − 3) = −6î − 15ĵ + 3k̂, magnitude √270 = 3√30.
Step: (b⃗₁ × b⃗₂) · (a⃗₂ − a⃗₁) = 36 + 225 + 9 = 270, so d = 270/(3√30) = 90/√30 = 3√30.
Step: Angle: b⃗₁ · b⃗₂ = −9 − 2 + 4 = −7, |b⃗₁| = √11, |b⃗₂| = √29, so cos θ = 7/√319.
Step: Cartesian forms: (x − 3)/3 = (y − 8)/(−1) = (z − 3)/1 and (x + 3)/(−3) = (y + 7)/2 = (z − 6)/4.
Answer: For the first line the point is a⃗₁ = 3î + 8ĵ + 3k̂ and the direction is b⃗₁ = 3î − ĵ + k̂; for the second, a⃗₂ = −3î − 7ĵ + 6k̂ and b⃗₂ = −3î + 2ĵ + 4k̂. The directions are not proportional, so the lines are not parallel and the skew-line formula applies. We need a⃗₂ − a⃗₁ = −6î − 15ĵ + 3k̂ and b⃗₁ × b⃗₂ = −6î − 15ĵ + 3k̂, whose magnitude is √(36 + 225 + 9) = √270 = 3√30.
Answer: The shortest distance is d = |(b⃗₁ × b⃗₂) · (a⃗₂ − a⃗₁)|/|b⃗₁ × b⃗₂| = |36 + 225 + 9|/(3√30) = 270/(3√30) = 90/√30 = 3√30 units, which is about 16.4 units. It is not zero, so the lines do not meet: they are skew lines. Notice that here a⃗₂ − a⃗₁ is itself parallel to b⃗₁ × b⃗₂, so the two given points are the ends of the common perpendicular.
Answer: The acute angle θ between the lines depends only on their directions: cos θ = |b⃗₁ · b⃗₂|/(|b⃗₁||b⃗₂|) = |−9 − 2 + 4|/(√11 × √29) = 7/√319, so θ = cos⁻¹(7/√319). In Cartesian form, the first line passes through (3, 8, 3) with direction ratios 3, −1, 1, giving (x − 3)/3 = (y − 8)/(−1) = (z − 3)/1. The second passes through (−3, −7, 6) with direction ratios −3, 2, 4, giving (x + 3)/(−3) = (y + 7)/2 = (z − 6)/4.
:::

## Practice questions

1. (1 mark) Find the direction cosines of a line whose direction ratios are 2, −6, 3.
2. (1 mark) Can a line make angles 45°, 60° and 120° with the positive x-, y- and z-axes? Justify.
3. (2 marks) Find the vector and Cartesian equations of the line through (1, −2, 3) parallel to 2î + ĵ − 4k̂.
4. (2 marks) Find the angle between the lines with direction ratios 1, 1, 2 and √3 − 1, −√3 − 1, 4.
5. (2 marks) Find the vector and Cartesian equations of the line through A(2, −1, 3) and B(4, 2, 1).
6. (3 marks) Show that the lines r⃗ = î + ĵ + λ(2î − ĵ + k̂) and r⃗ = 2î + ĵ − k̂ + μ(4î − 2ĵ + 2k̂) are parallel, and find the distance between them.
7. (3 marks) Find the shortest distance between (x − 1)/2 = (y − 2)/3 = (z − 3)/4 and (x − 2)/3 = (y − 4)/4 = (z − 5)/5.
8. (3 marks) Find the foot of the perpendicular from P(5, 9, 3) to the line (x − 1)/2 = (y − 2)/3 = (z − 3)/4, and the perpendicular distance of P from the line.
9. (5 marks) For the lines r⃗ = (î − ĵ + 2k̂) + λ(î + 2ĵ − k̂) and r⃗ = (2î + ĵ − k̂) + μ(2î + ĵ + k̂), (a) show that they are not parallel, (b) find the shortest distance between them, (c) find the angle between them, and (d) state whether they intersect.
10. (Case-based, 4 marks) Two drones fly along straight paths in a park (units in metres, the ground is the xy-plane). Drone A flies along r⃗ = k̂ + λ(î + ĵ) and drone B along r⃗ = 4ĵ + 3k̂ + μ(î − ĵ).
(a) Show that the two paths are perpendicular in direction. (1)
(b) Explain why the paths can never meet. (1)
(c) Find the shortest distance between the two paths. (2)

### Answers

1. √(4 + 36 + 9) = 7, so the direction cosines are **2/7, −6/7, 3/7**.
2. cos²45° + cos²60° + cos²120° = 1/2 + 1/4 + 1/4 = 1, so **yes**; its direction cosines are 1/√2, 1/2, −1/2.
3. **r⃗ = î − 2ĵ + 3k̂ + λ(2î + ĵ − 4k̂)**; **(x − 1)/2 = (y + 2)/1 = (z − 3)/(−4)**.
4. Sum of products: (√3 − 1) + (−√3 − 1) + 8 = 6; magnitudes √6 and √24. cos θ = 6/12 = 1/2, so **θ = 60°**.
5. Direction AB⃗ = 2î + 3ĵ − 2k̂. **r⃗ = 2î − ĵ + 3k̂ + λ(2î + 3ĵ − 2k̂)**; **(x − 2)/2 = (y + 1)/3 = (z − 3)/(−2)**.
6. 4î − 2ĵ + 2k̂ = 2(2î − ĵ + k̂), so the lines are **parallel**. b⃗ = 2î − ĵ + k̂, a⃗₂ − a⃗₁ = î − k̂, b⃗ × (a⃗₂ − a⃗₁) = î + 3ĵ + k̂ with magnitude √11. d = √11/√6 = **√66/6 units**.
7. b⃗₁ × b⃗₂ = −î + 2ĵ − k̂ (magnitude √6), a⃗₂ − a⃗₁ = î + 2ĵ + 2k̂, dot product −1 + 4 − 2 = 1. **d = 1/√6 units**.
8. A general point of the line is Q(1 + 2t, 2 + 3t, 3 + 4t). PQ⃗ ⊥ line: 2(2t − 4) + 3(3t − 7) + 4(4t) = 0, so 29t = 29 and t = 1. **Foot = (3, 5, 7)**; distance = √(4 + 16 + 16) = **6 units**.
9. (a) 1/2, 2/1, −1/1 are not equal, so the directions are not proportional. (b) b⃗₁ × b⃗₂ = 3î − 3ĵ − 3k̂ (magnitude 3√3), a⃗₂ − a⃗₁ = î + 2ĵ − 3k̂, dot product 3 − 6 + 9 = 6; **d = 6/(3√3) = 2/√3 units**. (c) b⃗₁ · b⃗₂ = 2 + 2 − 1 = 3 and both magnitudes are √6, so cos θ = 1/2 and **θ = 60°**. (d) d ≠ 0, so they **do not intersect**: they are skew.
10. (a) (î + ĵ) · (î − ĵ) = 1 − 1 = 0, so the directions are **perpendicular**. (b) Every point of path A has z = 1 and every point of path B has z = 3, so they can never share a point; their directions are not parallel, so the paths are **skew**. (c) b⃗₁ × b⃗₂ = −2k̂ (magnitude 2), a⃗₂ − a⃗₁ = 4ĵ + 2k̂, dot product −4. **d = 4/2 = 2 m** (the difference in heights).
