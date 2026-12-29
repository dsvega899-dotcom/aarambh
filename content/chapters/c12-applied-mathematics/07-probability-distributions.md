---
title: Probability Distributions
chapter: 7
summary: Random variables (discrete and continuous), probability distributions of a discrete random variable, mathematical expectation and its uses (games, fair games, insurance), variance and standard deviation with the rules for aX + b, the binomial, Poisson and normal distributions, the standard normal variate and the use of the normal table. CBSE Applied Mathematics Class 12, Unit IV, every syllabus topic, with worked examples and exercises solved.
---
## Chapter coverage

Every topic of the CBSE 2026-27 syllabus for this unit (Applied Mathematics, code 241), in syllabus order:

- ✅ 7.1 Probability distribution · random variable · discrete and continuous random variables with examples · probability distribution table of a discrete random variable · conditions ΣP = 1 and 0 ≤ P ≤ 1 · finding an unknown constant k · distributions from experiments with coins, dice, balls, cards and defective items (CBSE syllabus 4.1)
- ✅ 7.2 Mathematical expectation · E(X) = Σ xᵢpᵢ · meaning as a long-run average · games of chance · fair game · expected profit and insurance problems (CBSE syllabus 4.2)
- ✅ 7.3 Variance and standard deviation · Var(X) = Σ xᵢ²pᵢ − [E(X)]² · standard deviation · properties E(aX + b) = aE(X) + b and Var(aX + b) = a²Var(X) with proofs (CBSE syllabus 4.3)
- ✅ 7.4 Binomial distribution · Bernoulli trials and their conditions · P(X = r) = ⁿCᵣ pʳ qⁿ⁻ʳ · mean np, variance npq, standard deviation √(npq) · "exactly", "at least", "at most" problems · finding n and p from mean and variance (CBSE syllabus 4.4)
- ✅ 7.5 Poisson distribution · conditions (rare events, n large, p small, λ = np) · P(X = r) = e^(−λ) λʳ / r! · mean = variance = λ · Poisson approximation to the binomial · problems with e^(−λ) values (CBSE syllabus 4.5)
- ✅ 7.6 Normal distribution · characteristics of the normal curve · parameters μ and σ · empirical areas 68.27%, 95.45%, 99.73% · standard normal variate Z = (X − μ)/σ · using the standard normal table · problems on marks, heights, life of bulbs and number of students between two values (CBSE syllabus 4.6)
- ✅ Worked exercises with full solutions

> **CBSE 2026-27:** This chapter is **Unit IV, Probability Distributions (10 marks)** of Applied Mathematics (241). Expectation and variance are asked only for **discrete** random variables given by a table or by an experiment. For the binomial and Poisson distributions you must know the formulas, the conditions, the mean and variance, and how to solve "exactly / at least / at most" problems. The normal distribution is treated as a **continuous** distribution: you must know the properties of the curve and find probabilities using **Z = (X − μ)/σ and the standard normal table (area from 0 to z)**. No integration is needed; the formula of the normal curve is for information only. Values of e^(−λ) are given in the question or in a table.

## 7.1 Probability Distribution

### 7.1.1 Random variable

When we perform a random experiment, we are often interested not in the outcome itself but in a **number attached to it**. When three coins are tossed, a gambler cares about the *number of heads*; when a batch of bulbs is tested, a factory manager cares about the *number of defective bulbs*.

A **random variable** is a rule (a real-valued function) that assigns exactly **one real number to each outcome** of the sample space of a random experiment. Random variables are written with capital letters X, Y, Z, and the values they take with small letters x, y, z.

**Example.** Two coins are tossed. The sample space is S = {HH, HT, TH, TT}. Let X = number of heads. Then

| Outcome | HH | HT | TH | TT |
|---|---|---|---|---|
| Value of X | 2 | 1 | 1 | 0 |

So X can take the values 0, 1 and 2. On the same sample space we could define other random variables, for example Y = number of tails, or W = (number of heads) − (number of tails), which takes the values 2, 0, 0, −2. One experiment can carry many random variables.

### 7.1.2 Discrete and continuous random variables

| | **Discrete random variable** | **Continuous random variable** |
|---|---|---|
| Values | Only separate (isolated) values that can be listed or counted: 0, 1, 2, 3, … | Any value in an interval, including fractions and decimals |
| Usually comes from | **Counting** | **Measuring** |
| Examples | number of heads in 5 tosses; number of defective bulbs in a box; number of accidents on a road in a day; number of customers at a counter in an hour; number of children in a family | height of a student; weight of a packet; time taken to finish a race; life of an electric bulb in hours; amount of rainfall; temperature |
| Probabilities | Given for each value, P(X = xᵢ) | Given as **areas under a curve**; P(X = one exact value) = 0 |

A discrete random variable may take finitely many values (0 to 5) or a countably infinite list (0, 1, 2, … as in the Poisson distribution). Binomial and Poisson distributions are **discrete**; the normal distribution is **continuous**.

**Example 1.** Classify each as discrete or continuous: (a) the number of sixes in 10 throws of a die; (b) the time a customer waits at a bank; (c) the number of misprints on a page; (d) the weight of a newborn baby; (e) the number of cars sold by a dealer in a week.

*Solution.* (a) Discrete (counted, values 0 to 10). (b) Continuous (time is measured, any value such as 4.37 minutes). (c) Discrete (0, 1, 2, …). (d) Continuous (weight is measured). (e) Discrete (a count).

### 7.1.3 Probability distribution of a discrete random variable

Suppose a discrete random variable X takes the values x₁, x₂, …, xₙ with probabilities p₁, p₂, …, pₙ, where pᵢ = P(X = xᵢ). The **probability distribution** of X is the list (usually a table) of all its values together with their probabilities:

| X | x₁ | x₂ | x₃ | … | xₙ |
|---|---|---|---|---|---|
| P(X) | p₁ | p₂ | p₃ | … | pₙ |

A table is a valid probability distribution **only if both conditions hold**:

1. **0 ≤ pᵢ ≤ 1** for every i (no probability is negative or more than 1);
2. **Σ pᵢ = p₁ + p₂ + … + pₙ = 1** (the values cover every outcome, and different values are mutually exclusive).

The distribution can also be given by a formula, such as P(X = x) = kx for x = 1, 2, 3, 4.

**Example 2 (checking a table).** Which of these is a probability distribution?

| X | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| (a) P(X) | 0.3 | 0.2 | 0.4 | 0.1 |
| (b) P(X) | 0.5 | 0.3 | 0.3 | −0.1 |
| (c) P(X) | 0.2 | 0.3 | 0.3 | 0.1 |

*Solution.* (a) All values lie between 0 and 1 and the sum is 0.3 + 0.2 + 0.4 + 0.1 = 1. **Valid.** (b) The sum is 1, but P(X = 3) = −0.1 < 0. **Not valid.** (c) All values are between 0 and 1, but the sum is 0.9 ≠ 1. **Not valid.**

### 7.1.4 Finding an unknown constant k

When a table or formula contains an unknown k, use **Σ P = 1** to form an equation in k. If the equation is quadratic, reject any root that makes a probability negative (or more than 1).

**Example 3.** A random variable X has the distribution

| X | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| P(X) | 0.1 | k | 2k | 2k | k |

Find (i) k, (ii) P(X ≥ 2), (iii) P(X < 3), (iv) P(1 ≤ X ≤ 3).

*Solution.* (i) 0.1 + k + 2k + 2k + k = 1 ⇒ 6k = 0.9 ⇒ **k = 0.15**.
So P(0) = 0.1, P(1) = 0.15, P(2) = 0.3, P(3) = 0.3, P(4) = 0.15.
(ii) P(X ≥ 2) = 0.3 + 0.3 + 0.15 = **0.75**.
(iii) P(X < 3) = 0.1 + 0.15 + 0.3 = **0.55**.
(iv) P(1 ≤ X ≤ 3) = 0.15 + 0.3 + 0.3 = **0.75**.

**Example 4 (quadratic in k).** The distribution of X is

| X | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| P(X) | k | k | 2k | 3k² | 2k² |

Find k and P(X ≤ 2).

*Solution.* k + k + 2k + 3k² + 2k² = 1 ⇒ 5k² + 4k − 1 = 0 ⇒ (5k − 1)(k + 1) = 0 ⇒ k = 1/5 or k = −1.
k = −1 would give negative probabilities, so **k = 1/5 = 0.2**.
The table becomes 0.2, 0.2, 0.4, 0.12, 0.08 (sum 1 ✓).
P(X ≤ 2) = 0.2 + 0.2 + 0.4 = **0.8**.

**Example 5 (formula form).** P(X = x) = kx for x = 1, 2, 3, 4 and 0 otherwise. Find k and P(X > 2).

*Solution.* k(1 + 2 + 3 + 4) = 1 ⇒ 10k = 1 ⇒ **k = 1/10**. P(X > 2) = P(3) + P(4) = 3/10 + 4/10 = **7/10**.

### 7.1.5 Probability distributions from experiments

**Method.** (1) Decide what X counts. (2) List all its possible values. (3) Find the probability of each value using counting (combinations) or the multiplication rule. (4) Write the table and check that the sum is 1.

**Example 6 (coins).** Three coins are tossed. Find the distribution of X = number of heads.

*Solution.* There are 8 equally likely outcomes. X = 0: {TTT}; X = 1: {HTT, THT, TTH}; X = 2: {HHT, HTH, THH}; X = 3: {HHH}.

| X | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| P(X) | 1/8 | 3/8 | 3/8 | 1/8 |

Sum = 8/8 = 1 ✓.

**Example 7 (dice).** Two dice are thrown. X = the larger of the two numbers. Find the distribution of X.

*Solution.* There are 36 outcomes. X = k when both numbers are ≤ k but not both ≤ k − 1, so the number of outcomes is k² − (k − 1)² = 2k − 1.

| X | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| P(X) | 1/36 | 3/36 | 5/36 | 7/36 | 9/36 | 11/36 |

Sum = 36/36 = 1 ✓.

**Example 8 (balls, without replacement).** A bag has 4 red and 3 black balls. Two balls are drawn at random without replacement. Find the distribution of X = number of red balls.

*Solution.* Total ways = ⁷C₂ = 21.
P(X = 0) = ³C₂/21 = 3/21 = 1/7; P(X = 1) = (⁴C₁ × ³C₁)/21 = 12/21 = 4/7; P(X = 2) = ⁴C₂/21 = 6/21 = 2/7.

| X | 0 | 1 | 2 |
|---|---|---|---|
| P(X) | 1/7 | 4/7 | 2/7 |

**Example 9 (cards).** Two cards are drawn without replacement from a well-shuffled pack of 52. X = number of kings. Find the distribution.

*Solution.* ⁵²C₂ = 1326. P(0) = ⁴⁸C₂/1326 = 1128/1326 = 188/221; P(1) = (4 × 48)/1326 = 192/1326 = 32/221; P(2) = ⁴C₂/1326 = 6/1326 = 1/221. Sum = 221/221 = 1 ✓.

**Example 10 (defective items, with replacement).** A lot of 20 bulbs contains 5 defective ones. Two bulbs are drawn one by one **with replacement**. Find the distribution of X = number of defective bulbs.

*Solution.* On each draw P(defective) = 5/20 = 1/4 and P(good) = 3/4, and the draws are independent.
P(0) = (3/4)(3/4) = 9/16; P(1) = (1/4)(3/4) + (3/4)(1/4) = 6/16; P(2) = (1/4)(1/4) = 1/16.

| X | 0 | 1 | 2 |
|---|---|---|---|
| P(X) | 9/16 | 6/16 | 1/16 |

## 7.2 Mathematical Expectation

### 7.2.1 Definition

The **mathematical expectation** (or **expected value**, or **mean**) of a discrete random variable X with values xᵢ and probabilities pᵢ is

**E(X) = μ = Σ xᵢ pᵢ = x₁p₁ + x₂p₂ + … + xₙpₙ**

It is a **weighted average** of the values of X, the weights being their probabilities.

**Why this formula?** Suppose the experiment is repeated N times, with N large. The value xᵢ will occur about Npᵢ times. The total of all observed values is about Σ xᵢ(Npᵢ), so the average per trial is Σ xᵢpᵢ.

### 7.2.2 Interpretation

- E(X) is the **long-run average** value of X over many repetitions of the experiment.
- E(X) need **not** be a value X can actually take. For a die, E(X) = 3.5, though no face shows 3.5.
- In money problems, E(X) is the **average gain (or loss) per play** if the game is played many times. A business uses it to judge whether a scheme is profitable in the long run.

**Example 11.** Find the expected number of heads when two coins are tossed.

*Solution.* From 7.1.1: P(0) = 1/4, P(1) = 1/2, P(2) = 1/4. E(X) = 0 × 1/4 + 1 × 1/2 + 2 × 1/4 = **1**.

**Example 12.** Find the expected score when a fair die is thrown once.

*Solution.* E(X) = (1 + 2 + 3 + 4 + 5 + 6) × 1/6 = 21/6 = **3.5**. Over many throws, the average score settles near 3.5.

**Example 13.** Find E(X) for the "larger number on two dice" in Example 7.

*Solution.* E(X) = (1×1 + 2×3 + 3×5 + 4×7 + 5×9 + 6×11)/36 = (1 + 6 + 15 + 28 + 45 + 66)/36 = 161/36 ≈ **4.47**.

### 7.2.3 Games of chance and fair games

For a game, let X = **net gain** of the player (amount received minus amount paid). A loss is a negative gain.

- If E(X) > 0, the game is **favourable** to the player.
- If E(X) < 0, it is **unfavourable** to the player (favourable to the organiser).
- If **E(X) = 0**, the game is **fair**: in the long run neither side gains.

**Example 14.** A player tosses three fair coins. He wins ₹10 if 3 heads appear, ₹5 if 2 heads appear, ₹3 if 1 head appears, and loses ₹15 if no head appears. Find his expected gain.

*Solution.*

| Number of heads | 3 | 2 | 1 | 0 |
|---|---|---|---|---|
| Gain X (₹) | 10 | 5 | 3 | −15 |
| P | 1/8 | 3/8 | 3/8 | 1/8 |

E(X) = (10 × 1 + 5 × 3 + 3 × 3 − 15 × 1)/8 = (10 + 15 + 9 − 15)/8 = 19/8 = **₹2.375**. The game is favourable to the player.

**Example 15 (fair game).** A player throws a die. If a six appears he receives ₹a; otherwise he loses ₹2. Find a so that the game is fair.

*Solution.* E(gain) = a × 1/6 + (−2) × 5/6 = (a − 10)/6. Fair game ⇒ (a − 10)/6 = 0 ⇒ **a = ₹10**.

**Example 16 (lottery).** A lottery sells 1000 tickets at ₹20 each. There is one prize of ₹5000, two prizes of ₹1000 and five prizes of ₹500. Find the expected net gain of a person who buys one ticket.

*Solution.* Expected prize per ticket = (5000 × 1 + 1000 × 2 + 500 × 5)/1000 = 9500/1000 = ₹9.50.
Expected net gain = 9.50 − 20 = **−₹10.50**. On average the buyer loses ₹10.50 per ticket; the lottery is unfavourable to buyers.

### 7.2.4 Expected profit and insurance

Insurance companies and businesses use expectation to fix premiums and to compare plans. The expected profit is the amount the company makes **per policy on average** over a large number of policies.

**Example 17 (insurance).** A company sells a one-year life policy of ₹2,00,000 to a person for a premium of ₹5000. The probability that such a person dies within the year is 0.002. Find the company's expected profit on the policy.

*Solution.* If the person survives (probability 0.998), profit = ₹5000. If he dies (probability 0.002), the company receives 5000 and pays 2,00,000, so profit = −₹1,95,000.
E(profit) = 5000 × 0.998 + (−195000) × 0.002 = 4990 − 390 = **₹4600**.
(Quick check: premium − expected claim = 5000 − 0.002 × 200000 = 5000 − 400 = 4600.)

**Example 18 (business decision).** A contractor estimates that a project will give a profit of ₹3 lakh with probability 0.6 and a loss of ₹1 lakh with probability 0.4. Find his expected profit.

*Solution.* E = 3 × 0.6 + (−1) × 0.4 = 1.8 − 0.4 = **₹1.4 lakh**. Since it is positive, the project is worth taking up on average.

## 7.3 Variance and Standard Deviation

### 7.3.1 Definition and working formula

Two random variables can have the same mean but very different spreads. The **variance** measures the spread of X about its mean μ = E(X):

**Var(X) = σ² = Σ (xᵢ − μ)² pᵢ**

Expanding (xᵢ − μ)² = xᵢ² − 2μxᵢ + μ²:

Var(X) = Σ xᵢ²pᵢ − 2μ Σ xᵢpᵢ + μ² Σ pᵢ = E(X²) − 2μ·μ + μ²·1 = E(X²) − μ².

So the working formula is

**Var(X) = Σ xᵢ²pᵢ − [E(X)]² = E(X²) − [E(X)]²**

The **standard deviation** is the positive square root: **σ = SD(X) = √Var(X)**. It is in the same units as X. Variance is never negative; it is 0 only when X always takes the same value.

**Method.** Make columns x, p, xp, x²p; total the xp column to get E(X) and the x²p column to get E(X²); then subtract.

**Example 19.** Find the variance and standard deviation of the score on a fair die.

*Solution.* E(X) = 3.5 (Example 12). E(X²) = (1 + 4 + 9 + 16 + 25 + 36)/6 = 91/6.
Var(X) = 91/6 − (7/2)² = 91/6 − 49/4 = (182 − 147)/12 = **35/12 ≈ 2.917**. SD = √(35/12) ≈ **1.708**.

**Example 20.** Find the mean, variance and SD for the distribution of Example 3.

*Solution.*

| x | p | xp | x²p |
|---|---|---|---|
| 0 | 0.10 | 0 | 0 |
| 1 | 0.15 | 0.15 | 0.15 |
| 2 | 0.30 | 0.60 | 1.20 |
| 3 | 0.30 | 0.90 | 2.70 |
| 4 | 0.15 | 0.60 | 2.40 |
| **Total** | 1 | **2.25** | **6.45** |

E(X) = **2.25**; Var(X) = 6.45 − (2.25)² = 6.45 − 5.0625 = **1.3875**; SD = √1.3875 ≈ **1.178**.

**Example 21.** Find the mean and variance of the number of red balls in Example 8.

*Solution.* E(X) = 0 × 1/7 + 1 × 4/7 + 2 × 2/7 = 8/7.
E(X²) = 0 + 1 × 4/7 + 4 × 2/7 = 12/7.
Var(X) = 12/7 − 64/49 = (84 − 64)/49 = **20/49**; SD = √20/7 ≈ **0.639**.

**Example 22.** Find the mean and variance for the distribution of Example 4 (k = 0.2).

*Solution.* Values 0, 1, 2, 3, 4 with P = 0.2, 0.2, 0.4, 0.12, 0.08.
E(X) = 0 + 0.2 + 0.8 + 0.36 + 0.32 = **1.68**.
E(X²) = 0 + 0.2 + 1.6 + 1.08 + 1.28 = 4.16.
Var(X) = 4.16 − (1.68)² = 4.16 − 2.8224 = **1.3376**; SD ≈ **1.157**.

### 7.3.2 Properties of expectation and variance

Let a and b be constants.

**Property 1: E(aX + b) = aE(X) + b.**
Proof: E(aX + b) = Σ (axᵢ + b)pᵢ = a Σ xᵢpᵢ + b Σ pᵢ = aE(X) + b × 1 = aE(X) + b.

**Property 2: Var(aX + b) = a² Var(X).**
Proof: Let μ = E(X). Then E(aX + b) = aμ + b, so
Var(aX + b) = Σ [(axᵢ + b) − (aμ + b)]² pᵢ = Σ a²(xᵢ − μ)² pᵢ = a² Σ (xᵢ − μ)² pᵢ = a² Var(X).

**Special cases.**

- E(b) = b and Var(b) = 0 (a constant does not vary).
- E(aX) = aE(X) and Var(aX) = a²Var(X).
- Var(X + b) = Var(X): adding a constant **shifts** the values but does not change their spread.
- SD(aX + b) = |a| × SD(X) (standard deviation is never negative, so use |a|).

**Example 23.** E(X) = 5 and Var(X) = 4. Find E(3X − 2), Var(3X − 2), SD(3X − 2) and Var(7 − 2X).

*Solution.* E(3X − 2) = 3 × 5 − 2 = **13**. Var(3X − 2) = 9 × 4 = **36**, so SD = **6**. Var(7 − 2X) = (−2)² × 4 = **16** (the constant 7 has no effect, and the sign of −2 disappears on squaring).

**Example 24 (application).** A salesman's daily number of sales X has mean 4 and SD 1.5. He earns ₹500 a day plus ₹200 per sale. Find the mean and SD of his daily earning Y.

*Solution.* Y = 200X + 500. E(Y) = 200 × 4 + 500 = **₹1300**. SD(Y) = 200 × 1.5 = **₹300**.

## 7.4 Binomial Distribution

### 7.4.1 Bernoulli trials

Many experiments have only two outcomes that matter to us: a coin shows head or not; a bulb is defective or not; a patient recovers or not; a shot hits the target or misses. One outcome is called **success** (probability p) and the other **failure** (probability q = 1 − p). "Success" just means the outcome we are counting; it need not be a happy event.

Trials of a random experiment are called **Bernoulli trials** if they satisfy all four conditions:

1. The **number of trials n is finite and fixed** in advance.
2. The trials are **independent**: the result of one trial does not affect another.
3. Each trial has exactly **two outcomes**, success or failure.
4. The **probability of success p is the same** in every trial.

Drawing balls **with** replacement gives Bernoulli trials. Drawing **without** replacement does not, because the probability changes from draw to draw (unless the lot is very large).

### 7.4.2 The binomial formula

Let X = number of successes in n Bernoulli trials with success probability p. A particular sequence with r successes and n − r failures (such as SS…SFF…F) has probability pʳ qⁿ⁻ʳ by independence. The r successes can be placed among the n trials in ⁿCᵣ ways, and these sequences are mutually exclusive. Hence

**P(X = r) = ⁿCᵣ pʳ qⁿ⁻ʳ, r = 0, 1, 2, …, n, where q = 1 − p.**

X is said to follow the **binomial distribution with parameters n and p**, written **X ~ B(n, p)**. The name comes from the fact that the probabilities for r = 0, 1, …, n are the successive terms of the binomial expansion

(q + p)ⁿ = qⁿ + ⁿC₁ qⁿ⁻¹p + ⁿC₂ qⁿ⁻²p² + … + pⁿ,

and since q + p = 1, they add up to 1ⁿ = 1, as a distribution must.

**Useful complements.** P(at least one success) = 1 − P(X = 0) = 1 − qⁿ. P(X ≥ r) = 1 − P(X ≤ r − 1).

**Word guide.**

| Words in the question | Meaning |
|---|---|
| exactly r | P(X = r) |
| at least r / not less than r | P(X ≥ r) = P(r) + … + P(n) = 1 − P(X ≤ r − 1) |
| at most r / not more than r | P(X ≤ r) = P(0) + … + P(r) |
| more than r | P(X > r) = P(X ≥ r + 1) |
| fewer than r | P(X < r) = P(X ≤ r − 1) |

### 7.4.3 Mean, variance and standard deviation

For X ~ B(n, p):

**Mean = E(X) = np; Variance = npq; Standard deviation = √(npq)**

*Reason (mean).* E(X) = Σ r ⁿCᵣ pʳ qⁿ⁻ʳ. Using r × ⁿCᵣ = n × ⁿ⁻¹Cᵣ₋₁,
E(X) = np Σ (r = 1 to n) ⁿ⁻¹Cᵣ₋₁ pʳ⁻¹ qⁿ⁻ʳ = np (q + p)ⁿ⁻¹ = np.

*Reason (variance).* In the same way, using r(r − 1) ⁿCᵣ = n(n − 1) ⁿ⁻²Cᵣ₋₂, we get E[X(X − 1)] = n(n − 1)p². So E(X²) = n(n − 1)p² + np and
Var(X) = n(n − 1)p² + np − n²p² = np − np² = np(1 − p) = npq.

**Important consequence.** Since 0 < q < 1, **variance npq < mean np** for every binomial distribution. A question giving "mean 4, variance 6" describes an impossible binomial distribution.

**Example 25 (whole distribution).** Write the distribution of X ~ B(4, 1/3) and check the mean and variance formulas.

*Solution.* P(r) = ⁴Cᵣ (1/3)ʳ (2/3)⁴⁻ʳ.

| r | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| P(r) | 16/81 | 32/81 | 24/81 | 8/81 | 1/81 |

Sum = 81/81 = 1 ✓. From the table, E(X) = (0 + 32 + 48 + 24 + 4)/81 = 108/81 = 4/3, and np = 4 × 1/3 = 4/3 ✓.
E(X²) = (0 + 32 + 96 + 72 + 16)/81 = 216/81 = 8/3, so Var = 8/3 − 16/9 = 8/9, and npq = 4 × 1/3 × 2/3 = 8/9 ✓.

**Example 26 (exactly, at least, at most).** A fair coin is tossed 6 times. Find the probability of (i) exactly 4 heads, (ii) at least 4 heads, (iii) at most 1 head.

*Solution.* n = 6, p = q = 1/2, so P(r) = ⁶Cᵣ/64.
(i) P(4) = ⁶C₄/64 = 15/64.
(ii) P(X ≥ 4) = (⁶C₄ + ⁶C₅ + ⁶C₆)/64 = (15 + 6 + 1)/64 = 22/64 = **11/32**.
(iii) P(X ≤ 1) = (⁶C₀ + ⁶C₁)/64 = (1 + 6)/64 = **7/64**.

**Example 27 (at least one).** A die is thrown 5 times. Find the probability of getting at least one six.

*Solution.* n = 5, p = 1/6, q = 5/6. P(X ≥ 1) = 1 − (5/6)⁵ = 1 − 3125/7776 = **4651/7776 ≈ 0.598**.

**Example 28 (defective items).** 10% of the bulbs made by a machine are defective. A sample of 8 bulbs is taken. Find the probability that (i) none is defective, (ii) at most one is defective, (iii) at least two are defective.

*Solution.* n = 8, p = 0.1, q = 0.9.
(i) P(0) = (0.9)⁸ ≈ **0.4305**.
(ii) P(1) = 8 × 0.1 × (0.9)⁷ ≈ 0.3826, so P(X ≤ 1) ≈ 0.4305 + 0.3826 = **0.8131**.
(iii) P(X ≥ 2) = 1 − 0.8131 = **0.1869**.

**Example 29 (case: guessing in a test).** A test has 5 multiple-choice questions, each with 4 options, exactly one correct. A student guesses every answer. Find the probability that he gets at least 4 correct, and his expected number of correct answers.

*Solution.* n = 5, p = 1/4, q = 3/4.
P(X ≥ 4) = ⁵C₄ (1/4)⁴ (3/4) + (1/4)⁵ = 15/1024 + 1/1024 = 16/1024 = **1/64**.
Expected number correct = np = 5 × 1/4 = **1.25**.

**Example 30 (finding n).** How many times must a fair coin be tossed so that the probability of getting at least one head is at least 0.9?

*Solution.* P(at least one head) = 1 − (1/2)ⁿ ≥ 0.9 ⇒ (1/2)ⁿ ≤ 0.1 ⇒ 2ⁿ ≥ 10. Since 2³ = 8 < 10 and 2⁴ = 16 ≥ 10, the least value is **n = 4**.

### 7.4.4 Finding n and p from the mean and variance

Divide: **q = variance/mean = npq/np**. Then p = 1 − q, and n = mean/p.

**Example 31.** The mean and variance of a binomial distribution are 4 and 3. Find the distribution and P(X = 1).

*Solution.* q = 3/4, p = 1/4, n = 4 ÷ (1/4) = 16. So X ~ B(16, 1/4) and P(X = r) = ¹⁶Cᵣ (1/4)ʳ (3/4)¹⁶⁻ʳ.
P(X = 1) = 16 × (1/4) × (3/4)¹⁵ = 4 × (3/4)¹⁵ ≈ **0.0535**.

**Example 32.** The mean of a binomial distribution is 6 and its standard deviation is 2. Find n and p.

*Solution.* Variance = 2² = 4. q = 4/6 = 2/3, p = 1/3, n = 6 ÷ (1/3) = **18**, p = **1/3**.

**Example 33.** In 100 tosses of a fair coin, find the mean and SD of the number of heads.

*Solution.* np = 100 × 1/2 = **50**; npq = 25; SD = **5**.

## 7.5 Poisson Distribution

### 7.5.1 When does it arise?

Some events are **rare** in any single trial but have a very large number of chances to happen: misprints on a page, accidents at a crossing in a day, defective blades in a large batch, telephone calls at an exchange in a minute, insurance claims from a large group of policy holders, flaws in a length of cloth. Counting such events gives the **Poisson distribution**, named after the French mathematician S. D. Poisson.

**Conditions (as a limit of the binomial).**

1. The number of trials **n is very large** (n → ∞).
2. The probability of success **p is very small** (p → 0).
3. The product **np = λ is a finite, fixed number** (the average number of occurrences).

It also suits counts of events occurring **independently** and **at random** over an interval of time or space, at a constant average rate λ per interval.

### 7.5.2 The Poisson formula

**P(X = r) = e^(−λ) λʳ / r!, r = 0, 1, 2, 3, …**

Here e ≈ 2.71828 and λ > 0 is the **only parameter**. We write X ~ P(λ). The values r go on without end, but the probabilities become very small.

The probabilities add up to 1: Σ e^(−λ) λʳ/r! = e^(−λ)(1 + λ + λ²/2! + λ³/3! + …) = e^(−λ) × e^λ = 1.

**Why it is the limit of the binomial.** Put p = λ/n in ⁿCᵣ pʳ qⁿ⁻ʳ:
ⁿCᵣ (λ/n)ʳ (1 − λ/n)ⁿ⁻ʳ = [n(n − 1)…(n − r + 1)/nʳ] × (λʳ/r!) × (1 − λ/n)ⁿ × (1 − λ/n)^(−r).
As n → ∞, the first bracket → 1, (1 − λ/n)ⁿ → e^(−λ) and (1 − λ/n)^(−r) → 1, leaving e^(−λ)λʳ/r!.

**Handy recurrence.** P(X = r + 1) = [λ/(r + 1)] × P(X = r). Start from P(0) = e^(−λ).

Standard values (use those given in the question): e^(−0.02) = 0.9802, e^(−1) = 0.3679, e^(−1.5) = 0.2231, e^(−2) = 0.1353, e^(−3) = 0.0498.

### 7.5.3 Mean and variance

For X ~ P(λ): **Mean = λ, Variance = λ, SD = √λ.** The mean equals the variance; this is the distinguishing feature of the Poisson distribution.

*Reason.* E(X) = Σ r e^(−λ)λʳ/r! = λ e^(−λ) Σ (r ≥ 1) λʳ⁻¹/(r − 1)! = λ e^(−λ) e^λ = λ. Similarly E[X(X − 1)] = λ², so E(X²) = λ² + λ and Var(X) = λ² + λ − λ² = λ.
(From the binomial view: mean np = λ, and variance npq → λ because q → 1 when p → 0.)

### 7.5.4 Poisson as an approximation to the binomial

When n is large (say n ≥ 20) and p is small (say p ≤ 0.05), binomial probabilities are tedious to calculate; we use the Poisson distribution with **λ = np** instead.

**Example 34.** 2% of the items made by a factory are defective. Find the probability that a sample of 100 items has exactly 3 defectives, (a) using the Poisson approximation, (b) exactly by the binomial.

*Solution.* λ = np = 100 × 0.02 = 2.
(a) P(3) = e^(−2) × 2³/3! = 0.1353 × 8/6 ≈ **0.1804**.
(b) Binomial: ¹⁰⁰C₃ (0.02)³ (0.98)⁹⁷ ≈ 0.1823.
The approximation is close, and far easier to compute.

### 7.5.5 Worked problems

**Example 35 (misprints).** A book has on average 2 misprints per page. Find the probability that a page has (i) no misprint, (ii) at most 2 misprints. (e^(−2) = 0.1353)

*Solution.* λ = 2.
(i) P(0) = e^(−2) = **0.1353**.
(ii) P(X ≤ 2) = e^(−2)(1 + 2 + 2²/2) = 0.1353 × 5 = **0.6765**.

**Example 36 (accidents).** The number of accidents on a highway averages 3 per week. Find the probability of (i) no accident in a week, (ii) at least 2 accidents in a week. (e^(−3) = 0.0498)

*Solution.* λ = 3.
(i) P(0) = **0.0498**.
(ii) P(X ≥ 2) = 1 − [P(0) + P(1)] = 1 − e^(−3)(1 + 3) = 1 − 4 × 0.0498 = 1 − 0.1992 = **0.8008**.

**Example 37 (finding λ).** For a Poisson variable, P(X = 1) = P(X = 2). Find the mean and P(X = 4). (e^(−2) = 0.1353)

*Solution.* e^(−λ)λ = e^(−λ)λ²/2 ⇒ λ = λ²/2 ⇒ λ = 2 (λ ≠ 0). Mean = **2**.
P(4) = e^(−2) × 2⁴/4! = 0.1353 × 16/24 ≈ **0.0902**.

**Example 38 (insurance claims).** The chance that a policy holder makes a claim in a year is 1 in 1000. A company has 2000 such policies. Find the probability that at most one claim is made in a year. (e^(−2) = 0.1353)

*Solution.* λ = 2000 × 0.001 = 2. P(X ≤ 1) = e^(−2)(1 + 2) = 3 × 0.1353 = **0.4059**.

**Example 39 (telephone calls).** A switchboard receives on average 1 call per minute. Find the probability of (i) exactly 2 calls in a minute, (ii) at least one call in a minute. (e^(−1) = 0.3679)

*Solution.* λ = 1. (i) P(2) = 0.3679 × 1/2! ≈ **0.1839**. (ii) P(X ≥ 1) = 1 − 0.3679 = **0.6321**.

**Example 40 (expected frequencies).** Blades are packed 10 to a packet. The chance that a blade is defective is 0.002. In a lot of 10,000 packets, find the approximate number of packets with no defective, one defective and two defective blades. (e^(−0.02) = 0.9802)

*Solution.* λ = 10 × 0.002 = 0.02.
No defective: 10000 × 0.9802 = **9802 packets**.
One defective: 10000 × 0.9802 × 0.02 ≈ 196.04 ≈ **196 packets**.
Two defective: 10000 × 0.9802 × (0.02)²/2 ≈ 1.96 ≈ **2 packets**.

## 7.6 Normal Distribution

### 7.6.1 A continuous distribution

Heights of adults, marks of a large group of students, weights of packets filled by a machine, errors of measurement and the life of electric bulbs are measured quantities. When we draw a histogram of a large set of such data, it usually looks like a **symmetric bell**: most values are close to the average, and values far above or far below are rare. The smooth curve that fits such data is the **normal curve**, and the distribution is the **normal distribution**. It is the most important **continuous** distribution in statistics.

For a continuous variable, probabilities are **areas under the curve**: P(a < X < b) is the area under the curve between x = a and x = b. The area above one exact point is zero, so P(X = a) = 0 and P(a < X < b) = P(a ≤ X ≤ b).

For information, the equation of the normal curve with mean μ and standard deviation σ is

f(x) = [1/(σ√(2π))] × e^(−(x − μ)²/(2σ²)), −∞ < x < ∞.

We write **X ~ N(μ, σ²)**. The two numbers **μ (mean) and σ (standard deviation) are the parameters**: once they are known, the whole curve is known.

- **μ fixes the position** (the centre) of the curve. Changing μ slides the curve left or right without changing its shape.
- **σ fixes the spread.** A small σ gives a tall, narrow curve; a large σ gives a low, flat curve. The area stays 1 in every case.

![Three normal curves with the same mean μ and standard deviations 0.6, 1 and 1.6; the curve with the smallest σ is the tallest and narrowest, the one with the largest σ is the flattest, and each encloses total area 1](diagrams/c12-applied-mathematics/ch07-normal-different-sigma.svg)

### 7.6.2 Characteristics of the normal curve

1. It is **bell-shaped** and has a single peak (**unimodal**).
2. It is **symmetric about the line x = μ**: the part to the left of μ is the mirror image of the part to the right.
3. **Mean = median = mode = μ**, all at the centre.
4. The **highest point** is at x = μ, where the height is 1/(σ√(2π)). The height falls off on both sides.
5. The curve is **asymptotic to the x-axis**: it comes closer and closer to the axis as x moves away from μ in either direction but never touches it. In theory X can take any real value.
6. The **total area** under the curve is **1** (100%). By symmetry, the area on each side of μ is **0.5**.
7. The curve changes its direction of bending (points of inflection) at **x = μ − σ and x = μ + σ**: it bends downward between these points and upward outside them.
8. It is completely determined by the two parameters μ and σ.
9. **Empirical (area) rule:** a fixed share of the area lies within a given number of standard deviations of the mean, whatever μ and σ are:

| Interval | Area (proportion of values) |
|---|---|
| μ − σ to μ + σ | 0.6827 = **68.27%** |
| μ − 2σ to μ + 2σ | 0.9545 = **95.45%** |
| μ − 3σ to μ + 3σ | 0.9973 = **99.73%** |

So almost all values (99.73%) lie within 3σ of the mean; only 0.27% lie outside. Two other useful facts: 95% of the area lies within μ ± 1.96σ and 99% within μ ± 2.58σ.

![Normal curve with mean μ: the area between μ − σ and μ + σ is 68.27% (34.13% on each side), between μ − 2σ and μ + 2σ is 95.45% (an extra 13.59% on each side), and between μ − 3σ and μ + 3σ is 99.73% (an extra 2.14% on each side), leaving 0.135% beyond 3σ on each side](diagrams/c12-applied-mathematics/ch07-normal-curve-areas.svg)

Reading the diagram: from μ to μ + σ the area is 34.13%; from μ + σ to μ + 2σ it is 13.59%; from μ + 2σ to μ + 3σ it is 2.14%; beyond μ + 3σ only about 0.135% remains. The left side is the same by symmetry. (The table gives 2 × 0.3413 = 0.6826; the small difference from 0.6827 is only rounding.)

### 7.6.3 The standard normal variate

Every normal distribution has its own μ and σ, so we cannot keep a table for each one. Instead we convert X to the **standard normal variate**

**Z = (X − μ)/σ**

Z tells us **how many standard deviations X is above (+) or below (−) the mean**. By the properties in 7.3.2, E(Z) = (μ − μ)/σ = 0 and Var(Z) = Var(X)/σ² = 1. So **Z ~ N(0, 1)**: the **standard normal distribution**, with mean 0 and SD 1. Its curve is y = (1/√(2π)) e^(−z²/2), symmetric about z = 0.

Since the conversion keeps the order of values, **P(a < X < b) = P((a − μ)/σ < Z < (b − μ)/σ)**.

### 7.6.4 Using the standard normal table

The usual table gives **A(z) = P(0 < Z < z)**, the area under the standard normal curve **between 0 and z**, for z ≥ 0. Some useful values:

| z | 0.25 | 0.5 | 0.75 | 1.0 | 1.2 | 1.25 | 1.28 | 1.5 | 1.645 | 1.96 | 2.0 | 2.33 | 2.5 | 2.58 | 3.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A(z) | 0.0987 | 0.1915 | 0.2734 | 0.3413 | 0.3849 | 0.3944 | 0.3997 | 0.4332 | 0.4500 | 0.4750 | 0.4772 | 0.4901 | 0.4938 | 0.4951 | 0.4987 |

![Standard normal curve with the area from 0 to z = 1.5 shaded; this table area A(1.5) is 0.4332, the left half has area 0.5, and the right tail beyond 1.5 is 0.5 − 0.4332 = 0.0668](diagrams/c12-applied-mathematics/ch07-area-zero-to-z.svg)

Because the curve is symmetric and each half has area 0.5, every probability can be built from A(z). Let a, b > 0:

| Probability | How to get it from the table |
|---|---|
| P(0 < Z < a) | A(a) |
| P(−a < Z < 0) | A(a) (symmetry) |
| P(Z > a) | 0.5 − A(a) |
| P(Z < −a) | 0.5 − A(a) |
| P(Z < a) | 0.5 + A(a) |
| P(Z > −a) | 0.5 + A(a) |
| P(−a < Z < b) (opposite sides of 0) | A(a) + A(b) |
| P(a < Z < b), 0 < a < b (same side) | A(b) − A(a) |
| P(−b < Z < −a), 0 < a < b | A(b) − A(a) |
| P(−a < Z < a) | 2A(a) |

**Always draw a rough sketch** and shade the required area before using the table.

**Working in reverse.** If an area is given, find the z whose table value matches it. For example, if 10% of values lie above a cut-off, the area from 0 to z is 0.5 − 0.10 = 0.40, so z ≈ 1.28.

**Example 41 (standard normal areas).** Find (i) P(0 < Z < 1.5), (ii) P(Z > 1.2), (iii) P(−1 < Z < 2), (iv) P(1 < Z < 2), (v) P(Z < −0.5), (vi) P(Z < 1.28).

*Solution.*
(i) A(1.5) = **0.4332**.
(ii) 0.5 − A(1.2) = 0.5 − 0.3849 = **0.1151**.
(iii) A(1) + A(2) = 0.3413 + 0.4772 = **0.8185**.
(iv) A(2) − A(1) = 0.4772 − 0.3413 = **0.1359**.
(v) 0.5 − A(0.5) = 0.5 − 0.1915 = **0.3085**.
(vi) 0.5 + A(1.28) = 0.5 + 0.3997 = **0.8997**.

**Example 42 (marks of students).** The marks of 1000 students are normally distributed with mean 60 and SD 10. How many students score (i) more than 75, (ii) between 50 and 70, (iii) less than 45?

*Solution.* Z = (X − 60)/10.
(i) X = 75 ⇒ z = 1.5. P(X > 75) = 0.5 − 0.4332 = 0.0668. Number = 1000 × 0.0668 = 66.8 ≈ **67 students**.
(ii) X = 50 ⇒ z = −1; X = 70 ⇒ z = 1. P = 2 × 0.3413 = 0.6826. Number = 682.6 ≈ **683 students**.
(iii) X = 45 ⇒ z = −1.5. P(Z < −1.5) = 0.5 − 0.4332 = 0.0668. Number ≈ **67 students**.

**Example 43 (heights).** Heights of college students are normal with mean 165 cm and SD 5 cm. Find the probability that a student chosen at random is (i) taller than 175 cm, (ii) between 160 cm and 172.5 cm.

*Solution.* (i) z = (175 − 165)/5 = 2. P(Z > 2) = 0.5 − 0.4772 = **0.0228**.
(ii) z₁ = (160 − 165)/5 = −1, z₂ = (172.5 − 165)/5 = 1.5. P = A(1) + A(1.5) = 0.3413 + 0.4332 = **0.7745**.

**Example 44 (life of bulbs).** The life of a type of bulb is normally distributed with mean 1200 hours and SD 100 hours. In a lot of 2000 bulbs, how many are expected to last (i) more than 1350 hours, (ii) between 1050 and 1300 hours?

*Solution.* (i) z = (1350 − 1200)/100 = 1.5. P = 0.5 − 0.4332 = 0.0668. Number = 2000 × 0.0668 = 133.6 ≈ **134 bulbs**.
(ii) z₁ = (1050 − 1200)/100 = −1.5, z₂ = (1300 − 1200)/100 = 1. P = 0.4332 + 0.3413 = 0.7745. Number = 2000 × 0.7745 = **1549 bulbs**.

**Example 45 (cut-off marks).** In Example 42, the top 10% of students get grade A. Find the minimum marks for grade A.

*Solution.* We need z with P(Z > z) = 0.10, i.e. A(z) = 0.40, so z ≈ 1.28. Then x = μ + zσ = 60 + 1.28 × 10 = **72.8 marks** (about 73).

**Example 46 (finding μ and σ).** In a normal distribution, 15.87% of the values are below 50 and 2.28% are above 80. Find μ and σ.

*Solution.* Below 50 has area 0.1587 = 0.5 − 0.3413, so 50 is 1σ below the mean: (50 − μ)/σ = −1 ⇒ μ − σ = 50.
Above 80 has area 0.0228 = 0.5 − 0.4772, so 80 is 2σ above the mean: (80 − μ)/σ = 2 ⇒ μ + 2σ = 80.
Subtracting: 3σ = 30 ⇒ **σ = 10**, **μ = 60**.

**Example 47 (machine filling).** A machine fills packets with mean 500 g and SD 4 g, the weights being normal. What percentage of packets weigh less than 494 g?

*Solution.* z = (494 − 500)/4 = −1.5. P(Z < −1.5) = 0.5 − 0.4332 = 0.0668, i.e. about **6.68%** of packets.

## Summary

- A **random variable** assigns one real number to each outcome of a random experiment. It is **discrete** if it takes countable separate values (counting) and **continuous** if it takes any value in an interval (measuring).
- A **probability distribution** of a discrete X lists each value with its probability; it needs **0 ≤ pᵢ ≤ 1** and **Σ pᵢ = 1**. Use Σ pᵢ = 1 to find an unknown k, rejecting values that give negative probabilities.
- **Expectation** E(X) = Σ xᵢpᵢ is the long-run average of X. In games, E(net gain) = 0 means a **fair game**; expectation also fixes insurance premiums and expected profits.
- **Variance** Var(X) = E(X²) − [E(X)]² measures spread; **SD** is its positive square root. E(aX + b) = aE(X) + b and Var(aX + b) = a²Var(X).
- **Binomial distribution** B(n, p): n independent trials, two outcomes, constant p. P(X = r) = ⁿCᵣ pʳ qⁿ⁻ʳ, mean np, variance npq (always less than the mean), SD √(npq). Find q = variance/mean, then p and n.
- **Poisson distribution** P(λ): rare events, n large, p small, λ = np. P(X = r) = e^(−λ) λʳ/r!, mean = variance = λ. It approximates the binomial when n is large and p is small.
- **Normal distribution** N(μ, σ²): continuous, bell-shaped, symmetric about μ, mean = median = mode, asymptotic to the x-axis, total area 1; about 68.27%, 95.45% and 99.73% of values lie within 1, 2 and 3 SDs of the mean.
- Convert with **Z = (X − μ)/σ** to the standard normal N(0, 1) and use the table of areas from 0 to z, with symmetry and the 0.5 half-areas. Multiply a probability by the total number to get an expected count.

## Key formulas

| Topic | Formula / result |
|---|---|
| Conditions for a distribution | 0 ≤ pᵢ ≤ 1 and Σ pᵢ = 1 |
| Expectation (mean) | E(X) = μ = Σ xᵢpᵢ |
| E(X²) | Σ xᵢ²pᵢ |
| Variance | Var(X) = Σ (xᵢ − μ)²pᵢ = E(X²) − [E(X)]² |
| Standard deviation | σ = √Var(X) |
| Linear change | E(aX + b) = aE(X) + b; Var(aX + b) = a²Var(X); SD(aX + b) = (absolute value of a) × σ |
| Fair game | E(net gain) = 0 |
| Binomial | P(X = r) = ⁿCᵣ pʳ qⁿ⁻ʳ, r = 0, 1, …, n; q = 1 − p |
| Binomial mean, variance, SD | np, npq, √(npq) |
| Binomial, at least one | 1 − qⁿ |
| n and p from mean and variance | q = variance/mean; p = 1 − q; n = mean/p |
| Poisson | P(X = r) = e^(−λ) λʳ / r!, r = 0, 1, 2, … |
| Poisson mean, variance, SD | λ, λ, √λ |
| Poisson approximation | λ = np (n large, p small) |
| Poisson recurrence | P(r + 1) = [λ/(r + 1)] P(r) |
| Normal parameters | X ~ N(μ, σ²); mean = median = mode = μ |
| Empirical areas | μ ± σ: 68.27%; μ ± 2σ: 95.45%; μ ± 3σ: 99.73% |
| Standard normal variate | Z = (X − μ)/σ, Z ~ N(0, 1) |
| Table areas | P(Z > a) = 0.5 − A(a); P(Z < a) = 0.5 + A(a); P(−a < Z < b) = A(a) + A(b) |
| Expected count | Total number × probability |

## Common mistakes

- Forgetting to check **both** conditions (0 ≤ p ≤ 1 and Σp = 1) when testing a table, or keeping a negative root for k.
- Writing Var(X) = E(X²) − E(X) instead of E(X²) − [E(X)]²; the mean must be **squared**.
- Taking Var(aX + b) = aVar(X) + b. The constant b disappears and a is **squared**: Var(3X + 5) = 9Var(X).
- Giving a negative standard deviation: SD(−2X) = 2 SD(X), not −2 SD(X).
- In games, using the prize instead of the **net gain** (prize minus the entry fee).
- Using the binomial for draws **without replacement** from a small lot; the trials are not independent there.
- "At least 2" is P(X ≥ 2) = 1 − P(0) − P(1), not 1 − P(2).
- Accepting a binomial "distribution" whose variance is more than its mean; npq < np always.
- In the Poisson formula, forgetting r! or writing e^λ instead of e^(−λ); also forgetting that 0! = 1 and λ⁰ = 1.
- Thinking that the Poisson variable has a largest value; it can take every value 0, 1, 2, ….
- Reading the normal table value as P(Z < z). The usual table gives the area **from 0 to z**; add or subtract 0.5 as the sketch shows.
- Adding table areas when both limits are on the **same** side of the mean (subtract instead), or subtracting when they are on **opposite** sides (add instead).
- Leaving the number of students as a decimal, or giving a z-score instead of a probability as the final answer.

## Exercise solutions

**Exercise 1.** State whether each random variable is discrete or continuous: (a) number of goals in a football match; (b) the time to download a file; (c) the number of defective screws in a box of 100; (d) the height of a plant after 30 days.

*Solution.* (a) Discrete (count: 0, 1, 2, …). (b) Continuous (time is measured on an interval). (c) Discrete (0 to 100). (d) Continuous (height is measured).

**Exercise 2.** Give reasons why each of these is or is not a probability distribution:

| X | 1 | 2 | 3 |
|---|---|---|---|
| (a) P(X) | 0.4 | 0.4 | 0.3 |
| (b) P(X) | 1/2 | 1/3 | 1/6 |
| (c) P(X) | 0.6 | 0.5 | −0.1 |

*Solution.* (a) Sum = 1.1 ≠ 1, **not** a distribution. (b) Each value lies in [0, 1] and 1/2 + 1/3 + 1/6 = 1, **valid**. (c) Sum = 1 but P(X = 3) is negative, **not** a distribution.

**Exercise 3.** P(X = x) = k(x + 1) for x = 0, 1, 2, 3, and 0 otherwise. Find k and P(X ≥ 2).

*Solution.* k(1 + 2 + 3 + 4) = 1 ⇒ k = 1/10 = 0.1. P(X ≥ 2) = P(2) + P(3) = 3k + 4k = 7k = **0.7**.

**Exercise 4.** A random variable X has the distribution below. Find k, the mean, variance and SD.

| X | −2 | −1 | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|---|
| P(X) | 0.1 | k | 0.2 | 2k | 0.3 | k |

*Solution.* 0.1 + k + 0.2 + 2k + 0.3 + k = 1 ⇒ 4k = 0.4 ⇒ **k = 0.1**. The probabilities are 0.1, 0.1, 0.2, 0.2, 0.3, 0.1.
E(X) = −0.2 − 0.1 + 0 + 0.2 + 0.6 + 0.3 = **0.8**.
E(X²) = 0.4 + 0.1 + 0 + 0.2 + 1.2 + 0.9 = 2.8.
Var(X) = 2.8 − 0.64 = **2.16**; SD = √2.16 ≈ **1.47**.

**Exercise 5.** Three cards are drawn successively **with replacement** from a well-shuffled pack of 52. Find the distribution of the number of hearts, and its mean.

*Solution.* Each draw: P(heart) = 13/52 = 1/4, independent draws, so X ~ B(3, 1/4).
P(0) = (3/4)³ = 27/64; P(1) = 3(1/4)(3/4)² = 27/64; P(2) = 3(1/4)²(3/4) = 9/64; P(3) = (1/4)³ = 1/64. Sum = 64/64 ✓.
Mean = np = 3 × 1/4 = **3/4**.

**Exercise 6.** A lot of 15 bulbs contains 5 defective ones. A sample of 3 bulbs is drawn at random **without replacement**. Find the distribution of X = number of defective bulbs, and its mean and variance.

*Solution.* Total ways ¹⁵C₃ = 455.
P(0) = ¹⁰C₃/455 = 120/455 = 24/91; P(1) = (5 × ¹⁰C₂)/455 = 225/455 = 45/91; P(2) = (⁵C₂ × 10)/455 = 100/455 = 20/91; P(3) = ⁵C₃/455 = 10/455 = 2/91.
E(X) = (0 + 45 + 40 + 6)/91 = 91/91 = **1**.
E(X²) = (0 + 45 + 80 + 18)/91 = 143/91 = 11/7. Var(X) = 11/7 − 1 = **4/7**.

**Exercise 7.** A die is thrown twice. Let X = number of sixes. Find the distribution, mean and variance.

*Solution.* P(0) = (5/6)² = 25/36; P(1) = 2 × (1/6)(5/6) = 10/36; P(2) = 1/36.
E(X) = (10 + 2)/36 = **1/3**. E(X²) = (10 + 4)/36 = 14/36. Var = 14/36 − 4/36 = 10/36 = **5/18**.
(Check: this is B(2, 1/6), with np = 1/3 and npq = 2 × 1/6 × 5/6 = 5/18 ✓.)

**Exercise 8.** A man pays ₹10 to throw two dice. He receives ₹40 if a doublet (both numbers the same) appears, and nothing otherwise. Find his expected gain. What should he receive for a doublet to make the game fair?

*Solution.* P(doublet) = 6/36 = 1/6. Net gain: ₹30 with probability 1/6, −₹10 with probability 5/6.
E = 30/6 − 50/6 = −20/6 ≈ **−₹3.33** (a loss of ₹3.33 per game on average; unfair to the player).
Let the prize be ₹R. Fair ⇒ (R − 10)(1/6) − 10(5/6) = 0 ⇒ R − 10 = 50 ⇒ **R = ₹60**.

**Exercise 9 (insurance).** A car insurance policy pays ₹1,00,000 if the car is stolen (probability 0.01 in a year) and ₹50,000 if it is badly damaged (probability 0.05). Ignore other events. What premium should the company charge to make an expected profit of ₹2000 per policy?

*Solution.* Expected claim = 100000 × 0.01 + 50000 × 0.05 = 1000 + 2500 = ₹3500.
Premium − 3500 = 2000 ⇒ premium = **₹5500**.

**Exercise 10.** For a random variable X, E(X) = 2 and E(X²) = 8. Find Var(X), and the mean, variance and SD of Y = 3X + 5.

*Solution.* Var(X) = 8 − 2² = **4**. E(Y) = 3 × 2 + 5 = **11**. Var(Y) = 9 × 4 = **36**. SD(Y) = **6**.

**Exercise 11.** Five fair coins are tossed. Find the probability of at least 3 heads.

*Solution.* n = 5, p = 1/2. P(X ≥ 3) = (⁵C₃ + ⁵C₄ + ⁵C₅)/32 = (10 + 5 + 1)/32 = **1/2**.

**Exercise 12.** 20% of the items made by a machine are defective. Six items are chosen at random. Find the probability that (i) exactly 2 are defective, (ii) at most one is defective, (iii) at least one is defective. Also find the mean and variance of the number of defectives.

*Solution.* n = 6, p = 0.2, q = 0.8.
(i) P(2) = ⁶C₂ (0.2)² (0.8)⁴ = 15 × 0.04 × 0.4096 ≈ **0.2458**.
(ii) P(0) = (0.8)⁶ ≈ 0.2621; P(1) = 6 × 0.2 × (0.8)⁵ ≈ 0.3932. P(X ≤ 1) ≈ **0.6554**.
(iii) P(X ≥ 1) = 1 − 0.2621 = **0.7379**.
Mean = 6 × 0.2 = **1.2**; variance = 6 × 0.2 × 0.8 = **0.96**.

**Exercise 13.** The mean and variance of a binomial distribution are 20 and 16. Find n and p.

*Solution.* q = 16/20 = 0.8, p = 0.2, n = 20/0.2 = **100**. So X ~ B(100, 0.2).

**Exercise 14.** "The mean of a binomial distribution is 9 and its variance is 12." Comment.

*Solution.* q = 12/9 = 4/3 > 1, which is impossible for a probability. (Equivalently, variance npq must be less than the mean np.) So **no binomial distribution** has these values; the statement is false.

**Exercise 15.** The sum of the mean and variance of a binomial distribution is 15 and their product is 54. Find n and p.

*Solution.* Mean and variance are the roots of t² − 15t + 54 = 0, i.e. (t − 6)(t − 9) = 0, so they are 6 and 9. Since variance < mean, mean = 9 and variance = 6.
q = 6/9 = 2/3, p = 1/3, n = 9 ÷ (1/3) = **27**.

**Exercise 16.** Customers arrive at a counter at an average rate of 2 per minute (Poisson). Find the probability that in a given minute (i) at most one customer arrives, (ii) at least 3 customers arrive. (e^(−2) = 0.1353)

*Solution.* λ = 2.
(i) P(X ≤ 1) = e^(−2)(1 + 2) = 3 × 0.1353 = **0.4059**.
(ii) P(X ≤ 2) = e^(−2)(1 + 2 + 2) = 0.6765, so P(X ≥ 3) = 1 − 0.6765 = **0.3235**.

**Exercise 17.** 1% of the screws made by a machine are defective. Using the Poisson approximation, find the probability that a box of 200 screws has (i) no defective, (ii) at least 2 defectives. (e^(−2) = 0.1353)

*Solution.* λ = 200 × 0.01 = 2.
(i) P(0) = **0.1353**.
(ii) P(X ≥ 2) = 1 − e^(−2)(1 + 2) = 1 − 0.4059 = **0.5941**.

**Exercise 18.** For a Poisson variable X, P(X = 2) = 9 P(X = 4) + 90 P(X = 6). Find the mean and SD of X.

*Solution.* e^(−λ)λ²/2 = 9 e^(−λ)λ⁴/24 + 90 e^(−λ)λ⁶/720. Divide by e^(−λ)λ²: 1/2 = 3λ²/8 + λ⁴/8.
Multiply by 8: λ⁴ + 3λ² − 4 = 0 ⇒ (λ² + 4)(λ² − 1) = 0 ⇒ λ² = 1 ⇒ λ = 1 (λ > 0).
Mean = **1**, SD = √1 = **1**.

**Exercise 19 (car hire).** A firm has two cars for hire. The daily demand for cars follows a Poisson distribution with mean 1.5. Find the probability that on a given day (i) neither car is used, (ii) some demand is refused. (e^(−1.5) = 0.2231)

*Solution.* λ = 1.5.
(i) P(0) = **0.2231**.
(ii) Demand is refused when more than 2 cars are asked for. P(X ≤ 2) = e^(−1.5)(1 + 1.5 + 1.5²/2) = 0.2231 × 3.625 ≈ 0.8087. So P(X > 2) ≈ 1 − 0.8087 = **0.1913**.

**Exercise 20.** Weights of 500 students are normally distributed with mean 70 kg and SD 5 kg. Find the number of students with weight (i) between 60 kg and 75 kg, (ii) more than 80 kg.

*Solution.* (i) z₁ = (60 − 70)/5 = −2, z₂ = (75 − 70)/5 = 1. P = A(2) + A(1) = 0.4772 + 0.3413 = 0.8185. Number = 500 × 0.8185 = 409.25 ≈ **409**.
(ii) z = (80 − 70)/5 = 2. P = 0.5 − 0.4772 = 0.0228. Number = 500 × 0.0228 = 11.4 ≈ **11**.

**Exercise 21.** In a normal distribution, 30.85% of the items are below 45 and 6.68% are above 75. Find the mean and SD.

*Solution.* Area below 45 = 0.3085 = 0.5 − 0.1915, so z = −0.5: (45 − μ)/σ = −0.5 ⇒ μ − 0.5σ = 45.
Area above 75 = 0.0668 = 0.5 − 0.4332, so z = 1.5: (75 − μ)/σ = 1.5 ⇒ μ + 1.5σ = 75.
Subtracting: 2σ = 30 ⇒ **σ = 15**, μ = 45 + 7.5 = **52.5**.

**Exercise 22.** The life of a type of battery is normally distributed with mean 300 days and SD 50 days. Find (i) the percentage of batteries lasting less than 250 days, (ii) the probability that a battery lasts between 250 and 400 days, (iii) the guarantee period such that only 2.28% of batteries fail within it.

*Solution.* (i) z = (250 − 300)/50 = −1. P(Z < −1) = 0.5 − 0.3413 = 0.1587, i.e. **15.87%**.
(ii) z₁ = −1, z₂ = (400 − 300)/50 = 2. P = 0.3413 + 0.4772 = **0.8185**.
(iii) Area 0.0228 in the left tail ⇒ A(z) = 0.4772 ⇒ z = −2. Guarantee = 300 − 2 × 50 = **200 days**.

**Exercise 23.** For the standard normal variate Z, find c if (i) P(Z > c) = 0.025, (ii) P(−c < Z < c) = 0.99.

*Solution.* (i) A(c) = 0.5 − 0.025 = 0.475 ⇒ **c = 1.96**.
(ii) 2A(c) = 0.99 ⇒ A(c) = 0.495 ⇒ **c ≈ 2.58**.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** A student says, "The mean of a binomial distribution is 5 and its variance is 6." Explain why this is impossible. If instead the mean is 5 and the variance is 4, find n and p, and the probability of at least one success.

::: solve
Step: For B(n, p), mean = np and variance = npq, so q = variance ÷ mean.
Step: With mean 5 and variance 6, q = 6/5 > 1, impossible since 0 < q < 1. Variance must be less than the mean.
Step: With variance 4: q = 4/5 = 0.8, p = 0.2, n = 5 ÷ 0.2 = 25.
Step: P(X ≥ 1) = 1 − q²⁵ = 1 − (0.8)²⁵ ≈ 1 − 0.0038 = 0.9962.
Answer: For a binomial distribution mean = np and variance = npq, so q = variance/mean. With mean 5 and variance 6 we would get q = 6/5, which is more than 1 and cannot be a probability; in fact npq < np always, so the variance of a binomial distribution must be less than its mean. With mean 5 and variance 4, q = 4/5 = 0.8, p = 1 − 0.8 = 0.2 and n = 5/0.2 = 25. Then P(at least one success) = 1 − (0.8)²⁵ ≈ 1 − 0.0038 = 0.9962.
:::

**Q2.** A machine fills sugar bags whose weights are normally distributed with mean 1000 g and SD 10 g. Bags lighter than 980 g are rejected. What percentage of bags are rejected, and what is the probability that a bag weighs between 990 g and 1015 g? In a day's output of 10,000 bags, about how many are rejected?

::: solve
Step: Convert with Z = (X − 1000)/10. For 980 g, z = −2; for 990 g, z = −1; for 1015 g, z = 1.5.
Step: P(X < 980) = P(Z < −2) = 0.5 − 0.4772 = 0.0228, that is 2.28% rejected.
Step: P(990 < X < 1015) = A(1) + A(1.5) = 0.3413 + 0.4332 = 0.7745, as the limits lie on opposite sides of the mean.
Step: Rejected bags in a day = 10000 × 0.0228 = 228.
Answer: Let X be the weight of a bag, X ~ N(1000, 10²), and Z = (X − 1000)/10. For 980 g, z = −2, so P(X < 980) = P(Z < −2) = 0.5 − 0.4772 = 0.0228; hence 2.28% of bags are rejected. For 990 g and 1015 g, z = −1 and 1.5, which lie on opposite sides of 0, so P(990 < X < 1015) = 0.3413 + 0.4332 = 0.7745. Out of 10,000 bags, about 10000 × 0.0228 = 228 bags are rejected each day.
:::

### Long answer question (5 marks)

**Q3.** A factory finds that 2% of the electric switches it makes are defective. Switches are packed in boxes of 100. (a) Explain why the Poisson distribution can be used for the number of defective switches in a box, and state its mean and standard deviation. (b) Find the probability that a box contains no defective switch and that it contains at most 2 defective switches. (c) In a consignment of 500 boxes, how many boxes are expected to contain more than 2 defective switches? (e^(−2) = 0.1353)

::: solve
Step: Each box is n = 100 trials with p = 0.02: n is large, p is small, so use Poisson with λ = np = 2.
Step: Mean = variance = λ = 2, so SD = √2 ≈ 1.414.
Step: P(X = 0) = e^(−2) = 0.1353.
Step: P(X ≤ 2) = e^(−2)(1 + 2 + 2²/2) = 0.1353 × 5 = 0.6765.
Step: P(X > 2) = 1 − 0.6765 = 0.3235; expected boxes = 500 × 0.3235 = 161.75 ≈ 162.
Answer: Let X be the number of defective switches in a box of 100. Strictly, X is binomial with n = 100 and p = 0.02, since each switch is either defective or not and switches are independent. But n is large and p is very small, with np = 2 a fixed finite number, and defects are rare events. These are exactly the conditions under which the binomial distribution is well approximated by the Poisson distribution with λ = np = 2. For a Poisson distribution the mean and variance are both λ, so the mean number of defectives per box is 2 and the standard deviation is √2 ≈ 1.414.
Answer: Using P(X = r) = e^(−λ) λʳ / r! with λ = 2 and e^(−2) = 0.1353, the probability of no defective switch is P(0) = e^(−2) = 0.1353. Next, P(1) = 0.1353 × 2 = 0.2706 and P(2) = 0.1353 × 2²/2! = 0.2706. Hence P(at most 2 defectives) = 0.1353 + 0.2706 + 0.2706 = 0.6765. The probability that a box has more than 2 defective switches is therefore 1 − 0.6765 = 0.3235.
Answer: In 500 boxes, the expected number of boxes with more than 2 defective switches is 500 × 0.3235 = 161.75, that is about 162 boxes, while about 500 × 0.1353 ≈ 68 boxes will be completely free of defects. The factory can use such figures to decide on replacement guarantees and on quality checks, since about one box in three will contain three or more faulty switches.
:::

## Practice questions

1. (1 mark) If X ~ B(10, 0.4), find the variance of X.
2. (1 mark) The standard deviation of a Poisson variable is 3. Find its mean.
3. (1 mark) What percentage of the area under a normal curve lies between μ − 2σ and μ + 2σ?
4. (2 marks) If X ~ B(6, 1/2), find P(X = 3).
5. (3 marks) P(X = x) = k/x for x = 1, 2, 3, 4 and 0 otherwise. Find k and P(X ≤ 2).
6. (3 marks) Three fair coins are tossed. Find the mean and variance of the number of tails.
7. (3 marks) The probability that a student entering a university will graduate is 0.4. For 3 students, find the probability that (i) none graduates, (ii) exactly one graduates, (iii) at least one graduates.
8. (3 marks) A typist makes on average 1.5 errors per page (Poisson). Find the probability that a page has (i) no error, (ii) at least 2 errors. (e^(−1.5) = 0.2231)
9. (5 marks) The marks of 400 students are normally distributed with mean 50 and SD 8. Find (i) the number of students scoring more than 62, (ii) the number scoring between 42 and 66, (iii) the minimum marks of the top 2.28% of students.
10. (Case-based) At a school fair, a stall charges ₹20 to roll a fair die once. The player gets ₹60 if a 6 appears, ₹30 if a 5 appears, and nothing otherwise.
    (i) Write the probability distribution of the player's net gain X.
    (ii) Find E(X). Is the game fair?
    (iii) Keeping the ₹30 prize for a 5, what prize for a 6 would make the game fair?

### Answers

1. Var = npq = 10 × 0.4 × 0.6 = **2.4**.
2. For Poisson, variance = mean = λ. SD 3 ⇒ λ = 3² = **9**.
3. **95.45%**.
4. P(3) = ⁶C₃ (1/2)⁶ = 20/64 = **5/16**.
5. k(1 + 1/2 + 1/3 + 1/4) = 1 ⇒ k × 25/12 = 1 ⇒ **k = 12/25**. P(X ≤ 2) = k(1 + 1/2) = (12/25)(3/2) = **18/25 = 0.72**.
6. X ~ B(3, 1/2). Mean = np = **1.5**; variance = npq = 3 × 1/2 × 1/2 = **0.75**. (From the table 1/8, 3/8, 3/8, 1/8: E(X) = 12/8 = 1.5, E(X²) = 24/8 = 3, Var = 3 − 2.25 = 0.75 ✓.)
7. n = 3, p = 0.4, q = 0.6. (i) P(0) = (0.6)³ = **0.216**. (ii) P(1) = 3 × 0.4 × 0.36 = **0.432**. (iii) P(X ≥ 1) = 1 − 0.216 = **0.784**.
8. λ = 1.5. (i) P(0) = **0.2231**. (ii) P(X ≤ 1) = 0.2231(1 + 1.5) = 0.5578, so P(X ≥ 2) = 1 − 0.5578 = **0.4422**.
9. Z = (X − 50)/8. (i) z = (62 − 50)/8 = 1.5; P = 0.5 − 0.4332 = 0.0668; number = 400 × 0.0668 = 26.72 ≈ **27**. (ii) z₁ = (42 − 50)/8 = −1, z₂ = (66 − 50)/8 = 2; P = 0.3413 + 0.4772 = 0.8185; number = 400 × 0.8185 = 327.4 ≈ **327**. (iii) Top 2.28% ⇒ A(z) = 0.5 − 0.0228 = 0.4772 ⇒ z = 2; marks = 50 + 2 × 8 = **66**.
10. (i) Net gains: 60 − 20 = ₹40 (on a 6), 30 − 20 = ₹10 (on a 5), −₹20 (on 1 to 4).

| X (₹) | 40 | 10 | −20 |
|---|---|---|---|
| P(X) | 1/6 | 1/6 | 4/6 |

(ii) E(X) = (40 + 10 − 80)/6 = −30/6 = **−₹5**. The game is **not fair**; on average the player loses ₹5 per roll, which is the stall's profit.

(iii) Let the prize for a 6 be ₹a. E = (a − 20)/6 + 10/6 − 80/6 = 0 ⇒ a − 20 = 70 ⇒ **a = ₹90**.
