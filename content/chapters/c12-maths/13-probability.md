---
title: Probability
chapter: 13
summary: Conditional probability P(E|F) and its properties, the multiplication theorem for two and three events, independent events (and how they differ from mutually exclusive events), partitions of a sample space, the theorem of total probability and Bayes' theorem, with tree diagrams and many worked problems on coins, dice, cards, urns, machines and medical tests. NCERT Class 12 Mathematics, Chapter 13, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Mathematics Part II, Class 12, Chapter 13, current rationalised book), in book order:

- ✅ 13.1 Introduction · probability as a measure of uncertainty · classical and axiomatic approaches (from Class 11) · what this chapter adds
- ✅ 13.2 Conditional Probability · three-coin illustration (at least two heads, given the first coin shows tail) · definition P(E|F) = P(E ∩ F)/P(F) · formula n(E ∩ F)/n(F) for equally likely outcomes
- ✅ 13.2.1 Properties of conditional probability · Properties 1, 2, 3 with proofs · Examples 1–7
- ✅ Exercise 13.1 (Questions 1–17)
- ✅ 13.3 Multiplication Theorem on Probability · two events · three (and more) events · Examples 8–9
- ✅ 13.4 Independent Events · the spade-and-ace illustration · definition by P(E ∩ F) = P(E) P(F) · independent experiments · independent versus mutually exclusive · mutual independence of three events · Examples 10–12 · theorem: E, F independent ⇒ E, F′ independent (with proof) · Examples 13–14
- ✅ Exercise 13.2 (Questions 1–18)
- ✅ 13.5 Bayes' Theorem · the two-bag "reverse" question · 13.5.1 Partition of a sample space · 13.5.2 Theorem of total probability (with proof) · Example 15 · Bayes' theorem (statement and proof) · remark on hypotheses, a priori and a posteriori probabilities · Examples 16–21
- ✅ Exercise 13.3 (Questions 1–14)
- ✅ Miscellaneous Examples 22–24
- ✅ Miscellaneous Exercise on Chapter 13 (Questions 1–13)
- ✅ Summary
- ✅ All NCERT exercise questions solved (Exercise 13.1, 13.2, 13.3 and the Miscellaneous Exercise on Chapter 13)

> **CBSE 2026-27:** This chapter is **Unit VI Probability (8 marks)**. The syllabus lists: **conditional probability, multiplication theorem on probability, independent events, total probability and Bayes' theorem** (checked against the 2025-26 CBSE curriculum on cbseacademic.nic.in and the 2026-27 syllabus copy of the Delhi Directorate of Education, which follows CBSE). In the 2023 rationalisation NCERT **removed** Section 13.6 "Random Variables and its Probability Distributions" (with mean and variance, Exercise 13.4) and Section 13.7 "Bernoulli Trials and Binomial Distribution" (Exercise 13.5), and six Miscellaneous Exercise questions. These topics are **not** in the current book and **not** in the CBSE syllabus, so they are not covered here. (One remaining Miscellaneous question, Q4, is about 10 independent people; it is solved below using only the multiplication rule and counting.)

## 13.1 Introduction

In earlier classes you learnt that **probability** measures **uncertainty**: how likely an event of a random experiment is. You met two ways of assigning probabilities:

- the **classical** approach, where all outcomes are **equally likely** and P(E) = (number of outcomes favourable to E)/(total number of outcomes);
- the **axiomatic** approach (Class 11), where probability is a function P on the events of a sample space S with P(E) ≥ 0, P(S) = 1, and P(E ∪ F) = P(E) + P(F) whenever E and F are mutually exclusive.

From these we already know useful rules, such as P(E′) = 1 − P(E), P(∅) = 0 and P(E ∪ F) = P(E) + P(F) − P(E ∩ F).

In this chapter we ask a new question: **how does the probability of an event change when we learn that another event has happened?** This leads to **conditional probability**, which in turn gives the **multiplication rule**, the idea of **independent events**, the **theorem of total probability** and **Bayes' theorem**.

## 13.2 Conditional Probability

**An illustration.** Toss three fair coins. The sample space is

S = {HHH, HHT, HTH, THH, HTT, THT, TTH, TTT},

and each of these 8 outcomes has probability 1/8.

Let E = "at least two heads appear" and F = "the first coin shows a tail". Then

E = {HHH, HHT, HTH, THH}, so P(E) = 4/8 = 1/2

F = {THH, THT, TTH, TTT}, so P(F) = 4/8 = 1/2

E ∩ F = {THH}, so P(E ∩ F) = 1/8

Now suppose we are **told** that the first coin shows a tail, that is, F has occurred. Then the outcomes outside F are impossible, and only the 4 outcomes of F remain. Among these, only THH is in E. The four outcomes of F are still equally likely, so the probability of E **given that F has occurred** is 1/4, not 1/2.

Notice that 1/4 = (1/8)/(4/8) = P(E ∩ F)/P(F). In words: once F has happened, **F becomes the new sample space**, and the only part of E that still matters is E ∩ F.

![Two Venn diagrams: on the left the sample space S with overlapping events E and F; on the right F alone is the new sample space and only the part E ∩ F of E is counted, so P(E|F) = P(E ∩ F)/P(F)](diagrams/c12-maths/ch13-conditional-venn.svg)

**Definition.** If E and F are two events of the same sample space of a random experiment, the **conditional probability of E given that F has occurred**, written **P(E|F)**, is

**P(E|F) = P(E ∩ F)/P(F), provided P(F) ≠ 0.**

- P(E|F) is read "probability of E given F".
- If P(F) = 0, P(E|F) is **not defined**.
- When all outcomes are **equally likely**, P(E ∩ F) = n(E ∩ F)/n(S) and P(F) = n(F)/n(S), so

**P(E|F) = n(E ∩ F)/n(F)** (count inside F only).

In the illustration, n(E ∩ F) = 1 and n(F) = 4, so P(E|F) = 1/4.

### 13.2.1 Properties of conditional probability

Let E and F be events of a sample space S with P(F) ≠ 0.

**Property 1.** P(S|F) = P(F|F) = 1.

*Proof.* P(S|F) = P(S ∩ F)/P(F) = P(F)/P(F) = 1, because S ∩ F = F. Similarly P(F|F) = P(F ∩ F)/P(F) = P(F)/P(F) = 1. So P(S|F) = P(F|F) = 1. ∎

**Property 2.** If A and B are any two events of S and F is an event with P(F) ≠ 0, then

**P((A ∪ B)|F) = P(A|F) + P(B|F) − P((A ∩ B)|F).**

In particular, if A and B are **disjoint** (mutually exclusive), then P((A ∪ B)|F) = P(A|F) + P(B|F).

*Proof.* By the definition and the distributive law (A ∪ B) ∩ F = (A ∩ F) ∪ (B ∩ F),

P((A ∪ B)|F) = P[(A ∪ B) ∩ F]/P(F) = P[(A ∩ F) ∪ (B ∩ F)]/P(F).

By the addition rule, P[(A ∩ F) ∪ (B ∩ F)] = P(A ∩ F) + P(B ∩ F) − P[(A ∩ F) ∩ (B ∩ F)], and (A ∩ F) ∩ (B ∩ F) = (A ∩ B) ∩ F. So

P((A ∪ B)|F) = P(A ∩ F)/P(F) + P(B ∩ F)/P(F) − P(A ∩ B ∩ F)/P(F) = P(A|F) + P(B|F) − P((A ∩ B)|F).

If A and B are disjoint, A ∩ B = ∅, so P((A ∩ B)|F) = P(∅)/P(F) = 0, which gives the special case. ∎

**Property 3.** P(E′|F) = 1 − P(E|F).

*Proof.* E and E′ are disjoint and E ∪ E′ = S. By Property 1, 1 = P(S|F) = P((E ∪ E′)|F), and by Property 2 for disjoint events this equals P(E|F) + P(E′|F). So P(E′|F) = 1 − P(E|F). ∎

These properties show that, for a fixed F, conditional probability P( · |F) behaves exactly like an ordinary probability, with F playing the role of the sample space. Also 0 ≤ P(E|F) ≤ 1 always.

**Example 1.** If P(A) = 7/13, P(B) = 9/13 and P(A ∩ B) = 4/13, find P(A|B).

*Solution.* P(A|B) = P(A ∩ B)/P(B) = (4/13)/(9/13) = **4/9**.

**Example 2.** A family has two children. What is the probability that both children are boys, given that at least one of them is a boy?

*Solution.* Write b for boy and g for girl, the elder child first. S = {(b, b), (g, b), (b, g), (g, g)}, all equally likely. Let E = "both are boys" = {(b, b)} and F = "at least one is a boy" = {(b, b), (g, b), (b, g)}. Then E ∩ F = {(b, b)}, so

P(E|F) = n(E ∩ F)/n(F) = **1/3**.

(Many people guess 1/2. The point is that "at least one boy" leaves **three** equally likely families, not two.)

**Example 3.** Ten cards numbered 1 to 10 are placed in a box, mixed well, and one card is drawn at random. If it is known that the number on the card is more than 3, what is the probability that it is an even number?

*Solution.* Let A = "the number is even" = {2, 4, 6, 8, 10} and B = "the number is more than 3" = {4, 5, 6, 7, 8, 9, 10}. Then A ∩ B = {4, 6, 8, 10}.

P(B) = 7/10 and P(A ∩ B) = 4/10, so P(A|B) = (4/10)/(7/10) = **4/7**.

**Example 4.** A school has 1000 students, of whom 430 are girls. It is known that 10% of the girls study in Class XII. What is the probability that a student chosen at random studies in Class XII, given that the chosen student is a girl?

*Solution.* Let E = "the student studies in Class XII" and F = "the student is a girl". Number of girls in Class XII = 10% of 430 = 43. So P(E ∩ F) = 43/1000 and P(F) = 430/1000.

P(E|F) = (43/1000)/(430/1000) = 43/430 = **0.1**.

**Example 5.** A die is thrown three times. Events A and B are: A = "4 appears on the third throw", B = "6 appears on the first throw and 5 on the second throw". Find P(A|B).

*Solution.* The sample space has 6 × 6 × 6 = 216 equally likely outcomes.

B = {(6, 5, 1), (6, 5, 2), (6, 5, 3), (6, 5, 4), (6, 5, 5), (6, 5, 6)}, so P(B) = 6/216.

A ∩ B = {(6, 5, 4)}, so P(A ∩ B) = 1/216.

P(A|B) = (1/216)/(6/216) = **1/6**. (Knowing the first two throws tells us nothing about the third.)

**Example 6.** A die is thrown twice and the sum of the numbers appearing is observed to be 6. What is the conditional probability that the number 4 has appeared at least once?

*Solution.* There are 36 equally likely outcomes. Let F = "the sum is 6" = {(1, 5), (2, 4), (3, 3), (4, 2), (5, 1)} and E = "4 appears at least once". E has 11 outcomes: (4, 1), …, (4, 6) and (1, 4), (2, 4), (3, 4), (5, 4), (6, 4). Then E ∩ F = {(2, 4), (4, 2)}.

P(E|F) = n(E ∩ F)/n(F) = **2/5**.

**Example 7.** A coin is tossed. If it shows a head, the coin is tossed again; if it shows a tail, a die is thrown. Find the conditional probability of the event "the die shows a number greater than 4", given that "there is at least one tail".

*Solution.* The outcomes are S = {(H, H), (H, T), (T, 1), (T, 2), (T, 3), (T, 4), (T, 5), (T, 6)}. They are **not** equally likely:

- P(H, H) = 1/2 × 1/2 = 1/4 and P(H, T) = 1/4;
- P(T, k) = 1/2 × 1/6 = 1/12 for each k = 1, …, 6.

(Check: 1/4 + 1/4 + 6 × 1/12 = 1.)

![Tree diagram for Example 7: a head leads to a second toss (HH, HT each 1/4); a tail leads to a die throw (T1 to T6 each 1/12); P(E|F) = (1/6)/(3/4) = 2/9](diagrams/c12-maths/ch13-example-7-tree.svg)

Let F = "at least one tail" = {(H, T), (T, 1), …, (T, 6)}, so P(F) = 1/4 + 6/12 = 3/4.

Let E = "the die shows a number greater than 4" = {(T, 5), (T, 6)}, so P(E) = 2/12 = 1/6, and E ∩ F = E.

P(E|F) = (1/6)/(3/4) = 4/18 = **2/9**.

(Because the outcomes are not equally likely, we must use P(E ∩ F)/P(F), not a count n(E ∩ F)/n(F), which would wrongly give 2/7.)

> **Exercise 13.1** comes here in the book. All its questions are solved in the "NCERT exercise solutions" section below.

## 13.3 Multiplication Theorem on Probability

Let E and F be two events of a sample space. The event "both E and F occur" is E ∩ F, also written EF. Rearranging the definition of conditional probability:

P(E|F) = P(E ∩ F)/P(F) gives P(E ∩ F) = P(F) · P(E|F), if P(F) ≠ 0,

P(F|E) = P(F ∩ E)/P(E) gives P(E ∩ F) = P(E) · P(F|E), if P(E) ≠ 0.

Since E ∩ F = F ∩ E, we get the **multiplication rule of probability**:

**P(E ∩ F) = P(E) P(F|E) = P(F) P(E|F)**, provided P(E) ≠ 0 and P(F) ≠ 0 respectively.

In words: the probability that both happen = probability that the first happens × probability that the second happens given the first.

**Three or more events.** If E, F and G are events of a sample space, then

**P(E ∩ F ∩ G) = P(E) P(F|E) P(G|(E ∩ F)) = P(E) P(F|E) P(G|EF).**

(Apply the two-event rule to E ∩ F and G: P((E ∩ F) ∩ G) = P(E ∩ F) P(G|(E ∩ F)), and then P(E ∩ F) = P(E) P(F|E).) In the same way the rule extends to four or more events.

**Tree diagrams.** The multiplication rule is easiest to use with a **tree**: write the probability of each stage on its branch (later branches carry **conditional** probabilities), and **multiply along a path** to get the probability of that whole path.

**Example 8.** An urn contains 10 black and 5 white balls. Two balls are drawn from the urn one after the other without replacement. What is the probability that both are black?

*Solution.* Let E = "first ball is black" and F = "second ball is black". P(E) = 10/15. If the first ball is black, the urn then has 9 black and 5 white, so P(F|E) = 9/14.

P(E ∩ F) = P(E) P(F|E) = 10/15 × 9/14 = 90/210 = **3/7**.

![Tree diagram for Example 8: first draw black 10/15 or white 5/15; second draw probabilities change because there is no replacement; the path black-black gives 10/15 × 9/14 = 3/7](diagrams/c12-maths/ch13-multiplication-tree.svg)

**Example 9.** Three cards are drawn successively, without replacement, from a pack of 52 well-shuffled cards. What is the probability that the first two cards are kings and the third card is an ace?

*Solution.* Let K = "first card is a king", L = "second card is a king", A = "third card is an ace".

- P(K) = 4/52.
- P(L|K) = 3/51 (3 kings left among 51 cards).
- P(A|KL) = 4/50 (all 4 aces are left among 50 cards).

P(KLA) = P(K) P(L|K) P(A|KL) = 4/52 × 3/51 × 4/50 = 48/132600 = **2/5525**.

## 13.4 Independent Events

**An illustration.** Draw one card from a well-shuffled pack of 52. Let E = "the card is a spade" and F = "the card is an ace". Then

P(E) = 13/52 = 1/4, P(F) = 4/52 = 1/13, and E ∩ F = {ace of spades}, so P(E ∩ F) = 1/52.

P(E|F) = (1/52)/(1/13) = 1/4 = P(E), and P(F|E) = (1/52)/(1/4) = 1/13 = P(F).

Knowing that the card is an ace does **not** change the chance that it is a spade, and knowing it is a spade does not change the chance that it is an ace. Such events are called **independent**.

Now compare: let G = "the card is a black card" and keep E = "the card is a spade". Then P(E) = 1/4 but P(E|G) = (13/52)/(26/52) = 1/2. Knowing G changes the chance of E, so E and G are **dependent**.

**Independent events.** If P(E|F) = P(E) (with P(F) ≠ 0) and P(F|E) = P(F) (with P(E) ≠ 0), then E and F are independent. Putting P(F|E) = P(F) in the multiplication rule P(E ∩ F) = P(E) P(F|E) gives P(E ∩ F) = P(E) P(F). This product form also works when a probability is zero, so it is taken as the definition:

**Definition.** Two events E and F are **independent** if

**P(E ∩ F) = P(E) × P(F).**

If this fails, E and F are **dependent**.

**Remarks.**

- (i) "Independent" and "mutually exclusive" are **different** ideas. **Mutually exclusive** is about the **events themselves**: E ∩ F = ∅, they can never happen together. **Independent** is about **probabilities**: P(E ∩ F) = P(E) P(F). Independent events may well happen together.
- (ii) Two independent events with **non-zero** probabilities **cannot** be mutually exclusive: if P(E), P(F) > 0 then P(E ∩ F) = P(E) P(F) > 0, so E ∩ F ≠ ∅. Conversely, two mutually exclusive events with non-zero probabilities **cannot** be independent, since P(E ∩ F) = 0 ≠ P(E) P(F).
- (iii) **Independent experiments.** Two experiments are independent if, for every event E of the first and every event F of the second, the probability that E and F both occur (when both experiments are performed) is P(E) × P(F). Tossing a coin and throwing a die, or throwing a die twice, are independent experiments.
- (iv) **Three events.** Events A, B, C are **mutually independent** if **all four** conditions hold:

P(A ∩ B) = P(A) P(B), P(A ∩ C) = P(A) P(C), P(B ∩ C) = P(B) P(C), and P(A ∩ B ∩ C) = P(A) P(B) P(C).

If at least one of these fails, the three events are **not** independent. (Pairwise independence alone is not enough.)

**Example 10.** A die is thrown. If E = "the number appearing is a multiple of 3" and F = "the number appearing is even", are E and F independent?

*Solution.* S = {1, 2, 3, 4, 5, 6}. E = {3, 6}, F = {2, 4, 6}, E ∩ F = {6}.

P(E) = 2/6 = 1/3, P(F) = 3/6 = 1/2, P(E ∩ F) = 1/6, and P(E) P(F) = 1/3 × 1/2 = 1/6.

Since P(E ∩ F) = P(E) P(F), **E and F are independent**.

**Example 11.** An unbiased die is thrown twice. Let A = "an odd number on the first throw" and B = "an odd number on the second throw". Check the independence of A and B.

*Solution.* There are 36 equally likely outcomes. A has 3 × 6 = 18 outcomes, so P(A) = 1/2; similarly P(B) = 1/2. A ∩ B = "odd on both throws" has 3 × 3 = 9 outcomes, so P(A ∩ B) = 9/36 = 1/4.

P(A) P(B) = 1/2 × 1/2 = 1/4 = P(A ∩ B), so **A and B are independent**.

**Example 12.** Three coins are tossed simultaneously. Consider E = "three heads or three tails", F = "at least two heads" and G = "at most two heads". Of the pairs (E, F), (E, G) and (F, G), which are independent and which are dependent?

*Solution.* There are 8 equally likely outcomes.

E = {HHH, TTT}, F = {HHH, HHT, HTH, THH}, G = {HHT, HTH, THH, HTT, THT, TTH, TTT}.

P(E) = 2/8 = 1/4, P(F) = 4/8 = 1/2, P(G) = 7/8.

- E ∩ F = {HHH}: P(E ∩ F) = 1/8, and P(E) P(F) = 1/4 × 1/2 = 1/8. Equal, so **E and F are independent**.
- E ∩ G = {TTT}: P(E ∩ G) = 1/8, but P(E) P(G) = 1/4 × 7/8 = 7/32. Not equal, so **E and G are dependent**.
- F ∩ G = {HHT, HTH, THH}: P(F ∩ G) = 3/8, but P(F) P(G) = 1/2 × 7/8 = 7/16. Not equal, so **F and G are dependent**.

**Theorem.** If E and F are independent events, then so are **E and F′**.

*Proof.* The events E ∩ F and E ∩ F′ are mutually exclusive and their union is E. So

P(E) = P(E ∩ F) + P(E ∩ F′), that is P(E ∩ F′) = P(E) − P(E ∩ F).

Since E and F are independent, P(E ∩ F) = P(E) P(F). Hence

P(E ∩ F′) = P(E) − P(E) P(F) = P(E)[1 − P(F)] = P(E) P(F′).

So E and F′ are independent. ∎ (In the same way, E′ and F are independent.)

**Example 13.** If E and F are independent events, prove that E′ and F′ are also independent.

*Solution.* P(E′ ∩ F′) = P((E ∪ F)′) (De Morgan's law) = 1 − P(E ∪ F)

= 1 − [P(E) + P(F) − P(E ∩ F)]

= 1 − P(E) − P(F) + P(E) P(F) (E, F independent)

= [1 − P(E)][1 − P(F)] = P(E′) P(F′).

Hence **E′ and F′ are independent**. ∎

**Example 14.** If A and B are two independent events, show that the probability that at least one of A and B occurs is 1 − P(A′) P(B′).

*Solution.* P(at least one of A, B) = P(A ∪ B) = P(A) + P(B) − P(A ∩ B)

= P(A) + P(B) − P(A) P(B)

= P(A) + P(B)[1 − P(A)] = P(A) + P(B) P(A′)

= 1 − P(A′) + P(B) P(A′) = 1 − P(A′)[1 − P(B)] = **1 − P(A′) P(B′)**. ∎

(Another way: "at least one occurs" is the complement of "neither occurs", and P(A′ ∩ B′) = P(A′) P(B′) by Example 13.)

> **Exercise 13.2** comes here in the book. All its questions are solved in the "NCERT exercise solutions" section below.

## 13.5 Bayes' Theorem

**A "reverse" question.** Bag I contains 2 white and 3 red balls, and Bag II contains 4 white and 5 red balls. One bag is chosen at random and a ball is drawn from it. We can easily find:

- the probability of choosing either bag: 1/2 each;
- the probability of a ball of a given colour **from a given bag**, for example P(white | Bag I) = 2/5 and P(red | Bag II) = 5/9.

But suppose the ball drawn turns out to be **red**. What is the probability that it came from **Bag II**? Now we know the **result** and ask about the **cause**: this is the reverse of a conditional probability we can read off directly. Such questions are answered by **Bayes' theorem**, named after the English mathematician **Thomas Bayes (1702–1761)**; his result was published in 1763, after his death. We first need two ideas: a partition of the sample space and the theorem of total probability.

### 13.5.1 Partition of a sample space

**Definition.** A set of events E₁, E₂, …, Eₙ is a **partition of the sample space S** if

- (a) Eᵢ ∩ Eⱼ = ∅ for i ≠ j (the events are **pairwise disjoint**),
- (b) E₁ ∪ E₂ ∪ … ∪ Eₙ = S (they are **exhaustive**: together they cover S), and
- (c) P(Eᵢ) > 0 for every i.

So the events of a partition are mutually exclusive, exhaustive and each has non-zero probability; exactly one of them happens in each trial.

- For any event E with 0 < P(E) < 1, the pair **E and E′** is a partition of S, since E ∩ E′ = ∅ and E ∪ E′ = S.
- In the two-bag problem, E₁ = "Bag I is chosen" and E₂ = "Bag II is chosen" form a partition.

### 13.5.2 Theorem of total probability

> **Theorem of total probability.** Let {E₁, E₂, …, Eₙ} be a partition of the sample space S, with P(Eᵢ) ≠ 0 for each i. Let A be any event of S. Then
>
> **P(A) = P(E₁) P(A|E₁) + P(E₂) P(A|E₂) + … + P(Eₙ) P(A|Eₙ) = Σⱼ P(Eⱼ) P(A|Eⱼ).**

![A sample space S divided into four strips E₁, E₂, E₃, E₄; an event A cuts across all four, so A is the union of the disjoint pieces A ∩ E₁, …, A ∩ E₄ and P(A) is the sum of their probabilities](diagrams/c12-maths/ch13-partition-total-probability.svg)

*Proof.* Since E₁, …, Eₙ fill S,

A = A ∩ S = A ∩ (E₁ ∪ E₂ ∪ … ∪ Eₙ) = (A ∩ E₁) ∪ (A ∩ E₂) ∪ … ∪ (A ∩ Eₙ).

The pieces A ∩ Eᵢ and A ∩ Eⱼ are disjoint for i ≠ j, because (A ∩ Eᵢ) ∩ (A ∩ Eⱼ) = A ∩ (Eᵢ ∩ Eⱼ) = A ∩ ∅ = ∅. So, by the addition rule for disjoint events,

P(A) = P(A ∩ E₁) + P(A ∩ E₂) + … + P(A ∩ Eₙ).

By the multiplication rule, P(A ∩ Eᵢ) = P(Eᵢ) P(A|Eᵢ) (this is allowed because P(Eᵢ) ≠ 0). Hence

P(A) = P(E₁) P(A|E₁) + P(E₂) P(A|E₂) + … + P(Eₙ) P(A|Eₙ). ∎

**In words:** to find the probability of A, split according to which "case" Eᵢ happens, find the chance of A in each case, weight it by the chance of that case, and add. On a tree diagram: multiply along each path that ends in A and add the paths.

**Example 15.** A person has undertaken a construction job. The probability that there will be a strike is 0.65. The probability that the job will be completed on time is 0.80 if there is no strike and 0.32 if there is a strike. Find the probability that the construction job will be completed on time.

*Solution.* Let A = "the job is completed on time" and B = "there is a strike". Then B and B′ form a partition, with

P(B) = 0.65, P(B′) = 1 − 0.65 = 0.35, P(A|B) = 0.32, P(A|B′) = 0.80.

By the theorem of total probability,

P(A) = P(B) P(A|B) + P(B′) P(A|B′) = 0.65 × 0.32 + 0.35 × 0.80 = 0.208 + 0.28 = **0.488**.

**Bayes' theorem.**

> **Bayes' Theorem.** If E₁, E₂, …, Eₙ are n non-empty events that form a partition of the sample space S (pairwise disjoint, with E₁ ∪ E₂ ∪ … ∪ Eₙ = S), and A is any event with non-zero probability, then for each i = 1, 2, …, n,
>
> **P(Eᵢ|A) = P(Eᵢ) P(A|Eᵢ) / Σⱼ₌₁ⁿ P(Eⱼ) P(A|Eⱼ).**

*Proof.* By the definition of conditional probability, P(Eᵢ|A) = P(A ∩ Eᵢ)/P(A).

By the multiplication rule, the numerator is P(A ∩ Eᵢ) = P(Eᵢ) P(A|Eᵢ).

By the theorem of total probability, the denominator is P(A) = Σⱼ P(Eⱼ) P(A|Eⱼ).

Putting these together, P(Eᵢ|A) = P(Eᵢ) P(A|Eᵢ) / Σⱼ P(Eⱼ) P(A|Eⱼ). ∎

**How to read the formula:** the denominator is the **total** probability of A (the sum over all paths that end in A), and the numerator is the probability of the **one path** that goes through Eᵢ. So

P(Eᵢ|A) = (probability of the path through Eᵢ ending in A) ÷ (total probability of A).

> **Remark (terminology).**
> - The events E₁, E₂, …, Eₙ are called **hypotheses** (the possible "causes").
> - P(Eᵢ) is the **a priori** (prior) probability of the hypothesis Eᵢ: its probability **before** we know the result.
> - P(Eᵢ|A) is the **a posteriori** (posterior) probability of Eᵢ: its probability **after** we know that A has happened.
> - Bayes' theorem is also called the formula for the **probability of "causes"**. Since the Eᵢ form a partition, exactly one of them occurs, and Bayes' theorem tells us how likely each one is to be the cause, once A is observed.
> - The posterior probabilities always add up to 1: Σᵢ P(Eᵢ|A) = 1.

**Steps for a Bayes' theorem problem:**

1. Identify the partition (the possible causes) E₁, …, Eₙ and the observed event A.
2. Write the priors P(Eᵢ) and the likelihoods P(A|Eᵢ).
3. Find the total probability P(A) = Σ P(Eⱼ) P(A|Eⱼ).
4. Divide the required path P(Eᵢ) P(A|Eᵢ) by P(A).

**Example 16.** Bag I contains 3 red and 4 black balls, and Bag II contains 5 red and 6 black balls. One ball is drawn at random from one of the bags and is found to be red. Find the probability that it was drawn from Bag II.

*Solution.* Let E₁ = "Bag I is chosen", E₂ = "Bag II is chosen" and A = "a red ball is drawn". Then

P(E₁) = P(E₂) = 1/2, P(A|E₁) = 3/7, P(A|E₂) = 5/11.

P(E₂|A) = P(E₂) P(A|E₂) / [P(E₁) P(A|E₁) + P(E₂) P(A|E₂)] = (1/2 × 5/11) / (1/2 × 3/7 + 1/2 × 5/11)

= (5/11) / (3/7 + 5/11) = (5/11) / (68/77) = (5/11) × (77/68) = **35/68**.

**Example 17.** There are three identical boxes I, II and III, each containing two coins. Box I has two gold coins, Box II has two silver coins, and Box III has one gold and one silver coin. A person chooses a box at random and takes out a coin. If the coin is gold, what is the probability that the other coin in the box is also gold?

*Solution.* The other coin is gold exactly when the chosen box is Box I. Let E₁, E₂, E₃ be the events that boxes I, II, III are chosen, and A = "the coin drawn is gold".

P(E₁) = P(E₂) = P(E₃) = 1/3; P(A|E₁) = 2/2 = 1, P(A|E₂) = 0, P(A|E₃) = 1/2.

P(E₁|A) = (1/3 × 1) / (1/3 × 1 + 1/3 × 0 + 1/3 × 1/2) = 1 / (3/2) = **2/3**.

**Example 18.** Suppose the reliability of an HIV test is as follows: of people who have HIV, 90% of the tests detect the disease (10% go undetected); of people who are free of HIV, 99% of the tests are judged HIV-negative but 1% are wrongly diagnosed as HIV-positive. In a large population, only 0.1% of people have HIV. A person selected at random takes the test and the result is HIV-positive. What is the probability that the person actually has HIV?

*Solution.* Let E = "the person has HIV", E′ = "the person does not have HIV" and A = "the test is positive".

P(E) = 0.1% = 0.001, P(E′) = 0.999, P(A|E) = 0.90, P(A|E′) = 0.01.

P(E|A) = (0.001 × 0.90) / (0.001 × 0.90 + 0.999 × 0.01) = 0.0009 / (0.0009 + 0.00999) = 0.0009/0.01089 = 90/1089 = 10/121 ≈ **0.083**.

So even after a positive result, the chance of actually having HIV is only about **8.3%**. The disease is so rare that most positive results come from the 1% false positives among the very large healthy group. This is why a positive screening test is always confirmed by further tests.

**Example 19.** A factory has three machines A, B and C, which make 25%, 35% and 40% of the bolts respectively. Of their outputs, 5%, 4% and 2% respectively are defective. A bolt is drawn at random from the product and is found to be defective. What is the probability that it was made by machine B?

*Solution.* Let B₁, B₂, B₃ be the events that the bolt was made by machine A, B, C, and let E = "the bolt is defective".

P(B₁) = 0.25, P(B₂) = 0.35, P(B₃) = 0.40; P(E|B₁) = 0.05, P(E|B₂) = 0.04, P(E|B₃) = 0.02.

![Tree diagram for Example 19: machines A, B, C with probabilities 0.25, 0.35, 0.40 and defect rates 0.05, 0.04, 0.02; the defective paths give 0.0125, 0.0140, 0.0080, total 0.0345, so P(B | defective) = 28/69](diagrams/c12-maths/ch13-bayes-tree-bolts.svg)

Total probability of a defective bolt: P(E) = 0.25 × 0.05 + 0.35 × 0.04 + 0.40 × 0.02 = 0.0125 + 0.0140 + 0.0080 = 0.0345.

P(B₂|E) = 0.0140/0.0345 = 140/345 = **28/69** (≈ 0.406).

**Example 20.** A doctor is to visit a patient. From past experience, the probabilities that he will come by train, bus, scooter or by other means of transport are 3/10, 1/5, 1/10 and 2/5 respectively. The probabilities that he will be late are 1/4, 1/3 and 1/12 if he comes by train, bus and scooter respectively, and if he comes by other means he will not be late. When he arrives, he is late. What is the probability that he came by train?

*Solution.* Let E₁, E₂, E₃, E₄ be "comes by train, bus, scooter, other means" and A = "the doctor is late".

P(E₁) = 3/10, P(E₂) = 1/5, P(E₃) = 1/10, P(E₄) = 2/5; P(A|E₁) = 1/4, P(A|E₂) = 1/3, P(A|E₃) = 1/12, P(A|E₄) = 0.

Paths ending in "late": 3/10 × 1/4 = 3/40 = 9/120; 1/5 × 1/3 = 1/15 = 8/120; 1/10 × 1/12 = 1/120; 2/5 × 0 = 0. Total P(A) = 18/120 = 3/20.

P(E₁|A) = (9/120)/(18/120) = **1/2**.

**Example 21.** A man is known to speak the truth 3 out of 4 times. He throws a die and reports that it is a six. Find the probability that it is actually a six.

*Solution.* Let S₁ = "a six occurs", S₂ = "a six does not occur" and E = "the man reports that it is a six".

P(S₁) = 1/6, P(S₂) = 5/6. If a six occurs, he reports a six when he tells the truth: P(E|S₁) = 3/4. If a six does not occur, he reports a six only when he lies: P(E|S₂) = 1/4.

P(S₁|E) = (1/6 × 3/4) / (1/6 × 3/4 + 5/6 × 1/4) = (3/24) / (3/24 + 5/24) = **3/8**.

> **Exercise 13.3** comes here in the book. All its questions are solved in the "NCERT exercise solutions" section below.

## Miscellaneous Examples

**Example 22.** Coloured balls are distributed in four boxes as shown below.

| Box | Black | White | Red | Blue | Total |
|---|---|---|---|---|---|
| I | 3 | 4 | 5 | 6 | 18 |
| II | 2 | 2 | 2 | 2 | 8 |
| III | 1 | 2 | 3 | 1 | 7 |
| IV | 4 | 3 | 1 | 5 | 13 |

A box is selected at random and then a ball is drawn at random from it. The ball is black. What is the probability that it was drawn from Box III?

*Solution.* Let A, E₁, E₂, E₃, E₄ be the events "the ball is black", "Box I is chosen", "Box II", "Box III", "Box IV". The boxes are equally likely: P(Eᵢ) = 1/4 each.

P(A|E₁) = 3/18 = 1/6, P(A|E₂) = 2/8 = 1/4, P(A|E₃) = 1/7, P(A|E₄) = 4/13.

P(E₃|A) = (1/4 × 1/7) / [1/4 × (1/6 + 1/4 + 1/7 + 4/13)] = (1/7) / (1/6 + 1/4 + 1/7 + 4/13).

With the common denominator 1092 = 4 × 3 × 7 × 13: 1/6 = 182/1092, 1/4 = 273/1092, 1/7 = 156/1092, 4/13 = 336/1092; their sum is 947/1092.

P(E₃|A) = (156/1092)/(947/1092) = **156/947 ≈ 0.165**.

**Example 23.** A and B throw a die alternately until one of them gets a '6' and wins the game. If A starts first, find their respective probabilities of winning.

*Solution.* Let S = "a six on a throw" and F = "no six on a throw": P(S) = 1/6, P(F) = 5/6. Successive throws are independent.

A wins on his 1st, 2nd, 3rd, … throw, that is on throw number 1, 3, 5, … of the game:

P(A wins) = P(S) + P(FFS) + P(FFFFS) + … = 1/6 + (5/6)²(1/6) + (5/6)⁴(1/6) + …

This is an infinite geometric series with first term 1/6 and common ratio (5/6)² = 25/36 (which is less than 1), so its sum is

P(A wins) = (1/6)/(1 − 25/36) = (1/6)/(11/36) = 36/66 = **6/11**.

The game ends with probability 1 (the chance of no six ever is 0), so P(B wins) = 1 − 6/11 = **5/11**. (Directly: P(B wins) = (5/6)(1/6) + (5/6)³(1/6) + … = (5/36)/(11/36) = 5/11.) Starting first is an advantage.

**Example 24.** If a machine is correctly set up, it produces 90% acceptable items; if it is incorrectly set up, it produces 40% acceptable items. Past experience shows that 80% of the set-ups are done correctly. If after a certain set-up the machine produces 2 acceptable items, find the probability that the machine is correctly set up.

*Solution.* Let A = "the machine produces 2 acceptable items", B₁ = "the set-up is correct" and B₂ = "the set-up is incorrect". Items are produced independently, so

P(B₁) = 0.8, P(B₂) = 0.2, P(A|B₁) = 0.9 × 0.9 = 0.81, P(A|B₂) = 0.4 × 0.4 = 0.16.

P(B₁|A) = (0.8 × 0.81)/(0.8 × 0.81 + 0.2 × 0.16) = 0.648/(0.648 + 0.032) = 0.648/0.68 = 81/85 ≈ **0.95**.

## Summary

- **Conditional probability** of E given F: P(E|F) = P(E ∩ F)/P(F), P(F) ≠ 0. For equally likely outcomes, P(E|F) = n(E ∩ F)/n(F). Always 0 ≤ P(E|F) ≤ 1.
- P(S|F) = P(F|F) = 1; P(E′|F) = 1 − P(E|F); P((A ∪ B)|F) = P(A|F) + P(B|F) − P((A ∩ B)|F).
- **Multiplication theorem:** P(E ∩ F) = P(E) P(F|E), P(E) ≠ 0; = P(F) P(E|F), P(F) ≠ 0. For three events, P(E ∩ F ∩ G) = P(E) P(F|E) P(G|EF).
- E and F are **independent** if P(E ∩ F) = P(E) P(F); then P(E|F) = P(E) (P(F) ≠ 0) and P(F|E) = P(F) (P(E) ≠ 0). If E and F are independent, so are E and F′, E′ and F, and E′ and F′.
- Three events A, B, C are independent if P(A ∩ B) = P(A)P(B), P(A ∩ C) = P(A)P(C), P(B ∩ C) = P(B)P(C) and P(A ∩ B ∩ C) = P(A)P(B)P(C).
- E₁, …, Eₙ form a **partition** of S if they are pairwise disjoint, their union is S and each P(Eᵢ) > 0.
- **Theorem of total probability:** P(A) = Σⱼ P(Eⱼ) P(A|Eⱼ).
- **Bayes' theorem:** P(Eᵢ|A) = P(Eᵢ) P(A|Eᵢ) / Σⱼ P(Eⱼ) P(A|Eⱼ), for a partition E₁, …, Eₙ and P(A) ≠ 0.

## Key formulas

- **Conditional probability:** P(E|F) = P(E ∩ F)/P(F), P(F) ≠ 0
- **Equally likely outcomes:** P(E|F) = n(E ∩ F)/n(F)
- **Complement under a condition:** P(E′|F) = 1 − P(E|F)
- **Union under a condition:** P((A ∪ B)|F) = P(A|F) + P(B|F) − P((A ∩ B)|F)
- **Multiplication rule:** P(E ∩ F) = P(E) P(F|E) = P(F) P(E|F)
- **Three events:** P(E ∩ F ∩ G) = P(E) P(F|E) P(G|EF)
- **Independence:** P(E ∩ F) = P(E) P(F)
- **At least one of independent A, B:** 1 − P(A′) P(B′)
- **Neither of independent A, B:** P(A′ ∩ B′) = [1 − P(A)][1 − P(B)]
- **Total probability:** P(A) = Σ P(Eⱼ) P(A|Eⱼ)
- **Bayes' theorem:** P(Eᵢ|A) = P(Eᵢ) P(A|Eᵢ) / Σ P(Eⱼ) P(A|Eⱼ)

## Common mistakes

- Mixing up P(E|F) and P(F|E). In P(E|F) the event **after** the bar is the one known to have happened, and its probability goes in the **denominator**.
- Using n(E ∩ F)/n(F) when the outcomes are **not** equally likely (Example 7). Use P(E ∩ F)/P(F).
- Thinking "independent" means "mutually exclusive". Mutually exclusive events with non-zero probabilities are always **dependent**.
- Multiplying probabilities without checking independence. For draws **without replacement**, the second probability is conditional (Example 8).
- Checking only pairwise products for three events; mutual independence also needs P(A ∩ B ∩ C) = P(A) P(B) P(C).
- In Bayes' problems, forgetting that the priors must form a **partition** (add up to 1), or putting only one path in the denominator instead of the **total** probability.
- Writing a percentage as a probability without converting (5% = 0.05, 0.1% = 0.001).
- Leaving a Bayes' answer as a long decimal when an exact fraction (such as 28/69) is easy to give.

## NCERT exercise solutions

### Exercise 13.1

**1.** Given that E and F are events such that P(E) = 0.6, P(F) = 0.3 and P(E ∩ F) = 0.2, find P(E|F) and P(F|E).

*Solution.* P(E|F) = P(E ∩ F)/P(F) = 0.2/0.3 = **2/3**. P(F|E) = P(E ∩ F)/P(E) = 0.2/0.6 = **1/3**.

**2.** Compute P(A|B) if P(B) = 0.5 and P(A ∩ B) = 0.32.

*Solution.* P(A|B) = P(A ∩ B)/P(B) = 0.32/0.5 = **0.64**.

**3.** If P(A) = 0.8, P(B) = 0.5 and P(B|A) = 0.4, find (i) P(A ∩ B) (ii) P(A|B) (iii) P(A ∪ B).

*Solution.*

(i) P(A ∩ B) = P(A) P(B|A) = 0.8 × 0.4 = **0.32**.

(ii) P(A|B) = P(A ∩ B)/P(B) = 0.32/0.5 = **0.64**.

(iii) P(A ∪ B) = P(A) + P(B) − P(A ∩ B) = 0.8 + 0.5 − 0.32 = **0.98**.

**4.** Evaluate P(A ∪ B) if 2P(A) = P(B) = 5/13 and P(A|B) = 2/5.

*Solution.* P(B) = 5/13 and P(A) = 5/26. P(A ∩ B) = P(B) P(A|B) = 5/13 × 2/5 = 2/13.

P(A ∪ B) = 5/26 + 5/13 − 2/13 = 5/26 + 10/26 − 4/26 = **11/26**.

**5.** If P(A) = 6/11, P(B) = 5/11 and P(A ∪ B) = 7/11, find (i) P(A ∩ B) (ii) P(A|B) (iii) P(B|A).

*Solution.*

(i) P(A ∩ B) = P(A) + P(B) − P(A ∪ B) = 6/11 + 5/11 − 7/11 = **4/11**.

(ii) P(A|B) = (4/11)/(5/11) = **4/5**.

(iii) P(B|A) = (4/11)/(6/11) = **2/3**.

**6.** A coin is tossed three times. Find P(E|F) in each case:
(i) E: head on the third toss, F: heads on the first two tosses
(ii) E: at least two heads, F: at most two heads
(iii) E: at most two tails, F: at least one tail

*Solution.* S = {HHH, HHT, HTH, THH, HTT, THT, TTH, TTT}, 8 equally likely outcomes, so P(E|F) = n(E ∩ F)/n(F).

(i) F = {HHH, HHT}; E ∩ F = {HHH}. P(E|F) = **1/2**.

(ii) E = {HHH, HHT, HTH, THH}; F = all outcomes except HHH (7 outcomes); E ∩ F = {HHT, HTH, THH}. P(E|F) = **3/7**.

(iii) E = all outcomes except TTT (7 outcomes); F = all outcomes except HHH (7 outcomes); E ∩ F = S minus {HHH, TTT}, 6 outcomes. P(E|F) = **6/7**.

**7.** Two coins are tossed once. Find P(E|F) in each case:
(i) E: a tail appears on one coin, F: one coin shows a head
(ii) E: no tail appears, F: no head appears

*Solution.* S = {HH, HT, TH, TT}.

(i) E = {HT, TH} (exactly one tail) and F = {HT, TH} (exactly one head). E ∩ F = {HT, TH}, so P(E|F) = 2/2 = **1**.

(ii) E = {HH} and F = {TT}. E ∩ F = ∅, so P(E|F) = 0/(1/4) = **0**.

**8.** A die is thrown three times. E: 4 appears on the third toss; F: 6 and 5 appear respectively on the first two tosses. Find P(E|F).

*Solution.* There are 216 equally likely outcomes. F = {(6, 5, k): k = 1, …, 6} has 6 outcomes and E ∩ F = {(6, 5, 4)} has 1. P(E|F) = **1/6**.

**9.** Mother, father and son line up at random for a family picture. E: son on one end; F: father in the middle. Find P(E|F).

*Solution.* Write M, F, S for mother, father, son. There are 3! = 6 equally likely line-ups: MFS, MSF, FMS, FSM, SMF, SFM. Event F (father in the middle) = {MFS, SFM}. In both, the son is at an end, so E ∩ F = {MFS, SFM}. P(E|F) = 2/2 = **1**.

**10.** A black and a red die are rolled.
(a) Find the conditional probability of obtaining a sum greater than 9, given that the black die resulted in a 5.
(b) Find the conditional probability of obtaining the sum 8, given that the red die resulted in a number less than 4.

*Solution.* Write outcomes as (black, red); 36 equally likely outcomes.

(a) B = "black die shows 5" = {(5, 1), …, (5, 6)}, 6 outcomes. A = "sum > 9"; A ∩ B = {(5, 5), (5, 6)}. P(A|B) = 2/6 = **1/3**.

(b) B = "red die shows 1, 2 or 3": 6 × 3 = 18 outcomes. A = "sum is 8" = {(2, 6), (3, 5), (4, 4), (5, 3), (6, 2)}. A ∩ B = {(5, 3), (6, 2)} (red die 3 or 2). P(A|B) = 2/18 = **1/9**.

**11.** A fair die is rolled. E = {1, 3, 5}, F = {2, 3} and G = {2, 3, 4, 5}. Find:
(i) P(E|F) and P(F|E) (ii) P(E|G) and P(G|E) (iii) P((E ∪ F)|G) and P((E ∩ F)|G)

*Solution.* All six outcomes are equally likely.

(i) E ∩ F = {3}. P(E|F) = n(E ∩ F)/n(F) = **1/2** and P(F|E) = n(E ∩ F)/n(E) = **1/3**.

(ii) E ∩ G = {3, 5}. P(E|G) = 2/4 = **1/2** and P(G|E) = n(E ∩ G)/n(E) = **2/3**.

(iii) E ∪ F = {1, 2, 3, 5}, so (E ∪ F) ∩ G = {2, 3, 5} and P((E ∪ F)|G) = **3/4**. E ∩ F = {3}, so (E ∩ F) ∩ G = {3} and P((E ∩ F)|G) = **1/4**.

**12.** Assume that each child born is equally likely to be a boy or a girl. If a family has two children, what is the conditional probability that both are girls given that (i) the youngest is a girl (ii) at least one is a girl?

*Solution.* With the elder child first, S = {(b, b), (b, g), (g, b), (g, g)}, equally likely. Let E = "both girls" = {(g, g)}.

(i) F = "youngest (second) is a girl" = {(b, g), (g, g)}. E ∩ F = {(g, g)}. P(E|F) = **1/2**.

(ii) F = "at least one girl" = {(b, g), (g, b), (g, g)}. P(E|F) = **1/3**.

**13.** An instructor has a question bank of 300 easy True/False questions, 200 difficult True/False questions, 500 easy multiple choice questions and 400 difficult multiple choice questions. If a question is selected at random, what is the probability that it is an easy question, given that it is a multiple choice question?

*Solution.* Total = 300 + 200 + 500 + 400 = 1400. Let E = "easy" and F = "multiple choice". n(F) = 500 + 400 = 900 and n(E ∩ F) = 500.

P(E|F) = 500/900 = **5/9**.

**14.** Given that the two numbers appearing on throwing two dice are different, find the probability of the event "the sum of the numbers on the dice is 4".

*Solution.* F = "numbers are different": 36 − 6 = 30 outcomes. E = "sum is 4" = {(1, 3), (2, 2), (3, 1)}. E ∩ F = {(1, 3), (3, 1)}. P(E|F) = 2/30 = **1/15**.

**15.** Consider the experiment of throwing a die: if a multiple of 3 comes up, throw the die again; if any other number comes, toss a coin. Find the conditional probability of "the coin shows a tail", given that "at least one die shows a 3".

*Solution.* If the first die shows 3 or 6 the die is thrown again, giving outcomes (3, 1), …, (3, 6), (6, 1), …, (6, 6). If it shows 1, 2, 4 or 5 a coin is tossed, giving (1, H), (1, T), (2, H), (2, T), (4, H), (4, T), (5, H), (5, T).

F = "at least one die shows 3" = {(3, 1), (3, 2), …, (3, 6), (6, 3)}. In every one of these outcomes the die was thrown twice and **no coin was tossed**. So E = "the coin shows a tail" has nothing in common with F: E ∩ F = ∅, while P(F) = 7/36 ≠ 0.

P(E|F) = 0/P(F) = **0**.

**16.** If P(A) = 1/2 and P(B) = 0, then P(A|B) is (A) 0 (B) 1/2 (C) not defined (D) 1.

*Solution.* P(A|B) = P(A ∩ B)/P(B) needs P(B) ≠ 0. Here P(B) = 0, so P(A|B) is **not defined**. **Answer: (C)**.

**17.** If A and B are events such that P(A|B) = P(B|A), then (A) A ⊂ B but A ≠ B (B) A = B (C) A ∩ B = ∅ (D) P(A) = P(B).

*Solution.* P(A ∩ B)/P(B) = P(A ∩ B)/P(A). When P(A ∩ B) ≠ 0 we can cancel it to get P(A) = P(B). (A = B is one way this can happen, but it is not forced. For one throw of a die, take A = {1, 2} and B = {2, 3}: P(A|B) = 1/2 = P(B|A) and P(A) = P(B) = 1/3, yet A ≠ B and A ⊄ B. So (A), (B), (C) need not hold.) **Answer: (D) P(A) = P(B)**.

### Exercise 13.2

**1.** If P(A) = 3/5 and P(B) = 1/5, find P(A ∩ B) if A and B are independent events.

*Solution.* P(A ∩ B) = P(A) P(B) = 3/5 × 1/5 = **3/25**.

**2.** Two cards are drawn at random and without replacement from a pack of 52 playing cards. Find the probability that both are black.

*Solution.* There are 26 black cards. P(first black) = 26/52 and P(second black | first black) = 25/51.

P(both black) = 26/52 × 25/51 = 1/2 × 25/51 = **25/102**.

**3.** A box of oranges is inspected by examining three randomly selected oranges drawn without replacement. If all three are good, the box is approved for sale; otherwise it is rejected. Find the probability that a box containing 15 oranges, of which 12 are good and 3 are bad, will be approved for sale.

*Solution.* By the multiplication rule for three events:

P(all three good) = 12/15 × 11/14 × 10/13 = 1320/2730 = **44/91**.

**4.** A fair coin and an unbiased die are tossed. Let A = "head appears on the coin" and B = "3 on the die". Check whether A and B are independent.

*Solution.* S has 2 × 6 = 12 equally likely outcomes. P(A) = 6/12 = 1/2, P(B) = 2/12 = 1/6, and A ∩ B = {(H, 3)}, so P(A ∩ B) = 1/12.

P(A) P(B) = 1/2 × 1/6 = 1/12 = P(A ∩ B). **Yes, A and B are independent.**

**5.** A die marked 1, 2, 3 in red and 4, 5, 6 in green is tossed. Let A = "the number is even" and B = "the number is red". Are A and B independent?

*Solution.* A = {2, 4, 6}, B = {1, 2, 3}, A ∩ B = {2}. P(A) = 1/2, P(B) = 1/2, P(A ∩ B) = 1/6.

P(A) P(B) = 1/4 ≠ 1/6. **A and B are not independent.**

**6.** Let E and F be events with P(E) = 3/5, P(F) = 3/10 and P(E ∩ F) = 1/5. Are E and F independent?

*Solution.* P(E) P(F) = 3/5 × 3/10 = 9/50, but P(E ∩ F) = 1/5 = 10/50. Not equal, so **E and F are not independent**.

**7.** Given that A and B are events with P(A) = 1/2, P(A ∪ B) = 3/5 and P(B) = p, find p if they are (i) mutually exclusive (ii) independent.

*Solution.*

(i) Mutually exclusive: P(A ∪ B) = P(A) + P(B), so 3/5 = 1/2 + p and **p = 1/10**.

(ii) Independent: P(A ∪ B) = P(A) + P(B) − P(A) P(B), so 3/5 = 1/2 + p − p/2 = 1/2 + p/2. Then p/2 = 1/10 and **p = 1/5**.

**8.** Let A and B be independent events with P(A) = 0.3 and P(B) = 0.4. Find (i) P(A ∩ B) (ii) P(A ∪ B) (iii) P(A|B) (iv) P(B|A).

*Solution.*

(i) P(A ∩ B) = 0.3 × 0.4 = **0.12**.

(ii) P(A ∪ B) = 0.3 + 0.4 − 0.12 = **0.58**.

(iii) P(A|B) = 0.12/0.4 = **0.3** (= P(A), as expected for independent events).

(iv) P(B|A) = 0.12/0.3 = **0.4** (= P(B)).

**9.** If A and B are two events such that P(A) = 1/4, P(B) = 1/2 and P(A ∩ B) = 1/8, find P(not A and not B).

*Solution.* P(A′ ∩ B′) = P((A ∪ B)′) = 1 − P(A ∪ B) = 1 − (1/4 + 1/2 − 1/8) = 1 − 5/8 = **3/8**.

(Here P(A) P(B) = 1/8 = P(A ∩ B), so A and B happen to be independent, and indeed P(A′) P(B′) = 3/4 × 1/2 = 3/8 as well.)

**10.** Events A and B are such that P(A) = 1/2, P(B) = 7/12 and P(not A or not B) = 1/4. State whether A and B are independent.

*Solution.* "Not A or not B" is A′ ∪ B′ = (A ∩ B)′. So P(A ∩ B) = 1 − 1/4 = 3/4.

P(A) P(B) = 1/2 × 7/12 = 7/24 ≠ 3/4. So **A and B are not independent**.

(Note: the data given in the book are not actually consistent, because P(A ∩ B) = 3/4 is larger than P(A) = 1/2, which is impossible. The intended check, comparing P(A ∩ B) with P(A) P(B), gives the book's answer "not independent".)

**11.** Given two independent events A and B with P(A) = 0.3 and P(B) = 0.6, find (i) P(A and B) (ii) P(A and not B) (iii) P(A or B) (iv) P(neither A nor B).

*Solution.*

(i) P(A ∩ B) = 0.3 × 0.6 = **0.18**.

(ii) P(A ∩ B′) = P(A) P(B′) = 0.3 × 0.4 = **0.12**.

(iii) P(A ∪ B) = 0.3 + 0.6 − 0.18 = **0.72**.

(iv) P(A′ ∩ B′) = P(A′) P(B′) = 0.7 × 0.4 = **0.28** (= 1 − 0.72).

**12.** A die is tossed thrice. Find the probability of getting an odd number at least once.

*Solution.* P(odd on one toss) = 1/2, and the tosses are independent. P(no odd number in three tosses) = (1/2)³ = 1/8.

P(at least one odd) = 1 − 1/8 = **7/8**.

**13.** Two balls are drawn at random with replacement from a box containing 10 black and 8 red balls. Find the probability that (i) both balls are red (ii) the first is black and the second is red (iii) one of them is black and the other is red.

*Solution.* With replacement the draws are independent; P(black) = 10/18 = 5/9 and P(red) = 8/18 = 4/9.

(i) P(both red) = 4/9 × 4/9 = **16/81**.

(ii) P(first black, second red) = 5/9 × 4/9 = **20/81**.

(iii) P(one black, one red) = P(black, red) + P(red, black) = 20/81 + 20/81 = **40/81**.

**14.** The probabilities of A and B solving a specific problem independently are 1/2 and 1/3. If both try independently, find the probability that (i) the problem is solved (ii) exactly one of them solves it.

*Solution.* P(A) = 1/2, P(A′) = 1/2, P(B) = 1/3, P(B′) = 2/3.

(i) The problem is solved if at least one solves it: 1 − P(A′) P(B′) = 1 − 1/2 × 2/3 = 1 − 1/3 = **2/3**.

(ii) P(exactly one) = P(A) P(B′) + P(A′) P(B) = 1/2 × 2/3 + 1/2 × 1/3 = 1/3 + 1/6 = **1/2**.

**15.** One card is drawn at random from a well-shuffled deck of 52 cards. In which of the following cases are E and F independent?
(i) E: the card is a spade; F: the card is an ace
(ii) E: the card is black; F: the card is a king
(iii) E: the card is a king or a queen; F: the card is a queen or a jack

*Solution.*

(i) P(E) = 13/52 = 1/4, P(F) = 4/52 = 1/13, P(E ∩ F) = 1/52 (ace of spades) = 1/4 × 1/13. **Independent.**

(ii) P(E) = 26/52 = 1/2, P(F) = 4/52 = 1/13, P(E ∩ F) = 2/52 = 1/26 (two black kings) = 1/2 × 1/13. **Independent.**

(iii) P(E) = 8/52 = 2/13, P(F) = 8/52 = 2/13, E ∩ F = the 4 queens, so P(E ∩ F) = 4/52 = 1/13. But P(E) P(F) = 4/169 ≠ 1/13. **Not independent.**

So E and F are independent in cases **(i) and (ii)** only.

**16.** In a hostel, 60% of the students read a Hindi newspaper, 40% read an English newspaper and 20% read both. A student is selected at random.
(a) Find the probability that she reads neither the Hindi nor the English newspaper.
(b) If she reads the Hindi newspaper, find the probability that she reads the English newspaper.
(c) If she reads the English newspaper, find the probability that she reads the Hindi newspaper.

*Solution.* Let H = "reads Hindi" and E = "reads English". P(H) = 0.6, P(E) = 0.4, P(H ∩ E) = 0.2.

(a) P(H′ ∩ E′) = 1 − P(H ∪ E) = 1 − (0.6 + 0.4 − 0.2) = 1 − 0.8 = 0.2 = **1/5**.

(b) P(E|H) = P(E ∩ H)/P(H) = 0.2/0.6 = **1/3**.

(c) P(H|E) = P(H ∩ E)/P(E) = 0.2/0.4 = **1/2**.

**17.** The probability of obtaining an even prime number on each die, when a pair of dice is rolled, is (A) 0 (B) 1/3 (C) 1/12 (D) 1/36.

*Solution.* The only even prime is 2. P(2 on one die) = 1/6, and the dice are independent, so P(2 on both) = 1/6 × 1/6 = 1/36. **Answer: (D)**.

**18.** Two events A and B are said to be independent if
(A) A and B are mutually exclusive
(B) P(A′B′) = [1 − P(A)][1 − P(B)]
(C) P(A) = P(B)
(D) P(A) + P(B) = 1

*Solution.* P(A′ ∩ B′) = P(A′) P(B′) holds exactly when A and B are independent (this is the same condition as P(A ∩ B) = P(A) P(B), by Example 13 and its converse). Mutually exclusive events with non-zero probabilities are dependent, and (C) and (D) say nothing about P(A ∩ B). **Answer: (B)**.

### Exercise 13.3

**1.** An urn contains 5 red and 5 black balls. A ball is drawn at random, its colour is noted and it is returned to the urn. Moreover, 2 additional balls of the colour drawn are put in the urn, and then a ball is drawn at random. What is the probability that the second ball is red?

*Solution.* Let E₁ = "first ball red" and E₂ = "first ball black": P(E₁) = P(E₂) = 5/10 = 1/2. Let A = "second ball red".

- If the first is red, the urn then has 7 red and 5 black: P(A|E₁) = 7/12.
- If the first is black, the urn then has 5 red and 7 black: P(A|E₂) = 5/12.

By total probability, P(A) = 1/2 × 7/12 + 1/2 × 5/12 = 12/24 = **1/2**.

**2.** A bag contains 4 red and 4 black balls; another bag contains 2 red and 6 black balls. One of the two bags is selected at random and a ball is drawn from it, which is found to be red. Find the probability that the ball was drawn from the first bag.

*Solution.* E₁ = "first bag", E₂ = "second bag", A = "red ball". P(E₁) = P(E₂) = 1/2, P(A|E₁) = 4/8 = 1/2, P(A|E₂) = 2/8 = 1/4.

P(E₁|A) = (1/2 × 1/2)/(1/2 × 1/2 + 1/2 × 1/4) = (1/4)/(3/8) = **2/3**.

**3.** Of the students in a college, 60% reside in the hostel and 40% are day scholars. Previous results show that 30% of hostellers and 20% of day scholars get an A grade. At the end of the year, one student is chosen at random and found to have an A grade. What is the probability that the student is a hosteller?

*Solution.* E₁ = "hosteller", E₂ = "day scholar", A = "A grade". P(E₁) = 0.6, P(E₂) = 0.4, P(A|E₁) = 0.3, P(A|E₂) = 0.2.

P(E₁|A) = (0.6 × 0.3)/(0.6 × 0.3 + 0.4 × 0.2) = 0.18/0.26 = **9/13**.

**4.** In answering a multiple choice question, a student either knows the answer or guesses. The probability that he knows the answer is 3/4 and that he guesses is 1/4. A student who guesses is correct with probability 1/4. What is the probability that the student knows the answer, given that he answered correctly?

*Solution.* E₁ = "knows", E₂ = "guesses", A = "answers correctly". P(E₁) = 3/4, P(E₂) = 1/4, P(A|E₁) = 1 (if he knows, he is correct), P(A|E₂) = 1/4.

P(E₁|A) = (3/4 × 1)/(3/4 × 1 + 1/4 × 1/4) = (3/4)/(13/16) = (3/4) × (16/13) = **12/13**.

**5.** A laboratory blood test is 99% effective in detecting a certain disease when it is present, but it also gives a "false positive" result for 0.5% of healthy people tested. If 0.1% of the population actually has the disease, what is the probability that a person has the disease, given that the test result is positive?

*Solution.* E₁ = "has the disease", E₂ = "healthy", A = "test positive". P(E₁) = 0.001, P(E₂) = 0.999, P(A|E₁) = 0.99, P(A|E₂) = 0.005.

P(E₁|A) = (0.001 × 0.99)/(0.001 × 0.99 + 0.999 × 0.005) = 0.00099/(0.00099 + 0.004995) = 0.00099/0.005985 = 990/5985 = **22/133** (≈ 0.165).

**6.** There are three coins. One is a two-headed coin, another is a biased coin that comes up heads 75% of the time, and the third is an unbiased coin. One of the three coins is chosen at random and tossed, and it shows heads. What is the probability that it was the two-headed coin?

*Solution.* E₁, E₂, E₃ = "two-headed, biased, unbiased coin chosen", each with probability 1/3. A = "heads". P(A|E₁) = 1, P(A|E₂) = 3/4, P(A|E₃) = 1/2.

P(E₁|A) = (1/3 × 1)/(1/3 × (1 + 3/4 + 1/2)) = 1/(9/4) = **4/9**.

**7.** An insurance company insured 2000 scooter drivers, 4000 car drivers and 6000 truck drivers. The probabilities of an accident are 0.01, 0.03 and 0.15 respectively. One of the insured persons meets with an accident. What is the probability that he is a scooter driver?

*Solution.* Total insured = 12000. E₁, E₂, E₃ = "scooter, car, truck driver": P(E₁) = 2000/12000 = 1/6, P(E₂) = 1/3, P(E₃) = 1/2. A = "accident": P(A|E₁) = 0.01, P(A|E₂) = 0.03, P(A|E₃) = 0.15.

P(E₁|A) = (1/6 × 0.01)/(1/6 × 0.01 + 1/3 × 0.03 + 1/2 × 0.15). Multiply top and bottom by 600: = 1/(1 + 6 + 45) = **1/52**.

(Counting gives the same: expected accidents 2000 × 0.01 = 20, 4000 × 0.03 = 120, 6000 × 0.15 = 900; 20/1040 = 1/52 ≈ 0.019.)

**8.** A factory has two machines A and B. Past records show that machine A produced 60% of the items and machine B 40%. Further, 2% of the items produced by A and 1% of those produced by B were defective. All the items are put into one stockpile and one item is chosen at random and found to be defective. What is the probability that it was produced by machine B?

*Solution.* E₁ = "made by A", E₂ = "made by B", D = "defective". P(E₁) = 0.6, P(E₂) = 0.4, P(D|E₁) = 0.02, P(D|E₂) = 0.01.

P(E₂|D) = (0.4 × 0.01)/(0.6 × 0.02 + 0.4 × 0.01) = 0.004/(0.012 + 0.004) = 0.004/0.016 = **1/4**.

**9.** Two groups are competing for the position on the Board of Directors of a corporation. The probabilities that the first and second groups will win are 0.6 and 0.4. If the first group wins, the probability of introducing a new product is 0.7, and the corresponding probability is 0.3 if the second group wins. Find the probability that the new product was introduced by the second group.

*Solution.* E₁ = "first group wins", E₂ = "second group wins", A = "new product introduced". P(E₁) = 0.6, P(E₂) = 0.4, P(A|E₁) = 0.7, P(A|E₂) = 0.3.

P(E₂|A) = (0.4 × 0.3)/(0.6 × 0.7 + 0.4 × 0.3) = 0.12/(0.42 + 0.12) = 0.12/0.54 = **2/9**.

**10.** Suppose a girl throws a die. If she gets a 5 or 6, she tosses a coin three times and notes the number of heads. If she gets 1, 2, 3 or 4, she tosses a coin once and notes whether a head or a tail is obtained. If she obtained exactly one head, what is the probability that she threw 1, 2, 3 or 4 with the die?

*Solution.* E₁ = "5 or 6": P(E₁) = 2/6 = 1/3. E₂ = "1, 2, 3 or 4": P(E₂) = 4/6 = 2/3. A = "exactly one head".

- Three tosses: exactly one head in {HTT, THT, TTH} out of 8, so P(A|E₁) = 3/8.
- One toss: P(A|E₂) = P(head) = 1/2.

P(E₂|A) = (2/3 × 1/2)/(1/3 × 3/8 + 2/3 × 1/2) = (1/3)/(1/8 + 1/3) = (8/24)/(11/24) = **8/11**.

**11.** A manufacturer has three machine operators A, B and C. The first operator A produces 1% defective items, while B and C produce 5% and 7% defective items respectively. A is on the job for 50% of the time, B for 30% and C for 20%. A defective item is produced. What is the probability that it was produced by A?

*Solution.* E₁, E₂, E₃ = "produced by A, B, C": P = 0.5, 0.3, 0.2. D = "defective": P(D|E₁) = 0.01, P(D|E₂) = 0.05, P(D|E₃) = 0.07.

P(D) = 0.005 + 0.015 + 0.014 = 0.034. P(E₁|D) = 0.005/0.034 = **5/34**.

**12.** A card from a pack of 52 cards is lost. From the remaining cards, two cards are drawn and are found to be both diamonds. Find the probability that the lost card was a diamond.

*Solution.* E₁ = "lost card is a diamond", E₂ = "lost card is not a diamond": P(E₁) = 13/52 = 1/4, P(E₂) = 3/4. A = "two cards drawn from the remaining 51 are both diamonds".

- If a diamond was lost, 12 diamonds remain: P(A|E₁) = C(12, 2)/C(51, 2) = 66/1275.
- Otherwise 13 diamonds remain: P(A|E₂) = C(13, 2)/C(51, 2) = 78/1275.

P(E₁|A) = (1/4 × 66)/(1/4 × 66 + 3/4 × 78) = 66/(66 + 234) = 66/300 = **11/50**.

**13.** The probability that A speaks the truth is 4/5. A coin is tossed and A reports that a head appears. The probability that actually there was a head is (A) 4/5 (B) 1/2 (C) 1/5 (D) 2/5.

*Solution.* E₁ = "head occurs", E₂ = "tail occurs", each 1/2. R = "A reports a head": P(R|E₁) = 4/5 (truth), P(R|E₂) = 1/5 (lie).

P(E₁|R) = (1/2 × 4/5)/(1/2 × 4/5 + 1/2 × 1/5) = (4/5)/1 = 4/5. **Answer: (A)**.

**14.** If A and B are two events such that A ⊂ B and P(B) ≠ 0, which of the following is correct?
(A) P(A|B) = P(B)/P(A) (B) P(A|B) < P(A) (C) P(A|B) ≥ P(A) (D) None of these

*Solution.* Since A ⊂ B, A ∩ B = A, so P(A|B) = P(A)/P(B). As 0 < P(B) ≤ 1, dividing by P(B) cannot make the value smaller: P(A|B) ≥ P(A) (with equality when P(B) = 1 or P(A) = 0). **Answer: (C)**.

### Miscellaneous Exercise on Chapter 13

**1.** A and B are two events such that P(A) ≠ 0. Find P(B|A) if (i) A is a subset of B (ii) A ∩ B = ∅.

*Solution.*

(i) A ⊂ B gives A ∩ B = A, so P(B|A) = P(A ∩ B)/P(A) = P(A)/P(A) = **1**.

(ii) A ∩ B = ∅ gives P(A ∩ B) = 0, so P(B|A) = **0**.

**2.** A couple has two children.
(i) Find the probability that both children are males, if it is known that at least one of the children is male.
(ii) Find the probability that both children are females, if it is known that the elder child is a female.

*Solution.* With the elder child first, S = {MM, MF, FM, FF}, equally likely.

(i) "At least one male" = {MM, MF, FM}. P(both male | at least one male) = **1/3**.

(ii) "Elder is female" = {FM, FF}. P(both female | elder female) = **1/2**.

**3.** Suppose that 5% of men and 0.25% of women have grey hair. A grey-haired person is selected at random. What is the probability of this person being male? Assume that there are equal numbers of males and females.

*Solution.* E₁ = "male", E₂ = "female", each 1/2. G = "grey hair": P(G|E₁) = 0.05, P(G|E₂) = 0.0025.

P(E₁|G) = (1/2 × 0.05)/(1/2 × 0.05 + 1/2 × 0.0025) = 0.05/0.0525 = 500/525 = **20/21**.

**4.** Suppose that 90% of people are right-handed. What is the probability that at most 6 of a random sample of 10 people are right-handed?

*Solution.* Each person, independently, is right-handed with probability 0.9 and left-handed with probability 0.1.

**Probability that exactly r of the 10 are right-handed.** Any one particular arrangement with r right-handed and 10 − r left-handed people has probability (0.9)ʳ(0.1)¹⁰⁻ʳ by the multiplication rule for independent events. The r right-handed people can be chosen from the 10 in C(10, r) ways, and these arrangements are mutually exclusive, so

P(exactly r) = C(10, r) (0.9)ʳ (0.1)¹⁰⁻ʳ.

"At most 6" is the complement of "7, 8, 9 or 10", so it is quicker to subtract:

| r | C(10, r) (0.9)ʳ (0.1)¹⁰⁻ʳ |
|---|---|
| 7 | 120 × (0.9)⁷ × (0.1)³ = 0.057395628 |
| 8 | 45 × (0.9)⁸ × (0.1)² = 0.1937102445 |
| 9 | 10 × (0.9)⁹ × (0.1) = 0.387420489 |
| 10 | (0.9)¹⁰ = 0.3486784401 |
| total | 0.9872048016 |

P(at most 6 right-handed) = 1 − Σᵣ₌₇¹⁰ C(10, r)(0.9)ʳ(0.1)¹⁰⁻ʳ = 1 − 0.9872048016 = **0.0127951984 ≈ 0.0128**.

(Exactly, this is 7996999/625000000. NCERT leaves the answer in the form 1 − Σᵣ₌₇¹⁰ ¹⁰Cᵣ (0.9)ʳ (0.1)¹⁰⁻ʳ. This question was written for the binomial distribution, which is no longer in the book; the counting argument above uses only the multiplication rule.)

**5.** If a leap year is selected at random, what is the chance that it will contain 53 Tuesdays?

*Solution.* A leap year has 366 days = 52 weeks + 2 days, so it always has 52 Tuesdays, plus possibly one more from the 2 extra days. The two extra consecutive days can be (Sun, Mon), (Mon, Tue), (Tue, Wed), (Wed, Thu), (Thu, Fri), (Fri, Sat), (Sat, Sun): 7 equally likely cases. A Tuesday appears in 2 of them.

P(53 Tuesdays) = **2/7**.

**6.** Four boxes A, B, C and D contain coloured marbles: box A has 1 red, 6 white and 3 black; box B has 6 red, 2 white and 2 black; box C has 8 red, 1 white and 1 black; box D has 0 red, 6 white and 4 black. One box is selected at random and a single marble is drawn from it. If the marble is red, what is the probability that it was drawn from box A? box B? box C?

*Solution.* Each box has 10 marbles and is chosen with probability 1/4. Let R = "red marble": P(R|A) = 1/10, P(R|B) = 6/10, P(R|C) = 8/10, P(R|D) = 0.

P(R) = 1/4 × (1 + 6 + 8 + 0)/10 = 15/40 = 3/8.

P(A|R) = (1/4 × 1/10)/(3/8) = (1/40)/(15/40) = **1/15**.

P(B|R) = (6/40)/(15/40) = **2/5**.

P(C|R) = (8/40)/(15/40) = **8/15**.

(And P(D|R) = 0; the three answers add up to 1.)

**7.** Assume that the chance of a patient having a heart attack is 40%. A meditation and yoga course reduces the risk of heart attack by 30%, and prescription of a certain drug reduces its chance by 25%. At a time a patient can choose any one of the two options with equal probabilities. It is given that, after going through one of the two options, the patient selected at random suffers a heart attack. Find the probability that the patient followed the meditation and yoga course.

*Solution.* E₁ = "yoga and meditation", E₂ = "drug", each 1/2. H = "heart attack".

- Yoga reduces the 40% risk by 30%: P(H|E₁) = 0.40 × (1 − 0.30) = 0.28.
- The drug reduces it by 25%: P(H|E₂) = 0.40 × (1 − 0.25) = 0.30.

P(E₁|H) = (1/2 × 0.28)/(1/2 × 0.28 + 1/2 × 0.30) = 0.28/0.58 = **14/29**.

**8.** Each element of a determinant of order 2 is either zero or one. What is the probability that the value of the determinant is positive? (Assume that the individual entries are chosen independently, each with probability 1/2.)

*Solution.* Write the determinant as

```
| a  b |
| c  d |   = ad − bc
```

Each of a, b, c, d is 0 or 1, so there are 2⁴ = 16 equally likely determinants. ad − bc > 0 needs ad = 1 and bc = 0, because ad and bc can only be 0 or 1.

- ad = 1 only when a = d = 1.
- bc = 0 when (b, c) = (0, 0), (0, 1) or (1, 0): 3 ways.

So there are 3 favourable determinants, and P(determinant > 0) = **3/16**.

**9.** An electronic assembly consists of two subsystems, A and B. From previous testing, P(A fails) = 0.2, P(B fails alone) = 0.15 and P(A and B fail) = 0.15. Evaluate (i) P(A fails | B has failed) (ii) P(A fails alone).

*Solution.* Let A and B also denote the events "A fails" and "B fails". Given P(A) = 0.2, P(A ∩ B) = 0.15, and P(B fails alone) = P(B ∩ A′) = 0.15.

Then P(B) = P(B ∩ A) + P(B ∩ A′) = 0.15 + 0.15 = 0.30.

(i) P(A|B) = P(A ∩ B)/P(B) = 0.15/0.30 = **0.5**.

(ii) P(A fails alone) = P(A ∩ B′) = P(A) − P(A ∩ B) = 0.2 − 0.15 = **0.05**.

**10.** Bag I contains 3 red and 4 black balls, and Bag II contains 4 red and 5 black balls. One ball is transferred from Bag I to Bag II and then a ball is drawn from Bag II. The ball so drawn is found to be red. Find the probability that the transferred ball is black.

*Solution.* E₁ = "red ball transferred": P(E₁) = 3/7. E₂ = "black ball transferred": P(E₂) = 4/7. After the transfer Bag II has 10 balls. A = "red ball drawn from Bag II".

- If red was transferred, Bag II has 5 red, 5 black: P(A|E₁) = 5/10.
- If black was transferred, Bag II has 4 red, 6 black: P(A|E₂) = 4/10.

P(E₂|A) = (4/7 × 4/10)/(3/7 × 5/10 + 4/7 × 4/10) = 16/(15 + 16) = **16/31**.

**11.** If A and B are two events such that P(A) ≠ 0 and P(B|A) = 1, then (A) A ⊂ B (B) B ⊂ A (C) B = ∅ (D) A = ∅.

*Solution.* P(B|A) = P(A ∩ B)/P(A) = 1 gives P(A ∩ B) = P(A): every outcome of A (that can occur) is also in B, so A ⊂ B. (C) and (D) are impossible, since they would make P(B|A) = 0 or P(A) = 0. **Answer: (A)**.

**12.** If P(A|B) > P(A), then which of the following is correct? (A) P(B|A) < P(B) (B) P(A ∩ B) < P(A) · P(B) (C) P(B|A) > P(B) (D) P(B|A) = P(B).

*Solution.* P(A|B) > P(A) means P(A ∩ B)/P(B) > P(A), that is P(A ∩ B) > P(A) P(B). Dividing by P(A) > 0: P(A ∩ B)/P(A) > P(B), that is P(B|A) > P(B). **Answer: (C)**.

**13.** If A and B are any two events such that P(A) + P(B) − P(A and B) = P(A), then (A) P(B|A) = 1 (B) P(A|B) = 1 (C) P(B|A) = 0 (D) P(A|B) = 0.

*Solution.* The condition gives P(B) = P(A ∩ B). So (when P(B) ≠ 0) P(A|B) = P(A ∩ B)/P(B) = 1. **Answer: (B)**.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** A and B are independent events with P(A) = 0.4 and P(A ∪ B) = 0.7. Find P(B), P(B|A′) and the probability that exactly one of A, B occurs.

::: solve
Step: For independent events, P(A ∪ B) = P(A) + P(B) − P(A) P(B), so 0.7 = 0.4 + P(B) − 0.4 P(B) = 0.4 + 0.6 P(B).
Step: Hence 0.6 P(B) = 0.3 and P(B) = 0.5.
Step: A and B independent ⇒ A′ and B independent, so P(B|A′) = P(B) = 0.5.
Step: P(exactly one) = P(A) P(B′) + P(A′) P(B) = 0.4 × 0.5 + 0.6 × 0.5 = 0.5.
Answer: Because A and B are independent, P(A ∩ B) = P(A) P(B), so P(A ∪ B) = P(A) + P(B) − P(A) P(B). Substituting, 0.7 = 0.4 + 0.6 P(B), which gives P(B) = 0.5. Since A and B are independent, so are A′ and B, and therefore P(B|A′) = P(B) = 0.5: knowing that A did not happen does not change the chance of B. Finally, exactly one occurs when A happens without B or B happens without A, so its probability is 0.4 × 0.5 + 0.6 × 0.5 = 0.5.
:::

**Q2.** Machine I makes 70% and machine II makes 30% of the items in a factory. 2% of the items from machine I and 5% of those from machine II are defective. An item picked at random is defective. Find the probability that it was made by machine II.

::: solve
Step: Partition: E₁ = "made by I", E₂ = "made by II", with P(E₁) = 0.7, P(E₂) = 0.3. Let D = "defective".
Step: Likelihoods: P(D|E₁) = 0.02, P(D|E₂) = 0.05.
Step: Total probability: P(D) = 0.7 × 0.02 + 0.3 × 0.05 = 0.014 + 0.015 = 0.029.
Step: Bayes: P(E₂|D) = 0.015/0.029 = 15/29 ≈ 0.52.
Answer: The two machines form a partition of the possible sources, with prior probabilities 0.7 and 0.3. The chances of a defective item are 0.02 from machine I and 0.05 from machine II, so by the theorem of total probability a randomly chosen item is defective with probability 0.7 × 0.02 + 0.3 × 0.05 = 0.029. By Bayes' theorem, P(machine II | defective) = 0.015/0.029 = 15/29, about 0.52. Although machine II makes less than a third of the items, it is responsible for just over half of the defective ones, because its defect rate is much higher.
:::

### Long answer question (5 marks)

**Q3.** There are three urns. Urn I has 2 white and 3 black balls, Urn II has 3 white and 2 black balls, and Urn III has 4 white and 1 black ball. A die is thrown: if it shows 1 or 2, a ball is drawn from Urn I; if it shows 3, 4 or 5, from Urn II; and if it shows 6, from Urn III. (a) Find the probability that the ball drawn is white. (b) If the ball drawn is white, find the probability that it came from Urn II.

::: solve
Step: Partition by the urn used: P(E₁) = 2/6 = 1/3, P(E₂) = 3/6 = 1/2, P(E₃) = 1/6. They are disjoint and add up to 1.
Step: Let W = "white ball". P(W|E₁) = 2/5, P(W|E₂) = 3/5, P(W|E₃) = 4/5.
Step: Path probabilities: 1/3 × 2/5 = 4/30, 1/2 × 3/5 = 9/30, 1/6 × 4/5 = 4/30.
Step: Total probability: P(W) = 4/30 + 9/30 + 4/30 = 17/30.
Step: Bayes: P(E₂|W) = (9/30)/(17/30) = 9/17.
Answer: The die decides which urn is used, so the events E₁, E₂, E₃ ("Urn I, II, III is used") form a partition of the sample space. The die shows 1 or 2 with probability 1/3, one of 3, 4, 5 with probability 1/2, and 6 with probability 1/6. These are the prior probabilities. Given the urn, the probability of drawing a white ball is 2/5 for Urn I, 3/5 for Urn II and 4/5 for Urn III; these are the conditional probabilities P(W|Eᵢ).
Answer: (a) By the theorem of total probability, P(W) = P(E₁)P(W|E₁) + P(E₂)P(W|E₂) + P(E₃)P(W|E₃) = (1/3)(2/5) + (1/2)(3/5) + (1/6)(4/5) = 4/30 + 9/30 + 4/30 = 17/30. On a tree diagram this is the sum of the three paths that end in a white ball.
Answer: (b) By Bayes' theorem, P(E₂|W) = P(E₂)P(W|E₂)/P(W) = (9/30)/(17/30) = 9/17, which is about 0.53. Before the draw, Urn II had probability 1/2 of being used; after seeing a white ball, its probability rises slightly to 9/17, because Urn II has more white balls than Urn I. For comparison, P(E₁|W) = 4/17 and P(E₃|W) = 4/17, and the three posterior probabilities add up to 1, as they must.
:::

## Practice questions

1. (1 mark) If P(A) = 0.5, P(B) = 0.4 and P(A ∩ B) = 0.2, are A and B independent?
2. (1 mark) Find P(A|B) if P(B) = 0.25 and P(A ∩ B) = 0.1.
3. (2 marks) A die is rolled. Let E = "the number is greater than 3" and F = "the number is even". Find P(E|F).
4. (2 marks) Two cards are drawn one after the other without replacement from a pack of 52 cards. Find the probability that both are aces.
5. (2 marks) A and B are independent events with P(A) = 1/3 and P(B) = 1/4. Find the probability that neither A nor B occurs.
6. (3 marks) A bag contains 4 red and 6 black balls. One ball is drawn and not replaced, and then a second ball is drawn. Find the probability that the second ball is red.
7. (3 marks) The probabilities that A and B hit a target are 2/3 and 3/5, and they shoot independently. Find the probability that (a) the target is hit (b) exactly one of them hits it.
8. (5 marks) 1% of a population has a certain disease. A test detects the disease in 95% of people who have it, but also gives a positive result for 2% of healthy people. A person chosen at random tests positive. Find the probability that the person has the disease.
9. (5 marks) Bag A contains 3 white and 2 red balls and Bag B contains 2 white and 4 red balls. A coin is tossed: if it shows a head a ball is drawn from Bag A, otherwise from Bag B. The ball drawn is red. Find the probability that it came from Bag B.
10. (Case-based, 4 marks) In a school, 60% of the students are boys and 40% are girls. 30% of the boys and 40% of the girls have joined the coding club. A student is chosen at random.
(a) Find the probability that the student is in the coding club. (1)
(b) Given that the student is in the coding club, find the probability that the student is a girl. (2)
(c) Given that the student is not in the coding club, find the probability that the student is a boy. (1)

### Answers

1. P(A) P(B) = 0.5 × 0.4 = 0.2 = P(A ∩ B), so **yes, independent**.
2. P(A|B) = 0.1/0.25 = **0.4** (= 2/5).
3. F = {2, 4, 6}, E ∩ F = {4, 6}. P(E|F) = **2/3**.
4. 4/52 × 3/51 = 12/2652 = **1/221**.
5. P(A′) P(B′) = 2/3 × 3/4 = **1/2**.
6. P = 4/10 × 3/9 + 6/10 × 4/9 = 12/90 + 24/90 = 36/90 = **2/5**.
7. (a) 1 − (1/3)(2/5) = 1 − 2/15 = **13/15**. (b) (2/3)(2/5) + (1/3)(3/5) = 4/15 + 3/15 = **7/15**.
8. P(D|+) = (0.01 × 0.95)/(0.01 × 0.95 + 0.99 × 0.02) = 0.0095/(0.0095 + 0.0198) = 0.0095/0.0293 = **95/293 ≈ 0.324**.
9. P(B|red) = (1/2 × 4/6)/(1/2 × 2/5 + 1/2 × 4/6) = (2/3)/(2/5 + 2/3) = (10/15)/(16/15) = **5/8**.
10. (a) P(club) = 0.6 × 0.3 + 0.4 × 0.4 = 0.18 + 0.16 = **0.34** (= 17/50). (b) P(girl | club) = 0.16/0.34 = **8/17**. (c) P(boy | not club) = (0.6 × 0.7)/(1 − 0.34) = 0.42/0.66 = **7/11**.
