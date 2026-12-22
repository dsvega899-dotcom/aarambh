---
title: Introduction to Trigonometry
chapter: 8
summary: What trigonometry is and where it is used, the six trigonometric ratios of an acute angle in a right triangle and why they do not depend on the size of the triangle, finding all ratios from one, the history of sine and cosine, the values of the ratios for 0°, 30°, 45°, 60° and 90° with their derivation, solving right triangles, the identities sin²A + cos²A = 1, 1 + tan²A = sec²A and 1 + cot²A = cosec²A, and proving identities. NCERT Class 10 Mathematics, Chapter 8, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Mathematics, Class 10, Chapter 8, current rationalised book), in book order:

- ✅ 8.1 Introduction · Qutub Minar, the river seen from a balcony, the hot air balloon (Figs. 8.1–8.3) · meaning and history of the word trigonometry
- ✅ 8.2 Trigonometric Ratios · opposite, adjacent and hypotenuse · the six ratios and reciprocal relations · tan A = sin A/cos A · notation remarks · historical note on sine and cosine (Aryabhata, Gunter, Moore) · why the ratios do not depend on the triangle · finding all ratios from one (sin A = 1/3) · Examples 1–5
- ✅ 8.3 Trigonometric Ratios of Some Specific Angles · 45° · 30° and 60° · 0° and 90° · Table 8.1 · remark on how sin A and cos A change · Examples 6–8
- ✅ 8.4 Trigonometric Identities · the three identities with their angle ranges · finding all ratios from tan A = 1/√3 · Examples 9–12
- ✅ 8.5 Summary
- ✅ All NCERT exercise questions solved (Exercise 8.1, 8.2, 8.3)

> **CBSE 2026-27:** Trigonometry is Unit V of the board syllabus and carries **12 marks** out of 80, shared with Chapter 9 (Some Applications of Trigonometry). From this chapter the syllabus lists: trigonometric ratios of an acute angle of a right triangle and the proof that they are well defined; the ratios at 0° and 90° only **motivated** (explained, not proved), and only those that are defined; the values for **30°, 45° and 60°**; relationships between the ratios; and the **proof and applications of sin²A + cos²A = 1**, with **only simple identities** to be asked. Trigonometric ratios of complementary angles were removed in the rationalised book and are not in this chapter.

## 8.1 Introduction

Many real problems hide a right triangle:

- **Qutub Minar (Fig. 8.1).** A student looks at the top of the Minar. The line of sight, the height of the Minar and the ground distance form a right triangle. Can we find the height without climbing it?
- **A river seen from a balcony (Fig. 8.2).** A girl on a balcony of a house on a river bank looks down at a flower pot on a step of a temple on the opposite bank. If she knows the height of the balcony, can she find the width of the river?
- **A hot air balloon (Fig. 8.3).** A girl watches a balloon. Its position A, and a later position B, each make a right triangle with the ground and the line of sight. How can we find the height of the balloon at A, and the distance it travelled from A to B?

In each case some distances or heights can be found using a branch of mathematics called **trigonometry**. The word comes from Greek: **tri** (three), **gon** (sides) and **metron** (measure). Trigonometry studies the relationships between the **sides and angles of a triangle**. The earliest known work on it was in **Egypt and Babylon**, and early astronomers used it to find the distances of stars and planets from the Earth. Today, much of the technology in engineering and the physical sciences is built on trigonometry.

In this chapter we study ratios of the sides of a right triangle with respect to its **acute angles**. We also extend them to 0° and 90°, find their values for some specific angles, and prove some identities.

## 8.2 Trigonometric Ratios

Take a right triangle ABC with **∠B = 90°**, and look at the acute angle A.

![Right triangle ABC with the right angle at B: AC is the hypotenuse, BC is the side opposite to angle A and AB is the side adjacent to angle A](diagrams/c10-maths/ch08-right-triangle-sides.svg)

- **Hypotenuse:** AC, the side opposite the right angle (always the longest side).
- **Side opposite to ∠A:** BC.
- **Side adjacent to ∠A:** AB.

If we look at ∠C instead, the roles change: **AB is opposite to ∠C** and **BC is adjacent to ∠C**; AC is still the hypotenuse.

**The six trigonometric ratios of ∠A**

| Ratio | Written | Definition |
|---|---|---|
| sine of A | sin A | (side opposite to ∠A)/hypotenuse = BC/AC |
| cosine of A | cos A | (side adjacent to ∠A)/hypotenuse = AB/AC |
| tangent of A | tan A | (side opposite to ∠A)/(side adjacent to ∠A) = BC/AB |
| cosecant of A | cosec A | hypotenuse/(side opposite to ∠A) = AC/BC |
| secant of A | sec A | hypotenuse/(side adjacent to ∠A) = AC/AB |
| cotangent of A | cot A | (side adjacent to ∠A)/(side opposite to ∠A) = AB/BC |

**Relations between the ratios** (all follow from the definitions):

- cosec A = 1/sin A, sec A = 1/cos A, cot A = 1/tan A (reciprocals)
- tan A = sin A/cos A, because (BC/AC) ÷ (AB/AC) = BC/AB
- cot A = cos A/sin A

**Ratios of the other acute angle.** For ∠C in the same triangle: sin C = AB/AC, cos C = BC/AC, tan C = AB/BC, and so on. Notice that sin C = cos A and cos C = sin A here.

**Remarks on notation**

- **sin A** is one symbol: "the sine of angle A". It is **not** "sin" multiplied by A; "sin" on its own, separated from A, has no meaning. The same holds for cos A, tan A and the rest.
- (sin A)² is written **sin²A**, and (cos A)² is written **cos²A**.
- cosec A = (sin A)⁻¹ = 1/sin A. Be careful: **sin⁻¹A** means something different (it is studied in higher classes), so cosec A is **not** written sin⁻¹A. Similar care applies to the other ratios.
- Sometimes the Greek letter **θ** (theta) is used for an angle.

**Historical note.** The idea of the sine, as we use it today, first appears in the *Aryabhatiyam* of **Aryabhata** (about 500 CE). Aryabhata used the word **ardha-jya** for the half-chord, which was later shortened to **jya** or **jiva**. When the *Aryabhatiyam* was translated into Arabic, the word *jiva* was kept; when the Arabic version was translated into Latin, *jiva* became **sinus**, meaning a curve, and soon "sine" was in use across Europe. The English astronomy professor **Edmund Gunter** (1581–1626) first used the short form **"sin"**. The cosine came much later, from the need to find the sine of the complementary angle; Aryabhata called it **kotijya**. The name *cosinus* came from Gunter, and in **1674** the English mathematician **Sir Jonas Moore** first used the short form **"cos"**.

**The ratios depend only on the angle.** Take a point P on the hypotenuse AC (or a point Q on AC extended) and drop the perpendicular PM to AB (or QN to AB extended). Then △PAM ~ △CAB, because ∠A is common and ∠AMP = ∠ABC = 90° (AA similarity). So their corresponding sides are proportional:

AM/AB = AP/AC = MP/BC, which gives MP/AP = BC/AC, AM/AP = AB/AC and MP/AM = BC/AB.

So sin A, cos A and tan A come out the **same in △PAM as in △CAB**, and in the same way for △QAN. The trigonometric ratios of an angle **do not change with the lengths of the sides** of the triangle, as long as the angle stays the same. This is what makes them **well defined**.

**One ratio gives all the others.** Suppose sin A = 1/3. Then BC/AC = 1/3, so we may take BC = k and AC = 3k for some positive k. By Pythagoras theorem, AB = √(AC² − BC²) = √(9k² − k²) = √(8k²) = 2√2 k. Hence cos A = AB/AC = 2√2k/3k = **2√2/3**, and the other ratios follow in the same way.

**Values of sin A and cos A.** The hypotenuse is the longest side of a right triangle, so for an acute angle A, **sin A < 1 and cos A < 1**; that is, sec A > 1 and cosec A > 1. (At 0° and 90° the value 1 is reached, as we see in 8.3.)

**Example 1.** Given tan A = 4/3, find the other trigonometric ratios of ∠A.

*Solution.* In △ABC with ∠B = 90°, tan A = BC/AB = 4/3. So take BC = 4k and AB = 3k (k > 0).

AC² = AB² + BC² = 9k² + 16k² = 25k², so AC = 5k.

- sin A = BC/AC = 4k/5k = **4/5**
- cos A = AB/AC = 3k/5k = **3/5**
- cot A = 1/tan A = **3/4**
- cosec A = 1/sin A = **5/4**
- sec A = 1/cos A = **5/3**

**Example 2.** If ∠B and ∠Q are acute angles such that sin B = sin Q, prove that ∠B = ∠Q.

*Solution.* Take two right triangles ABC and PQR with ∠C = ∠R = 90°. Then sin B = AC/AB and sin Q = PR/PQ. Since sin B = sin Q,

AC/AB = PR/PQ, so AC/PR = AB/PQ = k (say). ...(1)

By Pythagoras theorem, BC = √(AB² − AC²) and QR = √(PQ² − PR²). Using AB = k PQ and AC = k PR from (1):

BC/QR = √(k²PQ² − k²PR²)/√(PQ² − PR²) = k√(PQ² − PR²)/√(PQ² − PR²) = k. ...(2)

From (1) and (2), AC/PR = AB/PQ = BC/QR, so △ACB ~ △PRQ (SSS similarity). Corresponding angles of similar triangles are equal, so **∠B = ∠Q**.

**Example 3.** In △ACB, right-angled at C, AB = 29 units, BC = 21 units and ∠ABC = θ. Find (i) cos²θ + sin²θ (ii) cos²θ − sin²θ.

*Solution.* AC = √(AB² − BC²) = √(29² − 21²) = √(841 − 441) = √400 = 20 units.

With respect to θ (at B): sin θ = AC/AB = 20/29 and cos θ = BC/AB = 21/29.

(i) cos²θ + sin²θ = (21/29)² + (20/29)² = (441 + 400)/841 = 841/841 = **1**.

(ii) cos²θ − sin²θ = (441 − 400)/841 = **41/841**.

**Example 4.** In a right triangle ABC, right-angled at B, tan A = 1. Verify that 2 sin A cos A = 1.

*Solution.* tan A = BC/AB = 1, so BC = AB. Take BC = AB = k. Then AC = √(k² + k²) = k√2.

sin A = BC/AC = 1/√2 and cos A = AB/AC = 1/√2.

2 sin A cos A = 2 × (1/√2) × (1/√2) = 2 × ½ = **1**, as required.

**Example 5.** In △OPQ, right-angled at P, OP = 7 cm and OQ − PQ = 1 cm. Find sin Q and cos Q.

*Solution.* OQ = 1 + PQ. By Pythagoras theorem, OQ² = OP² + PQ²:

(1 + PQ)² = 49 + PQ², so 1 + 2PQ + PQ² = 49 + PQ², giving 2PQ = 48 and **PQ = 24 cm**. Then **OQ = 25 cm**.

sin Q = OP/OQ = **7/25** and cos Q = PQ/OQ = **24/25**.

## 8.3 Trigonometric Ratios of Some Specific Angles

From geometry you can draw angles of 30°, 45°, 60° and 90°. We now find the ratios of these angles, and also of 0°.

![Left: isosceles right triangle with angles 45° and sides a, a and a√2. Right: equilateral triangle of side 2a with altitude AD = a√3 splitting the base into a and a, giving angles 60° and 30°](diagrams/c10-maths/ch08-special-angles.svg)

**Ratios of 45°.** In △ABC right-angled at B, let ∠A = 45°. Then ∠C = 180° − 90° − 45° = 45°, so ∠A = ∠C and **BC = AB**. Take BC = AB = a. Then AC² = a² + a² = 2a², so AC = a√2.

- sin 45° = BC/AC = a/(a√2) = **1/√2**
- cos 45° = AB/AC = **1/√2**
- tan 45° = BC/AB = **1**
- cosec 45° = **√2**, sec 45° = **√2**, cot 45° = **1**

**Ratios of 30° and 60°.** Take an equilateral triangle ABC of side 2a. Each angle is 60°. Draw AD ⟂ BC. Then △ABD ≅ △ACD (RHS: AB = AC, AD common, right angles at D), so **BD = DC = a** and ∠BAD = ∠CAD = 30°. In right △ABD: AB = 2a, BD = a, so AD = √(4a² − a²) = **a√3**.

For ∠BAD = 30° (opposite side BD = a, adjacent side AD = a√3):

- sin 30° = BD/AB = a/2a = **1/2**
- cos 30° = AD/AB = a√3/2a = **√3/2**
- tan 30° = BD/AD = **1/√3**
- cosec 30° = **2**, sec 30° = **2/√3**, cot 30° = **√3**

For ∠ABD = 60° (opposite side AD = a√3, adjacent side BD = a):

- sin 60° = **√3/2**, cos 60° = **1/2**, tan 60° = **√3**
- cosec 60° = **2/√3**, sec 60° = **2**, cot 60° = **1/√3**

**Ratios of 0° (motivated).** In right △ABC, make ∠A smaller and smaller. The side BC opposite A shrinks towards 0, C comes closer to B, and AC becomes almost equal to AB. So sin A = BC/AC gets very close to **0**, and cos A = AB/AC gets very close to **1**. This leads us to define **sin 0° = 0** and **cos 0° = 1**. Then:

- tan 0° = sin 0°/cos 0° = **0**, sec 0° = 1/cos 0° = **1**
- cot 0° = 1/tan 0° and cosec 0° = 1/sin 0° involve division by 0, so they are **not defined**.

**Ratios of 90° (motivated).** Now make ∠A larger and larger, so ∠C becomes smaller and smaller. When ∠A is nearly 90°, ∠C is nearly 0°, the side AB shrinks towards 0, and AC almost coincides with BC. So sin A = BC/AC gets very close to **1** and cos A = AB/AC gets very close to **0**. We define **sin 90° = 1** and **cos 90° = 0**. Then:

- cosec 90° = **1**, cot 90° = cos 90°/sin 90° = **0**
- tan 90° and sec 90° involve division by 0, so they are **not defined**.

**Table 8.1: trigonometric ratios of specific angles**

| ∠A | 0° | 30° | 45° | 60° | 90° |
|---|---|---|---|---|---|
| sin A | 0 | 1/2 | 1/√2 | √3/2 | 1 |
| cos A | 1 | √3/2 | 1/√2 | 1/2 | 0 |
| tan A | 0 | 1/√3 | 1 | √3 | Not defined |
| cosec A | Not defined | 2 | √2 | 2/√3 | 1 |
| sec A | 1 | 2/√3 | √2 | 2 | Not defined |
| cot A | Not defined | √3 | 1 | 1/√3 | 0 |

**Remark.** As ∠A increases from 0° to 90°, **sin A increases from 0 to 1** and **cos A decreases from 1 to 0**.

*Memory aid:* sin of 0°, 30°, 45°, 60°, 90° is √0/2, √1/2, √2/2, √3/2, √4/2, that is 0, 1/2, 1/√2, √3/2, 1. The cos row is the same numbers in reverse order. tan = sin/cos.

**Example 6.** In △ABC, right-angled at B, AB = 5 cm and ∠ACB = 30°. Find BC and AC.

*Solution.* For ∠C = 30°, AB is the opposite side and BC is the adjacent side.

tan 30° = AB/BC, so 1/√3 = 5/BC and **BC = 5√3 cm**.

sin 30° = AB/AC, so 1/2 = 5/AC and **AC = 10 cm**.

(Alternatively, AC = √(AB² + BC²) = √(25 + 75) = √100 = 10 cm.)

**Example 7.** In △PQR, right-angled at Q, PQ = 3 cm and PR = 6 cm. Find ∠QPR and ∠PRQ.

*Solution.* For ∠R, PQ is the opposite side and PR the hypotenuse: sin R = PQ/PR = 3/6 = 1/2. So **∠PRQ = 30°**, and therefore **∠QPR = 90° − 30° = 60°**.

*Remark.* If one side and one other part (an acute angle or another side) of a right triangle are known, all the remaining sides and angles can be found.

**Example 8.** If sin (A − B) = 1/2 and cos (A + B) = 1/2, with 0° < A + B ≤ 90° and A > B, find A and B.

*Solution.* sin (A − B) = 1/2 = sin 30°, so A − B = 30°. ...(1)

cos (A + B) = 1/2 = cos 60°, so A + B = 60°. ...(2)

Adding (1) and (2): 2A = 90°, so **A = 45°**. Then from (2), **B = 15°**.

## 8.4 Trigonometric Identities

An equation involving trigonometric ratios of an angle is called a **trigonometric identity** if it is true for **all values of the angle** for which the ratios are defined.

**Proving the identities.** In △ABC right-angled at B, Pythagoras theorem gives

AB² + BC² = AC². ...(1)

**Divide (1) by AC²:** (AB/AC)² + (BC/AC)² = 1, that is (cos A)² + (sin A)² = 1:

> **sin²A + cos²A = 1**, true for all A with **0° ≤ A ≤ 90°** (check at 0°: 0 + 1 = 1; at 90°: 1 + 0 = 1).

**Divide (1) by AB²:** 1 + (BC/AB)² = (AC/AB)², that is:

> **1 + tan²A = sec²A**, true for **0° ≤ A < 90°** (tan A and sec A are not defined at 90°).

**Divide (1) by BC²:** (AB/BC)² + 1 = (AC/BC)², that is:

> **cot²A + 1 = cosec²A**, true for **0° < A ≤ 90°** (cot A and cosec A are not defined at 0°).

Useful rearrangements: sin²A = 1 − cos²A, cos²A = 1 − sin²A, sec²A − tan²A = 1, cosec²A − cot²A = 1.

With these identities, every trigonometric ratio can be written in terms of any other one, so **if one ratio is known, all the others can be found**.

**Illustration.** If tan A = 1/√3, then cot A = √3. Since sec²A = 1 + tan²A = 1 + 1/3 = 4/3, sec A = 2/√3 and so cos A = √3/2. Then sin A = √(1 − cos²A) = √(1 − 3/4) = 1/2, and cosec A = 2. (These are the values for A = 30°, as expected.)

**Example 9.** Express cos A, tan A and sec A in terms of sin A.

*Solution.* From sin²A + cos²A = 1, cos²A = 1 − sin²A. For an acute angle cos A is positive, so

- **cos A = √(1 − sin²A)**
- **tan A = sin A/cos A = sin A/√(1 − sin²A)**
- **sec A = 1/cos A = 1/√(1 − sin²A)**

**Example 10.** Prove that sec A (1 − sin A)(sec A + tan A) = 1.

*Solution.*

LHS = (1/cos A)(1 − sin A)(1/cos A + sin A/cos A)

= (1 − sin A)(1 + sin A)/cos²A

= (1 − sin²A)/cos²A

= cos²A/cos²A = 1 = RHS.

**Example 11.** Prove that (cot A − cos A)/(cot A + cos A) = (cosec A − 1)/(cosec A + 1).

*Solution.*

LHS = (cos A/sin A − cos A)/(cos A/sin A + cos A)

= cos A (1/sin A − 1) ÷ [cos A (1/sin A + 1)]

= (1/sin A − 1)/(1/sin A + 1)

= (cosec A − 1)/(cosec A + 1) = RHS.

**Example 12.** Prove that (sin θ − cos θ + 1)/(sin θ + cos θ − 1) = 1/(sec θ − tan θ), using the identity sec²θ = 1 + tan²θ.

*Solution.* The RHS has sec θ and tan θ, so divide the numerator and denominator of the LHS by cos θ:

LHS = (tan θ − 1 + sec θ)/(tan θ + 1 − sec θ)

Multiply the numerator and denominator by (tan θ − sec θ):

Numerator = (tan θ + sec θ − 1)(tan θ − sec θ) = (tan²θ − sec²θ) − (tan θ − sec θ) = −1 − tan θ + sec θ

(using tan²θ − sec²θ = −1). So

LHS = (−1 − tan θ + sec θ)/[(tan θ + 1 − sec θ)(tan θ − sec θ)]

= −(tan θ + 1 − sec θ)/[(tan θ + 1 − sec θ)(tan θ − sec θ)]

= −1/(tan θ − sec θ) = 1/(sec θ − tan θ) = RHS.

## 8.5 Summary

1. In △ABC right-angled at B: sin A = BC/AC (opposite/hypotenuse), cos A = AB/AC (adjacent/hypotenuse), tan A = BC/AB (opposite/adjacent).
2. cosec A = 1/sin A, sec A = 1/cos A, tan A = 1/cot A, and tan A = sin A/cos A.
3. If one trigonometric ratio of an acute angle is known, all the others can be found.
4. The values of the ratios for 0°, 30°, 45°, 60° and 90° are given in Table 8.1.
5. sin A and cos A never exceed 1; sec A and cosec A are always at least 1.
6. sin²A + cos²A = 1; sec²A − tan²A = 1 for 0° ≤ A < 90°; cosec²A = 1 + cot²A for 0° < A ≤ 90°.

## Key formulas

| Idea | Formula |
|---|---|
| Basic ratios | sin A = opp/hyp, cos A = adj/hyp, tan A = opp/adj |
| Reciprocals | cosec A = 1/sin A, sec A = 1/cos A, cot A = 1/tan A |
| Quotients | tan A = sin A/cos A, cot A = cos A/sin A |
| Identity 1 | sin²A + cos²A = 1 |
| Identity 2 | 1 + tan²A = sec²A |
| Identity 3 | 1 + cot²A = cosec²A |
| Special values | sin 30° = cos 60° = 1/2, sin 45° = cos 45° = 1/√2, sin 60° = cos 30° = √3/2, tan 30° = 1/√3, tan 45° = 1, tan 60° = √3 |

## Common mistakes

- Treating sin A as "sin × A", or writing sin(A + B) = sin A + sin B. Neither is true.
- Mixing up opposite and adjacent sides: they depend on **which angle** you are looking at.
- Writing sin⁻¹A for cosec A.
- Saying tan 90° = ∞ or cot 0° = 0: they are **not defined**.
- Forgetting that sin A and cos A cannot be more than 1, so values like sin θ = 4/3 are impossible.
- In identity proofs, working on both sides at once and "cancelling across" the equals sign. Start from one side (usually the more complicated one) and reach the other, or simplify each side separately and show they are equal.

## NCERT exercise solutions

### Exercise 8.1

**1.** In △ABC, right-angled at B, AB = 24 cm and BC = 7 cm. Find: (i) sin A, cos A (ii) sin C, cos C.

AC = √(AB² + BC²) = √(576 + 49) = √625 = 25 cm.

(i) sin A = BC/AC = **7/25**, cos A = AB/AC = **24/25**.

(ii) sin C = AB/AC = **24/25**, cos C = BC/AC = **7/25**.

**2.** In Fig. 8.13 (△PQR right-angled at Q, with PQ = 12 cm and PR = 13 cm), find tan P − cot R.

QR = √(PR² − PQ²) = √(169 − 144) = √25 = 5 cm.

tan P = QR/PQ = 5/12; cot R = (side adjacent to R)/(side opposite to R) = QR/PQ = 5/12.

tan P − cot R = 5/12 − 5/12 = **0**.

**3.** If sin A = 3/4, find cos A and tan A.

In △ABC right-angled at B, BC = 3k, AC = 4k. AB = √(16k² − 9k²) = √7 k.

cos A = AB/AC = **√7/4**; tan A = BC/AB = **3/√7**.

**4.** Given 15 cot A = 8, find sin A and sec A.

cot A = 8/15 = AB/BC, so take AB = 8k and BC = 15k. AC = √(64k² + 225k²) = √(289k²) = 17k.

sin A = BC/AC = **15/17**; sec A = AC/AB = **17/8**.

**5.** Given sec θ = 13/12, find all the other trigonometric ratios.

sec θ = hyp/adj = 13/12. Take hypotenuse = 13k, adjacent side = 12k. Opposite side = √(169k² − 144k²) = √(25k²) = 5k.

- sin θ = **5/13**, cos θ = **12/13**, tan θ = **5/12**
- cosec θ = **13/5**, cot θ = **12/5**

**6.** If ∠A and ∠B are acute angles such that cos A = cos B, show that ∠A = ∠B.

Draw a right triangle AMC with ∠M = 90° containing ∠A, and a right triangle BND with ∠N = 90° containing ∠B. Then cos A = AM/AC and cos B = BN/BD. Since cos A = cos B,

AM/AC = BN/BD, so AM/BN = AC/BD = k (say). ...(1)

By Pythagoras theorem, MC = √(AC² − AM²) and ND = √(BD² − BN²). Since AC = k BD and AM = k BN,

MC/ND = √(k²BD² − k²BN²)/√(BD² − BN²) = k. ...(2)

From (1) and (2), AM/BN = AC/BD = MC/ND, so △AMC ~ △BND (SSS similarity), and hence **∠A = ∠B**.

*(A shorter version often used: put both angles in one right triangle ABC with ∠C = 90°. Then cos A = AC/AB and cos B = BC/AB, so AC = BC and the angles opposite these equal sides are equal: ∠B = ∠A.)*

**7.** If cot θ = 7/8, evaluate: (i) (1 + sin θ)(1 − sin θ)/[(1 + cos θ)(1 − cos θ)] (ii) cot²θ

(i) The expression = (1 − sin²θ)/(1 − cos²θ) = cos²θ/sin²θ = cot²θ = (7/8)² = **49/64**.

(You can also find the sides: adjacent 7k, opposite 8k, hypotenuse √113 k, so sin θ = 8/√113 and cos θ = 7/√113; then (1 − 64/113)/(1 − 49/113) = (49/113)/(64/113) = 49/64.)

(ii) cot²θ = (7/8)² = **49/64**.

**8.** If 3 cot A = 4, check whether (1 − tan²A)/(1 + tan²A) = cos²A − sin²A or not.

cot A = 4/3, so tan A = 3/4. Take adjacent side 4k, opposite side 3k, hypotenuse 5k. Then sin A = 3/5, cos A = 4/5.

LHS = (1 − 9/16)/(1 + 9/16) = (7/16)/(25/16) = 7/25.

RHS = 16/25 − 9/25 = 7/25.

LHS = RHS, so **yes, the statement is true**.

**9.** In △ABC, right-angled at B, tan A = 1/√3. Find: (i) sin A cos C + cos A sin C (ii) cos A cos C − sin A sin C

tan A = BC/AB = 1/√3. Take BC = k, AB = √3 k; then AC = √(k² + 3k²) = 2k.

sin A = BC/AC = 1/2, cos A = AB/AC = √3/2, sin C = AB/AC = √3/2, cos C = BC/AC = 1/2.

(i) sin A cos C + cos A sin C = (1/2)(1/2) + (√3/2)(√3/2) = 1/4 + 3/4 = **1**.

(ii) cos A cos C − sin A sin C = (√3/2)(1/2) − (1/2)(√3/2) = **0**.

**10.** In △PQR, right-angled at Q, PR + QR = 25 cm and PQ = 5 cm. Find sin P, cos P and tan P.

Let QR = x cm; then PR = (25 − x) cm. By Pythagoras theorem, PR² = PQ² + QR²:

(25 − x)² = 25 + x², so 625 − 50x + x² = 25 + x², giving 50x = 600 and x = 12.

QR = 12 cm, PR = 13 cm.

sin P = QR/PR = **12/13**, cos P = PQ/PR = **5/13**, tan P = QR/PQ = **12/5**.

**11.** State whether true or false, and justify:

(i) The value of tan A is always less than 1. **False.** tan A = opposite/adjacent, and the opposite side can be longer than the adjacent side; for example tan 60° = √3 > 1.

(ii) sec A = 12/5 for some value of angle A. **True.** sec A = hyp/adj only needs to be at least 1, and 12/5 > 1. A right triangle with hypotenuse 12, adjacent side 5 and opposite side √(144 − 25) = √119 has sec A = 12/5.

(iii) cos A is the abbreviation used for the cosecant of angle A. **False.** cos A stands for the cosine of A; the cosecant is written cosec A.

(iv) cot A is the product of cot and A. **False.** cot A is a single symbol for the cotangent of A; "cot" alone means nothing.

(v) sin θ = 4/3 for some angle θ. **False.** sin θ = opp/hyp, and the hypotenuse is the longest side, so sin θ can never exceed 1; 4/3 > 1.

### Exercise 8.2

**1.** Evaluate:

(i) sin 60° cos 30° + sin 30° cos 60°

= (√3/2)(√3/2) + (1/2)(1/2) = 3/4 + 1/4 = **1**.

(ii) 2 tan²45° + cos²30° − sin²60°

= 2(1)² + (√3/2)² − (√3/2)² = 2 + 3/4 − 3/4 = **2**.

(iii) cos 45°/(sec 30° + cosec 30°)

= (1/√2) ÷ (2/√3 + 2) = (1/√2) ÷ ((2 + 2√3)/√3) = √3/(√2(2 + 2√3)) = √3/(2√2(√3 + 1)).

Multiply numerator and denominator by (√3 − 1): √3(√3 − 1)/(2√2 × 2) = (3 − √3)/(4√2) = **(3√2 − √6)/8** (about 0.224).

(iv) (sin 30° + tan 45° − cosec 60°)/(sec 30° + cos 60° + cot 45°)

= (1/2 + 1 − 2/√3)/(2/√3 + 1/2 + 1) = (3/2 − 2/√3)/(3/2 + 2/√3).

Multiply numerator and denominator by 2√3: (3√3 − 4)/(3√3 + 4).

Rationalise: (3√3 − 4)²/(27 − 16) = (27 − 24√3 + 16)/11 = **(43 − 24√3)/11** (about 0.130).

(v) (5 cos²60° + 4 sec²30° − tan²45°)/(sin²30° + cos²30°)

Numerator = 5(1/4) + 4(4/3) − 1 = 5/4 + 16/3 − 1 = (15 + 64 − 12)/12 = 67/12. Denominator = 1/4 + 3/4 = 1.

Value = **67/12**.

**2.** Choose the correct option and justify.

(i) 2 tan 30°/(1 + tan²30°) = (A) sin 60° (B) cos 60° (C) tan 60° (D) sin 30°

= (2/√3)/(1 + 1/3) = (2/√3)/(4/3) = 6/(4√3) = √3/2 = sin 60°. **Answer (A).**

(ii) (1 − tan²45°)/(1 + tan²45°) = (A) tan 90° (B) 1 (C) sin 45° (D) 0

= (1 − 1)/(1 + 1) = 0. **Answer (D).**

(iii) sin 2A = 2 sin A is true when A = (A) 0° (B) 30° (C) 45° (D) 60°

At A = 0°: sin 0° = 0 and 2 sin 0° = 0, so it holds. The other options fail: at 30°, sin 60° = √3/2 but 2 sin 30° = 1; at 45°, sin 90° = 1 but 2 sin 45° = √2; at 60°, 2 sin 60° = √3, which is greater than 1 and so cannot be the value of any sine. **Answer (A).**

(iv) 2 tan 30°/(1 − tan²30°) = (A) cos 60° (B) sin 60° (C) tan 60° (D) sin 30°

= (2/√3)/(1 − 1/3) = (2/√3)/(2/3) = 3/√3 = √3 = tan 60°. **Answer (C).**

**3.** If tan (A + B) = √3 and tan (A − B) = 1/√3, with 0° < A + B ≤ 90° and A > B, find A and B.

tan (A + B) = √3 = tan 60°, so A + B = 60°. ...(1)

tan (A − B) = 1/√3 = tan 30°, so A − B = 30°. ...(2)

Adding: 2A = 90°, so **A = 45°**; then **B = 15°**.

**4.** State whether true or false, and justify.

(i) sin (A + B) = sin A + sin B. **False.** Take A = 60°, B = 30°: sin 90° = 1, but sin 60° + sin 30° = (√3 + 1)/2 ≈ 1.37.

(ii) The value of sin θ increases as θ increases. **True** (for 0° ≤ θ ≤ 90°): sin 0° = 0, sin 30° = 0.5, sin 45° ≈ 0.707, sin 60° ≈ 0.866, sin 90° = 1.

(iii) The value of cos θ increases as θ increases. **False.** cos θ decreases: cos 0° = 1, cos 30° ≈ 0.866, cos 45° ≈ 0.707, cos 60° = 0.5, cos 90° = 0.

(iv) sin θ = cos θ for all values of θ. **False.** They are equal only at θ = 45°; for example sin 30° = 1/2 but cos 30° = √3/2.

(v) cot A is not defined for A = 0°. **True.** cot 0° = cos 0°/sin 0° = 1/0, which is not defined.

### Exercise 8.3

**1.** Express sin A, sec A and tan A in terms of cot A.

From cosec²A = 1 + cot²A: cosec A = √(1 + cot²A), so **sin A = 1/√(1 + cot²A)**.

**tan A = 1/cot A.**

From sec²A = 1 + tan²A = 1 + 1/cot²A = (cot²A + 1)/cot²A: **sec A = √(1 + cot²A)/cot A**.

**2.** Write all the other trigonometric ratios of ∠A in terms of sec A.

- **cos A = 1/sec A**
- tan²A = sec²A − 1, so **tan A = √(sec²A − 1)**
- **cot A = 1/√(sec²A − 1)**
- sin A = tan A × cos A, so **sin A = √(sec²A − 1)/sec A**
- **cosec A = sec A/√(sec²A − 1)**

**3.** Choose the correct option and justify.

(i) 9 sec²A − 9 tan²A = (A) 1 (B) 9 (C) 8 (D) 0

= 9(sec²A − tan²A) = 9 × 1 = 9. **Answer (B).**

(ii) (1 + tan θ + sec θ)(1 + cot θ − cosec θ) = (A) 0 (B) 1 (C) 2 (D) −1

= [(cos θ + sin θ + 1)/cos θ] × [(sin θ + cos θ − 1)/sin θ] = [(sin θ + cos θ)² − 1]/(sin θ cos θ) = (1 + 2 sin θ cos θ − 1)/(sin θ cos θ) = 2. **Answer (C).**

(iii) (sec A + tan A)(1 − sin A) = (A) sec A (B) sin A (C) cosec A (D) cos A

= [(1 + sin A)/cos A](1 − sin A) = (1 − sin²A)/cos A = cos²A/cos A = cos A. **Answer (D).**

(iv) (1 + tan²A)/(1 + cot²A) = (A) sec²A (B) −1 (C) cot²A (D) tan²A

= sec²A/cosec²A = (1/cos²A) × sin²A = tan²A. **Answer (D).**

**4.** Prove the following identities, where the angles are acute and the expressions are defined.

**(i)** (cosec θ − cot θ)² = (1 − cos θ)/(1 + cos θ)

LHS = (1/sin θ − cos θ/sin θ)² = (1 − cos θ)²/sin²θ = (1 − cos θ)²/(1 − cos²θ)

= (1 − cos θ)²/[(1 − cos θ)(1 + cos θ)] = (1 − cos θ)/(1 + cos θ) = RHS.

**(ii)** cos A/(1 + sin A) + (1 + sin A)/cos A = 2 sec A

LHS = [cos²A + (1 + sin A)²]/[cos A (1 + sin A)] = [cos²A + 1 + 2 sin A + sin²A]/[cos A (1 + sin A)]

= (2 + 2 sin A)/[cos A (1 + sin A)] = 2(1 + sin A)/[cos A (1 + sin A)] = 2/cos A = 2 sec A = RHS.

**(iii)** tan θ/(1 − cot θ) + cot θ/(1 − tan θ) = 1 + sec θ cosec θ [Hint: write in terms of sin θ and cos θ.]

LHS = (sin θ/cos θ) ÷ [(sin θ − cos θ)/sin θ] + (cos θ/sin θ) ÷ [(cos θ − sin θ)/cos θ]

= sin²θ/[cos θ (sin θ − cos θ)] − cos²θ/[sin θ (sin θ − cos θ)]

= (sin³θ − cos³θ)/[sin θ cos θ (sin θ − cos θ)]

= (sin θ − cos θ)(sin²θ + sin θ cos θ + cos²θ)/[sin θ cos θ (sin θ − cos θ)]  (using a³ − b³ = (a − b)(a² + ab + b²))

= (1 + sin θ cos θ)/(sin θ cos θ) = 1/(sin θ cos θ) + 1 = 1 + sec θ cosec θ = RHS.

**(iv)** (1 + sec A)/sec A = sin²A/(1 − cos A) [Hint: simplify LHS and RHS separately.]

LHS = (1 + 1/cos A) ÷ (1/cos A) = cos A + 1.

RHS = (1 − cos²A)/(1 − cos A) = (1 − cos A)(1 + cos A)/(1 − cos A) = 1 + cos A.

LHS = RHS.

**(v)** (cos A − sin A + 1)/(cos A + sin A − 1) = cosec A + cot A, using cosec²A = 1 + cot²A.

Divide the numerator and denominator by sin A:

LHS = (cot A − 1 + cosec A)/(cot A + 1 − cosec A)

In the numerator replace 1 by cosec²A − cot²A:

Numerator = (cot A + cosec A) − (cosec²A − cot²A) = (cot A + cosec A) − (cosec A − cot A)(cosec A + cot A)

= (cosec A + cot A)(1 − cosec A + cot A)

So LHS = (cosec A + cot A)(cot A + 1 − cosec A)/(cot A + 1 − cosec A) = cosec A + cot A = RHS.

**(vi)** √[(1 + sin A)/(1 − sin A)] = sec A + tan A

Multiply inside the root by (1 + sin A)/(1 + sin A):

LHS = √[(1 + sin A)²/(1 − sin²A)] = √[(1 + sin A)²/cos²A] = (1 + sin A)/cos A (positive, as A is acute)

= 1/cos A + sin A/cos A = sec A + tan A = RHS.

**(vii)** (sin θ − 2 sin³θ)/(2 cos³θ − cos θ) = tan θ

LHS = sin θ (1 − 2 sin²θ)/[cos θ (2 cos²θ − 1)]

Now 1 − 2 sin²θ = 1 − 2(1 − cos²θ) = 2 cos²θ − 1. So

LHS = sin θ (2 cos²θ − 1)/[cos θ (2 cos²θ − 1)] = sin θ/cos θ = tan θ = RHS.

**(viii)** (sin A + cosec A)² + (cos A + sec A)² = 7 + tan²A + cot²A

LHS = sin²A + 2 sin A cosec A + cosec²A + cos²A + 2 cos A sec A + sec²A

= (sin²A + cos²A) + 2 + 2 + cosec²A + sec²A  (since sin A cosec A = 1 and cos A sec A = 1)

= 1 + 4 + (1 + cot²A) + (1 + tan²A) = 7 + tan²A + cot²A = RHS.

**(ix)** (cosec A − sin A)(sec A − cos A) = 1/(tan A + cot A) [Hint: simplify LHS and RHS separately.]

LHS = (1/sin A − sin A)(1/cos A − cos A) = [(1 − sin²A)/sin A] × [(1 − cos²A)/cos A] = (cos²A/sin A)(sin²A/cos A) = sin A cos A.

RHS = 1/(sin A/cos A + cos A/sin A) = 1/[(sin²A + cos²A)/(sin A cos A)] = sin A cos A.

LHS = RHS.

**(x)** (1 + tan²A)/(1 + cot²A) = [(1 − tan A)/(1 − cot A)]² = tan²A

First part: (1 + tan²A)/(1 + cot²A) = sec²A/cosec²A = sin²A/cos²A = tan²A.

Second part: (1 − tan A)/(1 − cot A) = (1 − tan A)/(1 − 1/tan A) = (1 − tan A)/[(tan A − 1)/tan A] = −tan A. Squaring: [(1 − tan A)/(1 − cot A)]² = tan²A.

All three expressions are equal to tan²A.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** If sin θ + cos θ = √2 cos θ (θ acute, θ ≠ 90°), show that cos θ − sin θ = √2 sin θ.

::: solve
Step: From the given equation, sin θ = √2 cos θ − cos θ = (√2 − 1) cos θ.
Step: So cos θ = sin θ/(√2 − 1). Rationalise: multiply top and bottom by (√2 + 1); the denominator becomes 2 − 1 = 1.
Step: Hence cos θ = (√2 + 1) sin θ = √2 sin θ + sin θ.
Step: Subtract sin θ from both sides: cos θ − sin θ = √2 sin θ.
Answer: Given sin θ + cos θ = √2 cos θ, we get sin θ = (√2 − 1) cos θ. Therefore cos θ = sin θ/(√2 − 1). Multiplying the numerator and denominator by (√2 + 1), the denominator becomes (√2 − 1)(√2 + 1) = 2 − 1 = 1, so cos θ = (√2 + 1) sin θ = √2 sin θ + sin θ. Taking sin θ to the left side gives cos θ − sin θ = √2 sin θ, which was to be shown.
:::

**Q2.** If 5 tan θ = 4, find the value of (5 sin θ − 3 cos θ)/(5 sin θ + 2 cos θ).

::: solve
Step: tan θ = 4/5, and cos θ ≠ 0 for an acute angle.
Step: Divide the numerator and the denominator of the expression by cos θ.
Step: The expression becomes (5 tan θ − 3)/(5 tan θ + 2).
Step: Substitute 5 tan θ = 4: (4 − 3)/(4 + 2) = 1/6.
Answer: Since θ is acute, cos θ is not zero, so we may divide the numerator and the denominator by cos θ. Using sin θ/cos θ = tan θ, the expression becomes (5 tan θ − 3)/(5 tan θ + 2). It is given that 5 tan θ = 4, so the value is (4 − 3)/(4 + 2) = 1/6. (Check: with sin θ = 4/√41 and cos θ = 5/√41, the expression is (20 − 15)/(20 + 10) = 5/30 = 1/6.)
:::

### Long answer question (5 marks)

**Q3.** If sec θ + tan θ = p, prove that sin θ = (p² − 1)/(p² + 1). Hence find sin θ, cos θ and tan θ when p = 2, and verify your answer.

::: solve
Step: Use sec²θ − tan²θ = 1, that is (sec θ + tan θ)(sec θ − tan θ) = 1, so sec θ − tan θ = 1/p.
Step: Adding the two equations: 2 sec θ = p + 1/p, so sec θ = (p² + 1)/(2p).
Step: Subtracting: 2 tan θ = p − 1/p, so tan θ = (p² − 1)/(2p).
Step: sin θ = tan θ × cos θ = tan θ/sec θ = (p² − 1)/(p² + 1).
Step: For p = 2: sin θ = 3/5, sec θ = 5/4 so cos θ = 4/5, and tan θ = 3/4; check sec θ + tan θ = 5/4 + 3/4 = 2.
Answer: We know that 1 + tan²θ = sec²θ, so sec²θ − tan²θ = 1. Factorising, (sec θ + tan θ)(sec θ − tan θ) = 1. Since sec θ + tan θ = p, we get sec θ − tan θ = 1/p. Now we have two equations: sec θ + tan θ = p and sec θ − tan θ = 1/p.
Answer: Adding them gives 2 sec θ = p + 1/p = (p² + 1)/p, so sec θ = (p² + 1)/(2p). Subtracting the second from the first gives 2 tan θ = p − 1/p = (p² − 1)/p, so tan θ = (p² − 1)/(2p). Since tan θ = sin θ/cos θ = sin θ × sec θ, we have sin θ = tan θ/sec θ = [(p² − 1)/(2p)] ÷ [(p² + 1)/(2p)] = (p² − 1)/(p² + 1). This proves the result.
Answer: When p = 2, sin θ = (4 − 1)/(4 + 1) = 3/5. Also sec θ = 5/4, so cos θ = 4/5, and tan θ = 3/4. Verification: sin²θ + cos²θ = 9/25 + 16/25 = 1, which is correct, and sec θ + tan θ = 5/4 + 3/4 = 8/4 = 2 = p. So sin θ = 3/5, cos θ = 4/5 and tan θ = 3/4.
:::

## Practice questions

1. Evaluate 2 sin 30° + 3 tan 45° − cos 60°. *(1 mark)*
2. If tan A = √3 and A is acute, find sin A + cos A. *(1 mark)*
3. If sec A = 17/8, find sin A and cot A. *(2 marks)*
4. Evaluate (tan²60° + 4 cos²45° + 3 sec²30° + 5 cos²90°)/(cosec 30° + sec 60° − cot²30°). *(2 marks)*
5. If sin (A + B) = 1 and cos (A − B) = √3/2, with 0° < A + B ≤ 90° and A > B, find A and B. *(2 marks)*
6. Prove that (1 − cos²A) cosec²A = 1. *(2 marks)*
7. Prove that tan²θ − sin²θ = tan²θ sin²θ. *(3 marks)*
8. In △PQR, right-angled at Q, PQ = 6 cm and ∠R = 30°. Find QR and PR. *(3 marks)*
9. Prove that √[(sec θ − 1)/(sec θ + 1)] + √[(sec θ + 1)/(sec θ − 1)] = 2 cosec θ, for acute θ. *(5 marks)*
10. **Case study.** A 10 m ladder leans against a vertical wall. Its foot is 5 m from the wall on level ground. (a) Find the angle θ the ladder makes with the ground. (b) How high up the wall does the ladder reach? (c) If the foot is moved so that the ladder makes 45° with the ground, how far is the foot now from the wall? *(4 marks)*

### Answers

1. 2(1/2) + 3(1) − 1/2 = 1 + 3 − 1/2 = **7/2**.
2. A = 60°, so sin A + cos A = √3/2 + 1/2 = **(√3 + 1)/2**.
3. cos A = 8/17; opposite side = √(17² − 8²) = 15, so **sin A = 15/17** and **cot A = 8/15**.
4. Numerator = 3 + 4(1/2) + 3(4/3) + 0 = 3 + 2 + 4 = 9; denominator = 2 + 2 − 3 = 1. Value **9**.
5. A + B = 90° and A − B = 30°, so **A = 60°, B = 30°**.
6. (1 − cos²A) cosec²A = sin²A × (1/sin²A) = 1.
7. LHS = sin²θ/cos²θ − sin²θ = sin²θ (1 − cos²θ)/cos²θ = sin²θ × sin²θ/cos²θ = tan²θ sin²θ = RHS.
8. tan 30° = PQ/QR gives QR = 6√3 cm (about 10.39 cm); sin 30° = PQ/PR gives **PR = 12 cm**. So **QR = 6√3 cm**.
9. Write sec θ = 1/cos θ: (sec θ − 1)/(sec θ + 1) = (1 − cos θ)/(1 + cos θ). LHS = √[(1 − cos θ)/(1 + cos θ)] + √[(1 + cos θ)/(1 − cos θ)] = [(1 − cos θ) + (1 + cos θ)]/√(1 − cos²θ) = 2/sin θ = 2 cosec θ.
10. (a) cos θ = 5/10 = 1/2, so **θ = 60°**. (b) Height = 10 sin 60° = 5√3 ≈ **8.66 m**. (c) Distance = 10 cos 45° = 5√2 ≈ **7.07 m**.
