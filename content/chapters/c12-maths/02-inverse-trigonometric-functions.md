---
title: Inverse Trigonometric Functions
chapter: 2
summary: Why trigonometric functions need restricted domains to have inverses, the six inverse trigonometric functions sin⁻¹x, cos⁻¹x, tan⁻¹x, cosec⁻¹x, sec⁻¹x and cot⁻¹x with their domains, ranges, principal value branches and graphs, finding principal values, and simplifying inverse trigonometric expressions by substitution. NCERT Class 12 Mathematics, Chapter 2, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Mathematics Part I, Class 12, Chapter 2, current rationalised book), in book order:

- ✅ 2.1 Introduction · inverse exists only for one-one and onto functions · restricting domains and ranges of trigonometric functions · uses in calculus, science and engineering
- ✅ 2.2 Basic Concepts · domains and ranges of the six trigonometric functions (recap) · sin⁻¹ (arc sine) and its branches · principal value branch · graphs as mirror images in y = x · sin(sin⁻¹x) = x and sin⁻¹(sin x) = x · cos⁻¹, cosec⁻¹, sec⁻¹, tan⁻¹, cot⁻¹ with their graphs · table of domains and ranges of principal value branches · notes on notation and principal value · Examples 1–2
- ✅ 2.3 Properties of Inverse Trigonometric Functions · results hold within principal value branches · simplifying by substitution · Examples 3–5
- ✅ Miscellaneous Example 6
- ✅ Summary · Historical Note
- ✅ All NCERT exercise questions solved (Exercise 2.1, Exercise 2.2, Miscellaneous Exercise on Chapter 2)

> **CBSE 2026-27:** This chapter and Chapter 1 together make up **Unit I Relations and Functions (8 marks)**. The syllabus for this chapter is: **definition, range, domain, principal value branch** of the inverse trigonometric functions, and their **graphs**. In the 2023 rationalisation, the list of properties of inverse trigonometric functions in Section 2.3 (formulae such as those for tan⁻¹x + tan⁻¹y and 2tan⁻¹x), several worked examples, and some questions of Exercise 2.2 and of the Miscellaneous Exercise were **removed**. The questions that remain are solved here using only the definitions, principal values and ordinary trigonometric identities.

## 2.1 Introduction

In Chapter 1 you saw that a function f has an inverse f⁻¹ **only if f is one-one and onto**. The trigonometric functions fail this test on their natural domains. For example, sin x takes the value 0 at x = 0, π, 2π, … and repeats every 2π, so it is far from one-one. Also, as a function ℝ → ℝ it is not onto, since sin x never exceeds 1.

The way out is to **cut down** the domain and the codomain:

- restrict the **domain** to an interval on which the function is one-one, and
- take the **codomain** equal to the range on that interval, so that it is onto.

The restricted function is a bijection and so has an inverse. These inverses are the **inverse trigonometric functions**. In this chapter we study how the restrictions are chosen, the domains and ranges of the inverses, their **principal value branches** and their **graphs**. Inverse trigonometric functions are used heavily in calculus (especially in integration), and in science and engineering.

## 2.2 Basic Concepts

### Recap: the trigonometric functions

From Class XI, the six trigonometric functions have these natural domains and ranges:

| Function | Domain | Range |
|---|---|---|
| sine | ℝ | [−1, 1] |
| cosine | ℝ | [−1, 1] |
| tangent | ℝ − {x : x = (2n + 1)π/2, n ∈ ℤ} | ℝ |
| cotangent | ℝ − {x : x = nπ, n ∈ ℤ} | ℝ |
| secant | ℝ − {x : x = (2n + 1)π/2, n ∈ ℤ} | ℝ − (−1, 1) |
| cosecant | ℝ − {x : x = nπ, n ∈ ℤ} | ℝ − (−1, 1) |

Recall also from Chapter 1: if f : X → Y is a bijection with f(x) = y, then f⁻¹(y) = x, and

**f⁻¹(f(x)) = x for all x ∈ X and f(f⁻¹(y)) = y for all y ∈ Y**.

Also, the graph of f⁻¹ is obtained from the graph of f by **interchanging the x- and y-axes**: if (a, b) is on the graph of f, then (b, a) is on the graph of f⁻¹. Geometrically, the graph of f⁻¹ is the **mirror image of the graph of f in the line y = x**.

### The inverse sine function, sin⁻¹

Look at the graph of y = sin x. On the interval **[−π/2, π/2]** the graph rises steadily from −1 to 1, taking every value in [−1, 1] exactly once. So

sin : [−π/2, π/2] → [−1, 1] is one-one and onto.

The same happens on [π/2, 3π/2] (falling from 1 to −1), on [−3π/2, −π/2], and on each interval [(2n − 1)π/2, (2n + 1)π/2]. Each of these restrictions is a bijection onto [−1, 1], so each gives an inverse. Each inverse is called a **branch** of the inverse sine function.

- The branch with range **[−π/2, π/2]** is called the **principal value branch**.
- Other branches have ranges such as [−3π/2, −π/2] and [π/2, 3π/2].

So, using the principal branch, **sin⁻¹ : [−1, 1] → [−π/2, π/2]**, and

**y = sin⁻¹x ⇔ sin y = x and −π/2 ≤ y ≤ π/2**.

The function sin⁻¹ is also called **arc sine**, written arcsin x.

![Left: the graph of y = sin x with the part over [−π/2, π/2] drawn in blue, rising from (−π/2, −1) to (π/2, 1). Right: the graph of y = sin⁻¹x from (−1, −π/2) to (1, π/2), the principal value branch](diagrams/c12-maths/ch02-sine-and-arcsine.svg)

**Graph of sin⁻¹x.** Take the blue arc of y = sin x, −π/2 ≤ x ≤ π/2, and swap the roles of x and y. The point (π/2, 1) becomes (1, π/2), the point (−π/2, −1) becomes (−1, −π/2), and (0, 0) stays where it is. The result is the red curve: the reflection of the blue arc in the line y = x.

![The blue arc y = sin x (−π/2 ≤ x ≤ π/2) and the red curve y = sin⁻¹x (−1 ≤ x ≤ 1) are mirror images of each other in the dashed line y = x; the point (π/2, 1) on the blue curve corresponds to (1, π/2) on the red curve](diagrams/c12-maths/ch02-mirror-in-y-equals-x.svg)

**Two facts that follow from the definition** (because sin restricted to [−π/2, π/2] and sin⁻¹ are inverse bijections):

- **sin(sin⁻¹x) = x** for every x ∈ [−1, 1];
- **sin⁻¹(sin x) = x** for every x ∈ [−π/2, π/2] (only on this interval!).

For instance, sin⁻¹(sin(π/6)) = π/6, but sin⁻¹(sin(5π/6)) is **not** 5π/6: it is π/6, because sin(5π/6) = 1/2 and the angle in [−π/2, π/2] with sine 1/2 is π/6.

### The inverse cosine function, cos⁻¹

On **[0, π]**, cos x falls steadily from 1 to −1, taking every value in [−1, 1] exactly once. So cos : [0, π] → [−1, 1] is a bijection. Other intervals such as [−π, 0] and [π, 2π] also work and give other branches. The **principal value branch** has range [0, π]:

**cos⁻¹ : [−1, 1] → [0, π]**, and **y = cos⁻¹x ⇔ cos y = x and 0 ≤ y ≤ π**.

Similarly, cos(cos⁻¹x) = x for x ∈ [−1, 1], and cos⁻¹(cos x) = x for x ∈ [0, π].

![Left: y = cos x with the part over [0, π] in blue, falling from (0, 1) to (π, −1). Right: y = cos⁻¹x falling from (−1, π) to (1, 0) and passing through (0, π/2)](diagrams/c12-maths/ch02-cosine-and-arccosine.svg)

Notice the difference from sin⁻¹: the principal range of cos⁻¹ is [0, π], which contains **no negative angles**. So cos⁻¹ of a negative number is an obtuse angle, for example cos⁻¹(−1/2) = 2π/3.

### The inverse cosecant function, cosec⁻¹

cosec x = 1/sin x has domain ℝ − {nπ : n ∈ ℤ} and range ℝ − (−1, 1), that is, all y with y ≤ −1 or y ≥ 1. On [−π/2, π/2] − {0} (we must remove 0, where sin x = 0), cosec x is one-one and takes every value of ℝ − (−1, 1) once. So

**cosec⁻¹ : ℝ − (−1, 1) → [−π/2, π/2] − {0}**

is the principal value branch. Other branches have ranges such as [−3π/2, −π/2] − {−π} and [π/2, 3π/2] − {π}.

### The inverse secant function, sec⁻¹

sec x = 1/cos x has domain ℝ − {(2n + 1)π/2 : n ∈ ℤ} and range ℝ − (−1, 1). On [0, π] − {π/2} (remove π/2, where cos x = 0) it is one-one and onto ℝ − (−1, 1). So

**sec⁻¹ : ℝ − (−1, 1) → [0, π] − {π/2}**

is the principal value branch. Other branches have ranges such as [−π, 0] − {−π/2} and [π, 2π] − {3π/2}.

### The inverse tangent function, tan⁻¹

tan x is defined except at odd multiples of π/2, and on **(−π/2, π/2)** it increases steadily from −∞ to ∞, taking every real value once. So tan : (−π/2, π/2) → ℝ is a bijection, and

**tan⁻¹ : ℝ → (−π/2, π/2)**

is the principal value branch. Other branches have ranges such as (−3π/2, −π/2) and (π/2, 3π/2). The ends ±π/2 are **not** included, because tan is not defined there; the lines y = ±π/2 are asymptotes of y = tan⁻¹x.

![Left: y = tan x on (−π/2, π/2) in blue, with vertical asymptotes x = ±π/2. Right: y = tan⁻¹x defined for all real x, rising between the horizontal asymptotes y = −π/2 and y = π/2 and passing through (1, π/4)](diagrams/c12-maths/ch02-tangent-and-arctangent.svg)

### The inverse cotangent function, cot⁻¹

cot x is defined except at multiples of π, and on **(0, π)** it decreases steadily from ∞ to −∞, taking every real value once. So cot : (0, π) → ℝ is a bijection, and

**cot⁻¹ : ℝ → (0, π)**

is the principal value branch. Other branches have ranges such as (−π, 0) and (π, 2π).

![Graphs of the principal branches: y = cosec⁻¹x for |x| ≥ 1 with range [−π/2, π/2] − {0}; y = sec⁻¹x for |x| ≥ 1 with range [0, π] − {π/2}; y = cot⁻¹x for all real x, decreasing from near π to near 0 and passing through (0, π/2)](diagrams/c12-maths/ch02-cosec-sec-cot-inverse.svg)

### Table of principal value branches

This table is the heart of the chapter. Learn it by heart.

| Function | Domain | Range (principal value branch) |
|---|---|---|
| y = sin⁻¹x | [−1, 1] | [−π/2, π/2] |
| y = cos⁻¹x | [−1, 1] | [0, π] |
| y = cosec⁻¹x | ℝ − (−1, 1) | [−π/2, π/2] − {0} |
| y = sec⁻¹x | ℝ − (−1, 1) | [0, π] − {π/2} |
| y = tan⁻¹x | ℝ | (−π/2, π/2) |
| y = cot⁻¹x | ℝ | (0, π) |

**A memory aid.** sin⁻¹, tan⁻¹ and cosec⁻¹ give angles in the **fourth or first quadrant** (between −π/2 and π/2). cos⁻¹, cot⁻¹ and sec⁻¹ give angles in the **first or second quadrant** (between 0 and π).

> **Note 1:** sin⁻¹x does **not** mean (sin x)⁻¹. The reciprocal is (sin x)⁻¹ = 1/sin x = cosec x. In sin⁻¹x the "−1" means *inverse function*, not a power. The same holds for the other five.

> **Note 2:** The value of an inverse trigonometric function that lies in the range of its principal value branch is called its **principal value**.

> **Note 3:** Whenever no branch is mentioned, an inverse trigonometric function always means its **principal value branch**.

**Method for finding a principal value.** To find, say, sin⁻¹a:

1. Write y = sin⁻¹a, so sin y = a.
2. Find an angle with this sine (use standard values: sin π/6 = 1/2, sin π/4 = 1/√2, sin π/3 = √3/2, …).
3. Make sure the angle lies in the principal range [−π/2, π/2]; if not, choose the angle in that range with the same sine.

For negative arguments, these quick rules (which come straight from the graphs) save time:

- sin⁻¹(−a) is the negative of sin⁻¹a, and the same is true for tan⁻¹ and cosec⁻¹ (their ranges are symmetric about 0). Example: sin⁻¹(−1/2) = −π/6.
- cos⁻¹(−a) is π minus cos⁻¹a, and the same is true for sec⁻¹ and cot⁻¹ (their ranges are [0, π]-type). Example: cos⁻¹(−1/2) = π − π/3 = 2π/3.

**Example 1.** Find the principal value of sin⁻¹(1/√2).

*Solution.* Let sin⁻¹(1/√2) = y. Then sin y = 1/√2. We know sin(π/4) = 1/√2, and π/4 lies in [−π/2, π/2]. So the principal value of sin⁻¹(1/√2) is **π/4**.

**Example 2.** Find the principal value of cot⁻¹(−1/√3).

*Solution.* Let cot⁻¹(−1/√3) = y. Then cot y = −1/√3, and y must lie in (0, π).

We know cot(π/3) = 1/√3. Since cot(π − θ) = −cot θ,

cot(π − π/3) = −cot(π/3) = −1/√3, that is, cot(2π/3) = −1/√3.

2π/3 lies in (0, π), so the principal value of cot⁻¹(−1/√3) is **2π/3**.

## 2.3 Properties of Inverse Trigonometric Functions

Many identities involving inverse trigonometric functions are true only **within the principal value branches** and only for those x where all the functions involved are defined. For some x in the domain they can fail, so every simplification must keep track of where the angles lie. (The detailed list of such properties is not part of the current book.)

**The substitution method.** Most simplifications in this chapter follow one plan:

1. **Substitute** x = sin θ (or cos θ, tan θ, sec θ, a sin θ, …), choosing the substitution that makes the expression inside a familiar trigonometric identity. Then θ = sin⁻¹x (or cos⁻¹x, …).
2. Use the given condition on x to find the **interval in which θ lies**. This tells you the signs of cos θ, sin θ and so on, which you need when removing square roots (√(cos²θ) = |cos θ|).
3. Use a trigonometric identity to write the inside as sin(something), cos(something) or tan(something).
4. Check that this "something" lies in the **principal range**, and only then cancel, using sin⁻¹(sin φ) = φ for φ ∈ [−π/2, π/2], cos⁻¹(cos φ) = φ for φ ∈ [0, π], tan⁻¹(tan φ) = φ for φ ∈ (−π/2, π/2), and so on.
5. Write the answer back in terms of x.

Useful identities: sin 2θ = 2 sin θ cos θ = 2tan θ/(1 + tan²θ); cos 2θ = cos²θ − sin²θ = 1 − 2sin²θ = 2cos²θ − 1 = (1 − tan²θ)/(1 + tan²θ); tan 2θ = 2tan θ/(1 − tan²θ); sin 3θ = 3sin θ − 4sin³θ; cos 3θ = 4cos³θ − 3cos θ; tan 3θ = (3tan θ − tan³θ)/(1 − 3tan²θ); 1 − cos θ = 2sin²(θ/2); 1 + cos θ = 2cos²(θ/2); and tan(π/4 ± θ) = (1 ± tan θ)/(1 ∓ tan θ).

**Example 3.** Show that

(i) sin⁻¹(2x√(1 − x²)) = 2sin⁻¹x, for −1/√2 ≤ x ≤ 1/√2;

(ii) sin⁻¹(2x√(1 − x²)) = 2cos⁻¹x, for 1/√2 ≤ x ≤ 1.

*Solution.*

(i) Let x = sin θ, so θ = sin⁻¹x. Since −1/√2 ≤ x ≤ 1/√2, θ lies in **[−π/4, π/4]**. In this interval cos θ > 0, so √(1 − x²) = √(1 − sin²θ) = √(cos²θ) = cos θ. Then

2x√(1 − x²) = 2 sin θ cos θ = sin 2θ.

Since θ ∈ [−π/4, π/4], we have 2θ ∈ [−π/2, π/2], the principal range of sin⁻¹. So

sin⁻¹(2x√(1 − x²)) = sin⁻¹(sin 2θ) = 2θ = **2sin⁻¹x**.

(ii) Let x = cos θ, so θ = cos⁻¹x. Since 1/√2 ≤ x ≤ 1, θ lies in **[0, π/4]**. Here sin θ ≥ 0, so √(1 − x²) = √(1 − cos²θ) = sin θ. Then

2x√(1 − x²) = 2 cos θ sin θ = sin 2θ,

and 2θ ∈ [0, π/2] ⊂ [−π/2, π/2]. So

sin⁻¹(2x√(1 − x²)) = sin⁻¹(sin 2θ) = 2θ = **2cos⁻¹x**.

(Notice that the same expression simplifies to different answers on different intervals. This is why the conditions on x matter.)

**Example 4.** Express tan⁻¹(cos x/(1 − sin x)), −3π/2 < x < π/2, in the simplest form.

*Solution.* Write everything in terms of x/2:

cos x = cos²(x/2) − sin²(x/2) = (cos(x/2) − sin(x/2))(cos(x/2) + sin(x/2))

1 − sin x = cos²(x/2) + sin²(x/2) − 2 sin(x/2) cos(x/2) = (cos(x/2) − sin(x/2))²

So, cancelling one factor cos(x/2) − sin(x/2) (it is not zero, because 1 − sin x ≠ 0 in the given interval):

cos x/(1 − sin x) = (cos(x/2) + sin(x/2))/(cos(x/2) − sin(x/2)).

Now use cos A + sin A = √2 sin(A + π/4) and cos A − sin A = √2 cos(A + π/4) with A = x/2:

cos x/(1 − sin x) = sin(x/2 + π/4)/cos(x/2 + π/4) = tan(π/4 + x/2).

(Dividing top and bottom by cos(x/2) gives the same thing as (1 + tan(x/2))/(1 − tan(x/2)) = tan(π/4 + x/2).)

Since −3π/2 < x < π/2, we get −3π/4 < x/2 < π/4, so **−π/2 < π/4 + x/2 < π/2**, which is the principal range of tan⁻¹. Hence

tan⁻¹(cos x/(1 − sin x)) = tan⁻¹(tan(π/4 + x/2)) = **π/4 + x/2**.

**Example 5.** Write cot⁻¹(1/√(x² − 1)), x > 1, in the simplest form.

*Solution.* Let x = sec θ, so θ = sec⁻¹x. Since x > 1, θ lies in **(0, π/2)**, where tan θ > 0. Then

√(x² − 1) = √(sec²θ − 1) = √(tan²θ) = tan θ, so 1/√(x² − 1) = 1/tan θ = cot θ.

θ ∈ (0, π/2) lies inside the principal range (0, π) of cot⁻¹. So

cot⁻¹(1/√(x² − 1)) = cot⁻¹(cot θ) = θ = **sec⁻¹x**.

## Miscellaneous Example

**Example 6.** Find the value of sin⁻¹(sin(3π/5)).

*Solution.* It is tempting to answer 3π/5, but 3π/5 is **not** in [−π/2, π/2] (it is more than π/2), so sin⁻¹(sin(3π/5)) ≠ 3π/5.

Use sin(π − θ) = sin θ: sin(3π/5) = sin(π − 3π/5) = sin(2π/5), and 2π/5 ∈ [−π/2, π/2]. So

sin⁻¹(sin(3π/5)) = sin⁻¹(sin(2π/5)) = **2π/5**.

**How to reduce sin⁻¹(sin θ), cos⁻¹(cos θ), tan⁻¹(tan θ) when θ is outside the principal range:**

| Expression | Rewrite θ using | Then the answer is the angle φ with |
|---|---|---|
| sin⁻¹(sin θ) | sin θ = sin(π − θ) = sin(θ ± 2π) | same sine and φ ∈ [−π/2, π/2] |
| cos⁻¹(cos θ) | cos θ = cos(−θ) = cos(2π − θ) = cos(θ ± 2π) | same cosine and φ ∈ [0, π] |
| tan⁻¹(tan θ) | tan θ = tan(θ ± π) | same tangent and φ ∈ (−π/2, π/2) |

## Summary

- The inverse trigonometric functions are the inverses of the trigonometric functions **restricted** to intervals on which they are one-one and onto. Their principal value branches are:

| Function | Domain | Range |
|---|---|---|
| sin⁻¹ | [−1, 1] | [−π/2, π/2] |
| cos⁻¹ | [−1, 1] | [0, π] |
| cosec⁻¹ | ℝ − (−1, 1) | [−π/2, π/2] − {0} |
| sec⁻¹ | ℝ − (−1, 1) | [0, π] − {π/2} |
| tan⁻¹ | ℝ | (−π/2, π/2) |
| cot⁻¹ | ℝ | (0, π) |

- sin⁻¹x is not (sin x)⁻¹; in fact (sin x)⁻¹ = 1/sin x. The same is true of the other functions.
- The value of an inverse trigonometric function lying in its principal range is its **principal value**. If no branch is mentioned, the principal value branch is meant.
- For a suitable value of the domain, y = sin⁻¹x ⇒ x = sin y and x = sin y ⇒ y = sin⁻¹x (with y in the principal range); similarly for the others.
- sin(sin⁻¹x) = x for x ∈ [−1, 1], and sin⁻¹(sin x) = x only for x ∈ [−π/2, π/2]; similar statements hold for the other five functions on their principal branches.
- The graph of an inverse trigonometric function is the mirror image, in the line y = x, of the corresponding piece of the graph of the trigonometric function.

## Historical Note

- Trigonometry as we know it grew in **India**. Aryabhata (476 C.E.), Brahmagupta (598 C.E.), Bhaskara I (about 600 C.E.) and Bhaskara II (1114 C.E.) obtained important results. This knowledge passed from India to the Arab world and from there to Europe. The Greeks had also studied trigonometry, but their methods were clumsy, and once the Indian methods became known they were adopted everywhere.
- The **sine** function, the forerunner of our modern trigonometric functions, is one of the main contributions of the Indian astronomical works called the **siddhantas**. Bhaskara I gave formulae for the sines of angles greater than 90°. A sixteenth-century Malayalam work, *Yuktibhasa*, contains a proof of the expansion of sin(A + B). Bhaskara II gave exact expressions for the sines and cosines of angles such as 18°, 36°, 54° and 72°.
- The notations **sin⁻¹x, cos⁻¹x**, … for arc sin x, arc cos x, … were suggested by the astronomer **Sir John F. W. Herschel** in 1813.
- **Thales** (about 600 B.C.E.) is linked with problems of heights and distances: he is said to have found the height of a great pyramid of Egypt by comparing the length of its shadow with the shadow of a staff of known height (the ratio height/shadow is the tangent of the sun's altitude). Problems on heights and distances using similar triangles also appear in ancient Indian works.

## Key formulas

| Idea | Result |
|---|---|
| Definition | y = sin⁻¹x ⇔ sin y = x, y ∈ [−π/2, π/2] (similarly for the others) |
| Principal ranges | sin⁻¹: [−π/2, π/2]; cos⁻¹: [0, π]; tan⁻¹: (−π/2, π/2); cot⁻¹: (0, π); sec⁻¹: [0, π] − {π/2}; cosec⁻¹: [−π/2, π/2] − {0} |
| Domains | sin⁻¹, cos⁻¹: [−1, 1]; tan⁻¹, cot⁻¹: ℝ; sec⁻¹, cosec⁻¹: ℝ − (−1, 1) |
| Function of its inverse | sin(sin⁻¹x) = x, x ∈ [−1, 1]; tan(tan⁻¹x) = x, x ∈ ℝ |
| Inverse of the function | sin⁻¹(sin x) = x only for x ∈ [−π/2, π/2]; cos⁻¹(cos x) = x only for x ∈ [0, π]; tan⁻¹(tan x) = x only for x ∈ (−π/2, π/2) |
| Negative arguments | sin⁻¹(−x) = −sin⁻¹x, tan⁻¹(−x) = −tan⁻¹x; cos⁻¹(−x) = π − cos⁻¹x, cot⁻¹(−x) = π − cot⁻¹x |
| Standard values | sin⁻¹(1/2) = π/6, sin⁻¹(1/√2) = π/4, sin⁻¹(√3/2) = π/3, tan⁻¹1 = π/4, tan⁻¹√3 = π/3, tan⁻¹(1/√3) = π/6 |

## Common mistakes

- **Reading sin⁻¹x as 1/sin x.** That is cosec x. The "−1" here means inverse function.
- **Answering outside the principal range.** cos⁻¹(−1/2) is 2π/3, not −π/3; tan⁻¹(−1) is −π/4, not 3π/4; cot⁻¹(−1/√3) is 2π/3, not −π/3.
- **Cancelling blindly.** sin⁻¹(sin(2π/3)) = π/3, not 2π/3; tan⁻¹(tan(3π/4)) = −π/4, not 3π/4. Always check whether the angle lies in the principal range first.
- **Taking √(cos²θ) = cos θ without checking the sign.** It equals |cos θ|. Find the interval of θ from the condition on x before removing a square root.
- **Forgetting that sec⁻¹ and cosec⁻¹ are not defined for −1 < x < 1.** For example, sec⁻¹(1/2) does not exist.
- **Including the end-points ±π/2 in the range of tan⁻¹** or 0 and π in the range of cot⁻¹. These ranges are open intervals.

## NCERT exercise solutions

### Exercise 2.1

Find the principal values of the following (Questions 1–10).

**1.** sin⁻¹(−1/2)

*Solution.* Let sin⁻¹(−1/2) = y, so sin y = −1/2 with y ∈ [−π/2, π/2]. Since sin(π/6) = 1/2, sin(−π/6) = −1/2, and −π/6 is in the range. **Answer: −π/6**.

**2.** cos⁻¹(√3/2)

*Solution.* cos y = √3/2 with y ∈ [0, π]. cos(π/6) = √3/2. **Answer: π/6**.

**3.** cosec⁻¹(2)

*Solution.* cosec y = 2, so sin y = 1/2, with y ∈ [−π/2, π/2] − {0}. sin(π/6) = 1/2. **Answer: π/6**.

**4.** tan⁻¹(−√3)

*Solution.* tan y = −√3 with y ∈ (−π/2, π/2). tan(π/3) = √3, so tan(−π/3) = −√3. **Answer: −π/3**.

**5.** cos⁻¹(−1/2)

*Solution.* cos y = −1/2 with y ∈ [0, π]. cos(π/3) = 1/2, so cos(π − π/3) = −1/2, that is, cos(2π/3) = −1/2, and 2π/3 ∈ [0, π]. **Answer: 2π/3**.

**6.** tan⁻¹(−1)

*Solution.* tan y = −1 with y ∈ (−π/2, π/2). tan(−π/4) = −1. **Answer: −π/4**.

**7.** sec⁻¹(2/√3)

*Solution.* sec y = 2/√3, so cos y = √3/2, with y ∈ [0, π] − {π/2}. cos(π/6) = √3/2. **Answer: π/6**.

**8.** cot⁻¹(√3)

*Solution.* cot y = √3 with y ∈ (0, π). cot(π/6) = √3. **Answer: π/6**.

**9.** cos⁻¹(−1/√2)

*Solution.* cos y = −1/√2 with y ∈ [0, π]. cos(π/4) = 1/√2, so cos(π − π/4) = cos(3π/4) = −1/√2. **Answer: 3π/4**.

**10.** cosec⁻¹(−√2)

*Solution.* cosec y = −√2, so sin y = −1/√2, with y ∈ [−π/2, π/2] − {0}. sin(−π/4) = −1/√2. **Answer: −π/4**.

Find the values of the following (Questions 11–12).

**11.** tan⁻¹(1) + cos⁻¹(−1/2) + sin⁻¹(−1/2)

*Solution.* tan⁻¹(1) = π/4; cos⁻¹(−1/2) = 2π/3 (Q5); sin⁻¹(−1/2) = −π/6 (Q1). So the value is

π/4 + 2π/3 − π/6 = 3π/12 + 8π/12 − 2π/12 = 9π/12. **Answer: 3π/4**.

**12.** cos⁻¹(1/2) + 2sin⁻¹(1/2)

*Solution.* cos⁻¹(1/2) = π/3 and sin⁻¹(1/2) = π/6. So the value is π/3 + 2 × π/6 = π/3 + π/3. **Answer: 2π/3**.

**13.** If sin⁻¹x = y, then
(A) 0 ≤ y ≤ π (B) −π/2 ≤ y ≤ π/2 (C) 0 < y < π (D) −π/2 < y < π/2

*Solution.* y is a value of sin⁻¹, so it lies in the principal range [−π/2, π/2], end-points included (for example sin⁻¹1 = π/2). **Answer: (B)**.

**14.** tan⁻¹√3 − sec⁻¹(−2) is equal to
(A) π (B) −π/3 (C) π/3 (D) 2π/3

*Solution.* tan⁻¹√3 = π/3. For sec⁻¹(−2): sec y = −2, so cos y = −1/2 with y ∈ [0, π] − {π/2}, giving y = 2π/3. So the value is π/3 − 2π/3 = −π/3. **Answer: (B)**.

### Exercise 2.2

Prove the following (Questions 1–2).

**1.** 3sin⁻¹x = sin⁻¹(3x − 4x³), x ∈ [−1/2, 1/2]

*Solution.* Let x = sin θ, so θ = sin⁻¹x. Since −1/2 ≤ x ≤ 1/2, θ ∈ [−π/6, π/6], so **3θ ∈ [−π/2, π/2]**. Using sin 3θ = 3 sin θ − 4 sin³θ:

3x − 4x³ = 3 sin θ − 4 sin³θ = sin 3θ.

Since 3θ is in the principal range of sin⁻¹,

RHS = sin⁻¹(sin 3θ) = 3θ = 3sin⁻¹x = LHS. **Hence proved.**

**2.** 3cos⁻¹x = cos⁻¹(4x³ − 3x), x ∈ [1/2, 1]

*Solution.* Let x = cos θ, so θ = cos⁻¹x. Since 1/2 ≤ x ≤ 1, θ ∈ [0, π/3], so **3θ ∈ [0, π]**. Using cos 3θ = 4 cos³θ − 3 cos θ:

4x³ − 3x = 4 cos³θ − 3 cos θ = cos 3θ.

Since 3θ ∈ [0, π], the principal range of cos⁻¹,

RHS = cos⁻¹(cos 3θ) = 3θ = 3cos⁻¹x = LHS. **Hence proved.**

Write the following functions in the simplest form (Questions 3–7).

**3.** tan⁻¹((√(1 + x²) − 1)/x), x ≠ 0

*Solution.* Let x = tan θ, so θ = tan⁻¹x ∈ (−π/2, π/2), and θ ≠ 0 since x ≠ 0. In this interval cos θ > 0, so √(1 + x²) = √(sec²θ) = sec θ. Then

(√(1 + x²) − 1)/x = (sec θ − 1)/tan θ = (1/cos θ − 1)/(sin θ/cos θ) = (1 − cos θ)/sin θ.

Using 1 − cos θ = 2sin²(θ/2) and sin θ = 2 sin(θ/2) cos(θ/2):

(1 − cos θ)/sin θ = 2sin²(θ/2)/(2 sin(θ/2) cos(θ/2)) = tan(θ/2).

θ/2 ∈ (−π/4, π/4), inside the principal range of tan⁻¹. So the expression equals tan⁻¹(tan(θ/2)) = θ/2.

**Answer: (1/2)tan⁻¹x**.

**4.** tan⁻¹(√((1 − cos x)/(1 + cos x))), 0 < x < π

*Solution.* Using 1 − cos x = 2sin²(x/2) and 1 + cos x = 2cos²(x/2):

√((1 − cos x)/(1 + cos x)) = √(tan²(x/2)) = |tan(x/2)|.

Since 0 < x < π, x/2 ∈ (0, π/2), where tan(x/2) > 0. So the root equals tan(x/2), and x/2 lies in (−π/2, π/2). Hence the expression is tan⁻¹(tan(x/2)) = x/2.

**Answer: x/2**.

**5.** tan⁻¹((cos x − sin x)/(cos x + sin x)), −π/4 < x < 3π/4

*Solution.* Use cos x − sin x = √2 cos(x + π/4) and cos x + sin x = √2 sin(x + π/4):

(cos x − sin x)/(cos x + sin x) = cos(x + π/4)/sin(x + π/4) = cot(x + π/4) = tan(π/2 − (x + π/4)) = tan(π/4 − x).

(Equivalently, dividing top and bottom by cos x gives (1 − tan x)/(1 + tan x) = tan(π/4 − x).)

Since −π/4 < x < 3π/4, we get −3π/4 < −x < π/4, so **−π/2 < π/4 − x < π/2**, the principal range of tan⁻¹. Hence the expression is tan⁻¹(tan(π/4 − x)) = π/4 − x.

**Answer: π/4 − x**.

**6.** tan⁻¹(x/√(a² − x²)), |x| < a

*Solution.* (Here a > 0.) Let x = a sin θ, so θ = sin⁻¹(x/a). Since |x| < a, −1 < x/a < 1, so θ ∈ (−π/2, π/2), where cos θ > 0. Then

√(a² − x²) = √(a² − a²sin²θ) = a cos θ, and x/√(a² − x²) = a sin θ/(a cos θ) = tan θ.

θ is in the principal range of tan⁻¹, so the expression is tan⁻¹(tan θ) = θ.

**Answer: sin⁻¹(x/a)**.

**7.** tan⁻¹((3a²x − x³)/(a³ − 3ax²)), a > 0, −a/√3 < x < a/√3

*Solution.* Let x = a tan θ, so θ = tan⁻¹(x/a). Since −1/√3 < x/a < 1/√3, θ ∈ (−π/6, π/6), so **3θ ∈ (−π/2, π/2)**. Then

(3a²x − x³)/(a³ − 3ax²) = (3a³tan θ − a³tan³θ)/(a³ − 3a³tan²θ) = (3tan θ − tan³θ)/(1 − 3tan²θ) = tan 3θ.

Since 3θ is in the principal range, the expression is tan⁻¹(tan 3θ) = 3θ.

**Answer: 3tan⁻¹(x/a)**.

Find the values of the following (Questions 8–12).

**8.** tan⁻¹[2cos(2sin⁻¹(1/2))]

*Solution.* sin⁻¹(1/2) = π/6, so 2sin⁻¹(1/2) = π/3 and cos(π/3) = 1/2. Then 2cos(π/3) = 1, and tan⁻¹(1) = π/4.

**Answer: π/4**.

**9.** tan (1/2)[sin⁻¹(2x/(1 + x²)) + cos⁻¹((1 − y²)/(1 + y²))], |x| < 1, y > 0 and xy < 1

*Solution.* **First term.** Let x = tan α. Since |x| < 1, α ∈ (−π/4, π/4). Then

2x/(1 + x²) = 2tan α/(1 + tan²α) = sin 2α, with 2α ∈ (−π/2, π/2).

So sin⁻¹(2x/(1 + x²)) = 2α = 2tan⁻¹x.

**Second term.** Let y = tan β. Since y > 0, β ∈ (0, π/2). Then

(1 − y²)/(1 + y²) = (1 − tan²β)/(1 + tan²β) = cos 2β, with 2β ∈ (0, π).

So cos⁻¹((1 − y²)/(1 + y²)) = 2β = 2tan⁻¹y.

**Combine.** The expression is

tan (1/2)(2α + 2β) = tan(α + β) = (tan α + tan β)/(1 − tan α tan β) = (x + y)/(1 − xy),

which is defined because xy < 1.

**Answer: (x + y)/(1 − xy)**.

**10.** sin⁻¹(sin(2π/3))

*Solution.* 2π/3 is not in [−π/2, π/2]. But sin(2π/3) = sin(π − 2π/3) = sin(π/3), and π/3 ∈ [−π/2, π/2]. So sin⁻¹(sin(2π/3)) = sin⁻¹(sin(π/3)) = π/3.

**Answer: π/3**.

**11.** tan⁻¹(tan(3π/4))

*Solution.* 3π/4 is not in (−π/2, π/2). Since tan has period π, tan(3π/4) = tan(3π/4 − π) = tan(−π/4), and −π/4 ∈ (−π/2, π/2). So the value is −π/4. (Check: tan(3π/4) = −1 and tan⁻¹(−1) = −π/4.)

**Answer: −π/4**.

**12.** tan(sin⁻¹(3/5) + cot⁻¹(3/2))

*Solution.* Let A = sin⁻¹(3/5). Then sin A = 3/5 with A ∈ (0, π/2), so cos A = 4/5 and tan A = 3/4.

Let B = cot⁻¹(3/2). Then cot B = 3/2 with B ∈ (0, π/2), so tan B = 2/3.

tan(A + B) = (tan A + tan B)/(1 − tan A tan B) = (3/4 + 2/3)/(1 − (3/4)(2/3)) = (17/12)/(1/2) = 17/6.

**Answer: 17/6**.

**13.** cos⁻¹(cos(7π/6)) is equal to
(A) 7π/6 (B) 5π/6 (C) π/3 (D) π/6

*Solution.* 7π/6 is not in [0, π]. Since cos(2π − θ) = cos θ, cos(7π/6) = cos(2π − 7π/6) = cos(5π/6), and 5π/6 ∈ [0, π]. So the value is 5π/6.

**Answer: (B)**.

**14.** sin(π/3 − sin⁻¹(−1/2)) is equal to
(A) 1/2 (B) 1/3 (C) 1/4 (D) 1

*Solution.* sin⁻¹(−1/2) = −π/6. So the expression is sin(π/3 + π/6) = sin(π/2) = 1.

**Answer: (D)**.

**15.** tan⁻¹√3 − cot⁻¹(−√3) is equal to
(A) π (B) −π/2 (C) 0 (D) 2√3

*Solution.* tan⁻¹√3 = π/3. For cot⁻¹(−√3): cot y = −√3 with y ∈ (0, π). Since cot(π/6) = √3, cot(π − π/6) = −√3, so y = 5π/6. The value is π/3 − 5π/6 = 2π/6 − 5π/6 = −3π/6 = −π/2.

**Answer: (B)**.

### Miscellaneous Exercise on Chapter 2

Find the values of the following (Questions 1–2).

**1.** cos⁻¹(cos(13π/6))

*Solution.* 13π/6 is not in [0, π]. Since cos has period 2π, cos(13π/6) = cos(13π/6 − 2π) = cos(π/6), and π/6 ∈ [0, π].

**Answer: π/6**.

**2.** tan⁻¹(tan(7π/6))

*Solution.* 7π/6 is not in (−π/2, π/2). Since tan has period π, tan(7π/6) = tan(7π/6 − π) = tan(π/6), and π/6 ∈ (−π/2, π/2).

**Answer: π/6**.

Prove the following (Questions 3–10).

**3.** 2sin⁻¹(3/5) = tan⁻¹(24/7)

*Solution.* Let θ = sin⁻¹(3/5). Then sin θ = 3/5, θ ∈ (0, π/2), cos θ = 4/5 and tan θ = 3/4. Also 3/5 < 1/√2 (since 9/25 < 1/2), so θ < π/4 and **2θ ∈ (0, π/2)**.

tan 2θ = 2tan θ/(1 − tan²θ) = (3/2)/(1 − 9/16) = (3/2)/(7/16) = (3/2)(16/7) = 24/7.

Since 2θ lies in (−π/2, π/2), 2θ = tan⁻¹(24/7), that is, 2sin⁻¹(3/5) = tan⁻¹(24/7). **Hence proved.**

**4.** sin⁻¹(8/17) + sin⁻¹(3/5) = tan⁻¹(77/36)

*Solution.* Let A = sin⁻¹(8/17): sin A = 8/17, A ∈ (0, π/2), cos A = √(1 − 64/289) = 15/17, tan A = 8/15.

Let B = sin⁻¹(3/5): sin B = 3/5, B ∈ (0, π/2), cos B = 4/5, tan B = 3/4.

tan(A + B) = (8/15 + 3/4)/(1 − (8/15)(3/4)) = (32/60 + 45/60)/(1 − 24/60) = (77/60)/(36/60) = 77/36.

Is A + B in (−π/2, π/2)? A, B > 0, and cos(A + B) = cos A cos B − sin A sin B = (15/17)(4/5) − (8/17)(3/5) = 60/85 − 24/85 = 36/85 > 0, so A + B ∈ (0, π/2). Hence A + B = tan⁻¹(77/36). **Hence proved.**

**5.** cos⁻¹(4/5) + cos⁻¹(12/13) = cos⁻¹(33/65)

*Solution.* Let A = cos⁻¹(4/5): cos A = 4/5, A ∈ (0, π/2), sin A = 3/5.

Let B = cos⁻¹(12/13): cos B = 12/13, B ∈ (0, π/2), sin B = 5/13.

cos(A + B) = cos A cos B − sin A sin B = (4/5)(12/13) − (3/5)(5/13) = 48/65 − 15/65 = 33/65.

A + B ∈ (0, π), the principal range of cos⁻¹, so A + B = cos⁻¹(33/65). **Hence proved.**

**6.** cos⁻¹(12/13) + sin⁻¹(3/5) = sin⁻¹(56/65)

*Solution.* Let A = cos⁻¹(12/13): cos A = 12/13, sin A = 5/13, A ∈ (0, π/2).

Let B = sin⁻¹(3/5): sin B = 3/5, cos B = 4/5, B ∈ (0, π/2).

sin(A + B) = sin A cos B + cos A sin B = (5/13)(4/5) + (12/13)(3/5) = 20/65 + 36/65 = 56/65.

To cancel sin⁻¹ we need A + B ∈ [−π/2, π/2]. Check: cos(A + B) = (12/13)(4/5) − (5/13)(3/5) = 48/65 − 15/65 = 33/65 > 0, so A + B ∈ (0, π/2). Hence A + B = sin⁻¹(56/65). **Hence proved.**

**7.** tan⁻¹(63/16) = sin⁻¹(5/13) + cos⁻¹(3/5)

*Solution.* Let A = sin⁻¹(5/13): sin A = 5/13, cos A = 12/13, tan A = 5/12, A ∈ (0, π/2).

Let B = cos⁻¹(3/5): cos B = 3/5, sin B = 4/5, tan B = 4/3, B ∈ (0, π/2).

tan(A + B) = (5/12 + 4/3)/(1 − (5/12)(4/3)) = (5/12 + 16/12)/(1 − 20/36) = (21/12)/(16/36) = (21/12)(36/16) = 63/16.

Also cos(A + B) = (12/13)(3/5) − (5/13)(4/5) = 36/65 − 20/65 = 16/65 > 0, so A + B ∈ (0, π/2), inside the principal range of tan⁻¹. Hence sin⁻¹(5/13) + cos⁻¹(3/5) = tan⁻¹(63/16). **Hence proved.**

**8.** tan⁻¹√x = (1/2)cos⁻¹((1 − x)/(1 + x)), x ∈ [0, 1]

*Solution.* Let √x = tan θ, so x = tan²θ and θ = tan⁻¹√x. Since 0 ≤ √x ≤ 1, θ ∈ [0, π/4], so **2θ ∈ [0, π/2]**. Then

(1 − x)/(1 + x) = (1 − tan²θ)/(1 + tan²θ) = cos 2θ.

Since 2θ ∈ [0, π], cos⁻¹((1 − x)/(1 + x)) = cos⁻¹(cos 2θ) = 2θ. So

RHS = (1/2) × 2θ = θ = tan⁻¹√x = LHS. **Hence proved.**

**9.** cot⁻¹[(√(1 + sin x) + √(1 − sin x))/(√(1 + sin x) − √(1 − sin x))] = x/2, x ∈ (0, π/4)

*Solution.* Write 1 ± sin x as perfect squares:

1 + sin x = cos²(x/2) + sin²(x/2) + 2 sin(x/2) cos(x/2) = (cos(x/2) + sin(x/2))²

1 − sin x = (cos(x/2) − sin(x/2))²

Since x ∈ (0, π/4), x/2 ∈ (0, π/8), so cos(x/2) > sin(x/2) > 0. Both brackets are positive, so

√(1 + sin x) = cos(x/2) + sin(x/2) and √(1 − sin x) = cos(x/2) − sin(x/2).

Then

numerator = 2cos(x/2), denominator = 2sin(x/2), and the fraction = cot(x/2).

x/2 ∈ (0, π/8) ⊂ (0, π), the principal range of cot⁻¹, so LHS = cot⁻¹(cot(x/2)) = x/2 = RHS. **Hence proved.**

**10.** tan⁻¹[(√(1 + x) − √(1 − x))/(√(1 + x) + √(1 − x))] = π/4 − (1/2)cos⁻¹x, −1/√2 ≤ x ≤ 1 (Hint: put x = cos 2θ.)

*Solution.* Put x = cos 2θ, where 2θ = cos⁻¹x. Since −1/√2 ≤ x ≤ 1, 2θ ∈ [0, 3π/4], so **θ ∈ [0, 3π/8]**. Then

1 + x = 1 + cos 2θ = 2cos²θ and 1 − x = 1 − cos 2θ = 2sin²θ.

For θ ∈ [0, 3π/8], cos θ > 0 and sin θ ≥ 0, so √(1 + x) = √2 cos θ and √(1 − x) = √2 sin θ. The fraction becomes

(√2 cos θ − √2 sin θ)/(√2 cos θ + √2 sin θ) = (cos θ − sin θ)/(cos θ + sin θ) = (1 − tan θ)/(1 + tan θ) = tan(π/4 − θ).

Now θ ∈ [0, 3π/8] gives π/4 − θ ∈ [−π/8, π/4], inside (−π/2, π/2). So

LHS = tan⁻¹(tan(π/4 − θ)) = π/4 − θ = π/4 − (1/2)cos⁻¹x = RHS. **Hence proved.**

Solve the following equations (Questions 11–12).

**11.** 2tan⁻¹(cos x) = tan⁻¹(2cosec x)

*Solution.* cosec x must be defined, so sin x ≠ 0; then cos x ≠ ±1, so cos x ∈ (−1, 1). Let α = tan⁻¹(cos x). Then α ∈ (−π/4, π/4), so **2α ∈ (−π/2, π/2)**. The right side is also an angle in (−π/2, π/2). Two angles in (−π/2, π/2) are equal exactly when their tangents are equal, so the equation is equivalent to

tan 2α = 2cosec x.

Now tan 2α = 2tan α/(1 − tan²α) = 2cos x/(1 − cos²x) = 2cos x/sin²x. So

2cos x/sin²x = 2/sin x.

Multiply by sin²x/2 (sin x ≠ 0): cos x = sin x, that is, tan x = 1.

So x = π/4 (and in general x = nπ + π/4, n ∈ ℤ). Check at x = π/4: LHS = 2tan⁻¹(1/√2) and RHS = tan⁻¹(2√2); tan of LHS = (2/√2)/(1 − 1/2) = 2√2 ✓.

**Answer: x = π/4** (general solution x = nπ + π/4, n ∈ ℤ).

**12.** tan⁻¹((1 − x)/(1 + x)) = (1/2)tan⁻¹x, x > 0

*Solution.* Let x = tan θ, so θ = tan⁻¹x ∈ (0, π/2) because x > 0. Then

(1 − x)/(1 + x) = (1 − tan θ)/(1 + tan θ) = tan(π/4 − θ),

and π/4 − θ ∈ (−π/4, π/4), inside the principal range. So the left side is π/4 − θ, and the equation becomes

π/4 − θ = θ/2 ⇒ 3θ/2 = π/4 ⇒ θ = π/6.

So x = tan(π/6) = 1/√3. Check: (1 − 1/√3)/(1 + 1/√3) = (√3 − 1)/(√3 + 1) = 2 − √3 = tan(π/12), and (1/2)tan⁻¹(1/√3) = π/12 ✓.

**Answer: x = 1/√3**.

**13.** sin(tan⁻¹x), |x| < 1, is equal to
(A) x/√(1 − x²) (B) 1/√(1 − x²) (C) 1/√(1 + x²) (D) x/√(1 + x²)

*Solution.* Let θ = tan⁻¹x, so tan θ = x and θ ∈ (−π/2, π/2), where cos θ > 0. Then sec θ = √(1 + tan²θ) = √(1 + x²), so cos θ = 1/√(1 + x²) and

sin θ = tan θ × cos θ = x/√(1 + x²).

**Answer: (D)**.

**14.** If sin⁻¹(1 − x) − 2sin⁻¹x = π/2, then x is equal to
(A) 0, 1/2 (B) 1, 1/2 (C) 0 (D) 1/2

*Solution.* Rewrite: sin⁻¹(1 − x) = π/2 + 2sin⁻¹x. The left side is at most π/2, so π/2 + 2sin⁻¹x ≤ π/2, which needs sin⁻¹x ≤ 0, that is, x ≤ 0. Also 1 − x must lie in [−1, 1], so x ≥ 0. Hence x = 0.

Check: x = 0 gives sin⁻¹(1) − 0 = π/2 ✓. And x = 1/2 fails: sin⁻¹(1/2) − 2sin⁻¹(1/2) = −π/6 ≠ π/2. So 1/2 is not a solution.

**Answer: (C)**.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** Find the value of cos⁻¹(cos(5π/3)) + sin⁻¹(sin(5π/6)).

::: solve
Step: 5π/3 is not in [0, π]. cos(5π/3) = cos(2π − 5π/3) = cos(π/3), and π/3 ∈ [0, π], so cos⁻¹(cos(5π/3)) = π/3.
Step: 5π/6 is not in [−π/2, π/2]. sin(5π/6) = sin(π − 5π/6) = sin(π/6), and π/6 is in the range, so sin⁻¹(sin(5π/6)) = π/6.
Step: Add: π/3 + π/6 = π/2.
Answer: We cannot simply cancel, because 5π/3 lies outside [0, π], the principal range of cos⁻¹, and 5π/6 lies outside [−π/2, π/2], the principal range of sin⁻¹. Since cos(2π − θ) = cos θ, cos(5π/3) = cos(π/3), and π/3 ∈ [0, π], so the first term is π/3. Since sin(π − θ) = sin θ, sin(5π/6) = sin(π/6), and π/6 ∈ [−π/2, π/2], so the second term is π/6. Hence the required value is π/3 + π/6 = π/2.
:::

**Q2.** Find the domain of f(x) = sin⁻¹(x² − 4).

::: solve
Step: sin⁻¹t is defined only for −1 ≤ t ≤ 1, so we need −1 ≤ x² − 4 ≤ 1.
Step: Add 4: 3 ≤ x² ≤ 5.
Step: x² ≥ 3 gives x ≤ −√3 or x ≥ √3; x² ≤ 5 gives −√5 ≤ x ≤ √5.
Step: Combine both conditions: x ∈ [−√5, −√3] ∪ [√3, √5].
Answer: The domain of sin⁻¹ is [−1, 1], so f(x) = sin⁻¹(x² − 4) is defined exactly when −1 ≤ x² − 4 ≤ 1. Adding 4 throughout gives 3 ≤ x² ≤ 5. The condition x² ≥ 3 means |x| ≥ √3, and x² ≤ 5 means |x| ≤ √5. So √3 ≤ |x| ≤ √5, and the domain of f is [−√5, −√3] ∪ [√3, √5].
:::

### Long answer question (5 marks)

**Q3.** (a) Show that tan⁻¹(cos x/(1 + sin x)) = π/4 − x/2 for −π/2 < x < 3π/2. (b) Hence find tan⁻¹(cos(π/3)/(1 + sin(π/3))). (c) Explain why the result in (a) fails at x = 2π.

::: solve
Step: Write cos x = (cos(x/2) − sin(x/2))(cos(x/2) + sin(x/2)) and 1 + sin x = (cos(x/2) + sin(x/2))².
Step: Cancel the common factor: the fraction = (cos(x/2) − sin(x/2))/(cos(x/2) + sin(x/2)) = tan(π/4 − x/2).
Step: For −π/2 < x < 3π/2, x/2 ∈ (−π/4, 3π/4), so π/4 − x/2 ∈ (−π/2, π/2); hence tan⁻¹ cancels.
Step: At x = π/3: π/4 − π/6 = π/12.
Step: At x = 2π the fraction is 1/1 = 1, so tan⁻¹ gives π/4, but π/4 − π = −3π/4 is outside the principal range.
Answer: (a) Using half-angle forms, cos x = cos²(x/2) − sin²(x/2) = (cos(x/2) − sin(x/2))(cos(x/2) + sin(x/2)) and 1 + sin x = cos²(x/2) + sin²(x/2) + 2 sin(x/2) cos(x/2) = (cos(x/2) + sin(x/2))². In the given interval 1 + sin x ≠ 0, so the common factor cos(x/2) + sin(x/2) is not zero and can be cancelled, giving cos x/(1 + sin x) = (cos(x/2) − sin(x/2))/(cos(x/2) + sin(x/2)).
Answer: Using cos A − sin A = √2 cos(A + π/4) and cos A + sin A = √2 sin(A + π/4), this equals cot(x/2 + π/4) = tan(π/4 − x/2). For −π/2 < x < 3π/2 we have −π/4 < x/2 < 3π/4, so −π/2 < π/4 − x/2 < π/2, which is the principal range of tan⁻¹. Therefore tan⁻¹(cos x/(1 + sin x)) = π/4 − x/2. (b) Putting x = π/3, which lies in the interval, the value is π/4 − π/6 = π/12.
Answer: (c) At x = 2π, cos x = 1 and sin x = 0, so the expression is tan⁻¹(1) = π/4. The formula would give π/4 − π = −3π/4, which is not in (−π/2, π/2) and so can never be a principal value of tan⁻¹. The identity tan(π/4 − x/2) still holds, but cancelling tan⁻¹ with tan is allowed only when the angle lies in the principal range. This is why every such simplification must state the interval of x.
:::

## Practice questions

1. (1 mark) Find the principal value of cos⁻¹(−√3/2).
2. (1 mark) Write the range of the principal value branch of sec⁻¹x.
3. (2 marks) Find the value of sin⁻¹(−√3/2) + cos⁻¹(−1/2).
4. (2 marks) Find the value of tan⁻¹(tan(9π/8)).
5. (2 marks) Find the domain of cos⁻¹(2x − 3).
6. (3 marks) Find the value of tan(2tan⁻¹(1/5)).
7. (3 marks) Write tan⁻¹(x/√(1 − x²)), |x| < 1, in the simplest form.
8. (5 marks) Prove that cot⁻¹(√(1 + x²) − x) = π/2 − (1/2)cot⁻¹x for every real x.
9. (5 marks) Sketch the graph of y = cos⁻¹x. State its domain and range, find where it meets the axes, and use the graph to explain why cos⁻¹(−x) = π − cos⁻¹x.
10. (Case-based, 4 marks) A 20 m tall mobile tower stands on level ground. A person standing x metres from its foot sees the top at an angle of elevation θ, so that θ = tan⁻¹(20/x).
(a) Find θ when x = 20√3 m. (1)
(b) Find θ when x = 20 m. (1)
(c) As x takes all positive values, in which interval does θ lie? (1)
(d) Find the principal value of tan⁻¹(−1) and say why it cannot be an angle of elevation here. (1)

### Answers

1. cos y = −√3/2 with y ∈ [0, π]: y = π − π/6 = **5π/6**.
2. **[0, π] − {π/2}**.
3. sin⁻¹(−√3/2) = −π/3 and cos⁻¹(−1/2) = 2π/3. Sum = **π/3**.
4. 9π/8 is not in (−π/2, π/2); tan(9π/8) = tan(9π/8 − π) = tan(π/8), and π/8 is in the range. Value = **π/8**.
5. Need −1 ≤ 2x − 3 ≤ 1, so 2 ≤ 2x ≤ 4, that is **1 ≤ x ≤ 2**, or [1, 2].
6. Let θ = tan⁻¹(1/5). tan 2θ = (2/5)/(1 − 1/25) = (2/5)(25/24) = **5/12**.
7. Let x = sin θ, θ ∈ (−π/2, π/2), cos θ > 0: x/√(1 − x²) = sin θ/cos θ = tan θ, so the expression is θ = **sin⁻¹x**.
8. Let x = cot θ, θ = cot⁻¹x ∈ (0, π), where sin θ > 0. Then √(1 + x²) = cosec θ, and √(1 + x²) − x = (1 − cos θ)/sin θ = tan(θ/2) = cot(π/2 − θ/2). Since θ/2 ∈ (0, π/2), π/2 − θ/2 ∈ (0, π/2) ⊂ (0, π), so cot⁻¹(√(1 + x²) − x) = **π/2 − θ/2 = π/2 − (1/2)cot⁻¹x**.
9. The graph falls from (−1, π) through (0, π/2) to (1, 0) (see the cos⁻¹ graph in Section 2.2). **Domain [−1, 1], range [0, π]**. It meets the y-axis at **(0, π/2)** and the x-axis at **(1, 0)**. The graph is symmetric about the point (0, π/2): the point at −x is as far above π/2 as the point at x is below it, so cos⁻¹(−x) − π/2 = π/2 − cos⁻¹x, that is, **cos⁻¹(−x) = π − cos⁻¹x**.
10. (a) tan θ = 20/(20√3) = 1/√3, so **θ = π/6** (30°). (b) tan θ = 1, so **θ = π/4** (45°). (c) 20/x takes every positive value, so θ = tan⁻¹(20/x) takes every value in **(0, π/2)**. (d) tan⁻¹(−1) = **−π/4**. An angle of elevation of a point above the eye is positive, and here 20/x > 0, so θ is always between 0 and π/2; a negative angle cannot occur.
