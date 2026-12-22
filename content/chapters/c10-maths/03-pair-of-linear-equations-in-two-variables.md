---
title: Pair of Linear Equations in Two Variables
chapter: 3
summary: What a pair of linear equations in two variables is, how to solve it by drawing both lines on a graph, what intersecting, coincident and parallel lines mean, how to read consistency and the number of solutions from the ratios a₁/a₂, b₁/b₂ and c₁/c₂, the substitution and elimination methods, and how to turn word problems on ages, money, digits, fractions and fares into a pair of equations. NCERT Class 10 Mathematics, Chapter 3, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Mathematics, Class 10, Chapter 3, current rationalised book), in book order:

- ✅ 3.1 Introduction · Akhila's fair problem (Giant Wheel and Hoopla) · linear equation in two variables ax + by + c = 0 · pair of linear equations and its general form
- ✅ 3.2 Graphical Method of Solution of a Pair of Linear Equations · intersecting, coincident and parallel lines · consistent, inconsistent and dependent pairs · Table 3.1 and the ratio conditions · Examples 1–3
- ✅ 3.3 Algebraic Methods of Solving a Pair of Linear Equations
- ✅ 3.3.1 Substitution Method · Examples 4–7 · the three steps of the method · remark on the name
- ✅ 3.3.2 Elimination Method · Examples 8–10 · the four steps of the method · remarks after Example 8
- ✅ 3.4 Summary
- ✅ All NCERT exercise questions solved (Exercise 3.1, 3.2, 3.3)

> **CBSE 2026-27:** This chapter is part of **Unit II Algebra** (20 marks for the whole unit). The board syllabus covers: a pair of linear equations in two variables and its **graphical solution**, **consistency and inconsistency**, the **algebraic conditions for the number of solutions** (the ratio tests), solution by **substitution** and by **elimination**, and simple situational problems. The cross-multiplication method and "equations reducible to a pair of linear equations" were removed from the book in rationalisation and are **not** in the syllabus, so they are not covered here.

## 3.1 Introduction

**The fair problem.** Akhila goes to a fair with ₹20. She wants to ride the Giant Wheel and play Hoopla (throwing a ring over an item kept in a stall to win it). She plays Hoopla **half as many times** as she rides the Giant Wheel. One ride costs **₹3** and one game of Hoopla costs **₹4**. She spends all ₹20. How many rides did she have, and how many times did she play Hoopla?

Let the number of rides be x and the number of Hoopla games be y. Then the two facts become:

- Hoopla games are half the rides: **y = ½x** … (1)
- Total money spent is ₹20: **3x + 4y = 20** … (2)

These two equations must be true **at the same time**. Solving them (you will learn how in this chapter) gives x = 4 and y = 2: four rides cost ₹12 and two games cost ₹8, total ₹20. ✔

**Linear equation in two variables.** An equation that can be written as

**ax + by + c = 0**, where a, b, c are real numbers and a and b are **not both zero**,

is a linear equation in two variables x and y. For example, 2x + 3y = 5, x − 2y − 3 = 0 and x = 4y are all linear equations in two variables (the last one is x − 4y + 0 = 0).

- A **solution** is a pair of values (x, y) that makes both sides equal. For 2x + 3y = 5, the pair x = 1, y = 1 is a solution because 2 + 3 = 5.
- A single linear equation in two variables has **infinitely many** solutions.
- Its graph is a **straight line**: every solution is a point on the line, and every point on the line is a solution.

**Pair of linear equations in two variables.** Two linear equations in the **same two variables** x and y, taken together, form a pair of linear equations. Its general form is

**a₁x + b₁y + c₁ = 0** and **a₂x + b₂y + c₂ = 0**,

where a₁, b₁, c₁, a₂, b₂, c₂ are real numbers, a₁² + b₁² ≠ 0 and a₂² + b₂² ≠ 0 (that is, a₁ and b₁ are not both zero, and a₂ and b₂ are not both zero).

Examples: 2x + 3y − 7 = 0 and 9x − 2y + 8 = 0; or 5x = y and −7x + 2y + 3 = 0.

A **solution of the pair** is a pair of values of x and y that satisfies **both** equations at once. In this chapter we find such solutions in two ways: by drawing graphs, and by algebra.

## 3.2 Graphical Method of Solution of a Pair of Linear Equations

Each equation of the pair is a straight line. When two lines are drawn in the same plane, exactly one of three things happens:

1. **The lines intersect at one point.** That point lies on both lines, so it is the **only** common solution: the pair has a **unique solution**.
2. **The lines coincide** (one lies exactly on top of the other). Every point of the line is common, so the pair has **infinitely many solutions**.
3. **The lines are parallel.** They never meet, so there is **no common point** and the pair has **no solution**.

![Three small graphs: two lines meeting at (4, 2); two equations drawing the same line; two parallel lines that never meet](diagrams/c10-maths/ch03-three-cases.svg)

**Names for the three situations:**

- A pair that has **no solution** is called **inconsistent**.
- A pair that has **at least one solution** is called **consistent**.
- A pair of equations that are **equivalent** (one is a non-zero multiple of the other) has infinitely many solutions and is called **dependent**. A dependent pair is always consistent.

So intersecting lines → consistent (unique solution); coincident lines → dependent and consistent (infinitely many solutions); parallel lines → inconsistent (no solution).

**Table 3.1: what the coefficients tell us.** Look at three pairs, one of each kind, and compare the ratios of their coefficients.

| Pair of lines | a₁/a₂ | b₁/b₂ | c₁/c₂ | Comparing the ratios | Graph | Algebraic meaning |
|---|---|---|---|---|---|---|
| x − 2y = 0 and 3x + 4y − 20 = 0 | 1/3 | −2/4 | 0/(−20) | a₁/a₂ ≠ b₁/b₂ | Intersecting lines | Exactly one solution (unique) |
| 2x + 3y − 9 = 0 and 4x + 6y − 18 = 0 | 2/4 | 3/6 | −9/(−18) | a₁/a₂ = b₁/b₂ = c₁/c₂ | Coincident lines | Infinitely many solutions |
| x + 2y − 4 = 0 and 2x + 4y − 12 = 0 | 1/2 | 2/4 | −4/(−12) | a₁/a₂ = b₁/b₂ ≠ c₁/c₂ | Parallel lines | No solution |

(In the first row the lines meet at (4, 2): 4 − 2 × 2 = 0 and 3 × 4 + 4 × 2 − 20 = 0.)

**The ratio conditions.** For the pair a₁x + b₁y + c₁ = 0 and a₂x + b₂y + c₂ = 0:

| Condition | Lines | Number of solutions | Pair is |
|---|---|---|---|
| a₁/a₂ ≠ b₁/b₂ | intersecting | exactly one | consistent |
| a₁/a₂ = b₁/b₂ = c₁/c₂ | coincident | infinitely many | dependent (consistent) |
| a₁/a₂ = b₁/b₂ ≠ c₁/c₂ | parallel | none | inconsistent |

The **converse** is also true: if the lines intersect, a₁/a₂ ≠ b₁/b₂; if they coincide, all three ratios are equal; if they are parallel, the first two ratios are equal but the third is different. You can check this with more examples of your own.

*Why it works (idea only):* if a₁/a₂ = b₁/b₂, the two lines have the same slope, so they are either parallel or the same line; whether they coincide then depends on c₁/c₂.

**How to solve a pair graphically:**

1. For each equation, make a small table of at least two (better three) points, choosing values of x that give whole-number y.
2. Plot the points of both equations on the same axes with the same scale, and draw the two lines.
3. Read the result: the point where they meet is the solution; if they coincide there are infinitely many solutions; if they are parallel there is none.
4. Check the answer by putting it back in both equations.

**Example 1.** Check graphically whether the pair x + 3y = 6 and 2x − 3y = 12 is consistent. If it is, solve it graphically.

*Solution.* Tables of values:

| x + 3y = 6 | | |
|---|---|---|
| x | 0 | 6 |
| y | 2 | 0 |
| point | A(0, 2) | B(6, 0) |

| 2x − 3y = 12 | | |
|---|---|---|
| x | 0 | 3 |
| y | −4 | −2 |
| point | P(0, −4) | Q(3, −2) |

Plot A and B and join them; plot P and Q and join them. The line PQ, when extended, passes through B(6, 0), so the two lines **meet at B(6, 0)**.

![Graph of x + 3y = 6 through A(0, 2) and B(6, 0), and 2x − 3y = 12 through P(0, −4) and Q(3, −2); the lines meet at B(6, 0)](diagrams/c10-maths/ch03-example1-graph.svg)

The lines intersect, so the pair is **consistent**, and the solution is **x = 6, y = 0**. Check: 6 + 0 = 6 ✔ and 12 − 0 = 12 ✔.

**Example 2.** Find graphically whether the pair 5x − 8y + 1 = 0 and 3x − (24/5)y + 3/5 = 0 has no solution, a unique solution or infinitely many solutions.

*Solution.* Multiply the second equation by 5/3:

(5/3) × 3x − (5/3) × (24/5)y + (5/3) × (3/5) = 0 gives 5x − 8y + 1 = 0,

which is exactly the first equation. So both equations represent the **same line**: the lines are **coincident** and the pair has **infinitely many solutions**. (Ratio check: a₁/a₂ = 5/3, b₁/b₂ = −8/(−24/5) = 5/3, c₁/c₂ = 1/(3/5) = 5/3, all equal.) Plot a few points of each equation, such as (−1/5, 0) and (3, 2) (both satisfy both equations), and you will see one line.

**Example 3.** Champa went to a sale to buy some pants and skirts. When her friends asked how many of each she had bought, she said: "The number of skirts is two less than twice the number of pants. Also, the number of skirts is four less than four times the number of pants." Help her friends find the numbers.

*Solution.* Let the number of pants be x and the number of skirts be y. Then

y = 2x − 2 … (1)  and  y = 4x − 4 … (2)

| y = 2x − 2 | | |
|---|---|---|
| x | 2 | 0 |
| y | 2 | −2 |

| y = 4x − 4 | | |
|---|---|---|
| x | 0 | 1 |
| y | −4 | 0 |

Plotting and drawing both lines, they **meet at (1, 0)**. So x = 1, y = 0: Champa bought **1 pair of pants and no skirts**.

Check with the conditions: twice the pants minus 2 = 2 − 2 = 0 skirts ✔; four times the pants minus 4 = 4 − 4 = 0 skirts ✔.

## 3.3 Algebraic Methods of Solving a Pair of Linear Equations

The graphical method is clear but not always convenient. If the solution is something like (√3, 2√7), (−1.75, 3.3) or (4/13, 1/19), it is very hard to read it accurately from a graph. So we also need exact **algebraic** methods. Two are studied here: substitution and elimination.

### 3.3.1 Substitution Method

**Example 4.** Solve by substitution: 7x − 15y = 2 … (1) and x + 2y = 3 … (2).

*Solution.*

Step 1: From (2), express x in terms of y: x = 3 − 2y … (3)

Step 2: Put this value of x in (1):

7(3 − 2y) − 15y = 2

21 − 14y − 15y = 2

−29y = −19

**y = 19/29**

Step 3: Put y = 19/29 in (3): x = 3 − 2 × (19/29) = 3 − 38/29 = (87 − 38)/29 = **49/29**.

So **x = 49/29, y = 19/29**.

Verification: 7 × (49/29) − 15 × (19/29) = (343 − 285)/29 = 58/29 = 2 ✔ and 49/29 + 38/29 = 87/29 = 3 ✔.

> **Remark:** The method is called *substitution* because we replace (substitute) one variable by its expression in terms of the other variable.

**Steps of the substitution method:**

- **Step 1:** From either equation (choose the more convenient one), find the value of one variable, say y, in terms of the other variable x.
- **Step 2:** Substitute this value of y in the other equation. This gives an equation in one variable x, which can be solved. Sometimes, as in Examples 6 and 7 below, you get a statement with **no variable left**:
  - if the statement is **true** (like 18 = 18), the pair has **infinitely many solutions**;
  - if the statement is **false** (like −4 = 0), the pair has **no solution** (it is inconsistent).
- **Step 3:** Substitute the value of x from Step 2 in the expression of Step 1 to get y.

**Example 5.** Aftab tells his daughter: "Seven years ago I was seven times as old as you were then. Also, three years from now I shall be three times as old as you will be." Find their present ages by substitution.

*Solution.* Let Aftab's present age be s years and his daughter's present age be t years.

Seven years ago: s − 7 = 7(t − 7), so s − 7 = 7t − 49, that is **s − 7t + 42 = 0** … (1)

Three years from now: s + 3 = 3(t + 3), so s + 3 = 3t + 9, that is **s − 3t = 6** … (2)

From (2): s = 3t + 6. Put this in (1):

(3t + 6) − 7t + 42 = 0

−4t + 48 = 0

**t = 12**

Then s = 3 × 12 + 6 = **42**.

Aftab is **42 years** old and his daughter is **12 years** old.

Check: seven years ago they were 35 and 5, and 35 = 7 × 5 ✔; in three years they will be 45 and 15, and 45 = 3 × 15 ✔.

**Example 6.** In a shop, 2 pencils and 3 erasers cost ₹9, and 4 pencils and 6 erasers cost ₹18. Find the cost of each pencil and each eraser.

*Solution.* Let one pencil cost ₹x and one eraser cost ₹y. Then

2x + 3y = 9 … (1)  and  4x + 6y = 18 … (2)

From (1): x = (9 − 3y)/2. Put it in (2):

4 × (9 − 3y)/2 + 6y = 18

18 − 6y + 6y = 18

**18 = 18**

This is true for **every** value of y, so we cannot find a particular y. The pair has **infinitely many solutions** (the second equation is just the first multiplied by 2: the lines coincide). Hence a **unique** cost of a pencil and an eraser **cannot be found** from this information; many different prices fit, for example ₹3 and ₹1, or ₹1.50 and ₹2.

**Example 7.** Two rails are represented by the equations x + 2y − 4 = 0 and 2x + 4y − 12 = 0. Will the rails cross each other?

*Solution.* From x + 2y − 4 = 0: x = 4 − 2y … (1). Put this in the second equation:

2(4 − 2y) + 4y − 12 = 0

8 − 4y + 4y − 12 = 0

**−4 = 0**

This is **false**, so there is no value of y that satisfies both equations. The pair has **no solution**: the lines are parallel and the **rails will not cross** each other.

### 3.3.2 Elimination Method

In this method we make the coefficients of one variable equal (in size) in both equations, and then add or subtract the equations so that this variable **disappears** (is eliminated).

**Example 8.** The ratio of the incomes of two persons is 9 : 7 and the ratio of their expenditures is 4 : 3. If each of them saves ₹2000 per month, find their monthly incomes.

*Solution.* Let the incomes be ₹9x and ₹7x, and the expenditures be ₹4y and ₹3y. Savings = income − expenditure, so

9x − 4y = 2000 … (1)

7x − 3y = 2000 … (2)

Step 1: To eliminate y, make its coefficients equal. Multiply (1) by 3 and (2) by 4:

27x − 12y = 6000 … (3)

28x − 12y = 8000 … (4)

Step 2: Subtract (3) from (4):

(28x − 27x) − (12y − 12y) = 8000 − 6000, so **x = 2000**.

Step 3: Put x = 2000 in (1): 18000 − 4y = 2000, so 4y = 16000 and **y = 4000**.

Their monthly incomes are 9 × 2000 = **₹18,000** and 7 × 2000 = **₹14,000**.

Check: expenditures are ₹16,000 and ₹12,000 (ratio 4 : 3 ✔); savings are 18000 − 16000 = 2000 ✔ and 14000 − 12000 = 2000 ✔.

> **Remarks:** (1) The same answer is obtained if you eliminate x first instead of y; try it (multiply (1) by 7 and (2) by 9). (2) You could also solve this example by substitution or by drawing graphs. Try them and see which method is most convenient here.

**Steps of the elimination method:**

- **Step 1:** Multiply both equations by suitable non-zero constants so that the coefficients of one variable (x or y) become numerically equal.
- **Step 2:** Add or subtract one equation from the other so that this variable is eliminated. If you get an equation in one variable, go to Step 3. If **both variables disappear**:
  - a **true** statement (like 0 = 0) means **infinitely many solutions**;
  - a **false** statement (like 0 = 9) means **no solution**.
- **Step 3:** Solve the equation in one variable (x or y).
- **Step 4:** Substitute this value in either original equation to get the other variable.

**Example 9.** Use elimination to find all possible solutions of 2x + 3y = 8 … (1) and 4x + 6y = 7 … (2).

*Solution.* Multiply (1) by 2 so that the coefficients of x match: 4x + 6y = 16 … (3). Subtract (2) from (3):

(4x − 4x) + (6y − 6y) = 16 − 7, that is **0 = 9**.

This is **false**, so the pair has **no solution** (the lines are parallel; check: 2/4 = 3/6 ≠ 8/7).

**Example 10.** The sum of a two-digit number and the number obtained by reversing its digits is 66. If the digits of the number differ by 2, find the number. How many such numbers are there?

*Solution.* Let the tens digit be x and the units digit be y. The number is 10x + y, and the reversed number is 10y + x.

Sum: (10x + y) + (10y + x) = 66, so 11x + 11y = 66, that is **x + y = 6** … (1)

The digits differ by 2, so either x − y = 2 … (2) or y − x = 2 … (3).

*Case 1:* (1) and (2). Adding: 2x = 8, so x = 4 and y = 2. The number is **42**.

*Case 2:* (1) and (3). Adding: 2y = 8, so y = 4 and x = 2. The number is **24**.

There are **two such numbers: 42 and 24**. Check: 42 + 24 = 66 ✔ and the digits differ by 2 ✔. (Neither number has a zero digit, so reversing gives a proper two-digit number in both cases.)

## 3.4 Summary

- A pair of linear equations in two variables x and y can be solved by the **graphical method** or by **algebraic methods** (substitution and elimination).
- **Graphically**, the two lines may:
  - **intersect at one point** → the pair is consistent with a **unique solution**;
  - **coincide** → the pair is dependent (consistent) with **infinitely many solutions**;
  - **be parallel** → the pair is inconsistent with **no solution**.
- **Ratio tests** for a₁x + b₁y + c₁ = 0 and a₂x + b₂y + c₂ = 0:
  - a₁/a₂ ≠ b₁/b₂: consistent, unique solution;
  - a₁/a₂ = b₁/b₂ = c₁/c₂: dependent, infinitely many solutions;
  - a₁/a₂ = b₁/b₂ ≠ c₁/c₂: inconsistent, no solution.
- In the algebraic methods, if both variables vanish and a **true** statement is left, there are infinitely many solutions; a **false** statement means no solution.
- Many everyday problems (ages, prices, fares, digits, fractions) can be written as a pair of linear equations and solved.

## Key formulas

| Idea | Rule |
|---|---|
| General pair | a₁x + b₁y + c₁ = 0, a₂x + b₂y + c₂ = 0 |
| Unique solution | a₁/a₂ ≠ b₁/b₂ |
| Infinitely many solutions | a₁/a₂ = b₁/b₂ = c₁/c₂ |
| No solution | a₁/a₂ = b₁/b₂ ≠ c₁/c₂ |
| Two-digit number with tens digit x, units digit y | 10x + y; reversed: 10y + x |
| Savings | income − expenditure |

## Common mistakes

- Writing the equations in the form ax + by = c and then comparing c-values with the wrong sign. The ratio c₁/c₂ is the same either way, as long as **both** equations are written in the same form.
- Using only two points when drawing a line: a third point is a useful check against a plotting slip.
- Forgetting that "consistent" includes the coincident case (infinitely many solutions).
- In age problems, adding years to only one person: "five years ago" applies to **both** ages.
- Stopping after finding one variable: always find both and **check** them in the original equations, and see that the answer makes sense (a number of pencils cannot be negative).

## NCERT exercise solutions

### Exercise 3.1

**1.** Form the pair of linear equations in each problem and find the solutions graphically.

(i) 10 students of Class X took part in a Mathematics quiz. The number of girls is 4 more than the number of boys. Find the numbers of boys and girls who took part.

(ii) 5 pencils and 7 pens together cost ₹50, whereas 7 pencils and 5 pens together cost ₹46. Find the cost of one pencil and of one pen.

(i) Let the number of girls be x and the number of boys be y. Then

x + y = 10 … (1)  and  x − y = 4 … (2)

| x + y = 10 | | | |
|---|---|---|---|
| x | 5 | 4 | 6 |
| y | 5 | 6 | 4 |

| x − y = 4 | | | |
|---|---|---|---|
| x | 4 | 5 | 6 |
| y | 0 | 1 | 2 |

Plot both sets of points on the same axes and draw the two lines. They meet at **(7, 3)**. So **7 girls and 3 boys** took part. Check: 7 + 3 = 10 ✔, 7 − 3 = 4 ✔.

(ii) Let one pencil cost ₹x and one pen cost ₹y. Then

5x + 7y = 50 … (1)  and  7x + 5y = 46 … (2)

| 5x + 7y = 50 | | | |
|---|---|---|---|
| x | 3 | 10 | −4 |
| y | 5 | 0 | 10 |

| 7x + 5y = 46 | | | |
|---|---|---|---|
| x | 3 | 8 | −2 |
| y | 5 | −2 | 12 |

The two lines meet at **(3, 5)**. So **one pencil costs ₹3 and one pen costs ₹5**. Check: 15 + 35 = 50 ✔ and 21 + 25 = 46 ✔.

**2.** By comparing the ratios a₁/a₂, b₁/b₂ and c₁/c₂, find whether the lines of each pair intersect at a point, are parallel or coincide.

(i) 5x − 4y + 8 = 0, 7x + 6y − 9 = 0

(ii) 9x + 3y + 12 = 0, 18x + 6y + 24 = 0

(iii) 6x − 3y + 10 = 0, 2x − y + 9 = 0

(i) a₁/a₂ = 5/7, b₁/b₂ = −4/6 = −2/3. Since 5/7 ≠ −2/3, the lines **intersect at a point**.

(ii) a₁/a₂ = 9/18 = 1/2, b₁/b₂ = 3/6 = 1/2, c₁/c₂ = 12/24 = 1/2. All three ratios are equal, so the lines are **coincident**.

(iii) a₁/a₂ = 6/2 = 3, b₁/b₂ = −3/(−1) = 3, c₁/c₂ = 10/9. Since a₁/a₂ = b₁/b₂ ≠ c₁/c₂, the lines are **parallel**.

**3.** By comparing the ratios, find whether each pair of equations is consistent or inconsistent.

(i) 3x + 2y = 5; 2x − 3y = 7

(ii) 2x − 3y = 8; 4x − 6y = 9

(iii) (3/2)x + (5/3)y = 7; 9x − 10y = 14

(iv) 5x − 3y = 11; −10x + 6y = −22

(v) (4/3)x + 2y = 8; 2x + 3y = 12

(i) a₁/a₂ = 3/2, b₁/b₂ = 2/(−3) = −2/3. They are unequal, so there is a unique solution: **consistent**.

(ii) a₁/a₂ = 2/4 = 1/2, b₁/b₂ = −3/(−6) = 1/2, c₁/c₂ = 8/9. Here 1/2 = 1/2 ≠ 8/9, so the lines are parallel: **inconsistent**.

(iii) a₁/a₂ = (3/2)/9 = 1/6, b₁/b₂ = (5/3)/(−10) = −1/6. Since 1/6 ≠ −1/6, there is a unique solution: **consistent**.

(iv) a₁/a₂ = 5/(−10) = −1/2, b₁/b₂ = −3/6 = −1/2, c₁/c₂ = 11/(−22) = −1/2. All equal, so the lines coincide: **consistent** (dependent, infinitely many solutions).

(v) a₁/a₂ = (4/3)/2 = 2/3, b₁/b₂ = 2/3, c₁/c₂ = 8/12 = 2/3. All equal, so the lines coincide: **consistent** (dependent, infinitely many solutions).

**4.** Which of these pairs are consistent and which are inconsistent? If consistent, solve graphically.

(i) x + y = 5, 2x + 2y = 10

(ii) x − y = 8, 3x − 3y = 16

(iii) 2x + y − 6 = 0, 4x − 2y − 4 = 0

(iv) 2x − 2y − 2 = 0, 4x − 4y − 5 = 0

(i) a₁/a₂ = 1/2, b₁/b₂ = 1/2, c₁/c₂ = 5/10 = 1/2. All equal: **consistent** (coincident lines).

| x + y = 5 | | | |
|---|---|---|---|
| x | 0 | 5 | 2 |
| y | 5 | 0 | 3 |

The points of 2x + 2y = 10 are the same (for example (0, 5), (5, 0), (2, 3)), so both equations give the same line. **Every point on the line is a solution: y = 5 − x for any x**, for example (0, 5), (2, 3), (5, 0). There are infinitely many solutions.

(ii) a₁/a₂ = 1/3, b₁/b₂ = −1/(−3) = 1/3, c₁/c₂ = 8/16 = 1/2. Since 1/3 = 1/3 ≠ 1/2, the lines are parallel: **inconsistent**, no solution.

(iii) a₁/a₂ = 2/4 = 1/2, b₁/b₂ = 1/(−2) = −1/2. Unequal, so **consistent** with a unique solution.

| 2x + y = 6 | | | |
|---|---|---|---|
| x | 0 | 3 | 1 |
| y | 6 | 0 | 4 |

| 4x − 2y = 4 (that is, y = 2x − 2) | | | |
|---|---|---|---|
| x | 0 | 1 | 2 |
| y | −2 | 0 | 2 |

The lines meet at **(2, 2)**, so **x = 2, y = 2**. Check: 4 + 2 − 6 = 0 ✔, 8 − 4 − 4 = 0 ✔.

(iv) a₁/a₂ = 2/4 = 1/2, b₁/b₂ = −2/(−4) = 1/2, c₁/c₂ = −2/(−5) = 2/5. Since 1/2 = 1/2 ≠ 2/5, the lines are parallel: **inconsistent**, no solution.

**5.** Half the perimeter of a rectangular garden, whose length is 4 m more than its width, is 36 m. Find the dimensions of the garden.

Let the length be x m and the width be y m. Half the perimeter is length + width, so

x + y = 36 … (1)  and  x − y = 4 … (2)

| x + y = 36 | | | |
|---|---|---|---|
| x | 0 | 36 | 20 |
| y | 36 | 0 | 16 |

| x − y = 4 | | | |
|---|---|---|---|
| x | 4 | 10 | 20 |
| y | 0 | 6 | 16 |

The lines meet at (20, 16). The garden is **20 m long and 16 m wide**. Check: 20 + 16 = 36 ✔, 20 − 16 = 4 ✔.

**6.** Given the linear equation 2x + 3y − 8 = 0, write another linear equation in two variables so that the pair represents (i) intersecting lines, (ii) parallel lines, (iii) coincident lines.

Here a₁ = 2, b₁ = 3, c₁ = −8. (Many answers are possible; one of each is given.)

(i) Intersecting: need a₁/a₂ ≠ b₁/b₂. Take **3x − 2y − 7 = 0**: 2/3 ≠ 3/(−2) ✔.

(ii) Parallel: need a₁/a₂ = b₁/b₂ ≠ c₁/c₂. Take **4x + 6y − 9 = 0**: 2/4 = 3/6 = 1/2 but −8/(−9) = 8/9 ≠ 1/2 ✔.

(iii) Coincident: need all three ratios equal. Take **6x + 9y − 24 = 0** (the given equation multiplied by 3): 2/6 = 3/9 = −8/(−24) = 1/3 ✔.

**7.** Draw the graphs of x − y + 1 = 0 and 3x + 2y − 12 = 0. Find the coordinates of the vertices of the triangle formed by these lines and the x-axis, and shade the triangular region.

| x − y + 1 = 0 (y = x + 1) | | | |
|---|---|---|---|
| x | −1 | 0 | 2 |
| y | 0 | 1 | 3 |

| 3x + 2y − 12 = 0 | | | |
|---|---|---|---|
| x | 4 | 0 | 2 |
| y | 0 | 6 | 3 |

![Graph of x − y + 1 = 0 and 3x + 2y − 12 = 0 with the triangle formed with the x-axis shaded; vertices (−1, 0), (4, 0) and (2, 3)](diagrams/c10-maths/ch03-triangle-with-x-axis.svg)

- The first line cuts the x-axis where y = 0: x = −1, at (−1, 0).
- The second line cuts the x-axis where y = 0: 3x = 12, x = 4, at (4, 0).
- The two lines meet at (2, 3) (it is in both tables: 2 − 3 + 1 = 0 and 6 + 6 − 12 = 0).

The vertices of the triangle are **(−1, 0), (4, 0) and (2, 3)**; the region between the two lines above the x-axis is shaded.

### Exercise 3.2

**1.** Solve each pair by the substitution method.

(i) x + y = 14, x − y = 4

(ii) s − t = 3, s/3 + t/2 = 6

(iii) 3x − y = 3, 9x − 3y = 9

(iv) 0.2x + 0.3y = 1.3, 0.4x + 0.5y = 2.3

(v) √2x + √3y = 0, √3x − √8y = 0

(vi) 3x/2 − 5y/3 = −2, x/3 + y/2 = 13/6

(i) From x − y = 4: x = 4 + y. Put in x + y = 14: 4 + y + y = 14, so 2y = 10 and y = 5. Then x = 4 + 5 = 9.

**x = 9, y = 5.**

(ii) From s − t = 3: s = t + 3. Put in the second equation and multiply by 6:

2(t + 3) + 3t = 36

5t + 6 = 36

t = 6, and s = 6 + 3 = 9.

**s = 9, t = 6.** (Check: 9/3 + 6/2 = 3 + 3 = 6 ✔.)

(iii) From 3x − y = 3: y = 3x − 3. Put in 9x − 3y = 9:

9x − 3(3x − 3) = 9

9x − 9x + 9 = 9

9 = 9, which is always true.

So the pair has **infinitely many solutions**: every pair with **y = 3x − 3**, for example (1, 0), (2, 3), (0, −3). (The second equation is 3 times the first.)

(iv) Multiply both equations by 10: 2x + 3y = 13 and 4x + 5y = 23.

From the first: x = (13 − 3y)/2. Put in the second:

4 × (13 − 3y)/2 + 5y = 23

26 − 6y + 5y = 23

y = 3, and x = (13 − 9)/2 = 2.

**x = 2, y = 3.**

(v) From √2x + √3y = 0: x = −(√3/√2)y. Put in √3x − √8y = 0:

√3 × (−√3/√2)y − 2√2y = 0

−(3/√2)y − 2√2y = 0

Multiply by √2: −3y − 4y = 0, so −7y = 0 and y = 0. Then x = 0.

**x = 0, y = 0.**

(vi) Multiply the first equation by 6: 9x − 10y = −12. Multiply the second by 6: 2x + 3y = 13.

From 2x + 3y = 13: x = (13 − 3y)/2. Put in 9x − 10y = −12 and multiply by 2:

9(13 − 3y) − 20y = −24

117 − 27y − 20y = −24

−47y = −141

y = 3, and x = (13 − 9)/2 = 2.

**x = 2, y = 3.** (Check: 3 − 5 = −2 ✔; 2/3 + 3/2 = 13/6 ✔.)

**2.** Solve 2x + 3y = 11 and 2x − 4y = −24, and hence find the value of m for which y = mx + 3.

From 2x + 3y = 11: 2x = 11 − 3y. Put in the second equation:

(11 − 3y) − 4y = −24

−7y = −35

y = 5, and 2x = 11 − 15 = −4, so x = −2.

Now y = mx + 3 must hold at (−2, 5): 5 = −2m + 3, so −2m = 2 and **m = −1**.

Solution: **x = −2, y = 5, m = −1.**

**3.** Form the pair of linear equations and solve by substitution.

(i) The difference between two numbers is 26 and one number is three times the other. Find them.

Let the larger number be x and the smaller be y. Then x − y = 26 and x = 3y.

Substitute: 3y − y = 26, so y = 13 and x = 39.

**The numbers are 39 and 13.**

(ii) The larger of two supplementary angles exceeds the smaller by 18°. Find them.

Let the larger angle be x° and the smaller y°. Supplementary means x + y = 180, and x − y = 18.

From the second: x = y + 18. Then y + 18 + y = 180, so 2y = 162, y = 81 and x = 99.

**The angles are 99° and 81°.**

(iii) The coach of a cricket team buys 7 bats and 6 balls for ₹3800. Later she buys 3 bats and 5 balls for ₹1750. Find the cost of each bat and each ball.

Let a bat cost ₹x and a ball ₹y. Then 7x + 6y = 3800 … (1) and 3x + 5y = 1750 … (2).

From (2): x = (1750 − 5y)/3. Put in (1) and multiply by 3:

7(1750 − 5y) + 18y = 11400

12250 − 35y + 18y = 11400

−17y = −850

y = 50, and x = (1750 − 250)/3 = 500.

**A bat costs ₹500 and a ball costs ₹50.**

(iv) Taxi charges in a city are a fixed charge plus a charge per km. For 10 km the fare is ₹105 and for 15 km it is ₹155. Find the fixed charge and the charge per km. How much is the fare for 25 km?

Let the fixed charge be ₹x and the charge per km ₹y. Then x + 10y = 105 … (1) and x + 15y = 155 … (2).

From (1): x = 105 − 10y. Put in (2): 105 − 10y + 15y = 155, so 5y = 50 and y = 10. Then x = 105 − 100 = 5.

Fare for 25 km = 5 + 25 × 10 = ₹255.

**Fixed charge ₹5, charge ₹10 per km; fare for 25 km = ₹255.**

(v) A fraction becomes 9/11 if 2 is added to both the numerator and the denominator. If 3 is added to both, it becomes 5/6. Find the fraction.

Let the fraction be x/y.

(x + 2)/(y + 2) = 9/11 gives 11x + 22 = 9y + 18, that is 11x − 9y + 4 = 0 … (1)

(x + 3)/(y + 3) = 5/6 gives 6x + 18 = 5y + 15, that is 6x − 5y + 3 = 0 … (2)

From (2): x = (5y − 3)/6. Put in (1) and multiply by 6:

11(5y − 3) − 54y + 24 = 0

55y − 33 − 54y + 24 = 0

y = 9, and x = (45 − 3)/6 = 7.

**The fraction is 7/9.** (Check: 9/11 ✔ and 10/12 = 5/6 ✔.)

(vi) Five years hence, Jacob's age will be three times his son's age. Five years ago, Jacob's age was seven times his son's age. Find their present ages.

Let Jacob's present age be x years and his son's y years.

x + 5 = 3(y + 5) gives x − 3y = 10 … (1)

x − 5 = 7(y − 5) gives x − 7y = −30 … (2)

From (1): x = 3y + 10. Put in (2): 3y + 10 − 7y = −30, so −4y = −40 and y = 10. Then x = 40.

**Jacob is 40 years old and his son is 10 years old.**

### Exercise 3.3

**1.** Solve each pair by the elimination method and by the substitution method.

(i) x + y = 5 and 2x − 3y = 4

(ii) 3x + 4y = 10 and 2x − 2y = 2

(iii) 3x − 5y − 4 = 0 and 9x = 2y + 7

(iv) x/2 + 2y/3 = −1 and x − y/3 = 3

(i) *Elimination:* Multiply x + y = 5 by 3: 3x + 3y = 15. Add to 2x − 3y = 4: 5x = 19, so x = 19/5. Then y = 5 − 19/5 = 6/5.

*Substitution:* y = 5 − x. Then 2x − 3(5 − x) = 4, so 5x − 15 = 4, x = 19/5, y = 6/5.

**x = 19/5, y = 6/5.**

(ii) *Elimination:* Multiply 2x − 2y = 2 by 2: 4x − 4y = 4. Add to 3x + 4y = 10: 7x = 14, so x = 2. Then 4y = 10 − 6 = 4, y = 1.

*Substitution:* From 2x − 2y = 2: x = 1 + y. Then 3(1 + y) + 4y = 10, so 7y = 7, y = 1, x = 2.

**x = 2, y = 1.**

(iii) Write the equations as 3x − 5y = 4 … (1) and 9x − 2y = 7 … (2).

*Elimination:* Multiply (1) by 3: 9x − 15y = 12. Subtract this from (2): 13y = −5, so y = −5/13. Then 3x = 4 + 5y = 4 − 25/13 = 27/13, so x = 9/13.

*Substitution:* From (1): x = (4 + 5y)/3. Put in (2): 3(4 + 5y) − 2y = 7, so 12 + 13y = 7, y = −5/13, and x = (4 − 25/13)/3 = 9/13.

**x = 9/13, y = −5/13.**

(iv) Multiply the first equation by 6: 3x + 4y = −6 … (1). Multiply the second by 3: 3x − y = 9 … (2).

*Elimination:* Subtract (2) from (1): 5y = −15, so y = −3. Then 3x = 9 + y = 6, x = 2.

*Substitution:* From (2): y = 3x − 9. Put in (1): 3x + 12x − 36 = −6, so 15x = 30, x = 2, y = −3.

**x = 2, y = −3.** (Check: 1 − 2 = −1 ✔; 2 + 1 = 3 ✔.)

**2.** Form the pair of linear equations and solve (if a solution exists) by elimination.

(i) If we add 1 to the numerator and subtract 1 from the denominator, a fraction becomes 1. It becomes 1/2 if we only add 1 to the denominator. What is the fraction?

Let the fraction be x/y.

(x + 1)/(y − 1) = 1 gives x + 1 = y − 1, that is x − y = −2 … (1)

x/(y + 1) = 1/2 gives 2x = y + 1, that is 2x − y = 1 … (2)

Subtract (1) from (2): x = 3. Then y = x + 2 = 5.

**The fraction is 3/5.** (Check: 4/4 = 1 ✔, 3/6 = 1/2 ✔.)

(ii) Five years ago, Nuri was thrice as old as Sonu. Ten years later, Nuri will be twice as old as Sonu. How old are Nuri and Sonu?

Let Nuri's age be x years and Sonu's y years.

x − 5 = 3(y − 5) gives x − 3y = −10 … (1)

x + 10 = 2(y + 10) gives x − 2y = 10 … (2)

Subtract (1) from (2): y = 20. Then x = 10 + 2 × 20 = 50.

**Nuri is 50 years old and Sonu is 20 years old.**

(iii) The sum of the digits of a two-digit number is 9. Also, nine times this number is twice the number obtained by reversing the digits. Find the number.

Let the tens digit be x and the units digit y. Then x + y = 9 … (1).

9(10x + y) = 2(10y + x) gives 90x + 9y = 20y + 2x, that is 88x − 11y = 0, or 8x − y = 0 … (2)

Add (1) and (2): 9x = 9, so x = 1 and y = 8.

**The number is 18.** (Check: 9 × 18 = 162 = 2 × 81 ✔.)

(iv) Meena went to a bank to withdraw ₹2000. She asked for ₹50 and ₹100 notes only and got 25 notes in all. How many notes of each kind did she get?

Let the number of ₹50 notes be x and of ₹100 notes y.

x + y = 25 … (1) and 50x + 100y = 2000, that is x + 2y = 40 … (2)

Subtract (1) from (2): y = 15. Then x = 10.

**She got ten ₹50 notes and fifteen ₹100 notes.** (Check: 500 + 1500 = 2000 ✔.)

(v) A lending library has a fixed charge for the first three days and an extra charge for each day after that. Saritha paid ₹27 for a book kept for seven days, and Susy paid ₹21 for a book kept for five days. Find the fixed charge and the charge for each extra day.

Let the fixed charge be ₹x and the charge per extra day ₹y. Seven days means 4 extra days; five days means 2 extra days.

x + 4y = 27 … (1) and x + 2y = 21 … (2)

Subtract (2) from (1): 2y = 6, so y = 3. Then x = 21 − 6 = 15.

**Fixed charge ₹15; charge for each extra day ₹3.**

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** For what values of a and b does the pair 2x + 3y = 7 and (a − b)x + (a + b)y = 3a + b − 2 have infinitely many solutions?

::: solve
Step: Infinitely many solutions need all three ratios equal: 2/(a − b) = 3/(a + b) = 7/(3a + b − 2).
Step: From the first two ratios: 2(a + b) = 3(a − b), so 2a + 2b = 3a − 3b, giving a = 5b.
Step: From the second and third: 3(3a + b − 2) = 7(a + b), so 9a + 3b − 6 = 7a + 7b, giving a − 2b = 3.
Step: Put a = 5b: 5b − 2b = 3, so b = 1 and a = 5. Check: the second equation becomes 4x + 6y = 14, which is twice the first.
Answer: For infinitely many solutions the lines must coincide, so 2/(a − b) = 3/(a + b) = 7/(3a + b − 2). Equating the first two ratios gives 2(a + b) = 3(a − b), that is a = 5b. Equating the last two gives 3(3a + b − 2) = 7(a + b), that is 2a − 4b = 6, or a − 2b = 3. Substituting a = 5b gives 3b = 3, so b = 1 and a = 5. Then the second equation is 4x + 6y = 14, which is 2 × (2x + 3y = 7). Hence a = 5 and b = 1.
:::

**Q2.** Two years ago a mother was five times as old as her daughter. Four years from now she will be three times as old as her daughter. Find their present ages.

::: solve
Step: Let the mother's present age be x years and the daughter's y years.
Step: Two years ago: x − 2 = 5(y − 2), so x − 5y = −8.
Step: Four years later: x + 4 = 3(y + 4), so x − 3y = 8.
Step: Subtract the first equation from the second: 2y = 16, so y = 8 and x = 3 × 8 + 8 = 32.
Answer: Let the mother be x years and the daughter y years old now. Two years ago, x − 2 = 5(y − 2), which gives x − 5y = −8 … (1). Four years from now, x + 4 = 3(y + 4), which gives x − 3y = 8 … (2). Subtracting (1) from (2) eliminates x: 2y = 16, so y = 8. Then x = 3y + 8 = 32. Check: 30 = 5 × 6 and 36 = 3 × 12. The mother is 32 years and the daughter is 8 years old.
:::

### Long answer question (5 marks)

**Q3.** Solve graphically: x + 2y = 8 and 2x − y = 6. Find the vertices of the triangle formed by these two lines and the y-axis, and find its area.

::: solve
Step: Make tables. For x + 2y = 8: (0, 4), (8, 0), (4, 2). For 2x − y = 6, that is y = 2x − 6: (0, −6), (3, 0), (4, 2).
Step: Plot both lines on the same axes. They meet at (4, 2), so x = 4, y = 2. Check: 4 + 4 = 8 and 8 − 2 = 6.
Step: Each line meets the y-axis where x = 0: the first at (0, 4), the second at (0, −6).
Step: The triangle has vertices (4, 2), (0, 4) and (0, −6). Its side on the y-axis runs from y = −6 to y = 4, so it is 10 units long.
Step: The height is the distance of (4, 2) from the y-axis, which is 4 units. Area = ½ × 10 × 4 = 20 square units.
Answer: For x + 2y = 8 the table gives the points (0, 4), (8, 0) and (4, 2). For 2x − y = 6, written as y = 2x − 6, the points are (0, −6), (3, 0) and (4, 2). Plotting these on the same graph paper with the same scale and joining them gives two straight lines that cut each other at the point (4, 2).
Answer: Hence the solution of the pair is x = 4 and y = 2. Verification: 4 + 2 × 2 = 8 and 2 × 4 − 2 = 6, so both equations are satisfied. The pair is consistent with a unique solution, which agrees with the ratio test, since a₁/a₂ = 1/2 and b₁/b₂ = 2/(−1) = −2 are unequal.
Answer: To find the triangle with the y-axis, put x = 0 in each equation. The line x + 2y = 8 meets the y-axis at (0, 4) and the line 2x − y = 6 meets it at (0, −6). So the vertices of the triangle are (4, 2), (0, 4) and (0, −6). Take the side on the y-axis as the base: its length is 4 − (−6) = 10 units. The height is the perpendicular distance of the third vertex (4, 2) from the y-axis, which is 4 units. Therefore the area of the triangle = ½ × base × height = ½ × 10 × 4 = 20 square units.
:::

## Practice questions

1. (1 mark) For what value of k do the equations 3x − y + 8 = 0 and 6x − ky + 16 = 0 represent coincident lines?
2. (1 mark) How many solutions does the pair x + 2y = 3 and 2x + 4y = 7 have?
3. (2 marks) Check whether x = 2, y = −1 is a solution of the pair 3x + 2y = 4 and x − y = 3.
4. (2 marks) Solve by elimination: 3x + y = 11 and x − y = 1.
5. (2 marks) For what value of k does the pair kx + 3y = k − 3 and 12x + ky = k have no solution?
6. (3 marks) Solve graphically: x + y = 4 and 2x − y = 2. Also write the points where the two lines cut the y-axis.
7. (3 marks) The perimeter of a rectangle is 44 cm. If its length is decreased by 2 cm and its breadth is increased by 2 cm, it becomes a square. Find the length and breadth of the rectangle.
8. (3 marks) At a cinema, 2 adult tickets and 3 child tickets cost ₹1150, while 3 adult tickets and 2 child tickets cost ₹1350. Find the price of each kind of ticket.
9. (5 marks) A mobile data plan has a fixed monthly fee plus a charge for each GB used. A bill for 8 GB is ₹380 and a bill for 14 GB is ₹560. Form a pair of equations, solve it by both substitution and elimination, and find the bill for 20 GB.
10. (Case-based, 4 marks) In the school canteen, Ravi bought 3 samosas and 2 glasses of juice for ₹110. Sita bought 5 samosas and 4 glasses of juice for ₹200 at the same prices.
(a) Write the pair of linear equations, taking the price of a samosa as ₹x and of a juice as ₹y. (1)
(b) Is the pair consistent? Give a reason. (1)
(c) Find the price of one samosa and one juice, and the cost of 4 samosas and 3 juices. (2)

### Answers

1. Coincident needs 3/6 = −1/(−k) = 8/16. So 1/k = 1/2 and **k = 2**.
2. 1/2 = 2/4 but 3/7 ≠ 1/2, so the lines are parallel: **no solution**.
3. 3(2) + 2(−1) = 6 − 2 = 4 ✔ and 2 − (−1) = 3 ✔. **Yes, it is a solution.**
4. Adding: 4x = 12, so x = 3; then y = 3 − 1 = 2. **x = 3, y = 2.**
5. No solution needs k/12 = 3/k ≠ (k − 3)/k. From k/12 = 3/k, k² = 36, so k = 6 or −6. For k = 6, 3/k = 1/2 and (k − 3)/k = 1/2 are equal (coincident), so reject it. For k = −6: 3/k = −1/2 and (k − 3)/k = 3/2 are unequal. **k = −6.**
6. x + y = 4: (0, 4), (4, 0), (2, 2). 2x − y = 2: (0, −2), (1, 0), (2, 2). The lines meet at (2, 2), so **x = 2, y = 2**. They cut the y-axis at **(0, 4) and (0, −2)**.
7. Let length = l, breadth = b. 2(l + b) = 44 gives l + b = 22; l − 2 = b + 2 gives l − b = 4. Adding: 2l = 26, so **l = 13 cm, b = 9 cm** (square of side 11 cm).
8. Let adult = ₹x, child = ₹y. 2x + 3y = 1150 and 3x + 2y = 1350. Adding: 5x + 5y = 2500, so x + y = 500; subtracting: x − y = 200. So **adult ticket ₹350, child ticket ₹150.**
9. Let the fixed fee be ₹x and the rate ₹y per GB: x + 8y = 380, x + 14y = 560. *Elimination:* subtract: 6y = 180, y = 30; x = 380 − 240 = 140. *Substitution:* x = 380 − 8y; 380 − 8y + 14y = 560 gives 6y = 180, y = 30, x = 140. **Fixed fee ₹140, ₹30 per GB; bill for 20 GB = 140 + 600 = ₹740.**
10. (a) **3x + 2y = 110 and 5x + 4y = 200.** (b) 3/5 ≠ 2/4, so the lines intersect: **consistent, with a unique solution.** (c) Multiply the first equation by 2: 6x + 4y = 220; subtract the second: x = 20; then 2y = 110 − 60 = 50, y = 25. **Samosa ₹20, juice ₹25; 4 samosas and 3 juices cost 80 + 75 = ₹155.**
