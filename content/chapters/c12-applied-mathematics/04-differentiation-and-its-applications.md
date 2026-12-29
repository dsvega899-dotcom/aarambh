---
title: Differentiation and its Applications
chapter: 4
summary: Second order derivatives (explicit, parametric, implicit), rate of change, marginal cost and marginal revenue, increasing and decreasing functions, and maxima and minima of cost, revenue and profit. CBSE Applied Mathematics Class 12, Unit III, every syllabus topic, with worked examples and exercises solved.
---
## Chapter coverage

Every topic of the CBSE 2026-27 syllabus for this unit (Applied Mathematics, code 241), in syllabus order:

- ✅ 4.1 Recap of differentiation · derivative as a rate, standard derivatives (xⁿ, eˣ, aˣ, log x), sum, product, quotient and chain rules, implicit, parametric and logarithmic differentiation (Class XI background for 3.1)
- ✅ 4.2 Higher order derivatives · dependent and independent variables, second derivative of explicit functions, of parametric functions, of implicit functions, logarithmic differentiation, proving relations such as y″ − 5y′ + 6y = 0 (CBSE syllabus 3.1)
- ✅ 4.3 Application of derivatives: rate of change · dy/dx as a rate, rates with respect to time, related rates for circle, square, rectangle, cube, sphere and cylinder, rate of change of cost (CBSE syllabus 3.2)
- ✅ 4.4 Marginal cost and marginal revenue · total, fixed, variable and average cost, marginal cost, revenue R = p·x, average revenue, marginal revenue, profit and marginal profit, interpretation as the approximate cost/revenue of the next unit, MC–AC relation (CBSE syllabus 3.3)
- ✅ 4.5 Increasing and decreasing functions · definitions, strictly increasing/decreasing, sign of f′(x) test, intervals of increase and decrease, when profit, revenue or average cost rises or falls (CBSE syllabus 3.4)
- ✅ 4.6 Maxima and minima · critical points, local maxima and minima, first derivative test, second derivative test, absolute maximum and minimum on a closed interval, optimisation of cost, revenue and profit, MR = MC with slope of MC > slope of MR (CBSE syllabus 3.5)
- ✅ Worked exercises with full solutions

> **CBSE 2026-27:** Unit III Calculus carries 15 marks for the whole unit (this chapter together with Integration and Differential Equations). Derivatives are needed only up to the second order. Trigonometric functions are not part of this course, so every function here is built from powers, exponentials and logarithms. Optimisation problems are limited to cost, revenue and profit (maximum profit, maximum revenue, minimum average cost). Throughout, log x means the natural logarithm logₑ x.

## 4.1 Recap of differentiation (Class XI)

### 4.1.1 What a derivative means

If y = f(x), the **derivative** of f at x is

f′(x) = lim (h → 0) [f(x + h) − f(x)] ÷ h, provided the limit exists.

It is written in several ways: **dy/dx, f′(x), y′, y₁** or **Dy**. Geometrically f′(x) is the **slope of the tangent** to the curve y = f(x) at the point (x, f(x)). Physically and economically it is the **instantaneous rate of change** of y with respect to x: how fast y changes per unit change in x at that moment.

### 4.1.2 Standard derivatives

| Function y | Derivative dy/dx | Remark |
|---|---|---|
| k (constant) | 0 | a constant does not change |
| xⁿ | n xⁿ⁻¹ | any real n (power rule) |
| x | 1 | n = 1 |
| √x | 1 ÷ (2√x) | n = 1/2 |
| 1/x | −1/x² | n = −1 |
| eˣ | eˣ | the only function equal to its own derivative (apart from constant multiples) |
| eᵏˣ | k eᵏˣ | chain rule |
| aˣ (a > 0) | aˣ log a | |
| log x (x > 0) | 1/x | natural log |
| logₐ x | 1 ÷ (x log a) | change of base |

(For completeness only: d/dx(sin x) = cos x and d/dx(cos x) = −sin x. Trigonometric functions are not used in this course.)

### 4.1.3 Rules of differentiation

Let u and v be differentiable functions of x and k a constant.

| Rule | Statement |
|---|---|
| Constant multiple | d/dx(k u) = k du/dx |
| Sum / difference | d/dx(u ± v) = du/dx ± dv/dx |
| Product rule | d/dx(u v) = u dv/dx + v du/dx |
| Quotient rule | d/dx(u/v) = [v du/dx − u dv/dx] ÷ v², v ≠ 0 |
| Chain rule | if y = f(u) and u = g(x), then dy/dx = (dy/du) × (du/dx) |

Three special methods follow from these rules.

- **Implicit differentiation.** When x and y are linked by an equation such as x² + xy + y² = 7 that is not solved for y, differentiate every term with respect to x, treating y as a function of x (so d/dx(y²) = 2y dy/dx), and then solve for dy/dx.
- **Parametric differentiation.** If x = f(t) and y = g(t), then dy/dx = (dy/dt) ÷ (dx/dt), provided dx/dt ≠ 0.
- **Logarithmic differentiation.** For y = [f(x)]^g(x), or for long products and quotients, take log of both sides first, then differentiate: (1/y) dy/dx = derivative of log y.

### 4.1.4 Worked examples (recap)

**Example 1.** Differentiate (i) y = x³eˣ (ii) y = (2x + 1)/(x − 3).

(i) Product rule with u = x³, v = eˣ: dy/dx = x³·eˣ + eˣ·3x² = x²eˣ(x + 3).

(ii) Quotient rule: dy/dx = [(x − 3)·2 − (2x + 1)·1] ÷ (x − 3)² = (2x − 6 − 2x − 1)/(x − 3)² = **−7/(x − 3)²**.

**Example 2.** Differentiate (i) (x² + 1)⁵ (ii) log(x² + 5) (iii) e^(3x²) (iv) 5ˣ.

(i) Chain rule: 5(x² + 1)⁴ × 2x = 10x(x² + 1)⁴.

(ii) [1/(x² + 5)] × 2x = 2x/(x² + 5).

(iii) e^(3x²) × 6x = 6x e^(3x²).

(iv) 5ˣ log 5.

**Example 3 (logarithmic differentiation).** Find dy/dx if (i) y = xˣ (ii) y = (x + 1)²(x + 2)³ ÷ (x + 3)⁴.

(i) log y = x log x. Differentiating, (1/y) dy/dx = x·(1/x) + log x·1 = 1 + log x. So dy/dx = **xˣ(1 + log x)**.

(ii) log y = 2 log(x + 1) + 3 log(x + 2) − 4 log(x + 3). Differentiating,

(1/y) dy/dx = 2/(x + 1) + 3/(x + 2) − 4/(x + 3), so dy/dx = y[2/(x + 1) + 3/(x + 2) − 4/(x + 3)].

**Example 4 (implicit).** Find dy/dx if x² + xy + y² = 7.

Differentiate term by term: 2x + (x dy/dx + y) + 2y dy/dx = 0. Collect: dy/dx (x + 2y) = −(2x + y). So **dy/dx = −(2x + y)/(x + 2y)**.

**Example 5 (parametric).** Find dy/dx if x = at², y = 2at.

dx/dt = 2at, dy/dt = 2a. So dy/dx = 2a ÷ 2at = **1/t**.

## 4.2 Higher order derivatives

### 4.2.1 Dependent and independent variables

In y = f(x), x is the **independent variable** (we choose its value freely) and y is the **dependent variable** (its value depends on x). In C = C(x), the output x is independent and the cost C is dependent. In parametric form x = f(t), y = g(t), the parameter t is the independent variable and both x and y depend on it; y is then regarded as a function of x through t. Always be clear which variable you are differentiating **with respect to**.

### 4.2.2 Second order derivative

The derivative dy/dx is itself a function of x. Differentiating it once more gives the **second order derivative**:

d²y/dx² = d/dx (dy/dx).

Notations: **d²y/dx², f″(x), y″, y₂, D²y**. (Read d²y/dx² as "d two y by d x squared".) The process can be continued to third and higher orders, but this course needs only the second derivative.

**Meaning.** If dy/dx is the rate of change of y, then d²y/dx² is the rate of change of that rate. For a cost function, C′(x) is the marginal cost and C″(x) tells whether the marginal cost is rising or falling. In 4.6 the sign of f″ is used to decide between a maximum and a minimum.

### 4.2.3 Second derivative of explicit functions

When y is given directly as a formula in x, differentiate twice using the rules of 4.1.

**Example 6.** Find d²y/dx² if y = 3x⁴ − 2x³ + 5x − 7.

dy/dx = 12x³ − 6x² + 5. d²y/dx² = 36x² − 12x = **12x(3x − 1)**.

**Example 7.** Find d²y/dx² if (i) y = x² log x (ii) y = x eˣ.

(i) dy/dx = x²·(1/x) + log x·2x = x + 2x log x.

d²y/dx² = 1 + 2[x·(1/x) + log x·1] = 1 + 2 + 2 log x = **3 + 2 log x**.

(ii) dy/dx = x eˣ + eˣ = (x + 1)eˣ. d²y/dx² = (x + 1)eˣ + eˣ = **(x + 2)eˣ**.

**Example 8.** Find d²y/dx² if y = (log x)/x.

dy/dx = [x·(1/x) − log x·1] ÷ x² = (1 − log x)/x².

d²y/dx² = [x²·(−1/x) − (1 − log x)·2x] ÷ x⁴ = [−x − 2x + 2x log x] ÷ x⁴ = **(2 log x − 3)/x³**.

### 4.2.4 Proving relations between y, y′ and y″

A common board question gives y and asks you to show that some combination of y, dy/dx and d²y/dx² equals zero. Method: find y′ and y″, substitute, simplify. Sometimes it is easier to rearrange before differentiating (see Example 11).

**Example 9.** If y = a + b log x, prove that x d²y/dx² + dy/dx = 0.

dy/dx = b/x and d²y/dx² = −b/x².

LHS = x(−b/x²) + b/x = −b/x + b/x = 0 = RHS. Proved.

**Example 10.** If y = 3e²ˣ + 2e³ˣ, prove that d²y/dx² − 5 dy/dx + 6y = 0.

dy/dx = 6e²ˣ + 6e³ˣ and d²y/dx² = 12e²ˣ + 18e³ˣ.

LHS = (12e²ˣ + 18e³ˣ) − 5(6e²ˣ + 6e³ˣ) + 6(3e²ˣ + 2e³ˣ)

= e²ˣ(12 − 30 + 18) + e³ˣ(18 − 30 + 12) = 0. Proved.

**Example 11.** If y = (x + √(x² + 1))ᵐ, prove that (1 + x²) d²y/dx² + x dy/dx − m²y = 0.

dy/dx = m(x + √(x² + 1))ᵐ⁻¹ × [1 + x/√(x² + 1)]

= m(x + √(x² + 1))ᵐ⁻¹ × (√(x² + 1) + x)/√(x² + 1) = m y/√(x² + 1).

So √(1 + x²) dy/dx = m y. Squaring: (1 + x²)(dy/dx)² = m²y².

Differentiate with respect to x: 2x(dy/dx)² + (1 + x²)·2(dy/dx)(d²y/dx²) = 2m²y dy/dx.

Divide by 2 dy/dx: x dy/dx + (1 + x²) d²y/dx² = m²y, i.e. (1 + x²)y″ + xy′ − m²y = 0. Proved.

Tip: squaring before the second differentiation removes the square root and saves a lot of work.

### 4.2.5 Second derivative of parametric functions

If x = f(t) and y = g(t), the first derivative dy/dx = (dy/dt) ÷ (dx/dt) comes out as a function of **t**. To differentiate it again with respect to **x**, use the chain rule:

**d²y/dx² = d/dx (dy/dx) = [d/dt (dy/dx)] × (dt/dx) = [d/dt (dy/dx)] ÷ (dx/dt).**

Warning: d²y/dx² is **not** (d²y/dt²) ÷ (d²x/dt²).

Steps: (1) find dx/dt and dy/dt; (2) dy/dx = (dy/dt)/(dx/dt), simplified in t; (3) differentiate this with respect to t; (4) divide by dx/dt.

**Example 12.** Find d²y/dx² if x = at², y = 2at.

From Example 5, dy/dx = 1/t. Then d/dt(1/t) = −1/t², and dx/dt = 2at.

d²y/dx² = (−1/t²) ÷ (2at) = **−1/(2at³)**.

**Example 13.** If x = t² + 1 and y = t³ − t, find d²y/dx² and its value at t = 1.

dx/dt = 2t, dy/dt = 3t² − 1, so dy/dx = (3t² − 1)/(2t).

d/dt(dy/dx) = [2t·6t − (3t² − 1)·2] ÷ (4t²) = (12t² − 6t² + 2)/(4t²) = (6t² + 2)/(4t²) = (3t² + 1)/(2t²).

d²y/dx² = (3t² + 1)/(2t²) ÷ 2t = **(3t² + 1)/(4t³)**. At t = 1: (3 + 1)/4 = **1**.

**Example 14.** If x = log t and y = t², find d²y/dx².

dx/dt = 1/t, dy/dt = 2t, so dy/dx = 2t ÷ (1/t) = 2t². d/dt(2t²) = 4t. d²y/dx² = 4t ÷ (1/t) = **4t²**.

Check: x = log t gives t = eˣ, so y = e²ˣ and y″ = 4e²ˣ = 4t². The answers agree.

### 4.2.6 Second derivative of implicit functions

Differentiate the relation once to get dy/dx in terms of x and y. Differentiate that expression again with respect to x (y is still a function of x, so quotient and chain rules bring in dy/dx), then **substitute the value of dy/dx** and simplify, using the original equation where possible.

**Example 15.** If x² + y² = 25, show that d²y/dx² = −25/y³.

2x + 2y y′ = 0 gives y′ = −x/y.

y″ = −[y·1 − x·y′] ÷ y² = −[y − x(−x/y)] ÷ y² = −(y² + x²)/y³ = **−25/y³**, using x² + y² = 25.

**Example 16.** If xy = c², prove that x d²y/dx² + 2 dy/dx = 0.

Differentiate: x y′ + y = 0, so y′ = −y/x.

Differentiate x y′ + y = 0 again: x y″ + y′ + y′ = 0, i.e. **x y″ + 2y′ = 0**. Proved. (Also y″ = −2y′/x = 2y/x².)

**Example 17.** If x² + xy + y² = 7, find d²y/dx².

From Example 4, y′ = −(2x + y)/(x + 2y).

y″ = −[(x + 2y)(2 + y′) − (2x + y)(1 + 2y′)] ÷ (x + 2y)².

Numerator inside the bracket = 2x + xy′ + 4y + 2yy′ − 2x − 4xy′ − y − 2yy′ = 3y − 3xy′ = 3(y − xy′).

Put y′: y − xy′ = y + x(2x + y)/(x + 2y) = [y(x + 2y) + x(2x + y)]/(x + 2y) = 2(x² + xy + y²)/(x + 2y) = 14/(x + 2y).

So y″ = −3 × 14/(x + 2y) ÷ (x + 2y)² = **−42/(x + 2y)³**.

**Example 18.** If eʸ(x + 1) = 1, show that d²y/dx² = (dy/dx)².

Take log: y + log(x + 1) = 0, so y = −log(x + 1). Then y′ = −1/(x + 1) and y″ = 1/(x + 1)² = (−1/(x + 1))² = (y′)². Proved.

### 4.2.7 Logarithmic differentiation and the second derivative

**Example 19.** Find d²y/dx² for y = xˣ.

From Example 3, y′ = xˣ(1 + log x) = y(1 + log x).

y″ = y′(1 + log x) + y(1/x) = y(1 + log x)² + y/x = **xˣ[(1 + log x)² + 1/x]**.

## 4.3 Application of derivatives: rate of change of quantities

### 4.3.1 The derivative as a rate

If y = f(x), then **dy/dx is the rate of change of y with respect to x**, and its value at x = x₀, written (dy/dx) at x = x₀ or f′(x₀), is the rate at that particular point.

- If dy/dx > 0, y increases as x increases; if dy/dx < 0, y decreases.
- When both quantities change with **time t**, dx/dt and dy/dt are their rates of change in time. They are connected by the chain rule:

**dy/dt = (dy/dx) × (dx/dt)** and **dy/dx = (dy/dt) ÷ (dx/dt)** (dx/dt ≠ 0).

Problems where one rate is given and another is asked are called **related rates** problems.

### 4.3.2 Formulas you will need

| Figure | Area / surface area | Volume / perimeter |
|---|---|---|
| Circle, radius r | A = πr² | circumference C = 2πr |
| Square, side x | A = x² | perimeter P = 4x |
| Rectangle, sides x, y | A = xy | P = 2(x + y) |
| Cube, edge x | total surface S = 6x² | V = x³ |
| Sphere, radius r | S = 4πr² | V = (4/3)πr³ |
| Cylinder, radius r, height h | curved surface 2πrh | V = πr²h |
| Cone, radius r, height h | | V = (1/3)πr²h |

### 4.3.3 Method for related rates

1. Name the variables and write what is given (e.g. dr/dt = 0.4 cm/s) and what is asked (e.g. dA/dt when r = 10).
2. Write the formula linking the quantities.
3. Differentiate with respect to t (chain rule).
4. Substitute the values **only after differentiating**.
5. State the answer with units; a negative rate means the quantity is decreasing.

### 4.3.4 Worked examples

**Example 20.** Find the rate of change of the area of a circle with respect to its radius when r = 6 cm.

A = πr², dA/dr = 2πr. At r = 6: dA/dr = **12π cm² per cm**.

**Example 21.** The radius of a circular oil spill is increasing at 0.4 cm/s. How fast is its area increasing when the radius is 10 cm?

dA/dt = 2πr dr/dt = 2π × 10 × 0.4 = **8π cm²/s** (about 25.13 cm²/s).

**Example 22.** A stone dropped into a pond makes circular ripples whose radius grows at 5 cm/s. At what rate is the enclosed area increasing when the radius is 8 cm?

dA/dt = 2πr dr/dt = 2π × 8 × 5 = **80π cm²/s**.

**Example 23.** A spherical balloon is inflated so that its volume increases at 900 cm³/s. How fast is the radius increasing when the radius is 15 cm?

V = (4/3)πr³, so dV/dt = 4πr² dr/dt.

900 = 4π(15)² dr/dt = 900π dr/dt, so **dr/dt = 1/π cm/s** (about 0.318 cm/s).

**Example 24.** The edge of a cube increases at 3 cm/s. How fast are the volume and the surface area increasing when the edge is 10 cm?

V = x³: dV/dt = 3x² dx/dt = 3 × 100 × 3 = **900 cm³/s**.

S = 6x²: dS/dt = 12x dx/dt = 12 × 10 × 3 = **360 cm²/s**.

**Example 25.** The length x of a rectangle decreases at 5 cm/min and the width y increases at 4 cm/min. When x = 10 cm and y = 6 cm, find the rates of change of (i) the perimeter (ii) the area.

dx/dt = −5, dy/dt = 4 (decrease is negative).

(i) P = 2(x + y): dP/dt = 2(−5 + 4) = **−2 cm/min**, so the perimeter decreases at 2 cm/min.

(ii) A = xy: dA/dt = x dy/dt + y dx/dt = 10 × 4 + 6 × (−5) = **10 cm²/min**, so the area increases.

**Example 26.** Water is poured into a cylindrical tank of radius 2 m at 3 m³/min. How fast does the water level rise?

V = πr²h with r = 2 fixed: V = 4πh, dV/dt = 4π dh/dt. So dh/dt = 3/(4π) ≈ **0.239 m/min**. (The rate is constant because the radius is fixed.)

**Example 27.** Find the rate of change of the volume of a sphere with respect to its surface area when r = 6 cm.

dV/dS = (dV/dr) ÷ (dS/dr) = 4πr² ÷ 8πr = r/2. At r = 6: **3 cm³ per cm²**.

**Example 28 (rate of change of cost).** The daily cost of producing x units is C(x) = 0.01x³ − 0.5x² + 20x + 800 (₹). Production is rising at 4 units per day. How fast is cost rising when x = 10?

dC/dx = 0.03x² − x + 20; at x = 10 it is 3 − 10 + 20 = 13.

dC/dt = (dC/dx)(dx/dt) = 13 × 4 = **₹52 per day**.

## 4.4 Marginal cost and marginal revenue

### 4.4.1 Cost functions

Let x be the number of units produced.

- **Total cost** C(x) = fixed cost + variable cost. **Fixed cost** (rent, salaries, machinery) does not depend on x; it equals C(0). **Variable cost** V(x) (raw material, power, wages per piece) depends on x, and V(0) = 0.
- **Average cost** AC = C(x)/x: cost per unit. Average variable cost AVC = V(x)/x, average fixed cost AFC = F/x.
- **Marginal cost** MC = dC/dx = C′(x): the instantaneous rate of change of total cost with respect to output.

**Why MC is the approximate cost of the next unit.** The exact extra cost of producing the (x + 1)th unit is ΔC = C(x + 1) − C(x). By the definition of the derivative, [C(x + h) − C(x)]/h ≈ C′(x) for small h; taking h = 1 (one unit is small compared with the scale of output),

**C(x + 1) − C(x) ≈ C′(x)**.

So MC at x is the approximate cost of producing one more unit (the (x + 1)th unit). Note that the fixed cost disappears on differentiating, so MC depends only on variable cost.

### 4.4.2 Revenue functions

If x units are sold at a price of ₹p per unit, the **total revenue** is

**R(x) = p·x.**

Often the price itself depends on the quantity demanded through a **demand function** p = f(x): to sell more, the firm must lower the price. Then R(x) = x·f(x).

- **Average revenue** AR = R(x)/x = p, the price per unit.
- **Marginal revenue** MR = dR/dx = R′(x): the instantaneous rate of change of revenue with output. As before, **MR(x) ≈ R(x + 1) − R(x)**, the approximate revenue from selling one more unit.
- If the price p is a constant (perfect competition), R = px and MR = p = AR.

### 4.4.3 Profit

**Profit** P(x) = R(x) − C(x). **Marginal profit** MP = dP/dx = MR − MC.

If MR > MC, the next unit adds more to revenue than to cost, so profit rises with output; if MR < MC, profit falls. This idea leads to the profit-maximising rule MR = MC in 4.6.

### 4.4.4 Relation between AC and MC

AC = C(x)/x. By the quotient rule,

d(AC)/dx = [x C′(x) − C(x)] ÷ x² = (1/x)[C′(x) − C(x)/x] = **(MC − AC)/x**.

Since x > 0:
- if MC < AC, AC is falling;
- if MC > AC, AC is rising;
- at the lowest point of the AC curve, d(AC)/dx = 0, so **MC = AC**. The MC curve cuts the AC curve at the minimum point of AC.

![The average cost curve AC = 3x + 7 + 48/x falls while it lies above the marginal cost line MC = 6x + 7 and rises after they cross; they meet at x = 4 where AC is least, AC = MC = 31](diagrams/c12-applied-mathematics/ch04-ac-mc.svg)

### 4.4.5 Worked examples

**Example 29.** The total cost of producing x units is C(x) = 0.02x³ − 1.5x² + 50x + 2000 (₹). Find (i) the fixed cost (ii) the average cost and marginal cost at x = 20 (iii) the actual cost of the 21st unit, and compare.

(i) Fixed cost = C(0) = **₹2000**.

(ii) C(20) = 0.02(8000) − 1.5(400) + 50(20) + 2000 = 160 − 600 + 1000 + 2000 = 2560. AC = 2560/20 = **₹128**.

MC = C′(x) = 0.06x² − 3x + 50; MC(20) = 24 − 60 + 50 = **₹14**.

(iii) C(21) = 0.02(9261) − 1.5(441) + 1050 + 2000 = 185.22 − 661.5 + 1050 + 2000 = 2573.72.

Cost of 21st unit = 2573.72 − 2560 = **₹13.72**, very close to MC(20) = ₹14. Note also that AC (₹128) is far higher than MC, because AC includes a share of the fixed cost.

**Example 30.** The demand function for a product is p = 100 − 2x. Find the total revenue, average revenue and marginal revenue when x = 10, and interpret MR.

R(x) = px = 100x − 2x². R(10) = 1000 − 200 = **₹800**.

AR = R/x = 100 − 2x; AR(10) = **₹80** (= price).

MR = R′(x) = 100 − 4x; MR(10) = **₹60**. Selling the 11th unit adds about ₹60 to revenue (exact: R(11) − R(10) = 858 − 800 = ₹58).

**Example 31.** A firm sells its product at a fixed price of ₹25 per unit and its cost is C(x) = 600 + 5x + 0.02x². Find MR, MC and marginal profit at x = 300, and say whether the firm should increase output.

R = 25x, MR = 25. MC = 5 + 0.04x; MC(300) = 5 + 12 = 17.

MP = MR − MC = 25 − 17 = **₹8 > 0**: the next unit adds about ₹8 to profit, so increasing output is profitable at this level.

**Example 32.** The total revenue from selling x units is R(x) = 3x² + 36x + 5. Find MR when x = 5 and interpret.

MR = 6x + 36; MR(5) = 30 + 36 = **₹66**: the revenue from selling the 6th unit is approximately ₹66.

**Example 33.** Show that for C(x) = 3x² + 7x + 48, MC and AC are equal when AC is least.

AC = 3x + 7 + 48/x, MC = 6x + 7. d(AC)/dx = 3 − 48/x² = 0 gives x² = 16, x = 4. d²(AC)/dx² = 96/x³ > 0, so this is a minimum.

AC(4) = 12 + 7 + 12 = 31 and MC(4) = 24 + 7 = 31. Equal, as the result of 4.4.4 predicts.

| x | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| AC | 58 | 37 | 32 | 31 | 31.6 | 33 |
| MC | 13 | 19 | 25 | 31 | 37 | 43 |

While MC < AC (x < 4) the AC column falls; once MC > AC it rises.

## 4.5 Increasing and decreasing functions

### 4.5.1 Definitions

Let f be defined on an interval I, and let x₁, x₂ be any two points of I with x₁ < x₂.

| Term | Condition |
|---|---|
| f is **increasing** on I | f(x₁) ≤ f(x₂) |
| f is **strictly increasing** on I | f(x₁) < f(x₂) |
| f is **decreasing** on I | f(x₁) ≥ f(x₂) |
| f is **strictly decreasing** on I | f(x₁) > f(x₂) |
| f is **constant** on I | f(x₁) = f(x₂) for all x₁, x₂ |

In words: a strictly increasing function rises as you move to the right; a strictly decreasing one falls. A function may increase on one interval and decrease on another, as in the diagram of 4.6.

### 4.5.2 The derivative test

**Theorem.** Let f be continuous on [a, b] and differentiable on (a, b).
- If f′(x) > 0 for every x in (a, b), f is strictly increasing on [a, b].
- If f′(x) < 0 for every x in (a, b), f is strictly decreasing on [a, b].
- If f′(x) = 0 for every x in (a, b), f is constant on [a, b].

**Reason.** f′(x) is the slope of the tangent. A positive slope everywhere means the curve climbs as x increases; a negative slope means it descends. (Formally the theorem follows from the mean value theorem: f(x₂) − f(x₁) = f′(c)(x₂ − x₁) for some c between them, and the sign of the right side is the sign of f′(c).)

**Note.** The converse is not exactly true. f(x) = x³ is strictly increasing on R, yet f′(0) = 0. A function remains strictly increasing if f′(x) > 0 except at isolated points where f′(x) = 0.

### 4.5.3 Method to find intervals of increase and decrease

1. Find f′(x) and factorise it.
2. Solve f′(x) = 0 (also note points where f′ does not exist). These points divide the domain into intervals.
3. Test the sign of f′(x) in each interval (pick a test value or use the signs of the factors).
4. f′ > 0: increasing; f′ < 0: decreasing. End points where f′ = 0 may be included in both closed intervals.

### 4.5.4 Worked examples

**Example 34.** Show that f(x) = 3x + 5 is strictly increasing on R, and that f(x) = e⁻ˣ is strictly decreasing on R.

f′(x) = 3 > 0 for all x, so 3x + 5 is strictly increasing. For e⁻ˣ, f′(x) = −e⁻ˣ < 0 for all x (eˣ is always positive), so it is strictly decreasing. Similarly eˣ (derivative eˣ > 0) is strictly increasing on R, and log x (derivative 1/x > 0 for x > 0) is strictly increasing on (0, ∞).

**Example 35.** Find the intervals in which f(x) = x² − 6x + 5 is increasing or decreasing.

f′(x) = 2x − 6 = 0 at x = 3. For x < 3, f′ < 0; for x > 3, f′ > 0.

f is strictly decreasing on **(−∞, 3]** and strictly increasing on **[3, ∞)**.

**Example 36.** Find the intervals in which f(x) = 2x³ − 9x² + 12x + 1 is strictly increasing or strictly decreasing.

f′(x) = 6x² − 18x + 12 = 6(x − 1)(x − 2) = 0 at x = 1, 2.

| Interval | Sign of (x − 1) | Sign of (x − 2) | f′(x) | f is |
|---|---|---|---|---|
| (−∞, 1) | − | − | + | strictly increasing |
| (1, 2) | + | − | − | strictly decreasing |
| (2, ∞) | + | + | + | strictly increasing |

So f is strictly increasing on **(−∞, 1] and [2, ∞)**, strictly decreasing on **[1, 2]**.

**Example 37.** Show that f(x) = x³ − 3x² + 3x − 1 is increasing on R.

f′(x) = 3x² − 6x + 3 = 3(x − 1)² ≥ 0 for every x, and it is zero only at x = 1. Hence f is (strictly) increasing on R. (Indeed f(x) = (x − 1)³.)

**Example 38.** Find the intervals of increase and decrease of f(x) = x⁴ − 2x².

f′(x) = 4x³ − 4x = 4x(x − 1)(x + 1) = 0 at x = −1, 0, 1.

| Interval | (−∞, −1) | (−1, 0) | (0, 1) | (1, ∞) |
|---|---|---|---|---|
| f′(x) | − | + | − | + |
| f | decreasing | increasing | decreasing | increasing |

Strictly increasing on **[−1, 0] and [1, ∞)**; strictly decreasing on **(−∞, −1] and [0, 1]**.

**Example 39.** Find where f(x) = (log x)/x, x > 0, is increasing and decreasing.

f′(x) = (1 − log x)/x². Since x² > 0, the sign is that of 1 − log x, which is positive for x < e and negative for x > e.

Strictly increasing on **(0, e]**, strictly decreasing on **[e, ∞)**.

**Example 40.** Find the least value of k for which f(x) = x² + kx + 1 is increasing on [1, 2].

f′(x) = 2x + k. We need 2x + k ≥ 0 for all x in [1, 2]. The smallest value of 2x + k on [1, 2] is at x = 1, namely 2 + k. So 2 + k ≥ 0, k ≥ −2. Least value **k = −2**.

**Example 41 (profit).** The profit of a firm is P(x) = −x² + 120x − 1500 (₹ thousand), x in hundreds of units. For what output is profit increasing?

P′(x) = 120 − 2x > 0 when x < 60. Profit increases for **0 ≤ x < 60** and decreases for x > 60.

**Example 42 (average cost).** Show that when C(x) = 400 + 5x, the average cost falls continuously as output rises.

AC = 400/x + 5, d(AC)/dx = −400/x² < 0 for all x > 0. So AC is strictly decreasing: spreading the fixed cost of ₹400 over more units lowers the cost per unit.

**Example 43 (revenue).** The demand function is p = 50 − 0.5x. Find the range of output for which total revenue is increasing.

R = 50x − 0.5x², MR = 50 − x > 0 when x < 50. Revenue increases for **0 ≤ x < 50** (and price must stay positive, x < 100).

## 4.6 Maxima and minima

### 4.6.1 Definitions

Let f be defined on a set D (its domain) and c a point of D.

- f has an **absolute (global) maximum** at c if f(c) ≥ f(x) for all x in D; f(c) is the **maximum value**. Similarly **absolute minimum** if f(c) ≤ f(x) for all x in D.
- f has a **local (relative) maximum** at c if there is an open interval (c − h, c + h) around c on which f(c) ≥ f(x). f(c) is the **local maximum value** and c is the **point of local maximum**.
- f has a **local minimum** at c if f(c) ≤ f(x) on some open interval around c.
- Local maxima and minima together are called **local extrema**; the points are **extreme points**.

A local maximum is only the highest point in its neighbourhood: a function may have a local maximum value smaller than a local minimum value elsewhere, and its absolute maximum may occur at an end point of an interval.

![Graph of y = x³ − 6x² + 9x + 1 rising to a local maximum at (1, 5), falling to a local minimum at (3, 1), then rising again; the tangents at both turning points are horizontal](diagrams/c12-applied-mathematics/ch04-local-max-min.svg)

### 4.6.2 Critical points

**Theorem.** If f has a local extremum at c and f is differentiable at c, then f′(c) = 0.

Reason: just to the left of a local maximum the curve is rising (slopes ≥ 0) and just to the right it is falling (slopes ≤ 0); the tangent at the top must be horizontal. Similarly for a minimum.

A point c in the domain of f where **f′(c) = 0 or f′(c) does not exist** is called a **critical point**. Points where f′(c) = 0 are also called **stationary points**. Local extrema can occur only at critical points, but **not every critical point is an extremum**: for f(x) = x³, f′(0) = 0, yet x³ < 0 to the left of 0 and > 0 to the right. Such a point, where the curve flattens but keeps going the same way, is a **point of inflection**.

### 4.6.3 First derivative test

Let f be continuous at a critical point c. Look at the sign of f′(x) as x increases through c:

| Sign of f′(x) left of c → right of c | Conclusion at c |
|---|---|
| + → − | local maximum |
| − → + | local minimum |
| no change of sign | neither (point of inflection) |

This test works even when f′(c) does not exist and when f″(c) = 0.

### 4.6.4 Second derivative test

Let f′(c) = 0 and let f″(c) exist.
- If **f″(c) < 0**, c is a point of **local maximum** (the slope is decreasing through zero: + to −).
- If **f″(c) > 0**, c is a point of **local minimum** (slope increasing: − to +).
- If **f″(c) = 0**, the test **fails**; use the first derivative test.

### 4.6.5 Worked examples on local extrema

**Example 44 (first derivative test).** Find the local maximum and minimum values of f(x) = x³ − 6x² + 9x + 1.

f′(x) = 3x² − 12x + 9 = 3(x − 1)(x − 3) = 0 at x = 1, 3.

At x = 1: f′ changes from + (x < 1) to − (1 < x < 3): **local maximum**, f(1) = 1 − 6 + 9 + 1 = **5**.

At x = 3: f′ changes from − to + : **local minimum**, f(3) = 27 − 54 + 27 + 1 = **1**.

This is the curve in the diagram above.

**Example 45 (second derivative test).** Find the local extrema of f(x) = 2x³ − 3x² − 12x + 5.

f′(x) = 6x² − 6x − 12 = 6(x − 2)(x + 1) = 0 at x = 2, −1. f″(x) = 12x − 6.

x = −1: f″(−1) = −18 < 0, local maximum, f(−1) = −2 − 3 + 12 + 5 = **12**.

x = 2: f″(2) = 18 > 0, local minimum, f(2) = 16 − 12 − 24 + 5 = **−15**.

**Example 46 (when the second derivative test fails).** Examine f(x) = x⁴ and g(x) = x³ at x = 0.

f′(x) = 4x³, f″(x) = 12x²: both zero at 0, so the second test fails. First test: f′ < 0 for x < 0 and > 0 for x > 0, so x = 0 is a **local minimum** (value 0).

g′(x) = 3x² ≥ 0 on both sides of 0: no change of sign, so x = 0 is **neither**; it is a point of inflection.

**Example 47.** Find the local extrema of f(x) = x⁴ − 2x².

f′(x) = 4x(x − 1)(x + 1), f″(x) = 12x² − 4.

x = 0: f″(0) = −4 < 0, local maximum value f(0) = 0.

x = ±1: f″(±1) = 8 > 0, local minimum value f(±1) = 1 − 2 = −1.

### 4.6.6 Absolute maximum and minimum on a closed interval

A function that is **continuous on a closed interval [a, b]** always has an absolute maximum and an absolute minimum there. They occur either at a critical point inside (a, b) or at an end point a or b.

**Method.**
1. Find all critical points of f in (a, b).
2. Evaluate f at these points and at a and b.
3. The largest of these values is the absolute maximum; the smallest is the absolute minimum.

(No first or second derivative test is needed: a direct comparison of values decides.)

**Example 48.** Find the absolute maximum and minimum of f(x) = 2x³ − 15x² + 36x + 1 on [1, 5].

f′(x) = 6x² − 30x + 36 = 6(x − 2)(x − 3); critical points x = 2, 3 (both inside).

| x | 1 | 2 | 3 | 5 |
|---|---|---|---|---|
| f(x) | 24 | 29 | 28 | 56 |

Absolute maximum **56 at x = 5**; absolute minimum **24 at x = 1**. Notice the local maximum 29 at x = 2 is not the absolute maximum.

**Example 49.** Find the absolute extreme values of f(x) = x³ − 3x on [0, 3].

f′(x) = 3x² − 3 = 0 at x = ±1; only x = 1 is in (0, 3). f(0) = 0, f(1) = −2, f(3) = 27 − 9 = 18.

Absolute maximum **18 at x = 3**; absolute minimum **−2 at x = 1**.

### 4.6.7 Optimisation of cost, revenue and profit

**General steps.**
1. Identify the variable (usually output x) and write the function to be optimised: R(x), AC(x) or P(x). If a demand function is given, express price in terms of x first.
2. Find the first derivative and set it equal to zero.
3. Use the second derivative (or first derivative test) to confirm maximum or minimum.
4. Check that the answer makes sense (x ≥ 0, price ≥ 0) and answer the question asked (output, price, maximum value).

**Maximum revenue.** R′(x) = MR = 0 and R″(x) < 0 (MR is falling).

**Minimum average cost.** d(AC)/dx = 0 and d²(AC)/dx² > 0. By 4.4.4, this is where **MC = AC**.

**Maximum profit.** P(x) = R(x) − C(x).
- First-order condition: P′(x) = 0 ⇔ R′(x) = C′(x) ⇔ **MR = MC**.
- Second-order condition: P″(x) < 0 ⇔ R″(x) < C″(x) ⇔ d(MR)/dx < d(MC)/dx, i.e. **slope of MC > slope of MR**: at the profit-maximising output the MC curve cuts the MR curve from below.

If MR = MC at two outputs, only the one where MC is rising faster than MR gives maximum profit; the other gives minimum profit (or maximum loss).

**Example 50 (maximum revenue).** The demand function is p = 100 − 2x. Find the output and price that maximise revenue, and the maximum revenue.

R = 100x − 2x², R′ = 100 − 4x = 0 at x = 25; R″ = −4 < 0, so maximum.

Output **25 units**, price p = 100 − 50 = **₹50**, maximum revenue R(25) = 2500 − 1250 = **₹1250**.

**Example 51 (minimum average cost).** The cost of producing x units is C(x) = 2x³ − 24x² + 100x. Find the output at which average cost is least, and verify that MC = AC there.

AC = 2x² − 24x + 100. d(AC)/dx = 4x − 24 = 0 at x = 6; d²(AC)/dx² = 4 > 0, so minimum.

Minimum AC = 72 − 144 + 100 = **₹28** at **x = 6**.

MC = 6x² − 48x + 100; MC(6) = 216 − 288 + 100 = 28 = AC. Verified.

**Example 52 (maximum profit, demand function).** The cost function is C(x) = 0.1x² + 20x + 500 and the demand function is p = 60 − 0.1x. Find the profit-maximising output, price and profit, and verify MR = MC.

R = 60x − 0.1x², P = R − C = 40x − 0.2x² − 500.

P′ = 40 − 0.4x = 0 at x = 100; P″ = −0.4 < 0, maximum.

Output **100 units**, price 60 − 10 = **₹50**, maximum profit 4000 − 2000 − 500 = **₹1500**.

Check: MR = 60 − 0.2x = 40 at x = 100; MC = 0.2x + 20 = 40. Slope of MC = 0.2 > slope of MR = −0.2. Both conditions hold.

**Example 53 (two outputs with MR = MC).** A firm makes x machines a week and sells each at a fixed price of 39 (₹ thousand). Its weekly cost is C(x) = x³ − 12x² + 60x + 20 (₹ thousand). Find the profit-maximising output.

MR = 39. MC = 3x² − 24x + 60.

MR = MC: 3x² − 24x + 60 = 39 ⇒ 3x² − 24x + 21 = 0 ⇒ x² − 8x + 7 = 0 ⇒ x = 1 or 7.

Slope of MR = 0; slope of MC = 6x − 24.

At x = 1: slope of MC = −18 < 0, so MC is not cutting MR from below: profit is **minimum** here.

At x = 7: slope of MC = 18 > 0: profit is **maximum**.

(Equivalently P = −x³ + 12x² − 21x − 20, P″ = −6x + 24, P″(1) = 18 > 0, P″(7) = −18 < 0.)

Maximum profit P(7) = 39(7) − (343 − 588 + 420 + 20) = 273 − 195 = **78**, i.e. ₹78 thousand a week, at an output of 7 machines.

**Example 54 (profit function given).** The profit from selling x units is P(x) = 72 + 42x − x². Find the output for maximum profit.

P′ = 42 − 2x = 0 at x = 21; P″ = −2 < 0. Maximum profit P(21) = 72 + 882 − 441 = **₹513** at **21 units**.

## Summary

- dy/dx is the slope of the tangent and the rate of change of y with respect to x. Standard results: d(xⁿ)/dx = nxⁿ⁻¹, d(eˣ)/dx = eˣ, d(aˣ)/dx = aˣ log a, d(log x)/dx = 1/x; with sum, product, quotient and chain rules.
- The second derivative d²y/dx² = d/dx(dy/dx), also written f″(x), y″ or y₂. In this course derivatives go up to second order only.
- Parametric: dy/dx = (dy/dt)/(dx/dt) and d²y/dx² = [d/dt(dy/dx)] ÷ (dx/dt), not (d²y/dt²)/(d²x/dt²).
- Implicit: differentiate twice treating y as a function of x, substitute y′ and simplify using the given equation.
- Related rates: differentiate the formula with respect to t by the chain rule; substitute values only after differentiating; a negative rate means decreasing.
- Total cost = fixed + variable; AC = C/x; MC = dC/dx ≈ cost of the next unit. R = px; AR = p; MR = dR/dx ≈ revenue from the next unit. P = R − C; MP = MR − MC.
- d(AC)/dx = (MC − AC)/x: AC falls when MC < AC, rises when MC > AC, and is least where MC = AC.
- f′ > 0 on an interval means strictly increasing; f′ < 0 means strictly decreasing; f′ = 0 means constant.
- Critical points: f′(c) = 0 or f′(c) undefined. First derivative test: + to − gives a maximum, − to + a minimum. Second derivative test: f″(c) < 0 maximum, f″(c) > 0 minimum, f″(c) = 0 inconclusive.
- Absolute extrema on [a, b]: compare f at the critical points and the end points.
- Maximum revenue at MR = 0; minimum AC at MC = AC; maximum profit at MR = MC with slope of MC > slope of MR.

## Key formulas

| Quantity | Formula |
|---|---|
| Power rule | d/dx(xⁿ) = nxⁿ⁻¹ |
| Exponential and log | d/dx(eˣ) = eˣ, d/dx(aˣ) = aˣ log a, d/dx(log x) = 1/x |
| Product rule | (uv)′ = uv′ + vu′ |
| Quotient rule | (u/v)′ = (vu′ − uv′)/v² |
| Chain rule | dy/dx = (dy/du)(du/dx) |
| Second derivative | d²y/dx² = d/dx(dy/dx) |
| Parametric first derivative | dy/dx = (dy/dt) ÷ (dx/dt) |
| Parametric second derivative | d²y/dx² = [d/dt(dy/dx)] ÷ (dx/dt) |
| Related rates | dy/dt = (dy/dx)(dx/dt) |
| Circle / sphere rates | dA/dt = 2πr dr/dt; dV/dt = 4πr² dr/dt; dS/dt = 8πr dr/dt |
| Cube rates | dV/dt = 3x² dx/dt; dS/dt = 12x dx/dt |
| Average cost | AC = C(x)/x |
| Marginal cost | MC = C′(x) ≈ C(x + 1) − C(x) |
| Revenue | R(x) = p·x |
| Average revenue | AR = R/x = p |
| Marginal revenue | MR = R′(x) ≈ R(x + 1) − R(x) |
| Profit, marginal profit | P = R − C; P′ = MR − MC |
| Slope of AC | d(AC)/dx = (MC − AC)/x |
| Increasing / decreasing | f′(x) > 0 / f′(x) < 0 on the interval |
| Second derivative test | f′(c) = 0: f″(c) < 0 max, f″(c) > 0 min |
| Maximum profit | MR = MC and d(MC)/dx > d(MR)/dx |
| Maximum revenue | MR = 0 and dMR/dx < 0 |
| Minimum average cost | d(AC)/dx = 0, i.e. MC = AC |

## Common mistakes

- Writing d²y/dx² = (d²y/dt²) ÷ (d²x/dt²) in parametric problems. Correct: differentiate dy/dx with respect to t, then divide by dx/dt.
- Forgetting dy/dx when differentiating y-terms implicitly: d/dx(y²) is 2y dy/dx, not 2y.
- Writing (d²y/dx²) as (dy/dx)². They are different: (dy/dx)² is the square of the first derivative.
- Substituting the given values (r = 10, x = 20) before differentiating in rate problems, which turns a variable into a constant and gives zero.
- Ignoring the sign of a decreasing quantity: if the length decreases at 5 cm/min, dx/dt = −5.
- Confusing average cost with marginal cost. AC includes a share of the fixed cost; MC does not depend on fixed cost at all.
- Saying MC(x) is the exact cost of the xth unit. MC at x approximates the cost of the (x + 1)th unit, and it is only approximate.
- Taking MR = MC alone as enough for maximum profit. Also check slope of MC > slope of MR (or P″ < 0); the other root may give minimum profit.
- In absolute-extremum questions on [a, b], forgetting to evaluate the function at the end points, or including critical points that lie outside the interval.
- Concluding "maximum" or "minimum" when f″(c) = 0. The second derivative test fails there; use the sign of f′.
- Writing revenue as R = p when p depends on x. Revenue is p × x; the price p is the average revenue.

## Exercise solutions

**1.** Find d²y/dx² if y = x³ log x.

dy/dx = x³(1/x) + 3x² log x = x² + 3x² log x.

d²y/dx² = 2x + 3[x²(1/x) + 2x log x] = 2x + 3x + 6x log x = **5x + 6x log x = x(5 + 6 log x)**.

**2.** Find the second derivative of y = x²eˣ.

y′ = x²eˣ + 2xeˣ = eˣ(x² + 2x).

y″ = eˣ(x² + 2x) + eˣ(2x + 2) = **eˣ(x² + 4x + 2)**.

**3.** If y = Aeᵐˣ + Beⁿˣ, show that d²y/dx² − (m + n) dy/dx + mny = 0.

y′ = mAeᵐˣ + nBeⁿˣ, y″ = m²Aeᵐˣ + n²Beⁿˣ.

LHS = Aeᵐˣ[m² − (m + n)m + mn] + Beⁿˣ[n² − (m + n)n + mn] = Aeᵐˣ(0) + Beⁿˣ(0) = 0. Proved.

**4.** If y = log(x + √(x² + 1)), prove that (1 + x²) d²y/dx² + x dy/dx = 0.

y′ = [1/(x + √(x² + 1))] × [1 + x/√(x² + 1)] = [1/(x + √(x² + 1))] × (√(x² + 1) + x)/√(x² + 1) = 1/√(x² + 1).

So √(1 + x²) y′ = 1. Differentiate: √(1 + x²) y″ + [x/√(1 + x²)] y′ = 0. Multiply by √(1 + x²): (1 + x²)y″ + xy′ = 0. Proved.

**5.** If x = t + 1/t and y = t − 1/t, find d²y/dx².

dx/dt = 1 − 1/t² = (t² − 1)/t², dy/dt = 1 + 1/t² = (t² + 1)/t².

dy/dx = (t² + 1)/(t² − 1).

d/dt(dy/dx) = [2t(t² − 1) − (t² + 1)(2t)] ÷ (t² − 1)² = −4t/(t² − 1)².

d²y/dx² = −4t/(t² − 1)² ÷ (t² − 1)/t² = **−4t³/(t² − 1)³**.

(Check: x² − y² = 4; implicitly y′ = x/y and y″ = (y² − x²)/y³ = −4/y³; since y = (t² − 1)/t this is −4t³/(t² − 1)³.)

**6.** If x = 3t² and y = 6t, find d²y/dx² at t = 1.

dy/dx = 6/(6t) = 1/t. d/dt(1/t) = −1/t²; dx/dt = 6t. d²y/dx² = −1/(6t³). At t = 1: **−1/6**.

**7.** If x²/a² + y²/b² = 1, find d²y/dx².

2x/a² + 2y y′/b² = 0 ⇒ y′ = −b²x/(a²y).

y″ = −(b²/a²) × [y − x y′]/y² = −(b²/a²) × [y + b²x²/(a²y)]/y² = −(b²/a²) × (a²y² + b²x²)/(a²y³).

Since b²x² + a²y² = a²b²: y″ = −(b²/a²) × a²b²/(a²y³) = **−b⁴/(a²y³)**.

**8.** If y² = 4ax, find d²y/dx².

2yy′ = 4a ⇒ y′ = 2a/y. y″ = −2a y′/y² = −2a(2a/y)/y² = **−4a²/y³**.

**9.** Find d²y/dx² if y = (log x)² (logarithmic function).

y′ = 2 log x × (1/x) = (2 log x)/x.

y″ = [x(2/x) − 2 log x] ÷ x² = **(2 − 2 log x)/x²**.

**10.** The radius of an air bubble is increasing at 0.5 cm/s. At what rate is its volume increasing when the radius is 1 cm?

dV/dt = 4πr² dr/dt = 4π(1)(0.5) = **2π cm³/s**.

**11.** The volume of a cube is increasing at 9 cm³/s. How fast is its surface area increasing when the edge is 10 cm?

dV/dt = 3x² dx/dt ⇒ 9 = 300 dx/dt ⇒ dx/dt = 0.03 cm/s.

dS/dt = 12x dx/dt = 12 × 10 × 0.03 = **3.6 cm²/s**.

**12.** Find the rate of change of the area of a circle with respect to its circumference when r = 7 cm.

dA/dC = (dA/dr) ÷ (dC/dr) = 2πr ÷ 2π = r. At r = 7: **7 cm² per cm**.

**13.** The total cost of producing x items is C(x) = 0.01x³ − 0.3x² + 15x + 1000 (₹). Find the fixed cost, the average cost and marginal cost when 20 items are produced, and the actual cost of the 21st item.

Fixed cost = C(0) = ₹1000.

C(20) = 80 − 120 + 300 + 1000 = 1260; AC = 1260/20 = **₹63**.

MC = 0.03x² − 0.6x + 15; MC(20) = 12 − 12 + 15 = **₹15**.

C(21) = 0.01(9261) − 0.3(441) + 315 + 1000 = 92.61 − 132.3 + 315 + 1000 = 1275.31; cost of 21st item = 1275.31 − 1260 = **₹15.31**, close to MC(20).

**14.** The demand for a product is p = 50 − 0.5x. Find AR and MR when x = 20, and the actual revenue from the 21st unit.

R = 50x − 0.5x². AR = p = 50 − 0.5(20) = **₹40**. MR = 50 − x = **₹30**.

R(20) = 1000 − 200 = 800; R(21) = 1050 − 220.5 = 829.5; actual extra revenue = **₹29.5**, close to MR(20).

**15.** A firm's cost is C(x) = 500 + 10x + 0.05x² and it sells each unit at ₹30. Find the marginal profit at x = 150 and x = 250. Over what range of output is profit increasing?

P = 30x − 500 − 10x − 0.05x² = 20x − 0.05x² − 500; MP = 20 − 0.1x.

MP(150) = **₹5** (profit rising); MP(250) = **−₹5** (profit falling).

P′ > 0 when x < 200, so profit increases for **0 ≤ x < 200** and decreases after that.

**16.** Find the intervals in which f(x) = 2x³ − 3x² − 36x + 7 is strictly increasing or decreasing.

f′(x) = 6x² − 6x − 36 = 6(x − 3)(x + 2) = 0 at x = −2, 3.

f′ > 0 on (−∞, −2), f′ < 0 on (−2, 3), f′ > 0 on (3, ∞).

Strictly increasing on **(−∞, −2] and [3, ∞)**; strictly decreasing on **[−2, 3]**.

**17.** Show that f(x) = x³ − 6x² + 12x − 18 is increasing on R.

f′(x) = 3x² − 12x + 12 = 3(x − 2)² ≥ 0 for all x, equal to zero only at x = 2. Hence f is increasing (in fact strictly increasing) on R.

**18.** Find the intervals of increase and decrease of f(x) = x²e⁻ˣ.

f′(x) = 2xe⁻ˣ − x²e⁻ˣ = x(2 − x)e⁻ˣ. Since e⁻ˣ > 0, the sign is that of x(2 − x): negative for x < 0, positive for 0 < x < 2, negative for x > 2.

Strictly increasing on **[0, 2]**; strictly decreasing on **(−∞, 0] and [2, ∞)**.

**19.** Find the local maximum and local minimum values of f(x) = x³ − 3x² − 9x + 4 using the second derivative test.

f′(x) = 3x² − 6x − 9 = 3(x − 3)(x + 1) = 0 at x = 3, −1. f″(x) = 6x − 6.

f″(−1) = −12 < 0: local maximum value f(−1) = −1 − 3 + 9 + 4 = **9**.

f″(3) = 12 > 0: local minimum value f(3) = 27 − 27 − 27 + 4 = **−23**.

**20.** Find the absolute maximum and minimum values of f(x) = x³ − 12x + 5 on [−3, 3].

f′(x) = 3x² − 12 = 0 at x = ±2 (both in the interval).

f(−3) = −27 + 36 + 5 = 14; f(−2) = −8 + 24 + 5 = 21; f(2) = 8 − 24 + 5 = −11; f(3) = 27 − 36 + 5 = −4.

Absolute maximum **21 at x = −2**; absolute minimum **−11 at x = 2**.

**21.** The demand function is p = 30 − x/20. Find the output and price for maximum revenue.

R = 30x − x²/20; MR = 30 − x/10 = 0 at x = 300; R″ = −1/10 < 0.

Output **300 units**, price 30 − 15 = **₹15**, maximum revenue 9000 − 4500 = **₹4500**.

**22.** The total cost of x units is C(x) = 0.5x² + 10x + 200. Find the output at which average cost is minimum and show that MC = AC there.

AC = 0.5x + 10 + 200/x. d(AC)/dx = 0.5 − 200/x² = 0 ⇒ x² = 400 ⇒ x = 20. d²(AC)/dx² = 400/x³ > 0: minimum.

AC(20) = 10 + 10 + 10 = **₹30**. MC = x + 10 = 30 at x = 20. So MC = AC = 30.

**23.** A monopolist faces demand p = 200 − 2x and has cost C(x) = x² + 20x + 1000. Find the profit-maximising output, price and maximum profit. Verify MR = MC and the slope condition.

R = 200x − 2x², P = 200x − 2x² − x² − 20x − 1000 = 180x − 3x² − 1000.

P′ = 180 − 6x = 0 ⇒ x = 30; P″ = −6 < 0.

Output **30 units**, price 200 − 60 = **₹140**, profit 5400 − 2700 − 1000 = **₹1700**.

MR = 200 − 4x = 80; MC = 2x + 20 = 80 at x = 30. Slope of MC = 2 > slope of MR = −4. Verified.

**24.** Show that profit is maximum at the output where MR = MC and the slope of MC exceeds the slope of MR.

P(x) = R(x) − C(x). For a maximum we need P′(x) = 0 and P″(x) < 0.

P′(x) = R′(x) − C′(x) = 0 ⇔ R′(x) = C′(x) ⇔ MR = MC.

P″(x) = R″(x) − C″(x) < 0 ⇔ R″(x) < C″(x) ⇔ d(MR)/dx < d(MC)/dx, i.e. slope of MC > slope of MR.

Hence profit is maximum where MR = MC and MC cuts MR from below.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** The total cost of producing x units is C(x) = 0.02x³ − 1.5x² + 50x + 2000 (₹). Find MC at x = 20 and explain why it is a good estimate of the cost of producing the 21st unit. How close is it?

::: solve
Step: Differentiate the cost: MC = C′(x) = 0.06x² − 3x + 50.
Step: Substitute x = 20: MC = 24 − 60 + 50 = ₹14.
Step: Reason: C′(x) is the limit of [C(x + h) − C(x)]/h; with h = 1 unit, C(21) − C(20) ≈ C′(20).
Step: Exact cost: C(21) − C(20) = 2573.72 − 2560 = ₹13.72, so the error is only ₹0.28.
Answer: Marginal cost is MC = C′(x) = 0.06x² − 3x + 50, so MC(20) = 24 − 60 + 50 = ₹14. The derivative is the limit of the extra cost per unit, [C(x + h) − C(x)]/h, as h becomes small. One unit is small compared with an output of 20, so C(21) − C(20) ≈ C′(20). The exact cost of the 21st unit is C(21) − C(20) = 2573.72 − 2560 = ₹13.72, which differs from ₹14 by only ₹0.28. Hence MC at x = 20 is a good estimate of the cost of producing one more unit.
:::

**Q2.** For the cost function C(x) = 2x² + 5x + 200, find the output at which average cost is least and show that marginal cost equals average cost at that output. Explain why this always happens.

::: solve
Step: AC = C/x = 2x + 5 + 200/x; d(AC)/dx = 2 − 200/x² = 0 gives x = 10.
Step: Second derivative 400/x³ > 0, so x = 10 gives minimum AC = 20 + 5 + 20 = ₹45.
Step: MC = 4x + 5 = 45 at x = 10, so MC = AC.
Step: General reason: d(AC)/dx = (MC − AC)/x, which is zero exactly when MC = AC.
Answer: Average cost is AC = 2x + 5 + 200/x, so d(AC)/dx = 2 − 200/x², which is zero when x² = 100, x = 10. Since d²(AC)/dx² = 400/x³ > 0, AC is least at x = 10, with minimum AC = 20 + 5 + 20 = ₹45. Marginal cost MC = 4x + 5 is also 45 at x = 10. This is always true because d(AC)/dx = [xC′(x) − C(x)]/x² = (MC − AC)/x. At the lowest point of the AC curve this slope is zero, so MC must equal AC there.
:::

### Long answer question (5 marks)

**Q3.** A firm faces the demand function p = 100 − 3x and has total cost C(x) = x³ − 21x² + 160x + 50, where x is the number of units produced and all money amounts are in ₹ thousand. Find the output at which MR = MC, decide which of these outputs maximises profit, and find the maximum profit and the corresponding price.

::: solve
Step: Revenue R = px = 100x − 3x², so MR = 100 − 6x; MC = 3x² − 42x + 160.
Step: MR = MC gives 3x² − 36x + 60 = 0, i.e. x² − 12x + 20 = 0, so x = 2 or x = 10.
Step: Slope of MR = −6; slope of MC = 6x − 42, which is −30 at x = 2 and 18 at x = 10.
Step: Only at x = 10 is slope of MC greater than slope of MR, so profit is maximum there (P″(10) = −24 < 0).
Step: P(10) = R(10) − C(10) = 700 − 550 = 150; price p = 100 − 30 = 70.
Answer: Total revenue is R(x) = px = x(100 − 3x) = 100x − 3x², so marginal revenue is MR = 100 − 6x. Marginal cost is MC = C′(x) = 3x² − 42x + 160. Profit is P(x) = R(x) − C(x) = −x³ + 18x² − 60x − 50, and for maximum profit we need MR = MC together with slope of MC greater than slope of MR (equivalently P″ < 0).
Answer: Setting MR = MC: 100 − 6x = 3x² − 42x + 160, so 3x² − 36x + 60 = 0, i.e. x² − 12x + 20 = 0, giving x = 2 or x = 10. The slope of MR is −6 at every output and the slope of MC is 6x − 42. At x = 2 the slope of MC is −30, which is less than −6, so MC cuts MR from above and profit is minimum there (P″(2) = −6(2) + 36 = 24 > 0). At x = 10 the slope of MC is 18, which is greater than −6, and P″(10) = −60 + 36 = −24 < 0, so profit is maximum.
Answer: At x = 10, R(10) = 1000 − 300 = 700 and C(10) = 1000 − 2100 + 1600 + 50 = 550, so the maximum profit is 700 − 550 = 150, that is ₹1,50,000. The output is 10 units and the price is p = 100 − 30 = 70, that is ₹70 thousand per unit. The example shows that MR = MC is only a necessary condition: of the two outputs where it holds, x = 2 gives a local minimum of profit (in fact a loss, P(2) = −106), and only the second-order condition picks out the true maximum.
:::

## Practice questions

1. (1 mark) If y = e⁵ˣ, find d²y/dx².
2. (1 mark) The cost function is C(x) = 200 + 15x + x². Find the marginal cost when x = 10.
3. (2 marks) If x = 3t² and y = 6t³, find d²y/dx².
4. (2 marks) Find the intervals in which f(x) = x³ − 27x + 4 is strictly increasing or strictly decreasing.
5. (3 marks) If y = Ae²ˣ + Be⁻ˣ, show that d²y/dx² − dy/dx − 2y = 0.
6. (3 marks) The radius of a spherical balloon increases at 2 cm/s. Find the rate at which its surface area increases when the radius is 5 cm.
7. (3 marks) If √x + √y = √a, find d²y/dx².
8. (3 marks) Find the local maximum and local minimum values of f(x) = x³ − 12x² + 36x + 5.
9. (5 marks) The demand function is p = 120 − x and the cost function is C(x) = x²/2 + 30x + 500. Find the output that maximises profit, the price and the maximum profit, and verify MR = MC with the slope condition.
10. (Case-based, 4 marks) A bakery's daily cost of making x cakes is C(x) = 0.02x² + 4x + 200 (₹).
   - (i) Find the marginal cost at x = 100 and interpret it. (1)
   - (ii) Find the output at which average cost is least, and the least average cost. (2)
   - (iii) If each cake sells for ₹12, find the output that maximises profit and the maximum profit. (1)

### Answers

1. y′ = 5e⁵ˣ, **y″ = 25e⁵ˣ**.
2. MC = 15 + 2x; at x = 10, **MC = ₹35**.
3. dy/dx = 18t² ÷ 6t = 3t. d/dt(3t) = 3; dx/dt = 6t. **d²y/dx² = 3/(6t) = 1/(2t)**.
4. f′(x) = 3x² − 27 = 3(x − 3)(x + 3). f′ > 0 for x < −3 and x > 3, f′ < 0 for −3 < x < 3. Strictly increasing on **(−∞, −3] and [3, ∞)**, strictly decreasing on **[−3, 3]**.
5. y′ = 2Ae²ˣ − Be⁻ˣ, y″ = 4Ae²ˣ + Be⁻ˣ. y″ − y′ − 2y = Ae²ˣ(4 − 2 − 2) + Be⁻ˣ(1 + 1 − 2) = 0. Proved.
6. S = 4πr², dS/dt = 8πr dr/dt = 8π × 5 × 2 = **80π cm²/s** (about 251.3 cm²/s).
7. 1/(2√x) + y′/(2√y) = 0 ⇒ y′ = −√y/√x. Then y″ = −[√x × y′/(2√y) − √y/(2√x)] ÷ x = −[−1/2 − √y/(2√x)] ÷ x = (√x + √y)/(2x√x) = **√a/(2x√x)**.
8. f′(x) = 3x² − 24x + 36 = 3(x − 2)(x − 6); f″(x) = 6x − 24. f″(2) = −12 < 0: local maximum f(2) = 8 − 48 + 72 + 5 = **37**. f″(6) = 12 > 0: local minimum f(6) = 216 − 432 + 216 + 5 = **5**.
9. R = 120x − x²; P = 120x − x² − x²/2 − 30x − 500 = 90x − 1.5x² − 500. P′ = 90 − 3x = 0 ⇒ x = 30; P″ = −3 < 0. Output **30 units**, price 120 − 30 = **₹90**, maximum profit 2700 − 1350 − 500 = **₹850**. MR = 120 − 2x = 60 and MC = x + 30 = 60 at x = 30; slope of MC = 1 > slope of MR = −2.
10. Bakery case:
   - (i) MC = 0.04x + 4; MC(100) = **₹8**: making the 101st cake costs about ₹8.
   - (ii) AC = 0.02x + 4 + 200/x; d(AC)/dx = 0.02 − 200/x² = 0 ⇒ x² = 10000 ⇒ x = 100 (second derivative 400/x³ > 0). Least AC = 2 + 4 + 2 = **₹8 at 100 cakes** (equal to MC(100), as expected).
   - (iii) MR = 12 = MC = 0.04x + 4 ⇒ x = 200; slope of MC = 0.04 > slope of MR = 0, so maximum. Profit = 2400 − (800 + 800 + 200) = **₹600 at 200 cakes**.
