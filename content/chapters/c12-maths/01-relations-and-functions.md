---
title: Relations and Functions
chapter: 1
summary: Empty and universal relations, reflexive, symmetric and transitive relations, equivalence relations and equivalence classes, one-one (injective), onto (surjective) and bijective functions, the special behaviour of functions on finite sets, composition of functions and invertible functions, and counting relations and functions on small sets. NCERT Class 12 Mathematics, Chapter 1, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Mathematics Part I, Class 12, Chapter 1, current rationalised book), in book order:

- ✅ 1.1 Introduction · relation from A to B as a subset of A × B · function as a special relation · domain, codomain and range (recap of Class XI)
- ✅ 1.2 Types of Relations · empty relation and universal relation (trivial relations) · Example 1 · remark on the notation a R b · reflexive, symmetric and transitive relations · equivalence relation · Examples 2–5 · equivalence classes and partitions (even/odd integers; ℤ split by remainders on division by 3) · Example 6
- ✅ 1.3 Types of Functions · arrow diagrams of four functions · one-one (injective) and many-one functions · onto (surjective) functions · remark: onto ⇔ range = codomain · one-one and onto (bijective) functions · Examples 7–14 · remark: for a finite set, one-one ⇔ onto
- ✅ 1.4 Composition of Functions and Invertible Function · definition of gof · Examples 15–16 · invertible function and its inverse f⁻¹ · f is invertible ⇔ f is one-one and onto · Example 17
- ✅ Miscellaneous Examples 18–26
- ✅ Summary · Historical Note
- ✅ All NCERT exercise questions solved (Exercise 1.1, Exercise 1.2, Miscellaneous Exercise on Chapter 1)

> **CBSE 2026-27:** This chapter and Chapter 2 together make up **Unit I Relations and Functions (8 marks)**. The syllabus for this chapter is: **types of relations** (reflexive, symmetric, transitive and equivalence relations) and **one-one and onto functions**. Section 1.4 (composition of functions and invertible functions) is still printed in the rationalised book, with Examples 15–17 but **no exercise**. It is not named in the CBSE 2026-27 syllabus, so read it to understand the ideas, but it is not examined on its own. **Binary operations** (old Section 1.5) and the old Exercises 1.3 and 1.4 were **removed** in the 2023 rationalisation.

## 1.1 Introduction

In everyday language a **relation** is a link between two things: "is the brother of", "is a student of", "is taller than", "lives in the same town as". In mathematics we meet links such as "is less than", "is parallel to", "is a subset of", "is congruent to" and "divides".

All of these have the same shape: we have two sets, and some objects of the first set are linked to some objects of the second. We record the link by listing the **ordered pairs** (a, b) in which a is linked to b. This gives the mathematical meaning:

**Relation.** A relation R from a set A to a set B is any subset of the Cartesian product A × B. If (a, b) ∈ R we say "a is related to b". A relation **from A to A** is called a **relation in (or on) A**; it is a subset of A × A.

The subset is chosen by some rule that connects the first entry of a pair with the second, but mathematically *any* subset of A × B counts as a relation. The rule does not need to have a meaning in real life.

**Function.** A function f from A to B is a special relation from A to B in which **every element of A** is related to **exactly one element of B**. We write f : A → B, and f(a) for the element of B linked to a.

- **A** is the **domain** of f, **B** is the **codomain**.
- The **range** of f is the set of all images {f(a) : a ∈ A}. It is a subset of the codomain.

In Class XI you met relations and functions, their domains and ranges, and graphs of real functions. In this chapter we sort relations into types (reflexive, symmetric, transitive, equivalence), sort functions into types (one-one, onto, bijective), and then look at how two functions can be combined (composition) and when a function can be "undone" (inverse).

## 1.2 Types of Relations

Throughout this section R is a relation in a set A, that is, R ⊂ A × A.

### Empty and universal relations

**Definition 1 (empty relation).** R is the **empty relation** if no element of A is related to any element of A, that is, **R = ∅** ⊂ A × A.

**Definition 2 (universal relation).** R is the **universal relation** if every element of A is related to every element of A, that is, **R = A × A**.

These two extreme cases are called **trivial relations**. They are the smallest and the largest relations possible in A.

**Example 1.** Let A be the set of all students of a boys' school. Show that the relation R = {(a, b) : a is a sister of b} is empty, and that R′ = {(a, b) : the heights of a and b differ by less than 3 metres} is universal.

*Solution.* Every student of the school is a boy, so no student can be the sister of any student. Hence no pair (a, b) belongs to R, and **R = ∅, the empty relation**.

No two school students can have heights that differ by 3 m or more (no human is anywhere near 3 m taller than another). So every pair (a, b) ∈ A × A satisfies the condition, and **R′ = A × A, the universal relation**.

> **Remark (notation):** Instead of writing (a, b) ∈ R we often write **a R b**, read "a is related to b". Relations can be described in roster form (listing pairs) or in set-builder form. For example, the relation in {1, 2, 3, 4} given by R = {(a, b) : b = a + 1} is {(1, 2), (2, 3), (3, 4)} in roster form, and we may also say "a R b if and only if b = a + 1".

### Reflexive, symmetric and transitive relations

**Definition 3.** A relation R in a set A is called

(i) **reflexive** if (a, a) ∈ R for **every** a ∈ A;

(ii) **symmetric** if (a₁, a₂) ∈ R implies (a₂, a₁) ∈ R, for all a₁, a₂ ∈ A;

(iii) **transitive** if (a₁, a₂) ∈ R and (a₂, a₃) ∈ R together imply (a₁, a₃) ∈ R, for all a₁, a₂, a₃ ∈ A.

In words: reflexive means "every element is related to itself"; symmetric means "if a is related to b, then b is related to a"; transitive means "if a is related to b and b to c, then a is related to c".

**Definition 4 (equivalence relation).** A relation R in A is an **equivalence relation** if it is reflexive, symmetric **and** transitive.

**How to test a relation:**

| Property | To prove it | To disprove it |
|---|---|---|
| Reflexive | show (a, a) ∈ R for an arbitrary a ∈ A | find one a with (a, a) ∉ R |
| Symmetric | assume (a, b) ∈ R, deduce (b, a) ∈ R | find one pair (a, b) ∈ R with (b, a) ∉ R |
| Transitive | assume (a, b), (b, c) ∈ R, deduce (a, c) ∈ R | find (a, b), (b, c) ∈ R with (a, c) ∉ R |

A property that is a promise "if … then …" (symmetric, transitive) is automatically true when there is nothing to check. For example, if no two pairs of R fit together as (a, b), (b, c), then R is transitive (we say it is **vacuously** transitive).

**Example 2.** Let T be the set of all triangles in a plane, and R = {(T₁, T₂) : T₁ is congruent to T₂}. Show that R is an equivalence relation.

*Solution.*

- **Reflexive:** every triangle is congruent to itself, so (T, T) ∈ R for every T ∈ T.
- **Symmetric:** if T₁ ≅ T₂ then T₂ ≅ T₁. So (T₁, T₂) ∈ R ⇒ (T₂, T₁) ∈ R.
- **Transitive:** if T₁ ≅ T₂ and T₂ ≅ T₃, then T₁ ≅ T₃. So (T₁, T₂), (T₂, T₃) ∈ R ⇒ (T₁, T₃) ∈ R.

Hence **R is an equivalence relation**.

**Example 3.** Let L be the set of all lines in a plane and R = {(L₁, L₂) : L₁ is perpendicular to L₂}. Show that R is symmetric but neither reflexive nor transitive.

*Solution.*

- **Not reflexive:** no line is perpendicular to itself, so (L, L) ∉ R for any L.
- **Symmetric:** if L₁ ⊥ L₂ then L₂ ⊥ L₁, so (L₁, L₂) ∈ R ⇒ (L₂, L₁) ∈ R.
- **Not transitive:** take L₁ ⊥ L₂ and L₂ ⊥ L₃. Two lines perpendicular to the same line are parallel, so L₁ ∥ L₃, and L₁ is **not** perpendicular to L₃. So (L₁, L₂), (L₂, L₃) ∈ R but (L₁, L₃) ∉ R.

**R is symmetric, but neither reflexive nor transitive.**

**Example 4.** Show that the relation R = {(1, 1), (2, 2), (3, 3), (1, 2), (2, 3)} in the set {1, 2, 3} is reflexive, but neither symmetric nor transitive.

*Solution.*

- **Reflexive:** (1, 1), (2, 2), (3, 3) all belong to R.
- **Not symmetric:** (1, 2) ∈ R but (2, 1) ∉ R.
- **Not transitive:** (1, 2) ∈ R and (2, 3) ∈ R, but (1, 3) ∉ R.

**Example 5.** Show that the relation R in the set ℤ of integers given by R = {(a, b) : 2 divides a − b} is an equivalence relation.

*Solution.*

- **Reflexive:** for every integer a, a − a = 0 and 2 divides 0. So (a, a) ∈ R.
- **Symmetric:** if 2 divides a − b, then a − b = 2k for some integer k. Then b − a = 2(−k), so 2 divides b − a. Hence (a, b) ∈ R ⇒ (b, a) ∈ R.
- **Transitive:** if 2 divides a − b and b − c, say a − b = 2k and b − c = 2m, then a − c = (a − b) + (b − c) = 2(k + m), so 2 divides a − c. Hence (a, b), (b, c) ∈ R ⇒ (a, c) ∈ R.

So **R is an equivalence relation** in ℤ.

### Equivalence classes

Look again at Example 5. Two integers are related exactly when their difference is even:

- every **even** integer is related to 0 (since even − 0 is even), and all even integers are related to each other;
- every **odd** integer is related to 1, and all odd integers are related to each other;
- no even integer is related to any odd integer (even − odd is odd).

Let E be the set of even integers and O the set of odd integers. Then E and O are **disjoint**, **E ∪ O = ℤ**, every two elements inside E are related, every two elements inside O are related, and no element of E is related to an element of O. We call E the **equivalence class containing 0**, written **[0]**, and O the equivalence class containing 1, written **[1]**. Note that [0] = [2] = [−4] = E and [1] = [3] = [−5] = O: a class can be named by **any** of its members. There are only two distinct classes, [0] ≠ [1].

**The general fact.** For **any** equivalence relation R in a set X, the set X splits into pieces Aᵢ (called a **partition** of X) such that:

1. all elements of a piece Aᵢ are related to each other;
2. no element of Aᵢ is related to any element of a different piece Aⱼ (i ≠ j);
3. the pieces are pairwise disjoint (Aᵢ ∩ Aⱼ = ∅ for i ≠ j) and their union is X.

These pieces are the **equivalence classes**. The class of an element a is **[a] = {x ∈ X : x R a}**: everything related to a.

**The converse is also true.** Start from any partition of a set into disjoint pieces and say "a R b if a and b are in the same piece". This R is always an equivalence relation, and its classes are exactly the pieces.

For example, split ℤ into three disjoint subsets:

A₁ = {x ∈ ℤ : x is a multiple of 3} = {…, −6, −3, 0, 3, 6, …}

A₂ = {x ∈ ℤ : x − 1 is a multiple of 3} = {…, −5, −2, 1, 4, 7, …}

A₃ = {x ∈ ℤ : x − 2 is a multiple of 3} = {…, −4, −1, 2, 5, 8, …}

Define R = {(a, b) : 3 divides a − b} in ℤ. Exactly as in Example 5 (with 3 in place of 2), R is an equivalence relation. Two integers are related exactly when they leave the same remainder on division by 3, so the classes are **[0] = A₁, [1] = A₂, [2] = A₃**, and these three are the only classes.

![The integers split into three equivalence classes [0], [1] and [2] by the relation "3 divides a − b": the classes are the integers leaving remainder 0, 1 and 2 on division by 3](diagrams/c12-maths/ch01-equivalence-classes.svg)

**Example 6.** Let R be the relation in A = {1, 2, 3, 4, 5, 6, 7} given by R = {(a, b) : a and b are both odd or both even}. Show that R is an equivalence relation. Further, show that all elements of {1, 3, 5, 7} are related to each other, all elements of {2, 4, 6} are related to each other, but no element of {1, 3, 5, 7} is related to any element of {2, 4, 6}.

*Solution.*

- **Reflexive:** any a is either odd or even, and a has the same parity as itself, so (a, a) ∈ R.
- **Symmetric:** if a and b are both odd or both even, then so are b and a. So (a, b) ∈ R ⇒ (b, a) ∈ R.
- **Transitive:** if (a, b) ∈ R and (b, c) ∈ R, then a has the same parity as b, and b the same parity as c, so a has the same parity as c. Hence (a, c) ∈ R.

So **R is an equivalence relation**.

Any two elements of {1, 3, 5, 7} are both odd, so they are related. Any two elements of {2, 4, 6} are both even, so they are related. An element of {1, 3, 5, 7} is odd and an element of {2, 4, 6} is even, so they are never related. In the language of classes: **[1] = {1, 3, 5, 7}** and **[2] = {2, 4, 6}**, and these two classes partition A.

## 1.3 Types of Functions

You already know functions such as the identity function, constant functions, polynomial functions, rational functions, the modulus function, the signum function and the greatest integer function, together with their graphs. Now we sort functions by **how their arrows land in the codomain**.

Consider the four functions shown below, each drawn as an arrow diagram (domain on the left, codomain on the right):

![Four arrow diagrams: (i) f₁ from {1, 2, 3} to {a, b, c, d} with different images and d unused (one-one, not onto); (ii) f₂ sends 1 and 2 to a (many-one, not onto); (iii) f₃ from {1, 2, 3, 4} onto {a, b, c} with 3 and 4 both going to c (onto, not one-one); (iv) f₄ pairs 1, 2, 3 with a, b, c (one-one and onto)](diagrams/c12-maths/ch01-types-of-functions.svg)

- In f₁, **different elements have different images**, but d receives no arrow.
- In f₂, two different elements (1 and 2) have the **same** image a, and c receives no arrow.
- In f₃, **every element of the codomain receives an arrow**, but 3 and 4 share the image c.
- In f₄, different elements have different images **and** every element of the codomain receives an arrow.

These observations give the following definitions.

**Definition 5 (one-one).** A function f : X → Y is **one-one** (or **injective**) if different elements of X have different images under f. Equivalently, for all x₁, x₂ ∈ X:

**f(x₁) = f(x₂) ⇒ x₁ = x₂**.

A function that is not one-one is called **many-one** (some element of Y is the image of two or more elements of X). In the diagrams, f₁ and f₄ are one-one, while f₂ and f₃ are many-one.

**Definition 6 (onto).** A function f : X → Y is **onto** (or **surjective**) if every element of Y is the image of some element of X: for every y ∈ Y there is an x ∈ X with **f(x) = y**. In the diagrams, f₃ and f₄ are onto, while f₁ and f₂ are not.

> **Remark:** f : X → Y is onto **if and only if the range of f equals the codomain Y**. (The range is always inside Y; onto means it fills all of Y.)

**Definition 7 (bijective).** A function f : X → Y is **one-one and onto** (or **bijective**) if it is both one-one and onto. In the diagrams, only f₄ is bijective.

**How to prove the two properties for a real function:**

- **One-one:** assume f(x₁) = f(x₂), do algebra, and arrive at x₁ = x₂. To **disprove**, find two different inputs with the same output.
- **Onto:** take an arbitrary y in the codomain, **solve f(x) = y for x**, and check that this x lies in the domain. To **disprove**, find one y in the codomain that is never an output.
- On a graph: f is one-one if no horizontal line meets the graph more than once; f : ℝ → ℝ is onto if every horizontal line meets the graph at least once.

**Example 7.** Let A be the set of all 50 students of Class X in a school, and let f : A → ℕ be given by f(x) = roll number of the student x. Show that f is one-one but not onto.

*Solution.* Two different students of a class never have the same roll number, so different elements of A have different images: **f is one-one**.

The 50 roll numbers form a set of only 50 natural numbers, while ℕ is infinite. For instance, if the roll numbers are 1 to 50, then 51 is not the roll number of any student. So some elements of the codomain ℕ have no pre-image, and **f is not onto**.

**Example 8.** Show that f : ℕ → ℕ, f(x) = 2x, is one-one but not onto.

*Solution.* **One-one:** f(x₁) = f(x₂) ⇒ 2x₁ = 2x₂ ⇒ x₁ = x₂.

**Not onto:** for 1 ∈ ℕ, the equation 2x = 1 gives x = 1/2 ∉ ℕ. So 1 has no pre-image in ℕ. (In fact, no odd number is an image.)

**Example 9.** Prove that f : ℝ → ℝ, f(x) = 2x, is one-one and onto.

*Solution.* **One-one:** f(x₁) = f(x₂) ⇒ 2x₁ = 2x₂ ⇒ x₁ = x₂.

**Onto:** take any y ∈ ℝ. Then x = y/2 is a real number and f(y/2) = 2 × (y/2) = y. So every real number is an image.

Hence **f is bijective**. Compare with Example 8: the same rule 2x is onto on ℝ but not on ℕ, because y/2 is always real but not always natural. **Whether a function is onto depends on the domain and codomain, not only on the formula.**

![Left: the line y = 2x, which every horizontal line meets exactly once, so 2x is one-one and onto on ℝ. Right: the parabola y = x², which the line y = 1 meets twice (at x = −1 and x = 1) and the line y = −2 never meets, so x² on ℝ is neither one-one nor onto](diagrams/c12-maths/ch01-graphs-2x-and-x-squared.svg)

**Example 10.** Show that f : ℕ → ℕ given by f(1) = f(2) = 1 and f(x) = x − 1 for every x > 2 is onto but not one-one.

*Solution.* **Not one-one:** f(1) = 1 = f(2), but 1 ≠ 2.

**Onto:** take any y ∈ ℕ. Then y + 1 ≥ 2.

- If y = 1: f(2) = 1 = y (also f(1) = 1).
- If y ≥ 2: y + 1 > 2, so f(y + 1) = (y + 1) − 1 = y.

So every natural number y is an image, and **f is onto**.

**Example 11.** Show that f : ℝ → ℝ, f(x) = x², is neither one-one nor onto.

*Solution.* **Not one-one:** f(−1) = 1 = f(1), but −1 ≠ 1.

**Not onto:** −2 ∈ ℝ, but x² = −2 has no real solution (a square is never negative). So −2 has no pre-image. (See the graph above.)

**Example 12.** Show that f : ℕ → ℕ given by f(x) = x + 1 if x is odd, and f(x) = x − 1 if x is even, is both one-one and onto.

*Solution.* Note that f sends an odd number to the next (even) number, and an even number to the previous (odd) number: f(1) = 2, f(2) = 1, f(3) = 4, f(4) = 3, and so on. So f swaps 1 ↔ 2, 3 ↔ 4, 5 ↔ 6, ….

**One-one:** suppose f(x₁) = f(x₂).

- Both odd: x₁ + 1 = x₂ + 1 ⇒ x₁ = x₂.
- Both even: x₁ − 1 = x₂ − 1 ⇒ x₁ = x₂.
- One odd, one even (say x₁ odd, x₂ even): then f(x₁) = x₁ + 1 is even and f(x₂) = x₂ − 1 is odd, so they cannot be equal. This case never happens.

Hence f(x₁) = f(x₂) ⇒ x₁ = x₂.

**Onto:** take any r ∈ ℕ.

- If r is odd, then r + 1 is even and f(r + 1) = (r + 1) − 1 = r.
- If r is even, then r − 1 is odd and r − 1 ≥ 1, so r − 1 ∈ ℕ and f(r − 1) = (r − 1) + 1 = r.

So every r has a pre-image. **f is one-one and onto.**

**Example 13.** Show that an onto function f : {1, 2, 3} → {1, 2, 3} is always one-one.

*Solution.* Suppose f is onto but **not** one-one. Then two different elements, say 1 and 2, have the same image. Then the set of images {f(1), f(2), f(3)} has at most **two** different elements. But the codomain {1, 2, 3} has three elements, so at least one of them is not an image, and f is not onto. This contradicts our assumption. Hence **f must be one-one**.

**Example 14.** Show that a one-one function f : {1, 2, 3} → {1, 2, 3} must be onto.

*Solution.* Since f is one-one, f(1), f(2), f(3) are three **different** elements of {1, 2, 3}. The codomain has only three elements, so f(1), f(2), f(3) use up all of them. Every element of the codomain is an image, so **f is onto**.

> **Remark (finite sets):** Examples 13 and 14 work for any finite set. **If X is a finite set, a function f : X → X is one-one if and only if it is onto.** This fails for infinite sets: f(x) = 2x on ℕ (Example 8) is one-one but not onto, and the function of Example 10 on ℕ is onto but not one-one.

## 1.4 Composition of Functions and Invertible Function

*(In the rationalised book but not in the CBSE 2026-27 syllabus; there is no exercise on it.)*

Often the output of one function is fed into another. For instance, a student's roll number might be turned into a code, and the code turned into a locker number. Doing the two steps one after the other gives a single new function.

**Definition 8 (composition).** Let f : A → B and g : B → C be two functions. The **composition** of f and g, written **gof** (read "g circle f" or "g of f"), is the function from A to C defined by

**(gof)(x) = g(f(x)) for all x ∈ A**.

First apply f, then apply g to the result. For gof to be defined, the outputs of f must lie in the domain of g (here the codomain of f equals the domain of g).

**Example 15.** Let f : {2, 3, 4, 5} → {3, 4, 5, 9} and g : {3, 4, 5, 9} → {7, 11, 15} be given by f(2) = 3, f(3) = 4, f(4) = f(5) = 5 and g(3) = g(4) = 7, g(5) = g(9) = 11. Find gof.

*Solution.*

![Arrow diagram of Example 15: f sends 2, 3, 4, 5 in A to 3, 4, 5, 5 in B, and g sends 3, 4, 5, 9 in B to 7, 7, 11, 11 in C, so gof sends 2, 3, 4, 5 to 7, 7, 11, 11](diagrams/c12-maths/ch01-composition-gof.svg)

gof(2) = g(f(2)) = g(3) = 7

gof(3) = g(f(3)) = g(4) = 7

gof(4) = g(f(4)) = g(5) = 11

gof(5) = g(f(5)) = g(5) = 11

So **gof = {(2, 7), (3, 7), (4, 11), (5, 11)}**, a function from {2, 3, 4, 5} to {7, 11, 15}.

**Example 16.** If f : ℝ → ℝ and g : ℝ → ℝ are given by f(x) = cos x and g(x) = 3x², show that gof ≠ fog.

*Solution.* (gof)(x) = g(f(x)) = g(cos x) = **3cos²x**.

(fog)(x) = f(g(x)) = f(3x²) = **cos(3x²)**.

These are different functions: for example, at x = 0, gof(0) = 3cos²0 = 3, while fog(0) = cos 0 = 1. Hence **gof ≠ fog**. Composition of functions is **not commutative**: the order matters.

### Invertible functions

A function f : X → Y can be "undone" if there is a function g : Y → X that sends each output back to the input it came from.

**Definition 9 (invertible function).** A function f : X → Y is **invertible** if there is a function g : Y → X such that

**gof = I_X and fog = I_Y**,

where I_X(x) = x for all x ∈ X and I_Y(y) = y for all y ∈ Y are the identity functions. The function g is called the **inverse** of f and is written **f⁻¹**.

So f⁻¹(f(x)) = x for every x ∈ X, and f(f⁻¹(y)) = y for every y ∈ Y.

**Key fact.** **f is invertible if and only if f is one-one and onto.**

The idea: to send each y back to a single x, every y must come from **some** x (onto) and from **only one** x (one-one). The fact is useful in practice: to show that f is invertible we may simply prove that f is bijective, without actually finding f⁻¹. (Its full proof is beyond the scope of the book.)

**Example 17.** Let Y = {y ∈ ℕ : y = 4x + 3 for some x ∈ ℕ} = {7, 11, 15, …}, and let f : ℕ → Y be given by f(x) = 4x + 3. Show that f is invertible and find its inverse.

*Solution.* Take any y ∈ Y. Then y = 4x + 3 for some x ∈ ℕ, so x = (y − 3)/4. Define g : Y → ℕ by

**g(y) = (y − 3)/4**.

(For y ∈ Y, (y − 3)/4 is the natural number x with y = 4x + 3, so g really maps Y into ℕ.) Now check both compositions:

(gof)(x) = g(4x + 3) = ((4x + 3) − 3)/4 = 4x/4 = x, for every x ∈ ℕ, so gof = I_ℕ.

(fog)(y) = f((y − 3)/4) = 4 × (y − 3)/4 + 3 = y − 3 + 3 = y, for every y ∈ Y, so fog = I_Y.

Hence **f is invertible** and **f⁻¹(y) = (y − 3)/4**.

## Miscellaneous Examples

**Example 18.** If R₁ and R₂ are equivalence relations in a set A, show that R₁ ∩ R₂ is also an equivalence relation.

*Solution.* Let R = R₁ ∩ R₂. A pair belongs to R exactly when it belongs to both R₁ and R₂.

- **Reflexive:** for every a ∈ A, (a, a) ∈ R₁ and (a, a) ∈ R₂ (both are reflexive). So (a, a) ∈ R.
- **Symmetric:** if (a, b) ∈ R, then (a, b) ∈ R₁ and (a, b) ∈ R₂. Since both are symmetric, (b, a) ∈ R₁ and (b, a) ∈ R₂, so (b, a) ∈ R.
- **Transitive:** if (a, b), (b, c) ∈ R, then both pairs are in R₁, so (a, c) ∈ R₁ (R₁ is transitive); both pairs are in R₂, so (a, c) ∈ R₂. Hence (a, c) ∈ R.

So **R₁ ∩ R₂ is an equivalence relation**.

**Example 19.** Let R be the relation on the set of ordered pairs of positive integers given by (x, y) R (u, v) if and only if xv = yu. Show that R is an equivalence relation.

*Solution.* (Think of (x, y) as the fraction x/y: two pairs are related when the fractions are equal.)

- **Reflexive:** xy = yx, so (x, y) R (x, y).
- **Symmetric:** if (x, y) R (u, v), then xv = yu, so uy = vx, which says (u, v) R (x, y).
- **Transitive:** suppose (x, y) R (u, v) and (u, v) R (a, b). Then xv = yu and ub = va. Multiply the two equations: xv × ub = yu × va. Since u and v are positive integers, uv ≠ 0, and cancelling uv gives **xb = ya**, so (x, y) R (a, b).

Hence **R is an equivalence relation**.

**Example 20.** Let X = {1, 2, 3, 4, 5, 6, 7, 8, 9}. Let R₁ = {(x, y) : x − y is divisible by 3} and R₂ = {(x, y) : {x, y} ⊂ {1, 4, 7} or {x, y} ⊂ {2, 5, 8} or {x, y} ⊂ {3, 6, 9}} be relations in X. Show that R₁ = R₂.

*Solution.* Sort the elements of X by their remainder on division by 3:

remainder 1: {1, 4, 7}; remainder 2: {2, 5, 8}; remainder 0: {3, 6, 9}.

x − y is divisible by 3 **exactly when x and y leave the same remainder** on division by 3, that is, exactly when x and y lie in the same one of these three sets. That is precisely the condition for (x, y) ∈ R₂. So (x, y) ∈ R₁ ⇔ (x, y) ∈ R₂, and **R₁ = R₂**. (The three sets are the equivalence classes of R₁.)

**Example 21.** Let f : X → Y be a function. Define a relation R in X by R = {(a, b) : f(a) = f(b)}. Examine whether R is an equivalence relation.

*Solution.*

- **Reflexive:** f(a) = f(a) for every a ∈ X, so (a, a) ∈ R.
- **Symmetric:** if f(a) = f(b) then f(b) = f(a), so (a, b) ∈ R ⇒ (b, a) ∈ R.
- **Transitive:** if f(a) = f(b) and f(b) = f(c), then f(a) = f(c), so (a, b), (b, c) ∈ R ⇒ (a, c) ∈ R.

Hence **R is an equivalence relation**. (Its classes are the sets of elements sharing the same image.)

**Example 22.** Find the number of all one-one functions from the set A = {1, 2, 3} to itself.

*Solution.* A one-one function from {1, 2, 3} to itself is the same as an arrangement (permutation) of the symbols 1, 2, 3: f(1) can be chosen in 3 ways, then f(2) in 2 ways (it must differ from f(1)), then f(3) in 1 way. Total = 3 × 2 × 1 = 3! = **6**.

**Example 23.** Let A = {1, 2, 3}. Show that the number of relations containing (1, 2) and (2, 3) that are reflexive and transitive but not symmetric is three.

*Solution.* **Smallest such relation.** To be reflexive, R must contain (1, 1), (2, 2), (3, 3). It contains (1, 2) and (2, 3), so for transitivity it must contain (1, 3). So

R₁ = {(1, 1), (2, 2), (3, 3), (1, 2), (2, 3), (1, 3)}.

R₁ is reflexive and transitive (every chain (a, b), (b, c) gives a pair already in R₁), and it is not symmetric since (2, 1) ∉ R₁.

**Adding more pairs.** The only pairs of A × A not yet in R₁ are (2, 1), (3, 2) and (3, 1).

- **Add (2, 1):** R₂ = R₁ ∪ {(2, 1)}. Check new chains: (2, 1), (1, 2) → (2, 2) ✓; (2, 1), (1, 3) → (2, 3) ✓; (1, 2), (2, 1) → (1, 1) ✓. So R₂ is transitive. It is not symmetric since (2, 3) ∈ R₂ but (3, 2) ∉ R₂. ✓
- **Add (3, 2):** R₃ = R₁ ∪ {(3, 2)}. New chains: (3, 2), (2, 3) → (3, 3) ✓; (2, 3), (3, 2) → (2, 2) ✓; (1, 3), (3, 2) → (1, 2) ✓. So R₃ is transitive, and it is not symmetric since (1, 2) ∈ R₃ but (2, 1) ∉ R₃. ✓
- **Add (3, 1):** then (3, 1), (1, 2) forces (3, 2), and (2, 3), (3, 1) forces (2, 1). We end up with all nine pairs, which is the universal relation, and that is symmetric. ✗
- **Add (2, 1) and (3, 2) together:** then (3, 2), (2, 1) forces (3, 1), again giving the universal relation. ✗

So exactly **three** relations qualify: R₁, R₂ and R₃.

**Example 24.** Show that the number of equivalence relations in the set {1, 2, 3} containing (1, 2) and (2, 1) is two.

*Solution.* The smallest equivalence relation containing (1, 2) and (2, 1) needs the reflexive pairs too:

R₁ = {(1, 1), (2, 2), (3, 3), (1, 2), (2, 1)}.

It is reflexive, symmetric and transitive (its classes are {1, 2} and {3}).

The pairs left are (2, 3), (3, 2), (1, 3), (3, 1). If we add any one of them, say (2, 3), symmetry forces (3, 2), and transitivity then forces (1, 3) (from (1, 2), (2, 3)) and (3, 1). So adding anything leads to the universal relation R₂ = A × A, which is an equivalence relation.

Hence there are exactly **two** such equivalence relations: R₁ and the universal relation.

**Example 25.** Consider the identity function I_ℕ : ℕ → ℕ, I_ℕ(x) = x. Show that although I_ℕ is onto, the function I_ℕ + I_ℕ : ℕ → ℕ, defined by (I_ℕ + I_ℕ)(x) = I_ℕ(x) + I_ℕ(x) = 2x, is not onto.

*Solution.* I_ℕ is onto: every y ∈ ℕ is the image of itself.

(I_ℕ + I_ℕ)(x) = 2x. Take 3 ∈ ℕ: 2x = 3 gives x = 3/2 ∉ ℕ. So 3 has no pre-image in ℕ and **I_ℕ + I_ℕ is not onto**. (The sum of two onto functions need not be onto.)

**Example 26.** Consider f : [0, π/2] → ℝ, f(x) = sin x, and g : [0, π/2] → ℝ, g(x) = cos x. Show that f and g are one-one, but f + g is not one-one.

*Solution.* On [0, π/2], sin x is strictly **increasing** (from 0 to 1), so two different x give two different values of sin x; for x₁, x₂ ∈ [0, π/2], sin x₁ = sin x₂ ⇒ x₁ = x₂. So **f is one-one**.

On [0, π/2], cos x is strictly **decreasing** (from 1 to 0), so cos x₁ = cos x₂ ⇒ x₁ = x₂. So **g is one-one**.

Now (f + g)(x) = sin x + cos x. Then

(f + g)(0) = sin 0 + cos 0 = 0 + 1 = 1 and (f + g)(π/2) = sin(π/2) + cos(π/2) = 1 + 0 = 1.

Two different inputs 0 and π/2 give the same output, so **f + g is not one-one**. (The sum of two one-one functions need not be one-one.)

## Summary

- A **relation** R in a set A is a subset of A × A. The **empty relation** is ∅ and the **universal relation** is A × A.
- R is **reflexive** if (a, a) ∈ R for every a ∈ A; **symmetric** if (a, b) ∈ R ⇒ (b, a) ∈ R; **transitive** if (a, b) ∈ R and (b, c) ∈ R ⇒ (a, c) ∈ R.
- R is an **equivalence relation** if it is reflexive, symmetric and transitive.
- For a ∈ A, the **equivalence class [a]** is the set of all elements of A related to a. An equivalence relation splits A into disjoint classes whose union is A; conversely every partition comes from an equivalence relation.
- f : X → Y is **one-one (injective)** if f(x₁) = f(x₂) ⇒ x₁ = x₂; otherwise it is **many-one**.
- f : X → Y is **onto (surjective)** if every y ∈ Y equals f(x) for some x ∈ X, that is, range = codomain.
- f is **bijective** if it is one-one and onto.
- For a **finite** set X, f : X → X is one-one ⇔ f is onto. This is false for infinite sets.
- For f : A → B and g : B → C, the **composition** gof : A → C is (gof)(x) = g(f(x)). In general gof ≠ fog.
- f : X → Y is **invertible** if some g : Y → X has gof = I_X and fog = I_Y; then g = f⁻¹. **f is invertible ⇔ f is bijective.**

## Historical Note

The idea of a function grew slowly over about 250 years.

- **René Descartes** (1596–1650), in his *Géométrie* (1637), used the word "function" for a positive integral power xⁿ of a variable while studying curves such as the parabola, ellipse and hyperbola.
- **James Gregory** (1636–1675), in *Vera Circuli et Hyperbolae Quadratura* (1667), described a function as a quantity obtained from other quantities by repeated algebraic or other operations.
- **G. W. Leibniz** (1646–1716) used "function" in 1673 for quantities that vary from point to point on a curve (coordinates, slope, tangent, normal), and later (1714) for quantities that depend on a variable. He was the first to say "function of x".
- **Johann Bernoulli** (1667–1748) used the notation φx for a function of x in 1718.
- **Leonhard Euler** (1707–1783) brought symbols like f, F, φ, ψ into general use for functions.
- **J. L. Lagrange** (1736–1813), in his work on analytic functions (1793), used the notations f(x), F(x), φ(x).
- **Lejeune Dirichlet** (1805–1859) gave a definition of function close to the modern one, and after **Georg Cantor** (1845–1918) created set theory, the present set-theoretic definition (a set of ordered pairs) was formed as a precise version of Dirichlet's idea.

## Key formulas

| Idea | Rule or result |
|---|---|
| Relation in A | any subset R of A × A |
| Empty / universal relation | R = ∅ / R = A × A |
| Reflexive | (a, a) ∈ R for all a ∈ A |
| Symmetric | (a, b) ∈ R ⇒ (b, a) ∈ R |
| Transitive | (a, b), (b, c) ∈ R ⇒ (a, c) ∈ R |
| Equivalence relation | reflexive + symmetric + transitive |
| Equivalence class | [a] = {x ∈ A : x R a} |
| One-one | f(x₁) = f(x₂) ⇒ x₁ = x₂ |
| Onto | for every y ∈ Y, some x ∈ X has f(x) = y (range = codomain) |
| Bijective | one-one and onto |
| Finite set X | f : X → X one-one ⇔ onto |
| Number of relations on a set with n elements | 2^(n²) |
| Number of functions from an m-element set to an n-element set | nᵐ |
| Number of one-one (= onto = bijective) functions from an n-element set to itself | n! |
| Composition | (gof)(x) = g(f(x)) |
| Inverse | f⁻¹ exists ⇔ f is bijective; f⁻¹(f(x)) = x, f(f⁻¹(y)) = y |

## Common mistakes

- **Checking reflexivity on only some elements.** Reflexive needs (a, a) ∈ R for **every** a in the set. In Exercise 1.1 Q15, missing even one (a, a) would break it.
- **Forgetting vacuous truth.** If there are no pairs (a, b), (b, c) in R at all, R **is** transitive. For example, {(1, 6), (2, 7), (3, 8)} is transitive.
- **Disproving a property with a general argument instead of one counterexample.** To show "not symmetric" or "not transitive", one specific counterexample with actual numbers is enough and is the clearest answer.
- **Proving "one-one" by checking a few values.** Checking f(1) ≠ f(2) proves nothing; start from f(x₁) = f(x₂) and deduce x₁ = x₂.
- **Forgetting to check the domain when proving onto.** For f(x) = 2x on ℕ, solving gives x = y/2, which is not always in ℕ. Always check that the solved x lies in the domain (and avoids excluded values).
- **Judging a function by its formula alone.** x² is one-one on ℕ but not on ℤ or ℝ; 2x is onto on ℝ but not on ℕ.
- **Writing gof as "f first, g second" in the wrong order.** gof means apply f first, then g.
- **Confusing ⊂ with "proper subset" in relations like A ⊂ B on P(X).** In NCERT, A ⊂ B allows A = B, so A ⊂ A is true and the relation is reflexive.

## NCERT exercise solutions

### Exercise 1.1

**1.** Decide whether each relation is reflexive, symmetric and transitive.

(i) R in A = {1, 2, 3, …, 13, 14} given by R = {(x, y) : 3x − y = 0}

(ii) R in ℕ given by R = {(x, y) : y = x + 5 and x < 4}

(iii) R in A = {1, 2, 3, 4, 5, 6} given by R = {(x, y) : y is divisible by x}

(iv) R in ℤ given by R = {(x, y) : x − y is an integer}

(v) R in the set A of human beings in a town at a particular time, given by
(a) R = {(x, y) : x and y work at the same place}
(b) R = {(x, y) : x and y live in the same locality}
(c) R = {(x, y) : x is exactly 7 cm taller than y}
(d) R = {(x, y) : x is the wife of y}
(e) R = {(x, y) : x is the father of y}

*Solution.*

(i) y = 3x with x, y ∈ {1, …, 14} gives R = {(1, 3), (2, 6), (3, 9), (4, 12)}.

- Not reflexive: (1, 1) ∉ R.
- Not symmetric: (1, 3) ∈ R but (3, 1) ∉ R.
- Not transitive: (1, 3), (3, 9) ∈ R but (1, 9) ∉ R.

**Answer:** neither reflexive, nor symmetric, nor transitive.

(ii) x ∈ {1, 2, 3}, so R = {(1, 6), (2, 7), (3, 8)}.

- Not reflexive: (1, 1) ∉ R.
- Not symmetric: (1, 6) ∈ R but (6, 1) ∉ R.
- Transitive: for a chain (x, y), (y, z) ∈ R we would need y ∈ {6, 7, 8} to be a first entry, but the first entries are only 1, 2, 3. So no chain exists, and the condition holds vacuously.

**Answer:** neither reflexive nor symmetric, but transitive.

(iii) R = {(x, y) : x divides y} in {1, …, 6}.

- Reflexive: every x divides itself, so (x, x) ∈ R.
- Not symmetric: (1, 2) ∈ R (1 divides 2) but (2, 1) ∉ R.
- Transitive: if x divides y and y divides z, say y = kx and z = my, then z = (mk)x, so x divides z.

**Answer:** reflexive and transitive, but not symmetric.

(iv)

- Reflexive: x − x = 0 is an integer.
- Symmetric: if x − y is an integer, so is y − x = −(x − y).
- Transitive: if x − y and y − z are integers, so is x − z = (x − y) + (y − z).

**Answer:** reflexive, symmetric and transitive (an equivalence relation).

(v)(a) Assuming each person works at one place: everyone works at the same place as themselves (reflexive); if x works where y works, y works where x works (symmetric); if x and y work at the same place and y and z do too, then x and z do (transitive). **Answer:** reflexive, symmetric and transitive.

(v)(b) In the same way (each person lives in one locality): **reflexive, symmetric and transitive**.

(v)(c)

- Not reflexive: no one is 7 cm taller than themselves.
- Not symmetric: if x is 7 cm taller than y, then y is 7 cm shorter than x, not taller.
- Not transitive: if x is 7 cm taller than y and y is 7 cm taller than z, then x is 14 cm taller than z, not 7 cm.

**Answer:** neither reflexive, nor symmetric, nor transitive.

(v)(d)

- Not reflexive: no one is their own wife.
- Not symmetric: if x is the wife of y, then y is the husband of x, not the wife.
- Transitive: a chain (x, y), (y, z) ∈ R would need y to be a husband (because x is his wife) and also a wife (of z). That is impossible, so no chain exists and the condition holds vacuously.

**Answer:** neither reflexive nor symmetric, but transitive.

(v)(e)

- Not reflexive: no one is their own father.
- Not symmetric: if x is the father of y, y is not the father of x.
- Not transitive: if x is the father of y and y is the father of z, then x is the grandfather of z, not the father.

**Answer:** neither reflexive, nor symmetric, nor transitive.

**2.** Show that the relation R in ℝ defined by R = {(a, b) : a ≤ b²} is neither reflexive nor symmetric nor transitive.

*Solution.*

- Not reflexive: take a = 1/2. Then (1/2)² = 1/4 and 1/2 ≤ 1/4 is false, so (1/2, 1/2) ∉ R.
- Not symmetric: (1, 4) ∈ R since 1 ≤ 16, but (4, 1) ∉ R since 4 ≤ 1 is false.
- Not transitive: (3, 2) ∈ R since 3 ≤ 4, and (2, 1.5) ∈ R since 2 ≤ 2.25, but (3, 1.5) ∉ R since 3 ≤ 2.25 is false.

**Answer:** R is neither reflexive, nor symmetric, nor transitive.

**3.** Check whether the relation R in {1, 2, 3, 4, 5, 6} given by R = {(a, b) : b = a + 1} is reflexive, symmetric or transitive.

*Solution.* R = {(1, 2), (2, 3), (3, 4), (4, 5), (5, 6)}.

- Not reflexive: (1, 1) ∉ R (a ≠ a + 1).
- Not symmetric: (1, 2) ∈ R but (2, 1) ∉ R.
- Not transitive: (1, 2), (2, 3) ∈ R but (1, 3) ∉ R.

**Answer:** neither reflexive, nor symmetric, nor transitive.

**4.** Show that the relation R in ℝ given by R = {(a, b) : a ≤ b} is reflexive and transitive but not symmetric.

*Solution.*

- Reflexive: a ≤ a for every real a.
- Transitive: a ≤ b and b ≤ c ⇒ a ≤ c.
- Not symmetric: (1, 2) ∈ R since 1 ≤ 2, but (2, 1) ∉ R since 2 ≤ 1 is false.

**Answer:** reflexive and transitive, but not symmetric.

**5.** Check whether the relation R in ℝ given by R = {(a, b) : a ≤ b³} is reflexive, symmetric or transitive.

*Solution.*

- Not reflexive: a = 1/2 gives (1/2)³ = 1/8, and 1/2 ≤ 1/8 is false.
- Not symmetric: (1, 2) ∈ R since 1 ≤ 8, but (2, 1) ∉ R since 2 ≤ 1 is false.
- Not transitive: (3, 3/2) ∈ R since 3 ≤ 27/8 = 3.375; (3/2, 4/3) ∈ R since 3/2 ≤ 64/27 ≈ 2.37; but (3, 4/3) ∉ R since 3 ≤ 64/27 ≈ 2.37 is false.

**Answer:** neither reflexive, nor symmetric, nor transitive.

**6.** Show that the relation R = {(1, 2), (2, 1)} in {1, 2, 3} is symmetric but neither reflexive nor transitive.

*Solution.*

- Symmetric: the only pairs are (1, 2) and (2, 1), and each one's reverse is in R.
- Not reflexive: (1, 1) ∉ R.
- Not transitive: (1, 2), (2, 1) ∈ R but (1, 1) ∉ R.

**Answer:** symmetric, but neither reflexive nor transitive.

**7.** Show that the relation R in the set A of all books in a college library, given by R = {(x, y) : x and y have the same number of pages}, is an equivalence relation.

*Solution.*

- Reflexive: every book has the same number of pages as itself.
- Symmetric: if x and y have the same number of pages, so do y and x.
- Transitive: if x and y have the same number of pages, and y and z have the same number of pages, then x and z have the same number of pages.

**Answer:** R is an equivalence relation.

**8.** Show that the relation R in A = {1, 2, 3, 4, 5} given by R = {(a, b) : |a − b| is even} is an equivalence relation. Show that all elements of {1, 3, 5} are related to each other, all elements of {2, 4} are related to each other, but no element of {1, 3, 5} is related to any element of {2, 4}.

*Solution.*

- Reflexive: |a − a| = 0, which is even.
- Symmetric: |b − a| = |a − b|, so if one is even so is the other.
- Transitive: if |a − b| and |b − c| are even, then a − b and b − c are even, so a − c = (a − b) + (b − c) is even and |a − c| is even.

So R is an equivalence relation. Note that |a − b| is even exactly when a and b are both odd or both even.

- Any two of 1, 3, 5 are odd, so their difference is even: they are related.
- 2 and 4 are even, |2 − 4| = 2 is even: they are related.
- An odd number minus an even number is odd, so no element of {1, 3, 5} is related to any element of {2, 4}.

**Answer:** R is an equivalence relation with classes {1, 3, 5} and {2, 4}.

**9.** Show that each relation R in A = {x ∈ ℤ : 0 ≤ x ≤ 12} is an equivalence relation, and find the set of all elements related to 1 in each case.

(i) R = {(a, b) : |a − b| is a multiple of 4}

(ii) R = {(a, b) : a = b}

*Solution.* A = {0, 1, 2, …, 12}.

(i)

- Reflexive: |a − a| = 0 = 4 × 0, a multiple of 4.
- Symmetric: |b − a| = |a − b|.
- Transitive: if a − b = 4k and b − c = 4m, then a − c = 4(k + m), a multiple of 4.

So R is an equivalence relation. Elements related to 1: b with |1 − b| ∈ {0, 4, 8, 12, …} and 0 ≤ b ≤ 12, that is b = 1, 5, 9. **Answer:** {1, 5, 9}.

(ii)

- Reflexive: a = a.
- Symmetric: a = b ⇒ b = a.
- Transitive: a = b and b = c ⇒ a = c.

So R is an equivalence relation. The only element equal to 1 is 1. **Answer:** {1}.

**10.** Give an example of a relation which is

(i) symmetric but neither reflexive nor transitive;

(ii) transitive but neither reflexive nor symmetric;

(iii) reflexive and symmetric but not transitive;

(iv) reflexive and transitive but not symmetric;

(v) symmetric and transitive but not reflexive.

*Solution.* (Many answers are possible. Each example below is checked.)

(i) In A = {1, 2, 3}: **R = {(1, 2), (2, 1)}**. Symmetric; not reflexive as (1, 1) ∉ R; not transitive as (1, 2), (2, 1) ∈ R but (1, 1) ∉ R.

(ii) In ℝ: **R = {(a, b) : a < b}**. Transitive (a < b and b < c ⇒ a < c); not reflexive (a < a is false); not symmetric (1 < 2 but 2 < 1 is false).

(iii) In A = {1, 2, 3}: **R = {(1, 1), (2, 2), (3, 3), (1, 2), (2, 1), (2, 3), (3, 2)}**. Reflexive and symmetric; not transitive because (1, 2), (2, 3) ∈ R but (1, 3) ∉ R.

(iv) In ℝ: **R = {(a, b) : a ≤ b}** (see Q4). Reflexive and transitive, not symmetric.

(v) In A = {1, 2, 3}: **R = {(1, 1), (1, 2), (2, 1), (2, 2)}**. Symmetric; transitive (every chain stays inside {1, 2}, where all four pairs are present); not reflexive because (3, 3) ∉ R.

**11.** Show that the relation R in the set A of all points in a plane, given by R = {(P, Q) : the distance of P from the origin equals the distance of Q from the origin}, is an equivalence relation. Show further that the set of all points related to a point P ≠ (0, 0) is the circle through P with centre at the origin.

*Solution.* Let O be the origin; (P, Q) ∈ R means OP = OQ.

- Reflexive: OP = OP.
- Symmetric: OP = OQ ⇒ OQ = OP.
- Transitive: OP = OQ and OQ = OS ⇒ OP = OS.

So R is an equivalence relation.

For a fixed P ≠ O, the points related to P are the points Q with OQ = OP = r, where r > 0. The set of all points at distance r from O is the **circle with centre O and radius OP**, which passes through P. **Answer:** the equivalence class of P is the circle through P centred at the origin.

**12.** Show that the relation R in the set A of all triangles, R = {(T₁, T₂) : T₁ is similar to T₂}, is an equivalence relation. Consider the right-angled triangles T₁ with sides 3, 4, 5, T₂ with sides 5, 12, 13 and T₃ with sides 6, 8, 10. Which of T₁, T₂, T₃ are related?

*Solution.*

- Reflexive: every triangle is similar to itself.
- Symmetric: if T₁ ~ T₂ then T₂ ~ T₁.
- Transitive: if T₁ ~ T₂ and T₂ ~ T₃, then T₁ ~ T₃ (the corresponding angles are equal in all three).

So R is an equivalence relation.

Triangles are similar when their sides are proportional. For T₁ and T₃: 3/6 = 4/8 = 5/10 = 1/2, so **T₁ and T₃ are related**. For T₁ and T₂: 3/5 ≠ 4/12, so they are not similar; and T₂, T₃: 5/6 ≠ 12/8, not similar.

**Answer:** only T₁ and T₃ are related (and each triangle with itself).

**13.** Show that the relation R in the set A of all polygons, R = {(P₁, P₂) : P₁ and P₂ have the same number of sides}, is an equivalence relation. What is the set of all elements of A related to the right-angled triangle T with sides 3, 4 and 5?

*Solution.*

- Reflexive: P₁ has the same number of sides as itself.
- Symmetric: if P₁ and P₂ have the same number of sides, so do P₂ and P₁.
- Transitive: if P₁, P₂ have the same number of sides and P₂, P₃ do too, then P₁, P₃ do.

So R is an equivalence relation. T has 3 sides, so the polygons related to T are those with 3 sides. **Answer:** the set of all triangles.

**14.** Let L be the set of all lines in the XY-plane and R = {(L₁, L₂) : L₁ is parallel to L₂}. Show that R is an equivalence relation. Find the set of all lines related to the line y = 2x + 4.

*Solution.* (We follow the usual convention that a line is parallel to itself.)

- Reflexive: L₁ ∥ L₁.
- Symmetric: L₁ ∥ L₂ ⇒ L₂ ∥ L₁.
- Transitive: L₁ ∥ L₂ and L₂ ∥ L₃ ⇒ L₁ ∥ L₃.

So R is an equivalence relation.

Lines parallel to y = 2x + 4 have the same slope 2. **Answer:** the set of all lines **y = 2x + c, where c ∈ ℝ**.

**15.** Let R be the relation in {1, 2, 3, 4} given by R = {(1, 2), (2, 2), (1, 1), (4, 4), (1, 3), (3, 3), (3, 2)}. Choose the correct answer.
(A) R is reflexive and symmetric but not transitive.
(B) R is reflexive and transitive but not symmetric.
(C) R is symmetric and transitive but not reflexive.
(D) R is an equivalence relation.

*Solution.*

- Reflexive: (1, 1), (2, 2), (3, 3), (4, 4) are all in R.
- Not symmetric: (1, 2) ∈ R but (2, 1) ∉ R.
- Transitive: list every chain (a, b), (b, c) with a ≠ b: (1, 2), (2, 2) → (1, 2) ✓; (1, 3), (3, 3) → (1, 3) ✓; (1, 3), (3, 2) → (1, 2) ✓; (3, 2), (2, 2) → (3, 2) ✓. Chains starting with a pair (a, a) give back a pair already in R. So R is transitive.

**Answer: (B)**.

**16.** Let R be the relation in ℕ given by R = {(a, b) : a = b − 2, b > 6}. Choose the correct answer.
(A) (2, 4) ∈ R (B) (3, 8) ∈ R (C) (6, 8) ∈ R (D) (8, 7) ∈ R

*Solution.*

(A) b = 4 is not greater than 6. ✗

(B) b − 2 = 6 ≠ 3. ✗

(C) b = 8 > 6 and b − 2 = 6 = a. ✓

(D) b = 7 > 6 but b − 2 = 5 ≠ 8. ✗

**Answer: (C)**.

### Exercise 1.2

**1.** Show that f : ℝ* → ℝ*, f(x) = 1/x, is one-one and onto, where ℝ* is the set of all non-zero real numbers. Is the result true if the domain ℝ* is replaced by ℕ, with the codomain still ℝ*?

*Solution.* **One-one:** f(x₁) = f(x₂) ⇒ 1/x₁ = 1/x₂ ⇒ x₁ = x₂.

**Onto:** take any y ∈ ℝ*. Then x = 1/y is a non-zero real number, so x ∈ ℝ*, and f(1/y) = y. So f is onto.

Hence **f is bijective**.

**With domain ℕ:** g : ℕ → ℝ*, g(x) = 1/x. It is still **one-one** (same argument). But it is **not onto**: for y = 2 ∈ ℝ*, 1/x = 2 gives x = 1/2 ∉ ℕ. So 2 has no pre-image.

**Answer:** f is one-one and onto; with domain ℕ the function is one-one but not onto, so the result is not true.

**2.** Check the injectivity and surjectivity of each function.

(i) f : ℕ → ℕ, f(x) = x²

(ii) f : ℤ → ℤ, f(x) = x²

(iii) f : ℝ → ℝ, f(x) = x²

(iv) f : ℕ → ℕ, f(x) = x³

(v) f : ℤ → ℤ, f(x) = x³

*Solution.*

(i) For natural numbers, x₁² = x₂² ⇒ x₁ = x₂ (both are positive), so f is injective. 2 ∈ ℕ is not a square of a natural number (x² = 2 gives x = √2 ∉ ℕ), so f is not surjective. **Answer:** injective, not surjective.

(ii) f(−1) = 1 = f(1), so f is not injective. −1 ∈ ℤ is not a square (x² ≥ 0), so f is not surjective. **Answer:** neither injective nor surjective.

(iii) f(−1) = f(1) = 1, not injective; −1 has no real square root, not surjective. **Answer:** neither injective nor surjective.

(iv) x₁³ = x₂³ ⇒ x₁ = x₂ (cubes of different numbers are different), so f is injective. 2 is not a cube of a natural number (x³ = 2 gives x = ∛2 ∉ ℕ), so f is not surjective. **Answer:** injective, not surjective.

(v) x₁³ = x₂³ ⇒ x₁ = x₂, so f is injective. 2 ∈ ℤ has no integer cube root, so f is not surjective. **Answer:** injective, not surjective.

**3.** Prove that the greatest integer function f : ℝ → ℝ, f(x) = [x], is neither one-one nor onto, where [x] is the greatest integer less than or equal to x.

*Solution.* **Not one-one:** f(1.2) = [1.2] = 1 and f(1.9) = [1.9] = 1, but 1.2 ≠ 1.9. (In fact every number in [1, 2) has image 1.)

**Not onto:** [x] is always an integer, so a non-integer such as 0.7 ∈ ℝ is never an image.

**Answer:** the greatest integer function is neither one-one nor onto.

**4.** Show that the modulus function f : ℝ → ℝ, f(x) = |x|, is neither one-one nor onto, where |x| = x if x is positive or 0 and |x| = −x if x is negative.

*Solution.* **Not one-one:** f(−1) = |−1| = 1 = f(1), but −1 ≠ 1.

**Not onto:** |x| ≥ 0 for every x, so −1 ∈ ℝ is never an image.

**Answer:** neither one-one nor onto.

**5.** Show that the signum function f : ℝ → ℝ, given by f(x) = 1 if x > 0, f(x) = 0 if x = 0 and f(x) = −1 if x < 0, is neither one-one nor onto.

*Solution.* **Not one-one:** f(1) = f(2) = 1, but 1 ≠ 2.

**Not onto:** the range is {−1, 0, 1}, so, for example, 2 ∈ ℝ is never an image.

**Answer:** neither one-one nor onto.

**6.** Let A = {1, 2, 3}, B = {4, 5, 6, 7} and f = {(1, 4), (2, 5), (3, 6)} be a function from A to B. Show that f is one-one.

*Solution.* f(1) = 4, f(2) = 5, f(3) = 6: the three elements of A have three different images. So **f is one-one**. (It is not onto, since 7 has no pre-image.)

**7.** In each case, state whether the function is one-one, onto or bijective. Justify.

(i) f : ℝ → ℝ, f(x) = 3 − 4x

(ii) f : ℝ → ℝ, f(x) = 1 + x²

*Solution.*

(i) **One-one:** 3 − 4x₁ = 3 − 4x₂ ⇒ −4x₁ = −4x₂ ⇒ x₁ = x₂.

**Onto:** for any y ∈ ℝ, solve 3 − 4x = y: x = (3 − y)/4, which is real. Check: f((3 − y)/4) = 3 − (3 − y) = y.

**Answer:** f is one-one and onto, that is, **bijective**.

(ii) **Not one-one:** f(−1) = 2 = f(1).

**Not onto:** 1 + x² ≥ 1 for every real x, so, for example, 0 (or −2) is never an image.

**Answer:** **neither one-one nor onto**.

**8.** Let A and B be sets. Show that f : A × B → B × A, f(a, b) = (b, a), is a bijective function.

*Solution.* **One-one:** suppose f(a₁, b₁) = f(a₂, b₂). Then (b₁, a₁) = (b₂, a₂), so b₁ = b₂ and a₁ = a₂, that is, (a₁, b₁) = (a₂, b₂).

**Onto:** take any (b, a) ∈ B × A. Then (a, b) ∈ A × B and f(a, b) = (b, a). So every element of B × A is an image.

**Answer:** f is bijective.

**9.** Let f : ℕ → ℕ be given by f(n) = (n + 1)/2 if n is odd, and f(n) = n/2 if n is even. State whether f is bijective. Justify.

*Solution.* Some values: f(1) = 1, f(2) = 1, f(3) = 2, f(4) = 2, f(5) = 3, f(6) = 3, ….

**Not one-one:** f(1) = (1 + 1)/2 = 1 and f(2) = 2/2 = 1, but 1 ≠ 2.

**Onto:** for any m ∈ ℕ, 2m is even and f(2m) = 2m/2 = m.

**Answer:** f is onto but not one-one, so **f is not bijective**.

**10.** Let A = ℝ − {3} and B = ℝ − {1}. Consider f : A → B, f(x) = (x − 2)/(x − 3). Is f one-one and onto? Justify.

*Solution.* **One-one:** suppose (x₁ − 2)/(x₁ − 3) = (x₂ − 2)/(x₂ − 3). Cross-multiplying:

(x₁ − 2)(x₂ − 3) = (x₂ − 2)(x₁ − 3)

x₁x₂ − 3x₁ − 2x₂ + 6 = x₁x₂ − 3x₂ − 2x₁ + 6

−3x₁ − 2x₂ = −3x₂ − 2x₁

−x₁ = −x₂, so x₁ = x₂.

**Onto:** take any y ∈ B (so y ≠ 1). Solve (x − 2)/(x − 3) = y:

x − 2 = xy − 3y ⇒ x − xy = 2 − 3y ⇒ x(1 − y) = 2 − 3y ⇒ **x = (2 − 3y)/(1 − y)**,

which is defined because y ≠ 1. Is x ≠ 3? If (2 − 3y)/(1 − y) = 3, then 2 − 3y = 3 − 3y, that is 2 = 3, which is false. So x ∈ A. Check: x − 2 = (2 − 3y − 2 + 2y)/(1 − y) = −y/(1 − y) and x − 3 = (2 − 3y − 3 + 3y)/(1 − y) = −1/(1 − y), so f(x) = (−y)/(−1) = y. ✓

**Answer:** yes, f is one-one and onto (bijective).

**11.** Let f : ℝ → ℝ be f(x) = x⁴. Choose the correct answer.
(A) f is one-one onto (B) f is many-one onto (C) f is one-one but not onto (D) f is neither one-one nor onto

*Solution.* f(−1) = 1 = f(1), so f is many-one (not one-one). x⁴ ≥ 0, so −1 is never an image: f is not onto.

**Answer: (D)**.

**12.** Let f : ℝ → ℝ be f(x) = 3x. Choose the correct answer.
(A) f is one-one onto (B) f is many-one onto (C) f is one-one but not onto (D) f is neither one-one nor onto

*Solution.* 3x₁ = 3x₂ ⇒ x₁ = x₂, so f is one-one. For any y ∈ ℝ, f(y/3) = y, so f is onto.

**Answer: (A)**.

### Miscellaneous Exercise on Chapter 1

**1.** Show that f : ℝ → {x ∈ ℝ : −1 < x < 1}, defined by f(x) = x/(1 + |x|), x ∈ ℝ, is one-one and onto.

*Solution.* First, f really maps into (−1, 1): |f(x)| = |x|/(1 + |x|) < 1 because the denominator is larger than the numerator. Also note that **f(x) has the same sign as x**: f(x) ≥ 0 when x ≥ 0 and f(x) < 0 when x < 0.

**One-one.** Suppose f(x₁) = f(x₂). By the sign remark, x₁ and x₂ are both ≥ 0 or both < 0.

- Both ≥ 0: x₁/(1 + x₁) = x₂/(1 + x₂) ⇒ x₁ + x₁x₂ = x₂ + x₁x₂ ⇒ x₁ = x₂.
- Both < 0: |x| = −x, so x₁/(1 − x₁) = x₂/(1 − x₂) ⇒ x₁ − x₁x₂ = x₂ − x₁x₂ ⇒ x₁ = x₂.

So f is one-one.

**Onto.** Take any y with −1 < y < 1.

- If 0 ≤ y < 1: let x = y/(1 − y). Then x ≥ 0 and f(x) = x/(1 + x) = [y/(1 − y)] / [1/(1 − y)] = y.
- If −1 < y < 0: let x = y/(1 + y). Then 1 + y > 0, so x < 0, and f(x) = x/(1 − x) = [y/(1 + y)] / [1/(1 + y)] = y.

So every y in (−1, 1) is an image, and f is onto.

**Answer:** f is one-one and onto.

**2.** Show that f : ℝ → ℝ given by f(x) = x³ is injective.

*Solution.* Suppose x³ = y³. Then x³ − y³ = 0, that is,

(x − y)(x² + xy + y²) = 0.

Now x² + xy + y² = (x + y/2)² + 3y²/4, a sum of two squares, which is zero only when y = 0 and x + y/2 = 0, that is, x = y = 0. So either x − y = 0, or x = y = 0. In both cases **x = y**.

**Answer:** f(x) = x³ is injective (one-one).

**3.** Given a non-empty set X, consider P(X), the set of all subsets of X. Define the relation R in P(X) by: for subsets A, B in P(X), A R B if and only if A ⊂ B. Is R an equivalence relation on P(X)? Justify.

*Solution.*

- **Reflexive:** every set is a subset of itself, A ⊂ A. So A R A.
- **Transitive:** if A ⊂ B and B ⊂ C, then every element of A is in B, hence in C, so A ⊂ C.
- **Not symmetric:** X is non-empty, so ∅ ≠ X. Now ∅ ⊂ X, so ∅ R X, but X ⊄ ∅ (X has an element and ∅ has none). So X R ∅ is false.

**Answer:** R is reflexive and transitive but not symmetric, so **R is not an equivalence relation**.

**4.** Find the number of all onto functions from the set {1, 2, 3, …, n} to itself.

*Solution.* The set is finite, so (by the remark after Example 14) a function from it to itself is onto exactly when it is one-one, that is, when it is a bijection. A bijection of {1, 2, …, n} is an arrangement of the n numbers: f(1) can be chosen in n ways, f(2) in n − 1 ways, …, f(n) in 1 way.

**Answer:** n × (n − 1) × … × 2 × 1 = **n!**

**5.** Let A = {−1, 0, 1, 2}, B = {−4, −2, 0, 2}, and let f, g : A → B be given by f(x) = x² − x and g(x) = 2|x − 1/2| − 1, x ∈ A. Are f and g equal? Justify. (Hint: two functions f : A → B and g : A → B are equal if f(a) = g(a) for every a ∈ A.)

*Solution.* Work out both functions at each of the four elements of A (for g, first find the distance of x from 1/2, double it and subtract 1):

| x | f(x) = x² − x | g(x) |
|---|---|---|
| −1 | 1 + 1 = 2 | 2 × 3/2 − 1 = 2 |
| 0 | 0 − 0 = 0 | 2 × 1/2 − 1 = 0 |
| 1 | 1 − 1 = 0 | 2 × 1/2 − 1 = 0 |
| 2 | 4 − 2 = 2 | 2 × 3/2 − 1 = 2 |

f(a) = g(a) for every a ∈ A, and both have the same domain A and codomain B.

**Answer:** yes, **f and g are equal**.

**6.** Let A = {1, 2, 3}. The number of relations containing (1, 2) and (1, 3) which are reflexive and symmetric but not transitive is
(A) 1 (B) 2 (C) 3 (D) 4

*Solution.* Reflexive needs (1, 1), (2, 2), (3, 3). Symmetric with (1, 2), (1, 3) needs (2, 1), (3, 1). So the smallest such relation is

R = {(1, 1), (2, 2), (3, 3), (1, 2), (2, 1), (1, 3), (3, 1)}.

It is reflexive and symmetric, and **not transitive**: (2, 1), (1, 3) ∈ R but (2, 3) ∉ R.

The only pairs left are (2, 3) and (3, 2). Symmetry means we must add both or neither. Adding both gives the universal relation A × A, which **is** transitive, so it does not qualify. Hence only R works.

**Answer: (A) 1**.

**7.** Let A = {1, 2, 3}. The number of equivalence relations containing (1, 2) is
(A) 1 (B) 2 (C) 3 (D) 4

*Solution.* An equivalence relation containing (1, 2) must also contain (2, 1) (symmetry) and (1, 1), (2, 2), (3, 3) (reflexivity). So the smallest one is

R₁ = {(1, 1), (2, 2), (3, 3), (1, 2), (2, 1)},

which is an equivalence relation (classes {1, 2} and {3}). As in Example 24, adding any further pair (2, 3), (3, 2), (1, 3) or (3, 1) forces, by symmetry and transitivity, all the others, giving the universal relation A × A, which is also an equivalence relation. So there are exactly two.

**Answer: (B) 2**.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** Show that the relation R in ℤ given by R = {(a, b) : 5 divides a − b} is an equivalence relation, and write the equivalence class [2].

::: solve
Step: Reflexive: a − a = 0 = 5 × 0, so 5 divides a − a and (a, a) ∈ R for every integer a.
Step: Symmetric: if a − b = 5k, then b − a = 5(−k), so (a, b) ∈ R ⇒ (b, a) ∈ R.
Step: Transitive: if a − b = 5k and b − c = 5m, then a − c = 5(k + m), so (a, c) ∈ R.
Step: [2] is the set of integers x with x − 2 a multiple of 5, that is x = 5k + 2.
Answer: For every integer a, a − a = 0 is divisible by 5, so R is reflexive. If 5 divides a − b, say a − b = 5k, then b − a = 5(−k), so R is symmetric. If a − b = 5k and b − c = 5m, then adding gives a − c = 5(k + m), so R is transitive. Hence R is an equivalence relation. The class of 2 contains every integer x for which x − 2 is a multiple of 5, so [2] = {…, −8, −3, 2, 7, 12, …} = {5k + 2 : k ∈ ℤ}, the integers leaving remainder 2 on division by 5.
:::

**Q2.** Show that f : ℝ → ℝ given by f(x) = x|x| is one-one and onto.

::: solve
Step: Write f piecewise: f(x) = x² when x ≥ 0 and f(x) = −x² when x < 0. So f(x) has the same sign as x.
Step: One-one: if f(x₁) = f(x₂), x₁ and x₂ have the same sign; then x₁² = x₂² with the same sign gives x₁ = x₂.
Step: Onto, y ≥ 0: take x = √y ≥ 0; then f(x) = (√y)² = y.
Step: Onto, y < 0: take x = −√(−y) < 0; then f(x) = −(√(−y))² = y.
Answer: For x ≥ 0, f(x) = x², and for x < 0, f(x) = −x², so f(x) is positive, zero or negative exactly as x is. If f(x₁) = f(x₂), then x₁ and x₂ have the same sign, and |x₁|² = |x₂|² gives |x₁| = |x₂|; equal sign and equal size give x₁ = x₂, so f is one-one. For onto, let y ∈ ℝ. If y ≥ 0, x = √y gives f(x) = y; if y < 0, x = −√(−y) gives f(x) = −(−y) = y. Every real number is an image, so f is one-one and onto, that is, bijective.
:::

### Long answer question (5 marks)

**Q3.** Let A = ℕ × ℕ and define R on A by (a, b) R (c, d) if and only if a + d = b + c. Show that R is an equivalence relation, and find the equivalence class of (2, 5).

::: solve
Step: Reflexive: a + b = b + a for all natural numbers, so (a, b) R (a, b).
Step: Symmetric: (a, b) R (c, d) means a + d = b + c; rewriting, c + b = d + a, which says (c, d) R (a, b).
Step: Transitive: from a + d = b + c and c + f = d + e, add to get a + d + c + f = b + c + d + e.
Step: Cancel c + d: a + f = b + e, so (a, b) R (e, f). Hence R is an equivalence relation.
Step: [(2, 5)] contains (c, d) with 2 + d = 5 + c, that is d = c + 3: {(1, 4), (2, 5), (3, 6), …}.
Answer: Notice that (a, b) R (c, d) says a − b = c − d: two pairs are related when they have the same difference of entries. Reflexive: for any (a, b) ∈ A, a + b = b + a, so (a, b) R (a, b). Symmetric: if (a, b) R (c, d), then a + d = b + c, which can be rewritten as c + b = d + a, and this is exactly the statement (c, d) R (a, b).
Answer: Transitive: suppose (a, b) R (c, d) and (c, d) R (e, f). Then a + d = b + c and c + f = d + e. Adding the two equations gives a + d + c + f = b + c + d + e. Cancelling c + d from both sides leaves a + f = b + e, which means (a, b) R (e, f). Since R is reflexive, symmetric and transitive, R is an equivalence relation on ℕ × ℕ.
Answer: The equivalence class of (2, 5) consists of all pairs (c, d) of natural numbers with (c, d) R (2, 5), that is, c + 5 = d + 2, or d = c + 3. As c runs through 1, 2, 3, …, we get [(2, 5)] = {(1, 4), (2, 5), (3, 6), (4, 7), …} = {(c, c + 3) : c ∈ ℕ}. These are all the pairs whose second entry exceeds the first by 3.
:::

## Practice questions

1. (1 mark) Write the smallest equivalence relation on the set A = {1, 2, 3}.
2. (1 mark) How many relations are there in a set with 3 elements? How many of them are reflexive?
3. (2 marks) Show that f : ℤ → ℤ, f(x) = 2x + 3, is one-one but not onto.
4. (2 marks) Let R be the relation in ℝ given by a R b if and only if |a| = |b|. Show that R is an equivalence relation and write the class [−2].
5. (2 marks) Is f : ℕ → ℕ, f(n) = n² + n + 1, one-one? Is it onto? Justify.
6. (3 marks) Show that the relation R in the set {1, 2, 3, 4, 5, 6} given by R = {(a, b) : b is divisible by a, or a is divisible by b} is reflexive and symmetric but not transitive.
7. (3 marks) Check whether f : ℝ → ℝ, f(x) = x² + 2x, is one-one and onto.
8. (5 marks) Let A = ℝ − {−4/3}. Show that f : A → ℝ − {4/3}, f(x) = 4x/(3x + 4), is one-one and onto.
9. (5 marks) Show that the relation R in the set A = {1, 2, 3, …, 12} given by R = {(a, b) : |a − b| is a multiple of 3} is an equivalence relation. Find the equivalence classes [1], [2] and [3], and show that they form a partition of A.
10. (Case-based, 4 marks) A class has 40 students. The school gives each student a locker from the lockers numbered 1 to 50, and no two students share a locker. Let f : S → {1, 2, …, 50} assign to each student s ∈ S their locker number.
(a) Is f one-one? Why? (1)
(b) Is f onto? Why? (1)
(c) Next year the school keeps only lockers 1 to 40 and again gives every student a different locker. Is the new function onto? Justify. (1)
(d) Lockers 1–10 are in row 1, 11–20 in row 2, and so on. Define R on S by s R t if s and t have lockers in the same row. Is R an equivalence relation? (1)

### Answers

1. The smallest equivalence relation must be reflexive and needs nothing more: **R = {(1, 1), (2, 2), (3, 3)}** (the identity relation).
2. A × A has 9 pairs, so there are 2⁹ = **512** relations. A reflexive relation must contain the 3 pairs (a, a) and may contain any of the other 6 pairs, giving 2⁶ = **64** reflexive relations.
3. 2x₁ + 3 = 2x₂ + 3 ⇒ x₁ = x₂, so f is **one-one**. 2x + 3 is always odd, so an even number such as 4 is never an image (2x + 3 = 4 gives x = 1/2 ∉ ℤ): **not onto**.
4. |a| = |a| (reflexive); |a| = |b| ⇒ |b| = |a| (symmetric); |a| = |b| and |b| = |c| ⇒ |a| = |c| (transitive). So R is an equivalence relation, and **[−2] = {−2, 2}**.
5. For natural numbers, n² + n + 1 increases strictly as n increases, so different n give different values: **one-one**. The smallest value is f(1) = 3, so 1 and 2 are never images: **not onto**.
6. Reflexive: a divides a. Symmetric: the condition "b divisible by a, or a divisible by b" does not change when a and b are swapped. Not transitive: (2, 1) ∈ R (2 is divisible by 1) and (1, 3) ∈ R (3 is divisible by 1), but (2, 3) ∉ R since neither of 2, 3 divides the other.
7. f(0) = 0 = f(−2), so **not one-one**. f(x) = (x + 1)² − 1 ≥ −1, so −2 is never an image: **not onto**.
8. One-one: 4x₁/(3x₁ + 4) = 4x₂/(3x₂ + 4) ⇒ 12x₁x₂ + 16x₁ = 12x₁x₂ + 16x₂ ⇒ x₁ = x₂. Onto: for y ≠ 4/3, solving 4x/(3x + 4) = y gives 4x = 3xy + 4y, so **x = 4y/(4 − 3y)**, defined since y ≠ 4/3. And x ≠ −4/3, because 4y/(4 − 3y) = −4/3 would give 12y = −16 + 12y, that is 0 = −16, impossible. Check: 3x + 4 = (12y + 16 − 12y)/(4 − 3y) = 16/(4 − 3y), so f(x) = [16y/(4 − 3y)] / [16/(4 − 3y)] = y. Hence f is **bijective**.
9. Reflexive: |a − a| = 0 = 3 × 0. Symmetric: |b − a| = |a − b|. Transitive: if a − b = 3k and b − c = 3m, then a − c = 3(k + m). So R is an equivalence relation. **[1] = {1, 4, 7, 10}, [2] = {2, 5, 8, 11}, [3] = {3, 6, 9, 12}.** They are pairwise disjoint (an element leaves only one remainder on division by 3) and their union is all of A, so they form a partition of A.
10. (a) **Yes**: no two students share a locker, so different students have different images. (b) **No**: only 40 of the 50 lockers are used, so 10 locker numbers have no pre-image. (c) **Yes**: a one-one function between two finite sets with the same number of elements (40 and 40) uses every element of the codomain, so it is onto (and bijective). (d) **Yes**: "same row as" is reflexive, symmetric and transitive (it is "same value of the row number", as in Example 21), so R is an equivalence relation; its classes are the groups of students in each row.
