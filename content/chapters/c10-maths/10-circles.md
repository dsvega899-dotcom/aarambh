---
title: Circles
chapter: 10
summary: Tangents to a circle — the three ways a line can lie with respect to a circle (non-intersecting, secant, tangent), the tangent as the limiting case of a secant, the theorem that the tangent is perpendicular to the radius at the point of contact, the number of tangents from a point inside, on and outside a circle, the theorem that the two tangents from an external point are equal (with its remarks), three solved examples and both exercises with full proofs. NCERT Class 10 Mathematics, Chapter 10, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Mathematics, Class 10, Chapter 10, current rationalised book), in book order:

- ✅ 10.1 Introduction · circle, chord, segment, sector, arc (from Class IX) · Fig. 10.1: non-intersecting line, secant, tangent · Fig. 10.2 (pulley over a well)
- ✅ 10.2 Tangent to a Circle · Activity 1 (rotating wire) · Activity 2 (lines parallel to a secant) · tangent as a special case of a secant · point of contact · origin of the word "tangent" · rolling wheel · Theorem 10.1 with proof · Remarks 1 and 2 (one tangent at each point; normal)
- ✅ Exercise 10.1 (Questions 1–4)
- ✅ 10.3 Number of Tangents from a Point on a Circle · Activity 3 · Cases 1, 2, 3 · length of a tangent · Theorem 10.2 with proof · Remarks 1 and 2 (Pythagoras proof; centre on the angle bisector) · Examples 1–3 (with the Pythagoras note in Example 3)
- ✅ 10.4 Summary
- ✅ All NCERT exercise questions solved (Exercise 10.1, 10.2)

> **CBSE 2026-27:** Circles is in the **Geometry unit (15 marks, together with Triangles)**. The syllabus asks for tangents to a circle at the point of contact and the **proofs of exactly two theorems**: (1) the tangent at any point of a circle is perpendicular to the radius through the point of contact, and (2) the lengths of the tangents drawn from an external point to a circle are equal. Both proofs are asked very often in the board exam, usually for 3 marks, and they are used again and again in the riders (Exercise 10.2).

## 10.1 Introduction

From Class IX, recall that a **circle** is the set of all points in a plane that are at a fixed distance (the **radius**) from a fixed point (the **centre**). We have also met a **chord** (a segment joining two points of the circle), a **segment** of a circle (the region between a chord and an arc), a **sector** (the region between two radii and an arc) and an **arc** (a piece of the circle).

Now take a circle and a line **PQ** in the same plane. There are exactly three possibilities:

1. **Non-intersecting line:** PQ and the circle have **no common point**.
2. **Secant:** PQ meets the circle in **two points** A and B. A line that cuts a circle in two points is called a **secant**.
3. **Tangent:** PQ and the circle have **exactly one common point** A. Such a line is called a **tangent** to the circle.

A line cannot meet a circle in more than two points, so there is no fourth case.

![Three circles with centre O: in the first the line PQ misses the circle, in the second PQ cuts it at A and B (a secant), in the third PQ touches it at A only (a tangent)](diagrams/c10-maths/ch10-line-circle-positions.svg)

An everyday picture: when a rope runs over a **pulley** above a well, the straight part of the rope leaving the wheel touches the circular rim at just one point, like a tangent (the pulley and rope seen from the side, NCERT Fig. 10.2).

In this chapter we study the tangent and its properties.

## 10.2 Tangent to a Circle

**Definition.** A **tangent** to a circle is a line that intersects the circle at **only one point**. The common point of the tangent and the circle is called the **point of contact** (the tangent is said to **touch** the circle there).

The word *tangent* comes from the Latin *tangere*, "to touch"; it was introduced by the Danish mathematician Thomas Fineke in 1583.

### Activity 1: how many tangents at a point?

Take a circular wire and attach a straight wire AB at a point P of it so that AB can rotate about P in the plane of the circle.

- In most positions, the straight wire cuts the circular wire at P and at one more point (say Q₁, Q₂ …); in those positions AB is a **secant**.
- In **exactly one** position, AB meets the circular wire **only at P**; in that position AB is the **tangent at P**.
- Turning AB away from that position in either direction makes it cut the circle again.

So **at a point of a circle there is one and only one tangent.**

### Activity 2: tangents parallel to a secant

Draw a circle and a secant PQ. Draw lines parallel to PQ on both sides of it. The chord cut off on each parallel line becomes **shorter and shorter** as we move away from PQ. On each side there is one parallel line for which the chord shrinks to a **single point** (its two end points come together). That line is a tangent.

So:

- there are exactly **two tangents parallel to a given secant** (one on each side), and no more;
- **a tangent is a special case of a secant**, in which the two end points of the corresponding chord **coincide**.

### Rolling wheel

When a cycle wheel rolls on a straight road, the road is a tangent to the rim at the point where the wheel touches it, and the spoke (radius) through that point is always **perpendicular** to the road. This suggests the first theorem.

### Theorem 10.1

**The tangent at any point of a circle is perpendicular to the radius through the point of contact.**

![Circle with centre O and tangent XY at P; OP is a radius at right angles to XY; Q is another point of XY and OQ cuts the circle at R, so OQ is longer than OP](diagrams/c10-maths/ch10-tangent-radius.svg)

**Given:** A circle with centre O and a tangent XY to it at the point P.

**To prove:** OP ⟂ XY.

**Proof.** Take any point Q on XY other than P, and join OQ.

1. Q must lie **outside** the circle. (If Q were on the circle, XY would meet the circle at two points P and Q; if Q were inside, the line XY would cut the circle at two points. In both cases XY would be a secant, not a tangent.)
2. So OQ cuts the circle at a point R between O and Q, and OQ = OR + RQ, hence **OQ > OR**.
3. But OR = OP (radii of the same circle). So **OQ > OP**.
4. This is true for **every** point Q of XY other than P. Hence OP is the **shortest** of all the segments joining O to the points of XY.
5. Of all the segments from a point to a line, the shortest one is the **perpendicular**. Therefore **OP ⟂ XY**. ∎

**Remarks.**

1. By this theorem, **at any point of a circle there is one and only one tangent**: it is the line through that point perpendicular to the radius there.
2. The line containing the radius through the point of contact is sometimes called the **normal** to the circle at that point.

> **Exercise 10.1** comes at this point in the NCERT book (after Theorem 10.1). All its questions are solved in the "NCERT exercise solutions" part at the end of these notes.

## 10.3 Number of Tangents from a Point on a Circle

### Activity 3

Draw a circle on paper and take a point P in each of three positions. Try to draw tangents through P.

- **Case 1: P inside the circle.** Every line through P cuts the circle at two points, so every line is a secant. **No tangent** can be drawn through a point inside a circle.
- **Case 2: P on the circle.** There is **exactly one** tangent through P (by Theorem 10.1 and Remark 1).
- **Case 3: P outside the circle.** There are **exactly two** tangents through P, touching the circle at two points (say T₁ and T₂).

| Position of the point | Number of tangents through it |
|---|---|
| Inside the circle | 0 |
| On the circle | 1 |
| Outside the circle | 2 |

### Length of a tangent

If P is outside a circle and the tangent from P touches the circle at T, then the segment **PT** is called **the tangent from P** and its length PT is called **the length of the tangent** from P to the circle.

### Theorem 10.2

**The lengths of the tangents drawn from an external point to a circle are equal.**

![Circle with centre O and an external point P; the tangents PQ and PR touch the circle at Q and R; the radii OQ and OR make right angles with the tangents and OP is joined](diagrams/c10-maths/ch10-two-tangents.svg)

**Given:** A circle with centre O, a point P outside it, and two tangents PQ and PR to the circle from P, touching it at Q and R.

**To prove:** PQ = PR.

**Proof.** Join OP, OQ and OR.

1. ∠OQP = ∠ORP = 90° (the tangent at any point is perpendicular to the radius through the point of contact, Theorem 10.1).
2. In right triangles OQP and ORP: OQ = OR (radii of the same circle) and OP = OP (common hypotenuse).
3. So △OQP ≅ △ORP (RHS congruence rule).
4. Hence **PQ = PR** (corresponding parts of congruent triangles, CPCT). ∎

**Remarks.**

1. **Proof by Pythagoras theorem.** In right △OQP, PQ² = OP² − OQ². In right △ORP, PR² = OP² − OR². Since OQ = OR, PQ² = PR², so PQ = PR.
2. **The centre lies on the bisector of the angle between the two tangents.** From the same congruence, ∠OPQ = ∠OPR, so OP bisects ∠QPR. (Also ∠POQ = ∠POR, so OP bisects ∠QOR.)

### Solved examples

**Example 1.** Prove that in two concentric circles, the chord of the larger circle which touches the smaller circle is bisected at the point of contact.

*Solution.* Let C₁ (larger) and C₂ (smaller) be two circles with the same centre O, and let AB be a chord of C₁ that touches C₂ at P. We must prove AP = BP.

Join OP. AB is a tangent to C₂ at P and OP is the radius of C₂ through P, so by Theorem 10.1, **OP ⟂ AB**.

Now AB is a chord of C₁ and OP is the perpendicular from its centre O to this chord. The perpendicular from the centre of a circle to a chord bisects the chord (Class IX). Hence **AP = BP**. ∎

**Example 2.** Two tangents TP and TQ are drawn to a circle with centre O from an external point T. Prove that ∠PTQ = 2∠OPQ.

*Solution.* Let ∠PTQ = θ.

By Theorem 10.2, TP = TQ, so △TPQ is isosceles and ∠TPQ = ∠TQP.

In △TPQ, ∠TPQ + ∠TQP + θ = 180°, so ∠TPQ = ½(180° − θ) = 90° − θ/2.

By Theorem 10.1, ∠OPT = 90°. So

∠OPQ = ∠OPT − ∠TPQ = 90° − (90° − θ/2) = θ/2 = ½∠PTQ.

Hence **∠PTQ = 2∠OPQ**. ∎

**Example 3.** PQ is a chord of length 8 cm of a circle of radius 5 cm. The tangents at P and Q meet at a point T. Find the length TP.

![Circle with centre O, chord PQ of length 8 cm, tangents at P and Q meeting at T; OT cuts PQ at right angles at R, with PR = 4, OR = 3 and OP = 5](diagrams/c10-maths/ch10-example-3.svg)

*Solution.* Join OT; let it cut PQ at R.

**Step 1: OT ⟂ PQ and R is the midpoint of PQ.** TP = TQ (Theorem 10.2), so △TPQ is isosceles, and TO bisects ∠PTQ (Remark 2). In an isosceles triangle the bisector of the vertex angle is the perpendicular bisector of the base. So OT ⟂ PQ and PR = RQ = 4 cm.

**Step 2: OR.** In right △ORP, OR = √(OP² − PR²) = √(5² − 4²) = √(25 − 16) = √9 = 3 cm.

**Step 3: similar triangles.** ∠TPO = 90° (Theorem 10.1), so ∠TPR + ∠RPO = 90°. In right △TRP, ∠TPR + ∠PTR = 90°. Therefore ∠RPO = ∠PTR.

So right triangles TRP and PRO are similar by AA similarity (∠TRP = ∠PRO = 90° and ∠PTR = ∠RPO).

Hence TP/PO = RP/RO, that is TP/5 = 4/3, so **TP = 20/3 cm** (= 6⅔ cm).

**Note (another method, by Pythagoras).** Let TP = x and TR = y.

In right △TRP: x² = y² + 16. … (1)

In right △OPT: TP² + OP² = OT², so x² + 25 = (y + 3)². … (2)

Subtracting (1) from (2): 25 = (y + 3)² − y² − 16 = 6y + 9 − 16, so 6y = 32 and y = 16/3.

Then x² = (16/3)² + 16 = 256/9 + 144/9 = 400/9, so x = 20/3. Again **TP = 20/3 cm**.

## 10.4 Summary

- A **tangent** to a circle is a line that meets the circle in exactly one point (the point of contact).
- The tangent at any point of a circle is **perpendicular to the radius** through the point of contact.
- The **lengths of the two tangents** drawn from an external point to a circle are **equal**.

## Key facts

| Fact | Use it to |
|---|---|
| Radius ⟂ tangent at the point of contact | get a 90° angle and use Pythagoras or angle sums |
| Two tangents from an external point are equal | get isosceles triangles and equal segments |
| OP bisects the angle between the two tangents from P | get equal angles at P (and at O) |
| ∠APB + ∠AOB = 180° (tangents PA, PB, centre O) | angle between tangents from the angle at the centre |
| Quadrilateral circumscribing a circle: AB + CD = AD + BC | find a missing side |
| Tangent length from a point at distance d from the centre of a circle of radius r = √(d² − r²) | all length calculations |

## Common mistakes

- Writing "tangent ⟂ chord" instead of "tangent ⟂ radius at the point of contact".
- In the proof of Theorem 10.2, forgetting to give the reason for the right angles (Theorem 10.1) or using SAS instead of **RHS**.
- Saying the tangent is "a line that touches the circle at two points" (that is a secant).
- Adding instead of subtracting squares: the tangent length is √(d² − r²), not √(d² + r²).

## NCERT exercise solutions

### Exercise 10.1

**1.** How many tangents can a circle have?

*Solution.* At every point of a circle there is exactly one tangent, and a circle has infinitely many points. So **a circle can have infinitely many tangents**.

**2.** Fill in the blanks:

- (i) A tangent to a circle intersects it in ______ point(s).
- (ii) A line intersecting a circle in two points is called a ______.
- (iii) A circle can have ______ parallel tangents at the most.
- (iv) The common point of a tangent to a circle and the circle is called ______.

*Solution.*

- (i) **one**
- (ii) **secant**
- (iii) **two** (the tangents at the two ends of a diameter)
- (iv) **point of contact**

**3.** A tangent PQ at a point P of a circle of radius 5 cm meets a line through the centre O at a point Q so that OQ = 12 cm. The length PQ is: (A) 12 cm (B) 13 cm (C) 8.5 cm (D) √119 cm.

*Solution.* OP ⟂ PQ (Theorem 10.1), so △OPQ is right-angled at P.

PQ² = OQ² − OP² = 12² − 5² = 144 − 25 = 119, so PQ = √119 cm (about 10.91 cm).

**Answer: (D) √119 cm.**

**4.** Draw a circle and two lines parallel to a given line such that one is a tangent and the other a secant to the circle.

*Solution (steps of construction).*

1. Draw a circle with centre O and any radius, say 3 cm, and draw any line l.
2. Through O draw a line perpendicular to l; let it meet the circle at A and B (so AB is a diameter perpendicular to l).
3. At A, draw the line m perpendicular to OA. Since m ⟂ OA and l ⟂ OA, **m ∥ l**. The line m is perpendicular to the radius OA at its end A on the circle, so **m is the tangent at A** (Remark 1 of Theorem 10.1).
4. Take any point C on OA between O and A (for example the centre O itself) and draw through it a line n perpendicular to OA. Then **n ∥ l**, and since C is inside the circle, n cuts the circle at two points: **n is a secant**.

So m (tangent) and n (secant) are the required lines parallel to l. (The tangent at B is a second tangent parallel to l.)

### Exercise 10.2

In Questions 1 to 3, choose the correct option and give a justification.

**1.** From a point Q, the length of the tangent to a circle is 24 cm and the distance of Q from the centre is 25 cm. The radius of the circle is: (A) 7 cm (B) 12 cm (C) 15 cm (D) 24.5 cm.

*Solution.* Let the tangent from Q touch the circle at P, with centre O. OP ⟂ PQ, so

OP² = OQ² − PQ² = 25² − 24² = 625 − 576 = 49, so OP = 7 cm.

**Answer: (A) 7 cm.**

**2.** In the figure, TP and TQ are the two tangents to a circle with centre O such that ∠POQ = 110°. Then ∠PTQ is equal to: (A) 60° (B) 70° (C) 80° (D) 90°.

*Solution.* ∠OPT = ∠OQT = 90° (Theorem 10.1). The angles of quadrilateral OPTQ add up to 360°:

∠PTQ = 360° − 90° − 90° − 110° = 70°.

**Answer: (B) 70°.**

**3.** If tangents PA and PB from a point P to a circle with centre O are inclined to each other at an angle of 80°, then ∠POA is equal to: (A) 50° (B) 60° (C) 70° (D) 80°.

*Solution.* OP bisects ∠APB (Remark 2 of Theorem 10.2), so ∠OPA = 80° ÷ 2 = 40°. In △OAP, ∠OAP = 90° (Theorem 10.1), so

∠POA = 180° − 90° − 40° = 50°.

**Answer: (A) 50°.**

**4.** Prove that the tangents drawn at the ends of a diameter of a circle are parallel.

*Solution.* Let AB be a diameter of a circle with centre O, and let l and m be the tangents at A and B.

By Theorem 10.1, OA ⟂ l and OB ⟂ m. Since O lies on AB, this means AB ⟂ l at A and AB ⟂ m at B. So the transversal AB makes an angle of 90° with l at A and an angle of 90° with m at B.

These two right angles are alternate angles made by the transversal AB with the lines l and m, and they are equal. Hence **l ∥ m**. (Two lines perpendicular to the same line are parallel.) ∎

**5.** Prove that the perpendicular at the point of contact to the tangent to a circle passes through the centre.

*Solution.* Let AB be the tangent to a circle with centre O at the point P, and let PQ be the line through P perpendicular to AB. We must show that PQ passes through O.

Suppose PQ does not pass through O. Join OP. By Theorem 10.1, OP ⟂ AB. Then there would be **two different lines**, PQ and PO, through the same point P, both perpendicular to AB. This is impossible: through a point on a line, only one perpendicular can be drawn to that line.

So PQ and PO are the same line, that is, **the perpendicular at P to the tangent passes through the centre O**. ∎

**6.** The length of a tangent from a point A at a distance of 5 cm from the centre of a circle is 4 cm. Find the radius of the circle.

*Solution.* Let the tangent from A touch the circle at P, with centre O. OA = 5 cm, AP = 4 cm, and OP ⟂ AP.

OP² = OA² − AP² = 25 − 16 = 9, so OP = 3.

**The radius is 3 cm.**

**7.** Two concentric circles have radii 5 cm and 3 cm. Find the length of the chord of the larger circle which touches the smaller circle.

*Solution.* Let O be the common centre and AB the chord of the larger circle touching the smaller circle at P. OP = 3 cm (smaller radius), OA = 5 cm (larger radius), and OP ⟂ AB (Theorem 10.1). By Example 1, P is the midpoint of AB.

In right △OPA, AP = √(OA² − OP²) = √(25 − 9) = √16 = 4 cm.

AB = 2 × AP = 8 cm.

**The chord is 8 cm long.**

**8.** A quadrilateral ABCD is drawn to circumscribe a circle. Prove that AB + CD = AD + BC.

*Solution.* Let the circle touch AB, BC, CD and DA at P, Q, R and S respectively.

Tangents from an external point are equal (Theorem 10.2), so

AP = AS (from A), BP = BQ (from B), CR = CQ (from C), DR = DS (from D).

Adding these four equalities:

AP + BP + CR + DR = AS + BQ + CQ + DS

(AP + PB) + (CR + RD) = (AS + SD) + (BQ + QC)

**AB + CD = AD + BC.** ∎

**9.** XY and X′Y′ are two parallel tangents to a circle with centre O, and another tangent AB, with point of contact C, meets XY at A and X′Y′ at B. Prove that ∠AOB = 90°.

*Solution.* Let XY touch the circle at P and X′Y′ touch it at Q. Join OP, OC, OQ.

**In △OPA and △OCA:** OP = OC (radii), OA = OA (common), AP = AC (tangents from A). So △OPA ≅ △OCA (SSS), and ∠OAP = ∠OAC. Hence ∠OAC = ½∠PAB. … (1)

**Similarly** △OQB ≅ △OCB, so ∠OBC = ½∠QBA. … (2)

Since XY ∥ X′Y′ and AB is a transversal, the co-interior angles on the same side add up to 180°: ∠PAB + ∠QBA = 180°. … (3)

From (1), (2) and (3): ∠OAB + ∠OBA = ½(∠PAB + ∠QBA) = ½ × 180° = 90°.

In △AOB, ∠AOB = 180° − (∠OAB + ∠OBA) = 180° − 90° = **90°**. ∎

**10.** Prove that the angle between the two tangents drawn from an external point to a circle is supplementary to the angle subtended by the line segment joining the points of contact at the centre.

*Solution.* Let PA and PB be the tangents from an external point P to a circle with centre O, touching it at A and B. We must prove ∠APB + ∠AOB = 180°.

By Theorem 10.1, ∠OAP = 90° and ∠OBP = 90°.

The four angles of quadrilateral OAPB add up to 360°:

∠OAP + ∠APB + ∠PBO + ∠BOA = 360°

90° + ∠APB + 90° + ∠AOB = 360°

**∠APB + ∠AOB = 180°.** So the two angles are supplementary. ∎

**11.** Prove that the parallelogram circumscribing a circle is a rhombus.

*Solution.* Let ABCD be a parallelogram whose sides AB, BC, CD, DA touch a circle at P, Q, R, S.

As in Question 8 (using equal tangents from A, B, C, D): AB + CD = AD + BC. … (1)

In a parallelogram, opposite sides are equal: AB = CD and AD = BC. Putting these in (1):

2AB = 2BC, so AB = BC.

So AB = BC = CD = DA: all four sides are equal. A parallelogram with all sides equal is a **rhombus**. ∎

**12.** A triangle ABC is drawn to circumscribe a circle of radius 4 cm such that the segments BD and DC into which BC is divided by the point of contact D are of lengths 8 cm and 6 cm respectively. Find the sides AB and AC.

*Solution.* Let the circle (centre O, radius 4 cm) touch BC at D, CA at E and AB at F.

Tangents from the same point are equal:

BF = BD = 8 cm, CE = CD = 6 cm, and let AF = AE = x cm.

So AB = x + 8, AC = x + 6, BC = 8 + 6 = 14 cm.

**Area by Heron's formula.** Semi-perimeter s = [(x + 8) + (x + 6) + 14]/2 = (2x + 28)/2 = x + 14.

s − a = (x + 14) − 14 = x, s − b = (x + 14) − (x + 6) = 8, s − c = (x + 14) − (x + 8) = 6.

Area of △ABC = √[(x + 14) × x × 8 × 6] = √[48x(x + 14)].

**Area using the incircle.** Join OA, OB, OC. The radii OD, OE, OF are perpendicular to the sides (Theorem 10.1), so

Area = ar(OBC) + ar(OCA) + ar(OAB) = ½ × 4 × (BC + CA + AB) = 2 × (2x + 28) = 4(x + 14).

**Equating:** √[48x(x + 14)] = 4(x + 14). Squaring: 48x(x + 14) = 16(x + 14)².

Divide both sides by 16(x + 14) (which is not zero): 3x = x + 14, so 2x = 14 and x = 7.

AB = 7 + 8 = 15 cm, AC = 7 + 6 = 13 cm.

*Check:* sides 15, 13, 14; s = 21; area = √(21 × 7 × 6 × 8) = √7056 = 84 cm², and 4 × 21 = 84 cm². ✓

**AB = 15 cm and AC = 13 cm.**

**13.** Prove that opposite sides of a quadrilateral circumscribing a circle subtend supplementary angles at the centre of the circle.

*Solution.* Let ABCD circumscribe a circle with centre O, touching AB, BC, CD, DA at P, Q, R, S. Join OA, OB, OC, OD, OP, OQ, OR, OS. We must prove ∠AOB + ∠COD = 180° and ∠BOC + ∠AOD = 180°.

**Equal angles at O.** In △OAP and △OAS: OP = OS (radii), AP = AS (tangents from A), OA common. So △OAP ≅ △OAS (SSS) and ∠AOP = ∠AOS. Call each of them ∠1.

In the same way:

- ∠BOP = ∠BOQ (from △OBP ≅ △OBQ); call each ∠2,
- ∠COQ = ∠COR (from △OCQ ≅ △OCR); call each ∠3,
- ∠DOR = ∠DOS (from △ODR ≅ △ODS); call each ∠4.

**Angles round O.** The eight angles at O together make a complete turn:

2∠1 + 2∠2 + 2∠3 + 2∠4 = 360°, so ∠1 + ∠2 + ∠3 + ∠4 = 180°.

Now ∠AOB = ∠AOP + ∠POB = ∠1 + ∠2, and ∠COD = ∠COR + ∠ROD = ∠3 + ∠4.

So **∠AOB + ∠COD = ∠1 + ∠2 + ∠3 + ∠4 = 180°**.

Similarly ∠BOC = ∠2 + ∠3 and ∠AOD = ∠4 + ∠1, so **∠BOC + ∠AOD = 180°**.

Hence the opposite sides subtend supplementary angles at the centre. ∎

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** From a point P which is 13 cm from the centre O of a circle of radius 5 cm, the tangents PA and PB are drawn. Find the length of each tangent and the area of the quadrilateral OAPB.

::: solve
Step: OA ⟂ PA (tangent ⟂ radius), so △OAP is right-angled at A.
Step: PA = √(OP² − OA²) = √(169 − 25) = √144 = 12 cm; PB = PA = 12 cm (equal tangents).
Step: OP divides OAPB into two congruent right triangles OAP and OBP (RHS).
Step: Area = 2 × ½ × 5 × 12 = 60 cm².
Answer: Since the tangent is perpendicular to the radius at the point of contact, ∠OAP = 90°. By Pythagoras theorem, PA² = OP² − OA² = 13² − 5² = 169 − 25 = 144, so PA = 12 cm, and PB = PA = 12 cm because the tangents from an external point are equal. The triangles OAP and OBP are congruent by RHS, so the area of OAPB = 2 × ar(OAP) = 2 × ½ × 5 × 12 = 60 cm².
:::

**Q2.** Prove that the tangents drawn at the ends of a chord of a circle make equal angles with the chord.

::: solve
Step: Let PQ be a chord of a circle with centre O and let the tangents at P and Q meet at T.
Step: TP = TQ, because tangents drawn from an external point are equal (Theorem 10.2).
Step: In △TPQ, angles opposite equal sides are equal, so ∠TPQ = ∠TQP.
Step: These are exactly the angles the two tangents make with the chord PQ.
Answer: Let PQ be a chord of a circle with centre O and let the tangents at P and Q meet at the point T. Since TP and TQ are the tangents drawn from the external point T, TP = TQ by the theorem on equal tangents. So triangle TPQ is isosceles, and the angles opposite the equal sides are equal: ∠TPQ = ∠TQP. These are the angles made by the tangents with the chord, so the tangents at the ends of a chord make equal angles with it. (If the tangents are parallel, PQ is a diameter and both angles are 90°.)
:::

### Long answer question (5 marks)

**Q3.** A circle is inscribed in △ABC, touching BC, CA and AB at D, E and F. (a) Prove that AF = s − BC, where s is the semi-perimeter of the triangle. (b) If AB = 12 cm, BC = 8 cm and CA = 10 cm, find AF, BD and CE.

::: solve
Step: Equal tangents: AF = AE = x, BF = BD = y, CD = CE = z.
Step: Then AB = x + y, BC = y + z, CA = z + x, so the perimeter 2s = 2(x + y + z) and s = x + y + z.
Step: AF = x = (x + y + z) − (y + z) = s − BC; similarly BD = s − CA and CE = s − AB.
Step: For AB = 12, BC = 8, CA = 10: s = 30/2 = 15 cm.
Step: AF = 15 − 8 = 7 cm, BD = 15 − 10 = 5 cm, CE = 15 − 12 = 3 cm.
Answer: Let the incircle touch BC at D, CA at E and AB at F. The two tangents drawn to a circle from an external point are equal in length. Applying this at each vertex, AF = AE, BF = BD and CD = CE. Let AF = AE = x, BF = BD = y and CD = CE = z. Then the sides of the triangle are AB = AF + FB = x + y, BC = BD + DC = y + z and CA = CE + EA = z + x.
Answer: The perimeter is AB + BC + CA = 2(x + y + z), so the semi-perimeter is s = x + y + z. Therefore AF = x = (x + y + z) − (y + z) = s − BC, which proves part (a). In exactly the same way BD = y = s − CA and CE = z = s − AB. So the tangent length from each vertex equals the semi-perimeter minus the opposite side.
Answer: For part (b), AB = 12 cm, BC = 8 cm and CA = 10 cm, so s = (12 + 8 + 10)/2 = 15 cm. Hence AF = s − BC = 15 − 8 = 7 cm, BD = s − CA = 15 − 10 = 5 cm and CE = s − AB = 15 − 12 = 3 cm. Check: AF + FB = 7 + 5 = 12 = AB, BD + DC = 5 + 3 = 8 = BC and CE + EA = 3 + 7 = 10 = CA, so the answers agree with all three sides.
:::

## Practice questions

1. (1 mark) How many tangents can be drawn to a circle from a point inside it?
2. (1 mark) What is the angle between a tangent to a circle and the radius through the point of contact?
3. (1 mark) The tangents PA and PB from P to a circle with centre O are inclined to each other at 60°. Find ∠AOB.
4. (2 marks) Find the length of the tangent drawn to a circle of radius 8 cm from a point 17 cm away from its centre.
5. (2 marks) Two concentric circles have radii 13 cm and 5 cm. Find the length of the chord of the larger circle that touches the smaller circle.
6. (3 marks) A quadrilateral ABCD circumscribes a circle. If AB = 6 cm, BC = 7 cm and CD = 4 cm, find AD, giving reasons.
7. (3 marks) TP and TQ are tangents from T to a circle with centre O, and ∠PTQ = 70°. Find ∠TPQ and ∠OPQ.
8. (3 marks) Prove that the centre of a circle lies on the bisector of the angle formed by the two tangents drawn to it from an external point.
9. (5 marks) State and prove the theorem on the lengths of tangents from an external point. Using it, prove that if a circle touches the side BC of △ABC at P and the sides AB and AC produced at Q and R, then AQ = ½(perimeter of △ABC).
10. (Case-based, 4 marks) A circular park has centre O and radius 20 m. A straight footpath touches the park boundary at T, and a lamp post L stands on this path 21 m from T. (i) What is ∠OTL, and why? (ii) Find the distance OL of the lamp post from the centre. (iii) A second straight path from L touches the boundary at T′. How long is LT′? (iv) Find the area of the quadrilateral OTLT′.

### Answers

1. **None (0)**: every line through an interior point is a secant.
2. **90°** (Theorem 10.1).
3. ∠AOB = 180° − 60° = **120°** (the angle between the tangents and the angle at the centre are supplementary).
4. Tangent = √(17² − 8²) = √(289 − 64) = √225 = **15 cm**.
5. Half-chord = √(13² − 5²) = √(169 − 25) = √144 = 12 cm, so chord = **24 cm** (the chord is bisected at the point of contact).
6. For a circumscribed quadrilateral, AB + CD = AD + BC (equal tangents from each vertex). 6 + 4 = AD + 7, so **AD = 3 cm**.
7. TP = TQ, so ∠TPQ = ∠TQP = (180° − 70°)/2 = **55°**. ∠OPT = 90°, so ∠OPQ = 90° − 55° = **35°** (= ½ × 70°, as in Example 2).
8. Let PA and PB be the tangents from P, touching at A and B, with centre O. In △OAP and △OBP: OA = OB (radii), OP common, ∠OAP = ∠OBP = 90°. So the triangles are congruent (RHS), and ∠OPA = ∠OPB. Hence OP bisects ∠APB, so **O lies on the bisector**.
9. Theorem and proof: as Theorem 10.2 (join OP, OQ, OR; right angles at Q and R; RHS congruence; CPCT). Rider: tangents from A give AQ = AR; from B give BQ = BP; from C give CP = CR. Perimeter = AB + BC + CA = AB + (BP + PC) + CA = (AB + BQ) + (CR + CA) = AQ + AR = 2AQ. So **AQ = ½ × perimeter**.
10. (i) **∠OTL = 90°**, because the tangent (the path) is perpendicular to the radius OT at the point of contact. (ii) OL = √(20² + 21²) = √(400 + 441) = √841 = **29 m**. (iii) LT′ = LT = **21 m** (tangents from an external point are equal). (iv) OTLT′ is made of two congruent right triangles: area = 2 × ½ × 20 × 21 = **420 m²**.
