---
title: Triangles
chapter: 6
summary: Similar figures and similar polygons, the conditions for two triangles to be similar, the Basic Proportionality Theorem (Thales theorem) with its full proof and its converse, the AAA, AA, SSS and SAS similarity criteria with the ideas behind their proofs, the RHS note, and applications such as lamp-post shadows, heights of towers and ratios of medians. NCERT Class 10 Mathematics, Chapter 6, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Mathematics, Class 10, Chapter 6, current rationalised book), in book order:

- ✅ 6.1 Introduction · congruent and similar figures · measuring heights and distances indirectly
- ✅ 6.2 Similar Figures · same shape, not necessarily the same size · congruent figures are similar · similar polygons (two conditions) · scale factor · Activity 1 (shadow of a quadrilateral) · why both conditions are needed (square and rectangle, square and rhombus)
- ✅ 6.3 Similarity of Triangles · equiangular triangles · Activity 2 · Theorem 6.1 (Basic Proportionality Theorem) with proof · Activity 3 · Theorem 6.2 (converse) with proof · Examples 1–3
- ✅ 6.4 Criteria for Similarity of Triangles · notation △ABC ~ △DEF · Activity 4 and Theorem 6.3 (AAA) · AA criterion · Activity 5 and Theorem 6.4 (SSS) · Activity 6 and Theorem 6.5 (SAS) · Examples 4–8 (including the lamp-post shadow)
- ✅ 6.5 Summary · A note to the reader (RHS similarity criterion)
- ✅ All NCERT exercise questions solved (Exercise 6.1, 6.2, 6.3)

> **CBSE 2026-27:** Triangles is part of the **Geometry** unit (Triangles + Circles together carry 15 marks in the board paper). The syllabus asks for: definitions, examples and counter-examples of similar triangles; the **proof of the Basic Proportionality Theorem** (Theorem 6.1, a favourite 3- or 5-mark question); the **converse of BPT stated** (and used); and the **AAA, SSS and SAS criteria stated (without proof)** and applied. The proof ideas for Theorems 6.2–6.5 given below follow the NCERT outlines and are for understanding only. Areas of similar triangles and the Pythagoras theorem were removed from this chapter in the rationalised book and are not tested.

## 6.1 Introduction

In Class 9 you studied **congruent** triangles: two figures are congruent when they have the **same shape and the same size**. In this chapter we study figures that have the **same shape but not necessarily the same size**. Such figures are called **similar**.

Similarity is a powerful tool. Heights and distances that cannot be measured with a tape (the height of a tall tower or a mountain such as Mount Everest, the distance across a river, even distances to faraway objects like the moon) can be found **indirectly** by using similar triangles: we measure a small triangle that we *can* reach, and scale up. The whole idea rests on the properties of similar triangles that this chapter develops.

## 6.2 Similar Figures

**Similar figures** are figures with the same shape, though their sizes may differ.

- All **circles** are similar (whatever their radii).
- All **squares** are similar, and all **equilateral triangles** are similar.
- All **line segments** are similar.
- Two photographs printed from the same negative in different sizes are similar; a map is similar to the region it shows.

**Congruent figures are always similar, but similar figures need not be congruent.** For example, a circle of radius 2 cm and one of radius 5 cm are similar but not congruent.

Two circles, two squares or two equilateral triangles are always similar. But a circle and a square, or an isosceles triangle and an equilateral triangle, are not similar, because their shapes are different. We now make "same shape" precise for polygons.

**Similar polygons.** Two polygons with the **same number of sides** are similar if

1. their **corresponding angles are equal**, and
2. their **corresponding sides are in the same ratio** (are proportional).

The common ratio of corresponding sides is called the **scale factor** (or **representative fraction**, the term used for maps). When an enlarged or reduced copy is drawn, every length is multiplied by the same scale factor, while every angle stays the same.

**Activity 1 (shadow of a quadrilateral).** Hang a bulb from the ceiling and place a table directly under it. Cut a quadrilateral ABCD from cardboard and hold it parallel to the table top between the bulb and the table. Its shadow A′B′C′D′ falls on the table. Each shadow vertex lies on the ray from the bulb through the matching vertex, so the shadow is an enlargement of ABCD. Measure: you will find ∠A = ∠A′, ∠B = ∠B′, ∠C = ∠C′, ∠D = ∠D′ and AB/A′B′ = BC/B′C′ = CD/C′D′ = DA/D′A′. So the quadrilateral and its shadow are similar.

**Both conditions are needed for polygons.** One condition alone is not enough:

- A **square** and a **rectangle** (that is not a square) have all corresponding angles equal (all 90°), but their sides are not in the same ratio. They are **not similar**.
- A **square** and a **rhombus** (that is not a square) have all corresponding sides in the same ratio, but their angles are not equal. They are **not similar**.

## 6.3 Similarity of Triangles

Triangles are the simplest polygons, so the definition above applies: **two triangles are similar if (i) their corresponding angles are equal and (ii) their corresponding sides are in the same ratio.**

If the corresponding angles of two triangles are equal, the triangles are called **equiangular triangles**. A Greek mathematician, **Thales**, gave an important truth about two equiangular triangles: *the ratio of any two corresponding sides in two equiangular triangles is always the same.* It rests on the result now called the **Basic Proportionality Theorem** (also called the **Thales theorem**).

**Activity 2.** Draw any angle XAY. On arm AX mark points P, Q, D, R and B so that AP = PQ = QD = DR = RB (five equal parts). Through B draw any line meeting arm AY at C. Through D draw a line parallel to BC, meeting AC at E. Here AD/DB = 3/2. Measure AE and EC: you will find AE/EC = 3/2 as well. So in △ABC, the line DE parallel to BC divides AB and AC in the **same ratio**. Repeat with other angles and other parallel lines; the result always holds.

### Theorem 6.1 (Basic Proportionality Theorem, BPT)

**If a line is drawn parallel to one side of a triangle to intersect the other two sides in distinct points, the other two sides are divided in the same ratio.**

![BPT proof figure: in triangle ABC, DE is parallel to BC; BE and CD are joined, and the perpendiculars EN to AB and DM to AC are drawn](diagrams/c10-maths/ch06-bpt-proof.svg)

**Given:** In △ABC, a line parallel to side BC meets AB at D and AC at E (DE ∥ BC).

**To prove:** AD/DB = AE/EC.

**Construction:** Join BE and CD. Draw EN ⟂ AB (N on AB) and DM ⟂ AC (M on AC).

**Proof:**

1. Area of a triangle = ½ × base × height. Take EN as the height of △ADE and △BDE (both have their bases AD and DB on line AB):
   ar(ADE) = ½ × AD × EN and ar(BDE) = ½ × DB × EN.
   So ar(ADE)/ar(BDE) = (½ × AD × EN)/(½ × DB × EN) = AD/DB. … (1)
2. Take DM as the height of △ADE and △DEC (bases AE and EC lie on line AC):
   ar(ADE) = ½ × AE × DM and ar(DEC) = ½ × EC × DM.
   So ar(ADE)/ar(DEC) = AE/EC. … (2)
3. △BDE and △DEC stand on the **same base DE** and lie **between the same parallels DE and BC**. Triangles on the same base and between the same parallels have equal areas, so ar(BDE) = ar(DEC). … (3)
4. By (3), the left-hand sides of (1) and (2) are equal, so their right-hand sides are equal too. Hence **AD/DB = AE/EC**. Proved.

**Useful forms of BPT.** Adding 1 to both sides, or turning the ratios upside down, gives the equivalent results (when DE ∥ BC in △ABC):

- AD/DB = AE/EC
- DB/AD = EC/AE
- AD/AB = AE/AC (Example 1 below)
- DB/AB = EC/AC

**Activity 3.** Draw an angle XAY and mark points B₁, B₂, B₃, B₄, B₅ on AX and C₁, C₂, C₃, C₄, C₅ on AY so that AB₁ = B₁B₂ = … = B₄B₅ and AC₁ = C₁C₂ = … = C₄C₅ (the two arms may use different unit lengths). Join B₁C₁ and B₅C₅, then B₂C₂, B₃C₃ and so on. Since AB₁/B₁B₅ = AC₁/C₁C₅ = 1/4, you will observe that B₁C₁ ∥ B₅C₅; likewise B₂C₂ ∥ B₅C₅ (ratio 2/3) and B₃C₃ ∥ B₅C₅ (ratio 3/2). A line that divides two sides of a triangle in the same ratio turns out to be parallel to the third side. This is the converse of BPT.

### Theorem 6.2 (Converse of BPT)

**If a line divides any two sides of a triangle in the same ratio, then the line is parallel to the third side.**

> **CBSE 2026-27:** The converse is only to be **stated and used**. The proof below follows the NCERT outline and is for understanding.

**Given:** In △ABC, a line DE meets AB at D and AC at E with AD/DB = AE/EC.

**To prove:** DE ∥ BC.

**Proof (by contradiction):** Suppose DE is not parallel to BC. Through D draw DE′ ∥ BC, meeting AC at E′. By BPT in △ABC, AD/DB = AE′/E′C. With the given AD/DB = AE/EC, we get AE/EC = AE′/E′C. Adding 1 to both sides: (AE + EC)/EC = (AE′ + E′C)/E′C, that is AC/EC = AC/E′C, so EC = E′C. Both E and E′ are on AC at the same distance from C, so E and E′ coincide. Then DE is the line DE′, which is parallel to BC, contradicting our supposition. Hence **DE ∥ BC**.

**Example 1.** If a line intersects sides AB and AC of a △ABC at D and E respectively and is parallel to BC, prove that AD/AB = AE/AC.

*Solution.* Since DE ∥ BC, by BPT, AD/DB = AE/EC. Invert both sides: DB/AD = EC/AE. Add 1 to both sides: (DB + AD)/AD = (EC + AE)/AE, that is AB/AD = AC/AE. Inverting again, **AD/AB = AE/AC**.

**Example 2.** ABCD is a trapezium with AB ∥ DC. E and F are points on the non-parallel sides AD and BC respectively such that EF is parallel to AB. Show that AE/ED = BF/FC.

*Solution.* Join AC; let it cut EF at G. Since AB ∥ DC and EF ∥ AB, we have EF ∥ DC, so EG ∥ DC and GF ∥ AB.

- In △ADC, EG ∥ DC, so by BPT, AE/ED = AG/GC. … (1)
- In △CAB, GF ∥ AB, so by BPT, CG/GA = CF/FB, which gives AG/GC = BF/FC. … (2)

From (1) and (2), **AE/ED = BF/FC**.

**Example 3.** In a figure, PS/SQ = PT/TR and ∠PST = ∠PRQ, where S is on PQ and T is on PR. Prove that PQR is an isosceles triangle.

*Solution.* Since PS/SQ = PT/TR, by Theorem 6.2, ST ∥ QR. So ∠PST = ∠PQR (corresponding angles). … (1)

Also ∠PST = ∠PRQ (given). … (2)

From (1) and (2), ∠PQR = ∠PRQ. Sides opposite equal angles are equal, so PQ = PR. Hence **△PQR is isosceles**.

## 6.4 Criteria for Similarity of Triangles

Two triangles ABC and DEF are similar if

1. ∠A = ∠D, ∠B = ∠E, ∠C = ∠F, and
2. AB/DE = BC/EF = CA/FD.

We then write **△ABC ~ △DEF** ("triangle ABC is similar to triangle DEF"; the symbol ~ means "is similar to"). The **order of letters matters**: it tells which vertex corresponds to which. Here A ↔ D, B ↔ E and C ↔ F, so AB corresponds to DE, BC to EF and CA to FD. It would be wrong to write △ABC ~ △EDF for the same pair of triangles.

For triangles, we do **not** need to check all six conditions. The following criteria (tests) are enough. They are similar in spirit to the congruence criteria of Class 9.

![The three similarity criteria: AA with angles 60° and 40°, SSS with sides 3, 6, 8 and 4.5, 9, 12, and SAS with sides 2 and 4 and sides 3 and 6 enclosing a 50° angle](diagrams/c10-maths/ch06-similarity-criteria.svg)

**Activity 4.** Draw BC = 3 cm and EF = 5 cm. At B and C construct angles PBC = 60° and QCB = 40°; their arms meet at A. At E and F construct angles of 60° and 40° in the same way; the arms meet at D. Now ∠B = ∠E, ∠C = ∠F and so ∠A = ∠D. Measure the sides: BC/EF = 3/5 = 0.6, and AB/DE and CA/FD also come out about 0.6. Equal angles have forced proportional sides.

### Theorem 6.3 (AAA similarity criterion)

**If in two triangles the corresponding angles are equal, then their corresponding sides are in the same ratio (are proportional), and hence the two triangles are similar.**

*Proof idea (NCERT outline, not for the board exam).* Let ∠A = ∠D, ∠B = ∠E, ∠C = ∠F. Cut DP = AB on DE and DQ = AC on DF and join PQ. Then △ABC ≅ △DPQ (SAS), so ∠B = ∠P. But ∠B = ∠E, so ∠P = ∠E, which makes PQ ∥ EF (equal corresponding angles). By BPT (in the form of Example 1), DP/DE = DQ/DF, that is AB/DE = AC/DF. In the same way AB/DE = BC/EF. So the sides are proportional and △ABC ~ △DEF.

**AA similarity criterion.** If two angles of one triangle are equal to two angles of another, the third angles are also equal (angle sum is 180°). So:

**If two angles of one triangle are respectively equal to two angles of another triangle, then the two triangles are similar.** This **AA** form is the one used most often.

**Activity 5.** Draw △ABC with AB = 3 cm, BC = 6 cm, CA = 8 cm and △DEF with DE = 4.5 cm, EF = 9 cm, FD = 12 cm. Then AB/DE = BC/EF = CA/FD = 2/3. Measure the angles: ∠A = ∠D, ∠B = ∠E, ∠C = ∠F. Proportional sides have forced equal angles.

### Theorem 6.4 (SSS similarity criterion)

**If in two triangles the sides of one triangle are proportional to the sides of the other triangle, then their corresponding angles are equal, and hence the two triangles are similar.**

*Proof idea (not for the board exam).* Let AB/DE = BC/EF = CA/FD (less than 1). Cut DP = AB on DE and DQ = AC on DF. Then DP/DE = DQ/DF, so DP/PE = DQ/QF and, by Theorem 6.2, PQ ∥ EF. Hence ∠P = ∠E and ∠Q = ∠F, and △DPQ ~ △DEF (AAA), giving DP/DE = DQ/DF = PQ/EF. Comparing with the given ratios, PQ/EF = BC/EF, so PQ = BC. Now △ABC ≅ △DPQ (SSS), so ∠A = ∠D, ∠B = ∠P = ∠E, ∠C = ∠Q = ∠F, and △ABC ~ △DEF.

**Activity 6.** Draw △ABC with AB = 2 cm, ∠A = 50°, AC = 4 cm and △DEF with DE = 3 cm, ∠D = 50°, DF = 6 cm. Then AB/DE = AC/DF = 2/3 and the angles between these sides are equal. Measure: ∠B = ∠E and ∠C = ∠F, and BC/EF also equals 2/3. So the triangles are similar.

### Theorem 6.5 (SAS similarity criterion)

**If one angle of a triangle is equal to one angle of the other triangle and the sides including these angles are proportional, then the two triangles are similar.**

*Proof idea (not for the board exam).* Let AB/DE = AC/DF (less than 1) and ∠A = ∠D. Cut DP = AB and DQ = AC. Then DP/DE = DQ/DF, so PQ ∥ EF (Theorem 6.2), and △ABC ≅ △DPQ (SAS). So ∠B = ∠P = ∠E and ∠C = ∠Q = ∠F, and △ABC ~ △DEF (AAA).

> **Remember:** in SAS the equal angle must be the angle **included** between the two proportional sides. If the equal angle is not between them, SAS cannot be used (see Exercise 6.3, Q1 (v)).

**Comparison with congruence.** Congruence (SSS, SAS, ASA, RHS) needs equal sides; similarity needs only **proportional** sides or **equal angles**. Every congruent pair is similar with ratio 1.

**Example 4.** In a figure, segments PS and QR meet at O, with PQ ∥ RS. Prove that △POQ ~ △SOR.

*Solution.* PQ ∥ RS.
- ∠P = ∠S (alternate angles, transversal PS).
- ∠Q = ∠R (alternate angles, transversal QR).
- ∠POQ = ∠SOR (vertically opposite angles).

So **△POQ ~ △SOR** (AAA criterion).

**Example 5.** In △ABC, AB = 3.8 cm, BC = 6 cm, CA = 3√3 cm, ∠A = 80° and ∠B = 60°. In △PQR, RQ = 7.6 cm, QP = 12 cm and PR = 6√3 cm. Find ∠P.

*Solution.* Compare the sides:

AB/RQ = 3.8/7.6 = 1/2, BC/QP = 6/12 = 1/2, CA/PR = 3√3/(6√3) = 1/2.

All three ratios are equal, so △ABC ~ △RQP (SSS), with A ↔ R, B ↔ Q, C ↔ P. Hence ∠C = ∠P.

In △ABC, ∠C = 180° − ∠A − ∠B = 180° − 80° − 60° = 40°. So **∠P = 40°**.

**Example 6.** Two segments AB and CD intersect at O such that OA × OB = OC × OD. Show that ∠A = ∠C and ∠B = ∠D.

*Solution.* OA × OB = OC × OD gives OA/OC = OD/OB. … (1)

In △AOD and △COB: ∠AOD = ∠COB (vertically opposite angles) … (2), and the sides including these angles are proportional by (1). So △AOD ~ △COB (SAS). Corresponding angles are equal, so **∠A = ∠C and ∠D = ∠B**.

**Example 7.** A girl of height 90 cm is walking away from the base of a lamp-post at a speed of 1.2 m/s. The lamp is 3.6 m above the ground. Find the length of her shadow after 4 seconds.

![Lamp-post AB of height 3.6 m, girl CD of height 0.9 m standing 4.8 m from its foot, with her shadow DE of length x](diagrams/c10-maths/ch06-lamp-post-shadow.svg)

*Solution.* Let AB be the lamp-post and CD the girl after 4 s. Distance walked, BD = 1.2 × 4 = 4.8 m. Let her shadow DE = x m. The light ray from A through C reaches the ground at E.

In △ABE and △CDE: ∠B = ∠D = 90° (both stand vertically) and ∠E is common. So △ABE ~ △CDE (AA). Hence

BE/DE = AB/CD, that is (4.8 + x)/x = 3.6/0.9 = 4.

So 4.8 + x = 4x, 3x = 4.8, x = 1.6.

**Her shadow is 1.6 m long.**

**Example 8.** CM and RN are medians of △ABC and △PQR respectively, and △ABC ~ △PQR. Prove that (i) △AMC ~ △PNR, (ii) CM/RN = AB/PQ, (iii) △CMB ~ △RNQ.

*Solution.* Since △ABC ~ △PQR: AB/PQ = BC/QR = CA/RP … (1), and ∠A = ∠P, ∠B = ∠Q, ∠C = ∠R … (2).

M is the midpoint of AB and N of PQ, so AM = MB = AB/2 and PN = NQ = PQ/2, which gives AM/PN = MB/NQ = AB/PQ. … (3)

(i) From (1) and (3), AM/PN = CA/RP, and ∠A = ∠P. So **△AMC ~ △PNR** (SAS).

(ii) From (i), CM/RN = CA/RP, and by (1), CA/RP = AB/PQ. So **CM/RN = AB/PQ**.

(iii) From (1), (ii) and (3): BC/QR = CM/RN = MB/NQ. All three sides of △CMB are proportional to those of △RNQ, so **△CMB ~ △RNQ** (SSS). (SAS with ∠B = ∠Q also works.)

## 6.5 Summary

1. Figures with the same shape but not necessarily the same size are **similar figures**.
2. All congruent figures are similar, but similar figures need not be congruent.
3. Two polygons with the same number of sides are similar if (i) their corresponding angles are equal and (ii) their corresponding sides are in the same ratio.
4. **BPT:** a line drawn parallel to one side of a triangle, meeting the other two sides at distinct points, divides those two sides in the same ratio.
5. **Converse of BPT:** a line dividing two sides of a triangle in the same ratio is parallel to the third side.
6. **AAA:** if the corresponding angles of two triangles are equal, the triangles are similar.
7. **AA:** if two angles of one triangle are equal to two angles of another, the triangles are similar.
8. **SSS:** if the corresponding sides of two triangles are proportional, the triangles are similar.
9. **SAS:** if one angle of a triangle equals one angle of another and the sides including these angles are proportional, the triangles are similar.

> **A note to the reader (RHS similarity criterion):** If, in two right triangles, the hypotenuse and one side of one triangle are proportional to the hypotenuse and one side of the other, the two triangles are similar. NCERT states this without proof and notes that it shortens the proof of Example 2 in Chapter 8 (Trigonometry).

## Key results at a glance

| Result | Condition | Conclusion |
|---|---|---|
| BPT | DE ∥ BC in △ABC | AD/DB = AE/EC, and AD/AB = AE/AC |
| Converse of BPT | AD/DB = AE/EC | DE ∥ BC |
| AA (AAA) | two pairs of angles equal | triangles similar |
| SSS | all three pairs of sides in the same ratio | triangles similar |
| SAS | one angle equal and the sides enclosing it in the same ratio | triangles similar |
| Similar triangles | △ABC ~ △DEF | equal angles A = D, B = E, C = F; AB/DE = BC/EF = CA/FD = ratio of corresponding medians, altitudes, angle bisectors |

## Common mistakes

- **Wrong order of letters.** Write the similarity so that equal angles are in matching positions. If ∠A = ∠Q, ∠B = ∠R, write △ABC ~ △QRP, not △ABC ~ △PQR.
- **Mixing up the ratios in BPT.** AD/DB = AE/EC (part to part) or AD/AB = AE/AC (part to whole). Never AD/DB = AE/AC.
- **Using SAS with a non-included angle.** The equal angle must lie between the two proportional sides.
- **Thinking all rectangles or all rhombuses are similar.** Only squares, equilateral triangles, circles and line segments are "always similar".
- **Forgetting the reason.** In a proof, every equal angle needs its reason: alternate, corresponding, vertically opposite, common, or given.

## NCERT exercise solutions

### Exercise 6.1

**1.** Fill in the blanks using the correct word given in brackets:

(i) All circles are ……. (congruent, similar)

(ii) All squares are ……. (similar, congruent)

(iii) All …… triangles are similar. (isosceles, equilateral)

(iv) Two polygons of the same number of sides are similar, if (a) their corresponding angles are …… and (b) their corresponding sides are ……. (equal, proportional)

(i) All circles are **similar**. (Circles of different radii have the same shape but not the same size, so they are not all congruent.)

(ii) All squares are **similar**.

(iii) All **equilateral** triangles are similar. (Every angle is 60°, so any two equilateral triangles are equiangular. Isosceles triangles can have very different angles.)

(iv) (a) **equal**; (b) **proportional**.

**2.** Give two different examples of a pair of (i) similar figures, (ii) non-similar figures.

(i) Similar figures:
- Two equilateral triangles with sides 3 cm and 7 cm.
- Two squares with sides 2 cm and 5 cm. (Also: two circles of radii 1 cm and 4 cm; a map and the region it represents.)

(ii) Non-similar figures:
- A square of side 3 cm and a rectangle of sides 3 cm and 5 cm (angles equal, sides not proportional).
- A square and a rhombus with angles 60° and 120° (sides proportional, angles not equal). (Also: an isosceles right triangle and an equilateral triangle; a circle and a square.)

**3.** State whether the quadrilaterals in Fig. 6.8 are similar or not. (The figure shows a square PQRS of side 1.5 cm and a rhombus ABCD of side 3 cm whose angles are not right angles.)

The ratio of corresponding sides is 1.5/3 = 1/2 for every pair, so the sides are proportional. But every angle of the square PQRS is 90°, while the angles of the rhombus ABCD are not 90°. So the corresponding angles are not equal. For polygons both conditions are needed. Hence **the two quadrilaterals are not similar**.

### Exercise 6.2

**1.** In Fig. 6.17, DE ∥ BC in △ABC. Find EC in (i) and AD in (ii). (In (i), AD = 1.5 cm, DB = 3 cm and AE = 1 cm. In (ii), DB = 7.2 cm, AE = 1.8 cm and EC = 5.4 cm.)

(i) Since DE ∥ BC, by BPT, AD/DB = AE/EC.

1.5/3 = 1/EC, so EC = (3 × 1)/1.5 = **2 cm**.

(ii) By BPT, AD/DB = AE/EC.

AD/7.2 = 1.8/5.4 = 1/3, so AD = 7.2/3 = **2.4 cm**.

**2.** E and F are points on the sides PQ and PR respectively of a △PQR. For each of the following cases, state whether EF ∥ QR:

(i) PE = 3.9 cm, EQ = 3 cm, PF = 3.6 cm and FR = 2.4 cm

(ii) PE = 4 cm, QE = 4.5 cm, PF = 8 cm and RF = 9 cm

(iii) PQ = 1.28 cm, PR = 2.56 cm, PE = 0.18 cm and PF = 0.36 cm

We use the converse of BPT: EF ∥ QR exactly when PE/EQ = PF/FR.

(i) PE/EQ = 3.9/3 = 1.3 and PF/FR = 3.6/2.4 = 1.5. Since 1.3 ≠ 1.5, **EF is not parallel to QR**. (If EF were parallel to QR, BPT would force the ratios to be equal.)

(ii) PE/EQ = 4/4.5 = 8/9 and PF/FR = 8/9. The ratios are equal, so by the converse of BPT, **EF ∥ QR**.

(iii) EQ = PQ − PE = 1.28 − 0.18 = 1.10 cm and FR = PR − PF = 2.56 − 0.36 = 2.20 cm.

PE/EQ = 0.18/1.10 = 9/55 and PF/FR = 0.36/2.20 = 9/55. The ratios are equal, so **EF ∥ QR**.

(Equivalently PE/PQ = 0.18/1.28 = 9/64 and PF/PR = 0.36/2.56 = 9/64.)

**3.** In Fig. 6.18, ABCD is a quadrilateral with diagonal AC; L is a point on AC, M on AB and N on AD, with LM ∥ CB and LN ∥ CD. Prove that AM/AB = AN/AD.

In △ABC, LM ∥ CB. By BPT (in the form of Example 1), AM/AB = AL/AC. … (1)

In △ADC, LN ∥ CD. By BPT, AN/AD = AL/AC. … (2)

From (1) and (2), **AM/AB = AN/AD**. Proved.

**4.** In Fig. 6.19, D is a point on AB and E on BC of △ABC, F is a point on BE, DE ∥ AC and DF ∥ AE. Prove that BF/FE = BE/EC.

In △ABC, DE ∥ AC. By BPT, BD/DA = BE/EC. … (1)

In △ABE, DF ∥ AE. By BPT, BD/DA = BF/FE. … (2)

From (1) and (2), **BF/FE = BE/EC**. Proved.

**5.** In Fig. 6.20, O is a point inside △PQR joined to P, Q and R; D is on OP, E on PQ and F on PR, with DE ∥ OQ and DF ∥ OR. Show that EF ∥ QR.

In △POQ, DE ∥ OQ. By BPT, PE/EQ = PD/DO. … (1)

In △POR, DF ∥ OR. By BPT, PF/FR = PD/DO. … (2)

From (1) and (2), PE/EQ = PF/FR. So in △PQR, the line EF divides sides PQ and PR in the same ratio. By the converse of BPT, **EF ∥ QR**. Proved.

**6.** In Fig. 6.21, A, B and C are points on OP, OQ and OR respectively (O inside △PQR) such that AB ∥ PQ and AC ∥ PR. Show that BC ∥ QR.

In △OPQ, AB ∥ PQ. By BPT, OA/AP = OB/BQ. … (1)

In △OPR, AC ∥ PR. By BPT, OA/AP = OC/CR. … (2)

From (1) and (2), OB/BQ = OC/CR. So in △OQR, BC divides OQ and OR in the same ratio, and by the converse of BPT, **BC ∥ QR**. Proved.

**7.** Using Theorem 6.1, prove that a line drawn through the mid-point of one side of a triangle parallel to another side bisects the third side. (Recall that you have proved it in Class IX.)

Let D be the midpoint of side AB of △ABC, and let the line through D parallel to BC meet AC at E.

Since DE ∥ BC, by BPT, AD/DB = AE/EC.

D is the midpoint of AB, so AD = DB and AD/DB = 1.

Hence AE/EC = 1, so AE = EC. **E is the midpoint of AC, so the line bisects the third side.** Proved.

**8.** Using Theorem 6.2, prove that the line joining the mid-points of any two sides of a triangle is parallel to the third side. (Recall that you have done it in Class IX.)

Let D and E be the midpoints of sides AB and AC of △ABC. Then AD = DB and AE = EC, so AD/DB = 1 and AE/EC = 1.

Hence AD/DB = AE/EC: the line DE divides AB and AC in the same ratio. By Theorem 6.2 (converse of BPT), **DE ∥ BC**. Proved.

**9.** ABCD is a trapezium in which AB ∥ DC and its diagonals intersect each other at the point O. Show that AO/BO = CO/DO.

*Construction:* Through O draw a line EO ∥ AB (and so ∥ DC), meeting AD at E.

In △ADC, EO ∥ DC. By BPT, AE/ED = AO/OC. … (1)

In △DAB, EO ∥ AB. By BPT, DE/EA = DO/OB, so AE/ED = BO/OD. … (2)

From (1) and (2), AO/OC = BO/OD. Rearranging (interchange the middle terms of the proportion), **AO/BO = CO/DO**. Proved.

**10.** The diagonals of a quadrilateral ABCD intersect each other at the point O such that AO/BO = CO/DO. Show that ABCD is a trapezium.

Given AO/BO = CO/DO, which gives AO/CO = BO/DO. … (1)

*Construction:* Through O draw OE ∥ AB, meeting AD at E.

In △ABD, OE ∥ AB. By BPT, AE/ED = BO/OD. … (2)

From (1) and (2), AE/ED = AO/OC.

So in △ADC, the line EO divides AD and AC in the same ratio. By the converse of BPT, EO ∥ DC.

Now EO ∥ AB and EO ∥ DC, so AB ∥ DC. A quadrilateral with one pair of opposite sides parallel is a trapezium. Hence **ABCD is a trapezium**. Proved.

### Exercise 6.3

**1.** State which pairs of triangles in Fig. 6.34 are similar. Write the similarity criterion used and write the pairs of similar triangles in symbolic form. (The six pairs in the figure are listed below.)

(i) △ABC with ∠A = 60°, ∠B = 80°, ∠C = 40°; △PQR with ∠P = 60°, ∠Q = 80°, ∠R = 40°.

∠A = ∠P, ∠B = ∠Q, ∠C = ∠R. **Similar by AAA: △ABC ~ △PQR.**

(ii) △ABC with AB = 2, BC = 2.5, CA = 3; △PQR with PQ = 6, QR = 4, RP = 5 (all in cm).

Match the shortest with the shortest: AB/QR = 2/4 = 1/2, BC/RP = 2.5/5 = 1/2, CA/PQ = 3/6 = 1/2. All equal, so **similar by SSS: △ABC ~ △QRP.**

(iii) △LMP with MP = 2, LP = 3, LM = 2.7; △DEF with DE = 4, EF = 5, DF = 6 (all in cm).

MP/DE = 2/4 = 0.5, LP/DF = 3/6 = 0.5, but LM/EF = 2.7/5 = 0.54. The ratios are not all equal, so **not similar**.

(iv) △MNL with MN = 2.5, ML = 5, ∠M = 70°; △QPR with QP = 5, QR = 10, ∠Q = 70° (cm).

MN/QP = 2.5/5 = 1/2 and ML/QR = 5/10 = 1/2, and the included angles ∠M = ∠Q = 70°. **Similar by SAS: △MNL ~ △QPR.**

(v) △ABC with AB = 2.5, BC = 3, ∠A = 80°; △DEF with DF = 5, EF = 6, ∠F = 80° (cm).

AB/DF = 2.5/5 = 1/2 and BC/EF = 3/6 = 1/2, but the angle known in △ABC (∠A) is not the angle between AB and BC (that is ∠B). Since the equal angles are not included between the proportional sides, SAS cannot be applied, and nothing else is known. **Not similar** (cannot be concluded similar).

(vi) △DEF with ∠D = 70°, ∠E = 80°; △PQR with ∠Q = 80°, ∠R = 30°.

∠F = 180° − 70° − 80° = 30° and ∠P = 180° − 80° − 30° = 70°. So ∠D = ∠P, ∠E = ∠Q, ∠F = ∠R. **Similar by AAA: △DEF ~ △PQR.**

**2.** In Fig. 6.35, △ODC ~ △OBA, ∠BOC = 125° and ∠CDO = 70°. Find ∠DOC, ∠DCO and ∠OAB. (DB and AC are straight lines through O.)

DOB is a straight line, so ∠DOC + ∠BOC = 180°, giving **∠DOC = 180° − 125° = 55°**.

In △ODC, ∠DCO = 180° − ∠CDO − ∠DOC = 180° − 70° − 55° = **55°**.

Since △ODC ~ △OBA, corresponding angles are equal: ∠OCD = ∠OAB. So **∠OAB = 55°**.

**3.** Diagonals AC and BD of a trapezium ABCD with AB ∥ DC intersect each other at the point O. Using a similarity criterion for two triangles, show that OA/OC = OB/OD.

In △OAB and △OCD:
- ∠OAB = ∠OCD (alternate angles, AB ∥ DC, transversal AC)
- ∠OBA = ∠ODC (alternate angles, AB ∥ DC, transversal BD)
- ∠AOB = ∠COD (vertically opposite angles)

So △OAB ~ △OCD (AAA). Corresponding sides are proportional: OA/OC = OB/OD = AB/CD. Hence **OA/OC = OB/OD**. Proved.

**4.** In Fig. 6.36, QR/QS = QT/PR and ∠1 = ∠2. Show that △PQS ~ △TQR. (In the figure, S lies on QR, P lies on QT, and ∠1 = ∠PQR, ∠2 = ∠PRQ are the base angles of △PQR.)

In △PQR, ∠PQR = ∠PRQ (given ∠1 = ∠2), so PQ = PR (sides opposite equal angles).

Given QR/QS = QT/PR. Replacing PR by PQ: QR/QS = QT/QP, which gives QS/QR = QP/QT. … (1)

In △PQS and △TQR: QP/QT = QS/QR from (1), and ∠PQS = ∠TQR (= ∠1, common angle at Q).

So by SAS, **△PQS ~ △TQR**. Proved.

**5.** S and T are points on sides PR and QR of △PQR such that ∠P = ∠RTS. Show that △RPQ ~ △RTS.

In △RPQ and △RTS:
- ∠RPQ = ∠RTS (given, ∠P = ∠RTS)
- ∠PRQ = ∠TRS (common angle R)

So by AA, **△RPQ ~ △RTS** (R ↔ R, P ↔ T, Q ↔ S). Proved.

**6.** In Fig. 6.37, D is on AB and E is on AC of △ABC. If △ABE ≅ △ACD, show that △ADE ~ △ABC.

Since △ABE ≅ △ACD (CPCT): AB = AC and AE = AD.

So AD/AB = AE/AC (equal numerators over equal denominators). … (1)

In △ADE and △ABC: AD/AB = AE/AC from (1), and ∠DAE = ∠BAC (common angle A).

By SAS, **△ADE ~ △ABC**. Proved.

**7.** In Fig. 6.38, altitudes AD and CE of △ABC intersect each other at the point P (D on BC, E on AB). Show that:

(i) △AEP ~ △CDP (ii) △ABD ~ △CBE (iii) △AEP ~ △ADB (iv) △PDC ~ △BEC

AD ⟂ BC and CE ⟂ AB, so ∠ADB = ∠ADC = 90° and ∠AEC = ∠BEC = 90°.

(i) In △AEP and △CDP: ∠AEP = ∠CDP = 90°, and ∠APE = ∠CPD (vertically opposite). By AA, **△AEP ~ △CDP**.

(ii) In △ABD and △CBE: ∠ADB = ∠CEB = 90°, and ∠ABD = ∠CBE (common angle B). By AA, **△ABD ~ △CBE**.

(iii) In △AEP and △ADB: ∠AEP = ∠ADB = 90°, and ∠PAE = ∠BAD (common angle A). By AA, **△AEP ~ △ADB**.

(iv) In △PDC and △BEC: ∠PDC = ∠BEC = 90°, and ∠PCD = ∠BCE (common angle C). By AA, **△PDC ~ △BEC**.

**8.** E is a point on the side AD produced of a parallelogram ABCD and BE intersects CD at F. Show that △ABE ~ △CFB.

In △ABE and △CFB:
- ∠BAE = ∠FCB, because ∠A = ∠C (opposite angles of a parallelogram).
- ∠AEB = ∠CBF, because AE ∥ BC (AD produced is parallel to BC) and BE is a transversal, so these are alternate angles.

By AA, **△ABE ~ △CFB**. Proved.

**9.** In Fig. 6.39, ABC and AMP are two right triangles, right angled at B and M respectively. Prove that: (i) △ABC ~ △AMP (ii) CA/PA = BC/MP

(i) In △ABC and △AMP: ∠ABC = ∠AMP = 90° (given), and ∠BAC = ∠MAP (common angle A). By AA, **△ABC ~ △AMP**.

(ii) Corresponding sides of similar triangles are proportional, so AB/AM = BC/MP = CA/PA. Hence **CA/PA = BC/MP**. Proved.

**10.** CD and GH are respectively the bisectors of ∠ACB and ∠EGF such that D and H lie on sides AB and FE of △ABC and △EFG respectively. If △ABC ~ △FEG, show that: (i) CD/GH = AC/FG (ii) △DCB ~ △HGE (iii) △DCA ~ △HGF

Since △ABC ~ △FEG: ∠A = ∠F, ∠B = ∠E and ∠ACB = ∠FGE.

Halving the last pair (CD and GH are bisectors): ∠ACD = ∠FGH and ∠DCB = ∠HGE.

(i) In △ACD and △FGH: ∠A = ∠F and ∠ACD = ∠FGH. By AA, △ACD ~ △FGH. So CD/GH = AC/FG. Hence **CD/GH = AC/FG**.

(ii) In △DCB and △HGE: ∠DCB = ∠HGE and ∠DBC = ∠HEG (∠B = ∠E). By AA, **△DCB ~ △HGE**.

(iii) In △DCA and △HGF: ∠DCA = ∠HGF and ∠DAC = ∠HFG (∠A = ∠F). By AA, **△DCA ~ △HGF**. (This is the similarity used in (i).)

**11.** In Fig. 6.40, E is a point on side CB produced of an isosceles triangle ABC with AB = AC. If AD ⟂ BC and EF ⟂ AC, prove that △ABD ~ △ECF.

AB = AC, so ∠ABC = ∠ACB (angles opposite equal sides).

E lies on CB produced, so ray CE is the same as ray CB; and F lies on AC. Hence ∠ECF = ∠BCA = ∠ABC = ∠ABD.

In △ABD and △ECF:
- ∠ABD = ∠ECF (shown above)
- ∠ADB = ∠EFC = 90° (AD ⟂ BC, EF ⟂ AC)

By AA, **△ABD ~ △ECF**. Proved.

**12.** Sides AB and BC and median AD of a triangle ABC are respectively proportional to sides PQ and QR and median PM of △PQR (Fig. 6.41). Show that △ABC ~ △PQR.

Given AB/PQ = BC/QR = AD/PM. … (1)

AD and PM are medians, so BD = BC/2 and QM = QR/2. Hence BD/QM = BC/QR. … (2)

From (1) and (2), AB/PQ = BD/QM = AD/PM. So △ABD ~ △PQM (SSS), and therefore ∠ABD = ∠PQM, that is ∠B = ∠Q.

In △ABC and △PQR: AB/PQ = BC/QR from (1), and the included angles ∠B = ∠Q. By SAS, **△ABC ~ △PQR**. Proved.

**13.** D is a point on the side BC of a triangle ABC such that ∠ADC = ∠BAC. Show that CA² = CB × CD.

In △ADC and △BAC:
- ∠ADC = ∠BAC (given)
- ∠ACD = ∠BCA (common angle C)

By AA, △ADC ~ △BAC (A ↔ B, D ↔ A, C ↔ C). Corresponding sides are proportional: AC/BC = DC/AC = AD/BA.

From CA/CB = CD/CA, cross-multiplying, **CA² = CB × CD**. Proved.

**14.** Sides AB and AC and median AD of a triangle ABC are respectively proportional to sides PQ and PR and median PM of another triangle PQR. Show that △ABC ~ △PQR.

Given AB/PQ = AC/PR = AD/PM. … (1)

*Construction:* Produce AD to E so that DE = AD, and join CE. Produce PM to L so that ML = PM, and join RL.

In △ABD and △ECD: BD = CD (D is the midpoint), AD = ED (construction), ∠ADB = ∠EDC (vertically opposite). So △ABD ≅ △ECD (SAS), giving AB = EC and ∠BAD = ∠CED. … (2)

In the same way, △PQM ≅ △LRM, giving PQ = LR and ∠QPM = ∠RLM. … (3)

Now AE = 2AD and PL = 2PM, so AE/PL = AD/PM. Also EC/LR = AB/PQ by (2) and (3). Using (1):

AC/PR = EC/LR = AE/PL.

So △AEC ~ △PLR (SSS), giving ∠CAE = ∠RPL and ∠CEA = ∠RLP. … (4)

From (2), (3) and (4): ∠BAD = ∠CEA = ∠RLP = ∠QPM. … (5)

Adding (4) and (5): ∠BAD + ∠DAC = ∠QPM + ∠MPR, that is ∠BAC = ∠QPR.

In △ABC and △PQR: AB/PQ = AC/PR from (1), and ∠BAC = ∠QPR. By SAS, **△ABC ~ △PQR**. Proved.

**15.** A vertical pole of length 6 m casts a shadow 4 m long on the ground and at the same time a tower casts a shadow 28 m long. Find the height of the tower.

Let AB = 6 m be the pole with shadow BC = 4 m, and DE = h m the tower with shadow EF = 28 m.

Both stand vertically, so ∠B = ∠E = 90°. The sun's rays at the same time make the same angle with the ground, so ∠C = ∠F. By AA, △ABC ~ △DEF.

So AB/DE = BC/EF, that is 6/h = 4/28.

h = (6 × 28)/4 = 42.

**The height of the tower is 42 m.**

**16.** If AD and PM are medians of triangles ABC and PQR, respectively where △ABC ~ △PQR, prove that AB/PQ = AD/PM.

Since △ABC ~ △PQR: AB/PQ = BC/QR and ∠B = ∠Q. … (1)

D and M are midpoints of BC and QR, so BD = BC/2 and QM = QR/2, which gives BD/QM = BC/QR = AB/PQ. … (2)

In △ABD and △PQM: AB/PQ = BD/QM from (2), and ∠ABD = ∠PQM from (1). By SAS, △ABD ~ △PQM.

Hence AB/PQ = AD/PM. **The ratio of corresponding medians equals the ratio of corresponding sides.** Proved.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** In △ABC, DE ∥ BC with D on AB and E on AC. If AD = x cm, DB = (x − 2) cm, AE = (x + 2) cm and EC = (x − 1) cm, find x.

::: solve
Step: Since DE ∥ BC, use BPT: AD/DB = AE/EC.
Step: Substitute: x/(x − 2) = (x + 2)/(x − 1).
Step: Cross-multiply: x(x − 1) = (x − 2)(x + 2), so x² − x = x² − 4.
Step: The x² terms cancel, leaving −x = −4, so x = 4. Check: 4/2 = 6/3 = 2.
Answer: In △ABC, DE ∥ BC, so by the Basic Proportionality Theorem AD/DB = AE/EC. Substituting, x/(x − 2) = (x + 2)/(x − 1). Cross-multiplying gives x(x − 1) = (x − 2)(x + 2), that is x² − x = x² − 4. Cancelling x² on both sides, −x = −4, so x = 4. Check: AD/DB = 4/2 = 2 and AE/EC = 6/3 = 2, which are equal. Hence x = 4, so AD = 4 cm, DB = 2 cm, AE = 6 cm and EC = 3 cm.
:::

**Q2.** In △ABC, D and E are points on AB and AC with AD = 6 cm, DB = 9 cm, AE = 4 cm and EC = 6 cm. Show that DE ∥ BC. If BC = 20 cm, find DE.

::: solve
Step: Compare the ratios: AD/DB = 6/9 = 2/3 and AE/EC = 4/6 = 2/3.
Step: Equal ratios, so by the converse of BPT, DE ∥ BC.
Step: Then ∠ADE = ∠ABC (corresponding angles) and ∠A is common, so △ADE ~ △ABC by AA.
Step: DE/BC = AD/AB = 6/15 = 2/5, so DE = (2/5) × 20 = 8 cm.
Answer: Here AD/DB = 6/9 = 2/3 and AE/EC = 4/6 = 2/3. Since DE divides AB and AC in the same ratio, DE ∥ BC by the converse of the Basic Proportionality Theorem. Now in △ADE and △ABC, ∠ADE = ∠ABC (corresponding angles, DE ∥ BC) and ∠DAE = ∠BAC (common), so △ADE ~ △ABC by AA. Therefore DE/BC = AD/AB = 6/(6 + 9) = 2/5. Hence DE = (2/5) × 20 = 8 cm.
:::

### Long answer question (5 marks)

**Q3.** State and prove the Basic Proportionality Theorem. Using it, find AE if, in △ABC, DE ∥ BC with D on AB and E on AC, AD/DB = 3/5 and AC = 5.6 cm.

::: solve
Step: Statement: a line parallel to one side of a triangle, meeting the other two sides at distinct points, divides them in the same ratio.
Step: Draw the figure; write Given (DE ∥ BC), To prove (AD/DB = AE/EC) and Construction (join BE, CD; draw EN ⟂ AB, DM ⟂ AC).
Step: Express ar(ADE)/ar(BDE) = AD/DB using height EN, and ar(ADE)/ar(DEC) = AE/EC using height DM.
Step: ar(BDE) = ar(DEC): same base DE, between the same parallels DE and BC. So AD/DB = AE/EC.
Step: Numerical part: AE/EC = 3/5, so AE is 3 parts out of 8 of AC: AE = (3/8) × 5.6 = 2.1 cm.
Answer: Statement: If a line is drawn parallel to one side of a triangle to intersect the other two sides in distinct points, the other two sides are divided in the same ratio. Given: in △ABC, DE ∥ BC, with D on AB and E on AC. To prove: AD/DB = AE/EC. Construction: join BE and CD, and draw EN ⟂ AB and DM ⟂ AC.
Answer: Proof: Using EN as the height, ar(ADE) = ½ × AD × EN and ar(BDE) = ½ × DB × EN, so ar(ADE)/ar(BDE) = AD/DB. Using DM as the height, ar(ADE) = ½ × AE × DM and ar(DEC) = ½ × EC × DM, so ar(ADE)/ar(DEC) = AE/EC. Now △BDE and △DEC lie on the same base DE and between the same parallels DE and BC, so ar(BDE) = ar(DEC). Hence the two ratios are equal, and AD/DB = AE/EC. This proves the theorem.
Answer: Application: since DE ∥ BC, by BPT, AE/EC = AD/DB = 3/5. So if AE = 3k, then EC = 5k and AC = 8k = 5.6 cm, which gives k = 0.7 cm. Therefore AE = 3 × 0.7 = 2.1 cm (and EC = 3.5 cm). The answer is AE = 2.1 cm.
:::

## Practice questions

1. (1 mark) △ABC ~ △DEF with ∠A = 47° and ∠E = 63°. Find ∠C.
2. (1 mark) Are any two rectangles always similar? Give a reason.
3. (2 marks) In △PQR, S is on PQ and T on PR with ST ∥ QR. If PS = 3 cm, SQ = 4.5 cm and PT = 2.4 cm, find TR.
4. (2 marks) △ABC ~ △PQR with AB = 4 cm, BC = 6 cm, CA = 5 cm and PQ = 6 cm. Find QR and RP.
5. (3 marks) In △ABC, right-angled at B, BD ⟂ AC with D on AC. Prove that △ADB ~ △ABC and hence that AB² = AD × AC.
6. (3 marks) In △ABC, DE ∥ BC with D on AB and E on AC. AD = 2.4 cm, AE = 3.2 cm, DE = 2 cm and BC = 5 cm. Find BD and CE.
7. (3 marks) ABCD is a trapezium with AB ∥ DC, AB = 12 cm and DC = 8 cm. Its diagonals meet at O. If AC = 15 cm, find OA and OC.
8. (5 marks) State and prove the converse of the Basic Proportionality Theorem (use BPT in your proof).
9. (5 marks) A lamp is fixed 4.8 m above the ground on a pole. A man 1.6 m tall walks away from the foot of the pole at 1.5 m/s. Find the length of his shadow after 4 seconds, and the distance of the tip of his shadow from the foot of the pole.
10. (Case-based, 4 marks) At 4 p.m. on a sunny day, a student 1.5 m tall casts a shadow 2 m long on level ground. At the same moment the school flagpole casts a shadow 12 m long, and a tree 10.5 m tall also stands nearby.
    (i) Why are the triangles formed by the student, the flagpole and their shadows similar? Name the criterion. (1)
    (ii) Find the height of the flagpole. (1)
    (iii) Find the length of the tree's shadow at that moment. (2)

### Answers

1. ∠B = ∠E = 63° and ∠A = 47°, so ∠C = 180° − 47° − 63° = **70°**.
2. **No.** All angles are 90°, but the sides need not be proportional; for example, rectangles 2 cm × 3 cm and 2 cm × 5 cm have ratios 2/2 = 1 and 3/5, which differ.
3. By BPT, PS/SQ = PT/TR, so 3/4.5 = 2.4/TR and TR = (2.4 × 4.5)/3 = **3.6 cm**.
4. Scale factor PQ/AB = 6/4 = 1.5. QR = 1.5 × 6 = **9 cm** and RP = 1.5 × 5 = **7.5 cm**.
5. In △ADB and △ABC: ∠ADB = ∠ABC = 90° and ∠A is common, so △ADB ~ △ABC (AA). Hence AD/AB = AB/AC, so **AB² = AD × AC**.
6. DE ∥ BC gives △ADE ~ △ABC (AA), so AD/AB = AE/AC = DE/BC = 2/5. AB = 2.4 × 5/2 = 6 cm, so **BD = 6 − 2.4 = 3.6 cm**; AC = 3.2 × 5/2 = 8 cm, so **CE = 8 − 3.2 = 4.8 cm**.
7. △OAB ~ △OCD (AA, alternate angles), so OA/OC = AB/CD = 12/8 = 3/2. With OA + OC = 15: **OA = 9 cm, OC = 6 cm**.
8. Statement: if a line divides two sides of a triangle in the same ratio, it is parallel to the third side. Proof: let AD/DB = AE/EC in △ABC. If DE is not parallel to BC, draw DE′ ∥ BC meeting AC at E′. By BPT, AD/DB = AE′/E′C, so AE/EC = AE′/E′C. Adding 1: AC/EC = AC/E′C, so EC = E′C and E, E′ coincide. Hence DE ∥ BC.
9. Distance walked = 1.5 × 4 = 6 m. Let the shadow be x m. By similar triangles (AA), (6 + x)/x = 4.8/1.6 = 3, so 6 + x = 3x and **x = 3 m**. The tip of the shadow is 6 + 3 = **9 m** from the foot of the pole.
10. (i) Both the student and the flagpole are vertical (right angle with the ground) and the sun's rays make the same angle with the ground at the same moment, so the triangles are similar by the **AA criterion**. (ii) h/1.5 = 12/2, so h = 1.5 × 6 = **9 m**. (iii) Shadow/height is 2/1.5 = 4/3 for every object at that moment, so the tree's shadow = 10.5 × 4/3 = **14 m**.
