---
title: Linear Programming
chapter: 11
summary: Terminology of a linear programming problem, formulation of word problems, manufacturing, diet, transportation, investment and advertising problems, the graphical corner point method, bounded and unbounded feasible regions, and feasible, infeasible, optimal and multiple optimal solutions. CBSE Applied Mathematics Class 12, Unit VIII, every syllabus topic, with worked examples and exercises solved.
---
## Chapter coverage

Every topic of the CBSE 2026-27 syllabus for this unit (Applied Mathematics, code 241), in syllabus order:

- ✅ 11.1 Introduction and related terminology · decision variables, objective function, constraints, non-negativity restrictions, optimisation (maximise / minimise), linear objective and linear constraints (CBSE syllabus 8.1)
- ✅ 11.2 Mathematical formulation of an LPP · steps for turning a word problem into an LPP, general form, problems with up to three non-trivial constraints (CBSE syllabus 8.2)
- ✅ 11.3 Different types of LPP · manufacturing (production), diet, transportation (allocation), investment and advertising problems (CBSE syllabus 8.3)
- ✅ 11.4 Graphical method of solution for problems in two variables · graphing linear inequalities, half-planes and the origin test, corner point method, Theorem 1 and Theorem 2, iso-profit and iso-cost lines (CBSE syllabus 8.4)
- ✅ 11.5 Feasible and infeasible regions · bounded and unbounded feasible regions, empty (infeasible) region, the open half-plane check for an unbounded region (CBSE syllabus 8.5)
- ✅ 11.6 Feasible and infeasible solutions · optimal feasible solution, multiple optimal solutions, cases with no optimal solution (CBSE syllabus 8.6)
- ✅ Worked exercises with full solutions

> **CBSE 2026-27:** Unit VIII Linear Programming carries 8 marks. Only problems in two decision variables are solved, and only by the graphical (corner point) method. Formulation questions use at most three non-trivial constraints besides x ≥ 0, y ≥ 0. The simplex method and integer programming are not in the syllabus.

## 11.1 Introduction and related terminology

A business owner always has to decide "how much of each thing" to make, buy, mix or send, while money, machine time, labour, raw material and storage space are all limited. **Linear programming** is a mathematical method for making such a decision in the best possible way: it finds the values of the unknown quantities that give the **largest profit** or the **smallest cost**, without breaking any of the limits.

The word "programming" here means **planning** (not computer programming), and "linear" means that every relation used is of the first degree. A problem solved in this way is called a **linear programming problem (LPP)**.

### 11.1.1 Decision variables

The **decision variables** are the unknown quantities whose values we have to decide. They are usually written x and y (or x₁, x₂, …).

- In a factory problem: x = number of chairs made, y = number of tables made.
- In a diet problem: x = kg of food A in the mixture, y = kg of food B.
- In an investment problem: x = amount put in scheme A, y = amount put in scheme B.

Always define the variables in words, with units, as the first line of any formulation.

### 11.1.2 Objective function

The **objective function** is the quantity to be made best (optimised). In an LPP it is a linear function

Z = ax + by,

where a and b are constants (for example, profit per unit or cost per unit). Z is to be **maximised** (profit, revenue, output, number of people reached) or **minimised** (cost, time, distance, wastage).

**Optimisation** means finding the maximum or the minimum of Z. The words "optimise", "optimum value" and "optimal value" cover both cases.

### 11.1.3 Constraints

The **constraints** are the restrictions on the decision variables, written as linear inequalities (or equations) such as

2x + y ≤ 16 (machine hours available), x + 2y ≥ 10 (minimum vitamin needed), x + y = 50 (exact total).

- A **≤ constraint** usually describes a limited resource ("at most", "not more than", "cannot exceed").
- A **≥ constraint** usually describes a requirement ("at least", "not less than", "minimum").
- An **= constraint** describes an exact requirement.

### 11.1.4 Non-negativity restrictions

In real life we cannot make −3 chairs or use −2 kg of flour. So every LPP includes

x ≥ 0, y ≥ 0.

These are called the **non-negativity restrictions** (or non-negative constraints). They are always written, even if the question does not mention them. When we count constraints "up to three non-trivial constraints", the non-negativity restrictions are not counted.

### 11.1.5 Linear objective and linear constraints

An LPP is **linear** because:

- every variable appears only to the **power 1**;
- there are **no products** of variables such as xy, and no terms like x², √x or 1/x;
- the coefficients are constants.

So Z = 5x + 3y with constraints x + y ≤ 10 is linear, but Z = xy or a constraint x² + y ≤ 9 is not.

### 11.1.6 Features (assumptions) of an LPP

| Feature | Meaning |
|---|---|
| Linearity | Profit, cost and resource use are proportional to the quantities (double the output → double the profit). |
| Additivity | Total profit or resource use is the sum of the parts for each product. |
| Divisibility | Variables may take fractional values (2.5 kg is allowed); for items that must be whole numbers we read the answer sensibly. |
| Certainty | All coefficients (profits, costs, hours available) are known and fixed. |
| Non-negativity | Decision variables cannot be negative. |
| Finiteness | There are a finite number of variables and constraints. |

### 11.1.7 Worked examples

**Example 1.** Identify the decision variables, objective function, constraints and non-negativity restrictions in:
Maximise Z = 40x + 30y subject to x + y ≤ 10, 2x + y ≤ 16, x + 3y ≤ 24, x ≥ 0, y ≥ 0.

*Solution.*
- Decision variables: x and y.
- Objective function: Z = 40x + 30y, to be maximised.
- Constraints (non-trivial): x + y ≤ 10, 2x + y ≤ 16, x + 3y ≤ 24.
- Non-negativity restrictions: x ≥ 0, y ≥ 0.

**Example 2.** Which of the following are linear programming problems? Give reasons.
(a) Minimise Z = 4x + 7y subject to x + y ≥ 5, x − y ≤ 2, x, y ≥ 0.
(b) Maximise Z = 3xy subject to x + y ≤ 8, x, y ≥ 0.
(c) Maximise Z = 2x + y subject to x² + y ≤ 9, x, y ≥ 0.

*Solution.*
(a) Objective and all constraints are of degree one, so it is an LPP.
(b) The objective contains the product xy (degree 2), so it is not an LPP.
(c) The constraint contains x², so it is not linear; not an LPP.

**Example 3.** For the constraints x + y ≤ 6, 2x + y ≥ 4, x, y ≥ 0, check whether the points (1, 2), (0, 3), (4, 3) and (5, 0) satisfy all the constraints.

*Solution.*

| Point | x + y ≤ 6? | 2x + y ≥ 4? | x, y ≥ 0? | Satisfies all? |
|---|---|---|---|---|
| (1, 2) | 3 ≤ 6 ✓ | 4 ≥ 4 ✓ | ✓ | Yes |
| (0, 3) | 3 ≤ 6 ✓ | 3 ≥ 4 ✗ | ✓ | No |
| (4, 3) | 7 ≤ 6 ✗ | 11 ≥ 4 ✓ | ✓ | No |
| (5, 0) | 5 ≤ 6 ✓ | 10 ≥ 4 ✓ | ✓ | Yes |

So (1, 2) and (5, 0) satisfy every constraint; (0, 3) and (4, 3) do not. (In 11.6 such points are called feasible and infeasible solutions.)

## 11.2 Mathematical formulation of an LPP

**Formulation** means translating the words of a problem into an objective function and a set of linear constraints. This is the step on which the whole answer depends, so it must be done carefully.

### 11.2.1 Steps of formulation

1. **Read the problem** and find what has to be decided. Define the decision variables x and y in words, with units.
2. **Write the objective**: is it profit (maximise) or cost (minimise)? Multiply each variable by its profit or cost per unit and add: Z = ax + by.
3. **Write one constraint for each limited resource or requirement.** Put the information in a table: the rows are resources, the columns are products, and the last column is the amount available or required.
4. **Choose the correct sign**: "at most / not more than / available" gives ≤; "at least / not less than / minimum requirement" gives ≥.
5. **Add the non-negativity restrictions** x ≥ 0, y ≥ 0.
6. **Make units consistent** (all in hours, all in kg, all in ₹ thousand, and so on) and simplify each inequality by dividing by a common factor.

### 11.2.2 General form of an LPP

With n decision variables x₁, x₂, …, xₙ, the general LPP is:

Optimise (maximise or minimise) Z = c₁x₁ + c₂x₂ + … + cₙxₙ

subject to
a₁₁x₁ + a₁₂x₂ + … + a₁ₙxₙ (≤, = or ≥) b₁
a₂₁x₁ + a₂₂x₂ + … + a₂ₙxₙ (≤, = or ≥) b₂
…
aₘ₁x₁ + aₘ₂x₂ + … + aₘₙxₙ (≤, = or ≥) bₘ

and x₁ ≥ 0, x₂ ≥ 0, …, xₙ ≥ 0.

Here the cⱼ are the profit or cost coefficients, the aᵢⱼ are the amounts of resource i used by one unit of product j, and the bᵢ are the amounts available or required. In Class 12 we use the two-variable form:

Optimise Z = ax + by subject to a₁x + b₁y (≤, =, ≥) c₁, a₂x + b₂y (≤, =, ≥) c₂, a₃x + b₃y (≤, =, ≥) c₃, x ≥ 0, y ≥ 0.

### 11.2.3 Worked examples of formulation

**Example 4 (workshop).** A workshop makes bookshelves and study tables. Each bookshelf needs 1 hour of carpentry, 2 hours of polishing and 1 hour of packing. Each table needs 1 hour of carpentry, 1 hour of polishing and 3 hours of packing. In a week at most 10 hours of carpentry, 16 hours of polishing and 24 hours of packing are available. The profit is 40 hundred rupees (₹4,000) per bookshelf and 30 hundred rupees (₹3,000) per table. Formulate the LPP to maximise profit.

*Solution.* Let x = number of bookshelves and y = number of tables made per week.

| Resource | Bookshelf (x) | Table (y) | Available |
|---|---|---|---|
| Carpentry (h) | 1 | 1 | 10 |
| Polishing (h) | 2 | 1 | 16 |
| Packing (h) | 1 | 3 | 24 |
| Profit (hundreds of ₹) | 40 | 30 | |

Maximise Z = 40x + 30y
subject to x + y ≤ 10, 2x + y ≤ 16, x + 3y ≤ 24, x ≥ 0, y ≥ 0.

(This LPP is solved in Example 14.)

**Example 5 (dealer).** A dealer has ₹1,00,000 to buy fans and coolers and space for at most 35 items. A fan costs ₹2,000 and a cooler ₹5,000. He earns a profit of ₹300 on a fan and ₹600 on a cooler. Formulate the LPP.

*Solution.* Let x = number of fans, y = number of coolers.
Money: 2000x + 5000y ≤ 1,00,000; divide by 1000: 2x + 5y ≤ 100.
Space: x + y ≤ 35.
Maximise Z = 300x + 600y subject to 2x + 5y ≤ 100, x + y ≤ 35, x ≥ 0, y ≥ 0.

**Example 6 (bakery).** A baker makes cakes and packets of biscuits. A cake needs 300 g of flour and 30 g of fat; a biscuit packet needs 150 g of flour and 60 g of fat. At most 6 kg of flour and 1.5 kg of fat are available per day. Profit is ₹40 per cake and ₹25 per packet. Formulate the LPP.

*Solution.* Let x = number of cakes, y = number of biscuit packets. Convert kg to g: 6 kg = 6000 g, 1.5 kg = 1500 g.
Flour: 300x + 150y ≤ 6000 → 2x + y ≤ 40.
Fat: 30x + 60y ≤ 1500 → x + 2y ≤ 50.
Maximise Z = 40x + 25y subject to 2x + y ≤ 40, x + 2y ≤ 50, x ≥ 0, y ≥ 0.

**Example 7 (a ≥ and a ≤ together).** A trust must send at least 80 tonnes of relief material. A truck carries 10 t per trip at a cost of ₹3,000, a mini truck carries 5 t per trip at ₹1,500. At most 6 truck trips and 10 mini-truck trips are possible. Formulate the LPP to minimise cost.

*Solution.* Let x = number of truck trips, y = number of mini-truck trips.
Load: 10x + 5y ≥ 80 → 2x + y ≥ 16. Availability: x ≤ 6, y ≤ 10.
Minimise Z = 3000x + 1500y subject to 2x + y ≥ 16, x ≤ 6, y ≤ 10, x ≥ 0, y ≥ 0.

## 11.3 Different types of LPP

Most board questions belong to one of the following families. The method of formulation is the same; only the meaning of the variables changes.

| Type | Decision variables | Objective | Typical constraints |
|---|---|---|---|
| Manufacturing (production) | units of each product | maximise profit | machine hours, labour, raw material (≤) |
| Diet (mixture) | quantity of each food | minimise cost | minimum nutrients required (≥) |
| Transportation (allocation) | quantity sent on each route | minimise transport cost | supply at each source, demand at each destination |
| Investment | amount in each scheme | maximise return | total money (≤), minimum or maximum in a scheme, ratios |
| Advertising | number of adverts in each medium | maximise reach (or minimise cost) | budget (≤), minimum/maximum adverts |
| Allocation of land, workers etc. | area or people given to each activity | maximise profit | land, fertiliser, labour (≤) |

### 11.3.1 Manufacturing (production) problems

A firm makes two products using limited resources and wants the product mix with maximum profit. Examples 4, 5 and 6 are of this type. Each resource gives a ≤ constraint: (resource used by one unit of product A) × x + (resource used by one unit of product B) × y ≤ amount available.

### 11.3.2 Diet problems

A dietician mixes two foods so that the mixture contains at least the required amounts of nutrients at the lowest cost. Each nutrient gives a ≥ constraint.

**Example 8 (diet).** Food P costs ₹30 per kg and food Q costs ₹50 per kg. One kg of P contains 1 unit of vitamin A, 1 unit of vitamin B and 3 units of vitamin C. One kg of Q contains 2 units of A, 1 unit of B and 1 unit of C. A mixture must contain at least 10 units of A, 6 units of B and 8 units of C. Formulate the LPP to minimise cost.

*Solution.* Let x kg of P and y kg of Q be mixed.

| Vitamin | P (per kg) | Q (per kg) | Minimum needed |
|---|---|---|---|
| A | 1 | 2 | 10 |
| B | 1 | 1 | 6 |
| C | 3 | 1 | 8 |
| Cost (₹/kg) | 30 | 50 | |

Minimise Z = 30x + 50y
subject to x + 2y ≥ 10, x + y ≥ 6, 3x + y ≥ 8, x ≥ 0, y ≥ 0.

(Solved in Example 17.)

### 11.3.3 Transportation (allocation) problems

Goods are sent from some **sources** (factories, godowns) to some **destinations** (shops, markets). The aim is to decide how much to send on each route so that supplies are not exceeded, demands are met, and total transport cost is least. When total supply equals total demand the problem is called **balanced**.

With 2 sources and 3 destinations there are 6 routes, but because each supply and each demand must be met exactly, only **two** quantities are free. Call them x and y, write all other routes in terms of x and y, and make every route quantity ≥ 0.

**Example 9 (transportation).** Two godowns P and Q hold 100 and 50 units of a product. Three shops D, E and F need 60, 50 and 40 units. The cost (₹ per unit) of transport is:

| From / To | D | E | F |
|---|---|---|---|
| P | 6 | 3 | 2.5 |
| Q | 4 | 2 | 3 |

Formulate the LPP to minimise total transport cost.

*Solution.* Supply 100 + 50 = 150 = demand 60 + 50 + 40, so the problem is balanced. Let x units go from P to D and y units from P to E.

| Route | Quantity | Must be ≥ 0 gives |
|---|---|---|
| P → D | x | x ≥ 0 |
| P → E | y | y ≥ 0 |
| P → F | 100 − x − y | x + y ≤ 100 |
| Q → D | 60 − x | x ≤ 60 |
| Q → E | 50 − y | y ≤ 50 |
| Q → F | 40 − (100 − x − y) = x + y − 60 | x + y ≥ 60 |

Total cost Z = 6x + 3y + 2.5(100 − x − y) + 4(60 − x) + 2(50 − y) + 3(x + y − 60)
= 6x + 3y + 250 − 2.5x − 2.5y + 240 − 4x + 100 − 2y + 3x + 3y − 180
= 2.5x + 1.5y + 410.

Minimise Z = 2.5x + 1.5y + 410 subject to x + y ≤ 100, x ≤ 60, y ≤ 50, x + y ≥ 60, x ≥ 0, y ≥ 0.

(Solved in Example 19.)

### 11.3.4 Investment problems

An investor divides money between schemes with different rates of return, subject to rules about the total and about how much goes into each scheme.

**Example 10 (investment).** An investor has at most ₹12 lakh to put in bond A (return 8% a year) and bond B (return 10% a year). She wants at least ₹3 lakh in A, and the amount in B must not be more than twice the amount in A. Formulate the LPP to maximise annual return.

*Solution.* Let x = amount in A and y = amount in B (both in ₹ lakh).
Total: x + y ≤ 12. At least 3 lakh in A: x ≥ 3. B at most twice A: y ≤ 2x, that is 2x − y ≥ 0.
Return Z = 0.08x + 0.10y (₹ lakh).
Maximise Z = 0.08x + 0.10y subject to x + y ≤ 12, x ≥ 3, 2x − y ≥ 0, x ≥ 0, y ≥ 0.

(Solved in Example 15.)

### 11.3.5 Advertising problems

A company buys advertisements in two media to reach as many people as possible within a budget.

**Example 11 (advertising).** A TV advertisement costs ₹50,000 and reaches 4 lakh people; a radio advertisement costs ₹10,000 and reaches 1 lakh people. The budget is ₹2,50,000. The company wants at least 2 TV advertisements, and only 10 radio slots are available. Formulate the LPP to maximise the number of people reached.

*Solution.* Let x = number of TV adverts, y = number of radio adverts.
Budget: 50000x + 10000y ≤ 2,50,000 → 5x + y ≤ 25. TV: x ≥ 2. Radio: y ≤ 10.
Maximise Z = 4x + y (lakh people) subject to 5x + y ≤ 25, x ≥ 2, y ≤ 10, x ≥ 0, y ≥ 0.

(Solved in Example 16.)

## 11.4 Graphical method of solution for problems in two variables

### 11.4.1 Graphing a linear inequality

The line ax + by = c divides the plane into two **half-planes**: one where ax + by < c and one where ax + by > c. The graph of ax + by ≤ c is the line together with one half-plane (a **closed half-plane**); the graph of ax + by < c is the half-plane without the line (an **open half-plane**).

**Method (origin test).**
1. Replace the inequality sign by "=" and draw the line by finding two points, usually the intercepts (put x = 0, then y = 0).
2. Take a test point **not on the line**, normally the origin O(0, 0).
3. If O satisfies the inequality, shade the side of the line containing O; otherwise shade the other side.
4. If the line passes through the origin (c = 0), use another test point such as (1, 0) or (0, 1).

Useful special cases: x ≥ 0 is the right of the y-axis; y ≥ 0 is above the x-axis; x ≤ k is to the left of the vertical line x = k; y ≥ k is above the horizontal line y = k.

**Example 12.** Show the regions (a) 2x + 3y ≤ 12, (b) y ≥ x, (c) x + y ≥ 6.

*Solution.*
(a) Line 2x + 3y = 12 passes through (6, 0) and (0, 4). Test O: 0 ≤ 12 is true, so the region is the side of the line containing the origin (including the line).
(b) Line y = x passes through the origin, so test (1, 0): 0 ≥ 1 is false. The region is the side not containing (1, 0), that is, the part above the line y = x.
(c) Line x + y = 6 passes through (6, 0) and (0, 6). Test O: 0 ≥ 6 is false, so the region is the side away from the origin.

### 11.4.2 Feasible region and corner points

The **feasible region** of an LPP is the common region of all the constraints including x ≥ 0, y ≥ 0. Every point in it (including its boundary) is a possible plan. The feasible region of an LPP is always a **convex** set: the segment joining any two of its points lies wholly inside it.

A **corner point** (vertex) of the feasible region is a point of the region where two boundary lines meet. Corner points are found by solving the equations of the two lines simultaneously, or read off from the axes.

### 11.4.3 The fundamental theorems

**Theorem 1.** Let R be the feasible region (a convex polygon) of an LPP and let Z = ax + by be the objective function. If Z has an optimal value (maximum or minimum) on R, then this optimal value occurs at a corner point of R.

**Theorem 2.** Let R be the feasible region and Z = ax + by. If R is **bounded**, then Z has **both** a maximum and a minimum value on R, and each of these occurs at a corner point of R.

If R is **unbounded**, a maximum or minimum may not exist. If it exists, it must still occur at a corner point (by Theorem 1).

**Why a corner?** The points where Z takes a fixed value k lie on the line ax + by = k. Changing k gives a family of **parallel lines**. As k increases the line slides parallel to itself in one direction. The largest k for which the line still touches R is reached when the line just leaves the region, and a straight line leaves a polygon at a corner (or along a whole edge, which contains two corners). The same argument works for the minimum.

### 11.4.4 Corner point method (steps)

1. Formulate the LPP (if a word problem is given).
2. Draw the line for each constraint and shade the feasible region R.
3. Find the coordinates of every corner point of R.
4. Make a table of Z at every corner point.
5. If R is **bounded**: the largest value in the table is the maximum and the smallest is the minimum.
6. If R is **unbounded**: let M be the largest and m the smallest value in the table.
   - For a maximum, draw the open half-plane ax + by > M. If it has **no point in common** with R, M is the maximum; otherwise Z has **no maximum**.
   - For a minimum, draw the open half-plane ax + by < m. If it has no point in common with R, m is the minimum; otherwise Z has **no minimum**.
7. Interpret the answer in words (how many of each item, the best profit or cost).

### 11.4.5 Iso-profit and iso-cost lines

A line ax + by = k, on which Z has the same value k at every point, is called an **iso-profit line** (in a maximisation problem) or an **iso-cost line** (in a minimisation problem). All such lines are parallel (slope −a/b).

**Iso-profit method** (for a, b > 0, as in profit and cost problems): draw one iso-profit line through a convenient point, then move it parallel to itself away from the origin (to increase Z). The last point of R it touches is the optimal point. For a minimum, move the iso-cost line towards the origin; the last point of R touched gives the minimum. The corner point method and this method always give the same answer; boards normally expect the corner point table.

### 11.4.6 Worked examples (bounded regions)

**Example 13 (simple maximisation).** Maximise Z = 3x + 2y subject to x + 2y ≤ 10, 3x + y ≤ 15, x ≥ 0, y ≥ 0.

*Solution.* Line x + 2y = 10 passes through (10, 0) and (0, 5); line 3x + y = 15 passes through (5, 0) and (0, 15). Origin satisfies both, so both regions are on the origin side.
Intersection: from 3x + y = 15, y = 15 − 3x. Then x + 2(15 − 3x) = 10 → 30 − 5x = 10 → x = 4, y = 3.
The feasible region is bounded with corners O(0, 0), (5, 0), (4, 3), (0, 5).

| Corner | Z = 3x + 2y |
|---|---|
| O(0, 0) | 0 |
| (5, 0) | 15 |
| (4, 3) | 18 ← maximum |
| (0, 5) | 10 |

Maximum Z = 18 at x = 4, y = 3.

**Example 14 (the workshop of Example 4).** Maximise Z = 40x + 30y subject to x + y ≤ 10, 2x + y ≤ 16, x + 3y ≤ 24, x ≥ 0, y ≥ 0.

*Solution.*
Lines and intercepts:
- x + y = 10: (10, 0) and (0, 10)
- 2x + y = 16: (8, 0) and (0, 16)
- x + 3y = 24: (24, 0) and (0, 8)

O(0, 0) satisfies all three (0 ≤ 10, 0 ≤ 16, 0 ≤ 24), so each region is on the origin side.

Corner points:
- On the x-axis the nearest intercept is A(8, 0) from 2x + y = 16 (check: 8 ≤ 10 and 8 ≤ 24).
- B = (2x + y = 16) ∩ (x + y = 10): subtracting, x = 6, then y = 4. Check x + 3y = 18 ≤ 24 ✓. B(6, 4).
- C = (x + y = 10) ∩ (x + 3y = 24): subtracting, 2y = 14, y = 7, x = 3. Check 2x + y = 13 ≤ 16 ✓. C(3, 7).
- On the y-axis the nearest intercept is D(0, 8) from x + 3y = 24.

![Bounded feasible region OABCD for x + y ≤ 10, 2x + y ≤ 16, x + 3y ≤ 24 with corners A(8, 0), B(6, 4), C(3, 7), D(0, 8); the dashed iso-profit line 40x + 30y = 360 touches the region only at B](diagrams/c12-applied-mathematics/ch11-bounded-max.svg)

| Corner | Z = 40x + 30y |
|---|---|
| O(0, 0) | 0 |
| A(8, 0) | 320 |
| B(6, 4) | 240 + 120 = 360 ← maximum |
| C(3, 7) | 120 + 210 = 330 |
| D(0, 8) | 240 |

The region is bounded, so the maximum is 360 at B(6, 4). The workshop should make **6 bookshelves and 4 tables** a week for a maximum profit of 360 hundred rupees = **₹36,000**.

*Check with an iso-profit line.* The line 40x + 30y = 120 passes through (3, 0) and (0, 4). Sliding it away from O, the last line that still touches the region is 40x + 30y = 360, which meets the region only at B(6, 4), as the dashed line in the figure shows.

**Example 15 (the investment of Example 10).** Maximise Z = 0.08x + 0.10y subject to x + y ≤ 12, x ≥ 3, 2x − y ≥ 0, x, y ≥ 0.

*Solution.* Lines: x + y = 12 through (12, 0), (0, 12); x = 3 (vertical line); y = 2x through the origin and (6, 12). For y ≤ 2x test (1, 0): 0 ≤ 2 true, so the region is below the line y = 2x.
Corners:
- (3, 0) and (12, 0) on the x-axis;
- y = 2x and x + y = 12: 3x = 12, x = 4, y = 8 → (4, 8);
- x = 3 and y = 2x: (3, 6).

| Corner | Z = 0.08x + 0.10y (₹ lakh) |
|---|---|
| (3, 0) | 0.24 |
| (12, 0) | 0.96 |
| (4, 8) | 0.32 + 0.80 = 1.12 ← maximum |
| (3, 6) | 0.24 + 0.60 = 0.84 |

Bounded region, so maximum return is ₹1.12 lakh = **₹1,12,000** a year, by investing **₹4 lakh in A and ₹8 lakh in B**.

**Example 16 (the advertising problem of Example 11).** Maximise Z = 4x + y subject to 5x + y ≤ 25, x ≥ 2, y ≤ 10, x, y ≥ 0.

*Solution.* Line 5x + y = 25 passes through (5, 0) and (0, 25). Corners:
- x = 2 and y = 0: (2, 0)
- 5x + y = 25 and y = 0: (5, 0)
- 5x + y = 25 and y = 10: 5x = 15, x = 3 → (3, 10)
- x = 2 and y = 10: (2, 10) (check 5(2) + 10 = 20 ≤ 25 ✓)

| Corner | Z = 4x + y (lakh) |
|---|---|
| (2, 0) | 8 |
| (5, 0) | 20 |
| (3, 10) | 22 ← maximum |
| (2, 10) | 18 |

The company should buy **3 TV and 10 radio advertisements**, reaching **22 lakh** people. (Cost: 3 × 50,000 + 10 × 10,000 = ₹2,50,000, the full budget.)

## 11.5 Feasible and infeasible regions

### 11.5.1 Feasible region and infeasible (empty) region

- The **feasible region** is the set of all points satisfying every constraint and the non-negativity restrictions.
- The part of the plane outside it is the **infeasible region**; points there break at least one constraint.
- If the constraints have **no common point** at all, the feasible region is **empty**, and the LPP is said to be **infeasible**: it has no feasible solution and so no optimal solution.

### 11.5.2 Bounded and unbounded feasible regions

- A feasible region is **bounded** if it can be enclosed in a circle; it is then a closed polygon (like OABCD in Example 14). Typical when constraints are of the ≤ type.
- A feasible region is **unbounded** if it extends indefinitely in some direction. Typical when constraints are of the ≥ type (diet problems).

| Region | Maximum of Z | Minimum of Z |
|---|---|---|
| Bounded, non-empty | always exists, at a corner | always exists, at a corner |
| Unbounded | may or may not exist; check ax + by > M | may or may not exist; check ax + by < m |
| Empty | does not exist | does not exist |

When a > 0 and b > 0 (as in cost problems), Z can never fall below 0 when x, y ≥ 0, so on a non-empty unbounded region the minimum always exists, while the maximum does not.

### 11.5.3 Worked examples

**Example 17 (diet problem of Example 8, unbounded region, minimum exists).** Minimise Z = 30x + 50y subject to x + 2y ≥ 10, x + y ≥ 6, 3x + y ≥ 8, x, y ≥ 0.

*Solution.*
Lines and intercepts:
- x + 2y = 10: (10, 0), (0, 5)
- x + y = 6: (6, 0), (0, 6)
- 3x + y = 8: (8/3, 0), (0, 8)

O(0, 0) does **not** satisfy any of the three (0 ≥ 10 is false, and so on), so each region is on the side away from the origin. The feasible region is unbounded.

Corner points:
- A(0, 8): on the y-axis, the highest intercept, from 3x + y = 8 (check 0 + 16 ≥ 10, 8 ≥ 6 ✓).
- B = (3x + y = 8) ∩ (x + y = 6): subtract, 2x = 2, x = 1, y = 5. Check x + 2y = 11 ≥ 10 ✓. B(1, 5).
- C = (x + y = 6) ∩ (x + 2y = 10): subtract, y = 4, x = 2. Check 3x + y = 10 ≥ 8 ✓. C(2, 4).
- D(10, 0): on the x-axis, the farthest intercept, from x + 2y = 10 (check 10 ≥ 6, 30 ≥ 8 ✓).

![Unbounded feasible region for x + 2y ≥ 10, x + y ≥ 6, 3x + y ≥ 8 with corners A(0, 8), B(1, 5), C(2, 4), D(10, 0); the dashed line 30x + 50y = 260 touches the region only at C, so the open half-plane 30x + 50y < 260 has no feasible point](diagrams/c12-applied-mathematics/ch11-unbounded-min.svg)

| Corner | Z = 30x + 50y |
|---|---|
| A(0, 8) | 400 |
| B(1, 5) | 30 + 250 = 280 |
| C(2, 4) | 60 + 200 = 260 ← smallest |
| D(10, 0) | 300 |

The region is unbounded, so 260 is only a *candidate*. Draw the open half-plane 30x + 50y < 260, that is, 3x + 5y < 26 (the side of the dashed line towards O). It has no point in common with the feasible region. Hence the minimum cost is **₹260**, using **2 kg of food P and 4 kg of food Q**.

**Example 18 (unbounded region, maximum does not exist).** Find the maximum and minimum of Z = −x + 3y subject to x ≥ 2, x + y ≥ 6, x + 3y ≥ 9, y ≥ 0.

*Solution.* Lines: x = 2; x + y = 6 through (6, 0), (0, 6); x + 3y = 9 through (9, 0), (0, 3). The region lies to the right of x = 2 and away from the origin for the other two; it is unbounded.
Corners:
- x = 2 and x + y = 6: (2, 4) (check 2 + 12 = 14 ≥ 9 ✓)
- x + y = 6 and x + 3y = 9: subtract, 2y = 3, y = 1.5, x = 4.5 → (4.5, 1.5)
- x + 3y = 9 and y = 0: (9, 0) (check 9 ≥ 6 ✓)

| Corner | Z = −x + 3y |
|---|---|
| (2, 4) | 10 ← largest |
| (4.5, 1.5) | 0 |
| (9, 0) | −9 ← smallest |

*Maximum:* the open half-plane −x + 3y > 10 contains the feasible point (2, 5) (Z = 13). So Z has **no maximum**.
*Minimum:* the open half-plane −x + 3y < −9 contains the feasible point (10, 0) (Z = −10). So Z has **no minimum** either. Since y can grow without limit along x = 2 and x can grow without limit along the x-axis, Z is unbounded both ways.

**Example 19 (the transportation problem of Example 9).** Minimise Z = 2.5x + 1.5y + 410 subject to x + y ≤ 100, x ≤ 60, y ≤ 50, x + y ≥ 60, x, y ≥ 0.

*Solution.* The region lies between the parallel lines x + y = 60 and x + y = 100, to the left of x = 60 and below y = 50. Corners:
- (60, 0): x = 60 meets the x-axis (60 ≥ 60 ✓).
- (60, 40): x = 60 meets x + y = 100.
- (50, 50): y = 50 meets x + y = 100.
- (10, 50): y = 50 meets x + y = 60.

| Corner | Z = 2.5x + 1.5y + 410 |
|---|---|
| (60, 0) | 150 + 410 = 560 |
| (60, 40) | 150 + 60 + 410 = 620 |
| (50, 50) | 125 + 75 + 410 = 610 |
| (10, 50) | 25 + 75 + 410 = 510 ← minimum |

Minimum cost **₹510** with x = 10, y = 50:

| Route | P → D | P → E | P → F | Q → D | Q → E | Q → F |
|---|---|---|---|---|---|---|
| Units | 10 | 50 | 40 | 50 | 0 | 0 |

Check: 10 × 6 + 50 × 3 + 40 × 2.5 + 50 × 4 = 60 + 150 + 100 + 200 = ₹510.

**Example 20 (empty feasible region).** Show that the LPP Maximise Z = x + y subject to x + y ≤ 2, 2x + 3y ≥ 12, x, y ≥ 0 has no feasible solution.

*Solution.* x + y ≤ 2 with x, y ≥ 0 is the triangle with corners (0, 0), (2, 0), (0, 2). The value of 2x + 3y on this triangle is largest at a corner: 0, 4 and 6. So every point of the triangle has 2x + 3y ≤ 6 < 12. The half-plane 2x + 3y ≥ 12 (beyond the line through (6, 0) and (0, 4)) has no point in common with the triangle. The feasible region is empty, so the problem is **infeasible** and has no optimal solution.

## 11.6 Feasible and infeasible solutions, optimal and multiple optimal solutions

### 11.6.1 Definitions

- **Solution:** any pair (x, y) of values of the decision variables.
- **Feasible solution:** a point (x, y) that satisfies **all** constraints and the non-negativity restrictions; that is, a point of the feasible region. Every point of the feasible region, inside or on the boundary, is a feasible solution, so a non-empty region has infinitely many feasible solutions.
- **Infeasible solution:** a point that violates at least one constraint (lies outside the feasible region). In Example 3, (0, 3) and (4, 3) are infeasible solutions.
- **Optimal (optimum) feasible solution:** a feasible solution that gives the maximum (or minimum) value of Z. For Example 14 it is (6, 4); the value 360 is the **optimal value**.

### 11.6.2 Multiple optimal solutions

If the same optimal value of Z occurs at **two corner points**, then it occurs at **every point on the line segment joining them**. The LPP then has **infinitely many optimal solutions** (multiple or alternative optima).

*Reason.* This happens when the iso-profit (or iso-cost) line is parallel to the edge joining the two corners. If P(x₁, y₁) and Q(x₂, y₂) both give Z = k, any point on PQ is (tx₁ + (1 − t)x₂, ty₁ + (1 − t)y₂) with 0 ≤ t ≤ 1, and Z at that point is t·k + (1 − t)·k = k.

A quick test: multiple optima arise when the objective function is a multiple of the left side of a binding constraint (for example Z = 20x + 10y = 10(2x + y) with the constraint 2x + y ≤ 16).

**Example 21 (multiple maxima on a bounded region).** On the workshop region of Example 14, maximise Z = 20x + 10y.

*Solution.* Using the same corners:

| Corner | Z = 20x + 10y |
|---|---|
| O(0, 0) | 0 |
| A(8, 0) | 160 ← maximum |
| B(6, 4) | 120 + 40 = 160 ← maximum |
| C(3, 7) | 60 + 70 = 130 |
| D(0, 8) | 80 |

The maximum 160 occurs at both A(8, 0) and B(6, 4), so every point on segment AB (the part of 2x + y = 16 from x = 6 to x = 8) is optimal. For example, (7, 2) gives 140 + 20 = 160. There are infinitely many optimal solutions.

**Example 22 (maximum at two corners, minimum at one).** Find the maximum and minimum of Z = 2x + 6y subject to x + 3y ≤ 24, x + y ≥ 4, x ≤ y, x ≥ 0, y ≥ 0.

*Solution.* Lines: x + 3y = 24 through (24, 0), (0, 8); x + y = 4 through (4, 0), (0, 4); y = x through O. For x ≤ y, test (0, 1): 0 ≤ 1 true, so the region is above y = x. The region is bounded.
Corners:
- (0, 4): x = 0 and x + y = 4
- (2, 2): y = x and x + y = 4
- (6, 6): y = x and x + 3y = 24 (4x = 24)
- (0, 8): x = 0 and x + 3y = 24

| Corner | Z = 2x + 6y |
|---|---|
| (0, 4) | 24 |
| (2, 2) | 16 ← minimum |
| (6, 6) | 48 ← maximum |
| (0, 8) | 48 ← maximum |

Maximum Z = 48 at every point of the segment joining (6, 6) and (0, 8) (because Z = 2(x + 3y) and that edge lies on x + 3y = 24). Minimum Z = 16 at (2, 2), a unique optimal solution.

**Example 23 (multiple minima on an unbounded region).** On the diet region of Example 17, minimise Z = 3x + 3y.

*Solution.* Values: A(0, 8) → 24; B(1, 5) → 18; C(2, 4) → 18; D(10, 0) → 30. The smallest value 18 occurs at B and C. The region is unbounded, so check the open half-plane 3x + 3y < 18, that is x + y < 6. Every feasible point satisfies x + y ≥ 6, so there is no common point. Minimum Z = 18 at every point of segment BC (part of the line x + y = 6 from x = 1 to x = 2).

### 11.6.3 Cases with no optimal solution

| Situation | What happens | Example |
|---|---|---|
| Feasible region empty | No feasible solution, so no optimal solution (infeasible LPP) | Example 20 |
| Region unbounded and Z can increase without limit | No maximum (unbounded solution) | Example 18, and maximising cost in Example 24 |
| Region unbounded and Z can decrease without limit | No minimum | Example 18 |

**Example 24.** Show that Z = 30x + 50y has no maximum on the diet region of Example 17.

*Solution.* The largest corner value is M = 400 at A(0, 8). The open half-plane 30x + 50y > 400 contains the feasible point (0, 9) (check: 18 ≥ 10, 9 ≥ 6, 9 ≥ 8), where Z = 450. So the half-plane meets the region and Z has no maximum: the cost can be made as large as we like by buying more food.

### 11.6.4 Complete summary of possible outcomes

| Outcome | Feasible region | Corner table shows |
|---|---|---|
| Unique optimal solution | bounded, or unbounded with half-plane check passed | one corner gives the best value |
| Multiple optimal solutions | bounded or unbounded | two adjacent corners give the same best value |
| Unbounded solution (no optimum) | unbounded | half-plane check fails |
| Infeasible | empty | no corners at all |

## Summary

- An LPP finds non-negative values of decision variables x, y that maximise or minimise a linear objective Z = ax + by subject to linear constraints.
- Decision variables are the quantities to be decided; the objective function is what is optimised; constraints are the limits; x ≥ 0, y ≥ 0 are non-negativity restrictions.
- "Linear" means first-degree terms only: no xy, x², √x or 1/x.
- Formulation: define variables with units, tabulate the data, write Z, write one inequality per resource or requirement (≤ for "at most", ≥ for "at least"), add x, y ≥ 0.
- Main types: manufacturing, diet, transportation (allocation), investment, advertising.
- In a balanced 2-source, 3-destination transportation problem, two route quantities x, y are chosen and the other four are written in terms of them, each ≥ 0.
- A linear inequality is graphed as a half-plane; decide the side with a test point (origin, unless the line passes through it).
- The feasible region is the common region of all constraints; it is convex.
- Theorem 1: an optimal value, if it exists, occurs at a corner point.
- Theorem 2: on a bounded region, both maximum and minimum exist and occur at corner points.
- For an unbounded region, test the open half-plane ax + by > M (for maximum) or ax + by < m (for minimum); if it meets the region, the optimum does not exist.
- Iso-profit/iso-cost lines ax + by = k are parallel; the optimum is where the last such line touches the region.
- If two corners give the same optimal value, every point on the segment joining them is optimal.
- No optimal solution exists if the region is empty or if Z is unbounded in the required direction.

## Key formulas

| Item | Formula / rule |
|---|---|
| Objective function | Z = ax + by (maximise or minimise) |
| General LPP | Optimise Z = c₁x₁ + … + cₙxₙ subject to Σ aᵢⱼxⱼ (≤, =, ≥) bᵢ, xⱼ ≥ 0 |
| Resource constraint | (use per unit of A)·x + (use per unit of B)·y ≤ amount available |
| Requirement constraint | (content per unit of A)·x + (content per unit of B)·y ≥ minimum required |
| Line through intercepts | ax + by = c meets the axes at (c/a, 0) and (0, c/b) |
| Origin test | if a·0 + b·0 satisfies the inequality, shade the origin side |
| Corner point | solve the two boundary equations simultaneously |
| Iso-profit line | ax + by = k, slope −a/b, all parallel |
| Unbounded region, maximum | M is maximum only if ax + by > M has no feasible point |
| Unbounded region, minimum | m is minimum only if ax + by < m has no feasible point |
| Multiple optima | Z(P) = Z(Q) = optimum ⇒ every point of segment PQ is optimal |
| Transportation (2 × 3, balanced) | routes: x, y, S₁ − x − y, D₁ − x, D₂ − y, x + y − (S₁ − D₃), all ≥ 0 |

## Common mistakes

- Forgetting to define the decision variables in words and units, or forgetting x ≥ 0, y ≥ 0.
- Writing ≥ for "at most" or ≤ for "at least". "Not more than" means ≤; "not less than" means ≥.
- Mixing units, such as kg with g or ₹ with ₹ thousand, in the same constraint.
- Shading the wrong side of a line, or using the origin as a test point when the line passes through the origin.
- Listing intersections of lines that lie **outside** the feasible region as corner points. Always check each intersection in every constraint.
- Missing corner points on the axes, or including the origin when it is not feasible (in ≥ problems O is usually not feasible).
- Declaring the smallest corner value as the minimum on an unbounded region without doing the open half-plane check.
- Saying "maximum at A and B" without adding that every point on segment AB is also optimal.
- Arithmetic slips when evaluating Z at corner points; write each substitution.
- Stopping at "x = 6, y = 4" without interpreting the answer (6 bookshelves, 4 tables, profit ₹36,000).
- In transportation problems, forgetting that every one of the six route quantities must be ≥ 0, or errors in expanding the cost function.

## Exercise solutions

**E1.** In the LPP "Minimise Z = 12x + 9y subject to 3x + 2y ≥ 18, x + 4y ≥ 12, x ≥ 0, y ≥ 0", name each part and say why it is linear.

*Solution.* Decision variables: x, y. Objective function: Z = 12x + 9y, to be minimised. Constraints: 3x + 2y ≥ 18 and x + 4y ≥ 12. Non-negativity restrictions: x ≥ 0, y ≥ 0. It is linear because the objective and every constraint contain the variables only to the first power, with constant coefficients and no products of variables.

**E2.** Which of the points (1, 2), (0, 3), (4, 3), (5, 0), (2, 4) are feasible solutions for x + y ≤ 6, 2x + y ≥ 4, x, y ≥ 0?

*Solution.* (1, 2): 3 ≤ 6, 4 ≥ 4, feasible. (0, 3): 2x + y = 3 < 4, infeasible. (4, 3): x + y = 7 > 6, infeasible. (5, 0): 5 ≤ 6, 10 ≥ 4, feasible. (2, 4): 6 ≤ 6, 8 ≥ 4, feasible. Feasible: (1, 2), (5, 0), (2, 4); infeasible: (0, 3), (4, 3).

**E3.** Solve the dealer problem of Example 5: Maximise Z = 300x + 600y subject to 2x + 5y ≤ 100, x + y ≤ 35, x, y ≥ 0.

*Solution.* Line 2x + 5y = 100: (50, 0), (0, 20). Line x + y = 35: (35, 0), (0, 35). O satisfies both.
Intersection: x = 35 − y, so 70 − 2y + 5y = 100, y = 10, x = 25.
Corners: O(0, 0), (35, 0), (25, 10), (0, 20).

| Corner | Z = 300x + 600y |
|---|---|
| (0, 0) | 0 |
| (35, 0) | 10,500 |
| (25, 10) | 7,500 + 6,000 = 13,500 ← max |
| (0, 20) | 12,000 |

Buy 25 fans and 10 coolers; maximum profit ₹13,500.

**E4.** A firm makes gadgets A and B. Each A needs 2 h cutting, 1 h assembly, 1 h packing; each B needs 1 h cutting, 2 h assembly, 1 h packing. Available per day: 20 h cutting, 22 h assembly, 13 h packing. Profit ₹50 on A and ₹40 on B. Formulate and solve.

*Solution.* Let x, y be the numbers of A and B.
Maximise Z = 50x + 40y subject to 2x + y ≤ 20, x + 2y ≤ 22, x + y ≤ 13, x, y ≥ 0.
Intercepts: 2x + y = 20: (10, 0), (0, 20); x + 2y = 22: (22, 0), (0, 11); x + y = 13: (13, 0), (0, 13).
Corners: O(0, 0); (10, 0); (2x + y = 20) ∩ (x + y = 13): x = 7, y = 6 (check x + 2y = 19 ≤ 22); (x + y = 13) ∩ (x + 2y = 22): y = 9, x = 4 (check 2x + y = 17 ≤ 20); (0, 11).

| Corner | Z |
|---|---|
| (0, 0) | 0 |
| (10, 0) | 500 |
| (7, 6) | 350 + 240 = 590 ← max |
| (4, 9) | 200 + 360 = 560 |
| (0, 11) | 440 |

Make 7 of A and 6 of B; maximum profit ₹590 per day.

**E5.** One kg of food I contains 2 units of vitamin A and 1 unit of vitamin B; one kg of food II contains 1 unit of A and 2 units of B. A mixture needs at least 9 units of A and 12 units of B. Food I costs ₹50/kg and food II ₹70/kg. Find the cheapest mixture.

*Solution.* Let x kg of I and y kg of II.
Minimise Z = 50x + 70y subject to 2x + y ≥ 9, x + 2y ≥ 12, x, y ≥ 0.
Intercepts: 2x + y = 9: (4.5, 0), (0, 9); x + 2y = 12: (12, 0), (0, 6). The region is away from O and unbounded.
Corners: (0, 9); intersection: y = 9 − 2x, x + 18 − 4x = 12, x = 2, y = 5 → (2, 5); (12, 0).

| Corner | Z = 50x + 70y |
|---|---|
| (0, 9) | 630 |
| (2, 5) | 100 + 350 = 450 ← smallest |
| (12, 0) | 600 |

Open half-plane 50x + 70y < 450 has no point in common with the region, so the minimum is ₹450: mix 2 kg of food I and 5 kg of food II.

**E6.** Factories F1 and F2 make 30 and 40 units a day. Markets M1, M2, M3 need 20, 25 and 25 units. Cost per unit (₹): F1 → M1, M2, M3: 6, 6, 3; F2 → M1, M2, M3: 5, 3, 4. Formulate and find the cheapest plan.

*Solution.* Supply 70 = demand 70 (balanced). Let F1 send x to M1 and y to M2. Then F1 → M3 = 30 − x − y, F2 → M1 = 20 − x, F2 → M2 = 25 − y, F2 → M3 = 25 − (30 − x − y) = x + y − 5.
Constraints (all routes ≥ 0): x ≥ 0, y ≥ 0, x + y ≤ 30, x ≤ 20, y ≤ 25, x + y ≥ 5.
Z = 6x + 6y + 3(30 − x − y) + 5(20 − x) + 3(25 − y) + 4(x + y − 5) = 2x + 4y + 245.
Corners: (5, 0), (20, 0), (20, 10), (5, 25), (0, 25), (0, 5).

| Corner | Z = 2x + 4y + 245 |
|---|---|
| (5, 0) | 255 ← min |
| (20, 0) | 285 |
| (20, 10) | 325 |
| (5, 25) | 355 |
| (0, 25) | 345 |
| (0, 5) | 265 |

Minimum cost ₹255 with F1 → M1: 5, F1 → M2: 0, F1 → M3: 25, F2 → M1: 15, F2 → M2: 25, F2 → M3: 0. Check: 30 + 75 + 75 + 75 = 255.

**E7.** A person invests at most ₹60,000 in scheme A (10% return) and scheme B (8% return). At least ₹15,000 must go into A, and the amount in A must not exceed twice the amount in B. Find the plan with maximum return.

*Solution.* Let x, y (₹ thousand) be invested in A and B.
Maximise Z = 0.10x + 0.08y subject to x + y ≤ 60, x ≥ 15, x ≤ 2y, x, y ≥ 0.
Corners: x = 15 and x = 2y: (15, 7.5); x = 15 and x + y = 60: (15, 45); x = 2y and x + y = 60: 3y = 60, y = 20, x = 40 → (40, 20).

| Corner | Z (₹ thousand) |
|---|---|
| (15, 7.5) | 1.5 + 0.6 = 2.1 |
| (15, 45) | 1.5 + 3.6 = 5.1 |
| (40, 20) | 4.0 + 1.6 = 5.6 ← max |

Invest ₹40,000 in A and ₹20,000 in B for a maximum return of ₹5,600.

**E8.** Solve the relief transport problem of Example 7: Minimise Z = 3000x + 1500y subject to 2x + y ≥ 16, x ≤ 6, y ≤ 10, x, y ≥ 0.

*Solution.* Line 2x + y = 16: (8, 0), (0, 16). The region is above this line, left of x = 6, below y = 10; it is bounded. Corners: 2x + y = 16 and x = 6: (6, 4); x = 6 and y = 10: (6, 10); 2x + y = 16 and y = 10: (3, 10).

| Corner | Z |
|---|---|
| (6, 4) | 18,000 + 6,000 = 24,000 ← min |
| (6, 10) | 18,000 + 15,000 = 33,000 |
| (3, 10) | 9,000 + 15,000 = 24,000 ← min |

The minimum ₹24,000 occurs at two corners, so every point of the segment joining (3, 10) and (6, 4) is optimal (Z = 1500(2x + y) and this edge lies on 2x + y = 16). As trips are whole numbers, the plans (3, 10), (4, 8), (5, 6), (6, 4) all cost ₹24,000.

**E9.** Maximise Z = 6x + 5y subject to x + y ≤ 5, 3x + 2y ≤ 12, x, y ≥ 0.

*Solution.* Intercepts: x + y = 5: (5, 0), (0, 5); 3x + 2y = 12: (4, 0), (0, 6). Intersection: y = 5 − x, 3x + 10 − 2x = 12, x = 2, y = 3.
Corners: O(0, 0), (4, 0), (2, 3), (0, 5). Z: 0, 24, 12 + 15 = 27, 25. Maximum Z = 27 at (2, 3).

**E10.** Find the maximum and minimum of Z = x + 3y subject to x + 2y ≤ 100, x + y ≥ 30, x − 2y ≥ 0, x, y ≥ 0.

*Solution.* Lines: x + 2y = 100: (100, 0), (0, 50); x + y = 30: (30, 0), (0, 30); x = 2y through O and (100, 50). For x − 2y ≥ 0 test (1, 0): 1 ≥ 0 true, so the region is below the line x = 2y.
Corners: (30, 0); (100, 0); x = 2y with x + 2y = 100: 4y = 100, y = 25, x = 50 → (50, 25); x = 2y with x + y = 30: y = 10, x = 20 → (20, 10).

| Corner | Z = x + 3y |
|---|---|
| (30, 0) | 30 ← min |
| (100, 0) | 100 |
| (50, 25) | 125 ← max |
| (20, 10) | 50 |

Bounded region: maximum 125 at (50, 25), minimum 30 at (30, 0).

**E11.** Minimise Z = 2x + 3y subject to x + 2y ≥ 8, 3x + 2y ≥ 12, x, y ≥ 0.

*Solution.* Intercepts: x + 2y = 8: (8, 0), (0, 4); 3x + 2y = 12: (4, 0), (0, 6). Subtracting the equations: 2x = 4, x = 2, y = 3.
Corners: (0, 6), (2, 3), (8, 0). Z: 18, 4 + 9 = 13, 16. Smallest is 13. The open half-plane 2x + 3y < 13 has no point in common with the unbounded region, so minimum Z = 13 at (2, 3).

**E12.** Show that Z = −2x + y has no minimum subject to x + y ≥ 4, x − y ≤ 2, x, y ≥ 0.

*Solution.* Lines: x + y = 4 through (4, 0), (0, 4); x − y = 2 through (2, 0), (0, −2). For x − y ≤ 2, O gives 0 ≤ 2 true, so the region is on the origin side (above the line). Corners: (0, 4) and the intersection 2x = 6, x = 3, y = 1 → (3, 1). The region is unbounded (it continues upward and along the line x − y = 2).
Z(0, 4) = 4, Z(3, 1) = −6 + 1 = −5. For a minimum check −2x + y < −5: the point (10, 8) is feasible (18 ≥ 4, 2 ≤ 2) and gives Z = −12 < −5. So Z has no minimum.

**E13.** Minimise Z = 2x + 4y subject to x + 2y ≥ 8, 3x + y ≥ 9, x, y ≥ 0. Comment on the solution.

*Solution.* Intercepts: x + 2y = 8: (8, 0), (0, 4); 3x + y = 9: (3, 0), (0, 9). Intersection: y = 9 − 3x, x + 18 − 6x = 8, x = 2, y = 3.
Corners: (0, 9) → 36; (2, 3) → 4 + 12 = 16; (8, 0) → 16.
Check 2x + 4y < 16, i.e. x + 2y < 8: every feasible point has x + 2y ≥ 8, so no common point. Minimum Z = 16 at (2, 3), at (8, 0) and at every point of the segment joining them (for example (5, 1.5)). There are infinitely many optimal solutions.

**E14.** Find the maximum and minimum of Z = x + y subject to x + 3y ≤ 24, x + y ≥ 4, x ≤ y, x, y ≥ 0.

*Solution.* This is the bounded region of Example 22, with corners (0, 4), (2, 2), (6, 6), (0, 8).

| Corner | Z = x + y |
|---|---|
| (0, 4) | 4 ← min |
| (2, 2) | 4 ← min |
| (6, 6) | 12 ← max |
| (0, 8) | 8 |

Maximum Z = 12 at (6, 6) (unique). Minimum Z = 4 at (0, 4) and (2, 2), hence at every point of the segment joining them, which lies on the boundary line x + y = 4; for example (1, 3) gives 4. The minimum has infinitely many optimal solutions.

**E15.** Show that the LPP Minimise Z = 3x + 2y subject to x + y ≥ 8, 3x + 5y ≤ 15, x, y ≥ 0 has no feasible solution.

*Solution.* 3x + 5y ≤ 15 with x, y ≥ 0 is the triangle with corners (0, 0), (5, 0), (0, 3) (intercepts of 3x + 5y = 15). On this triangle x + y is largest at a corner, and its corner values are 0, 5 and 3, so every point of the triangle has x + y ≤ 5. But the constraint needs x + y ≥ 8 (the side of the line through (8, 0) and (0, 8) away from O). The two regions have no common point, so the feasible region is empty: there is no feasible solution and hence no minimum.

**E16.** The corner points of a feasible region are (0, 8), (4, 4), (10, 10) and (0, 16). For Z = px + qy (p, q > 0), find the condition on p and q so that the maximum of Z occurs at both (10, 10) and (0, 16).

*Solution.* Z(10, 10) = 10p + 10q and Z(0, 16) = 16q. Equal: 10p + 10q = 16q → 10p = 6q → 5p = 3q (q = 5p/3).
Check that these are larger than the others: with p = 3, q = 5, the values are (0, 8): 40, (4, 4): 32, (10, 10): 80, (0, 16): 80. So the condition is 5p = 3q.

**E17.** Draw the feasible region for 2x + y ≥ 4, x + 2y ≤ 8, x, y ≥ 0 and find the maximum and minimum of Z = x + y.

*Solution.* 2x + y = 4: (2, 0), (0, 4); region away from O. x + 2y = 8: (8, 0), (0, 4); region towards O. Both lines pass through (0, 4). The feasible region is the triangle with corners (2, 0), (8, 0), (0, 4) (bounded).
Z: (2, 0) → 2; (8, 0) → 8; (0, 4) → 4. Maximum 8 at (8, 0); minimum 2 at (2, 0).

**E18.** The feasible region for x + y ≤ 9, 2x + y ≤ 14, y ≤ 6, x, y ≥ 0 has corners O(0, 0), (7, 0), (5, 4), (3, 6), (0, 6). Find (a) the maximum of Z = 4x + 3y, (b) the maximum and minimum of W = x − 2y.

*Solution.* (5, 4) is where x + y = 9 meets 2x + y = 14 (x = 5); (3, 6) is where y = 6 meets x + y = 9.

| Corner | Z = 4x + 3y | W = x − 2y |
|---|---|---|
| (0, 0) | 0 | 0 |
| (7, 0) | 28 | 7 |
| (5, 4) | 32 | −3 |
| (3, 6) | 30 | −9 |
| (0, 6) | 18 | −12 |

(a) Maximum Z = 32 at (5, 4). (b) Maximum W = 7 at (7, 0); minimum W = −12 at (0, 6).

**E19.** Solve E9 by the iso-profit line method.

*Solution.* Z = 6x + 5y. Draw 6x + 5y = 30 through (5, 0) and (0, 6). Lines of the family 6x + 5y = k have slope −6/5. Moving the line away from O, it leaves the corners (4, 0) [k = 24] and (0, 5) [k = 25] behind and finally touches the region only at (2, 3), where k = 27. Beyond k = 27 the line has no point in the region. So maximum Z = 27 at (2, 3), the same as the corner point method.

**E20.** For the diet region of Example 17, does Z = x + y have a minimum? Does it have a maximum?

*Solution.* Values at corners: (0, 8) → 8; (1, 5) → 6; (2, 4) → 6; (10, 0) → 10. Minimum candidate 6. The constraint x + y ≥ 6 means x + y < 6 has no feasible point, so minimum Z = 6 at every point of the segment joining (1, 5) and (2, 4). Maximum candidate 10: the feasible point (11, 0) gives 11 > 10, so Z has no maximum.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** Minimise Z = 5x + 4y subject to 2x + y ≥ 6, x + y ≥ 4, x ≥ 0, y ≥ 0. Explain why a corner value alone is not enough here, and complete the solution.

::: solve
Step: Draw 2x + y = 6 through (3, 0), (0, 6) and x + y = 4 through (4, 0), (0, 4); O fails both, so the region is unbounded.
Step: Corners are (0, 6), (4, 0) and the intersection: subtracting gives x = 2, y = 2, so (2, 2).
Step: Z values: (0, 6) gives 24, (2, 2) gives 18, (4, 0) gives 20. The smallest corner value is 18.
Step: For an unbounded region, check the open half-plane 5x + 4y < 18; it has no point in common with the region, so 18 is the minimum.
Answer: The constraint lines 2x + y = 6 and x + y = 4 meet at (2, 2); the feasible region lies on the non-origin side of both lines and is unbounded, with corners (0, 6), (2, 2) and (4, 0). Z = 5x + 4y takes the values 24, 18 and 20 there. Because the region is unbounded, Theorem 2 does not guarantee a minimum, so the smallest corner value is only a candidate. The open half-plane 5x + 4y < 18 has no common point with the feasible region, hence the minimum value of Z is 18 at x = 2, y = 2.
:::

**Q2.** For the region x + 2y ≤ 10, 3x + y ≤ 15, x, y ≥ 0 (corners O, (5, 0), (4, 3), (0, 5)), maximise Z = 6x + 2y. Explain what is special about the answer.

::: solve
Step: Evaluate Z at the corners: O gives 0, (5, 0) gives 30, (4, 3) gives 24 + 6 = 30, (0, 5) gives 10.
Step: The region is bounded, so the maximum is 30, reached at two adjacent corners (5, 0) and (4, 3).
Step: Z = 6x + 2y = 2(3x + y), so the iso-profit lines are parallel to the edge 3x + y = 15 joining these corners.
Step: Hence every point of that edge is optimal; for example (4.5, 1.5) gives 27 + 3 = 30.
Answer: At the corners O(0, 0), (5, 0), (4, 3) and (0, 5), Z = 6x + 2y takes the values 0, 30, 30 and 10. The feasible region is bounded, so the maximum value is 30. It is reached at two adjacent corners, (5, 0) and (4, 3). This happens because Z = 2(3x + y), so the iso-profit lines are parallel to the boundary 3x + y = 15 joining those corners. Therefore every point on the segment joining (5, 0) and (4, 3), such as (4.5, 1.5), also gives Z = 30. The problem has infinitely many (multiple) optimal solutions.
:::

### Long answer question (5 marks)

**Q3.** A farmer has 10 hectares of land for wheat and mustard. Wheat needs 100 kg of fertiliser and 30 man-days of labour per hectare; mustard needs 200 kg of fertiliser and 10 man-days per hectare. He has 1,600 kg of fertiliser and 240 man-days of labour. The profit is ₹8,000 per hectare of wheat and ₹10,000 per hectare of mustard. Formulate the LPP and solve it graphically to find how much land he should give to each crop.

::: solve
Step: Let x hectares of wheat and y hectares of mustard; maximise Z = 8000x + 10000y.
Step: Land x + y ≤ 10; fertiliser 100x + 200y ≤ 1600, so x + 2y ≤ 16; labour 30x + 10y ≤ 240, so 3x + y ≤ 24; x, y ≥ 0.
Step: Corners: O(0, 0), (8, 0), (7, 3) from 3x + y = 24 and x + y = 10, (4, 6) from x + y = 10 and x + 2y = 16, and (0, 8).
Step: Z values (₹): 0, 64,000, 86,000, 92,000 and 80,000.
Step: The region is bounded, so the maximum profit is ₹92,000 at (4, 6).
Answer: Let x hectares be used for wheat and y hectares for mustard. The profit to be maximised is Z = 8000x + 10000y. Land gives x + y ≤ 10. Fertiliser gives 100x + 200y ≤ 1600, that is x + 2y ≤ 16. Labour gives 30x + 10y ≤ 240, that is 3x + y ≤ 24. Also x ≥ 0 and y ≥ 0, since areas cannot be negative.
Answer: The lines x + y = 10, x + 2y = 16 and 3x + y = 24 have intercepts (10, 0), (0, 10); (16, 0), (0, 8); and (8, 0), (0, 24). The origin satisfies all three, so the feasible region is on the origin side of each line and is bounded. Solving the equations in pairs gives the corners O(0, 0), (8, 0), (7, 3) [from 3x + y = 24 and x + y = 10], (4, 6) [from x + y = 10 and x + 2y = 16] and (0, 8). Each one satisfies all the constraints; for example, at (4, 6) labour is 180 ≤ 240 man-days, and at (7, 3) fertiliser is 1,300 ≤ 1,600 kg. At these corners Z is ₹0, ₹64,000, ₹86,000, ₹92,000 and ₹80,000.
Answer: The feasible region is bounded, so by Theorem 2 the maximum exists and occurs at a corner. The greatest value is ₹92,000 at (4, 6). The farmer should therefore grow wheat on 4 hectares and mustard on 6 hectares. This uses all the land and all the fertiliser, leaves 60 man-days of labour unused, and gives the maximum profit of ₹92,000.
:::

## Practice questions

1. (1 mark) The corner points of a bounded feasible region are (0, 0), (6, 0), (4, 3) and (0, 5). Find the maximum value of Z = 3x + 4y.
2. (1 mark) Is (2, 3) a feasible solution of the constraint 2x + 3y ≤ 12, x, y ≥ 0? Give a reason.
3. (1 mark) The maximum of Z in an LPP occurs at the two corner points (2, 5) and (6, 1). How many optimal solutions does the problem have?
4. (2 marks) Explain why the minimum of Z on a bounded feasible region always exists, while on an unbounded region it need not.
5. (3 marks) Minimise Z = 2x + 3y subject to x + 3y ≥ 9, 2x + y ≥ 8, x, y ≥ 0.
6. (3 marks) Show that Z = x + 2y has no maximum but has a minimum subject to x + y ≥ 5, x ≥ 1, y ≥ 0. Find the minimum.
7. (3 marks) The corner points of a feasible region are O(0, 0), A(5, 0), B(4, 3) and C(0, 6). For Z = px + qy (p, q > 0), find the condition on p and q so that the maximum occurs at both A and B.
8. (5 marks) Solve the bakery problem of Example 6: Maximise Z = 40x + 25y subject to 2x + y ≤ 40, x + 2y ≤ 50, x, y ≥ 0.
9. (5 marks) Find the maximum and minimum of Z = 3x + 5y subject to x + y ≥ 2, x + 2y ≤ 10, 2x + y ≤ 14, x, y ≥ 0.
10. (Case-based) An NGO packs two types of relief kit. Kit A needs 2 hours of packing and 1 hour of checking; kit B needs 1 hour of packing and 1 hour of checking. At most 24 hours of packing and 14 hours of checking are available each day. Kit A serves 5 families and kit B serves 4 families. The NGO wants to serve as many families as possible.
   (i) Formulate the LPP. (1 mark)
   (ii) Find the corner points of the feasible region. (1 mark)
   (iii) Find how many kits of each type should be packed, and the maximum number of families served. (2 marks)

### Answers

1. Z at the corners: 0, 18, 12 + 12 = 24, 20. Maximum Z = 24 at (4, 3).
2. 2(2) + 3(3) = 13 > 12, so the constraint is broken; (2, 3) is an infeasible solution.
3. Infinitely many: every point on the segment joining (2, 5) and (6, 1) is optimal.
4. A bounded region is a closed polygon, so Z = ax + by takes only finitely many corner values and, by Theorem 2, the smallest and largest of these are the minimum and maximum. An unbounded region extends without end, so Z may decrease (or increase) without limit; the smallest corner value is a minimum only if the open half-plane ax + by < m has no feasible point.
5. Intercepts: x + 3y = 9: (9, 0), (0, 3); 2x + y = 8: (4, 0), (0, 8). Intersection: y = 8 − 2x, x + 24 − 6x = 9, x = 3, y = 2. Corners (0, 8), (3, 2), (9, 0); Z = 24, 6 + 6 = 12, 18. The open half-plane 2x + 3y < 12 has no feasible point, so minimum Z = 12 at (3, 2).
6. Corners: x = 1 and x + y = 5 give (1, 4); x + y = 5 and y = 0 give (5, 0). Z(1, 4) = 9, Z(5, 0) = 5. Maximum check: the feasible point (1, 10) gives Z = 21 > 9, so there is no maximum. Minimum check: for any feasible point x + 2y ≥ x + y ≥ 5, so x + 2y < 5 has no feasible point; minimum Z = 5 at (5, 0).
7. Z(A) = 5p, Z(B) = 4p + 3q. Equal: 5p = 4p + 3q, so p = 3q. Then Z(A) = Z(B) = 15q, which is greater than Z(C) = 6q and Z(O) = 0, so the condition is p = 3q.
8. Intercepts: 2x + y = 40: (20, 0), (0, 40); x + 2y = 50: (50, 0), (0, 25). Intersection: y = 40 − 2x, x + 80 − 4x = 50, x = 10, y = 20. Corners O(0, 0), (20, 0), (10, 20), (0, 25); Z = 0, 800, 400 + 500 = 900, 625. Make 10 cakes and 20 biscuit packets; maximum profit ₹900 a day.
9. Corners: (2, 0) and (0, 2) on x + y = 2; (7, 0) on 2x + y = 14; (6, 2) where x + 2y = 10 meets 2x + y = 14 (y = 14 − 2x, so x + 28 − 4x = 10, x = 6, y = 2); (0, 5) on x + 2y = 10. Z: (2, 0) → 6, (7, 0) → 21, (6, 2) → 18 + 10 = 28, (0, 5) → 25, (0, 2) → 10. Bounded region: maximum 28 at (6, 2), minimum 6 at (2, 0).
10. (i) Let x kits of A and y kits of B. Maximise Z = 5x + 4y subject to 2x + y ≤ 24, x + y ≤ 14, x, y ≥ 0.
    (ii) 2x + y = 24 meets x + y = 14 where x = 10, y = 4. Corners: O(0, 0), (12, 0), (10, 4), (0, 14).
    (iii) Z = 0, 60, 50 + 16 = 66, 56. Pack 10 kits of A and 4 kits of B; maximum 66 families served.
