---
title: Coordinate Geometry
chapter: 7
summary: Locating points with coordinates, the distance formula and how it comes from Pythagoras theorem, the distance of a point from the origin, testing for collinear points, triangles, squares, rhombuses and parallelograms, the section formula for internal division in the ratio m₁ : m₂ and k : 1, the mid-point formula, trisection points and the ratio in which an axis cuts a segment. NCERT Class 10 Mathematics, Chapter 7, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Mathematics, Class 10, Chapter 7, current rationalised book), in book order:

- ✅ 7.1 Introduction · coordinate axes, abscissa and ordinate · points on the axes · graph-paper activity (the picture from points A to L and three small triangles) · lines and parabolas from equations
- ✅ 7.2 Distance Formula · towns A and B (36 km east, 15 km north) · points on the same axis · points in one quadrant and in different quadrants · the distance formula · distance from the origin · Examples 1–5 · notes on the perpendicular bisector
- ✅ 7.3 Section Formula · relay tower P(12, 5) · derivation by similar triangles · section formula for m₁ : m₂ · the k : 1 form · mid-point formula · Examples 6–10 · notes after Examples 7 and 8
- ✅ 7.4 Summary
- ✅ A Note to the Reader (external division, for higher classes)
- ✅ All NCERT exercise questions solved (Exercise 7.1, 7.2)

> **CBSE 2026-27:** Coordinate Geometry is Unit III of the board syllabus and carries **6 marks** out of 80. The syllabus lists a review of coordinate geometry and graphs of linear equations, the **distance formula**, and the **section formula (internal division only)**. The formula for the **area of a triangle** from its vertices was removed when the book was rationalised, so it is not in this chapter and will not be asked. External division (see the Note to the Reader at the end) is also not in the syllabus.

## 7.1 Introduction

You already know from Class IX how to fix the position of a point in a plane. We draw two perpendicular number lines, the **x-axis** (horizontal) and the **y-axis** (vertical), meeting at the **origin O(0, 0)**.

- The **x-coordinate** or **abscissa** of a point is its distance from the **y-axis** (positive to the right, negative to the left).
- The **y-coordinate** or **ordinate** of a point is its distance from the **x-axis** (positive above, negative below).
- A point on the **x-axis** has the form **(x, 0)**; a point on the **y-axis** has the form **(0, y)**.
- The axes divide the plane into four quadrants. Signs of (x, y): Quadrant I (+, +), II (−, +), III (−, −), IV (+, −).

**Activity (graph paper).** Plot these points and join them in order with line segments:

- A(4, 8), B(3, 9), C(3, 8), D(1, 6), E(1, 5), F(3, 3), G(6, 3), H(8, 5), I(8, 6), J(6, 8), K(6, 9), L(5, 8), and back to A.
- Join P(3.5, 7), Q(3, 6) and R(4, 6) to form a triangle.
- Join X(5.5, 7), Y(5, 6) and Z(6, 6) to form a triangle.
- Join S(4, 5), T(4.5, 4) and U(5, 5) to form a triangle.
- Join S to (0, 5) and to (0, 6), and join U to (9, 5) and to (9, 6).

The outline is a face with two pointed ears, the two upper small triangles are the eyes, the lower one is the nose, and the four lines from S and U are whiskers: you get the picture of a **cat's face**. The point of the activity is that a set of coordinates completely describes a shape.

You have also seen that an equation of the form **ax + by + c = 0** (a and b not both zero) has a **straight line** as its graph, and in Chapter 2 that the graph of **y = ax² + bx + c** (a ≠ 0) is a **parabola**. Coordinate geometry is the branch of mathematics that studies geometric figures with the help of algebra, and it is used in physics, engineering, navigation, seismology and art.

In this chapter we learn two tools:

1. how to find the **distance** between two points whose coordinates are known, and
2. how to find the coordinates of the point that **divides** a line segment joining two given points in a given ratio.

## 7.2 Distance Formula

**The question.** Town B is **36 km east and 15 km north** of town A. How can we find the straight-line distance from A to B without measuring it? Represent the towns as points on a graph with A at the origin: then B is (36, 15), the eastward and northward displacements are the two legs of a right triangle, and Pythagoras theorem gives the distance. (We find it in Exercise 7.1, Q2.)

**Points on the same axis.**

- A(4, 0) and B(6, 0) lie on the x-axis. The distance between them is simply 6 − 4 = **2 units**.
- C(0, 3) and D(0, 8) lie on the y-axis. CD = 8 − 3 = **5 units**.
- For A(4, 0) and C(0, 3), triangle OAC has a right angle at O, with OA = 4 and OC = 3. So AC = √(4² + 3²) = √25 = **5 units**.
- Similarly, for B(6, 0) and D(0, 8): BD = √(6² + 8²) = √100 = **10 units**.

**Two points in the same quadrant.** Take P(4, 6) and Q(6, 8). Draw PR and QS perpendicular to the x-axis, and draw PT perpendicular to QS, meeting it at T. Then T = (6, 6), so

- PT = RS = 6 − 4 = 2 and QT = QS − TS = 8 − 6 = 2.
- In right triangle PTQ: PQ² = PT² + QT² = 2² + 2² = 8, so **PQ = 2√2 units**.

**Two points in different quadrants.** Take P(6, 4) and Q(−5, −3). Draw QT perpendicular to the x-axis; let PT be the perpendicular from P to the line QT (extended), meeting it at T(−5, 4). Then PT = 6 − (−5) = **11** and QT = 4 − (−3) = **7**, so PQ = √(11² + 7²) = √(121 + 49) = **√170 units**.

**The general formula.** Let P(x₁, y₁) and Q(x₂, y₂) be any two points. Draw PR and QS perpendicular to the x-axis, and through P draw a line parallel to the x-axis meeting QS at T. Then T is (x₂, y₁), and

- the horizontal leg is PT = RS = x₂ − x₁ (in size),
- the vertical leg is QT = QS − ST = y₂ − y₁ (in size),
- and △PTQ is right-angled at T.

![Two points P(x₁, y₁) and Q(x₂, y₂) with T(x₂, y₁) forming a right triangle whose legs are x₂ − x₁ and y₂ − y₁; the hypotenuse PQ is the distance](diagrams/c10-maths/ch07-distance-formula.svg)

By Pythagoras theorem, PQ² = PT² + QT² = (x₂ − x₁)² + (y₂ − y₁)². Since a distance is never negative, we take the positive square root:

> **Distance formula:** PQ = √[(x₂ − x₁)² + (y₂ − y₁)²]

- Because (x₂ − x₁)² = (x₁ − x₂)², the formula can equally be written PQ = √[(x₁ − x₂)² + (y₁ − y₂)²]. The order of the points does not matter.
- The same formula holds whichever quadrants the points lie in; squaring removes all signs.
- **Distance from the origin:** the distance of P(x, y) from O(0, 0) is **OP = √(x² + y²)**.

**Useful tests with the distance formula**

| To show the points form… | Check that… |
|---|---|
| collinear points A, B, C | the sum of two distances equals the third, e.g. AB + BC = AC |
| a triangle | the sum of any two sides is greater than the third side |
| an isosceles triangle | two sides are equal |
| an equilateral triangle | all three sides are equal |
| a right triangle | the square of one side equals the sum of the squares of the other two |
| a square | all four sides equal **and** both diagonals equal |
| a rhombus | all four sides equal, diagonals not equal |
| a rectangle | opposite sides equal **and** diagonals equal |
| a parallelogram | both pairs of opposite sides equal (or the diagonals bisect each other) |

**Example 1.** Do the points (3, 2), (−2, −3) and (2, 3) form a triangle? If so, name the type of triangle.

*Solution.* Let P(3, 2), Q(−2, −3), R(2, 3).

- PQ = √[(−2 − 3)² + (−3 − 2)²] = √(25 + 25) = √50 ≈ 7.07
- QR = √[(2 + 2)² + (3 + 3)²] = √(16 + 36) = √52 ≈ 7.21
- PR = √[(2 − 3)² + (3 − 2)²] = √(1 + 1) = √2 ≈ 1.41

The sum of any two of these is greater than the third (for example 7.07 + 1.41 = 8.48 > 7.21), so the points **form a triangle**. Also PQ² + PR² = 50 + 2 = 52 = QR², so by the converse of Pythagoras theorem **∠P = 90°**. The triangle is a **right triangle**.

**Example 2.** Show that the points (1, 7), (4, 2), (−1, −1) and (−4, 4) are the vertices of a square.

*Solution.* Let A(1, 7), B(4, 2), C(−1, −1), D(−4, 4).

- AB = √[(4 − 1)² + (2 − 7)²] = √(9 + 25) = √34
- BC = √[(−1 − 4)² + (−1 − 2)²] = √(25 + 9) = √34
- CD = √[(−4 + 1)² + (4 + 1)²] = √(9 + 25) = √34
- DA = √[(1 + 4)² + (7 − 4)²] = √(25 + 9) = √34
- Diagonal AC = √[(−1 − 1)² + (−1 − 7)²] = √(4 + 64) = √68
- Diagonal BD = √[(−4 − 4)² + (4 − 2)²] = √(64 + 4) = √68

All four sides are equal and the two diagonals are equal, so **ABCD is a square**.

**Example 3.** In a classroom the desks are arranged in rows and columns. Ashima, Bharti and Camella sit at A(3, 1), B(6, 4) and C(8, 6). Are they seated in a line? Give reasons.

*Solution.*

- AB = √[(6 − 3)² + (4 − 1)²] = √(9 + 9) = √18 = 3√2
- BC = √[(8 − 6)² + (6 − 4)²] = √(4 + 4) = √8 = 2√2
- AC = √[(8 − 3)² + (6 − 1)²] = √(25 + 25) = √50 = 5√2

Since AB + BC = 3√2 + 2√2 = 5√2 = AC, the points A, B and C are **collinear**: the three girls **are seated in a line**.

**Example 4.** Find a relation between x and y such that the point (x, y) is equidistant from (7, 1) and (3, 5).

*Solution.* Let P(x, y), A(7, 1), B(3, 5). PA = PB, so PA² = PB²:

(x − 7)² + (y − 1)² = (x − 3)² + (y − 5)²

x² − 14x + 49 + y² − 2y + 1 = x² − 6x + 9 + y² − 10y + 25

−14x − 2y + 50 = −6x − 10y + 34

−8x + 8y = −16, which gives **x − y = 2**.

*Note.* The graph of x − y = 2 is a straight line. A point equidistant from A and B lies on the **perpendicular bisector** of AB, so the line x − y = 2 is the perpendicular bisector of AB.

**Example 5.** Find a point on the y-axis which is equidistant from A(6, 5) and B(−4, 3).

*Solution.* A point on the y-axis is P(0, y). PA = PB gives

(6 − 0)² + (5 − y)² = (−4 − 0)² + (3 − y)²

36 + 25 − 10y + y² = 16 + 9 − 6y + y²

61 − 10y = 25 − 6y, so 4y = 36 and y = 9.

The required point is **(0, 9)**. Check: PA = √(36 + 16) = √52 and PB = √(16 + 36) = √52. ✓

*Note.* (0, 9) is exactly where the y-axis meets the perpendicular bisector of AB.

## 7.3 Section Formula

**The relay tower.** Go back to towns A and B, with A at the origin and B(36, 15) (1 km = 1 unit). A telephone company wants to put a relay tower at a point P on AB such that its distance from B is **twice** its distance from A. Then AP : PB = 1 : 2.

Let P be (x, y). Draw PD and BE perpendicular to the x-axis, and PC perpendicular to BE. Triangles POD and BPC are similar (AA: both have a right angle, and ∠POD = ∠BPC as corresponding angles because PC ∥ OE). So

OD/PC = PD/BC = OP/PB = 1/2

- x/(36 − x) = 1/2 gives 2x = 36 − x, so x = 12.
- y/(15 − y) = 1/2 gives 2y = 15 − y, so y = 5.

The tower should be at **P(12, 5)**. You can check this: OP = √(144 + 25) = 13 km and PB = √(24² + 10²) = √676 = 26 km, and 13 : 26 = 1 : 2.

**General derivation.** Let A(x₁, y₁) and B(x₂, y₂) be two points, and let P(x, y) divide AB **internally** in the ratio m₁ : m₂, that is, PA/PB = m₁/m₂.

Draw AR, PS and BT perpendicular to the x-axis. Through A draw AQ parallel to the x-axis meeting PS at Q, and through P draw PC parallel to the x-axis meeting BT at C.

![Section formula figure: P(x, y) on AB with AP : PB = m₁ : m₂; perpendiculars AR, PS, BT to the x-axis; AQ and PC parallel to the x-axis make two similar right triangles PAQ and BPC](diagrams/c10-maths/ch07-section-formula.svg)

- △PAQ ~ △BPC (AA similarity: ∠PAQ = ∠BPC as corresponding angles, and ∠AQP = ∠PCB = 90°).
- Therefore PA/BP = AQ/PC = PQ/BC.
- AQ = RS = x − x₁, PC = ST = x₂ − x, PQ = PS − QS = y − y₁, BC = BT − CT = y₂ − y.

So m₁/m₂ = (x − x₁)/(x₂ − x) = (y − y₁)/(y₂ − y).

From the first equation: m₁(x₂ − x) = m₂(x − x₁), so m₁x₂ + m₂x₁ = (m₁ + m₂)x. In the same way for y.

> **Section formula (internal division):** the point P dividing the join of A(x₁, y₁) and B(x₂, y₂) internally in the ratio m₁ : m₂ is
>
> P = ( (m₁x₂ + m₂x₁)/(m₁ + m₂) , (m₁y₂ + m₂y₁)/(m₁ + m₂) )

The same result can be obtained by drawing perpendiculars from A, P and B to the **y-axis** and arguing in the same way.

- **Memory aid:** "cross-multiply": m₁ goes with the far end B, m₂ goes with the near end A.
- **The k : 1 form.** If the ratio is k : 1, then P = ( (kx₂ + x₁)/(k + 1) , (ky₂ + y₁)/(k + 1) ). This form is handy when the ratio is the unknown: one unknown k instead of two.
- **Mid-point formula.** The mid-point divides the segment in the ratio 1 : 1, so the mid-point of the join of (x₁, y₁) and (x₂, y₂) is **( (x₁ + x₂)/2 , (y₁ + y₂)/2 )**.

**Example 6.** Find the coordinates of the point which divides the line segment joining (4, −3) and (8, 5) internally in the ratio 3 : 1.

*Solution.* Here m₁ = 3, m₂ = 1, (x₁, y₁) = (4, −3), (x₂, y₂) = (8, 5).

x = (3 × 8 + 1 × 4)/(3 + 1) = 28/4 = 7

y = (3 × 5 + 1 × (−3))/(3 + 1) = 12/4 = 3

The required point is **(7, 3)**.

**Example 7.** In what ratio does the point (−4, 6) divide the line segment joining A(−6, 10) and B(3, −8)?

*Solution.* Let (−4, 6) divide AB in the ratio m₁ : m₂. Using the x-coordinate:

−4 = (3m₁ − 6m₂)/(m₁ + m₂)

−4m₁ − 4m₂ = 3m₁ − 6m₂, so 7m₁ = 2m₂, that is m₁ : m₂ = **2 : 7**.

Check with the y-coordinate: (2 × (−8) + 7 × 10)/(2 + 7) = (−16 + 70)/9 = 54/9 = 6. ✓ So the ratio is **2 : 7**.

*Note.* The ratio could also be found from the distances PA and PB, after first checking that A, P and B are collinear.

**Example 8.** Find the coordinates of the points of trisection of the line segment joining A(2, −2) and B(−7, 4). (Points of trisection divide the segment into three equal parts.)

*Solution.* Let P and Q be the points, with AP = PQ = QB. Then P divides AB in 1 : 2 and Q divides AB in 2 : 1.

P = ( (1 × (−7) + 2 × 2)/3 , (1 × 4 + 2 × (−2))/3 ) = (−3/3, 0/3) = **(−1, 0)**

Q = ( (2 × (−7) + 1 × 2)/3 , (2 × 4 + 1 × (−2))/3 ) = (−12/3, 6/3) = **(−4, 2)**

*Note.* Q could also be found as the mid-point of PB: ( (−1 − 7)/2 , (0 + 4)/2 ) = (−4, 2).

**Example 9.** Find the ratio in which the y-axis divides the line segment joining (5, −6) and (−1, −4). Also find the point of intersection.

*Solution.* Let the ratio be k : 1. The dividing point is ( (−k + 5)/(k + 1) , (−4k − 6)/(k + 1) ). It lies on the y-axis, so its x-coordinate is 0:

(−k + 5)/(k + 1) = 0, so k = 5.

The ratio is **5 : 1**. Putting k = 5, the y-coordinate is (−20 − 6)/6 = −26/6 = −13/3. The point of intersection is **(0, −13/3)**.

**Example 10.** If A(6, 1), B(8, 2), C(9, 4) and D(p, 3) are the vertices of a parallelogram taken in order, find p.

*Solution.* The diagonals of a parallelogram bisect each other, so the mid-point of AC equals the mid-point of BD.

- Mid-point of AC = ( (6 + 9)/2 , (1 + 4)/2 ) = (15/2, 5/2)
- Mid-point of BD = ( (8 + p)/2 , (2 + 3)/2 ) = ( (8 + p)/2 , 5/2 )

So 15/2 = (8 + p)/2, which gives **p = 7**.

## 7.4 Summary

1. The distance between P(x₁, y₁) and Q(x₂, y₂) is √[(x₂ − x₁)² + (y₂ − y₁)²]; it comes straight from Pythagoras theorem.
2. The distance of a point P(x, y) from the origin is √(x² + y²).
3. The point P(x, y) that divides the join of A(x₁, y₁) and B(x₂, y₂) internally in the ratio m₁ : m₂ is ( (m₁x₂ + m₂x₁)/(m₁ + m₂) , (m₁y₂ + m₂y₁)/(m₁ + m₂) ).
4. The mid-point of the join of (x₁, y₁) and (x₂, y₂) is ( (x₁ + x₂)/2 , (y₁ + y₂)/2 ).

**A Note to the Reader.** In this chapter, P lies **on the segment** AB with PA : PB = m₁ : m₂; this is **internal** division. If P lies on the line AB but **outside** the segment AB, and PA : PB = m₁ : m₂, we say that P divides AB **externally**. External division is studied in higher classes and is not part of the Class 10 syllabus.

## Key formulas

| Idea | Formula |
|---|---|
| Distance between (x₁, y₁) and (x₂, y₂) | √[(x₂ − x₁)² + (y₂ − y₁)²] |
| Distance of (x, y) from the origin | √(x² + y²) |
| Distance between (x₁, 0) and (x₂, 0) on the x-axis | the size of x₂ − x₁ |
| Internal division in m₁ : m₂ | ( (m₁x₂ + m₂x₁)/(m₁ + m₂) , (m₁y₂ + m₂y₁)/(m₁ + m₂) ) |
| Internal division in k : 1 | ( (kx₂ + x₁)/(k + 1) , (ky₂ + y₁)/(k + 1) ) |
| Mid-point | ( (x₁ + x₂)/2 , (y₁ + y₂)/2 ) |
| Point on x-axis / y-axis | (x, 0) / (0, y) |

## Common mistakes

- Pairing the ratio the wrong way round: in the section formula m₁ multiplies the coordinates of **B** (the far end), not A.
- Forgetting brackets with negative coordinates: (−1 − 4)² = 25, not −25 and not 9.
- Writing the distance as (x₂ − x₁) + (y₂ − y₁): you must square, add and then take the square root.
- Calling four points a square after checking only the sides: a rhombus also has four equal sides, so the diagonals must be checked too.
- Taking a negative value of k as a valid ratio: for internal division k must be positive.
- On the x-axis the **y**-coordinate is 0; on the y-axis the **x**-coordinate is 0. Students often swap these.

## NCERT exercise solutions

### Exercise 7.1

**1.** Find the distance between the following pairs of points: (i) (2, 3), (4, 1) (ii) (−5, 7), (−1, 3) (iii) (a, b), (−a, −b)

(i) d = √[(4 − 2)² + (1 − 3)²] = √(4 + 4) = √8 = **2√2 units**.

(ii) d = √[(−1 + 5)² + (3 − 7)²] = √(16 + 16) = √32 = **4√2 units**.

(iii) d = √[(−a − a)² + (−b − b)²] = √(4a² + 4b²) = **2√(a² + b²) units**.

**2.** Find the distance between (0, 0) and (36, 15). Can you now find the distance between towns A and B discussed in Section 7.2?

d = √(36² + 15²) = √(1296 + 225) = √1521 = **39 units**.

Yes. Town A was placed at the origin and town B at (36, 15), with 1 unit = 1 km, so the distance between the two towns is **39 km**.

**3.** Determine whether the points (1, 5), (2, 3) and (−2, −11) are collinear.

Let A(1, 5), B(2, 3), C(−2, −11).

- AB = √[(2 − 1)² + (3 − 5)²] = √(1 + 4) = √5 ≈ 2.24
- BC = √[(−2 − 2)² + (−11 − 3)²] = √(16 + 196) = √212 ≈ 14.56
- AC = √[(−2 − 1)² + (−11 − 5)²] = √(9 + 256) = √265 ≈ 16.28

The largest distance is AC, and AB + BC ≈ 2.24 + 14.56 = 16.80 ≠ 16.28. No distance equals the sum of the other two, so the points are **not collinear**.

**4.** Check whether (5, −2), (6, 4) and (7, −2) are the vertices of an isosceles triangle.

Let A(5, −2), B(6, 4), C(7, −2).

- AB = √[(6 − 5)² + (4 + 2)²] = √(1 + 36) = √37
- BC = √[(7 − 6)² + (−2 − 4)²] = √(1 + 36) = √37
- AC = √[(7 − 5)² + (−2 + 2)²] = √4 = 2

AB = BC = √37, and the three points form a triangle (√37 + 2 > √37), so **yes, they are the vertices of an isosceles triangle**.

**5.** In a classroom, four friends sit at the points A, B, C and D shown in Fig. 7.8. Champa and Chameli walk in, and after looking for a few minutes Champa asks Chameli, "Don't you think ABCD is a square?" Chameli disagrees. Using the distance formula, find which of them is correct.

Reading the figure (columns along the x-axis, rows along the y-axis), the points are A(3, 4), B(6, 7), C(9, 4) and D(6, 1).

- AB = √[(6 − 3)² + (7 − 4)²] = √(9 + 9) = √18 = 3√2
- BC = √[(9 − 6)² + (4 − 7)²] = √(9 + 9) = 3√2
- CD = √[(6 − 9)² + (1 − 4)²] = √(9 + 9) = 3√2
- DA = √[(3 − 6)² + (4 − 1)²] = √(9 + 9) = 3√2
- AC = √[(9 − 3)² + 0²] = 6 and BD = √[0² + (1 − 7)²] = 6

All sides are equal and the diagonals are equal, so ABCD is a square. **Champa is correct.**

**6.** Name the type of quadrilateral formed, if any, by the following points, and give reasons: (i) (−1, −2), (1, 0), (−1, 2), (−3, 0) (ii) (−3, 5), (3, 1), (0, 3), (−1, −4) (iii) (4, 5), (7, 6), (4, 3), (1, 2)

(i) A(−1, −2), B(1, 0), C(−1, 2), D(−3, 0).

- AB = √(2² + 2²) = √8, BC = √[(−2)² + 2²] = √8, CD = √[(−2)² + (−2)²] = √8, DA = √[2² + (−2)²] = √8
- AC = √(0² + 4²) = 4, BD = √[(−4)² + 0²] = 4

Four equal sides and equal diagonals: **a square**.

(ii) A(−3, 5), B(3, 1), C(0, 3), D(−1, −4).

- AC = √[(0 + 3)² + (3 − 5)²] = √(9 + 4) = √13
- CB = √[(3 − 0)² + (1 − 3)²] = √(9 + 4) = √13
- AB = √[(3 + 3)² + (1 − 5)²] = √(36 + 16) = √52 = 2√13

AC + CB = √13 + √13 = 2√13 = AB, so A, C and B are **collinear** (C is in fact the mid-point of AB). Three of the four points lie on one line, so **no quadrilateral is formed**.

(iii) A(4, 5), B(7, 6), C(4, 3), D(1, 2).

- AB = √(3² + 1²) = √10, BC = √[(−3)² + (−3)²] = √18, CD = √[(−3)² + (−1)²] = √10, DA = √(3² + 3²) = √18
- AC = √(0² + (−2)²) = 2, BD = √[(−6)² + (−4)²] = √52

Opposite sides are equal (AB = CD, BC = DA) but the diagonals are unequal: **a parallelogram** (not a rectangle).

**7.** Find the point on the x-axis which is equidistant from (2, −5) and (−2, 9).

Let the point be P(x, 0). Then

(x − 2)² + (0 + 5)² = (x + 2)² + (0 − 9)²

x² − 4x + 4 + 25 = x² + 4x + 4 + 81

−4x + 29 = 4x + 85, so −8x = 56 and x = −7.

The point is **(−7, 0)**. Check: both distances are √106.

**8.** Find the values of y for which the distance between P(2, −3) and Q(10, y) is 10 units.

(10 − 2)² + (y + 3)² = 10²

64 + (y + 3)² = 100, so (y + 3)² = 36 and y + 3 = ±6.

**y = 3 or y = −9.**

**9.** If Q(0, 1) is equidistant from P(5, −3) and R(x, 6), find the values of x. Also find the distances QR and PR.

QP² = (5 − 0)² + (−3 − 1)² = 25 + 16 = 41.

QR² = (x − 0)² + (6 − 1)² = x² + 25.

QP = QR gives x² + 25 = 41, so x² = 16 and **x = 4 or x = −4**.

QR = QP = **√41 units** in both cases.

- If R is (4, 6): PR = √[(4 − 5)² + (6 + 3)²] = √(1 + 81) = **√82 units**.
- If R is (−4, 6): PR = √[(−4 − 5)² + (6 + 3)²] = √(81 + 81) = √162 = **9√2 units**.

**10.** Find a relation between x and y such that the point (x, y) is equidistant from (3, 6) and (−3, 4).

(x − 3)² + (y − 6)² = (x + 3)² + (y − 4)²

x² − 6x + 9 + y² − 12y + 36 = x² + 6x + 9 + y² − 8y + 16

−6x − 12y + 45 = 6x − 8y + 25

−12x − 4y + 20 = 0, which gives **3x + y − 5 = 0** (that is, 3x + y = 5).

### Exercise 7.2

**1.** Find the coordinates of the point which divides the join of (−1, 7) and (4, −3) in the ratio 2 : 3.

m₁ = 2, m₂ = 3, (x₁, y₁) = (−1, 7), (x₂, y₂) = (4, −3).

x = (2 × 4 + 3 × (−1))/5 = (8 − 3)/5 = 1

y = (2 × (−3) + 3 × 7)/5 = (−6 + 21)/5 = 3

The point is **(1, 3)**.

**2.** Find the coordinates of the points of trisection of the line segment joining (4, −1) and (−2, −3).

Let A(4, −1), B(−2, −3), and let P, Q be the points of trisection with AP = PQ = QB.

P divides AB in 1 : 2: P = ( (1 × (−2) + 2 × 4)/3 , (1 × (−3) + 2 × (−1))/3 ) = (6/3, −5/3) = **(2, −5/3)**.

Q divides AB in 2 : 1: Q = ( (2 × (−2) + 1 × 4)/3 , (2 × (−3) + 1 × (−1))/3 ) = (0/3, −7/3) = **(0, −7/3)**.

**3.** For Sports Day, lines have been drawn with chalk powder 1 m apart in the rectangular school ground ABCD, and 100 flower pots have been placed 1 m apart along AD (Fig. 7.12). Niharika runs 1/4 of the distance AD on the 2nd line and posts a green flag. Preet runs 1/5 of AD on the eighth line and posts a red flag. What is the distance between the two flags? If Rashmi has to post a blue flag exactly halfway between them, where should she post it?

With 100 pots 1 m apart along AD, AD = 100 m. Take A as the origin, the direction along AB (across the lines) as the x-axis and AD as the y-axis.

- Niharika: 2nd line, 1/4 × 100 = 25 m. Green flag at **G(2, 25)**.
- Preet: 8th line, 1/5 × 100 = 20 m. Red flag at **R(8, 20)**.

Distance GR = √[(8 − 2)² + (20 − 25)²] = √(36 + 25) = **√61 m** (about 7.81 m).

Blue flag at the mid-point of GR: ( (2 + 8)/2 , (25 + 20)/2 ) = **(5, 22.5)**. Rashmi should post her flag on the **5th line, at a distance of 22.5 m** (measured in the direction of AD).

**4.** Find the ratio in which the segment joining (−3, 10) and (6, −8) is divided by (−1, 6).

Let the ratio be k : 1. Using x: −1 = (6k − 3)/(k + 1), so −k − 1 = 6k − 3, 7k = 2, k = 2/7.

Check with y: (2/7 × (−8) + 10)/(2/7 + 1) = ( (−16 + 70)/7 )/(9/7) = 54/9 = 6. ✓

The ratio is **2 : 7**.

**5.** Find the ratio in which the line segment joining A(1, −5) and B(−4, 5) is divided by the x-axis. Also find the point of division.

Let the ratio be k : 1. The point is ( (−4k + 1)/(k + 1) , (5k − 5)/(k + 1) ). On the x-axis the y-coordinate is 0, so 5k − 5 = 0 and k = 1.

The ratio is **1 : 1** (the x-axis bisects AB). The point is ( (−4 + 1)/2 , 0 ) = **(−3/2, 0)**.

**6.** If (1, 2), (4, y), (x, 6) and (3, 5) are the vertices of a parallelogram taken in order, find x and y.

Let A(1, 2), B(4, y), C(x, 6), D(3, 5). The diagonals AC and BD bisect each other, so their mid-points coincide.

- Mid-point of AC = ( (1 + x)/2 , (2 + 6)/2 ) = ( (1 + x)/2 , 4 )
- Mid-point of BD = ( (4 + 3)/2 , (y + 5)/2 ) = ( 7/2 , (y + 5)/2 )

(1 + x)/2 = 7/2 gives **x = 6**; 4 = (y + 5)/2 gives **y = 3**.

**7.** Find the coordinates of a point A, where AB is a diameter of a circle with centre (2, −3) and B is (1, 4).

The centre is the mid-point of the diameter AB. Let A = (x, y).

(x + 1)/2 = 2 gives x = 3; (y + 4)/2 = −3 gives y = −10.

**A = (3, −10).**

**8.** If A and B are (−2, −2) and (2, −4), find the coordinates of P such that AP = (3/7)AB and P lies on the line segment AB.

AP = (3/7)AB means PB = (4/7)AB, so AP : PB = 3 : 4.

x = (3 × 2 + 4 × (−2))/7 = (6 − 8)/7 = −2/7

y = (3 × (−4) + 4 × (−2))/7 = (−12 − 8)/7 = −20/7

**P = (−2/7, −20/7).**

**9.** Find the coordinates of the points which divide the line segment joining A(−2, 2) and B(2, 8) into four equal parts.

Let P, Q, R divide AB into four equal parts. Then AP : PB = 1 : 3, Q is the mid-point, and AR : RB = 3 : 1.

- P = ( (1 × 2 + 3 × (−2))/4 , (1 × 8 + 3 × 2)/4 ) = (−4/4, 14/4) = **(−1, 7/2)**
- Q = ( (−2 + 2)/2 , (2 + 8)/2 ) = **(0, 5)**
- R = ( (3 × 2 + 1 × (−2))/4 , (3 × 8 + 1 × 2)/4 ) = (4/4, 26/4) = **(1, 13/2)**

**10.** Find the area of a rhombus whose vertices, taken in order, are (3, 0), (4, 5), (−1, 4) and (−2, −1). [Hint: area of a rhombus = ½ × product of its diagonals.]

Let A(3, 0), B(4, 5), C(−1, 4), D(−2, −1). (Each side is √26, so it is indeed a rhombus.)

- Diagonal AC = √[(−1 − 3)² + (4 − 0)²] = √(16 + 16) = √32 = 4√2
- Diagonal BD = √[(−2 − 4)² + (−1 − 5)²] = √(36 + 36) = √72 = 6√2

Area = ½ × 4√2 × 6√2 = ½ × 48 = **24 square units**.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** The point P(m, 6) divides the line segment joining A(−4, 3) and B(2, 8). Find the ratio in which P divides AB, and the value of m.

::: solve
Step: Let the ratio be k : 1. The y-coordinate of P is (8k + 3)/(k + 1).
Step: Set it equal to 6: 8k + 3 = 6k + 6, so 2k = 3 and k = 3/2. The ratio is 3 : 2.
Step: Use the x-coordinate with m₁ = 3, m₂ = 2: m = (3 × 2 + 2 × (−4))/5 = (6 − 8)/5.
Step: So m = −2/5.
Answer: Let P divide AB in the ratio k : 1. By the section formula the y-coordinate of P is (8k + 3)/(k + 1). This equals 6, so 8k + 3 = 6k + 6, giving k = 3/2. Hence P divides AB in the ratio 3 : 2. Now the x-coordinate of P is m = (3 × 2 + 2 × (−4))/(3 + 2) = (6 − 8)/5 = −2/5. So the ratio is 3 : 2 and m = −2/5.
:::

**Q2.** Show that A(2, −2), B(−2, 1) and C(5, 2) are the vertices of a right isosceles triangle, and find its area.

::: solve
Step: AB = √[(−4)² + 3²] = √25 = 5 and AC = √(3² + 4²) = √25 = 5.
Step: BC = √(7² + 1²) = √50 = 5√2.
Step: AB = AC, so the triangle is isosceles; AB² + AC² = 25 + 25 = 50 = BC², so ∠A = 90°.
Step: Area = ½ × AB × AC = ½ × 5 × 5 = 12.5 square units.
Answer: By the distance formula, AB = √[(−2 − 2)² + (1 + 2)²] = √25 = 5, AC = √[(5 − 2)² + (2 + 2)²] = √25 = 5 and BC = √[(5 + 2)² + (2 − 1)²] = √50. Since AB = AC, the triangle is isosceles. Also AB² + AC² = 25 + 25 = 50 = BC², so by the converse of Pythagoras theorem ∠A = 90°. Hence ABC is a right isosceles triangle. Its legs AB and AC are perpendicular, so its area is ½ × 5 × 5 = 12.5 square units.
:::

### Long answer question (5 marks)

**Q3.** A circle passes through the points A(6, −6), B(3, −7) and C(3, 3). Find the coordinates of its centre and its radius. Then decide whether the point D(−2, −2) lies inside, on or outside the circle.

::: solve
Step: Let the centre be O(x, y). Then OA = OB = OC, so OA² = OB² = OC².
Step: OB² = OC²: (x − 3)² + (y + 7)² = (x − 3)² + (y − 3)², so (y + 7)² = (y − 3)², giving 20y = −40 and y = −2.
Step: OA² = OB²: (x − 6)² + (y + 6)² = (x − 3)² + (y + 7)² simplifies to 3x + y = 7, so x = 3.
Step: Radius = OC = √[(3 − 3)² + (3 + 2)²] = 5 units.
Step: OD = √[(−2 − 3)² + (−2 + 2)²] = √25 = 5, which equals the radius.
Answer: Let O(x, y) be the centre. All points of a circle are at the same distance from its centre, so OA² = OB² = OC². From OB² = OC² we get (x − 3)² + (y + 7)² = (x − 3)² + (y − 3)². The x-terms cancel, leaving y² + 14y + 49 = y² − 6y + 9, so 20y = −40 and y = −2.
Answer: From OA² = OB²: (x − 6)² + (y + 6)² = (x − 3)² + (y + 7)². Expanding, x² − 12x + 36 + y² + 12y + 36 = x² − 6x + 9 + y² + 14y + 49, which gives −6x − 2y + 14 = 0, that is 3x + y = 7. Putting y = −2 gives 3x = 9, so x = 3. The centre is O(3, −2).
Answer: The radius is OC = √[(3 − 3)² + (3 − (−2))²] = √25 = 5 units. As a check, OA = √[(6 − 3)² + (−6 + 2)²] = √(9 + 16) = 5 and OB = √[0² + (−7 + 2)²] = 5. For D(−2, −2), OD = √[(−2 − 3)² + (−2 + 2)²] = √25 = 5, which equals the radius. So the centre is (3, −2), the radius is 5 units, and D lies on the circle.
:::

## Practice questions

1. Find the distance of the point (−6, 8) from the origin. *(1 mark)*
2. Find the mid-point of the segment joining (−3, 7) and (5, −1). *(1 mark)*
3. The distance between (2, −3) and (k, 5) is 10 units. Find the possible values of k. *(2 marks)*
4. Find the ratio in which the x-axis divides the segment joining (2, −3) and (5, 6), and the point of division. *(2 marks)*
5. If P(a/3, 4) is the mid-point of the segment joining A(−6, 5) and B(−2, 3), find a. *(2 marks)*
6. Find y if the point A(3, y) is equidistant from P(6, 5) and Q(0, −3). *(2 marks)*
7. Show that (7, 10), (−2, 5) and (3, −4) are the vertices of an isosceles right triangle. *(3 marks)*
8. Find the point on the x-axis that is equidistant from (−2, 5) and (2, −3). *(3 marks)*
9. The vertices of △ABC are A(1, −1), B(−4, 6) and C(−3, −5). (a) Find the mid-point D of BC. (b) Find the point G on the median AD with AG : GD = 2 : 1. (c) Show that G = ( (x₁ + x₂ + x₃)/3 , (y₁ + y₂ + y₃)/3 ) for these vertices. *(5 marks)*
10. **Case study.** On a town map drawn on a grid (1 unit = 100 m), the school is at S(2, 3) and the library at L(8, 11). (a) How far apart are the school and the library, in metres? (b) A bus stop B lies on SL with SB : BL = 1 : 3. Find its coordinates. (c) A café is at C(5, 7). Is it exactly halfway between the school and the library? *(4 marks)*

### Answers

1. √(36 + 64) = √100 = **10 units**.
2. ( (−3 + 5)/2 , (7 − 1)/2 ) = **(1, 3)**.
3. (k − 2)² + 8² = 100, so (k − 2)² = 36, k − 2 = ±6: **k = 8 or k = −4**.
4. Ratio k : 1, y-coordinate (6k − 3)/(k + 1) = 0 gives k = 1/2: ratio **1 : 2**. Point: ( (1 × 5 + 2 × 2)/3 , 0 ) = **(3, 0)**.
5. Mid-point of AB = (−4, 4), so a/3 = −4 and **a = −12**.
6. 3² + (y − 5)² = 3² + (y + 3)² gives −10y + 25 = 6y + 9, so 16y = 16 and **y = 1**.
7. AB² = 81 + 25 = 106, BC² = 25 + 81 = 106, AC² = 16 + 196 = 212. AB = BC (isosceles) and AB² + BC² = 212 = AC², so ∠B = 90°.
8. Point (x, 0): (x + 2)² + 25 = (x − 2)² + 9 gives 8x = −16, x = −2. Point **(−2, 0)** (both distances 5).
9. (a) D = ( (−4 − 3)/2 , (6 − 5)/2 ) = **(−7/2, 1/2)**. (b) G = ( (2 × (−7/2) + 1)/3 , (2 × ½ − 1)/3 ) = **(−2, 0)**. (c) (1 − 4 − 3)/3 = −2 and (−1 + 6 − 5)/3 = 0, so G = (−2, 0) agrees. (This point is the centroid.)
10. (a) SL = √(6² + 8²) = 10 units = **1000 m (1 km)**. (b) B = ( (1 × 8 + 3 × 2)/4 , (1 × 11 + 3 × 3)/4 ) = **(3.5, 5)**. (c) Mid-point of SL = ( (2 + 8)/2 , (3 + 11)/2 ) = (5, 7), so **yes**, the café is exactly halfway.
