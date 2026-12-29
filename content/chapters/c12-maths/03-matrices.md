---
title: Matrices
chapter: 3
summary: What a matrix is, its order and notation, the types of matrices (row, column, square, diagonal, scalar, identity, zero), equality of matrices, addition, scalar multiplication and multiplication of matrices with their properties, non-commutativity and zero products, transpose, symmetric and skew symmetric matrices, and invertible matrices with the uniqueness of the inverse. NCERT Class 12 Mathematics, Chapter 3, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Mathematics Part I, Class 12, Chapter 3, current rationalised book), in book order:

- ✅ 3.1 Introduction · why matrices are useful · uses in business, science, genetics, economics, cryptography and computer graphics
- ✅ 3.2 Matrix · Radha, Fatima and Simran's notebooks and pens · definition, elements, rows and columns · Example 1 (workers in three factories)
- ✅ 3.2.1 Order of a matrix · m × n matrix, general form A = [aᵢⱼ]ₘₓₙ · points and the quadrilateral ABCD as matrices · Examples 2–3
- ✅ 3.3 Types of Matrices · (i) column (ii) row (iii) square, diagonal elements (iv) diagonal (v) scalar (vi) identity (vii) zero matrix
- ✅ 3.3.1 Equality of matrices · Examples 4–5
- ✅ 3.4 Operations on Matrices · 3.4.1 Addition (Fatima's factories) · Example 6 · 3.4.2 Multiplication of a matrix by a scalar, negative and difference of matrices · Example 7 · 3.4.3 Properties of matrix addition · 3.4.4 Properties of scalar multiplication · Examples 8–11 · 3.4.5 Multiplication of matrices (Meera and Nadeem) · Example 12 · non-commutativity: Examples 13–14 · zero matrix as a product of non-zero matrices: Example 15 · 3.4.6 Properties of multiplication · Examples 16–19
- ✅ 3.5 Transpose of a Matrix · 3.5.1 Properties of transpose · Examples 20–21
- ✅ 3.6 Symmetric and Skew Symmetric Matrices · diagonal of a skew symmetric matrix · Theorem 1 and Theorem 2 with proofs · Example 22
- ✅ 3.7 Invertible Matrices · definition and notes · Theorem 3 (uniqueness of inverse) and Theorem 4 ((AB)⁻¹ = B⁻¹A⁻¹) with proofs
- ✅ Miscellaneous Examples 23–25
- ✅ Summary
- ✅ All NCERT exercise questions solved (Exercise 3.1, 3.2, 3.3, 3.4 and the Miscellaneous Exercise on Chapter 3)

> **CBSE 2026-27:** This chapter is part of **Unit II Algebra**, which carries **10 marks** for Chapters 3 and 4 together. The syllabus covers: concept, notation, order, equality and types of matrices, zero and identity matrices, transpose, symmetric and skew symmetric matrices; addition, multiplication and scalar multiplication with their simple properties; **non-commutativity** of multiplication and **non-zero matrices whose product is the zero matrix** (only for square matrices of order 2); invertible matrices and the **proof of uniqueness of the inverse**, if it exists. All matrices have real entries. **Elementary row and column operations** and finding the inverse **by elementary operations** were removed from the book in the 2023 rationalisation and are not examined (the inverse is now found using determinants, in Chapter 4).

## 3.1 Introduction

Many pieces of information come naturally as **tables** of numbers: marks of students in several subjects, sales of several items in several shops, costs of several goods in several markets. A **matrix** is simply such a table, written in a compact, standard way so that we can calculate with it.

Matrices are one of the most powerful tools in mathematics:

- They give a short, tidy way of writing a **system of linear equations**, and they make solving such systems much simpler than the elimination methods of earlier classes (you will see this in Chapter 4).
- They are used for storing and handling data in **business and economics** (sales, costs, budgets), in **physics and engineering**, in **genetics**, in **population studies**, in **cryptography** (coding and decoding secret messages) and in **computer graphics** (stretching, rotating and moving pictures on a screen).

In this chapter we learn what a matrix is, the different kinds of matrices, and the **algebra of matrices**: how to add, subtract and multiply them, how to take a transpose, and what it means for a matrix to have an inverse.

## 3.2 Matrix

Suppose Radha has 15 notebooks. We can record this as [15], meaning "the number of notebooks Radha has is 15". If she also has 6 pens, we can write [15  6], with the understanding that the first entry counts notebooks and the second counts pens.

Now suppose her friends also tell us what they have:

| | Notebooks | Pens |
|---|---|---|
| Radha | 15 | 6 |
| Fatima | 10 | 2 |
| Simran | 13 | 5 |

Keeping only the numbers, in the same positions, we get

```
[ 15   6 ]
[ 10   2 ]
[ 13   5 ]
```

Here the first **row** is Radha's, the second Fatima's and the third Simran's; the first **column** gives notebooks and the second gives pens. We could equally put the friends in columns and the items in rows:

```
           Radha  Fatima  Simran
Notebooks [ 15     10      13 ]
Pens      [  6      2       5 ]
```

Both arrangements carry the same information. Such arrangements are called **matrices**.

**Definition 1.** A **matrix** is an ordered rectangular array of numbers or functions. The numbers or functions are called the **elements** or **entries** of the matrix.

- Matrices are denoted by **capital letters** A, B, C, …
- The horizontal lines of elements are the **rows**; the vertical lines are the **columns**.
- Entries can be real numbers, or functions. For example

```
A = [ 2   5 ]        B = [ 2.5   3   −1/2 ]
    [ 0  √5 ]            [ 3.5  −1     2  ]
    [ 3   6 ]            [ √3    5    5/7 ]

C = [ 1 + x      x³        3   ]
    [ cos x   sin x + 2  tan x ]
```

  A has 3 rows and 2 columns, B has 3 rows and 3 columns, and C has 2 rows and 3 columns. (In this chapter we work only with **real** entries.)

**Example 1.** The numbers of workers in three factories I, II and III are given below.

| | Factory I | Factory II | Factory III |
|---|---|---|---|
| Men workers | 30 | 25 | 27 |
| Women workers | 25 | 31 | 26 |

Write this as a 3 × 2 matrix. What does the entry in the third row and second column mean?

*Solution.* For a 3 × 2 matrix we need 3 rows, so let each row be a factory and each column a type of worker (first column men, second column women):

```
A = [ 30  25 ]
    [ 25  31 ]
    [ 27  26 ]
```

The entry in the third row and second column is **26**: the number of **women workers in factory III**.

### 3.2.1 Order of a matrix

A matrix with **m rows and n columns** is called a matrix of **order m × n** (read "m by n"), or simply an **m × n matrix**. It has **mn elements**. In Example 1, A is a 3 × 2 matrix with 3 × 2 = 6 elements.

**General form.** The element in the **i-th row and j-th column** is written **aᵢⱼ** (i is the row number, j is the column number). An m × n matrix looks like

```
A = [ a₁₁  a₁₂  a₁₃  …  a₁ⱼ  …  a₁ₙ ]
    [ a₂₁  a₂₂  a₂₃  …  a₂ⱼ  …  a₂ₙ ]
    [  ⋮                              ]
    [ aᵢ₁  aᵢ₂  aᵢ₃  …  aᵢⱼ  …  aᵢₙ ]
    [  ⋮                              ]
    [ aₘ₁  aₘ₂  aₘ₃  …  aₘⱼ  …  aₘₙ ]
```

and we write it briefly as **A = [aᵢⱼ]ₘₓₙ**, 1 ≤ i ≤ m, 1 ≤ j ≤ n, i, j ∈ ℕ. So the i-th row is aᵢ₁, aᵢ₂, …, aᵢₙ and the j-th column is a₁ⱼ, a₂ⱼ, …, aₘⱼ.

For example, in

```
A = [ 2   5 ]
    [ 0  √5 ]
    [ 3   6 ]
```

a₁₂ = 5, a₂₂ = √5 and a₃₁ = 3.

**Points and figures as matrices.** A point (x, y) of the plane can be written as a row matrix [x  y] or a column matrix with entries x and y. So a figure with straight sides can be stored as a matrix of its vertices. For the quadrilateral ABCD with A(1, 0), B(3, 2), C(1, 3), D(−1, 2):

```
X = [ 1  3  1  −1 ]         Y = [  1  0 ]
    [ 0  2  3   2 ]             [  3  2 ]
                                [  1  3 ]
                                [ −1  2 ]
```

X (order 2 × 4) has one **column** per vertex; Y (order 4 × 2) has one **row** per vertex.

![Quadrilateral ABCD with vertices A(1, 0), B(3, 2), C(1, 3), D(−1, 2) on a grid, and the 2 × 4 matrix whose columns are the coordinates of A, B, C and D](diagrams/c12-maths/ch03-quadrilateral-matrix.svg)

The same idea lets matrices describe changes in a picture (moving, rotating or stretching it), which is how computer graphics works.

**Example 2.** If a matrix has 8 elements, what are its possible orders?

*Solution.* An m × n matrix has mn elements, so we need all ordered pairs of natural numbers with m × n = 8: (1, 8), (8, 1), (4, 2), (2, 4). The possible orders are **1 × 8, 8 × 1, 4 × 2 and 2 × 4**.

**Example 3.** Construct a 3 × 2 matrix whose elements are aᵢⱼ = ½|i − 3j|.

*Solution.* A 3 × 2 matrix has i = 1, 2, 3 and j = 1, 2.

- a₁₁ = ½|1 − 3| = 1, a₁₂ = ½|1 − 6| = 5/2
- a₂₁ = ½|2 − 3| = 1/2, a₂₂ = ½|2 − 6| = 2
- a₃₁ = ½|3 − 3| = 0, a₃₂ = ½|3 − 6| = 3/2

```
A = [  1   5/2 ]
    [ 1/2   2  ]
    [  0   3/2 ]
```

## 3.3 Types of Matrices

![Nested boxes: every identity matrix is scalar, every scalar matrix is diagonal, every diagonal matrix is square; row, column and zero matrices shown separately with examples](diagrams/c12-maths/ch03-matrix-types.svg)

**(i) Column matrix.** A matrix with **only one column** is a column matrix. A = [aᵢⱼ]ₘₓ₁ is a column matrix of order m × 1. For example,

```
A = [  0  ]
    [ √3  ]
    [ −1  ]
    [ 1/2 ]
```

is a column matrix of order 4 × 1.

**(ii) Row matrix.** A matrix with **only one row** is a row matrix. B = [bᵢⱼ]₁ₓₙ is a row matrix of order 1 × n. For example, B = [−1/2  √5  2  3] is of order 1 × 4.

**(iii) Square matrix.** A matrix with the **same number of rows and columns** (m = n) is a square matrix; an n × n matrix is called a square matrix **of order n**. For example,

```
A = [  3    −1    0 ]
    [ 3/2  3√2    1 ]
    [  4     3   −1 ]
```

is a square matrix of order 3.

In a square matrix A = [aᵢⱼ] of order n, the elements a₁₁, a₂₂, …, aₙₙ (those with i = j) are its **diagonal elements**, and they lie along the **principal (leading) diagonal**. In the matrix above, the diagonal elements are 3, 3√2 and −1.

**(iv) Diagonal matrix.** A square matrix B = [bᵢⱼ]ₙₓₙ is a diagonal matrix if **all its non-diagonal elements are zero**, that is, bᵢⱼ = 0 whenever i ≠ j. For example,

```
A = [4]       B = [ −1  0 ]       C = [ −1.1  0  0 ]
                  [  0  2 ]           [   0   2  0 ]
                                      [   0   0  3 ]
```

are diagonal matrices of orders 1, 2 and 3. (A diagonal element itself may be zero.)

**(v) Scalar matrix.** A diagonal matrix whose **diagonal elements are all equal** is a scalar matrix: B = [bᵢⱼ]ₙₓₙ with bᵢⱼ = 0 for i ≠ j and bᵢⱼ = k for i = j, for some constant k. For example,

```
A = [3]       B = [ −1   0 ]       C = [ √3   0   0 ]
                  [  0  −1 ]           [  0  √3   0 ]
                                       [  0   0  √3 ]
```

are scalar matrices of orders 1, 2 and 3.

**(vi) Identity matrix.** A square matrix in which **every diagonal element is 1 and every other element is 0** is an identity matrix. So A = [aᵢⱼ]ₙₓₙ is the identity matrix if aᵢⱼ = 1 when i = j and aᵢⱼ = 0 when i ≠ j. The identity matrix of order n is written **Iₙ**, or simply **I** when the order is clear.

```
I₁ = [1]      I₂ = [ 1  0 ]      I₃ = [ 1  0  0 ]
                   [ 0  1 ]           [ 0  1  0 ]
                                      [ 0  0  1 ]
```

A scalar matrix is an identity matrix exactly when k = 1. Note that **every identity matrix is a scalar matrix, but not every scalar matrix is an identity matrix**.

**(vii) Zero matrix.** A matrix (of any order) in which **all the elements are zero** is a zero matrix or **null matrix**, written **O**. Its order is usually clear from the context. For example, [0], [0 0; 0 0] (2 × 2), [0 0 0; 0 0 0] (2 × 3) and [0 0] (1 × 2) are zero matrices.

### 3.3.1 Equality of matrices

**Definition 2.** Two matrices A = [aᵢⱼ] and B = [bᵢⱼ] are **equal** if

(i) they are of the **same order**, and

(ii) each element of A equals the **corresponding** element of B, that is, aᵢⱼ = bᵢⱼ for all i and j.

We then write A = B. For example, [2 3; 0 1] and [2 3; 0 1] are equal, but [3 2; 0 1] and [2 3; 0 1] are not (the entries are in different places), and a 2 × 2 matrix can never equal a 2 × 3 matrix.

Equality of matrices is very useful: **one matrix equation gives as many ordinary equations as there are entries**. For instance, if

```
[ x  y ]  =  [ −1.5   0 ]
[ z  a ]     [   2   √6 ]
[ b  c ]     [   3    2 ]
```

then x = −1.5, y = 0, z = 2, a = √6, b = 3 and c = 2.

**Example 4.** If

```
[ x + 3     z + 4     2y − 7 ]     [  0     6     3y − 2 ]
[  −6       a − 1       0    ]  =  [ −6    −3     2c + 2 ]
[ b − 3      −21        0    ]     [ 2b + 4  −21     0   ]
```

find a, b, c, x, y and z.

*Solution.* The matrices have the same order, so corresponding entries are equal:

- x + 3 = 0 ⇒ **x = −3**
- z + 4 = 6 ⇒ **z = 2**
- 2y − 7 = 3y − 2 ⇒ **y = −5**
- a − 1 = −3 ⇒ **a = −2**
- 0 = 2c + 2 ⇒ **c = −1**
- b − 3 = 2b + 4 ⇒ **b = −7**

**Example 5.** Find a, b, c and d from

```
[ 2a + b    a − 2b ]  =  [  4   −3 ]
[ 5c − d    4c + 3d ]    [ 11   24 ]
```

*Solution.* Equating corresponding entries:

2a + b = 4, a − 2b = −3, 5c − d = 11, 4c + 3d = 24.

From the first two: b = 4 − 2a, so a − 8 + 4a = −3, 5a = 5, **a = 1**, and **b = 2**.

From the last two: d = 5c − 11, so 4c + 15c − 33 = 24, 19c = 57, **c = 3**, and **d = 4**.

## 3.4 Operations on Matrices

### 3.4.1 Addition of matrices

Fatima runs two factories, at places A and B. Each makes shoes for boys and for girls, in three price categories 1, 2 and 3. The production in each factory is:

```
Factory A:      Boys  Girls           Factory B:      Boys  Girls
Category 1    [  80    60  ]          Category 1    [  90    50  ]
Category 2    [  75    65  ]          Category 2    [  70    55  ]
Category 3    [  90    85  ]          Category 3    [  75    75  ]
```

To find the total production in each category for boys and for girls, we simply add the **corresponding** numbers:

```
             Boys          Girls
Category 1 [ 80 + 90      60 + 50 ]   [ 170  110 ]
Category 2 [ 75 + 70      65 + 55 ] = [ 145  120 ]
Category 3 [ 90 + 75      85 + 75 ]   [ 165  160 ]
```

This is the sum of the two matrices.

**Definition.** If A = [aᵢⱼ] and B = [bᵢⱼ] are two matrices of the **same order m × n**, their **sum** A + B is the m × n matrix C = [cᵢⱼ] with **cᵢⱼ = aᵢⱼ + bᵢⱼ** for all i, j.

For example, if A = [a₁₁ a₁₂ a₁₃; a₂₁ a₂₂ a₂₃] and B = [b₁₁ b₁₂ b₁₃; b₂₁ b₂₂ b₂₃] are 2 × 3 matrices, then A + B = [a₁₁ + b₁₁  a₁₂ + b₁₂  a₁₃ + b₁₃; a₂₁ + b₂₁  a₂₂ + b₂₂  a₂₃ + b₂₃].

> **Important:** The sum is defined **only for matrices of the same order**. If A is 2 × 2 and B is 2 × 3, A + B is not defined.

**Example 6.** Given

```
A = [ √3  1  −1 ]        B = [  2  √5   1  ]
    [  2  3   0 ]            [ −2   3  1/2 ]
```

find A + B.

*Solution.* Both are 2 × 3, so the sum is defined. Adding corresponding entries:

```
A + B = [ √3 + 2   1 + √5   −1 + 1 ]   [ 2 + √3   1 + √5    0  ]
        [ 2 − 2     3 + 3   0 + 1/2 ] = [   0        6      1/2 ]
```

### 3.4.2 Multiplication of a matrix by a scalar

Suppose Fatima **doubles** the production in every category at factory A. The new production matrix is obtained by multiplying every entry by 2:

```
2 × [ 80  60 ]   [ 160  120 ]
    [ 75  65 ] = [ 150  130 ]
    [ 90  85 ]   [ 180  170 ]
```

**Definition.** If A = [aᵢⱼ]ₘₓₙ and k is a scalar (a number), then **kA** is the matrix obtained by **multiplying every element of A by k**: kA = [k aᵢⱼ]ₘₓₙ. It has the same order as A.

For example, if A = [3 1 1.5; √5 7 −3; 2 0 5], then 3A = [9 3 4.5; 3√5 21 −9; 6 0 15].

**Negative of a matrix.** The negative of A is **−A = (−1)A**: every entry changes sign. For example, if A = [3 1; −5 x], then −A = [−3 −1; 5 −x].

**Difference of matrices.** If A = [aᵢⱼ] and B = [bᵢⱼ] have the same order, **A − B = A + (−1)B**, so A − B = [aᵢⱼ − bᵢⱼ]: subtract corresponding entries. For example, if A = [1 2 3; 2 3 1] and B = [3 −1 3; −1 0 2], then A − B = [−2 3 0; 3 3 −1].

**Example 7.** If A = [1 2 3; 2 3 1] and B = [3 −1 3; −1 0 2], find 2A − B.

*Solution.*

```
2A − B = [ 2  4  6 ] − [  3  −1  3 ]   [ 2 − 3    4 + 1   6 − 3 ]   [ −1  5  3 ]
         [ 4  6  2 ]   [ −1   0  2 ] = [ 4 + 1    6 − 0   2 − 2 ] = [  5  6  0 ]
```

### 3.4.3 Properties of matrix addition

Let A = [aᵢⱼ], B = [bᵢⱼ] and C = [cᵢⱼ] be matrices of the **same order m × n**. Each property follows from the matching property of real numbers, applied entry by entry.

**(i) Commutative law: A + B = B + A.**

A + B = [aᵢⱼ + bᵢⱼ] = [bᵢⱼ + aᵢⱼ] (addition of numbers is commutative) = B + A.

**(ii) Associative law: (A + B) + C = A + (B + C).**

(A + B) + C = [(aᵢⱼ + bᵢⱼ) + cᵢⱼ] = [aᵢⱼ + (bᵢⱼ + cᵢⱼ)] = A + (B + C).

**(iii) Existence of additive identity.** The zero matrix O of order m × n satisfies **A + O = O + A = A**. So O is the **additive identity** for matrix addition.

**(iv) Existence of additive inverse.** For every A there is the matrix −A = [−aᵢⱼ] with **A + (−A) = (−A) + A = O**. So −A is the **additive inverse** (negative) of A.

### 3.4.4 Properties of scalar multiplication of a matrix

If A = [aᵢⱼ] and B = [bᵢⱼ] are matrices of the same order m × n, and k, l are scalars, then:

**(i) k(A + B) = kA + kB.**

k(A + B) = k[aᵢⱼ + bᵢⱼ] = [k(aᵢⱼ + bᵢⱼ)] = [k aᵢⱼ + k bᵢⱼ] = [k aᵢⱼ] + [k bᵢⱼ] = kA + kB.

**(ii) (k + l)A = kA + lA.**

(k + l)A = [(k + l)aᵢⱼ] = [k aᵢⱼ + l aᵢⱼ] = [k aᵢⱼ] + [l aᵢⱼ] = kA + lA.

**Example 8.** If A = [8 0; 4 −2; 3 6] and B = [2 −2; 4 2; −5 1], find the matrix X such that 2A + 3X = 5B.

*Solution.* Treat the matrix equation like an ordinary equation, using the properties above:

2A + 3X = 5B

(2A + 3X) + (−2A) = 5B − 2A, so 3X = 5B − 2A, and **X = (1/3)(5B − 2A)**.

```
5B − 2A = [  10  −10 ]   [ 16   0 ]   [  −6  −10 ]
          [  20   10 ] − [  8  −4 ] = [  12   14 ]
          [ −25    5 ]   [  6  12 ]   [ −31   −7 ]

X = (1/3) × [  −6  −10 ]   [   −2    −10/3 ]
            [  12   14 ] = [    4     14/3 ]
            [ −31   −7 ]   [ −31/3   −7/3  ]
```

**Example 9.** Find X and Y if

```
X + Y = [ 5  2 ]        X − Y = [ 3   6 ]
        [ 0  9 ]                [ 0  −1 ]
```

*Solution.* Adding the two equations: 2X = [8 8; 0 8], so

```
X = (1/2)[ 8  8 ]   [ 4  4 ]
         [ 0  8 ] = [ 0  4 ]
```

Subtracting the second equation from the first: 2Y = [5 − 3  2 − 6; 0 − 0  9 + 1] = [2 −4; 0 10], so

```
Y = [ 1  −2 ]
    [ 0   5 ]
```

Check: X + Y = [5 2; 0 9] ✔ and X − Y = [3 6; 0 −1] ✔.

**Example 10.** Find x and y from

```
2 [ x    5   ]  +  [ 3  −4 ]  =  [  7   6 ]
  [ 7  y − 3 ]     [ 1   2 ]     [ 15  14 ]
```

*Solution.* The left side is [2x + 3  10 − 4; 14 + 1  2y − 6 + 2] = [2x + 3  6; 15  2y − 4]. Equating with the right side:

2x + 3 = 7 ⇒ **x = 2**, and 2y − 4 = 14 ⇒ **y = 9**.

**Example 11.** Two farmers, Ramkishan and Gurcharan Singh, grow three varieties of rice: Basmati, Permal and Naura. Their sales (in ₹) in September and October are:

```
September (A):          Basmati   Permal   Naura
Ramkishan             [  10,000   20,000   30,000 ]
Gurcharan Singh       [  50,000   30,000   10,000 ]

October (B):            Basmati   Permal   Naura
Ramkishan             [   5,000   10,000    6,000 ]
Gurcharan Singh       [  20,000   10,000   10,000 ]
```

(i) Find the combined sales in September and October for each farmer in each variety.

(ii) Find the decrease in sales from September to October.

(iii) If both farmers receive a 2% profit on gross sales, find the profit for each farmer and each variety in October.

*Solution.*

(i) Combined sales = A + B:

```
            Basmati   Permal   Naura
Ramkishan [ 15,000   30,000   36,000 ]
Gurcharan [ 70,000   40,000   20,000 ]
```

(ii) Decrease in sales = A − B:

```
            Basmati   Permal   Naura
Ramkishan [  5,000   10,000   24,000 ]
Gurcharan [ 30,000   20,000        0 ]
```

(iii) 2% of B = (2/100) × B = 0.02 × B:

```
            Basmati   Permal   Naura
Ramkishan [  ₹100     ₹200     ₹120 ]
Gurcharan [  ₹400     ₹200     ₹200 ]
```

So in October Ramkishan earns profits of **₹100, ₹200 and ₹120** on Basmati, Permal and Naura, and Gurcharan Singh earns **₹400, ₹200 and ₹200**.

### 3.4.5 Multiplication of matrices

Meera and Nadeem are friends. Meera wants to buy 2 pens and 5 story books; Nadeem wants 8 pens and 10 story books. In a shop, a pen costs ₹5 and a story book costs ₹50. Their bills are:

Meera: 2 × 5 + 5 × 50 = ₹260; Nadeem: 8 × 5 + 10 × 50 = ₹540.

In matrix form:

```
Requirements   Prices (₹)     Money needed (₹)
[ 2   5 ]   ×  [  5 ]    =    [ 2 × 5 + 5 × 50  ]   [ 260 ]
[ 8  10 ]      [ 50 ]         [ 8 × 5 + 10 × 50 ] = [ 540 ]
```

If another shop charges ₹4 per pen and ₹40 per story book, we can put both price lists side by side as columns and do both calculations at once:

```
[ 2   5 ] × [  5   4 ]   [ 2 × 5 + 5 × 50    2 × 4 + 5 × 40  ]   [ 260  208 ]
[ 8  10 ]   [ 50  40 ] = [ 8 × 5 + 10 × 50   8 × 4 + 10 × 40 ] = [ 540  432 ]
```

Each entry of the answer is a **row of the first matrix multiplied entry by entry with a column of the second, and the products added**. This is how matrices are multiplied.

**Definition.** Let A = [aᵢⱼ] be an **m × n** matrix and B = [bⱼₖ] be an **n × p** matrix (the number of **columns of A equals the number of rows of B**). Then the **product AB** is the **m × p** matrix C = [cᵢₖ] with

**cᵢₖ = aᵢ₁b₁ₖ + aᵢ₂b₂ₖ + aᵢ₃b₃ₖ + … + aᵢₙbₙₖ = Σⱼ₌₁ⁿ aᵢⱼ bⱼₖ**

that is, the (i, k)-th entry of AB is found from the **i-th row of A** and the **k-th column of B**.

- If the number of columns of A is **not** equal to the number of rows of B, the product AB is **not defined**.
- Order rule: **(m × n)(n × p) = m × p**.

![Row 1 of A = [6 9; 2 3] and column 2 of B = [2 6 0; 7 9 8] are highlighted; their entry-by-entry products add to 6 × 6 + 9 × 9 = 117, the entry in row 1, column 2 of AB; orders (m × n)(n × p) = m × p](diagrams/c12-maths/ch03-row-by-column.svg)

For example, if C = [1 −1 2; 0 3 4] (2 × 3) and D = [2 7; −1 1; 5 −4] (3 × 2), then CD is 2 × 2:

```
CD = [ 1(2) + (−1)(−1) + 2(5)     1(7) + (−1)(1) + 2(−4) ]   [ 13  −2 ]
     [ 0(2) + 3(−1) + 4(5)        0(7) + 3(1) + 4(−4)    ] = [ 17 −13 ]
```

**Example 12.** Find AB if A = [6 9; 2 3] and B = [2 6 0; 7 9 8].

*Solution.* A is 2 × 2 and B is 2 × 3, so AB is defined and is 2 × 3.

```
AB = [ 6(2) + 9(7)   6(6) + 9(9)   6(0) + 9(8) ]   [ 75  117  72 ]
     [ 2(2) + 3(7)   2(6) + 3(9)   2(0) + 3(8) ] = [ 25   39  24 ]
```

Note that BA is **not** defined here, because B has 3 columns and A has 2 rows.

**Remark (non-commutativity).** For numbers, ab = ba. For matrices this fails in general:

- AB may be defined while BA is not (Example 12).
- Even if both AB and BA are defined, they may have **different orders**: if A is m × n and B is n × m, then AB is m × m and BA is n × n (Example 13).
- Even if both are defined and of the same order, they may be **unequal** (Example 14).

So **matrix multiplication is not commutative**: in general AB ≠ BA. (Some pairs do commute; for example, any two **diagonal matrices of the same order** satisfy AB = BA, and every square matrix commutes with I of its order.)

**Example 13.** If A = [1 −2 3; −4 2 5] and B = [2 3; 4 5; 2 1], find AB and BA. Show that AB ≠ BA.

*Solution.* A is 2 × 3 and B is 3 × 2, so AB (2 × 2) and BA (3 × 3) are both defined.

```
AB = [ 2 − 8 + 6        3 − 10 + 3  ]   [  0  −4 ]
     [ −8 + 8 + 10     −12 + 10 + 5 ] = [ 10   3 ]

BA = [ 2 − 12     −4 + 6    6 + 15 ]   [ −10   2  21 ]
     [ 4 − 20     −8 + 10  12 + 25 ] = [ −16   2  37 ]
     [ 2 − 4      −4 + 2    6 + 5  ]   [  −2  −2  11 ]
```

AB is 2 × 2 and BA is 3 × 3; matrices of different orders cannot be equal, so **AB ≠ BA**.

**Example 14.** If A = [1 0; 0 −1] and B = [0 1; 1 0], show that AB ≠ BA.

*Solution.*

```
AB = [ 1(0) + 0(1)     1(1) + 0(0)  ]   [  0  1 ]
     [ 0(0) + (−1)(1)  0(1) + (−1)0 ] = [ −1  0 ]

BA = [ 0(1) + 1(0)   0(0) + 1(−1) ]   [ 0  −1 ]
     [ 1(1) + 0(0)   1(0) + 0(−1) ] = [ 1   0 ]
```

Both are 2 × 2 but their entries differ, so **AB ≠ BA**.

**Zero matrix as the product of two non-zero matrices.** For real numbers, if ab = 0 then a = 0 or b = 0. For matrices this is **not** true: the product of two non-zero matrices can be the zero matrix.

**Example 15.** Find AB if A = [0 −1; 0 2] and B = [3 5; 0 0].

*Solution.*

```
AB = [ 0(3) + (−1)(0)   0(5) + (−1)(0) ]   [ 0  0 ]
     [ 0(3) + 2(0)      0(5) + 2(0)    ] = [ 0  0 ]
```

So **AB = O** although **A ≠ O and B ≠ O**. Hence, from AB = O we **cannot** conclude that A = O or B = O.

### 3.4.6 Properties of multiplication of matrices

Whenever the products involved are defined:

**1. Associative law:** (AB)C = A(BC).

**2. Distributive laws:** A(B + C) = AB + AC and (A + B)C = AC + BC.

**3. Existence of multiplicative identity:** for every square matrix A of order n, there is the identity matrix I of order n with **IA = AI = A**.

(Powers of a square matrix are then defined as A² = AA, A³ = A²A = AA², and so on; by the associative law the order of grouping does not matter.)

**Example 16.** If A = [1 1 −1; 2 0 3; 3 −1 2], B = [1 3; 0 2; −1 4] and C = [1 2 3 −4; 2 0 −2 1], find A(BC) and (AB)C and show that (AB)C = A(BC).

*Solution.* A is 3 × 3, B is 3 × 2 and C is 2 × 4.

```
AB = [ 1 + 0 + 1      3 + 2 − 4  ]   [  2   1 ]
     [ 2 + 0 − 3      6 + 0 + 12 ] = [ −1  18 ]
     [ 3 + 0 − 2      9 − 2 + 8  ]   [  1  15 ]

(AB)C = [  2   1 ] [ 1  2   3  −4 ]   [  4   4    4  −7 ]
        [ −1  18 ] [ 2  0  −2   1 ] = [ 35  −2  −39  22 ]
        [  1  15 ]                    [ 31   2  −27  11 ]
```

(For example, the first row: 2 + 2 = 4, 4 + 0 = 4, 6 − 2 = 4, −8 + 1 = −7.)

```
BC = [ 1 + 6     2 + 0   3 − 6    −4 + 3  ]   [ 7   2   −3  −1 ]
     [ 0 + 4     0 + 0   0 − 4     0 + 2  ] = [ 4   0   −4   2 ]
     [ −1 + 8   −2 + 0  −3 − 8     4 + 4  ]   [ 7  −2  −11   8 ]

A(BC) = [ 1  1  −1 ] [ 7   2   −3  −1 ]   [  4   4    4  −7 ]
        [ 2  0   3 ] [ 4   0   −4   2 ] = [ 35  −2  −39  22 ]
        [ 3 −1   2 ] [ 7  −2  −11   8 ]   [ 31   2  −27  11 ]
```

(First row: 7 + 4 − 7 = 4, 2 + 0 + 2 = 4, −3 − 4 + 11 = 4, −1 + 2 − 8 = −7.) Hence **(AB)C = A(BC)**.

**Example 17.** If

```
A = [  0   6   7 ]     B = [ 0  1  1 ]     C = [  2 ]
    [ −6   0   8 ]         [ 1  0  2 ]         [ −2 ]
    [  7  −8   0 ]         [ 1  2  0 ]         [  3 ]
```

calculate AC, BC and (A + B)C. Also verify that (A + B)C = AC + BC.

*Solution.*

```
A + B = [  0   7   8 ]
        [ −5   0  10 ]
        [  8  −6   0 ]

(A + B)C = [ 0 − 14 + 24  ]   [ 10 ]
           [ −10 + 0 + 30 ] = [ 20 ]
           [ 16 + 12 + 0  ]   [ 28 ]

AC = [ 0 − 12 + 21 ]   [  9 ]        BC = [ 0 − 2 + 3 ]   [  1 ]
     [ −12 + 0 + 24 ] = [ 12 ]             [ 2 + 0 + 6 ] = [  8 ]
     [ 14 + 16 + 0 ]   [ 30 ]             [ 2 − 4 + 0 ]   [ −2 ]

AC + BC = [ 10 ]
          [ 20 ]
          [ 28 ]
```

So **(A + B)C = AC + BC**.

**Example 18.** If A = [1 2 3; 3 −2 1; 4 2 1], show that A³ − 23A − 40I = O.

*Solution.*

```
A² = A·A = [ 1 + 6 + 12     2 − 4 + 6     3 + 2 + 3  ]   [ 19   4   8 ]
           [ 3 − 6 + 4      6 + 4 + 2     9 − 2 + 1  ] = [  1  12   8 ]
           [ 4 + 6 + 4      8 − 4 + 2    12 + 2 + 1  ]   [ 14   6  15 ]

A³ = A²·A = [ 19 + 12 + 32    38 − 8 + 16    57 + 4 + 8  ]   [ 63  46  69 ]
            [ 1 + 36 + 32     2 − 24 + 16    3 + 12 + 8  ] = [ 69  −6  23 ]
            [ 14 + 18 + 60    28 − 12 + 30   42 + 6 + 15 ]   [ 92  46  63 ]

23A = [ 23   46  69 ]        40I = [ 40   0   0 ]
      [ 69  −46  23 ]              [  0  40   0 ]
      [ 92   46  23 ]              [  0   0  40 ]

A³ − 23A − 40I = [ 63 − 23 − 40    46 − 46        69 − 69      ]   [ 0  0  0 ]
                 [ 69 − 69         −6 + 46 − 40   23 − 23      ] = [ 0  0  0 ]
                 [ 92 − 92         46 − 46        63 − 23 − 40 ]   [ 0  0  0 ]
```

Hence **A³ − 23A − 40I = O**.

**Example 19.** In a legislative assembly election, a political group hired a public relations firm to promote its candidate in three ways: telephone, house calls and letters. The cost per contact (in paise) is: telephone 40, house call 100, letter 50. The numbers of contacts of each type in two cities X and Y are:

```
           Telephone   House call   Letter
City X   [   1000         500        5000  ]
City Y   [   3000        1000       10000  ]
```

Find the total amount spent by the group in the two cities.

*Solution.* Let B be the 2 × 3 contacts matrix above and A the 3 × 1 cost matrix [40; 100; 50]. Then BA (2 × 1) gives the cost in each city:

```
BA = [ 1000 × 40 + 500 × 100 + 5000 × 50   ]   [ 40,000 + 50,000 + 2,50,000   ]   [ 3,40,000 ]
     [ 3000 × 40 + 1000 × 100 + 10000 × 50 ] = [ 1,20,000 + 1,00,000 + 5,00,000 ] = [ 7,20,000 ]
```

These are in paise. So the group spent **₹3,400 in city X and ₹7,200 in city Y**.

## 3.5 Transpose of a Matrix

**Definition 3.** If A = [aᵢⱼ] is an m × n matrix, the matrix obtained by **interchanging the rows and columns of A** is called the **transpose** of A, written **A′** or **Aᵀ**. If A = [aᵢⱼ]ₘₓₙ then A′ = [aⱼᵢ]ₙₓₘ: the first row of A becomes the first column of A′, and so on.

For example, if

```
A = [  3    5  ]                A′ = [ 3   √3    0  ]
    [ √3    1  ]   (3 × 2),          [ 5    1  −1/5 ]   (2 × 3)
    [  0  −1/5 ]
```

### 3.5.1 Properties of transpose of the matrices

For matrices A and B of suitable orders and any scalar k:

(i) **(A′)′ = A**

(ii) **(kA)′ = kA′**

(iii) **(A + B)′ = A′ + B′**

(iv) **(AB)′ = B′A′** (note the **reversal of order**)

**Example 20.** If A = [3 √3 2; 4 2 0] and B = [2 −1 2; 1 2 4], verify that (i) (A′)′ = A, (ii) (A + B)′ = A′ + B′, (iii) (kB)′ = kB′, where k is any constant.

*Solution.*

(i) A′ = [3 4; √3 2; 2 0], and taking the transpose again gives [3 √3 2; 4 2 0] = A. So **(A′)′ = A** ✔.

(ii) A + B = [5  √3 − 1  4; 5  4  4], so

```
(A + B)′ = [   5      5 ]
           [ √3 − 1   4 ]
           [   4      4 ]

A′ + B′ = [  3  4 ]   [  2  1 ]   [   5      5 ]
          [ √3  2 ] + [ −1  2 ] = [ √3 − 1   4 ]
          [  2  0 ]   [  2  4 ]   [   4      4 ]
```

So **(A + B)′ = A′ + B′** ✔.

(iii) kB = [2k −k 2k; k 2k 4k], so (kB)′ = [2k k; −k 2k; 2k 4k] = k[2 1; −1 2; 2 4] = kB′. So **(kB)′ = kB′** ✔.

**Example 21.** If A = [−2; 4; 5] (a column matrix) and B = [1 3 −6], verify that (AB)′ = B′A′.

*Solution.*

```
AB = [ −2 ]                [ −2   −6   12 ]
     [  4 ] [ 1  3  −6 ] = [  4   12  −24 ]
     [  5 ]                [  5   15  −30 ]

(AB)′ = [ −2    4    5 ]
        [ −6   12   15 ]
        [ 12  −24  −30 ]

B′A′ = [  1 ]                 [ −2    4    5 ]
       [  3 ] [ −2  4  5 ]  = [ −6   12   15 ]
       [ −6 ]                 [ 12  −24  −30 ]
```

So **(AB)′ = B′A′** ✔.

## 3.6 Symmetric and Skew Symmetric Matrices

**Definition 4.** A square matrix A = [aᵢⱼ] is **symmetric** if **A′ = A**, that is, **aᵢⱼ = aⱼᵢ** for all i and j. The entries are mirror images of each other across the principal diagonal.

For example, A = [√3 2 3; 2 −1.5 −1; 3 −1 1] is symmetric, since A′ = A.

**Definition 5.** A square matrix A = [aᵢⱼ] is **skew symmetric** if **A′ = −A**, that is, **aⱼᵢ = −aᵢⱼ** for all i and j.

For example, B = [0 e f; −e 0 g; −f −g 0] is skew symmetric, since B′ = [0 −e −f; e 0 −g; f g 0] = −B.

**The diagonal of a skew symmetric matrix is zero.** Putting i = j in aⱼᵢ = −aᵢⱼ gives aᵢᵢ = −aᵢᵢ, so 2aᵢᵢ = 0 and **aᵢᵢ = 0** for every i.

**Theorem 1.** For any square matrix A with real entries, **A + A′ is a symmetric matrix** and **A − A′ is a skew symmetric matrix**.

*Proof.* Let B = A + A′. Then B′ = (A + A′)′ = A′ + (A′)′ = A′ + A = A + A′ = B. So B is symmetric.

Let C = A − A′. Then C′ = (A − A′)′ = A′ − (A′)′ = A′ − A = −(A − A′) = −C. So C is skew symmetric.

**Theorem 2.** Any square matrix can be expressed as the **sum of a symmetric and a skew symmetric matrix**.

*Proof.* Let A be a square matrix. We can write

**A = ½(A + A′) + ½(A − A′)**.

By Theorem 1, A + A′ is symmetric, so ½(A + A′) is symmetric (since (kB)′ = kB′ = kB). Similarly A − A′ is skew symmetric, so ½(A − A′) is skew symmetric. Hence A = P + Q with **P = ½(A + A′) symmetric** and **Q = ½(A − A′) skew symmetric**.

**Example 22.** Express B = [2 −2 −4; −1 3 4; 1 −2 −3] as the sum of a symmetric and a skew symmetric matrix.

*Solution.* B′ = [2 −1 1; −2 3 −2; −4 4 −3].

```
B + B′ = [  4  −3  −3 ]          P = ½(B + B′) = [   2   −3/2  −3/2 ]
         [ −3   6   2 ]                          [ −3/2    3     1  ]
         [ −3   2  −6 ]                          [ −3/2    1    −3  ]
```

P′ = P, so P is **symmetric**.

```
B − B′ = [ 0  −1  −5 ]           Q = ½(B − B′) = [  0   −1/2  −5/2 ]
         [ 1   0   6 ]                           [ 1/2    0     3  ]
         [ 5  −6   0 ]                           [ 5/2   −3     0  ]
```

Q′ = −Q, so Q is **skew symmetric**. And

```
P + Q = [ 2  −2  −4 ]
        [ −1  3   4 ] = B
        [ 1  −2  −3 ]
```

So **B = P + Q**, with P symmetric and Q skew symmetric.

## 3.7 Invertible Matrices

**Definition 6.** If A is a **square matrix of order m**, and there is another square matrix B of the same order m such that

**AB = BA = I**,

then B is called the **inverse** of A and is written **A⁻¹**. In this case A is said to be **invertible**.

For example, let A = [2 3; 1 2] and B = [2 −3; −1 2]. Then

```
AB = [ 4 − 3    −6 + 6 ]   [ 1  0 ]        BA = [ 4 − 3    6 − 6  ]   [ 1  0 ]
     [ 2 − 2    −3 + 4 ] = [ 0  1 ] = I         [ −2 + 2   −3 + 4 ] = [ 0  1 ] = I
```

So B is the inverse of A, and A is the inverse of B.

**Notes.**

1. **Only a square matrix can have an inverse.** (For a rectangular matrix A of order m × n with m ≠ n, AB and BA cannot both be identity matrices of the same order, so we do not talk of its inverse.)
2. If B is the inverse of A, then **A is also the inverse of B** (the definition is symmetric in A and B).

**Theorem 3 (Uniqueness of inverse).** The inverse of a square matrix, **if it exists, is unique**.

*Proof.* Let A = [aᵢⱼ] be a square matrix of order m. Suppose B and C are both inverses of A. We show that B = C.

Since B is an inverse of A: AB = BA = I.

Since C is an inverse of A: AC = CA = I.

Now B = BI = B(AC) = (BA)C = IC = C.

(We used: I is the multiplicative identity; AC = I; the associative law; BA = I.) Hence **B = C**: a square matrix has **at most one** inverse.

**Theorem 4.** If A and B are invertible matrices of the same order, then **(AB)⁻¹ = B⁻¹A⁻¹**.

*Proof.* By the definition of the inverse, (AB)(AB)⁻¹ = I. Multiply both sides on the left by A⁻¹:

A⁻¹(AB)(AB)⁻¹ = A⁻¹I

(A⁻¹A)B(AB)⁻¹ = A⁻¹ (associative law)

IB(AB)⁻¹ = A⁻¹, that is, B(AB)⁻¹ = A⁻¹.

Now multiply on the left by B⁻¹:

B⁻¹B(AB)⁻¹ = B⁻¹A⁻¹

I(AB)⁻¹ = B⁻¹A⁻¹

Hence **(AB)⁻¹ = B⁻¹A⁻¹**: the inverse of a product is the product of the inverses **in reverse order**.

(Another way: (AB)(B⁻¹A⁻¹) = A(BB⁻¹)A⁻¹ = AIA⁻¹ = AA⁻¹ = I, and similarly (B⁻¹A⁻¹)(AB) = I; by Theorem 3 the inverse is unique, so it must be B⁻¹A⁻¹.)

## Miscellaneous Examples

**Example 23.** If A = [cos θ  sin θ; −sin θ  cos θ], prove that Aⁿ = [cos nθ  sin nθ; −sin nθ  cos nθ] for every n ∈ ℕ.

*Solution.* We use the principle of mathematical induction. Let P(n) be the statement

```
Aⁿ = [  cos nθ   sin nθ ]
     [ −sin nθ   cos nθ ]
```

**P(1) is true:** A¹ = [cos θ  sin θ; −sin θ  cos θ], which is the formula with n = 1.

**Assume P(k) is true** for some natural number k: Aᵏ = [cos kθ  sin kθ; −sin kθ  cos kθ].

**Show P(k + 1) is true:**

```
Aᵏ⁺¹ = Aᵏ·A = [  cos kθ   sin kθ ] [  cos θ   sin θ ]
              [ −sin kθ   cos kθ ] [ −sin θ   cos θ ]

            = [ cos kθ cos θ − sin kθ sin θ      cos kθ sin θ + sin kθ cos θ  ]
              [ −sin kθ cos θ − cos kθ sin θ    −sin kθ sin θ + cos kθ cos θ ]

            = [  cos (k + 1)θ   sin (k + 1)θ ]
              [ −sin (k + 1)θ   cos (k + 1)θ ]
```

using cos(a + b) = cos a cos b − sin a sin b and sin(a + b) = sin a cos b + cos a sin b. So P(k + 1) is true whenever P(k) is true. By induction, **P(n) is true for all n ∈ ℕ**.

**Example 24.** If A and B are symmetric matrices of the same order, show that AB is symmetric **if and only if** A and B commute, that is, AB = BA.

*Solution.* Since A and B are symmetric, A′ = A and B′ = B.

**If AB is symmetric, then AB = BA:** AB = (AB)′ = B′A′ = BA.

**If AB = BA, then AB is symmetric:** (AB)′ = B′A′ = BA = AB, so AB is symmetric.

Hence **AB is symmetric ⇔ AB = BA**.

**Example 25.** Let A = [2 −1; 3 4], B = [5 2; 7 4] and C = [2 5; 3 8]. Find a matrix D such that CD − AB = O.

*Solution.* A, B, C are 2 × 2, and CD − AB must be defined and equal O (2 × 2), so D must be 2 × 2. Let D = [a b; c d]. Then CD = AB, where

```
AB = [ 10 − 7     4 − 4  ]   [  3   0 ]
     [ 15 + 28    6 + 16 ] = [ 43  22 ]

CD = [ 2a + 5c    2b + 5d ]
     [ 3a + 8c    3b + 8d ]
```

Equating entries:

2a + 5c = 3 … (1)  3a + 8c = 43 … (2)  2b + 5d = 0 … (3)  3b + 8d = 22 … (4)

From (1) × 3 − (2) × 2: 15c − 16c = 9 − 86, so −c = −77, **c = 77**; then 2a = 3 − 385 = −382, **a = −191**.

From (3) × 3 − (4) × 2: 15d − 16d = 0 − 44, so **d = 44**; then 2b = −220, **b = −110**.

```
D = [ −191  −110 ]
    [   77    44 ]
```

Check: CD = [2(−191) + 5(77)  2(−110) + 5(44); 3(−191) + 8(77)  3(−110) + 8(44)] = [3 0; 43 22] = AB ✔.

## Summary

- A **matrix** is an ordered rectangular array of numbers or functions.
- A matrix with **m rows and n columns** is a matrix of **order m × n**; A = [aᵢⱼ]ₘₓ₁ is a **column matrix**, A = [aᵢⱼ]₁ₓₙ is a **row matrix**.
- An m × n matrix is a **square matrix** if m = n.
- A = [aᵢⱼ]ₘₓₘ is a **diagonal matrix** if aᵢⱼ = 0 when i ≠ j.
- A = [aᵢⱼ]ₙₓₙ is a **scalar matrix** if aᵢⱼ = 0 when i ≠ j and aᵢⱼ = k (a constant) when i = j.
- A = [aᵢⱼ]ₙₓₙ is an **identity matrix** if aᵢⱼ = 1 when i = j and aᵢⱼ = 0 when i ≠ j.
- A **zero matrix** has all its elements zero.
- A = [aᵢⱼ] = [bᵢⱼ] = B if (i) A and B are of the same order and (ii) aᵢⱼ = bᵢⱼ for all possible i and j.
- kA = k[aᵢⱼ]ₘₓₙ = [k aᵢⱼ]ₘₓₙ; −A = (−1)A; A − B = A + (−1)B.
- A + B = B + A; (A + B) + C = A + (B + C), where A, B, C are of the same order.
- k(A + B) = kA + kB and (k + l)A = kA + lA, where A, B are of the same order and k, l are constants.
- If A = [aᵢⱼ]ₘₓₙ and B = [bⱼₖ]ₙₓₚ, then AB = C = [cᵢₖ]ₘₓₚ with cᵢₖ = Σⱼ₌₁ⁿ aᵢⱼ bⱼₖ.
- (i) A(BC) = (AB)C, (ii) A(B + C) = AB + AC, (iii) (A + B)C = AC + BC, whenever the products are defined.
- If A = [aᵢⱼ]ₘₓₙ, then A′ or Aᵀ = [aⱼᵢ]ₙₓₘ.
- (i) (A′)′ = A, (ii) (kA)′ = kA′, (iii) (A + B)′ = A′ + B′, (iv) (AB)′ = B′A′.
- A is **symmetric** if A′ = A; A is **skew symmetric** if A′ = −A.
- Any square matrix can be written as the sum of a symmetric and a skew symmetric matrix.
- If A and B are square matrices with AB = BA = I, then B is the inverse of A, written A⁻¹, and A is the inverse of B.
- The inverse of a square matrix, if it exists, is **unique**.

## Key formulas

| Idea | Formula or rule |
|---|---|
| Order and number of elements | m × n matrix has mn elements |
| Equality | same order and aᵢⱼ = bᵢⱼ for all i, j |
| Sum (same order only) | A + B = [aᵢⱼ + bᵢⱼ] |
| Scalar multiple | kA = [k aᵢⱼ] |
| Difference | A − B = A + (−1)B = [aᵢⱼ − bᵢⱼ] |
| Product (columns of A = rows of B) | (AB)ᵢₖ = Σⱼ aᵢⱼ bⱼₖ; (m × n)(n × p) = m × p |
| Non-commutativity | in general AB ≠ BA |
| Zero product | AB = O does not force A = O or B = O |
| Identity | AI = IA = A |
| Transpose | (A′)′ = A, (kA)′ = kA′, (A + B)′ = A′ + B′, (AB)′ = B′A′ |
| Symmetric / skew symmetric | A′ = A / A′ = −A (skew: diagonal entries 0) |
| Decomposition | A = ½(A + A′) + ½(A − A′) |
| Inverse | AB = BA = I ⇒ B = A⁻¹; unique; (AB)⁻¹ = B⁻¹A⁻¹ |

## Common mistakes

- Adding or subtracting matrices of **different orders**: the sum is not defined.
- Multiplying matrices **entry by entry**. The product uses **rows of the first × columns of the second**.
- Assuming AB = BA. Order matters: (A + B)² = A² + AB + BA + B², **not** A² + 2AB + B², unless AB = BA.
- Concluding A = O or B = O from AB = O (Example 15 shows this is false).
- Writing (AB)′ = A′B′ or (AB)⁻¹ = A⁻¹B⁻¹. The order **reverses**: (AB)′ = B′A′ and (AB)⁻¹ = B⁻¹A⁻¹.
- Writing aᵢⱼ with i as the column number. **i is the row, j is the column.**
- Thinking a skew symmetric matrix can have non-zero diagonal entries; they must all be 0.
- Forgetting that the identity matrix in an expression like A² − 5A + 7I must have the same order as A.

## NCERT exercise solutions

### Exercise 3.1

**1.** For the matrix

```
A = [  2   5    19   −7 ]
    [ 35  −2   5/2   12 ]
    [ √3   1   −5    17 ]
```

write (i) the order of the matrix, (ii) the number of elements, (iii) the elements a₁₃, a₂₁, a₃₃, a₂₄, a₂₃.

*Solution.* (i) A has 3 rows and 4 columns: **order 3 × 4**.

(ii) Number of elements = 3 × 4 = **12**.

(iii) aᵢⱼ is in row i, column j: **a₁₃ = 19, a₂₁ = 35, a₃₃ = −5, a₂₄ = 12, a₂₃ = 5/2**.

**2.** If a matrix has 24 elements, what are its possible orders? What if it has 13 elements?

*Solution.* We need m × n = 24 with m, n natural numbers: (1, 24), (24, 1), (2, 12), (12, 2), (3, 8), (8, 3), (4, 6), (6, 4). **Possible orders: 1 × 24, 24 × 1, 2 × 12, 12 × 2, 3 × 8, 8 × 3, 4 × 6, 6 × 4.**

13 is prime, so m × n = 13 only for (1, 13) and (13, 1). **Possible orders: 1 × 13 and 13 × 1.**

**3.** If a matrix has 18 elements, what are its possible orders? What if it has 5 elements?

*Solution.* m × n = 18: **1 × 18, 18 × 1, 2 × 9, 9 × 2, 3 × 6, 6 × 3.**

m × n = 5 (5 is prime): **1 × 5 and 5 × 1.**

**4.** Construct a 2 × 2 matrix A = [aᵢⱼ] whose elements are given by (i) aᵢⱼ = (i + j)²/2 (ii) aᵢⱼ = i/j (iii) aᵢⱼ = (i + 2j)²/2.

*Solution.* Here i, j ∈ {1, 2}.

(i) a₁₁ = 4/2 = 2, a₁₂ = 9/2, a₂₁ = 9/2, a₂₂ = 16/2 = 8.

```
A = [  2   9/2 ]
    [ 9/2   8  ]
```

(ii) a₁₁ = 1, a₁₂ = 1/2, a₂₁ = 2, a₂₂ = 1.

```
A = [ 1  1/2 ]
    [ 2   1  ]
```

(iii) a₁₁ = (1 + 2)²/2 = 9/2, a₁₂ = (1 + 4)²/2 = 25/2, a₂₁ = (2 + 2)²/2 = 8, a₂₂ = (2 + 4)²/2 = 18.

```
A = [ 9/2  25/2 ]
    [  8    18  ]
```

**5.** Construct a 3 × 4 matrix whose elements are given by (i) aᵢⱼ = ½|−3i + j| (ii) aᵢⱼ = 2i − j.

*Solution.* Here i = 1, 2, 3 and j = 1, 2, 3, 4.

(i) Row 1 (i = 1): ½|−3 + 1| = 1, ½|−3 + 2| = 1/2, ½|−3 + 3| = 0, ½|−3 + 4| = 1/2.
Row 2 (i = 2): ½|−5| = 5/2, ½|−4| = 2, ½|−3| = 3/2, ½|−2| = 1.
Row 3 (i = 3): ½|−8| = 4, ½|−7| = 7/2, ½|−6| = 3, ½|−5| = 5/2.

```
A = [  1   1/2   0   1/2 ]
    [ 5/2   2   3/2   1  ]
    [  4   7/2   3   5/2 ]
```

(ii) aᵢⱼ = 2i − j. Row 1: 1, 0, −1, −2. Row 2: 3, 2, 1, 0. Row 3: 5, 4, 3, 2.

```
A = [ 1  0  −1  −2 ]
    [ 3  2   1   0 ]
    [ 5  4   3   2 ]
```

**6.** Find x, y and z from the following equations.

(i)
```
[ 4  3 ]   [ y  z ]
[ x  5 ] = [ 1  5 ]
```

(ii)
```
[ x + y    2  ]   [ 6  2 ]
[ 5 + z    xy ] = [ 5  8 ]
```

(iii)
```
[ x + y + z ]   [ 9 ]
[   x + z   ] = [ 5 ]
[   y + z   ]   [ 7 ]
```

*Solution.* (i) Equating corresponding entries: 4 = y, 3 = z, x = 1. **x = 1, y = 4, z = 3.**

(ii) x + y = 6, 5 + z = 5, xy = 8. So **z = 0**. x and y are numbers with sum 6 and product 8, that is, roots of t² − 6t + 8 = 0, so t = 2 or 4. **x = 2, y = 4, z = 0, or x = 4, y = 2, z = 0.**

(iii) x + y + z = 9, x + z = 5, y + z = 7. Subtracting the second from the first: y = 4. Then z = 7 − 4 = 3 and x = 5 − 3 = 2. **x = 2, y = 4, z = 3.**

**7.** Find a, b, c and d from

```
[ a − b     2a + c ]   [ −1   5 ]
[ 2a − b    3c + d ] = [  0  13 ]
```

*Solution.* a − b = −1 … (1), 2a − b = 0 … (2), 2a + c = 5 … (3), 3c + d = 13 … (4).

(2) − (1): a = 1. Then from (1), b = 2. From (3), c = 5 − 2 = 3. From (4), d = 13 − 9 = 4.

**a = 1, b = 2, c = 3, d = 4.**

**8.** A = [aᵢⱼ]ₘₓₙ is a square matrix if (A) m < n (B) m > n (C) m = n (D) none of these.

*Solution.* A square matrix has as many rows as columns. **Answer: (C) m = n.**

**9.** Which of the given values of x and y make the following pair of matrices equal?

```
[ 3x + 7     5    ]   [   0     y − 2 ]
[ y + 1    2 − 3x ] , [   8       4   ]
```

(A) x = −1/3, y = 7 (B) not possible to find (C) y = 7, x = −2/3 (D) x = −1/3, y = −2/3

*Solution.* Equating entries: 3x + 7 = 0 gives x = −7/3; 2 − 3x = 4 gives x = −2/3. These two values of x are different, so no x works (although y − 2 = 5 and y + 1 = 8 both give y = 7). The matrices cannot be made equal. **Answer: (B) not possible to find.**

**10.** The number of all possible matrices of order 3 × 3 with each entry 0 or 1 is (A) 27 (B) 18 (C) 81 (D) 512.

*Solution.* A 3 × 3 matrix has 9 entries, and each can be chosen in 2 ways (0 or 1). Number of matrices = 2⁹ = 512. **Answer: (D) 512.**

### Exercise 3.2

**1.** Let

```
A = [ 2  4 ]     B = [  1  3 ]     C = [ −2  5 ]
    [ 3  2 ]         [ −2  5 ]         [  3  4 ]
```

Find (i) A + B (ii) A − B (iii) 3A − C (iv) AB (v) BA.

*Solution.*

(i)
```
A + B = [ 2 + 1   4 + 3 ]   [ 3  7 ]
        [ 3 − 2   2 + 5 ] = [ 1  7 ]
```

(ii)
```
A − B = [ 2 − 1   4 − 3 ]   [ 1   1 ]
        [ 3 + 2   2 − 5 ] = [ 5  −3 ]
```

(iii)
```
3A − C = [ 6  12 ] − [ −2  5 ]   [ 8  7 ]
         [ 9   6 ]   [  3  4 ] = [ 6  2 ]
```

(iv)
```
AB = [ 2(1) + 4(−2)   2(3) + 4(5) ]   [ −6  26 ]
     [ 3(1) + 2(−2)   3(3) + 2(5) ] = [ −1  19 ]
```

(v)
```
BA = [ 1(2) + 3(3)    1(4) + 3(2)  ]   [ 11  10 ]
     [ −2(2) + 5(3)   −2(4) + 5(2) ] = [ 11   2 ]
```

(Notice AB ≠ BA.)

**2.** Compute the following.

(i) [a b; −b a] + [a b; b a]

(ii) [a² + b²  b² + c²; a² + c²  a² + b²] + [2ab  2bc; −2ac  −2ab]

(iii) [−1 4 −6; 8 5 16; 2 8 5] + [12 7 6; 8 0 5; 3 2 4]

(iv) [cos²x  sin²x; sin²x  cos²x] + [sin²x  cos²x; cos²x  sin²x]

*Solution.*

(i)
```
[ a + a    b + b ]   [ 2a  2b ]
[ −b + b   a + a ] = [  0  2a ]
```

(ii)
```
[ a² + 2ab + b²    b² + 2bc + c² ]   [ (a + b)²   (b + c)² ]
[ a² − 2ac + c²    a² − 2ab + b² ] = [ (a − c)²   (a − b)² ]
```

(iii)
```
[ −1 + 12   4 + 7   −6 + 6  ]   [ 11  11   0 ]
[  8 + 8    5 + 0   16 + 5  ] = [ 16   5  21 ]
[  2 + 3    8 + 2    5 + 4  ]   [  5  10   9 ]
```

(iv) Each entry is sin²x + cos²x = 1:
```
[ 1  1 ]
[ 1  1 ]
```

**3.** Compute the indicated products.

(i) [a b; −b a] [a −b; b a]

(ii) [1; 2; 3] [2 3 4]

(iii) [1 −2; 2 3] [1 2 3; 2 3 1]

(iv) [2 3 4; 3 4 5; 4 5 6] [1 −3 5; 0 2 4; 3 0 5]

(v) [2 1; 3 2; −1 1] [1 0 1; −1 2 1]

(vi) [3 −1 3; −1 0 2] [2 −3; 1 0; 3 1]

*Solution.*

(i)
```
[ a·a + b·b       −a·b + b·a  ]   [ a² + b²      0     ]
[ −b·a + a·b      b·b + a·a   ] = [    0      a² + b²  ]
```

(ii) (3 × 1)(1 × 3) = 3 × 3:
```
[ 1×2  1×3  1×4 ]   [ 2  3   4 ]
[ 2×2  2×3  2×4 ] = [ 4  6   8 ]
[ 3×2  3×3  3×4 ]   [ 6  9  12 ]
```

(iii) (2 × 2)(2 × 3) = 2 × 3:
```
[ 1 − 4    2 − 6    3 − 2 ]   [ −3  −4  1 ]
[ 2 + 6    4 + 9    6 + 3 ] = [  8  13  9 ]
```

(iv) (3 × 3)(3 × 3) = 3 × 3:
```
[ 2 + 0 + 12   −6 + 6 + 0    10 + 12 + 20 ]   [ 14   0  42 ]
[ 3 + 0 + 15   −9 + 8 + 0    15 + 16 + 25 ] = [ 18  −1  56 ]
[ 4 + 0 + 18  −12 + 10 + 0   20 + 20 + 30 ]   [ 22  −2  70 ]
```

(v) (3 × 2)(2 × 3) = 3 × 3:
```
[ 2 − 1    0 + 2    2 + 1 ]   [  1  2  3 ]
[ 3 − 2    0 + 4    3 + 2 ] = [  1  4  5 ]
[ −1 − 1   0 + 2   −1 + 1 ]   [ −2  2  0 ]
```

(vi) (2 × 3)(3 × 2) = 2 × 2:
```
[ 6 − 1 + 9     −9 + 0 + 3 ]   [ 14  −6 ]
[ −2 + 0 + 6     3 + 0 + 2 ] = [  4   5 ]
```

**4.** If

```
A = [ 1   2  −3 ]     B = [ 3  −1  2 ]     C = [ 4   1  2 ]
    [ 5   0   2 ]         [ 4   2  5 ]         [ 0   3  2 ]
    [ 1  −1   1 ]         [ 2   0  3 ]         [ 1  −2  3 ]
```

find A + B and B − C. Also verify that A + (B − C) = (A + B) − C.

*Solution.*

```
A + B = [ 4   1  −1 ]          B − C = [ −1  −2  0 ]
        [ 9   2   7 ]                  [  4  −1  3 ]
        [ 3  −1   4 ]                  [  1   2  0 ]

A + (B − C) = [ 1 − 1   2 − 2   −3 + 0 ]   [ 0   0  −3 ]
              [ 5 + 4   0 − 1    2 + 3 ] = [ 9  −1   5 ]
              [ 1 + 1  −1 + 2    1 + 0 ]   [ 2   1   1 ]

(A + B) − C = [ 4 − 4   1 − 1   −1 − 2 ]   [ 0   0  −3 ]
              [ 9 − 0   2 − 3    7 − 2 ] = [ 9  −1   5 ]
              [ 3 − 1  −1 + 2    4 − 3 ]   [ 2   1   1 ]
```

**A + B = [4 1 −1; 9 2 7; 3 −1 4], B − C = [−1 −2 0; 4 −1 3; 1 2 0]**, and both sides equal [0 0 −3; 9 −1 5; 2 1 1], so **A + (B − C) = (A + B) − C** ✔.

**5.** If

```
A = [ 2/3   1   5/3 ]          B = [ 2/5  3/5   1  ]
    [ 1/3  2/3  4/3 ]              [ 1/5  2/5  4/5 ]
    [ 7/3   2   2/3 ]              [ 7/5  6/5  2/5 ]
```

find 3A − 5B.

*Solution.*

```
3A = [ 2  3  5 ]         5B = [ 2  3  5 ]
     [ 1  2  4 ]              [ 1  2  4 ]
     [ 7  6  2 ]              [ 7  6  2 ]
```

So **3A − 5B = O**, the 3 × 3 zero matrix.

**6.** Simplify cos θ [cos θ  sin θ; −sin θ  cos θ] + sin θ [sin θ  −cos θ; cos θ  sin θ].

*Solution.*

```
[ cos²θ          cos θ sin θ ]   [ sin²θ          −sin θ cos θ ]
[ −sin θ cos θ   cos²θ       ] + [ sin θ cos θ    sin²θ        ]

  [ cos²θ + sin²θ    0             ]   [ 1  0 ]
= [ 0                cos²θ + sin²θ ] = [ 0  1 ]
```

**Answer: the identity matrix I₂.**

**7.** Find X and Y if

(i) X + Y = [7 0; 2 5] and X − Y = [3 0; 0 3]

(ii) 2X + 3Y = [2 3; 4 0] and 3X + 2Y = [2 −2; −1 5]

*Solution.* (i) Adding: 2X = [10 0; 2 8], so **X = [5 0; 1 4]**. Subtracting: 2Y = [4 0; 2 2], so **Y = [2 0; 1 1]**.

(ii) Multiply the first equation by 2 and the second by 3:

4X + 6Y = [4 6; 8 0] and 9X + 6Y = [6 −6; −3 15].

Subtracting: 5X = [2 −12; −11 15], so

```
X = [  2/5   −12/5 ]
    [ −11/5    3   ]
```

Multiply the first equation by 3 and the second by 2: 6X + 9Y = [6 9; 12 0] and 6X + 4Y = [4 −4; −2 10]. Subtracting: 5Y = [2 13; 14 −10], so

```
Y = [  2/5   13/5 ]
    [ 14/5    −2  ]
```

Check: 2X + 3Y = [4/5 + 6/5  −24/5 + 39/5; −22/5 + 42/5  6 − 6] = [2 3; 4 0] ✔.

**8.** Find X if Y = [3 2; 1 4] and 2X + Y = [1 0; −3 2].

*Solution.* 2X = [1 0; −3 2] − [3 2; 1 4] = [−2 −2; −4 −2], so

```
X = [ −1  −1 ]
    [ −2  −1 ]
```

**9.** Find x and y if 2[1 3; 0 x] + [y 0; 1 2] = [5 6; 1 8].

*Solution.* Left side = [2 + y  6; 1  2x + 2]. Equating: 2 + y = 5 and 2x + 2 = 8. **x = 3, y = 3.**

**10.** Solve for x, y, z and t if 2[x z; y t] + 3[1 −1; 0 2] = 3[3 5; 4 6].

*Solution.* Left side = [2x + 3  2z − 3; 2y  2t + 6]; right side = [9 15; 12 18].

2x + 3 = 9 ⇒ x = 3; 2z − 3 = 15 ⇒ z = 9; 2y = 12 ⇒ y = 6; 2t + 6 = 18 ⇒ t = 6.

**x = 3, y = 6, z = 9, t = 6.**

**11.** If x[2; 3] + y[−1; 1] = [10; 5], find x and y.

*Solution.* [2x − y; 3x + y] = [10; 5], so 2x − y = 10 and 3x + y = 5. Adding: 5x = 15, x = 3; then y = 5 − 9 = −4. **x = 3, y = −4.**

**12.** Given 3[x y; z w] = [x 6; −1 2w] + [4  x + y; z + w  3], find x, y, z and w.

*Solution.* Left: [3x 3y; 3z 3w]. Right: [x + 4  6 + x + y; −1 + z + w  2w + 3].

- 3x = x + 4 ⇒ **x = 2**
- 3y = 6 + x + y ⇒ 2y = 8 ⇒ **y = 4**
- 3w = 2w + 3 ⇒ **w = 3**
- 3z = −1 + z + w ⇒ 2z = 2 ⇒ **z = 1**

**13.** If F(x) = [cos x  −sin x  0; sin x  cos x  0; 0  0  1], show that F(x)F(y) = F(x + y).

*Solution.*

```
F(x)F(y) = [ cos x  −sin x  0 ] [ cos y  −sin y  0 ]
           [ sin x   cos x  0 ] [ sin y   cos y  0 ]
           [   0       0    1 ] [   0       0    1 ]

         = [ cos x cos y − sin x sin y    −cos x sin y − sin x cos y   0 ]
           [ sin x cos y + cos x sin y    −sin x sin y + cos x cos y   0 ]
           [              0                            0               1 ]

         = [ cos(x + y)   −sin(x + y)   0 ]
           [ sin(x + y)    cos(x + y)   0 ] = F(x + y)
           [     0             0        1 ]
```

using cos(x + y) = cos x cos y − sin x sin y and sin(x + y) = sin x cos y + cos x sin y. Hence **F(x)F(y) = F(x + y)**.

**14.** Show that

(i) [5 −1; 6 7][2 1; 3 4] ≠ [2 1; 3 4][5 −1; 6 7]

(ii) [1 2 3; 0 1 0; 1 1 0][−1 1 0; 0 −1 1; 2 3 4] ≠ [−1 1 0; 0 −1 1; 2 3 4][1 2 3; 0 1 0; 1 1 0]

*Solution.* (i)

```
[ 5 −1 ] [ 2 1 ]   [ 10 − 3   5 − 4  ]   [  7   1 ]
[ 6  7 ] [ 3 4 ] = [ 12 + 21  6 + 28 ] = [ 33  34 ]

[ 2 1 ] [ 5 −1 ]   [ 10 + 6   −2 + 7  ]   [ 16   5 ]
[ 3 4 ] [ 6  7 ] = [ 15 + 24  −3 + 28 ] = [ 39  25 ]
```

The products differ, so they are **not equal** ✔.

(ii)

```
LHS = [ −1 + 0 + 6    1 − 2 + 9    0 + 2 + 12 ]   [  5   8  14 ]
      [  0 + 0 + 0    0 − 1 + 0    0 + 1 + 0  ] = [  0  −1   1 ]
      [ −1 + 0 + 0    1 − 1 + 0    0 + 1 + 0  ]   [ −1   0   1 ]

RHS = [ −1 + 0 + 0   −2 + 1 + 0   −3 + 0 + 0 ]   [ −1  −1  −3 ]
      [  0 + 0 + 1    0 − 1 + 1    0 + 0 + 0 ] = [  1   0   0 ]
      [  2 + 0 + 4    4 + 3 + 4    6 + 0 + 0 ]   [  6  11   6 ]
```

The products differ, so they are **not equal** ✔.

**15.** Find A² − 5A + 6I if A = [2 0 1; 2 1 3; 1 −1 0].

*Solution.*

```
A² = [ 4 + 0 + 1   0 + 0 − 1   2 + 0 + 0 ]   [ 5  −1   2 ]
     [ 4 + 2 + 3   0 + 1 − 3   2 + 3 + 0 ] = [ 9  −2   5 ]
     [ 2 − 2 + 0   0 − 1 + 0   1 − 3 + 0 ]   [ 0  −1  −2 ]

5A = [ 10   0   5 ]      6I = [ 6  0  0 ]
     [ 10   5  15 ]           [ 0  6  0 ]
     [  5  −5   0 ]           [ 0  0  6 ]

A² − 5A + 6I = [ 5 − 10 + 6   −1 − 0        2 − 5      ]   [  1  −1   −3 ]
               [ 9 − 10       −2 − 5 + 6    5 − 15     ] = [ −1  −1  −10 ]
               [ 0 − 5        −1 + 5       −2 − 0 + 6  ]   [ −5   4    4 ]
```

**16.** If A = [1 0 2; 0 2 1; 2 0 3], prove that A³ − 6A² + 7A + 2I = O.

*Solution.*

```
A² = [ 1 + 0 + 4   0 + 0 + 0   2 + 0 + 6 ]   [ 5  0   8 ]
     [ 0 + 0 + 2   0 + 4 + 0   0 + 2 + 3 ] = [ 2  4   5 ]
     [ 2 + 0 + 6   0 + 0 + 0   4 + 0 + 9 ]   [ 8  0  13 ]

A³ = A²A = [ 5 + 0 + 16   0   10 + 0 + 24 ]   [ 21  0  34 ]
           [ 2 + 0 + 10   8    4 + 4 + 15 ] = [ 12  8  23 ]
           [ 8 + 0 + 26   0   16 + 0 + 39 ]   [ 34  0  55 ]

6A² = [ 30   0  48 ]     7A = [  7   0  14 ]     2I = [ 2  0  0 ]
      [ 12  24  30 ]          [  0  14   7 ]          [ 0  2  0 ]
      [ 48   0  78 ]          [ 14   0  21 ]          [ 0  0  2 ]
```

A³ − 6A² + 7A + 2I, entry by entry:

- Row 1: 21 − 30 + 7 + 2 = 0; 0 − 0 + 0 + 0 = 0; 34 − 48 + 14 + 0 = 0
- Row 2: 12 − 12 + 0 + 0 = 0; 8 − 24 + 14 + 2 = 0; 23 − 30 + 7 + 0 = 0
- Row 3: 34 − 48 + 14 + 0 = 0; 0 − 0 + 0 + 0 = 0; 55 − 78 + 21 + 2 = 0

So **A³ − 6A² + 7A + 2I = O** ✔.

**17.** If A = [3 −2; 4 −2] and I = [1 0; 0 1], find k so that A² = kA − 2I.

*Solution.*

```
A² = [ 9 − 8     −6 + 4 ]   [ 1  −2 ]
     [ 12 − 8    −8 + 4 ] = [ 4  −4 ]

kA − 2I = [ 3k − 2     −2k    ]
          [   4k     −2k − 2  ]
```

Equating: 3k − 2 = 1 ⇒ k = 1; −2k = −2 ⇒ k = 1; 4k = 4 ⇒ k = 1; −2k − 2 = −4 ⇒ k = 1. All agree: **k = 1**.

**18.** If A = [0  −tan(α/2); tan(α/2)  0] and I is the identity matrix of order 2, show that I + A = (I − A)[cos α  −sin α; sin α  cos α].

*Solution.* Write t = tan(α/2). Then I + A = [1 −t; t 1] and I − A = [1 t; −t 1]. Use the half-angle results

cos α = (1 − t²)/(1 + t²), sin α = 2t/(1 + t²).

```
(I − A)[ cos α  −sin α ]   [ cos α + t sin α       −sin α + t cos α ]
       [ sin α   cos α ] = [ −t cos α + sin α       t sin α + cos α ]
```

- cos α + t sin α = (1 − t² + 2t²)/(1 + t²) = (1 + t²)/(1 + t²) = **1**
- −sin α + t cos α = (−2t + t − t³)/(1 + t²) = −t(1 + t²)/(1 + t²) = **−t**
- sin α − t cos α = (2t − t + t³)/(1 + t²) = t(1 + t²)/(1 + t²) = **t**
- t sin α + cos α = **1** (same as the first)

So the product is [1 −t; t 1] = I + A ✔.

**19.** A trust fund has ₹30,000 to be invested in two types of bonds. The first pays 5% interest per year and the second 7% per year. Using matrix multiplication, find how to divide the ₹30,000 between the two bonds if the trust must earn a total annual interest of (a) ₹1800 (b) ₹2000.

*Solution.* Let ₹x go into the first bond; then ₹(30,000 − x) go into the second. The interest is

```
[ x    30000 − x ] [ 0.05 ]  =  [ 0.05x + 0.07(30000 − x) ]  =  [ 2100 − 0.02x ]
                   [ 0.07 ]
```

(a) 2100 − 0.02x = 1800 ⇒ 0.02x = 300 ⇒ x = 15,000. **₹15,000 in the first bond (5%) and ₹15,000 in the second (7%).**

(b) 2100 − 0.02x = 2000 ⇒ 0.02x = 100 ⇒ x = 5,000. **₹5,000 in the first bond (5%) and ₹25,000 in the second (7%).**

(Check (b): 5% of 5000 + 7% of 25000 = 250 + 1750 = ₹2000 ✔.)

**20.** A school bookshop has 10 dozen chemistry books, 8 dozen physics books and 10 dozen economics books, selling at ₹80, ₹60 and ₹40 each respectively. Using matrix algebra, find the total amount received from selling all the books.

*Solution.* Numbers of books: 10 × 12 = 120, 8 × 12 = 96, 10 × 12 = 120.

```
[ 120  96  120 ] [ 80 ]
                 [ 60 ] = [ 120 × 80 + 96 × 60 + 120 × 40 ] = [ 9600 + 5760 + 4800 ] = [ 20160 ]
                 [ 40 ]
```

**The bookshop receives ₹20,160.**

**Questions 21 and 22:** X, Y, Z, W and P are matrices of orders 2 × n, 3 × k, 2 × p, n × 3 and p × k respectively.

**21.** The restriction on n, k and p so that PY + WY is defined is (A) k = 3, p = n (B) k arbitrary, p = 2 (C) p arbitrary, k = 3 (D) k = 2, p = 3.

*Solution.* PY: P is p × k and Y is 3 × k; it needs k = 3, and then PY is p × 3. WY: W is n × 3 and Y is 3 × k, always defined, of order n × k = n × 3. The sum needs equal orders: p × 3 = n × 3, so p = n. **Answer: (A) k = 3, p = n.**

**22.** If n = p, then the order of the matrix 7X − 5Z is (A) p × 2 (B) 2 × n (C) n × 3 (D) p × n.

*Solution.* X is 2 × n and Z is 2 × p = 2 × n, so 7X − 5Z is defined and has order 2 × n. **Answer: (B) 2 × n.**

### Exercise 3.3

**1.** Find the transpose of each matrix: (i) the column matrix [5; 1/2; −1] (ii) [1 −1; 2 3] (iii) [−1 5 6; √3 5 6; 2 3 −1].

*Solution.* Rows become columns.

(i) **[5  1/2  −1]** (a row matrix).

(ii)
```
[  1  2 ]
[ −1  3 ]
```

(iii)
```
[ −1  √3   2 ]
[  5   5   3 ]
[  6   6  −1 ]
```

**2.** If A = [−1 2 3; 5 7 9; −2 1 1] and B = [−4 1 −5; 1 2 0; 1 3 1], verify that (i) (A + B)′ = A′ + B′ (ii) (A − B)′ = A′ − B′.

*Solution.*

(i)
```
A + B = [ −5  3  −2 ]        (A + B)′ = [ −5  6  −1 ]
        [  6  9   9 ]                   [  3  9   4 ]
        [ −1  4   2 ]                   [ −2  9   2 ]

A′ + B′ = [ −1  5  −2 ]   [ −4  1  1 ]   [ −5  6  −1 ]
          [  2  7   1 ] + [  1  2  3 ] = [  3  9   4 ]
          [  3  9   1 ]   [ −5  0  1 ]   [ −2  9   2 ]
```

Equal ✔.

(ii)
```
A − B = [  3   1  8 ]        (A − B)′ = [ 3  4  −3 ]
        [  4   5  9 ]                   [ 1  5  −2 ]
        [ −3  −2  0 ]                   [ 8  9   0 ]

A′ − B′ = [ −1  5  −2 ]   [ −4  1  1 ]   [ 3  4  −3 ]
          [  2  7   1 ] − [  1  2  3 ] = [ 1  5  −2 ]
          [  3  9   1 ]   [ −5  0  1 ]   [ 8  9   0 ]
```

Equal ✔.

**3.** If A′ = [3 4; −1 2; 0 1] and B = [−1 2 1; 1 2 3], verify that (i) (A + B)′ = A′ + B′ (ii) (A − B)′ = A′ − B′.

*Solution.* A = (A′)′ = [3 −1 0; 4 2 1].

(i) A + B = [2 1 1; 5 4 4], so (A + B)′ = [2 5; 1 4; 1 4].

A′ + B′ = [3 4; −1 2; 0 1] + [−1 1; 2 2; 1 3] = [2 5; 1 4; 1 4]. Equal ✔.

(ii) A − B = [4 −3 −1; 3 0 −2], so (A − B)′ = [4 3; −3 0; −1 −2].

A′ − B′ = [3 4; −1 2; 0 1] − [−1 1; 2 2; 1 3] = [4 3; −3 0; −1 −2]. Equal ✔.

**4.** If A′ = [−2 3; 1 2] and B = [−1 0; 1 2], find (A + 2B)′.

*Solution.* A = (A′)′ = [−2 1; 3 2]. A + 2B = [−2 1; 3 2] + [−2 0; 2 4] = [−4 1; 5 6].

```
(A + 2B)′ = [ −4  5 ]
            [  1  6 ]
```

**5.** For the matrices A and B, verify that (AB)′ = B′A′: (i) A = [1; −4; 3], B = [−1 2 1] (ii) A = [0; 1; 2], B = [1 5 7].

*Solution.* (i)

```
AB = [  1 ]                [ −1   2   1 ]          (AB)′ = [ −1   4  −3 ]
     [ −4 ] [ −1  2  1 ] = [  4  −8  −4 ]                  [  2  −8   6 ]
     [  3 ]                [ −3   6   3 ]                  [  1  −4   3 ]

B′A′ = [ −1 ]                [ −1   4  −3 ]
       [  2 ] [ 1  −4  3 ] = [  2  −8   6 ]
       [  1 ]                [  1  −4   3 ]
```

Equal ✔.

(ii)

```
AB = [ 0 ]               [ 0   0   0 ]          (AB)′ = [ 0  1   2 ]
     [ 1 ] [ 1  5  7 ] = [ 1   5   7 ]                  [ 0  5  10 ]
     [ 2 ]               [ 2  10  14 ]                  [ 0  7  14 ]

B′A′ = [ 1 ]               [ 0  1   2 ]
       [ 5 ] [ 0  1  2 ] = [ 0  5  10 ]
       [ 7 ]               [ 0  7  14 ]
```

Equal ✔.

**6.** (i) If A = [cos α  sin α; −sin α  cos α], verify that A′A = I. (ii) If A = [sin α  cos α; −cos α  sin α], verify that A′A = I.

*Solution.* (i)

```
A′A = [ cos α  −sin α ] [  cos α   sin α ]
      [ sin α   cos α ] [ −sin α   cos α ]

    = [ cos²α + sin²α               cos α sin α − sin α cos α ]   [ 1  0 ]
      [ sin α cos α − cos α sin α   sin²α + cos²α             ] = [ 0  1 ] = I ✔
```

(ii)

```
A′A = [ sin α  −cos α ] [  sin α   cos α ]
      [ cos α   sin α ] [ −cos α   sin α ]

    = [ sin²α + cos²α               sin α cos α − cos α sin α ]   [ 1  0 ]
      [ cos α sin α − sin α cos α   cos²α + sin²α             ] = [ 0  1 ] = I ✔
```

**7.** (i) Show that A = [1 −1 5; −1 2 1; 5 1 3] is symmetric. (ii) Show that A = [0 1 −1; −1 0 1; 1 −1 0] is skew symmetric.

*Solution.* (i) A′ = [1 −1 5; −1 2 1; 5 1 3] = A (a₁₂ = a₂₁ = −1, a₁₃ = a₃₁ = 5, a₂₃ = a₃₂ = 1). So **A is symmetric**.

(ii) A′ = [0 −1 1; 1 0 −1; −1 1 0] = −[0 1 −1; −1 0 1; 1 −1 0] = −A. So **A is skew symmetric**.

**8.** For A = [1 5; 6 7], verify that (i) A + A′ is symmetric (ii) A − A′ is skew symmetric.

*Solution.* A′ = [1 6; 5 7].

(i) A + A′ = [2 11; 11 14]. Its transpose is [2 11; 11 14], the same matrix, so it is **symmetric** ✔.

(ii) A − A′ = [0 −1; 1 0]. Its transpose is [0 1; −1 0] = −(A − A′), so it is **skew symmetric** ✔.

**9.** Find ½(A + A′) and ½(A − A′) when A = [0 a b; −a 0 c; −b −c 0].

*Solution.* A′ = [0 −a −b; a 0 −c; b c 0] = −A.

So A + A′ = O and **½(A + A′) = O** (the 3 × 3 zero matrix).

A − A′ = 2A, so **½(A − A′) = A = [0 a b; −a 0 c; −b −c 0]**. (A is itself skew symmetric.)

**10.** Express each matrix as the sum of a symmetric and a skew symmetric matrix: (i) [3 5; 1 −1] (ii) [6 −2 2; −2 3 −1; 2 −1 3] (iii) [3 3 −1; −2 −2 1; −4 −5 2] (iv) [1 5; −1 2].

*Solution.* Use A = P + Q with P = ½(A + A′) (symmetric) and Q = ½(A − A′) (skew symmetric).

(i) A′ = [3 1; 5 −1]. A + A′ = [6 6; 6 −2], A − A′ = [0 4; −4 0].

```
P = [ 3   3 ]       Q = [  0  2 ]       A = P + Q = [ 3   3 ] + [  0  2 ]
    [ 3  −1 ]           [ −2  0 ]                   [ 3  −1 ]   [ −2  0 ]
```

P′ = P and Q′ = −Q ✔.

(ii) A′ = A, so A is already symmetric: P = A, Q = O.

```
[  6  −2   2 ]   [  6  −2   2 ]   [ 0  0  0 ]
[ −2   3  −1 ] = [ −2   3  −1 ] + [ 0  0  0 ]
[  2  −1   3 ]   [  2  −1   3 ]   [ 0  0  0 ]
```

(iii) A′ = [3 −2 −4; 3 −2 −5; −1 1 2].

```
A + A′ = [  6   1  −5 ]          A − A′ = [ 0   5   3 ]
         [  1  −4  −4 ]                   [ −5  0   6 ]
         [ −5  −4   4 ]                   [ −3 −6   0 ]

P = [   3    1/2  −5/2 ]         Q = [   0    5/2   3/2 ]
    [  1/2   −2    −2  ]             [ −5/2    0     3  ]
    [ −5/2   −2     2  ]             [ −3/2   −3     0  ]
```

P′ = P, Q′ = −Q, and P + Q = [3 3 −1; −2 −2 1; −4 −5 2] = A ✔.

(iv) A′ = [1 −1; 5 2]. A + A′ = [2 4; 4 4], A − A′ = [0 6; −6 0].

```
P = [ 1  2 ]       Q = [  0  3 ]       P + Q = [  1  5 ] = A
    [ 2  2 ]           [ −3  0 ]               [ −1  2 ]
```

**11.** If A and B are symmetric matrices of the same order, then AB − BA is a (A) skew symmetric matrix (B) symmetric matrix (C) zero matrix (D) identity matrix.

*Solution.* (AB − BA)′ = (AB)′ − (BA)′ = B′A′ − A′B′ = BA − AB = −(AB − BA). **Answer: (A) skew symmetric matrix.**

**12.** If A = [cos α  −sin α; sin α  cos α] and A + A′ = I, then α equals (A) π/6 (B) π/3 (C) π (D) 3π/2.

*Solution.* A + A′ = [cos α  −sin α; sin α  cos α] + [cos α  sin α; −sin α  cos α] = [2 cos α  0; 0  2 cos α]. Setting this equal to I: 2 cos α = 1, so cos α = 1/2 and α = π/3 (among the options). **Answer: (B) π/3.**

### Exercise 3.4

**1.** Matrices A and B will be inverses of each other only if (A) AB = BA (B) AB = BA = 0 (C) AB = 0, BA = I (D) AB = BA = I.

*Solution.* By definition, B is the inverse of A (and A of B) exactly when AB = BA = I. **Answer: (D) AB = BA = I.**

### Miscellaneous Exercise on Chapter 3

**1.** If A and B are symmetric matrices, prove that AB − BA is a skew symmetric matrix.

*Solution.* A′ = A and B′ = B. Then

(AB − BA)′ = (AB)′ − (BA)′ = B′A′ − A′B′ = BA − AB = −(AB − BA).

So **AB − BA is skew symmetric**.

**2.** Show that B′AB is symmetric or skew symmetric according as A is symmetric or skew symmetric.

*Solution.* Using (XYZ)′ = Z′Y′X′ and (B′)′ = B:

(B′AB)′ = B′A′(B′)′ = B′A′B.

- If A is symmetric (A′ = A): (B′AB)′ = B′AB, so **B′AB is symmetric**.
- If A is skew symmetric (A′ = −A): (B′AB)′ = B′(−A)B = −B′AB, so **B′AB is skew symmetric**.

**3.** Find the values of x, y and z if A = [0 2y z; x y −z; x −y z] satisfies A′A = I.

*Solution.*

```
A′A = [ 0    x    x ] [ 0   2y    z ]
      [ 2y   y   −y ] [ x    y   −z ]
      [ z   −z    z ] [ x   −y    z ]

    = [ 0 + x² + x²        0 + xy − xy          0 − xz + xz      ]   [ 2x²    0     0  ]
      [ 0 + xy − xy        4y² + y² + y²        2yz − yz − yz    ] = [  0    6y²    0  ]
      [ 0 − xz + xz        2yz − yz − yz        z² + z² + z²     ]   [  0     0   3z² ]
```

A′A = I gives 2x² = 1, 6y² = 1, 3z² = 1. So **x = ±1/√2, y = ±1/√6, z = ±1/√3**.

**4.** For what values of x is [1 2 1] [1 2 0; 2 0 1; 1 0 2] [0; 2; x] = O?

*Solution.*

[1 2 1] [1 2 0; 2 0 1; 1 0 2] = [1 + 4 + 1   2 + 0 + 0   0 + 2 + 2] = [6 2 4].

[6 2 4] [0; 2; x] = [0 + 4 + 4x] = [4 + 4x].

Setting 4 + 4x = 0: **x = −1**.

**5.** If A = [3 1; −1 2], show that A² − 5A + 7I = O.

*Solution.*

```
A² = [ 9 − 1    3 + 2 ]   [  8  5 ]
     [ −3 − 2  −1 + 4 ] = [ −5  3 ]

A² − 5A + 7I = [  8  5 ] − [ 15   5 ] + [ 7  0 ]   [ 8 − 15 + 7    5 − 5      ]   [ 0  0 ]
               [ −5  3 ]   [ −5  10 ]   [ 0  7 ] = [ −5 + 5        3 − 10 + 7 ] = [ 0  0 ]
```

So **A² − 5A + 7I = O** ✔.

**6.** Find x if [x −5 −1] [1 0 2; 0 2 1; 2 0 3] [x; 4; 1] = O.

*Solution.*

[x −5 −1] [1 0 2; 0 2 1; 2 0 3] = [x + 0 − 2   0 − 10 + 0   2x − 5 − 3] = [x − 2  −10  2x − 8].

[x − 2  −10  2x − 8] [x; 4; 1] = [x² − 2x − 40 + 2x − 8] = [x² − 48].

x² − 48 = 0 gives **x = ±4√3**.

**7.** A manufacturer produces three products x, y, z which he sells in two markets. Annual sales:

| Market | x | y | z |
|---|---|---|---|
| I | 10,000 | 2,000 | 18,000 |
| II | 6,000 | 20,000 | 8,000 |

(a) If the unit sale prices of x, y and z are ₹2.50, ₹1.50 and ₹1.00, find the total revenue in each market using matrix algebra.

(b) If the unit costs of the three products are ₹2.00, ₹1.00 and 50 paise, find the gross profit.

*Solution.* (a)

```
[ 10000   2000  18000 ] [ 2.50 ]   [ 25000 + 3000 + 18000  ]   [ 46000 ]
[  6000  20000   8000 ] [ 1.50 ] = [ 15000 + 30000 + 8000  ] = [ 53000 ]
                        [ 1.00 ]
```

**Revenue: ₹46,000 in market I and ₹53,000 in market II.**

(b) Cost:

```
[ 10000   2000  18000 ] [ 2.00 ]   [ 20000 + 2000 + 9000  ]   [ 31000 ]
[  6000  20000   8000 ] [ 1.00 ] = [ 12000 + 20000 + 4000 ] = [ 36000 ]
                        [ 0.50 ]
```

Profit = revenue − cost = [46000 − 31000; 53000 − 36000] = [15000; 17000].

**Gross profit: ₹15,000 in market I and ₹17,000 in market II** (₹32,000 in all).

**8.** Find the matrix X such that X [1 2 3; 4 5 6] = [−7 −8 −9; 2 4 6].

*Solution.* The given matrix is 2 × 3 and the product is 2 × 3, so X must be 2 × 2. Let X = [a b; c d]. Then

X [1 2 3; 4 5 6] = [a + 4b   2a + 5b   3a + 6b; c + 4d   2c + 5d   3c + 6d].

First row: a + 4b = −7, 2a + 5b = −8, 3a + 6b = −9. From the first two: 2(−7 − 4b) + 5b = −8 ⇒ −3b = 6 ⇒ b = −2, a = 1. Check the third: 3 − 12 = −9 ✔.

Second row: c + 4d = 2, 2c + 5d = 4, 3c + 6d = 6. From the first two: 2(2 − 4d) + 5d = 4 ⇒ −3d = 0 ⇒ d = 0, c = 2. Check: 6 + 0 = 6 ✔.

```
X = [ 1  −2 ]
    [ 2   0 ]
```

**9.** If A = [α β; γ −α] is such that A² = I, then (A) 1 + α² + βγ = 0 (B) 1 − α² + βγ = 0 (C) 1 − α² − βγ = 0 (D) 1 + α² − βγ = 0.

*Solution.* A² = [α² + βγ   αβ − βα; γα − αγ   γβ + α²] = [α² + βγ  0; 0  α² + βγ]. A² = I gives α² + βγ = 1, that is, 1 − α² − βγ = 0. **Answer: (C).**

**10.** If a matrix is both symmetric and skew symmetric, then it is (A) a diagonal matrix (B) a zero matrix (C) a square matrix (D) none of these.

*Solution.* A′ = A and A′ = −A give A = −A, so 2A = O and A = O. **Answer: (B) a zero matrix.**

**11.** If A is a square matrix such that A² = A, then (I + A)³ − 7A equals (A) A (B) I − A (C) I (D) 3A.

*Solution.* I and A commute, so (I + A)³ = I + 3A + 3A² + A³. With A² = A, also A³ = A²A = AA = A. So (I + A)³ = I + 3A + 3A + A = I + 7A, and (I + A)³ − 7A = **I**. **Answer: (C) I.**

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** If A = [2 −1; −1 2], show that A² − 4A + 3I = O, and use this to find A⁻¹.

::: solve
Step: A² = [4 + 1  −2 − 2; −2 − 2  1 + 4] = [5 −4; −4 5].
Step: A² − 4A + 3I = [5 − 8 + 3  −4 + 4; −4 + 4  5 − 8 + 3] = [0 0; 0 0] = O.
Step: Rewrite as 4A − A² = 3I, that is A(4I − A) = 3I, and also (4I − A)A = 3I.
Step: So A · (1/3)(4I − A) = (1/3)(4I − A) · A = I, giving A⁻¹ = (1/3)(4I − A) = (1/3)[2 1; 1 2].
Answer: Squaring, A² = [5 −4; −4 5]. Then A² − 4A + 3I = [5 − 8 + 3  −4 + 4; −4 + 4  5 − 8 + 3], which is the zero matrix, so A² − 4A + 3I = O. Rearranging, A(4I − A) = 3I, and since A commutes with I and with itself, also (4I − A)A = 3I. Dividing by 3, the matrix B = (1/3)(4I − A) satisfies AB = BA = I, so by definition it is the inverse of A. Hence A⁻¹ = (1/3)[2 1; 1 2]. Check: [2 −1; −1 2][2 1; 1 2] = [3 0; 0 3] = 3I.
:::

**Q2.** For A = [1 1; 0 1] and B = [1 0; 1 1], show that (A + B)² ≠ A² + 2AB + B². What is the correct expansion of (A + B)²?

::: solve
Step: A + B = [2 1; 1 2], so (A + B)² = [4 + 1  2 + 2; 2 + 2  1 + 4] = [5 4; 4 5].
Step: A² = [1 2; 0 1], B² = [1 0; 2 1], AB = [2 1; 1 1], BA = [1 1; 1 2].
Step: A² + 2AB + B² = [1 + 4 + 1  2 + 2 + 0; 0 + 2 + 2  1 + 2 + 1] = [6 4; 4 4] ≠ [5 4; 4 5].
Step: Correct: (A + B)² = A² + AB + BA + B² = [5 4; 4 5], which matches.
Answer: Here A + B = [2 1; 1 2] and (A + B)² = [5 4; 4 5]. Also A² = [1 2; 0 1], B² = [1 0; 2 1], AB = [2 1; 1 1] and BA = [1 1; 1 2]. Then A² + 2AB + B² = [6 4; 4 4], which is different from [5 4; 4 5]. The reason is that AB ≠ BA: matrix multiplication is not commutative. Expanding carefully, (A + B)² = (A + B)(A + B) = A² + AB + BA + B², and this gives [1 + 2 + 1 + 1  2 + 1 + 1 + 0; 0 + 1 + 1 + 2  1 + 1 + 2 + 1] = [5 4; 4 5], as it should. The formula A² + 2AB + B² holds only when AB = BA.
:::

### Long answer question (5 marks)

**Q3.** Prove that every square matrix can be written in exactly one way as the sum of a symmetric and a skew symmetric matrix. Hence express A = [4 2 −1; 3 5 7; 1 −2 1] in this form.

::: solve
Step: Existence: A = ½(A + A′) + ½(A − A′); the first part is symmetric and the second skew symmetric (Theorem 1).
Step: Uniqueness: if A = P + Q = R + S with P, R symmetric and Q, S skew, then A′ = P − Q = R − S.
Step: Adding gives 2P = 2R and subtracting gives 2Q = 2S, so P = R and Q = S.
Step: For the given A, A′ = [4 3 1; 2 5 −2; −1 7 1]; A + A′ = [8 5 0; 5 10 5; 0 5 2], A − A′ = [0 −1 −2; 1 0 9; 2 −9 0].
Step: P = [4 5/2 0; 5/2 5 5/2; 0 5/2 1], Q = [0 −1/2 −1; 1/2 0 9/2; 1 −9/2 0], and P + Q = A.
Answer: Let A be any square matrix and put P = ½(A + A′) and Q = ½(A − A′). Then P + Q = A. Also P′ = ½(A′ + A) = P, so P is symmetric, and Q′ = ½(A′ − A) = −Q, so Q is skew symmetric. This shows that such a split always exists.
Answer: To show it is unique, suppose A = P + Q = R + S, where P and R are symmetric and Q and S are skew symmetric. Taking transposes, A′ = P′ + Q′ = P − Q, and similarly A′ = R − S. Adding A = P + Q and A′ = P − Q gives P = ½(A + A′); in the same way R = ½(A + A′). So P = R, and then Q = A − P = A − R = S. Hence the split is unique, and the symmetric part is always ½(A + A′) and the skew symmetric part ½(A − A′).
Answer: For A = [4 2 −1; 3 5 7; 1 −2 1], A′ = [4 3 1; 2 5 −2; −1 7 1]. So A + A′ = [8 5 0; 5 10 5; 0 5 2] and A − A′ = [0 −1 −2; 1 0 9; 2 −9 0]. Halving, P = [4 5/2 0; 5/2 5 5/2; 0 5/2 1], which equals its transpose, and Q = [0 −1/2 −1; 1/2 0 9/2; 1 −9/2 0], whose transpose is −Q (its diagonal is zero, as it must be). Adding, P + Q = [4 2 −1; 3 5 7; 1 −2 1] = A, as required.
:::

## Practice questions

1. (1 mark) How many matrices of order 2 × 2 can be formed if each entry is 0 or 1?
2. (1 mark) If [x + y  4; −5  3y] = [6 4; −5 6], find x.
3. (1 mark) A = [aᵢⱼ] is a skew symmetric matrix of order 3 with a₁₂ = 5 and a₃₁ = −2. Write a₂₁, a₁₃ and a₂₂.
4. (2 marks) For A = [1 2; 3 4] and B = [0 1; 1 0], find AB and BA. Are they equal?
5. (2 marks) Give an example of two non-zero 2 × 2 matrices A and B with AB = O.
6. (2 marks) If A = [1 −1; 2 3], show that A² − 4A + 5I = O and hence find A⁻¹.
7. (3 marks) If A and B are symmetric matrices of the same order, show that AB + BA is symmetric.
8. (3 marks) Find X and Y if X + 2Y = [1 0; 2 3] and 2X − Y = [7 5; −1 1].
9. (5 marks) If A = [1 2 2; 2 1 2; 2 2 1], show that A² − 4A − 5I = O. Hence find A⁻¹.
10. (Case-based, 4 marks) A school cooperative runs two stalls at a fair. Stall I sells 50 pens, 30 notebooks and 10 bags; Stall II sells 40 pens, 50 notebooks and 20 bags. The selling prices are ₹10 per pen, ₹40 per notebook and ₹300 per bag, and the cost prices are ₹6, ₹30 and ₹250. (i) Write the sales as a 2 × 3 matrix S and the selling prices as a column matrix P; what is the order of SP? (ii) Find the revenue of each stall. (iii) Find the profit of each stall.

### Answers

1. Each of the 4 entries has 2 choices: 2⁴ = **16**.
2. 3y = 6 gives y = 2, and x + y = 6 gives **x = 4**.
3. In a skew symmetric matrix aⱼᵢ = −aᵢⱼ and the diagonal is zero: **a₂₁ = −5, a₁₃ = 2, a₂₂ = 0**.
4. AB = [1(0) + 2(1)  1(1) + 2(0); 3(0) + 4(1)  3(1) + 4(0)] = [2 1; 4 3]; BA = [3 4; 1 2]. **AB ≠ BA.**
5. For example A = [1 1; 1 1] and B = [1 −1; −1 1]: AB = [1 − 1  −1 + 1; 1 − 1  −1 + 1] = **[0 0; 0 0]**, though neither A nor B is O. (Example 15 of the book gives another pair.)
6. A² = [1 − 2  −1 − 3; 2 + 6  −2 + 9] = [−1 −4; 8 7]. A² − 4A + 5I = [−1 − 4 + 5  −4 + 4; 8 − 8  7 − 12 + 5] = O. Then A(4I − A) = 5I = (4I − A)A, so **A⁻¹ = (1/5)(4I − A) = (1/5)[3 1; −2 1]**. Check: [1 −1; 2 3][3 1; −2 1] = [5 0; 0 5].
7. (AB + BA)′ = (AB)′ + (BA)′ = B′A′ + A′B′ = BA + AB = AB + BA. So **AB + BA is symmetric**.
8. From the second equation, Y = 2X − [7 5; −1 1]. Substituting: X + 4X − [14 10; −2 2] = [1 0; 2 3], so 5X = [15 10; 0 5] and **X = [3 2; 0 1]**; then **Y = [−1 −1; 1 1]**. Check: X + 2Y = [3 − 2  2 − 2; 0 + 2  1 + 2] = [1 0; 2 3] ✔.
9. A² = [1 + 4 + 4  2 + 2 + 4  2 + 4 + 2; …] = [9 8 8; 8 9 8; 8 8 9]. 4A = [4 8 8; 8 4 8; 8 8 4], so A² − 4A = [5 0 0; 0 5 0; 0 0 5] = 5I, that is **A² − 4A − 5I = O**. Then A(A − 4I) = 5I = (A − 4I)A, so **A⁻¹ = (1/5)(A − 4I) = (1/5)[−3 2 2; 2 −3 2; 2 2 −3]**. Check: the first row of A times the first column of (A − 4I) is −3 + 4 + 4 = 5, and times the second column is 2 − 6 + 4 = 0.
10. (i) S = [50 30 10; 40 50 20] (2 × 3), P = [10; 40; 300] (3 × 1), so SP has **order 2 × 1**. (ii) SP = [500 + 1200 + 3000; 400 + 2000 + 6000] = [4700; 8400]: **₹4,700 for Stall I and ₹8,400 for Stall II**. (iii) Cost = S[6; 30; 250] = [300 + 900 + 2500; 240 + 1500 + 5000] = [3700; 6740]. **Profit: ₹1,000 for Stall I and ₹1,660 for Stall II.**
