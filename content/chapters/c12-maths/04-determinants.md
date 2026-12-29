---
title: Determinants
chapter: 4
summary: The determinant of a square matrix of order 1, 2 and 3 and how to expand it, the area of a triangle and collinearity using determinants, minors and cofactors, the adjoint and inverse of a square matrix, singular and non-singular matrices, consistency and inconsistency of systems of linear equations, and solving systems of linear equations in two or three variables using the inverse of a matrix. NCERT Class 12 Mathematics, Chapter 4, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Mathematics Part I, Class 12, Chapter 4, current rationalised book), in book order:

- ✅ 4.1 Introduction · determinants and systems of linear equations · applications in science, economics and engineering
- ✅ 4.2 Determinant · when a system of two equations has a unique solution · 4.2.1 Determinant of a matrix of order one · 4.2.2 Determinant of a matrix of order two · Examples 1–2 · 4.2.3 Determinant of a matrix of order 3 × 3 (expansion along R1, R2, C1) · Examples 3–5 · Remarks (row or column with most zeros, sign rule, |kA| = kⁿ|A|)
- ✅ 4.3 Area of a Triangle · formula as a determinant · remarks on sign, given area and collinearity · Examples 6–7
- ✅ 4.4 Minors and Cofactors · definitions · expansion using cofactors · row × cofactors of another row = 0 · Examples 8–11
- ✅ 4.5 Adjoint and Inverse of a Matrix · 4.5.1 Adjoint of a matrix · Theorem 1 (A(adj A) = (adj A)A = |A|I) · singular and non-singular matrices · Theorem 2 · Theorem 3 (|AB| = |A||B|) · |adj A| = |A|ⁿ⁻¹ · Theorem 4 (A⁻¹ exists ⇔ |A| ≠ 0, A⁻¹ = (1/|A|) adj A) · Examples 12–15
- ✅ 4.6 Applications of Determinants and Matrices · consistent and inconsistent systems · 4.6.1 Solution of a system of linear equations using the inverse of a matrix (Case I: |A| ≠ 0; Case II: |A| = 0) · Examples 16–18
- ✅ Miscellaneous Example 19
- ✅ Summary
- ✅ All NCERT exercise questions solved (Exercise 4.1, 4.2, 4.3, 4.4, 4.5 and the Miscellaneous Exercise on Chapter 4)

> **CBSE 2026-27:** This chapter is part of **Unit II Algebra**, which carries **10 marks** for Chapters 3 and 4 together. The syllabus covers: the determinant of a square matrix (**up to 3 × 3**), **minors, cofactors** and the use of determinants to find the **area of a triangle**; the **adjoint and inverse** of a square matrix; **consistency, inconsistency and the number of solutions** of a system of linear equations, by examples; and **solving systems of linear equations in two or three variables (having a unique solution) using the inverse of a matrix**. The section **Properties of Determinants** (and its exercise and examples, and "evaluate without expanding" questions) was removed from the book in the 2023 rationalisation and is not examined.

## 4.1 Introduction

In Chapter 3 we saw that a system of linear equations can be written in matrix form. For example, the system

a₁x + b₁y = c₁
a₂x + b₂y = c₂

can be written as

```
[ a₁  b₁ ] [ x ]   [ c₁ ]
[ a₂  b₂ ] [ y ] = [ c₂ ]
```

Whether this system has a **unique solution** depends on a single number made from the coefficients: a₁b₂ − a₂b₁. If this number is **not zero**, the system has exactly one solution. (For example, with a₁ = 1, b₁ = 1, a₂ = 2, b₂ = 2 the number is 0, and indeed x + y = c₁ and 2x + 2y = c₂ either have no solution or infinitely many.) This number, which **determines** whether there is a unique solution, is called the **determinant** of the coefficient matrix [a₁ b₁; a₂ b₂], and is written

```
| a₁  b₁ |
| a₂  b₂ |  = a₁b₂ − a₂b₁
```

Determinants are used widely in science, economics, social science and engineering. In this chapter we study determinants of order up to 3 with **real entries**, use them to find the **area of a triangle**, define **minors, cofactors and the adjoint** of a matrix, find the **inverse** of a square matrix, and use it to decide whether a system of linear equations is **consistent** and to **solve** it.

## 4.2 Determinant

To every **square matrix** A = [aᵢⱼ] of order n we can associate a number (real or complex) called the **determinant of A**. It is written **det A**, **|A|** or **Δ**.

So a determinant is a **function** that takes a square matrix and gives a number: if M is the set of square matrices and K is the set of numbers, then f : M → K with f(A) = k, where k is the determinant of A.

For example, if

```
A = [ a  b ]       then   |A| = | a  b | = det A
    [ c  d ]                    | c  d |
```

**Remarks.**

1. Only **square matrices** have determinants.
2. For a matrix A, |A| is read as "**determinant of A**", not "modulus of A". (It can be negative.)

### 4.2.1 Determinant of a matrix of order one

If A = [a] is a matrix of order 1, its determinant is **det A = |a| = a** (the number itself, not its absolute value).

### 4.2.2 Determinant of a matrix of order two

If

```
A = [ a₁₁  a₁₂ ]       then   det A = | a₁₁  a₁₂ | = a₁₁a₂₂ − a₂₁a₁₂
    [ a₂₁  a₂₂ ]                      | a₂₁  a₂₂ |
```

In words: **(product of the leading diagonal) − (product of the other diagonal)**.

**Example 1.** Evaluate

```
|  2  4 |
| −1  2 |
```

*Solution.* = 2(2) − 4(−1) = 4 + 4 = **8**.

**Example 2.** Evaluate

```
|   x     x + 1 |
| x − 1     x   |
```

*Solution.* = x · x − (x + 1)(x − 1) = x² − (x² − 1) = **1**.

### 4.2.3 Determinant of a matrix of order 3 × 3

A determinant of order 3 is found by writing it in terms of determinants of order 2. This is called **expanding** the determinant along a row (or a column). There are **six** ways to expand a 3 × 3 determinant (along each of the 3 rows R₁, R₂, R₃ and each of the 3 columns C₁, C₂, C₃), and **all six give the same value**.

Let

```
      | a₁₁  a₁₂  a₁₃ |
|A| = | a₂₁  a₂₂  a₂₃ |
      | a₃₁  a₃₂  a₃₃ |
```

**Expansion along the first row (R₁).**

*Step 1:* Multiply a₁₁ by (−1)¹⁺¹ (the sum of its row and column numbers is 2, so the sign is +) and by the 2 × 2 determinant left after deleting row 1 and column 1:

(−1)¹⁺¹ a₁₁ · | a₂₂ a₂₃ ; a₃₂ a₃₃ |

*Step 2:* Multiply a₁₂ by (−1)¹⁺² (sign −) and by the determinant left after deleting row 1 and column 2:

(−1)¹⁺² a₁₂ · | a₂₁ a₂₃ ; a₃₁ a₃₃ |

*Step 3:* Multiply a₁₃ by (−1)¹⁺³ (sign +) and by the determinant left after deleting row 1 and column 3:

(−1)¹⁺³ a₁₃ · | a₂₁ a₂₂ ; a₃₁ a₃₂ |

*Step 4:* Add the three terms:

**|A| = a₁₁(a₂₂a₃₃ − a₃₂a₂₃) − a₁₂(a₂₁a₃₃ − a₃₁a₂₃) + a₁₃(a₂₁a₃₂ − a₃₁a₂₂)**

= a₁₁a₂₂a₃₃ − a₁₁a₃₂a₂₃ − a₁₂a₂₁a₃₃ + a₁₂a₃₁a₂₃ + a₁₃a₂₁a₃₂ − a₁₃a₃₁a₂₂ … (1)

(Here we write | p q ; r s | for the 2 × 2 determinant with rows p, q and r, s.)

**Expansion along the second row (R₂).** The signs in row 2 are (−1)²⁺¹ = −, (−1)²⁺² = +, (−1)²⁺³ = −:

|A| = −a₂₁(a₁₂a₃₃ − a₃₂a₁₃) + a₂₂(a₁₁a₃₃ − a₃₁a₁₃) − a₂₃(a₁₁a₃₂ − a₃₁a₁₂)

= −a₂₁a₁₂a₃₃ + a₂₁a₃₂a₁₃ + a₂₂a₁₁a₃₃ − a₂₂a₃₁a₁₃ − a₂₃a₁₁a₃₂ + a₂₃a₃₁a₁₂ … (2)

The six terms in (2) are exactly the six terms in (1), so the two expansions agree.

**Expansion along the first column (C₁).** The signs in column 1 are +, −, +:

|A| = a₁₁(a₂₂a₃₃ − a₂₃a₃₂) − a₂₁(a₁₂a₃₃ − a₁₃a₃₂) + a₃₁(a₁₂a₂₃ − a₁₃a₂₂)

= a₁₁a₂₂a₃₃ − a₁₁a₂₃a₃₂ − a₂₁a₁₂a₃₃ + a₂₁a₁₃a₃₂ + a₃₁a₁₂a₂₃ − a₃₁a₁₃a₂₂ … (3)

Again the same six terms. So **expanding along any row or column gives the same value**.

![Left: in a 3 × 3 determinant, deleting row 1 and column 2 leaves the 2 × 2 determinant that is the minor of a₁₂; right: the chessboard pattern of signs + − + / − + − / + − + used when expanding](diagrams/c12-maths/ch04-minor-cofactor.svg)

**Remarks.**

1. To make the work easier, **expand along the row or column that has the most zeros**: each zero entry kills a whole term.
2. While expanding, instead of multiplying by (−1)ⁱ⁺ʲ we can simply multiply by **+1 or −1 according as (i + j) is even or odd** (the chessboard pattern of signs above).
3. Let A = [2 2; 4 0] and B = [1 1; 2 0]. Then A = 2B, |A| = 0 − 8 = −8 and |B| = 0 − 2 = −2. So |A| = 4(−2) = **2²|B|**, not 2|B|. In general, **if A = kB, where A and B are square matrices of order n, then |A| = kⁿ|B|** (n = 1, 2, 3), because each of the n rows is multiplied by k.

**Example 3.** Evaluate

```
    |  1  2  4 |
Δ = | −1  3  0 |
    |  4  1  0 |
```

*Solution.* The third column has two zeros, so expand along C₃. Only a₁₃ = 4 gives a non-zero term, and its sign is (−1)¹⁺³ = +:

Δ = 4 · | −1 3 ; 4 1 | − 0 + 0 = 4(−1 − 12) = 4(−13) = **−52**.

**Example 4.** Evaluate

```
    |    0      sin α   −cos α |
Δ = | −sin α      0      sin β |
    |  cos α   −sin β      0   |
```

*Solution.* Expand along R₁:

Δ = 0 · | 0 sin β ; −sin β 0 | − sin α · | −sin α sin β ; cos α 0 | + (−cos α) · | −sin α 0 ; cos α −sin β |

= 0 − sin α (0 − sin β cos α) − cos α (sin α sin β − 0)

= sin α sin β cos α − cos α sin α sin β = **0**.

**Example 5.** Find the values of x for which

```
| 3  x |   | 3  2 |
| x  1 | = | 4  1 |
```

*Solution.* 3 − x² = 3 − 8, so x² = 8 and **x = ±2√2**.

## 4.3 Area of a Triangle

From coordinate geometry, the area of a triangle with vertices (x₁, y₁), (x₂, y₂) and (x₃, y₃) is

½[x₁(y₂ − y₃) + x₂(y₃ − y₁) + x₃(y₁ − y₂)].

Expanding the determinant below along its third column gives exactly this expression, so

```
          | x₁  y₁  1 |
Δ = (1/2) | x₂  y₂  1 |
          | x₃  y₃  1 |
```

**Remarks.**

1. Area is a positive quantity, so we always take the **absolute value** of the determinant above. (Changing the order of the vertices can change the sign.)
2. If the area is **given**, use **both** the positive and negative values of the determinant when solving for an unknown.
3. The area of a triangle formed by three **collinear** points is **zero**. So three points are collinear **if and only if** the determinant above is 0.

**Example 6.** Find the area of the triangle whose vertices are (3, 8), (−4, 2) and (5, 1).

*Solution.*

```
          |  3  8  1 |
Δ = (1/2) | −4  2  1 |
          |  5  1  1 |
```

Expanding along R₁:

Δ = ½[3(2 − 1) − 8(−4 − 5) + 1(−4 − 10)] = ½[3 + 72 − 14] = **61/2**.

So the area is **61/2 square units**.

![Triangle with vertices A(3, 8), B(−4, 2) and C(5, 1) shaded on a grid, beside the determinant (1/2)|3 8 1; −4 2 1; 5 1 1| = 61/2](diagrams/c12-maths/ch04-triangle-area.svg)

**Example 7.** Find the equation of the line joining A(1, 3) and B(0, 0) using determinants, and find k if D(k, 0) is a point such that the area of triangle ABD is 3 square units.

*Solution.* Let P(x, y) be any point on AB. Then A, B, P are collinear, so the area of triangle ABP is zero:

```
(1/2) | 0  0  1 |
      | 1  3  1 | = 0
      | x  y  1 |
```

Expanding along R₁: ½[0 − 0 + 1(y − 3x)] = 0, so y − 3x = 0. The line AB is **y = 3x**.

Area of triangle ABD = 3, so

```
(1/2) | 1  3  1 |
      | 0  0  1 | = ±3
      | k  0  1 |
```

Expanding along R₂ (it has two zeros): the only term is from a₂₃ = 1 with sign (−1)²⁺³ = −, so the determinant is −| 1 3 ; k 0 | = −(0 − 3k) = 3k. So ½(3k) = ±3, giving **k = ±2**.

![The line y = 3x through B(0, 0) and A(1, 3); triangles ABD with D(2, 0) and D(−2, 0) both have area 3](diagrams/c12-maths/ch04-line-and-area.svg)

## 4.4 Minors and Cofactors

**Definition 1.** The **minor** of an element aᵢⱼ of a determinant is the determinant obtained by **deleting its i-th row and j-th column**. It is written **Mᵢⱼ**.

**Remark.** The minor of an element of a determinant of order n (n ≥ 2) is a determinant of order n − 1.

**Definition 2.** The **cofactor** of aᵢⱼ is

**Aᵢⱼ = (−1)ⁱ⁺ʲ Mᵢⱼ**

So Aᵢⱼ = Mᵢⱼ when i + j is even, and Aᵢⱼ = −Mᵢⱼ when i + j is odd.

**Expansion using cofactors.** Expanding Δ along R₁ (Section 4.2.3) is the same as

Δ = (−1)¹⁺¹a₁₁M₁₁ + (−1)¹⁺²a₁₂M₁₂ + (−1)¹⁺³a₁₃M₁₃ = **a₁₁A₁₁ + a₁₂A₁₂ + a₁₃A₁₃**.

In general, **Δ = sum of the products of the elements of any row (or column) with their own cofactors**. For example, along C₁: Δ = a₁₁A₁₁ + a₂₁A₂₁ + a₃₁A₃₁.

**Note.** If the elements of a row (or column) are multiplied by the cofactors of **any other** row (or column), the sum is **zero**. For example, a₁₁A₂₁ + a₁₂A₂₂ + a₁₃A₂₃ = 0. (This sum is the expansion along R₂ of a determinant whose R₂ has been replaced by a copy of R₁; a determinant with two equal rows is 0. Example 11 checks it for a numerical case.)

**Example 8.** Find the minor of the element 6 in the determinant

```
    | 1  2  3 |
Δ = | 4  5  6 |
    | 7  8  9 |
```

*Solution.* 6 is in row 2, column 3, so its minor is M₂₃. Delete R₂ and C₃:

M₂₃ = | 1 2 ; 7 8 | = 8 − 14 = **−6**.

**Example 9.** Find the minors and cofactors of all the elements of

```
| 1  −2 |
| 4   3 |
```

*Solution.* For a 2 × 2 determinant, deleting a row and a column leaves a single element.

- M₁₁ = 3, A₁₁ = (−1)² · 3 = **3**
- M₁₂ = 4, A₁₂ = (−1)³ · 4 = **−4**
- M₂₁ = −2, A₂₁ = (−1)³ · (−2) = **2**
- M₂₂ = 1, A₂₂ = (−1)⁴ · 1 = **1**

**Example 10.** Find the minors and cofactors of the elements a₁₁ and a₂₁ in

```
    | a₁₁  a₁₂  a₁₃ |
Δ = | a₂₁  a₂₂  a₂₃ |
    | a₃₁  a₃₂  a₃₃ |
```

*Solution.*

M₁₁ = | a₂₂ a₂₃ ; a₃₂ a₃₃ | = **a₂₂a₃₃ − a₂₃a₃₂**, and A₁₁ = (−1)¹⁺¹M₁₁ = **a₂₂a₃₃ − a₂₃a₃₂**.

M₂₁ = | a₁₂ a₁₃ ; a₃₂ a₃₃ | = **a₁₂a₃₃ − a₁₃a₃₂**, and A₂₁ = (−1)²⁺¹M₂₁ = **−(a₁₂a₃₃ − a₁₃a₃₂)**.

**Example 11.** Find the minors and cofactors of all the elements of

```
    | 2  −3   5 |
Δ = | 6   0   4 |
    | 1   5  −7 |
```

and verify that a₁₁A₃₁ + a₁₂A₃₂ + a₁₃A₃₃ = 0.

*Solution.*

| Element | Minor | Cofactor |
|---|---|---|
| a₁₁ = 2 | M₁₁ = 0(−7) − 4(5) = −20 | A₁₁ = −20 |
| a₁₂ = −3 | M₁₂ = 6(−7) − 4(1) = −46 | A₁₂ = 46 |
| a₁₃ = 5 | M₁₃ = 6(5) − 0(1) = 30 | A₁₃ = 30 |
| a₂₁ = 6 | M₂₁ = (−3)(−7) − 5(5) = −4 | A₂₁ = 4 |
| a₂₂ = 0 | M₂₂ = 2(−7) − 5(1) = −19 | A₂₂ = −19 |
| a₂₃ = 4 | M₂₃ = 2(5) − (−3)(1) = 13 | A₂₃ = −13 |
| a₃₁ = 1 | M₃₁ = (−3)(4) − 5(0) = −12 | A₃₁ = −12 |
| a₃₂ = 5 | M₃₂ = 2(4) − 5(6) = −22 | A₃₂ = 22 |
| a₃₃ = −7 | M₃₃ = 2(0) − (−3)(6) = 18 | A₃₃ = 18 |

Now a₁₁A₃₁ + a₁₂A₃₂ + a₁₃A₃₃ = 2(−12) + (−3)(22) + 5(18) = −24 − 66 + 90 = **0** ✔.

(For comparison, the elements of R₁ with their **own** cofactors give Δ: 2(−20) + (−3)(46) + 5(30) = −40 − 138 + 150 = −28 = Δ.)

## 4.5 Adjoint and Inverse of a Matrix

In Chapter 3 we defined the inverse of a square matrix and proved that it is unique if it exists. Now we see **when** it exists and **how** to find it, using the adjoint.

### 4.5.1 Adjoint of a matrix

**Definition 3.** The **adjoint** of a square matrix A = [aᵢⱼ]ₙₓₙ is the **transpose of the matrix of cofactors** [Aᵢⱼ]ₙₓₙ. It is written **adj A**.

For

```
A = [ a₁₁  a₁₂  a₁₃ ]        matrix of cofactors = [ A₁₁  A₁₂  A₁₃ ]
    [ a₂₁  a₂₂  a₂₃ ]                              [ A₂₁  A₂₂  A₂₃ ]
    [ a₃₁  a₃₂  a₃₃ ]                              [ A₃₁  A₃₂  A₃₃ ]

adj A = (matrix of cofactors)′ = [ A₁₁  A₂₁  A₃₁ ]
                                 [ A₁₂  A₂₂  A₃₂ ]
                                 [ A₁₃  A₂₃  A₃₃ ]
```

Note the positions: the cofactors of the **first row** go into the **first column** of adj A.

**Example 12.** Find adj A for A = [2 3; 1 4].

*Solution.* A₁₁ = 4, A₁₂ = −1, A₂₁ = −3, A₂₂ = 2.

```
adj A = [ A₁₁  A₂₁ ]   [  4  −3 ]
        [ A₁₂  A₂₂ ] = [ −1   2 ]
```

**Remark (shortcut for 2 × 2).** For A = [a₁₁ a₁₂; a₂₁ a₂₂], adj A = [a₂₂ −a₁₂; −a₂₁ a₁₁]: **interchange the two diagonal elements and change the signs of the other two**.

**Theorem 1.** If A is any square matrix of order n, then

**A(adj A) = (adj A)A = |A| I**, where I is the identity matrix of order n.

*Verification (order 3).* Let A = [aᵢⱼ] be 3 × 3. Then

```
A(adj A) = [ a₁₁  a₁₂  a₁₃ ] [ A₁₁  A₂₁  A₃₁ ]
           [ a₂₁  a₂₂  a₂₃ ] [ A₁₂  A₂₂  A₃₂ ]
           [ a₃₁  a₃₂  a₃₃ ] [ A₁₃  A₂₃  A₃₃ ]
```

The (1, 1) entry is a₁₁A₁₁ + a₁₂A₁₂ + a₁₃A₁₃ = |A| (row 1 with its own cofactors). The (1, 2) entry is a₁₁A₂₁ + a₁₂A₂₂ + a₁₃A₂₃ = 0 (row 1 with the cofactors of row 2). In the same way every diagonal entry is |A| and every other entry is 0:

```
A(adj A) = [ |A|   0    0  ]
           [  0   |A|   0  ] = |A| I
           [  0    0   |A| ]
```

Similarly, (adj A)A = |A| I (this time using columns).

**Definition 4.** A square matrix A is **singular** if **|A| = 0**. For example, A = [1 2; 4 8] is singular, since |A| = 8 − 8 = 0.

**Definition 5.** A square matrix A is **non-singular** if **|A| ≠ 0**. For example, A = [1 2; 3 4] is non-singular, since |A| = 4 − 6 = −2 ≠ 0.

**Theorem 2.** If A and B are non-singular matrices of the same order, then AB and BA are also non-singular matrices of the same order.

**Theorem 3.** The determinant of the product of matrices equals the product of their determinants: **|AB| = |A| |B|**, where A and B are square matrices of the same order. (Theorem 2 follows: if |A| ≠ 0 and |B| ≠ 0 then |AB| = |A||B| ≠ 0.)

**Remark: |adj A| = |A|ⁿ⁻¹.** For a 3 × 3 matrix A, take determinants in (adj A)A = |A| I:

|(adj A)A| = | |A| I | = |A|³ |I| = |A|³ (using |kB| = kⁿ|B| with k = |A| and n = 3).

By Theorem 3, |adj A| · |A| = |A|³. So if |A| ≠ 0, **|adj A| = |A|²**. In general, if A is a square matrix of order n, **|adj A| = |A|ⁿ⁻¹**.

**Theorem 4.** A square matrix A is **invertible if and only if A is non-singular**, and then

**A⁻¹ = (1/|A|) adj A**.

*Proof.* **(If A is invertible, it is non-singular.)** Let A be invertible of order n. Then AA⁻¹ = I. Taking determinants and using Theorem 3: |A| |A⁻¹| = |I| = 1. So |A| ≠ 0, that is, A is non-singular.

**(If A is non-singular, it is invertible.)** Let |A| ≠ 0. By Theorem 1, A(adj A) = (adj A)A = |A| I. Dividing by the number |A|:

A · ((1/|A|) adj A) = ((1/|A|) adj A) · A = I.

So the matrix B = (1/|A|) adj A satisfies AB = BA = I, which means A is invertible and **A⁻¹ = (1/|A|) adj A**. ∎

(From |A||A⁻¹| = 1 we also get **|A⁻¹| = 1/|A|**.)

**Example 13.** If A = [1 3 3; 1 4 3; 1 3 4], verify that A · adj A = |A| · I. Also find A⁻¹.

*Solution.* |A| = 1(16 − 9) − 3(4 − 3) + 3(3 − 4) = 7 − 3 − 3 = **1**.

Cofactors: A₁₁ = 7, A₁₂ = −1, A₁₃ = −1, A₂₁ = −3, A₂₂ = 1, A₂₃ = 0, A₃₁ = −3, A₃₂ = 0, A₃₃ = 1.

```
adj A = [  7  −3  −3 ]
        [ −1   1   0 ]
        [ −1   0   1 ]

A(adj A) = [ 1  3  3 ] [  7  −3  −3 ]   [ 7 − 3 − 3    −3 + 3 + 0   −3 + 0 + 3 ]   [ 1  0  0 ]
           [ 1  4  3 ] [ −1   1   0 ] = [ 7 − 4 − 3    −3 + 4 + 0   −3 + 0 + 3 ] = [ 0  1  0 ]
           [ 1  3  4 ] [ −1   0   1 ]   [ 7 − 3 − 4    −3 + 3 + 0   −3 + 0 + 4 ]   [ 0  0  1 ]
```

and |A| · I = 1 · I = I. So **A(adj A) = |A| I** ✔.

```
A⁻¹ = (1/|A|) adj A = [  7  −3  −3 ]
                      [ −1   1   0 ]
                      [ −1   0   1 ]
```

**Example 14.** If A = [2 3; 1 −4] and B = [1 −2; −1 3], verify that (AB)⁻¹ = B⁻¹A⁻¹.

*Solution.*

```
AB = [ 2 − 3    −4 + 9  ]   [ −1    5 ]
     [ 1 + 4    −2 − 12 ] = [  5  −14 ]
```

|AB| = 14 − 25 = −11 ≠ 0, and adj(AB) = [−14 −5; −5 −1]. So

```
(AB)⁻¹ = (1/−11) [ −14  −5 ]   [ 14/11   5/11 ]
                 [  −5  −1 ] = [  5/11   1/11 ]
```

|A| = −8 − 3 = −11, so A⁻¹ = (1/−11)[−4 −3; −1 2] = (1/11)[4 3; 1 −2].

|B| = 3 − 2 = 1, so B⁻¹ = [3 2; 1 1].

```
B⁻¹A⁻¹ = (1/11) [ 3  2 ] [ 4   3 ]   (1/11) [ 12 + 2    9 − 4 ]   [ 14/11   5/11 ]
                [ 1  1 ] [ 1  −2 ] =        [  4 + 1    3 − 2 ] = [  5/11   1/11 ]
```

Hence **(AB)⁻¹ = B⁻¹A⁻¹** ✔.

**Example 15.** Show that A = [2 3; 1 2] satisfies A² − 4A + I = O, where I is the 2 × 2 identity and O the 2 × 2 zero matrix. Using this, find A⁻¹.

*Solution.*

```
A² = [ 4 + 3    6 + 6 ]   [ 7  12 ]
     [ 2 + 2    3 + 4 ] = [ 4   7 ]

A² − 4A + I = [ 7 − 8 + 1    12 − 12   ]   [ 0  0 ]
              [ 4 − 4        7 − 8 + 1 ] = [ 0  0 ] = O
```

Now A² − 4A + I = O gives AA − 4A = −I. Multiply on the right by A⁻¹ (it exists since |A| = 4 − 3 = 1 ≠ 0):

A(AA⁻¹) − 4AA⁻¹ = −IA⁻¹ ⇒ AI − 4I = −A⁻¹ ⇒ **A⁻¹ = 4I − A**.

```
A⁻¹ = [ 4  0 ] − [ 2  3 ]   [  2  −3 ]
      [ 0  4 ]   [ 1  2 ] = [ −1   2 ]
```

## 4.6 Applications of Determinants and Matrices

We now use determinants and the inverse of a matrix to examine and solve systems of linear equations in two or three variables.

**Consistent system.** A system of equations is **consistent** if it has **one or more** solutions.

**Inconsistent system.** A system of equations is **inconsistent** if it has **no** solution.

**Note.** In this chapter we restrict ourselves to systems of linear equations that have **unique solutions** when we solve them.

### 4.6.1 Solution of system of linear equations using inverse of a matrix

Consider the system

a₁x + b₁y + c₁z = d₁
a₂x + b₂y + c₂z = d₂
a₃x + b₃y + c₃z = d₃

Let

```
A = [ a₁  b₁  c₁ ]      X = [ x ]      B = [ d₁ ]
    [ a₂  b₂  c₂ ]          [ y ]          [ d₂ ]
    [ a₃  b₃  c₃ ]          [ z ]          [ d₃ ]
```

Then the system can be written as **AX = B**. (A is the coefficient matrix.)

**Case I: A is non-singular (|A| ≠ 0).** Then A⁻¹ exists. Multiplying AX = B on the left by A⁻¹:

A⁻¹(AX) = A⁻¹B ⇒ (A⁻¹A)X = A⁻¹B ⇒ IX = A⁻¹B ⇒ **X = A⁻¹B**.

This gives a solution, and it is the **only** solution, because a matrix has only one inverse (Theorem 3 of Chapter 3): if X₁ and X₂ were two solutions, then AX₁ = AX₂ = B, and multiplying by A⁻¹ gives X₁ = X₂. So **the system is consistent and has a unique solution**. This is called the **matrix method**.

**Case II: A is singular (|A| = 0).** Then A⁻¹ does not exist. In this case we calculate **(adj A)B**.

- If **(adj A)B ≠ O** (O the zero matrix), the solution **does not exist** and the system is **inconsistent**.
- If **(adj A)B = O**, the system may be **consistent or inconsistent**, according as it has **infinitely many solutions or no solution**.

![Flowchart: write the system as AX = B and find |A|; if |A| ≠ 0 the unique solution is X = A⁻¹B (consistent); if |A| = 0 find (adj A)B: if it is not O there is no solution (inconsistent), if it is O there are infinitely many solutions or none](diagrams/c12-maths/ch04-axb-flowchart.svg)

**Why Case II works (for interest).** From Theorem 1, (adj A)A = |A| I = O when |A| = 0. If X were a solution, then (adj A)B = (adj A)AX = OX = O. So if (adj A)B ≠ O, there can be no solution.

**Example 16.** Solve the system 2x + 5y = 1, 3x + 2y = 7.

*Solution.* AX = B with A = [2 5; 3 2], X = [x; y], B = [1; 7].

|A| = 4 − 15 = −11 ≠ 0, so A is non-singular and the system has a unique solution.

```
A⁻¹ = (1/|A|) adj A = −(1/11) [  2  −5 ]
                              [ −3   2 ]

X = A⁻¹B = −(1/11) [  2  −5 ] [ 1 ]   = −(1/11) [  2 − 35 ]  = −(1/11) [ −33 ]   [  3 ]
                   [ −3   2 ] [ 7 ]             [ −3 + 14 ]            [  11 ] = [ −1 ]
```

So **x = 3, y = −1**. (Check: 6 − 5 = 1 ✔, 9 − 2 = 7 ✔.)

**Example 17.** Solve the system using matrices: 3x − 2y + 3z = 8, 2x + y − z = 1, 4x − 3y + 2z = 4.

*Solution.*

```
A = [ 3  −2   3 ]      X = [ x ]      B = [ 8 ]
    [ 2   1  −1 ]          [ y ]          [ 1 ]
    [ 4  −3   2 ]          [ z ]          [ 4 ]
```

|A| = 3(2 − 3) + 2(4 + 4) + 3(−6 − 4) = −3 + 16 − 30 = **−17** ≠ 0, so a unique solution exists.

Cofactors:

- A₁₁ = (2 − 3) = −1, A₁₂ = −(4 + 4) = −8, A₁₃ = (−6 − 4) = −10
- A₂₁ = −(−4 + 9) = −5, A₂₂ = (6 − 12) = −6, A₂₃ = −(−9 + 8) = 1
- A₃₁ = (2 − 3) = −1, A₃₂ = −(−3 − 6) = 9, A₃₃ = (3 + 4) = 7

```
adj A = [  −1  −5  −1 ]           A⁻¹ = −(1/17) [  −1  −5  −1 ]
        [  −8  −6   9 ]                         [  −8  −6   9 ]
        [ −10   1   7 ]                         [ −10   1   7 ]

X = A⁻¹B = −(1/17) [ −8 − 5 − 4    ]           [ −17 ]   [ 1 ]
                   [ −64 − 6 + 36  ] = −(1/17) [ −34 ] = [ 2 ]
                   [ −80 + 1 + 28  ]           [ −51 ]   [ 3 ]
```

So **x = 1, y = 2, z = 3**. (Check: 3 − 4 + 9 = 8 ✔; 2 + 2 − 3 = 1 ✔; 4 − 6 + 6 = 4 ✔.)

**Example 18.** The sum of three numbers is 6. If we multiply the third number by 3 and add the second number to it, we get 11. By adding the first and the third numbers, we get double the second number. Represent this algebraically and find the numbers using the matrix method.

*Solution.* Let the numbers be x, y, z. Then

x + y + z = 6, y + 3z = 11, x + z = 2y, that is x − 2y + z = 0.

```
A = [ 1   1  1 ]      X = [ x ]      B = [  6 ]
    [ 0   1  3 ]          [ y ]          [ 11 ]
    [ 1  −2  1 ]          [ z ]          [  0 ]
```

|A| = 1(1 + 6) − 1(0 − 3) + 1(0 − 1) = 7 + 3 − 1 = **9** ≠ 0.

Cofactors: A₁₁ = 7, A₁₂ = −(0 − 3) = 3, A₁₃ = −1; A₂₁ = −(1 + 2) = −3, A₂₂ = 0, A₂₃ = −(−2 − 1) = 3; A₃₁ = 3 − 1 = 2, A₃₂ = −(3 − 0) = −3, A₃₃ = 1.

```
adj A = [  7  −3   2 ]
        [  3   0  −3 ]
        [ −1   3   1 ]

X = A⁻¹B = (1/9) [  7  −3   2 ] [  6 ]   (1/9) [ 42 − 33 + 0 ]   (1/9) [  9 ]   [ 1 ]
                 [  3   0  −3 ] [ 11 ] =       [ 18 + 0 − 0  ] =       [ 18 ] = [ 2 ]
                 [ −1   3   1 ] [  0 ]         [ −6 + 33 + 0 ]         [ 27 ]   [ 3 ]
```

The numbers are **1, 2 and 3**. (Check: 1 + 2 + 3 = 6; 2 + 9 = 11; 1 + 3 = 4 = 2 × 2 ✔.)

## Miscellaneous Example

**Example 19.** Use the product

```
[ 1  −1   2 ] [ −2  0   1 ]
[ 0   2  −3 ] [  9  2  −3 ]
[ 3  −2   4 ] [  6  1  −2 ]
```

to solve the system x − y + 2z = 1, 2y − 3z = 1, 3x − 2y + 4z = 2.

*Solution.* First find the product:

```
[ −2 − 9 + 12     0 − 2 + 2    1 + 3 − 4  ]   [ 1  0  0 ]
[ 0 + 18 − 18     0 + 4 − 3    0 − 6 + 6  ] = [ 0  1  0 ] = I
[ −6 − 18 + 24    0 − 4 + 4    3 + 6 − 8  ]   [ 0  0  1 ]
```

So the inverse of P = [1 −1 2; 0 2 −3; 3 −2 4] is Q = [−2 0 1; 9 2 −3; 6 1 −2] (a product equal to I means each is the inverse of the other).

The system is PX = B with X = [x; y; z] and B = [1; 1; 2]. Hence

```
X = P⁻¹B = [ −2  0   1 ] [ 1 ]   [ −2 + 0 + 2 ]   [ 0 ]
           [  9  2  −3 ] [ 1 ] = [ 9 + 2 − 6  ] = [ 5 ]
           [  6  1  −2 ] [ 2 ]   [ 6 + 1 − 4  ]   [ 3 ]
```

So **x = 0, y = 5, z = 3**. (Check: 0 − 5 + 6 = 1 ✔; 10 − 9 = 1 ✔; 0 − 10 + 12 = 2 ✔.)

## Summary

- The determinant of a matrix A = [a₁₁]₁ₓ₁ is |a₁₁| = a₁₁.
- The determinant of A = [a₁₁ a₁₂; a₂₁ a₂₂] is |A| = a₁₁a₂₂ − a₁₂a₂₁.
- The determinant of a 3 × 3 matrix A = [a₁ b₁ c₁; a₂ b₂ c₂; a₃ b₃ c₃] is (expanding along R₁) |A| = a₁(b₂c₃ − b₃c₂) − b₁(a₂c₃ − a₃c₂) + c₁(a₂b₃ − a₃b₂). Expansion along any row or column gives the same value.
- Area of a triangle with vertices (x₁, y₁), (x₂, y₂), (x₃, y₃) is the absolute value of Δ = ½ |x₁ y₁ 1; x₂ y₂ 1; x₃ y₃ 1|.
- **Minor** Mᵢⱼ of aᵢⱼ: the determinant left after deleting the i-th row and j-th column. **Cofactor**: Aᵢⱼ = (−1)ⁱ⁺ʲ Mᵢⱼ.
- The value of a determinant is the sum of the products of the elements of any row (or column) with their corresponding cofactors, for example |A| = a₁₁A₁₁ + a₁₂A₁₂ + a₁₃A₁₃.
- If the elements of one row (or column) are multiplied by the cofactors of any other row (or column), the sum is zero, for example a₁₁A₂₁ + a₁₂A₂₂ + a₁₃A₂₃ = 0.
- adj A is the transpose of the matrix of cofactors; A(adj A) = (adj A)A = |A| I, where A is a square matrix of order n.
- A square matrix A is **singular** or **non-singular** according as |A| = 0 or |A| ≠ 0.
- If AB = BA = I, where B is a square matrix, then B is the inverse of A; also A⁻¹ = B and B⁻¹ = A, and (A⁻¹)⁻¹ = A.
- A square matrix A has an inverse **if and only if** A is non-singular, and A⁻¹ = (1/|A|)(adj A).
- If a₁x + b₁y + c₁z = d₁, a₂x + b₂y + c₂z = d₂, a₃x + b₃y + c₃z = d₃, then these equations can be written as AX = B, where A = [a₁ b₁ c₁; a₂ b₂ c₂; a₃ b₃ c₃], X = [x; y; z], B = [d₁; d₂; d₃].
- The unique solution of AX = B is X = A⁻¹B, when |A| ≠ 0.
- A system of equations is **consistent** or **inconsistent** according as its solution exists or not.
- For a square matrix A in the matrix equation AX = B:
  - (i) |A| ≠ 0: there exists a unique solution;
  - (ii) |A| = 0 and (adj A)B ≠ O: there exists no solution;
  - (iii) |A| = 0 and (adj A)B = O: the system may or may not be consistent.

## Key formulas

- **Order 2:** det [a b; c d] = ad − bc.
- **Order 3 (along R₁):** det A = a₁₁(a₂₂a₃₃ − a₂₃a₃₂) − a₁₂(a₂₁a₃₃ − a₂₃a₃₁) + a₁₃(a₂₁a₃₂ − a₂₂a₃₁); any row or column gives the same value, with signs + − + / − + − / + − +.
- **Scalar multiple:** det(kA) = kⁿ det A for A of order n.
- **Area of a triangle:** Δ = ½ det [x₁ y₁ 1; x₂ y₂ 1; x₃ y₃ 1]; area = absolute value of Δ.
- **Collinear points:** that determinant equals 0.
- **Cofactor:** Aᵢⱼ = (−1)ⁱ⁺ʲ Mᵢⱼ.
- **Expansion:** Δ = sum of (element × its own cofactor) along any row or column; elements of one row × cofactors of another row add up to 0.
- **Adjoint:** adj A = transpose of the matrix of cofactors; for 2 × 2, adj [a b; c d] = [d −b; −c a].
- **Key identity:** A(adj A) = (adj A)A = |A| I.
- **Product rule:** |AB| = |A| |B|.
- **Inverse:** A⁻¹ exists ⇔ |A| ≠ 0, and A⁻¹ = (1/|A|) adj A.
- **Determinants of adj A and A⁻¹:** |adj A| = |A|ⁿ⁻¹ (= |A|² for order 3); |A⁻¹| = 1/|A|.
- **Matrix method:** AX = B with |A| ≠ 0 ⇒ X = A⁻¹B, the unique solution (consistent).
- **Singular A (|A| = 0):** (adj A)B ≠ O ⇒ no solution (inconsistent); (adj A)B = O ⇒ infinitely many solutions or none.

## Common mistakes

- Reading |A| as "modulus of A": a determinant can be negative (only for the **area** do we take the absolute value).
- Forgetting the alternating signs + − + when expanding, or using the wrong sign for a cofactor (the sign depends on the **position**, not on the element).
- Writing the matrix of cofactors as adj A **without transposing** it. The cofactors of row 1 go in **column 1** of adj A.
- Writing |2A| = 2|A| for a 2 × 2 or 3 × 3 matrix. It is 2²|A| or 2³|A|.
- Using only one sign when the area is given: solve both "determinant = +area × 2" and "= −area × 2".
- Writing X = BA⁻¹ instead of **X = A⁻¹B** (matrix multiplication is not commutative).
- Concluding "infinitely many solutions" just because |A| = 0. First compute (adj A)B; if it is not O the system has **no** solution.
- In word problems, forgetting to check the solution in the original equations.

## NCERT exercise solutions

### Exercise 4.1

**1.** Evaluate

```
|  2   4 |
| −5  −1 |
```

*Solution.* = 2(−1) − 4(−5) = −2 + 20 = **18**.

**2.** Evaluate (i) |cos θ  −sin θ; sin θ  cos θ| (ii) |x² − x + 1   x − 1; x + 1   x + 1|.

*Solution.* (i)

```
| cos θ  −sin θ |
| sin θ   cos θ |  = cos²θ − (−sin θ)(sin θ) = cos²θ + sin²θ = 1
```

**Answer: 1.**

(ii)

```
| x² − x + 1   x − 1 |
|   x + 1      x + 1 |  = (x + 1)(x² − x + 1) − (x − 1)(x + 1)
```

= (x³ + 1) − (x² − 1) = **x³ − x² + 2**.

**3.** If A = [1 2; 4 2], show that |2A| = 4|A|.

*Solution.* |A| = 1(2) − 2(4) = 2 − 8 = −6, so 4|A| = −24.

2A = [2 4; 8 4], so |2A| = 2(4) − 4(8) = 8 − 32 = −24.

Hence **|2A| = −24 = 4|A|** ✔. (This is |kA| = k²|A| for order 2.)

**4.** If A = [1 0 1; 0 1 2; 0 0 4], show that |3A| = 27|A|.

*Solution.* Expanding along C₁ (two zeros): |A| = 1 · |1 2; 0 4| = 1(4 − 0) = 4, so 27|A| = 108.

3A = [3 0 3; 0 3 6; 0 0 12]. Expanding along C₁: |3A| = 3 · |3 6; 0 12| = 3(36 − 0) = 108.

Hence **|3A| = 108 = 27|A|** ✔. (This is |kA| = k³|A| for order 3.)

**5.** Evaluate the determinants:

(i)
```
| 3  −1  −2 |
| 0   0  −1 |
| 3  −5   0 |
```

(ii)
```
| 3  −4   5 |
| 1   1  −2 |
| 2   3   1 |
```

(iii)
```
|  0  1   2 |
| −1  0  −3 |
| −2  3   0 |
```

(iv)
```
| 2  −1  −2 |
| 0   2  −1 |
| 3  −5   0 |
```

*Solution.* (i) R₂ has two zeros; expand along R₂. Only a₂₃ = −1 contributes, with sign (−1)²⁺³ = −:

Δ = −(−1) · | 3 −1 ; 3 −5 | = 1 × (−15 + 3) = **−12**.

(ii) Along R₁: Δ = 3(1 + 6) − (−4)(1 + 4) + 5(3 − 2) = 21 + 20 + 5 = **46**.

(iii) Along R₁: Δ = 0 − 1(0 − 6) + 2(−3 − 0) = 6 − 6 = **0**.

(iv) Along R₁: Δ = 2(0 − 5) − (−1)(0 + 3) + (−2)(0 − 6) = −10 + 3 + 12 = **5**.

**6.** If A = [1 1 −2; 2 1 −3; 5 4 −9], find |A|.

*Solution.* Along R₁:

|A| = 1(−9 + 12) − 1(−18 + 15) + (−2)(8 − 5) = 3 + 3 − 6 = **0**.

**7.** Find the values of x if

(i)
```
| 2  4 |   | 2x  4 |
| 5  1 | = |  6  x |
```

(ii)
```
| 2  3 |   |  x  3 |
| 4  5 | = | 2x  5 |
```

*Solution.* (i) 2 − 20 = 2x² − 24, so 2x² = 6, x² = 3, **x = ±√3**.

(ii) 10 − 12 = 5x − 6x, so −2 = −x, **x = 2**.

**8.** If |x 2; 18 x| = |6 2; 18 6|, then x is equal to (A) 6 (B) ±6 (C) −6 (D) 0.

*Solution.* x² − 36 = 36 − 36 = 0, so x² = 36 and x = ±6. **Answer: (B) ±6.**

### Exercise 4.2

**1.** Find the area of the triangle with the given vertices: (i) (1, 0), (6, 0), (4, 3) (ii) (2, 7), (1, 1), (10, 8) (iii) (−2, −3), (3, 2), (−1, −8).

*Solution.* (i)

```
          | 1  0  1 |
Δ = (1/2) | 6  0  1 |
          | 4  3  1 |
```

Along C₂ (two zeros): only a₃₂ = 3 contributes, with sign (−1)³⁺² = −: Δ = ½ × (−3) × | 1 1 ; 6 1 | = ½ × (−3)(1 − 6) = ½ × 15 = 15/2.

**Area = 15/2 square units.** (Check: base from (1, 0) to (6, 0) is 5, height 3, area ½ × 5 × 3 = 15/2 ✔.)

(ii)

```
          |  2  7  1 |
Δ = (1/2) |  1  1  1 |
          | 10  8  1 |
```

= ½[2(1 − 8) − 7(1 − 10) + 1(8 − 10)] = ½[−14 + 63 − 2] = 47/2. **Area = 47/2 square units.**

(iii)

```
          | −2  −3  1 |
Δ = (1/2) |  3   2  1 |
          | −1  −8  1 |
```

= ½[−2(2 + 8) − (−3)(3 + 1) + 1(−24 + 2)] = ½[−20 + 12 − 22] = ½(−30) = −15.

Taking the absolute value, **area = 15 square units**.

**2.** Show that the points A(a, b + c), B(b, c + a) and C(c, a + b) are collinear.

*Solution.* The points are collinear if the area of triangle ABC is 0, that is, if

```
| a   b + c   1 |
| b   c + a   1 |
| c   a + b   1 |  = 0
```

Expanding along R₁:

a[(c + a) − (a + b)] − (b + c)[b − c] + 1[b(a + b) − c(c + a)]

= a(c − b) − (b² − c²) + (ab + b² − c² − ac)

= ac − ab − b² + c² + ab + b² − c² − ac = **0**.

So the area is 0 and **A, B, C are collinear**.

**3.** Find k if the area of the triangle is 4 square units and the vertices are (i) (k, 0), (4, 0), (0, 2) (ii) (−2, 0), (0, 4), (0, k).

*Solution.* (i)

```
          | k  0  1 |
Δ = (1/2) | 4  0  1 | = ±4
          | 0  2  1 |
```

Along C₂: only a₃₂ = 2 contributes, sign −: the determinant = −2 · | k 1 ; 4 1 | = −2(k − 4) = 8 − 2k.

So ½(8 − 2k) = ±4, that is 4 − k = ±4. Hence **k = 0 or k = 8**.

(ii)

```
          | −2  0  1 |
Δ = (1/2) |  0  4  1 | = ±4
          |  0  k  1 |
```

Along C₁: only a₁₁ = −2 contributes: the determinant = −2 · | 4 1 ; k 1 | = −2(4 − k) = 2k − 8.

So ½(2k − 8) = ±4, that is k − 4 = ±4. Hence **k = 8 or k = 0**.

**4.** (i) Find the equation of the line joining (1, 2) and (3, 6) using determinants. (ii) Find the equation of the line joining (3, 1) and (9, 3) using determinants.

*Solution.* Let P(x, y) be any point on the line. P and the two given points are collinear, so the determinant is zero.

(i)

```
| x  y  1 |
| 1  2  1 | = 0
| 3  6  1 |
```

x(2 − 6) − y(1 − 3) + 1(6 − 6) = 0, that is −4x + 2y = 0. **The line is y = 2x.**

(ii)

```
| x  y  1 |
| 3  1  1 | = 0
| 9  3  1 |
```

x(1 − 3) − y(3 − 9) + 1(9 − 9) = 0, that is −2x + 6y = 0. **The line is x − 3y = 0.**

**5.** If the area of the triangle with vertices (2, −6), (5, 4) and (k, 4) is 35 square units, then k is (A) 12 (B) −2 (C) −12, −2 (D) 12, −2.

*Solution.*

```
          | 2  −6  1 |
Δ = (1/2) | 5   4  1 | = ±35
          | k   4  1 |
```

Along R₁: 2(4 − 4) − (−6)(5 − k) + 1(20 − 4k) = 0 + 30 − 6k + 20 − 4k = 50 − 10k.

So ½(50 − 10k) = ±35, that is 25 − 5k = ±35. If 25 − 5k = 35, k = −2; if 25 − 5k = −35, k = 12.

**Answer: (D) 12, −2.**

### Exercise 4.3

**1.** Write the minors and cofactors of the elements of the determinants (i) |2 −4; 0 3| (ii) |a c; b d|.

*Solution.* (i) M₁₁ = 3, M₁₂ = 0, M₂₁ = −4, M₂₂ = 2.

A₁₁ = (−1)²(3) = **3**, A₁₂ = (−1)³(0) = **0**, A₂₁ = (−1)³(−4) = **4**, A₂₂ = (−1)⁴(2) = **2**.

(ii) M₁₁ = d, M₁₂ = b, M₂₁ = c, M₂₂ = a.

A₁₁ = **d**, A₁₂ = **−b**, A₂₁ = **−c**, A₂₂ = **a**.

**2.** Write the minors and cofactors of the elements of

(i)
```
| 1  0  0 |
| 0  1  0 |
| 0  0  1 |
```

(ii)
```
| 1  0   4 |
| 3  5  −1 |
| 0  1   2 |
```

*Solution.* (i) M₁₁ = |1 0; 0 1| = 1, M₁₂ = |0 0; 0 1| = 0, M₁₃ = |0 1; 0 0| = 0, M₂₁ = |0 0; 0 1| = 0, M₂₂ = |1 0; 0 1| = 1, M₂₃ = |1 0; 0 0| = 0, M₃₁ = |0 0; 1 0| = 0, M₃₂ = |1 0; 0 0| = 0, M₃₃ = |1 0; 0 1| = 1.

So **M₁₁ = M₂₂ = M₃₃ = 1 and every other minor is 0**. The cofactors are the same: **A₁₁ = A₂₂ = A₃₃ = 1, all other cofactors 0** (the non-zero minors are in positions with i + j even, and a sign change on 0 gives 0).

(ii)

| Element | Minor | Cofactor |
|---|---|---|
| a₁₁ = 1 | M₁₁ = 5(2) − (−1)(1) = 11 | A₁₁ = 11 |
| a₁₂ = 0 | M₁₂ = 3(2) − (−1)(0) = 6 | A₁₂ = −6 |
| a₁₃ = 4 | M₁₃ = 3(1) − 5(0) = 3 | A₁₃ = 3 |
| a₂₁ = 3 | M₂₁ = 0(2) − 4(1) = −4 | A₂₁ = 4 |
| a₂₂ = 5 | M₂₂ = 1(2) − 4(0) = 2 | A₂₂ = 2 |
| a₂₃ = −1 | M₂₃ = 1(1) − 0(0) = 1 | A₂₃ = −1 |
| a₃₁ = 0 | M₃₁ = 0(−1) − 4(5) = −20 | A₃₁ = −20 |
| a₃₂ = 1 | M₃₂ = 1(−1) − 4(3) = −13 | A₃₂ = 13 |
| a₃₃ = 2 | M₃₃ = 1(5) − 0(3) = 5 | A₃₃ = 5 |

**3.** Using cofactors of the elements of the second row, evaluate

```
    | 5  3  8 |
Δ = | 2  0  1 |
    | 1  2  3 |
```

*Solution.*

A₂₁ = (−1)³ |3 8; 2 3| = −(9 − 16) = 7

A₂₂ = (−1)⁴ |5 8; 1 3| = 15 − 8 = 7

A₂₃ = (−1)⁵ |5 3; 1 2| = −(10 − 3) = −7

Δ = a₂₁A₂₁ + a₂₂A₂₂ + a₂₃A₂₃ = 2(7) + 0(7) + 1(−7) = 14 − 7 = **7**.

**4.** Using cofactors of the elements of the third column, evaluate

```
    | 1  x  yz |
Δ = | 1  y  zx |
    | 1  z  xy |
```

*Solution.*

A₁₃ = (−1)⁴ |1 y; 1 z| = z − y

A₂₃ = (−1)⁵ |1 x; 1 z| = −(z − x) = x − z

A₃₃ = (−1)⁶ |1 x; 1 y| = y − x

Δ = yz(z − y) + zx(x − z) + xy(y − x)

= yz² − y²z + x²z − xz² + xy² − x²y.

This factorises as **Δ = (x − y)(y − z)(z − x)**. (Check by expanding: (x − y)(y − z) = xy − xz − y² + yz, and multiplying by (z − x) gives −x²y + x²z + xy² − xz² − y²z + yz², the same six terms.)

**5.** If Δ = |a₁₁ a₁₂ a₁₃; a₂₁ a₂₂ a₂₃; a₃₁ a₃₂ a₃₃| and Aᵢⱼ is the cofactor of aᵢⱼ, then Δ is given by (A) a₁₁A₃₁ + a₁₂A₃₂ + a₁₃A₃₃ (B) a₁₁A₁₁ + a₁₂A₂₁ + a₁₃A₃₁ (C) a₂₁A₁₁ + a₂₂A₁₂ + a₂₃A₁₃ (D) a₁₁A₁₁ + a₂₁A₂₁ + a₃₁A₃₁.

*Solution.* Δ is the sum of the elements of a row or column times **their own** cofactors. (A) and (C) mix a row with another row's cofactors (they equal 0); (B) mixes the first row with first-column cofactors. (D) is the expansion along C₁. **Answer: (D).**

### Exercise 4.4

**1.** Find the adjoint of [1 2; 3 4].

*Solution.* Swap the diagonal elements and change the signs of the other two:

```
adj A = [  4  −2 ]
        [ −3   1 ]
```

**2.** Find the adjoint of A = [1 −1 2; 2 3 5; −2 0 1].

*Solution.* Cofactors:

- A₁₁ = (3 − 0) = 3, A₁₂ = −(2 + 10) = −12, A₁₃ = (0 + 6) = 6
- A₂₁ = −(−1 − 0) = 1, A₂₂ = (1 + 4) = 5, A₂₃ = −(0 − 2) = 2
- A₃₁ = (−5 − 6) = −11, A₃₂ = −(5 − 4) = −1, A₃₃ = (3 + 2) = 5

```
adj A = [   3   1  −11 ]
        [ −12   5   −1 ]
        [   6   2    5 ]
```

**3.** Verify A(adj A) = (adj A)A = |A| I for A = [2 3; −4 −6].

*Solution.* |A| = −12 − (−12) = 0, so |A| I = O. adj A = [−6 −3; 4 2].

```
A(adj A) = [  2   3 ] [ −6  −3 ]   [ −12 + 12    −6 + 6  ]   [ 0  0 ]
           [ −4  −6 ] [  4   2 ] = [  24 − 24    12 − 12 ] = [ 0  0 ]

(adj A)A = [ −6  −3 ] [  2   3 ]   [ −12 + 12   −18 + 18 ]   [ 0  0 ]
           [  4   2 ] [ −4  −6 ] = [   8 − 8     12 − 12 ] = [ 0  0 ]
```

All three equal O, so **A(adj A) = (adj A)A = |A| I** ✔.

**4.** Verify A(adj A) = (adj A)A = |A| I for A = [1 −1 2; 3 0 −2; 1 0 3].

*Solution.* Expanding along C₂ (two zeros): |A| = −(−1) · |3 −2; 1 3| = 1 × (9 + 2) = **11**.

Cofactors: A₁₁ = 0, A₁₂ = −(9 + 2) = −11, A₁₃ = 0; A₂₁ = −(−3 − 0) = 3, A₂₂ = 3 − 2 = 1, A₂₃ = −(0 + 1) = −1; A₃₁ = 2 − 0 = 2, A₃₂ = −(−2 − 6) = 8, A₃₃ = 0 + 3 = 3.

```
adj A = [   0   3  2 ]
        [ −11   1  8 ]
        [   0  −1  3 ]

A(adj A) = [ 1  −1   2 ] [   0   3  2 ]   [ 0 + 11 + 0    3 − 1 − 2    2 − 8 + 6 ]   [ 11   0   0 ]
           [ 3   0  −2 ] [ −11   1  8 ] = [ 0 + 0 + 0     9 + 0 + 2    6 + 0 − 6 ] = [  0  11   0 ]
           [ 1   0   3 ] [   0  −1  3 ]   [ 0 + 0 + 0     3 + 0 − 3    2 + 0 + 9 ]   [  0   0  11 ]

(adj A)A = [   0   3  2 ] [ 1  −1   2 ]   [ 0 + 9 + 2      0 + 0 + 0   0 − 6 + 6   ]   [ 11   0   0 ]
           [ −11   1  8 ] [ 3   0  −2 ] = [ −11 + 3 + 8    11 + 0 + 0  −22 − 2 + 24 ] = [  0  11   0 ]
           [   0  −1  3 ] [ 1   0   3 ]   [ 0 − 3 + 3      0 + 0 + 0   0 + 2 + 9   ]   [  0   0  11 ]
```

and |A| I = 11I. So **A(adj A) = (adj A)A = |A| I** ✔.

**5.** Find the inverse of [2 −2; 4 3].

*Solution.* |A| = 6 + 8 = 14 ≠ 0. adj A = [3 2; −4 2].

```
A⁻¹ = (1/14) [  3  2 ]   [ 3/14   1/7 ]
             [ −4  2 ] = [ −2/7   1/7 ]
```

**6.** Find the inverse of [−1 5; −3 2].

*Solution.* |A| = −2 + 15 = 13 ≠ 0. adj A = [2 −5; 3 −1].

```
A⁻¹ = (1/13) [ 2  −5 ]
             [ 3  −1 ]
```

**7.** Find the inverse of A = [1 2 3; 0 2 4; 0 0 5].

*Solution.* A is upper triangular, so |A| = 1 × 2 × 5 = 10 (expand along C₁: 1 · |2 4; 0 5| = 10).

Cofactors: A₁₁ = 10, A₁₂ = −(0 − 0) = 0, A₁₃ = 0; A₂₁ = −(10 − 0) = −10, A₂₂ = 5, A₂₃ = −(0 − 0) = 0; A₃₁ = 8 − 6 = 2, A₃₂ = −(4 − 0) = −4, A₃₃ = 2.

```
adj A = [ 10  −10   2 ]             A⁻¹ = (1/10) [ 10  −10   2 ]
        [  0    5  −4 ]                          [  0    5  −4 ]
        [  0    0   2 ]                          [  0    0   2 ]
```

that is, A⁻¹ = [1 −1 1/5; 0 1/2 −2/5; 0 0 1/5].

**8.** Find the inverse of A = [1 0 0; 3 3 0; 5 2 −1].

*Solution.* Lower triangular: |A| = 1 × 3 × (−1) = −3.

Cofactors: A₁₁ = −3 − 0 = −3, A₁₂ = −(−3 − 0) = 3, A₁₃ = 6 − 15 = −9; A₂₁ = −(0 − 0) = 0, A₂₂ = −1 − 0 = −1, A₂₃ = −(2 − 0) = −2; A₃₁ = 0, A₃₂ = −(0 − 0) = 0, A₃₃ = 3.

```
adj A = [ −3   0  0 ]             A⁻¹ = −(1/3) [ −3   0  0 ]
        [  3  −1  0 ]                          [  3  −1  0 ]
        [ −9  −2  3 ]                          [ −9  −2  3 ]
```

that is, A⁻¹ = [1 0 0; −1 1/3 0; 3 2/3 −1].

**9.** Find the inverse of A = [2 1 3; 4 −1 0; −7 2 1].

*Solution.* Along R₁: |A| = 2(−1 − 0) − 1(4 − 0) + 3(8 − 7) = −2 − 4 + 3 = **−3**.

Cofactors: A₁₁ = −1, A₁₂ = −(4 − 0) = −4, A₁₃ = 8 − 7 = 1; A₂₁ = −(1 − 6) = 5, A₂₂ = 2 + 21 = 23, A₂₃ = −(4 + 7) = −11; A₃₁ = 0 + 3 = 3, A₃₂ = −(0 − 12) = 12, A₃₃ = −2 − 4 = −6.

```
adj A = [ −1    5   3 ]             A⁻¹ = −(1/3) [ −1    5   3 ]
        [ −4   23  12 ]                          [ −4   23  12 ]
        [  1  −11  −6 ]                          [  1  −11  −6 ]
```

that is, A⁻¹ = [1/3 −5/3 −1; 4/3 −23/3 −4; −1/3 11/3 2].

**10.** Find the inverse of A = [1 −1 2; 0 2 −3; 3 −2 4].

*Solution.* Along C₁: |A| = 1(8 − 6) − 0 + 3(3 − 4) = 2 − 3 = **−1**.

Cofactors: A₁₁ = 8 − 6 = 2, A₁₂ = −(0 + 9) = −9, A₁₃ = 0 − 6 = −6; A₂₁ = −(−4 + 4) = 0, A₂₂ = 4 − 6 = −2, A₂₃ = −(−2 + 3) = −1; A₃₁ = 3 − 4 = −1, A₃₂ = −(−3 − 0) = 3, A₃₃ = 2 − 0 = 2.

```
adj A = [  2   0  −1 ]             A⁻¹ = (1/−1) adj A = [ −2   0   1 ]
        [ −9  −2   3 ]                                  [  9   2  −3 ]
        [ −6  −1   2 ]                                  [  6   1  −2 ]
```

**11.** Find the inverse of A = [1 0 0; 0 cos α sin α; 0 sin α −cos α].

*Solution.* Along R₁: |A| = 1(−cos²α − sin²α) = **−1**.

Cofactors: A₁₁ = −cos²α − sin²α = −1, A₁₂ = −(0 − 0) = 0, A₁₃ = 0; A₂₁ = −(0 − 0) = 0, A₂₂ = −cos α − 0 = −cos α, A₂₃ = −(sin α − 0) = −sin α; A₃₁ = 0, A₃₂ = −(sin α − 0) = −sin α, A₃₃ = cos α.

```
adj A = [ −1     0        0    ]
        [  0  −cos α   −sin α  ]
        [  0  −sin α    cos α  ]

A⁻¹ = (1/−1) adj A = [ 1    0       0    ]
                     [ 0  cos α   sin α  ]
                     [ 0  sin α  −cos α  ]
```

(So A⁻¹ = A here, that is, A² = I.)

**12.** Let A = [3 7; 2 5] and B = [6 8; 7 9]. Verify that (AB)⁻¹ = B⁻¹A⁻¹.

*Solution.*

```
AB = [ 18 + 49   24 + 63 ]   [ 67  87 ]
     [ 12 + 35   16 + 45 ] = [ 47  61 ]
```

|AB| = 67 × 61 − 87 × 47 = 4087 − 4089 = −2.

```
(AB)⁻¹ = (1/−2) [  61  −87 ]   [ −61/2   87/2 ]
                [ −47   67 ] = [  47/2  −67/2 ]
```

|A| = 15 − 14 = 1, so A⁻¹ = [5 −7; −2 3]. |B| = 54 − 56 = −2, so B⁻¹ = (1/−2)[9 −8; −7 6] = [−9/2 4; 7/2 −3].

```
B⁻¹A⁻¹ = [ −9/2   4 ] [  5  −7 ]   [ −45/2 − 8    63/2 + 12  ]   [ −61/2   87/2 ]
         [  7/2  −3 ] [ −2   3 ] = [  35/2 + 6   −49/2 − 9   ] = [  47/2  −67/2 ]
```

So **(AB)⁻¹ = B⁻¹A⁻¹** ✔.

**13.** If A = [3 1; −1 2], show that A² − 5A + 7I = O. Hence find A⁻¹.

*Solution.*

```
A² = [  9 − 1    3 + 2 ]   [  8  5 ]
     [ −3 − 2   −1 + 4 ] = [ −5  3 ]

A² − 5A + 7I = [  8 − 15 + 7    5 − 5      ]   [ 0  0 ]
               [ −5 + 5         3 − 10 + 7 ] = [ 0  0 ] = O
```

|A| = 6 + 1 = 7 ≠ 0, so A⁻¹ exists. Multiply A·A − 5A + 7I = O on the left by A⁻¹: A − 5I + 7A⁻¹ = O, so

```
A⁻¹ = (1/7)(5I − A) = (1/7) [ 2  −1 ]
                            [ 1   3 ]
```

**14.** For A = [3 2; 1 1], find numbers a and b such that A² + aA + bI = O.

*Solution.*

```
A² = [ 9 + 2   6 + 2 ]   [ 11  8 ]
     [ 3 + 1   2 + 1 ] = [  4  3 ]

A² + aA + bI = [ 11 + 3a + b    8 + 2a     ]   [ 0  0 ]
               [ 4 + a          3 + a + b  ] = [ 0  0 ]
```

From 8 + 2a = 0 (or 4 + a = 0): a = −4. Then 3 − 4 + b = 0 gives b = 1, and 11 − 12 + 1 = 0 ✔.

**a = −4, b = 1.**

**15.** For A = [1 1 1; 1 2 −3; 2 −1 3], show that A³ − 6A² + 5A + 11I = O. Hence find A⁻¹.

*Solution.*

```
A² = [ 1 + 1 + 2   1 + 2 − 1   1 − 3 + 3 ]   [  4   2    1 ]
     [ 1 + 2 − 6   1 + 4 + 3   1 − 6 − 9 ] = [ −3   8  −14 ]
     [ 2 − 1 + 6   2 − 2 − 3   2 + 3 + 9 ]   [  7  −3   14 ]

A³ = A²A = [ 4 + 2 + 2     4 + 4 − 1     4 − 6 + 3   ]   [   8    7    1 ]
           [ −3 + 8 − 28   −3 + 16 + 14  −3 − 24 − 42 ] = [ −23   27  −69 ]
           [ 7 − 3 + 28    7 − 6 − 14    7 + 9 + 42  ]   [  32  −13   58 ]
```

A³ − 6A² + 5A + 11I, entry by entry:

- Row 1: 8 − 24 + 5 + 11 = 0; 7 − 12 + 5 = 0; 1 − 6 + 5 = 0
- Row 2: −23 + 18 + 5 = 0; 27 − 48 + 10 + 11 = 0; −69 + 84 − 15 = 0
- Row 3: 32 − 42 + 10 = 0; −13 + 18 − 5 = 0; 58 − 84 + 15 + 11 = 0

So **A³ − 6A² + 5A + 11I = O** ✔.

|A| = 1(6 − 3) − 1(3 + 6) + 1(−1 − 4) = 3 − 9 − 5 = −11 ≠ 0. Multiplying A³ − 6A² + 5A + 11I = O on the left by A⁻¹: A² − 6A + 5I + 11A⁻¹ = O, so A⁻¹ = −(1/11)(A² − 6A + 5I).

```
A² − 6A + 5I = [ 4 − 6 + 5    2 − 6         1 − 6       ]   [  3  −4  −5 ]
               [ −3 − 6       8 − 12 + 5    −14 + 18    ] = [ −9   1   4 ]
               [ 7 − 12       −3 + 6        14 − 18 + 5 ]   [ −5   3   1 ]

A⁻¹ = −(1/11) [  3  −4  −5 ]   (1/11) [ −3   4   5 ]
              [ −9   1   4 ] =        [  9  −1  −4 ]
              [ −5   3   1 ]          [  5  −3  −1 ]
```

**16.** If A = [2 −1 1; −1 2 −1; 1 −1 2], verify that A³ − 6A² + 9A − 4I = O and hence find A⁻¹.

*Solution.*

```
A² = [ 4 + 1 + 1    −2 − 2 − 1    2 + 1 + 2  ]   [  6  −5   5 ]
     [ −2 − 2 − 1    1 + 4 + 1    −1 − 2 − 2 ] = [ −5   6  −5 ]
     [ 2 + 1 + 2    −1 − 2 − 2     1 + 1 + 4 ]   [  5  −5   6 ]

A³ = A²A = [ 12 + 5 + 5     −6 − 10 − 5    6 + 5 + 10  ]   [  22  −21   21 ]
           [ −10 − 6 − 5     5 + 12 + 5   −5 − 6 − 10  ] = [ −21   22  −21 ]
           [ 10 + 5 + 6     −5 − 10 − 6    5 + 5 + 12  ]   [  21  −21   22 ]
```

A³ − 6A² + 9A − 4I: diagonal entries 22 − 36 + 18 − 4 = 0; the (1, 2) entry −21 + 30 − 9 = 0; the (1, 3) entry 21 − 30 + 9 = 0; and by the same pattern every entry is 0. So **A³ − 6A² + 9A − 4I = O** ✔.

|A| = 2(4 − 1) + 1(−2 + 1) + 1(1 − 2) = 6 − 1 − 1 = 4 ≠ 0. Multiplying on the left by A⁻¹: A² − 6A + 9I − 4A⁻¹ = O, so A⁻¹ = (1/4)(A² − 6A + 9I).

```
A² − 6A + 9I = [ 6 − 12 + 9    −5 + 6        5 − 6       ]   [  3  1  −1 ]
               [ −5 + 6        6 − 12 + 9    −5 + 6      ] = [  1  3   1 ]
               [ 5 − 6         −5 + 6        6 − 12 + 9  ]   [ −1  1   3 ]

A⁻¹ = (1/4) [  3  1  −1 ]
            [  1  3   1 ]
            [ −1  1   3 ]
```

**17.** Let A be a non-singular square matrix of order 3 × 3. Then |adj A| is equal to (A) |A| (B) |A|² (C) |A|³ (D) 3|A|.

*Solution.* |adj A| = |A|ⁿ⁻¹ with n = 3, so |adj A| = |A|². **Answer: (B).**

**18.** If A is an invertible matrix of order 2, then det(A⁻¹) is equal to (A) det(A) (B) 1/det(A) (C) 1 (D) 0.

*Solution.* AA⁻¹ = I gives det(A) det(A⁻¹) = det(I) = 1, so det(A⁻¹) = 1/det(A). **Answer: (B).**

### Exercise 4.5

**Questions 1 to 6: examine the consistency of each system.**

**1.** x + 2y = 2, 2x + 3y = 3.

*Solution.* A = [1 2; 2 3], |A| = 3 − 4 = −1 ≠ 0. A is non-singular, so the system has a unique solution. **The system is consistent.** (In fact x = 0, y = 1.)

**2.** 2x − y = 5, x + y = 4.

*Solution.* A = [2 −1; 1 1], |A| = 2 + 1 = 3 ≠ 0. **The system is consistent** (unique solution x = 3, y = 1).

**3.** x + 3y = 5, 2x + 6y = 8.

*Solution.* A = [1 3; 2 6], B = [5; 8]. |A| = 6 − 6 = 0, so A is singular. adj A = [6 −3; −2 1].

```
(adj A)B = [  6  −3 ] [ 5 ]   [ 30 − 24  ]   [  6 ]
           [ −2   1 ] [ 8 ] = [ −10 + 8  ] = [ −2 ] ≠ O
```

So **the system is inconsistent** (no solution). (Indeed, doubling the first equation gives 2x + 6y = 10, which contradicts 2x + 6y = 8.)

**4.** x + y + z = 1, 2x + 3y + 2z = 2, ax + ay + 2az = 4.

*Solution.* A = [1 1 1; 2 3 2; a a 2a].

|A| = 1(6a − 2a) − 1(4a − 2a) + 1(2a − 3a) = 4a − 2a − a = **a**.

So for **a ≠ 0**, |A| ≠ 0, the system has a unique solution and **is consistent**. (If a = 0, the third equation reads 0 = 4, which is impossible, so the system would have no solution. The question intends a ≠ 0, for which the system is consistent.)

**5.** 3x − y − 2z = 2, 2y − z = −1, 3x − 5y = 3.

*Solution.* A = [3 −1 −2; 0 2 −1; 3 −5 0], B = [2; −1; 3].

|A| = 3(0 − 5) − (−1)(0 + 3) + (−2)(0 − 6) = −15 + 3 + 12 = 0. A is singular.

Cofactors: A₁₁ = −5, A₁₂ = −(0 + 3) = −3, A₁₃ = −6; A₂₁ = −(0 − 10) = 10, A₂₂ = 0 + 6 = 6, A₂₃ = −(−15 + 3) = 12; A₃₁ = 1 + 4 = 5, A₃₂ = −(−3 − 0) = 3, A₃₃ = 6.

```
adj A = [ −5  10  5 ]           (adj A)B = [ −10 − 10 + 15 ]   [ −5 ]
        [ −3   6  3 ]                      [ −6 − 6 + 9    ] = [ −3 ] ≠ O
        [ −6  12  6 ]                      [ −12 − 12 + 18 ]   [ −6 ]
```

So **the system is inconsistent**.

**6.** 5x − y + 4z = 5, 2x + 3y + 5z = 2, 5x − 2y + 6z = −1.

*Solution.* A = [5 −1 4; 2 3 5; 5 −2 6].

|A| = 5(18 + 10) − (−1)(12 − 25) + 4(−4 − 15) = 140 − 13 − 76 = 51 ≠ 0.

A is non-singular, so the system has a unique solution. **The system is consistent.** (Its solution is x = 3, y = 2, z = −2.)

**Questions 7 to 14: solve each system using the matrix method.**

**7.** 5x + 2y = 4, 7x + 3y = 5.

*Solution.* A = [5 2; 7 3], B = [4; 5]. |A| = 15 − 14 = 1 ≠ 0. A⁻¹ = adj A / 1 = [3 −2; −7 5].

```
X = A⁻¹B = [  3  −2 ] [ 4 ]   [ 12 − 10  ]   [  2 ]
           [ −7   5 ] [ 5 ] = [ −28 + 25 ] = [ −3 ]
```

**x = 2, y = −3.**

**8.** 2x − y = −2, 3x + 4y = 3.

*Solution.* A = [2 −1; 3 4], B = [−2; 3]. |A| = 8 + 3 = 11. A⁻¹ = (1/11)[4 1; −3 2].

```
X = (1/11) [  4  1 ] [ −2 ]   (1/11) [ −8 + 3 ]   [ −5/11 ]
           [ −3  2 ] [  3 ] =        [  6 + 6 ] = [ 12/11 ]
```

**x = −5/11, y = 12/11.**

**9.** 4x − 3y = 3, 3x − 5y = 7.

*Solution.* A = [4 −3; 3 −5], B = [3; 7]. |A| = −20 + 9 = −11. adj A = [−5 3; −3 4].

```
X = −(1/11) [ −5  3 ] [ 3 ]   −(1/11) [ −15 + 21 ]   −(1/11) [  6 ]   [  −6/11 ]
            [ −3  4 ] [ 7 ] =         [  −9 + 28 ] =         [ 19 ] = [ −19/11 ]
```

**x = −6/11, y = −19/11.**

**10.** 5x + 2y = 3, 3x + 2y = 5.

*Solution.* A = [5 2; 3 2], B = [3; 5]. |A| = 10 − 6 = 4. adj A = [2 −2; −3 5].

```
X = (1/4) [  2  −2 ] [ 3 ]   (1/4) [ 6 − 10  ]   (1/4) [ −4 ]   [ −1 ]
          [ −3   5 ] [ 5 ] =       [ −9 + 25 ] =       [ 16 ] = [  4 ]
```

**x = −1, y = 4.**

**11.** 2x + y + z = 1, x − 2y − z = 3/2, 3y − 5z = 9.

*Solution.* A = [2 1 1; 1 −2 −1; 0 3 −5], B = [1; 3/2; 9].

|A| = 2(10 + 3) − 1(−5 − 0) + 1(3 − 0) = 26 + 5 + 3 = 34.

Cofactors: A₁₁ = 13, A₁₂ = −(−5 − 0) = 5, A₁₃ = 3; A₂₁ = −(−5 − 3) = 8, A₂₂ = −10 − 0 = −10, A₂₃ = −(6 − 0) = −6; A₃₁ = −1 + 2 = 1, A₃₂ = −(−2 − 1) = 3, A₃₃ = −4 − 1 = −5.

```
adj A = [ 13    8   1 ]
        [  5  −10   3 ]
        [  3   −6  −5 ]

X = (1/34) [ 13    8   1 ] [  1  ]   (1/34) [ 13 + 12 + 9  ]   (1/34) [  34 ]   [   1  ]
           [  5  −10   3 ] [ 3/2 ] =        [ 5 − 15 + 27  ] =        [  17 ] = [  1/2 ]
           [  3   −6  −5 ] [  9  ]          [ 3 − 9 − 45   ]          [ −51 ]   [ −3/2 ]
```

**x = 1, y = 1/2, z = −3/2.**

**12.** x − y + z = 4, 2x + y − 3z = 0, x + y + z = 2.

*Solution.* A = [1 −1 1; 2 1 −3; 1 1 1], B = [4; 0; 2].

|A| = 1(1 + 3) − (−1)(2 + 3) + 1(2 − 1) = 4 + 5 + 1 = 10.

Cofactors: A₁₁ = 4, A₁₂ = −(2 + 3) = −5, A₁₃ = 1; A₂₁ = −(−1 − 1) = 2, A₂₂ = 1 − 1 = 0, A₂₃ = −(1 + 1) = −2; A₃₁ = 3 − 1 = 2, A₃₂ = −(−3 − 2) = 5, A₃₃ = 1 + 2 = 3.

```
adj A = [  4   2   2 ]
        [ −5   0   5 ]
        [  1  −2   3 ]

X = (1/10) [  4   2   2 ] [ 4 ]   (1/10) [ 16 + 0 + 4  ]   (1/10) [  20 ]   [  2 ]
           [ −5   0   5 ] [ 0 ] =        [ −20 + 0 + 10 ] =       [ −10 ] = [ −1 ]
           [  1  −2   3 ] [ 2 ]          [ 4 − 0 + 6   ]          [  10 ]   [  1 ]
```

**x = 2, y = −1, z = 1.**

**13.** 2x + 3y + 3z = 5, x − 2y + z = −4, 3x − y − 2z = 3.

*Solution.* A = [2 3 3; 1 −2 1; 3 −1 −2], B = [5; −4; 3].

|A| = 2(4 + 1) − 3(−2 − 3) + 3(−1 + 6) = 10 + 15 + 15 = 40.

Cofactors: A₁₁ = 5, A₁₂ = −(−2 − 3) = 5, A₁₃ = 5; A₂₁ = −(−6 + 3) = 3, A₂₂ = −4 − 9 = −13, A₂₃ = −(−2 − 9) = 11; A₃₁ = 3 + 6 = 9, A₃₂ = −(2 − 3) = 1, A₃₃ = −4 − 3 = −7.

```
adj A = [ 5    3   9 ]
        [ 5  −13   1 ]
        [ 5   11  −7 ]

X = (1/40) [ 5    3   9 ] [  5 ]   (1/40) [ 25 − 12 + 27 ]   (1/40) [  40 ]   [  1 ]
           [ 5  −13   1 ] [ −4 ] =        [ 25 + 52 + 3  ] =        [  80 ] = [  2 ]
           [ 5   11  −7 ] [  3 ]          [ 25 − 44 − 21 ]          [ −40 ]   [ −1 ]
```

**x = 1, y = 2, z = −1.**

**14.** x − y + 2z = 7, 3x + 4y − 5z = −5, 2x − y + 3z = 12.

*Solution.* A = [1 −1 2; 3 4 −5; 2 −1 3], B = [7; −5; 12].

|A| = 1(12 − 5) − (−1)(9 + 10) + 2(−3 − 8) = 7 + 19 − 22 = 4.

Cofactors: A₁₁ = 7, A₁₂ = −(9 + 10) = −19, A₁₃ = −3 − 8 = −11; A₂₁ = −(−3 + 2) = 1, A₂₂ = 3 − 4 = −1, A₂₃ = −(−1 + 2) = −1; A₃₁ = 5 − 8 = −3, A₃₂ = −(−5 − 6) = 11, A₃₃ = 4 + 3 = 7.

```
adj A = [   7   1  −3 ]
        [ −19  −1  11 ]
        [ −11  −1   7 ]

X = (1/4) [   7   1  −3 ] [  7 ]   (1/4) [ 49 − 5 − 36    ]   (1/4) [  8 ]   [ 2 ]
          [ −19  −1  11 ] [ −5 ] =       [ −133 + 5 + 132 ] =       [  4 ] = [ 1 ]
          [ −11  −1   7 ] [ 12 ]         [ −77 + 5 + 84   ]         [ 12 ]   [ 3 ]
```

**x = 2, y = 1, z = 3.**

**15.** If A = [2 −3 5; 3 2 −4; 1 1 −2], find A⁻¹. Using A⁻¹, solve 2x − 3y + 5z = 11, 3x + 2y − 4z = −5, x + y − 2z = −3.

*Solution.* |A| = 2(−4 + 4) − (−3)(−6 + 4) + 5(3 − 2) = 0 − 6 + 5 = **−1**.

Cofactors: A₁₁ = −4 + 4 = 0, A₁₂ = −(−6 + 4) = 2, A₁₃ = 3 − 2 = 1; A₂₁ = −(6 − 5) = −1, A₂₂ = −4 − 5 = −9, A₂₃ = −(2 + 3) = −5; A₃₁ = 12 − 10 = 2, A₃₂ = −(−8 − 15) = 23, A₃₃ = 4 + 9 = 13.

```
adj A = [ 0  −1   2 ]             A⁻¹ = (1/−1) adj A = [  0   1   −2 ]
        [ 2  −9  23 ]                                  [ −2   9  −23 ]
        [ 1  −5  13 ]                                  [ −1   5  −13 ]
```

The system is AX = B with B = [11; −5; −3]:

```
X = A⁻¹B = [  0   1   −2 ] [ 11 ]   [ 0 − 5 + 6     ]   [ 1 ]
           [ −2   9  −23 ] [ −5 ] = [ −22 − 45 + 69 ] = [ 2 ]
           [ −1   5  −13 ] [ −3 ]   [ −11 − 25 + 39 ]   [ 3 ]
```

**x = 1, y = 2, z = 3.**

**16.** The cost of 4 kg onion, 3 kg wheat and 2 kg rice is ₹60. The cost of 2 kg onion, 4 kg wheat and 6 kg rice is ₹90. The cost of 6 kg onion, 2 kg wheat and 3 kg rice is ₹70. Find the cost of each item per kg by the matrix method.

*Solution.* Let the costs per kg of onion, wheat and rice be ₹x, ₹y and ₹z. Then

4x + 3y + 2z = 60, 2x + 4y + 6z = 90, 6x + 2y + 3z = 70.

A = [4 3 2; 2 4 6; 6 2 3], B = [60; 90; 70].

|A| = 4(12 − 12) − 3(6 − 36) + 2(4 − 24) = 0 + 90 − 40 = 50.

Cofactors: A₁₁ = 0, A₁₂ = −(6 − 36) = 30, A₁₃ = 4 − 24 = −20; A₂₁ = −(9 − 4) = −5, A₂₂ = 12 − 12 = 0, A₂₃ = −(8 − 18) = 10; A₃₁ = 18 − 8 = 10, A₃₂ = −(24 − 4) = −20, A₃₃ = 16 − 6 = 10.

```
adj A = [   0  −5   10 ]
        [  30   0  −20 ]
        [ −20  10   10 ]

X = (1/50) [   0  −5   10 ] [ 60 ]   (1/50) [ 0 − 450 + 700     ]   (1/50) [ 250 ]   [ 5 ]
           [  30   0  −20 ] [ 90 ] =        [ 1800 + 0 − 1400   ] =        [ 400 ] = [ 8 ]
           [ −20  10   10 ] [ 70 ]          [ −1200 + 900 + 700 ]          [ 400 ]   [ 8 ]
```

**Onion costs ₹5 per kg, wheat ₹8 per kg and rice ₹8 per kg.** (Check: 20 + 24 + 16 = 60 ✔; 10 + 32 + 48 = 90 ✔; 30 + 16 + 24 = 70 ✔.)

### Miscellaneous Exercise on Chapter 4

**1.** Prove that the determinant

```
|   x     sin θ   cos θ |
| −sin θ   −x       1   |
|  cos θ    1       x   |
```

is independent of θ.

*Solution.* Expanding along R₁:

Δ = x(−x · x − 1 · 1) − sin θ(−sin θ · x − 1 · cos θ) + cos θ(−sin θ · 1 − (−x) cos θ)

= x(−x² − 1) + sin θ(x sin θ + cos θ) + cos θ(x cos θ − sin θ)

= −x³ − x + x sin²θ + sin θ cos θ + x cos²θ − sin θ cos θ

= −x³ − x + x(sin²θ + cos²θ) = −x³ − x + x = **−x³**.

The value −x³ does not contain θ, so **the determinant is independent of θ**.

**2.** Evaluate

```
| cos α cos β    cos α sin β    −sin α |
|   −sin β          cos β          0   |
| sin α cos β    sin α sin β     cos α |
```

*Solution.* Expanding along R₁:

- Term 1: cos α cos β × [cos β · cos α − 0 · sin α sin β] = cos²α cos²β
- Term 2: −cos α sin β × [(−sin β) cos α − 0 · sin α cos β] = −cos α sin β × (−sin β cos α) = cos²α sin²β
- Term 3: (−sin α) × [(−sin β)(sin α sin β) − cos β (sin α cos β)] = (−sin α) × (−sin α)(sin²β + cos²β) = sin²α

Δ = cos²α cos²β + cos²α sin²β + sin²α = cos²α(cos²β + sin²β) + sin²α = cos²α + sin²α = **1**.

**3.** If A⁻¹ = [3 −1 1; −15 6 −5; 5 −2 2] and B = [1 2 −2; −1 3 0; 0 −2 1], find (AB)⁻¹.

*Solution.* (AB)⁻¹ = B⁻¹A⁻¹, so we need B⁻¹.

|B| = 1(3 − 0) − 2(−1 − 0) + (−2)(2 − 0) = 3 + 2 − 4 = 1.

Cofactors of B: B₁₁ = 3, B₁₂ = −(−1 − 0) = 1, B₁₃ = 2 − 0 = 2; B₂₁ = −(2 − 4) = 2, B₂₂ = 1 − 0 = 1, B₂₃ = −(−2 − 0) = 2; B₃₁ = 0 + 6 = 6, B₃₂ = −(0 − 2) = 2, B₃₃ = 3 + 2 = 5.

```
B⁻¹ = (1/1) adj B = [ 3  2  6 ]
                    [ 1  1  2 ]
                    [ 2  2  5 ]

(AB)⁻¹ = B⁻¹A⁻¹ = [ 3  2  6 ] [   3  −1   1 ]   [ 9 − 30 + 30    −3 + 12 − 12   3 − 10 + 12 ]   [  9  −3  5 ]
                  [ 1  1  2 ] [ −15   6  −5 ] = [ 3 − 15 + 10    −1 + 6 − 4     1 − 5 + 4   ] = [ −2   1  0 ]
                  [ 2  2  5 ] [   5  −2   2 ]   [ 6 − 30 + 25    −2 + 12 − 10   2 − 10 + 10 ]   [  1   0  2 ]
```

**(AB)⁻¹ = [9 −3 5; −2 1 0; 1 0 2].**

**4.** Let A = [1 −2 1; −2 3 1; 1 1 5]. Verify that (i) [adj A]⁻¹ = adj(A⁻¹) (ii) (A⁻¹)⁻¹ = A.

*Solution.* |A| = 1(15 − 1) − (−2)(−10 − 1) + 1(−2 − 3) = 14 − 22 − 5 = **−13**.

Cofactors: A₁₁ = 14, A₁₂ = −(−10 − 1) = 11, A₁₃ = −2 − 3 = −5; A₂₁ = −(−10 − 1) = 11, A₂₂ = 5 − 1 = 4, A₂₃ = −(1 + 2) = −3; A₃₁ = −2 − 3 = −5, A₃₂ = −(1 + 2) = −3, A₃₃ = 3 − 4 = −1.

```
adj A = [ 14  11  −5 ]          A⁻¹ = (1/|A|) adj A = −(1/13) [ 14  11  −5 ]
        [ 11   4  −3 ]                                        [ 11   4  −3 ]
        [ −5  −3  −1 ]                                        [ −5  −3  −1 ]
```

(i) **Left side, [adj A]⁻¹.** Let C = adj A. Then |C| = |A|² = 169 (by |adj A| = |A|² for order 3; directly, 14(−4 − 9) − 11(−11 − 15) + (−5)(−33 + 20) = −182 + 286 + 65 = 169 ✔). The cofactors of C give

```
adj C = [ −13   26  −13 ]
        [  26  −39  −13 ]
        [ −13  −13  −65 ]
```

(for example, C₁₁ = 4(−1) − (−3)(−3) = −13 and C₁₂ = −(11(−1) − (−3)(−5)) = −(−11 − 15) = 26). So

```
[adj A]⁻¹ = (1/169) adj C = [ −1/13    2/13   −1/13 ]
                            [  2/13   −3/13   −1/13 ]
                            [ −1/13   −1/13   −5/13 ]
```

**Right side, adj(A⁻¹).** A⁻¹ = −(1/13)C. Each cofactor of A⁻¹ is a 2 × 2 determinant of entries of −(1/13)C, so it equals (−1/13)² = 1/169 times the corresponding cofactor of C. Hence adj(A⁻¹) = (1/169) adj C, which is the same matrix as above.

So **[adj A]⁻¹ = adj(A⁻¹) = −(1/13)A** ✔.

(ii) |A⁻¹| = 1/|A| = −1/13 and adj(A⁻¹) = −(1/13)A (from part (i)). So

(A⁻¹)⁻¹ = adj(A⁻¹)/|A⁻¹| = (−(1/13)A)/(−1/13) = **A** ✔.

**5.** Evaluate

```
|   x       y     x + y |
|   y     x + y     x   |
| x + y     x       y   |
```

*Solution.* Expanding along R₁:

Δ = x[(x + y)y − x · x] − y[y · y − x(x + y)] + (x + y)[y · x − (x + y)(x + y)]

= x(xy + y² − x²) − y(y² − x² − xy) + (x + y)(xy − x² − 2xy − y²)

= x²y + xy² − x³ − y³ + x²y + xy² − (x + y)(x² + xy + y²)

= 2x²y + 2xy² − x³ − y³ − (x³ + 2x²y + 2xy² + y³)

= **−2(x³ + y³)**.

**6.** Evaluate

```
| 1    x      y   |
| 1  x + y    y   |
| 1    x    x + y |
```

*Solution.* Expanding along R₁:

Δ = 1[(x + y)(x + y) − y · x] − x[1 · (x + y) − y · 1] + y[1 · x − (x + y) · 1]

= (x² + 2xy + y² − xy) − x(x) + y(−y)

= x² + xy + y² − x² − y² = **xy**.

**7.** Solve the system using matrices:

2/x + 3/y + 10/z = 4, 4/x − 6/y + 5/z = 1, 6/x + 9/y − 20/z = 2.

*Solution.* Put 1/x = p, 1/y = q, 1/z = r. Then 2p + 3q + 10r = 4, 4p − 6q + 5r = 1, 6p + 9q − 20r = 2.

A = [2 3 10; 4 −6 5; 6 9 −20], X = [p; q; r], B = [4; 1; 2].

|A| = 2(120 − 45) − 3(−80 − 30) + 10(36 + 36) = 150 + 330 + 720 = 1200.

Cofactors: A₁₁ = 120 − 45 = 75, A₁₂ = −(−80 − 30) = 110, A₁₃ = 36 + 36 = 72; A₂₁ = −(−60 − 90) = 150, A₂₂ = −40 − 60 = −100, A₂₃ = −(18 − 18) = 0; A₃₁ = 15 + 60 = 75, A₃₂ = −(10 − 40) = 30, A₃₃ = −12 − 12 = −24.

```
adj A = [ 75   150   75 ]
        [ 110 −100   30 ]
        [ 72     0  −24 ]

X = (1/1200) [  75   150   75 ] [ 4 ]   (1/1200) [ 300 + 150 + 150 ]   (1/1200) [ 600 ]   [ 1/2 ]
             [ 110  −100   30 ] [ 1 ] =          [ 440 − 100 + 60  ] =          [ 400 ] = [ 1/3 ]
             [  72     0  −24 ] [ 2 ]            [ 288 + 0 − 48    ]            [ 240 ]   [ 1/5 ]
```

So p = 1/2, q = 1/3, r = 1/5, that is **x = 2, y = 3, z = 5**. (Check: 1 + 1 + 2 = 4 ✔; 2 − 2 + 1 = 1 ✔; 3 + 3 − 4 = 2 ✔.)

**8.** If x, y, z are non-zero real numbers, then the inverse of A = [x 0 0; 0 y 0; 0 0 z] is

(A) [x⁻¹ 0 0; 0 y⁻¹ 0; 0 0 z⁻¹] (B) xyz [x⁻¹ 0 0; 0 y⁻¹ 0; 0 0 z⁻¹] (C) (1/xyz)[x 0 0; 0 y 0; 0 0 z] (D) (1/xyz)[1 0 0; 0 1 0; 0 0 1].

*Solution.* |A| = xyz ≠ 0. Cofactors: A₁₁ = yz, A₂₂ = xz, A₃₃ = xy, all others 0. So adj A = [yz 0 0; 0 xz 0; 0 0 xy] and

A⁻¹ = (1/xyz)[yz 0 0; 0 xz 0; 0 0 xy] = [1/x 0 0; 0 1/y 0; 0 0 1/z] = [x⁻¹ 0 0; 0 y⁻¹ 0; 0 0 z⁻¹].

**Answer: (A).**

**9.** Let A = [1 sin θ 1; −sin θ 1 sin θ; −1 −sin θ 1], where 0 ≤ θ ≤ 2π. Then (A) det(A) = 0 (B) det(A) ∈ (2, ∞) (C) det(A) ∈ (2, 4) (D) det(A) ∈ [2, 4].

*Solution.* Expanding along R₁:

det A = 1(1 + sin²θ) − sin θ(−sin θ + sin θ) + 1(sin²θ + 1) = 1 + sin²θ − 0 + sin²θ + 1 = **2 + 2 sin²θ**.

Since 0 ≤ sin²θ ≤ 1, we get 2 ≤ det A ≤ 4; the value 2 occurs at θ = 0 and the value 4 at θ = π/2. So det A ∈ [2, 4]. **Answer: (D).**

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** A is a square matrix of order 3 with |A| = 4. Find |adj A|, |2A|, |A⁻¹| and |A · adj A|.

::: solve
Step: For order n, |adj A| = |A|ⁿ⁻¹; with n = 3, |adj A| = 4² = 16.
Step: |kA| = kⁿ|A|, so |2A| = 2³ × 4 = 32.
Step: AA⁻¹ = I gives |A||A⁻¹| = 1, so |A⁻¹| = 1/4.
Step: A · adj A = |A| I = 4I, so |A · adj A| = 4³ = 64 (also |A||adj A| = 4 × 16 = 64).
Answer: Since A has order 3 and |A| = 4, the result |adj A| = |A|ⁿ⁻¹ gives |adj A| = 4² = 16. Multiplying a 3 × 3 matrix by 2 multiplies each of its three rows by 2, so |2A| = 2³|A| = 32. From AA⁻¹ = I and |AB| = |A||B| we get |A||A⁻¹| = 1, so |A⁻¹| = 1/4. Finally, A(adj A) = |A| I = 4I, whose determinant is 4³ = 64; this agrees with |A| × |adj A| = 4 × 16 = 64.
:::

**Q2.** Examine the consistency of the system x + y + z = 3, 2x − y + z = 2, 3x + 2z = 6. What changes if the last equation is 3x + 2z = 5?

::: solve
Step: A = [1 1 1; 2 −1 1; 3 0 2]; |A| = 1(−2 − 0) − 1(4 − 3) + 1(0 + 3) = −2 − 1 + 3 = 0, so A is singular.
Step: Cofactors give adj A = [−2 −2 2; −1 −1 1; 3 3 −3].
Step: With B = [3; 2; 6]: (adj A)B = [−6 − 4 + 12; −3 − 2 + 6; 9 + 6 − 18] = [2; 1; −3] ≠ O, so inconsistent.
Step: With B = [3; 2; 5]: (adj A)B = [0; 0; 0] = O; the third equation is the sum of the first two, so infinitely many solutions.
Answer: The coefficient matrix A = [1 1 1; 2 −1 1; 3 0 2] has |A| = 0, so A is singular and the matrix method cannot give a unique solution. We compute adj A = [−2 −2 2; −1 −1 1; 3 3 −3]. For the right side B = [3; 2; 6], (adj A)B = [2; 1; −3], which is not the zero matrix, so the system is inconsistent: it has no solution. Indeed, adding the first two equations gives 3x + 2z = 5, which contradicts 3x + 2z = 6. If the last equation is 3x + 2z = 5, then (adj A)B = O, and the third equation is just the sum of the first two, so the system is consistent with infinitely many solutions.
:::

### Long answer question (5 marks)

**Q3.** Solve by the matrix method: x + y + z = 6, x − y + z = 2, 2x + y − z = 1.

::: solve
Step: Write AX = B with A = [1 1 1; 1 −1 1; 2 1 −1], X = [x; y; z], B = [6; 2; 1].
Step: |A| = 1(1 − 1) − 1(−1 − 2) + 1(1 + 2) = 0 + 3 + 3 = 6 ≠ 0, so A⁻¹ exists and the solution is unique.
Step: Cofactors: A₁₁ = 0, A₁₂ = 3, A₁₃ = 3; A₂₁ = 2, A₂₂ = −3, A₂₃ = 1; A₃₁ = 2, A₃₂ = 0, A₃₃ = −2.
Step: adj A = [0 2 2; 3 −3 0; 3 1 −2] and A⁻¹ = (1/6) adj A.
Step: X = (1/6)[0 + 4 + 2; 18 − 6 + 0; 18 + 2 − 2] = (1/6)[6; 12; 18] = [1; 2; 3].
Answer: In matrix form the system is AX = B, where A = [1 1 1; 1 −1 1; 2 1 −1] is the coefficient matrix, X = [x; y; z] and B = [6; 2; 1]. Expanding along the first row, |A| = 1(1 − 1) − 1(−1 − 2) + 1(1 + 2) = 6. Since |A| ≠ 0, A is non-singular, its inverse exists, and the system is consistent with a unique solution X = A⁻¹B.
Answer: The cofactors of A are A₁₁ = (−1)(−1) − 1(1) = 0, A₁₂ = −((1)(−1) − (1)(2)) = 3, A₁₃ = (1)(1) − (−1)(2) = 3, A₂₁ = −((1)(−1) − (1)(1)) = 2, A₂₂ = (1)(−1) − (1)(2) = −3, A₂₃ = −((1)(1) − (1)(2)) = 1, A₃₁ = (1)(1) − (1)(−1) = 2, A₃₂ = −((1)(1) − (1)(1)) = 0 and A₃₃ = (1)(−1) − (1)(1) = −2. Transposing the matrix of cofactors, adj A = [0 2 2; 3 −3 0; 3 1 −2], so A⁻¹ = (1/6)[0 2 2; 3 −3 0; 3 1 −2].
Answer: Therefore X = A⁻¹B = (1/6)[0 × 6 + 2 × 2 + 2 × 1; 3 × 6 − 3 × 2 + 0 × 1; 3 × 6 + 1 × 2 − 2 × 1] = (1/6)[6; 12; 18] = [1; 2; 3]. So x = 1, y = 2 and z = 3. Checking in the original equations: 1 + 2 + 3 = 6, 1 − 2 + 3 = 2 and 2 + 2 − 3 = 1, so all three are satisfied.
:::

## Practice questions

1. (1 mark) Find x if |x 3; 2 x| = |5 3; 2 5|.
2. (1 mark) A is a square matrix of order 3 with |A| = −2. Find |3A|.
3. (1 mark) Write the minor and the cofactor of a₂₁ in |2 −1 4; 3 0 5; 1 6 −2|.
4. (2 marks) Find the area of the triangle with vertices (1, 2), (−2, 3) and (−3, −4).
5. (2 marks) Using determinants, show that (1, −1), (2, 1) and (4, 5) are collinear.
6. (2 marks) For what value of k is the matrix [k 2; 3 6] singular?
7. (3 marks) Find the inverse of A = [3 −1; 4 2] and verify that AA⁻¹ = I.
8. (3 marks) Examine the consistency of 2x − 3y = 5, 4x − 6y = 10. How many solutions does it have?
9. (5 marks) Solve by the matrix method: x + 2y − 3z = −4, 2x + 3y + 2z = 2, 3x − 3y − 4z = 11.
10. (Case-based, 4 marks) At a fruit shop, Aman buys 2 kg apples, 1 kg grapes and 1 kg oranges for ₹380; Bina buys 1 kg apples, 2 kg grapes and 1 kg oranges for ₹340; Chetan buys 1 kg apples, 1 kg grapes and 3 kg oranges for ₹380. Let the prices per kg be ₹x, ₹y and ₹z. (i) Write the system as AX = B. (ii) Find |A| and say why the prices can be found uniquely. (iii) Find adj A. (iv) Find the price of each fruit per kg.

### Answers

1. x² − 6 = 25 − 6, so x² = 25 and **x = ±5**.
2. |3A| = 3³|A| = 27 × (−2) = **−54**.
3. Delete row 2 and column 1: M₂₁ = |−1 4; 6 −2| = 2 − 24 = **−22**; A₂₁ = (−1)³M₂₁ = **22**.
4. Δ = ½[1(3 + 4) − 2(−2 + 3) + 1(8 + 9)] = ½(7 − 2 + 17) = 11. **Area = 11 square units.**
5. |1 −1 1; 2 1 1; 4 5 1| = 1(1 − 5) + 1(2 − 4) + 1(10 − 4) = −4 − 2 + 6 = 0. The area is 0, so **the points are collinear**.
6. Singular means |A| = 0: 6k − 6 = 0, so **k = 1**.
7. |A| = 6 + 4 = 10, adj A = [2 1; −4 3], so **A⁻¹ = (1/10)[2 1; −4 3]**. Check: [3 −1; 4 2][2 1; −4 3] = [6 + 4  3 − 3; 8 − 8  4 + 6] = [10 0; 0 10], and dividing by 10 gives I ✔.
8. A = [2 −3; 4 −6], |A| = −12 + 12 = 0. adj A = [−6 3; −4 2], (adj A)B = [−30 + 30; −20 + 20] = O. The second equation is twice the first, so **the system is consistent with infinitely many solutions** (all points on the line 2x − 3y = 5).
9. |A| = 1(−12 + 6) − 2(−8 − 6) + (−3)(−6 − 9) = −6 + 28 + 45 = 67. adj A = [−6 17 13; 14 5 −8; −15 9 −1]. X = (1/67)[24 + 34 + 143; −56 + 10 − 88; 60 + 18 − 11] = (1/67)[201; −134; 67] = [3; −2; 1]. **x = 3, y = −2, z = 1.** (Check: 3 − 4 − 3 = −4 ✔; 6 − 6 + 2 = 2 ✔; 9 + 6 − 4 = 11 ✔.)
10. (i) A = [2 1 1; 1 2 1; 1 1 3], X = [x; y; z], B = [380; 340; 380]. (ii) |A| = 2(6 − 1) − 1(3 − 1) + 1(1 − 2) = 10 − 2 − 1 = **7** ≠ 0, so A is non-singular and the system has a unique solution. (iii) **adj A = [5 −2 −1; −2 5 −1; −1 −1 3]**. (iv) X = (1/7)[1900 − 680 − 380; −760 + 1700 − 380; −380 − 340 + 1140] = (1/7)[840; 560; 420] = [120; 80; 60]. **Apples ₹120 per kg, grapes ₹80 per kg, oranges ₹60 per kg.**
