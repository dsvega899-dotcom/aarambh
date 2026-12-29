---
title: Matrices
chapter: 2
summary: What a matrix is, its order, notation and use for real-life data, constructing a matrix from a rule, the types of matrices, equality, transpose and its properties, symmetric and skew-symmetric matrices, addition, scalar multiplication and multiplication of matrices with their properties, powers, matrix equations and cost and revenue applications. CBSE Applied Mathematics Class 12, Unit II, every syllabus topic, with worked examples and exercises solved.
---
## Chapter coverage

Every topic of the CBSE 2026-27 syllabus for this unit (Applied Mathematics, code 241), in syllabus order:

- ✅ 2.1 Matrices and types of matrices · definition, elements, rows and columns · order and number of elements · notation [aᵢⱼ] · real-life data (sales, marks, prices) as matrices · constructing a matrix from a rule aᵢⱼ = f(i, j) · row, column, square, rectangular, diagonal, scalar, identity and zero matrices (CBSE syllabus 2.1)
- ✅ 2.2 Equality of matrices, transpose, symmetric and skew-symmetric matrices · equality · transpose · properties (A′)′ = A, (A + B)′ = A′ + B′, (kA)′ = kA′, (AB)′ = B′A′ · symmetric and skew-symmetric matrices · diagonal elements of a skew-symmetric matrix are zero · every square matrix as the sum of a symmetric and a skew-symmetric matrix, with proof and examples (CBSE syllabus 2.2)
- ✅ 2.3 Algebra of matrices · addition and subtraction · properties of addition (commutative, associative, additive identity, additive inverse) · scalar multiplication and its properties · multiplication of matrices (conformability, row-by-column rule) · properties of multiplication (associative, distributive, identity, non-commutative, AB = O without A = O or B = O) · powers of a square matrix · solving matrix equations · real-life applications (total cost, revenue and profit) (CBSE syllabus 2.3)
- ✅ Worked exercises with full solutions

> **CBSE 2026-27:** This chapter is part of **Unit II Algebra**, which carries **10 marks** in the board paper together with Chapter 3. This chapter covers matrices, their types, equality, transpose, symmetric and skew-symmetric matrices and the algebra of matrices (addition, scalar multiplication, multiplication). **Determinants, the inverse of a matrix and solving simultaneous equations by matrices are in Chapter 3**, not here. All matrices in this chapter have real numbers as elements.

## 2.1 Matrices and types of matrices

### 2.1.1 What is a matrix?

In business and daily life, information very often comes as a **table of numbers**: units sold by several shops of several items, marks of several students in several subjects, prices of several goods in several cities. A **matrix** is such a table written in a compact, standard way so that we can calculate with it.

**Definition.** A **matrix** is a rectangular arrangement of numbers (or functions) in **rows** and **columns**, enclosed in square brackets [ ] (some books use round brackets ( )). Each number in the arrangement is called an **element** or **entry** of the matrix.

- The horizontal lines of elements are the **rows**; they are counted from top to bottom.
- The vertical lines of elements are the **columns**; they are counted from left to right.
- Matrices are named with capital letters A, B, C, … and their elements with small letters.

For example,

```
  A = [ 2   5  −3 ]
      [ 0   4   1 ]
```

has 2 rows and 3 columns. Row 1 is 2, 5, −3 and column 3 is −3, 1.

A matrix is only an arrangement of numbers; it does **not** have a single numerical value (unlike a determinant, which you will meet in Chapter 3).

### 2.1.2 Order of a matrix and number of elements

A matrix with **m rows and n columns** is said to be of **order m × n** (read "m by n"). The number of rows is always written first.

- A matrix of order m × n has exactly **m × n elements**.
- Conversely, if a matrix has N elements, its possible orders are all the pairs m × n with m × n = N. To list them, write N as a product of two natural numbers in every possible way, remembering that m × n and n × m are **different** orders.

**Example 1.** Find all possible orders of a matrix having (a) 12 elements, (b) 13 elements, (c) 24 elements.

**Solution.**
(a) 12 = 1 × 12 = 2 × 6 = 3 × 4. Reversing each pair gives the other orders. Possible orders: 1 × 12, 12 × 1, 2 × 6, 6 × 2, 3 × 4, 4 × 3 (six orders).
(b) 13 is prime, so 13 = 1 × 13 only. Possible orders: 1 × 13 and 13 × 1 (two orders).
(c) 24 = 1 × 24 = 2 × 12 = 3 × 8 = 4 × 6. Possible orders: 1 × 24, 24 × 1, 2 × 12, 12 × 2, 3 × 8, 8 × 3, 4 × 6, 6 × 4 (eight orders).

Note: the number of possible orders equals the number of divisors of N. Since 12 has the divisors 1, 2, 3, 4, 6, 12, there are 6 orders.

### 2.1.3 Notation [aᵢⱼ]

The element in the **i-th row and j-th column** is written **aᵢⱼ** (read "a i j"). The first subscript i is the row number, the second subscript j is the column number. A general m × n matrix is written

```
      [ a₁₁  a₁₂  …  a₁ₙ ]
      [ a₂₁  a₂₂  …  a₂ₙ ]
  A = [  ⋮    ⋮        ⋮  ]
      [ aₘ₁  aₘ₂  …  aₘₙ ]
```

or in short **A = [aᵢⱼ]ₘₓₙ**, where 1 ≤ i ≤ m and 1 ≤ j ≤ n. So the i-th row is aᵢ₁, aᵢ₂, …, aᵢₙ and the j-th column is a₁ⱼ, a₂ⱼ, …, aₘⱼ.

**Example 2.** For A = [2 5 −3 7; 0 4 1 −6; 9 −2 8 3] (the semicolons separate rows), find (i) the order, (ii) the number of elements, (iii) a₁₃, a₂₄, a₃₂, (iv) the element 8 in aᵢⱼ form.

**Solution.**
(i) There are 3 rows and 4 columns, so the order is 3 × 4.
(ii) Number of elements = 3 × 4 = 12.
(iii) a₁₃ = row 1, column 3 = −3; a₂₄ = row 2, column 4 = −6; a₃₂ = row 3, column 2 = −2.
(iv) 8 is in row 3, column 3, so 8 = a₃₃.

Note that a₁₂ = 5 and a₂₁ = 0: the order of the subscripts matters.

### 2.1.4 Representing real-life data as matrices

Any table of figures becomes a matrix once we agree what the rows and the columns stand for.

**Example 3 (sales).** Store X sold 20 shirts, 35 trousers and 15 jackets in January; Store Y sold 25 shirts, 30 trousers and 10 jackets. Write this as a matrix and interpret its elements.

**Solution.** Take stores as rows and items as columns:

| | Shirts | Trousers | Jackets |
|---|---|---|---|
| Store X | 20 | 35 | 15 |
| Store Y | 25 | 30 | 10 |

Sales matrix S = [20 35 15; 25 30 10], of order 2 × 3. Here s₂₃ = 10 means Store Y sold 10 jackets, and s₁₂ = 35 means Store X sold 35 trousers. If we instead put items as rows and stores as columns we get the 3 × 2 matrix [20 25; 35 30; 15 10], which carries the same information. Both are correct, as long as the labelling is stated.

**Example 4 (marks).** Asha scored 78, 85, 69, 90; Bimal scored 64, 72, 88, 75; Chitra scored 91, 80, 77, 84 in Economics, Accountancy, Business Studies and Applied Mathematics respectively. Express as a matrix. What is the order? What does a₃₂ represent?

**Solution.** With students as rows and subjects as columns,

```
           Eco  Acc  BSt  AMa
  Asha   [ 78   85   69   90 ]
  Bimal  [ 64   72   88   75 ]
  Chitra [ 91   80   77   84 ]
```

The order is 3 × 4. a₃₂ = 80 is Chitra's marks in Accountancy.

**Example 5 (prices).** Rice, wheat and dal cost ₹52, ₹38 and ₹120 per kg in Delhi and ₹55, ₹36 and ₹115 per kg in Pune. Write a price matrix with cities as columns.

**Solution.** Items as rows, cities as columns:

```
          Delhi  Pune
  Rice  [  52     55 ]
  Wheat [  38     36 ]
  Dal   [ 120    115 ]
```

This is a 3 × 2 matrix; p₃₁ = 120 is the price of dal per kg in Delhi.

### 2.1.5 Constructing a matrix from a rule aᵢⱼ = f(i, j)

Sometimes the element in position (i, j) is given by a formula in i and j. To construct the matrix, put each pair (i, j) into the formula, one position at a time.

**Example 6.** Construct a 2 × 3 matrix A = [aᵢⱼ] with aᵢⱼ = (i + 2j)²/2.

**Solution.** Here i = 1, 2 and j = 1, 2, 3.

| | j = 1 | j = 2 | j = 3 |
|---|---|---|---|
| i = 1 | (1 + 2)²/2 = 9/2 | (1 + 4)²/2 = 25/2 | (1 + 6)²/2 = 49/2 |
| i = 2 | (2 + 2)²/2 = 8 | (2 + 4)²/2 = 18 | (2 + 6)²/2 = 32 |

So A = [9/2 25/2 49/2; 8 18 32].

**Example 7.** Construct a 3 × 3 matrix with aᵢⱼ = 2i − j.

**Solution.** Row 1 (i = 1): 2 − 1 = 1, 2 − 2 = 0, 2 − 3 = −1. Row 2 (i = 2): 4 − 1 = 3, 4 − 2 = 2, 4 − 3 = 1. Row 3 (i = 3): 6 − 1 = 5, 6 − 2 = 4, 6 − 3 = 3.
A = [1 0 −1; 3 2 1; 5 4 3].

**Example 8.** Construct a 3 × 2 matrix with aᵢⱼ = ½|i − 3j|.

**Solution.**
a₁₁ = ½|1 − 3| = 1, a₁₂ = ½|1 − 6| = 5/2;
a₂₁ = ½|2 − 3| = 1/2, a₂₂ = ½|2 − 6| = 2;
a₃₁ = ½|3 − 3| = 0, a₃₂ = ½|3 − 6| = 3/2.
A = [1 5/2; 1/2 2; 0 3/2]. (The modulus makes every element non-negative.)

**Example 9 (rule in two parts).** Construct a 3 × 3 matrix with aᵢⱼ = i + j when i ≥ j and aᵢⱼ = i − j when i < j.

**Solution.** On and below the diagonal (i ≥ j) use i + j; above the diagonal (i < j) use i − j.
a₁₁ = 2, a₁₂ = 1 − 2 = −1, a₁₃ = 1 − 3 = −2;
a₂₁ = 3, a₂₂ = 4, a₂₃ = 2 − 3 = −1;
a₃₁ = 4, a₃₂ = 5, a₃₃ = 6.
A = [2 −1 −2; 3 4 −1; 4 5 6].

**Counting matrices.** If each of the m × n elements can be chosen in k ways, the number of possible m × n matrices is k^(mn). For example, the number of 2 × 2 matrices with each element 0 or 1 is 2⁴ = 16.

### 2.1.6 Types of matrices

**1. Row matrix.** A matrix with **only one row** (order 1 × n). Example: [3 −1 0 7] is 1 × 4.

**2. Column matrix.** A matrix with **only one column** (order m × 1). Example: [5; −2; 8] is 3 × 1.

**3. Square matrix.** A matrix in which the **number of rows equals the number of columns** (m = n). An n × n matrix is called a square matrix **of order n**. Example: [1 2; 3 4] is a square matrix of order 2.
In a square matrix A = [aᵢⱼ], the elements a₁₁, a₂₂, …, aₙₙ (where i = j) form the **principal (leading) diagonal**; they are the **diagonal elements**.

**4. Rectangular matrix.** A matrix in which the number of rows is **not equal** to the number of columns (m ≠ n). Example: [2 0 1; 4 −3 6] is 2 × 3.

**5. Diagonal matrix.** A **square** matrix in which **every non-diagonal element is zero**, that is aᵢⱼ = 0 whenever i ≠ j. The diagonal elements may be anything (even zero). Examples: [2 0; 0 −5], [4 0 0; 0 0 0; 0 0 7]. A diagonal matrix is often written diag(2, −5).

**6. Scalar matrix.** A **diagonal** matrix in which **all diagonal elements are equal**: aᵢⱼ = 0 for i ≠ j and aᵢⱼ = k for i = j, for some constant k. Examples: [3 0; 0 3], [−2 0 0; 0 −2 0; 0 0 −2].

**7. Identity (unit) matrix.** A **square** matrix in which every diagonal element is 1 and every other element is 0: aᵢⱼ = 1 if i = j and aᵢⱼ = 0 if i ≠ j. The identity matrix of order n is written **Iₙ** (or just I). I₂ = [1 0; 0 1], I₃ = [1 0 0; 0 1 0; 0 0 1]. It is a scalar matrix with k = 1.

**8. Zero (null) matrix.** A matrix in which **every element is zero**. It is written **O** (or Oₘₓₙ). It can be of any order: [0 0 0] is a 1 × 3 zero matrix, [0 0; 0 0] is a 2 × 2 zero matrix.

![Nested types of square matrices: every identity matrix is scalar, every scalar matrix is diagonal, and every diagonal matrix is square](diagrams/c12-applied-mathematics/ch02-types-nesting.svg)

**Points to remember**

- Every identity matrix is a scalar matrix, every scalar matrix is a diagonal matrix, and every diagonal matrix is a square matrix. The reverse statements are false: [2 0; 0 −5] is diagonal but not scalar.
- A square zero matrix is also diagonal and scalar (with k = 0).
- A 1 × 1 matrix such as [7] is a row matrix, a column matrix and a square matrix at the same time.
- Diagonal, scalar and identity matrices are defined **only for square matrices**.

**Example 10.** Classify each matrix: A = [4], B = [1 0; 0 1], C = [0 0; 0 0], D = [6 0 0; 0 6 0; 0 0 6], E = [2 0; 0 3], F = [1; 0; 4], G = [5 −1 2], H = [1 2 3; 4 5 6].

**Solution.**

| Matrix | Order | Type(s) |
|---|---|---|
| A = [4] | 1 × 1 | row, column, square (also diagonal and scalar) |
| B | 2 × 2 | identity I₂ (also scalar, diagonal, square) |
| C | 2 × 2 | zero matrix (also square, diagonal, scalar) |
| D | 3 × 3 | scalar (also diagonal, square); not identity since k = 6 |
| E | 2 × 2 | diagonal (also square); not scalar since 2 ≠ 3 |
| F | 3 × 1 | column matrix (rectangular) |
| G | 1 × 3 | row matrix (rectangular) |
| H | 2 × 3 | rectangular matrix |

## 2.2 Equality of matrices, transpose, symmetric and skew-symmetric matrices

### 2.2.1 Equality of matrices

Two matrices A = [aᵢⱼ] and B = [bᵢⱼ] are **equal**, written A = B, if and only if

1. they are of the **same order**, and
2. each element of A equals the **corresponding element** of B: aᵢⱼ = bᵢⱼ for all i and j.

So [1 2] ≠ [1; 2] (different orders), and [2 3; 1 0] ≠ [3 2; 1 0] (same order, but a₁₁ differs). Equality of two m × n matrices gives **m × n ordinary equations**, which we use to find unknowns.

**Example 11.** Find x and y if [x + y 2; 5 x − y] = [6 2; 5 2].

**Solution.** Comparing corresponding elements: x + y = 6 and x − y = 2. Adding, 2x = 8, so x = 4; then y = 2.

**Example 12.** Find a, b, c, d if [2a + b a − 2b; 5c − d 4c + 3d] = [4 −3; 11 24].

**Solution.** Comparing elements:
2a + b = 4 … (1), a − 2b = −3 … (2), 5c − d = 11 … (3), 4c + 3d = 24 … (4).
From (1), b = 4 − 2a. Put in (2): a − 8 + 4a = −3, so 5a = 5, a = 1, b = 2.
From (3), d = 5c − 11. Put in (4): 4c + 15c − 33 = 24, so 19c = 57, c = 3, d = 4.
Hence a = 1, b = 2, c = 3, d = 4.

**Example 13.** Find x, y, z if [x − 2 3; 2y + 1 z²] = [5 3; 7 9].

**Solution.** x − 2 = 5 gives x = 7; 2y + 1 = 7 gives y = 3; z² = 9 gives z = 3 or z = −3.

**Example 14.** Can [x 0; 0 y] = [3 0 0; 0 4 0] for some x, y?

**Solution.** No. The first matrix is 2 × 2 and the second is 2 × 3. Matrices of different orders can never be equal, whatever x and y are.

### 2.2.2 Transpose of a matrix

The **transpose** of an m × n matrix A is the n × m matrix obtained by **interchanging its rows and columns**: the first row of A becomes the first column of the transpose, the second row becomes the second column, and so on. It is written **A′** or **Aᵀ**.

In symbols: if A = [aᵢⱼ]ₘₓₙ then A′ = [aⱼᵢ]ₙₓₘ, that is, the (i, j) element of A′ is the (j, i) element of A.

**Example 15.** Find the transpose of A = [2 −1 4; 0 3 5] and of B = [1; −2; 6].

**Solution.** A is 2 × 3, so A′ is 3 × 2. Row 1 of A (2, −1, 4) becomes column 1; row 2 (0, 3, 5) becomes column 2:
A′ = [2 0; −1 3; 4 5].
B is a 3 × 1 column matrix, so B′ = [1 −2 6], a 1 × 3 row matrix. The transpose of a column matrix is a row matrix and vice versa.

In a square matrix, taking the transpose is the same as **reflecting the elements in the principal diagonal**; the diagonal elements themselves do not move. For example, [1 7; 3 4]′ = [1 3; 7 4].

### 2.2.3 Properties of transpose

For matrices A and B of suitable orders and any scalar k:

| Property | Statement | Reason |
|---|---|---|
| (i) | (A′)′ = A | Interchanging rows and columns twice brings every element back to its place: the (i, j) element of (A′)′ is the (j, i) element of A′, which is the (i, j) element of A. |
| (ii) | (A + B)′ = A′ + B′ (A, B of the same order) | The (i, j) element of (A + B)′ is aⱼᵢ + bⱼᵢ, which is the (i, j) element of A′ plus that of B′. |
| (iii) | (kA)′ = kA′ | The (i, j) element of (kA)′ is k·aⱼᵢ, which is k times the (i, j) element of A′. |
| (iv) | (AB)′ = B′A′ (AB defined) | The **order reverses**: the transpose of a product is the product of the transposes in reverse order. Verified in Example 34 after matrix multiplication is learnt. |

Property (ii) extends to (A − B)′ = A′ − B′, and property (iv) extends to three matrices: (ABC)′ = C′B′A′.

**Example 16.** For A = [3 −1; 2 5] and B = [1 4; −2 0], verify (i) (A′)′ = A, (ii) (A + B)′ = A′ + B′, (iii) (kA)′ = kA′ for k = −3.

**Solution.**
(i) A′ = [3 2; −1 5]. Interchanging again, (A′)′ = [3 −1; 2 5] = A. ✓
(ii) A + B = [4 3; 0 5], so (A + B)′ = [4 0; 3 5].
A′ = [3 2; −1 5], B′ = [1 −2; 4 0], so A′ + B′ = [4 0; 3 5]. Hence (A + B)′ = A′ + B′. ✓
(iii) −3A = [−9 3; −6 −15], so (−3A)′ = [−9 −6; 3 −15].
−3A′ = −3[3 2; −1 5] = [−9 −6; 3 −15]. Hence (−3A)′ = −3A′. ✓

### 2.2.4 Symmetric and skew-symmetric matrices

**Symmetric matrix.** A **square** matrix A = [aᵢⱼ] is **symmetric** if **A′ = A**, that is, **aᵢⱼ = aⱼᵢ** for all i, j. The elements are mirror images of each other across the principal diagonal.
Example: A = [2 4 −1; 4 0 6; −1 6 5]. Here a₁₂ = a₂₁ = 4, a₁₃ = a₃₁ = −1, a₂₃ = a₃₂ = 6, so A′ = A.

**Skew-symmetric matrix.** A **square** matrix A = [aᵢⱼ] is **skew-symmetric** if **A′ = −A**, that is, **aᵢⱼ = −aⱼᵢ** for all i, j. Elements in mirror positions are negatives of each other.
Example: B = [0 3 −2; −3 0 5; 2 −5 0]. Here b₁₂ = 3 and b₂₁ = −3, b₁₃ = −2 and b₃₁ = 2, b₂₃ = 5 and b₃₂ = −5; so B′ = −B.

Both definitions need a square matrix, because A′ must have the same order as A for the equation A′ = ±A to make sense.

### 2.2.5 Diagonal elements of a skew-symmetric matrix are zero

**Result.** All the diagonal elements of a skew-symmetric matrix are zero.

**Proof.** Let A = [aᵢⱼ] be skew-symmetric. Then aᵢⱼ = −aⱼᵢ for all i, j. Put j = i (a diagonal position): aᵢᵢ = −aᵢᵢ, so 2aᵢᵢ = 0, and hence aᵢᵢ = 0 for every i. ∎

Consequences:

- A matrix with any non-zero diagonal element can never be skew-symmetric.
- The only matrix that is **both** symmetric and skew-symmetric is the zero matrix: A′ = A and A′ = −A give A = −A, so 2A = O and A = O.
- A diagonal matrix is always symmetric.

**Example 17.** Find x, y, z if A = [0 x 4; −2 0 y; z 7 0] is skew-symmetric.

**Solution.** For skew-symmetry, aᵢⱼ = −aⱼᵢ.
a₁₂ = −a₂₁: x = −(−2) = 2.
a₃₁ = −a₁₃: z = −4.
a₂₃ = −a₃₂: y = −7.
The diagonal elements are already 0, as they must be. So x = 2, y = −7, z = −4.

**Example 18.** Find x and y if [2 x + 1 5; 3 4 y; 5 −6 1] is symmetric.

**Solution.** For symmetry, aᵢⱼ = aⱼᵢ. a₁₂ = a₂₁ gives x + 1 = 3, so x = 2. a₂₃ = a₃₂ gives y = −6. (a₁₃ = a₃₁ = 5 already.)

**Example 19.** Show that for any square matrix A, (i) A + A′ is symmetric, (ii) A − A′ is skew-symmetric.

**Solution.**
(i) (A + A′)′ = A′ + (A′)′ = A′ + A = A + A′. Since its transpose equals itself, A + A′ is symmetric.
(ii) (A − A′)′ = A′ − (A′)′ = A′ − A = −(A − A′). Since its transpose is its negative, A − A′ is skew-symmetric.
(We used (A ± B)′ = A′ ± B′, (A′)′ = A, and the fact that matrix addition is commutative.)

Similarly, if A is symmetric then kA is symmetric, and if A and B are symmetric of the same order then A + B is symmetric.

### 2.2.6 Every square matrix is the sum of a symmetric and a skew-symmetric matrix

**Theorem.** Every square matrix A can be expressed as the sum of a symmetric matrix and a skew-symmetric matrix:

**A = ½(A + A′) + ½(A − A′)**, where P = ½(A + A′) is symmetric and Q = ½(A − A′) is skew-symmetric.

**Proof.**
Step 1 (the sum is A): P + Q = ½A + ½A′ + ½A − ½A′ = A.
Step 2 (P is symmetric): P′ = ½(A + A′)′ = ½(A′ + (A′)′) = ½(A′ + A) = P.
Step 3 (Q is skew-symmetric): Q′ = ½(A − A′)′ = ½(A′ − A) = −½(A − A′) = −Q.
Hence A = P + Q with P symmetric and Q skew-symmetric. ∎

**The expression is unique.** Suppose also A = R + S with R symmetric and S skew-symmetric. Taking transposes, A′ = R′ + S′ = R − S. Adding A = R + S and A′ = R − S gives R = ½(A + A′) = P; subtracting gives S = ½(A − A′) = Q. So there is only one such way.

**Method.** (1) Write A′. (2) Find A + A′ and halve it to get P. (3) Find A − A′ and halve it to get Q. (4) Check P′ = P, Q′ = −Q (diagonal of Q all zero) and P + Q = A.

**Example 20.** Express A = [3 5; 1 −1] as the sum of a symmetric and a skew-symmetric matrix.

**Solution.** A′ = [3 1; 5 −1].
A + A′ = [6 6; 6 −2], so P = ½(A + A′) = [3 3; 3 −1]. P′ = P, so P is symmetric.
A − A′ = [0 4; −4 0], so Q = ½(A − A′) = [0 2; −2 0]. Q′ = [0 −2; 2 0] = −Q, so Q is skew-symmetric.
Check: P + Q = [3 + 0 3 + 2; 3 − 2 −1 + 0] = [3 5; 1 −1] = A. ✓

**Example 21.** Express A = [4 1 −3; 5 2 6; 1 −2 7] as P + Q, P symmetric, Q skew-symmetric.

**Solution.** A′ = [4 5 1; 1 2 −2; −3 6 7].
A + A′ = [8 6 −2; 6 4 4; −2 4 14], so P = [4 3 −1; 3 2 2; −1 2 7].
A − A′ = [0 −4 −4; 4 0 8; 4 −8 0], so Q = [0 −2 −2; 2 0 4; 2 −4 0].
P is symmetric (p₁₂ = p₂₁ = 3, p₁₃ = p₃₁ = −1, p₂₃ = p₃₂ = 2). Q has zero diagonal and q₁₂ = −2 = −q₂₁, q₁₃ = −2 = −q₃₁, q₂₃ = 4 = −q₃₂, so Q is skew-symmetric.
Check: P + Q = [4 1 −3; 5 2 6; 1 −2 7] = A. ✓

**Example 22 (with fractions).** Express A = [1 2 3; 0 −1 5; 4 1 2] as the sum of a symmetric and a skew-symmetric matrix.

**Solution.** A′ = [1 0 4; 2 −1 1; 3 5 2].
A + A′ = [2 2 7; 2 −2 6; 7 6 4], so P = [1 1 7/2; 1 −1 3; 7/2 3 2] (symmetric).
A − A′ = [0 2 −1; −2 0 4; 1 −4 0], so Q = [0 1 −1/2; −1 0 2; 1/2 −2 0] (skew-symmetric).
Check, row by row: 1 + 0 = 1, 1 + 1 = 2, 7/2 − 1/2 = 3; 1 − 1 = 0, −1 + 0 = −1, 3 + 2 = 5; 7/2 + 1/2 = 4, 3 − 2 = 1, 2 + 0 = 2. So P + Q = A. ✓

## 2.3 Algebra of matrices

### 2.3.1 Addition and subtraction of matrices

**Addition.** If A = [aᵢⱼ] and B = [bᵢⱼ] are of the **same order** m × n, their sum A + B is the m × n matrix obtained by **adding corresponding elements**: A + B = [aᵢⱼ + bᵢⱼ].

**Subtraction.** A − B = [aᵢⱼ − bᵢⱼ], obtained by subtracting corresponding elements. Equivalently A − B = A + (−1)B.

Matrices of **different orders cannot be added or subtracted**: [1 2] + [1; 2] is not defined.

**Example 23 (sales over two months).** The January sales matrix of Stores X and Y (rows) for shirts, trousers and jackets (columns) is J = [20 35 15; 25 30 10] and the February sales matrix is F = [18 40 12; 22 28 16]. Find (i) total sales in the two months, (ii) the change from January to February.

**Solution.**
(i) J + F = [20 + 18 35 + 40 15 + 12; 25 + 22 30 + 28 10 + 16] = [38 75 27; 47 58 26].
So Store X sold 38 shirts, 75 trousers, 27 jackets in the two months, and Store Y sold 47, 58, 26.
(ii) F − J = [18 − 20 40 − 35 12 − 15; 22 − 25 28 − 30 16 − 10] = [−2 5 −3; −3 −2 6].
A negative entry is a fall: for example, Store X sold 2 fewer shirts in February; Store Y sold 6 more jackets.

**Example 24.** If A = [2 −3 1; 0 4 5] and B = [−1 2 0; 3 −2 6], find A + B and A − B.

**Solution.** A + B = [1 −1 1; 3 2 11]; A − B = [3 −5 1; −3 6 −1].

### 2.3.2 Properties of matrix addition

For matrices A, B, C of the same order m × n:

| Property | Statement |
|---|---|
| Commutative | A + B = B + A |
| Associative | (A + B) + C = A + (B + C) |
| Additive identity | A + O = O + A = A, where O is the m × n zero matrix |
| Additive inverse | A + (−A) = (−A) + A = O, where −A = [−aᵢⱼ] is the **negative** of A |

Each property holds because the corresponding property holds for every element (real numbers can be added in any order and grouped in any way). The zero matrix O is the **additive identity** and −A is the **additive inverse** of A.

**Example 25.** For A = [2 −1; 0 3], B = [1 4; −2 5], C = [−3 0; 6 1], verify (i) A + B = B + A, (ii) (A + B) + C = A + (B + C), (iii) A + (−A) = O.

**Solution.**
(i) A + B = [3 3; −2 8]; B + A = [1 + 2 4 − 1; −2 + 0 5 + 3] = [3 3; −2 8]. Equal. ✓
(ii) (A + B) + C = [3 − 3 3 + 0; −2 + 6 8 + 1] = [0 3; 4 9].
B + C = [−2 4; 4 6], so A + (B + C) = [2 − 2 −1 + 4; 0 + 4 3 + 6] = [0 3; 4 9]. Equal. ✓
(iii) −A = [−2 1; 0 −3], and A + (−A) = [0 0; 0 0] = O. ✓

### 2.3.3 Scalar multiplication

If A = [aᵢⱼ] is an m × n matrix and k is a scalar (a real number), then **kA = [k·aᵢⱼ]**: **every element** of A is multiplied by k. The order does not change.

**Properties.** For matrices A, B of the same order and scalars k, l:

| Property | Statement |
|---|---|
| Distributive over matrices | k(A + B) = kA + kB |
| Distributive over scalars | (k + l)A = kA + lA |
| Associative | k(lA) = (kl)A |
| Unit and negative | 1·A = A, (−1)A = −A |
| Zero | 0·A = O and k·O = O |

**Example 26.** For A = [2 −1; 0 3], B = [1 4; −2 5], k = 2 and l = −3, verify (i) k(A + B) = kA + kB, (ii) (k + l)A = kA + lA.

**Solution.**
(i) A + B = [3 3; −2 8], so 2(A + B) = [6 6; −4 16].
2A = [4 −2; 0 6], 2B = [2 8; −4 10], so 2A + 2B = [6 6; −4 16]. Equal. ✓
(ii) k + l = −1, so (k + l)A = −A = [−2 1; 0 −3].
kA + lA = [4 −2; 0 6] + [−6 3; 0 −9] = [−2 1; 0 −3]. Equal. ✓

**Example 27 (sales target).** Using J = [20 35 15; 25 30 10] from Example 23, each store wants to sell 20% more of every item in March. Find the target matrix.

**Solution.** 20% more means 1.2 times: 1.2J = [24 42 18; 30 36 12]. So Store X aims for 24 shirts, 42 trousers and 18 jackets, and Store Y for 30, 36 and 12.

### 2.3.4 Multiplication of matrices

**Conformability.** The product AB is defined **only when the number of columns of A equals the number of rows of B**. Then A and B are said to be **conformable for multiplication** (in that order).

If A is m × **n** and B is **n** × p, then AB is defined and has order **m × p**. A handy check: write the orders side by side, (m × n)(n × p). The two **inner** numbers must match; the two **outer** numbers give the order of the product.

**Row-by-column rule.** The element in the i-th row and k-th column of AB is obtained by multiplying the elements of the **i-th row of A** by the corresponding elements of the **k-th column of B** and adding:

**cᵢₖ = aᵢ₁b₁ₖ + aᵢ₂b₂ₖ + … + aᵢₙbₙₖ = Σⱼ aᵢⱼbⱼₖ**.

![The (1, 2) element of AB uses row 1 of A and column 2 of B: multiply pair by pair and add; the inner orders must match](diagrams/c12-applied-mathematics/ch02-row-by-column.svg)

**Example 28.** Find AB and BA for A = [1 2 −1; 3 0 4] and B = [2 1; −1 3; 4 0].

**Solution.** A is 2 × 3 and B is 3 × 2. AB: (2 × 3)(3 × 2), inner 3 = 3, so AB is 2 × 2. BA: (3 × 2)(2 × 3), inner 2 = 2, so BA is 3 × 3.

AB:
c₁₁ = (row 1 of A)(column 1 of B) = 1·2 + 2·(−1) + (−1)·4 = 2 − 2 − 4 = −4
c₁₂ = 1·1 + 2·3 + (−1)·0 = 7
c₂₁ = 3·2 + 0·(−1) + 4·4 = 6 + 0 + 16 = 22
c₂₂ = 3·1 + 0·3 + 4·0 = 3
AB = [−4 7; 22 3].

BA:
Row 1 of B = (2, 1): 2·1 + 1·3 = 5, 2·2 + 1·0 = 4, 2·(−1) + 1·4 = 2
Row 2 of B = (−1, 3): −1 + 9 = 8, −2 + 0 = −2, 1 + 12 = 13
Row 3 of B = (4, 0): 4, 8, −4
BA = [5 4 2; 8 −2 13; 4 8 −4].

AB and BA are not even of the same order here.

**Example 29.** Find (i) [2 3 4][5; 1; −2], (ii) [1; −2; 3][2 0 −1].

**Solution.**
(i) (1 × 3)(3 × 1) gives a 1 × 1 matrix: 2·5 + 3·1 + 4·(−2) = 10 + 3 − 8 = 5. Product = [5].
(ii) (3 × 1)(1 × 3) gives a 3 × 3 matrix; each element is (row element) × (column element):
[1·2 1·0 1·(−1); −2·2 −2·0 −2·(−1); 3·2 3·0 3·(−1)] = [2 0 −1; −4 0 2; 6 0 −3].

**Example 30 (orders).** Complete the table.

| Order of A | Order of B | AB defined? | Order of AB | BA defined? | Order of BA |
|---|---|---|---|---|---|
| 2 × 3 | 3 × 4 | Yes | 2 × 4 | No (4 ≠ 2) | — |
| 3 × 1 | 1 × 3 | Yes | 3 × 3 | Yes | 1 × 1 |
| 2 × 2 | 3 × 2 | No (2 ≠ 3) | — | Yes | 3 × 2 |
| m × n | n × m | Yes | m × m | Yes | n × n |

So if A is 3 × 4 and both AB and BA are defined, B must be 4 × 3. Both AB and BA are defined and of the same order only when A and B are square matrices of the same order.

### 2.3.5 Properties of matrix multiplication

Whenever the products involved are defined:

| Property | Statement |
|---|---|
| Associative | (AB)C = A(BC) |
| Distributive | A(B + C) = AB + AC and (A + B)C = AC + BC |
| Multiplicative identity | For a square A of order n, AIₙ = IₙA = A. For an m × n matrix A, IₘA = A = AIₙ |
| Scalars | k(AB) = (kA)B = A(kB) |
| Zero matrix | AO = O and OA = O |
| **Not commutative** | In general **AB ≠ BA** |
| **Zero product** | AB = O is possible with **A ≠ O and B ≠ O** |

**Example 31 (non-commutative).** Show that AB ≠ BA for A = [1 −2; 3 0] and B = [2 1; −1 4].

**Solution.**
AB = [1·2 + (−2)(−1) 1·1 + (−2)·4; 3·2 + 0·(−1) 3·1 + 0·4] = [4 −7; 6 3].
BA = [2·1 + 1·3 2·(−2) + 1·0; −1·1 + 4·3 (−1)(−2) + 4·0] = [5 −4; 11 2].
Since [4 −7; 6 3] ≠ [5 −4; 11 2], AB ≠ BA.

Non-commutativity happens in three ways: (a) AB defined but BA not defined (Example 30, first row); (b) both defined but of different orders (Example 28); (c) both defined and of the same order but unequal (this example). Of course, some pairs do commute, for example A and I, or any two diagonal matrices of the same order. Because order matters, we say "**pre-multiply** B by A" for AB and "**post-multiply** B by A" for BA.

**Example 32 (AB = O but A ≠ O, B ≠ O).** Let A = [2 −2; −1 1] and B = [1 1; 1 1]. Find AB and BA.

**Solution.**
AB = [2 − 2 2 − 2; −1 + 1 −1 + 1] = [0 0; 0 0] = O.
BA = [2 − 1 −2 + 1; 2 − 1 −2 + 1] = [1 −1; 1 −1] ≠ O.
So the product of two non-zero matrices can be the zero matrix. For real numbers, ab = 0 forces a = 0 or b = 0; for matrices it does not.

A consequence is that **we cannot cancel** in matrix equations: AB = AC does not imply B = C. For example, with A = [1 2; 2 4], B = [3 1; 0 2], C = [1 −1; 1 3], we get AB = [3 5; 6 10] and AC = [3 5; 6 10], so AB = AC although B ≠ C.

**Example 33 (associative and distributive laws).** For A = [1 2; 0 −1], B = [3 0; 1 2], C = [1 −1; 2 1], verify (i) (AB)C = A(BC), (ii) A(B + C) = AB + AC.

**Solution.**
(i) AB = [3 + 2 0 + 4; 0 − 1 0 − 2] = [5 4; −1 −2].
(AB)C = [5 + 8 −5 + 4; −1 − 4 1 − 2] = [13 −1; −5 −1].
BC = [3 −3; 1 + 4 −1 + 2] = [3 −3; 5 1].
A(BC) = [3 + 10 −3 + 2; −5 −1] = [13 −1; −5 −1]. Equal. ✓
(ii) B + C = [4 −1; 3 3], A(B + C) = [4 + 6 −1 + 6; −3 −3] = [10 5; −3 −3].
AC = [1 + 4 −1 + 2; −2 −1] = [5 1; −2 −1], and AB + AC = [5 + 5 4 + 1; −1 − 2 −2 − 1] = [10 5; −3 −3]. Equal. ✓

**Example 34 (transpose of a product).** For A = [3 −1; 2 5] and B = [1 4; −2 0] (from Example 16), verify (AB)′ = B′A′ and show that (AB)′ ≠ A′B′.

**Solution.**
AB = [3·1 + (−1)(−2) 3·4 + (−1)·0; 2·1 + 5·(−2) 2·4 + 5·0] = [5 12; −8 8], so (AB)′ = [5 −8; 12 8].
B′ = [1 −2; 4 0], A′ = [3 2; −1 5].
B′A′ = [1·3 + (−2)(−1) 1·2 + (−2)·5; 4·3 + 0 4·2 + 0] = [5 −8; 12 8] = (AB)′. ✓
A′B′ = [3 + 8 −6 + 0; −1 + 20 2 + 0] = [11 −6; 19 2] ≠ (AB)′. So the order must be reversed.

**Example 35.** Show that AA′ and A′A are symmetric for every matrix A, and check for A = [1 2; 0 3; −1 4].

**Solution.** Using (XY)′ = Y′X′: (AA′)′ = (A′)′A′ = AA′ and (A′A)′ = A′(A′)′ = A′A. So both are symmetric (both products are always defined and square).
For the given A (3 × 2), A′ = [1 0 −1; 2 3 4].
AA′ (3 × 3) = [1 + 4 0 + 6 −1 + 8; 6 0 + 9 0 + 12; 7 12 1 + 16] = [5 6 7; 6 9 12; 7 12 17], which is symmetric.
A′A (2 × 2) = [1 + 0 + 1 2 + 0 − 4; −2 4 + 9 + 16] = [2 −2; −2 29], which is symmetric.

### 2.3.6 Powers of a square matrix

For a **square** matrix A, the product AA is defined and is written **A²**. Similarly A³ = A²A = AA², and in general Aⁿ = A·A·…·A (n factors). Powers are **defined only for square matrices** (a non-square A cannot be multiplied by itself).

Rules (m, n natural numbers): Aᵐ·Aⁿ = Aᵐ⁺ⁿ, (Aᵐ)ⁿ = Aᵐⁿ, Iⁿ = I, Oⁿ = O. Because of associativity, A²A = AA², so it does not matter how the factors are grouped.

**Matrix polynomials.** If f(x) = a₀xⁿ + a₁xⁿ⁻¹ + … + aₙ, then f(A) = a₀Aⁿ + a₁Aⁿ⁻¹ + … + aₙI. The constant term is **multiplied by I** (of the same order as A), because a number cannot be added to a matrix.

**Warning.** Since AB ≠ BA in general, the school identities fail for matrices:
(A + B)² = A² + AB + BA + B² (not A² + 2AB + B²), and (A + B)(A − B) = A² − AB + BA − B² (not A² − B²). They hold only when AB = BA.

**Example 36.** If A = [2 3; 1 −1], show that A² − A − 5I = O.

**Solution.**
A² = [2·2 + 3·1 2·3 + 3·(−1); 1·2 + (−1)·1 1·3 + (−1)(−1)] = [7 3; 1 4].
A² − A − 5I = [7 − 2 − 5 3 − 3 − 0; 1 − 1 − 0 4 − (−1) − 5] = [0 0; 0 0] = O. ✓

**Example 37.** Find k such that A² = kA − 2I, where A = [3 −2; 4 −2].

**Solution.**
A² = [9 − 8 −6 + 4; 12 − 8 −8 + 4] = [1 −2; 4 −4].
kA − 2I = [3k − 2 −2k; 4k −2k − 2].
Equating: 3k − 2 = 1 gives k = 1; −2k = −2 gives k = 1; 4k = 4 gives k = 1; −2k − 2 = −4 gives k = 1. All agree, so k = 1.

**Example 38.** If A = [1 2 0; 0 1 1; 1 0 2], show that A³ − 4A² + 5A − 4I = O.

**Solution.**
A² = A·A = [1 + 0 + 0 2 + 2 + 0 0 + 2 + 0; 0 + 0 + 1 0 + 1 + 0 0 + 1 + 2; 1 + 0 + 2 2 + 0 + 0 0 + 0 + 4] = [1 4 2; 1 1 3; 3 2 4].
A³ = A²·A = [1 + 0 + 2 2 + 4 + 0 0 + 4 + 4; 1 + 0 + 3 2 + 1 + 0 0 + 1 + 6; 3 + 0 + 4 6 + 2 + 0 0 + 2 + 8] = [3 6 8; 4 3 7; 7 8 10].
4A² = [4 16 8; 4 4 12; 12 8 16], 5A = [5 10 0; 0 5 5; 5 0 10], 4I = [4 0 0; 0 4 0; 0 0 4].
A³ − 4A² + 5A − 4I, element by element:
Row 1: 3 − 4 + 5 − 4 = 0, 6 − 16 + 10 − 0 = 0, 8 − 8 + 0 − 0 = 0
Row 2: 4 − 4 + 0 − 0 = 0, 3 − 4 + 5 − 4 = 0, 7 − 12 + 5 − 0 = 0
Row 3: 7 − 12 + 5 − 0 = 0, 8 − 8 + 0 − 0 = 0, 10 − 16 + 10 − 4 = 0
So A³ − 4A² + 5A − 4I = O. ✓

**Example 39 (patterns in powers).** (i) For D = [2 0; 0 −1], find D³. (ii) For N = [1 1; 0 1], find N² and N³ and guess Nⁿ. (iii) For E = [0 1; 1 0], find E² and E¹⁰.

**Solution.**
(i) D² = [4 0; 0 1], D³ = [8 0; 0 −1]. For a diagonal matrix, just raise each diagonal element to the power.
(ii) N² = [1 2; 0 1], N³ = N²N = [1 3; 0 1]. The pattern suggests Nⁿ = [1 n; 0 1].
(iii) E² = [0·0 + 1·1 0·1 + 1·0; 1·0 + 0·1 1·1 + 0·0] = [1 0; 0 1] = I. So E¹⁰ = (E²)⁵ = I⁵ = I.

### 2.3.7 Solving matrix equations

A **matrix equation** has an unknown matrix (or unknown elements). Two standard methods:

1. **Treat the unknown matrix like an unknown number** while using only addition, subtraction and scalar multiplication (these follow the usual rules), then compute.
2. **Multiply out, then use equality**: work out the products, then compare corresponding elements to get ordinary equations.

**Example 40.** Find X if 3A − 2X = B, where A = [2 −1; 0 3] and B = [2 −5; 4 1].

**Solution.** 2X = 3A − B, so X = ½(3A − B).
3A = [6 −3; 0 9], 3A − B = [4 2; −4 8], X = [2 1; −2 4].
Check: 3A − 2X = [6 − 4 −3 − 2; 0 + 4 9 − 8] = [2 −5; 4 1] = B. ✓

**Example 41.** Find X and Y if X + Y = [5 2; 0 9] and X − Y = [3 6; 0 −1].

**Solution.** Adding: 2X = [8 8; 0 8], so X = [4 4; 0 4]. Subtracting: 2Y = [2 −4; 0 10], so Y = [1 −2; 0 5].

**Example 42.** Find X and Y if 2X + 3Y = [8 −1; 3 12] and 3X + 2Y = [7 −4; 7 8].

**Solution.** Multiply the first equation by 3 and the second by 2:
6X + 9Y = [24 −3; 9 36], 6X + 4Y = [14 −8; 14 16].
Subtracting, 5Y = [10 5; −5 20], so Y = [2 1; −1 4].
Then 2X = [8 −1; 3 12] − 3Y = [8 − 6 −1 − 3; 3 + 3 12 − 12] = [2 −4; 6 0], so X = [1 −2; 3 0].

**Example 43.** Find x and y if 2[x 5; 7 y − 3] + [3 −4; 1 2] = [7 6; 15 14].

**Solution.** Left side = [2x + 3 10 − 4; 14 + 1 2y − 6 + 2] = [2x + 3 6; 15 2y − 4].
Comparing: 2x + 3 = 7 gives x = 2; 2y − 4 = 14 gives y = 9. (The other two elements, 6 and 15, already agree.)

**Example 44.** Find x and y if [2 1; 3 −1][x; y] = [5; 5].

**Solution.** Multiplying, [2x + y; 3x − y] = [5; 5]. So 2x + y = 5 and 3x − y = 5. Adding, 5x = 10, x = 2, and y = 5 − 4 = 1.

**Example 45.** Find a matrix X such that [1 0; 2 1]X = [3 5; 4 13].

**Solution.** The left matrix is 2 × 2 and the right side is 2 × 2, so X must be 2 × 2. Let X = [a b; c d].
[1 0; 2 1][a b; c d] = [a b; 2a + c 2b + d] = [3 5; 4 13].
So a = 3, b = 5, 2a + c = 4 gives c = −2, and 2b + d = 13 gives d = 3. X = [3 5; −2 3].

### 2.3.8 Real-life applications: total cost, revenue and profit

Matrix multiplication is designed for "quantity × rate, then add up". If a **quantity matrix** Q has items as **columns** and a **price (rate) matrix** P has the same items as **rows**, then **QP** gives the totals:

- Revenue = (quantity sold matrix) × (selling price matrix)
- Cost = (quantity matrix) × (cost price matrix)
- Profit = Revenue − Cost = Q × (S − C), using the distributive law.

Always arrange the matrices so that the **items match up**: the columns of the first must be the same items, in the same order, as the rows of the second.

**Example 46 (revenue).** Stores X and Y sold the items of Example 3: X sold 20 shirts, 35 trousers, 15 jackets; Y sold 25, 30, 10. The prices are ₹500 per shirt, ₹800 per trouser and ₹1,500 per jacket. Find the revenue of each store and the total.

**Solution.** Quantity matrix Q = [20 35 15; 25 30 10] (2 × 3, items as columns); price matrix P = [500; 800; 1500] (3 × 1, items as rows). QP is 2 × 1:
QP = [20 × 500 + 35 × 800 + 15 × 1500; 25 × 500 + 30 × 800 + 10 × 1500] = [10000 + 28000 + 22500; 12500 + 24000 + 15000] = [60500; 51500].
Store X earned ₹60,500 and Store Y earned ₹51,500; total revenue = ₹1,12,000.

**Example 47 (profit).** A company sells three products through outlets P and Q. Units sold: P: 100, 80, 50; Q: 120, 60, 70. The cost prices are ₹40, ₹60, ₹90 and the selling prices ₹55, ₹80, ₹120 per unit. Find the revenue, cost and profit of each outlet.

**Solution.** Let N = [100 80 50; 120 60 70], S = [55; 80; 120], C = [40; 60; 90].
Revenue NS = [5500 + 6400 + 6000; 6600 + 4800 + 8400] = [17900; 19800].
Cost NC = [4000 + 4800 + 4500; 4800 + 3600 + 6300] = [13300; 14700].
Profit = NS − NC = [4600; 5100].
Check with N(S − C): S − C = [15; 20; 30], N(S − C) = [1500 + 1600 + 1500; 1800 + 1200 + 2100] = [4600; 5100]. ✓
Outlet P earns a profit of ₹4,600 and outlet Q ₹5,100.

**Example 48 (raw materials, a chain of products).** A workshop makes chairs and tables. Each chair needs 2 units of wood, 1 unit of metal and 3 hours of labour; each table needs 5 units of wood, 2 units of metal and 4 hours of labour. Wood costs ₹300 per unit, metal ₹200 per unit and labour ₹150 per hour. An order is for 40 chairs and 15 tables. Find (i) the total wood, metal and labour needed, (ii) the cost of one chair and one table, (iii) the total cost of the order.

**Solution.** Order R = [40 15] (1 × 2); requirement matrix M = [2 1 3; 5 2 4] (rows: chair, table; columns: wood, metal, labour); cost matrix K = [300; 200; 150].
(i) RM = [40·2 + 15·5 40·1 + 15·2 40·3 + 15·4] = [155 70 180]: 155 units of wood, 70 units of metal, 180 hours of labour.
(ii) MK = [2·300 + 1·200 + 3·150; 5·300 + 2·200 + 4·150] = [1250; 2500]: ₹1,250 per chair and ₹2,500 per table.
(iii) Total cost = R(MK) = 40 × 1250 + 15 × 2500 = 50000 + 37500 = ₹87,500.
Check by the other grouping: (RM)K = 155 × 300 + 70 × 200 + 180 × 150 = 46500 + 14000 + 27000 = ₹87,500. Both agree, as the associative law promises.

**Example 49 (interest).** A trust invests ₹20,000 in a bond paying 6% a year and ₹30,000 in a bond paying 8% a year. Use matrix multiplication to find the annual interest.

**Solution.** Investment matrix [20000 30000] (1 × 2), rate matrix [0.06; 0.08] (2 × 1).
Interest = [20000 × 0.06 + 30000 × 0.08] = [1200 + 2400] = [3600]. The annual interest is ₹3,600.

(Finding how to *split* a sum to earn a given interest needs solving equations by matrices, which is done in Chapter 3.)

## Summary

- A **matrix** is a rectangular array of numbers in rows and columns. A matrix with m rows and n columns has **order m × n** and **mn elements**; aᵢⱼ is the element in row i, column j, and A = [aᵢⱼ]ₘₓₙ.
- The possible orders of a matrix with N elements are the factor pairs m × n of N (m × n and n × m both count).
- Real-life tables (sales, marks, prices) become matrices once rows and columns are labelled.
- To construct a matrix from aᵢⱼ = f(i, j), substitute each (i, j) in turn.
- Types: **row** (1 × n), **column** (m × 1), **square** (m = n), **rectangular** (m ≠ n), **diagonal** (square, off-diagonal elements zero), **scalar** (diagonal with equal diagonal elements), **identity** I (scalar with k = 1), **zero** O (all elements zero).
- A = B only if they have the **same order** and all corresponding elements are equal.
- **Transpose** A′: rows become columns. (A′)′ = A, (A + B)′ = A′ + B′, (kA)′ = kA′, (AB)′ = B′A′.
- **Symmetric:** A′ = A (aᵢⱼ = aⱼᵢ). **Skew-symmetric:** A′ = −A (aᵢⱼ = −aⱼᵢ); its diagonal elements are all **zero**.
- Every square matrix is uniquely **A = ½(A + A′) + ½(A − A′)**, symmetric part plus skew-symmetric part.
- **Addition/subtraction** need the same order; addition is commutative and associative, O is the additive identity and −A the additive inverse.
- **Scalar multiplication** multiplies every element; k(A + B) = kA + kB, (k + l)A = kA + lA, k(lA) = (kl)A.
- **AB** exists when (columns of A) = (rows of B); (m × n)(n × p) gives m × p; use the **row-by-column** rule.
- Multiplication is associative and distributive, AI = IA = A, but **not commutative**; **AB = O** is possible with A ≠ O, B ≠ O, so cancellation is not allowed.
- Powers Aⁿ exist only for square matrices; in f(A), the constant term becomes a multiple of I.
- Matrix equations are solved by treating matrices like unknowns (for + , −, scalars) or by multiplying out and comparing elements.
- **Revenue = quantity × price, Cost = quantity × cost price, Profit = quantity × (S − C)**, with items matched between the columns of the first matrix and the rows of the second.

## Key formulas

| Idea | Formula / rule |
|---|---|
| Number of elements | order m × n has mn elements |
| General matrix | A = [aᵢⱼ]ₘₓₙ, i = row, j = column |
| Number of matrices with each of mn entries from k choices | k^(mn) |
| Equality | A = B ⇔ same order and aᵢⱼ = bᵢⱼ for all i, j |
| Transpose | A = [aᵢⱼ]ₘₓₙ ⇒ A′ = [aⱼᵢ]ₙₓₘ |
| Transpose properties | (A′)′ = A; (A ± B)′ = A′ ± B′; (kA)′ = kA′; (AB)′ = B′A′ |
| Symmetric | A′ = A, aᵢⱼ = aⱼᵢ |
| Skew-symmetric | A′ = −A, aᵢⱼ = −aⱼᵢ, aᵢᵢ = 0 |
| Decomposition | A = ½(A + A′) + ½(A − A′) |
| Addition | A + B = [aᵢⱼ + bᵢⱼ] (same order) |
| Scalar multiple | kA = [k·aᵢⱼ] |
| Product | (m × n)(n × p) → m × p, cᵢₖ = Σⱼ aᵢⱼbⱼₖ |
| Identity | AI = IA = A |
| Squares of sums | (A + B)² = A² + AB + BA + B² |
| Powers | AᵐAⁿ = Aᵐ⁺ⁿ, (Aᵐ)ⁿ = Aᵐⁿ, Iⁿ = I |
| Business | Revenue = QS, Cost = QC, Profit = Q(S − C) |

## Common mistakes

- **Writing the order as columns × rows.** Order is always rows × columns: [1 2 3] is 1 × 3, not 3 × 1.
- **Mixing up aᵢⱼ and aⱼᵢ.** The first subscript is the row. a₂₃ is row 2, column 3.
- **Forgetting reversed orders** when listing possible orders: 2 × 6 and 6 × 2 are both possible for 12 elements.
- **Calling a non-square matrix diagonal or scalar.** These types (and identity, symmetric, skew-symmetric) are only for square matrices.
- **Adding matrices of different orders**, or adding a number to a matrix. In A² − 5A + 6, the 6 must be written 6I.
- **Multiplying element by element.** Matrix multiplication is row-by-column, not position-by-position.
- **Not checking conformability** before multiplying. Always write (m × n)(n × p) first.
- **Assuming AB = BA**, and so writing (A + B)² = A² + 2AB + B² or (A + B)(A − B) = A² − B².
- **Concluding A = O or B = O from AB = O**, or cancelling A from AB = AC.
- **Writing (AB)′ = A′B′.** The correct rule reverses the order: (AB)′ = B′A′.
- **Forgetting the ½** in the decomposition, or not checking that the diagonal of the skew-symmetric part is zero.
- **Mismatched labels in business problems**: the items in the columns of the quantity matrix must be the same, in the same order, as the items in the rows of the price matrix.

## Exercise solutions

**1.** For A = [3 −1 0 5; 2 7 −4 1; 6 0 8 −2], find (i) the order, (ii) the number of elements, (iii) a₁₄, a₂₃, a₃₁, a₂₂, (iv) a₁₂ + a₂₁.

**Solution.** (i) 3 rows, 4 columns: order 3 × 4. (ii) 3 × 4 = 12 elements. (iii) a₁₄ = 5, a₂₃ = −4, a₃₁ = 6, a₂₂ = 7. (iv) a₁₂ + a₂₁ = −1 + 2 = 1.

**2.** Find all possible orders of a matrix with (i) 18 elements, (ii) 7 elements. If a matrix has 8 elements, what are its possible orders?

**Solution.** (i) 18 = 1 × 18 = 2 × 9 = 3 × 6. Orders: 1 × 18, 18 × 1, 2 × 9, 9 × 2, 3 × 6, 6 × 3 (six orders).
(ii) 7 is prime: 1 × 7 and 7 × 1.
(iii) 8 = 1 × 8 = 2 × 4: orders 1 × 8, 8 × 1, 2 × 4, 4 × 2.

**3.** Construct a 3 × 4 matrix A = [aᵢⱼ] with aᵢⱼ = ½|−3i + j|.

**Solution.**
Row 1 (i = 1): ½|−3 + 1| = 1, ½|−3 + 2| = 1/2, ½|−3 + 3| = 0, ½|−3 + 4| = 1/2.
Row 2 (i = 2): ½|−6 + 1| = 5/2, ½|−6 + 2| = 2, ½|−6 + 3| = 3/2, ½|−6 + 4| = 1.
Row 3 (i = 3): ½|−9 + 1| = 4, ½|−9 + 2| = 7/2, ½|−9 + 3| = 3, ½|−9 + 4| = 5/2.
A = [1 1/2 0 1/2; 5/2 2 3/2 1; 4 7/2 3 5/2].

**4.** Construct (i) a 2 × 3 matrix with aᵢⱼ = i/j, (ii) a 3 × 3 matrix with aᵢⱼ = i² if i = j, aᵢⱼ = ij if i < j and aᵢⱼ = i − j if i > j.

**Solution.**
(i) Row 1: 1/1, 1/2, 1/3; row 2: 2/1, 2/2, 2/3. A = [1 1/2 1/3; 2 1 2/3].
(ii) Diagonal: a₁₁ = 1, a₂₂ = 4, a₃₃ = 9. Above the diagonal (i < j): a₁₂ = 2, a₁₃ = 3, a₂₃ = 6. Below (i > j): a₂₁ = 1, a₃₁ = 2, a₃₂ = 1.
A = [1 2 3; 1 4 6; 2 1 9].

**5.** How many matrices are there of order (i) 2 × 2 with each element 0 or 1, (ii) 3 × 3 with each element 0 or 1, (iii) 2 × 3 with each element −1, 0 or 1?

**Solution.** Each element is chosen independently.
(i) 4 elements, 2 choices each: 2⁴ = 16. (ii) 9 elements: 2⁹ = 512. (iii) 6 elements, 3 choices each: 3⁶ = 729.

**6.** State the type of each: (a) [0 0 0], (b) [7 0; 0 7], (c) [1; 4], (d) [5 0 0; 0 −2 0; 0 0 0], (e) [1 0 0; 0 1 0; 0 0 1], (f) [3 1; 0 3].

**Solution.** (a) row matrix 1 × 3 and zero matrix. (b) scalar matrix (also diagonal, square). (c) column matrix 2 × 1. (d) diagonal matrix of order 3 (a diagonal element may be 0; not scalar since 5, −2, 0 differ). (e) identity matrix I₃. (f) square matrix of order 2, but not diagonal because a₁₂ = 1 ≠ 0.

**7.** Find a, b, c, d if [a − b 2a + c; 2a − b 3c + d] = [−1 5; 0 13].

**Solution.** Comparing: a − b = −1 … (1), 2a − b = 0 … (2), 2a + c = 5 … (3), 3c + d = 13 … (4).
(2) − (1): a = 1; then b = 2. From (3): c = 5 − 2 = 3. From (4): d = 13 − 9 = 4.
a = 1, b = 2, c = 3, d = 4.

**8.** Find x and y if [x + 2y −y; 3x 4] = [−4 3; 6 4].

**Solution.** From −y = 3, y = −3. From 3x = 6, x = 2. Check the remaining element: x + 2y = 2 − 6 = −4. ✓ So x = 2, y = −3.

**9.** For A = [2 −3 1; 0 4 5] and B = [−1 2 0; 3 −2 6], verify (i) (A′)′ = A, (ii) (A + B)′ = A′ + B′.

**Solution.**
(i) A′ = [2 0; −3 4; 1 5]; interchanging back, (A′)′ = [2 −3 1; 0 4 5] = A. ✓
(ii) A + B = [1 −1 1; 3 2 11], so (A + B)′ = [1 3; −1 2; 1 11].
A′ = [2 0; −3 4; 1 5], B′ = [−1 3; 2 −2; 0 6], so A′ + B′ = [1 3; −1 2; 1 11]. ✓

**10.** For A = [2; −1; 3] and B = [1 4 −2], verify (AB)′ = B′A′.

**Solution.** A is 3 × 1, B is 1 × 3, so AB is 3 × 3:
AB = [2 8 −4; −1 −4 2; 3 12 −6], hence (AB)′ = [2 −1 3; 8 −4 12; −4 2 −6].
B′ = [1; 4; −2], A′ = [2 −1 3]. B′A′ (3 × 1)(1 × 3) = [1·2 1·(−1) 1·3; 4·2 4·(−1) 4·3; −2·2 −2·(−1) −2·3] = [2 −1 3; 8 −4 12; −4 2 −6]. ✓

**11.** For A = [3 −1 4; 2 0 5; 7 −3 1], show that A + A′ is symmetric and A − A′ is skew-symmetric.

**Solution.** A′ = [3 2 7; −1 0 −3; 4 5 1].
A + A′ = [6 1 11; 1 0 2; 11 2 2]. Its (1, 2) and (2, 1) elements are both 1, (1, 3) and (3, 1) both 11, (2, 3) and (3, 2) both 2. So (A + A′)′ = A + A′: symmetric.
A − A′ = [0 −3 −3; 3 0 8; 3 −8 0]. Diagonal zero; (1, 2) = −3 = −(2, 1), (1, 3) = −3 = −(3, 1), (2, 3) = 8 = −(3, 2). So (A − A′)′ = −(A − A′): skew-symmetric.

**12.** Find a, b, c if [0 a 3; 2 b −1; c 1 0] is skew-symmetric.

**Solution.** Diagonal elements of a skew-symmetric matrix are zero, so b = 0. a₁₂ = −a₂₁ gives a = −2. a₃₁ = −a₁₃ gives c = −3. Check: a₂₃ = −1 and a₃₂ = 1 = −a₂₃. ✓ So a = −2, b = 0, c = −3.

**13.** Express A = [6 −2; 4 3] as the sum of a symmetric and a skew-symmetric matrix.

**Solution.** A′ = [6 4; −2 3]. A + A′ = [12 2; 2 6], P = [6 1; 1 3] (symmetric). A − A′ = [0 −6; 6 0], Q = [0 −3; 3 0] (skew-symmetric, since Q′ = [0 3; −3 0] = −Q).
P + Q = [6 −2; 4 3] = A. ✓

**14.** Express A = [3 −2 5; 4 1 0; −1 6 2] as the sum of a symmetric and a skew-symmetric matrix.

**Solution.** A′ = [3 4 −1; −2 1 6; 5 0 2].
A + A′ = [6 2 4; 2 2 6; 4 6 4], so P = ½(A + A′) = [3 1 2; 1 1 3; 2 3 2]; P′ = P.
A − A′ = [0 −6 6; 6 0 −6; −6 6 0], so Q = ½(A − A′) = [0 −3 3; 3 0 −3; −3 3 0]; Q′ = −Q.
P + Q = [3 −2 5; 4 1 0; −1 6 2] = A. ✓

**15.** Prove that if A is a symmetric matrix and B is any matrix of the same order, then B′AB is symmetric. What can you say about B′AB if A is skew-symmetric?

**Solution.** Using the reversal rule for three matrices, (B′AB)′ = B′A′(B′)′ = B′A′B.
If A is symmetric, A′ = A, so (B′AB)′ = B′AB: B′AB is symmetric.
If A is skew-symmetric, A′ = −A, so (B′AB)′ = B′(−A)B = −B′AB: B′AB is skew-symmetric.

**16.** If A and B are symmetric matrices of the same order, show that AB − BA is skew-symmetric, and that AB is symmetric if and only if AB = BA.

**Solution.** A′ = A and B′ = B.
(AB − BA)′ = (AB)′ − (BA)′ = B′A′ − A′B′ = BA − AB = −(AB − BA). So AB − BA is skew-symmetric.
(AB)′ = B′A′ = BA. Hence AB is symmetric ⇔ (AB)′ = AB ⇔ BA = AB.

**17.** If A = [2 0; 1 3] and B = [1 −1; 2 4], find AB and BA. Is AB = BA?

**Solution.** Both are 2 × 2, so AB and BA are both defined and 2 × 2.
AB = [2·1 + 0·2 2·(−1) + 0·4; 1·1 + 3·2 1·(−1) + 3·4] = [2 −2; 7 11].
BA = [1·2 + (−1)·1 1·0 + (−1)·3; 2·2 + 4·1 2·0 + 4·3] = [1 −3; 8 12].
AB ≠ BA: matrix multiplication is not commutative.

**18.** Find X and Y if X + 2Y = [5 −4; 3 4] and 2X − Y = [5 2; −4 3].

**Solution.** Multiply the second equation by 2: 4X − 2Y = [10 4; −8 6]. Add it to the first: 5X = [15 0; −5 10], so X = [3 0; −1 2].
Then 2Y = [5 −4; 3 4] − X = [2 −4; 4 2], so Y = [1 −2; 2 1].
Check: 2X − Y = [6 − 1 0 + 2; −2 − 2 4 − 1] = [5 2; −4 3]. ✓

**19.** If A = [3 1; −1 2], show that A² − 5A + 7I = O.

**Solution.** A² = [9 − 1 3 + 2; −3 − 2 −1 + 4] = [8 5; −5 3].
−5A = [−15 −5; 5 −10], 7I = [7 0; 0 7].
A² − 5A + 7I = [8 − 15 + 7 5 − 5 + 0; −5 + 5 + 0 3 − 10 + 7] = [0 0; 0 0] = O. ✓

**20.** Find x if [x 1][1 0; −2 0][x; 1] = O.

**Solution.** First product (1 × 2)(2 × 2) = 1 × 2: [x·1 + 1·(−2) x·0 + 1·0] = [x − 2 0].
Then (1 × 2)(2 × 1) = 1 × 1: [(x − 2)x + 0·1] = [x² − 2x].
So x² − 2x = 0, x(x − 2) = 0, x = 0 or x = 2.

**21.** A trust fund has ₹60,000, with ₹25,000 invested at 5% and ₹35,000 at 7% simple interest per year. Using matrix multiplication, find the annual interest.

**Solution.** Investment matrix [25000 35000], rate matrix [0.05; 0.07].
Interest = [25000 × 0.05 + 35000 × 0.07] = [1250 + 2450] = [3700]. The annual interest is ₹3,700.

**22.** Three shops S₁, S₂, S₃ sell pens, notebooks and bags. Units sold: S₁: 10, 20, 5; S₂: 15, 10, 8; S₃: 12, 25, 4. A pen costs ₹20, a notebook ₹50 and a bag ₹400. Find the sales revenue of each shop and the total, using matrices.

**Solution.** Q = [10 20 5; 15 10 8; 12 25 4] (3 × 3, items as columns), P = [20; 50; 400] (3 × 1).
QP = [200 + 1000 + 2000; 300 + 500 + 3200; 240 + 1250 + 1600] = [3200; 4000; 3090].
Revenues: S₁ ₹3,200, S₂ ₹4,000, S₃ ₹3,090; total ₹10,290.

**23.** If A = [2 −4; 1 −2], show that A² = O. What does this show about the rule "x² = 0 implies x = 0"?

**Solution.** A² = [2·2 + (−4)·1 2·(−4) + (−4)(−2); 1·2 + (−2)·1 1·(−4) + (−2)(−2)] = [4 − 4 −8 + 8; 2 − 2 −4 + 4] = [0 0; 0 0] = O.
A is not the zero matrix, yet A² = O. So the rule "x² = 0 ⇒ x = 0", true for real numbers, fails for matrices; this is a special case of AB = O with A, B ≠ O (here B = A).

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** A bakery has two outlets. In a week Outlet 1 sold 30 cakes, 50 pastries and 80 cookies, and Outlet 2 sold 20 cakes, 60 pastries and 100 cookies. Selling prices are ₹400, ₹60 and ₹15, and costs are ₹250, ₹35 and ₹9 per item. Using a single matrix product, find the profit of each outlet.

::: solve
Step: Quantity matrix Q = [30 50 80; 20 60 100], order 2 × 3, items as columns.
Step: Profit per item = S − C = [400 − 250; 60 − 35; 15 − 9] = [150; 25; 6], order 3 × 1.
Step: Q(S − C) is (2 × 3)(3 × 1) = 2 × 1: row 1 gives 4500 + 1250 + 480 = 6230.
Step: Row 2 gives 3000 + 1500 + 600 = 5100. So the profits are ₹6,230 and ₹5,100.
Answer: Let Q = [30 50 80; 20 60 100] be the quantity matrix with outlets as rows and items as columns. The profit per item is S − C = [150; 25; 6]. Since Profit = QS − QC = Q(S − C) by the distributive law, Q(S − C) = [30 × 150 + 50 × 25 + 80 × 6; 20 × 150 + 60 × 25 + 100 × 6] = [4500 + 1250 + 480; 3000 + 1500 + 600] = [6230; 5100]. Hence Outlet 1 makes a weekly profit of ₹6,230 and Outlet 2 makes ₹5,100.
:::

**Q2.** For A = [1 1; 0 2] and B = [0 1; 1 0], show that (A + B)(A − B) ≠ A² − B². Explain why, and give the correct expansion.

::: solve
Step: A + B = [1 2; 1 2] and A − B = [1 0; −1 2], so (A + B)(A − B) = [−1 4; −1 4].
Step: A² = [1 3; 0 4], B² = [1 0; 0 1] = I, so A² − B² = [0 3; 0 3], which is different.
Step: Expanding, (A + B)(A − B) = A² − AB + BA − B²; the middle terms cancel only if AB = BA.
Step: Here AB = [1 1; 2 0] and BA = [0 2; 1 1], so AB ≠ BA and the identity fails.
Answer: Here A + B = [1 2; 1 2] and A − B = [1 0; −1 2], so (A + B)(A − B) = [−1 4; −1 4]. But A² = [1 3; 0 4] and B² = I, so A² − B² = [0 3; 0 3], which is different. The reason is that matrix multiplication is not commutative: (A + B)(A − B) = A² − AB + BA − B², and −AB + BA vanishes only when AB = BA. Here AB = [1 1; 2 0] and BA = [0 2; 1 1], so A² − AB + BA − B² = [0 3; 0 3] + [−1 1; −1 1] = [−1 4; −1 4], as found.
:::

### Long answer question (5 marks)

**Q3.** Prove that every square matrix can be expressed, in exactly one way, as the sum of a symmetric matrix and a skew-symmetric matrix. Hence express A = [2 4 −6; 7 3 5; 1 −2 4] in this form.

::: solve
Step: Write A = ½(A + A′) + ½(A − A′) = P + Q; the sum is clearly A.
Step: P′ = ½(A′ + A) = P, so P is symmetric; Q′ = ½(A′ − A) = −Q, so Q is skew-symmetric.
Step: Uniqueness: if A = R + S (R symmetric, S skew), then A′ = R − S, so R = ½(A + A′) = P and S = ½(A − A′) = Q.
Step: For the given A, A′ = [2 7 1; 4 3 −2; −6 5 4]; find A + A′ and A − A′.
Step: P = [2 11/2 −5/2; 11/2 3 3/2; −5/2 3/2 4], Q = [0 −3/2 −7/2; 3/2 0 7/2; 7/2 −7/2 0]; check P + Q = A.
Answer: Let A be any square matrix and let P = ½(A + A′) and Q = ½(A − A′). Then P + Q = ½A + ½A′ + ½A − ½A′ = A. Using (A′)′ = A and (X ± Y)′ = X′ ± Y′, we get P′ = ½(A′ + A) = P, so P is symmetric, and Q′ = ½(A′ − A) = −Q, so Q is skew-symmetric. Thus every square matrix is the sum of a symmetric and a skew-symmetric matrix.
Answer: For uniqueness, suppose A = R + S where R′ = R and S′ = −S. Taking the transpose, A′ = R − S. Adding the two equations gives 2R = A + A′, so R = P; subtracting gives 2S = A − A′, so S = Q. Hence the expression is unique. For the given matrix, A′ = [2 7 1; 4 3 −2; −6 5 4], so A + A′ = [4 11 −5; 11 6 3; −5 3 8] and A − A′ = [0 −3 −7; 3 0 7; 7 −7 0]. Halving, P = [2 11/2 −5/2; 11/2 3 3/2; −5/2 3/2 4] and Q = [0 −3/2 −7/2; 3/2 0 7/2; 7/2 −7/2 0].
Answer: P is symmetric because its mirror elements match (11/2, −5/2 and 3/2 appear in mirror positions), and Q is skew-symmetric because its diagonal is zero and each mirror pair has opposite signs. Adding them: first row 2 + 0 = 2, 11/2 − 3/2 = 4, −5/2 − 7/2 = −6; second row 11/2 + 3/2 = 7, 3 + 0 = 3, 3/2 + 7/2 = 5; third row −5/2 + 7/2 = 1, 3/2 − 7/2 = −2, 4 + 0 = 4. This is exactly A, so A = P + Q is the required unique expression.
:::

## Practice questions

**1.** (1 mark) If A is of order 3 × 2 and B is of order 2 × 4, what is the order of AB? Is BA defined?

**2.** (1 mark) A is a skew-symmetric matrix of order 3 with a₁₃ = 5. Write a₃₁ and a₂₂.

**3.** (1 mark) Find x and y if [x + 3 4; y − 2 x] = [5 4; 0 2].

**4.** (2 marks) Construct a 2 × 3 matrix A = [aᵢⱼ] with aᵢⱼ = 3i − 2j.

**5.** (2 marks) If A = [4 1; −2 3] and B = [2 5; −4 3], find X such that 2A − 3X = B.

**6.** (3 marks) If A = [1 2; 2 1], show that A² − 2A − 3I = O. Hence find A³ without multiplying three matrices directly.

**7.** (3 marks) For A = [1 −1 2; 0 3 1] and B = [2 0; 1 −1; 3 4], verify that (AB)′ = B′A′.

**8.** (3 marks) Give an example of two non-zero 2 × 2 matrices whose product is the zero matrix. What does this tell us about cancelling in matrix equations?

**9.** (5 marks) Express B = [5 −1 2; 3 0 −4; 6 1 7] as the sum of a symmetric and a skew-symmetric matrix, and verify your answer. Also prove that the diagonal elements of any skew-symmetric matrix are zero.

**10.** (Case-based, 4 marks) A farmers' cooperative runs three depots D₁, D₂, D₃. Last month the quintals sold were: D₁: 40 rice, 30 wheat, 10 pulses; D₂: 25 rice, 50 wheat, 20 pulses; D₃: 35 rice, 20 wheat, 15 pulses. The selling prices are ₹2,200, ₹2,400 and ₹6,000 per quintal of rice, wheat and pulses.
(i) Write the quantity matrix Q (depots as rows) and the price matrix P. What is the order of QP? (1 mark)
(ii) Find the revenue of each depot using matrix multiplication. (2 marks)
(iii) If all prices rise by 10%, find the new total revenue of the cooperative, using scalar multiplication. (1 mark)

### Answers

**1.** (3 × 2)(2 × 4): inner numbers 2 = 2, so AB is defined and is 3 × 4. BA is (2 × 4)(3 × 2): inner numbers 4 ≠ 3, so BA is not defined.

**2.** a₃₁ = −a₁₃ = −5, and a₂₂ = 0 (diagonal elements of a skew-symmetric matrix are zero).

**3.** x + 3 = 5 gives x = 2, which agrees with a₂₂: x = 2. y − 2 = 0 gives y = 2.

**4.** Row 1: 3 − 2 = 1, 3 − 4 = −1, 3 − 6 = −3; row 2: 6 − 2 = 4, 6 − 4 = 2, 6 − 6 = 0. A = [1 −1 −3; 4 2 0].

**5.** 3X = 2A − B = [8 2; −4 6] − [2 5; −4 3] = [6 −3; 0 3], so X = [2 −1; 0 1]. Check: 2A − 3X = [8 − 6 2 + 3; −4 − 0 6 − 3] = [2 5; −4 3] = B.

**6.** A² = [1 + 4 2 + 2; 2 + 2 4 + 1] = [5 4; 4 5]. A² − 2A − 3I = [5 − 2 − 3 4 − 4; 4 − 4 5 − 2 − 3] = O.
So A² = 2A + 3I. Multiplying by A: A³ = 2A² + 3A = 2(2A + 3I) + 3A = 7A + 6I = [7 + 6 14; 14 7 + 6] = [13 14; 14 13]. (Direct check: A²A = [5 + 8 10 + 4; 4 + 10 8 + 5] = [13 14; 14 13].)

**7.** A is 2 × 3 and B is 3 × 2, so AB is 2 × 2:
AB = [2 − 1 + 6 0 + 1 + 8; 0 + 3 + 3 0 − 3 + 4] = [7 9; 6 1], so (AB)′ = [7 6; 9 1].
B′ = [2 1 3; 0 −1 4], A′ = [1 0; −1 3; 2 1].
B′A′ = [2 − 1 + 6 0 + 3 + 3; 0 + 1 + 8 0 − 3 + 4] = [7 6; 9 1] = (AB)′. ✓

**8.** Take A = [2 −2; −1 1] and B = [1 1; 1 1]. Both are non-zero, but AB = [2 − 2 2 − 2; −1 + 1 −1 + 1] = O. So, unlike real numbers, AB = O does not force A = O or B = O. Consequently we cannot "cancel" a matrix: AB = AC does not imply B = C (for example A = [1 2; 2 4], B = [3 1; 0 2], C = [1 −1; 1 3] give AB = AC = [3 5; 6 10] though B ≠ C).

**9.** B′ = [5 3 6; −1 0 1; 2 −4 7].
B + B′ = [10 2 8; 2 0 −3; 8 −3 14], P = ½(B + B′) = [5 1 4; 1 0 −3/2; 4 −3/2 7], symmetric (P′ = P).
B − B′ = [0 −4 −4; 4 0 −5; 4 5 0], Q = ½(B − B′) = [0 −2 −2; 2 0 −5/2; 2 5/2 0], skew-symmetric (Q′ = −Q).
Check: row 1: 5 + 0 = 5, 1 − 2 = −1, 4 − 2 = 2; row 2: 1 + 2 = 3, 0 + 0 = 0, −3/2 − 5/2 = −4; row 3: 4 + 2 = 6, −3/2 + 5/2 = 1, 7 + 0 = 7. So P + Q = B. ✓
Proof: if A = [aᵢⱼ] is skew-symmetric, aᵢⱼ = −aⱼᵢ for all i, j. Putting j = i, aᵢᵢ = −aᵢᵢ, so 2aᵢᵢ = 0 and aᵢᵢ = 0 for every i.

**10.** (i) Q = [40 30 10; 25 50 20; 35 20 15] (3 × 3), P = [2200; 2400; 6000] (3 × 1); QP is (3 × 3)(3 × 1) = 3 × 1.
(ii) QP = [40 × 2200 + 30 × 2400 + 10 × 6000; 25 × 2200 + 50 × 2400 + 20 × 6000; 35 × 2200 + 20 × 2400 + 15 × 6000] = [88000 + 72000 + 60000; 55000 + 120000 + 120000; 77000 + 48000 + 90000] = [220000; 295000; 215000]. Revenues: D₁ ₹2,20,000, D₂ ₹2,95,000, D₃ ₹2,15,000 (total ₹7,30,000).
(iii) New prices = 1.1P = [2420; 2640; 6600], so new revenues Q(1.1P) = 1.1(QP) = [242000; 324500; 236500]. New total = 242000 + 324500 + 236500 = ₹8,03,000 (that is, 1.1 × 7,30,000).
