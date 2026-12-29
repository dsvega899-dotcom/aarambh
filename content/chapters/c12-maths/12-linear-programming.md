---
title: Linear Programming
chapter: 12
summary: What a linear programming problem (LPP) is, the language of LPPs (objective function, decision variables, constraints, non-negative constraints, optimisation), how to turn a word problem into an LPP, and the graphical (corner point) method in two variables, with feasible and infeasible regions, bounded and unbounded regions, feasible, infeasible and optimal solutions, and the half-plane test for unbounded regions. NCERT Class 12 Mathematics, Chapter 12, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Mathematics Part II, Class 12, Chapter 12, current rationalised book), in book order:

- ✅ 12.1 Introduction · optimisation problems in daily life · linear programming as a special type of optimisation problem
- ✅ 12.2 Linear Programming Problem and its Mathematical Formulation · the furniture dealer problem (tables and chairs) · trying out a few options · objective function, decision variables, constraints, non-negative constraints, optimisation problem
- ✅ 12.2.1 Mathematical formulation of the problem · writing the furniture problem as an LPP · general shape of an LPP in two variables
- ✅ 12.2.2 Graphical method of solving linear programming problems · feasible region, feasible and infeasible solutions · optimal (feasible) solution · Theorem 1 and Theorem 2 · bounded and unbounded regions · corner points · the corner point method · the half-plane test for unbounded regions · Examples 1–5 (bounded region, minimum on a bounded region, many optimal points, unbounded region with no minimum, no feasible region)
- ✅ Summary · Historical note
- ✅ All NCERT exercise questions solved (Exercise 12.1, Questions 1–10, each with an exact graph of its feasible region)

> **CBSE 2026-27:** This chapter is **Unit V Linear Programming (5 marks)**. The syllabus covers: introduction and related terminology such as **constraints, objective function, optimisation**; the **graphical method** of solution for problems in **two variables**; **feasible and infeasible regions (bounded or unbounded)**; **feasible and infeasible solutions**; and **optimal feasible solutions (up to three non-trivial constraints)**. In the 2023 rationalisation NCERT removed Section 12.3 "Different Types of Linear Programming Problems" (manufacturing, diet and transportation problems), Exercise 12.2, the Miscellaneous Examples and the Miscellaneous Exercise, so this chapter now has only Exercise 12.1. Simple word problems (like the furniture dealer problem in 12.2) can still be asked, because forming an LPP is part of the terminology and method.

## 12.1 Introduction

In earlier classes you solved **systems of linear inequalities** in two variables by drawing their graphs and shading the region where all of them hold. You have also met **optimisation problems**: problems where we want the *best* value of some quantity, such as the largest profit, the smallest cost or the least use of a resource.

Optimisation problems turn up everywhere:

- a factory wants the production plan that earns the **maximum profit** with limited machines and workers;
- a hospital wants the **cheapest diet** that still gives every patient enough vitamins and minerals;
- a company wants to send goods from warehouses to shops at the **least transport cost**.

**Linear programming problems** are a special and very important class of optimisation problems. In them, the quantity to be optimised and all the restrictions are **linear** (first-degree) expressions in the variables. They are used widely in industry, commerce, management science and economics. In this chapter we study LPPs in **two variables** and solve them **graphically**.

## 12.2 Linear Programming Problem and its Mathematical Formulation

We start with an example that shows how such a problem arises and how it can be written in mathematical language.

**The furniture dealer problem.** A furniture dealer deals in only two items, **tables and chairs**.

- He has **₹50,000** to invest and space to store **at most 60 pieces**.
- A table costs him **₹2500** and a chair **₹500**.
- He can sell a table at a profit of **₹250** and a chair at a profit of **₹75**.

Assuming that he can sell every item he buys, how many tables and chairs should he buy to make the **largest total profit**?

**Trying a few options.** Before using any method, let us test some natural choices.

| Option | Purchase | Check money and space | Profit |
|---|---|---|---|
| (i) all money on tables | 50000 ÷ 2500 = **20 tables**, no chairs | ₹50,000 used, 20 pieces ✔ | 20 × 250 = **₹5000** |
| (ii) all money on chairs | 50000 ÷ 500 = 100 chairs, but only 60 can be stored, so **60 chairs** | ₹30,000 used, 60 pieces ✔ | 60 × 75 = **₹4500** |
| (iii) a mixture | **10 tables and 50 chairs** | 25000 + 25000 = ₹50,000, 60 pieces ✔ | 2500 + 3750 = **₹6250** |

So a mixture does better than either "all tables" or "all chairs". But there are many possible mixtures. Is ₹6250 the best possible, or can some other combination do even better? To answer this we need a systematic method, which is what linear programming gives us.

### 12.2.1 Mathematical formulation of the problem

Let the dealer buy **x tables** and **y chairs**.

**Non-negative constraints.** The numbers of tables and chairs cannot be negative:

x ≥ 0, y ≥ 0

**Investment constraint.** The cost of x tables and y chairs cannot exceed ₹50,000:

2500x + 500y ≤ 50000, that is (dividing by 500) **5x + y ≤ 100**

**Storage constraint.** At most 60 pieces can be stored:

**x + y ≤ 60**

**Objective.** The total profit is

**Z = 250x + 75y**,

and the dealer wants to make Z as **large** as possible. So the problem in mathematical form is:

**Maximise Z = 250x + 75y**
**subject to 5x + y ≤ 100, x + y ≤ 60, x ≥ 0, y ≥ 0.**

**Definitions.** This is an example of a linear programming problem.

- A **linear programming problem (LPP)** asks for the **optimal value** (maximum or minimum) of a **linear function** of several variables, when the variables are **non-negative** and must satisfy a set of **linear inequalities** (called linear constraints).
- The word **linear** means that every expression involved is of the first degree in the variables. The word **programming** means choosing a programme, that is a plan of action.
- The linear function to be maximised or minimised, here Z = 250x + 75y, is the **objective function**. A general objective function in two variables is **Z = ax + by**, where a and b are constants.
- The variables x and y are the **decision variables**: they are the quantities we decide.
- The inequalities restricting the variables (5x + y ≤ 100 and x + y ≤ 60) are the **constraints**. The conditions x ≥ 0, y ≥ 0 are the **non-negative constraints** (non-negativity restrictions).
- A problem that asks us to maximise or minimise a function under such conditions is an **optimisation problem**. An LPP is a special kind of optimisation problem.

**General shape of an LPP in two variables.** Optimise (maximise or minimise) Z = ax + by subject to a few linear constraints of the form px + qy ≤ r, px + qy ≥ r or px + qy = r, together with x ≥ 0, y ≥ 0. The CBSE syllabus restricts problems to **at most three non-trivial constraints** (constraints other than x ≥ 0, y ≥ 0).

**How to formulate an LPP from a word problem:**

1. Decide what you must find and name those quantities x and y (the decision variables).
2. Write the quantity to be optimised as a linear expression in x and y (the objective function Z) and say whether it is to be maximised or minimised.
3. Turn each limitation in the problem (money, time, space, minimum requirement) into a linear inequality.
4. Add the non-negative constraints x ≥ 0, y ≥ 0.

### 12.2.2 Graphical method of solving linear programming problems

**Drawing the feasible region.** For the furniture problem, draw the lines 5x + y = 100 (through (20, 0) and (0, 100)) and x + y = 60 (through (60, 0) and (0, 60)) in the first quadrant. Testing the origin: 0 ≤ 100 and 0 ≤ 60 are both true, so for each inequality we shade the side containing O. The set of points satisfying **all** the constraints is the quadrilateral **OABC** below.

![Feasible region OABC of the furniture dealer problem bounded by 5x + y = 100 and x + y = 60 in the first quadrant, with corners O(0, 0), A(20, 0), B(10, 50), C(0, 60); the profit 250x + 75y is largest at B](diagrams/c12-maths/ch12-furniture-dealer.svg)

The corner B is where the two lines meet: subtracting x + y = 60 from 5x + y = 100 gives 4x = 40, so x = 10 and y = 50.

**Words used with the graph:**

- **Feasible region.** The common region determined by **all** the constraints, including x ≥ 0 and y ≥ 0, is the **feasible region** (or solution region) of the LPP. Here it is OABC.
- **Feasible solutions.** Every point **in or on the boundary** of the feasible region is a **feasible solution**. For example, (10, 50) and (5, 20) are feasible solutions of the furniture problem.
- **Infeasible solutions.** Any point **outside** the feasible region is an **infeasible solution**. For example, (25, 40) is infeasible, because 5 × 25 + 40 = 165 > 100.
- **Optimal (feasible) solution.** A point of the feasible region that gives the **optimal value** (maximum or minimum) of the objective function is an **optimal solution**.

The feasible region contains **infinitely many** points, so we cannot test them one by one. The following two results, whose proofs are beyond the level of this book, tell us where to look.

> **Theorem 1.** Let R be the feasible region (a convex polygon) of a linear programming problem and let Z = ax + by be the objective function. When Z has an optimal value (maximum or minimum), where x and y are subject to the constraints described by linear inequalities, this optimal value must occur at a **corner point (vertex)** of the feasible region.

> **Theorem 2.** Let R be the feasible region of a linear programming problem and let Z = ax + by be the objective function. If R is **bounded**, then the objective function Z has **both a maximum and a minimum** value on R, and each of these occurs at a corner point (vertex) of R.

- A **corner point** of a feasible region is a point of the region that is the intersection of two boundary lines.
- A feasible region is **bounded** if it can be enclosed within a circle. Otherwise it is **unbounded**: it stretches without end in some direction.

> **Remark:** If R is **unbounded**, a maximum or a minimum value of the objective function **may not exist**. But if it does exist, Theorem 1 says it must occur at a corner point of R.

**Why corner points?** For any number k, the points where Z = ax + by takes the value k lie on the straight line ax + by = k. As k changes, these lines stay parallel and slide across the plane. The largest k for which the line still touches the feasible region gives the maximum; since the region is a polygon, the last contact happens at a vertex (or along a whole edge that contains two vertices).

For the furniture problem the region OABC is bounded, so by Theorem 2 the maximum exists and occurs at a corner:

| Corner point | Z = 250x + 75y |
|---|---|
| O(0, 0) | 0 |
| A(20, 0) | 5000 |
| **B(10, 50)** | **6250 ← maximum** |
| C(0, 60) | 4500 |

So the dealer should buy **10 tables and 50 chairs**; his maximum profit is **₹6250**. Option (iii) was in fact the best possible.

**The corner point method.** To solve an LPP graphically:

1. Draw the graph of the constraints and find the **feasible region**. Find its **corner points**, either by inspection or by solving the equations of the two lines that meet there.
2. Find the value of the objective function **Z = ax + by at each corner point**. Let M be the largest and m the smallest of these values.
3. **If the feasible region is bounded**, M is the maximum value of Z and m is the minimum value of Z.
4. **If the feasible region is unbounded:**
   - (a) **M is the maximum** value of Z if the open half-plane **ax + by > M** has **no point in common** with the feasible region. Otherwise Z has **no maximum** value.
   - (b) **m is the minimum** value of Z if the open half-plane **ax + by < m** has **no point in common** with the feasible region. Otherwise Z has **no minimum** value.

This step 4 is called the **half-plane test**. In the graphs below, the test line ax + by = M (or m) is drawn dashed.

**Example 1.** Solve graphically: Maximise Z = 4x + y subject to x + y ≤ 50, 3x + y ≤ 90, x ≥ 0, y ≥ 0.

*Solution.* Draw x + y = 50 (through (50, 0) and (0, 50)) and 3x + y = 90 (through (30, 0) and (0, 90)). The origin satisfies both "≤" inequalities, so we shade towards O on each side. The feasible region is OABC.

![Feasible region OABC for Example 1 bounded by x + y = 50 and 3x + y = 90, with corners O(0, 0), A(30, 0), B(20, 30), C(0, 50); Z = 4x + y is largest at A(30, 0)](diagrams/c12-maths/ch12-example-1.svg)

Corner B: subtract x + y = 50 from 3x + y = 90 to get 2x = 40, so x = 20, y = 30.

| Corner point | Z = 4x + y |
|---|---|
| O(0, 0) | 0 |
| **A(30, 0)** | **120 ← maximum** |
| B(20, 30) | 110 |
| C(0, 50) | 50 |

The region is bounded, so the maximum value of Z is **120, at the point (30, 0)**.

**Example 2.** Solve graphically: Minimise Z = 200x + 500y subject to x + 2y ≥ 10, 3x + 4y ≤ 24, x ≥ 0, y ≥ 0.

*Solution.* Draw x + 2y = 10 (through (10, 0) and (0, 5)) and 3x + 4y = 24 (through (8, 0) and (0, 6)). For x + 2y ≥ 10 the origin gives 0 ≥ 10, false, so we take the side **away** from O. For 3x + 4y ≤ 24 the origin gives 0 ≤ 24, true, so we take the side **towards** O. The feasible region is the small triangle ABC.

![Feasible region for Example 2: the triangle A(0, 5), B(4, 3), C(0, 6) between x + 2y = 10 and 3x + 4y = 24; the minimum of 200x + 500y is at B(4, 3)](diagrams/c12-maths/ch12-example-2.svg)

Corner B: from x + 2y = 10, x = 10 − 2y. Then 3(10 − 2y) + 4y = 24 gives 30 − 2y = 24, so y = 3 and x = 4.

| Corner point | Z = 200x + 500y |
|---|---|
| A(0, 5) | 2500 |
| **B(4, 3)** | **2300 ← minimum** |
| C(0, 6) | 3000 |

The region is bounded, so the minimum value of Z is **2300, at the point (4, 3)**.

**Example 3.** Solve graphically: Minimise and maximise Z = 3x + 9y subject to x + 3y ≤ 60, x + y ≥ 10, x ≤ y, x ≥ 0, y ≥ 0.

*Solution.* Draw x + 3y = 60 (through (60, 0) and (0, 20)), x + y = 10 (through (10, 0) and (0, 10)) and x = y (through the origin at 45°).

- x + 3y ≤ 60: the side towards O.
- x + y ≥ 10: the side away from O.
- x ≤ y: the side **above** the line y = x (test (0, 1): 0 ≤ 1 true).

The feasible region is the quadrilateral ABCD.

![Feasible region ABCD for Example 3 with corners A(0, 10), B(5, 5), C(15, 15), D(0, 20); Z = 3x + 9y has minimum 60 at B and maximum 180 at both C and D](diagrams/c12-maths/ch12-example-3.svg)

Corners: A(0, 10) and D(0, 20) are on the y-axis. B: x = y and x + y = 10 give **(5, 5)**. C: x = y and x + 3y = 60 give 4x = 60, so **(15, 15)**.

| Corner point | Z = 3x + 9y |
|---|---|
| A(0, 10) | 90 |
| **B(5, 5)** | **60 ← minimum** |
| **C(15, 15)** | **180 ← maximum** |
| **D(0, 20)** | **180 ← maximum** |

The region is bounded. The **minimum value of Z is 60, at (5, 5)**. The **maximum value of Z is 180**, and it occurs at **two** corners, C(15, 15) and D(0, 20).

> **Remark:** When two corner points give the same optimal value, **every point on the line segment joining them** also gives that value. Here Z = 3x + 9y = 3(x + 3y), and on the segment CD the constraint line x + 3y = 60 holds, so Z = 180 at every point of CD. So the LPP has **infinitely many optimal solutions** for the maximum.

**Example 4.** Determine graphically the minimum value of Z = −50x + 20y subject to 2x − y ≥ −5, 3x + y ≥ 3, 2x − 3y ≤ 12, x ≥ 0, y ≥ 0.

*Solution.* Draw the three lines:

- 2x − y = −5, that is y = 2x + 5, through (0, 5). Test O: 0 ≥ −5 is true, so take the side containing O (below the line).
- 3x + y = 3, through (1, 0) and (0, 3). Test O: 0 ≥ 3 is false, so take the side away from O.
- 2x − 3y = 12, through (6, 0) and (0, −4). Test O: 0 ≤ 12 is true, so take the side containing O (above the line).

The feasible region is **unbounded**: it continues without end upwards and to the right.

![Unbounded feasible region of Example 4 with corners A(0, 5), B(0, 3), C(1, 0), D(6, 0); the dashed line −50x + 20y = −300 through D leaves feasible points on its lower side, so Z has no minimum](diagrams/c12-maths/ch12-example-4.svg)

| Corner point | Z = −50x + 20y |
|---|---|
| A(0, 5) | 100 |
| B(0, 3) | 60 |
| C(1, 0) | −50 |
| D(6, 0) | **−300 ← smallest** |

The smallest corner value is m = −300 at (6, 0). Because the region is unbounded, we must apply the half-plane test: draw −50x + 20y = −300, that is **−5x + 2y = −30**, and look at the open half-plane **−5x + 2y < −30**. It **does** contain feasible points. For example, (10, 3) is feasible (2(10) − 3 = 17 ≥ −5, 30 + 3 = 33 ≥ 3, 20 − 9 = 11 ≤ 12) and there −5(10) + 2(3) = −44 < −30, so Z = −440 < −300 there. Moving further right along the region makes Z smaller and smaller.

So −300 is not the minimum, and **Z has no minimum value** subject to the given constraints.

> **Think about it:** Does Z have a **maximum** value 100 at (0, 5)? Test the half-plane −50x + 20y > 100, that is −5x + 2y > 10. Every feasible point satisfies 2x − y ≥ −5, so y ≤ 2x + 5 and 2y ≤ 4x + 10. Then −5x + 2y ≤ −x + 10 ≤ 10, since x ≥ 0. So no feasible point lies in −5x + 2y > 10, and **yes, the maximum of Z is 100, at (0, 5)**. An unbounded region can still have a maximum (or a minimum); the half-plane test decides.

**Example 5.** Minimise Z = 3x + 2y subject to x + y ≥ 8, 3x + 5y ≤ 15, x ≥ 0, y ≥ 0.

*Solution.* Draw x + y = 8 (through (8, 0) and (0, 8)) and 3x + 5y = 15 (through (5, 0) and (0, 3)).

- x + y ≥ 8 is the side **away** from O (beyond the line x + y = 8).
- 3x + 5y ≤ 15 is the side **towards** O (inside the small triangle with vertices O, (5, 0), (0, 3)).

![Example 5: the half-plane x + y ≥ 8 (blue) and the triangle 3x + 5y ≤ 15 (orange) do not overlap in the first quadrant, so there is no feasible region](diagrams/c12-maths/ch12-example-5.svg)

In the first quadrant every point with 3x + 5y ≤ 15 has x ≤ 5 and y ≤ 3, and in fact x + y ≤ 5 (because x + y ≤ (3x + 5y)/3 ≤ 15/3 = 5). So x + y ≥ 8 is impossible there. The two regions have **no common point**: there is **no feasible region**, hence **no feasible solution**, and Z has **no minimum (and no maximum) value**.

> **Note:** From the examples we see three possibilities for an LPP: (i) a bounded feasible region, where the maximum and minimum always exist; (ii) an unbounded feasible region, where an optimal value may or may not exist (use the half-plane test); (iii) an empty feasible region, where the problem has no solution at all. We also see that the optimal value may occur at one corner, or at two corners and the whole edge between them.

**Points to remember about the graphical method.**

- The feasible region of an LPP is always a **convex** region: the segment joining any two of its points lies inside it.
- The optimal value of Z is unique, but the **optimal solution** (the point) may not be unique.
- Always label the corner points with their exact coordinates. When two lines meet, solve their equations; do not just read the point off the graph.

## Summary

- A **linear programming problem** is one that asks for the optimal value (maximum or minimum) of a **linear function** of several variables, called the **objective function**, subject to the conditions that the variables are **non-negative** and satisfy a set of **linear inequalities** (the **linear constraints**). The variables are sometimes called **decision variables**.
- The common region determined by all the constraints, including the non-negative constraints x ≥ 0, y ≥ 0, is the **feasible region**. Points inside or on its boundary are **feasible solutions**; points outside it are **infeasible solutions**.
- Any point in the feasible region that gives the optimal value of the objective function is an **optimal (feasible) solution**.
- **Theorem 1:** if Z = ax + by has an optimal value on the feasible region R, it occurs at a **corner point** of R.
- **Theorem 2:** if R is **bounded**, Z has **both** a maximum and a minimum on R, each at a corner point.
- If R is **unbounded**, a maximum or minimum may not exist; if it exists, it is at a corner point.
- **Corner point method:** find the corner points, evaluate Z at each, and pick the largest (M) and smallest (m). For an unbounded region, M is the maximum only if ax + by > M has no point in common with R, and m is the minimum only if ax + by < m has no point in common with R.
- If two corner points give the same optimal value, every point on the segment joining them is also an optimal solution.

(NCERT's rationalised book prints only the first few of these points in its Summary; the rest restate the results of Section 12.2.2.)

**Historical note.** Linear programming became important during the **Second World War**, when planners needed the best way to use limited resources. The **transportation problem** was formulated in **1941** by the Russian mathematician **L. Kantorovich** and, independently, by the American economist **F. L. Hitchcock**. In **1945** the English economist **G. Stigler** described the **diet problem**. In **1947** the American economist **G. B. Dantzig** gave an efficient method, the **simplex method**, for solving LPPs with many variables. In **1975**, **L. Kantorovich** and the American mathematical economist **T. C. Koopmans** received the Nobel Prize in Economics for their work on the theory of optimal use of resources. Today linear programming is used in industry, transport, agriculture, the armed forces and many other areas.

## Key formulas

| Idea | Rule |
|---|---|
| Objective function | Z = ax + by, to be maximised or minimised |
| Non-negative constraints | x ≥ 0, y ≥ 0 |
| Corner point | intersection of two boundary lines of the feasible region; solve the two equations |
| Theorem 1 | an optimal value, if it exists, occurs at a corner point |
| Theorem 2 | bounded region ⇒ both maximum and minimum exist, at corner points |
| Half-plane test (maximum) | unbounded region: M is the maximum ⇔ ax + by > M has no feasible point |
| Half-plane test (minimum) | unbounded region: m is the minimum ⇔ ax + by < m has no feasible point |
| Tie at two corners | every point of the segment joining them is optimal |
| Side of a line | test the origin (or any point not on the line) in the inequality |

## Common mistakes

- Shading the wrong side of a line. Always test a point (usually the origin) in the inequality; for "≥" constraints the feasible side is often the side **away** from O.
- Forgetting the non-negative constraints and taking corner points with negative coordinates.
- Reading corner points from a rough graph instead of solving the two equations (for example C(20/19, 45/19) in Exercise 12.1, Q3).
- Declaring the largest corner value to be the maximum of an **unbounded** region without doing the half-plane test (Example 4, Exercise 12.1 Q9).
- Saying the optimum occurs "only at two points" when two corners tie: every point on the segment joining them is optimal.
- Including a point where two lines meet **outside** the feasible region in the table of corner points. Check each point against every constraint.
- Writing "no solution" when the region is unbounded; an unbounded region still has feasible solutions, and may even have an optimal value. "No feasible region" is a different situation (Example 5, Exercise 12.1 Q10).

## NCERT exercise solutions

### Exercise 12.1

Solve each linear programming problem graphically.

**1.** Maximise Z = 3x + 4y subject to x + y ≤ 4, x ≥ 0, y ≥ 0.

*Solution.* Draw x + y = 4 through (4, 0) and (0, 4). The origin satisfies 0 ≤ 4, so the feasible region is the triangle OAB on the side of O.

![Exercise 12.1 Q1: feasible triangle O(0, 0), A(4, 0), B(0, 4) under x + y = 4; Z = 3x + 4y is largest at B(0, 4)](diagrams/c12-maths/ch12-ex12-1-q1.svg)

| Corner point | Z = 3x + 4y |
|---|---|
| O(0, 0) | 0 |
| A(4, 0) | 12 |
| **B(0, 4)** | **16 ← maximum** |

The region is bounded. **Answer:** the maximum value of Z is **16, at the point (0, 4)**.

**2.** Minimise Z = −3x + 4y subject to x + 2y ≤ 8, 3x + 2y ≤ 12, x ≥ 0, y ≥ 0.

*Solution.* Draw x + 2y = 8 (through (8, 0) and (0, 4)) and 3x + 2y = 12 (through (4, 0) and (0, 6)). Both are "≤" constraints satisfied by O, so the feasible region OABC lies on the side of O.

Corner B: subtract x + 2y = 8 from 3x + 2y = 12 to get 2x = 4, so x = 2 and y = 3.

![Exercise 12.1 Q2: feasible region O(0, 0), A(4, 0), B(2, 3), C(0, 4) bounded by x + 2y = 8 and 3x + 2y = 12; Z = −3x + 4y is smallest at A(4, 0)](diagrams/c12-maths/ch12-ex12-1-q2.svg)

| Corner point | Z = −3x + 4y |
|---|---|
| O(0, 0) | 0 |
| **A(4, 0)** | **−12 ← minimum** |
| B(2, 3) | 6 |
| C(0, 4) | 16 |

The region is bounded. **Answer:** the minimum value of Z is **−12, at the point (4, 0)**.

**3.** Maximise Z = 5x + 3y subject to 3x + 5y ≤ 15, 5x + 2y ≤ 10, x ≥ 0, y ≥ 0.

*Solution.* Draw 3x + 5y = 15 (through (5, 0) and (0, 3)) and 5x + 2y = 10 (through (2, 0) and (0, 5)). Both are satisfied by O, so the feasible region is on the side of O: the quadrilateral with corners O, A(2, 0), C and B(0, 3).

Corner C: multiply 3x + 5y = 15 by 2 and 5x + 2y = 10 by 5: 6x + 10y = 30 and 25x + 10y = 50. Subtracting, 19x = 20, so **x = 20/19**. Then 5y = 15 − 60/19 = 225/19, so **y = 45/19**.

![Exercise 12.1 Q3: feasible region O(0, 0), A(2, 0), C(20/19, 45/19), B(0, 3); Z = 5x + 3y is largest at C](diagrams/c12-maths/ch12-ex12-1-q3.svg)

| Corner point | Z = 5x + 3y |
|---|---|
| O(0, 0) | 0 |
| A(2, 0) | 10 |
| B(0, 3) | 9 |
| **C(20/19, 45/19)** | 100/19 + 135/19 = **235/19 ← maximum** |

(235/19 ≈ 12.37.) The region is bounded. **Answer:** the maximum value of Z is **235/19, at the point (20/19, 45/19)**.

**4.** Minimise Z = 3x + 5y subject to x + 3y ≥ 3, x + y ≥ 2, x, y ≥ 0.

*Solution.* Draw x + 3y = 3 (through (3, 0) and (0, 1)) and x + y = 2 (through (2, 0) and (0, 2)). For both "≥" constraints the origin fails (0 ≥ 3 and 0 ≥ 2 are false), so the feasible region lies on the side **away** from O. It is **unbounded**.

Corner B: subtract x + y = 2 from x + 3y = 3 to get 2y = 1, so y = 1/2 and x = 3/2.

![Exercise 12.1 Q4: unbounded feasible region with corners A(3, 0), B(3/2, 1/2), C(0, 2); the dashed line 3x + 5y = 7 touches the region only at B, so the minimum is 7](diagrams/c12-maths/ch12-ex12-1-q4.svg)

| Corner point | Z = 3x + 5y |
|---|---|
| A(3, 0) | 9 |
| **B(3/2, 1/2)** | 9/2 + 5/2 = **7 ← smallest** |
| C(0, 2) | 10 |

The region is unbounded, so we apply the half-plane test: draw 3x + 5y = 7 and look at the open half-plane **3x + 5y < 7**. It has **no point in common** with the feasible region. (Algebraic check: for any feasible point, 3x + 5y = (x + 3y) + 2(x + y) ≥ 3 + 2 × 2 = 7.)

**Answer:** the minimum value of Z is **7, at the point (3/2, 1/2)**.

**5.** Maximise Z = 3x + 2y subject to x + 2y ≤ 10, 3x + y ≤ 15, x, y ≥ 0.

*Solution.* Draw x + 2y = 10 (through (10, 0) and (0, 5)) and 3x + y = 15 (through (5, 0) and (0, 15)). The origin satisfies both, so the feasible region OABC is on the side of O.

Corner B: from 3x + y = 15, y = 15 − 3x. Then x + 2(15 − 3x) = 10 gives 30 − 5x = 10, so x = 4 and y = 3.

![Exercise 12.1 Q5: feasible region O(0, 0), A(5, 0), B(4, 3), C(0, 5) bounded by x + 2y = 10 and 3x + y = 15; Z = 3x + 2y is largest at B(4, 3)](diagrams/c12-maths/ch12-ex12-1-q5.svg)

| Corner point | Z = 3x + 2y |
|---|---|
| O(0, 0) | 0 |
| A(5, 0) | 15 |
| **B(4, 3)** | **18 ← maximum** |
| C(0, 5) | 10 |

The region is bounded. **Answer:** the maximum value of Z is **18, at the point (4, 3)**.

**6.** Minimise Z = x + 2y subject to 2x + y ≥ 3, x + 2y ≥ 6, x, y ≥ 0. Show that the minimum of Z occurs at more than two points.

*Solution.* Draw 2x + y = 3 (through (3/2, 0) and (0, 3)) and x + 2y = 6 (through (6, 0) and (0, 3)). Both lines pass through (0, 3). For both "≥" constraints the origin fails, so the feasible region lies on the side away from O. It is **unbounded**, with corner points A(6, 0) and B(0, 3). (In the first quadrant, every point with x + 2y ≥ 6 automatically has 2x + y ≥ 3, so the second line does not cut the region further.)

![Exercise 12.1 Q6: unbounded feasible region above the line x + 2y = 6, with corners A(6, 0) and B(0, 3); Z = x + 2y equals 6 at every point of the segment AB](diagrams/c12-maths/ch12-ex12-1-q6.svg)

| Corner point | Z = x + 2y |
|---|---|
| **A(6, 0)** | **6** |
| **B(0, 3)** | **6** |

The smallest corner value is 6. The region is unbounded, so test the open half-plane **x + 2y < 6**: every feasible point satisfies x + 2y ≥ 6, so this half-plane has **no point in common** with the region. Hence the minimum value of Z is 6.

Both corners give 6, so Z = 6 at **every point of the segment joining A(6, 0) and B(0, 3)**, which is part of the line x + 2y = 6 (for example at (2, 2) and (4, 1) as well). That is infinitely many points, certainly more than two.

**Answer:** the minimum value of Z is **6**, attained at **all points on the line segment joining (6, 0) and (0, 3)**.

**7.** Minimise and maximise Z = 5x + 10y subject to x + 2y ≤ 120, x + y ≥ 60, x − 2y ≥ 0, x, y ≥ 0.

*Solution.* Draw:

- x + 2y = 120 through (120, 0) and (0, 60): take the side towards O;
- x + y = 60 through (60, 0) and (0, 60): take the side away from O;
- x − 2y = 0, that is y = x/2, through O and (120, 60): test (1, 0): 1 ≥ 0 true, so take the side **below** the line.

The feasible region is the quadrilateral ABCD.

Corners:

- A(60, 0) and B(120, 0) on the x-axis;
- C: x = 2y and x + 2y = 120 give 4y = 120, so y = 30, x = 60: **C(60, 30)**;
- D: x = 2y and x + y = 60 give 3y = 60, so y = 20, x = 40: **D(40, 20)**.

![Exercise 12.1 Q7: feasible region A(60, 0), B(120, 0), C(60, 30), D(40, 20); Z = 5x + 10y has minimum 300 at A and maximum 600 along BC](diagrams/c12-maths/ch12-ex12-1-q7.svg)

| Corner point | Z = 5x + 10y |
|---|---|
| **A(60, 0)** | **300 ← minimum** |
| **B(120, 0)** | **600 ← maximum** |
| **C(60, 30)** | **600 ← maximum** |
| D(40, 20) | 400 |

The region is bounded. **Answer:** the **minimum value of Z is 300, at (60, 0)**; the **maximum value of Z is 600**, at both (120, 0) and (60, 30), and therefore at **every point of the segment joining (120, 0) and (60, 30)** (on this segment x + 2y = 120, so Z = 5(x + 2y) = 600).

**8.** Minimise and maximise Z = x + 2y subject to x + 2y ≥ 100, 2x − y ≤ 0, 2x + y ≤ 200, x, y ≥ 0.

*Solution.* Draw:

- x + 2y = 100 through (100, 0) and (0, 50): take the side away from O;
- 2x − y = 0, that is y = 2x, through O and (50, 100): test (0, 1): −1 ≤ 0 true, so take the side **above** the line (towards the y-axis);
- 2x + y = 200 through (100, 0) and (0, 200): take the side towards O.

The feasible region is the quadrilateral ABCD.

Corners:

- A(0, 50) and D(0, 200) on the y-axis;
- B: y = 2x and x + 2y = 100 give 5x = 100, so **B(20, 40)**;
- C: y = 2x and 2x + y = 200 give 4x = 200, so **C(50, 100)**.

![Exercise 12.1 Q8: feasible region A(0, 50), B(20, 40), C(50, 100), D(0, 200); Z = x + 2y has minimum 100 along AB and maximum 400 at D](diagrams/c12-maths/ch12-ex12-1-q8.svg)

| Corner point | Z = x + 2y |
|---|---|
| **A(0, 50)** | **100 ← minimum** |
| **B(20, 40)** | **100 ← minimum** |
| C(50, 100) | 250 |
| **D(0, 200)** | **400 ← maximum** |

The region is bounded. **Answer:** the **maximum value of Z is 400, at (0, 200)**; the **minimum value of Z is 100**, at both (0, 50) and (20, 40), and so at **all points on the segment joining (0, 50) and (20, 40)** (this segment lies on x + 2y = 100).

**9.** Maximise Z = −x + 2y subject to x ≥ 3, x + y ≥ 5, x + 2y ≥ 6, y ≥ 0.

*Solution.* Draw x = 3 (vertical line), x + y = 5 (through (5, 0) and (0, 5)) and x + 2y = 6 (through (6, 0) and (0, 3)). All three are "≥" constraints satisfied on the side away from O (to the right of x = 3, and above the two slanting lines). The feasible region is **unbounded**.

Corners:

- C: x = 3 and x + y = 5 give **C(3, 2)** (check: 3 + 4 = 7 ≥ 6 ✔);
- B: x + y = 5 and x + 2y = 6 give y = 1, x = 4: **B(4, 1)**;
- A: x + 2y = 6 and y = 0 give **A(6, 0)**.

![Exercise 12.1 Q9: unbounded feasible region with corners C(3, 2), B(4, 1), A(6, 0); the dashed line −x + 2y = 1 has feasible points above it, so Z has no maximum](diagrams/c12-maths/ch12-ex12-1-q9.svg)

| Corner point | Z = −x + 2y |
|---|---|
| A(6, 0) | −6 |
| B(4, 1) | −2 |
| C(3, 2) | **1 ← largest** |

The largest corner value is M = 1. The region is unbounded, so we test the open half-plane **−x + 2y > 1**. It **does** meet the feasible region: for example (3, 5) is feasible (3 ≥ 3, 8 ≥ 5, 13 ≥ 6) and −3 + 10 = 7 > 1. In fact, at (3, t) with t ≥ 2, Z = 2t − 3, which grows without limit.

**Answer:** **Z has no maximum value.**

**10.** Maximise Z = x + y subject to x − y ≤ −1, −x + y ≤ 0, x, y ≥ 0.

*Solution.* The constraints say:

- x − y ≤ −1, that is **y ≥ x + 1** (on or above the line x − y = −1, through (0, 1) and (−1, 0));
- −x + y ≤ 0, that is **y ≤ x** (on or below the line y = x).

A point cannot have y ≥ x + 1 and y ≤ x at the same time, since that would need x + 1 ≤ x, that is 1 ≤ 0. The two lines are parallel and the two shaded regions do not overlap.

![Exercise 12.1 Q10: the region y ≥ x + 1 (blue) and the region y ≤ x (orange) are separated by a strip and never overlap, so there is no feasible region](diagrams/c12-maths/ch12-ex12-1-q10.svg)

There is **no feasible region**, hence no feasible point. **Answer:** **Z has no maximum value** (the problem has no feasible solution).

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** Solve graphically: minimise Z = 2x + 3y subject to x + 2y ≥ 4, x + y ≥ 3, x ≥ 0, y ≥ 0. Does Z have a maximum value?

::: solve
Step: Draw x + 2y = 4 (through (4, 0), (0, 2)) and x + y = 3 (through (3, 0), (0, 3)). Both are "≥", so the region lies away from O and is unbounded.
Step: Corners: (4, 0); (0, 3); and the meeting point of the lines: subtracting gives y = 1, x = 2, so (2, 1).
Step: Z = 8 at (4, 0), Z = 7 at (2, 1), Z = 9 at (0, 3). Smallest corner value m = 7.
Step: Half-plane test: 2x + 3y = (x + 2y) + (x + y) ≥ 4 + 3 = 7, so 2x + 3y < 7 contains no feasible point. Along (n, 0), Z = 2n grows without limit.
Answer: The constraints x + 2y ≥ 4 and x + y ≥ 3 give an unbounded feasible region away from the origin, with corners (4, 0), (2, 1) and (0, 3), where Z = 2x + 3y is 8, 7 and 9. As the region is unbounded, we check the half-plane 2x + 3y < 7: every feasible point has 2x + 3y = (x + 2y) + (x + y) ≥ 7, so there is no common point. Hence the minimum value of Z is 7 at (2, 1). Z has no maximum, because points (n, 0) with large n are feasible and give Z = 2n.
:::

**Q2.** Show that the minimum of Z = 3x + 6y subject to x + 2y ≥ 6, x + y ≥ 4, x, y ≥ 0 occurs at infinitely many points, and find it.

::: solve
Step: Lines: x + 2y = 6 through (6, 0), (0, 3); x + y = 4 through (4, 0), (0, 4). Region is on the side away from O and unbounded.
Step: Corners: (6, 0), (0, 4) and the meeting point: subtracting, y = 2, x = 2, giving (2, 2).
Step: Z = 18 at (6, 0), 18 at (2, 2), 24 at (0, 4). Smallest value 18, at two corners.
Step: Z = 3(x + 2y) ≥ 3 × 6 = 18 for all feasible points, so 3x + 6y < 18 has no feasible point and 18 is the minimum.
Answer: The feasible region is unbounded with corner points (6, 0), (2, 2) and (0, 4), where Z = 3x + 6y takes the values 18, 18 and 24. Because Z = 3(x + 2y) and every feasible point has x + 2y ≥ 6, we get Z ≥ 18 everywhere in the region, so the half-plane 3x + 6y < 18 contains no feasible point and the minimum value is 18. It is reached at both (6, 0) and (2, 2), and hence at every point of the segment joining them, which lies on the line x + 2y = 6. So the minimum occurs at infinitely many points.
:::

### Long answer question (5 marks)

**Q3.** A workshop makes two models of a lamp, A and B. Each lamp of model A needs 2 hours of assembly and 1 hour of packing; each lamp of model B needs 1 hour of assembly and 1 hour of packing. In a day at most 12 hours of assembly and 8 hours of packing are available. The profit is ₹50 on model A and ₹40 on model B. Formulate the problem as an LPP and solve it graphically to find the daily production that gives the maximum profit.

::: solve
Step: Let x lamps of model A and y lamps of model B be made daily. Profit Z = 50x + 40y, to be maximised.
Step: Constraints: assembly 2x + y ≤ 12; packing x + y ≤ 8; and x ≥ 0, y ≥ 0.
Step: Draw 2x + y = 12 (through (6, 0), (0, 12)) and x + y = 8 (through (8, 0), (0, 8)); shade towards O. The region is bounded.
Step: Corners: O(0, 0), (6, 0), (0, 8) and the meeting point: subtracting, x = 4, y = 4, giving (4, 4).
Step: Z = 0, 300, 320 and 360 at O, (6, 0), (0, 8) and (4, 4). The largest is 360 at (4, 4).
Answer: Let the workshop make x lamps of model A and y lamps of model B each day. The profit is Z = 50x + 40y, which we wish to maximise. Assembly time gives 2x + y ≤ 12, packing time gives x + y ≤ 8, and the numbers made cannot be negative, so x ≥ 0 and y ≥ 0. This is the required linear programming problem.
Answer: To solve it graphically, draw the line 2x + y = 12 through (6, 0) and (0, 12), and the line x + y = 8 through (8, 0) and (0, 8). The origin satisfies both inequalities, so the feasible region is on the side of O for each, inside the first quadrant. It is a bounded quadrilateral with corners O(0, 0), (6, 0), (0, 8) and the point where the two lines meet; subtracting their equations gives x = 4 and then y = 4.
Answer: Evaluating Z at the corners: Z(0, 0) = 0, Z(6, 0) = 300, Z(0, 8) = 320 and Z(4, 4) = 200 + 160 = 360. Since the region is bounded, Theorem 2 guarantees that the maximum exists and occurs at a corner, so the maximum profit is ₹360. The workshop should make 4 lamps of model A and 4 lamps of model B each day. This plan uses all 12 assembly hours and all 8 packing hours.
:::

## Practice questions

1. (1 mark) The corner points of a bounded feasible region are (0, 0), (5, 0), (3, 4) and (0, 6). Find the maximum value of Z = 2x + 3y.
2. (1 mark) Is the feasible region given by x + y ≥ 4, x ≥ 0, y ≥ 0 bounded or unbounded?
3. (2 marks) Which of the points (2, 1), (1, 2) and (6, 1) are feasible solutions for the constraints x + 2y ≤ 8, x − y ≥ 1, x ≥ 0, y ≥ 0?
4. (2 marks) The feasible region for the constraints 2x + y ≥ 6, x + 2y ≥ 6, x, y ≥ 0 is unbounded with corner points (0, 6), (2, 2) and (6, 0). Find the minimum value of Z = 3x + 2y, justifying that it exists.
5. (3 marks) Solve graphically: maximise Z = 5x + 2y subject to x + y ≤ 6, 2x + y ≤ 10, x ≥ 0, y ≥ 0.
6. (3 marks) Solve graphically: minimise Z = 2x + 5y subject to x + y ≥ 4, x + 3y ≥ 6, x ≥ 0, y ≥ 0.
7. (5 marks) Solve graphically: minimise and maximise Z = x + 2y subject to x + y ≥ 5, x ≤ 4, y ≤ 6, x ≥ 0, y ≥ 0.
8. (5 marks) A firm makes two products P and Q. Each unit of P needs 1 hour on a machine and 2 hours of hand work; each unit of Q needs 2 hours on the machine and 1 hour of hand work. At most 14 machine hours and 13 hand-work hours are available each day. The profit is ₹30 per unit of P and ₹40 per unit of Q. Formulate and solve the LPP graphically to maximise the profit.
9. (Case-based, 4 marks) The feasible region of an LPP is the quadrilateral with corner points O(0, 0), A(8, 0), B(6, 4) and C(0, 6), and the objective function is Z = px + qy.
(a) If Z = 3x + 2y, find its maximum value and where it occurs. (1)
(b) If Z = x − y, find its minimum value. (1)
(c) Find the condition on p and q (both positive) for the maximum of Z to occur at both A and B. (2)

### Answers

1. Z = 0, 10, 18, 18 at the four corners. **Maximum 18**, at (3, 4) and (0, 6) and at every point of the segment joining them.
2. **Unbounded**: points such as (n, 0) are feasible for every n ≥ 4, so the region cannot be enclosed in a circle.
3. (2, 1): 4 ≤ 8 and 1 ≥ 1, **feasible**. (1, 2): 1 − 2 = −1 is not ≥ 1, **infeasible**. (6, 1): 8 ≤ 8 and 5 ≥ 1, **feasible**.
4. Z = 12, 10, 18 at (0, 6), (2, 2), (6, 0). Smallest m = 10. Since 3x + 2y = (4/3)(2x + y) + (1/3)(x + 2y) ≥ 8 + 2 = 10 at every feasible point, 3x + 2y < 10 has no feasible point. **Minimum Z = 10 at (2, 2).**
5. Corners O(0, 0), (5, 0), (4, 2) [from x + y = 6 and 2x + y = 10], (0, 6). Z = 0, 25, 24, 12. Bounded region, so **maximum Z = 25 at (5, 0)**.
6. Unbounded region with corners (0, 4), (3, 1), (6, 0); Z = 20, 11, 12. Since 2x + 5y = (1/2)(x + y) + (3/2)(x + 3y) ≥ 2 + 9 = 11, the half-plane 2x + 5y < 11 has no feasible point. **Minimum Z = 11 at (3, 1).**
7. Bounded region with corners (0, 5), (0, 6), (4, 6), (4, 1). Z = 10, 12, 16, 6. **Minimum 6 at (4, 1); maximum 16 at (4, 6).**
8. Let x units of P and y units of Q be made. Maximise Z = 30x + 40y subject to x + 2y ≤ 14, 2x + y ≤ 13, x, y ≥ 0. Corners O(0, 0), (13/2, 0), (4, 5), (0, 7); Z = 0, 195, 320, 280. **Maximum profit ₹320 when 4 units of P and 5 units of Q are made.**
9. (a) Z = 0, 24, 26, 12 at O, A, B, C: **maximum 26 at B(6, 4)**. (b) Z = 0, 8, 2, −6: **minimum −6 at C(0, 6)**. (c) Need Z(A) = Z(B): 8p = 6p + 4q, so **p = 2q**. (Then Z(A) = 16q is larger than Z(C) = 6q and Z(O) = 0, so the common value really is the maximum.)
