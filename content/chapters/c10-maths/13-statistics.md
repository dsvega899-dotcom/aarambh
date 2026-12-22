---
title: Statistics
chapter: 13
summary: Mean, mode and median of grouped data: class marks, the direct, assumed-mean and step-deviation methods for the mean, the modal class and the mode formula, cumulative frequency (less than and more than types), the median class and the median formula, finding missing frequencies, choosing the right measure and the empirical relation 3 Median = Mode + 2 Mean. NCERT Class 10 Mathematics, Chapter 13, section by section, with every exercise solved.
---
## Chapter coverage

Every part of the NCERT chapter (Mathematics, Class 10, Chapter 13, current rationalised book), in book order:

- ✅ 13.1 Introduction · recap of mean, median and mode of ungrouped data · what this chapter adds (grouped data, cumulative frequency)
- ✅ 13.2 Mean of Grouped Data · Example 1 (marks of 30 students, ungrouped and then grouped) · class mark · direct method · Activity 1 · assumed mean method · step-deviation method · Example 2 (female teachers, all three methods) · Remark on choosing a method · Activity 2 · Example 3 (wickets of 45 bowlers, unequal classes)
- ✅ 13.3 Mode of Grouped Data · Example 4 (wickets in 10 matches, ungrouped) · modal class and the mode formula · Example 5 (family size) · Activity 3 · Example 6 (mode of the marks data, compared with the mean) · Remarks 1 and 2 · remark on unequal class sizes
- ✅ 13.4 Median of Grouped Data · median of ungrouped data (n odd, n even) · cumulative frequency table and its Remark · less than and more than cumulative frequency tables · median class and the median formula · median of the marks of 53 students · Example 7 (heights of 51 girls) · Example 8 (finding x and y when the median is 525) · choosing among mean, median and mode · Remarks: empirical relation, unequal class sizes
- ✅ 13.5 Summary · A Note to the Reader
- ✅ All NCERT exercise questions solved (Exercise 13.1, 13.2, 13.3)

> **CBSE 2026-27:** Statistics is part of the unit "Statistics and Probability" (11 marks in the recent CBSE scheme; check the 2026-27 syllabus PDF for the final marks split). The syllabus lists: mean, median and mode of grouped data, with bimodal situations to be avoided. So every question you meet will have one clear modal class. Drawing ogives (cumulative frequency curves) is not in the rationalised book as a topic; the curve shown in 13.4 below is only to help you see what the median formula does.

## 13.1 Introduction

In Class IX you met three **measures of central tendency** for **ungrouped data** (a plain list of observations, or a table of values with their frequencies):

- **Mean** = (sum of all observations) ÷ (number of observations). If the values x₁, x₂, …, xₙ occur with frequencies f₁, f₂, …, fₙ, then mean = (f₁x₁ + f₂x₂ + … + fₙxₙ) ÷ (f₁ + f₂ + … + fₙ).
- **Median** = the middle value when the observations are arranged in order.
- **Mode** = the observation that occurs most often.

Real data sets are often large, so we put them into **classes** (class intervals) such as 10–25, 25–40, …, and record only how many observations fall in each class. This is **grouped data**. Once the data is grouped, the individual values are lost, so we need new methods to estimate the mean, median and mode. This chapter gives those methods, and also introduces **cumulative frequency**, which is the key to the median.

## 13.2 Mean of Grouped Data

**Mean of ungrouped data with frequencies.** If x₁, x₂, …, xₙ have frequencies f₁, f₂, …, fₙ, the mean is

x̄ = (f₁x₁ + f₂x₂ + … + fₙxₙ) ÷ (f₁ + f₂ + … + fₙ), written briefly as **x̄ = Σfᵢxᵢ ÷ Σfᵢ**,

where Σ (sigma) means "add up for i = 1 to n".

**Example 1.** The marks (out of 100) of 30 students of Class X in a mathematics paper are given below. Find the mean marks.

| Marks xᵢ | Number of students fᵢ | fᵢxᵢ |
|---|---|---|
| 10 | 1 | 10 |
| 20 | 1 | 20 |
| 36 | 3 | 108 |
| 40 | 4 | 160 |
| 50 | 3 | 150 |
| 56 | 2 | 112 |
| 60 | 4 | 240 |
| 70 | 4 | 280 |
| 72 | 1 | 72 |
| 80 | 1 | 80 |
| 88 | 2 | 176 |
| 92 | 3 | 276 |
| 95 | 1 | 95 |
| **Total** | **Σfᵢ = 30** | **1779** |

*Solution.* Multiply each mark by the number of students who got it, and add.

Mean = Σfᵢxᵢ ÷ Σfᵢ = 1779 ÷ 30 = **59.3 marks**.

**The same data, grouped.** Now put these marks into classes of width 15, starting at 10. A mark equal to an upper limit is counted in the next class (for example, 40 goes in 40–55, not in 25–40). We get:

| Class interval | Number of students |
|---|---|
| 10–25 | 2 |
| 25–40 | 3 |
| 40–55 | 7 |
| 55–70 | 6 |
| 70–85 | 6 |
| 85–100 | 6 |
| **Total** | **Σfᵢ = 30** |

(10 and 20 fall in 10–25; the three 36s in 25–40; the four 40s and three 50s in 40–55; the two 56s and four 60s in 55–70; the four 70s, one 72 and one 80 in 70–85; the two 88s, three 92s and one 95 in 85–100.)

**Class mark.** Inside a class we no longer know the actual values, so we assume that every observation of a class is centred at the **mid-point** of the class. This mid-point is called the **class mark**:

**Class mark = (upper class limit + lower class limit) ÷ 2**

For 10–25 the class mark is (10 + 25) ÷ 2 = 17.5; for 25–40 it is 32.5, and so on.

### Direct method

Take the class marks as xᵢ and the class frequencies as fᵢ, and use x̄ = Σfᵢxᵢ ÷ Σfᵢ.

| Class interval | Number of students fᵢ | Class mark xᵢ | fᵢxᵢ |
|---|---|---|---|
| 10–25 | 2 | 17.5 | 35 |
| 25–40 | 3 | 32.5 | 97.5 |
| 40–55 | 7 | 47.5 | 332.5 |
| 55–70 | 6 | 62.5 | 375 |
| 70–85 | 6 | 77.5 | 465 |
| 85–100 | 6 | 92.5 | 555 |
| **Total** | **Σfᵢ = 30** |  | **1860** |

Mean = 1860 ÷ 30 = **62**.

This is the mean of the grouped data. It differs from the exact mean 59.3 found from the raw marks because, on grouping, we pretended that every student in a class scored exactly the class mark. The grouped mean is an **estimate**.

### Assumed mean method

When the numbers xᵢ and fᵢ are large, the products fᵢxᵢ become tedious. We can shrink the numbers:

1. Choose one class mark, usually one near the middle of the table, as the **assumed mean a**.
2. Find the **deviation** of each class mark from it: **dᵢ = xᵢ − a**.
3. Find fᵢdᵢ for each class and add.

Why it works: since xᵢ = a + dᵢ, we get Σfᵢxᵢ = aΣfᵢ + Σfᵢdᵢ. Dividing by Σfᵢ,

**x̄ = a + (Σfᵢdᵢ ÷ Σfᵢ)**, that is, x̄ = a + d̄, where d̄ is the mean of the deviations.

For the marks data take a = 47.5:

| Class interval | Number of students fᵢ | Class mark xᵢ | dᵢ = xᵢ − 47.5 | fᵢdᵢ |
|---|---|---|---|---|
| 10–25 | 2 | 17.5 | −30 | −60 |
| 25–40 | 3 | 32.5 | −15 | −45 |
| 40–55 | 7 | 47.5 | 0 | 0 |
| 55–70 | 6 | 62.5 | 15 | 90 |
| 70–85 | 6 | 77.5 | 30 | 180 |
| 85–100 | 6 | 92.5 | 45 | 270 |
| **Total** | **Σfᵢ = 30** |  |  | **435** |

x̄ = 47.5 + 435 ÷ 30 = 47.5 + 14.5 = **62**, the same as before.

**Activity 1.** Using the same table, find the mean again taking a = 17.5, then 32.5, 62.5, 77.5 and 92.5 in turn. Every choice gives 62: the mean does **not** depend on which value is taken as a. (For example, with a = 17.5 the deviations are 0, 15, 30, 45, 60, 75, Σfᵢdᵢ = 1335, and 17.5 + 1335 ÷ 30 = 17.5 + 44.5 = 62.)

### Step-deviation method

In the table above, every deviation dᵢ (−30, −15, 0, 15, 30, 45) is a multiple of the class size 15. Dividing each by h = 15 gives small whole numbers:

**uᵢ = (xᵢ − a) ÷ h**

Since dᵢ = huᵢ, we get Σfᵢdᵢ = hΣfᵢuᵢ, so

**x̄ = a + h × (Σfᵢuᵢ ÷ Σfᵢ)**, that is, x̄ = a + hū.

| Class interval | Number of students fᵢ | Class mark xᵢ | dᵢ = xᵢ − 47.5 | uᵢ = (xᵢ − 47.5)/15 | fᵢuᵢ |
|---|---|---|---|---|---|
| 10–25 | 2 | 17.5 | −30 | −2 | −4 |
| 25–40 | 3 | 32.5 | −15 | −1 | −3 |
| 40–55 | 7 | 47.5 | 0 | 0 | 0 |
| 55–70 | 6 | 62.5 | 15 | 1 | 6 |
| 70–85 | 6 | 77.5 | 30 | 2 | 12 |
| 85–100 | 6 | 92.5 | 45 | 3 | 18 |
| **Total** | **Σfᵢ = 30** |  |  |  | **29** |

x̄ = 47.5 + 15 × (29 ÷ 30) = 47.5 + 14.5 = **62**.

**Points to note.**

- All three methods give the **same** mean. The assumed mean and step-deviation methods are only shortcuts of the direct method.
- x̄ = a + hū holds for **any** non-zero a and h, as long as uᵢ = (xᵢ − a) ÷ h.
- The step-deviation method is handy when all the deviations have a common factor.

**Example 2.** The table gives the percentage of female teachers in the rural primary schools of different States and Union Territories. Find the mean percentage of female teachers by all three methods.

| Percentage of female teachers | Number of States/U.T. |
|---|---|
| 15–25 | 6 |
| 25–35 | 11 |
| 35–45 | 7 |
| 45–55 | 4 |
| 55–65 | 4 |
| 65–75 | 2 |
| 75–85 | 1 |
| **Total** | **Σfᵢ = 35** |

*Solution.* Class marks: (15 + 25) ÷ 2 = 20, then 30, 40, …, 80. Take a = 50 and h = 10.

| Percentage | Frequency fᵢ | Class mark xᵢ | fᵢxᵢ | dᵢ = xᵢ − 50 | fᵢdᵢ | uᵢ = (xᵢ − 50)/10 | fᵢuᵢ |
|---|---|---|---|---|---|---|---|
| 15–25 | 6 | 20 | 120 | −30 | −180 | −3 | −18 |
| 25–35 | 11 | 30 | 330 | −20 | −220 | −2 | −22 |
| 35–45 | 7 | 40 | 280 | −10 | −70 | −1 | −7 |
| 45–55 | 4 | 50 | 200 | 0 | 0 | 0 | 0 |
| 55–65 | 4 | 60 | 240 | 10 | 40 | 1 | 4 |
| 65–75 | 2 | 70 | 140 | 20 | 40 | 2 | 4 |
| 75–85 | 1 | 80 | 80 | 30 | 30 | 3 | 3 |
| **Total** | **Σfᵢ = 35** |  | **1390** |  | **−360** |  | **−36** |

- Direct method: x̄ = Σfᵢxᵢ ÷ Σfᵢ = 1390 ÷ 35 = **39.71** (to two decimal places).
- Assumed mean method: x̄ = a + Σfᵢdᵢ ÷ Σfᵢ = 50 + (−360) ÷ 35 = 50 − 10.29 = **39.71**.
- Step-deviation method: x̄ = a + h × Σfᵢuᵢ ÷ Σfᵢ = 50 + 10 × (−36 ÷ 35) = 50 − 10.29 = **39.71**.

So the mean percentage of female teachers in rural primary schools is about **39.71%**.

**Remark (choosing a method).** All three methods give the same answer, so choose by convenience. If the xᵢ and fᵢ are small, the direct method is fine. If they are large, use the assumed mean or the step-deviation method. If the class sizes are unequal but the deviations still share a common factor, the step-deviation method can still be used with h equal to that common factor.

**Activity 2.** In groups, collect real data (for example, the marks of your class in a test, the maximum daily temperature of your town for a month, or the heights of your classmates), make a grouped frequency table with suitable classes, and find the mean by whichever method suits the numbers.

**Example 3.** The table gives the number of wickets taken by 45 bowlers in one-day international cricket. Find the mean number of wickets by a suitable method. What does the mean tell us?

| Number of wickets | Number of bowlers |
|---|---|
| 20–60 | 7 |
| 60–100 | 5 |
| 100–150 | 16 |
| 150–250 | 12 |
| 250–350 | 2 |
| 350–450 | 3 |
| **Total** | **Σfᵢ = 45** |

*Solution.* The classes are of unequal size (40, 40, 50, 100, 100, 100) and the class marks are large, so use the step-deviation method. Take a = 200. The deviations −160, −120, −75, 0, 100, 200 are all divisible by 5; NCERT takes h = 20 (this gives one decimal value of u, −3.75, which is fine).

| Number of wickets | Number of bowlers fᵢ | Class mark xᵢ | dᵢ = xᵢ − 200 | uᵢ = (xᵢ − 200)/20 | fᵢuᵢ |
|---|---|---|---|---|---|
| 20–60 | 7 | 40 | −160 | −8 | −56 |
| 60–100 | 5 | 80 | −120 | −6 | −30 |
| 100–150 | 16 | 125 | −75 | −3.75 | −60 |
| 150–250 | 12 | 200 | 0 | 0 | 0 |
| 250–350 | 2 | 300 | 100 | 5 | 10 |
| 350–450 | 3 | 400 | 200 | 10 | 30 |
| **Total** | **Σfᵢ = 45** |  |  |  | **−106** |

x̄ = 200 + 20 × (−106 ÷ 45) = 200 − 47.11 = **152.89**.

So, on average, these 45 bowlers took about **152.89 wickets** each in one-day cricket.

## 13.3 Mode of Grouped Data

The **mode** is the value that occurs most often, that is, the observation with the **maximum frequency**. A data set may have more than one mode; this chapter (and the CBSE syllabus) uses only data with a single mode.

**Example 4.** A bowler took the following wickets in 10 matches: 2, 6, 4, 5, 0, 2, 1, 3, 2, 3. Find the mode.

*Solution.* Count how often each value occurs.

| Wickets | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| Number of matches | 1 | 1 | 3 | 2 | 1 | 1 | 1 |

The bowler took 2 wickets in the largest number of matches (3), so the **mode is 2**.

### Mode of grouped data

With grouped data we cannot see which single value is most common. We can only see which **class** has the highest frequency. This class is the **modal class**, and the mode lies somewhere inside it. It is estimated by the formula

**Mode = l + [(f₁ − f₀) ÷ (2f₁ − f₀ − f₂)] × h**

where

- l = lower limit of the modal class,
- h = size of the class interval (all classes are assumed to be of equal size),
- f₁ = frequency of the modal class,
- f₀ = frequency of the class just **before** the modal class,
- f₂ = frequency of the class just **after** the modal class.

The formula pulls the mode towards the neighbour with the larger frequency: if f₀ is bigger than f₂, the mode lies in the left part of the modal class, and the other way round.

**Example 5.** A survey of 20 households gave the following family sizes. Find the mode.

| Family size | Number of families |
|---|---|
| 1–3 | 7 |
| 3–5 | 8 |
| 5–7 | 2 |
| 7–9 | 2 |
| 9–11 | 1 |
| **Total** | **Σfᵢ = 20** |

*Solution.* The highest frequency is 8, so the modal class is **3–5**.

l = 3, h = 2, f₁ = 8, f₀ = 7, f₂ = 2.

Mode = 3 + [(8 − 7) ÷ (16 − 7 − 2)] × 2 = 3 + (1/7) × 2 = 3 + 2/7 = **3.286** (approx.)

So the most common family size is about 3.286 members.

**Activity 3.** For the data you collected in Activity 2, find the mode and compare it with the mean you found. Say in words what each one tells you.

**Example 6.** The marks of 30 students in a mathematics paper of 100 marks are as in Example 1 (grouped). Find the mode, and compare and interpret it with the mean.

| Class interval | Number of students |
|---|---|
| 10–25 | 2 |
| 25–40 | 3 |
| 40–55 | 7 |
| 55–70 | 6 |
| 70–85 | 6 |
| 85–100 | 6 |
| **Total** | **Σfᵢ = 30** |

*Solution.* The highest frequency is 7, so the modal class is **40–55**.

l = 40, h = 15, f₁ = 7, f₀ = 3, f₂ = 6.

Mode = 40 + [(7 − 3) ÷ (14 − 3 − 6)] × 15 = 40 + (4/5) × 15 = 40 + 12 = **52**.

The mean (Example 1) was 62. So the largest number of students scored around **52**, while the **average** score was **62**.

![Histogram of the marks of Example 6. The red lines join the top corners of the modal bar to the tops of its neighbours; they cross above 52, the value the mode formula gives](diagrams/c10-maths/ch13-mode-histogram.svg)

**Remarks.**

1. Here the mode is less than the mean. In other data it may be equal to or greater than the mean.
2. Which one we need depends on the question: the mean tells us the average marks of all the students, while the mode tells us the marks around which most students are concentrated.

**Remark (unequal classes).** The mode of grouped data with unequal class sizes can also be found, but that method is not part of this chapter. Use the formula only when the classes are of equal size.

## 13.4 Median of Grouped Data

**Median of ungrouped data (recap).** Arrange the n observations in ascending order.

- If n is **odd**, the median is the **((n + 1)/2)th** observation.
- If n is **even**, the median is the mean of the **(n/2)th** and **((n/2) + 1)th** observations.

When the data comes as values with frequencies, a running total of the frequencies tells us where each observation sits. For example, take the marks (out of 50) of 100 students: 20 marks (6 students), 29 (28), 28 (24), 33 (15), 42 (2), 38 (4), 43 (1), 25 (20). Arranged in ascending order, with running totals:

| Marks | Number of students | Cumulative frequency |
|---|---|---|
| 20 | 6 | 6 |
| 25 | 20 | 26 |
| 28 | 24 | 50 |
| 29 | 28 | 78 |
| 33 | 15 | 93 |
| 38 | 4 | 97 |
| 42 | 2 | 99 |
| 43 | 1 | 100 |
| **Total** | **Σfᵢ = 100** |  |

The running total is called the **cumulative frequency**. Here n = 100 is even, so the median is the mean of the 50th and 51st observations. The first 26 observations are 25 or less; observations 27 to 50 are 28; observations 51 to 78 are 29. So the 50th observation is 28 and the 51st is 29.

Median = (28 + 29) ÷ 2 = **28.5**.

**Remark.** A table like this, with a column of running totals, is a **cumulative frequency table**. It shows at a glance how many observations lie at or below each value; here, 50 students scored less than 28.5 marks and 50 scored more.

### Cumulative frequency of grouped data

Consider the marks (out of 100) of 53 students:

| Marks | Number of students |
|---|---|
| 0–10 | 5 |
| 10–20 | 3 |
| 20–30 | 4 |
| 30–40 | 3 |
| 40–50 | 3 |
| 50–60 | 4 |
| 60–70 | 7 |
| 70–80 | 9 |
| 80–90 | 7 |
| 90–100 | 8 |
| **Total** | **Σfᵢ = 53** |

From this we can ask "how many students scored **less than** 10, less than 20, …?" and also "how many scored **10 or more**, 20 or more, …?"

**Less than type cumulative frequency distribution**

| Marks obtained | Number of students (cumulative frequency) |
|---|---|
| Less than 10 | 5 |
| Less than 20 | 5 + 3 = 8 |
| Less than 30 | 8 + 4 = 12 |
| Less than 40 | 12 + 3 = 15 |
| Less than 50 | 15 + 3 = 18 |
| Less than 60 | 18 + 4 = 22 |
| Less than 70 | 22 + 7 = 29 |
| Less than 80 | 29 + 9 = 38 |
| Less than 90 | 38 + 7 = 45 |
| Less than 100 | 45 + 8 = 53 |

Here 10, 20, …, 100 are the **upper limits** of the classes.

**More than type cumulative frequency distribution**

| Marks obtained | Number of students (cumulative frequency) |
|---|---|
| More than or equal to 0 | 53 |
| More than or equal to 10 | 53 − 5 = 48 |
| More than or equal to 20 | 48 − 3 = 45 |
| More than or equal to 30 | 45 − 4 = 41 |
| More than or equal to 40 | 41 − 3 = 38 |
| More than or equal to 50 | 38 − 3 = 35 |
| More than or equal to 60 | 35 − 4 = 31 |
| More than or equal to 70 | 31 − 7 = 24 |
| More than or equal to 80 | 24 − 9 = 15 |
| More than or equal to 90 | 15 − 7 = 8 |

Here 0, 10, …, 90 are the **lower limits** of the classes.

### Median class and the median formula

For the median we use the less than cumulative frequency (cf) written next to each class:

| Marks | Number of students f | Cumulative frequency |
|---|---|---|
| 0–10 | 5 | 5 |
| 10–20 | 3 | 8 |
| 20–30 | 4 | 12 |
| 30–40 | 3 | 15 |
| 40–50 | 3 | 18 |
| 50–60 | 4 | 22 |
| 60–70 | 7 | 29 |
| 70–80 | 9 | 38 |
| 80–90 | 7 | 45 |
| 90–100 | 8 | 53 |
| **Total** | **Σfᵢ = 53** |  |

1. Find n = Σfᵢ and n/2. Here n = 53, so n/2 = 26.5.
2. The **median class** is the class whose cumulative frequency is **greater than (and nearest to) n/2**. The cf column reads 5, 8, 12, 15, 18, 22, 29, …; the first value above 26.5 is 29, so the median class is **60–70**.
3. Use the formula

**Median = l + [(n/2 − cf) ÷ f] × h**

where

- l = lower limit of the median class,
- n = number of observations,
- cf = cumulative frequency of the class **before** the median class,
- f = frequency of the median class,
- h = class size (classes assumed equal).

For the marks: l = 60, cf = 22, f = 7, h = 10.

Median = 60 + [(26.5 − 22) ÷ 7] × 10 = 60 + 45/7 = 60 + 6.43 = **66.4** (approx.)

So about half the students scored less than 66.4 marks and the other half scored more.

The formula simply assumes that the 7 students of the median class are spread evenly across 60–70: we need 4.5 more students after the first 22, which is 4.5/7 of the way through the class.

![Less-than cumulative frequency of the 53 students: the straight piece from (60, 22) to (70, 29) reaches the height n/2 = 26.5 at about 66.4 marks, which is exactly what the median formula computes](diagrams/c10-maths/ch13-median-cumulative.svg)

**Example 7.** A survey of the heights (in cm) of 51 girls of Class X gave the following data. Find the median height.

| Height (in cm) | Number of girls |
|---|---|
| Less than 140 | 4 |
| Less than 145 | 11 |
| Less than 150 | 29 |
| Less than 155 | 40 |
| Less than 160 | 46 |
| Less than 165 | 51 |

*Solution.* First convert the cumulative counts into class frequencies by subtracting each count from the next. Below 140 there are 4 girls; in 140–145 there are 11 − 4 = 7; in 145–150, 29 − 11 = 18; in 150–155, 40 − 29 = 11; in 155–160, 46 − 40 = 6; in 160–165, 51 − 46 = 5.

| Height (in cm) | Number of girls f | Cumulative frequency |
|---|---|---|
| Below 140 | 4 | 4 |
| 140–145 | 7 | 11 |
| 145–150 | 18 | 29 |
| 150–155 | 11 | 40 |
| 155–160 | 6 | 46 |
| 160–165 | 5 | 51 |
| **Total** | **Σfᵢ = 51** |  |

n = 51, so n/2 = 25.5. The first cumulative frequency above 25.5 is 29, so the median class is **145–150**.

l = 145, cf = 11, f = 18, h = 5.

Median = 145 + [(25.5 − 11) ÷ 18] × 5 = 145 + 72.5/18 = 145 + 4.03 = **149.03 cm**.

So about 50% of the girls are shorter than 149.03 cm and the other 50% are taller.

**Example 8.** The median of the following distribution is 525. Find x and y if the total frequency is 100.

| Class interval | Frequency | Cumulative frequency |
|---|---|---|
| 0–100 | 2 | 2 |
| 100–200 | 5 | 7 |
| 200–300 | x | 7 + x |
| 300–400 | 12 | 19 + x |
| 400–500 | 17 | 36 + x |
| 500–600 | 20 | 56 + x |
| 600–700 | y | 56 + x + y |
| 700–800 | 9 | 65 + x + y |
| 800–900 | 7 | 72 + x + y |
| 900–1000 | 4 | 76 + x + y |

*Solution.* Total frequency: 76 + x + y = 100, so **x + y = 24** … (1)

The median 525 lies in **500–600**, so this is the median class: l = 500, h = 100, f = 20, cf = 36 + x, n/2 = 50.

525 = 500 + [(50 − 36 − x) ÷ 20] × 100

25 = (14 − x) × 5

14 − x = 5, so **x = 9**.

From (1), y = 24 − 9 = **15**.

### Which measure to use?

- The **mean** uses every observation, so it is the most common measure and is good for comparing distributions. But a few very large or very small values (extreme values) pull it a lot.
- The **median** is better when the data has extreme values, for example the wages of workers in a factory where a few earn far more than the rest.
- The **mode** is the right choice when we want the most frequent or most popular value, for example the most demanded shoe size or the most watched TV programme.

**Remarks.**

1. For many distributions the three measures are linked by the **empirical relationship**: **3 Median = Mode + 2 Mean**. It is approximate, not exact.
2. The median of grouped data with unequal class sizes can also be calculated, but that is not done in this chapter.

## 13.5 Summary

1. **Mean of grouped data** can be found by the direct method x̄ = Σfᵢxᵢ ÷ Σfᵢ, the assumed mean method x̄ = a + Σfᵢdᵢ ÷ Σfᵢ (dᵢ = xᵢ − a), or the step-deviation method x̄ = a + h × (Σfᵢuᵢ ÷ Σfᵢ) (uᵢ = (xᵢ − a) ÷ h). Here xᵢ is the class mark, (lower limit + upper limit) ÷ 2, and each class is assumed to be centred at its class mark.
2. **Mode of grouped data:** Mode = l + [(f₁ − f₀) ÷ (2f₁ − f₀ − f₂)] × h, where the modal class is the class with the highest frequency.
3. The **cumulative frequency** of a class is the frequency obtained by adding the frequencies of all the classes before it to its own frequency.
4. **Median of grouped data:** Median = l + [(n/2 − cf) ÷ f] × h, where the median class is the class whose cumulative frequency first exceeds n/2.

**A note to the reader.** Before using the mode or median formula (or drawing a cumulative frequency curve), make sure the class intervals are **continuous**. If the classes are like 118–126, 127–135, …, first change them to 117.5–126.5, 126.5–135.5, … by taking half the gap (0.5) off each lower limit and adding it to each upper limit. (When cumulative frequency curves are drawn, the two axes need not use the same scale.)

## Key formulas

| What | Formula | Where the letters come from |
|---|---|---|
| Class mark | xᵢ = (lower limit + upper limit) ÷ 2 | each class |
| Mean, direct | x̄ = Σfᵢxᵢ ÷ Σfᵢ | xᵢ = class marks |
| Mean, assumed mean | x̄ = a + Σfᵢdᵢ ÷ Σfᵢ | dᵢ = xᵢ − a |
| Mean, step deviation | x̄ = a + h × Σfᵢuᵢ ÷ Σfᵢ | uᵢ = (xᵢ − a) ÷ h |
| Mode | l + [(f₁ − f₀) ÷ (2f₁ − f₀ − f₂)] × h | modal class = highest frequency |
| Median | l + [(n/2 − cf) ÷ f] × h | median class = first cf above n/2 |
| Empirical relation | 3 Median = Mode + 2 Mean | approximate |

## Common mistakes

- Using the **lower limit** or upper limit instead of the class mark in the mean.
- In the mode formula, taking f₀ and f₂ from the wrong classes. f₀ is the class just before the modal class and f₂ the class just after; if the modal class is the first class, f₀ = 0, and if it is the last, f₂ = 0.
- In the median formula, using the cf **of the median class** instead of the cf of the class **before** it.
- Forgetting to make discontinuous classes (like 1–4, 5–8) continuous before using the mode or median formula.
- Reading "less than" or "more than" tables as if the numbers were class frequencies. Always convert to class frequencies first.
- Rounding too early. Keep fractions until the last step.

## NCERT exercise solutions

### Exercise 13.1

**1.** A survey of 20 houses in a locality recorded the number of plants in each house. Find the mean number of plants per house. Which method did you use and why?

| Number of plants | 0–2 | 2–4 | 4–6 | 6–8 | 8–10 | 10–12 | 12–14 |
|---|---|---|---|---|---|---|---|
| Number of houses | 1 | 2 | 1 | 5 | 6 | 2 | 3 |

*Solution.* The class marks (1, 3, 5, …, 13) and frequencies are small numbers, so the **direct method** is the simplest.

| Number of plants | Number of houses fᵢ | Class mark xᵢ | fᵢxᵢ |
|---|---|---|---|
| 0–2 | 1 | 1 | 1 |
| 2–4 | 2 | 3 | 6 |
| 4–6 | 1 | 5 | 5 |
| 6–8 | 5 | 7 | 35 |
| 8–10 | 6 | 9 | 54 |
| 10–12 | 2 | 11 | 22 |
| 12–14 | 3 | 13 | 39 |
| **Total** | **Σfᵢ = 20** |  | **162** |

Mean = Σfᵢxᵢ ÷ Σfᵢ = 162 ÷ 20 = **8.1 plants per house**.

**2.** The daily wages of 50 workers of a factory are given. Find the mean daily wage by a suitable method.

| Daily wages (₹) | 500–520 | 520–540 | 540–560 | 560–580 | 580–600 |
|---|---|---|---|---|---|
| Number of workers | 12 | 14 | 8 | 6 | 10 |

*Solution.* The class marks are large (510, 530, …), so use the **step-deviation method** with a = 550 and h = 20.

| Daily wages (₹) | Number of workers fᵢ | Class mark xᵢ | dᵢ = xᵢ − 550 | uᵢ = (xᵢ − 550)/20 | fᵢuᵢ |
|---|---|---|---|---|---|
| 500–520 | 12 | 510 | −40 | −2 | −24 |
| 520–540 | 14 | 530 | −20 | −1 | −14 |
| 540–560 | 8 | 550 | 0 | 0 | 0 |
| 560–580 | 6 | 570 | 20 | 1 | 6 |
| 580–600 | 10 | 590 | 40 | 2 | 20 |
| **Total** | **Σfᵢ = 50** |  |  |  | **−12** |

Mean = a + h × (Σfᵢuᵢ ÷ Σfᵢ) = 550 + 20 × (−12 ÷ 50) = 550 − 4.8 = **₹545.20**.

**3.** The daily pocket allowance of the children of a locality is given below. The mean allowance is ₹18. Find the missing frequency f.

| Daily pocket allowance (₹) | 11–13 | 13–15 | 15–17 | 17–19 | 19–21 | 21–23 | 23–25 |
|---|---|---|---|---|---|---|---|
| Number of children | 7 | 6 | 9 | 13 | f | 5 | 4 |

*Solution.* Class marks: 12, 14, 16, 18, 20, 22, 24. Take a = 18 and h = 2, so uᵢ = (xᵢ − 18) ÷ 2.

| Class | fᵢ | xᵢ | uᵢ | fᵢuᵢ |
|---|---|---|---|---|
| 11–13 | 7 | 12 | −3 | −21 |
| 13–15 | 6 | 14 | −2 | −12 |
| 15–17 | 9 | 16 | −1 | −9 |
| 17–19 | 13 | 18 | 0 | 0 |
| 19–21 | f | 20 | 1 | f |
| 21–23 | 5 | 22 | 2 | 10 |
| 23–25 | 4 | 24 | 3 | 12 |
| **Total** | **44 + f** | | | **f − 20** |

Mean = a + h × Σfᵢuᵢ ÷ Σfᵢ

18 = 18 + 2(f − 20) ÷ (44 + f)

So 2(f − 20) ÷ (44 + f) = 0, which gives f − 20 = 0, so **f = 20**.

(Check by the direct method: Σfᵢxᵢ = 752 + 20f = 1152 and Σfᵢ = 64; 1152 ÷ 64 = 18. ✓)

**4.** Thirty women were examined in a hospital and their heartbeats per minute were recorded. Find the mean heartbeats per minute.

| Heartbeats per minute | 65–68 | 68–71 | 71–74 | 74–77 | 77–80 | 80–83 | 83–86 |
|---|---|---|---|---|---|---|---|
| Number of women | 2 | 4 | 3 | 8 | 7 | 4 | 2 |

*Solution.* Use the step-deviation method with a = 75.5 and h = 3.

| Heartbeats per minute | Number of women fᵢ | Class mark xᵢ | dᵢ = xᵢ − 75.5 | uᵢ = (xᵢ − 75.5)/3 | fᵢuᵢ |
|---|---|---|---|---|---|
| 65–68 | 2 | 66.5 | −9 | −3 | −6 |
| 68–71 | 4 | 69.5 | −6 | −2 | −8 |
| 71–74 | 3 | 72.5 | −3 | −1 | −3 |
| 74–77 | 8 | 75.5 | 0 | 0 | 0 |
| 77–80 | 7 | 78.5 | 3 | 1 | 7 |
| 80–83 | 4 | 81.5 | 6 | 2 | 8 |
| 83–86 | 2 | 84.5 | 9 | 3 | 6 |
| **Total** | **Σfᵢ = 30** |  |  |  | **4** |

Mean = 75.5 + 3 × (4 ÷ 30) = 75.5 + 0.4 = **75.9 heartbeats per minute**.

**5.** In a retail market, fruit vendors were selling mangoes in packing boxes with different numbers of mangoes. Find the mean number of mangoes per box. Which method did you choose?

| Number of mangoes | 50–52 | 53–55 | 56–58 | 59–61 | 62–64 |
|---|---|---|---|---|---|
| Number of boxes | 15 | 110 | 135 | 115 | 25 |

*Solution.* For the mean we only need class marks: (50 + 52) ÷ 2 = 51, then 54, 57, 60, 63. (Making the classes continuous, 49.5–52.5 and so on, gives the same class marks.) The frequencies are large, so use the **step-deviation method** with a = 57, h = 3.

| Mangoes per box | Number of boxes fᵢ | Class mark xᵢ | dᵢ = xᵢ − 57 | uᵢ = (xᵢ − 57)/3 | fᵢuᵢ |
|---|---|---|---|---|---|
| 50–52 | 15 | 51 | −6 | −2 | −30 |
| 53–55 | 110 | 54 | −3 | −1 | −110 |
| 56–58 | 135 | 57 | 0 | 0 | 0 |
| 59–61 | 115 | 60 | 3 | 1 | 115 |
| 62–64 | 25 | 63 | 6 | 2 | 50 |
| **Total** | **Σfᵢ = 400** |  |  |  | **25** |

Mean = 57 + 3 × (25 ÷ 400) = 57 + 0.1875 = 57.1875 ≈ **57.19 mangoes per box**.

**6.** The daily expenditure on food of 25 households is given. Find the mean daily expenditure by a suitable method.

| Daily expenditure (₹) | 100–150 | 150–200 | 200–250 | 250–300 | 300–350 |
|---|---|---|---|---|---|
| Number of households | 4 | 5 | 12 | 2 | 2 |

*Solution.* Step-deviation method with a = 225, h = 50.

| Daily expenditure (₹) | Number of households fᵢ | Class mark xᵢ | dᵢ = xᵢ − 225 | uᵢ = (xᵢ − 225)/50 | fᵢuᵢ |
|---|---|---|---|---|---|
| 100–150 | 4 | 125 | −100 | −2 | −8 |
| 150–200 | 5 | 175 | −50 | −1 | −5 |
| 200–250 | 12 | 225 | 0 | 0 | 0 |
| 250–300 | 2 | 275 | 50 | 1 | 2 |
| 300–350 | 2 | 325 | 100 | 2 | 4 |
| **Total** | **Σfᵢ = 25** |  |  |  | **−7** |

Mean = 225 + 50 × (−7 ÷ 25) = 225 − 14 = **₹211**.

**7.** To find the concentration of SO₂ in the air (in parts per million, ppm), data was collected for 30 localities of a city. Find the mean concentration of SO₂.

| Concentration of SO₂ (ppm) | 0.00–0.04 | 0.04–0.08 | 0.08–0.12 | 0.12–0.16 | 0.16–0.20 | 0.20–0.24 |
|---|---|---|---|---|---|---|
| Frequency | 4 | 9 | 9 | 2 | 4 | 2 |

*Solution.* Direct method (the products are easy decimals).

| SO₂ concentration (ppm) | Frequency fᵢ | Class mark xᵢ | fᵢxᵢ |
|---|---|---|---|
| 0.00–0.04 | 4 | 0.02 | 0.08 |
| 0.04–0.08 | 9 | 0.06 | 0.54 |
| 0.08–0.12 | 9 | 0.1 | 0.9 |
| 0.12–0.16 | 2 | 0.14 | 0.28 |
| 0.16–0.20 | 4 | 0.18 | 0.72 |
| 0.20–0.24 | 2 | 0.22 | 0.44 |
| **Total** | **Σfᵢ = 30** |  | **2.96** |

Mean = 2.96 ÷ 30 = 0.0987 ≈ **0.099 ppm**.

**8.** A class teacher has the following absentee record of 40 students for a whole term. Find the mean number of days a student was absent.

| Number of days | 0–6 | 6–10 | 10–14 | 14–20 | 20–28 | 28–38 | 38–40 |
|---|---|---|---|---|---|---|---|
| Number of students | 11 | 10 | 7 | 4 | 4 | 3 | 1 |

*Solution.* The class sizes are unequal (6, 4, 4, 6, 8, 10, 2) and the class marks (3, 8, 12, 17, 24, 33, 39) have no convenient common factor, so use the direct method.

| Days absent | Number of students fᵢ | Class mark xᵢ | fᵢxᵢ |
|---|---|---|---|
| 0–6 | 11 | 3 | 33 |
| 6–10 | 10 | 8 | 80 |
| 10–14 | 7 | 12 | 84 |
| 14–20 | 4 | 17 | 68 |
| 20–28 | 4 | 24 | 96 |
| 28–38 | 3 | 33 | 99 |
| 38–40 | 1 | 39 | 39 |
| **Total** | **Σfᵢ = 40** |  | **499** |

Mean = 499 ÷ 40 = 12.475 ≈ **12.48 days**.

**9.** The literacy rates (in %) of 35 cities are given. Find the mean literacy rate.

| Literacy rate (in %) | 45–55 | 55–65 | 65–75 | 75–85 | 85–95 |
|---|---|---|---|---|---|
| Number of cities | 3 | 10 | 11 | 8 | 3 |

*Solution.* Step-deviation method with a = 70, h = 10.

| Literacy rate (%) | Number of cities fᵢ | Class mark xᵢ | dᵢ = xᵢ − 70 | uᵢ = (xᵢ − 70)/10 | fᵢuᵢ |
|---|---|---|---|---|---|
| 45–55 | 3 | 50 | −20 | −2 | −6 |
| 55–65 | 10 | 60 | −10 | −1 | −10 |
| 65–75 | 11 | 70 | 0 | 0 | 0 |
| 75–85 | 8 | 80 | 10 | 1 | 8 |
| 85–95 | 3 | 90 | 20 | 2 | 6 |
| **Total** | **Σfᵢ = 35** |  |  |  | **−2** |

Mean = 70 + 10 × (−2 ÷ 35) = 70 − 0.57 = **69.43%** (approx.)

### Exercise 13.2

**1.** The table shows the ages of the patients admitted in a hospital during a year. Find the mode and the mean of the data. Compare and interpret the two measures.

| Age (in years) | 5–15 | 15–25 | 25–35 | 35–45 | 45–55 | 55–65 |
|---|---|---|---|---|---|---|
| Number of patients | 6 | 11 | 21 | 23 | 14 | 5 |

*Solution.* **Mode.** Highest frequency 23, so the modal class is 35–45: l = 35, h = 10, f₁ = 23, f₀ = 21, f₂ = 14.

Mode = 35 + [(23 − 21) ÷ (46 − 21 − 14)] × 10 = 35 + (2/11) × 10 = 35 + 1.82 = **36.82 years** (approx.)

**Mean.** Step deviation with a = 30, h = 10.

| Age (years) | Number of patients fᵢ | Class mark xᵢ | dᵢ = xᵢ − 30 | uᵢ = (xᵢ − 30)/10 | fᵢuᵢ |
|---|---|---|---|---|---|
| 5–15 | 6 | 10 | −20 | −2 | −12 |
| 15–25 | 11 | 20 | −10 | −1 | −11 |
| 25–35 | 21 | 30 | 0 | 0 | 0 |
| 35–45 | 23 | 40 | 10 | 1 | 23 |
| 45–55 | 14 | 50 | 20 | 2 | 28 |
| 55–65 | 5 | 60 | 30 | 3 | 15 |
| **Total** | **Σfᵢ = 80** |  |  |  | **43** |

Mean = 30 + 10 × (43 ÷ 80) = 30 + 5.375 = **35.375 ≈ 35.38 years**.

*Interpretation:* the largest number of patients admitted were of age about 36.8 years, while the average age of all the patients admitted was about 35.4 years.

**2.** The observed lifetimes (in hours) of 225 electrical components are given. Find the modal lifetime of the components.

| Lifetime (hours) | Number of components |
|---|---|
| 0–20 | 10 |
| 20–40 | 35 |
| 40–60 | 52 |
| 60–80 | 61 |
| 80–100 | 38 |
| 100–120 | 29 |
| **Total** | **Σfᵢ = 225** |

*Solution.* Highest frequency 61, so the modal class is 60–80: l = 60, h = 20, f₁ = 61, f₀ = 52, f₂ = 38.

Mode = 60 + [(61 − 52) ÷ (122 − 52 − 38)] × 20 = 60 + (9/32) × 20 = 60 + 5.625 = **65.625 hours**.

**3.** The distribution of the total monthly household expenditure of 200 families of a village is given. Find the modal monthly expenditure of the families. Also find the mean monthly expenditure.

| Expenditure (₹) | Number of families |
|---|---|
| 1000–1500 | 24 |
| 1500–2000 | 40 |
| 2000–2500 | 33 |
| 2500–3000 | 28 |
| 3000–3500 | 30 |
| 3500–4000 | 22 |
| 4000–4500 | 16 |
| 4500–5000 | 7 |

*Solution.* **Mode.** Highest frequency 40, so the modal class is 1500–2000: l = 1500, h = 500, f₁ = 40, f₀ = 24, f₂ = 33.

Mode = 1500 + [(40 − 24) ÷ (80 − 24 − 33)] × 500 = 1500 + (16/23) × 500 = 1500 + 347.83 = **₹1847.83** (approx.)

**Mean.** Step deviation with a = 2750, h = 500.

| Expenditure (₹) | Number of families fᵢ | Class mark xᵢ | dᵢ = xᵢ − 2750 | uᵢ = (xᵢ − 2750)/500 | fᵢuᵢ |
|---|---|---|---|---|---|
| 1000–1500 | 24 | 1250 | −1500 | −3 | −72 |
| 1500–2000 | 40 | 1750 | −1000 | −2 | −80 |
| 2000–2500 | 33 | 2250 | −500 | −1 | −33 |
| 2500–3000 | 28 | 2750 | 0 | 0 | 0 |
| 3000–3500 | 30 | 3250 | 500 | 1 | 30 |
| 3500–4000 | 22 | 3750 | 1000 | 2 | 44 |
| 4000–4500 | 16 | 4250 | 1500 | 3 | 48 |
| 4500–5000 | 7 | 4750 | 2000 | 4 | 28 |
| **Total** | **Σfᵢ = 200** |  |  |  | **−35** |

Mean = 2750 + 500 × (−35 ÷ 200) = 2750 − 87.5 = **₹2662.50**.

**4.** The state-wise teacher–student ratio in higher secondary schools of India is given. Find the mode and mean of this data. Interpret the two measures.

| Number of students per teacher | Number of states/U.T. |
|---|---|
| 15–20 | 3 |
| 20–25 | 8 |
| 25–30 | 9 |
| 30–35 | 10 |
| 35–40 | 3 |
| 40–45 | 0 |
| 45–50 | 0 |
| 50–55 | 2 |

*Solution.* **Mode.** Highest frequency 10, so the modal class is 30–35: l = 30, h = 5, f₁ = 10, f₀ = 9, f₂ = 3.

Mode = 30 + [(10 − 9) ÷ (20 − 9 − 3)] × 5 = 30 + (1/8) × 5 = 30 + 0.625 = **30.6** (approx.)

**Mean.** Step deviation with a = 32.5, h = 5.

| Students per teacher | Number of states/U.T. fᵢ | Class mark xᵢ | dᵢ = xᵢ − 32.5 | uᵢ = (xᵢ − 32.5)/5 | fᵢuᵢ |
|---|---|---|---|---|---|
| 15–20 | 3 | 17.5 | −15 | −3 | −9 |
| 20–25 | 8 | 22.5 | −10 | −2 | −16 |
| 25–30 | 9 | 27.5 | −5 | −1 | −9 |
| 30–35 | 10 | 32.5 | 0 | 0 | 0 |
| 35–40 | 3 | 37.5 | 5 | 1 | 3 |
| 40–45 | 0 | 42.5 | 10 | 2 | 0 |
| 45–50 | 0 | 47.5 | 15 | 3 | 0 |
| 50–55 | 2 | 52.5 | 20 | 4 | 8 |
| **Total** | **Σfᵢ = 35** |  |  |  | **−23** |

Mean = 32.5 + 5 × (−23 ÷ 35) = 32.5 − 3.29 = **29.2** (approx.)

*Interpretation:* most states/U.T. have about 30.6 students per teacher, while the average over all of them is about 29.2 students per teacher.

**5.** The distribution below shows the runs scored by some top batsmen of the world in one-day international matches. Find the mode of the data.

| Runs scored | Number of batsmen |
|---|---|
| 3000–4000 | 4 |
| 4000–5000 | 18 |
| 5000–6000 | 9 |
| 6000–7000 | 7 |
| 7000–8000 | 6 |
| 8000–9000 | 3 |
| 9000–10000 | 1 |
| 10000–11000 | 1 |
| **Total** | **Σfᵢ = 49** |

*Solution.* Highest frequency 18, so the modal class is 4000–5000: l = 4000, h = 1000, f₁ = 18, f₀ = 4, f₂ = 9.

Mode = 4000 + [(18 − 4) ÷ (36 − 4 − 9)] × 1000 = 4000 + (14/23) × 1000 = 4000 + 608.70 = **4608.7 runs** (approx.)

**6.** A student noted the number of cars passing through a spot on a road for 100 periods, each of 3 minutes, and summarised the data below. Find the mode.

| Number of cars | Frequency |
|---|---|
| 0–10 | 7 |
| 10–20 | 14 |
| 20–30 | 13 |
| 30–40 | 12 |
| 40–50 | 20 |
| 50–60 | 11 |
| 60–70 | 15 |
| 70–80 | 8 |
| **Total** | **Σfᵢ = 100** |

*Solution.* Highest frequency 20, so the modal class is 40–50: l = 40, h = 10, f₁ = 20, f₀ = 12, f₂ = 11.

Mode = 40 + [(20 − 12) ÷ (40 − 12 − 11)] × 10 = 40 + (8/17) × 10 = 40 + 4.71 = **44.7 cars** (approx.)

### Exercise 13.3

**1.** The monthly consumption of electricity (in units) of 68 consumers of a locality is given. Find the median, mean and mode of the data and compare them.

| Monthly consumption (units) | 65–85 | 85–105 | 105–125 | 125–145 | 145–165 | 165–185 | 185–205 |
|---|---|---|---|---|---|---|---|
| Number of consumers | 4 | 5 | 13 | 20 | 14 | 8 | 4 |

*Solution.* Take a = 135, h = 20.

| Monthly consumption (units) | Number of consumers fᵢ | Cumulative frequency | Class mark xᵢ | dᵢ = xᵢ − 135 | uᵢ = (xᵢ − 135)/20 | fᵢuᵢ |
|---|---|---|---|---|---|---|
| 65–85 | 4 | 4 | 75 | −60 | −3 | −12 |
| 85–105 | 5 | 9 | 95 | −40 | −2 | −10 |
| 105–125 | 13 | 22 | 115 | −20 | −1 | −13 |
| 125–145 | 20 | 42 | 135 | 0 | 0 | 0 |
| 145–165 | 14 | 56 | 155 | 20 | 1 | 14 |
| 165–185 | 8 | 64 | 175 | 40 | 2 | 16 |
| 185–205 | 4 | 68 | 195 | 60 | 3 | 12 |
| **Total** | **Σfᵢ = 68** |  |  |  |  | **7** |

**Median.** n = 68, n/2 = 34. The first cf above 34 is 42, so the median class is 125–145: l = 125, cf = 22, f = 20, h = 20.

Median = 125 + [(34 − 22) ÷ 20] × 20 = 125 + 12 = **137 units**.

**Mean.** Mean = 135 + 20 × (7 ÷ 68) = 135 + 2.06 = **137.06 units** (approx.; exactly 2330/17).

**Mode.** Modal class 125–145: l = 125, f₁ = 20, f₀ = 13, f₂ = 14, h = 20.

Mode = 125 + [(20 − 13) ÷ (40 − 13 − 14)] × 20 = 125 + (7/13) × 20 = 125 + 10.77 = **135.77 units** (approx.)

*Comparison:* the three measures are very close (about 135.8, 137 and 137.1), so the consumption is fairly evenly spread about the centre. (Check with the empirical relation: 3 × 137 = 411, and 135.77 + 2 × 137.06 = 409.89, which is close.)

**2.** The median of the following distribution is 28.5 and the total frequency is 60. Find x and y.

| Class interval | Frequency | Cumulative frequency |
|---|---|---|
| 0–10 | 5 | 5 |
| 10–20 | x | 5 + x |
| 20–30 | 20 | 25 + x |
| 30–40 | 15 | 40 + x |
| 40–50 | y | 40 + x + y |
| 50–60 | 5 | 45 + x + y |

*Solution.* Total: 45 + x + y = 60, so **x + y = 15** … (1)

The median 28.5 lies in 20–30, so l = 20, h = 10, f = 20, cf = 5 + x, n/2 = 30.

28.5 = 20 + [(30 − 5 − x) ÷ 20] × 10

8.5 = (25 − x) ÷ 2

25 − x = 17, so **x = 8**, and from (1), **y = 7**.

**3.** A life insurance agent found the following data on the ages of 100 policy holders. Find the median age, given that policies are given only to persons aged 18 years onwards but less than 60 years.

| Age (in years) | Below 20 | Below 25 | Below 30 | Below 35 | Below 40 | Below 45 | Below 50 | Below 55 | Below 60 |
|---|---|---|---|---|---|---|---|---|---|
| Number of policy holders | 2 | 6 | 24 | 45 | 78 | 89 | 92 | 98 | 100 |

*Solution.* Convert to class frequencies (the first class is 18–20, since nobody is under 18):

| Age (years) | Number of policy holders f | Cumulative frequency |
|---|---|---|
| 18–20 | 2 | 2 |
| 20–25 | 4 | 6 |
| 25–30 | 18 | 24 |
| 30–35 | 21 | 45 |
| 35–40 | 33 | 78 |
| 40–45 | 11 | 89 |
| 45–50 | 3 | 92 |
| 50–55 | 6 | 98 |
| 55–60 | 2 | 100 |
| **Total** | **Σfᵢ = 100** |  |

n = 100, n/2 = 50. The first cf above 50 is 78, so the median class is 35–40: l = 35, cf = 45, f = 33, h = 5. (The first class has a different width, but it lies before the median class, so it does not affect the formula.)

Median = 35 + [(50 − 45) ÷ 33] × 5 = 35 + 25/33 = 35 + 0.76 = **35.76 years** (approx.)

**4.** The lengths of 40 leaves of a plant were measured to the nearest millimetre. Find the median length of the leaves.

| Length (mm) | Number of leaves |
|---|---|
| 118–126 | 3 |
| 127–135 | 5 |
| 136–144 | 9 |
| 145–153 | 12 |
| 154–162 | 5 |
| 163–171 | 4 |
| 172–180 | 2 |
| **Total** | **Σfᵢ = 40** |

*Solution.* The classes are not continuous (126 to 127 has a gap of 1), so subtract 0.5 from each lower limit and add 0.5 to each upper limit.

| Length (mm), continuous classes | Number of leaves f | Cumulative frequency |
|---|---|---|
| 117.5–126.5 | 3 | 3 |
| 126.5–135.5 | 5 | 8 |
| 135.5–144.5 | 9 | 17 |
| 144.5–153.5 | 12 | 29 |
| 153.5–162.5 | 5 | 34 |
| 162.5–171.5 | 4 | 38 |
| 171.5–180.5 | 2 | 40 |
| **Total** | **Σfᵢ = 40** |  |

n = 40, n/2 = 20. The first cf above 20 is 29, so the median class is 144.5–153.5: l = 144.5, cf = 17, f = 12, h = 9.

Median = 144.5 + [(20 − 17) ÷ 12] × 9 = 144.5 + 2.25 = **146.75 mm**.

**5.** The table gives the distribution of the lifetimes of 400 neon lamps. Find the median lifetime of a lamp.

| Lifetime (hours) | Number of lamps f | Cumulative frequency |
|---|---|---|
| 1500–2000 | 14 | 14 |
| 2000–2500 | 56 | 70 |
| 2500–3000 | 60 | 130 |
| 3000–3500 | 86 | 216 |
| 3500–4000 | 74 | 290 |
| 4000–4500 | 62 | 352 |
| 4500–5000 | 48 | 400 |
| **Total** | **Σfᵢ = 400** |  |

*Solution.* n = 400, n/2 = 200. The first cf above 200 is 216, so the median class is 3000–3500: l = 3000, cf = 130, f = 86, h = 500.

Median = 3000 + [(200 − 130) ÷ 86] × 500 = 3000 + 35000/86 = 3000 + 406.98 = **3406.98 hours** (approx.)

**6.** 100 surnames were randomly picked from a local telephone directory and the frequency distribution of the number of letters in the English alphabet in the surnames was obtained. Find the median number of letters, the mean number of letters, and the modal size of the surnames.

| Number of letters | 1–4 | 4–7 | 7–10 | 10–13 | 13–16 | 16–19 |
|---|---|---|---|---|---|---|
| Number of surnames | 6 | 30 | 40 | 16 | 4 | 4 |

*Solution.* Take a = 8.5, h = 3.

| Number of letters | Number of surnames fᵢ | Cumulative frequency | Class mark xᵢ | dᵢ = xᵢ − 8.5 | uᵢ = (xᵢ − 8.5)/3 | fᵢuᵢ |
|---|---|---|---|---|---|---|
| 1–4 | 6 | 6 | 2.5 | −6 | −2 | −12 |
| 4–7 | 30 | 36 | 5.5 | −3 | −1 | −30 |
| 7–10 | 40 | 76 | 8.5 | 0 | 0 | 0 |
| 10–13 | 16 | 92 | 11.5 | 3 | 1 | 16 |
| 13–16 | 4 | 96 | 14.5 | 6 | 2 | 8 |
| 16–19 | 4 | 100 | 17.5 | 9 | 3 | 12 |
| **Total** | **Σfᵢ = 100** |  |  |  |  | **−6** |

**Median.** n/2 = 50. The first cf above 50 is 76, so the median class is 7–10: l = 7, cf = 36, f = 40, h = 3.

Median = 7 + [(50 − 36) ÷ 40] × 3 = 7 + 1.05 = **8.05 letters**.

**Mean.** Mean = 8.5 + 3 × (−6 ÷ 100) = 8.5 − 0.18 = **8.32 letters**.

**Mode.** Modal class 7–10: l = 7, f₁ = 40, f₀ = 30, f₂ = 16, h = 3.

Mode = 7 + [(40 − 30) ÷ (80 − 30 − 16)] × 3 = 7 + (10/34) × 3 = 7 + 0.88 = **7.88 letters** (approx.)

**7.** The distribution below gives the weights of 30 students of a class. Find the median weight of the students.

| Weight (kg) | Number of students f | Cumulative frequency |
|---|---|---|
| 40–45 | 2 | 2 |
| 45–50 | 3 | 5 |
| 50–55 | 8 | 13 |
| 55–60 | 6 | 19 |
| 60–65 | 6 | 25 |
| 65–70 | 3 | 28 |
| 70–75 | 2 | 30 |
| **Total** | **Σfᵢ = 30** |  |

*Solution.* n = 30, n/2 = 15. The first cf above 15 is 19, so the median class is 55–60: l = 55, cf = 13, f = 6, h = 5.

Median = 55 + [(15 − 13) ÷ 6] × 5 = 55 + 10/6 = 55 + 1.67 = **56.67 kg** (approx.)

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** The mean of the following distribution is 46. Find the missing frequency p.

| Class | 0–20 | 20–40 | 40–60 | 60–80 | 80–100 |
|---|---|---|---|---|---|
| Frequency | 7 | p | 12 | 8 | 5 |

::: solve
Step: Class marks are 10, 30, 50, 70 and 90. Total frequency Σfᵢ = 32 + p.
Step: Products fᵢxᵢ: 70, 30p, 600, 560 and 450, so Σfᵢxᵢ = 1680 + 30p.
Step: Mean = Σfᵢxᵢ ÷ Σfᵢ gives 46(32 + p) = 1680 + 30p, that is 1472 + 46p = 1680 + 30p.
Step: So 16p = 208 and p = 13. Check: Σfᵢ = 45, Σfᵢxᵢ = 2070, and 2070 ÷ 45 = 46.
Answer: The class marks are 10, 30, 50, 70 and 90, so Σfᵢ = 7 + p + 12 + 8 + 5 = 32 + p and Σfᵢxᵢ = 70 + 30p + 600 + 560 + 450 = 1680 + 30p. Since the mean is 46, (1680 + 30p) ÷ (32 + p) = 46. Cross-multiplying, 1680 + 30p = 1472 + 46p, so 16p = 208 and p = 13. Check: with p = 13 the total frequency is 45 and Σfᵢxᵢ = 2070, and 2070 ÷ 45 = 46. Hence the missing frequency is 13.
:::

**Q2.** The time taken by 50 employees to travel to their office is given below. Find the median and the mode, and say what each tells the company.

| Time (minutes) | Number of employees f | Cumulative frequency |
|---|---|---|
| 0–10 | 4 | 4 |
| 10–20 | 9 | 13 |
| 20–30 | 15 | 28 |
| 30–40 | 12 | 40 |
| 40–50 | 6 | 46 |
| 50–60 | 4 | 50 |
| **Total** | **Σfᵢ = 50** |  |

::: solve
Step: n = 50, so n/2 = 25. The cumulative frequencies are 4, 13, 28, …; 28 is the first above 25, so the median class is 20–30.
Step: Median = 20 + [(25 − 13) ÷ 15] × 10 = 20 + 8 = 28 minutes.
Step: The modal class is also 20–30 (frequency 15), with f₀ = 9 and f₂ = 12.
Step: Mode = 20 + [(15 − 9) ÷ (30 − 9 − 12)] × 10 = 20 + 60/9 = 26.67 minutes.
Answer: Here n = 50 and n/2 = 25. The cumulative frequencies are 4, 13, 28, 40, 46, 50, so the median class is 20–30 with l = 20, cf = 13, f = 15, h = 10. Median = 20 + (12/15) × 10 = 28 minutes. The modal class is 20–30 with f₁ = 15, f₀ = 9, f₂ = 12, so Mode = 20 + [6 ÷ 9] × 10 = 26.67 minutes (approx.). The median tells the company that half the employees take less than 28 minutes to reach office; the mode tells it that the most common travel time is about 26.7 minutes.
:::

### Long answer question (5 marks)

**Q3.** The ages of 60 visitors to a museum on one day are given as a "more than" distribution. Convert it into a frequency table and find the mean, median and mode. Then check how well the empirical relation 3 Median = Mode + 2 Mean holds.

| Age (in years) | 10 or more | 20 or more | 30 or more | 40 or more | 50 or more | 60 or more |
|---|---|---|---|---|---|---|
| Number of visitors | 60 | 55 | 43 | 23 | 11 | 4 |

(No visitor was 70 or older.)

::: solve
Step: Subtract successive counts to get class frequencies: 10–20: 5, 20–30: 12, 30–40: 20, 40–50: 12, 50–60: 7, 60–70: 4. Total 60.
Step: Step deviation with a = 35, h = 10 gives Σfᵢuᵢ = 16, so mean = 35 + 10 × 16/60 = 37.67 years.
Step: Median: n/2 = 30, cumulative frequencies 5, 17, 37, so the median class is 30–40 and median = 30 + (13/20) × 10 = 36.5 years.
Step: Mode: modal class 30–40, f₁ = 20, f₀ = 12, f₂ = 12, so mode = 30 + (8/16) × 10 = 35 years.
Step: Empirical check: 3 × 36.5 = 109.5 and 35 + 2 × 37.67 = 110.33; they differ by only about 0.83.
Answer: A "more than" table counts everyone at or above each age, so each class frequency is the difference of two successive counts: 10–20 has 60 − 55 = 5 visitors, 20–30 has 12, 30–40 has 20, 40–50 has 12, 50–60 has 7 and 60–70 has 4, a total of 60. The class marks are 15, 25, 35, 45, 55 and 65.
Answer: For the mean, take a = 35 and h = 10, so uᵢ = −2, −1, 0, 1, 2, 3 and fᵢuᵢ = −10, −12, 0, 12, 14, 12, giving Σfᵢuᵢ = 16. Mean = 35 + 10 × (16 ÷ 60) = 35 + 2.67 = 37.67 years (approx.). For the median, n/2 = 30 and the cumulative frequencies are 5, 17, 37, 49, 56, 60, so the median class is 30–40 with l = 30, cf = 17, f = 20, h = 10. Median = 30 + [(30 − 17) ÷ 20] × 10 = 36.5 years.
Answer: The modal class is 30–40 with f₁ = 20, f₀ = 12, f₂ = 12, so Mode = 30 + [8 ÷ (40 − 24)] × 10 = 35 years; the mode sits exactly at the class mark because the two neighbouring classes are equally large. Finally, 3 × Median = 109.5, while Mode + 2 × Mean = 35 + 75.33 = 110.33. The two sides differ by about 0.83, so the empirical relation holds approximately, as expected for a nearly symmetric distribution with a slight tail towards older visitors.
:::

## Practice questions

1. Find the class mark of the class 120–150. *(1 mark)*
2. For a distribution, the mode is 24 and the mean is 30. Use the empirical relation to estimate the median. *(1 mark)*
3. Which measure of central tendency is most suitable for the "most popular shoe size" sold in a shop, and why? *(1 mark)*
4. In finding the mean by the step-deviation method, a = 45, h = 10, Σfᵢ = 20 and Σfᵢuᵢ = −14. Find the mean. *(2 marks)*
5. A cumulative frequency table reads: less than 10: 3, less than 20: 11, less than 30: 28, less than 40: 40, less than 50: 46. Write the class frequencies and name the modal class and the median class. *(2 marks)*
6. The daily wages of 50 workers are: ₹200–250: 5, 250–300: 9, 300–350: 16, 350–400: 12, 400–450: 8. Find the mean wage by the step-deviation method. *(3 marks)*
7. For the data of Question 6, find the mode and the median. *(3 marks)*
8. The median of a distribution is 32 and the total frequency is 100. The classes 0–10, 10–20, 20–30, 30–40, 40–50, 50–60 have frequencies 10, x, 25, 30, y, 10 respectively. Find x and y. *(5 marks)*
9. **Case study.** A school surveyed 50 students about their daily screen time (in minutes) outside study hours. The classes 0–30, 30–60, 60–90, 90–120, 120–150, 150–180 had 6, 10, 18, 9, 5 and 2 students respectively. (i) Name the modal class. (ii) Find the mean screen time (use a = 75, h = 30). (iii) Find the median screen time. (iv) Find the mode. *(4 marks)*

### Answers

1. (120 + 150) ÷ 2 = **135**.
2. 3 Median = Mode + 2 Mean = 24 + 60 = 84, so Median = **28**.
3. The **mode**, because it gives the value that occurs most often (the size most customers buy); the mean may not even be an actual shoe size.
4. Mean = 45 + 10 × (−14 ÷ 20) = 45 − 7 = **38**.
5. Frequencies: 0–10: 3, 10–20: 8, 20–30: 17, 30–40: 12, 40–50: 6 (total 46). Modal class **20–30** (highest frequency 17). n/2 = 23; cumulative frequencies 3, 11, 28, so the median class is also **20–30**.
6. Class marks 225, 275, 325, 375, 425; a = 325, h = 50; uᵢ = −2, −1, 0, 1, 2; fᵢuᵢ = −10, −9, 0, 12, 16; Σfᵢuᵢ = 9. Mean = 325 + 50 × 9/50 = **₹334**.
7. Mode: modal class 300–350, f₁ = 16, f₀ = 9, f₂ = 12: 300 + [7 ÷ (32 − 21)] × 50 = 300 + 350/11 = **₹331.82** (approx.). Median: n/2 = 25, cf 5, 14, 30, so median class 300–350 with cf = 14, f = 16: 300 + (11/16) × 50 = 300 + 34.375 = **₹334.38** (approx.).
8. 75 + x + y = 100, so x + y = 25. Median 32 lies in 30–40: l = 30, cf = 35 + x, f = 30, h = 10. 32 = 30 + [(50 − 35 − x) ÷ 30] × 10 gives 2 = (15 − x)/3, so 15 − x = 6, **x = 9** and **y = 16**.
9. (i) **60–90** (frequency 18). (ii) uᵢ = −2, −1, 0, 1, 2, 3; fᵢuᵢ = −12, −10, 0, 9, 10, 6; Σfᵢuᵢ = 3. Mean = 75 + 30 × 3/50 = 75 + 1.8 = **76.8 minutes**. (iii) n/2 = 25; cf 6, 16, 34, so median class 60–90: 60 + [(25 − 16) ÷ 18] × 30 = 60 + 15 = **75 minutes**. (iv) f₁ = 18, f₀ = 10, f₂ = 9: 60 + [8 ÷ (36 − 19)] × 30 = 60 + 240/17 = **74.12 minutes** (approx.).
