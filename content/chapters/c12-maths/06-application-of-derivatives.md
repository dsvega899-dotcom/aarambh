---
title: Application of Derivatives
chapter: 6
summary: How derivatives measure the rate at which one quantity changes with another (related rates, marginal cost and marginal revenue), how the sign of the derivative tells us where a function is increasing or decreasing, and how to find local and absolute maxima and minima using critical points, the first derivative test, the second derivative test and the closed-interval method, with real-life optimisation problems on boxes, cones, cylinders, windows and profit. NCERT Class 12 Mathematics, Chapter 6, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Mathematics Part I, Class 12, Chapter 6, current rationalised book), in book order:

- ✅ 6.1 Introduction · derivatives as a tool in engineering, science, social science and economics · what the chapter does
- ✅ 6.2 Rate of Change of Quantities · dy/dx as the rate of change of y with respect to x · rate at a point · chain rule for two quantities that both change with time · marginal cost and marginal revenue · Examples 1–6
- ✅ 6.3 Increasing and Decreasing Functions · the function x² and its table · Definition 1 (increasing, strictly increasing, decreasing, strictly decreasing on an interval) · Definition 2 (increasing/decreasing at a point) · Theorem 1 (sign of f′ decides monotonicity, with proof using the Mean Value Theorem) · Remarks · Examples 7–13
- ✅ 6.4 Maxima and Minima · Definition 3 (maximum value, minimum value, extreme value, extreme point) · Examples 14–16 · monotonic functions and continuous functions on closed intervals · Definition 4 (local maximum and local minimum) · turning points · Theorem 2 (f′(c) = 0 at a local extremum, with proof) · critical points · Theorem 3 (First Derivative Test) · point of inflection · Examples 17–19 · Theorem 4 (Second Derivative Test) · working rule · Examples 20–26 (including the two-numbers remark)
- ✅ 6.4.1 Maximum and Minimum Values of a Function in a Closed Interval · absolute maximum and absolute minimum · Theorem 5 · Theorem 6 · working rule · Examples 27–29
- ✅ Miscellaneous Examples · Examples 30–37
- ✅ Summary
- ✅ All NCERT exercise questions solved (Exercise 6.1, 6.2, 6.3 and Miscellaneous Exercise on Chapter 6)

> **CBSE 2026-27:** This chapter is part of **Unit III Calculus** (35 marks for the whole unit, together with Continuity and Differentiability, Integrals, Applications of the Integrals and Differential Equations). The syllabus covers applications of derivatives: **rate of change of quantities**, **increasing and decreasing functions**, and **maxima and minima** (the **first derivative test** motivated geometrically and the **second derivative test** given as a provable tool), with simple problems that show the basic principles and understanding of the subject as well as real-life situations. The old sections on **tangents and normals** and on **approximations (differentials)** were removed in the 2023 rationalisation and are not examined; their exercises are no longer in the book.

## 6.1 Introduction

In Chapter 5 you learnt to differentiate composite functions, inverse trigonometric functions, implicit functions, exponential and logarithmic functions. In this chapter we **use** derivatives. Derivatives are used in engineering, science, social science, economics and many other fields.

We shall use derivatives to:

- find the **rate at which one quantity changes** with respect to another,
- decide **where a function is increasing and where it is decreasing**,
- find the **maximum and minimum values** of a function, which answers many practical questions such as "what size of box holds the most?" or "how many items should be sold for the largest profit?"

(The older book also used derivatives for tangents, normals and approximate values; those parts are no longer in the syllabus.)

## 6.2 Rate of Change of Quantities

Recall that the derivative ds/dt of distance s with respect to time t is the **rate of change of distance**, that is, the velocity.

In the same way, whenever one quantity y varies with another quantity x according to a rule y = f(x), the derivative

**dy/dx (or f′(x)) is the rate of change of y with respect to x**,

and **(dy/dx) at x = x₀** (or f′(x₀)) is the rate of change of y with respect to x **at x = x₀**.

**When both quantities change with time.** Suppose x = f(t) and y = g(t) both vary with t. By the chain rule,

**dy/dx = (dy/dt) / (dx/dt), provided dx/dt ≠ 0.**

So the rate of change of y with respect to x can be found from the rates of change of y and of x with respect to t. Read the other way, dy/dt = (dy/dx) × (dx/dt): if we know how fast x is changing with time and how y depends on x, we know how fast y is changing with time. Problems of this type are called **related rates** problems.

**Method for related rates problems:**

1. Name the changing quantities with letters, and write down the rates you are given (with signs: a quantity that is **decreasing** has a **negative** rate).
2. Write an equation connecting the quantities (area, volume, Pythagoras' theorem, similar triangles …).
3. Differentiate both sides with respect to t.
4. Substitute the values **at the instant asked about** only after differentiating, and solve for the unknown rate.
5. Give units: for example cm²/s for an area changing with time.

**Example 1.** Find the rate of change of the area of a circle per second with respect to its radius r when r = 5 cm.

*Solution.* The area of a circle of radius r is A = πr². The rate of change of A with respect to r is

dA/dr = 2πr.

At r = 5 cm: dA/dr = 2π × 5 = **10π**. So the area is changing at the rate of **10π cm² per cm** of radius.

**Example 2.** The volume of a cube is increasing at the rate of 9 cm³/s. How fast is its surface area increasing when the length of an edge is 10 cm?

*Solution.* Let the edge be x cm, the volume V and the surface area S. Then V = x³ and S = 6x², and dV/dt = 9 cm³/s.

dV/dt = 3x² · dx/dt, so 9 = 3x² · dx/dt, giving dx/dt = 3/x².

dS/dt = 12x · dx/dt = 12x × 3/x² = 36/x.

At x = 10 cm: dS/dt = 36/10 = **3.6 cm²/s**.

**Example 3.** A stone is dropped into a quiet lake and waves move in circles at a speed of 4 cm/s. At the instant when the radius of the circular wave is 10 cm, how fast is the enclosed area increasing?

*Solution.* The area enclosed by a circle of radius r is A = πr², and dr/dt = 4 cm/s.

dA/dt = 2πr · dr/dt = 2πr × 4 = 8πr.

At r = 10 cm: dA/dt = 8π × 10 = **80π cm²/s**.

> **Note:** dy/dx is positive if y increases as x increases, and negative if y decreases as x increases. So a rate given as "decreasing at 3 cm/min" must be written as −3 cm/min.

**Example 4.** The length x of a rectangle is decreasing at the rate of 3 cm/minute and the width y is increasing at the rate of 2 cm/minute. When x = 10 cm and y = 6 cm, find the rates of change of (a) the perimeter and (b) the area of the rectangle.

*Solution.* dx/dt = −3 cm/min (length decreasing) and dy/dt = 2 cm/min.

(a) Perimeter P = 2(x + y), so dP/dt = 2(dx/dt + dy/dt) = 2(−3 + 2) = **−2 cm/min**. The perimeter is decreasing at 2 cm/min.

(b) Area A = xy, so dA/dt = x · dy/dt + y · dx/dt = 10 × 2 + 6 × (−3) = 20 − 18 = **2 cm²/min**. The area is increasing at 2 cm²/min.

**Marginal cost and marginal revenue (economics).** If C(x) is the total cost of producing x units of a product, the **marginal cost (MC)** is the instantaneous rate of change of total cost with respect to the output:

**MC = dC/dx**

It tells us, approximately, the extra cost of producing one more unit. Similarly, if R(x) is the total revenue from selling x units, the **marginal revenue (MR)** is

**MR = dR/dx**

the rate of change of total revenue with respect to the number of units sold.

**Example 5.** The total cost C(x) in rupees of producing x units of an item is C(x) = 0.007x³ − 0.003x² + 15x + 4000. Find the marginal cost when 17 units are produced.

*Solution.* MC = dC/dx = 0.021x² − 0.006x + 15.

At x = 17: MC = 0.021 × 289 − 0.006 × 17 + 15 = 6.069 − 0.102 + 15 = **20.967**.

So the marginal cost at 17 units is **₹20.967** (about ₹20.97).

**Example 6.** The total revenue in rupees from selling x units of a product is R(x) = 3x² + 36x + 5. Find the marginal revenue when x = 5. (Marginal revenue is the rate of change of total revenue with respect to the number of items sold at an instant.)

*Solution.* MR = dR/dx = 6x + 36. At x = 5: MR = 30 + 36 = **66**, that is **₹66**.

## 6.3 Increasing and Decreasing Functions

In this section we use differentiation to find out whether a function is increasing, decreasing, or neither.

**A first look: f(x) = x².** Look at how the values of x² change as x increases:

| x | −2 | −3/2 | −1 | −1/2 | 0 | 1/2 | 1 | 3/2 | 2 |
|---|---|---|---|---|---|---|---|---|---|
| x² | 4 | 9/4 | 1 | 1/4 | 0 | 1/4 | 1 | 9/4 | 4 |

- To the **left of 0**, as we move from left to right the height of the graph **falls**: the values go 4, 9/4, 1, 1/4, 0. The function is **decreasing** on (−∞, 0).
- To the **right of 0**, the height **rises**: 0, 1/4, 1, 9/4, 4. The function is **increasing** on (0, ∞).

![The graph of y = x² falls (red, f′ < 0) to the left of the origin and rises (green, f′ > 0) to the right; the graph of cos x falls on (0, π) and rises on (π, 2π)](diagrams/c12-maths/ch06-increasing-decreasing.svg)

The same behaviour holds for any two points: if x₁ < x₂ < 0 then x₁² > x₂², and if 0 < x₁ < x₂ then x₁² < x₂². We now make these ideas exact.

**Definition 1.** Let I be an interval contained in the domain of a real-valued function f. Then f is said to be

(i) **increasing** on I if x₁ < x₂ in I ⇒ f(x₁) ≤ f(x₂), for all x₁, x₂ ∈ I;

(ii) **strictly increasing** on I if x₁ < x₂ in I ⇒ f(x₁) < f(x₂), for all x₁, x₂ ∈ I;

(iii) **decreasing** on I if x₁ < x₂ in I ⇒ f(x₁) ≥ f(x₂), for all x₁, x₂ ∈ I;

(iv) **strictly decreasing** on I if x₁ < x₂ in I ⇒ f(x₁) > f(x₂), for all x₁, x₂ ∈ I.

(A function that is f(x) = c for all x ∈ I is called a **constant function** on I; it is both increasing and decreasing in the sense of (i) and (iii), but neither strictly increasing nor strictly decreasing.)

In pictures: the graph of a strictly increasing function always goes **up** as we move to the right; the graph of a strictly decreasing function always goes **down**; an increasing function may also have flat pieces.

**Definition 2 (at a point).** Let x₀ be a point in the domain of a real-valued function f. Then f is said to be **increasing (or decreasing) at x₀** if there is an open interval I containing x₀ such that f is increasing (or decreasing) on I. (Strictly increasing and strictly decreasing at x₀ are defined in the same way.)

**Example 7.** Show that f(x) = 7x − 3 is increasing on ℝ.

*Solution.* *By the definition:* let x₁ and x₂ be any two real numbers with x₁ < x₂. Then 7x₁ < 7x₂, so 7x₁ − 3 < 7x₂ − 3, that is f(x₁) < f(x₂). So f is (strictly) **increasing on ℝ**.

*By the derivative (after Theorem 1 below):* f′(x) = 7 > 0 for every x, so f is increasing on ℝ.

Checking the definition directly is slow for most functions. The next theorem gives a quick test using the derivative.

**Theorem 1.** Let f be continuous on [a, b] and differentiable on the open interval (a, b). Then

(a) f is **increasing** in [a, b] if f′(x) > 0 for each x ∈ (a, b);

(b) f is **decreasing** in [a, b] if f′(x) < 0 for each x ∈ (a, b);

(c) f is a **constant** function in [a, b] if f′(x) = 0 for each x ∈ (a, b).

*Proof.* (a) Let x₁, x₂ ∈ [a, b] with x₁ < x₂. The function f is continuous on [x₁, x₂] and differentiable on (x₁, x₂), so by the **Mean Value Theorem** (Chapter 5) there is a point c between x₁ and x₂ such that

f(x₂) − f(x₁) = f′(c)(x₂ − x₁).

Here x₂ − x₁ > 0 and f′(c) > 0, so f(x₂) − f(x₁) > 0, that is f(x₁) < f(x₂). Since x₁ < x₂ were any two points of [a, b], f is increasing in [a, b].

(b) The same argument with f′(c) < 0 gives f(x₂) − f(x₁) < 0, so f(x₁) > f(x₂): f is decreasing.

(c) With f′(c) = 0 we get f(x₂) = f(x₁) for all x₁, x₂ in [a, b]: f is constant. ∎

> **Remarks.**
> (i) f is **strictly increasing** in (a, b) if f′(x) > 0 for each x ∈ (a, b), and **strictly decreasing** in (a, b) if f′(x) < 0 for each x ∈ (a, b). (The proof above actually gives the strict inequalities.)
> (ii) If f is continuous at the end points a and b as well, the same conclusion holds on the closed interval [a, b].
> (iii) A function is increasing (decreasing) on ℝ if it is so in every interval of ℝ.
> (iv) The converse is not true: f(x) = x³ is strictly increasing on ℝ, yet f′(0) = 0. A derivative that vanishes at isolated points does not spoil monotonicity.

**Method: intervals of increase and decrease.**

1. Find f′(x) and factorise it as far as possible.
2. Find the points where f′(x) = 0 (and where f′ does not exist). These split the domain into disjoint intervals.
3. In each interval, find the sign of f′(x) (test one point, or use the signs of the factors).
4. f′ > 0 ⇒ increasing there; f′ < 0 ⇒ decreasing there.

**Example 8.** Show that f(x) = x³ − 3x² + 4x, x ∈ ℝ, is increasing on ℝ.

*Solution.* f′(x) = 3x² − 6x + 4 = 3(x² − 2x + 1) + 1 = **3(x − 1)² + 1 > 0** for every x ∈ ℝ. Hence f is (strictly) **increasing on ℝ**.

**Example 9.** Prove that f(x) = cos x is

(a) decreasing in (0, π);

(b) increasing in (π, 2π);

(c) neither increasing nor decreasing in (0, 2π).

*Solution.* f′(x) = −sin x.

(a) For x ∈ (0, π), sin x > 0, so f′(x) < 0. Hence f is (strictly) **decreasing in (0, π)**.

(b) For x ∈ (π, 2π), sin x < 0, so f′(x) > 0. Hence f is (strictly) **increasing in (π, 2π)**.

(c) From (a) and (b), f decreases on (0, π) and increases on (π, 2π). So on the whole interval (0, 2π) it is **neither increasing nor decreasing**. (For instance, π/2 < π but cos(π/2) = 0 > cos π = −1; and π < 3π/2 but cos π = −1 < cos(3π/2) = 0.)

> **Note:** cos x is also continuous at 0 and π, so by Remark (ii) it is decreasing on [0, π] and increasing on [π, 2π].

**Example 10.** Find the intervals in which f(x) = x² − 4x + 6 is (a) increasing (b) decreasing.

*Solution.* f′(x) = 2x − 4 = 2(x − 2). So f′(x) = 0 at x = 2, which divides the real line into (−∞, 2) and (2, ∞).

| Interval | Sign of f′(x) = 2(x − 2) | Nature of f |
|---|---|---|
| (−∞, 2) | − | strictly decreasing |
| (2, ∞) | + | strictly increasing |

(a) f is **increasing on [2, ∞)**; (b) f is **decreasing on (−∞, 2]**. (Since f is continuous at 2, the point 2 may be included in both; strictly, the open intervals (2, ∞) and (−∞, 2) are the intervals of strict increase and strict decrease.)

**Example 11.** Find the intervals in which f(x) = 4x³ − 6x² − 72x + 30 is (a) increasing (b) decreasing.

*Solution.* f′(x) = 12x² − 12x − 72 = 12(x² − x − 6) = **12(x − 3)(x + 2)**.

f′(x) = 0 at x = −2 and x = 3. These split ℝ into (−∞, −2), (−2, 3) and (3, ∞).

![Sign chart for f′(x) = 12(x + 2)(x − 3): positive on (−∞, −2), negative on (−2, 3), positive on (3, ∞)](diagrams/c12-maths/ch06-sign-chart.svg)

| Interval | Sign of x + 2 | Sign of x − 3 | Sign of f′(x) | Nature of f |
|---|---|---|---|---|
| (−∞, −2) | − | − | + | strictly increasing |
| (−2, 3) | + | − | − | strictly decreasing |
| (3, ∞) | + | + | + | strictly increasing |

(a) f is **increasing in (−∞, −2) and (3, ∞)**; (b) f is **decreasing in (−2, 3)**.

**Example 12.** Find the intervals in which f(x) = sin 3x, x ∈ [0, π/2], is (a) increasing (b) decreasing.

*Solution.* f′(x) = 3 cos 3x. For x ∈ [0, π/2], 3x ∈ [0, 3π/2].

f′(x) = 0 gives cos 3x = 0, so 3x = π/2 or 3π/2, that is x = π/6 or x = π/2. The point π/6 divides [0, π/2] into [0, π/6) and (π/6, π/2].

- For 0 ≤ x < π/6: 0 ≤ 3x < π/2, so cos 3x > 0 and f′(x) > 0.
- For π/6 < x < π/2: π/2 < 3x < 3π/2, so cos 3x < 0 and f′(x) < 0.

f is continuous at 0, π/6 and π/2. Hence (a) f is **increasing in [0, π/6]** and (b) f is **decreasing in [π/6, π/2]**.

**Example 13.** Find the intervals in which f(x) = sin x + cos x, 0 ≤ x ≤ 2π, is increasing or decreasing.

*Solution.* f′(x) = cos x − sin x.

f′(x) = 0 ⇒ sin x = cos x ⇒ tan x = 1 ⇒ x = π/4 or 5π/4 in [0, 2π]. These split the interval into [0, π/4), (π/4, 5π/4) and (5π/4, 2π].

| Interval | Sign of f′(x) = cos x − sin x | Nature of f |
|---|---|---|
| [0, π/4) | + (e.g. at 0: 1 − 0 = 1) | increasing |
| (π/4, 5π/4) | − (e.g. at π/2: 0 − 1 = −1) | decreasing |
| (5π/4, 2π] | + (e.g. at 3π/2: 0 − (−1) = 1) | increasing |

Hence f is **increasing in [0, π/4] and [5π/4, 2π]**, and **decreasing in [π/4, 5π/4]**.

## 6.4 Maxima and Minima

Many practical problems ask for the **largest** or **smallest** value of some quantity:

- the profit from a grove of plants, as a function of how many plants are grown, and the number of plants that gives the largest profit;
- the height reached by a ball thrown up, and the time at which it is highest;
- the path of a missile, and the angle of firing that gives the greatest range;
- the shape of a tank or a can that uses the least material for a given volume.

Derivatives give a systematic way to solve all of these. We first define the words carefully.

**Definition 3.** Let f be a function defined on an interval I. Then

(a) f has a **maximum value** in I if there is a point c in I such that f(c) ≥ f(x) for all x ∈ I. The number f(c) is the **maximum value** of f in I, and c is a **point of maximum value** of f in I.

(b) f has a **minimum value** in I if there is a point c in I such that f(c) ≤ f(x) for all x ∈ I. The number f(c) is the **minimum value** of f in I, and c is a **point of minimum value** of f in I.

(c) f has an **extreme value** in I if there is a point c in I such that f(c) is either the maximum or the minimum value of f in I. Then f(c) is an **extreme value** of f in I and c is an **extreme point**.

> **Remark:** Some functions have a largest or smallest value even at a point where they are not differentiable, and a graph can show this (see Example 15). Some functions have neither (see Example 16).

**Example 14.** Find the maximum and the minimum values, if any, of f(x) = x², x ∈ ℝ.

*Solution.* For every real x, x² ≥ 0 = f(0). So the **minimum value is 0**, at x = 0. There is **no maximum value**, because x² can be made as large as we like (x² > M whenever |x| > √M); the graph has no highest point.

> **Note:** If we restrict the domain to [−2, 1], then f has the maximum value (−2)² = 4 at x = −2.

**Example 15.** Find the maximum and the minimum values, if any, of f(x) = |x|, x ∈ ℝ.

*Solution.* For every real x, |x| ≥ 0 = f(0). So the **minimum value is 0**, at x = 0. The values |x| grow without bound, so there is **no maximum value**.

> **Notes:** (i) If we restrict the domain of f to [−2, 1], then f has the maximum value |−2| = 2 at x = −2. (ii) The function |x| is **not differentiable at x = 0**, yet it has its minimum there. So a minimum (or maximum) can occur at a point where the derivative does not exist.

**Example 16.** Find the maximum and the minimum values, if any, of f(x) = x, x ∈ (0, 1).

*Solution.* f is strictly increasing on (0, 1). Suppose some point x₁ ∈ (0, 1) gave the minimum. But x₁/2 is also in (0, 1), and f(x₁/2) = x₁/2 < x₁ = f(x₁), a smaller value. So there is **no minimum**. Similarly, if x₁ gave the maximum, then (x₁ + 1)/2 ∈ (0, 1) and f((x₁ + 1)/2) = (x₁ + 1)/2 > x₁. So there is **no maximum**. The function has **neither a maximum nor a minimum value** on (0, 1).

> **Note:** If we include the end points, so that the domain is [0, 1], then f has the minimum value 0 at x = 0 and the maximum value 1 at x = 1.

These examples suggest two facts that we accept (their proofs are beyond this book):

- **Every monotonic function assumes its maximum and minimum values (if any) at the end points of its domain.**
- **Every continuous function on a closed interval has a maximum value and a minimum value.**

### Local maxima and local minima

Look at a graph with hills and valleys. At the top of a hill the value of the function is larger than at all **nearby** points, even if it is not the largest value overall. Such a point is a **local** maximum.

**Definition 4.** Let f be a real-valued function and let c be an **interior point** of its domain. Then

(a) c is a **point of local maximum** if there is an h > 0 such that f(c) ≥ f(x) for all x in (c − h, c + h), x ≠ c. The value f(c) is called the **local maximum value** of f.

(b) c is a **point of local minimum** if there is an h > 0 such that f(c) ≤ f(x) for all x in (c − h, c + h), x ≠ c. The value f(c) is called the **local minimum value** of f.

**Geometric picture.** Suppose c is a point of local maximum and f is differentiable near c. Just to the left of c the graph is rising, so f is increasing and f′(x) > 0 on (c − h, c); just to the right of c the graph is falling, so f′(x) < 0 on (c, c + h). The sign of f′ changes from **positive to negative** as we pass through c, and the tangent at c is horizontal: f′(c) = 0. At a local minimum the sign of f′ changes from **negative to positive**, and again f′(c) = 0. Points like these, where the graph turns round, are called **turning points**.

![Graph of y = x³ − 3x + 3 with a local maximum at (−1, 5) and a local minimum at (1, 1); the tangent is horizontal at both, f′ > 0 before −1, f′ < 0 between −1 and 1, f′ > 0 after 1](diagrams/c12-maths/ch06-local-max-min.svg)

**Theorem 2.** Let f be a function defined on an open interval I and let c ∈ I. If f has a local maximum or a local minimum at x = c and f is differentiable at c, then **f′(c) = 0**.

*Proof.* Suppose c is a point of local maximum. Then there is an h > 0 such that f(c) ≥ f(x), that is f(x) − f(c) ≤ 0, for all x in (c − h, c + h).

- Take x = c + k with 0 < k < h. Then (f(c + k) − f(c))/k ≤ 0 (numerator ≤ 0, denominator > 0). Letting k → 0⁺ gives **f′(c) ≤ 0**.
- Take x = c + k with −h < k < 0. Then (f(c + k) − f(c))/k ≥ 0 (numerator ≤ 0, denominator < 0). Letting k → 0⁻ gives **f′(c) ≥ 0**.

Since f is differentiable at c, both one-sided limits equal f′(c). So f′(c) ≤ 0 and f′(c) ≥ 0, hence f′(c) = 0.

If c is a point of local minimum, then c is a point of local maximum of −f, so (−f)′(c) = 0, that is f′(c) = 0 again. ∎

> **Remark:** The **converse is not true**: f′(c) = 0 does not guarantee a local maximum or minimum. For f(x) = x³, f′(0) = 0, but f is increasing on ℝ and 0 is neither a local maximum nor a local minimum.

So the only places where a local maximum or minimum can occur are the points where f′ is zero or where f is not differentiable.

**Critical point.** A point c in the domain of f at which **either f′(c) = 0 or f is not differentiable** is called a **critical point** of f.

> **Note:** If f is continuous at c and f′(c) = 0, then there is an h > 0 such that f is differentiable in (c − h, c + h) except possibly at c; this is the setting of the next test.

**Theorem 3 (First Derivative Test).** Let f be a function defined on an open interval I, and let f be continuous at a critical point c in I. Then:

(i) If f′(x) changes sign from **positive to negative** as x increases through c (that is, f′(x) > 0 at every point sufficiently close to and to the left of c, and f′(x) < 0 at every point sufficiently close to and to the right of c), then c is a **point of local maximum**.

(ii) If f′(x) changes sign from **negative to positive** as x increases through c, then c is a **point of local minimum**.

(iii) If f′(x) **does not change sign** as x increases through c, then c is **neither** a point of local maximum nor a point of local minimum. Such a point is called a **point of inflection**.

This test follows from the geometric picture above: + then − means the graph rises then falls (a hill); − then + means it falls then rises (a valley); no change means the graph keeps rising (or keeps falling) through c.

![The graph of y = 2x³ − 6x² + 6x + 5 has a horizontal tangent at (1, 7) but keeps rising on both sides, so x = 1 is a point of inflection, not a turning point](diagrams/c12-maths/ch06-point-of-inflection.svg)

> **Remark:** If c is a point of local maximum, f(c) is a local maximum value; if c is a point of local minimum, f(c) is a local minimum value. Points of local maximum and local minimum together are **local extreme points**.

| Sign of f′ just left of c | Sign of f′ just right of c | Conclusion at c |
|---|---|---|
| + | − | local maximum |
| − | + | local minimum |
| + | + | neither (point of inflection) |
| − | − | neither (point of inflection) |

**Example 17.** Find all points of local maxima and local minima of f(x) = x³ − 3x + 3.

*Solution.* f′(x) = 3x² − 3 = 3(x − 1)(x + 1). f′(x) = 0 at **x = 1 and x = −1**. These are the only critical points.

- At x = 1: for values close to and to the left of 1, f′(x) < 0 (for example f′(0.9) = 3(−0.1)(1.9) < 0); for values close to and to the right of 1, f′(x) > 0. f′ changes from − to +, so **x = 1 is a point of local minimum**, and the local minimum value is f(1) = 1 − 3 + 3 = **1**.
- At x = −1: just to the left, f′(x) > 0; just to the right, f′(x) < 0. f′ changes from + to −, so **x = −1 is a point of local maximum**, and the local maximum value is f(−1) = −1 + 3 + 3 = **5**.

| Values of x near the critical point | Sign of f′(x) = 3(x − 1)(x + 1) |
|---|---|
| close to 1, to the right (say 1.1) | > 0 |
| close to 1, to the left (say 0.9) | < 0 |
| close to −1, to the right (say −0.9) | < 0 |
| close to −1, to the left (say −1.1) | > 0 |

**Example 18.** Find all points of local maxima and local minima of f(x) = 2x³ − 6x² + 6x + 5.

*Solution.* f′(x) = 6x² − 12x + 6 = **6(x − 1)²**. f′(x) = 0 only at x = 1, so x = 1 is the only critical point.

But f′(x) = 6(x − 1)² ≥ 0 for every x, and f′(x) > 0 on both sides of 1. So f′ does **not change sign** as x passes through 1. By the first derivative test, **x = 1 is neither a point of local maximum nor a point of local minimum**; it is a **point of inflection**. The function has no local extreme points.

> **Remark:** Since f′(x) never changes sign on ℝ in this example, the graph of f has **no turning points**, and so f has no local maximum or minimum at all.

**Example 19.** Find the local minimum value of f(x) = 3 + |x|, x ∈ ℝ.

*Solution.* f is not differentiable at x = 0, so we cannot use f′(0); the first derivative test (or a direct argument) still works. For x < 0, f(x) = 3 − x and f′(x) = −1 < 0; for x > 0, f(x) = 3 + x and f′(x) = 1 > 0. So f′ changes from − to + at the critical point 0 (where f is continuous), and **x = 0 is a point of local minimum**, with local minimum value f(0) = **3**. (Directly: |x| ≥ 0, so f(x) ≥ 3 = f(0) for every x.)

### Second Derivative Test

Often it is quicker to look at the sign of f″ at the critical point instead of examining f′ on both sides.

**Theorem 4 (Second Derivative Test).** Let f be a function defined on an interval I and c ∈ I. Let f be twice differentiable at c. Then

(i) x = c is a **point of local maximum** if f′(c) = 0 and **f″(c) < 0**. The value f(c) is the local maximum value of f.

(ii) x = c is a **point of local minimum** if f′(c) = 0 and **f″(c) > 0**. The value f(c) is the local minimum value of f.

(iii) The test **fails** if f′(c) = 0 and f″(c) = 0. In this case we go back to the first derivative test and decide whether c is a point of local maximum, local minimum or inflection.

*Why it works.* (i) Here f″(c) = lim (f′(x) − f′(c))/(x − c) = lim f′(x)/(x − c) as x → c, and this limit is negative. So for x close to c, f′(x)/(x − c) < 0. For x a little less than c, x − c < 0, so f′(x) > 0; for x a little more than c, x − c > 0, so f′(x) < 0. Thus f′ changes from + to − at c, and by the first derivative test c is a point of local maximum. Part (ii) is the same with the signs reversed. For (iii), the examples f(x) = x⁴ (local min at 0), −x⁴ (local max at 0) and x³ (neither) all have f′(0) = f″(0) = 0, so f″(c) = 0 alone tells us nothing.

> **Remark:** "f is twice differentiable at c" means the second derivative of f exists at c. In picture form: f″(c) < 0 means the graph bends **downwards** (like ∩) near c, so a point with a horizontal tangent is a hilltop; f″(c) > 0 means the graph bends **upwards** (like ∪), so it is a valley.

**Working rule for local extreme values (second derivative test):**

1. Find f′(x) and solve f′(x) = 0 to get the critical points (also note any points where f′ does not exist).
2. Find f″(x) and evaluate it at each critical point c.
3. f″(c) < 0 ⇒ local maximum; f″(c) > 0 ⇒ local minimum; f″(c) = 0 ⇒ use the first derivative test.
4. Find the local maximum or minimum value by computing f(c).

**Example 20.** Find the local maximum and local minimum values of f(x) = 3x⁴ + 4x³ − 12x² + 12.

*Solution.* f′(x) = 12x³ + 12x² − 24x = 12x(x² + x − 2) = **12x(x − 1)(x + 2)**. f′(x) = 0 at x = 0, x = 1 and x = −2.

f″(x) = 36x² + 24x − 24 = 12(3x² + 2x − 2).

| Critical point | f″(c) | Conclusion | Value f(c) |
|---|---|---|---|
| x = 0 | −24 < 0 | local maximum | f(0) = **12** |
| x = 1 | 36 > 0 | local minimum | f(1) = 3 + 4 − 12 + 12 = **7** |
| x = −2 | 144 − 48 − 24 = 72 > 0 | local minimum | f(−2) = 48 − 32 − 48 + 12 = **−20** |

So x = 0 is a point of local maximum with local maximum value **12**, and x = 1 and x = −2 are points of local minimum with local minimum values **7 and −20**.

**Example 21.** Find all the points of local maxima and local minima of f(x) = 2x³ − 6x² + 6x + 5.

*Solution.* f′(x) = 6(x − 1)², which is 0 only at x = 1. f″(x) = 12(x − 1), so f″(1) = 0: the **second derivative test fails**.

Go back to the first derivative test. As in Example 18, f′(x) = 6(x − 1)² > 0 for every x ≠ 1, so f′ does not change sign at 1. Hence **x = 1 is neither a point of local maximum nor of local minimum**; it is a **point of inflection**, and f has no local extreme points.

**Working rule for word problems on maxima and minima:**

1. Draw a figure if it helps, and name the variables.
2. Write the quantity to be maximised or minimised (say S) in terms of the variables, then use the given condition to write S as a function of **one** variable.
3. Find dS/dx and solve dS/dx = 0.
4. Use the second derivative test (or the first derivative test) to check that the value found gives a maximum or a minimum as required.
5. Answer the question asked (dimensions, the maximum value, etc.), and check that the answer makes sense (lengths positive, within the allowed range).

**Example 22.** Find two positive numbers whose sum is 15 and the sum of whose squares is minimum.

*Solution.* Let the numbers be x and 15 − x, 0 < x < 15. Let

S(x) = x² + (15 − x)².

S′(x) = 2x − 2(15 − x) = 4x − 30, so S′(x) = 0 gives **x = 15/2**.

S″(x) = 4 > 0, so x = 15/2 is a point of local minimum of S (and, since S″ > 0 everywhere, the smallest value).

The numbers are **15/2 and 15/2**, and the least sum of squares is 2 × 225/4 = 225/2.

> **Remark:** Proceeding in the same way, we can prove that **the two positive numbers whose sum is k and the sum of whose squares is minimum are k/2 and k/2**.

**Example 23.** Find the shortest distance of the point (0, c) from the parabola y = x², where 1/2 ≤ c ≤ 5.

*Solution.* Let (h, k) be any point on the parabola, so k = h². Its distance D from (0, c) satisfies

D² = (h − 0)² + (k − c)² = h² + (k − c)² = **k + (k − c)²** (using h² = k).

D is least when D² is least, so let g(k) = k + (k − c)², k ≥ 0.

g′(k) = 1 + 2(k − c). g′(k) = 0 gives **k = (2c − 1)/2** = c − 1/2, which is ≥ 0 because c ≥ 1/2.

For k < (2c − 1)/2, 2(k − c) + 1 < 0, so g′(k) < 0; for k > (2c − 1)/2, g′(k) > 0. (Also g″(k) = 2 > 0.) So g, and hence D, is least at k = (2c − 1)/2.

Then D² = (c − 1/2) + (−1/2)² = c − 1/2 + 1/4 = c − 1/4 = (4c − 1)/4.

The shortest distance is **√(4c − 1)/2**.

**Example 24.** AP and BQ are two vertical poles at points A and B, with AP = 16 m, BQ = 22 m and AB = 20 m. Find the distance from A of the point R on AB such that RP² + RQ² is minimum.

*Solution.* Let AR = x m, so RB = (20 − x) m, 0 < x < 20. Since the poles are vertical, triangles PAR and QBR are right-angled at A and B:

RP² = x² + 16² = x² + 256 and RQ² = (20 − x)² + 22² = (20 − x)² + 484.

Let S(x) = RP² + RQ² = x² + 256 + (20 − x)² + 484 = 2x² − 40x + 1140.

S′(x) = 4x − 40 = 0 gives **x = 10**. S″(x) = 4 > 0, so S is minimum at x = 10.

R must be **10 m from A** (the midpoint of AB). Then RP² + RQ² = 200 − 400 + 1140 = 940 m².

**Example 25.** The three sides of a trapezium other than the base are each 10 cm. Find the area of the trapezium when it is maximum.

*Solution.* Let ABCD be the trapezium with base AB and AD = DC = CB = 10 cm. Draw DP and CQ perpendicular to AB. By symmetry AP = QB; call this x cm. Then PQ = DC = 10, AB = 10 + 2x, and the height is DP = √(100 − x²), with 0 < x < 10.

Area A(x) = (1/2)(sum of parallel sides) × height = (1/2)(10 + 10 + 2x)√(100 − x²) = **(x + 10)√(100 − x²)**.

A′(x) = √(100 − x²) + (x + 10) × (−x)/√(100 − x²) = (100 − x² − x² − 10x)/√(100 − x²) = −2(x² + 5x − 50)/√(100 − x²) = **−2(x + 10)(x − 5)/√(100 − x²)**.

A′(x) = 0 gives x = 5 (x = −10 is not allowed). For 0 < x < 5, A′(x) > 0; for 5 < x < 10, A′(x) < 0. So A is maximum at x = 5. (Equivalently A″(5) = −30/√75 = −2√3 < 0.)

Maximum area = (5 + 10)√(100 − 25) = 15√75 = 15 × 5√3 = **75√3 cm²**.

**Example 26.** Prove that the radius of the right circular cylinder of greatest curved surface area which can be inscribed in a given cone is half that of the cone.

*Solution.* Let the cone have base radius r and height h (fixed). Let an inscribed cylinder have base radius x (0 < x < r) and height H. Its top rim touches the slant side of the cone. By similar triangles (the small cone above the cylinder is similar to the whole cone),

(h − H)/h = x/r, so **H = h(r − x)/r**.

Curved surface area of the cylinder: S(x) = 2πxH = (2πh/r)(rx − x²).

S′(x) = (2πh/r)(r − 2x) = 0 gives **x = r/2**.

S″(x) = −4πh/r < 0, so S is maximum at x = r/2.

Hence the radius of the cylinder of greatest curved surface area is **r/2, half the radius of the cone**. ∎

### 6.4.1 Maximum and Minimum Values of a Function in a Closed Interval

Consider f(x) = x + 2, x ∈ (0, 1). It is continuous and differentiable on (0, 1), and f′(x) = 1 ≠ 0, so it has no critical point and **no local maximum or minimum**. It also has no maximum or minimum value on (0, 1) (as in Example 16).

But if we extend the domain to the **closed** interval [0, 1], f still has no local maximum or minimum, yet it now has the **minimum value 2 at x = 0** and the **maximum value 3 at x = 1**. These are called the **absolute minimum value** and **absolute maximum value** (also the global or greatest/least values) of f on [0, 1].

So on a closed interval, the absolute maximum and minimum can occur at a critical point **inside** the interval or at an **end point**. We accept two results.

**Theorem 5.** Let f be a continuous function on an interval I = [a, b]. Then f has an **absolute maximum value** and f attains it at least once in I. Also, f has an **absolute minimum value** and attains it at least once in I.

**Theorem 6.** Let f be a differentiable function on I and let c be any **interior point** of I. Then

(a) f′(c) = 0 if f attains its absolute maximum value at c;

(b) f′(c) = 0 if f attains its absolute minimum value at c.

(An interior absolute maximum is also a local maximum, so Theorem 6 follows from Theorem 2.)

So, for a function continuous on [a, b], the absolute maximum and minimum are found among the **critical points** in the interval and the **end points**.

**Working rule for absolute maximum and absolute minimum values on [a, b]:**

1. Find all critical points of f in the interval (points where f′(x) = 0 or f is not differentiable).
2. Take the end points a and b as well.
3. Calculate the value of f at all these points.
4. The largest of these values is the **absolute maximum value** and the smallest is the **absolute minimum value**.

**Example 27.** Find the absolute maximum and minimum values of f(x) = 2x³ − 15x² + 36x + 1 on [1, 5].

*Solution.* f′(x) = 6x² − 30x + 36 = 6(x² − 5x + 6) = **6(x − 2)(x − 3)**. f′(x) = 0 at x = 2 and x = 3, both inside [1, 5].

| x | 1 (end point) | 2 | 3 | 5 (end point) |
|---|---|---|---|---|
| f(x) | 2 − 15 + 36 + 1 = 24 | 16 − 60 + 72 + 1 = 29 | 54 − 135 + 108 + 1 = 28 | 250 − 375 + 180 + 1 = 56 |

The **absolute maximum value is 56, at x = 5**, and the **absolute minimum value is 24, at x = 1**.

**Example 28.** Find the absolute maximum and minimum values of f(x) = 12x^(4/3) − 6x^(1/3), x ∈ [−1, 1].

*Solution.* f′(x) = 16x^(1/3) − 2x^(−2/3) = 2(8x − 1)/x^(2/3).

- f′(x) = 0 when 8x − 1 = 0, that is x = 1/8.
- f′(x) does not exist at x = 0 (but f is defined and continuous there).

So the critical points are 0 and 1/8. With the end points −1 and 1:

| x | −1 | 0 | 1/8 | 1 |
|---|---|---|---|---|
| f(x) | 12(1) − 6(−1) = 18 | 0 | 12(1/16) − 6(1/2) = 3/4 − 3 = −9/4 | 12 − 6 = 6 |

(Here (−1)^(4/3) = ((−1)^(1/3))⁴ = 1 and (1/8)^(1/3) = 1/2, (1/8)^(4/3) = 1/16.)

The **absolute maximum value is 18, at x = −1**, and the **absolute minimum value is −9/4, at x = 1/8**.

**Example 29.** An enemy Apache helicopter is flying along the curve y = x² + 7. A soldier placed at (3, 7) wants to shoot down the helicopter when it is nearest to him. Find the nearest distance.

*Solution.* For each x, the helicopter is at (x, x² + 7). Its distance D from (3, 7) satisfies

D² = (x − 3)² + (x² + 7 − 7)² = (x − 3)² + x⁴.

D is least when f(x) = (x − 3)² + x⁴ is least.

f′(x) = 2(x − 3) + 4x³ = 2(2x³ + x − 3) = **2(x − 1)(2x² + 2x + 3)**.

f′(x) = 0 gives x = 1 only, because 2x² + 2x + 3 = 0 has discriminant 4 − 24 < 0 and so no real roots.

f″(x) = 2 + 12x² > 0, so f has a minimum at x = 1 (in fact the least value, since it is the only critical point).

At x = 1 the helicopter is at (1, 8), and D = √((1 − 3)² + 1⁴) = √(4 + 1) = **√5**.

The nearest distance is **√5 units**.

## Miscellaneous Examples

**Example 30.** A car starts from a point P at time t = 0 seconds and stops at a point Q. The distance x (in metres) covered by it in t seconds is x = t²(2 − t/3). Find the time taken to reach Q and the distance between P and Q.

*Solution.* x = 2t² − t³/3, so the velocity is v = dx/dt = 4t − t² = t(4 − t).

The car stops at Q when v = 0, that is t = 0 or t = 4. At t = 0 the car is just starting at P, so it reaches Q at **t = 4 seconds**.

Distance PQ = x at t = 4 = 16(2 − 4/3) = 16 × 2/3 = **32/3 m** (about 10.67 m).

**Example 31.** A water tank is an inverted right circular cone with its axis vertical and vertex lowermost. Its semi-vertical angle is tan⁻¹(0.5). Water is poured in at a constant rate of 5 m³ per hour. Find the rate at which the water level is rising when the depth of water is 4 m.

*Solution.* Let r, h and α be the radius of the water surface, the depth of water and the semi-vertical angle at time t. tan α = r/h = 0.5, so **r = h/2**.

Volume of water V = (1/3)πr²h = (1/3)π(h²/4)h = **πh³/12**.

dV/dt = (πh²/4) · dh/dt.

With dV/dt = 5 and h = 4: 5 = (π × 16/4) dh/dt = 4π dh/dt, so dh/dt = 5/(4π).

Taking π = 22/7: dh/dt = 5 × 7/88 = **35/88 m/h** (about 0.40 m/h).

**Example 32.** A man 2 metres tall walks at a uniform speed of 5 km/h away from a lamp post 6 metres high. Find the rate at which the length of his shadow increases.

*Solution.* Let AB be the lamp post (AB = 6 m) with the lamp at B, MN the man (MN = 2 m), AM = l m his distance from the post, and MS = s m the length of his shadow, where S is the tip of the shadow. Triangles SMN and SAB are similar (both right-angled, common angle at S), so

MN/AB = MS/AS ⇒ 2/6 = s/(l + s) ⇒ 3s = l + s ⇒ **s = l/2**.

Differentiating with respect to t: ds/dt = (1/2) dl/dt = (1/2) × 5 = **5/2 km/h**.

The shadow lengthens at **2.5 km/h** (whatever his distance from the post).

**Example 33.** Find the intervals in which f(x) = (3/10)x⁴ − (4/5)x³ − 3x² + (36/5)x + 11 is (a) increasing (b) decreasing.

*Solution.* f′(x) = (6/5)x³ − (12/5)x² − 6x + 36/5 = (6/5)(x³ − 2x² − 5x + 6) = **(6/5)(x − 1)(x + 2)(x − 3)**.

(Check: x = 1 makes x³ − 2x² − 5x + 6 = 0; dividing by x − 1 leaves x² − x − 6 = (x + 2)(x − 3).)

f′(x) = 0 at x = −2, 1, 3, giving the intervals (−∞, −2), (−2, 1), (1, 3), (3, ∞).

| Interval | Signs of (x + 2), (x − 1), (x − 3) | Sign of f′ | Nature of f |
|---|---|---|---|
| (−∞, −2) | −, −, − | − | decreasing |
| (−2, 1) | +, −, − | + | increasing |
| (1, 3) | +, +, − | − | decreasing |
| (3, ∞) | +, +, + | + | increasing |

(a) f is **increasing in (−2, 1) and (3, ∞)**; (b) f is **decreasing in (−∞, −2) and (1, 3)**.

**Example 34.** Show that f(x) = tan⁻¹(sin x + cos x), x > 0, is an increasing function in (0, π/4).

*Solution.* f′(x) = (cos x − sin x)/(1 + (sin x + cos x)²) = (cos x − sin x)/(1 + 1 + 2 sin x cos x) = **(cos x − sin x)/(2 + sin 2x)**.

For x ∈ (0, π/4): cos x > sin x, so the numerator is positive; and 2 + sin 2x > 0. Hence f′(x) > 0 in (0, π/4), and f is **increasing in (0, π/4)**.

**Example 35.** A circular disc of radius 3 cm is being heated. Because of expansion its radius increases at 0.05 cm/s. Find the rate at which its area is increasing when the radius is 3.2 cm.

*Solution.* A = πr², so dA/dt = 2πr · dr/dt. At r = 3.2 cm with dr/dt = 0.05 cm/s:

dA/dt = 2π × 3.2 × 0.05 = **0.32π cm²/s** (about 1.005 cm²/s).

**Example 36.** An open-topped box is to be made by removing equal squares from each corner of a 3 m by 8 m rectangular sheet of aluminium and folding up the sides. Find the volume of the largest such box.

*Solution.* Let the side of each removed square be x m. The box has base (8 − 2x) by (3 − 2x) and height x, with 0 < x < 3/2.

V(x) = x(8 − 2x)(3 − 2x) = 4x³ − 22x² + 24x.

V′(x) = 12x² − 44x + 24 = 4(3x² − 11x + 6) = **4(3x − 2)(x − 3)**.

V′(x) = 0 gives x = 2/3 or x = 3. But x = 3 is impossible (x must be less than 3/2), so x = 2/3.

V″(x) = 24x − 44; V″(2/3) = 16 − 44 = −28 < 0, so V is maximum at x = 2/3.

Largest volume = (2/3)(8 − 4/3)(3 − 4/3) = (2/3)(20/3)(5/3) = **200/27 m³** (about 7.41 m³).

**Example 37.** A manufacturer can sell x items at a price of ₹(5 − x/100) each. The cost price of x items is ₹(x/5 + 500). Find the number of items he should sell to earn the maximum profit.

*Solution.* Selling price of x items: S(x) = (5 − x/100)x = 5x − x²/100. Cost C(x) = x/5 + 500.

Profit P(x) = S(x) − C(x) = 5x − x²/100 − x/5 − 500 = **(24/5)x − x²/100 − 500**.

P′(x) = 24/5 − x/50 = 0 gives **x = 240**. P″(x) = −1/50 < 0, so P is maximum at x = 240.

He should sell **240 items**. (The maximum profit is then P(240) = 1152 − 576 − 500 = ₹76.)

## Summary

- If y = f(x), then **dy/dx (or f′(x)) is the rate of change of y with respect to x**, and (dy/dx) at x = x₀ is the rate of change at x = x₀.
- If x and y both vary with t, then **dy/dx = (dy/dt)/(dx/dt)**, provided dx/dt ≠ 0. Equivalently dy/dt = (dy/dx)(dx/dt).
- **Marginal cost** = dC/dx and **marginal revenue** = dR/dx.
- A function f is
  - **increasing** on (a, b) if x₁ < x₂ in (a, b) ⇒ f(x₁) ≤ f(x₂); **strictly increasing** if this gives f(x₁) < f(x₂);
  - **decreasing** on (a, b) if x₁ < x₂ ⇒ f(x₁) ≥ f(x₂); **strictly decreasing** if this gives f(x₁) > f(x₂).
- If f is continuous on [a, b] and differentiable on (a, b): f′(x) > 0 on (a, b) ⇒ f increasing in [a, b]; f′(x) < 0 ⇒ f decreasing in [a, b]; f′(x) = 0 ⇒ f constant in [a, b].
- A point c in the domain of f where f′(c) = 0 or f is not differentiable is a **critical point** of f.
- **First derivative test:** at a critical point c where f is continuous, f′ changing from + to − ⇒ local maximum; from − to + ⇒ local minimum; no change of sign ⇒ neither (a point of inflection).
- **Second derivative test:** if f′(c) = 0, then f″(c) < 0 ⇒ local maximum; f″(c) > 0 ⇒ local minimum; f″(c) = 0 ⇒ the test fails and we use the first derivative test.
- **Absolute maximum/minimum on [a, b]:** find all critical points in [a, b], add the end points, evaluate f at all of them; the largest value is the absolute maximum and the smallest is the absolute minimum.

## Key formulas

| Idea | Formula or rule |
|---|---|
| Rate of change of y with respect to x | dy/dx, or f′(x₀) at x = x₀ |
| Related rates (chain rule) | dy/dt = (dy/dx)(dx/dt); dy/dx = (dy/dt)/(dx/dt), dx/dt ≠ 0 |
| Marginal cost / revenue | MC = dC/dx, MR = dR/dx |
| Increasing / decreasing | f′ > 0 on (a, b) ⇒ increasing; f′ < 0 ⇒ decreasing; f′ = 0 ⇒ constant |
| Critical point | f′(c) = 0 or f′(c) does not exist |
| Necessary condition (Theorem 2) | local extremum at c and f differentiable at c ⇒ f′(c) = 0 |
| First derivative test | + to − : local max; − to + : local min; no change: neither |
| Second derivative test | f′(c) = 0, f″(c) < 0 : local max; f″(c) > 0 : local min; f″(c) = 0 : fails |
| Absolute extrema on [a, b] | compare f at critical points and at a, b |
| Useful formulas | circle: A = πr², C = 2πr; sphere: V = (4/3)πr³, S = 4πr²; cone: V = (1/3)πr²h, curved S = πrl, l² = r² + h²; cylinder: V = πr²h, curved S = 2πrh, total S = 2πr² + 2πrh; cube: V = x³, S = 6x² |

## Common mistakes

- Substituting the given values **before** differentiating in a related-rates problem (for example putting r = 10 into A = πr² first gives a constant, whose derivative is 0).
- Forgetting the **minus sign** for a decreasing quantity (a length decreasing at 3 cm/min has dx/dt = −3).
- Thinking that f′(c) = 0 always means a maximum or minimum: for x³ at 0 it is neither (a point of inflection).
- Forgetting the points where f′ **does not exist** (like x = 0 for |x| or for x^(1/3)); they are critical points too.
- Concluding "no maximum or minimum" when the second derivative test fails (f″(c) = 0); you must go back to the first derivative test.
- In closed-interval problems, forgetting to check the **end points**, or including critical points that lie **outside** the given interval.
- Mixing up a **local** maximum value with the **absolute** maximum value; a local maximum value can even be smaller than a local minimum value elsewhere.
- In optimisation problems, not checking that the critical value is in the allowed range (for example x = 3 in Example 36 is rejected because the sheet is only 3 m wide).
- Answering with the value of x when the question asks for the maximum value (or the other way round).

## NCERT exercise solutions

### Exercise 6.1

**1.** Find the rate of change of the area of a circle with respect to its radius r when (a) r = 3 cm (b) r = 4 cm.

*Solution.* A = πr², so dA/dr = 2πr.

(a) At r = 3: dA/dr = **6π cm²/cm**.

(b) At r = 4: dA/dr = **8π cm²/cm**.

**2.** The volume of a cube is increasing at the rate of 8 cm³/s. How fast is the surface area increasing when the length of an edge is 12 cm?

*Solution.* Let the edge be x. V = x³, S = 6x², dV/dt = 8.

dV/dt = 3x² dx/dt ⇒ 8 = 3 × 144 × dx/dt ⇒ dx/dt = 8/432 = 1/54 cm/s.

dS/dt = 12x dx/dt = 12 × 12 × 1/54 = 144/54 = **8/3 cm²/s** (about 2.67 cm²/s).

**3.** The radius of a circle is increasing uniformly at the rate of 3 cm/s. Find the rate at which the area of the circle is increasing when the radius is 10 cm.

*Solution.* A = πr², dA/dt = 2πr dr/dt = 2π × 10 × 3 = **60π cm²/s**.

**4.** An edge of a variable cube is increasing at the rate of 3 cm/s. How fast is the volume of the cube increasing when the edge is 10 cm long?

*Solution.* V = x³, dV/dt = 3x² dx/dt = 3 × 100 × 3 = **900 cm³/s**.

**5.** A stone is dropped into a quiet lake and waves move in circles at a speed of 5 cm/s. At the instant when the radius of the circular wave is 8 cm, how fast is the enclosed area increasing?

*Solution.* A = πr², dr/dt = 5. dA/dt = 2πr dr/dt = 2π × 8 × 5 = **80π cm²/s**.

**6.** The radius of a circle is increasing at the rate of 0.7 cm/s. What is the rate of increase of its circumference?

*Solution.* C = 2πr, so dC/dt = 2π dr/dt = 2π × 0.7 = **1.4π cm/s** (about 4.4 cm/s). It does not depend on the radius.

**7.** The length x of a rectangle is decreasing at the rate of 5 cm/minute and the width y is increasing at the rate of 4 cm/minute. When x = 8 cm and y = 6 cm, find the rates of change of (a) the perimeter and (b) the area of the rectangle.

*Solution.* dx/dt = −5, dy/dt = 4.

(a) P = 2(x + y), dP/dt = 2(−5 + 4) = **−2 cm/min** (the perimeter decreases at 2 cm/min).

(b) A = xy, dA/dt = x dy/dt + y dx/dt = 8 × 4 + 6 × (−5) = 32 − 30 = **2 cm²/min** (the area increases at 2 cm²/min).

**8.** A balloon, which always remains spherical on inflation, is being inflated by pumping in 900 cubic centimetres of gas per second. Find the rate at which the radius of the balloon increases when the radius is 15 cm.

*Solution.* V = (4/3)πr³, dV/dt = 4πr² dr/dt.

900 = 4π × 225 × dr/dt = 900π dr/dt ⇒ dr/dt = **1/π cm/s** (about 0.32 cm/s).

**9.** A balloon, which always remains spherical, has a variable radius. Find the rate at which its volume is increasing with the radius when the radius is 10 cm.

*Solution.* V = (4/3)πr³, dV/dr = 4πr². At r = 10: dV/dr = 4π × 100 = **400π cm³/cm**.

**10.** A ladder 5 m long is leaning against a wall. The bottom of the ladder is pulled along the ground, away from the wall, at the rate of 2 cm/s. How fast is its height on the wall decreasing when the foot of the ladder is 4 m away from the wall?

*Solution.* Let the foot be x m from the wall and the top y m up the wall. Then x² + y² = 25 (Pythagoras), and dx/dt = 2 cm/s.

Differentiating: 2x dx/dt + 2y dy/dt = 0 ⇒ dy/dt = −(x/y) dx/dt.

When x = 4 m, y = √(25 − 16) = 3 m. So dy/dt = −(4/3) × 2 = **−8/3 cm/s**.

The height on the wall is **decreasing at 8/3 cm/s** (about 2.67 cm/s). (Only the ratio x/y matters, so mixing metres for x, y with cm/s for the rate is fine.)

**11.** A particle moves along the curve 6y = x³ + 2. Find the points on the curve at which the y-coordinate is changing 8 times as fast as the x-coordinate.

*Solution.* Differentiate with respect to t: 6 dy/dt = 3x² dx/dt.

We need dy/dt = 8 dx/dt: 6 × 8 dx/dt = 3x² dx/dt ⇒ 3x² = 48 ⇒ x² = 16 ⇒ x = ±4.

x = 4: 6y = 64 + 2 = 66, y = 11. x = −4: 6y = −64 + 2 = −62, y = −31/3.

The points are **(4, 11) and (−4, −31/3)**.

**12.** The radius of an air bubble is increasing at the rate of 1/2 cm/s. At what rate is the volume of the bubble increasing when the radius is 1 cm?

*Solution.* V = (4/3)πr³, dV/dt = 4πr² dr/dt = 4π × 1 × 1/2 = **2π cm³/s**.

**13.** A balloon, which always remains spherical, has a variable diameter (3/2)(2x + 1). Find the rate of change of its volume with respect to x.

*Solution.* Radius r = (3/4)(2x + 1). V = (4/3)πr³ = (4/3)π × (27/64)(2x + 1)³ = (9π/16)(2x + 1)³.

dV/dx = (9π/16) × 3(2x + 1)² × 2 = **(27π/8)(2x + 1)²**.

**14.** Sand is pouring from a pipe at the rate of 12 cm³/s. The falling sand forms a cone on the ground in such a way that the height of the cone is always one-sixth of the radius of the base. How fast is the height of the sand cone increasing when the height is 4 cm?

*Solution.* h = r/6, so r = 6h. V = (1/3)πr²h = (1/3)π(36h²)h = 12πh³.

dV/dt = 36πh² dh/dt ⇒ 12 = 36π × 16 × dh/dt ⇒ dh/dt = 12/(576π) = **1/(48π) cm/s** (about 0.0066 cm/s).

**15.** The total cost C(x) in rupees of producing x units of an item is C(x) = 0.007x³ − 0.003x² + 15x + 4000. Find the marginal cost when 17 units are produced.

*Solution.* MC = C′(x) = 0.021x² − 0.006x + 15. At x = 17: 0.021 × 289 − 0.102 + 15 = 6.069 − 0.102 + 15 = **₹20.967**.

**16.** The total revenue in rupees from the sale of x units of a product is R(x) = 13x² + 26x + 15. Find the marginal revenue when x = 7.

*Solution.* MR = R′(x) = 26x + 26. At x = 7: 182 + 26 = **₹208**.

**17.** (MCQ) The rate of change of the area of a circle with respect to its radius r at r = 6 cm is (A) 10π (B) 12π (C) 8π (D) 11π.

*Solution.* dA/dr = 2πr = 2π × 6 = 12π. **Answer: (B) 12π.**

**18.** (MCQ) The total revenue in rupees from the sale of x units is R(x) = 3x² + 36x + 5. The marginal revenue when x = 15 is (A) 116 (B) 96 (C) 90 (D) 126.

*Solution.* R′(x) = 6x + 36 = 90 + 36 = 126 at x = 15. **Answer: (D) 126.**

### Exercise 6.2

In this exercise "increasing" is shown by proving f′ > 0 on the interval (which gives strictly increasing, and hence increasing); "decreasing" likewise with f′ < 0.

**1.** Show that f(x) = 3x + 17 is increasing on ℝ.

*Solution.* f′(x) = 3 > 0 for all x ∈ ℝ. Hence f is (strictly) **increasing on ℝ**. (Directly: x₁ < x₂ ⇒ 3x₁ + 17 < 3x₂ + 17.)

**2.** Show that f(x) = e^(2x) is increasing on ℝ.

*Solution.* f′(x) = 2e^(2x) > 0 for all real x, since e^(2x) > 0. Hence f is **increasing on ℝ**.

**3.** Show that f(x) = sin x is

(a) increasing in (0, π/2)

(b) decreasing in (π/2, π)

(c) neither increasing nor decreasing in (0, π).

*Solution.* f′(x) = cos x.

(a) For x ∈ (0, π/2), cos x > 0, so f′(x) > 0: f is **increasing in (0, π/2)**.

(b) For x ∈ (π/2, π), cos x < 0, so f′(x) < 0: f is **decreasing in (π/2, π)**.

(c) f′ is positive on (0, π/2) and negative on (π/2, π), so on (0, π) f first rises then falls. For example π/6 < π/2 with sin(π/6) = 1/2 < 1 = sin(π/2), but π/2 < 5π/6 with sin(π/2) = 1 > 1/2 = sin(5π/6). So f is **neither increasing nor decreasing in (0, π)**.

**4.** Find the intervals in which f(x) = 2x² − 3x is (a) increasing (b) decreasing.

*Solution.* f′(x) = 4x − 3, which is 0 at x = 3/4.

On (−∞, 3/4), f′(x) < 0; on (3/4, ∞), f′(x) > 0.

(a) **Increasing in (3/4, ∞)**; (b) **decreasing in (−∞, 3/4)**.

**5.** Find the intervals in which f(x) = 2x³ − 3x² − 36x + 7 is (a) increasing (b) decreasing.

*Solution.* f′(x) = 6x² − 6x − 36 = 6(x² − x − 6) = **6(x − 3)(x + 2)**. f′(x) = 0 at x = −2 and 3.

| Interval | (x + 2) | (x − 3) | f′(x) |
|---|---|---|---|
| (−∞, −2) | − | − | + |
| (−2, 3) | + | − | − |
| (3, ∞) | + | + | + |

(a) **Increasing in (−∞, −2) and (3, ∞)**; (b) **decreasing in (−2, 3)**.

**6.** Find the intervals in which the following functions are strictly increasing or decreasing:

(a) x² + 2x − 5

(b) 10 − 6x − 2x²

(c) −2x³ − 9x² − 12x + 1

(d) 6 − 9x − x²

(e) (x + 1)³(x − 3)³

*Solution.*

(a) f′(x) = 2x + 2 = 2(x + 1); zero at x = −1. f′ < 0 for x < −1 and f′ > 0 for x > −1. **Strictly decreasing in (−∞, −1), strictly increasing in (−1, ∞).**

(b) f′(x) = −6 − 4x = −2(2x + 3); zero at x = −3/2. For x < −3/2, f′ > 0; for x > −3/2, f′ < 0. **Strictly increasing in (−∞, −3/2), strictly decreasing in (−3/2, ∞).**

(c) f′(x) = −6x² − 18x − 12 = −6(x² + 3x + 2) = −6(x + 1)(x + 2); zero at x = −2, −1.

| Interval | (x + 1)(x + 2) | f′(x) = −6(x + 1)(x + 2) |
|---|---|---|
| (−∞, −2) | + | − |
| (−2, −1) | − | + |
| (−1, ∞) | + | − |

**Strictly increasing in (−2, −1); strictly decreasing in (−∞, −2) and (−1, ∞).**

(d) f′(x) = −9 − 2x; zero at x = −9/2. For x < −9/2, f′ > 0; for x > −9/2, f′ < 0. **Strictly increasing in (−∞, −9/2), strictly decreasing in (−9/2, ∞).**

(e) f′(x) = 3(x + 1)²(x − 3)³ + 3(x + 1)³(x − 3)² = 3(x + 1)²(x − 3)²[(x − 3) + (x + 1)] = 3(x + 1)²(x − 3)²(2x − 2) = **6(x − 1)(x + 1)²(x − 3)²**.

The factors (x + 1)² and (x − 3)² are never negative, so the sign of f′ is the sign of (x − 1), except that f′ = 0 at x = −1 and x = 3.

- For x < 1 (x ≠ −1): f′(x) < 0.
- For x > 1 (x ≠ 3): f′(x) > 0.

**Strictly decreasing in (−∞, −1) and (−1, 1); strictly increasing in (1, 3) and (3, ∞).** (Because f is continuous and f′ vanishes only at single points, f is in fact strictly decreasing on the whole of (−∞, 1) and strictly increasing on the whole of (1, ∞).)

**7.** Show that y = log(1 + x) − 2x/(2 + x), x > −1, is an increasing function of x throughout its domain.

*Solution.* dy/dx = 1/(1 + x) − [2(2 + x) − 2x]/(2 + x)² = 1/(1 + x) − 4/(2 + x)²

= [(2 + x)² − 4(1 + x)]/[(1 + x)(2 + x)²] = (4 + 4x + x² − 4 − 4x)/[(1 + x)(2 + x)²] = **x²/[(1 + x)(2 + x)²]**.

For x > −1: x² ≥ 0, 1 + x > 0 and (2 + x)² > 0, so dy/dx ≥ 0, and dy/dx = 0 only at the single point x = 0. Hence y is **increasing throughout its domain** (x > −1). (In fact dy/dx > 0 on (−1, 0) and on (0, ∞), so y is strictly increasing on each, and therefore on the whole domain.)

**8.** Find the values of x for which y = [x(x − 2)]² is an increasing function.

*Solution.* y = x²(x − 2)². dy/dx = 2x(x − 2)² + 2x²(x − 2) = 2x(x − 2)[(x − 2) + x] = 2x(x − 2)(2x − 2) = **4x(x − 1)(x − 2)**.

dy/dx = 0 at x = 0, 1, 2.

| Interval | x | x − 1 | x − 2 | dy/dx |
|---|---|---|---|---|
| (−∞, 0) | − | − | − | − |
| (0, 1) | + | − | − | + |
| (1, 2) | + | + | − | − |
| (2, ∞) | + | + | + | + |

y is **increasing for x ∈ (0, 1) and x ∈ (2, ∞)** (or [0, 1] and [2, ∞) including the end points).

**9.** Prove that y = 4 sin θ/(2 + cos θ) − θ is an increasing function of θ in [0, π/2].

*Solution.* dy/dθ = [4 cos θ(2 + cos θ) − 4 sin θ(−sin θ)]/(2 + cos θ)² − 1

= (8 cos θ + 4cos²θ + 4sin²θ)/(2 + cos θ)² − 1 = (8 cos θ + 4)/(2 + cos θ)² − 1

= [8 cos θ + 4 − (4 + 4 cos θ + cos²θ)]/(2 + cos θ)² = (4 cos θ − cos²θ)/(2 + cos θ)² = **cos θ(4 − cos θ)/(2 + cos θ)²**.

In [0, π/2]: cos θ ≥ 0, 4 − cos θ ≥ 3 > 0 and (2 + cos θ)² > 0. So dy/dθ ≥ 0, with dy/dθ = 0 only at θ = π/2; in fact dy/dθ > 0 on (0, π/2). Since y is continuous on [0, π/2], it is **increasing in [0, π/2]**.

**10.** Prove that the logarithmic function is increasing on (0, ∞).

*Solution.* f(x) = log x, f′(x) = 1/x > 0 for every x ∈ (0, ∞). Hence log x is (strictly) **increasing on (0, ∞)**.

**11.** Prove that f(x) = x² − x + 1 is neither strictly increasing nor strictly decreasing on (−1, 1).

*Solution.* f′(x) = 2x − 1, which is 0 at x = 1/2.

- On (−1, 1/2), f′(x) < 0, so f is strictly decreasing there.
- On (1/2, 1), f′(x) > 0, so f is strictly increasing there.

Since f decreases on one part of (−1, 1) and increases on another, it is **neither strictly increasing nor strictly decreasing on (−1, 1)**. (For example f(0) = 1 > f(1/2) = 3/4 < f(0.9) = 0.91.)

**12.** (MCQ) Which of the following functions are decreasing on (0, π/2)?

(A) cos x (B) cos 2x (C) cos 3x (D) tan x

*Solution.*

(A) (cos x)′ = −sin x < 0 on (0, π/2): **decreasing**.

(B) (cos 2x)′ = −2 sin 2x; for x ∈ (0, π/2), 2x ∈ (0, π), so sin 2x > 0 and the derivative is < 0: **decreasing**.

(C) (cos 3x)′ = −3 sin 3x; for x ∈ (0, π/2), 3x ∈ (0, 3π/2). For 3x ∈ (π, 3π/2), i.e. x ∈ (π/3, π/2), sin 3x < 0 and the derivative is > 0. So cos 3x is **not** decreasing on the whole interval.

(D) (tan x)′ = sec²x > 0: **increasing**, not decreasing.

**Answer: (A) and (B).**

**13.** (MCQ) On which of the following intervals is f(x) = x¹⁰⁰ + sin x − 1 decreasing?

(A) (0, 1) (B) (π/2, π) (C) (0, π/2) (D) None of these

*Solution.* f′(x) = 100x⁹⁹ + cos x.

(A) On (0, 1): 100x⁹⁹ > 0 and cos x > 0 (since 1 < π/2), so f′ > 0: increasing.

(B) On (π/2, π): x > 1.57, so 100x⁹⁹ is enormous (more than 100), while cos x ≥ −1. So f′ > 0: increasing.

(C) On (0, π/2): both terms positive, f′ > 0: increasing.

f is decreasing on none of these. **Answer: (D) None of these.**

**14.** For what values of a is f(x) = x² + ax + 1 increasing on [1, 2]?

*Solution.* f′(x) = 2x + a. For f to be increasing on [1, 2] we need f′(x) > 0 for x ∈ (1, 2), that is a > −2x for all x ∈ (1, 2).

On (1, 2) the values of −2x lie between −4 and −2 and come as close to −2 as we like. So a > −2x for all such x exactly when **a ≥ −2**. (The least value of f′ on [1, 2] is f′(1) = 2 + a.)

- If a > −2, then f′(x) ≥ 2 + a > 0 on [1, 2], so f is increasing.
- If a = −2, f′(x) = 2(x − 1) > 0 on (1, 2), so f is still increasing on [1, 2] (by Theorem 1).

**Answer: a ≥ −2.** (Many answer keys write a > −2, which is the condition for f′ > 0 on the whole closed interval; a = −2 also works because f′ vanishes only at the end point x = 1.)

**15.** Let I be any interval disjoint from [−1, 1]. Prove that f(x) = x + 1/x is increasing on I.

*Solution.* f′(x) = 1 − 1/x² = (x² − 1)/x².

Since I has no point in common with [−1, 1], every x ∈ I satisfies x < −1 or x > 1, so x² > 1. Then x² − 1 > 0 and x² > 0, so f′(x) > 0 on I. (Also an interval cannot jump over [−1, 1], so I lies entirely in (−∞, −1) or entirely in (1, ∞).) Hence f is **increasing on I**.

**16.** Prove that f(x) = log sin x is increasing on (0, π/2) and decreasing on (π/2, π).

*Solution.* f′(x) = (1/sin x) × cos x = **cot x**.

- On (0, π/2), cot x > 0, so f is **increasing**.
- On (π/2, π), cot x < 0, so f is **decreasing**.

(sin x > 0 on (0, π), so log sin x is defined there.)

**17.** Prove that f(x) = log |cos x| is decreasing on (0, π/2) and increasing on (3π/2, 2π).

*Solution.* On both intervals cos x > 0, so |cos x| = cos x and f(x) = log cos x.

f′(x) = (1/cos x)(−sin x) = **−tan x**.

- On (0, π/2), tan x > 0, so f′(x) < 0: f is **decreasing**.
- On (3π/2, 2π), tan x < 0 (sin x < 0, cos x > 0), so f′(x) > 0: f is **increasing**.

**18.** Prove that f(x) = x³ − 3x² + 3x − 100 is increasing in ℝ.

*Solution.* f′(x) = 3x² − 6x + 3 = **3(x − 1)²** ≥ 0 for every real x, and f′(x) = 0 only at the single point x = 1. On (−∞, 1) and on (1, ∞), f′ > 0, and f is continuous at 1, so f is **increasing in ℝ**. (Indeed f(x) = (x − 1)³ − 99, a shifted cube, which is increasing everywhere.)

**19.** (MCQ) The interval in which y = x²e^(−x) is increasing is

(A) (−∞, ∞) (B) (−2, 0) (C) (2, ∞) (D) (0, 2)

*Solution.* dy/dx = 2xe^(−x) − x²e^(−x) = **x(2 − x)e^(−x)**. Since e^(−x) > 0, the sign is that of x(2 − x), which is positive exactly when 0 < x < 2. **Answer: (D) (0, 2).**

### Exercise 6.3

**1.** Find the maximum and minimum values, if any, of:

(i) f(x) = (2x − 1)² + 3

(ii) f(x) = 9x² + 12x + 2

(iii) f(x) = −(x − 1)² + 10

(iv) g(x) = x³ + 1

*Solution.*

(i) (2x − 1)² ≥ 0, so f(x) ≥ 3 for all x, with equality at x = 1/2. **Minimum value 3** (at x = 1/2). f(x) grows without bound, so there is **no maximum value**.

(ii) f(x) = 9x² + 12x + 4 − 2 = (3x + 2)² − 2 ≥ −2, with equality at x = −2/3. **Minimum value −2** (at x = −2/3); **no maximum value**.

(iii) −(x − 1)² ≤ 0, so f(x) ≤ 10, with equality at x = 1. **Maximum value 10** (at x = 1); **no minimum value** (f(x) → −∞ as |x| grows).

(iv) x³ + 1 takes arbitrarily large positive and negative values (x³ → ∞ as x → ∞ and → −∞ as x → −∞). **No maximum and no minimum value.**

**2.** Find the maximum and minimum values, if any, of:

(i) f(x) = |x + 2| − 1

(ii) g(x) = −|x + 1| + 3

(iii) h(x) = sin(2x) + 5

(iv) f(x) = |sin 4x + 3|

(v) h(x) = x + 1, x ∈ (−1, 1)

*Solution.*

(i) |x + 2| ≥ 0, so f(x) ≥ −1, with equality at x = −2. **Minimum value −1**; f is unbounded above, so **no maximum value**.

(ii) −|x + 1| ≤ 0, so g(x) ≤ 3, with equality at x = −1. **Maximum value 3**; **no minimum value**.

(iii) −1 ≤ sin 2x ≤ 1, so 4 ≤ h(x) ≤ 6. sin 2x = 1 at x = π/4 and sin 2x = −1 at x = 3π/4. **Maximum value 6, minimum value 4.**

(iv) −1 ≤ sin 4x ≤ 1, so 2 ≤ sin 4x + 3 ≤ 4. This is always positive, so |sin 4x + 3| = sin 4x + 3, which lies in [2, 4]. **Maximum value 4** (when sin 4x = 1, e.g. x = π/8), **minimum value 2** (when sin 4x = −1, e.g. x = 3π/8).

(v) h is strictly increasing on the open interval (−1, 1). As in Example 16, for any point a in (−1, 1) there are points to its left with smaller values and points to its right with larger values. **No maximum and no minimum value.** (The values approach 0 and 2 but never reach them.)

**3.** Find the local maxima and local minima, if any, of the following functions, and the local maximum and local minimum values:

(i) f(x) = x²

(ii) g(x) = x³ − 3x

(iii) h(x) = sin x + cos x, 0 < x < π/2

(iv) f(x) = sin x − cos x, 0 < x < 2π

(v) f(x) = x³ − 6x² + 9x + 15

(vi) g(x) = x/2 + 2/x, x > 0

(vii) g(x) = 1/(x² + 2)

(viii) f(x) = x√(1 − x), 0 < x < 1

*Solution.*

(i) f′(x) = 2x = 0 ⇒ x = 0. f″(x) = 2 > 0. **Local minimum at x = 0; local minimum value f(0) = 0.** No local maximum.

(ii) g′(x) = 3x² − 3 = 3(x − 1)(x + 1) = 0 ⇒ x = ±1. g″(x) = 6x.
- g″(1) = 6 > 0: **local minimum at x = 1, value g(1) = 1 − 3 = −2**.
- g″(−1) = −6 < 0: **local maximum at x = −1, value g(−1) = −1 + 3 = 2**.

(iii) h′(x) = cos x − sin x = 0 ⇒ tan x = 1 ⇒ x = π/4 (the only solution in (0, π/2)). h″(x) = −sin x − cos x, h″(π/4) = −√2 < 0. **Local maximum at x = π/4, value h(π/4) = 1/√2 + 1/√2 = √2.** No local minimum.

(iv) f′(x) = cos x + sin x = 0 ⇒ tan x = −1 ⇒ x = 3π/4 or 7π/4 in (0, 2π). f″(x) = −sin x + cos x.
- f″(3π/4) = −1/√2 − 1/√2 = −√2 < 0: **local maximum at x = 3π/4, value sin(3π/4) − cos(3π/4) = 1/√2 + 1/√2 = √2**.
- f″(7π/4) = 1/√2 + 1/√2 = √2 > 0: **local minimum at x = 7π/4, value −1/√2 − 1/√2 = −√2**.

(v) f′(x) = 3x² − 12x + 9 = 3(x − 1)(x − 3) = 0 ⇒ x = 1, 3. f″(x) = 6x − 12.
- f″(1) = −6 < 0: **local maximum at x = 1, value 1 − 6 + 9 + 15 = 19**.
- f″(3) = 6 > 0: **local minimum at x = 3, value 27 − 54 + 27 + 15 = 15**.

(vi) g′(x) = 1/2 − 2/x² = 0 ⇒ x² = 4 ⇒ x = 2 (since x > 0). g″(x) = 4/x³, g″(2) = 1/2 > 0. **Local minimum at x = 2, value g(2) = 1 + 1 = 2.** No local maximum.

(vii) g′(x) = −2x/(x² + 2)² = 0 ⇒ x = 0. For x < 0, g′(x) > 0; for x > 0, g′(x) < 0. The sign changes from + to −, so **local maximum at x = 0, value g(0) = 1/2**. No local minimum.

(viii) f′(x) = √(1 − x) + x × (−1)/(2√(1 − x)) = [2(1 − x) − x]/(2√(1 − x)) = (2 − 3x)/(2√(1 − x)).

f′(x) = 0 ⇒ x = 2/3. For 0 < x < 2/3, f′(x) > 0; for 2/3 < x < 1, f′(x) < 0. So f′ changes from + to −: **local maximum at x = 2/3**, with value

f(2/3) = (2/3)√(1/3) = 2/(3√3) = **2√3/9**.

No local minimum. (Second derivative check: f″(2/3) = −3√3/2 < 0.)

**4.** Prove that the following functions do not have maxima or minima:

(i) f(x) = eˣ

(ii) g(x) = log x

(iii) h(x) = x³ + x² + x + 1

*Solution.* A local maximum or minimum of a differentiable function needs f′(c) = 0 (Theorem 2). We show the derivative is never zero; the functions are also strictly increasing, so they have no maximum or minimum values either.

(i) f′(x) = eˣ > 0 for all x. f′ is never 0, so f has **no local maximum or minimum**; f is strictly increasing on ℝ and unbounded, so it has no maximum or minimum value.

(ii) g′(x) = 1/x > 0 for all x > 0 (the domain of log x). g′ is never 0, so **no maxima or minima**.

(iii) h′(x) = 3x² + 2x + 1. Its discriminant is 4 − 12 = −8 < 0 and the leading coefficient is positive, so h′(x) > 0 for all x (indeed 3x² + 2x + 1 = 3(x + 1/3)² + 2/3). h′ is never 0, so h has **no maxima or minima**.

**5.** Find the absolute maximum and absolute minimum values of the following functions in the given intervals:

(i) f(x) = x³, x ∈ [−2, 2]

(ii) f(x) = sin x + cos x, x ∈ [0, π]

(iii) f(x) = 4x − x²/2, x ∈ [−2, 9/2]

(iv) f(x) = (x − 1)² + 3, x ∈ [−3, 1]

*Solution.*

(i) f′(x) = 3x² = 0 ⇒ x = 0. Values: f(−2) = −8, f(0) = 0, f(2) = 8. **Absolute maximum 8 (at x = 2); absolute minimum −8 (at x = −2).**

(ii) f′(x) = cos x − sin x = 0 ⇒ x = π/4 in [0, π]. Values: f(0) = 1, f(π/4) = √2, f(π) = −1. **Absolute maximum √2 (at x = π/4); absolute minimum −1 (at x = π).**

(iii) f′(x) = 4 − x = 0 ⇒ x = 4, which is in [−2, 9/2]. Values: f(−2) = −8 − 2 = −10, f(4) = 16 − 8 = 8, f(9/2) = 18 − 81/8 = 63/8 = 7.875. **Absolute maximum 8 (at x = 4); absolute minimum −10 (at x = −2).**

(iv) f′(x) = 2(x − 1) = 0 ⇒ x = 1 (an end point). Values: f(−3) = 16 + 3 = 19, f(1) = 3. **Absolute maximum 19 (at x = −3); absolute minimum 3 (at x = 1).**

**6.** Find the maximum profit that a company can make if the profit function is p(x) = 41 − 72x − 18x².

*Solution.* p′(x) = −72 − 36x = 0 ⇒ x = −2. p″(x) = −36 < 0, so p has its maximum at x = −2.

Maximum profit = p(−2) = 41 + 144 − 72 = **113** (units of money).

(As printed, the maximum occurs at x = −2, which is not a realistic output level; the book's answer is 113. If x is restricted to x ≥ 0, p is decreasing and the largest profit would be p(0) = 41.)

**7.** Find both the maximum value and the minimum value of 3x⁴ − 8x³ + 12x² − 48x + 25 on the interval [0, 3].

*Solution.* f′(x) = 12x³ − 24x² + 24x − 48 = 12(x³ − 2x² + 2x − 4) = 12[x²(x − 2) + 2(x − 2)] = **12(x − 2)(x² + 2)**.

x² + 2 > 0, so f′(x) = 0 only at x = 2.

| x | 0 | 2 | 3 |
|---|---|---|---|
| f(x) | 25 | 48 − 64 + 48 − 96 + 25 = −39 | 243 − 216 + 108 − 144 + 25 = 16 |

**Maximum value 25 (at x = 0); minimum value −39 (at x = 2).**

**8.** At what points in the interval [0, 2π] does sin 2x attain its maximum value?

*Solution.* f′(x) = 2 cos 2x = 0 ⇒ 2x = π/2, 3π/2, 5π/2, 7π/2 ⇒ x = π/4, 3π/4, 5π/4, 7π/4.

Values: f(0) = 0, f(π/4) = 1, f(3π/4) = −1, f(5π/4) = sin(5π/2) = 1, f(7π/4) = sin(7π/2) = −1, f(2π) = 0.

The maximum value 1 is attained at **x = π/4 and x = 5π/4**.

**9.** What is the maximum value of sin x + cos x?

*Solution.* f is periodic with period 2π, so it is enough to look at [0, 2π]. f′(x) = cos x − sin x = 0 ⇒ x = π/4 or 5π/4. f(π/4) = √2, f(5π/4) = −√2, f(0) = f(2π) = 1. **Maximum value √2** (at x = π/4 + 2nπ).

(Also, sin x + cos x = √2 sin(x + π/4) ≤ √2.)

**10.** Find the maximum value of 2x³ − 24x + 107 in the interval [1, 3]. Find the maximum value of the same function in [−3, −1].

*Solution.* f′(x) = 6x² − 24 = 6(x − 2)(x + 2) = 0 ⇒ x = ±2.

On [1, 3] (critical point 2): f(1) = 2 − 24 + 107 = 85, f(2) = 16 − 48 + 107 = 75, f(3) = 54 − 72 + 107 = 89. **Maximum value 89 (at x = 3).**

On [−3, −1] (critical point −2): f(−3) = −54 + 72 + 107 = 125, f(−2) = −16 + 48 + 107 = 139, f(−1) = −2 + 24 + 107 = 129. **Maximum value 139 (at x = −2).**

**11.** It is given that at x = 1 the function x⁴ − 62x² + ax + 9 attains its maximum value on the interval [0, 2]. Find the value of a.

*Solution.* x = 1 is an interior point of [0, 2] and f is differentiable, so by Theorem 6, f′(1) = 0.

f′(x) = 4x³ − 124x + a, so f′(1) = 4 − 124 + a = 0 ⇒ **a = 120**.

(Check: with a = 120, f′(x) = 4(x − 1)(x − 5)(x + 6), f″(1) = 12 − 124 < 0, and f(0) = 9, f(1) = 68, f(2) = 16 − 248 + 240 + 9 = 17, so the maximum on [0, 2] is indeed at x = 1.)

**12.** Find the maximum and minimum values of x + sin 2x on [0, 2π].

*Solution.* f′(x) = 1 + 2 cos 2x = 0 ⇒ cos 2x = −1/2 ⇒ 2x = 2π/3, 4π/3, 8π/3, 10π/3 ⇒ x = π/3, 2π/3, 4π/3, 5π/3.

| x | 0 | π/3 | 2π/3 | 4π/3 | 5π/3 | 2π |
|---|---|---|---|---|---|---|
| f(x) | 0 | π/3 + √3/2 ≈ 1.91 | 2π/3 − √3/2 ≈ 1.23 | 4π/3 + √3/2 ≈ 5.05 | 5π/3 − √3/2 ≈ 4.37 | 2π ≈ 6.28 |

(sin(2π/3) = √3/2, sin(4π/3) = −√3/2, sin(8π/3) = √3/2, sin(10π/3) = −√3/2.)

**Maximum value 2π (at x = 2π); minimum value 0 (at x = 0).**

**13.** Find two numbers whose sum is 24 and whose product is as large as possible.

*Solution.* Let the numbers be x and 24 − x. P(x) = x(24 − x) = 24x − x².

P′(x) = 24 − 2x = 0 ⇒ x = 12. P″(x) = −2 < 0, so P is maximum.

The numbers are **12 and 12** (largest product 144).

**14.** Find two positive numbers x and y such that x + y = 60 and xy³ is maximum.

*Solution.* y = 60 − x, 0 < x < 60. P(x) = x(60 − x)³.

P′(x) = (60 − x)³ − 3x(60 − x)² = (60 − x)²(60 − x − 3x) = (60 − x)²(60 − 4x).

P′(x) = 0 ⇒ x = 15 (x = 60 is not allowed). For x < 15, P′ > 0; for 15 < x < 60, P′ < 0. So P is maximum at x = 15.

**x = 15, y = 45.**

**15.** Find two positive numbers x and y such that their sum is 35 and the product x²y⁵ is a maximum.

*Solution.* y = 35 − x, 0 < x < 35. P(x) = x²(35 − x)⁵.

P′(x) = 2x(35 − x)⁵ − 5x²(35 − x)⁴ = x(35 − x)⁴[2(35 − x) − 5x] = x(35 − x)⁴(70 − 7x).

P′(x) = 0 in (0, 35) only at x = 10. For 0 < x < 10, P′ > 0; for 10 < x < 35, P′ < 0. So P is maximum at x = 10.

**x = 10, y = 25.**

**16.** Find two positive numbers whose sum is 16 and the sum of whose cubes is minimum.

*Solution.* Let the numbers be x and 16 − x, 0 < x < 16. S(x) = x³ + (16 − x)³.

S′(x) = 3x² − 3(16 − x)² = 3[x² − (16 − x)²] = 3 × 16 × (2x − 16) = 96(x − 8). S′(x) = 0 ⇒ x = 8.

S″(x) = 6x + 6(16 − x) = 96 > 0, so S is minimum at x = 8.

The numbers are **8 and 8** (least sum of cubes 1024).

**17.** A square piece of tin of side 18 cm is to be made into a box without top by cutting a square from each corner and folding up the flaps. What should be the side of the square to be cut off so that the volume of the box is the maximum possible?

![An 18 cm square sheet with squares of side x cut from the corners; folding up the flaps gives an open box with base (18 − 2x) by (18 − 2x) and height x](diagrams/c12-maths/ch06-open-box.svg)

*Solution.* Let the side of each cut square be x cm, 0 < x < 9. The box has base (18 − 2x) × (18 − 2x) and height x.

V(x) = x(18 − 2x)² = 4x³ − 72x² + 324x.

V′(x) = 12x² − 144x + 324 = 12(x² − 12x + 27) = 12(x − 3)(x − 9).

V′(x) = 0 ⇒ x = 3 or 9; x = 9 is not allowed (no base left). V″(x) = 24x − 144; V″(3) = −72 < 0, so V is maximum at x = 3.

The square cut off should have side **3 cm**. (Maximum volume = 3 × 12² = 432 cm³.)

**18.** A rectangular sheet of tin 45 cm by 24 cm is to be made into a box without top by cutting a square from each corner and folding up the flaps. What should be the side of the square to be cut off so that the volume of the box is maximum?

*Solution.* Let the side be x cm, 0 < x < 12. V(x) = x(45 − 2x)(24 − 2x) = 4x³ − 138x² + 1080x.

V′(x) = 12x² − 276x + 1080 = 12(x² − 23x + 90) = 12(x − 5)(x − 18).

V′(x) = 0 ⇒ x = 5 or 18; x = 18 is impossible (24 − 36 < 0). V″(x) = 24x − 276; V″(5) = −156 < 0, so V is maximum at x = 5.

The square cut off should have side **5 cm**. (Maximum volume = 5 × 35 × 14 = 2450 cm³.)

**19.** Show that of all the rectangles inscribed in a given fixed circle, the square has the maximum area.

*Solution.* Let the circle have radius r. A rectangle inscribed in it has its diagonal as a diameter. If the sides are x and y, then x² + y² = (2r)² = 4r², so y = √(4r² − x²), 0 < x < 2r.

Area A = x√(4r² − x²). It is easier to maximise S = A² = x²(4r² − x²) = 4r²x² − x⁴.

dS/dx = 8r²x − 4x³ = 4x(2r² − x²) = 0 ⇒ x² = 2r² ⇒ x = √2 r.

d²S/dx² = 8r² − 12x²; at x² = 2r² it is 8r² − 24r² = −16r² < 0, so S (and hence A) is maximum.

Then y = √(4r² − 2r²) = √2 r = x. The rectangle of maximum area has **equal sides, so it is a square** (of side √2 r and area 2r²). ∎

**20.** Show that the right circular cylinder of given surface and maximum volume is such that its height is equal to the diameter of the base.

*Solution.* Let the radius be r, height h and the (fixed) total surface area S = 2πr² + 2πrh. Then h = (S − 2πr²)/(2πr).

V = πr²h = πr² (S − 2πr²)/(2πr) = (Sr − 2πr³)/2.

dV/dr = (S − 6πr²)/2 = 0 ⇒ S = 6πr².

d²V/dr² = −6πr < 0, so V is maximum.

With S = 6πr²: h = (6πr² − 2πr²)/(2πr) = 4πr²/(2πr) = 2r. So **height = 2r = diameter of the base**. ∎

**21.** Of all the closed cylindrical cans (right circular) of a given volume of 100 cm³, find the dimensions of the can which has the minimum surface area.

*Solution.* πr²h = 100, so h = 100/(πr²). Surface area S = 2πr² + 2πrh = 2πr² + 200/r.

dS/dr = 4πr − 200/r² = 0 ⇒ r³ = 50/π ⇒ **r = (50/π)^(1/3)**.

d²S/dr² = 4π + 400/r³ > 0, so S is minimum.

h = 100/(πr²) = 100r/(πr³) = 100r/(π × 50/π) = 2r = **2(50/π)^(1/3)**.

The can has **radius (50/π)^(1/3) cm and height 2(50/π)^(1/3) cm** (about 2.52 cm and 5.03 cm); its height equals its diameter.

**22.** A wire of length 28 m is to be cut into two pieces. One piece is made into a square and the other into a circle. What should be the lengths of the two pieces so that the combined area of the square and the circle is minimum?

*Solution.* Let the piece for the square be x m; the other piece, (28 − x) m, makes the circle. Square side = x/4; circle radius r = (28 − x)/(2π).

Combined area A(x) = x²/16 + π(28 − x)²/(4π²) = x²/16 + (28 − x)²/(4π).

A′(x) = x/8 − (28 − x)/(2π) = 0 ⇒ πx = 4(28 − x) ⇒ x(π + 4) = 112 ⇒ **x = 112/(π + 4)**.

A″(x) = 1/8 + 1/(2π) > 0, so A is minimum.

The piece for the **square is 112/(π + 4) m** and the piece for the **circle is 28 − 112/(π + 4) = 28π/(π + 4) m** (about 15.68 m and 12.32 m).

**23.** Prove that the volume of the largest cone that can be inscribed in a sphere of radius R is 8/27 of the volume of the sphere.

*Solution.* Let the cone have height h and base radius r, with its vertex on the sphere. The centre O of the sphere lies on the axis of the cone. The distance from O to the base of the cone is (h − R), so by Pythagoras r² = R² − (h − R)² = 2Rh − h², 0 < h < 2R.

V = (1/3)πr²h = (π/3)(2Rh² − h³).

dV/dh = (π/3)(4Rh − 3h²) = (π/3)h(4R − 3h) = 0 ⇒ h = 4R/3.

d²V/dh² = (π/3)(4R − 6h); at h = 4R/3 it is (π/3)(4R − 8R) = −4πR/3 < 0, so V is maximum.

Then r² = 2R(4R/3) − 16R²/9 = 8R²/9, and

V_max = (1/3)π(8R²/9)(4R/3) = 32πR³/81 = (8/27) × (4/3)πR³.

So the largest cone has **8/27 of the volume of the sphere**. ∎

**24.** Show that the right circular cone of least curved surface and given volume has an altitude equal to √2 times the radius of the base.

*Solution.* Let the radius be r, height h, slant height l, and the fixed volume V = (1/3)πr²h, so h = 3V/(πr²).

Curved surface C = πrl = πr√(r² + h²). Minimise S = C² = π²r²(r² + h²) = π²r⁴ + π²r² × 9V²/(π²r⁴) = π²r⁴ + 9V²/r².

dS/dr = 4π²r³ − 18V²/r³ = 0 ⇒ 4π²r⁶ = 18V² ⇒ π²r⁶ = (9/2)V².

Substitute V = (1/3)πr²h, so V² = π²r⁴h²/9: π²r⁶ = (9/2)(π²r⁴h²/9) = π²r⁴h²/2 ⇒ r² = h²/2 ⇒ **h = √2 r**.

d²S/dr² = 12π²r² + 54V²/r⁴ > 0, so S (and hence C) is minimum.

The cone of least curved surface has **altitude √2 times the radius of its base**. ∎

**25.** Show that the semi-vertical angle of the cone of maximum volume and of given slant height is tan⁻¹√2.

*Solution.* Let the slant height be l (fixed), height h and radius r, so r² = l² − h², 0 < h < l.

V = (1/3)πr²h = (π/3)(l²h − h³).

dV/dh = (π/3)(l² − 3h²) = 0 ⇒ h = l/√3.

d²V/dh² = −2πh < 0, so V is maximum.

Then r² = l² − l²/3 = 2l²/3, r = √2 l/√3. If θ is the semi-vertical angle, tan θ = r/h = (√2 l/√3)/(l/√3) = √2.

So **θ = tan⁻¹√2**. ∎

**26.** Show that the semi-vertical angle of the right circular cone of given surface area and maximum volume is sin⁻¹(1/3).

*Solution.* Let the radius be r, slant height l, height h and the fixed total surface area S = πrl + πr². Then l = (S − πr²)/(πr).

V = (1/3)πr²h, and V² = (π²/9)r⁴h² = (π²/9)r⁴(l² − r²).

Now l² − r² = (S − πr²)²/(π²r²) − r² = [(S − πr²)² − π²r⁴]/(π²r²) = (S² − 2πSr²)/(π²r²).

So V² = (1/9)r²(S² − 2πSr²) = (1/9)(S²r² − 2πSr⁴). Call this P(r).

P′(r) = (1/9)(2S²r − 8πSr³) = (2Sr/9)(S − 4πr²) = 0 ⇒ S = 4πr².

P″(r) = (1/9)(2S² − 24πSr²); at S = 4πr² it is (1/9)(2S² − 6S²) < 0, so V² (and V) is maximum.

With S = 4πr²: πrl = S − πr² = 3πr², so l = 3r. If θ is the semi-vertical angle, sin θ = r/l = 1/3.

So **θ = sin⁻¹(1/3)**. ∎

**27.** (MCQ) The point on the curve x² = 2y which is nearest to the point (0, 5) is

(A) (2√2, 4) (B) (2√2, 0) (C) (0, 0) (D) (2, 2)

*Solution.* For a point (x, y) on the curve, D² = x² + (y − 5)² = 2y + (y − 5)², y ≥ 0.

d(D²)/dy = 2 + 2(y − 5) = 0 ⇒ y = 4; second derivative 2 > 0, so minimum. Then x² = 8, x = ±2√2. D² = 8 + 1 = 9, D = 3.

The nearest points are (±2√2, 4). **Answer: (A) (2√2, 4).** (Check: (0, 0) is at distance 5 and (2, 2) at distance √13 ≈ 3.6, both farther.)

**28.** (MCQ) For all real values of x, the minimum value of (1 − x + x²)/(1 + x + x²) is

(A) 0 (B) 1 (C) 3 (D) 1/3

*Solution.* Let f(x) = (1 − x + x²)/(1 + x + x²). (The denominator is always positive.)

f′(x) = [(2x − 1)(1 + x + x²) − (1 − x + x²)(2x + 1)]/(1 + x + x²)² = (2x² − 2)/(1 + x + x²)² = 2(x − 1)(x + 1)/(1 + x + x²)².

f′(x) = 0 ⇒ x = ±1. f′ changes from − to + at x = 1 (local minimum) and from + to − at x = −1 (local maximum).

f(1) = (1 − 1 + 1)/(1 + 1 + 1) = 1/3; f(−1) = 3; and f(x) → 1 as x → ±∞. So the minimum value is 1/3.

**Answer: (D) 1/3.**

**29.** (MCQ) The maximum value of [x(x − 1) + 1]^(1/3), 0 ≤ x ≤ 1, is

(A) (1/3)^(1/3) (B) 1/2 (C) 1 (D) 0

*Solution.* The cube root is increasing, so it is enough to maximise g(x) = x² − x + 1 on [0, 1].

g′(x) = 2x − 1 = 0 ⇒ x = 1/2. g(0) = 1, g(1/2) = 3/4, g(1) = 1. Maximum of g is 1, so the maximum of the given function is 1^(1/3) = 1.

**Answer: (C) 1.**

### Miscellaneous Exercise on Chapter 6

**1.** Show that f(x) = (log x)/x has a maximum at x = e.

*Solution.* Domain x > 0. f′(x) = [x × (1/x) − log x × 1]/x² = **(1 − log x)/x²**.

f′(x) = 0 ⇒ log x = 1 ⇒ x = e.

f″(x) = [(−1/x) × x² − (1 − log x) × 2x]/x⁴ = (−x − 2x + 2x log x)/x⁴ = (2 log x − 3)/x³.

f″(e) = (2 − 3)/e³ = −1/e³ < 0. So f has a **maximum at x = e**, and the maximum value is f(e) = 1/e. ∎

(Also: for 0 < x < e, log x < 1 and f′ > 0; for x > e, f′ < 0.)

**2.** The two equal sides of an isosceles triangle with fixed base b are decreasing at the rate of 3 cm per second. How fast is the area decreasing when the two equal sides are equal to the base?

*Solution.* Let each equal side be x cm; dx/dt = −3 cm/s. The altitude to the base bisects it, so height = √(x² − b²/4) and

A = (1/2) × b × √(x² − b²/4) = (b/4)√(4x² − b²).

dA/dt = (b/4) × [8x/(2√(4x² − b²))] × dx/dt = [bx/√(4x² − b²)] × dx/dt.

When x = b: dA/dt = [b²/√(3b²)] × (−3) = (b/√3)(−3) = −√3 b.

The area is **decreasing at the rate of √3 b cm²/s**.

**3.** Find the intervals in which f(x) = (4 sin x − 2x − x cos x)/(2 + cos x) is (i) increasing (ii) decreasing.

*Solution.* First simplify: 2x + x cos x = x(2 + cos x), so

f(x) = 4 sin x/(2 + cos x) − x.

This is exactly the function of Exercise 6.2, Question 9, so

f′(x) = **cos x(4 − cos x)/(2 + cos x)²**.

Since 4 − cos x ≥ 3 > 0 and (2 + cos x)² > 0, the sign of f′(x) is the sign of cos x. f has period 2π in its derivative, so we look at one period [0, 2π]:

- cos x > 0 for x ∈ [0, π/2) and (3π/2, 2π];
- cos x < 0 for x ∈ (π/2, 3π/2).

(i) f is **increasing in (0, π/2) and (3π/2, 2π)**; (ii) f is **decreasing in (π/2, 3π/2)**. (The same pattern repeats in every interval of length 2π.)

**4.** Find the intervals in which f(x) = x³ + 1/x³, x ≠ 0, is (i) increasing (ii) decreasing.

*Solution.* f′(x) = 3x² − 3/x⁴ = 3(x⁶ − 1)/x⁴.

x⁴ > 0 for x ≠ 0, so the sign of f′ is the sign of x⁶ − 1, which is positive when |x| > 1 and negative when |x| < 1 (x ≠ 0). f′(x) = 0 at x = ±1.

(i) f is **increasing in (−∞, −1) and (1, ∞)**; (ii) f is **decreasing in (−1, 0) and (0, 1)**.

**5.** Find the maximum area of an isosceles triangle inscribed in the ellipse x²/a² + y²/b² = 1 with its vertex at one end of the major axis.

*Solution.* Take a > b, so the major axis is along the x-axis, and put the vertex at A(a, 0). By symmetry the other two vertices are B(a cos θ, b sin θ) and C(a cos θ, −b sin θ), with 0 < θ < π.

Base BC = 2b sin θ; height = distance of A from BC = a − a cos θ.

Area A(θ) = (1/2)(2b sin θ)(a − a cos θ) = **ab sin θ(1 − cos θ)** = ab(sin θ − (1/2) sin 2θ).

A′(θ) = ab(cos θ − cos 2θ) = ab(cos θ − 2cos²θ + 1) = −ab(2cos θ + 1)(cos θ − 1).

In (0, π), cos θ ≠ 1, so A′(θ) = 0 ⇒ cos θ = −1/2 ⇒ θ = 2π/3.

A″(θ) = ab(−sin θ + 2 sin 2θ); at θ = 2π/3: ab(−√3/2 − √3) = −(3√3/2)ab < 0, so A is maximum.

Maximum area = ab × (√3/2) × (1 + 1/2) = **3√3ab/4** square units.

**6.** A tank with rectangular base and rectangular sides, open at the top, is to be constructed so that its depth is 2 m and its volume is 8 m³. If building the tank costs ₹70 per square metre for the base and ₹45 per square metre for the sides, what is the cost of the least expensive tank?

*Solution.* Let the base be x m by y m. Volume 2xy = 8 ⇒ xy = 4 ⇒ y = 4/x.

Area of base = xy = 4 m²; area of the four sides = 2(2x) + 2(2y) = 4(x + y) m².

Cost C(x) = 70 × 4 + 45 × 4(x + y) = 280 + 180(x + 4/x).

C′(x) = 180(1 − 4/x²) = 0 ⇒ x = 2 (x > 0). C″(x) = 1440/x³ > 0, so C is minimum at x = 2, and then y = 2.

Least cost = 280 + 180(2 + 2) = 280 + 720 = **₹1000**.

**7.** The sum of the perimeter of a circle and a square is k, where k is a constant. Prove that the sum of their areas is least when the side of the square is double the radius of the circle.

*Solution.* Let the radius be r and the side of the square s. Then 2πr + 4s = k, so s = (k − 2πr)/4.

Sum of areas A = πr² + s² = πr² + (k − 2πr)²/16.

dA/dr = 2πr + 2(k − 2πr)(−2π)/16 = 2πr − π(k − 2πr)/4 = 2πr − πs.

dA/dr = 0 ⇒ 2πr = πs ⇒ **s = 2r**.

d²A/dr² = 2π + π²/2 > 0, so A is least there.

Hence the sum of the areas is least when **the side of the square is double the radius** of the circle. ∎

**8.** A window is in the form of a rectangle surmounted by a semicircular opening. The total perimeter of the window is 10 m. Find the dimensions of the window so as to admit maximum light through the whole opening.

![A window made of a rectangle x by y with a semicircle of diameter x on top; perimeter x + 2y + πx/2 = 10 and area xy + πx²/8](diagrams/c12-maths/ch06-window.svg)

*Solution.* Let the width of the rectangle be x m (the diameter of the semicircle) and its height y m. The perimeter of the window is the bottom and two sides of the rectangle plus the semicircular arc:

x + 2y + πx/2 = 10 ⇒ y = 5 − x/2 − πx/4.

The light admitted is greatest when the area is greatest:

A = xy + (1/2)π(x/2)² = x(5 − x/2 − πx/4) + πx²/8 = 5x − x²/2 − πx²/8.

dA/dx = 5 − x − πx/4 = 0 ⇒ x(1 + π/4) = 5 ⇒ **x = 20/(π + 4)**.

d²A/dx² = −1 − π/4 < 0, so A is maximum.

y = 5 − x(2 + π)/4 = 5 − 5(π + 2)/(π + 4) = **10/(π + 4)**.

The rectangle should be **20/(π + 4) m wide and 10/(π + 4) m high** (about 2.80 m by 1.40 m), with a semicircle of radius 10/(π + 4) m on top.

**9.** A point on the hypotenuse of a right triangle is at distances a and b from the sides of the triangle. Show that the minimum length of the hypotenuse is (a^(2/3) + b^(2/3))^(3/2).

*Solution.* Let the right angle be at B, and let P be the point on the hypotenuse at distance a from one leg and b from the other. Let θ (0 < θ < π/2) be the angle the hypotenuse makes with the leg from which P is at distance b. Then the hypotenuse is split at P into two parts:

- the part from P to the leg from which P is at distance a has length a sec θ (it is the hypotenuse of a small right triangle with side a adjacent to angle θ);
- the part from P to the other leg has length b cosec θ (side b opposite to angle θ).

So the hypotenuse has length L(θ) = a sec θ + b cosec θ.

L′(θ) = a sec θ tan θ − b cosec θ cot θ = a sin θ/cos²θ − b cos θ/sin²θ.

L′(θ) = 0 ⇒ a sin³θ = b cos³θ ⇒ tan³θ = b/a ⇒ tan θ = (b/a)^(1/3).

L″(θ) = a(sec θ tan²θ + sec³θ) + b(cosec θ cot²θ + cosec³θ) > 0 for 0 < θ < π/2, so L is minimum there.

With tan θ = b^(1/3)/a^(1/3):

sec θ = √(1 + tan²θ) = √(a^(2/3) + b^(2/3))/a^(1/3), and cosec θ = √(1 + cot²θ) = √(a^(2/3) + b^(2/3))/b^(1/3).

L_min = a × √(a^(2/3) + b^(2/3))/a^(1/3) + b × √(a^(2/3) + b^(2/3))/b^(1/3) = (a^(2/3) + b^(2/3))√(a^(2/3) + b^(2/3)) = **(a^(2/3) + b^(2/3))^(3/2)**. ∎

**10.** Find the points at which f(x) = (x − 2)⁴(x + 1)³ has (i) local maxima (ii) local minima (iii) a point of inflexion.

*Solution.* f′(x) = 4(x − 2)³(x + 1)³ + 3(x − 2)⁴(x + 1)² = (x − 2)³(x + 1)²[4(x + 1) + 3(x − 2)] = **(x − 2)³(x + 1)²(7x − 2)**.

f′(x) = 0 at x = −1, 2/7, 2. Since (x + 1)² ≥ 0, the sign of f′ is the sign of (x − 2)³(7x − 2):

| Interval | (x − 2)³ | 7x − 2 | f′(x) |
|---|---|---|---|
| x < −1 | − | − | + |
| −1 < x < 2/7 | − | − | + |
| 2/7 < x < 2 | − | + | − |
| x > 2 | + | + | + |

- At x = 2/7, f′ changes from + to −: **local maximum at x = 2/7**.
- At x = 2, f′ changes from − to +: **local minimum at x = 2**.
- At x = −1, f′ does not change sign (+ on both sides): **x = −1 is a point of inflexion**.

(Values: f(2) = 0 is the local minimum value; the local maximum value is f(2/7) = (−12/7)⁴(9/7)³ = 20736 × 729/7⁷ ≈ 18.36.)

**11.** Find the absolute maximum and minimum values of f(x) = cos²x + sin x, x ∈ [0, π].

*Solution.* f′(x) = 2 cos x(−sin x) + cos x = cos x(1 − 2 sin x).

f′(x) = 0 ⇒ cos x = 0 or sin x = 1/2 ⇒ x = π/2, π/6, 5π/6 in [0, π].

| x | 0 | π/6 | π/2 | 5π/6 | π |
|---|---|---|---|---|---|
| f(x) | 1 + 0 = 1 | 3/4 + 1/2 = 5/4 | 0 + 1 = 1 | 3/4 + 1/2 = 5/4 | 1 + 0 = 1 |

**Absolute maximum value 5/4 (at x = π/6 and 5π/6); absolute minimum value 1 (at x = 0, π/2 and π).**

**12.** Show that the altitude of the right circular cone of maximum volume that can be inscribed in a sphere of radius r is 4r/3.

*Solution.* Let the cone have altitude h and base radius R₁. The vertex is on the sphere and the centre O lies on the axis at distance (h − r) from the base, so by Pythagoras R₁² = r² − (h − r)² = 2rh − h², 0 < h < 2r.

V = (1/3)πR₁²h = (π/3)(2rh² − h³).

dV/dh = (π/3)(4rh − 3h²) = (π/3)h(4r − 3h) = 0 ⇒ h = 4r/3.

d²V/dh² = (π/3)(4r − 6h); at h = 4r/3 this is (π/3)(−4r) < 0, so V is maximum.

The altitude of the cone of maximum volume is **4r/3**. ∎ (Its volume is 32πr³/81, as in Exercise 6.3, Question 23.)

**13.** Let f be a function defined on [a, b] such that f′(x) > 0 for all x ∈ (a, b). Prove that f is an increasing function on (a, b).

*Solution.* Let x₁, x₂ be any two points of (a, b) with x₁ < x₂. Since f is differentiable at every point of (a, b), it is continuous on [x₁, x₂] and differentiable on (x₁, x₂). By the Mean Value Theorem there is a c ∈ (x₁, x₂) with

f(x₂) − f(x₁) = f′(c)(x₂ − x₁).

Here f′(c) > 0 (because c ∈ (a, b)) and x₂ − x₁ > 0, so f(x₂) − f(x₁) > 0, that is f(x₁) < f(x₂).

Thus x₁ < x₂ ⇒ f(x₁) < f(x₂) for all x₁, x₂ in (a, b), so **f is (strictly) increasing on (a, b)**. ∎

**14.** Show that the height of the cylinder of maximum volume that can be inscribed in a sphere of radius R is 2R/√3. Also find the maximum volume.

*Solution.* Let the cylinder have height h and radius ρ. Its axis passes through the centre of the sphere, and a rim point is on the sphere, so ρ² + (h/2)² = R², that is ρ² = R² − h²/4, 0 < h < 2R.

V = πρ²h = π(R²h − h³/4).

dV/dh = π(R² − 3h²/4) = 0 ⇒ h² = 4R²/3 ⇒ **h = 2R/√3**.

d²V/dh² = −3πh/2 < 0, so V is maximum.

Maximum volume = π(2R/√3)(R² − R²/3) = π(2R/√3)(2R²/3) = **4πR³/(3√3)** (= 4√3πR³/9) cubic units.

**15.** Show that the height of the cylinder of greatest volume which can be inscribed in a right circular cone of height h and semi-vertical angle α is one-third that of the cone, and the greatest volume of the cylinder is (4/27)πh³tan²α.

*Solution.* Let the cylinder have height H and radius x. The part of the cone above the cylinder is a smaller cone of height (h − H) with the same semi-vertical angle α, and its base radius is x. So

x = (h − H) tan α, 0 < H < h.

V = πx²H = π tan²α (h − H)² H.

dV/dH = π tan²α [(h − H)² − 2H(h − H)] = π tan²α (h − H)(h − 3H).

dV/dH = 0 ⇒ H = h/3 (H = h gives no cylinder).

d²V/dH² = π tan²α [−(h − 3H) − 3(h − H)] = π tan²α (6H − 4h); at H = h/3 this is π tan²α(2h − 4h) = −2πh tan²α < 0, so V is greatest.

So the cylinder's height is **h/3, one-third of the cone's height**, and

V_max = π tan²α (2h/3)² (h/3) = **(4/27)πh³ tan²α**. ∎

**16.** (MCQ) A cylindrical tank of radius 10 m is being filled with wheat at the rate of 314 cubic metres per hour. Then the depth of the wheat is increasing at the rate of

(A) 1 m/h (B) 0.1 m/h (C) 1.1 m/h (D) 0.5 m/h

*Solution.* With depth h, V = π(10)²h = 100πh, so dV/dt = 100π dh/dt.

314 = 100 × 3.14 × dh/dt ⇒ dh/dt = 1 m/h. **Answer: (A) 1 m/h.**

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** Find the intervals in which f(x) = x⁴ − 2x² is increasing and those in which it is decreasing.

::: solve
Step: Differentiate: f′(x) = 4x³ − 4x = 4x(x − 1)(x + 1).
Step: f′(x) = 0 at x = −1, 0, 1. These split the real line into (−∞, −1), (−1, 0), (0, 1) and (1, ∞).
Step: Signs of f′: negative on (−∞, −1), positive on (−1, 0), negative on (0, 1), positive on (1, ∞). Test points: f′(−2) = −24, f′(−1/2) = 3/2.
Step: Positive f′ means increasing; negative f′ means decreasing.
Answer: Here f′(x) = 4x³ − 4x = 4x(x − 1)(x + 1), which is zero at x = −1, 0 and 1. These points divide the real line into four intervals. Checking signs of the three factors, f′(x) is negative on (−∞, −1), positive on (−1, 0), negative on (0, 1) and positive on (1, ∞). Hence f is strictly increasing in (−1, 0) and (1, ∞), and strictly decreasing in (−∞, −1) and (0, 1). (So f has local minima at x = ±1, value −1, and a local maximum at x = 0, value 0.)
:::

**Q2.** A ladder 13 m long leans against a vertical wall. Its foot is pulled away from the wall along the ground at 1.5 m/s. How fast is the top sliding down the wall when the foot is 12 m from the wall?

::: solve
Step: Let the foot be x m from the wall and the top y m high. By Pythagoras, x² + y² = 169, and dx/dt = 1.5 m/s.
Step: Differentiate with respect to t: 2x dx/dt + 2y dy/dt = 0, so dy/dt = −(x/y) dx/dt.
Step: When x = 12, y = √(169 − 144) = 5.
Step: dy/dt = −(12/5)(1.5) = −3.6 m/s. The negative sign means y is decreasing.
Answer: Let x be the distance of the foot from the wall and y the height of the top, both in metres. The ladder, wall and ground form a right triangle, so x² + y² = 13² = 169. Differentiating with respect to time gives 2x dx/dt + 2y dy/dt = 0, so dy/dt = −(x/y) dx/dt. At the instant x = 12 m we have y = √(169 − 144) = 5 m, and dx/dt = 1.5 m/s. Therefore dy/dt = −(12/5) × 1.5 = −3.6 m/s. The top of the ladder is sliding down the wall at 3.6 m/s.
:::

### Long answer question (5 marks)

**Q3.** Show that a right circular cylinder which is open at the top and has a given total surface area S has the greatest volume when its height equals the radius of its base. Also find this greatest volume in terms of S.

::: solve
Step: Let the radius be r and height h. Open top: S = πr² + 2πrh, so h = (S − πr²)/(2πr).
Step: Volume V = πr²h = r(S − πr²)/2 = (Sr − πr³)/2, with 0 < r < √(S/π).
Step: dV/dr = (S − 3πr²)/2 = 0 gives S = 3πr², that is r = √(S/(3π)).
Step: d²V/dr² = −3πr < 0, so V is greatest there.
Step: Then h = (3πr² − πr²)/(2πr) = r. Greatest volume V = πr³ = π(S/(3π))^(3/2).
Answer: Let the cylinder have base radius r and height h. Since it has a base but no top, its total surface area is S = πr² + 2πrh, which is fixed. Solving for h gives h = (S − πr²)/(2πr). The volume is then V = πr²h = r(S − πr²)/2 = (Sr − πr³)/2, a function of r alone, defined for 0 < r < √(S/π).
Answer: Differentiating, dV/dr = (S − 3πr²)/2. Setting this equal to zero gives S = 3πr², so r = √(S/(3π)). The second derivative is d²V/dr² = −3πr, which is negative for every positive r. By the second derivative test, V has a local maximum at this value of r, and since it is the only critical point in the allowed range, this is the greatest volume.
Answer: At this radius, S = 3πr², so h = (3πr² − πr²)/(2πr) = 2πr²/(2πr) = r. Thus the open cylinder of greatest volume has its height equal to the radius of its base. The greatest volume is V = πr²h = πr³ = π(S/(3π))^(3/2), which can also be written as S√S/(3√(3π)). For example, if S = 3π m², then r = h = 1 m and V = π m³.
:::

## Practice questions

1. (1 mark) Find the rate of change of the volume of a sphere with respect to its radius when the radius is 3 cm.
2. (1 mark) Is f(x) = e^(−x) increasing or decreasing on ℝ? Justify.
3. (2 marks) Find the intervals in which f(x) = x³ − 12x is strictly increasing or strictly decreasing.
4. (2 marks) Find the local maximum and local minimum values of f(x) = 2x³ − 3x² − 12x + 4.
5. (3 marks) The side of an equilateral triangle is increasing at 2 cm/s. Find the rate at which its area is increasing when the side is 10 cm.
6. (3 marks) Find the absolute maximum and absolute minimum values of f(x) = x³ − 6x² + 9x on [0, 4].
7. (3 marks) Show that f(x) = tan x − x is strictly increasing on (0, π/2).
8. (5 marks) A rectangle is inscribed in a semicircle of radius r with one side along the diameter. Find the dimensions of the rectangle of greatest area and its area.
9. (5 marks) An open box with a square base is to hold 32 m³. Find the dimensions that use the least material.
10. (Case-based, 4 marks) A farmer has 400 m of fencing to enclose a rectangular field beside a straight river. No fence is needed along the river. Let x m be the length of each of the two sides perpendicular to the river.
(a) Express the area A of the field as a function of x. (1)
(b) Find the value of x for which dA/dx = 0. (1)
(c) Show that this x gives the maximum area and find the maximum area. (2)

### Answers

1. V = (4/3)πr³, dV/dr = 4πr² = 4π × 9 = **36π cm³/cm**.
2. f′(x) = −e^(−x) < 0 for every x, so f is **strictly decreasing on ℝ**.
3. f′(x) = 3x² − 12 = 3(x − 2)(x + 2). f′ > 0 for x < −2 and x > 2; f′ < 0 for −2 < x < 2. **Strictly increasing in (−∞, −2) and (2, ∞); strictly decreasing in (−2, 2).**
4. f′(x) = 6x² − 6x − 12 = 6(x − 2)(x + 1); f″(x) = 12x − 6. f″(−1) = −18 < 0: **local maximum value f(−1) = −2 − 3 + 12 + 4 = 11**. f″(2) = 18 > 0: **local minimum value f(2) = 16 − 12 − 24 + 4 = −16**.
5. A = (√3/4)a², dA/dt = (√3/2)a da/dt = (√3/2)(10)(2) = **10√3 cm²/s**.
6. f′(x) = 3x² − 12x + 9 = 3(x − 1)(x − 3), critical points 1 and 3. f(0) = 0, f(1) = 4, f(3) = 0, f(4) = 64 − 96 + 36 = 4. **Absolute maximum 4 (at x = 1 and x = 4); absolute minimum 0 (at x = 0 and x = 3).**
7. f′(x) = sec²x − 1 = tan²x. For 0 < x < π/2, tan x > 0, so f′(x) > 0 and f is **strictly increasing** on (0, π/2).
8. Let the rectangle have half-width x and height y = √(r² − x²). A = 2x√(r² − x²); A² = 4(r²x² − x⁴), whose derivative 4(2r²x − 4x³) = 0 gives x = r/√2 (second derivative of A² is 4(2r² − 12x²) = −16r² < 0 there). **Dimensions r√2 by r/√2; greatest area r².**
9. Let the base be x by x and height h: x²h = 32, h = 32/x². Material S = x² + 4xh = x² + 128/x. S′ = 2x − 128/x² = 0 ⇒ x³ = 64 ⇒ x = 4; S″ = 2 + 256/x³ > 0. **Base 4 m × 4 m, height 2 m** (least area 48 m²).
10. (a) The side parallel to the river is 400 − 2x, so **A(x) = x(400 − 2x) = 400x − 2x²**, 0 < x < 200. (b) dA/dx = 400 − 4x = 0 ⇒ **x = 100 m**. (c) d²A/dx² = −4 < 0, so A is maximum at x = 100. The field is 100 m by 200 m and the **maximum area is 20 000 m²**.
