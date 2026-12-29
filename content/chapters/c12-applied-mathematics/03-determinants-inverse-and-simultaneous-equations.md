---
title: Determinants, Inverse of a Matrix and Simultaneous Equations
chapter: 3
summary: Determinants of order 1, 2 and 3, minors and cofactors, properties, adjoint and inverse of a matrix, and solving linear equations by the matrix method and Cramer's rule. CBSE Applied Mathematics Class 12, Unit II, every syllabus topic, with worked examples and exercises solved.
---
## Chapter coverage

Every topic of the CBSE 2026-27 syllabus for this unit (Applied Mathematics, code 241), in syllabus order:

- ✅ 3.1 Determinant of a square matrix · order 1, 2 and 3, expansion along any row or column (CBSE syllabus 2.4)
- ✅ 3.2 Minors and cofactors · expansion by cofactors, the "alien cofactor" result (CBSE syllabus 2.4)
- ✅ 3.3 Singular and non-singular matrices (CBSE syllabus 2.4)
- ✅ 3.4 Properties of determinants · |A′| = |A|, |kA| = kⁿ|A|, |AB| = |A||B|, simple properties used for evaluation (CBSE syllabus 2.4)
- ✅ 3.5 Inverse of a matrix · definition, uniqueness, adjoint, A(adj A) = (adj A)A = |A|I, A⁻¹ = adj A/|A|, properties (AB)⁻¹, (A⁻¹)⁻¹, (A′)⁻¹, inverse of 2×2 and 3×3 matrices (CBSE syllabus 2.5)
- ✅ 3.6 Solving simultaneous linear equations by the matrix method · X = A⁻¹B, consistency and inconsistency (CBSE syllabus 2.6)
- ✅ 3.7 Cramer's rule · D, D₁, D₂, D₃ and the cases D ≠ 0, D = 0 (CBSE syllabus 2.6)
- ✅ 3.8 Real-life problems · investment, prices, awards, production and sales (CBSE syllabus 2.6)
- ✅ Worked exercises with full solutions

> **CBSE 2026-27:** Unit II Algebra carries 10 marks in all (this chapter together with Chapter 2, Matrices). Determinants are needed only up to order 3. Systems of equations are non-homogeneous (constants not all zero) and have at most three variables. Questions are usually: evaluate a determinant, find a cofactor or adjoint, find an inverse, solve a system by matrix method or Cramer's rule, or set up and solve a word problem.

## 3.1 Determinant of a square matrix

### 3.1.1 What is a determinant?

To every **square matrix** A we attach a single number called its **determinant**, written **|A|**, **det A** or **Δ**. Only square matrices have determinants; a 2×3 matrix has none.

The determinant tells us at once whether a system of equations has a unique solution and whether a matrix has an inverse. That is why it matters in business problems: if the determinant of the coefficient matrix is zero, the data do not fix the unknowns (prices, amounts, quantities) uniquely.

Notation: the matrix is written with square brackets, the determinant with vertical bars. In this chapter a matrix is written row by row, rows separated by semicolons:

- matrix A = [2 3; 1 4] (row 1 is 2, 3; row 2 is 1, 4)
- its determinant |A| = |2 3; 1 4|

Note: |A| is a number, not a matrix, and the bars do **not** mean "absolute value". A determinant can be negative.

### 3.1.2 Determinant of order 1

If A = [a] (a 1×1 matrix), then |A| = a.

**Example 1.** |5| = 5 and |−3| = −3 (not 3; the bars are not modulus here).

### 3.1.3 Determinant of order 2

If A = [a₁₁ a₁₂; a₂₁ a₂₂], then

**|A| = a₁₁a₂₂ − a₁₂a₂₁**

that is, (product of the leading diagonal) minus (product of the other diagonal).

**Example 2.** Evaluate |3 −2; 4 5|.

Solution: = 3 × 5 − (−2) × 4 = 15 + 8 = **23**.

**Example 3.** Evaluate |x x+1; x−1 x|.

Solution: = x·x − (x + 1)(x − 1) = x² − (x² − 1) = **1**. (The answer does not depend on x.)

**Example 4.** Find x if |x 2; 3 x| = |4 2; 3 1|.

Solution: LHS = x² − 6. RHS = 4 − 6 = −2.

So x² − 6 = −2, x² = 4, **x = ±2**.

### 3.1.4 Determinant of order 3: expansion along a row or column

For A = [a₁₁ a₁₂ a₁₃; a₂₁ a₂₂ a₂₃; a₃₁ a₃₂ a₃₃], expanding along **row 1**:

|A| = a₁₁ |a₂₂ a₂₃; a₃₂ a₃₃| − a₁₂ |a₂₁ a₂₃; a₃₁ a₃₃| + a₁₃ |a₂₁ a₂₂; a₃₁ a₃₂|

Each element of the row is multiplied by the 2×2 determinant left after deleting its row and column, with signs **+, −, +**.

The same determinant can be expanded along **any row or any column**; the answer is always the same. The sign attached to the element in row i, column j is (−1)ⁱ⁺ʲ, which gives the **sign chart**:

| | C₁ | C₂ | C₃ |
|---|---|---|---|
| R₁ | + | − | + |
| R₂ | − | + | − |
| R₃ | + | − | + |

**Tip:** expand along the row or column with the most zeros, since a zero element contributes nothing.

**Example 5.** Evaluate Δ = |2 3 −1; 1 0 4; 3 −2 5| along R₁.

Solution:

Δ = 2 |0 4; −2 5| − 3 |1 4; 3 5| + (−1) |1 0; 3 −2|

= 2(0 + 8) − 3(5 − 12) − 1(−2 − 0)

= 16 + 21 + 2 = **39**.

**Example 6.** Evaluate the same determinant along C₂ and confirm.

Solution: C₂ has elements 3, 0, −2 with signs −, +, −.

Δ = −3 |1 4; 3 5| + 0 − (−2) |2 −1; 1 4|

= −3(5 − 12) + 2(8 + 1) = 21 + 18 = **39**. Same answer, with less work because of the zero.

**Example 7.** Find x if |1 2 x; 2 1 3; 0 1 2| = 1.

Solution: Expand along R₁:

1(1·2 − 3·1) − 2(2·2 − 3·0) + x(2·1 − 1·0) = −1 − 8 + 2x = 2x − 9.

So 2x − 9 = 1, giving **x = 5**.

## 3.2 Minors and cofactors

### 3.2.1 Definitions

- The **minor** Mᵢⱼ of the element aᵢⱼ is the determinant left after deleting row i and column j.
- The **cofactor** Aᵢⱼ of aᵢⱼ is **Aᵢⱼ = (−1)ⁱ⁺ʲ Mᵢⱼ**. So the cofactor equals the minor when i + j is even and is the negative of the minor when i + j is odd (use the sign chart).

For a 2×2 matrix, the minor of each element is just the single element diagonally opposite.

### 3.2.2 Two key results

1. **Expansion by cofactors.** The sum of products of the elements of any row (or column) with **their own** cofactors equals |A|:
   That is, |A| = a₁₁A₁₁ + a₁₂A₁₂ + a₁₃A₁₃ = a₁₁A₁₁ + a₂₁A₂₁ + a₃₁A₃₁ (and so on for any row or column).
2. **Alien cofactors.** The sum of products of the elements of one row (or column) with the cofactors of a **different** row (or column) is **zero**:
   a₁₁A₂₁ + a₁₂A₂₂ + a₁₃A₂₃ = 0.
   Reason: this sum is the expansion of a determinant whose row 2 has been replaced by a copy of row 1. A determinant with two equal rows is 0 (Section 3.4).

These two results are exactly what make the adjoint method for the inverse work (Section 3.5).

**Example 8.** Find the minors and cofactors of A = [4 −3; 2 7] and verify |A| = a₁₁A₁₁ + a₁₂A₁₂.

Solution:

M₁₁ = 7, M₁₂ = 2, M₂₁ = −3, M₂₂ = 4.

A₁₁ = +7, A₁₂ = −2, A₂₁ = −(−3) = 3, A₂₂ = +4.

a₁₁A₁₁ + a₁₂A₁₂ = 4(7) + (−3)(−2) = 28 + 6 = 34. Directly, |A| = 28 − (−6) = 34. ✔

**Example 9.** (In the table, det[…] means the determinant |…|.) For A = [1 2 3; 0 4 5; 1 0 6], find all minors and cofactors. Hence find |A| along R₁ and along C₁, and check the alien-cofactor result for R₁ with the cofactors of R₂.

Solution:

| Element | Minor (det of what is left) | Cofactor |
|---|---|---|
| a₁₁ = 1 | M₁₁ = det[4 5; 0 6] = 24 | A₁₁ = 24 |
| a₁₂ = 2 | M₁₂ = det[0 5; 1 6] = −5 | A₁₂ = 5 |
| a₁₃ = 3 | M₁₃ = det[0 4; 1 0] = −4 | A₁₃ = −4 |
| a₂₁ = 0 | M₂₁ = det[2 3; 0 6] = 12 | A₂₁ = −12 |
| a₂₂ = 4 | M₂₂ = det[1 3; 1 6] = 3 | A₂₂ = 3 |
| a₂₃ = 5 | M₂₃ = det[1 2; 1 0] = −2 | A₂₃ = 2 |
| a₃₁ = 1 | M₃₁ = det[2 3; 4 5] = −2 | A₃₁ = −2 |
| a₃₂ = 0 | M₃₂ = det[1 3; 0 5] = 5 | A₃₂ = −5 |
| a₃₃ = 6 | M₃₃ = det[1 2; 0 4] = 4 | A₃₃ = 4 |

Along R₁: |A| = 1(24) + 2(5) + 3(−4) = 24 + 10 − 12 = **22**.

Along C₁: |A| = 1(24) + 0(−12) + 1(−2) = **22**. ✔

Alien cofactors: a₁₁A₂₁ + a₁₂A₂₂ + a₁₃A₂₃ = 1(−12) + 2(3) + 3(2) = −12 + 6 + 6 = **0**. ✔

**Example 10.** Using cofactors, find |A| for A = [2 3 −1; 1 0 4; 3 −2 5] along R₂.

Solution: A₂₁ = −|3 −1; −2 5| = −(15 − 2) = −13; A₂₂ = +|2 −1; 3 5| = 10 + 3 = 13; A₂₃ = −|2 3; 3 −2| = −(−4 − 9) = 13.

|A| = 1(−13) + 0(13) + 4(13) = −13 + 52 = **39** (matches Example 5).

## 3.3 Singular and non-singular matrices

A square matrix A is called

- **singular** if |A| = 0,
- **non-singular** if |A| ≠ 0.

This classification is the heart of the chapter: only non-singular matrices have inverses, and only a system with a non-singular coefficient matrix has a unique solution.

**Example 11.** Is A = [2 4; 3 6] singular?

Solution: |A| = 12 − 12 = 0. So A is **singular**. (Notice row 2 is 1.5 times row 1.)

**Example 12.** Find k if [k 3; 4 6] is singular.

Solution: 6k − 12 = 0, so **k = 2**.

**Example 13.** For what value of x is A = [1 2 3; 4 5 6; 7 8 x] singular?

Solution: Expand along R₁:

|A| = 1(5x − 48) − 2(4x − 42) + 3(32 − 35) = 5x − 48 − 8x + 84 − 9 = 27 − 3x.

Singular means 27 − 3x = 0, so **x = 9**. For every other x, A is non-singular.

## 3.4 Properties of determinants

These properties let us evaluate determinants quickly, often without full expansion. They hold for determinants of any order; we state them for rows, and each holds equally for columns (because of Property 1). Notation for operations: Rᵢ ↔ Rⱼ (interchange), Rᵢ → kRᵢ (multiply), Rᵢ → Rᵢ + kRⱼ (add a multiple of another row); similarly with C for columns.

### 3.4.1 The three syllabus results

**Property 1: |A′| = |A|.** A matrix and its transpose have the same determinant.

For 2×2: |a b; c d| = ad − bc and |a c; b d| = ad − cb, which are equal. In general, expanding |A| along row 1 gives the same terms as expanding |A′| along column 1.

**Property 2: |kA| = kⁿ|A| for an n×n matrix A.**

Reason: kA multiplies **every** element by k, so each of the n rows is multiplied by k. Multiplying one row by k multiplies the determinant by k (Property 6 below), so n rows give kⁿ.

For 2×2: |kA| = k²|A|; for 3×3: |kA| = k³|A|. A common mistake is to write k|A|.

**Property 3: |AB| = |A||B|** for square matrices A, B of the same order.

Consequences: |A²| = |A|², |Aⁿ| = |A|ⁿ, and |AB| = |BA| even though AB ≠ BA in general.

**Example 14.** Verify |AB| = |A||B| for A = [1 2; 3 −1], B = [2 0; 1 3].

Solution: |A| = −1 − 6 = −7, |B| = 6 − 0 = 6, so |A||B| = −42.

AB = [1·2 + 2·1, 1·0 + 2·3; 3·2 + (−1)·1, 3·0 + (−1)·3] = [4 6; 5 −3].

|AB| = −12 − 30 = −42. ✔

**Example 15.** A is a 3×3 matrix with |A| = 4. Find |2A|, |−A|, |3A′| and |A²|.

Solution (n = 3):

|2A| = 2³ × 4 = **32**; |−A| = (−1)³ × 4 = **−4**; |3A′| = 3³|A′| = 27 × 4 = **108**; |A²| = |A|² = **16**.

### 3.4.2 Simple properties used for evaluation

**Property 4 (interchange).** Interchanging two rows (or columns) changes the sign of the determinant.

Example: |1 2; 3 4| = −2, while |3 4; 1 2| = 6 − 4 = 2.

**Property 5 (identical or proportional rows).** If two rows (or columns) are identical, the determinant is 0. More generally, if one row is a multiple of another, the determinant is 0.

Reason: swapping the two identical rows leaves the determinant unchanged but Property 4 says it changes sign, so Δ = −Δ, giving Δ = 0.

**Property 6 (common factor).** If every element of one row (or column) is multiplied by k, the determinant is multiplied by k. Equivalently, a common factor of a row can be taken outside.

Example: |6 9; 2 5| = 3|2 3; 2 5| = 3(10 − 6) = 12. Check: 30 − 18 = 12. ✔

**Property 7 (zero row).** If every element of a row (or column) is 0, the determinant is 0.

**Property 8 (splitting a row).** If each element of a row is a sum of two terms, the determinant splits into a sum of two determinants:

|a+p b+q; c d| = |a b; c d| + |p q; c d|.

**Property 9 (row operation Rᵢ → Rᵢ + kRⱼ).** Adding a multiple of one row to another row does **not** change the determinant. (By Property 8 it adds k times a determinant with two equal rows, which is 0.) This is the most useful property for creating zeros.

**Property 10 (triangular matrices).** The determinant of a diagonal or triangular matrix is the product of its diagonal elements.

Example: |2 5 7; 0 3 −1; 0 0 4| = 2 × 3 × 4 = 24 (expand along C₁ repeatedly).

**Example 16.** Evaluate |102 18 36; 1 3 4; 17 3 6|.

Solution: Row 1 = 6 × Row 3 (6 × 17 = 102, 6 × 3 = 18, 6 × 6 = 36). Proportional rows, so Δ = **0**.

**Example 17.** Evaluate |21 22 23; 24 25 26; 27 28 29|.

Solution: C₂ → C₂ − C₁ and C₃ → C₃ − C₁:

Δ = |21 1 2; 24 1 2; 27 1 2|. Now C₃ = 2C₂, so Δ = **0**.

**Example 18.** Evaluate |1 2 3; 2 5 7; 3 7 11| using row operations.

Solution: R₂ → R₂ − 2R₁ and R₃ → R₃ − 3R₁ (determinant unchanged):

Δ = |1 2 3; 0 1 1; 0 1 2|. Expand along C₁: Δ = 1 × (1·2 − 1·1) = **1**.

**Example 19.** Show that |1 a b+c; 1 b c+a; 1 c a+b| = 0.

Solution: C₃ → C₃ + C₂. The new third column is a+b+c in every row:

Δ = |1 a a+b+c; 1 b a+b+c; 1 c a+b+c| = (a+b+c) |1 a 1; 1 b 1; 1 c 1| (common factor from C₃).

Now C₁ and C₃ are identical, so Δ = 0. ∎

**Example 20.** Prove that |1 1 1; a b c; a² b² c²| = (a − b)(b − c)(c − a).

Solution: C₂ → C₂ − C₁, C₃ → C₃ − C₁:

Δ = |1 0 0; a b−a c−a; a² b²−a² c²−a²|.

Take (b − a) from C₂ and (c − a) from C₃ (since b² − a² = (b − a)(b + a)):

Δ = (b − a)(c − a) |1 0 0; a 1 1; a² b+a c+a|.

Expand along R₁: Δ = (b − a)(c − a)[(c + a) − (b + a)] = (b − a)(c − a)(c − b).

Since (b − a)(c − b) = (a − b)(b − c), Δ = (a − b)(b − c)(c − a). ∎

## 3.5 Inverse of a matrix

### 3.5.1 Definition

Let A be a square matrix of order n. If there is a square matrix B of the same order such that

**AB = BA = I** (I is the identity matrix of order n),

then B is called the **inverse** of A, written **A⁻¹**, and A is said to be **invertible**. A and B are inverses of each other.

Only square matrices can have inverses, and even then only non-singular ones (proved below). Note that A⁻¹ does **not** mean 1/A; division by a matrix is not defined.

### 3.5.2 Uniqueness of the inverse

**Theorem.** A square matrix has at most one inverse.

Proof: Suppose B and C are both inverses of A, so AB = BA = I and AC = CA = I. Then

B = BI = B(AC) = (BA)C = IC = C.

So B = C; the inverse, when it exists, is unique. ∎

### 3.5.3 Adjoint of a matrix

The **adjoint** of a square matrix A, written **adj A**, is the **transpose of the matrix of cofactors** of A.

If A = [a₁₁ a₁₂ a₁₃; a₂₁ a₂₂ a₂₃; a₃₁ a₃₂ a₃₃], then

adj A = [A₁₁ A₂₁ A₃₁; A₁₂ A₂₂ A₃₂; A₁₃ A₂₃ A₃₃]

(the cofactors of row 1 go down column 1, and so on).

**Shortcut for 2×2:** if A = [a b; c d], then adj A = [d −b; −c a]: **swap the diagonal elements and change the signs of the off-diagonal elements.**

### 3.5.4 The fundamental theorem: A(adj A) = (adj A)A = |A| I

Look at the (1, 1) entry of A(adj A): it is row 1 of A times column 1 of adj A, that is a₁₁A₁₁ + a₁₂A₁₂ + a₁₃A₁₃ = |A| (elements times their own cofactors).

The (1, 2) entry is row 1 of A times column 2 of adj A, that is a₁₁A₂₁ + a₁₂A₂₂ + a₁₃A₂₃ = 0 (alien cofactors).

So every diagonal entry is |A| and every off-diagonal entry is 0:

**A(adj A) = (adj A)A = |A| I = [|A| 0 0; 0 |A| 0; 0 0 |A|].**

### 3.5.5 Formula for the inverse, and when it exists

**Theorem.** A square matrix A is invertible **if and only if** A is non-singular (|A| ≠ 0), and then

**A⁻¹ = (1/|A|) adj A.**

Proof:

- If |A| ≠ 0, divide the result of 3.5.4 by |A|: A·(adj A/|A|) = (adj A/|A|)·A = I. So adj A/|A| is the inverse.
- Conversely, if A⁻¹ exists, then AA⁻¹ = I, so |A||A⁻¹| = |I| = 1. Hence |A| ≠ 0. ∎

Two useful consequences:

- **|A⁻¹| = 1/|A|** (from |A||A⁻¹| = 1).
- **|adj A| = |A|ⁿ⁻¹** for an n×n matrix (take determinants in A(adj A) = |A|I: |A||adj A| = |A|ⁿ). For 3×3, |adj A| = |A|².

### 3.5.6 Properties of the inverse

For invertible matrices A and B of the same order:

1. **(AB)⁻¹ = B⁻¹A⁻¹** (reversal law; note the order reverses).
   Proof: (AB)(B⁻¹A⁻¹) = A(BB⁻¹)A⁻¹ = AIA⁻¹ = AA⁻¹ = I, and similarly (B⁻¹A⁻¹)(AB) = B⁻¹(A⁻¹A)B = B⁻¹B = I. By uniqueness, (AB)⁻¹ = B⁻¹A⁻¹.
2. **(A⁻¹)⁻¹ = A.**
   Proof: AA⁻¹ = A⁻¹A = I says that A is the matrix which, multiplied with A⁻¹ on either side, gives I. So A is the inverse of A⁻¹.
3. **(A′)⁻¹ = (A⁻¹)′** (inverse of the transpose is the transpose of the inverse).
   Proof: Take the transpose of AA⁻¹ = I using (XY)′ = Y′X′: (A⁻¹)′A′ = I′ = I. Similarly, from A⁻¹A = I, A′(A⁻¹)′ = I. So (A⁻¹)′ is the inverse of A′.

### 3.5.7 Steps to find the inverse

1. Find |A|. If |A| = 0, stop: A⁻¹ does not exist.
2. Find all cofactors Aᵢⱼ.
3. Write adj A (transpose of the cofactor matrix).
4. A⁻¹ = (1/|A|) adj A.
5. (Check) Verify AA⁻¹ = I, at least for one row.

**Example 21.** Find the inverse of A = [3 2; 7 5] and verify.

Solution: |A| = 15 − 14 = 1 ≠ 0. adj A = [5 −2; −7 3]. So A⁻¹ = [5 −2; −7 3].

Check: AA⁻¹ = [15 − 14, −6 + 6; 35 − 35, −14 + 15] = [1 0; 0 1] = I. ✔

**Example 22.** Find the inverse of A = [2 −3; 4 1].

Solution: |A| = 2 + 12 = 14. adj A = [1 3; −4 2].

A⁻¹ = (1/14)[1 3; −4 2].

Check A·adj A: row 1 of A is (2, −3); with column 1 of adj A (1, −4): 2 + 12 = 14; with column 2 (3, 2): 6 − 6 = 0. Row 2 (4, 1): with (1, −4): 4 − 4 = 0; with (3, 2): 12 + 2 = 14. So A·adj A = 14I, and A⁻¹ is correct. ✔

**Example 23.** For what value of k does [k 6; 2 3] have no inverse?

Solution: No inverse when singular: 3k − 12 = 0, so **k = 4**.

**Example 24.** Find the inverse of A = [1 2 3; 0 1 4; 5 6 0].

Solution:

Step 1: |A| = 1(0 − 24) − 2(0 − 20) + 3(0 − 5) = −24 + 40 − 15 = 1 ≠ 0. So A⁻¹ exists.

Step 2: Cofactors:

A₁₁ = +|1 4; 6 0| = −24; A₁₂ = −|0 4; 5 0| = 20; A₁₃ = +|0 1; 5 6| = −5;

A₂₁ = −|2 3; 6 0| = 18; A₂₂ = +|1 3; 5 0| = −15; A₂₃ = −|1 2; 5 6| = 4;

A₃₁ = +|2 3; 1 4| = 5; A₃₂ = −|1 3; 0 4| = −4; A₃₃ = +|1 2; 0 1| = 1.

Step 3: adj A = [−24 18 5; 20 −15 −4; −5 4 1].

Step 4: A⁻¹ = (1/1) adj A = **[−24 18 5; 20 −15 −4; −5 4 1]**.

Check row 1 of A, (1, 2, 3), with the columns of A⁻¹: −24 + 40 − 15 = 1; 18 − 30 + 12 = 0; 5 − 8 + 3 = 0. ✔ (Rows 2 and 3 check the same way.)

**Example 25.** For A = [2 −1 1; −1 2 −1; 1 −1 2], verify A(adj A) = |A| I and find A⁻¹.

Solution: |A| = 2(4 − 1) − (−1)(−2 + 1) + 1(1 − 2) = 6 − 1 − 1 = 4.

Cofactors: A₁₁ = 3, A₁₂ = −(−2 + 1) = 1, A₁₃ = 1 − 2 = −1; A₂₁ = −(−2 + 1) = 1, A₂₂ = 4 − 1 = 3, A₂₃ = −(−2 + 1) = 1; A₃₁ = 1 − 2 = −1, A₃₂ = −(−2 + 1) = 1, A₃₃ = 4 − 1 = 3.

adj A = [3 1 −1; 1 3 1; −1 1 3].

A(adj A): row 1 (2, −1, 1) gives 6 − 1 − 1 = 4, 2 − 3 + 1 = 0, −2 − 1 + 3 = 0; row 2 (−1, 2, −1) gives −3 + 2 + 1 = 0, −1 + 6 − 1 = 4, 1 + 2 − 3 = 0; row 3 (1, −1, 2) gives 3 − 1 − 2 = 0, 1 − 3 + 2 = 0, −1 − 1 + 6 = 4.

So A(adj A) = [4 0 0; 0 4 0; 0 0 4] = 4I = |A|I. ✔ (adj A)A gives the same.

A⁻¹ = (1/4)[3 1 −1; 1 3 1; −1 1 3].

**Example 26.** Verify (AB)⁻¹ = B⁻¹A⁻¹ for A = [2 1; 5 3] and B = [4 5; 3 4].

Solution: AB = [8 + 3, 10 + 4; 20 + 9, 25 + 12] = [11 14; 29 37]. |AB| = 407 − 406 = 1, so (AB)⁻¹ = [37 −14; −29 11].

|A| = 6 − 5 = 1, A⁻¹ = [3 −1; −5 2]. |B| = 16 − 15 = 1, B⁻¹ = [4 −5; −3 4].

B⁻¹A⁻¹ = [4·3 + (−5)(−5), 4(−1) + (−5)(2); (−3)(3) + 4(−5), (−3)(−1) + 4(2)] = [37 −14; −29 11]. ✔

**Example 27.** Show that A = [3 1; −1 2] satisfies A² − 5A + 7I = O. Hence find A⁻¹.

Solution: A² = [9 − 1, 3 + 2; −3 − 2, −1 + 4] = [8 5; −5 3]; 5A = [15 5; −5 10].

A² − 5A + 7I = [8 − 15 + 7, 5 − 5; −5 + 5, 3 − 10 + 7] = [0 0; 0 0] = O. ✔

|A| = 6 + 1 = 7 ≠ 0, so A⁻¹ exists. Multiply A² − 5A + 7I = O by A⁻¹: A − 5I + 7A⁻¹ = O, so

A⁻¹ = (1/7)(5I − A) = (1/7)[2 −1; 1 3].

**Example 28.** A is a 3×3 matrix with |A| = 5. Find |adj A| and |A⁻¹|.

Solution: |adj A| = |A|³⁻¹ = 5² = **25**; |A⁻¹| = **1/5**.

## 3.6 Solving simultaneous linear equations: the matrix method

### 3.6.1 Writing a system in matrix form

The system

a₁x + b₁y + c₁z = d₁

a₂x + b₂y + c₂z = d₂

a₃x + b₃y + c₃z = d₃

is written as **AX = B**, where

- A = [a₁ b₁ c₁; a₂ b₂ c₂; a₃ b₃ c₃] is the **coefficient matrix**,
- X = [x; y; z] is the column of **unknowns**,
- B = [d₁; d₂; d₃] is the column of **constants**.

The system is **non-homogeneous** when B ≠ O (at least one constant is non-zero); the syllabus deals only with such systems.

A system is **consistent** if it has at least one solution and **inconsistent** if it has none.

### 3.6.2 The matrix (inverse) method

If |A| ≠ 0, then A⁻¹ exists. Pre-multiply AX = B by A⁻¹:

A⁻¹(AX) = A⁻¹B ⇒ (A⁻¹A)X = A⁻¹B ⇒ IX = A⁻¹B ⇒ **X = A⁻¹B**.

Because A⁻¹ is unique, the solution is **unique**. Note: B is multiplied on the **right** of A⁻¹ (BA⁻¹ is not even defined, as B is a column).

### 3.6.3 Consistency test

(det A is the same as |A|.)

| Case | Conclusion |
|---|---|
| det A ≠ 0 | consistent, **unique** solution X = A⁻¹B |
| det A = 0 and (adj A)B ≠ O | **inconsistent** (no solution) |
| det A = 0 and (adj A)B = O | consistent with **infinitely many** solutions, or inconsistent; decide by solving (in textbook problems this case usually gives infinitely many) |

![Flowchart: decide whether a system AX = B has a unique solution, no solution or infinitely many, using |A| and (adj A)B](diagrams/c12-applied-mathematics/ch03-consistency-flowchart.svg)

Why (adj A)B? If AX = B has a solution, then (adj A)AX = (adj A)B, that is |A|X = (adj A)B. When |A| = 0 the left side is O, so a solution can exist only if (adj A)B = O.

For two equations in two unknowns the cases have a clear picture: two lines that cross (unique), are parallel (none) or coincide (infinitely many).

![Three graphs: lines x + y = 3 and x − y = 1 cross at (2, 1); lines x + 2y = 3 and 2x + 4y = 7 are parallel; lines x + 2y = 3 and 2x + 4y = 6 coincide](diagrams/c12-applied-mathematics/ch03-two-equations-three-cases.svg)

**Example 29.** Solve 3x − 2y = 4, 5x + 3y = 13 by the matrix method.

Solution: A = [3 −2; 5 3], X = [x; y], B = [4; 13].

|A| = 9 + 10 = 19 ≠ 0, so there is a unique solution. adj A = [3 2; −5 3].

X = A⁻¹B = (1/19)[3 2; −5 3][4; 13] = (1/19)[12 + 26; −20 + 39] = (1/19)[38; 19] = [2; 1].

**x = 2, y = 1.** Check: 6 − 2 = 4 ✔, 10 + 3 = 13 ✔.

**Example 30.** Solve x + 2y + 3z = 5, y + 4z = 7, 5x + 6y = −1.

Solution: A = [1 2 3; 0 1 4; 5 6 0] (write 0 for missing terms), B = [5; 7; −1]. From Example 24, |A| = 1 and A⁻¹ = [−24 18 5; 20 −15 −4; −5 4 1].

X = A⁻¹B = [−24(5) + 18(7) + 5(−1); 20(5) − 15(7) − 4(−1); −5(5) + 4(7) + 1(−1)] = [−120 + 126 − 5; 100 − 105 + 4; −25 + 28 − 1] = [1; −1; 2].

**x = 1, y = −1, z = 2.** Check in equation 3: 5 − 6 = −1 ✔.

**Example 31.** Solve 2x − y + z = 3, −x + 2y − z = 0, x − y + 2z = 5.

Solution: A is the matrix of Example 25: |A| = 4, adj A = [3 1 −1; 1 3 1; −1 1 3]. B = [3; 0; 5].

X = (1/4)[9 + 0 − 5; 3 + 0 + 5; −3 + 0 + 15] = (1/4)[4; 8; 12] = [1; 2; 3].

**x = 1, y = 2, z = 3.**

**Example 32.** Show that x + 2y = 3, 2x + 4y = 7 is inconsistent.

Solution: A = [1 2; 2 4], |A| = 4 − 4 = 0. adj A = [4 −2; −2 1], B = [3; 7].

(adj A)B = [12 − 14; −6 + 7] = [−2; 1] ≠ O. Hence the system is **inconsistent** (no solution). (Doubling the first equation gives 2x + 4y = 6, which contradicts 2x + 4y = 7.)

**Example 33.** Show that x + 2y = 3, 2x + 4y = 6 has infinitely many solutions and find them.

Solution: |A| = 0 as before; (adj A)B = [4(3) − 2(6); −2(3) + 1(6)] = [0; 0] = O. The second equation is just twice the first, so the system is consistent with **infinitely many** solutions: y = k, x = 3 − 2k, for any real k.

**Example 34.** Examine the consistency of x + y + z = 1, x + 2y + 3z = 2, 2x + 3y + 4z = 4.

Solution: A = [1 1 1; 1 2 3; 2 3 4]. |A| = 1(8 − 9) − 1(4 − 6) + 1(3 − 4) = −1 + 2 − 1 = 0.

Cofactors: A₁₁ = −1, A₁₂ = 2, A₁₃ = −1; A₂₁ = −1, A₂₂ = 2, A₂₃ = −1; A₃₁ = 1, A₃₂ = −2, A₃₃ = 1.

adj A = [−1 −1 1; 2 2 −2; −1 −1 1].

(adj A)B = [−1 − 2 + 4; 2 + 4 − 8; −1 − 2 + 4] = [1; −2; 1] ≠ O. **Inconsistent.**

(Indeed, adding the first two equations gives 2x + 3y + 4z = 3, which contradicts the third.)

**Example 35.** With the same left sides but third equation 2x + 3y + 4z = 3, solve the system.

Solution: (adj A)B = [−1 − 2 + 3; 2 + 4 − 6; −1 − 2 + 3] = [0; 0; 0] = O. The third equation is the sum of the first two, so only two independent equations remain.

Let z = k. Subtracting equation 1 from equation 2: y + 2z = 1, so y = 1 − 2k. Then x = 1 − y − z = 1 − (1 − 2k) − k = k.

Solution: **x = k, y = 1 − 2k, z = k** (infinitely many). Check in equation 3: 2k + 3 − 6k + 4k = 3 ✔.

## 3.7 Cramer's rule

### 3.7.1 Two variables

For a₁x + b₁y = c₁ and a₂x + b₂y = c₂, define

- D = |a₁ b₁; a₂ b₂| (coefficients),
- D₁ = |c₁ b₁; c₂ b₂| (replace the x-column by the constants),
- D₂ = |a₁ c₁; a₂ c₂| (replace the y-column by the constants).

If D ≠ 0: **x = D₁/D, y = D₂/D.**

Why: multiply the first equation by b₂ and the second by b₁ and subtract: (a₁b₂ − a₂b₁)x = c₁b₂ − c₂b₁, that is D·x = D₁. Similarly D·y = D₂.

### 3.7.2 Three variables

For a₁x + b₁y + c₁z = d₁, a₂x + b₂y + c₂z = d₂, a₃x + b₃y + c₃z = d₃:

- D = |a₁ b₁ c₁; a₂ b₂ c₂; a₃ b₃ c₃|
- D₁ = |d₁ b₁ c₁; d₂ b₂ c₂; d₃ b₃ c₃| (column of x replaced by constants)
- D₂ = |a₁ d₁ c₁; a₂ d₂ c₂; a₃ d₃ c₃| (column of y replaced)
- D₃ = |a₁ b₁ d₁; a₂ b₂ d₂; a₃ b₃ d₃| (column of z replaced)

If D ≠ 0: **x = D₁/D, y = D₂/D, z = D₃/D.**

Why: xD = |a₁x b₁ c₁; a₂x b₂ c₂; a₃x b₃ c₃| (factor x into C₁). Apply C₁ → C₁ + yC₂ + zC₃ (no change in value): the first column becomes a₁x + b₁y + c₁z = d₁, and so on. So xD = D₁. Similarly yD = D₂ and zD = D₃.

### 3.7.3 Cases

| Condition | Conclusion |
|---|---|
| D ≠ 0 | unique solution x = D₁/D, y = D₂/D, z = D₃/D |
| D = 0 and at least one of D₁, D₂, D₃ ≠ 0 | inconsistent, no solution |
| D = 0 and D₁ = D₂ = D₃ = 0 | infinitely many solutions or no solution; check further (for two equations in two unknowns, with the coefficients of an equation not both zero, this means the lines coincide: infinitely many) |

Reason for the middle row: D·x = D₁. If D = 0 but D₁ ≠ 0, this says 0 = D₁, which is impossible.

**Example 36.** Solve 2x + 3y = 8, 4x − y = 2 by Cramer's rule.

Solution: D = |2 3; 4 −1| = −2 − 12 = −14 ≠ 0.

D₁ = |8 3; 2 −1| = −8 − 6 = −14; D₂ = |2 8; 4 2| = 4 − 32 = −28.

x = −14/−14 = **1**, y = −28/−14 = **2**.

**Example 37.** Solve x + y + z = 6, x − y + z = 2, 2x + y − z = 1 by Cramer's rule.

Solution:

D = |1 1 1; 1 −1 1; 2 1 −1| = 1(1 − 1) − 1(−1 − 2) + 1(1 + 2) = 0 + 3 + 3 = 6.

D₁ = |6 1 1; 2 −1 1; 1 1 −1| = 6(1 − 1) − 1(−2 − 1) + 1(2 + 1) = 0 + 3 + 3 = 6.

D₂ = |1 6 1; 1 2 1; 2 1 −1| = 1(−2 − 1) − 6(−1 − 2) + 1(1 − 4) = −3 + 18 − 3 = 12.

D₃ = |1 1 6; 1 −1 2; 2 1 1| = 1(−1 − 2) − 1(1 − 4) + 6(1 + 2) = −3 + 3 + 18 = 18.

x = 6/6 = **1**, y = 12/6 = **2**, z = 18/6 = **3**.

**Example 38.** Solve x + 2y − z = −1, 3x − y + 2z = 7, 2x + y + z = 4.

Solution:

D = 1(−1 − 2) − 2(3 − 4) + (−1)(3 + 2) = −3 + 2 − 5 = −6.

D₁ = |−1 2 −1; 7 −1 2; 4 1 1| = −1(−1 − 2) − 2(7 − 8) − 1(7 + 4) = 3 + 2 − 11 = −6.

D₂ = |1 −1 −1; 3 7 2; 2 4 1| = 1(7 − 8) + 1(3 − 4) − 1(12 − 14) = −1 − 1 + 2 = 0.

D₃ = |1 2 −1; 3 −1 7; 2 1 4| = 1(−4 − 7) − 2(12 − 14) − 1(3 + 2) = −11 + 4 − 5 = −12.

x = −6/−6 = **1**, y = 0/−6 = **0**, z = −12/−6 = **2**. (A zero numerator simply gives a zero value; only D = 0 is a problem.)

**Example 39.** Use Cramer's rule to examine x + y = 2, 2x + 2y = 5.

Solution: D = 2 − 2 = 0. D₁ = |2 1; 5 2| = 4 − 5 = −1 ≠ 0. Hence the system is **inconsistent** (the lines are parallel).

**Matrix method or Cramer's rule?** Both need |A| ≠ 0 for a unique solution. Cramer's rule needs four 3×3 determinants; the matrix method needs one determinant and nine cofactors but then gives A⁻¹, which can be reused for a new set of constants B (useful when, say, the same prices are tested against several sets of bills). Use whichever the question asks for.

## 3.8 Real-life problems

### 3.8.1 How to formulate

1. Read the problem and **name the unknowns** with units (for example, x = amount in ₹ invested at 6%).
2. Turn each condition into a **linear equation**. Clear decimals and percentages by multiplying through.
3. Write AX = B and check |A| ≠ 0.
4. Solve by the method asked (matrix method or Cramer's rule).
5. **Interpret** the answer in words, and check it against the original conditions.

**Example 40 (investment, two variables).** A trust invests ₹50,000 in two bonds paying 6% and 8% simple interest per year. The total annual interest is ₹3,600. Using Cramer's rule, find the amount in each bond.

Solution: Let x = amount at 6%, y = amount at 8% (in ₹).

x + y = 50000; 0.06x + 0.08y = 3600, that is 6x + 8y = 360000.

D = |1 1; 6 8| = 8 − 6 = 2.

D₁ = |50000 1; 360000 8| = 400000 − 360000 = 40000; D₂ = |1 50000; 6 360000| = 360000 − 300000 = 60000.

x = 40000/2 = 20000, y = 60000/2 = 30000.

**₹20,000 at 6% and ₹30,000 at 8%.** Check: 1200 + 2400 = 3600 ✔.

**Example 41 (investment, three variables).** Mr Rao invests ₹1,00,000 in three schemes giving 5%, 6% and 8% per year. His total annual income is ₹6,600, and the amount in the 8% scheme equals the sum of the other two. Find each amount by the matrix method.

Solution: Let x, y, z be the amounts at 5%, 6%, 8%.

x + y + z = 100000

5x + 6y + 8z = 660000 (from 0.05x + 0.06y + 0.08z = 6600, × 100)

−x − y + z = 0 (from z = x + y)

A = [1 1 1; 5 6 8; −1 −1 1], B = [100000; 660000; 0].

|A| = 1(6 + 8) − 1(5 + 8) + 1(−5 + 6) = 14 − 13 + 1 = 2 ≠ 0.

Cofactors: A₁₁ = 14, A₁₂ = −13, A₁₃ = 1; A₂₁ = −2, A₂₂ = 2, A₂₃ = 0; A₃₁ = 2, A₃₂ = −3, A₃₃ = 1.

adj A = [14 −2 2; −13 2 −3; 1 0 1].

X = (1/2)[14(100000) − 2(660000) + 0; −13(100000) + 2(660000) − 0; 100000 + 0 + 0] = (1/2)[80000; 20000; 100000] = [40000; 10000; 50000].

**₹40,000 at 5%, ₹10,000 at 6%, ₹50,000 at 8%.** Check: 2000 + 600 + 4000 = 6600 ✔, and 50000 = 40000 + 10000 ✔.

**Example 42 (prices).** Three customers buy onions, wheat and rice from a shop (all quantities in kg):

| Customer | Onions | Wheat | Rice | Bill (₹) |
|---|---|---|---|---|
| P | 2 | 4 | 1 | 260 |
| Q | 3 | 1 | 2 | 270 |
| R | 1 | 2 | 3 | 280 |

Find the price per kg of each item by Cramer's rule.

Solution: Let x, y, z be the prices (₹/kg) of onions, wheat, rice.

2x + 4y + z = 260, 3x + y + 2z = 270, x + 2y + 3z = 280.

D = |2 4 1; 3 1 2; 1 2 3| = 2(3 − 4) − 4(9 − 2) + 1(6 − 1) = −2 − 28 + 5 = −25.

D₁ = |260 4 1; 270 1 2; 280 2 3| = 260(3 − 4) − 4(810 − 560) + 1(540 − 280) = −260 − 1000 + 260 = −1000.

D₂ = |2 260 1; 3 270 2; 1 280 3| = 2(810 − 560) − 260(9 − 2) + 1(840 − 270) = 500 − 1820 + 570 = −750.

D₃ = |2 4 260; 3 1 270; 1 2 280| = 2(280 − 540) − 4(840 − 270) + 260(6 − 1) = −520 − 2280 + 1300 = −1500.

x = −1000/−25 = 40, y = −750/−25 = 30, z = −1500/−25 = 60.

**Onions ₹40/kg, wheat ₹30/kg, rice ₹60/kg.** Check P: 80 + 120 + 60 = 260 ✔.

**Example 43 (awards).** A school gives cash awards for Discipline (₹x), Sincerity (₹y) and Helpfulness (₹z). One award of each type costs ₹1,200 in all. Three Discipline, two Sincerity and one Helpfulness awards cost ₹2,600. One Discipline award plus two Helpfulness awards cost ₹1,100. Find each award by the matrix method.

Solution: x + y + z = 1200, 3x + 2y + z = 2600, x + 2z = 1100.

A = [1 1 1; 3 2 1; 1 0 2], B = [1200; 2600; 1100].

|A| = 1(4 − 0) − 1(6 − 1) + 1(0 − 2) = 4 − 5 − 2 = −3 ≠ 0.

Cofactors: A₁₁ = 4, A₁₂ = −5, A₁₃ = −2; A₂₁ = −2, A₂₂ = 1, A₂₃ = 1; A₃₁ = −1, A₃₂ = 2, A₃₃ = −1.

adj A = [4 −2 −1; −5 1 2; −2 1 −1].

(adj A)B = [4800 − 5200 − 1100; −6000 + 2600 + 2200; −2400 + 2600 − 1100] = [−1500; −1200; −900].

X = (1/−3)(adj A)B = [500; 400; 300].

**Discipline ₹500, Sincerity ₹400, Helpfulness ₹300.** Such awards recognise values beyond marks, and the matrix method lets the school plan the budget for any combination.

**Example 44 (sales and selling prices).** A firm sells products P, Q, R in three markets. Annual sales (units) and revenue are:

| Market | P | Q | R | Revenue (₹) |
|---|---|---|---|---|
| I | 1,000 | 2,000 | 3,000 | 85,000 |
| II | 2,000 | 3,000 | 1,000 | 1,05,000 |
| III | 3,000 | 1,000 | 2,000 | 1,10,000 |

Find the selling price per unit of each product using Cramer's rule.

Solution: Let the prices be ₹x, ₹y, ₹z. Dividing each equation by 1000:

x + 2y + 3z = 85, 2x + 3y + z = 105, 3x + y + 2z = 110.

D = 1(6 − 1) − 2(4 − 3) + 3(2 − 9) = 5 − 2 − 21 = −18.

D₁ = |85 2 3; 105 3 1; 110 1 2| = 85(6 − 1) − 2(210 − 110) + 3(105 − 330) = 425 − 200 − 675 = −450.

D₂ = |1 85 3; 2 105 1; 3 110 2| = 1(210 − 110) − 85(4 − 3) + 3(220 − 315) = 100 − 85 − 285 = −270.

D₃ = |1 2 85; 2 3 105; 3 1 110| = 1(330 − 105) − 2(220 − 315) + 85(2 − 9) = 225 + 190 − 595 = −180.

x = 25, y = 15, z = 10. **P ₹25, Q ₹15, R ₹10 per unit.** Check market I: 25000 + 30000 + 30000 = 85000 ✔.

## Summary

- A **determinant** is a number attached to a square matrix. Order 1: |a| = a. Order 2: ad − bc. Order 3: expand along any row or column using the sign chart (+ − +; − + −; + − +).
- **Minor** Mᵢⱼ: determinant left after deleting row i and column j. **Cofactor** Aᵢⱼ = (−1)ⁱ⁺ʲMᵢⱼ.
- Elements of a row times **their own** cofactors give |A|; times cofactors of **another** row give 0.
- **Singular**: |A| = 0; **non-singular**: |A| ≠ 0.
- **|A′| = |A|, |kA| = kⁿ|A|, |AB| = |A||B|.** Interchanging rows changes the sign; identical or proportional rows give 0; a common factor of a row can be taken out; Rᵢ → Rᵢ + kRⱼ leaves the value unchanged; a triangular determinant is the product of its diagonal.
- **Inverse**: AB = BA = I. It is unique, and exists **if and only if |A| ≠ 0**.
- **adj A** = transpose of the cofactor matrix; **A(adj A) = (adj A)A = |A|I**; **A⁻¹ = adj A/|A|**. For 2×2, adj [a b; c d] = [d −b; −c a].
- **(AB)⁻¹ = B⁻¹A⁻¹, (A⁻¹)⁻¹ = A, (A′)⁻¹ = (A⁻¹)′, |A⁻¹| = 1/|A|, |adj A| = |A|ⁿ⁻¹.**
- System AX = B: if |A| ≠ 0, the unique solution is **X = A⁻¹B**. If |A| = 0: (adj A)B ≠ O means no solution; (adj A)B = O means infinitely many or none.
- **Cramer's rule**: x = D₁/D, y = D₂/D, z = D₃/D when D ≠ 0. If D = 0 and some Dᵢ ≠ 0, there is no solution.
- Word problems: define unknowns, form equations, solve, interpret and check.

## Key formulas

(In this table det A means the same as |A|.)

| Item | Formula / result |
|---|---|
| Order 2 determinant | det[a b; c d] = ad − bc |
| Order 3 (along R₁) | a₁₁(a₂₂a₃₃ − a₂₃a₃₂) − a₁₂(a₂₁a₃₃ − a₂₃a₃₁) + a₁₃(a₂₁a₃₂ − a₂₂a₃₁) |
| Cofactor | Aᵢⱼ = (−1)ⁱ⁺ʲ Mᵢⱼ |
| Expansion | det A = Σ (elements of a row × own cofactors) |
| Alien cofactors | Σ (elements of a row × cofactors of another row) = 0 |
| Transpose | det A′ = det A |
| Scalar multiple | det(kA) = kⁿ det A (A of order n) |
| Product | det(AB) = det A × det B; det(Aⁿ) = (det A)ⁿ |
| Singular / non-singular | det A = 0 / det A ≠ 0 |
| Adjoint | adj A = (matrix of cofactors)′; for 2×2: [d −b; −c a] |
| Fundamental result | A(adj A) = (adj A)A = (det A) I |
| Inverse | A⁻¹ = (1/det A) adj A, exists iff det A ≠ 0 |
| Inverse properties | (AB)⁻¹ = B⁻¹A⁻¹; (A⁻¹)⁻¹ = A; (A′)⁻¹ = (A⁻¹)′ |
| Determinants of inverse, adjoint | det(A⁻¹) = 1/det A; det(adj A) = (det A)ⁿ⁻¹ |
| Matrix method | AX = B ⇒ X = A⁻¹B (det A ≠ 0) |
| Consistency (det A = 0) | (adj A)B ≠ O: no solution; (adj A)B = O: infinitely many or none |
| Cramer's rule | x = D₁/D, y = D₂/D, z = D₃/D (D ≠ 0) |

## Common mistakes

- Writing |kA| = k|A|. For a 3×3 matrix, |2A| = 8|A|, not 2|A|.
- Forgetting the sign chart: the middle term of a row-1 expansion is **subtracted**, and cofactors in positions with i + j odd get a minus sign.
- Forgetting to **transpose** the cofactor matrix when writing adj A.
- For 2×2 adjoint, changing the signs of the diagonal elements instead of the off-diagonal ones.
- Writing X = BA⁻¹ instead of X = A⁻¹B. B must be on the right.
- Writing (AB)⁻¹ = A⁻¹B⁻¹; the order reverses.
- Concluding "no solution" as soon as |A| = 0. You must also compute (adj A)B (or D₁, D₂, D₃).
- Missing terms: in y + 4z = 7, the coefficient of x is 0, and it must be entered as 0 in A.
- Mixing units in word problems (for example, percentages not cleared, or thousands in one equation and units in another).
- Reading |A| as the absolute value. A determinant can be negative.

## Exercise solutions

**Exercise 1.** Evaluate (i) |−7 4; 3 −2| (ii) |x²−x+1 x−1; x+1 x+1|.

Solution: (i) (−7)(−2) − 4 × 3 = 14 − 12 = **2**.

(ii) (x² − x + 1)(x + 1) − (x − 1)(x + 1) = (x³ + 1) − (x² − 1) = **x³ − x² + 2**.

**Exercise 2.** Find x if |3 x; x 1| = |3 2; 4 1|.

Solution: 3 − x² = 3 − 8 = −5, so x² = 8 and **x = ±2√2**.

**Exercise 3.** Evaluate Δ = |3 −1 −2; 0 0 −1; 3 −5 0| by choosing a suitable row.

Solution: R₂ has two zeros. Only a₂₃ = −1 contributes; position (2, 3) has sign −.

Δ = (−1) × (−1) × |3 −1; 3 −5| = 1 × (−15 + 3) = **−12**.

**Exercise 4.** For A = [1 0 4; 3 5 −1; 0 1 2], write all minors and cofactors. Find |A| using R₂ and check using C₃.

Solution:

Minors: M₁₁ = 11, M₁₂ = 6, M₁₃ = 3; M₂₁ = −4, M₂₂ = 2, M₂₃ = 1; M₃₁ = −20, M₃₂ = −13, M₃₃ = 5.

(For example, M₁₁ = |5 −1; 1 2| = 10 + 1 = 11; M₃₂ = |1 4; 3 −1| = −1 − 12 = −13.)

Cofactors: A₁₁ = 11, A₁₂ = −6, A₁₃ = 3; A₂₁ = 4, A₂₂ = 2, A₂₃ = −1; A₃₁ = −20, A₃₂ = 13, A₃₃ = 5.

Along R₂: 3(4) + 5(2) + (−1)(−1) = 12 + 10 + 1 = **23**.

Along C₃: 4(3) + (−1)(−1) + 2(5) = 12 + 1 + 10 = **23**. ✔

**Exercise 5.** A is a square matrix of order 3 with |A| = −2. Find |3A|, |A′|, |AA′|, |adj A| and |A⁻¹|.

Solution: |3A| = 27 × (−2) = **−54**; |A′| = **−2**; |AA′| = |A||A′| = **4**; |adj A| = |A|² = **4**; |A⁻¹| = **−1/2**.

**Exercise 6.** Without expanding, show |1 bc a(b+c); 1 ca b(c+a); 1 ab c(a+b)| = 0.

Solution: C₃ → C₃ + C₂. Row 1 becomes ab + ac + bc; row 2, bc + ab + ca; row 3, ca + cb + ab. Every entry of C₃ is now (ab + bc + ca), so

Δ = (ab + bc + ca)|1 bc 1; 1 ca 1; 1 ab 1|. C₁ and C₃ are identical, so **Δ = 0**.

**Exercise 7.** Show |a−b b−c c−a; b−c c−a a−b; c−a a−b b−c| = 0.

Solution: R₁ → R₁ + R₂ + R₃. Each entry of the new R₁ is (a − b) + (b − c) + (c − a) = 0. A determinant with a zero row is 0. ∎

**Exercise 8.** Verify |AB| = |A||B| for A = [2 −1; 3 4], B = [1 2; 0 3].

Solution: |A| = 8 + 3 = 11, |B| = 3 − 0 = 3, |A||B| = 33.

AB = [2 − 0, 4 − 3; 3 + 0, 6 + 12] = [2 1; 3 18]; |AB| = 36 − 3 = 33. ✔

**Exercise 9.** Find p if A = [1 p 2; 2 1 −1; 3 2 1] is singular.

Solution: |A| = 1(1 + 2) − p(2 + 3) + 2(4 − 3) = 3 − 5p + 2 = 5 − 5p. Singular ⇒ 5 − 5p = 0 ⇒ **p = 1**.

**Exercise 10.** Find adj A and A⁻¹ for A = [−1 5; −3 2], and verify A(adj A) = |A|I.

Solution: |A| = −2 + 15 = 13. adj A = [2 −5; 3 −1], A⁻¹ = (1/13)[2 −5; 3 −1].

A(adj A) = [−2 + 15, 5 − 5; −6 + 6, 15 − 2] = [13 0; 0 13] = 13I. ✔

**Exercise 11.** Find the inverse of A = [3 0 −1; 2 3 0; 0 4 1].

Solution: |A| = 3(3 − 0) − 0 + (−1)(8 − 0) = 9 − 8 = 1.

Cofactors: A₁₁ = 3, A₁₂ = −2, A₁₃ = 8; A₂₁ = −|0 −1; 4 1| = −4, A₂₂ = |3 −1; 0 1| = 3, A₂₃ = −|3 0; 0 4| = −12; A₃₁ = |0 −1; 3 0| = 3, A₃₂ = −|3 −1; 2 0| = −2, A₃₃ = |3 0; 2 3| = 9.

adj A = [3 −4 3; −2 3 −2; 8 −12 9]. **A⁻¹ = [3 −4 3; −2 3 −2; 8 −12 9].**

Check row 1 of A (3, 0, −1): 9 − 8 = 1; −12 + 12 = 0; 9 − 9 = 0. ✔

**Exercise 12.** Using Exercise 11, solve 3x − z = 3, 2x + 3y = 1, 4y + z = −1.

Solution: AX = B with B = [3; 1; −1].

X = A⁻¹B = [9 − 4 − 3; −6 + 3 + 2; 24 − 12 − 9] = [2; −1; 3]. **x = 2, y = −1, z = 3.**

**Exercise 13.** Verify A(adj A) = (adj A)A = |A|I for A = [1 −1 2; 3 0 −2; 1 0 3].

Solution: Expand along C₂ (two zeros): |A| = (−1) × (−1)¹⁺² × |3 −2; 1 3| = (−1)(−1)(11) = 11.

Cofactors: A₁₁ = 0, A₁₂ = −11, A₁₃ = 0; A₂₁ = 3, A₂₂ = 1, A₂₃ = −1; A₃₁ = 2, A₃₂ = 8, A₃₃ = 3.

adj A = [0 3 2; −11 1 8; 0 −1 3].

A(adj A): row 1 (1, −1, 2) → (0 + 11 + 0, 3 − 1 − 2, 2 − 8 + 6) = (11, 0, 0); row 2 (3, 0, −2) → (0, 9 + 2, 6 − 6) = (0, 11, 0); row 3 (1, 0, 3) → (0, 3 − 3, 2 + 9) = (0, 0, 11).

(adj A)A: row 1 (0, 3, 2) → (9 + 2, 0, −6 + 6) = (11, 0, 0); row 2 (−11, 1, 8) → (−11 + 3 + 8, 11, −22 − 2 + 24) = (0, 11, 0); row 3 (0, −1, 3) → (−3 + 3, 0, 2 + 9) = (0, 0, 11).

Both equal 11I = |A|I. ✔

**Exercise 14.** Verify (AB)⁻¹ = B⁻¹A⁻¹ for A = [2 3; 1 −4], B = [1 −2; −1 3].

Solution: AB = [2 − 3, −4 + 9; 1 + 4, −2 − 12] = [−1 5; 5 −14]. |AB| = 14 − 25 = −11.

(AB)⁻¹ = (1/−11)[−14 −5; −5 −1] = (1/11)[14 5; 5 1].

|A| = −8 − 3 = −11, A⁻¹ = (1/−11)[−4 −3; −1 2] = (1/11)[4 3; 1 −2]. |B| = 3 − 2 = 1, B⁻¹ = [3 2; 1 1].

B⁻¹A⁻¹ = (1/11)[12 + 2, 9 − 4; 4 + 1, 3 − 2] = (1/11)[14 5; 5 1]. ✔

**Exercise 15.** Verify (A′)⁻¹ = (A⁻¹)′ for A = [2 5; 1 3].

Solution: |A| = 6 − 5 = 1, A⁻¹ = [3 −5; −1 2], so (A⁻¹)′ = [3 −1; −5 2].

A′ = [2 1; 5 3], |A′| = 1, (A′)⁻¹ = [3 −1; −5 2]. Equal. ✔

**Exercise 16.** Show that A = [2 3; 1 2] satisfies A² − 4A + I = O, and hence find A⁻¹.

Solution: A² = [4 + 3, 6 + 6; 2 + 2, 3 + 4] = [7 12; 4 7]; 4A = [8 12; 4 8].

A² − 4A + I = [7 − 8 + 1, 0; 0, 7 − 8 + 1] = O. ✔

Multiplying by A⁻¹: A − 4I + A⁻¹ = O, so A⁻¹ = 4I − A = **[2 −3; −1 2]**. (Check: |A| = 1 and adj A = [2 −3; −1 2].)

**Exercise 17.** Solve 5x + 2y = 3, 3x + 2y = 5 by the matrix method.

Solution: |A| = 10 − 6 = 4; adj A = [2 −2; −3 5].

X = (1/4)[2(3) − 2(5); −3(3) + 5(5)] = (1/4)[−4; 16] = [−1; 4]. **x = −1, y = 4.**

**Exercise 18.** Find AB for A = [2 −1 1; −1 2 −1; 1 −1 2] and B = [3 1 −1; 1 3 1; −1 1 3]. Use it to solve 2x − y + z = −1, −x + 2y − z = 4, x − y + 2z = −3.

Solution: B is adj A (Example 25), so AB = |A|I = 4I = [4 0 0; 0 4 0; 0 0 4]. (Row 1: 6 − 1 − 1 = 4, 2 − 3 + 1 = 0, −2 − 1 + 3 = 0, and so on.)

Hence A(B/4) = I, so A⁻¹ = (1/4)B.

X = (1/4)B[−1; 4; −3] = (1/4)[−3 + 4 + 3; −1 + 12 − 3; 1 + 4 − 9] = (1/4)[4; 8; −4] = [1; 2; −1].

**x = 1, y = 2, z = −1.**

**Exercise 19.** Examine the consistency of x + y + z = 3, 2x − y + z = 2, 3x + 2z = 6.

Solution: A = [1 1 1; 2 −1 1; 3 0 2]. |A| = 1(−2 − 0) − 1(4 − 3) + 1(0 + 3) = −2 − 1 + 3 = 0.

Cofactors: A₁₁ = −2, A₁₂ = −1, A₁₃ = 3; A₂₁ = −2, A₂₂ = −1, A₂₃ = 3; A₃₁ = 2, A₃₂ = 1, A₃₃ = −3.

adj A = [−2 −2 2; −1 −1 1; 3 3 −3].

(adj A)B = [−6 − 4 + 12; −3 − 2 + 6; 9 + 6 − 18] = [2; 1; −3] ≠ O. **Inconsistent.** (Adding the first two equations gives 3x + 2z = 5, which contradicts 3x + 2z = 6.)

**Exercise 20.** Solve 4x − 3y = 6, 3x + 2y = 13 by Cramer's rule.

Solution: D = 8 + 9 = 17; D₁ = |6 −3; 13 2| = 12 + 39 = 51; D₂ = |4 6; 3 13| = 52 − 18 = 34.

x = 51/17 = **3**, y = 34/17 = **2**.

**Exercise 21.** Solve 2x − y + 3z = 2, x + y + z = 3, x − y + z = 1 by Cramer's rule.

Solution:

D = 2(1 + 1) + 1(1 − 1) + 3(−1 − 1) = 4 + 0 − 6 = −2.

D₁ = |2 −1 3; 3 1 1; 1 −1 1| = 2(1 + 1) + 1(3 − 1) + 3(−3 − 1) = 4 + 2 − 12 = −6.

D₂ = |2 2 3; 1 3 1; 1 1 1| = 2(3 − 1) − 2(1 − 1) + 3(1 − 3) = 4 − 0 − 6 = −2.

D₃ = |2 −1 2; 1 1 3; 1 −1 1| = 2(1 + 3) + 1(1 − 3) + 2(−1 − 1) = 8 − 2 − 4 = 2.

x = 3, y = 1, z = −1. **Check:** 6 − 1 − 3 = 2 ✔.

**Exercise 22.** Using Cramer's rule, show that 2x − y = 5, 4x − 2y = 7 has no solution.

Solution: D = −4 + 4 = 0. D₁ = |5 −1; 7 −2| = −10 + 7 = −3 ≠ 0. Since D = 0 and D₁ ≠ 0, the system is **inconsistent**.

**Exercise 23.** The sum of three numbers is 9. The first number plus twice the second, minus the third, is 4. Three times the first, minus the second, plus the third, is 7. Find the numbers by the matrix method.

Solution: x + y + z = 9, x + 2y − z = 4, 3x − y + z = 7.

A = [1 1 1; 1 2 −1; 3 −1 1]; |A| = 1(2 − 1) − 1(1 + 3) + 1(−1 − 6) = 1 − 4 − 7 = −10.

Cofactors: A₁₁ = 1, A₁₂ = −4, A₁₃ = −7; A₂₁ = −2, A₂₂ = −2, A₂₃ = 4; A₃₁ = −3, A₃₂ = 2, A₃₃ = 1.

adj A = [1 −2 −3; −4 −2 2; −7 4 1].

(adj A)B = [9 − 8 − 21; −36 − 8 + 14; −63 + 16 + 7] = [−20; −30; −40]; X = (1/−10)[−20; −30; −40] = [2; 3; 4].

**The numbers are 2, 3 and 4.**

**Exercise 24.** A workshop makes chairs, tables and cupboards. The hours needed per item are:

| Department | Chair | Table | Cupboard | Hours available |
|---|---|---|---|---|
| Cutting | 1 | 2 | 3 | 55 |
| Assembly | 2 | 1 | 2 | 60 |
| Polishing | 1 | 1 | 4 | 50 |

If all hours are fully used, find the number of each item made, using Cramer's rule.

Solution: x + 2y + 3z = 55, 2x + y + 2z = 60, x + y + 4z = 50.

D = 1(4 − 2) − 2(8 − 2) + 3(2 − 1) = 2 − 12 + 3 = −7.

D₁ = |55 2 3; 60 1 2; 50 1 4| = 55(4 − 2) − 2(240 − 100) + 3(60 − 50) = 110 − 280 + 30 = −140.

D₂ = |1 55 3; 2 60 2; 1 50 4| = 1(240 − 100) − 55(8 − 2) + 3(100 − 60) = 140 − 330 + 120 = −70.

D₃ = |1 2 55; 2 1 60; 1 1 50| = 1(50 − 60) − 2(100 − 60) + 55(2 − 1) = −10 − 80 + 55 = −35.

x = 20, y = 10, z = 5. **20 chairs, 10 tables and 5 cupboards.**

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** A stationer tells you: "2 pens and 3 notebooks cost ₹110, and 4 pens and 6 notebooks cost ₹220." Using determinants, explain whether the price of a pen and of a notebook can be found from this information.

::: solve
Step: Let pen = ₹x, notebook = ₹y: 2x + 3y = 110 and 4x + 6y = 220.
Step: D = |2 3; 4 6| = 12 − 12 = 0, so there is no unique solution.
Step: D₁ = 110×6 − 3×220 = 0 and D₂ = 2×220 − 4×110 = 0.
Step: Second statement is just double the first; the lines coincide, so there are infinitely many possible price pairs.
Answer: Let the price of a pen be ₹x and of a notebook ₹y. Then 2x + 3y = 110 and 4x + 6y = 220. Here D = |2 3; 4 6| = 12 − 12 = 0, so Cramer's rule cannot give a unique answer. Also D₁ = |110 3; 220 6| = 660 − 660 = 0 and D₂ = |2 110; 4 220| = 440 − 440 = 0. The second statement is simply twice the first, so it gives no new information. The system is consistent with infinitely many solutions (for example x = 40, y = 10 or x = 25, y = 20). The prices cannot be found; one more independent fact is needed.
:::

**Q2.** A and B are square matrices of order 3 with |A| = 3 and |B| = −2. Find |2AB|, |adj A| and |(AB)⁻¹|, giving the property used each time.

::: solve
Step: |2AB| = 2³|AB| = 8|A||B| = 8 × 3 × (−2) = −48, using |kM| = kⁿ|M| and |AB| = |A||B|.
Step: |adj A| = |A|ⁿ⁻¹ = 3² = 9, from A(adj A) = |A|I.
Step: |AB| = −6 ≠ 0, so AB is invertible and |(AB)⁻¹| = 1/|AB| = −1/6.
Answer: Since the order is n = 3, |2AB| = 2³|AB| = 8|A||B| = 8 × 3 × (−2) = −48, using |kM| = kⁿ|M| and the product rule |AB| = |A||B|. Taking determinants in A(adj A) = |A|I gives |A||adj A| = |A|³, so |adj A| = |A|² = 9. Finally |AB| = 3 × (−2) = −6, which is non-zero, so AB is non-singular and its inverse exists. From (AB)(AB)⁻¹ = I we get |AB||(AB)⁻¹| = 1, so |(AB)⁻¹| = 1/(−6) = −1/6.
:::

### Long answer question (5 marks)

**Q3.** A charitable trust invests ₹30,000 in three bonds paying 5%, 7% and 8% simple interest per year. The total annual interest is ₹2,000, and the amount in the 5% bond is ₹2,000 more than the amount in the 7% bond. Using the matrix method, find the amount invested in each bond.

::: solve
Step: Let x, y, z be amounts at 5%, 7%, 8%: x + y + z = 30000, 5x + 7y + 8z = 200000, x − y = 2000.
Step: A = [1 1 1; 1 −1 0; 5 7 8], |A| = −8 − 8 + 12 = −4 ≠ 0, so a unique solution exists.
Step: Cofactors give adj A = [−8 −1 1; −8 3 1; 12 −2 −2].
Step: (adj A)B = [−42000; −34000; −44000].
Step: X = (1/−4)(adj A)B = [10500; 8500; 11000].
Step: Check interest: 525 + 595 + 880 = 2000.
Answer: Let ₹x, ₹y and ₹z be invested at 5%, 7% and 8%. Then x + y + z = 30000. The interest condition 0.05x + 0.07y + 0.08z = 2000, multiplied by 100, gives 5x + 7y + 8z = 200000. The third condition gives x − y = 2000. Reordering the rows, AX = B with A = [1 1 1; 1 −1 0; 5 7 8], X = [x; y; z] and B = [30000; 2000; 200000].
Answer: |A| = 1(−8 − 0) − 1(8 − 0) + 1(7 + 5) = −8 − 8 + 12 = −4 ≠ 0, so A⁻¹ exists and the solution is unique. The cofactors are A₁₁ = −8, A₁₂ = −8, A₁₃ = 12; A₂₁ = −1, A₂₂ = 3, A₂₃ = −2; A₃₁ = 1, A₃₂ = 1, A₃₃ = −2. So adj A = [−8 −1 1; −8 3 1; 12 −2 −2]. Then (adj A)B = [−240000 − 2000 + 200000; −240000 + 6000 + 200000; 360000 − 4000 − 400000] = [−42000; −34000; −44000], and X = A⁻¹B = (1/−4)(adj A)B = [10500; 8500; 11000].
Answer: The trust invests ₹10,500 at 5%, ₹8,500 at 7% and ₹11,000 at 8%. Check: the total is 10500 + 8500 + 11000 = 30000; the interest is 525 + 595 + 880 = ₹2,000; and 10500 − 8500 = 2000. All three conditions hold. Because |A| ≠ 0, this is the only way to meet the trust's conditions.
:::

## Practice questions

1. (1 mark) A is a 2×2 matrix with |A| = 5. Find |3A|.
2. (1 mark) Find the values of k for which [k 8; 2 k] is singular.
3. (2 marks) For A = [2 −3 5; 6 0 4; 1 5 −7], find the minor M₁₂, the cofactor A₁₂ and the cofactor A₃₂.
4. (2 marks) Without expanding, show that |32 4 7; 42 6 9; 13 5 2| = 0.
5. (2 marks) A is a 3×3 matrix with |A| = −4. Find |adj A| and |2A⁻¹|.
6. (3 marks) Find the inverse of A = [4 −1; 3 2] and verify AA⁻¹ = I.
7. (3 marks) Solve 2x + 5y = 1, 3x + 2y = 7 by Cramer's rule.
8. (3 marks) Show that x + y + z = 3, 2x − y + z = 2, 3x + 2z = 5 has infinitely many solutions, and find them.
9. (5 marks) Find A⁻¹ for A = [1 1 −1; 2 1 1; 1 −1 2]. Hence solve x + y − z = 0, 2x + y + z = 7, x − y + 2z = 5.
10. (Case-based, 4 marks) A cinema sells Gold (₹x), Silver (₹y) and Regular (₹z) tickets. On Friday it sold 20 Gold, 30 Silver and 40 Regular tickets and collected ₹18,000; on Saturday 30, 20 and 50 tickets for ₹20,500; on Sunday 40, 30 and 20 tickets for ₹21,000. Dividing each equation by 10 gives 2x + 3y + 4z = 1800, 3x + 2y + 5z = 2050, 4x + 3y + 2z = 2100.
    (a) Write the system as AX = B. (1 mark)
    (b) Find |A| and state what it tells you. (1 mark)
    (c) Find x by Cramer's rule, and then find y and z. (2 marks)

### Answers

1. |3A| = 3²|A| = 9 × 5 = **45**.
2. k² − 16 = 0, so **k = ±4**.
3. M₁₂ = |6 4; 1 −7| = −42 − 4 = **−46**; A₁₂ = (−1)³(−46) = **46**; A₃₂ = −|2 5; 6 4| = −(8 − 30) = **22**.
4. C₁ → C₁ − 4C₃: the new C₁ is (32 − 28, 42 − 36, 13 − 8) = (4, 6, 5), which equals C₂. Two identical columns, so the determinant is 0.
5. |adj A| = |A|² = **16**; |2A⁻¹| = 2³ × (1/|A|) = 8 × (−1/4) = **−2**.
6. |A| = 8 + 3 = 11; adj A = [2 1; −3 4]; **A⁻¹ = (1/11)[2 1; −3 4]**. Check: [4 −1; 3 2][2 1; −3 4] = [8 + 3, 4 − 4; 6 − 6, 3 + 8] = 11I, so AA⁻¹ = I.
7. D = 4 − 15 = −11; D₁ = |1 5; 7 2| = 2 − 35 = −33; D₂ = |2 1; 3 7| = 14 − 3 = 11. **x = 3, y = −1.**
8. |A| = 0 and adj A = [−2 −2 2; −1 −1 1; 3 3 −3] (Exercise 19). With B = [3; 2; 5]: (adj A)B = [−6 − 4 + 10; −3 − 2 + 5; 9 + 6 − 15] = O. Adding the first two equations gives 3x + 2z = 5, the third equation, so it is not independent. Let z = k. Then 3x = 5 − 2k, so x = (5 − 2k)/3, and y = 3 − x − z = (4 − k)/3. **Solution: x = (5 − 2k)/3, y = (4 − k)/3, z = k**, for any real k (for example k = 1 gives x = y = z = 1).
9. |A| = 1(2 + 1) − 1(4 − 1) + (−1)(−2 − 1) = 3 − 3 + 3 = 3. Cofactors: A₁₁ = 3, A₁₂ = −3, A₁₃ = −3; A₂₁ = −1, A₂₂ = 3, A₂₃ = 2; A₃₁ = 2, A₃₂ = −3, A₃₃ = −1. **A⁻¹ = (1/3)[3 −1 2; −3 3 −3; −3 2 −1].** With B = [0; 7; 5]: X = (1/3)[0 − 7 + 10; 0 + 21 − 15; 0 + 14 − 5] = (1/3)[3; 6; 9] = [1; 2; 3]. **x = 1, y = 2, z = 3.**
10. (a) A = [2 3 4; 3 2 5; 4 3 2], X = [x; y; z], B = [1800; 2050; 2100].
    (b) |A| = 2(4 − 15) − 3(6 − 20) + 4(9 − 8) = −22 + 42 + 4 = **24** ≠ 0, so the ticket prices are uniquely determined.
    (c) D₁ = |1800 3 4; 2050 2 5; 2100 3 2| = 1800(4 − 15) − 3(4100 − 10500) + 4(6150 − 4200) = −19800 + 19200 + 7800 = 7200, so **x = 7200/24 = 300**. Substituting: 3y + 4z = 1200 and 2y + 5z = 1150. Doubling the first and tripling the second: 6y + 8z = 2400 and 6y + 15z = 3450, so 7z = 1050, **z = 150**, and y = (1200 − 600)/3 = **200**. Gold ₹300, Silver ₹200, Regular ₹150.
