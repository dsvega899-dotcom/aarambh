---
title: Arithmetic Progressions
chapter: 5
summary: Lists of numbers that grow or shrink by a fixed step — what an arithmetic progression is, the first term and common difference, how to test whether a list is an AP, finite and infinite APs, the nth term aₙ = a + (n − 1)d, the nth term from the end, the sum of the first n terms Sₙ = (n/2)[2a + (n − 1)d] = (n/2)(a + l), Gauss's trick, aₙ = Sₙ − Sₙ₋₁, the arithmetic mean, and word problems on salaries, savings, interest, rows of plants, logs and prizes. NCERT Class 10 Mathematics, Chapter 5, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Mathematics, Class 10, Chapter 5, current rationalised book), in book order:

- ✅ 5.1 Introduction · patterns in nature · six everyday patterns (Reena's salary, ladder rungs, savings scheme, unit squares, Shakila's money box, pairs of rabbits)
- ✅ 5.2 Arithmetic Progressions · term, common difference, general form a, a + d, a + 2d, … · lists (i)–(v) · real-life APs (a)–(e) · finite and infinite APs · an AP needs both a and d · how to test a list · Examples 1–2 · Exercise 5.1
- ✅ 5.3 nth Term of an AP · Reena's salary in the 15th and 25th years · aₙ = a + (n − 1)d · last term l · Examples 3–10 (including the nth term from the end) · Exercise 5.2
- ✅ 5.4 Sum of First n Terms of an AP · Shakila's money box · Gauss and 1 + 2 + … + 100 · Sₙ = (n/2)[2a + (n − 1)d] and Sₙ = (n/2)(a + l) · remark aₙ = Sₙ − Sₙ₋₁ · Examples 11–16 · Exercise 5.3
- ✅ Exercise 5.4 (Optional, not from the examination point of view)
- ✅ 5.5 Summary · A note to the reader (arithmetic mean)
- ✅ All NCERT exercise questions solved (Exercise 5.1, 5.2, 5.3, 5.4)

> **CBSE 2026-27:** Arithmetic Progressions is part of **Unit II Algebra** (the Algebra unit carries **20 marks** in the board paper, shared with Polynomials, Linear Equations and Quadratic Equations). The syllabus lists: motivation for studying APs, **derivation of the nth term and of the sum of the first n terms**, and their **application to daily-life problems**. Everything in sections 5.1–5.4 is examinable. **Exercise 5.4 is optional** and NCERT says it is not from the examination point of view; it is solved below for practice.

## 5.1 Introduction

Nature is full of patterns: the petals of a sunflower, the cells of a honeycomb, the grains on a maize cob, the spirals on a pineapple or a pine cone. Everyday life has number patterns too. NCERT starts with six of them.

1. **Reena's salary.** Reena joins a job at ₹8000 a month and gets a raise of ₹500 every year. Her monthly salary in the 1st, 2nd, 3rd, … years is 8000, 8500, 9000, …
2. **Ladder rungs.** The rungs of a ladder get shorter by 2 cm each, going up. The bottom rung is 45 cm long, so the eight rungs from bottom to top are 45, 43, 41, 39, 37, 35, 33, 31 cm.
3. **A savings scheme.** Money becomes 5/4 times itself every 3 years. ₹8000 invested grows to ₹10000, ₹12500, ₹15625 and ₹19531.25 after 3, 6, 9 and 12 years.
4. **Unit squares.** A square of side 1, 2, 3, 4, … units holds 1², 2², 3², 4², … unit squares.
5. **Shakila's money box.** Shakila puts ₹100 into her daughter's money box on her first birthday, ₹150 on the second, ₹200 on the third, and so on: 100, 150, 200, 250, …
6. **Pairs of rabbits.** Begin with one pair. Each pair produces a new pair every month, starting from its second month, and no rabbit dies. The number of pairs at the start of months 1, 2, 3, 4, 5, 6 is 1, 1, 2, 3, 5, 8.

These patterns are of different kinds. In (1), (2) and (5) each number is got by **adding a fixed number** to the one before. In (3) each number is got by **multiplying by a fixed number** (5/4). In (4) the numbers are squares of 1, 2, 3, …, and in (6) each number (after the first two) is the sum of the two before it. This chapter studies the first kind: lists in which a fixed number is added each time.

![A ladder whose eight rungs get 2 cm shorter at each step: 45, 43, 41, 39, 37, 35, 33, 31 cm, an AP with common difference −2](diagrams/c10-maths/ch05-ladder-rungs.svg)

## 5.2 Arithmetic Progressions

Look at these lists:

- (i) 1, 2, 3, 4, … — each number is 1 more than the one before.
- (ii) 100, 70, 40, 10, … — each number is 30 less than the one before.
- (iii) −3, −2, −1, 0, … — each number is 1 more than the one before.
- (iv) 3, 3, 3, 3, … — every number is the same (0 is added each time).
- (v) −1.0, −1.5, −2.0, −2.5, … — each number is 0.5 less than the one before (−0.5 is added).

Each number in a list is called a **term**. In every list above, each term after the first is obtained by adding the **same fixed number** to the term before it.

**Definition.** An **arithmetic progression (AP)** is a list of numbers in which each term, except the first, is obtained by adding a fixed number to the preceding term. The fixed number is called the **common difference**, written **d**. It may be **positive, negative or zero**.

If the terms are written a₁, a₂, a₃, …, aₙ (so a₁ is the first term and aₙ the nth term), then

a₂ − a₁ = a₃ − a₂ = … = aₙ − aₙ₋₁ = d.

**General form of an AP.** With first term a and common difference d, the AP is

**a, a + d, a + 2d, a + 3d, …**

**More APs from daily life.** NCERT asks you to see why each of these is an AP:

- (a) Heights (in cm) of students standing in a queue for morning assembly: 147, 148, 149, …, 157 (d = 1).
- (b) Minimum temperatures (in °C) recorded in a city over a week of January, arranged in ascending order: −3.1, −3.0, −2.9, −2.8, −2.7, −2.6, −2.5 (d = 0.1).
- (c) The balance left on a loan of ₹1000 when 5% of the loan (₹50) is repaid every month: 950, 900, 850, 800, …, 50 (d = −50).
- (d) Cash prizes given to the toppers of Classes I to XII: ₹200, 250, 300, 350, …, 750 (d = 50).
- (e) Total savings after every month for 10 months when ₹50 is saved each month: 50, 100, 150, 200, 250, 300, 350, 400, 450, 500 (d = 50).

**Finite and infinite APs.** Lists (a)–(e) stop: each has a definite number of terms and a **last term**. Such an AP is a **finite AP**. Lists (i)–(v) go on for ever and have no last term; they are **infinite APs**.

**An AP is fixed by a and d.** Knowing only the first term is not enough. For example, with a = 6:

- d = 3 gives 6, 9, 12, 15, …
- d = −3 gives 6, 3, 0, −3, …

Some more APs built from a and d:

| a | d | AP |
|---|---|---|
| −7 | −2 | −7, −9, −11, −13, … |
| 1.0 | 0.1 | 1.0, 1.1, 1.2, 1.3, … |
| 0 | 1½ | 0, 1½, 3, 4½, 6, … |
| 2 | 0 | 2, 2, 2, 2, … |

**How to test whether a list is an AP.** Find a₂ − a₁, a₃ − a₂, a₄ − a₃, … (always a **later term minus the earlier term**, even when the later term is smaller). If all these differences are equal, the list is an AP and the common value is d.

- 6, 9, 12, 15, …: differences 3, 3, 3, so it is an AP with d = 3.
- 1, 1, 2, 3, 5, …: differences 0, 1, 1, 2 are not all equal, so it is **not** an AP.

**Example 1.** For the AP 3/2, 1/2, −1/2, −3/2, …, write the first term a and the common difference d.

*Solution.* a = 3/2. d = 1/2 − 3/2 = −1.

> Once you know a list is an AP, you can find d from **any two consecutive terms**: here −1/2 − 1/2 = −1 and −3/2 − (−1/2) = −1 as well.

**Example 2.** Which of these lists are APs? For each AP, write the next two terms.
(i) 4, 10, 16, 22, … (ii) 1, −1, −3, −5, … (iii) −2, 2, −2, 2, −2, … (iv) 1, 1, 1, 2, 2, 2, 3, 3, 3, …

*Solution.*
- (i) a₂ − a₁ = 6, a₃ − a₂ = 6, a₄ − a₃ = 6. It is an AP with d = 6. Next two terms: 22 + 6 = **28** and 28 + 6 = **34**.
- (ii) Differences: −1 − 1 = −2, −3 − (−1) = −2, −5 − (−3) = −2. It is an AP with d = −2. Next two terms: **−7** and **−9**.
- (iii) Differences: 2 − (−2) = 4, −2 − 2 = −4. These are not equal, so it is **not an AP**.
- (iv) Differences: 0, 0, 1, 0, 0, 1, … Not all equal, so it is **not an AP**.

## 5.3 nth Term of an AP

Go back to Reena: salary ₹8000 a month in the first year, with a ₹500 raise each year. Her salaries for the first five years are ₹8000, ₹8500, ₹9000, ₹9500, ₹10000. What will she earn in the 15th year, or the 25th? Writing every year out is slow, so look at the pattern:

- 1st year: 8000
- 2nd year: 8000 + 500 = 8000 + 1 × 500
- 3rd year: 8000 + 500 + 500 = 8000 + 2 × 500
- 4th year: 8000 + 3 × 500

The number of 500s added is **one less** than the year number. So the 15th-year salary is 8000 + 14 × 500 = **₹15000**, and the 25th-year salary is 8000 + 24 × 500 = **₹20000**.

**Formula for the nth term.** Let an AP have first term a₁ = a and common difference d. Then

- a₂ = a + d = a + (2 − 1)d
- a₃ = a₂ + d = a + 2d = a + (3 − 1)d
- a₄ = a₃ + d = a + 3d = a + (4 − 1)d

Each time, the multiple of d is one less than the position of the term. So the **nth term (general term)** is

> **aₙ = a + (n − 1)d**

**Last term.** If an AP has m terms, its last term aₘ is often written **l**, so l = a + (m − 1)d.

**Example 3.** Find the 10th term of the AP 2, 7, 12, …

*Solution.* a = 2, d = 7 − 2 = 5, n = 10.
a₁₀ = 2 + (10 − 1) × 5 = 2 + 45 = **47**.

**Example 4.** In the AP 21, 18, 15, …, which term is −81? Is any term 0? Give reasons.

*Solution.* a = 21, d = 18 − 21 = −3.
- Let aₙ = −81. Then 21 + (n − 1)(−3) = −81, so 24 − 3n = −81, 3n = 105, n = 35. **−81 is the 35th term.**
- Let aₙ = 0. Then 21 + (n − 1)(−3) = 0, so 24 − 3n = 0, n = 8. Since 8 is a positive integer, **the 8th term is 0**.

**Example 5.** Find the AP whose 3rd term is 5 and 7th term is 9.

*Solution.* a₃ = a + 2d = 5 … (1) and a₇ = a + 6d = 9 … (2).
Subtracting (1) from (2): 4d = 4, so d = 1. Then a = 5 − 2 = 3.
The AP is **3, 4, 5, 6, 7, …**

**Example 6.** Is 301 a term of the list 5, 11, 17, 23, …?

*Solution.* The differences are all 6, so it is an AP with a = 5, d = 6.
If 301 = aₙ, then 5 + (n − 1) × 6 = 301, so 6n − 1 = 301 and n = 302/6 = 151/3.
n must be a positive integer, and 151/3 is not. So **301 is not a term** of the list.

**Example 7.** How many two-digit numbers are divisible by 3?

*Solution.* They are 12, 15, 18, …, 99, an AP with a = 12, d = 3, aₙ = 99.
99 = 12 + (n − 1) × 3, so 87 = (n − 1) × 3, n − 1 = 29, n = 30.
**There are 30 two-digit numbers divisible by 3.**

**Example 8.** Find the 11th term from the last term (towards the first term) of the AP 10, 7, 4, …, −62.

*Solution.* a = 10, d = −3, l = −62.
Number of terms: −62 = 10 + (n − 1)(−3), so −72 = −3(n − 1), n − 1 = 24, n = 25.
The 11th term from the end is the (25 − 11 + 1)th = 15th term from the start:
a₁₅ = 10 + 14 × (−3) = 10 − 42 = **−32**.

*Alternative solution.* Write the AP backwards: −62, −59, −56, …, 10. This is an AP with a = −62 and d = 3. Its 11th term is −62 + 10 × 3 = **−32**.

> Why the 15th term and not the 14th? Counting from the end, the last term is the 1st, the 24th term is the 2nd, …, so the kth term from the end is the (n − k + 1)th term from the start. With n = 25 and k = 11 that is the 15th.

**In general:** the kth term from the end of an AP with n terms = l − (k − 1)d = a + (n − k)d.

**Example 9.** ₹1000 is invested at 8% simple interest per year. Find the interest at the end of each year. Do these form an AP? If so, find the interest at the end of 30 years.

*Solution.* Simple interest = (P × R × T)/100.
- End of 1st year: (1000 × 8 × 1)/100 = ₹80
- End of 2nd year: (1000 × 8 × 2)/100 = ₹160
- End of 3rd year: (1000 × 8 × 3)/100 = ₹240

Similarly ₹320, ₹400, … Each differs from the one before by 80, so **the interests form an AP** with a = 80, d = 80.
Interest at the end of 30 years: a₃₀ = 80 + 29 × 80 = 80 × 30 = **₹2400**.

**Example 10.** A flower bed has 23 rose plants in the first row, 21 in the second, 19 in the third, and so on, with 5 plants in the last row. How many rows are there?

*Solution.* 23, 21, 19, …, 5 is an AP with a = 23, d = −2, aₙ = 5.
5 = 23 + (n − 1)(−2), so −18 = −2(n − 1), n − 1 = 9, n = 10.
**The flower bed has 10 rows.**

## 5.4 Sum of First n Terms of an AP

Shakila puts ₹100 in the money box on her daughter's 1st birthday, ₹150 on the 2nd, ₹200 on the 3rd, and so on. How much will be in the box after the 21st birthday? Adding 21 numbers one by one is tedious; we want a formula.

**Gauss's idea.** When the mathematician Gauss was about 10, his teacher asked the class to add 1 to 100. Gauss answered **5050** almost at once. He wrote the sum twice, once forwards and once backwards, and added:

S = 1 + 2 + 3 + … + 99 + 100
S = 100 + 99 + 98 + … + 2 + 1

Adding term by term: 2S = 101 + 101 + … + 101 (100 times) = 10100, so S = **5050**.

**Deriving the sum formula.** Let the AP be a, a + d, a + 2d, …, a + (n − 1)d and let S be the sum of its first n terms.

S = a + (a + d) + (a + 2d) + … + [a + (n − 2)d] + [a + (n − 1)d] … (1)

Write the same terms in reverse order:

S = [a + (n − 1)d] + [a + (n − 2)d] + … + (a + d) + a … (2)

Add (1) and (2) term by term. Each pair adds up to 2a + (n − 1)d, and there are n pairs:

2S = n[2a + (n − 1)d]

> **Sₙ = (n/2)[2a + (n − 1)d]**

Since a + (n − 1)d = aₙ, this can also be written Sₙ = (n/2)[a + aₙ]. If the AP has only n terms, aₙ is the last term l, and

> **Sₙ = (n/2)(a + l)**

Use the second form when the first and last terms are known and d is not needed.

![The AP 2, 5, 8, 11, 14 drawn as blue columns and the same AP reversed as red columns on top: every column is a + l = 16 tall, so 2S = 5 × 16 and S = 40](diagrams/c10-maths/ch05-sum-rectangle.svg)

**Back to Shakila.** a = 100, d = 50, n = 21:
S₂₁ = (21/2)[2 × 100 + 20 × 50] = (21/2)(200 + 1000) = (21/2) × 1200 = **₹12600**.

> **Remark.** Sₙ is called the **sum to n terms**. Since Sₙ = (a₁ + a₂ + … + aₙ₋₁) + aₙ = Sₙ₋₁ + aₙ, the nth term is **aₙ = Sₙ − Sₙ₋₁**. (For n = 1, a₁ = S₁.)

**Example 11.** Find the sum of the first 22 terms of the AP 8, 3, −2, …

*Solution.* a = 8, d = 3 − 8 = −5, n = 22.
S₂₂ = (22/2)[2 × 8 + 21 × (−5)] = 11(16 − 105) = 11 × (−89) = **−979**.

**Example 12.** The sum of the first 14 terms of an AP is 1050 and its first term is 10. Find the 20th term.

*Solution.* S₁₄ = (14/2)[2 × 10 + 13d] = 7(20 + 13d) = 140 + 91d.
140 + 91d = 1050, so 91d = 910 and d = 10.
a₂₀ = 10 + 19 × 10 = **200**.

**Example 13.** How many terms of the AP 24, 21, 18, … must be taken so that their sum is 78?

*Solution.* a = 24, d = −3, Sₙ = 78.
78 = (n/2)[48 + (n − 1)(−3)] = (n/2)(51 − 3n), so 156 = 51n − 3n².
3n² − 51n + 156 = 0, that is n² − 17n + 52 = 0, so (n − 4)(n − 13) = 0.
n = 4 or n = 13. **Both answers are correct: the first 4 terms and the first 13 terms each add up to 78.**

> **Remark.** Both values work because a is positive and d is negative, so the terms eventually become negative. The 5th to 13th terms are 12, 9, 6, 3, 0, −3, −6, −9, −12, which add up to 0. So adding them to the first four terms (24 + 21 + 18 + 15 = 78) does not change the sum.

**Example 14.** Find the sum of (i) the first 1000 positive integers (ii) the first n positive integers.

*Solution.*
- (i) 1 + 2 + … + 1000: a = 1, l = 1000, n = 1000. S = (1000/2)(1 + 1000) = 500 × 1001 = **500500**.
- (ii) a = 1, l = n: Sₙ = **n(n + 1)/2**.

**Example 15.** Find the sum of the first 24 terms of the list whose nth term is aₙ = 3 + 2n.

*Solution.* a₁ = 5, a₂ = 7, a₃ = 9, …; aₙ − aₙ₋₁ = (3 + 2n) − (3 + 2n − 2) = 2 for every n, so the list is an AP with a = 5, d = 2.
S₂₄ = (24/2)[2 × 5 + 23 × 2] = 12(10 + 46) = 12 × 56 = **672**.

**Example 16.** A TV manufacturer made 600 sets in the 3rd year and 700 sets in the 7th year. Production rises by the same number every year. Find (i) production in the 1st year (ii) production in the 10th year (iii) total production in the first 7 years.

*Solution.* Production each year forms an AP. a₃ = a + 2d = 600 and a₇ = a + 6d = 700.
Subtracting: 4d = 100, d = 25, and a = 600 − 50 = 550.
- (i) **550 sets** in the 1st year.
- (ii) a₁₀ = 550 + 9 × 25 = **775 sets**.
- (iii) S₇ = (7/2)[2 × 550 + 6 × 25] = (7/2)(1100 + 150) = (7/2) × 1250 = **4375 sets**.

## 5.5 Summary

1. An **AP** is a list of numbers in which each term after the first is the previous term plus a fixed number d, the **common difference**. Its general form is a, a + d, a + 2d, a + 3d, …
2. A list a₁, a₂, a₃, … is an AP when the differences a₂ − a₁, a₃ − a₂, a₄ − a₃, … are all equal.
3. In an AP with first term a and common difference d, the **nth term** is **aₙ = a + (n − 1)d**.
4. The **sum of the first n terms** is **Sₙ = (n/2)[2a + (n − 1)d]**.
5. If l is the last term of a finite AP with n terms, the sum of all its terms is **S = (n/2)(a + l)**.

## A note to the reader: arithmetic mean

If three numbers a, b, c are in AP, then b − a = c − b, so 2b = a + c and

**b = (a + c)/2.**

The middle number b is called the **arithmetic mean** of a and c. For example, the arithmetic mean of 7 and 19 is (7 + 19)/2 = 13, and 7, 13, 19 is an AP.

## Key formulas

| Quantity | Formula |
|---|---|
| Common difference | d = aₙ − aₙ₋₁ (any term minus the one before it) |
| nth term | aₙ = a + (n − 1)d |
| kth term from the end (n terms, last term l) | l − (k − 1)d = a + (n − k)d |
| Number of terms from a to l | n = (l − a)/d + 1 |
| Sum of first n terms | Sₙ = (n/2)[2a + (n − 1)d] |
| Sum when last term is known | Sₙ = (n/2)(a + l) |
| nth term from sums | aₙ = Sₙ − Sₙ₋₁, a₁ = S₁ |
| Sum of first n natural numbers | n(n + 1)/2 |
| Three terms in AP | b = (a + c)/2; take them as a − d, a, a + d when their sum is given |

## Common mistakes

- **Wrong order when finding d.** Always use a later term minus the earlier one: for 10, 7, 4, … d = 7 − 10 = −3, not +3.
- **Using n instead of n − 1.** The 10th term is a + 9d, not a + 10d.
- **Accepting a non-integer n.** The number of a term must be a positive integer. If n comes out as a fraction or negative, the number is not a term (Example 6).
- **Throwing away a valid root.** In Example 13 both n = 4 and n = 13 are correct. Reject a root only if it is negative, fractional, or impossible in the situation (Exercise 5.3, Question 19).
- **"Between 10 and 250"** excludes 10 and 250 themselves; count only the multiples strictly inside.
- **Mixing up Sₙ and aₙ.** Sₙ is a total of n terms; aₙ is one term.

## NCERT exercise solutions

### Exercise 5.1

**1.** In which of these situations does the list of numbers form an AP, and why?
(i) The taxi fare after each km when the fare is ₹15 for the first km and ₹8 for each additional km.
(ii) The amount of air in a cylinder when a vacuum pump removes 1/4 of the air remaining in the cylinder at each stroke.
(iii) The cost of digging a well after every metre of digging, when it costs ₹150 for the first metre and the cost rises by ₹50 for each subsequent metre.
(iv) The amount in a bank account every year when ₹10000 is deposited at compound interest of 8% per annum.

(i) Fares after 1, 2, 3, 4 km: 15, 15 + 8 = 23, 31, 39, … The difference is always 8. **It is an AP** (a = 15, d = 8), because a fixed ₹8 is added for every km.

(ii) Let the air at the start be V. Each stroke leaves 3/4 of what was there: V, 3V/4, 9V/16, 27V/64, … Differences: 3V/4 − V = −V/4 and 9V/16 − 3V/4 = −3V/16. These are not equal, so **it is not an AP** (each term is got by multiplying by 3/4, not by adding a fixed number).

(iii) Cost after 1, 2, 3, … metres: 150, 150 + 50 = 200, 250, 300, … The difference is always 50. **It is an AP** (a = 150, d = 50).

(iv) Amount after 0, 1, 2, 3 years: 10000, 10000 × 1.08 = 10800, 10800 × 1.08 = 11664, 11664 × 1.08 = 12597.12, … Differences: 800, 864, 933.12 are not equal. **It is not an AP** (the amount is multiplied by 1.08 each year).

**2.** Write the first four terms of the AP when the first term a and common difference d are:
(i) a = 10, d = 10 (ii) a = −2, d = 0 (iii) a = 4, d = −3 (iv) a = −1, d = 1/2 (v) a = −1.25, d = −0.25

The terms are a, a + d, a + 2d, a + 3d.
- (i) **10, 20, 30, 40**
- (ii) **−2, −2, −2, −2**
- (iii) **4, 1, −2, −5**
- (iv) **−1, −1/2, 0, 1/2**
- (v) **−1.25, −1.50, −1.75, −2.00**

**3.** Write the first term and common difference of each AP:
(i) 3, 1, −1, −3, … (ii) −5, −1, 3, 7, … (iii) 1/3, 5/3, 9/3, 13/3, … (iv) 0.6, 1.7, 2.8, 3.9, …

- (i) a = 3, d = 1 − 3 = **−2**. So **a = 3, d = −2**.
- (ii) a = −5, d = −1 − (−5) = 4. So **a = −5, d = 4**.
- (iii) a = 1/3, d = 5/3 − 1/3 = 4/3. So **a = 1/3, d = 4/3**.
- (iv) a = 0.6, d = 1.7 − 0.6 = 1.1. So **a = 0.6, d = 1.1**.

**4.** Which of the following are APs? If a list is an AP, find d and write three more terms.

(i) 2, 4, 8, 16, …
Differences: 2, 4, 8 — not equal. **Not an AP.**

(ii) 2, 5/2, 3, 7/2, …
Differences: 1/2, 1/2, 1/2. **AP with d = 1/2.** Next three terms: **4, 9/2, 5**.

(iii) −1.2, −3.2, −5.2, −7.2, …
Differences: −2, −2, −2. **AP with d = −2.** Next three terms: **−9.2, −11.2, −13.2**.

(iv) −10, −6, −2, 2, …
Differences: 4, 4, 4. **AP with d = 4.** Next three terms: **6, 10, 14**.

(v) 3, 3 + √2, 3 + 2√2, 3 + 3√2, …
Differences: √2, √2, √2. **AP with d = √2.** Next three terms: **3 + 4√2, 3 + 5√2, 3 + 6√2**.

(vi) 0.2, 0.22, 0.222, 0.2222, …
Differences: 0.02, 0.002, 0.0002 — not equal. **Not an AP.**

(vii) 0, −4, −8, −12, …
Differences: −4, −4, −4. **AP with d = −4.** Next three terms: **−16, −20, −24**.

(viii) −1/2, −1/2, −1/2, −1/2, …
Differences: 0, 0, 0. **AP with d = 0.** Next three terms: **−1/2, −1/2, −1/2**.

(ix) 1, 3, 9, 27, …
Differences: 2, 6, 18 — not equal. **Not an AP.**

(x) a, 2a, 3a, 4a, …
Differences: a, a, a. **AP with d = a.** Next three terms: **5a, 6a, 7a**.

(xi) a, a², a³, a⁴, …
Differences: a² − a, a³ − a², … These are a(a − 1), a²(a − 1), …, which are equal only in special cases (a = 0 or a = 1), not in general. **Not an AP.**

(xii) √2, √8, √18, √32, …
Simplify: √2, 2√2, 3√2, 4√2. Differences: √2 each. **AP with d = √2.** Next three terms: 5√2, 6√2, 7√2, that is **√50, √72, √98**.

(xiii) √3, √6, √9, √12, …
Differences: √6 − √3 ≈ 0.717 and √9 − √6 = 3 − √6 ≈ 0.551 — not equal. **Not an AP.**

(xiv) 1², 3², 5², 7², …
That is 1, 9, 25, 49. Differences: 8, 16, 24 — not equal. **Not an AP.**

(xv) 1², 5², 7², 73, …
That is 1, 25, 49, 73. Differences: 24, 24, 24. **AP with d = 24.** Next three terms: **97, 121, 145**.

### Exercise 5.2

**1.** Fill in the blanks in the table, where a is the first term, d the common difference and aₙ the nth term.

| | a | d | n | aₙ |
|---|---|---|---|---|
| (i) | 7 | 3 | 8 | … |
| (ii) | −18 | … | 10 | 0 |
| (iii) | … | −3 | 18 | −5 |
| (iv) | −18.9 | 2.5 | … | 3.6 |
| (v) | 3.5 | 0 | 105 | … |

Use aₙ = a + (n − 1)d each time.
- (i) a₈ = 7 + 7 × 3 = **28**.
- (ii) 0 = −18 + 9d, so 9d = 18, **d = 2**.
- (iii) −5 = a + 17 × (−3) = a − 51, so **a = 46**.
- (iv) 3.6 = −18.9 + (n − 1) × 2.5, so (n − 1) × 2.5 = 22.5, n − 1 = 9, **n = 10**.
- (v) a₁₀₅ = 3.5 + 104 × 0 = **3.5**.

**2.** Choose the correct answer and justify it.
(i) The 30th term of the AP 10, 7, 4, … is (A) 97 (B) 77 (C) −77 (D) −87
(ii) The 11th term of the AP −3, −1/2, 2, … is (A) 28 (B) 22 (C) −38 (D) −48½

(i) a = 10, d = −3. a₃₀ = 10 + 29 × (−3) = 10 − 87 = −77. **Answer: (C) −77.**

(ii) a = −3, d = −1/2 − (−3) = 5/2. a₁₁ = −3 + 10 × 5/2 = −3 + 25 = 22. **Answer: (B) 22.**

**3.** Fill in the missing terms (shown as boxes) in these APs:
(i) 2, ☐, 26 (ii) ☐, 13, ☐, 3 (iii) 5, ☐, ☐, 9½ (iv) −4, ☐, ☐, ☐, ☐, 6 (v) ☐, 38, ☐, ☐, ☐, −22

(i) a = 2, a₃ = 26: 2 + 2d = 26, d = 12. Missing term: 2 + 12 = **14**. AP: 2, 14, 26.

(ii) a₂ = 13 and a₄ = 3: a + d = 13, a + 3d = 3, so 2d = −10, d = −5, a = 18. Missing terms: **18** and **8**. AP: 18, 13, 8, 3.

(iii) a = 5, a₄ = 19/2: 5 + 3d = 19/2, 3d = 9/2, d = 3/2. Missing terms: **13/2 (6½)** and **8**. AP: 5, 6½, 8, 9½.

(iv) a = −4, a₆ = 6: −4 + 5d = 6, d = 2. Missing terms: **−2, 0, 2, 4**. AP: −4, −2, 0, 2, 4, 6.

(v) a₂ = 38 and a₆ = −22: a + d = 38, a + 5d = −22, so 4d = −60, d = −15, a = 53. Missing terms: **53** (first), and **23, 8, −7**. AP: 53, 38, 23, 8, −7, −22.

**4.** Which term of the AP 3, 8, 13, 18, … is 78?

a = 3, d = 5. 3 + (n − 1) × 5 = 78, so (n − 1) × 5 = 75, n − 1 = 15, n = 16. **78 is the 16th term.**

**5.** Find the number of terms in each AP: (i) 7, 13, 19, …, 205 (ii) 18, 15½, 13, …, −47

(i) a = 7, d = 6, l = 205. 205 = 7 + (n − 1) × 6, so 198 = 6(n − 1), n − 1 = 33, **n = 34**.

(ii) a = 18, d = 15½ − 18 = −5/2, l = −47. −47 = 18 + (n − 1)(−5/2), so −65 = −(5/2)(n − 1), n − 1 = 26, **n = 27**.

**6.** Check whether −150 is a term of the AP 11, 8, 5, 2, …

a = 11, d = −3. If −150 = 11 + (n − 1)(−3), then −161 = −3(n − 1), n − 1 = 161/3, n = 164/3. This is not a positive integer, so **−150 is not a term** of the AP.

**7.** Find the 31st term of an AP whose 11th term is 38 and 16th term is 73.

a + 10d = 38 … (1), a + 15d = 73 … (2). Subtracting: 5d = 35, d = 7. From (1): a = 38 − 70 = −32.
a₃₁ = −32 + 30 × 7 = −32 + 210 = **178**.

**8.** An AP has 50 terms. Its 3rd term is 12 and its last term is 106. Find the 29th term.

a + 2d = 12 … (1), a + 49d = 106 … (2). Subtracting: 47d = 94, d = 2. From (1): a = 8.
a₂₉ = 8 + 28 × 2 = **64**.

**9.** The 3rd and 9th terms of an AP are 4 and −8. Which term of this AP is zero?

a + 2d = 4 … (1), a + 8d = −8 … (2). Subtracting: 6d = −12, d = −2. From (1): a = 8.
aₙ = 0: 8 + (n − 1)(−2) = 0, so n − 1 = 4, n = 5. **The 5th term is zero.**

**10.** The 17th term of an AP exceeds its 10th term by 7. Find the common difference.

a₁₇ − a₁₀ = (a + 16d) − (a + 9d) = 7d = 7, so **d = 1**.

**11.** Which term of the AP 3, 15, 27, 39, … will be 132 more than its 54th term?

a = 3, d = 12. a₅₄ = 3 + 53 × 12 = 639. The required term is 639 + 132 = 771.
3 + (n − 1) × 12 = 771, so (n − 1) × 12 = 768, n − 1 = 64, n = 65. **The 65th term.**

(Quicker: the term must be 132 ÷ 12 = 11 places after the 54th, that is the 65th.)

**12.** Two APs have the same common difference. The difference between their 100th terms is 100. What is the difference between their 1000th terms?

Let the APs have first terms a and b and common difference d.
100th terms: (a + 99d) − (b + 99d) = a − b = 100.
1000th terms: (a + 999d) − (b + 999d) = a − b = **100**.
When the common difference is the same, the difference between corresponding terms is always a − b.

**13.** How many three-digit numbers are divisible by 7?

The smallest three-digit multiple of 7 is 105 and the largest is 994. The list 105, 112, …, 994 is an AP with a = 105, d = 7.
994 = 105 + (n − 1) × 7, so 889 = 7(n − 1), n − 1 = 127, n = 128. **128 three-digit numbers are divisible by 7.**

**14.** How many multiples of 4 lie between 10 and 250?

The first multiple of 4 after 10 is 12; the last before 250 is 248. AP: 12, 16, …, 248 with a = 12, d = 4.
248 = 12 + (n − 1) × 4, so 236 = 4(n − 1), n − 1 = 59, n = 60. **There are 60 multiples of 4.**

**15.** For what value of n are the nth terms of the APs 63, 65, 67, … and 3, 10, 17, … equal?

First AP: a = 63, d = 2, so aₙ = 63 + 2(n − 1). Second AP: a = 3, d = 7, so aₙ = 3 + 7(n − 1).
63 + 2(n − 1) = 3 + 7(n − 1) gives 60 = 5(n − 1), n − 1 = 12, **n = 13**. (Both 13th terms equal 87.)

**16.** Find the AP whose 3rd term is 16 and whose 7th term exceeds its 5th term by 12.

a₇ − a₅ = (a + 6d) − (a + 4d) = 2d = 12, so d = 6.
a₃ = a + 2d = 16, so a = 16 − 12 = 4.
The AP is **4, 10, 16, 22, 28, …**

**17.** Find the 20th term from the last term of the AP 3, 8, 13, …, 253.

Reverse the AP: 253, 248, 243, …, 3 is an AP with a = 253, d = −5.
Its 20th term: 253 + 19 × (−5) = 253 − 95 = **158**.
(Check: the AP has n = (253 − 3)/5 + 1 = 51 terms, and the 20th from the end is the 51 − 20 + 1 = 32nd term: 3 + 31 × 5 = 158.)

**18.** The sum of the 4th and 8th terms of an AP is 24 and the sum of the 6th and 10th terms is 44. Find the first three terms.

(a + 3d) + (a + 7d) = 24, so 2a + 10d = 24, that is a + 5d = 12 … (1)
(a + 5d) + (a + 9d) = 44, so 2a + 14d = 44, that is a + 7d = 22 … (2)
Subtracting (1) from (2): 2d = 10, d = 5. From (1): a = 12 − 25 = −13.
The first three terms are **−13, −8, −3**.

**19.** Subba Rao started work in 1995 at an annual salary of ₹5000 and received an increment of ₹200 each year. In which year did his income reach ₹7000?

Salaries: 5000, 5200, 5400, … an AP with a = 5000, d = 200.
5000 + (n − 1) × 200 = 7000, so (n − 1) × 200 = 2000, n − 1 = 10, n = 11.
The 11th year of work, counting 1995 as the 1st, is 1995 + 10 = **2005**. His income reached ₹7000 in 2005.

**20.** Ramkali saved ₹5 in the first week of a year and then increased her weekly savings by ₹1.75. If in the nth week her weekly saving is ₹20.75, find n.

Weekly savings: 5, 6.75, 8.50, … an AP with a = 5, d = 1.75.
5 + (n − 1) × 1.75 = 20.75, so (n − 1) × 1.75 = 15.75, n − 1 = 9, **n = 10**.

### Exercise 5.3

**1.** Find the sum of these APs:
(i) 2, 7, 12, …, to 10 terms (ii) −37, −33, −29, …, to 12 terms (iii) 0.6, 1.7, 2.8, …, to 100 terms (iv) 1/15, 1/12, 1/10, …, to 11 terms

Use Sₙ = (n/2)[2a + (n − 1)d].

(i) a = 2, d = 5, n = 10. S₁₀ = 5[4 + 9 × 5] = 5 × 49 = **245**.

(ii) a = −37, d = 4, n = 12. S₁₂ = 6[−74 + 11 × 4] = 6 × (−30) = **−180**.

(iii) a = 0.6, d = 1.1, n = 100. S₁₀₀ = 50[1.2 + 99 × 1.1] = 50(1.2 + 108.9) = 50 × 110.1 = **5505**.

(iv) a = 1/15, d = 1/12 − 1/15 = (5 − 4)/60 = 1/60, n = 11.
S₁₁ = (11/2)[2/15 + 10/60] = (11/2)[8/60 + 10/60] = (11/2) × (18/60) = (11/2) × (3/10) = **33/20**.

**2.** Find the sums: (i) 7 + 10½ + 14 + … + 84 (ii) 34 + 32 + 30 + … + 10 (iii) −5 + (−8) + (−11) + … + (−230)

(i) a = 7, d = 7/2, l = 84. Number of terms: 84 = 7 + (n − 1)(7/2), so 77 = (7/2)(n − 1), n − 1 = 22, n = 23.
S = (23/2)(7 + 84) = (23/2) × 91 = 2093/2 = **1046½**.

(ii) a = 34, d = −2, l = 10. 10 = 34 + (n − 1)(−2), so n − 1 = 12, n = 13.
S = (13/2)(34 + 10) = (13/2) × 44 = **286**.

(iii) a = −5, d = −3, l = −230. −230 = −5 + (n − 1)(−3), so −225 = −3(n − 1), n − 1 = 75, n = 76.
S = (76/2)(−5 − 230) = 38 × (−235) = **−8930**.

**3.** In an AP:
(i) a = 5, d = 3, aₙ = 50; find n and Sₙ.
(ii) a = 7, a₁₃ = 35; find d and S₁₃.
(iii) a₁₂ = 37, d = 3; find a and S₁₂.
(iv) a₃ = 15, S₁₀ = 125; find d and a₁₀.
(v) d = 5, S₉ = 75; find a and a₉.
(vi) a = 2, d = 8, Sₙ = 90; find n and aₙ.
(vii) a = 8, aₙ = 62, Sₙ = 210; find n and d.
(viii) aₙ = 4, d = 2, Sₙ = −14; find n and a.
(ix) a = 3, n = 8, S = 192; find d.
(x) l = 28, S = 144, and there are 9 terms in all; find a.

(i) 50 = 5 + (n − 1) × 3, so n − 1 = 15, **n = 16**. Sₙ = (16/2)(5 + 50) = 8 × 55 = **440**.

(ii) 35 = 7 + 12d, so **d = 28/12 = 7/3**. S₁₃ = (13/2)(7 + 35) = (13/2) × 42 = **273**.

(iii) 37 = a + 11 × 3, so **a = 4**. S₁₂ = (12/2)(4 + 37) = 6 × 41 = **246**.

(iv) a + 2d = 15 … (1). S₁₀ = 5(2a + 9d) = 125, so 2a + 9d = 25 … (2).
From (1), 2a + 4d = 30. Subtracting from (2): 5d = −5, **d = −1**, so a = 17.
a₁₀ = 17 + 9 × (−1) = **8**.

(v) S₉ = (9/2)(2a + 8 × 5) = 75, so 2a + 40 = 150/9 = 50/3, 2a = 50/3 − 120/3 = −70/3, **a = −35/3**.
a₉ = −35/3 + 8 × 5 = −35/3 + 120/3 = **85/3**.

(vi) 90 = (n/2)[4 + (n − 1) × 8] = (n/2)(8n − 4) = n(4n − 2). So 4n² − 2n − 90 = 0, that is 2n² − n − 45 = 0, (2n + 9)(n − 5) = 0. n = −9/2 is rejected, so **n = 5**.
a₅ = 2 + 4 × 8 = **34**.

(vii) 210 = (n/2)(8 + 62) = 35n, so **n = 6**. 62 = 8 + 5d, so **d = 54/5**.

(viii) aₙ = a + (n − 1) × 2 = 4, so a = 6 − 2n.
Sₙ = (n/2)(a + aₙ) = (n/2)(6 − 2n + 4) = n(5 − n) = −14. So n² − 5n − 14 = 0, (n − 7)(n + 2) = 0. n = −2 is rejected, so **n = 7** and **a = 6 − 14 = −8**.

(ix) 192 = (8/2)[6 + 7d] = 4(6 + 7d), so 6 + 7d = 48, 7d = 42, **d = 6**.

(x) 144 = (9/2)(a + 28), so a + 28 = 32, **a = 4**.

**4.** How many terms of the AP 9, 17, 25, … must be taken to give a sum of 636?

a = 9, d = 8. 636 = (n/2)[18 + 8(n − 1)] = (n/2)(8n + 10) = n(4n + 5).
4n² + 5n − 636 = 0, so (n − 12)(4n + 53) = 0. n = −53/4 is rejected. **12 terms.**

**5.** The first term of an AP is 5, the last term is 45 and the sum is 400. Find the number of terms and the common difference.

400 = (n/2)(5 + 45) = 25n, so **n = 16**.
45 = 5 + 15d, so **d = 40/15 = 8/3**.

**6.** The first and last terms of an AP are 17 and 350. If the common difference is 9, how many terms are there and what is their sum?

350 = 17 + (n − 1) × 9, so 333 = 9(n − 1), n − 1 = 37, **n = 38**.
S = (38/2)(17 + 350) = 19 × 367 = **6973**.

**7.** Find the sum of the first 22 terms of an AP in which d = 7 and the 22nd term is 149.

149 = a + 21 × 7 = a + 147, so a = 2.
S₂₂ = (22/2)(2 + 149) = 11 × 151 = **1661**.

**8.** Find the sum of the first 51 terms of an AP whose second and third terms are 14 and 18.

d = 18 − 14 = 4, a = 14 − 4 = 10.
S₅₁ = (51/2)[20 + 50 × 4] = (51/2) × 220 = 51 × 110 = **5610**.

**9.** The sum of the first 7 terms of an AP is 49 and that of the first 17 terms is 289. Find the sum of the first n terms.

S₇ = (7/2)(2a + 6d) = 7(a + 3d) = 49, so a + 3d = 7 … (1)
S₁₇ = (17/2)(2a + 16d) = 17(a + 8d) = 289, so a + 8d = 17 … (2)
Subtracting: 5d = 10, d = 2, and a = 7 − 6 = 1.
Sₙ = (n/2)[2 + (n − 1) × 2] = (n/2)(2n) = **n²**.

**10.** Show that a₁, a₂, …, aₙ, … form an AP when aₙ is given by (i) aₙ = 3 + 4n (ii) aₙ = 9 − 5n. In each case find the sum of the first 15 terms.

(i) aₙ − aₙ₋₁ = (3 + 4n) − [3 + 4(n − 1)] = 4, the same for every n, so the terms form an AP with d = 4. The terms are 7, 11, 15, 19, …, so a = 7.
a₁₅ = 3 + 60 = 63. S₁₅ = (15/2)(7 + 63) = (15/2) × 70 = **525**.

(ii) aₙ − aₙ₋₁ = (9 − 5n) − [9 − 5(n − 1)] = −5, the same for every n, so the terms form an AP with d = −5. The terms are 4, −1, −6, −11, …, so a = 4.
a₁₅ = 9 − 75 = −66. S₁₅ = (15/2)(4 − 66) = (15/2) × (−62) = **−465**.

**11.** The sum of the first n terms of an AP is 4n − n². What is the first term (S₁)? What is the sum of the first two terms? What is the second term? Similarly find the 3rd, the 10th and the nth terms.

Sₙ = 4n − n².
- S₁ = 4 − 1 = 3, so **a₁ = 3**.
- **S₂** = 8 − 4 = **4**.
- **a₂** = S₂ − S₁ = 4 − 3 = **1**.
- S₃ = 12 − 9 = 3, so **a₃** = S₃ − S₂ = 3 − 4 = **−1**.
- S₁₀ = 40 − 100 = −60 and S₉ = 36 − 81 = −45, so **a₁₀** = −60 − (−45) = **−15**.
- aₙ = Sₙ − Sₙ₋₁ = (4n − n²) − [4(n − 1) − (n − 1)²] = 4n − n² − 4n + 4 + n² − 2n + 1 = **5 − 2n**.
(Check: 5 − 2 = 3, 5 − 4 = 1, 5 − 20 = −15.)

**12.** Find the sum of the first 40 positive integers divisible by 6.

They are 6, 12, 18, …, an AP with a = 6, d = 6, n = 40.
S₄₀ = 20[12 + 39 × 6] = 20 × 246 = **4920**.

**13.** Find the sum of the first 15 multiples of 8.

8, 16, 24, …: a = 8, d = 8, n = 15.
S₁₅ = (15/2)[16 + 14 × 8] = (15/2) × 128 = 15 × 64 = **960**.

**14.** Find the sum of the odd numbers between 0 and 50.

1, 3, 5, …, 49: a = 1, d = 2, l = 49. 49 = 1 + (n − 1) × 2 gives n = 25.
S = (25/2)(1 + 49) = 25 × 25 = **625**.

**15.** A contract on construction work has a penalty for delay: ₹200 for the first day, ₹250 for the second day, ₹300 for the third day, and so on, the penalty for each day being ₹50 more than for the day before. How much does the contractor pay as penalty if the work is delayed by 30 days?

Penalties form an AP: a = 200, d = 50, n = 30.
S₃₀ = 15[400 + 29 × 50] = 15(400 + 1450) = 15 × 1850 = **₹27750**.

**16.** ₹700 is to be used for seven cash prizes to students of a school for their overall academic performance. Each prize is ₹20 less than the prize before it. Find the value of each prize.

Let the largest prize be a. The prizes form an AP with d = −20, n = 7, S₇ = 700.
700 = (7/2)[2a + 6 × (−20)] = 7(a − 60), so a − 60 = 100, a = 160.
**The prizes are ₹160, ₹140, ₹120, ₹100, ₹80, ₹60 and ₹40.**

**17.** In a school, students plan to plant trees to reduce air pollution. Each section of a class plants as many trees as the class number: each section of Class I plants 1 tree, of Class II plants 2 trees, and so on up to Class XII. There are three sections of each class. How many trees will be planted?

Trees planted by Classes I, II, …, XII: 3 × 1, 3 × 2, …, 3 × 12, that is 3, 6, 9, …, 36, an AP with a = 3, d = 3, n = 12.
S₁₂ = (12/2)(3 + 36) = 6 × 39 = **234 trees**.

**18.** A spiral is made of successive semicircles with centres alternately at A and B, starting with centre A. The radii are 0.5 cm, 1.0 cm, 1.5 cm, 2.0 cm, … What is the total length of a spiral made of 13 consecutive semicircles? (Take π = 22/7.)

![Part of the spiral: semicircles with centres alternately at A (blue) and B (red) and radii 0.5, 1.0, 1.5, … cm; the full spiral has 13 semicircles](diagrams/c10-maths/ch05-semicircle-spiral.svg)

A semicircle of radius r has length πr. The lengths are π × 0.5, π × 1.0, π × 1.5, …, 13 terms, an AP with a = 0.5π, d = 0.5π.
Sum of the radii: (13/2)[2 × 0.5 + 12 × 0.5] = (13/2) × 7 = 45.5 cm.
Total length = π × 45.5 = (22/7) × (91/2) = **143 cm**.

**19.** 200 logs are stacked with 20 logs in the bottom row, 19 in the next row, 18 in the row after that, and so on. In how many rows are the 200 logs placed, and how many logs are in the top row?

Logs per row: 20, 19, 18, …, an AP with a = 20, d = −1, Sₙ = 200.
200 = (n/2)[40 − (n − 1)] = (n/2)(41 − n), so n² − 41n + 400 = 0, (n − 16)(n − 25) = 0.
n = 25 would give a₂₅ = 20 − 24 = −4 logs in the top row, which is impossible. So **n = 16 rows**.
Top row: a₁₆ = 20 − 15 = **5 logs**.

**20.** In a potato race, a bucket is placed at the starting point, 5 m from the first potato. The other potatoes are placed 3 m apart in a straight line; there are ten potatoes in the line. Each competitor starts from the bucket, picks up the nearest potato, runs back with it, drops it in the bucket, runs back for the next potato, and so on until all the potatoes are in the bucket. What is the total distance the competitor has to run?

The potatoes are 5, 8, 11, …, 32 m from the bucket. Each is fetched with a round trip, so the distances run are 2 × 5, 2 × 8, 2 × 11, …: 10, 16, 22, … m, an AP with a = 10, d = 6, n = 10.
S₁₀ = 5[20 + 9 × 6] = 5 × 74 = **370 m**.

### Exercise 5.4 (Optional)

> NCERT marks this exercise **optional** and says it is **not from the examination point of view**. It is good practice for strong students.

**1.** Which term of the AP 121, 117, 113, … is its first negative term?

a = 121, d = −4. aₙ = 121 − 4(n − 1) = 125 − 4n.
aₙ < 0 when 125 − 4n < 0, that is n > 31¼. The smallest such integer is n = 32.
a₃₁ = 1 and a₃₂ = −3. **The 32nd term (−3) is the first negative term.**

**2.** The sum of the third and seventh terms of an AP is 6 and their product is 8. Find the sum of the first sixteen terms of the AP.

(a + 2d) + (a + 6d) = 6, so 2a + 8d = 6, a + 4d = 3, a = 3 − 4d.
Then a + 2d = 3 − 2d and a + 6d = 3 + 2d. Their product: (3 − 2d)(3 + 2d) = 9 − 4d² = 8, so d² = 1/4, d = ±1/2.
- d = 1/2: a = 1. S₁₆ = 8[2 + 15/2] = 8 × 19/2 = **76**.
- d = −1/2: a = 5. S₁₆ = 8[10 − 15/2] = 8 × 5/2 = **20**.
**The sum is 76 or 20.**

**3.** A ladder has rungs 25 cm apart. The rungs decrease uniformly in length from 45 cm at the bottom to 25 cm at the top. The top and bottom rungs are 2½ m apart. What length of wood is needed for the rungs?

Distance between the top and bottom rungs = 2½ m = 250 cm. Number of gaps = 250/25 = 10, so the number of rungs = 10 + 1 = 11.
The rung lengths form an AP with a = 45, l = 25, n = 11.
Total length = (11/2)(45 + 25) = (11/2) × 70 = **385 cm** (3.85 m).

**4.** The houses in a row are numbered 1 to 49 consecutively. Show that there is a value of x such that the sum of the numbers of the houses before house x equals the sum of the numbers of the houses after it. Find x.

Sum of the houses before x: 1 + 2 + … + (x − 1) = (x − 1)x/2.
Sum of the houses after x: (x + 1) + … + 49 = (1 + 2 + … + 49) − (1 + 2 + … + x) = (49 × 50)/2 − x(x + 1)/2 = 1225 − x(x + 1)/2.
Setting them equal: (x² − x)/2 = 1225 − (x² + x)/2, so (x² − x + x² + x)/2 = 1225, x² = 1225, x = 35 (x must be positive).
**x = 35.** Check: 1 + … + 34 = 595 and 36 + … + 49 = 1225 − 630 = 595.

**5.** A small terrace at a football ground has 15 steps, each 50 m long and built of solid concrete. Each step has a rise of ¼ m and a tread of ½ m. Calculate the total volume of concrete needed to build the terrace.

The first (lowest) step is a solid block of length 50 m, tread ½ m and height ¼ m: volume = ¼ × ½ × 50 = 6.25 m³. The second step is a block of the same tread and length but height 2 × ¼ m (it stands on the ground), volume 2 × 6.25 = 12.5 m³; the third has height 3 × ¼ m, and so on.
Volumes: 6.25, 12.5, 18.75, … an AP with a = 6.25, d = 6.25, n = 15.
Total = (15/2)[12.5 + 14 × 6.25] = (15/2)(12.5 + 87.5) = (15/2) × 100 = **750 m³**.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** The first, second and last terms of an AP are a, b and c. Show that the sum of the AP is (a + c)(b + c − 2a) / [2(b − a)].

::: solve
Step: The common difference is d = second term − first term = b − a.
Step: Use l = a + (n − 1)d with l = c: c = a + (n − 1)(b − a), so n − 1 = (c − a)/(b − a).
Step: Then n = (c − a)/(b − a) + 1 = (c − a + b − a)/(b − a) = (b + c − 2a)/(b − a).
Step: Put this n into S = (n/2)(a + l) with l = c to get the required result.
Answer: Here the first term is a and the common difference is d = b − a. If there are n terms, the last term c = a + (n − 1)(b − a), so n − 1 = (c − a)/(b − a) and n = (c − a + b − a)/(b − a) = (b + c − 2a)/(b − a). The sum of n terms with first term a and last term c is S = (n/2)(a + c). Substituting n, S = (a + c)(b + c − 2a) / [2(b − a)]. Hence proved. For example, for 2, 5, …, 29 this gives (31 × 30)/6 = 155.
:::

**Q2.** A man repays a loan of ₹3250 by paying ₹20 in the first month and then increasing the payment by ₹15 every month. How long will it take him to clear the loan?

::: solve
Step: Monthly payments 20, 35, 50, … form an AP with a = 20, d = 15; the total paid after n months must be 3250.
Step: Sₙ = (n/2)[40 + 15(n − 1)] = (n/2)(15n + 25) = 3250, so 15n² + 25n − 6500 = 0.
Step: Divide by 5: 3n² + 5n − 1300 = 0. Discriminant = 25 + 15600 = 15625 = 125².
Step: n = (−5 + 125)/6 = 20; the other root (−5 − 125)/6 is negative and is rejected.
Answer: The monthly payments ₹20, ₹35, ₹50, … form an AP with first term a = 20 and common difference d = 15. If the loan is cleared in n months, Sₙ = (n/2)[2 × 20 + (n − 1) × 15] = 3250, which gives 3n² + 5n − 1300 = 0. Its discriminant is 25 + 15600 = 15625 = 125², so n = (−5 ± 125)/6, that is n = 20 or n = −65/3. The number of months cannot be negative, so n = 20. The loan is cleared in 20 months; the last payment is 20 + 19 × 15 = ₹305.
:::

### Long answer question (5 marks)

**Q3.** An AP has 37 terms. The sum of the three middle-most terms is 225 and the sum of the last three terms is 429. Find the AP, and the sum of all its terms.

::: solve
Step: With 37 terms, the middle term is the 19th, so the three middle-most terms are the 18th, 19th and 20th.
Step: a₁₈ + a₁₉ + a₂₀ = (a₁₉ − d) + a₁₉ + (a₁₉ + d) = 3a₁₉ = 225, so a₁₉ = a + 18d = 75.
Step: The last three are a₃₅, a₃₆, a₃₇; similarly 3a₃₆ = 429, so a₃₆ = a + 35d = 143.
Step: Subtracting: 17d = 68, d = 4, and a = 75 − 72 = 3.
Step: The AP is 3, 7, 11, …, 147, and S₃₇ = (37/2)(3 + 147) = 37 × 75 = 2775.
Answer: Let the first term be a and the common difference d. Since the AP has 37 terms, its middle term is the (37 + 1)/2 = 19th term, so the three middle-most terms are a₁₈, a₁₉ and a₂₀. These are three consecutive terms, so a₁₈ = a₁₉ − d and a₂₀ = a₁₉ + d, and their sum is 3a₁₉. Hence 3a₁₉ = 225, giving a₁₉ = 75, that is a + 18d = 75.
Answer: The last three terms are a₃₅, a₃₆ and a₃₇. By the same reasoning their sum is 3a₃₆ = 429, so a₃₆ = 143, that is a + 35d = 143. Subtracting the first equation from the second gives 17d = 68, so d = 4. Then a = 75 − 18 × 4 = 3. The last term is a₃₇ = 3 + 36 × 4 = 147.
Answer: So the AP is 3, 7, 11, 15, …, 147. As a check, a₁₈ + a₁₉ + a₂₀ = 71 + 75 + 79 = 225 and a₃₅ + a₃₆ + a₃₇ = 139 + 143 + 147 = 429, as given. The sum of all 37 terms is S₃₇ = (37/2)(a + l) = (37/2)(3 + 147) = 37 × 75 = 2775. The method of writing three consecutive terms as x − d, x, x + d is useful whenever the sum of such terms is given, because d cancels.
:::

## Practice questions

1. (1 mark) Find the common difference of the AP √3, √12, √27, √48, …
2. (1 mark) If k + 2, 4k − 6 and 3k − 2 are three consecutive terms of an AP, find k.
3. (2 marks) Find the 25th term of the AP −5, −5/2, 0, 5/2, …
4. (2 marks) Find the sum of all two-digit odd numbers.
5. (3 marks) The 5th term of an AP is 26 and the 10th term is 51. Find the 15th term and the sum of the first 15 terms.
6. (3 marks) The sum of the first n terms of an AP is 3n² + 5n. Find the AP and its 16th term.
7. (3 marks) How many terms of the AP 54, 51, 48, … must be taken so that their sum is 513? Explain the double answer.
8. (5 marks) The sum of the first 9 terms of an AP is 162, and the ratio of its 6th term to its 13th term is 1 : 2. Find the first term and the 15th term.
9. (5 marks) The sum of three numbers in AP is 27 and their product is 648. Find the numbers.
10. (Case-based, 4 marks) A school auditorium has 20 seats in the first row, and each row after that has 2 more seats than the row in front of it. There are 25 rows. (i) How many seats are in the 10th row? (ii) Which row has 60 seats? (iii) What is the total number of seats in the auditorium?

### Answers

1. √12 = 2√3, √27 = 3√3, √48 = 4√3, so the AP is √3, 2√3, 3√3, … and **d = √3**.
2. 2(4k − 6) = (k + 2) + (3k − 2), so 8k − 12 = 4k, **k = 3** (terms 5, 6, 7).
3. a = −5, d = 5/2. a₂₅ = −5 + 24 × 5/2 = −5 + 60 = **55**.
4. 11, 13, …, 99: n = (99 − 11)/2 + 1 = 45. S = (45/2)(11 + 99) = **2475**.
5. a + 4d = 26, a + 9d = 51, so d = 5, a = 6. a₁₅ = 6 + 70 = **76**. S₁₅ = (15/2)(6 + 76) = **615**.
6. a₁ = S₁ = 8; aₙ = Sₙ − Sₙ₋₁ = 6n + 2. The AP is **8, 14, 20, 26, …** and a₁₆ = **98**.
7. 513 = (n/2)[108 − 3(n − 1)], so n² − 37n + 342 = 0, (n − 18)(n − 19) = 0, **n = 18 or 19**. Both are correct because the 19th term is 54 − 54 = 0, which does not change the sum.
8. (9/2)(2a + 8d) = 162 gives a + 4d = 18. (a + 5d)/(a + 12d) = 1/2 gives a = 2d. So 6d = 18, d = 3, **a = 6**, and **a₁₅ = 6 + 14 × 3 = 48**.
9. Take the numbers as a − d, a, a + d. 3a = 27, a = 9. 9(81 − d²) = 648, so d² = 9, d = ±3. The numbers are **6, 9, 12** (or 12, 9, 6).
10. a = 20, d = 2. (i) a₁₀ = 20 + 9 × 2 = **38 seats**. (ii) 20 + 2(n − 1) = 60 gives n − 1 = 20, **the 21st row**. (iii) S₂₅ = (25/2)(40 + 24 × 2) = (25/2) × 88 = **1100 seats**.
