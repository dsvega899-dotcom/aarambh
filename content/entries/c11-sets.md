---
title: Sets — types, operations, Venn diagrams and formulas
kind: note
exam: school
subject: c11-maths
topic: Sets
tags: Class 11, CBSE, NCERT, Maths, JEE
date: 2026-12-20
---
## What a set is

A **set** is a well-defined collection of objects. "Vowels of the English alphabet" is a set; "good students in a class" is not, because "good" is not well-defined.

**Two ways to write a set:**
- **Roster form:** A = {a, e, i, o, u}
- **Set-builder form:** A = {x : x is a vowel of the English alphabet}

## Types of sets

| Type | Meaning | Example |
|---|---|---|
| Empty (null) set ∅ | has no elements | {x : x is a natural number and x < 1} |
| Singleton | has exactly one element | {0} |
| Finite / infinite | can / cannot be counted to an end | {1, 2, 3} / the set of natural numbers |
| Equal sets | have exactly the same elements | {1, 2} = {2, 1} |
| Subset A ⊆ B | every element of A is in B | {1} ⊆ {1, 2} |
| Power set P(A) | the set of all subsets of A | if A has n elements, P(A) has **2ⁿ** elements |
| Universal set U | contains all sets under discussion | |

## Operations

- **Union** A ∪ B: elements in A or B or both.
- **Intersection** A ∩ B: elements in both A and B. If A ∩ B = ∅, the sets are **disjoint**.
- **Difference** A − B: elements in A but not in B.
- **Complement** A′: elements of U that are not in A.

## Important laws

- **De Morgan's laws:** (A ∪ B)′ = A′ ∩ B′, and (A ∩ B)′ = A′ ∪ B′
- Commutative: A ∪ B = B ∪ A. Associative: (A ∪ B) ∪ C = A ∪ (B ∪ C).
- Distributive: A ∪ (B ∩ C) = (A ∪ B) ∩ (A ∪ C).

## Counting formulas

- **n(A ∪ B) = n(A) + n(B) − n(A ∩ B)**
- n(A ∪ B ∪ C) = n(A) + n(B) + n(C) − n(A∩B) − n(B∩C) − n(A∩C) + n(A∩B∩C)

*Example:* In a class of 60 students, 25 play cricket, 20 play tennis and 10 play both. Students who play at least one = 25 + 20 − 10 = **35**, so **25** play neither.

## Practise

1. Write {x : x is a prime number less than 12} in roster form. *({2, 3, 5, 7, 11})*
2. If A has 3 elements, how many subsets does it have? *(8)*
3. If n(A) = 17, n(B) = 23 and n(A ∪ B) = 38, find n(A ∩ B). *(2)*
4. Prove De Morgan's first law with a Venn diagram.
