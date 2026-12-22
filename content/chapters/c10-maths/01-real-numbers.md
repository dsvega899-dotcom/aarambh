---
title: Real Numbers
chapter: 1
summary: The Fundamental Theorem of Arithmetic (every composite number is a product of primes in exactly one way), prime factorisation with factor trees, finding the HCF and LCM of two or three numbers from their prime factors, the rule HCF × LCM = product of two numbers, the theorem that a prime dividing a² must divide a, and proofs by contradiction that √2, √3, √5 and numbers such as 5 − √3, 3√2 and 3 + 2√5 are irrational. NCERT Class 10 Mathematics, Chapter 1, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Mathematics, Class 10, Chapter 1, current rationalised book), in book order:

- ✅ 1.1 Introduction · what Class IX covered · the plan of the chapter
- ✅ 1.2 The Fundamental Theorem of Arithmetic · building numbers by multiplying primes · factor tree of 32760 · 123456789 = 3² × 3803 × 3607 · Theorem 1.1 (FTA) · Euclid's Elements and Gauss · Examples 1–4 · HCF × LCM = product of two numbers · why this fails for three numbers
- ✅ 1.3 Revisiting Irrational Numbers · definition · Theorem 1.2 (a prime dividing a² divides a; proof marked "not from the examination point of view") · proof by contradiction · Theorem 1.3 (√2 is irrational) · Examples 5–7 · sums, differences, products and quotients of rationals and irrationals
- ✅ 1.4 Summary · Note to the reader (HCF and LCM of three numbers)
- ✅ All NCERT exercise questions solved (Exercise 1.1, 1.2)

> **CBSE 2026-27:** This chapter is the whole of **Unit I: Number Systems (6 marks)** in the board paper. The syllabus asks for the **Fundamental Theorem of Arithmetic**, stated and illustrated with examples (prime factorisation, HCF and LCM), and **proofs that numbers such as √2, √3, √5 are irrational**, together with numbers built from them, like 3 + 2√5 or 5 − √3. Euclid's division lemma and the decimal expansions of rational numbers were removed from the book and the syllabus in the rationalisation, so they are not covered here.

## 1.1 Introduction

In Class IX you met the **real numbers**: the rational numbers (numbers of the form p/q, where p and q are integers and q ≠ 0) together with the irrational numbers (numbers such as √2 and π that cannot be written in that form). Every real number is a point on the number line, and every point on the number line is a real number.

This chapter goes deeper into two ideas about the positive integers and the real numbers:

- **The Fundamental Theorem of Arithmetic.** Every composite number can be written as a product of primes, and in only one way. This simple-looking fact has many uses: it gives us the HCF and LCM of numbers directly, and it tells us when a number like 4ⁿ can end in the digit 0.
- **Irrationality proofs.** Using the theorem, we prove that numbers such as √2, √3 and √5 are irrational, and then that numbers built from them, such as 5 − √3 or 3√2, are irrational too.

## 1.2 The Fundamental Theorem of Arithmetic

### Building numbers from primes

Recall that a **prime number** is a natural number greater than 1 whose only factors are 1 and itself (2, 3, 5, 7, 11, 13, …). A natural number greater than 1 that is not prime is **composite** (4, 6, 8, 9, 10, …). The number 1 is neither prime nor composite.

Start with a few primes, say 2, 3, 7, 11 and 23, and multiply some of them together, using each as often as you like. You get numbers such as:

| Product of primes | Number |
|---|---|
| 7 × 11 × 23 | 1771 |
| 3 × 7 × 11 × 23 | 5313 |
| 2 × 3 × 7 × 11 × 23 | 10626 |
| 2³ × 3 × 7³ | 8232 |
| 2² × 3 × 7 × 11 × 23 | 21252 |

Since there are infinitely many primes, and each can be used any number of times, we can produce infinitely many numbers this way. The natural question is the reverse one: **can every composite number be obtained as a product of primes?** The answer is yes.

### Factorising: the factor tree

To break a composite number into primes, keep splitting it into a prime times another factor until only primes are left. A **factor tree** records the splitting. For 32760:

32760 = 2 × 16380, 16380 = 2 × 8190, 8190 = 2 × 4095, 4095 = 3 × 1365, 1365 = 3 × 455, 455 = 5 × 91 and 91 = 7 × 13.

So **32760 = 2 × 2 × 2 × 3 × 3 × 5 × 7 × 13 = 2³ × 3² × 5 × 7 × 13**.

![Factor tree of 32760: at each step a prime (circled in red) is split off, until the last branch ends in 7 and 13, giving 32760 = 2³ × 3² × 5 × 7 × 13](diagrams/c10-maths/ch01-factor-tree.svg)

The same works for larger numbers, although it takes longer. For example, **123456789 = 3² × 3803 × 3607**, where 3803 and 3607 are both primes (you can check that neither has a prime factor up to its square root).

### Theorem 1.1 (Fundamental Theorem of Arithmetic)

> **Theorem 1.1 (Fundamental Theorem of Arithmetic):** Every composite number can be expressed (factorised) as a product of primes, and this factorisation is **unique**, apart from the order in which the prime factors occur.

**What "unique" means.** We could write 30 as 2 × 3 × 5 or as 5 × 2 × 3 or as 3 × 5 × 2. These are the same factorisation, because only the order is different. The theorem says that no completely different set of primes can multiply to give 30.

**Standard form.** For a composite number x, we usually write x = p₁ × p₂ × … × pₙ with the primes in **ascending order**, p₁ ≤ p₂ ≤ … ≤ pₙ, and combine repeated primes into **powers**. Once the order is fixed this way, the factorisation is completely unique. For example, 32760 = 2³ × 3² × 5 × 7 × 13 and 8232 = 2³ × 3 × 7³.

**History.** A version of this theorem appears to be Proposition 14 of Book IX of Euclid's *Elements*, written more than 2000 years ago. The first correct proof was given by **Carl Friedrich Gauss** (1777–1855) in his book *Disquisitiones Arithmeticae* (1801). Gauss is often called the "Prince of Mathematicians". In Class 10 we only state and use the theorem; its proof is not required.

### Example 1

**Example 1.** Consider the numbers 4ⁿ, where n is a natural number. Check whether there is any value of n for which 4ⁿ ends with the digit zero.

*Solution.* A number ending in 0 is divisible by 10, so it is divisible by both 2 and **5**. So if 4ⁿ ended in 0 for some n, its prime factorisation would have to contain the prime 5.

But 4ⁿ = (2²)ⁿ = 2²ⁿ, so the **only** prime in the factorisation of 4ⁿ is 2. By the uniqueness part of the Fundamental Theorem of Arithmetic, there are no other primes in its factorisation, so 5 does not divide 4ⁿ.

Hence **there is no natural number n for which 4ⁿ ends with the digit zero**.

### Using prime factorisation for HCF and LCM

In earlier classes you found the HCF and LCM of numbers by prime factorisation, without knowing that this method rests on the Fundamental Theorem of Arithmetic. The rules are:

- **HCF** = product of the **smallest power of each common prime** factor of the numbers.
- **LCM** = product of the **greatest power of each prime** factor that appears in any of the numbers.

**Example 2.** Find the LCM and HCF of 6 and 20 by the prime factorisation method.

*Solution.* 6 = 2¹ × 3¹ and 20 = 2 × 2 × 5 = 2² × 5¹.

The only common prime is 2, and its smallest power is 2¹. So **HCF(6, 20) = 2¹ = 2**.

The primes involved are 2, 3 and 5, with greatest powers 2², 3¹ and 5¹. So **LCM(6, 20) = 2² × 3 × 5 = 60**.

Notice that HCF(6, 20) × LCM(6, 20) = 2 × 60 = 120 = 6 × 20. This is true for any two positive integers:

> **For any two positive integers a and b: HCF(a, b) × LCM(a, b) = a × b.**

This rule is very useful: if we know the HCF of two numbers, we can find their LCM by division, and the other way round.

**Example 3.** Find the HCF of 96 and 404 by the prime factorisation method. Hence find their LCM.

*Solution.* 96 = 2⁵ × 3 and 404 = 2² × 101.

The only common prime is 2, with smallest power 2². So **HCF(96, 404) = 2² = 4**.

Using HCF × LCM = product of the numbers:

LCM(96, 404) = (96 × 404) ÷ HCF(96, 404) = 38784 ÷ 4 = **9696**.

(Check directly: LCM = 2⁵ × 3 × 101 = 32 × 303 = 9696.)

**Example 4.** Find the HCF and LCM of 6, 72 and 120, using the prime factorisation method.

*Solution.* 6 = 2 × 3, 72 = 2³ × 3² and 120 = 2³ × 3 × 5.

The common primes are 2 and 3, with smallest powers 2¹ and 3¹. So **HCF(6, 72, 120) = 2 × 3 = 6**.

The greatest powers of all the primes are 2³, 3² and 5¹. So **LCM(6, 72, 120) = 2³ × 3² × 5 = 8 × 9 × 5 = 360**.

> **Remark:** For three numbers the product rule does **not** hold. Here 6 × 72 × 120 = 51840, but HCF × LCM = 6 × 360 = 2160. So **the product of three numbers is not equal to the product of their HCF and LCM** in general. (The correct formulas for three numbers are given in the Note to the reader in section 1.4.)

## 1.3 Revisiting Irrational Numbers

### What an irrational number is

> **Definition:** A number s is called **irrational** if it **cannot** be written in the form p/q, where p and q are integers and q ≠ 0.

Familiar examples of irrational numbers are √2, √3, √15, π, −(√2/√3) and 0.10110111011110…, a decimal that neither ends nor repeats.

In Class IX you were told that √2 is irrational and you located it on the number line, but you did not prove it. In this section we prove that √2, √3, √5 and, in general, √p for a prime p are irrational. The proof needs one result that comes from the Fundamental Theorem of Arithmetic.

### Theorem 1.2

> **Theorem 1.2:** Let p be a prime number. If p divides a², then p divides a, where a is a positive integer.

*Proof (marked in NCERT as "not from the examination point of view"; you must know and use the theorem, but its proof is not asked).*

Let the prime factorisation of a be a = p₁ × p₂ × … × pₙ, where p₁, p₂, …, pₙ are primes, not necessarily different.

Then a² = (p₁ × p₂ × … × pₙ) × (p₁ × p₂ × … × pₙ) = p₁² × p₂² × … × pₙ².

We are told that p divides a². So p is one of the prime factors of a². By the Fundamental Theorem of Arithmetic, the factorisation of a² is unique, and its only primes are p₁, p₂, …, pₙ. So p must be one of p₁, p₂, …, pₙ.

But each of p₁, p₂, …, pₙ divides a. Therefore **p divides a**. ∎

*Quick check:* 3 divides 36 = 6², and 3 divides 6. 5 divides 225 = 15², and 5 divides 15. The theorem needs p to be **prime**: 4 divides 36 = 6², but 4 does not divide 6.

### Proof by contradiction

To prove that a number is irrational we use **proof by contradiction**: we **assume the opposite** of what we want to prove (that the number is rational), reason correctly from that assumption, and reach something impossible. Since correct reasoning cannot lead from a true statement to an impossible one, the assumption must be false, so the number is irrational. (NCERT discusses this method in Appendix 1 of the book.)

![The six steps of the proof that √p is irrational for a prime p: assume √p = a/b with a, b coprime; square to get pb² = a²; by Theorem 1.2, p divides a, so a = pc; substitute to get b² = pc², so p divides b; then p divides both a and b, a contradiction; so √p is irrational](diagrams/c10-maths/ch01-contradiction-proof.svg)

### Theorem 1.3: √2 is irrational

> **Theorem 1.3:** √2 is irrational.

*Proof.* Assume, on the contrary, that √2 is rational.

Then we can find integers r and s (s ≠ 0) with √2 = r/s. If r and s have a common factor other than 1, divide both by it; we then get √2 = a/b, where **a and b are coprime** (their only common factor is 1) and b ≠ 0.

So b√2 = a. Squaring both sides: **2b² = a²**. This means 2 divides a². By Theorem 1.2 (with the prime p = 2), **2 divides a**.

So we can write a = 2c for some integer c. Substituting: 2b² = (2c)² = 4c², that is, **b² = 2c²**. This means 2 divides b², and again by Theorem 1.2, **2 divides b**.

Now 2 divides both a and b, so a and b have the common factor 2. This **contradicts** the fact that a and b are coprime.

The contradiction came from our assumption that √2 is rational. So the assumption is false, and **√2 is irrational**. ∎

### Example 5: √3 is irrational

**Example 5.** Prove that √3 is irrational.

*Solution.* Assume, on the contrary, that √3 is rational. Then there are coprime integers a and b, with b ≠ 0, such that √3 = a/b.

So b√3 = a. Squaring both sides: 3b² = a². Hence 3 divides a², and by Theorem 1.2, **3 divides a**.

Write a = 3c for some integer c. Then 3b² = 9c², so b² = 3c². Hence 3 divides b², and by Theorem 1.2, **3 divides b**.

So 3 is a common factor of a and b. This contradicts the fact that a and b are coprime. So our assumption that √3 is rational is wrong. Hence **√3 is irrational**.

### Rational and irrational numbers together

In Class IX you learnt these facts, which we use in the next examples:

- the **sum or difference** of a rational number and an irrational number is **irrational** (for example 2 + √3, 5 − √2);
- the **product or quotient** of a **non-zero** rational number and an irrational number is **irrational** (for example 3√2, √5/4).

(Note that the rational number must be non-zero: 0 × √2 = 0 is rational.)

NCERT proves these special cases directly, by contradiction:

**Example 6.** Show that 5 − √3 is irrational.

*Solution.* Assume, on the contrary, that 5 − √3 is rational. Then we can find coprime integers a and b (b ≠ 0) such that 5 − √3 = a/b.

Rearranging: √3 = 5 − a/b = (5b − a)/b.

Since a and b are integers, 5b − a and b are integers with b ≠ 0, so (5b − a)/b is rational. This makes **√3 rational**.

But we proved in Example 5 that √3 is irrational. This contradiction shows that our assumption is wrong. So **5 − √3 is irrational**.

**Example 7.** Show that 3√2 is irrational.

*Solution.* Assume, on the contrary, that 3√2 is rational. Then there are coprime integers a and b (b ≠ 0) with 3√2 = a/b.

Rearranging: √2 = a/(3b). Since a and 3b are integers with 3b ≠ 0, a/(3b) is rational, so **√2 would be rational**.

This contradicts Theorem 1.3, which says √2 is irrational. Hence **3√2 is irrational**.

## 1.4 Summary

- **Fundamental Theorem of Arithmetic:** every composite number can be written as a product of primes, and this factorisation is unique apart from the order of the prime factors.
- If p is a prime and p divides a², then p divides a, where a is a positive integer.
- √2, √3 (and in the same way √5 and √p for any prime p) are irrational; this is proved by contradiction.
- For two positive integers a and b, HCF(a, b) × LCM(a, b) = a × b. This does not extend to three numbers.

### Note to the reader

You have seen that for three positive integers p, q and r, HCF(p, q, r) × LCM(p, q, r) ≠ p × q × r in general (Example 4; the book's note calls it Example 8, its number in older editions). The correct relations for three numbers are:

- **LCM(p, q, r) = [p × q × r × HCF(p, q, r)] ÷ [HCF(p, q) × HCF(q, r) × HCF(p, r)]**
- **HCF(p, q, r) = [p × q × r × LCM(p, q, r)] ÷ [LCM(p, q) × LCM(q, r) × LCM(p, r)]**

*Check with 6, 72 and 120:* HCF(6, 72) = 6, HCF(72, 120) = 24, HCF(6, 120) = 6. Then LCM = (51840 × 6) ÷ (6 × 24 × 6) = 311040 ÷ 864 = 360, which matches Example 4. Similarly LCM(6, 72) = 72, LCM(72, 120) = 360, LCM(6, 120) = 120, and HCF = (51840 × 360) ÷ (72 × 360 × 120) = 18662400 ÷ 3110400 = 6, which also matches.

## Key formulas

| Idea | Rule |
|---|---|
| HCF from prime factors | product of the **smallest** powers of the **common** primes |
| LCM from prime factors | product of the **greatest** powers of **all** primes present |
| Two numbers a, b | HCF(a, b) × LCM(a, b) = a × b |
| Finding one from the other | LCM = (a × b) ÷ HCF; HCF = (a × b) ÷ LCM |
| Theorem 1.2 | p prime, p divides a² ⇒ p divides a |
| Rational ± irrational | irrational |
| Non-zero rational × or ÷ irrational | irrational |

## Common mistakes

- **Calling 1 a prime.** 1 is neither prime nor composite, so it never appears in a prime factorisation.
- **Stopping the factor tree too early.** Every branch must end in a prime; 91 = 7 × 13 and 51 = 3 × 17 look prime but are not.
- **Using HCF × LCM = product for three numbers.** It works only for two numbers.
- **Forgetting "coprime" in an irrationality proof.** The contradiction comes from a and b having a common factor, so you must say at the start that a and b are coprime.
- **Quoting Theorem 1.2 for a non-prime.** "4 divides a² so 4 divides a" is false (a = 6). Use the theorem only for primes.
- **Skipping the reason.** In "Show that 5 − √3 is irrational", write that √3 is irrational (Example 5 or a proof) before claiming the contradiction.

## NCERT exercise solutions

### Exercise 1.1

**1.** Express each number as a product of its prime factors: (i) 140 (ii) 156 (iii) 3825 (iv) 5005 (v) 7429

(i) 140 = 2 × 70 = 2 × 2 × 35 = 2 × 2 × 5 × 7, so **140 = 2² × 5 × 7**.

(ii) 156 = 2 × 78 = 2 × 2 × 39 = 2 × 2 × 3 × 13, so **156 = 2² × 3 × 13**.

(iii) 3825 = 3 × 1275 = 3 × 3 × 425 = 3 × 3 × 5 × 85 = 3 × 3 × 5 × 5 × 17, so **3825 = 3² × 5² × 17**.

(iv) 5005 = 5 × 1001 = 5 × 7 × 143 = 5 × 7 × 11 × 13, so **5005 = 5 × 7 × 11 × 13**.

(v) 7429 = 17 × 437 = 17 × 19 × 23, so **7429 = 17 × 19 × 23**.

**2.** Find the LCM and HCF of the following pairs of integers and verify that LCM × HCF = product of the two numbers: (i) 26 and 91 (ii) 510 and 92 (iii) 336 and 54

(i) 26 = 2 × 13 and 91 = 7 × 13.

HCF = 13 (the only common prime). LCM = 2 × 7 × 13 = 182.

Verification: LCM × HCF = 182 × 13 = 2366, and 26 × 91 = 2366. They are equal. **HCF = 13, LCM = 182.**

(ii) 510 = 2 × 3 × 5 × 17 and 92 = 2² × 23.

HCF = 2. LCM = 2² × 3 × 5 × 17 × 23 = 23460.

Verification: LCM × HCF = 23460 × 2 = 46920, and 510 × 92 = 46920. They are equal. **HCF = 2, LCM = 23460.**

(iii) 336 = 2⁴ × 3 × 7 and 54 = 2 × 3³.

HCF = 2 × 3 = 6. LCM = 2⁴ × 3³ × 7 = 16 × 27 × 7 = 3024.

Verification: LCM × HCF = 3024 × 6 = 18144, and 336 × 54 = 18144. They are equal. **HCF = 6, LCM = 3024.**

**3.** Find the LCM and HCF of the following integers by applying the prime factorisation method: (i) 12, 15 and 21 (ii) 17, 23 and 29 (iii) 8, 9 and 25

(i) 12 = 2² × 3, 15 = 3 × 5, 21 = 3 × 7.

The only prime common to all three is 3, so HCF = 3. LCM = 2² × 3 × 5 × 7 = 420. **HCF = 3, LCM = 420.**

(ii) 17, 23 and 29 are all primes, so they have no common prime factor: HCF = 1. LCM = 17 × 23 × 29 = 11339. **HCF = 1, LCM = 11339.**

(iii) 8 = 2³, 9 = 3², 25 = 5². There is no common prime factor, so HCF = 1. LCM = 2³ × 3² × 5² = 8 × 9 × 25 = 1800. **HCF = 1, LCM = 1800.**

**4.** Given that HCF(306, 657) = 9, find LCM(306, 657).

For two numbers, HCF × LCM = product of the numbers. So

LCM(306, 657) = (306 × 657) ÷ 9 = 201042 ÷ 9 = **22338**.

(Check: 306 = 2 × 3² × 17 and 657 = 3² × 73, so LCM = 2 × 3² × 17 × 73 = 22338.)

**5.** Check whether 6ⁿ can end with the digit 0 for any natural number n.

If 6ⁿ ended with the digit 0, it would be divisible by 10 = 2 × 5, so the prime 5 would appear in its prime factorisation.

But 6ⁿ = (2 × 3)ⁿ = 2ⁿ × 3ⁿ. By the Fundamental Theorem of Arithmetic this factorisation is unique, so the only primes dividing 6ⁿ are 2 and 3. The prime 5 is not a factor.

Hence **6ⁿ cannot end with the digit 0 for any natural number n**.

**6.** Explain why 7 × 11 × 13 + 13 and 7 × 6 × 5 × 4 × 3 × 2 × 1 + 5 are composite numbers.

7 × 11 × 13 + 13 = 13 × (7 × 11 + 1) = 13 × (77 + 1) = 13 × 78 = 1014. It has factors 13 and 78 besides 1 and itself (1014 = 2 × 3 × 13²).

7 × 6 × 5 × 4 × 3 × 2 × 1 + 5 = 5 × (7 × 6 × 4 × 3 × 2 × 1 + 1) = 5 × (1008 + 1) = 5 × 1009 = 5045. It has the factor 5 besides 1 and itself.

A number that has a factor other than 1 and itself is composite. So **both numbers are composite**.

**7.** There is a circular path around a sports field. Sonia takes 18 minutes to drive one round of the field, while Ravi takes 12 minutes for the same. Suppose they both start at the same point and at the same time, and go in the same direction. After how many minutes will they meet again at the starting point?

Sonia is back at the start after 18, 36, 54, … minutes (multiples of 18). Ravi is back at the start after 12, 24, 36, … minutes (multiples of 12). They are together at the starting point at the first common multiple, which is the LCM of 18 and 12.

18 = 2 × 3² and 12 = 2² × 3, so LCM(18, 12) = 2² × 3² = 36.

They will meet again at the starting point **after 36 minutes**. (By then Sonia has done 2 rounds and Ravi 3 rounds.)

### Exercise 1.2

**1.** Prove that √5 is irrational.

Assume, on the contrary, that √5 is rational. Then there are integers a and b, b ≠ 0, with no common factor other than 1 (coprime), such that √5 = a/b.

So b√5 = a. Squaring both sides gives 5b² = a². So 5 divides a². Since 5 is prime, by Theorem 1.2, **5 divides a**.

Write a = 5c for some integer c. Then 5b² = 25c², so b² = 5c². So 5 divides b², and by Theorem 1.2, **5 divides b**.

Thus 5 is a common factor of a and b. This contradicts the fact that a and b are coprime. Our assumption was wrong, so **√5 is irrational**.

**2.** Prove that 3 + 2√5 is irrational.

Assume, on the contrary, that 3 + 2√5 is rational. Then there are coprime integers a and b (b ≠ 0) such that 3 + 2√5 = a/b.

Then 2√5 = a/b − 3 = (a − 3b)/b, so √5 = (a − 3b)/(2b).

Since a and b are integers, a − 3b and 2b are integers with 2b ≠ 0. So (a − 3b)/(2b) is rational, which would make **√5 rational**.

But √5 is irrational (proved in Question 1). This contradiction shows our assumption is wrong. Hence **3 + 2√5 is irrational**.

**3.** Prove that the following are irrational: (i) 1/√2 (ii) 7√5 (iii) 6 + √2

(i) Assume, on the contrary, that 1/√2 is rational. Then there are coprime integers a and b (b ≠ 0) with 1/√2 = a/b. Since 1/√2 ≠ 0, a ≠ 0 as well.

Taking reciprocals: √2 = b/a. Since a and b are integers with a ≠ 0, b/a is rational, so √2 would be rational. This contradicts the fact that √2 is irrational (Theorem 1.3). Hence **1/√2 is irrational**.

(ii) Assume, on the contrary, that 7√5 is rational. Then there are coprime integers a and b (b ≠ 0) with 7√5 = a/b.

So √5 = a/(7b). Since a and 7b are integers with 7b ≠ 0, a/(7b) is rational, so √5 would be rational. This contradicts the fact that √5 is irrational (Exercise 1.2, Question 1). Hence **7√5 is irrational**.

(iii) Assume, on the contrary, that 6 + √2 is rational. Then there are coprime integers a and b (b ≠ 0) with 6 + √2 = a/b.

So √2 = a/b − 6 = (a − 6b)/b. Since a − 6b and b are integers with b ≠ 0, (a − 6b)/b is rational, so √2 would be rational. This contradicts Theorem 1.3. Hence **6 + √2 is irrational**.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** Two tankers contain 850 litres and 680 litres of petrol. Find the greatest capacity of a container that can measure the petrol of either tanker an exact number of times. How many times will it be filled in all?

::: solve
Step: The container must measure both amounts exactly, so its capacity must be a common factor; the greatest one is the HCF.
Step: Factorise: 850 = 2 × 5² × 17 and 680 = 2³ × 5 × 17.
Step: HCF = smallest powers of common primes = 2 × 5 × 17 = 170 litres.
Step: Number of fillings: 850 ÷ 170 = 5 and 680 ÷ 170 = 4, so 9 in all.
Answer: The capacity of the container must divide both 850 and 680, and it should be as large as possible, so we need HCF(850, 680). By prime factorisation, 850 = 2 × 5² × 17 and 680 = 2³ × 5 × 17. The common primes are 2, 5 and 17, each with smallest power 1, so HCF = 2 × 5 × 17 = 170. Hence the greatest capacity is 170 litres. The container is filled 850 ÷ 170 = 5 times for the first tanker and 680 ÷ 170 = 4 times for the second, that is 9 times in all.
:::

**Q2.** Given that √2 is irrational, prove that (5 + √2)/3 is irrational.

::: solve
Step: Assume the opposite: (5 + √2)/3 = a/b, with a, b coprime integers and b ≠ 0.
Step: Multiply by 3: 5 + √2 = 3a/b.
Step: Subtract 5: √2 = 3a/b − 5 = (3a − 5b)/b.
Step: The right side is a ratio of integers with b ≠ 0, so it is rational; this contradicts the given fact that √2 is irrational.
Answer: Suppose, on the contrary, that (5 + √2)/3 is rational. Then (5 + √2)/3 = a/b for some coprime integers a and b with b ≠ 0. Multiplying by 3 gives 5 + √2 = 3a/b, so √2 = 3a/b − 5 = (3a − 5b)/b. Since a and b are integers, 3a − 5b and b are integers and b ≠ 0, so (3a − 5b)/b is rational. Then √2 would be rational, which contradicts the given fact that √2 is irrational. Hence our assumption is false, and (5 + √2)/3 is irrational.
:::

### Long answer question (5 marks)

**Q3.** Prove that √3 is irrational. Hence show that 4 − 5√3 is irrational. Also explain, with an example, why the product of two irrational numbers need not be irrational.

::: solve
Step: Assume √3 = a/b with a, b coprime and b ≠ 0; squaring gives 3b² = a², so 3 divides a² and hence a.
Step: Put a = 3c: then 3b² = 9c², so b² = 3c², so 3 divides b. Now 3 divides both a and b: contradiction, so √3 is irrational.
Step: Assume 4 − 5√3 = p/q with p, q coprime integers, q ≠ 0.
Step: Rearrange: 5√3 = 4 − p/q = (4q − p)/q, so √3 = (4q − p)/(5q), a rational number: contradiction.
Step: Example for products: √3 × √3 = 3 and √2 × √8 = √16 = 4 are rational, though each factor is irrational.
Answer: Suppose, on the contrary, that √3 is rational. Then √3 = a/b, where a and b are integers, b ≠ 0, and a and b are coprime. Then b√3 = a, and squaring gives 3b² = a². So 3 divides a², and since 3 is a prime, 3 divides a (Theorem 1.2). Let a = 3c for some integer c. Then 3b² = 9c², so b² = 3c². So 3 divides b², and therefore 3 divides b. Now 3 is a common factor of a and b, which contradicts the fact that a and b are coprime. Hence √3 is irrational.
Answer: Now suppose, on the contrary, that 4 − 5√3 is rational, say 4 − 5√3 = p/q, where p and q are coprime integers and q ≠ 0. Then 5√3 = 4 − p/q = (4q − p)/q, so √3 = (4q − p)/(5q). Since p and q are integers, 4q − p and 5q are integers with 5q ≠ 0, so the right-hand side is rational. This would make √3 rational, which contradicts what we have just proved. Therefore 4 − 5√3 is irrational.
Answer: The rule "a non-zero rational times an irrational is irrational" does not extend to two irrational numbers. For example, √3 and √3 are both irrational, but √3 × √3 = 3, which is rational. Similarly √2 × √8 = √16 = 4 is rational. So in an irrationality proof we must always reduce the number to a single known irrational, such as √3, as done above, and not simply argue that "irrational times irrational is irrational".
:::

## Practice questions

1. Write the prime factorisation of 1155. *(1 mark)*
2. The HCF of two numbers is 6 and their LCM is 180. If one number is 36, find the other. *(1 mark)*
3. Find the HCF and LCM of 120 and 144 by prime factorisation, and check that HCF × LCM equals the product of the numbers. *(2 marks)*
4. Can the number 12ⁿ end with the digit 0 for any natural number n? Give a reason. *(2 marks)*
5. Explain why 3 × 5 × 7 + 7 is a composite number. *(2 marks)*
6. Three bells ring at intervals of 9, 12 and 15 minutes. If they ring together at 8:00 a.m., at what time will they next ring together? *(3 marks)*
7. Given that √5 is irrational, prove that 2 − 3√5 is irrational. *(3 marks)*
8. Prove that √7 is irrational. *(3 marks)*
9. Prove that √2 + √3 is irrational. (Hint: assume it equals a rational r, write √3 = r − √2 and square.) *(5 marks)*
10. **Case study.** A florist has 156 roses and 234 marigolds. She wants to make bunches so that every bunch has the same number of flowers, each bunch has only one kind of flower, and the number of bunches is as small as possible. (i) Write 156 and 234 as products of primes. (ii) How many flowers should each bunch have? (iii) How many bunches will she make in all? (iv) Find LCM(156, 234) and verify HCF × LCM = 156 × 234. *(4 marks)*

### Answers

1. 1155 = 3 × 5 × 7 × 11.
2. Other number = (6 × 180) ÷ 36 = 1080 ÷ 36 = 30.
3. 120 = 2³ × 3 × 5, 144 = 2⁴ × 3². HCF = 2³ × 3 = 24; LCM = 2⁴ × 3² × 5 = 720. Check: 24 × 720 = 17280 = 120 × 144.
4. No. 12ⁿ = 2²ⁿ × 3ⁿ has only the primes 2 and 3. To end in 0 it would need the prime 5, and by the uniqueness of prime factorisation it does not have it.
5. 3 × 5 × 7 + 7 = 7 × (15 + 1) = 7 × 16 = 112, which has factors 7 and 16 other than 1 and itself, so it is composite.
6. 9 = 3², 12 = 2² × 3, 15 = 3 × 5, so LCM = 2² × 3² × 5 = 180 minutes = 3 hours. They next ring together at 11:00 a.m.
7. Assume 2 − 3√5 = a/b (a, b coprime integers, b ≠ 0). Then 3√5 = 2 − a/b = (2b − a)/b, so √5 = (2b − a)/(3b), which is rational. This contradicts the irrationality of √5, so 2 − 3√5 is irrational.
8. Assume √7 = a/b with a, b coprime, b ≠ 0. Then 7b² = a², so 7 divides a², hence 7 divides a (7 is prime). Put a = 7c: 7b² = 49c², so b² = 7c², and 7 divides b. Then 7 divides both a and b, a contradiction. So √7 is irrational.
9. Suppose √2 + √3 = r, where r is rational (r > 0). Then √3 = r − √2. Squaring: 3 = r² − 2r√2 + 2, so 2r√2 = r² − 1 and √2 = (r² − 1)/(2r). The right side is rational (r ≠ 0), so √2 would be rational, which contradicts Theorem 1.3. Hence √2 + √3 is irrational.
10. (i) 156 = 2² × 3 × 13; 234 = 2 × 3² × 13. (ii) Each bunch has HCF(156, 234) = 2 × 3 × 13 = 78 flowers. (iii) 156 ÷ 78 = 2 bunches of roses and 234 ÷ 78 = 3 bunches of marigolds: 5 bunches in all. (iv) LCM = 2² × 3² × 13 = 468; HCF × LCM = 78 × 468 = 36504 = 156 × 234.
