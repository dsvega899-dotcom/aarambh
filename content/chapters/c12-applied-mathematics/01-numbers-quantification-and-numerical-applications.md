---
title: Numbers, Quantification and Numerical Applications
chapter: 1
summary: Modulus of an integer and the modulo operator, modular addition, subtraction and multiplication with clock, calendar and check-digit uses, congruence modulo n with its properties, residue classes and linear congruences, alligation and mixtures including repeated replacement, boats and streams, pipes and cisterns, races and games, and numerical inequalities on the number line. CBSE Applied Mathematics Class 12, Unit I, every syllabus topic, with worked examples and exercises solved.
---
## Chapter coverage

Every topic of the CBSE 2026-27 syllabus for this unit (Applied Mathematics, code 241), in syllabus order:

- ✅ 1.1 Modulo arithmetic · modulus (absolute value) of an integer · division algorithm · the modulo operator a mod n for positive and negative integers · modular addition, subtraction and multiplication · applications: 12-hour and 24-hour clocks, days of the week, large powers, ISBN check digits (CBSE syllabus 1.1)
- ✅ 1.2 Congruence modulo · definition a ≡ b (mod n) · equivalent forms · properties (equivalence relation, adding, subtracting, multiplying, powers, cancellation) · residue classes and complete residue systems · remainder problems · linear congruences ax ≡ b (mod n) (CBSE syllabus 1.2)
- ✅ 1.3 Alligation and mixture · mean price of a mixture · rule of alligation with its proof · mixtures with profit and loss · water and milk · concentrations and mixtures of mixtures · three or more ingredients · repeated removal and replacement (CBSE syllabus 1.3)
- ✅ 1.4 Numerical problems · boats and streams · pipes and cisterns (inlets, outlets, leaks, alternate opening) · races and games (start, beat by distance or time, dead heat, games of points) (CBSE syllabus 1.4)
- ✅ 1.5 Numerical inequalities · writing real-life statements as inequalities · laws of inequality · solving linear inequations · double inequalities · comparing situations and comparing numbers · solution sets on the number line (CBSE syllabus 1.5)
- ✅ Worked exercises with full solutions

> **CBSE 2026-27:** Unit I, **Numbers, Quantification and Numerical Applications**, carries **11 marks**. The syllabus asks you to define the modulus of an integer and use modular arithmetic rules, define congruence modulo n and apply it, use the rule of alligation to make a mixture at a given price and find the mean price of a mixture, solve real-life problems on boats and streams, pipes and cisterns and races and games, and write and solve numerical inequalities. Everything is done with integers, fractions and linear equations or inequations in one variable. No calculus and no advanced number theory is needed.

## 1.1 Modulo Arithmetic

### 1.1.1 Modulus of an integer

The **modulus** (or **absolute value**) of an integer a, written |a|, is its distance from 0 on the number line, without regard to sign:

- |a| = a if a ≥ 0
- |a| = −a if a < 0

So |8| = 8, |−15| = 15 and |0| = 0. The modulus is never negative, and |a| = |−a|. For two integers, |a − b| is the distance between a and b on the number line, for example |3 − (−4)| = 7.

In modular arithmetic the word **modulus** has a second meaning: the fixed positive integer n by which we divide. In "a mod 7" the modulus is 7. Read the context to know which meaning is intended.

### 1.1.2 The division algorithm

**Division algorithm.** For any integer a and any positive integer n, there are unique integers q (quotient) and r (remainder) such that

a = nq + r, with 0 ≤ r < n.

The remainder must be **at least 0 and less than n**. This rule fixes the remainder even when a is negative.

| a | n | a = nq + r | q | r |
|---|---|---|---|---|
| 47 | 5 | 47 = 5 × 9 + 2 | 9 | 2 |
| 125 | 7 | 125 = 7 × 17 + 6 | 17 | 6 |
| −47 | 5 | −47 = 5 × (−10) + 3 | −10 | 3 |
| −38 | 6 | −38 = 6 × (−7) + 4 | −7 | 4 |
| 9 | 12 | 9 = 12 × 0 + 9 | 0 | 9 |

Note that −47 = 5 × (−9) − 2 is **not** the division algorithm, because the "remainder" −2 is negative. We go one step further down, to q = −10, so that r = 3 lies between 0 and 4.

### 1.1.3 The modulo operator

**Definition.** For an integer a and a positive integer n, **a mod n** is the remainder r when a is divided by n, with 0 ≤ r < n. The number n is the **modulus**.

So 47 mod 5 = 2, 125 mod 7 = 6, −47 mod 5 = 3 and −38 mod 6 = 4. The possible values of a mod n are only 0, 1, 2, …, n − 1. Arithmetic in which we keep only these remainders is called **modular arithmetic** (or "clock arithmetic"). The value of a mod n is 0 exactly when n divides a.

**Quick method for a negative number.** Find |a| mod n = s. If s = 0 the answer is 0; otherwise a mod n = n − s.
For −47 mod 5: 47 mod 5 = 2, so −47 mod 5 = 5 − 2 = 3. For −38 mod 6: 38 mod 6 = 2, so −38 mod 6 = 6 − 2 = 4.

**Example 1.** Find (i) 200 mod 9 (ii) −200 mod 9 (iii) 84 mod 12 (iv) 5 mod 8.

Solution. (i) 200 = 9 × 22 + 2, so 200 mod 9 = 2. (ii) 200 mod 9 = 2, so −200 mod 9 = 9 − 2 = 7. Check: −200 = 9 × (−23) + 7. (iii) 84 = 12 × 7 + 0, so 84 mod 12 = 0. (iv) 5 = 8 × 0 + 5, so 5 mod 8 = 5 (a number smaller than n is its own remainder).

### 1.1.4 Modular addition, subtraction and multiplication

The key fact is that we may reduce the numbers first and then operate.

**Rules.** For integers a, b and a positive integer n:

1. (a + b) mod n = [(a mod n) + (b mod n)] mod n
2. (a − b) mod n = [(a mod n) − (b mod n)] mod n
3. (a × b) mod n = [(a mod n) × (b mod n)] mod n

**Reason.** Write a = nq₁ + r₁ and b = nq₂ + r₂. Then

- a + b = n(q₁ + q₂) + (r₁ + r₂), so a + b leaves the same remainder as r₁ + r₂;
- a − b = n(q₁ − q₂) + (r₁ − r₂), so a − b leaves the same remainder as r₁ − r₂;
- ab = n(nq₁q₂ + q₁r₂ + q₂r₁) + r₁r₂, so ab leaves the same remainder as r₁r₂.

In each case the part that is a multiple of n does not change the remainder. By repeating rule 3, (aᵏ) mod n = [(a mod n)ᵏ] mod n.

**Example 2.** Using a = 38, b = 59 and n = 7, find (a + b) mod 7, (a − b) mod 7 and (a × b) mod 7, and check directly.

Solution. 38 = 7 × 5 + 3 and 59 = 7 × 8 + 3, so 38 mod 7 = 3 and 59 mod 7 = 3.

| Operation | Reduce first | Direct check |
|---|---|---|
| (38 + 59) mod 7 | (3 + 3) mod 7 = 6 | 97 = 7 × 13 + 6 → 6 |
| (38 − 59) mod 7 | (3 − 3) mod 7 = 0 | −21 = 7 × (−3) + 0 → 0 |
| (38 × 59) mod 7 | (3 × 3) mod 7 = 9 mod 7 = 2 | 2242 = 7 × 320 + 2 → 2 |

**Addition table modulo 5.** Each entry is (row + column) mod 5.

| + | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| **0** | 0 | 1 | 2 | 3 | 4 |
| **1** | 1 | 2 | 3 | 4 | 0 |
| **2** | 2 | 3 | 4 | 0 | 1 |
| **3** | 3 | 4 | 0 | 1 | 2 |
| **4** | 4 | 0 | 1 | 2 | 3 |

**Multiplication table modulo 5.** Each entry is (row × column) mod 5.

| × | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| **0** | 0 | 0 | 0 | 0 | 0 |
| **1** | 0 | 1 | 2 | 3 | 4 |
| **2** | 0 | 2 | 4 | 1 | 3 |
| **3** | 0 | 3 | 1 | 4 | 2 |
| **4** | 0 | 4 | 3 | 2 | 1 |

Notice that every row of the addition table contains 0, so every number has an **additive inverse** modulo 5 (for example 2 + 3 ≡ 0). In the multiplication table every non-zero row contains 1, so every non-zero number has a **multiplicative inverse** modulo 5 (2 × 3 = 6 ≡ 1, 4 × 4 = 16 ≡ 1). This happens because 5 is prime. Modulo 6, for example, 2 has no inverse because 2x is always even and can never leave remainder 1 on division by 6.

**Example 3 (large numbers).** Find the remainder when 1234 × 5678 is divided by 9.

Solution. Since 10 leaves remainder 1 on division by 9, every power of 10 does too, so a number leaves the same remainder on division by 9 as the sum of its digits. 1234: 1 + 2 + 3 + 4 = 10 → 1. 5678: 5 + 6 + 7 + 8 = 26 → 8. So (1234 × 5678) mod 9 = (1 × 8) mod 9 = 8. (Directly, 1234 × 5678 = 7006652 and 7 + 0 + 0 + 6 + 6 + 5 + 2 = 26 → 8.)

**Example 4 (unit digit of a power).** Find the last digit of 7²⁰²⁶.

Solution. The last digit is the number mod 10. Powers of 7 mod 10: 7¹ → 7, 7² = 49 → 9, 7³ → 9 × 7 = 63 → 3, 7⁴ → 3 × 7 = 21 → 1. After 7⁴ the cycle 7, 9, 3, 1 repeats. 2026 = 4 × 506 + 2, so 7²⁰²⁶ = (7⁴)⁵⁰⁶ × 7² → 1 × 9 = 9. The last digit is **9**.

### 1.1.5 Applications of modulo arithmetic

**(a) Clock arithmetic.** A 12-hour clock works modulo 12 (with 12 written in place of 0) and a 24-hour clock works modulo 24 (00:00 to 23:00).

![A 12-hour clock: starting at 9 and moving 50 hours forward makes four full turns and two extra steps, so the hand stops at 11, because (9 + 50) mod 12 = 11](diagrams/c12-applied-mathematics/ch01-clock-mod12.svg)

**Example 5.** (i) It is 9 o'clock now. What time will it be after 50 hours? (ii) It is 7 o'clock now. What time was it 30 hours ago? (iii) A meeting starts at 15:00 on a 24-hour clock and a project ends 100 hours later. At what time does it end?

Solution. (i) (9 + 50) mod 12 = 59 mod 12 = 11, since 59 = 12 × 4 + 11. It will be **11 o'clock**.
(ii) (7 − 30) mod 12 = −23 mod 12. Now 23 mod 12 = 11, so −23 mod 12 = 12 − 11 = 1. It was **1 o'clock**.
(iii) (15 + 100) mod 24 = 115 mod 24 = 19, since 115 = 24 × 4 + 19. The project ends at **19:00 (7 p.m.)**, four days later.

**(b) Days of the week.** Number the days Sunday = 0, Monday = 1, Tuesday = 2, Wednesday = 3, Thursday = 4, Friday = 5, Saturday = 6. Moving k days forward from day d lands on day (d + k) mod 7.

**Example 6.** (i) Today is Wednesday. What day will it be after 100 days? (ii) 26 January 2026 was a Monday. On which day did 15 August 2026 fall?

Solution. (i) (3 + 100) mod 7 = 103 mod 7 = 5, since 103 = 7 × 14 + 5. Day 5 is **Friday**.
(ii) Count the days from 26 January to 15 August 2026 (2026 is not a leap year): January 5 (27th to 31st), February 28, March 31, April 30, May 31, June 30, July 31, August 15. Total = 5 + 28 + 31 + 30 + 31 + 30 + 31 + 15 = 201. Now 201 = 7 × 28 + 5, so (1 + 201) mod 7 = 202 mod 7 = 6, which is **Saturday**.

**(c) Check digits.** Identification numbers such as book numbers (ISBN), bar codes and bank account numbers end in a **check digit** chosen so that a weighted sum of all the digits is divisible by a fixed number. A copying mistake usually spoils this divisibility, so the computer detects the error.

- **ISBN-10:** digits d₁ d₂ … d₁₀ with weights 10, 9, 8, …, 1. Rule: 10d₁ + 9d₂ + 8d₃ + … + 2d₉ + 1d₁₀ ≡ 0 (mod 11). If the check digit has to be 10, it is written as **X**.
- **ISBN-13:** digits d₁ … d₁₃ with weights 1, 3, 1, 3, …, 1. Rule: the weighted sum ≡ 0 (mod 10).

**Example 7.** Find the check digit of the ISBN-10 81-7450-382-?.

Solution. Weighted sum of the first nine digits: 10(8) + 9(1) + 8(7) + 7(4) + 6(5) + 5(0) + 4(3) + 3(8) + 2(2) = 80 + 9 + 56 + 28 + 30 + 0 + 12 + 24 + 4 = 243. We need 243 + d₁₀ ≡ 0 (mod 11). Since 243 = 11 × 22 + 1, we need 1 + d₁₀ ≡ 0, so d₁₀ = 10. The check digit is written **X**: the ISBN is 81-7450-382-X.

**Example 8.** Is 978-93-86451-27-9 a valid ISBN-13?

Solution. Multiply the digits alternately by 1 and 3:

| Digit | 9 | 7 | 8 | 9 | 3 | 8 | 6 | 4 | 5 | 1 | 2 | 7 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Weight | 1 | 3 | 1 | 3 | 1 | 3 | 1 | 3 | 1 | 3 | 1 | 3 | 1 |
| Product | 9 | 21 | 8 | 27 | 3 | 24 | 6 | 12 | 5 | 3 | 2 | 21 | 9 |

Sum = 150, and 150 mod 10 = 0. The number is **valid**.

## 1.2 Congruence Modulo

### 1.2.1 Definition

Let n be a positive integer. Two integers a and b are **congruent modulo n**, written

**a ≡ b (mod n)**,

if n divides a − b, that is, if a − b = kn for some integer k. If n does not divide a − b we write a ≢ b (mod n). The symbol ≡ is read "is congruent to".

**Three equivalent statements.** For a positive integer n, the following say the same thing:

1. a ≡ b (mod n)
2. n divides (a − b), i.e. a = b + kn for some integer k
3. a and b leave the same remainder on division by n, i.e. a mod n = b mod n

Reason for (2) ⇔ (3): write a = nq₁ + r₁ and b = nq₂ + r₂ with 0 ≤ r₁, r₂ < n. Then a − b = n(q₁ − q₂) + (r₁ − r₂), where −n < r₁ − r₂ < n. This is a multiple of n exactly when r₁ − r₂ = 0.

Note the difference in notation: "a mod n" (an operation) is a **number** between 0 and n − 1, whereas "a ≡ b (mod n)" is a **statement** that can be true or false. Also, a ≡ (a mod n) (mod n) always: every integer is congruent to its own remainder.

**Example 9.** Which are true? (i) 38 ≡ 14 (mod 12) (ii) −8 ≡ 7 (mod 5) (iii) 25 ≡ 12 (mod 4) (iv) 47 ≡ 2 (mod 9)

Solution. (i) 38 − 14 = 24 = 12 × 2: **true**. (ii) −8 − 7 = −15 = 5 × (−3): **true**. (iii) 25 − 12 = 13, not a multiple of 4: **false**; 25 ≢ 12 (mod 4). (iv) 47 − 2 = 45 = 9 × 5: **true**.

### 1.2.2 Properties of congruence

Let n be a positive integer and a, b, c, d integers.

**P1. Congruence is an equivalence relation.**

- Reflexive: a ≡ a (mod n), since a − a = 0 = 0 × n.
- Symmetric: if a ≡ b then b ≡ a, since b − a = −(a − b) = (−k)n.
- Transitive: if a ≡ b and b ≡ c then a ≡ c, since a − c = (a − b) + (b − c) = kn + mn = (k + m)n.

**P2. Same operation on both sides.** If a ≡ b (mod n), then for any integer c:
a + c ≡ b + c, a − c ≡ b − c and ac ≡ bc (mod n).
Reason: (a + c) − (b + c) = a − b and ac − bc = c(a − b), both multiples of n.

**P3. Adding, subtracting and multiplying congruences.** If a ≡ b and c ≡ d (mod n), then
a + c ≡ b + d, a − c ≡ b − d and ac ≡ bd (mod n).
Reason for the product: ac − bd = ac − bc + bc − bd = c(a − b) + b(c − d), a sum of two multiples of n.

**P4. Powers.** If a ≡ b (mod n), then aᵏ ≡ bᵏ (mod n) for every positive integer k (apply P3 repeatedly with c = a, d = b).

**P5. Cancellation needs care.** If ac ≡ bc (mod n) and gcd(c, n) = 1, then a ≡ b (mod n). Without the condition the cancellation can fail: 2 × 3 ≡ 2 × 8 (mod 10), because 16 − 6 = 10, but 3 ≢ 8 (mod 10). In general, ac ≡ bc (mod n) gives a ≡ b (mod n/d), where d = gcd(c, n); here 3 ≡ 8 (mod 5) is true.

**P6. Smaller modulus.** If a ≡ b (mod n) and m divides n, then a ≡ b (mod m). For example 38 ≡ 14 (mod 12) gives 38 ≡ 14 (mod 3), (mod 4) and (mod 6).

P3 and P4 are what make remainder problems short: we replace a big number by a small number congruent to it, or better still by 1 or −1.

**Example 10.** Find the remainder when 2⁵⁰ is divided by 7.

Solution. 2³ = 8 ≡ 1 (mod 7). Since 50 = 3 × 16 + 2, 2⁵⁰ = (2³)¹⁶ × 2² ≡ 1¹⁶ × 4 = 4 (mod 7). The remainder is **4**.

**Example 11.** Find the remainder when 5⁹⁹ is divided by 13.

Solution. 5² = 25 = 26 − 1, so 5² ≡ −1 (mod 13) and 5⁴ ≡ (−1)² = 1 (mod 13). Since 99 = 4 × 24 + 3, 5⁹⁹ = (5⁴)²⁴ × 5³ ≡ 1 × 125 (mod 13). And 125 = 13 × 9 + 8. The remainder is **8**.

**Example 12.** Prove that 2³ⁿ − 1 is divisible by 7 for every natural number n.

Solution. 2³ = 8 ≡ 1 (mod 7). By P4, 2³ⁿ = (2³)ⁿ ≡ 1ⁿ = 1 (mod 7). By P2, 2³ⁿ − 1 ≡ 0 (mod 7), so 7 divides 2³ⁿ − 1.

**Example 13.** Find the remainder when 1! + 2! + 3! + … + 100! is divided by 12.

Solution. 4! = 24 ≡ 0 (mod 12), and every k! with k ≥ 4 contains 4! as a factor, so k! ≡ 0 (mod 12) for k ≥ 4. The sum ≡ 1! + 2! + 3! = 1 + 2 + 6 = 9 (mod 12). The remainder is **9**.

**Example 14.** Find the remainder when 17 × 23 × 29 is divided by 5.

Solution. 17 ≡ 2, 23 ≡ 3, 29 ≡ 4 (mod 5). Product ≡ 2 × 3 × 4 = 24 ≡ 4 (mod 5). The remainder is **4**. (Check: 17 × 23 × 29 = 11339 = 5 × 2267 + 4.)

**Divisibility tests from congruence.** Since 10 ≡ 1 (mod 9), every power 10ᵏ ≡ 1 (mod 9), so a number is congruent to its digit sum modulo 9 (and modulo 3). Since 10 ≡ −1 (mod 11), 10ᵏ ≡ (−1)ᵏ, so a number is congruent modulo 11 to the alternating sum of its digits taken from the units digit: for 918082, 2 − 8 + 0 − 8 + 1 − 9 = −22 ≡ 0, so 11 divides 918082.

### 1.2.3 Residue classes (equivalence classes)

Because congruence modulo n is an equivalence relation on ℤ, it splits ℤ into equivalence classes. The class of a is

[a] = {x ∈ ℤ : x ≡ a (mod n)} = {…, a − 2n, a − n, a, a + n, a + 2n, …},

called the **residue class** (or congruence class) of a modulo n. Every integer has exactly one remainder 0, 1, …, n − 1, so there are **exactly n residue classes**: [0], [1], …, [n − 1]. They are pairwise disjoint and together make up the whole of ℤ.

**Residue classes modulo 4:**

| Class | Members | Form |
|---|---|---|
| [0] | …, −8, −4, 0, 4, 8, 12, … | 4k |
| [1] | …, −7, −3, 1, 5, 9, 13, … | 4k + 1 |
| [2] | …, −6, −2, 2, 6, 10, 14, … | 4k + 2 |
| [3] | …, −5, −1, 3, 7, 11, 15, … | 4k + 3 |

A set containing exactly one number from each class is a **complete residue system** modulo n. The standard one is {0, 1, 2, …, n − 1}, also written ℤₙ. Another complete residue system modulo 4 is {8, −3, 6, 11}, one from each row.

Any member of a class can stand for the whole class: [3] = [7] = [−1] modulo 4. Two classes are either the same or have nothing in common. Modulo 2, the two classes are the even integers [0] and the odd integers [1].

**Example 15.** Modulo 4, to which class does −13 belong? Modulo 7, are 45 and −4 in the same class?

Solution. −13 = 4 × (−4) + 3, so −13 ∈ [3]. For the second part, 45 − (−4) = 49 = 7 × 7, so 45 ≡ −4 (mod 7): yes, both lie in [3] modulo 7 (45 = 7 × 6 + 3 and −4 = 7 × (−1) + 3).

### 1.2.4 Linear congruences ax ≡ b (mod n)

A **linear congruence** in one unknown is a statement ax ≡ b (mod n). Solving it means finding all integers x that make it true. If x₀ works, then so does every x₀ + kn, so solutions are counted as residue classes modulo n.

**Theorem.** Let d = gcd(a, n).

- If d does not divide b, the congruence has **no solution**.
- If d divides b, it has **exactly d solutions** modulo n. If x₀ is one of them, they are x₀, x₀ + n/d, x₀ + 2n/d, …, x₀ + (d − 1)n/d.

Reason for "no solution": ax ≡ b (mod n) means ax − b = kn, so b = ax − kn. Since d divides both a and n, d must divide b.

**Multiplicative inverse.** When gcd(a, n) = 1, there is an integer a′ with aa′ ≡ 1 (mod n), called the inverse of a modulo n. Multiplying ax ≡ b by a′ gives x ≡ a′b (mod n): exactly one solution.

**Methods of solving.**

1. **Trial**: when n is small, test x = 0, 1, …, n − 1.
2. **Add multiples of n to b** until the result is divisible by a: ax ≡ b + kn.
3. **Inverse**: find a′ with aa′ ≡ 1 and compute x ≡ a′b.
4. When d = gcd(a, n) > 1 and d divides b, **divide a, b and n by d**, solve the reduced congruence modulo n/d, then list the d solutions modulo n.

**Example 16.** Solve 3x ≡ 4 (mod 7).

Solution. gcd(3, 7) = 1, so there is exactly one solution modulo 7.
Method 2: the numbers 4, 4 + 7 = 11, 4 + 14 = 18 are all ≡ 4 (mod 7), and 18 is divisible by 3. So 3x ≡ 18 and, cancelling 3 (allowed by P5, since gcd(3, 7) = 1), x ≡ 6 (mod 7).
Method 3: 3 × 5 = 15 ≡ 1 (mod 7), so 3′ = 5. x ≡ 5 × 4 = 20 ≡ 6 (mod 7).
Check: 3 × 6 = 18 = 7 × 2 + 4. ✓ Solution: x ≡ 6 (mod 7), i.e. x = 7k + 6.

**Example 17.** Solve 5x ≡ 3 (mod 8).

Solution. gcd(5, 8) = 1. 5 × 5 = 25 = 3 × 8 + 1, so 5 is its own inverse modulo 8. x ≡ 5 × 3 = 15 ≡ 7 (mod 8). Check: 5 × 7 = 35 = 4 × 8 + 3. ✓

**Example 18.** Solve 4x ≡ 6 (mod 10).

Solution. d = gcd(4, 10) = 2, and 2 divides 6, so there are 2 solutions modulo 10. Divide through by 2: 2x ≡ 3 (mod 5). Since 2 × 3 = 6 ≡ 1 (mod 5), 2′ = 3 and x ≡ 9 ≡ 4 (mod 5). Modulo 10 the solutions are x ≡ 4 and x ≡ 4 + 5 = 9. Check: 4 × 4 = 16 ≡ 6 and 4 × 9 = 36 ≡ 6 (mod 10). ✓

**Example 19.** Show that 6x ≡ 5 (mod 9) has no solution.

Solution. gcd(6, 9) = 3, and 3 does not divide 5. Indeed 6x − 5 = 9k would make 5 = 6x − 9k a multiple of 3, which is false. There is **no solution**.

**Example 20.** Solve 12x ≡ 18 (mod 30).

Solution. d = gcd(12, 30) = 6, and 6 divides 18: six solutions modulo 30. Dividing by 6: 2x ≡ 3 (mod 5), which gives x ≡ 4 (mod 5) (as in Example 18). The step is n/d = 5, so x ≡ 4, 9, 14, 19, 24, 29 (mod 30).

**Example 21 (word problem).** When a positive integer is multiplied by 7 and divided by 12, the remainder is 5. Find the smallest such integer.

Solution. We need 7x ≡ 5 (mod 12). gcd(7, 12) = 1. 7 × 7 = 49 = 4 × 12 + 1, so 7′ = 7 and x ≡ 35 ≡ 11 (mod 12). The smallest positive integer is **11**. Check: 7 × 11 = 77 = 6 × 12 + 5. ✓

## 1.3 Alligation and Mixture

### 1.3.1 Mean price of a mixture

When different quantities of a commodity at different prices are mixed, the **mean price** (cost price of one unit of the mixture) is the weighted average

Mean price = (total cost of all ingredients) ÷ (total quantity) = (q₁p₁ + q₂p₂ + … ) ÷ (q₁ + q₂ + …).

**Example 22.** 20 kg of rice at ₹50/kg is mixed with 30 kg at ₹60/kg. Find the mean price.

Solution. Total cost = 20 × 50 + 30 × 60 = 1000 + 1800 = ₹2800. Total quantity = 50 kg. Mean price = 2800 ÷ 50 = **₹56 per kg**. The mean always lies between the two prices and is nearer to the price of the larger quantity.

### 1.3.2 The rule of alligation

**Alligation** is the reverse problem: given the two prices and the desired mean price, find the **ratio** in which the ingredients must be mixed.

**Rule of alligation.** If an ingredient with cheaper price c is mixed with an ingredient with dearer price d to give a mixture of mean price m (where c < m < d), then

**Quantity of cheaper : Quantity of dearer = (d − m) : (m − c).**

**Proof.** Take x units of the cheaper and y units of the dearer. The mixture's cost equals the cost of its parts:

cx + dy = m(x + y) ⇒ dy − my = mx − cx ⇒ y(d − m) = x(m − c) ⇒ x : y = (d − m) : (m − c).

Each ingredient's share is the distance of the **other** price from the mean. In words, the gain made on the cheaper part, (m − c) per unit, balances the loss on the dearer part, (d − m) per unit.

The working is usually set out as a cross:

![The alligation cross for rice at ₹42 and ₹54 mixed to a mean of ₹46: subtracting across the diagonals gives 8 for the cheaper and 4 for the dearer, so the ratio is 2 : 1](diagrams/c12-applied-mathematics/ch01-alligation-cross.svg)

The rule works for **any weighted average**: price per kg, percentage concentration, fraction of milk in a mixture, average marks, rates of interest, or profit percentages.

**Example 23.** In what ratio must rice at ₹42/kg be mixed with rice at ₹54/kg so that the mixture is worth ₹46/kg?

Solution. c = 42, d = 54, m = 46. Cheaper : dearer = (54 − 46) : (46 − 42) = 8 : 4 = **2 : 1**.
Check: 2 kg at ₹42 and 1 kg at ₹54 cost 84 + 54 = ₹138 for 3 kg, which is ₹46 per kg. ✓

**Example 24.** How many kilograms of tea at ₹320/kg must be mixed with 30 kg of tea at ₹400/kg so that the mixture is worth ₹350/kg?

Solution. Cheaper : dearer = (400 − 350) : (350 − 320) = 50 : 30 = 5 : 3. With 30 kg of the dearer tea, the cheaper tea needed = 30 × 5/3 = **50 kg**.
Check: 50 × 320 + 30 × 400 = 16000 + 12000 = 28000; 28000 ÷ 80 = 350. ✓

### 1.3.3 Mixtures with profit or loss

If the selling price of the mixture and the profit (or loss) are given, first find the **cost price of the mixture**, which is the mean price, then apply the rule.

CP of mixture = SP × 100/(100 + gain %), or SP × 100/(100 − loss %).

**Example 25.** A grocer mixes sugar costing ₹40/kg with sugar costing ₹48/kg and sells the mixture at ₹50.60/kg, gaining 10%. In what ratio did he mix them?

Solution. CP of mixture = 50.60 × 100/110 = ₹46/kg. Cheaper : dearer = (48 − 46) : (46 − 40) = 2 : 6 = **1 : 3**.

**Example 26 (water and milk).** A milkman buys milk at ₹60 per litre, adds water, and sells the mixture at ₹60 per litre, making a profit of 25%. Find the ratio of water to milk in the mixture.

Solution. CP of the mixture = 60 × 100/125 = ₹48 per litre. Water is the cheaper ingredient with c = 0, and milk is the dearer, d = 60. Water : milk = (60 − 48) : (48 − 0) = 12 : 48 = **1 : 4**. Water is one-fifth of the mixture; in other words, the milkman adds 250 mL of water to every litre of milk.

### 1.3.4 Concentrations, mixtures of mixtures and other averages

**Example 27.** A chemist has a 30% alcohol solution and a 60% alcohol solution. In what ratio should they be mixed to get a 40% solution? How much of the 30% solution is needed with 12 litres of the 60% solution?

Solution. Weaker : stronger = (60 − 40) : (40 − 30) = 20 : 10 = 2 : 1. With 12 L of the 60% solution, use 12 × 2 = **24 L** of the 30% solution. Check: alcohol = 0.3 × 24 + 0.6 × 12 = 7.2 + 7.2 = 14.4 L in 36 L, which is 40%. ✓

**Example 28 (mixture of mixtures).** Vessel A contains milk and water in the ratio 5 : 3, and vessel B contains them in the ratio 2 : 3. In what ratio should the contents of A and B be mixed to obtain a mixture with milk and water in equal amounts?

Solution. Work with the **fraction of milk**. In A it is 5/8, in B it is 2/5, and in the required mixture it is 1/2. B is the "cheaper" (less milk) and A the "dearer".
B : A = (5/8 − 1/2) : (1/2 − 2/5) = 1/8 : 1/10 = 10 : 8 = 5 : 4. So **A : B = 4 : 5**.
Check: from 4 L of A, milk = 2.5 L; from 5 L of B, milk = 2 L. Total milk 4.5 L in 9 L, which is one-half. ✓

**Example 29 (interest rates).** ₹16,000 is lent in two parts, one at 8% and the other at 12% simple interest per annum. The total yearly interest is 9.5% of the whole sum. Find the two parts.

Solution. Part at 8% : part at 12% = (12 − 9.5) : (9.5 − 8) = 2.5 : 1.5 = 5 : 3. Parts: 16000 × 5/8 = **₹10,000 at 8%** and 16000 × 3/8 = **₹6,000 at 12%**. Check: 800 + 720 = ₹1520 = 9.5% of ₹16,000. ✓

**Example 30 (adding one component).** 60 litres of a mixture contain milk and water in the ratio 2 : 1. How much water must be added to make the ratio 1 : 2?

Solution. Milk = 40 L, water = 20 L. Milk is unchanged, so in the new mixture water = 2 × 40 = 80 L. Water to be added = 80 − 20 = **60 L**.

### 1.3.5 Three or more ingredients

When more than two ingredients are mixed to a given mean, **pair each ingredient cheaper than the mean with one dearer than the mean** and apply the rule to each pair. Then add the shares of each ingredient. Because the pairing can be done in more than one way, such problems have more than one correct answer.

**Example 31.** Wheat at ₹24, ₹28 and ₹36 per kg is to be mixed to give a mixture worth ₹30/kg. Find a suitable ratio.

Solution. Mean m = 30. Cheaper: 24 and 28. Dearer: 36.

- Pair (24, 36): 24 gets 36 − 30 = 6, 36 gets 30 − 24 = 6.
- Pair (28, 36): 28 gets 36 − 30 = 6, 36 gets 30 − 28 = 2.

Totals: ₹24 wheat 6, ₹28 wheat 6, ₹36 wheat 6 + 2 = 8. Ratio 6 : 6 : 8 = **3 : 3 : 4**.
Check: (3 × 24 + 3 × 28 + 4 × 36)/10 = (72 + 84 + 144)/10 = 300/10 = 30. ✓

**Example 32.** Three varieties of pulses costing ₹80, ₹90 and ₹120 per kg are mixed in the ratio 2 : 3 : 5. Find the mean price.

Solution. Mean = (2 × 80 + 3 × 90 + 5 × 120)/(2 + 3 + 5) = (160 + 270 + 600)/10 = 1030/10 = **₹103 per kg**.

### 1.3.6 Repeated removal and replacement

A container holds x litres of a pure liquid (say milk). Each time, y litres are taken out and replaced by y litres of water. After the first operation, the milk left is x − y = x(1 − y/x). The container is again full (x litres), and the fraction of milk in it is (1 − y/x). Each later removal takes away y/x of whatever milk is present, so the milk is multiplied by (1 − y/x) every time. After n operations:

**Milk left = x(1 − y/x)ⁿ**, and **Milk left/Total = (1 − y/x)ⁿ**.

The formula also works if the container started with a mixture: the quantity of the liquid being removed (milk) after n operations = (initial quantity of milk) × (1 − y/x)ⁿ, provided water is added each time. Do not subtract y litres of milk at each step; after the first step you remove a mixture, not pure milk.

**Example 33.** A container has 80 litres of milk. 8 litres are drawn out and replaced by water. This is done three times in all. Find the milk left and the final ratio of milk to water.

Solution. x = 80, y = 8, so 1 − y/x = 1 − 1/10 = 9/10.
Milk left = 80 × (9/10)³ = 80 × 0.729 = **58.32 L**. Water = 80 − 58.32 = 21.68 L.
Milk : water = 58.32 : 21.68 = 729 : 271 (the ratio (9/10)³ : 1 − (9/10)³).

| After operation | Milk (L) | Water (L) |
|---|---|---|
| 0 | 80 | 0 |
| 1 | 72 | 8 |
| 2 | 64.8 | 15.2 |
| 3 | 58.32 | 21.68 |

**Example 34.** A vessel full of 64 L of juice has some juice drawn off and replaced by water. The operation is repeated once more. The vessel then holds juice and water in the ratio 49 : 15. How much was drawn off each time?

Solution. After two operations juice = 64 × 49/64 = 49 L. So 64(1 − y/64)² = 49 ⇒ (1 − y/64)² = 49/64 ⇒ 1 − y/64 = 7/8 ⇒ y/64 = 1/8 ⇒ y = **8 L**.

**Example 35.** A cask contains 100 L of acid. Each time 10 L is taken out and replaced by water. After how many operations does the acid first fall below 70 L?

Solution. Acid after n operations = 100 × (0.9)ⁿ. n = 1: 90; n = 2: 81; n = 3: 72.9; n = 4: 65.61. The acid first falls below 70 L after **4 operations**.

## 1.4 Numerical Problems

### 1.4.1 Boats and streams

**Terms.** Still water: water with no current. **Stream** or current: moving water. **Downstream**: in the direction of the stream; the stream helps the boat. **Upstream**: against the stream; the stream slows the boat.

Let the speed of the boat in still water be u and the speed of the stream be v (u > v).

- Downstream speed D = u + v
- Upstream speed U = u − v
- Adding and subtracting: **u = (D + U)/2** and **v = (D − U)/2**
- Average speed for a round trip of equal distances = 2DU/(D + U) = (u + v)(u − v)/u = (u² − v²)/u

The average-speed result comes from total distance ÷ total time = 2s ÷ (s/D + s/U) = 2DU/(D + U). It is always less than u, so a round trip on a river takes longer than the same trip in still water.

Remember time = distance ÷ speed, and to change km/h to m/s multiply by 5/18.

**Example 36.** A boat's speed in still water is 12 km/h and the stream flows at 3 km/h. Find the time to go 45 km downstream and come back.

Solution. D = 15 km/h, U = 9 km/h. Time = 45/15 + 45/9 = 3 + 5 = **8 hours**.

**Example 37.** A boat covers 36 km downstream in 3 hours and 24 km upstream in 4 hours. Find the speed of the boat in still water and of the stream.

Solution. D = 36/3 = 12 km/h, U = 24/4 = 6 km/h. u = (12 + 6)/2 = **9 km/h**, v = (12 − 6)/2 = **3 km/h**.

**Example 38.** A man rows at 6 km/h in still water. The river flows at 2 km/h, and he takes 3 hours to row to a place and back. How far is the place?

Solution. D = 8 km/h, U = 4 km/h. Let the distance be d km. d/8 + d/4 = 3 ⇒ 3d/8 = 3 ⇒ d = **8 km**.

**Example 39.** A man takes twice as long to row a distance upstream as to row the same distance downstream. Find the ratio of the speed of the boat in still water to the speed of the stream.

Solution. Equal distance, so time is inversely proportional to speed: D = 2U, i.e. u + v = 2(u − v) ⇒ u = 3v. So u : v = **3 : 1**.

**Example 40.** A boat goes 40 km upstream and 55 km downstream in 13 hours. It goes 30 km upstream and 44 km downstream in 10 hours. Find the speeds of the boat in still water and of the stream.

Solution. Let 1/U = a and 1/D = b. Then 40a + 55b = 13 and 30a + 44b = 10.
Multiply the first by 3 and the second by 4: 120a + 165b = 39 and 120a + 176b = 40. Subtract: 11b = 1, so b = 1/11 and D = 11 km/h. Then 40a = 13 − 55/11 = 8, so a = 1/5 and U = 5 km/h.
u = (11 + 5)/2 = **8 km/h**, v = (11 − 5)/2 = **3 km/h**. The average speed for a round trip is (64 − 9)/8 = 55/8 = 6.875 km/h.

### 1.4.2 Pipes and cisterns

**Terms.** An **inlet** fills a tank (cistern); an **outlet** or a **leak** empties it.

**Basic idea.** If a pipe fills a full tank in x hours, it fills **1/x of the tank per hour**. If an outlet empties a full tank in y hours, it empties **1/y per hour**. Work done by pipes running together is added, with outlets counted as negative:

- Inlets of x and y hours together: 1/x + 1/y = (x + y)/(xy) per hour, so the tank fills in **xy/(x + y)** hours.
- Inlet x hours and outlet y hours (y > x) together: 1/x − 1/y per hour, so the tank fills in **xy/(y − x)** hours.
- If a pipe takes x hours but with a leak takes t hours, the leak alone empties the full tank in **xt/(t − x)** hours.

A second method, the **LCM (capacity) method**, takes the capacity of the tank as the LCM of the times and works in "units".

**Example 41.** Pipe A fills a tank in 12 hours and pipe B fills it in 15 hours. How long do they take together?

Solution. Per hour: 1/12 + 1/15 = (5 + 4)/60 = 9/60 = 3/20. Time = 20/3 h = **6 h 40 min**.
LCM method: let the tank be 60 units. A fills 5 units/h, B fills 4 units/h; together 9 units/h. Time = 60/9 = 20/3 h. ✓

**Example 42.** An inlet fills a tank in 10 hours and an outlet empties it in 15 hours. If both are opened together on an empty tank, when will it be full?

Solution. Net per hour = 1/10 − 1/15 = (3 − 2)/30 = 1/30. The tank is full in **30 hours**.

**Example 43.** A pipe fills a tank in 8 hours. Because of a leak at the bottom, it takes 10 hours. In how long would the leak empty a full tank?

Solution. Leak per hour = 1/8 − 1/10 = (5 − 4)/40 = 1/40. The leak empties the full tank in **40 hours**.

**Example 44.** Pipes A and B fill a tank in 20 and 30 minutes, and pipe C empties it in 15 minutes. If all three are opened together, when will the empty tank be full?

Solution. Net per minute = 1/20 + 1/30 − 1/15 = (3 + 2 − 4)/60 = 1/60. Full in **60 minutes**.

**Example 45.** Pipes A and B fill a tank in 12 and 18 minutes. Both are opened together, and after some time B is closed. The tank is full in 9 minutes in all. After how long was B closed?

Solution. A runs all 9 minutes and fills 9/12 = 3/4. B must fill the other 1/4. If B runs t minutes, t/18 = 1/4, so t = 4.5. B was closed after **4½ minutes** (4 min 30 s).

**Example 46 (alternate opening).** Pipes A and B fill a tank in 6 hours and 8 hours. They are opened alternately for one hour each, starting with A. When is the tank full?

Solution. In each 2-hour cycle: 1/6 + 1/8 = 7/24. After 3 cycles (6 hours): 21/24 = 7/8 is full; 1/8 remains. In the 7th hour A is open, and it fills 1/6 in an hour, which is more than 1/8, so it finishes during this hour. Time needed = (1/8) ÷ (1/6) = 6/8 = 3/4 h. Total = 6 + 3/4 = **6 h 45 min**. (Do not simply divide the tank by the cycle rate; check whether the last part is finished in the middle of a cycle.)

**Example 47 (capacity).** A leak can empty a full tank in 6 hours. An inlet that brings in 4 litres per minute is opened, and now the full tank empties in 8 hours. Find the capacity of the tank.

Solution. Let the capacity be C litres. The inlet brings 4 × 60 = 240 L per hour. Leak rate = C/6 L/h. Net emptying rate = C/6 − 240 = C/8. So C(1/6 − 1/8) = 240 ⇒ C/24 = 240 ⇒ C = **5760 litres**.

### 1.4.3 Races and games

**Terms used in races.**

- **Race:** a contest of speed over a fixed distance; the **winning post** is the finishing point.
- **"A gives B a start of x m":** B begins x m ahead of A, so in a race of L m, B runs only L − x m while A runs L m.
- **"A gives B a start of t seconds":** B starts t s before A.
- **"A beats B by x m":** when A reaches the winning post, B is still x m behind it.
- **"A beats B by t seconds":** B reaches the winning post t s after A.
- **Dead heat:** both reach the winning post at the same moment; no one wins.

**Useful results.**

- If A beats B by x m **or** by t s, then B covers those x m in t s, so **B's speed = x/t**.
- In the time A runs L, B runs L − x; so **speed of A : speed of B = L : (L − x)**.
- For A, B, C in the same race: (A : C) = (A : B) × (B : C).

**Games of points.** "In a game of 100, A can give B 20 points" means that when A scores 100 points, B scores only 80. So A : B = 100 : 80 for rates of scoring.

**Example 48.** In a 1 km race, A beats B by 40 m or by 8 seconds. Find each runner's time and A's speed.

Solution. B covers 40 m in 8 s, so B's speed = 5 m/s. B's time for 1000 m = 1000/5 = 200 s. A finishes 8 s earlier: **192 s** (3 min 12 s), and B takes **200 s** (3 min 20 s). A's speed = 1000/192 = 125/24 ≈ **5.21 m/s**.

**Example 49.** A runs 4/3 times as fast as B. What start should A give B in a 100 m race so that the race ends in a dead heat?

Solution. Speeds A : B = 4 : 3. In the time A runs 100 m, B runs 75 m. B must start 100 − 75 = **25 m** ahead.

**Example 50.** In a 200 m race A beats B by 20 m, and in a 200 m race B beats C by 20 m. By how much does A beat C in a 200 m race?

Solution. When A runs 200, B runs 180. When B runs 200, C runs 180, so when B runs 180, C runs 180 × 180/200 = 162. So when A runs 200, C runs 162. A beats C by **38 m** (not 40 m).

**Example 51.** A runs 1 km in 3 min 10 s and B in 3 min 20 s. By what distance does A beat B?

Solution. A takes 190 s and B takes 200 s. In 190 s, B covers 1000 × 190/200 = 950 m. A beats B by **50 m** (or by 10 seconds).

**Example 52 (dead heat with start).** A runs 1¾ times as fast as B. If A gives B a start of 84 m, how long should the race be so that both reach the winning post together?

Solution. Speeds A : B = 7/4 : 1 = 7 : 4. Let the race be d m; A runs d and B runs d − 84 in the same time, so d/7 = (d − 84)/4 ⇒ 4d = 7d − 588 ⇒ d = **196 m**.

**Example 53 (game of points).** In a game of 100 points, A can give B 20 points and C 28 points. How many points can B give C in a game of 100?

Solution. When A scores 100, B scores 80 and C scores 72. So B : C = 80 : 72 = 100 : 90. When B scores 100, C scores 90; B can give C **10 points**.

**Example 54.** At billiards, A can give B 15 points in 60, and A can give C 20 points in 60. How many points can B give C in a game of 90?

Solution. A : B = 60 : 45 and A : C = 60 : 40, so B : C = 45 : 40. In a game of 90, when B scores 90, C scores 90 × 40/45 = 80. B can give C **10 points** in 90.

## 1.5 Numerical Inequalities

### 1.5.1 Inequalities and real-life statements

An **inequality** is a statement that two quantities are not equal, using one of the signs < (less than), > (greater than), ≤ (less than or equal to), ≥ (greater than or equal to) or ≠ (not equal to). Statements with < or > are **strict**; those with ≤ or ≥ are **slack**. An inequality containing an unknown, such as 3x − 7 > 5, is an **inequation**; the values of the unknown that make it true form its **solution set**.

**Translating words into symbols:**

| Statement | Inequality |
|---|---|
| A voter's age a must be at least 18 years | a ≥ 18 |
| The fare f is not more than ₹500 | f ≤ 500 |
| Speed s must not exceed 60 km/h | s ≤ 60 |
| More than 5 members (m) attended | m > 5 |
| Marks x lie between 30 and 40, both included | 30 ≤ x ≤ 40 |
| Temperature T (in °C) is below freezing | T < 0 |
| Profit P is positive | P > 0 |
| A lift carries at most 544 kg; n people of 68 kg each | 68n ≤ 544 |

Key words: "at least", "minimum", "not less than" → ≥; "at most", "maximum", "not more than", "does not exceed" → ≤.

**Interval notation.** a < x < b is written (a, b); a ≤ x ≤ b is [a, b]; a ≤ x < b is [a, b); x > a is (a, ∞); x ≤ b is (−∞, b]. A round bracket means the end point is excluded; a square bracket means it is included. ∞ always gets a round bracket.

### 1.5.2 Laws of inequality

For real numbers a, b, c:

1. **Trichotomy:** exactly one of a < b, a = b, a > b is true.
2. **Transitive law:** if a > b and b > c, then a > c.
3. **Adding or subtracting** the same number keeps the sign: a > b ⇒ a + c > b + c and a − c > b − c.
4. **Multiplying or dividing by a positive number** keeps the sign: a > b and c > 0 ⇒ ac > bc and a/c > b/c.
5. **Multiplying or dividing by a negative number reverses the sign:** a > b and c < 0 ⇒ ac < bc and a/c < b/c. For example 5 > 2, but (−1)(5) = −5 < −2 = (−1)(2).
6. **Adding inequalities** in the same direction: a > b and c > d ⇒ a + c > b + d. (Subtracting them is **not** allowed: 10 > 2 and 9 > 1, but 10 − 9 = 1 is not greater than 2 − 1 = 1.)
7. **Reciprocals:** if a and b are both positive (or both negative) and a > b, then 1/a < 1/b. For example 5 > 2 ⇒ 1/5 < 1/2.
8. **Squares and roots of positive numbers:** if a > b > 0, then a² > b² and √a > √b. (This fails for negatives: −3 > −5 but 9 < 25.)

Law 5 is the reason a linear inequation is solved like an equation **except** that the sign is reversed whenever both sides are multiplied or divided by a negative number.

### 1.5.3 Solving linear inequations

**Method.** Remove brackets and fractions (multiply by the positive LCM), collect the variable on one side, then divide by its coefficient, reversing the sign if the coefficient is negative. Finally, take note of the set in which x lies (ℕ, ℤ or ℝ).

**Number line.** Show the solution set by a thick line. Use an **open (hollow) circle** at an end point that is **not** included (< or >) and a **filled (solid) circle** at an end point that **is** included (≤ or ≥).

![Three solution sets on the number line: x > 4 with an open circle at 4 and the ray going right; x ≥ −3 with a filled circle at −3 and the ray going right; −4 ≤ x ≤ 2 as a thick segment with filled circles at both ends](diagrams/c12-applied-mathematics/ch01-number-lines.svg)

**Example 55.** Solve 3x − 7 > 5, x ∈ ℝ.

Solution. 3x > 12 ⇒ x > 4. Solution set (4, ∞): open circle at 4, ray to the right (first line of the figure).

**Example 56.** Solve −2x + 5 ≤ 11, x ∈ ℝ.

Solution. −2x ≤ 6. Dividing by −2 reverses the sign: x ≥ −3. Solution set [−3, ∞): filled circle at −3 (second line of the figure).

**Example 57.** Solve (x − 2)/3 ≥ (2x + 1)/5.

Solution. Multiply both sides by 15 (positive, sign unchanged): 5(x − 2) ≥ 3(2x + 1) ⇒ 5x − 10 ≥ 6x + 3 ⇒ −x ≥ 13 ⇒ x ≤ −13. Solution set (−∞, −13].

**Example 58 (double inequality).** Solve −3 ≤ 4 − 7x/2 ≤ 18.

Solution. Subtract 4 throughout: −7 ≤ −7x/2 ≤ 14. Multiply by 2: −14 ≤ −7x ≤ 28. Divide by −7 and reverse both signs: 2 ≥ x ≥ −4, that is, −4 ≤ x ≤ 2. Solution set [−4, 2] (third line of the figure).

**Example 59 (natural numbers).** Solve 4x + 3 < 19 when (i) x ∈ ℕ (ii) x ∈ ℤ.

Solution. 4x < 16 ⇒ x < 4. (i) x ∈ ℕ: {1, 2, 3}. (ii) x ∈ ℤ: {…, −2, −1, 0, 1, 2, 3}. The same inequation has different solution sets in different number systems.

### 1.5.4 Word problems and comparing situations

**Example 60.** Ravi scored 70 and 75 marks in the first two unit tests. What is the least he must score in the third test to have an average of at least 60?

Solution. Let the third score be x. (70 + 75 + x)/3 ≥ 60 ⇒ 145 + x ≥ 180 ⇒ x ≥ 35. He needs at least **35 marks**.

**Example 61.** Find all pairs of consecutive odd natural numbers, both greater than 10, whose sum is less than 40.

Solution. Let the numbers be x and x + 2, with x odd. x > 10, and x + (x + 2) < 40 ⇒ 2x < 38 ⇒ x < 19. Odd x with 10 < x < 19: 11, 13, 15, 17. Pairs: **(11, 13), (13, 15), (15, 17), (17, 19)**.

**Example 62 (comparing two plans).** Mobile plan A costs ₹150 per month plus ₹0.80 per minute of calls; plan B costs ₹300 per month plus ₹0.50 per minute. For how many minutes of calls is plan A cheaper?

Solution. Let x be the minutes per month. A is cheaper when 150 + 0.8x < 300 + 0.5x ⇒ 0.3x < 150 ⇒ x < 500. Plan A is cheaper for **fewer than 500 minutes**; at exactly 500 minutes both cost ₹550; beyond that B is cheaper.

**Example 63 (break-even).** A firm's cost of making x items is C = 26000 + 30x rupees, and its revenue from selling them is R = 43x rupees. How many items must it sell to make a profit?

Solution. Profit needs R > C: 43x > 26000 + 30x ⇒ 13x > 26000 ⇒ x > 2000. It must sell **more than 2000 items**.

**Example 64.** The temperature in a room is kept between 68°F and 77°F. Find the range in °C, given C = 5(F − 32)/9.

Solution. 68 ≤ F ≤ 77 ⇒ 36 ≤ F − 32 ≤ 45 ⇒ multiply by 5/9 (positive): 20 ≤ C ≤ 25. The range is **20°C to 25°C**.

**Comparing numbers.** Inequality laws also let us compare numbers too large to calculate.

**Example 65.** Which is larger: 2³⁰⁰ or 3²⁰⁰?

Solution. 2³⁰⁰ = (2³)¹⁰⁰ = 8¹⁰⁰ and 3²⁰⁰ = (3²)¹⁰⁰ = 9¹⁰⁰. Since 9 > 8 > 0, 9¹⁰⁰ > 8¹⁰⁰ (law 8, used repeatedly). So **3²⁰⁰ is larger**.

**Example 66.** Which is larger: √7 + √3 or √6 + 2?

Solution. Both are positive, so compare squares (law 8). (√7 + √3)² = 10 + 2√21 and (√6 + 2)² = (√6 + √4)² = 10 + 2√24. Since 24 > 21, √24 > √21. So **√6 + 2 is larger**.

## Summary

- |a| is the distance of a from 0. For n > 0, the division algorithm a = nq + r with 0 ≤ r < n fixes a unique remainder r, and a mod n = r, a number from 0 to n − 1, even for negative a.
- Remainders can be found before or after adding, subtracting or multiplying: (a ± b) mod n and (ab) mod n depend only on a mod n and b mod n.
- Clocks work modulo 12 or 24, weekdays modulo 7, ISBN-10 modulo 11 (weights 10 down to 1), ISBN-13 modulo 10 (weights 1, 3, 1, 3, …).
- a ≡ b (mod n) means n divides a − b, equivalently a and b leave the same remainder on division by n.
- Congruence is reflexive, symmetric and transitive; congruences can be added, subtracted, multiplied and raised to powers. Cancel a common factor c only when gcd(c, n) = 1.
- Congruence modulo n splits ℤ into n residue classes [0], [1], …, [n − 1]; {0, 1, …, n − 1} is a complete residue system.
- ax ≡ b (mod n) has a solution only if d = gcd(a, n) divides b, and then exactly d solutions modulo n.
- Mean price = total cost ÷ total quantity. Rule of alligation: cheaper : dearer = (d − m) : (m − c). It applies to any weighted average.
- Repeated replacement: liquid left = x(1 − y/x)ⁿ.
- Boats: D = u + v, U = u − v, u = (D + U)/2, v = (D − U)/2.
- Pipes: a pipe that takes x hours does 1/x of the job per hour; add inlet rates and subtract outlet and leak rates.
- Races: "A beats B by x m or t s" gives B's speed = x/t; ratios of distances in equal times are ratios of speeds; in a game of 100, "A gives B 20 points" means A : B = 100 : 80.
- Inequations are solved like equations, but the sign reverses on multiplying or dividing by a negative number. Show solutions on a number line with open circles for excluded and filled circles for included end points.

## Key formulas

| Topic | Formula or rule |
|---|---|
| Modulus (absolute value) of an integer a | equals a if a ≥ 0, and −a if a < 0 |
| Division algorithm | a = nq + r, 0 ≤ r < n; a mod n = r |
| Negative number | a < 0: if (−a) mod n = s ≠ 0, then a mod n = n − s (and 0 if s = 0) |
| Modular addition | (a + b) mod n = [(a mod n) + (b mod n)] mod n |
| Modular subtraction | (a − b) mod n = [(a mod n) − (b mod n)] mod n |
| Modular multiplication | (ab) mod n = [(a mod n)(b mod n)] mod n |
| Clock / week | new time = (start + hours) mod 12 or mod 24; new day = (day number + days) mod 7 |
| ISBN-10 | 10d₁ + 9d₂ + … + 1d₁₀ ≡ 0 (mod 11) |
| ISBN-13 | d₁ + 3d₂ + d₃ + 3d₄ + … + d₁₃ ≡ 0 (mod 10) |
| Congruence | a ≡ b (mod n) ⇔ n divides (a − b) ⇔ a mod n = b mod n |
| Powers | a ≡ b (mod n) ⇒ aᵏ ≡ bᵏ (mod n) |
| Linear congruence | ax ≡ b (mod n) solvable ⇔ gcd(a, n) divides b; then gcd(a, n) solutions mod n |
| Mean price | (q₁p₁ + q₂p₂ + …)/(q₁ + q₂ + …) |
| Rule of alligation | cheaper : dearer = (d − m) : (m − c) |
| CP of mixture from SP | SP × 100/(100 + gain%) |
| Repeated replacement | x(1 − y/x)ⁿ left after n operations |
| Boats and streams | D = u + v, U = u − v, u = (D + U)/2, v = (D − U)/2 |
| Round-trip average speed | 2DU/(D + U) = (u² − v²)/u |
| Two inlets | xy/(x + y) |
| Inlet and outlet | xy/(y − x) |
| Leak from slowed filling | xt/(t − x) |
| Races | A beats B by x m or t s ⇒ B's speed = x/t; A : B = L : (L − x) |
| Inequality sign rule | a > b, c < 0 ⇒ ac < bc |

## Common mistakes

- Giving a negative remainder: −47 mod 5 is 3, not −2. The remainder must satisfy 0 ≤ r < n.
- Writing 12 mod 12 = 12 on a clock problem. In arithmetic the answer is 0; on a 12-hour clock face we read 0 as 12 o'clock.
- Forgetting that a passing midnight changes the day in a 24-hour problem: 22:00 + 5 hours is 03:00 of the next day.
- Confusing "a mod n" (a number) with "a ≡ b (mod n)" (a statement).
- Cancelling a common factor in a congruence when it is not coprime to the modulus: 6 ≡ 16 (mod 10) does not give 3 ≡ 8 (mod 10).
- Giving only one solution of ax ≡ b (mod n) when gcd(a, n) = d > 1; there are d solutions modulo n.
- Putting the alligation differences on the wrong side: the cheaper ingredient's share is (d − m), the distance of the **dearer** price from the mean.
- Using the selling price of a mixture as the mean price; first convert SP to CP using the profit or loss.
- In repeated replacement, subtracting y litres of the original liquid every time instead of multiplying by (1 − y/x) each time.
- Taking the average of downstream and upstream speeds as the average speed of a round trip; it is 2DU/(D + U).
- Adding the times of pipes instead of their rates, or adding an outlet's rate instead of subtracting it.
- In alternate-opening problems, not checking whether the tank fills partway through the last hour.
- In "A beats B by 20 m, B beats C by 20 m", answering 40 m for A and C; ratios must be multiplied.
- Forgetting to reverse the inequality sign after multiplying or dividing by a negative number, or using an open circle for ≤ or ≥.

## Exercise solutions

### Modulo arithmetic

**1.** Find (i) 263 mod 9 (ii) −263 mod 9 (iii) (1234 × 5678 + 263) mod 9.

Solution. (i) 263 = 9 × 29 + 2, so 263 mod 9 = **2**. (ii) 263 mod 9 = 2, so −263 mod 9 = 9 − 2 = **7**; check: −263 = 9 × (−30) + 7. (iii) From Example 3, (1234 × 5678) mod 9 = 8, so the total ≡ 8 + 2 = 10 ≡ **1** (mod 9).

**2.** A train leaves a station at 22:00 and the journey takes 39 hours. At what time (24-hour clock) does it arrive, and on which day relative to departure?

Solution. (22 + 39) mod 24 = 61 mod 24. Since 61 = 24 × 2 + 13, the train arrives at **13:00, two days after** the day of departure.

**3.** 1 January 2026 was a Thursday. What day of the week was 1 January 2027?

Solution. 2026 is not a leap year, so there are 365 days from 1 January 2026 to 1 January 2027. 365 = 7 × 52 + 1, so 365 ≡ 1 (mod 7). Thursday is day 4, and (4 + 1) mod 7 = 5, which is **Friday**.

**4.** In the ISBN-10 93-5x71-246-8 one digit x is smudged. Find x.

Solution. Weights 10, 9, …, 1: 10(9) + 9(3) + 8(5) + 7x + 6(7) + 5(1) + 4(2) + 3(4) + 2(6) + 1(8) = 90 + 27 + 40 + 7x + 42 + 5 + 8 + 12 + 12 + 8 = 244 + 7x. We need 244 + 7x ≡ 0 (mod 11). As 244 = 11 × 22 + 2, this is 7x ≡ −2 ≡ 9 (mod 11). The inverse of 7 modulo 11 is 8 (7 × 8 = 56 = 55 + 1), so x ≡ 72 ≡ 6 (mod 11). Since x is a digit, **x = 6**. Check: 244 + 42 = 286 = 11 × 26. ✓

**5.** Find the remainder when 3²⁰²⁶ is divided by 5.

Solution. 3² = 9 ≡ 4 ≡ −1 (mod 5), so 3⁴ ≡ 1 (mod 5). 2026 = 4 × 506 + 2, so 3²⁰²⁶ = (3⁴)⁵⁰⁶ × 3² ≡ 1 × 9 ≡ **4** (mod 5).

### Congruence modulo

**6.** Prove that 3²ⁿ − 1 is divisible by 8 for every natural number n.

Solution. 3² = 9 ≡ 1 (mod 8). Hence 3²ⁿ = (3²)ⁿ = 9ⁿ ≡ 1ⁿ = 1 (mod 8), so 3²ⁿ − 1 ≡ 0 (mod 8): 8 divides 3²ⁿ − 1. (For n = 1, 2, 3: 8, 80, 728, each a multiple of 8.)

**7.** If a ≡ 3 (mod 7) and b ≡ 5 (mod 7), find the remainders when (i) a + b (ii) a − b (iii) a²b are divided by 7.

Solution. (i) a + b ≡ 3 + 5 = 8 ≡ **1**. (ii) a − b ≡ 3 − 5 = −2 ≡ **5**. (iii) a²b ≡ 9 × 5 = 45 = 7 × 6 + 3 ≡ **3** (mod 7).

**8.** Write the residue classes modulo 3, and name the classes containing 100 and −100.

Solution. [0] = {…, −6, −3, 0, 3, 6, …} = {3k}, [1] = {…, −5, −2, 1, 4, 7, …} = {3k + 1}, [2] = {…, −4, −1, 2, 5, 8, …} = {3k + 2}, k ∈ ℤ. 100 = 3 × 33 + 1, so 100 ∈ **[1]**. −100 = 3 × (−34) + 2, so −100 ∈ **[2]**.

**9.** Solve 7x ≡ 3 (mod 11).

Solution. gcd(7, 11) = 1: exactly one solution. 7 × 8 = 56 ≡ 1 (mod 11), so x ≡ 8 × 3 = 24 ≡ **2 (mod 11)**. Check: 7 × 2 = 14 = 11 + 3. ✓

**10.** Solve 9x ≡ 12 (mod 15).

Solution. d = gcd(9, 15) = 3, and 3 divides 12: three solutions modulo 15. Divide by 3: 3x ≡ 4 (mod 5). The inverse of 3 modulo 5 is 2, so x ≡ 8 ≡ 3 (mod 5). Modulo 15: **x ≡ 3, 8, 13**. Check: 27, 72 and 117 each leave remainder 12 on division by 15. ✓

### Alligation and mixture

**11.** In what ratio must water be mixed with milk costing ₹54 per litre to get a mixture worth ₹45 per litre?

Solution. Water c = 0, milk d = 54, m = 45. Water : milk = (54 − 45) : (45 − 0) = 9 : 45 = **1 : 5**.

**12.** Two varieties of pulses cost ₹90 and ₹120 per kg. How many kg of each are needed to make 60 kg of a mixture worth ₹100 per kg?

Solution. Cheaper : dearer = (120 − 100) : (100 − 90) = 20 : 10 = 2 : 1. Of 60 kg: **40 kg at ₹90** and **20 kg at ₹120**. Check: 3600 + 2400 = 6000 = 60 × 100. ✓

**13.** A trader has 1000 kg of sugar. He sells part at 8% profit and the rest at 18% profit, gaining 14% on the whole. How much did he sell at each rate?

Solution. Profit percentages act like prices. Part at 8% : part at 18% = (18 − 14) : (14 − 8) = 4 : 6 = 2 : 3. So **400 kg at 8%** and **600 kg at 18%**.

**14.** A vessel holds 50 L of pure milk. 5 L is removed and replaced by water, and the process is carried out three times in all. How much milk is left?

Solution. Milk left = 50(1 − 5/50)³ = 50 × (0.9)³ = 50 × 0.729 = **36.45 L**. Water = 13.55 L.

**15.** Alloy A has gold and copper in the ratio 7 : 2 and alloy B has them in the ratio 7 : 11. Equal weights of A and B are melted together. Find the ratio of gold to copper in the new alloy.

Solution. Fraction of gold: A 7/9, B 7/18. With equal weights the new fraction is the simple average: (7/9 + 7/18)/2 = (14/18 + 7/18)/2 = 21/36 = 7/12. Copper = 5/12. Gold : copper = **7 : 5**.

### Boats and streams

**16.** A boat's speed in still water is 15 km/h. It goes 30 km downstream and comes back in 4 h 30 min. Find the speed of the stream.

Solution. Let the stream speed be v. 30/(15 + v) + 30/(15 − v) = 4.5 ⇒ 30 × 30/(225 − v²) = 4.5 ⇒ 225 − v² = 200 ⇒ v² = 25 ⇒ v = **5 km/h** (speed is positive).

**17.** A man rows a certain distance downstream in 2 hours and returns the same distance in 3 hours. If the stream flows at 2 km/h, find his speed in still water.

Solution. Equal distances: 2(u + 2) = 3(u − 2) ⇒ 2u + 4 = 3u − 6 ⇒ u = **10 km/h**. (Distance = 2 × 12 = 24 km = 3 × 8. ✓)

### Pipes and cisterns

**18.** A tank has two inlets that fill it in 15 minutes and 20 minutes, and an outlet. With all three open, the tank fills in 12 minutes. How long does the outlet alone take to empty the full tank?

Solution. Let the outlet take c minutes. 1/15 + 1/20 − 1/c = 1/12 ⇒ 7/60 − 1/c = 5/60 ⇒ 1/c = 2/60 = 1/30. The outlet takes **30 minutes**.

**19.** Two pipes fill a tank in 10 hours and 12 hours. With a leak, both together take 7 h 30 min. How long would the leak take to empty the full tank?

Solution. Without the leak, per hour: 1/10 + 1/12 = 11/60. With the leak: 1/7.5 = 8/60. Leak per hour = 11/60 − 8/60 = 3/60 = 1/20. The leak empties the tank in **20 hours**.

### Races and games

**20.** In a 500 m race the speeds of A and B are in the ratio 3 : 4. A has a start of 140 m. Who wins, and by how much?

Solution. A runs 500 − 140 = 360 m. In the time A runs 360 m, B runs 360 × 4/3 = 480 m. When A finishes, B is 20 m short. **A wins by 20 m**.

**21.** A runs 1 km in 4 min 54 s and B in 5 min. By how many metres does A beat B?

Solution. A takes 294 s, B takes 300 s. In 294 s B runs 1000 × 294/300 = 980 m. A beats B by **20 m** (or by 6 s).

**22.** In a game, A can give B 20 points in 60 and can give C 24 points in 60. How many points can B give C in a game of 90?

Solution. When A scores 60, B scores 40 and C scores 36. So B : C = 40 : 36. When B scores 90, C scores 90 × 36/40 = 81. B can give C **9 points** in a game of 90.

### Numerical inequalities

**23.** Solve 5(2x − 7) − 3(2x + 3) ≤ 0 and 2x + 19 ≤ 6x + 47 together, and show the solution on a number line.

Solution. First: 10x − 35 − 6x − 9 ≤ 0 ⇒ 4x ≤ 44 ⇒ x ≤ 11. Second: 19 − 47 ≤ 4x ⇒ −28 ≤ 4x ⇒ x ≥ −7. Together: **−7 ≤ x ≤ 11**, i.e. [−7, 11]. On the number line draw a thick segment from −7 to 11 with filled circles at both ends.

**24.** 640 litres of an 8% boric acid solution is to be diluted by adding a 2% boric acid solution. The resulting mixture must contain more than 4% but less than 6% boric acid. How many litres of the 2% solution may be added?

Solution. Let x litres be added. Boric acid = 0.08 × 640 + 0.02x = 51.2 + 0.02x; total volume = 640 + x.
More than 4%: 51.2 + 0.02x > 0.04(640 + x) = 25.6 + 0.04x ⇒ 25.6 > 0.02x ⇒ x < 1280.
Less than 6%: 51.2 + 0.02x < 0.06(640 + x) = 38.4 + 0.06x ⇒ 12.8 < 0.04x ⇒ x > 320.
So **more than 320 L and less than 1280 L** of the 2% solution must be added.

**25.** Show that 31¹¹ < 17¹⁴.

Solution. 31 < 32 = 2⁵, so 31¹¹ < (2⁵)¹¹ = 2⁵⁵. Also 2⁵⁵ < 2⁵⁶ = (2⁴)¹⁴ = 16¹⁴, and 16 < 17 gives 16¹⁴ < 17¹⁴. By the transitive law, **31¹¹ < 2⁵⁵ < 16¹⁴ < 17¹⁴**.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** It is 10 a.m. on a Tuesday. Using modulo arithmetic, find the day and time exactly 1000 hours later.

::: solve
Step: Count hours from midnight at the start of Tuesday: 10 + 1000 = 1010 hours.
Step: Divide by 24: 1010 = 24 × 42 + 2, so this is 42 whole days and 2 hours after Tuesday 00:00.
Step: For the day, 42 mod 7 = 0, so 42 days after a Tuesday is again a Tuesday.
Step: The time is 2 hours after midnight, that is 02:00 or 2 a.m.
Answer: Measuring from the midnight at which Tuesday began, the required moment is 10 + 1000 = 1010 hours later. Since 1010 = 24 × 42 + 2, we have 1010 mod 24 = 2, so the time on the clock is 02:00, and 42 complete days have passed since that midnight. For the day of the week we work modulo 7: 42 mod 7 = 0, so the day is the same as the starting day. Hence, 1000 hours after 10 a.m. on a Tuesday, it will be 2 a.m. on a Tuesday, six weeks later.
:::

**Q2.** A motorboat whose speed in still water is 18 km/h takes 1 hour more to go 24 km upstream than to return downstream to the same spot. Find the speed of the stream.

::: solve
Step: Let the stream speed be v km/h. Upstream speed = 18 − v, downstream speed = 18 + v.
Step: Time difference: 24/(18 − v) − 24/(18 + v) = 1.
Step: Simplify: 24(18 + v − 18 + v) = (18 − v)(18 + v), so 48v = 324 − v².
Step: v² + 48v − 324 = 0 factorises as (v + 54)(v − 6) = 0, so v = 6 (v cannot be negative).
Answer: Let the speed of the stream be v km/h. Then the boat moves upstream at (18 − v) km/h and downstream at (18 + v) km/h. The upstream trip takes 1 hour more, so 24/(18 − v) − 24/(18 + v) = 1. Multiplying by (18 − v)(18 + v) gives 24 × 2v = 324 − v², that is v² + 48v − 324 = 0, or (v + 54)(v − 6) = 0. Speed cannot be negative, so v = 6. The stream flows at 6 km/h. Check: 24/12 − 24/24 = 2 − 1 = 1 hour.
:::

### Long answer question (5 marks)

**Q3.** A dairy has a 60-litre can full of pure milk. A worker removes 6 litres and replaces it with water, and repeats this process. (a) Find the milk in the can after 3 operations. (b) Find the ratio of milk to water at that stage. (c) Find the least number of operations after which the milk is less than 75% of the contents.

::: solve
Step: Here x = 60 and y = 6, so each operation multiplies the milk by 1 − 6/60 = 0.9.
Step: After 3 operations: milk = 60 × 0.9³ = 60 × 0.729 = 43.74 L.
Step: Water = 60 − 43.74 = 16.26 L, so milk : water = 43.74 : 16.26 = 729 : 271.
Step: For (c) we need 60 × 0.9ⁿ < 45, that is 0.9ⁿ < 0.75.
Step: 0.9² = 0.81 is not below 0.75, but 0.9³ = 0.729 is. So n = 3.
Answer: The can always holds 60 litres. When 6 litres of the contents are taken out, one-tenth of whatever milk is present goes with it, and the water added contains no milk. So each operation leaves 9/10 of the milk present before it. By the replacement formula, the milk after n operations is 60(1 − 6/60)ⁿ = 60 × (0.9)ⁿ litres.
Answer: (a) After 3 operations, milk = 60 × (0.9)³ = 60 × 0.729 = 43.74 litres. (b) The rest is water: 60 − 43.74 = 16.26 litres. The ratio milk : water = 43.74 : 16.26; multiplying both by 100/6 gives 729 : 271. This matches the ratio 0.729 : 0.271 of the fractions of milk and water. (c) 75% of 60 litres is 45 litres, so we need the smallest natural number n with 60 × (0.9)ⁿ < 45, that is, (0.9)ⁿ < 0.75. Testing: n = 1 gives 0.9, n = 2 gives 0.81, and n = 3 gives 0.729. Since 0.81 > 0.75 > 0.729, the inequality first holds at n = 3.
Answer: Therefore the can contains 43.74 litres of milk after three operations, the milk and water are in the ratio 729 : 271, and three operations are the least number needed to bring the milk below 75% of the contents. The milk keeps falling by 10% of its current value each time, so it never becomes exactly zero; that is why we multiply by 0.9 each time instead of subtracting 6 litres of milk.
:::

## Practice questions

1. (1 mark) Find −29 mod 6.
2. (1 mark) Find the least positive integer x such that 3x ≡ 1 (mod 7).
3. (1 mark) A boat goes downstream at 14 km/h and upstream at 8 km/h. Find the speed of the stream.
4. (2 marks) Write as an inequality and solve: a lift can carry at most 544 kg, and each person weighs 68 kg on average. What is the greatest number of people it can carry?
5. (3 marks) Solve the linear congruence 11x ≡ 4 (mod 25).
6. (3 marks) A tank is half full. Pipe A can fill the whole tank in 4 hours and pipe B can empty the full tank in 6 hours. If both are opened, how long will it take to fill the tank?
7. (3 marks) In a 1 km race A beats B by 50 m, and in a 1 km race B beats C by 40 m. By how much does A beat C in a 1 km race?
8. (3 marks) Solve (3x − 4)/2 ≥ (x + 1)/4 − 1 and represent the solution on a number line.
9. (5 marks) A merchant mixes tea costing ₹360/kg with tea costing ₹480/kg. (a) He sells the mixture at ₹462/kg and gains 10%. Find the ratio of the mixture and the amount of each tea in 50 kg of it. (b) If instead he mixes them in the ratio 2 : 3, at what price per kg must he sell the mixture to gain 10%?
10. (Case-based) A school library labels its new books with ISBN-13 numbers. The rule is: multiply the 13 digits alternately by 1 and 3 starting with 1, and the sum must be divisible by 10.
(i) Find the check digit c of 978-93-86451-27-c.
(ii) A label reads 978-93-86451-x7-9, with x smudged. Find x.
(iii) Explain why a single wrongly typed digit is always detected.

### Answers

1. 29 mod 6 = 5, so −29 mod 6 = 6 − 5 = **1**. Check: −29 = 6 × (−5) + 1.
2. Test: 3 × 5 = 15 = 2 × 7 + 1, and x = 1, 2, 3, 4 give 3, 6, 2, 5. So **x = 5**.
3. v = (D − U)/2 = (14 − 8)/2 = **3 km/h** (and u = 11 km/h).
4. If n people board, 68n ≤ 544 ⇒ n ≤ 8. At most **8 people**.
5. gcd(11, 25) = 1, so there is one solution. 11 × 16 = 176 = 7 × 25 + 1, so the inverse of 11 is 16. x ≡ 16 × 4 = 64 ≡ **14 (mod 25)**. Check: 11 × 14 = 154 = 6 × 25 + 4. ✓
6. Net filling per hour = 1/4 − 1/6 = 1/12 of the tank. The remaining half needs (1/2) ÷ (1/12) = **6 hours**.
7. When A runs 1000 m, B runs 950 m. When B runs 1000 m, C runs 960 m, so when B runs 950 m, C runs 950 × 960/1000 = 912 m. A beats C by 1000 − 912 = **88 m**.
8. Multiply by 4: 2(3x − 4) ≥ x + 1 − 4 ⇒ 6x − 8 ≥ x − 3 ⇒ 5x ≥ 5 ⇒ **x ≥ 1**, i.e. [1, ∞). Number line: filled circle at 1 and a thick ray to the right.
9. (a) CP of mixture = 462 × 100/110 = ₹420/kg. Cheaper : dearer = (480 − 420) : (420 − 360) = 60 : 60 = **1 : 1**, so 50 kg has **25 kg of each**. (b) Mean CP = (2 × 360 + 3 × 480)/5 = (720 + 1440)/5 = ₹432/kg. SP for 10% gain = 432 × 1.1 = **₹475.20 per kg**.
10. (i) Products of the first 12 digits: 9, 21, 8, 27, 3, 24, 6, 12, 5, 3, 2, 21; sum = 141. We need 141 + c ≡ 0 (mod 10), so **c = 9**.
(ii) The x is the 10th digit, which has weight 3. The other twelve weighted digits give 9 + 21 + 8 + 27 + 3 + 24 + 6 + 12 + 5 + 2 + 21 + 9 = 147. So 147 + 3x ≡ 0 (mod 10) ⇒ 3x ≡ 3 (mod 10). Since gcd(3, 10) = 1 we may cancel 3: **x = 1**.
(iii) If one digit d is typed as e (e ≠ d), the weighted sum changes by w(e − d), where w is 1 or 3. Since −9 ≤ e − d ≤ 9 and e − d ≠ 0, 10 does not divide e − d; and since gcd(3, 10) = 1, 10 does not divide 3(e − d) either. So the sum is no longer divisible by 10 and the error is caught.
