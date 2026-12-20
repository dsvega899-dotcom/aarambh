---
title: Matrices — types, operations and properties
kind: note
exam: school
subject: c12-maths
topic: Matrices
tags: Class 12, CBSE, NCERT, Maths, JEE, Board exam
date: 2026-12-20
---
## What a matrix is

A **matrix** is a rectangular arrangement of numbers in rows and columns. A matrix with m rows and n columns has **order m × n**. The element in row i and column j is written aᵢⱼ.

## Types of matrices

| Type | Condition |
|---|---|
| Row matrix | only one row (1 × n) |
| Column matrix | only one column (m × 1) |
| Square matrix | m = n |
| Diagonal matrix | square, and all elements off the main diagonal are 0 |
| Scalar matrix | diagonal, with all diagonal elements equal |
| Identity matrix I | diagonal, with all diagonal elements 1 |
| Zero matrix O | all elements 0 |
| **Symmetric** | A′ = A, so aᵢⱼ = aⱼᵢ |
| **Skew-symmetric** | A′ = −A, so all diagonal elements are 0 |

## Operations

- **Addition:** only for matrices of the **same order**; add the matching elements.
- **Scalar multiplication:** multiply every element by the number.
- **Multiplication AB:** possible only when the number of **columns of A = rows of B**. If A is m × n and B is n × p, then AB is m × p. Each element of AB is a row of A times a column of B, added up.

*Example:* A = [1 2; 3 4], B = [0 1; 1 0]. Then AB = [2 1; 4 3], but BA = [3 4; 1 2]. So **AB ≠ BA**.

## Key properties

- Matrix multiplication is **not commutative** in general (AB ≠ BA), but it is **associative**: (AB)C = A(BC).
- **AB = O does not mean that A = O or B = O.**
- AI = IA = A.
- **Transpose:** (A′)′ = A, (A + B)′ = A′ + B′, and **(AB)′ = B′A′**.
- Every square matrix can be written as the **sum of a symmetric and a skew-symmetric matrix**: A = ½(A + A′) + ½(A − A′).

## Invertible matrices

If AB = BA = I, then B is the **inverse** of A, written A⁻¹. A square matrix has an inverse only if its **determinant is not zero**. The inverse, when it exists, is unique, and **(AB)⁻¹ = B⁻¹A⁻¹**.

## Practise

1. If A is 2 × 3 and B is 3 × 4, what is the order of AB? Is BA defined? *(2 × 4; no)*
2. Show that A = [0 2; −2 0] is skew-symmetric.
3. Express [3 5; 1 −1] as the sum of a symmetric and a skew-symmetric matrix.
4. Give an example of two non-zero 2 × 2 matrices whose product is the zero matrix.
