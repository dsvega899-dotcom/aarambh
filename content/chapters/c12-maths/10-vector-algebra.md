---
title: Vector Algebra
chapter: 10
summary: Scalars and vectors, magnitude and direction, position vectors, direction cosines and direction ratios, types of vectors (zero, unit, coinitial, collinear, equal, negative), addition by the triangle and parallelogram laws, multiplication by a scalar, components along î, ĵ, k̂, the vector joining two points, the section formula, the scalar (dot) product with projection, and the vector (cross) product with areas of triangles and parallelograms. NCERT Class 12 Mathematics, Chapter 10, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Mathematics Part II, Class 12, Chapter 10, current rationalised book), in book order:

- ✅ 10.1 Introduction · scalar quantities and vector quantities · why directed quantities need a new kind of algebra
- ✅ 10.2 Some Basic Concepts · directed line, directed line segment, initial and terminal points · magnitude · position vector · direction angles, direction cosines l, m, n and direction ratios a, b, c · notes (magnitude is never negative; l² + m² + n² = 1)
- ✅ 10.3 Types of Vectors · zero (null) vector · unit vector · coinitial vectors · collinear vectors · equal vectors · negative of a vector · free vectors · Examples 1–3 · Exercise 10.1
- ✅ 10.4 Addition of Vectors · triangle law · parallelogram law · AB⃗ + BC⃗ + CA⃗ = 0⃗ · subtraction · Property 1 (commutative) · Property 2 (associative) · additive identity and additive inverse
- ✅ 10.5 Multiplication of a Vector by a Scalar · λa⃗, negative, unit vector a⃗/|a⃗| · 10.5.1 Components of a vector (î, ĵ, k̂; scalar and vector components; magnitude; sum, difference, equality, scalar multiple; distributive laws; collinearity test; direction cosines from components) · Examples 4–9 · 10.5.2 Vector joining two points · Example 10 · 10.5.3 Section formula (internal and external division, midpoint) · Examples 11–12 · Exercise 10.2
- ✅ 10.6 Product of Two Vectors · 10.6.1 Scalar (or dot) product: definition, Observations 1–7, Property 1 (distributive), Property 2, dot product in components · 10.6.2 Projection of a vector on a line · Examples 13–21 (including the Cauchy–Schwarz and triangle inequalities) · Exercise 10.3 · 10.6.3 Vector (or cross) product: right-handed system, definition, observations, area of triangle and parallelogram, Property 3 (distributive), Property 4, determinant form · Examples 22–25 · Exercise 10.4
- ✅ Miscellaneous Examples 26–30
- ✅ Summary and Historical Note
- ✅ All NCERT exercise questions solved (Exercise 10.1, 10.2, 10.3, 10.4 and Miscellaneous Exercise on Chapter 10)

> **CBSE 2026-27:** This chapter is part of **Unit IV Vectors and Three-Dimensional Geometry** (**14 marks** for the whole unit, shared with Chapter 11). The syllabus covers: vectors and scalars, magnitude and direction of a vector; direction cosines and direction ratios of a vector; types of vectors (equal, unit, zero, parallel and collinear vectors); position vector of a point, negative of a vector, components of a vector, addition of vectors, multiplication of a vector by a scalar; the position vector of a point dividing a line segment in a given ratio; and the definition, geometrical interpretation, properties and application of the **scalar (dot) product** and the **vector (cross) product**. The scalar triple product is **not** in the syllabus. The whole of the current NCERT chapter is examinable.

## 10.1 Introduction

In everyday life we measure many things with a single number: the height of a building (25 m), the mass of a bag (5 kg), a temperature (30 °C), a time interval (10 s). Once the unit is fixed, one real number says everything about such a quantity. These are called **scalars**.

Other quantities need **a direction as well as a size**. If you are told that a force of 10 newtons acts on a box, you still cannot say what will happen until you know which way it pushes. Likewise a velocity of 20 m/s towards the north is different from 20 m/s towards the east. Quantities of this kind — force, displacement, velocity, acceleration, momentum, weight — are called **vectors**.

| Scalar quantity | Vector quantity |
|---|---|
| has only magnitude (a number with a unit) | has magnitude **and** direction |
| length, mass, time, speed, distance, temperature, work, energy, density, volume | displacement, velocity, acceleration, force, weight, momentum |

Because vectors carry direction, they cannot be added like ordinary numbers: walking 3 km east and then 4 km north does **not** leave you 7 km from where you started (you end up 5 km away). This chapter builds the rules — the **algebra of vectors** — for adding vectors, multiplying them by numbers and multiplying two vectors together. These ideas are used throughout physics and engineering and will be used again in Chapter 11 for lines in space.

## 10.2 Some Basic Concepts

**Directed line segment.** Take a line l in a plane or in space. Choosing one of the two ways of travelling along it makes it a **directed line**. A piece of a directed line, with a definite starting point A and finishing point B, is a **directed line segment**. It has

- a **length** (how long the segment is), and
- a **direction** (from A towards B).

**Vector.** A directed line segment is called a **vector**. The vector from A to B is written AB⃗ (or in bold type **AB**). It is also named by a single letter, such as a⃗, b⃗, c⃗.

- A is the **initial point** (tail) and B is the **terminal point** (head).
- The length of the segment is the **magnitude** (or length) of the vector, written |AB⃗| or |a⃗| or simply a.

> **Note:** A length can never be negative, so |a⃗| ≥ 0 always. A statement like |a⃗| < 0 has no meaning.

**Position vector.** Fix the origin O(0, 0, 0) of a three-dimensional coordinate system. For any point P(x, y, z), the vector OP⃗ (starting at the origin and ending at P) is called the **position vector of P with respect to O**. Using the distance formula (Class XI),

**|OP⃗| = √(x² + y² + z²)**

In practice, the position vectors of points A, B, C, … are usually written a⃗, b⃗, c⃗, ….

**Direction cosines.** Let r⃗ = OP⃗ be the position vector of P(x, y, z), with |r⃗| = r. Let OP⃗ make angles α, β and γ with the positive directions of the x-, y- and z-axes respectively. These are the **direction angles** of r⃗, and their cosines

**l = cos α, m = cos β, n = cos γ**

are the **direction cosines** of r⃗. Each direction angle lies between 0 and π.

Drop a perpendicular from P to the x-axis at A. Triangle OAP is right-angled at A, with OA = x and OP = r, so cos α = x/r. In the same way cos β = y/r and cos γ = z/r. Hence

**x = l r, y = m r, z = n r**

So the coordinates of P are its direction cosines multiplied by its distance from O.

**Direction ratios.** The numbers l r, m r, n r — or any three numbers a, b, c **proportional** to l, m, n — are called **direction ratios** of the vector. If a, b, c are direction ratios, then l = a/r, m = b/r, n = c/r for some positive r, and in fact r = √(a² + b² + c²) when we take a, b, c = x, y, z.

> **Note:** For direction cosines, l² + m² + n² = 1 always (because x² + y² + z² = r²). For direction ratios, a² + b² + c² is in general **not** 1. A vector has only one set of direction cosines, but infinitely many sets of direction ratios (any positive multiple of one set is another set).

## 10.3 Types of Vectors

**Zero vector.** A vector whose initial and terminal points coincide, such as AA⃗ or BB⃗, is the **zero vector** (or null vector), written 0⃗. Its magnitude is 0, and it has no definite direction — we may think of it as having any direction we like.

**Unit vector.** A vector of magnitude 1 is a **unit vector**. The unit vector in the direction of a⃗ is written â.

**Coinitial vectors.** Two or more vectors with the **same initial point** are coinitial.

**Collinear vectors.** Two or more vectors are collinear if they are **parallel to the same line**, whatever their magnitudes and whichever way they point along it. (So parallel vectors and collinear vectors are the same idea.)

**Equal vectors.** a⃗ and b⃗ are **equal**, written a⃗ = b⃗, if they have the **same magnitude and the same direction**, whatever their initial points.

**Negative of a vector.** The vector with the same magnitude as a given vector but the **opposite direction** is its negative. For example BA⃗ = −AB⃗.

**Free vectors.** The vectors in this chapter may be moved parallel to themselves without changing their magnitude or direction; such vectors are **free vectors**. This is why two equal vectors can start from different points: the starting point does not matter, only the length and the direction.

**Example 1.** Represent graphically a displacement of 40 km, 30° west of south.

*Solution.* Draw the four compass directions from a point O. "30° west of south" means: face south, then turn 30° towards the west. Choose a scale, say 1 cm = 10 km, and draw OP of length 4 cm making an angle of 30° with OS (the south direction), on the west side of it. The arrow OP⃗ represents the displacement: |OP⃗| = 40 km, direction 30° west of south.

**Example 2.** Classify each measure as a scalar or a vector.

(i) 5 seconds (ii) 1000 cm³ (iii) 10 newton (iv) 30 km/hr (v) 10 g/cm³ (vi) 20 m/s towards north

*Solution.*

(i) 5 s is a time: **scalar**.

(ii) 1000 cm³ is a volume: **scalar**.

(iii) 10 N is a force: **vector**.

(iv) 30 km/hr is a speed (no direction is given): **scalar**.

(v) 10 g/cm³ is a density: **scalar**.

(vi) 20 m/s towards the north is a velocity: **vector**.

**Example 3.** In the figure below, which vectors are (i) collinear, (ii) equal, (iii) coinitial?

![Four vectors: b⃗, c⃗ and d⃗ start at the same point O; c⃗ and d⃗ lie on one line in opposite directions; a⃗ is drawn elsewhere, parallel to c⃗, with the same length and direction](diagrams/c12-maths/ch10-example3-vectors.svg)

*Solution.*

(i) a⃗, c⃗ and d⃗ are all parallel to one line, so they are **collinear**.

(ii) a⃗ and c⃗ have the same length and the same direction, so **a⃗ = c⃗** (equal vectors).

(iii) b⃗, c⃗ and d⃗ all start at O, so they are **coinitial**.

## 10.4 Addition of Vectors

**Displacement idea.** Suppose a girl walks from A to B and then from B to C. Her net displacement is from A to C. So we define

**AB⃗ + BC⃗ = AC⃗**

This is the **triangle law of vector addition**. In general, to add a⃗ and b⃗: place the tail of b⃗ at the head of a⃗ (moving b⃗ parallel to itself if necessary). The vector from the tail of a⃗ to the head of b⃗ is a⃗ + b⃗. The three vectors form the sides of a triangle.

![Left: the triangle law, AB⃗ = a⃗ followed by BC⃗ = b⃗ gives AC⃗ = a⃗ + b⃗. Right: the parallelogram law, OA⃗ = a⃗ and OC⃗ = b⃗ from one point give the diagonal OB⃗ = a⃗ + b⃗](diagrams/c12-maths/ch10-triangle-parallelogram-law.svg)

**Going round a triangle.** In △ABC, AB⃗ + BC⃗ = AC⃗, and AC⃗ = −CA⃗. So

**AB⃗ + BC⃗ + CA⃗ = AA⃗ = 0⃗**

That is, the sum of the vectors along the three sides of a triangle, taken in order, is the zero vector.

**Subtraction.** a⃗ − b⃗ means a⃗ + (−b⃗). In the triangle law picture, replacing BC⃗ by BC'⃗ = −BC⃗ (same length, opposite direction) gives AC'⃗ = AB⃗ + BC'⃗ = AB⃗ − BC⃗.

**Parallelogram law.** If a⃗ and b⃗ are drawn from the same point O as two adjacent sides OA and OC of a parallelogram OABC, then the diagonal OB⃗ through O represents a⃗ + b⃗. This agrees with the triangle law: in the parallelogram AB⃗ = OC⃗ = b⃗, so OA⃗ + AB⃗ = OB⃗ gives a⃗ + b⃗ = OB⃗. The two laws are therefore equivalent.

**Properties of vector addition**

**Property 1 (commutative).** For any vectors a⃗ and b⃗, **a⃗ + b⃗ = b⃗ + a⃗**.

*Proof.* In the parallelogram ABCD, let AB⃗ = a⃗ and BC⃗ = b⃗. Opposite sides of a parallelogram are equal and parallel, so DC⃗ = a⃗ and AD⃗ = b⃗. In △ABC, AB⃗ + BC⃗ = AC⃗, so a⃗ + b⃗ = AC⃗. In △ADC, AD⃗ + DC⃗ = AC⃗, so b⃗ + a⃗ = AC⃗. Hence a⃗ + b⃗ = b⃗ + a⃗.

**Property 2 (associative).** For any vectors a⃗, b⃗, c⃗, **(a⃗ + b⃗) + c⃗ = a⃗ + (b⃗ + c⃗)**.

*Proof.* Draw PQ⃗ = a⃗, QR⃗ = b⃗ and RS⃗ = c⃗ head to tail. Then a⃗ + b⃗ = PQ⃗ + QR⃗ = PR⃗ and b⃗ + c⃗ = QR⃗ + RS⃗ = QS⃗. Now (a⃗ + b⃗) + c⃗ = PR⃗ + RS⃗ = PS⃗, and a⃗ + (b⃗ + c⃗) = PQ⃗ + QS⃗ = PS⃗. Both equal PS⃗.

> **Remark:** Because of the associative law, we can write a⃗ + b⃗ + c⃗ without brackets.

**Additive identity and inverse.** For every vector a⃗,

- a⃗ + 0⃗ = 0⃗ + a⃗ = a⃗, so **0⃗ is the additive identity**;
- a⃗ + (−a⃗) = (−a⃗) + a⃗ = 0⃗, so **−a⃗ is the additive inverse** of a⃗.

## 10.5 Multiplication of a Vector by a Scalar

Let a⃗ be a vector and λ a real number (a scalar). The product **λa⃗** is a vector that is **collinear with a⃗** and has

- magnitude **|λa⃗| = |λ| |a⃗|**;
- the **same direction** as a⃗ if λ > 0, and the **opposite direction** if λ < 0.

If λ = 0 then λa⃗ = 0⃗. Also, if a⃗ = 0⃗ then λa⃗ = 0⃗ for every λ.

**Geometrical meaning.** Multiplying by λ stretches the vector (if |λ| > 1), shrinks it (if |λ| < 1) and reverses it (if λ < 0). For instance 2a⃗ is twice as long as a⃗ in the same direction, and −½a⃗ is half as long in the opposite direction.

**Negative.** Taking λ = −1 gives (−1)a⃗ = −a⃗, the negative of a⃗, and a⃗ + (−a⃗) = 0⃗.

**Unit vector along a⃗.** If a⃗ ≠ 0⃗ and λ = 1/|a⃗|, then |λa⃗| = (1/|a⃗|)|a⃗| = 1. So

**â = a⃗ / |a⃗|**

is the unit vector in the direction of a⃗. A vector of magnitude k in the direction of a⃗ is k â.

### 10.5.1 Components of a vector

**Unit vectors along the axes.** Let A(1, 0, 0), B(0, 1, 0) and C(0, 0, 1) lie on the x-, y- and z-axes. Then |OA⃗| = |OB⃗| = |OC⃗| = 1, and these unit vectors are named

**î = OA⃗, ĵ = OB⃗, k̂ = OC⃗**

**Component form.** Let P(x, y, z) have position vector r⃗ = OP⃗. Drop a perpendicular PQ to the xy-plane, so Q is (x, y, 0). Going from O to Q along the x- and y-directions gives OQ⃗ = xî + yĵ, and QP⃗ = zk̂. So

**r⃗ = OP⃗ = xî + yĵ + zk̂**

This is the **component form** of r⃗.

![A point P(x, y, z) in space: going x units along OX, y units parallel to OY and z units parallel to OZ reaches P, so OP⃗ = xî + yĵ + zk̂](diagrams/c12-maths/ch10-components-3d.svg)

- x, y, z are the **scalar components** of r⃗.
- xî, yĵ, zk̂ are the **vector components** of r⃗ along the axes.
- Some books call x, y, z the rectangular components.

**Magnitude.** By Pythagoras' theorem twice, OQ² = x² + y² and OP² = OQ² + z², so

**|r⃗| = |xî + yĵ + zk̂| = √(x² + y² + z²)**

**Operations in components.** Let a⃗ = a₁î + a₂ĵ + a₃k̂ and b⃗ = b₁î + b₂ĵ + b₃k̂. Then:

- **Sum:** a⃗ + b⃗ = (a₁ + b₁)î + (a₂ + b₂)ĵ + (a₃ + b₃)k̂
- **Difference:** a⃗ − b⃗ = (a₁ − b₁)î + (a₂ − b₂)ĵ + (a₃ − b₃)k̂
- **Equality:** a⃗ = b⃗ if and only if a₁ = b₁, a₂ = b₂ and a₃ = b₃
- **Scalar multiple:** λa⃗ = (λa₁)î + (λa₂)ĵ + (λa₃)k̂

**Distributive laws.** For vectors a⃗, b⃗ and scalars k, m:

(i) ka⃗ + ma⃗ = (k + m)a⃗

(ii) k(ma⃗) = (km)a⃗

(iii) k(a⃗ + b⃗) = ka⃗ + kb⃗

Each follows by applying the component rules above.

**Collinearity test.** If b⃗ = λa⃗ for some scalar λ, then b₁î + b₂ĵ + b₃k̂ = λa₁î + λa₂ĵ + λa₃k̂, so b₁ = λa₁, b₂ = λa₂, b₃ = λa₃, that is

**b₁/a₁ = b₂/a₂ = b₃/a₃ = λ**

> **Remark:** Two non-zero vectors a⃗ and b⃗ are **collinear if and only if** b⃗ = λa⃗ for some non-zero scalar λ, that is, if and only if their corresponding components are proportional.

**Direction cosines and direction ratios from components.** For a⃗ = a₁î + a₂ĵ + a₃k̂:

- a₁, a₂, a₃ are **direction ratios** of a⃗;
- its **direction cosines** are l = a₁/|a⃗|, m = a₂/|a⃗|, n = a₃/|a⃗|;
- the unit vector along a⃗ is â = lî + mĵ + nk̂, so lî + mĵ + nk̂ is a unit vector whenever l, m, n are direction cosines.

**Example 4.** Find x, y and z so that a⃗ = xî + 2ĵ + zk̂ and b⃗ = 2î + yĵ + k̂ are equal.

*Solution.* Equal vectors have equal components: **x = 2, y = 2, z = 1**.

**Example 5.** Let a⃗ = î + 2ĵ and b⃗ = 2î + ĵ. Is |a⃗| = |b⃗|? Are a⃗ and b⃗ equal?

*Solution.* |a⃗| = √(1 + 4) = √5 and |b⃗| = √(4 + 1) = √5, so **|a⃗| = |b⃗|**. But the î-components (1 and 2) differ, so **a⃗ ≠ b⃗**. Equal magnitude does not mean equal vectors.

**Example 6.** Find the unit vector in the direction of a⃗ = 2î + 3ĵ + k̂.

*Solution.* |a⃗| = √(4 + 9 + 1) = √14. So â = a⃗/|a⃗| = **(2/√14)î + (3/√14)ĵ + (1/√14)k̂**.

**Example 7.** Find a vector of magnitude 7 units in the direction of a⃗ = î − 2ĵ.

*Solution.* |a⃗| = √(1 + 4) = √5, so â = (1/√5)î − (2/√5)ĵ. The required vector is 7â = **(7/√5)î − (14/√5)ĵ**.

**Example 8.** Find the unit vector in the direction of the sum of a⃗ = 2î + 2ĵ − 5k̂ and b⃗ = 2î + ĵ + 3k̂.

*Solution.* c⃗ = a⃗ + b⃗ = 4î + 3ĵ − 2k̂, and |c⃗| = √(16 + 9 + 4) = √29. So ĉ = **(1/√29)(4î + 3ĵ − 2k̂)** = (4/√29)î + (3/√29)ĵ − (2/√29)k̂.

**Example 9.** Write the direction ratios of a⃗ = î + ĵ − 2k̂ and hence find its direction cosines.

*Solution.* The direction ratios are the components: **1, 1, −2**. |a⃗| = √(1 + 1 + 4) = √6, so the direction cosines are **1/√6, 1/√6, −2/√6**.

### 10.5.2 Vector joining two points

Let P₁(x₁, y₁, z₁) and P₂(x₂, y₂, z₂) be two points. By the triangle law, OP₁⃗ + P₁P₂⃗ = OP₂⃗, so

P₁P₂⃗ = OP₂⃗ − OP₁⃗ = (x₂î + y₂ĵ + z₂k̂) − (x₁î + y₁ĵ + z₁k̂)

**P₁P₂⃗ = (x₂ − x₁)î + (y₂ − y₁)ĵ + (z₂ − z₁)k̂**

In words: **vector AB⃗ = (position vector of B) − (position vector of A)**, "head minus tail". Its magnitude is

|P₁P₂⃗| = √((x₂ − x₁)² + (y₂ − y₁)² + (z₂ − z₁)²), which is the distance formula.

**Example 10.** Find the vector joining P(2, 3, 0) and Q(−1, −2, −4), directed from P to Q.

*Solution.* PQ⃗ = (−1 − 2)î + (−2 − 3)ĵ + (−4 − 0)k̂ = **−3î − 5ĵ − 4k̂**.

### 10.5.3 Section formula

Let A and B have position vectors a⃗ = OA⃗ and b⃗ = OB⃗.

**Internal division.** Let R lie on the segment AB with AR : RB = m : n, that is, n·AR⃗ = m·RB⃗ (the two vectors point the same way). Let r⃗ = OR⃗. Then AR⃗ = r⃗ − a⃗ and RB⃗ = b⃗ − r⃗, so

n(r⃗ − a⃗) = m(b⃗ − r⃗)

(m + n)r⃗ = mb⃗ + na⃗

**r⃗ = (mb⃗ + na⃗)/(m + n)**

**External division.** If R lies on AB produced with AR : RB = m : n (R outside the segment, m ≠ n), then AR⃗ and RB⃗ point opposite ways, so n·AR⃗ = −m·RB⃗. That is, n(r⃗ − a⃗) = −m(b⃗ − r⃗), so (m − n)r⃗ = mb⃗ − na⃗ and

**r⃗ = (mb⃗ − na⃗)/(m − n)**

![Section formula. Left: R divides AB internally in the ratio m : n and r⃗ = (mb⃗ + na⃗)/(m + n). Right: R lies on AB produced and divides it externally, r⃗ = (mb⃗ − na⃗)/(m − n)](diagrams/c12-maths/ch10-section-formula.svg)

**Midpoint.** Taking m = n = 1 in the internal formula, the midpoint of AB has position vector

**r⃗ = (a⃗ + b⃗)/2**

> **Memory aid:** "m goes with b⃗, n goes with a⃗" — each ratio number multiplies the position vector of the **far** end.

**Example 11.** P and Q have position vectors OP⃗ = 3a⃗ − 2b⃗ and OQ⃗ = a⃗ + b⃗. Find the position vector of the point R dividing PQ in the ratio 2 : 1 (i) internally (ii) externally.

*Solution.* Here m = 2, n = 1, the first point is P and the second is Q.

(i) r⃗ = (2(a⃗ + b⃗) + 1(3a⃗ − 2b⃗))/(2 + 1) = (2a⃗ + 2b⃗ + 3a⃗ − 2b⃗)/3 = **5a⃗/3**.

(ii) r⃗ = (2(a⃗ + b⃗) − 1(3a⃗ − 2b⃗))/(2 − 1) = 2a⃗ + 2b⃗ − 3a⃗ + 2b⃗ = **4b⃗ − a⃗**.

**Example 12.** Show that A(2î − ĵ + k̂), B(î − 3ĵ − 5k̂) and C(3î − 4ĵ − 4k̂) are the vertices of a right-angled triangle.

*Solution.*

AB⃗ = (1 − 2)î + (−3 + 1)ĵ + (−5 − 1)k̂ = −î − 2ĵ − 6k̂, so |AB⃗|² = 1 + 4 + 36 = 41.

BC⃗ = (3 − 1)î + (−4 + 3)ĵ + (−4 + 5)k̂ = 2î − ĵ + k̂, so |BC⃗|² = 4 + 1 + 1 = 6.

CA⃗ = (2 − 3)î + (−1 + 4)ĵ + (1 + 4)k̂ = −î + 3ĵ + 5k̂, so |CA⃗|² = 1 + 9 + 25 = 35.

Also AB⃗ + BC⃗ + CA⃗ = 0⃗, so the three points really form a triangle (none of the three vectors is zero and they are not all along one line: AB⃗ is not a multiple of BC⃗). Since **|AB⃗|² = 41 = 6 + 35 = |BC⃗|² + |CA⃗|²**, the triangle is **right-angled at C** (by the converse of Pythagoras' theorem).

## 10.6 Product of Two Vectors

So far we have added vectors and multiplied them by numbers. There are two useful ways to multiply two vectors: the **scalar (dot) product**, whose answer is a number, and the **vector (cross) product**, whose answer is a vector. (Physics uses both: work = force · displacement is a dot product; torque = r⃗ × F⃗ is a cross product.)

### 10.6.1 Scalar (or dot) product of two vectors

**Definition.** The scalar product of two non-zero vectors a⃗ and b⃗ is

**a⃗ · b⃗ = |a⃗| |b⃗| cos θ**

where θ (0 ≤ θ ≤ π) is the angle between a⃗ and b⃗ (drawn from a common point). If a⃗ = 0⃗ or b⃗ = 0⃗, θ is not defined and we put a⃗ · b⃗ = 0.

**Observations**

1. a⃗ · b⃗ is a **real number** (a scalar).
2. For non-zero a⃗ and b⃗, **a⃗ · b⃗ = 0 if and only if a⃗ ⊥ b⃗** (because cos θ = 0 exactly when θ = π/2).
3. If θ = 0, then a⃗ · b⃗ = |a⃗||b⃗|. In particular **a⃗ · a⃗ = |a⃗|²**, since the angle between a⃗ and itself is 0.
4. If θ = π, then a⃗ · b⃗ = −|a⃗||b⃗|. In particular a⃗ · (−a⃗) = −|a⃗|².
5. For the axis unit vectors (mutually perpendicular): **î · î = ĵ · ĵ = k̂ · k̂ = 1** and **î · ĵ = ĵ · k̂ = k̂ · î = 0**.
6. The angle between two non-zero vectors: **cos θ = (a⃗ · b⃗)/(|a⃗||b⃗|)**, that is θ = cos⁻¹((a⃗ · b⃗)/(|a⃗||b⃗|)).
7. The scalar product is **commutative**: a⃗ · b⃗ = b⃗ · a⃗ (both equal |a⃗||b⃗| cos θ).

Two more properties are needed for calculation (we state them; they can be proved using projections):

**Property 1 (distributive law).** a⃗ · (b⃗ + c⃗) = a⃗ · b⃗ + a⃗ · c⃗.

**Property 2.** For any scalar λ, (λa⃗) · b⃗ = λ(a⃗ · b⃗) = a⃗ · (λb⃗).

**Dot product in components.** Let a⃗ = a₁î + a₂ĵ + a₃k̂ and b⃗ = b₁î + b₂ĵ + b₃k̂. Expanding with Properties 1 and 2,

a⃗ · b⃗ = a₁b₁(î · î) + a₁b₂(î · ĵ) + a₁b₃(î · k̂) + a₂b₁(ĵ · î) + a₂b₂(ĵ · ĵ) + a₂b₃(ĵ · k̂) + a₃b₁(k̂ · î) + a₃b₂(k̂ · ĵ) + a₃b₃(k̂ · k̂)

Using Observation 5, every mixed product vanishes and the squares give 1:

**a⃗ · b⃗ = a₁b₁ + a₂b₂ + a₃b₃**

Multiply matching components and add. Combining with Observation 6,

**cos θ = (a₁b₁ + a₂b₂ + a₃b₃) / (√(a₁² + a₂² + a₃²) √(b₁² + b₂² + b₃²))**

### 10.6.2 Projection of a vector on a line

Let AB⃗ = a⃗ make an angle θ with a directed line l. Drop a perpendicular from B to l, meeting it at C. The vector **AC⃗** is called the **projection vector** of a⃗ on l, and its signed length **|a⃗| cos θ** is the (scalar) **projection** of a⃗ on l.

![Projection: AB⃗ = a⃗ makes angle θ with the line l; BC is perpendicular to l, AC⃗ is the projection vector and its signed length is |a⃗| cos θ = a⃗ · p̂](diagrams/c12-maths/ch10-projection.svg)

**Observations**

1. If p̂ is the unit vector along l, the projection of a⃗ on l is **a⃗ · p̂** (= |a⃗|·1·cos θ).
2. The projection of a⃗ on another vector b⃗ is a⃗ · b̂, that is

**projection of a⃗ on b⃗ = (a⃗ · b⃗)/|b⃗|**

and the projection vector is ((a⃗ · b⃗)/|b⃗|) b̂.

3. If θ = 0, the projection vector of AB⃗ is AB⃗ itself; if θ = π, it is BA⃗.
4. If θ = π/2 or θ = 3π/2, the projection vector is 0⃗ (a vector perpendicular to l has zero projection on l).

**Direction cosines through dot products.** If a⃗ = a₁î + a₂ĵ + a₃k̂ makes angles α, β, γ with the axes, then

cos α = (a⃗ · î)/(|a⃗||î|) = a₁/|a⃗|, cos β = a₂/|a⃗|, cos γ = a₃/|a⃗|.

So a₁ = |a⃗| cos α, a₂ = |a⃗| cos β, a₃ = |a⃗| cos γ: **the scalar components of a vector are its projections on the axes**, and a⃗ = |a⃗|(cos α î + cos β ĵ + cos γ k̂).

**Example 13.** |a⃗| = 1, |b⃗| = 2 and a⃗ · b⃗ = 1. Find the angle between a⃗ and b⃗.

*Solution.* cos θ = (a⃗ · b⃗)/(|a⃗||b⃗|) = 1/(1 × 2) = 1/2, so **θ = π/3**.

**Example 14.** Find the angle between a⃗ = î + ĵ − k̂ and b⃗ = î − ĵ + k̂.

*Solution.* a⃗ · b⃗ = 1·1 + 1·(−1) + (−1)·1 = −1. |a⃗| = |b⃗| = √3. So cos θ = −1/3 and **θ = cos⁻¹(−1/3)** (an obtuse angle).

**Example 15.** If a⃗ = 5î − ĵ − 3k̂ and b⃗ = î + 3ĵ − 5k̂, show that a⃗ + b⃗ and a⃗ − b⃗ are perpendicular.

*Solution.* a⃗ + b⃗ = 6î + 2ĵ − 8k̂ and a⃗ − b⃗ = 4î − 4ĵ + 2k̂.

(a⃗ + b⃗) · (a⃗ − b⃗) = 24 − 8 − 16 = 0.

Both vectors are non-zero, so they are **perpendicular**. (Another way: (a⃗ + b⃗)·(a⃗ − b⃗) = |a⃗|² − |b⃗|² = 35 − 35 = 0.)

**Example 16.** Find the projection of a⃗ = 2î + 3ĵ + 2k̂ on b⃗ = î + 2ĵ + k̂.

*Solution.* a⃗ · b⃗ = 2 + 6 + 2 = 10 and |b⃗| = √6. Projection = 10/√6 = **5√6/3** (= 10/√6).

**Example 17.** Find |a⃗ − b⃗| if |a⃗| = 2, |b⃗| = 3 and a⃗ · b⃗ = 4.

*Solution.* |a⃗ − b⃗|² = (a⃗ − b⃗) · (a⃗ − b⃗) = a⃗ · a⃗ − 2a⃗ · b⃗ + b⃗ · b⃗ = 4 − 8 + 9 = 5. So **|a⃗ − b⃗| = √5**.

**Example 18.** If a⃗ is a unit vector and (x⃗ − a⃗) · (x⃗ + a⃗) = 8, find |x⃗|.

*Solution.* (x⃗ − a⃗) · (x⃗ + a⃗) = |x⃗|² + x⃗·a⃗ − a⃗·x⃗ − |a⃗|² = |x⃗|² − 1 = 8. So |x⃗|² = 9 and **|x⃗| = 3** (a magnitude is non-negative).

**Example 19 (Cauchy–Schwarz inequality).** For any two vectors a⃗ and b⃗, prove |a⃗ · b⃗| ≤ |a⃗||b⃗|.

*Solution.* If a⃗ = 0⃗ or b⃗ = 0⃗, both sides are 0 and the inequality holds as an equality. Otherwise |a⃗ · b⃗| = |a⃗||b⃗||cos θ|, and |cos θ| ≤ 1, so **|a⃗ · b⃗| ≤ |a⃗||b⃗|**.

**Example 20 (triangle inequality).** For any two vectors a⃗ and b⃗, prove |a⃗ + b⃗| ≤ |a⃗| + |b⃗|.

*Solution.* If either vector is 0⃗ the result is clear. Otherwise

|a⃗ + b⃗|² = (a⃗ + b⃗) · (a⃗ + b⃗) = |a⃗|² + 2a⃗ · b⃗ + |b⃗|²

≤ |a⃗|² + 2|a⃗ · b⃗| + |b⃗|² (since x ≤ |x| for every real x)

≤ |a⃗|² + 2|a⃗||b⃗| + |b⃗|² (by Example 19)

= (|a⃗| + |b⃗|)².

Taking non-negative square roots, **|a⃗ + b⃗| ≤ |a⃗| + |b⃗|**. Geometrically: one side of a triangle is never longer than the sum of the other two.

> **Remark:** If equality holds, |AC⃗| = |AB⃗| + |BC⃗|, and A, B, C cannot form a triangle: they are **collinear** (B lies on the segment AC). This gives a test for collinearity.

**Example 21.** Show that A(−2î + 3ĵ + 5k̂), B(î + 2ĵ + 3k̂) and C(7î − k̂) are collinear.

*Solution.*

AB⃗ = 3î − ĵ − 2k̂, |AB⃗| = √(9 + 1 + 4) = √14.

BC⃗ = 6î − 2ĵ − 4k̂, |BC⃗| = √(36 + 4 + 16) = √56 = 2√14.

AC⃗ = 9î − 3ĵ − 6k̂, |AC⃗| = √(81 + 9 + 36) = √126 = 3√14.

Since |AC⃗| = 3√14 = √14 + 2√14 = |AB⃗| + |BC⃗|, the points are **collinear**. (Also BC⃗ = 2AB⃗.)

> **Note:** In Example 21, AB⃗ + BC⃗ + CA⃗ = 0⃗ even though there is no triangle. So the condition "sum of the three vectors is 0⃗" alone does **not** prove that A, B, C form a triangle; you must also check that they are not collinear.

### 10.6.3 Vector (or cross) product of two vectors

**Right-handed system.** In Class XI you met three-dimensional coordinates. The axes OX, OY, OZ are arranged as a **right-handed system**: if the fingers of your right hand curl from the positive x-axis towards the positive y-axis, your thumb points along the positive z-axis. Likewise, a⃗, b⃗ and a third vector n̂ form a right-handed system when curling the fingers of the right hand from a⃗ to b⃗ (through the smaller angle) makes the thumb point along n̂.

**Definition.** The vector product of two non-zero vectors a⃗ and b⃗ is

**a⃗ × b⃗ = |a⃗| |b⃗| sin θ n̂**

where θ (0 ≤ θ ≤ π) is the angle between a⃗ and b⃗, and n̂ is the unit vector **perpendicular to both a⃗ and b⃗** such that a⃗, b⃗, n̂ form a right-handed system. If a⃗ = 0⃗ or b⃗ = 0⃗, θ is not defined and we put a⃗ × b⃗ = 0⃗.

![Left: a⃗ and b⃗ lie in a plane; a⃗ × b⃗ is perpendicular to that plane, pointing the way the right thumb points when the fingers curl from a⃗ to b⃗; b⃗ × a⃗ points the opposite way. Right: the parallelogram with sides a⃗ and b⃗ has height |b⃗| sin θ and area |a⃗ × b⃗|](diagrams/c12-maths/ch10-cross-product.svg)

**Observations**

1. a⃗ × b⃗ is a **vector**, perpendicular to the plane containing a⃗ and b⃗.
2. For non-zero a⃗ and b⃗, **a⃗ × b⃗ = 0⃗ if and only if a⃗ and b⃗ are parallel (collinear)**, because sin θ = 0 exactly when θ = 0 or π. In particular **a⃗ × a⃗ = 0⃗** and a⃗ × (−a⃗) = 0⃗.
3. If θ = π/2, then |a⃗ × b⃗| = |a⃗||b⃗|.
4. For the axis unit vectors: **î × î = ĵ × ĵ = k̂ × k̂ = 0⃗**, and **î × ĵ = k̂, ĵ × k̂ = î, k̂ × î = ĵ** (go round the cycle î → ĵ → k̂ → î).
5. The angle between two non-zero vectors satisfies **sin θ = |a⃗ × b⃗| / (|a⃗||b⃗|)**.
6. The vector product is **not commutative**: **a⃗ × b⃗ = −(b⃗ × a⃗)**. Turning from b⃗ to a⃗ reverses the curl of the fingers, so the thumb (n̂) reverses while the size |a⃗||b⃗| sin θ stays the same. Hence ĵ × î = −k̂, k̂ × ĵ = −î, î × k̂ = −ĵ.
7. **Area of a triangle.** If a⃗ and b⃗ are two adjacent sides of a triangle, its area is ½ × base × height = ½|b⃗| × |a⃗| sin θ, so **area of triangle = ½|a⃗ × b⃗|**.
8. **Area of a parallelogram.** If a⃗ and b⃗ are adjacent sides, the area is base × height = |a⃗| × |b⃗| sin θ, so **area of parallelogram = |a⃗ × b⃗|**.

(Observation 8 gives the geometric meaning of |a⃗ × b⃗|: it is the area of the parallelogram built on a⃗ and b⃗.)

**Two properties of the vector product**

**Property 3 (distributive over addition).** a⃗ × (b⃗ + c⃗) = a⃗ × b⃗ + a⃗ × c⃗.

**Property 4.** For any scalar λ, λ(a⃗ × b⃗) = (λa⃗) × b⃗ = a⃗ × (λb⃗).

(The proof of Property 3 is beyond our scope; it is checked in components in Exercise 10.4, Q7.)

**Cross product in components.** Let a⃗ = a₁î + a₂ĵ + a₃k̂ and b⃗ = b₁î + b₂ĵ + b₃k̂. Using Properties 3 and 4,

a⃗ × b⃗ = a₁b₁(î × î) + a₁b₂(î × ĵ) + a₁b₃(î × k̂) + a₂b₁(ĵ × î) + a₂b₂(ĵ × ĵ) + a₂b₃(ĵ × k̂) + a₃b₁(k̂ × î) + a₃b₂(k̂ × ĵ) + a₃b₃(k̂ × k̂)

= a₁b₂k̂ − a₁b₃ĵ − a₂b₁k̂ + a₂b₃î + a₃b₁ĵ − a₃b₂î

= (a₂b₃ − a₃b₂)î − (a₁b₃ − a₃b₁)ĵ + (a₁b₂ − a₂b₁)k̂

This is exactly the expansion of a determinant along its first row:

```
          | î    ĵ    k̂  |
a⃗ × b⃗ =  | a₁   a₂   a₃ |
          | b₁   b₂   b₃ |
```

**How to compute:** write the components of a⃗ in the second row and those of b⃗ in the third, then expand: the î-component is a₂b₃ − a₃b₂, the ĵ-component is −(a₁b₃ − a₃b₁), the k̂-component is a₁b₂ − a₂b₁. Do not forget the minus sign on the middle term.

**Example 22.** Find |a⃗ × b⃗| if a⃗ = 2î + ĵ + 3k̂ and b⃗ = 3î + 5ĵ − 2k̂.

*Solution.*

```
          | î   ĵ    k̂ |
a⃗ × b⃗ =  | 2   1    3 |
          | 3   5   −2 |
```

= î(1·(−2) − 3·5) − ĵ(2·(−2) − 3·3) + k̂(2·5 − 1·3) = −17î + 13ĵ + 7k̂.

|a⃗ × b⃗| = √(289 + 169 + 49) = **√507** (= 13√3).

**Example 23.** Find a unit vector perpendicular to each of a⃗ + b⃗ and a⃗ − b⃗, where a⃗ = î + ĵ + k̂ and b⃗ = î + 2ĵ + 3k̂.

*Solution.* a⃗ + b⃗ = 2î + 3ĵ + 4k̂ and a⃗ − b⃗ = −ĵ − 2k̂. A vector perpendicular to both is their cross product:

```
                       | î    ĵ    k̂ |
(a⃗ + b⃗) × (a⃗ − b⃗) =  | 2    3    4 |
                       | 0   −1   −2 |
```

= î(−6 + 4) − ĵ(−4 − 0) + k̂(−2 − 0) = −2î + 4ĵ − 2k̂.

Its magnitude is √(4 + 16 + 4) = √24 = 2√6. The required unit vector is **(−î + 2ĵ − k̂)/√6** = −(1/√6)î + (2/√6)ĵ − (1/√6)k̂.

> **Note:** Two unit vectors are perpendicular to any plane, pointing opposite ways. So **(î − 2ĵ + k̂)/√6** is also a correct answer. In such questions write ± (or give either one).

**Example 24.** Find the area of the triangle with vertices A(1, 1, 1), B(1, 2, 3) and C(2, 3, 1).

*Solution.* AB⃗ = ĵ + 2k̂ and AC⃗ = î + 2ĵ.

```
            | î   ĵ   k̂ |
AB⃗ × AC⃗ =  | 0   1   2 |
            | 1   2   0 |
```

= î(0 − 4) − ĵ(0 − 2) + k̂(0 − 1) = −4î + 2ĵ − k̂, with magnitude √(16 + 4 + 1) = √21.

Area = ½|AB⃗ × AC⃗| = **√21/2 square units**.

**Example 25.** Find the area of the parallelogram whose adjacent sides are a⃗ = 3î + ĵ + 4k̂ and b⃗ = î − ĵ + k̂.

*Solution.*

```
          | î    ĵ   k̂ |
a⃗ × b⃗ =  | 3    1   4 |
          | 1   −1   1 |
```

= î(1 + 4) − ĵ(3 − 4) + k̂(−3 − 1) = 5î + ĵ − 4k̂.

Area = |a⃗ × b⃗| = √(25 + 1 + 16) = **√42 square units**.

### Miscellaneous Examples

**Example 26.** Write all the unit vectors in the XY-plane.

*Solution.* Let r⃗ = xî + yĵ be a unit vector in the XY-plane making an angle θ with the positive x-axis. Its components are x = |r⃗| cos θ = cos θ and y = |r⃗| sin θ = sin θ. So

**r⃗ = cos θ î + sin θ ĵ**, 0 ≤ θ < 2π.

Check: |r⃗| = √(cos²θ + sin²θ) = 1. As θ runs from 0 to 2π, the head of r⃗ traces the unit circle; every unit vector of the plane appears exactly once.

**Example 27.** The position vectors of A, B, C, D are î + ĵ + k̂, 2î + 5ĵ, 3î + 2ĵ − 3k̂ and î − 6ĵ − k̂. Find the angle between AB⃗ and CD⃗. Deduce that AB⃗ and CD⃗ are collinear.

*Solution.* AB⃗ = (2 − 1)î + (5 − 1)ĵ + (0 − 1)k̂ = î + 4ĵ − k̂, |AB⃗| = √18 = 3√2.

CD⃗ = (1 − 3)î + (−6 − 2)ĵ + (−1 + 3)k̂ = −2î − 8ĵ + 2k̂, |CD⃗| = √72 = 6√2.

AB⃗ · CD⃗ = −2 − 32 − 2 = −36. So cos θ = −36/(3√2 × 6√2) = −36/36 = −1, giving **θ = π**.

The angle between them is π, so they point in exactly opposite directions along parallel lines: **AB⃗ and CD⃗ are collinear** (indeed CD⃗ = −2AB⃗).

**Example 28.** a⃗, b⃗, c⃗ satisfy |a⃗| = 3, |b⃗| = 4, |c⃗| = 5, and each is perpendicular to the sum of the other two. Find |a⃗ + b⃗ + c⃗|.

*Solution.* We are given a⃗ · (b⃗ + c⃗) = 0, b⃗ · (c⃗ + a⃗) = 0 and c⃗ · (a⃗ + b⃗) = 0. Adding these, 2(a⃗ · b⃗ + b⃗ · c⃗ + c⃗ · a⃗) = 0. Now

|a⃗ + b⃗ + c⃗|² = |a⃗|² + |b⃗|² + |c⃗|² + 2(a⃗ · b⃗ + b⃗ · c⃗ + c⃗ · a⃗) = 9 + 16 + 25 + 0 = 50.

So **|a⃗ + b⃗ + c⃗| = √50 = 5√2**.

**Example 29.** a⃗ + b⃗ + c⃗ = 0⃗, |a⃗| = 3, |b⃗| = 4 and |c⃗| = 2. Find μ = a⃗ · b⃗ + b⃗ · c⃗ + c⃗ · a⃗.

*Solution.* Since a⃗ + b⃗ + c⃗ = 0⃗, its square is zero:

0 = |a⃗ + b⃗ + c⃗|² = |a⃗|² + |b⃗|² + |c⃗|² + 2μ = 9 + 16 + 4 + 2μ.

So 2μ = −29 and **μ = −29/2**.

**Example 30.** For α⃗ = 3î − ĵ and β⃗ = 2î + ĵ − 3k̂, express β⃗ as β⃗₁ + β⃗₂, where β⃗₁ is parallel to α⃗ and β⃗₂ is perpendicular to α⃗.

*Solution.* Since β⃗₁ ∥ α⃗, write β⃗₁ = λα⃗ = 3λî − λĵ. Then

β⃗₂ = β⃗ − β⃗₁ = (2 − 3λ)î + (1 + λ)ĵ − 3k̂.

β⃗₂ ⊥ α⃗ means β⃗₂ · α⃗ = 0: 3(2 − 3λ) − (1 + λ) + 0 = 0, so 5 − 10λ = 0 and λ = 1/2.

Hence **β⃗₁ = (3/2)î − (1/2)ĵ** and **β⃗₂ = (1/2)î + (3/2)ĵ − 3k̂**. (Check: β⃗₁ + β⃗₂ = 2î + ĵ − 3k̂ ✔ and β⃗₂ · α⃗ = 3/2 − 3/2 = 0 ✔.)

## Summary

- The position vector of P(x, y, z) is OP⃗ = r⃗ = xî + yĵ + zk̂, and |r⃗| = √(x² + y² + z²).
- The scalar components of a vector are its direction ratios; they are its projections on the three axes.
- If a vector has magnitude r and direction ratios a, b, c, its direction cosines are l = a/r, m = b/r, n = c/r, and l² + m² + n² = 1.
- The vectors along the three sides of a triangle, taken in order, add up to 0⃗.
- The sum of two coinitial vectors is the diagonal (through their common point) of the parallelogram they span.
- λa⃗ has magnitude |λ||a⃗|; it points the same way as a⃗ if λ > 0 and the opposite way if λ < 0.
- The unit vector along a non-zero vector a⃗ is â = a⃗/|a⃗|.
- If A and B have position vectors a⃗ and b⃗, the point dividing AB in the ratio m : n has position vector (mb⃗ + na⃗)/(m + n) internally and (mb⃗ − na⃗)/(m − n) externally.
- a⃗ · b⃗ = |a⃗||b⃗| cos θ; so cos θ = (a⃗ · b⃗)/(|a⃗||b⃗|), and a⃗ · b⃗ = a₁b₁ + a₂b₂ + a₃b₃ in components.
- a⃗ × b⃗ = |a⃗||b⃗| sin θ n̂, where n̂ is perpendicular to both and a⃗, b⃗, n̂ form a right-handed system; in components it is the determinant with rows î ĵ k̂ / a₁ a₂ a₃ / b₁ b₂ b₃.
- Sum, difference and scalar multiple in components: add, subtract or multiply corresponding components.

## Historical Note

The word *vector* comes from the Latin *vehere*, "to carry". The idea of a directed quantity grew slowly:

- Physicists such as **Simon Stevin** (around 1586) already combined forces by what we now call the parallelogram law, though without vector notation.
- Around 1800, **Caspar Wessel** and **Jean-Robert Argand** represented complex numbers as directed segments in a plane, which made addition of such segments natural.
- In 1843 **W. R. Hamilton** invented *quaternions*, four-part numbers whose "vector part" behaved like a directed line in space; he is credited with the name *vector*. His dot-and-cross ideas were hidden inside quaternion multiplication.
- In the 1880s **J. W. Gibbs** (USA) and **Oliver Heaviside** (England) separated the vector part from quaternions and set up vector analysis much as we use it now, with separate scalar (dot) and vector (cross) products. Their system spread quickly through physics, especially electromagnetism.

## Key formulas

| Idea | Formula or rule |
|---|---|
| Position vector of P(x, y, z) | r⃗ = xî + yĵ + zk̂, │r⃗│ = √(x² + y² + z²) |
| Direction cosines of a⃗ = a₁î + a₂ĵ + a₃k̂ | l = a₁/│a⃗│, m = a₂/│a⃗│, n = a₃/│a⃗│; l² + m² + n² = 1 |
| Unit vector | â = a⃗/│a⃗│ |
| Vector joining two points | AB⃗ = (x₂ − x₁)î + (y₂ − y₁)ĵ + (z₂ − z₁)k̂ = b⃗ − a⃗ |
| Collinear vectors | b⃗ = λa⃗ ⇔ b₁/a₁ = b₂/a₂ = b₃/a₃ |
| Section formula (internal / external) | (mb⃗ + na⃗)/(m + n) / (mb⃗ − na⃗)/(m − n) |
| Midpoint | (a⃗ + b⃗)/2 |
| Dot product | a⃗ · b⃗ = │a⃗││b⃗│ cos θ = a₁b₁ + a₂b₂ + a₃b₃ |
| Angle between vectors | cos θ = (a⃗ · b⃗)/(│a⃗││b⃗│) |
| Perpendicular | a⃗ · b⃗ = 0 |
| Projection of a⃗ on b⃗ | (a⃗ · b⃗)/│b⃗│ |
| Cross product | a⃗ × b⃗ = │a⃗││b⃗│ sin θ n̂ = (a₂b₃ − a₃b₂)î − (a₁b₃ − a₃b₁)ĵ + (a₁b₂ − a₂b₁)k̂ |
| Parallel | a⃗ × b⃗ = 0⃗ |
| Areas | parallelogram = │a⃗ × b⃗│; triangle = ½│a⃗ × b⃗│; parallelogram from diagonals d⃗₁, d⃗₂ = ½│d⃗₁ × d⃗₂│ |
| Unit products | î · î = 1, î · ĵ = 0; î × ĵ = k̂, ĵ × k̂ = î, k̂ × î = ĵ, î × î = 0⃗ |

## Common mistakes

- Writing AB⃗ as (position vector of A) − (position vector of B). It is always **head minus tail**: b⃗ − a⃗.
- Mixing up the section formula: for AR : RB = m : n, m multiplies b⃗ (the far end from A), not a⃗.
- Forgetting the minus sign on the ĵ-term when expanding the cross-product determinant.
- Writing a⃗ × b⃗ = b⃗ × a⃗. The cross product changes sign when the order changes.
- Treating a⃗ · b⃗ as a vector or a⃗ × b⃗ as a number.
- Concluding a⃗ = 0⃗ or b⃗ = 0⃗ from a⃗ · b⃗ = 0. Two non-zero perpendicular vectors also give 0.
- Giving only one unit vector when asked for "a unit vector perpendicular to both": both ±(a⃗ × b⃗)/|a⃗ × b⃗| are correct.
- Using ½|a⃗ × b⃗| for a parallelogram (that is the triangle) or |d⃗₁ × d⃗₂| when diagonals are given (it should be ½|d⃗₁ × d⃗₂|).
- Thinking a² + b² + c² = 1 for direction ratios; only direction cosines satisfy l² + m² + n² = 1.

## NCERT exercise solutions

### Exercise 10.1

**1.** Represent graphically a displacement of 40 km, 30° east of north.

*Solution.* Draw the compass directions N, S, E, W through a point O. Take a scale, say 1 cm = 10 km. "30° east of north" means: start facing north and turn 30° towards the east. Draw OP of length 4 cm making an angle of 30° with ON, on the east side of ON, and put an arrowhead at P. **OP⃗ represents the displacement: magnitude 40 km, direction 30° east of north.**

**2.** Classify each measure as a scalar or a vector: (i) 10 kg (ii) 2 metres north-west (iii) 40° (iv) 40 watt (v) 10⁻¹⁹ coulomb (vi) 20 m/s².

*Solution.*

(i) 10 kg is a mass: **scalar**.

(ii) 2 m north-west is a displacement (magnitude and direction): **vector**.

(iii) 40° is an angle: **scalar**.

(iv) 40 W is power: **scalar**.

(v) 10⁻¹⁹ C is a charge: **scalar**.

(vi) 20 m/s² is an acceleration: **vector**.

**3.** Classify each quantity as scalar or vector: (i) time period (ii) distance (iii) force (iv) velocity (v) work done.

*Solution.* (i) time period: **scalar**; (ii) distance: **scalar**; (iii) force: **vector**; (iv) velocity: **vector**; (v) work done: **scalar** (work is the dot product of force and displacement, a number).

**4.** In the figure (a square with a vector along each side), identify (i) coinitial vectors (ii) equal vectors (iii) collinear but not equal vectors.

![A square with a⃗ along the bottom side (left to right), b⃗ up the right side, c⃗ along the top side (right to left) and d⃗ up the left side](diagrams/c12-maths/ch10-square-vectors.svg)

*Solution.* In the NCERT figure, a⃗ and d⃗ start from the same corner, b⃗ and d⃗ run up opposite sides in the same direction, and a⃗ and c⃗ run along opposite sides in opposite directions (as in the figure above).

(i) **a⃗ and d⃗** are coinitial (same starting corner).

(ii) **b⃗ and d⃗** are equal (opposite sides of a square: same length, same direction).

(iii) **a⃗ and c⃗** are collinear (parallel) but not equal, because they point in opposite directions (c⃗ = −a⃗).

**5.** State whether each statement is true or false.

(i) a⃗ and −a⃗ are collinear.

(ii) Two collinear vectors are always equal in magnitude.

(iii) Two vectors having the same magnitude are collinear.

(iv) Two collinear vectors having the same magnitude are equal.

*Solution.*

(i) **True.** −a⃗ lies along the same line as a⃗ (opposite direction), so they are parallel.

(ii) **False.** a⃗ and 3a⃗ are collinear but have different magnitudes.

(iii) **False.** î and ĵ both have magnitude 1 but are perpendicular, not parallel.

(iv) **False.** a⃗ and −a⃗ are collinear with the same magnitude, but they point in opposite directions, so they are not equal.

### Exercise 10.2

**1.** Find the magnitudes of a⃗ = î + ĵ + k̂, b⃗ = 2î − 7ĵ − 3k̂ and c⃗ = (1/√3)î + (1/√3)ĵ − (1/√3)k̂.

*Solution.*

|a⃗| = √(1 + 1 + 1) = **√3**.

|b⃗| = √(4 + 49 + 9) = **√62**.

|c⃗| = √(1/3 + 1/3 + 1/3) = √1 = **1**.

**2.** Write two different vectors having the same magnitude.

*Solution.* For example a⃗ = î − 2ĵ + 3k̂ and b⃗ = 2î + ĵ − 3k̂. Both have magnitude √(1 + 4 + 9) = √14 = √(4 + 1 + 9), but their components differ, so they are different vectors. (Many other answers are possible.)

**3.** Write two different vectors having the same direction.

*Solution.* For example p⃗ = î + ĵ + k̂ and q⃗ = 2î + 2ĵ + 2k̂ = 2p⃗. Both have direction cosines 1/√3, 1/√3, 1/√3, so they point the same way, but |p⃗| = √3 and |q⃗| = 2√3, so they are different vectors.

**4.** Find x and y if 2î + 3ĵ and xî + yĵ are equal.

*Solution.* Equal vectors have equal components: **x = 2, y = 3**.

**5.** Find the scalar and vector components of the vector with initial point (2, 1) and terminal point (−5, 7).

*Solution.* The vector is (−5 − 2)î + (7 − 1)ĵ = −7î + 6ĵ.

**Scalar components: −7 and 6. Vector components: −7î and 6ĵ.**

**6.** Find the sum of a⃗ = î − 2ĵ + k̂, b⃗ = −2î + 4ĵ + 5k̂ and c⃗ = î − 6ĵ − 7k̂.

*Solution.* Add the components: (1 − 2 + 1)î + (−2 + 4 − 6)ĵ + (1 + 5 − 7)k̂ = **−4ĵ − k̂**.

**7.** Find the unit vector in the direction of a⃗ = î + ĵ + 2k̂.

*Solution.* |a⃗| = √(1 + 1 + 4) = √6, so â = **(1/√6)î + (1/√6)ĵ + (2/√6)k̂**.

**8.** Find the unit vector in the direction of PQ⃗, where P(1, 2, 3) and Q(4, 5, 6).

*Solution.* PQ⃗ = 3î + 3ĵ + 3k̂, |PQ⃗| = √27 = 3√3. Unit vector = (3î + 3ĵ + 3k̂)/(3√3) = **(1/√3)î + (1/√3)ĵ + (1/√3)k̂**.

**9.** For a⃗ = 2î − ĵ + 2k̂ and b⃗ = −î + ĵ − k̂, find the unit vector in the direction of a⃗ + b⃗.

*Solution.* a⃗ + b⃗ = î + 0ĵ + k̂, with magnitude √2. Unit vector = **(1/√2)î + (1/√2)k̂**.

**10.** Find a vector in the direction of 5î − ĵ + 2k̂ with magnitude 8 units.

*Solution.* |5î − ĵ + 2k̂| = √(25 + 1 + 4) = √30. The unit vector is (5î − ĵ + 2k̂)/√30, so the required vector is

(8/√30)(5î − ĵ + 2k̂) = **(40/√30)î − (8/√30)ĵ + (16/√30)k̂**.

**11.** Show that 2î − 3ĵ + 4k̂ and −4î + 6ĵ − 8k̂ are collinear.

*Solution.* Let a⃗ = 2î − 3ĵ + 4k̂ and b⃗ = −4î + 6ĵ − 8k̂. Then b⃗ = −2(2î − 3ĵ + 4k̂) = −2a⃗. Since b⃗ = λa⃗ with λ = −2, **the vectors are collinear** (they point in opposite directions, and |b⃗| = 2|a⃗|).

**12.** Find the direction cosines of î + 2ĵ + 3k̂.

*Solution.* Magnitude = √(1 + 4 + 9) = √14. Direction cosines: **1/√14, 2/√14, 3/√14**.

**13.** Find the direction cosines of the vector joining A(1, 2, −3) and B(−1, −2, 1), directed from A to B.

*Solution.* AB⃗ = (−1 − 1)î + (−2 − 2)ĵ + (1 + 3)k̂ = −2î − 4ĵ + 4k̂, |AB⃗| = √(4 + 16 + 16) = 6.

Direction cosines: −2/6, −4/6, 4/6, that is **−1/3, −2/3, 2/3**.

**14.** Show that î + ĵ + k̂ is equally inclined to the axes OX, OY and OZ.

*Solution.* Let a⃗ = î + ĵ + k̂, so |a⃗| = √3. Its direction cosines are 1/√3, 1/√3, 1/√3. If α, β, γ are its angles with the axes, then cos α = cos β = cos γ = 1/√3, and since each angle lies in [0, π], **α = β = γ = cos⁻¹(1/√3)**. So the vector is equally inclined to the three axes.

**15.** P and Q have position vectors î + 2ĵ − k̂ and −î + ĵ + k̂. Find the position vector of the point R dividing PQ in the ratio 2 : 1 (i) internally (ii) externally.

*Solution.* Let p⃗ = î + 2ĵ − k̂ and q⃗ = −î + ĵ + k̂, with m = 2, n = 1.

(i) r⃗ = (2q⃗ + p⃗)/3 = (−2î + 2ĵ + 2k̂ + î + 2ĵ − k̂)/3 = (−î + 4ĵ + k̂)/3 = **−(1/3)î + (4/3)ĵ + (1/3)k̂**.

(ii) r⃗ = (2q⃗ − p⃗)/(2 − 1) = −2î + 2ĵ + 2k̂ − î − 2ĵ + k̂ = **−3î + 3k̂**.

**16.** Find the position vector of the midpoint of the segment joining P(2, 3, 4) and Q(4, 1, −2).

*Solution.* r⃗ = ((2î + 3ĵ + 4k̂) + (4î + ĵ − 2k̂))/2 = (6î + 4ĵ + 2k̂)/2 = **3î + 2ĵ + k̂**.

**17.** Show that A, B, C with position vectors a⃗ = 3î − 4ĵ − 4k̂, b⃗ = 2î − ĵ + k̂ and c⃗ = î − 3ĵ − 5k̂ form the vertices of a right-angled triangle.

*Solution.*

AB⃗ = b⃗ − a⃗ = −î + 3ĵ + 5k̂, |AB⃗|² = 1 + 9 + 25 = 35.

BC⃗ = c⃗ − b⃗ = −î − 2ĵ − 6k̂, |BC⃗|² = 1 + 4 + 36 = 41.

CA⃗ = a⃗ − c⃗ = 2î − ĵ + k̂, |CA⃗|² = 4 + 1 + 1 = 6.

AB⃗ and BC⃗ are not parallel (−1/−1 ≠ 3/−2), so A, B, C form a triangle. Since **|AB⃗|² + |CA⃗|² = 35 + 6 = 41 = |BC⃗|²**, the triangle is **right-angled at A**.

**18.** In triangle ABC, which statement is **not** true?

(A) AB⃗ + BC⃗ + CA⃗ = 0⃗ (B) AB⃗ + BC⃗ − AC⃗ = 0⃗ (C) AB⃗ + BC⃗ − CA⃗ = 0⃗ (D) AB⃗ − CB⃗ + CA⃗ = 0⃗

*Solution.* By the triangle law AB⃗ + BC⃗ = AC⃗.

(A) AB⃗ + BC⃗ + CA⃗ = AC⃗ + CA⃗ = 0⃗: true.

(B) AB⃗ + BC⃗ − AC⃗ = AC⃗ − AC⃗ = 0⃗: true.

(C) AB⃗ + BC⃗ − CA⃗ = AC⃗ + AC⃗ = 2AC⃗ ≠ 0⃗: **not true**.

(D) AB⃗ − CB⃗ + CA⃗ = AB⃗ + BC⃗ + CA⃗ = 0⃗: true.

**Answer: (C).**

**19.** If a⃗ and b⃗ are two collinear vectors, which of the following are incorrect?

(A) b⃗ = λa⃗ for some scalar λ (B) a⃗ = ±b⃗ (C) the respective components of a⃗ and b⃗ are proportional (D) both vectors have the same direction but different magnitudes

*Solution.* (A) is correct: collinear vectors are scalar multiples of each other. (C) is correct: this is the same fact written with components. (D) is incorrect: collinear vectors may point in **opposite** directions (for example a⃗ and −2a⃗), and they may also have equal magnitudes. (B) is also not true in general: a⃗ = ±b⃗ holds only when |a⃗| = |b⃗|; for example a⃗ and 3a⃗ are collinear but a⃗ ≠ ±3a⃗.

**Answer: (D)** (the option given in the NCERT answer key). Strictly, (B) also fails in general, so the incorrect statements are (B) and (D).

### Exercise 10.3

**1.** Find the angle between a⃗ and b⃗ if |a⃗| = √3, |b⃗| = 2 and a⃗ · b⃗ = √6.

*Solution.* cos θ = √6/(√3 × 2) = √2/2 = 1/√2, so **θ = π/4**.

**2.** Find the angle between î − 2ĵ + 3k̂ and 3î − 2ĵ + k̂.

*Solution.* Dot product = 3 + 4 + 3 = 10. Each vector has magnitude √14. cos θ = 10/14 = 5/7, so **θ = cos⁻¹(5/7)**.

**3.** Find the projection of î − ĵ on î + ĵ.

*Solution.* (î − ĵ) · (î + ĵ) = 1 − 1 = 0, so the projection = 0/√2 = **0** (the two vectors are perpendicular).

**4.** Find the projection of î + 3ĵ + 7k̂ on 7î − ĵ + 8k̂.

*Solution.* Dot product = 7 − 3 + 56 = 60. |7î − ĵ + 8k̂| = √(49 + 1 + 64) = √114.

Projection = **60/√114** (= 10√114/19).

**5.** Show that (1/7)(2î + 3ĵ + 6k̂), (1/7)(3î − 6ĵ + 2k̂) and (1/7)(6î + 2ĵ − 3k̂) are unit vectors, mutually perpendicular.

*Solution.* Call them a⃗, b⃗, c⃗.

|a⃗| = (1/7)√(4 + 9 + 36) = 7/7 = 1; |b⃗| = (1/7)√(9 + 36 + 4) = 1; |c⃗| = (1/7)√(36 + 4 + 9) = 1. So all three are **unit vectors**.

a⃗ · b⃗ = (1/49)(6 − 18 + 12) = 0; b⃗ · c⃗ = (1/49)(18 − 12 − 6) = 0; c⃗ · a⃗ = (1/49)(12 + 6 − 18) = 0.

So they are **mutually perpendicular**.

**6.** Find |a⃗| and |b⃗| if (a⃗ + b⃗) · (a⃗ − b⃗) = 8 and |a⃗| = 8|b⃗|.

*Solution.* (a⃗ + b⃗) · (a⃗ − b⃗) = |a⃗|² − |b⃗|² = 8. Put |a⃗| = 8|b⃗|: 64|b⃗|² − |b⃗|² = 8, so 63|b⃗|² = 8 and |b⃗|² = 8/63.

**|b⃗| = √(8/63) = 2√2/(3√7)** (= 2√14/21) and **|a⃗| = 8|b⃗| = 16√2/(3√7)** (= 16√14/21).

**7.** Evaluate (3a⃗ − 5b⃗) · (2a⃗ + 7b⃗).

*Solution.* Expand using the distributive law and a⃗ · b⃗ = b⃗ · a⃗:

6a⃗ · a⃗ + 21a⃗ · b⃗ − 10b⃗ · a⃗ − 35b⃗ · b⃗ = **6|a⃗|² + 11a⃗ · b⃗ − 35|b⃗|²**.

**8.** Find the magnitudes of two vectors a⃗ and b⃗ of equal magnitude whose angle is 60° and whose scalar product is 1/2.

*Solution.* Let |a⃗| = |b⃗| = x. Then a⃗ · b⃗ = x · x · cos 60° = x²/2 = 1/2, so x² = 1 and **|a⃗| = |b⃗| = 1**.

**9.** Find |x⃗| if a⃗ is a unit vector and (x⃗ − a⃗) · (x⃗ + a⃗) = 12.

*Solution.* |x⃗|² − |a⃗|² = 12, so |x⃗|² = 13 and **|x⃗| = √13**.

**10.** a⃗ = 2î + 2ĵ + 3k̂, b⃗ = −î + 2ĵ + k̂ and c⃗ = 3î + ĵ. Find λ such that a⃗ + λb⃗ is perpendicular to c⃗.

*Solution.* a⃗ + λb⃗ = (2 − λ)î + (2 + 2λ)ĵ + (3 + λ)k̂. Perpendicular to c⃗ means

(a⃗ + λb⃗) · c⃗ = 3(2 − λ) + 1(2 + 2λ) + 0 = 8 − λ = 0, so **λ = 8**.

**11.** Show that |a⃗|b⃗ + |b⃗|a⃗ is perpendicular to |a⃗|b⃗ − |b⃗|a⃗, for any two non-zero vectors a⃗ and b⃗.

*Solution.* (|a⃗|b⃗ + |b⃗|a⃗) · (|a⃗|b⃗ − |b⃗|a⃗)

= |a⃗|²(b⃗ · b⃗) − |a⃗||b⃗|(b⃗ · a⃗) + |b⃗||a⃗|(a⃗ · b⃗) − |b⃗|²(a⃗ · a⃗)

= |a⃗|²|b⃗|² − |b⃗|²|a⃗|² = 0 (the middle terms cancel since a⃗ · b⃗ = b⃗ · a⃗).

A zero dot product means the vectors are **perpendicular** (when both are non-zero; if one of them is 0⃗ the statement holds trivially).

**12.** If a⃗ · a⃗ = 0 and a⃗ · b⃗ = 0, what can be concluded about b⃗?

*Solution.* a⃗ · a⃗ = |a⃗|² = 0 gives a⃗ = 0⃗. Then a⃗ · b⃗ = 0 holds for **every** vector b⃗. So **b⃗ can be any vector**; nothing can be concluded about it.

**13.** a⃗, b⃗, c⃗ are unit vectors with a⃗ + b⃗ + c⃗ = 0⃗. Find a⃗ · b⃗ + b⃗ · c⃗ + c⃗ · a⃗.

*Solution.* 0 = |a⃗ + b⃗ + c⃗|² = |a⃗|² + |b⃗|² + |c⃗|² + 2(a⃗ · b⃗ + b⃗ · c⃗ + c⃗ · a⃗) = 3 + 2S. So **S = −3/2**.

**14.** If either a⃗ = 0⃗ or b⃗ = 0⃗, then a⃗ · b⃗ = 0. Is the converse true? Justify with an example.

*Solution.* **No.** Take a⃗ = 2î + 4ĵ + 3k̂ and b⃗ = 3î + 3ĵ − 6k̂. Then a⃗ · b⃗ = 6 + 12 − 18 = 0, but neither vector is zero (|a⃗| = √29, |b⃗| = √54). They are simply perpendicular.

**15.** A(1, 2, 3), B(−1, 0, 0) and C(0, 1, 2) are the vertices of △ABC. Find ∠ABC. (∠ABC is the angle between BA⃗ and BC⃗.)

*Solution.* BA⃗ = (1 + 1)î + (2 − 0)ĵ + (3 − 0)k̂ = 2î + 2ĵ + 3k̂, |BA⃗| = √17.

BC⃗ = (0 + 1)î + (1 − 0)ĵ + (2 − 0)k̂ = î + ĵ + 2k̂, |BC⃗| = √6.

BA⃗ · BC⃗ = 2 + 2 + 6 = 10. cos ∠ABC = 10/(√17 √6) = 10/√102.

**∠ABC = cos⁻¹(10/√102).**

**16.** Show that A(1, 2, 7), B(2, 6, 3) and C(3, 10, −1) are collinear.

*Solution.* AB⃗ = î + 4ĵ − 4k̂ and BC⃗ = î + 4ĵ − 4k̂. So |AB⃗| = |BC⃗| = √33 and AC⃗ = 2î + 8ĵ − 8k̂ has |AC⃗| = 2√33. Since |AC⃗| = |AB⃗| + |BC⃗| (equivalently BC⃗ = AB⃗, with B common), **A, B and C are collinear**.

**17.** Show that 2î − ĵ + k̂, î − 3ĵ − 5k̂ and 3î − 4ĵ − 4k̂ are the position vectors of the vertices of a right-angled triangle.

*Solution.* Let these be A, B, C.

AB⃗ = −î − 2ĵ − 6k̂, |AB⃗|² = 41. BC⃗ = 2î − ĵ + k̂, |BC⃗|² = 6. CA⃗ = −î + 3ĵ + 5k̂, |CA⃗|² = 35.

Check with the dot product: BC⃗ · CA⃗ = −2 − 3 + 5 = 0, so BC ⊥ CA. The points are not collinear (AB⃗ is not a multiple of BC⃗), so **△ABC is right-angled at C**. (Also 41 = 6 + 35.)

**18.** If a⃗ is a non-zero vector of magnitude a and λ is a non-zero scalar, then λa⃗ is a unit vector if

(A) λ = 1 (B) λ = −1 (C) a = |λ| (D) a = 1/|λ|

*Solution.* |λa⃗| = |λ| a = 1 exactly when a = 1/|λ|. **Answer: (D).**

### Exercise 10.4

**1.** Find |a⃗ × b⃗| if a⃗ = î − 7ĵ + 7k̂ and b⃗ = 3î − 2ĵ + 2k̂.

*Solution.*

```
          | î    ĵ   k̂ |
a⃗ × b⃗ =  | 1   −7   7 |
          | 3   −2   2 |
```

= î(−14 + 14) − ĵ(2 − 21) + k̂(−2 + 21) = 0î + 19ĵ + 19k̂.

|a⃗ × b⃗| = √(361 + 361) = **19√2**.

**2.** Find a unit vector perpendicular to each of a⃗ + b⃗ and a⃗ − b⃗, where a⃗ = 3î + 2ĵ + 2k̂ and b⃗ = î + 2ĵ − 2k̂.

*Solution.* a⃗ + b⃗ = 4î + 4ĵ and a⃗ − b⃗ = 2î + 4k̂.

```
                       | î   ĵ   k̂ |
(a⃗ + b⃗) × (a⃗ − b⃗) =  | 4   4   0 |
                       | 2   0   4 |
```

= î(16 − 0) − ĵ(16 − 0) + k̂(0 − 8) = 16î − 16ĵ − 8k̂, with magnitude √(256 + 256 + 64) = 24.

Required unit vector = **±(1/24)(16î − 16ĵ − 8k̂) = ±((2/3)î − (2/3)ĵ − (1/3)k̂)**.

**3.** A unit vector a⃗ makes angles π/3 with î, π/4 with ĵ and an acute angle θ with k̂. Find θ and the components of a⃗.

*Solution.* Its direction cosines are cos(π/3) = 1/2, cos(π/4) = 1/√2 and cos θ. Since l² + m² + n² = 1:

1/4 + 1/2 + cos²θ = 1, so cos²θ = 1/4 and cos θ = 1/2 (θ is acute, so cos θ > 0).

**θ = π/3**, and since |a⃗| = 1, **a⃗ = (1/2)î + (1/√2)ĵ + (1/2)k̂**.

**4.** Show that (a⃗ − b⃗) × (a⃗ + b⃗) = 2(a⃗ × b⃗).

*Solution.* Using the distributive law:

(a⃗ − b⃗) × (a⃗ + b⃗) = a⃗ × a⃗ + a⃗ × b⃗ − b⃗ × a⃗ − b⃗ × b⃗

= 0⃗ + a⃗ × b⃗ + a⃗ × b⃗ − 0⃗ (since a⃗ × a⃗ = b⃗ × b⃗ = 0⃗ and −b⃗ × a⃗ = a⃗ × b⃗)

= **2(a⃗ × b⃗)**.

**5.** Find λ and μ if (2î + 6ĵ + 27k̂) × (î + λĵ + μk̂) = 0⃗.

*Solution.*

```
| î   ĵ    k̂ |
| 2   6   27 |   = î(6μ − 27λ) − ĵ(2μ − 27) + k̂(2λ − 6) = 0⃗
| 1   λ    μ |
```

So 6μ − 27λ = 0, 2μ − 27 = 0 and 2λ − 6 = 0. These give **λ = 3** and **μ = 27/2**, and then 6(27/2) − 27(3) = 81 − 81 = 0 ✔. (The two vectors are parallel: 1/2 = 3/6 = (27/2)/27.)

**6.** Given a⃗ · b⃗ = 0 and a⃗ × b⃗ = 0⃗, what can you conclude about a⃗ and b⃗?

*Solution.* If both were non-zero, a⃗ · b⃗ = 0 would make them perpendicular and a⃗ × b⃗ = 0⃗ would make them parallel. A pair of non-zero vectors cannot be both. So **either a⃗ = 0⃗ or b⃗ = 0⃗** (or both).

**7.** For a⃗ = a₁î + a₂ĵ + a₃k̂, b⃗ = b₁î + b₂ĵ + b₃k̂ and c⃗ = c₁î + c₂ĵ + c₃k̂, show that a⃗ × (b⃗ + c⃗) = a⃗ × b⃗ + a⃗ × c⃗.

*Solution.* b⃗ + c⃗ = (b₁ + c₁)î + (b₂ + c₂)ĵ + (b₃ + c₃)k̂. So

a⃗ × (b⃗ + c⃗) = [a₂(b₃ + c₃) − a₃(b₂ + c₂)]î − [a₁(b₃ + c₃) − a₃(b₁ + c₁)]ĵ + [a₁(b₂ + c₂) − a₂(b₁ + c₁)]k̂

= [(a₂b₃ − a₃b₂) + (a₂c₃ − a₃c₂)]î − [(a₁b₃ − a₃b₁) + (a₁c₃ − a₃c₁)]ĵ + [(a₁b₂ − a₂b₁) + (a₁c₂ − a₂c₁)]k̂

Collect the b-terms and the c-terms separately:

= {(a₂b₃ − a₃b₂)î − (a₁b₃ − a₃b₁)ĵ + (a₁b₂ − a₂b₁)k̂} + {(a₂c₃ − a₃c₂)î − (a₁c₃ − a₃c₁)ĵ + (a₁c₂ − a₂c₁)k̂}

= **a⃗ × b⃗ + a⃗ × c⃗**.

**8.** If either a⃗ = 0⃗ or b⃗ = 0⃗, then a⃗ × b⃗ = 0⃗. Is the converse true? Justify with an example.

*Solution.* **No.** Take a⃗ = 2î + 3ĵ + 4k̂ and b⃗ = 4î + 6ĵ + 8k̂ = 2a⃗.

```
          | î   ĵ   k̂ |
a⃗ × b⃗ =  | 2   3   4 |   = î(24 − 24) − ĵ(16 − 16) + k̂(12 − 12) = 0⃗
          | 4   6   8 |
```

Yet |a⃗| = √29 ≠ 0 and |b⃗| = 2√29 ≠ 0. The cross product is zero because the vectors are parallel.

**9.** Find the area of the triangle with vertices A(1, 1, 2), B(2, 3, 5) and C(1, 5, 5).

*Solution.* AB⃗ = î + 2ĵ + 3k̂ and AC⃗ = 0î + 4ĵ + 3k̂.

```
            | î   ĵ   k̂ |
AB⃗ × AC⃗ =  | 1   2   3 |   = î(6 − 12) − ĵ(3 − 0) + k̂(4 − 0) = −6î − 3ĵ + 4k̂
            | 0   4   3 |
```

|AB⃗ × AC⃗| = √(36 + 9 + 16) = √61. Area = **√61/2 square units**.

**10.** Find the area of the parallelogram whose adjacent sides are a⃗ = î − ĵ + 3k̂ and b⃗ = 2î − 7ĵ + k̂.

*Solution.*

```
          | î    ĵ   k̂ |
a⃗ × b⃗ =  | 1   −1   3 |   = î(−1 + 21) − ĵ(1 − 6) + k̂(−7 + 2) = 20î + 5ĵ − 5k̂
          | 2   −7   1 |
```

Area = |a⃗ × b⃗| = √(400 + 25 + 25) = √450 = **15√2 square units**.

**11.** |a⃗| = 3 and |b⃗| = √2/3. Then a⃗ × b⃗ is a unit vector if the angle between a⃗ and b⃗ is

(A) π/6 (B) π/4 (C) π/3 (D) π/2

*Solution.* |a⃗ × b⃗| = |a⃗||b⃗| sin θ = 3 × (√2/3) × sin θ = √2 sin θ = 1, so sin θ = 1/√2 and θ = π/4 (θ = 3π/4 also satisfies this but is not offered). **Answer: (B).**

**12.** The area of the rectangle with vertices A, B, C, D having position vectors −î + (1/2)ĵ + 4k̂, î + (1/2)ĵ + 4k̂, î − (1/2)ĵ + 4k̂ and −î − (1/2)ĵ + 4k̂ is

(A) 1/2 (B) 1 (C) 2 (D) 4

*Solution.* AB⃗ = 2î and BC⃗ = −ĵ are adjacent sides. AB⃗ × BC⃗ = 2î × (−ĵ) = −2k̂, with magnitude 2. (Directly: length 2 × breadth 1 = 2.) **Answer: (C) 2.**

### Miscellaneous Exercise on Chapter 10

**1.** Write the unit vector in the XY-plane making an angle of 30° with the positive x-axis.

*Solution.* By Example 26, it is cos 30° î + sin 30° ĵ = **(√3/2)î + (1/2)ĵ**.

**2.** Find the scalar components and the magnitude of the vector joining P(x₁, y₁, z₁) and Q(x₂, y₂, z₂).

*Solution.* PQ⃗ = (x₂ − x₁)î + (y₂ − y₁)ĵ + (z₂ − z₁)k̂.

**Scalar components: x₂ − x₁, y₂ − y₁, z₂ − z₁.**

**Magnitude: |PQ⃗| = √((x₂ − x₁)² + (y₂ − y₁)² + (z₂ − z₁)²).**

**3.** A girl walks 4 km towards the west, then 3 km in a direction 30° east of north, and stops. Find her displacement from the starting point.

*Solution.* Take î towards the east and ĵ towards the north, with the start at O.

First walk: OA⃗ = −4î.

Second walk: 3 km at 30° east of north. Its east component is 3 sin 30° = 3/2 and its north component is 3 cos 30° = 3√3/2, so AB⃗ = (3/2)î + (3√3/2)ĵ.

Displacement OB⃗ = OA⃗ + AB⃗ = (−4 + 3/2)î + (3√3/2)ĵ = **−(5/2)î + (3√3/2)ĵ**.

Its magnitude is √(25/4 + 27/4) = √13 km (about 3.6 km), towards the north-west side.

**4.** If a⃗ = b⃗ + c⃗, is it true that |a⃗| = |b⃗| + |c⃗|? Justify.

*Solution.* **Not in general.** If b⃗ and c⃗ are two sides of a triangle and a⃗ is the third, then by the triangle inequality |a⃗| < |b⃗| + |c⃗|. For example b⃗ = î and c⃗ = ĵ give a⃗ = î + ĵ, with |a⃗| = √2 but |b⃗| + |c⃗| = 2. Equality holds only when b⃗ and c⃗ point in the same direction.

**5.** Find x such that x(î + ĵ + k̂) is a unit vector.

*Solution.* |x(î + ĵ + k̂)| = |x|√3 = 1, so |x| = 1/√3 and **x = ±1/√3**.

**6.** Find a vector of magnitude 5 units parallel to the resultant of a⃗ = 2î + 3ĵ − k̂ and b⃗ = î − 2ĵ + k̂.

*Solution.* Resultant c⃗ = a⃗ + b⃗ = 3î + ĵ + 0k̂, |c⃗| = √10.

Required vector = 5ĉ = (5/√10)(3î + ĵ) = **(3√10/2)î + (√10/2)ĵ** (that is, (15/√10)î + (5/√10)ĵ). The opposite vector −5ĉ is also parallel to c⃗.

**7.** For a⃗ = î + ĵ + k̂, b⃗ = 2î − ĵ + 3k̂ and c⃗ = î − 2ĵ + k̂, find a unit vector parallel to 2a⃗ − b⃗ + 3c⃗.

*Solution.* 2a⃗ − b⃗ + 3c⃗ = (2 − 2 + 3)î + (2 + 1 − 6)ĵ + (2 − 3 + 3)k̂ = 3î − 3ĵ + 2k̂, with magnitude √(9 + 9 + 4) = √22.

Unit vector = **(1/√22)(3î − 3ĵ + 2k̂)** = (3/√22)î − (3/√22)ĵ + (2/√22)k̂.

**8.** Show that A(1, −2, −8), B(5, 0, −2) and C(11, 3, 7) are collinear, and find the ratio in which B divides AC.

*Solution.* AB⃗ = 4î + 2ĵ + 6k̂ and BC⃗ = 6î + 3ĵ + 9k̂ = (3/2)AB⃗. So AB⃗ and BC⃗ are parallel with the common point B: **A, B, C are collinear**. (Lengths: |AB⃗| = √56 = 2√14, |BC⃗| = √126 = 3√14, |AC⃗| = √350 = 5√14 = 2√14 + 3√14.)

Let B divide AC in the ratio λ : 1. Then b⃗ = (λc⃗ + a⃗)/(λ + 1):

5î − 2k̂ = ((11λ + 1)î + (3λ − 2)ĵ + (7λ − 8)k̂)/(λ + 1).

From the î-components: 5λ + 5 = 11λ + 1, so λ = 2/3. (Check ĵ: 3(2/3) − 2 = 0 ✔; k̂: (14/3 − 8)/(5/3) = −2 ✔.)

So **B divides AC internally in the ratio 2 : 3** (as also seen from |AB⃗| : |BC⃗| = 2√14 : 3√14).

**9.** P and Q have position vectors 2a⃗ + b⃗ and a⃗ − 3b⃗. Find the position vector of R dividing PQ externally in the ratio 1 : 2, and show that P is the midpoint of RQ.

*Solution.* External division with m = 1, n = 2:

OR⃗ = (1·(a⃗ − 3b⃗) − 2·(2a⃗ + b⃗))/(1 − 2) = (a⃗ − 3b⃗ − 4a⃗ − 2b⃗)/(−1) = (−3a⃗ − 5b⃗)/(−1) = **3a⃗ + 5b⃗**.

Midpoint of RQ = ((3a⃗ + 5b⃗) + (a⃗ − 3b⃗))/2 = (4a⃗ + 2b⃗)/2 = 2a⃗ + b⃗ = OP⃗. So **P is the midpoint of RQ**.

**10.** Two adjacent sides of a parallelogram are 2î − 4ĵ + 5k̂ and î − 2ĵ − 3k̂. Find the unit vector parallel to its diagonal, and its area.

*Solution.* Let a⃗ = 2î − 4ĵ + 5k̂ and b⃗ = î − 2ĵ − 3k̂. The diagonal from their common vertex is a⃗ + b⃗ = 3î − 6ĵ + 2k̂, with magnitude √(9 + 36 + 4) = 7.

Unit vector along the diagonal = **(1/7)(3î − 6ĵ + 2k̂)** = (3/7)î − (6/7)ĵ + (2/7)k̂.

(The other diagonal a⃗ − b⃗ = î − 2ĵ + 8k̂ gives the unit vector (î − 2ĵ + 8k̂)/√69; NCERT takes a⃗ + b⃗.)

Area:

```
          | î    ĵ    k̂ |
a⃗ × b⃗ =  | 2   −4    5 |   = î(12 + 10) − ĵ(−6 − 5) + k̂(−4 + 4) = 22î + 11ĵ + 0k̂
          | 1   −2   −3 |
```

Area = |a⃗ × b⃗| = √(484 + 121) = √605 = **11√5 square units**.

**11.** Show that the direction cosines of a vector equally inclined to OX, OY and OZ are ±(1/√3, 1/√3, 1/√3).

*Solution.* Let the vector make the same angle α with each axis. Then its direction cosines are l = m = n = cos α. Since l² + m² + n² = 1, 3cos²α = 1, so cos α = ±1/√3. Hence the direction cosines are **(1/√3, 1/√3, 1/√3) or (−1/√3, −1/√3, −1/√3)**, that is ±(1/√3, 1/√3, 1/√3).

**12.** a⃗ = î + 4ĵ + 2k̂, b⃗ = 3î − 2ĵ + 7k̂ and c⃗ = 2î − ĵ + 4k̂. Find a vector d⃗ perpendicular to both a⃗ and b⃗ with c⃗ · d⃗ = 15.

*Solution.* A vector perpendicular to both a⃗ and b⃗ is parallel to a⃗ × b⃗:

```
          | î    ĵ   k̂ |
a⃗ × b⃗ =  | 1    4   2 |   = î(28 + 4) − ĵ(7 − 6) + k̂(−2 − 12) = 32î − ĵ − 14k̂
          | 3   −2   7 |
```

So d⃗ = λ(32î − ĵ − 14k̂). Then c⃗ · d⃗ = λ(64 + 1 − 56) = 9λ = 15, so λ = 5/3.

**d⃗ = (5/3)(32î − ĵ − 14k̂) = (160/3)î − (5/3)ĵ − (70/3)k̂.**

**13.** The scalar product of î + ĵ + k̂ with a unit vector along the sum of 2î + 4ĵ − 5k̂ and λî + 2ĵ + 3k̂ is equal to 1. Find λ.

*Solution.* Sum s⃗ = (2 + λ)î + 6ĵ − 2k̂, |s⃗| = √((2 + λ)² + 36 + 4) = √(λ² + 4λ + 44).

(î + ĵ + k̂) · s⃗/|s⃗| = (2 + λ + 6 − 2)/√(λ² + 4λ + 44) = (λ + 6)/√(λ² + 4λ + 44) = 1.

Squaring: λ² + 12λ + 36 = λ² + 4λ + 44, so 8λ = 8 and **λ = 1**. (Check: λ + 6 = 7 > 0 and √(1 + 4 + 44) = 7 ✔.)

**14.** a⃗, b⃗, c⃗ are mutually perpendicular vectors of equal magnitude. Show that a⃗ + b⃗ + c⃗ is equally inclined to a⃗, b⃗ and c⃗.

*Solution.* Let |a⃗| = |b⃗| = |c⃗| = k, and a⃗ · b⃗ = b⃗ · c⃗ = c⃗ · a⃗ = 0.

|a⃗ + b⃗ + c⃗|² = k² + k² + k² + 0 = 3k², so |a⃗ + b⃗ + c⃗| = √3 k.

Angle α with a⃗: cos α = (a⃗ + b⃗ + c⃗) · a⃗/(√3 k · k) = (k² + 0 + 0)/(√3 k²) = 1/√3.

In the same way, the angles β with b⃗ and γ with c⃗ satisfy cos β = cos γ = 1/√3. So **α = β = γ = cos⁻¹(1/√3)**: the sum is equally inclined to all three.

**15.** Prove that (a⃗ + b⃗) · (a⃗ + b⃗) = |a⃗|² + |b⃗|² if and only if a⃗ and b⃗ are perpendicular, for non-zero a⃗ and b⃗.

*Solution.* (a⃗ + b⃗) · (a⃗ + b⃗) = |a⃗|² + 2a⃗ · b⃗ + |b⃗|² always. So

(a⃗ + b⃗) · (a⃗ + b⃗) = |a⃗|² + |b⃗|² ⇔ 2a⃗ · b⃗ = 0 ⇔ a⃗ · b⃗ = 0 ⇔ **a⃗ ⊥ b⃗** (since both are non-zero).

(This is Pythagoras' theorem in vector form.)

**16.** If θ is the angle between a⃗ and b⃗, then a⃗ · b⃗ ≥ 0 only when

(A) 0 < θ < π/2 (B) 0 ≤ θ ≤ π/2 (C) 0 < θ < π (D) 0 ≤ θ ≤ π

*Solution.* a⃗ · b⃗ = |a⃗||b⃗| cos θ ≥ 0 ⇔ cos θ ≥ 0 ⇔ 0 ≤ θ ≤ π/2 (θ lies in [0, π]). **Answer: (B).**

**17.** a⃗ and b⃗ are unit vectors and θ is the angle between them. Then a⃗ + b⃗ is a unit vector if

(A) θ = π/4 (B) θ = π/3 (C) θ = π/2 (D) θ = 2π/3

*Solution.* |a⃗ + b⃗|² = 1 + 1 + 2cos θ = 2 + 2cos θ. For this to equal 1: cos θ = −1/2, so θ = 2π/3. **Answer: (D).**

**18.** The value of î · (ĵ × k̂) + ĵ · (î × k̂) + k̂ · (î × ĵ) is

(A) 0 (B) −1 (C) 1 (D) 3

*Solution.* ĵ × k̂ = î, î × k̂ = −ĵ and î × ĵ = k̂. So the value is î · î + ĵ · (−ĵ) + k̂ · k̂ = 1 − 1 + 1 = 1. **Answer: (C).**

**19.** If θ is the angle between any two vectors a⃗ and b⃗, then |a⃗ · b⃗| = |a⃗ × b⃗| when θ is

(A) 0 (B) π/4 (C) π/2 (D) π

*Solution.* |a⃗||b⃗||cos θ| = |a⃗||b⃗| sin θ, so |cos θ| = sin θ, which happens at θ = π/4 (or 3π/4, not offered). Check the others: at θ = 0 or π, |a⃗ · b⃗| = |a⃗||b⃗| but |a⃗ × b⃗| = 0; at θ = π/2 it is the other way round. **Answer: (B).**

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** If a⃗ and b⃗ are unit vectors inclined at an angle θ, prove that |a⃗ − b⃗| = 2 sin(θ/2).

::: solve
Step: Write the square of the magnitude as a dot product: |a⃗ − b⃗|² = (a⃗ − b⃗) · (a⃗ − b⃗) = |a⃗|² − 2a⃗ · b⃗ + |b⃗|².
Step: Both are unit vectors and a⃗ · b⃗ = cos θ, so |a⃗ − b⃗|² = 1 − 2cos θ + 1 = 2(1 − cos θ).
Step: Use 1 − cos θ = 2sin²(θ/2): |a⃗ − b⃗|² = 4sin²(θ/2).
Step: Since 0 ≤ θ ≤ π, θ/2 lies in [0, π/2], so sin(θ/2) ≥ 0 and the positive square root is 2 sin(θ/2).
Answer: Since a magnitude is the square root of a dot product, |a⃗ − b⃗|² = (a⃗ − b⃗) · (a⃗ − b⃗) = |a⃗|² + |b⃗|² − 2a⃗ · b⃗. For unit vectors |a⃗| = |b⃗| = 1 and a⃗ · b⃗ = 1 × 1 × cos θ = cos θ, so |a⃗ − b⃗|² = 2 − 2cos θ = 2(1 − cos θ) = 4sin²(θ/2). The angle between two vectors lies between 0 and π, so θ/2 is between 0 and π/2 and sin(θ/2) is not negative. Taking the non-negative square root gives |a⃗ − b⃗| = 2 sin(θ/2), as required.
:::

**Q2.** Find a vector of magnitude 6 that is perpendicular to both a⃗ = 2î − ĵ + 2k̂ and b⃗ = 4î − ĵ + 3k̂.

::: solve
Step: A vector perpendicular to both is parallel to a⃗ × b⃗. Expand the determinant with rows î ĵ k̂ / 2 −1 2 / 4 −1 3.
Step: î((−1)(3) − (2)(−1)) − ĵ((2)(3) − (2)(4)) + k̂((2)(−1) − (−1)(4)) = −î + 2ĵ + 2k̂.
Step: Its magnitude is √(1 + 4 + 4) = 3, so the unit vectors are ±(−î + 2ĵ + 2k̂)/3.
Step: Multiply by 6: ±(−2î + 4ĵ + 4k̂). Check: (−2)(2) + 4(−1) + 4(2) = 0 and (−2)(4) + 4(−1) + 4(3) = 0.
Answer: Any vector perpendicular to both a⃗ and b⃗ is parallel to their cross product. Expanding the determinant, a⃗ × b⃗ = î(−3 + 2) − ĵ(6 − 8) + k̂(−2 + 4) = −î + 2ĵ + 2k̂, whose magnitude is √(1 + 4 + 4) = 3. So the unit vectors perpendicular to both are ±(1/3)(−î + 2ĵ + 2k̂). Multiplying by 6, the required vectors are −2î + 4ĵ + 4k̂ and 2î − 4ĵ − 4k̂. Both have dot product zero with a⃗ and with b⃗, and both have magnitude √(4 + 16 + 16) = 6.
:::

### Long answer question (5 marks)

**Q3.** Let a⃗ = î + ĵ + k̂ and b⃗ = ĵ − k̂. Find a vector c⃗ such that a⃗ × c⃗ = b⃗ and a⃗ · c⃗ = 3. Explain why such a c⃗ can exist only because a⃗ · b⃗ = 0.

::: solve
Step: Let c⃗ = xî + yĵ + zk̂. Expanding the determinant with rows î ĵ k̂ / 1 1 1 / x y z gives a⃗ × c⃗ = (z − y)î + (x − z)ĵ + (y − x)k̂.
Step: Compare with b⃗ = 0î + 1ĵ − 1k̂: z − y = 0, x − z = 1, y − x = −1 (the third follows from the first two).
Step: The dot condition gives x + y + z = 3. With z = y and x = y + 1: 3y + 1 = 3, so y = 2/3.
Step: Then z = 2/3 and x = 5/3, so c⃗ = (5/3)î + (2/3)ĵ + (2/3)k̂. Check a⃗ × c⃗ = ĵ − k̂ and a⃗ · c⃗ = 3.
Step: a⃗ × c⃗ is always perpendicular to a⃗, so a⃗ × c⃗ = b⃗ is possible only if a⃗ · b⃗ = 0; here a⃗ · b⃗ = 0 + 1 − 1 = 0.
Answer: Let c⃗ = xî + yĵ + zk̂. Expanding the determinant with rows î, ĵ, k̂; 1, 1, 1; x, y, z gives a⃗ × c⃗ = (z − y)î + (x − z)ĵ + (y − x)k̂. For this to equal b⃗ = ĵ − k̂ we need z − y = 0, x − z = 1 and y − x = −1. The three equations are not independent (they add up to 0 = 0), so the cross-product condition alone cannot fix c⃗: any vector λa⃗ can be added to one solution without changing a⃗ × c⃗.
Answer: The second condition removes this freedom. a⃗ · c⃗ = x + y + z = 3. Putting z = y and x = y + 1 gives (y + 1) + y + y = 3, so 3y = 2 and y = 2/3. Hence z = 2/3 and x = 5/3, and c⃗ = (5/3)î + (2/3)ĵ + (2/3)k̂ = (1/3)(5î + 2ĵ + 2k̂). Checking: a⃗ × c⃗ = (2/3 − 2/3)î + (5/3 − 2/3)ĵ + (2/3 − 5/3)k̂ = ĵ − k̂ = b⃗, and a⃗ · c⃗ = 5/3 + 2/3 + 2/3 = 3.
Answer: Such a c⃗ can exist only because b⃗ is perpendicular to a⃗. The vector a⃗ × c⃗ is, by definition, perpendicular to a⃗ for every c⃗, so the equation a⃗ × c⃗ = b⃗ has no solution unless a⃗ · b⃗ = 0. Here a⃗ · b⃗ = 0 + 1 − 1 = 0, so the equation is consistent, and the dot-product condition then picks out exactly one vector, c⃗ = (5î + 2ĵ + 2k̂)/3.
:::

## Practice questions

1. (1 mark) Find the unit vector in the direction of 6î − 2ĵ + 3k̂.
2. (1 mark) If |a⃗| = 4, |b⃗| = 3 and a⃗ · b⃗ = 6, find the angle between a⃗ and b⃗.
3. (2 marks) Find λ if 2î + λĵ + k̂ and î − 2ĵ + 3k̂ are perpendicular.
4. (2 marks) Find the projection of a⃗ = 2î − ĵ + k̂ on b⃗ = î + 2ĵ + 2k̂.
5. (2 marks) The diagonals of a parallelogram are d⃗₁ = 3î + ĵ − 2k̂ and d⃗₂ = î − 3ĵ + 4k̂. Find its area.
6. (3 marks) Find the position vector of the point R that divides the join of P(1, 2, −1) and Q(4, −1, 5) externally in the ratio 2 : 1.
7. (3 marks) If a⃗ + b⃗ + c⃗ = 0⃗ with |a⃗| = 3, |b⃗| = 5 and |c⃗| = 7, find the angle between a⃗ and b⃗.
8. (3 marks) Find the unit vectors perpendicular to both a⃗ = î + ĵ + k̂ and b⃗ = î − ĵ + 2k̂.
9. (5 marks) A(1, 2, 3), B(2, −1, 4) and C(4, 5, −1) are the vertices of a triangle. Find (a) the area of △ABC, (b) cos A, and (c) the length of the altitude from C to AB.
10. (Case-based, 4 marks) A drone takes off from its base O. In the first leg it flies along a⃗ = 2î + 3ĵ + 6k̂ (in km), and in the second leg along b⃗ = 4î − 3ĵ (in km).
(a) How far does it fly in the first leg? (1)
(b) Find the direction cosines of the first leg. (1)
(c) Find its final displacement from O and the cosine of the angle between the two legs. (2)

### Answers

1. |6î − 2ĵ + 3k̂| = √(36 + 4 + 9) = 7, so the unit vector is **(6/7)î − (2/7)ĵ + (3/7)k̂**.
2. cos θ = 6/(4 × 3) = 1/2, so **θ = π/3**.
3. 2 − 2λ + 3 = 0, so **λ = 5/2**.
4. a⃗ · b⃗ = 2 − 2 + 2 = 2 and |b⃗| = 3, so the projection is **2/3**.
5. d⃗₁ × d⃗₂ = −2î − 14ĵ − 10k̂, magnitude √300 = 10√3. Area = ½|d⃗₁ × d⃗₂| = **5√3 square units**.
6. r⃗ = (2q⃗ − p⃗)/(2 − 1) = 2(4î − ĵ + 5k̂) − (î + 2ĵ − k̂) = **7î − 4ĵ + 11k̂**.
7. c⃗ = −(a⃗ + b⃗), so 49 = 9 + 25 + 2a⃗ · b⃗, giving a⃗ · b⃗ = 15/2. cos θ = (15/2)/(3 × 5) = 1/2, so **θ = π/3 (60°)**.
8. a⃗ × b⃗ = 3î − ĵ − 2k̂, magnitude √14. Unit vectors: **±(3î − ĵ − 2k̂)/√14**.
9. AB⃗ = î − 3ĵ + k̂, AC⃗ = 3î + 3ĵ − 4k̂. (a) AB⃗ × AC⃗ = 9î + 7ĵ + 12k̂, magnitude √274, so **area = √274/2 square units**. (b) AB⃗ · AC⃗ = 3 − 9 − 4 = −10, |AB⃗| = √11, |AC⃗| = √34, so **cos A = −10/√374** (angle A is obtuse). (c) Area = ½ × AB × h, so h = √274/√11 = **√(274/11) ≈ 4.99 units**.
10. (a) |a⃗| = √(4 + 9 + 36) = **7 km**. (b) **2/7, 3/7, 6/7**. (c) Displacement a⃗ + b⃗ = **6î + 0ĵ + 6k̂**, magnitude **6√2 km**. a⃗ · b⃗ = 8 − 9 + 0 = −1 and |b⃗| = 5, so cos θ = **−1/35**.
