---
title: Inferential Statistics
chapter: 8
summary: Population and sample, sampling methods, parameter and statistic, standard error, the Central Limit Theorem and the one-sample t-test for small samples. CBSE Applied Mathematics Class 12, Unit V, every syllabus topic, with worked examples and exercises solved.
---
## Chapter coverage

Every topic of the CBSE 2026-27 syllabus for this unit (Applied Mathematics, code 241), in syllabus order:

- ✅ 8.1 Population and sample · definitions, need for sampling, representative and non-representative samples, unbiased and biased sampling, simple random sampling (lottery method, random number table), systematic sampling (k = N/n), problems on samples (sample size less than 100) (CBSE syllabus 5.1)
- ✅ 8.2 Parameter, statistic and statistical inference · parameter vs statistic (μ, σ vs x̄, s), limitations of generalising from sample to population, statistical significance, statistical inference, sampling distribution of the mean, standard error, Central Limit Theorem (conceptual) (CBSE syllabus 5.2)
- ✅ 8.3 t-Test · Student's t-distribution and its properties, null and alternate hypotheses, level of significance, degrees of freedom, critical value and t-table, test statistic, decision rule, one-sample t-test for small samples (CBSE syllabus 5.3)
- ✅ Worked exercises with full solutions

> **CBSE 2026-27:** Unit V Inferential Statistics carries 5 marks. Sampling is limited to simple random sampling and systematic sampling, and sample problems use samples of size less than 100. The Central Limit Theorem is conceptual only (no proof). Only the **one-sample t-test** with a **two-tailed (non-directional)** alternate hypothesis is in scope. The t-test for two independent groups is not in the 2026-27 Class XII syllabus.

Statistics so far (in Class 11 and earlier) was mostly **descriptive**: we collected data and summarised it with averages, spreads and graphs. **Inferential statistics** goes one step further. We study a small part of a group and use it to draw a conclusion about the whole group, together with a statement of how reliable that conclusion is. A pollster asking 2,000 voters, a factory testing 15 bulbs from a batch of 10,000, and a doctor testing a medicine on 25 patients are all doing inferential statistics.

## 8.1 Population and sample

### 8.1.1 Basic definitions

- **Population (or universe):** the complete set of all individuals, items or observations about which we want information. Examples: all Class 12 students of India; all bulbs produced by a factory in a month; all households of a city.
- **Finite and infinite population:** a population with a countable, fixed number of members (students of a school) is **finite**. A population that is extremely large or has no definite end (all possible tosses of a coin, all future customers) is treated as **infinite**.
- **Population size (N):** the number of members of a finite population.
- **Sample:** a part (subset) of the population selected for study. The members of the sample are called **sampling units**.
- **Sample size (n):** the number of members in the sample. In this chapter samples are small (n < 100, and for the t-test usually n < 30).
- **Sampling:** the process of selecting a sample from a population.
- **Sampling frame:** the list of all units of the population from which the sample is drawn, such as a school register, a voters' list or a list of invoice numbers.
- **Census (complete enumeration):** collecting data from every member of the population. India's population census every ten years is the best-known example.
- **Sample survey:** collecting data from a sample only, and using it to draw conclusions about the population.

**Example 8.1.** A health department wants to know the average haemoglobin level of the 4,800 students of the government schools of a block. It tests 60 students. Identify the population, the sample, N and n.

**Solution.** Population: all 4,800 government-school students of the block (more exactly, their haemoglobin levels). Sample: the 60 students tested. N = 4,800 and n = 60.

### 8.1.2 Need for sampling

Why not always take a census? Because sampling has these advantages:

1. **Less time:** a sample can be studied quickly, so results are available while they are still useful (for example, exit polls on election day).
2. **Less cost and labour:** fewer people, forms and staff are needed.
3. **Destructive testing:** when testing destroys the item, a census is impossible. To test the life of bulbs, the strength of cement blocks or the taste of a batch of biscuits, the tested items are used up. Testing every item would leave nothing to sell.
4. **Infinite or very large populations:** we cannot list every fish in the sea or every future customer, so we must use a sample.
5. **Better accuracy of collection:** with fewer units, better-trained investigators can be used and data can be checked carefully, so non-sampling errors (mistakes in recording, wrong answers) are fewer.
6. **Widely scattered populations:** when units are spread over a huge area (all farms of a state), visiting every one is impractical; a well-chosen sample needs far fewer visits.

A census is still preferred when the population is small, when information is needed about every single unit (such as tax records), or when very high accuracy is essential.

### 8.1.3 Representative and non-representative samples

- A **representative sample** is one whose important characteristics (age, gender, income, region, etc.) are in about the same proportions as in the population. It is a "miniature" of the population, so conclusions drawn from it can be generalised.
- A **non-representative sample** over-represents some groups and under-represents others. Conclusions from it can be badly misleading, however large the sample is.

**Example 8.2.** A city of 12 lakh people has 40% people below 25 years of age. A survey on the demand for a new metro line interviews 80 people, all retired persons in a morning park. Is the sample representative?

**Solution.** No. The sample contains only elderly, retired people, while 40% of the population is young and most adults are working commuters. The opinions of daily commuters, students and working people are missing. The sample is non-representative, and the result cannot be generalised to the city.

### 8.1.4 Unbiased and biased sampling

- **Unbiased (random) sampling:** every member of the population has a known, usually equal, chance of being selected, and the choice is made by chance, not by the investigator's personal choice. Such samples tend to be representative.
- **Biased sampling:** some members have a greater (or zero) chance of selection because of the method used. The result is systematically pushed in one direction. This systematic error is called **bias**.

Common causes of bias:

| Cause | Example |
|---|---|
| Personal choice of the investigator (judgement) | A teacher picks the "best-behaved" students to represent the class |
| Convenience | Interviewing only people standing near a bus stop |
| Voluntary response | A TV channel asks viewers to send an SMS; only people with strong views reply |
| Faulty or incomplete sampling frame | Using a telephone directory to survey all households (homes without phones are left out) |
| Non-response | Many selected people do not reply, and those who reply differ from those who do not |
| Substitution | Replacing a selected unit that is hard to reach with a convenient one |

**Example 8.3.** State whether each sampling method is biased or unbiased, with a reason.
(a) To estimate average daily study hours of a school's 600 students, the principal asks 30 students of the science toppers' list.
(b) The names of 600 students are written on identical slips, mixed in a box, and 30 slips are drawn without looking.
(c) A shopkeeper estimates the average spending of his customers by noting the bills of the first 25 customers on a festival day.

**Solution.**
(a) **Biased.** Toppers usually study more than average, so the estimate will be too high.
(b) **Unbiased.** Every student has the same chance of being drawn. This is the lottery method of random sampling.
(c) **Biased.** Festival-day spending is higher than on normal days, and only the earliest customers are included.

### 8.1.5 Sampling methods

Sampling methods are of two broad kinds. In **probability (random) sampling**, chance decides which units are chosen. In **non-probability sampling** (judgement, convenience, quota), the investigator decides. Inferential statistics is valid only for random samples, so the syllabus studies two random methods: simple random sampling and systematic sampling.

#### Simple random sampling (SRS)

In **simple random sampling**, each member of the population has an equal chance of being selected, and every possible sample of size n has an equal chance of being the chosen sample.

- **Without replacement (SRSWOR):** a unit once selected is not put back, so it cannot appear twice. Number of possible samples = ᴺCₙ.
- **With replacement (SRSWR):** each selected unit is returned before the next draw, so a unit can appear again. Number of possible ordered samples = Nⁿ.

In practice, samples are almost always drawn without replacement. Two common ways to draw a simple random sample are given below.

**(a) Lottery method**

1. Number every unit of the population from 1 to N (or write each name).
2. Write each number on a separate slip (or token) of the same size, colour and shape.
3. Fold the slips identically, put them in a box or drum and mix them thoroughly.
4. Draw one slip without looking, note it, and (for sampling without replacement) keep it aside. Mix again.
5. Repeat until n slips are drawn. The units with these numbers form the sample.

The lottery method is simple and fair, but it becomes slow and impractical when N is large (imagine 50,000 slips), and slips may not be mixed perfectly.

**(b) Random number table method**

A **random number table** is a table of digits 0 to 9 arranged so that each digit appears with equal frequency and in no pattern. Well-known tables are those of Tippett, Fisher and Yates, and Kendall and Babington Smith. The digits are usually printed in groups of five.

Steps:

1. Number the population units serially. If N has two digits (N ≤ 99), use labels 01, 02, …, N. If N has three digits, use 001, 002, …, N.
2. Choose any starting point in the table (at random) and a direction (along rows or down columns).
3. Read the digits in blocks of as many digits as N has (two-digit blocks for N ≤ 99).
4. Accept a number if it lies between 01 and N. **Skip** a number greater than N, or 00. **Skip** a number that has already been chosen (sampling without replacement).
5. Continue until n different numbers are obtained.

**Example 8.4.** A class has 50 students with roll numbers 01 to 50. Select a simple random sample of 8 students using the following row of a random number table, starting from the first digit and reading two digits at a time:

88353 04534 06464 62612 03241 06529 63269 76619

**Solution.** Reading two digits at a time: 88, 35, 30, 45, 34, 06, 46, 46, 26, 12, …

| Number read | Decision |
|---|---|
| 88 | Skip (more than 50) |
| 35 | Select (1st) |
| 30 | Select (2nd) |
| 45 | Select (3rd) |
| 34 | Select (4th) |
| 06 | Select (5th) |
| 46 | Select (6th) |
| 46 | Skip (already selected) |
| 26 | Select (7th) |
| 12 | Select (8th) |

The sample consists of roll numbers **06, 12, 26, 30, 34, 35, 45 and 46**.

**Merits of simple random sampling:** free from personal bias; every unit has an equal chance; the theory of sampling (standard error, t-test) applies directly. **Demerits:** needs a complete list of the population; a small sample may by chance miss some groups; units selected may be widely scattered, which raises travel cost.

#### Systematic sampling

In **systematic sampling**, the units are arranged in some order (roll numbers, house numbers, invoice numbers), and every k-th unit is selected after a random start.

- **Sampling interval:** k = N/n (population size divided by sample size).
- **Random start:** choose a number r at random from 1 to k (by lottery or a random number table).
- **Sample:** the units numbered r, r + k, r + 2k, r + 3k, …, r + (n − 1)k.

Only the first unit is chosen by chance. The rest follow automatically, so the method is quick and easy. In school problems N/n is a whole number.

**Example 8.5.** A factory produced 500 bags of cement in a day, numbered 1 to 500. A sample of 25 bags is to be checked by systematic sampling. If the random start is 7, list the sample.

**Solution.** k = N/n = 500/25 = 20. Random start r = 7 (it lies between 1 and 20).

Sample: 7, 27, 47, 67, 87, 107, 127, 147, 167, 187, 207, 227, 247, 267, 287, 307, 327, 347, 367, 387, 407, 427, 447, 467, 487.

Check: the 25th unit is r + 24k = 7 + 24 × 20 = 487 ≤ 500. ✓

**Example 8.6.** In a systematic sample from a list of 1,200 employees, the sampling interval is 30 and the first selected number is 17. (a) What is the sample size? (b) Which employee is the 10th member of the sample?

**Solution.** (a) n = N/k = 1200/30 = 40. (b) 10th member = r + 9k = 17 + 9 × 30 = 287.

**Merits of systematic sampling:** very simple and quick; the sample is spread evenly over the whole list; works well with ordered records such as files, registers and production lines. **Demerits:** only the first unit is truly random; if the list has a repeating pattern (periodicity) that matches k, the sample can be badly biased. For example, if houses in a colony are listed so that every 10th house is a corner house (larger and costlier) and k = 10, the sample may contain only corner houses.

### 8.1.6 Problems on samples (sample size less than 100)

Once a sample is drawn, we compute its summary measures and use them to estimate the population.

**Example 8.7 (number of possible samples).** From a population of 6 shops, how many different samples of 2 shops can be drawn (a) without replacement, (b) with replacement (ordered)?

**Solution.** (a) ⁶C₂ = (6 × 5)/(2 × 1) = 15. (b) 6² = 36.

**Example 8.8 (sample proportion and estimate of total).** In a village of 800 farm families, a random sample of 40 families shows that 14 use drip irrigation, and the average wheat yield of the 40 sampled families is 2.4 tonnes per family. Estimate (a) the proportion of families using drip irrigation, (b) the total wheat output of the village.

**Solution.** (a) Sample proportion p = 14/40 = 0.35, that is 35%. Estimated number of families using drip irrigation = 0.35 × 800 = 280.
(b) Estimated total = N × x̄ = 800 × 2.4 = 1,920 tonnes.

**Example 8.9 (sample mean and SD).** The daily earnings (in ₹ hundred) of a random sample of 5 auto drivers are 5, 7, 8, 10, 15. Find the sample mean and the sample standard deviation s (divisor n − 1).

**Solution.** x̄ = (5 + 7 + 8 + 10 + 15)/5 = 45/5 = 9.

| x | x − x̄ | (x − x̄)² |
|---|---|---|
| 5 | −4 | 16 |
| 7 | −2 | 4 |
| 8 | −1 | 1 |
| 10 | 1 | 1 |
| 15 | 6 | 36 |
| Total | 0 | 58 |

s² = Σ(x − x̄)²/(n − 1) = 58/4 = 14.5, so s = √14.5 = 3.808 (₹ hundred), that is about ₹380.8.

(If the divisor n is used instead, σₛ = √(58/5) = √11.6 = 3.406. Section 8.2.1 explains which one to use.)

## 8.2 Parameter, statistic and statistical inference

### 8.2.1 Parameter and statistic

- A **parameter** is a numerical measure that describes the **population**: the population mean μ, the population standard deviation σ, the population proportion P. A parameter is a fixed number, but it is usually **unknown** because we rarely observe the whole population.
- A **statistic** is a numerical measure calculated from a **sample**: the sample mean x̄, the sample standard deviation s, the sample proportion p. A statistic is known once the sample is taken, but it **varies from sample to sample**. So a statistic is a random variable.

| | Parameter | Statistic |
|---|---|---|
| Describes | Population | Sample |
| Mean | μ = Σx/N | x̄ = Σx/n |
| Standard deviation | σ = √[Σ(x − μ)²/N] | s = √[Σ(x − x̄)²/(n − 1)] |
| Proportion | P | p |
| Size | N | n |
| Nature | Fixed, usually unknown | Known, changes from sample to sample |
| Use | The target we want to know | Used to estimate the parameter |

**Which sample standard deviation?** Two formulas are in use.

- s = √[Σ(x − x̄)²/(n − 1)] (divisor n − 1). This is the one used for estimating σ and in the t-test in this chapter. Dividing by n − 1 corrects the tendency of a sample to under-state the spread of the population (the deviations are measured from x̄, which is itself fitted to the sample). s² with divisor n − 1 is an **unbiased estimate** of σ².
- σₛ = √[Σ(x − x̄)²/n] (divisor n). This is the ordinary SD of the sample data, as in Class 11.

They are linked by s² × (n − 1) = σₛ² × n, that is, **s = σₛ √[n/(n − 1)]**. For large n the two are almost equal. For small n the difference matters. In this chapter, **s always means the divisor n − 1 SD** unless stated otherwise.

**Example 8.10.** State whether the number in each statement is a parameter or a statistic.
(a) The mean height of all 1,150 students of a school is 158 cm.
(b) In a survey of 60 of those students, 21 had a mobile phone of their own.
(c) The average monthly bill of 25 randomly chosen electricity consumers of a town is ₹1,840.
(d) According to the census, 74% of the people of a state are literate.

**Solution.** (a) Parameter (whole population of the school). (b) Statistic (p = 21/60 = 0.35 from a sample). (c) Statistic (sample mean x̄). (d) Parameter (census covers the whole population).

### 8.2.2 Limitations of generalisation from sample to population

A sample gives an estimate, not the exact truth. While generalising from a sample, keep these limits in mind:

1. **Sampling error (chance variation):** different samples give different values of x̄, so x̄ will usually differ from μ even when the sample is drawn perfectly. Small samples have larger sampling error.
2. **Bias in selection:** if the sample is not random or not representative, no amount of calculation can correct the result.
3. **Non-sampling errors:** wrong answers, measurement errors, recording mistakes and non-response also distort the results.
4. **Conclusions are only probable:** inference is made at a chosen level of confidence (such as 95%). There is always a small chance that the conclusion is wrong.
5. **Scope of the population:** a result applies only to the population actually sampled. A survey of Delhi college students cannot be generalised to all young people of India.
6. **Time:** populations change. A sample taken last year may not describe the population today.

### 8.2.3 Statistical inference and statistical significance

**Statistical inference** is the process of drawing conclusions about a population (its parameters) from sample data, using the laws of probability to state how reliable the conclusion is. It has two branches:

- **Estimation:** guessing the value of a parameter from a statistic (for example, using x̄ = 52 kg to estimate μ). The estimate may be a single value (point estimate) or a range (interval estimate).
- **Testing of hypothesis:** deciding whether a claim about a parameter (for example "μ = 250 g") is supported by the sample. The t-test of Section 8.3 is a test of hypothesis.

**Statistical significance.** Suppose a claim says μ = 500 ml, and a sample gives x̄ = 498 ml. Is the difference of 2 ml real, or just the result of chance variation from sample to sample?

- If the difference is **small enough to be explained by sampling fluctuation**, it is called **not significant**, and the claim is not rejected.
- If the difference is **so large that it would rarely happen by chance** (say, less than 5 times in 100 if the claim were true), it is called **statistically significant**, and the claim is rejected.

"Significant" in statistics does not mean "important". It means "unlikely to be due to chance alone" at the chosen level of significance.

### 8.2.4 Sampling distribution of the mean

Imagine drawing **all possible samples** of the same size n from a population and computing x̄ for each. The values of x̄ differ from sample to sample. The probability distribution (or frequency distribution) of all these sample means is called the **sampling distribution of the sample mean**.

**Example 8.11 (with replacement).** A population consists of four numbers 2, 4, 6, 8. Draw all possible samples of size 2 with replacement. Find (a) the population mean and SD, (b) the sampling distribution of x̄, (c) the mean and SD of the sampling distribution, and compare.

**Solution.** (a) μ = (2 + 4 + 6 + 8)/4 = 5. σ² = [(−3)² + (−1)² + 1² + 3²]/4 = 20/4 = 5, so σ = √5 = 2.236.

(b) There are 4² = 16 ordered samples: (2,2), (2,4), (2,6), (2,8), (4,2), (4,4), (4,6), (4,8), (6,2), (6,4), (6,6), (6,8), (8,2), (8,4), (8,6), (8,8). Their means are:

| x̄ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | Total |
|---|---|---|---|---|---|---|---|---|
| Frequency f | 1 | 2 | 3 | 4 | 3 | 2 | 1 | 16 |
| f × x̄ | 2 | 6 | 12 | 20 | 18 | 14 | 8 | 80 |
| (x̄ − 5)² | 9 | 4 | 1 | 0 | 1 | 4 | 9 | |
| f(x̄ − 5)² | 9 | 8 | 3 | 0 | 3 | 8 | 9 | 40 |

(c) Mean of sample means = 80/16 = 5 = μ. Variance of sample means = 40/16 = 2.5, so SD = √2.5 = 1.581.

Now σ/√n = 2.236/√2 = 1.581. So the SD of the sampling distribution equals σ/√n exactly. Also notice that the distribution of x̄ is symmetric and peaked in the middle, although the population (2, 4, 6, 8, each once) is flat.

**Example 8.12 (without replacement).** For the same population, list all samples of size 2 without replacement and find the mean of the sample means.

**Solution.** ⁴C₂ = 6 samples: (2,4), (2,6), (2,8), (4,6), (4,8), (6,8), with means 3, 4, 5, 5, 6, 7.
Mean of sample means = (3 + 4 + 5 + 5 + 6 + 7)/6 = 30/6 = 5 = μ.
(Their SD is √(10/6) = 1.291, a little smaller than σ/√n = 1.581. When sampling without replacement from a small finite population, the SD of x̄ is σ/√n × √[(N − n)/(N − 1)] = 1.581 × √(2/3) = 1.291. When N is large compared with n, this correction factor is close to 1 and is ignored.)

**Key facts about the sampling distribution of x̄:**

1. Its mean equals the population mean: mean of x̄ = μ. So x̄ is an unbiased estimate of μ.
2. Its standard deviation is σ/√n (for sampling with replacement or from a large population).
3. It is less spread out than the population, and becomes narrower as n increases.

### 8.2.5 Standard error

The **standard deviation of the sampling distribution of a statistic** is called the **standard error (SE)** of that statistic. For the sample mean:

**SE(x̄) = σ/√n**

When σ is unknown (the usual case), it is estimated by **SE(x̄) = s/√n**.

Meaning and uses of standard error:

- It measures the **average size of the sampling error**, that is, how far x̄ typically falls from μ.
- A small SE means x̄ is a **reliable (precise)** estimate of μ. A large SE means the estimate is unreliable.
- SE **decreases as n increases**, because n is in the denominator under a square root. To halve the SE, the sample size must be made **four times** as large.
- SE is the denominator of test statistics such as t. Tests ask "how many standard errors away from μ is x̄?"

Do not confuse SD and SE. SD describes the spread of **individual values**. SE describes the spread of **sample means**.

**Example 8.13.** The marks of a large population of students have σ = 12. Find the standard error of the mean for samples of size (a) 36, (b) 144.

**Solution.** (a) SE = 12/√36 = 12/6 = 2. (b) SE = 12/√144 = 12/12 = 1. Making the sample 4 times larger halved the SE.

**Example 8.14.** The weights of apples in an orchard have σ = 9 g. How large a sample is needed so that the standard error of the mean is at most 1.5 g?

**Solution.** We need 9/√n ≤ 1.5, so √n ≥ 9/1.5 = 6, so n ≥ 36. The sample must contain at least 36 apples.

**Example 8.15.** A random sample of 16 pens from a lot has mean writing length 1,180 m and s = 120 m. Estimate the standard error of the mean.

**Solution.** SE = s/√n = 120/√16 = 120/4 = 30 m.

### 8.2.6 Central Limit Theorem (conceptual)

**Central Limit Theorem (CLT):** If random samples of size n are drawn from **any** population (of any shape) with mean μ and finite standard deviation σ, then, when n is large, the sampling distribution of x̄ is **approximately normal** with mean μ and standard deviation σ/√n. The approximation gets better as n increases.

Points to understand:

- The population itself need **not** be normal. It may be skewed (like incomes) or flat (like the throw of a die). The **sample means** still pile up in a bell shape.
- In practice, n ≥ 30 is usually treated as "large".
- If the population is already normal, x̄ is exactly normal for **every** sample size.
- The CLT explains why the normal distribution appears so often in statistics, and why we can make probability statements about x̄ (such as "about 95% of sample means lie within μ ± 1.96 SE").
- Example 8.11 shows the idea in miniature: a flat population gave a peaked, symmetric distribution of means even with n = 2.

**Example 8.16 (conceptual application).** The daily sales of a chain of shops are positively skewed, with mean ₹400 thousand and SD ₹60 thousand. A manager looks at the mean sales of random samples of 36 days. Describe the distribution of these sample means.

**Solution.** n = 36 is large, so by the CLT the sample mean is approximately normal even though daily sales are skewed. Its mean is μ = 400 and its standard error is σ/√n = 60/√36 = 10 (₹ thousand). About 95% of such sample means will lie within 400 ± 1.96 × 10, that is between ₹380.4 thousand and ₹419.6 thousand.

## 8.3 t-Test

### 8.3.1 Why a new test is needed

If σ is known, or the sample is large, the quantity z = (x̄ − μ)/(σ/√n) follows the standard normal distribution, and normal tables can be used. But in real life σ is usually **unknown**, and samples are often **small** (a factory cannot destroy 100 bulbs for every test). We then replace σ by its estimate s. For small n, s itself varies a lot from sample to sample, so the ratio (x̄ − μ)/(s/√n) is **more spread out** than a normal variable. Its exact distribution is the **t-distribution**.

### 8.3.2 Student's t-distribution

The t-distribution was discovered in 1908 by **William Sealy Gosset**, a chemist and statistician working at the Guinness brewery in Dublin. His employer did not allow staff to publish under their own names, so he wrote under the pen name **"Student"**. Hence the name **Student's t-distribution**. Gosset needed it to judge the quality of beer and barley from very small samples.

If a random sample of size n is drawn from a **normal population** with mean μ, then

t = (x̄ − μ)/(s/√n)

follows the t-distribution with **(n − 1) degrees of freedom**.

**Properties of the t-distribution:**

1. It is a **continuous**, **bell-shaped** distribution, **symmetric about t = 0**. So its mean, median and mode are all 0 (the mean exists for df > 1).
2. The variable t ranges from −∞ to +∞, and the curve approaches the horizontal axis on both sides without touching it.
3. It has only **one parameter**, the degrees of freedom (df = ν). There is a different t-curve for each df.
4. Compared with the standard normal curve, it is **lower at the centre and has heavier (fatter) tails**. Its variance is ν/(ν − 2) for ν > 2, which is always greater than 1 (the variance of Z). For example, for ν = 10 the variance is 10/8 = 1.25.
5. Because of the heavier tails, **t critical values are larger than z critical values** for the same level of significance (for example, 2.262 for df 9 against 1.96 for Z at 5%).
6. As df increases, the t-curve **approaches the standard normal curve**. For df about 30 or more, the two are almost the same, which is why the t-test is mainly used for small samples (n < 30).
7. The total area under the curve is 1, and areas under it give probabilities.

![The standard normal curve (solid) and the t-curve with 3 degrees of freedom (dashed). The t-curve has a lower peak and fatter tails, so more of its area lies far from 0.](diagrams/c12-applied-mathematics/ch08-t-vs-normal.svg)

### 8.3.3 Degrees of freedom

The **degrees of freedom (df)** is the number of values in a calculation that are free to vary once the restrictions on the data are fixed.

When we compute s, the deviations are measured from x̄, and they must satisfy one restriction: Σ(x − x̄) = 0. So once n − 1 deviations are known, the last one is fixed. Hence, for a one-sample t-test,

**df = n − 1**

**Example 8.17.** Five numbers have mean 10. Four of them are 8, 12, 9 and 7. Can the fifth be chosen freely? What is the df?

**Solution.** The total must be 5 × 10 = 50. The four numbers add to 36, so the fifth must be 50 − 36 = 14. Four values were free, one was forced. df = 5 − 1 = 4.

### 8.3.4 Null and alternate hypotheses

A **hypothesis** is a statement (claim) about a population parameter that we want to test.

- **Null hypothesis (H₀):** the claim of "no difference". It states that the population mean equals a specified value μ₀: **H₀: μ = μ₀**. Any difference between x̄ and μ₀ is assumed to be due to sampling fluctuation only. The test is carried out assuming H₀ is true.
- **Alternate hypothesis (H₁ or Hₐ):** what we accept if H₀ is rejected. In this syllabus we use the **non-directional (two-tailed)** alternative: **H₁: μ ≠ μ₀**. It does not say whether μ is greater or smaller than μ₀, only that it is different.

(A directional alternative such as μ > μ₀ or μ < μ₀ leads to a one-tailed test. It is not used in this chapter.)

**Example 8.18.** Write H₀ and H₁ for: "A company claims that its tea packets contain 250 g on average. A consumer forum wants to check the claim."

**Solution.** H₀: μ = 250 g (the claim is true). H₁: μ ≠ 250 g (the mean weight is different from 250 g).

### 8.3.5 Level of significance, critical region and critical value

- **Level of significance (α):** the maximum probability of rejecting H₀ when H₀ is actually true (this wrong decision is called a Type I error). It is fixed before the test. The usual levels are **5% (α = 0.05)** and **1% (α = 0.01)**. A 5% level means we accept a 5 in 100 risk of wrongly rejecting a true claim. The corresponding **confidence level** is 1 − α (95% or 99%).
- **Critical (rejection) region:** the set of values of the test statistic for which H₀ is rejected. For a two-tailed test, α is split equally into the two tails: α/2 in the left tail and α/2 in the right tail.
- **Acceptance region:** the remaining central region, where H₀ is not rejected.
- **Critical (table) value, t-critical:** the boundary value of t that separates the two regions. It depends on α and df, and is read from the t-table. For a two-tailed test at 5% with df 9, the area beyond ±2.262 is 0.025 on each side, so t-critical = 2.262.

![A t-curve with 9 degrees of freedom. The central area 0.95 between −2.262 and 2.262 is the region where H₀ is not rejected. The two shaded tails, each of area 0.025, form the rejection region of a two-tailed test at the 5% level.](diagrams/c12-applied-mathematics/ch08-two-tailed-rejection.svg)

### 8.3.6 The t-table

The table gives two-tailed critical values: the value t such that P(|T| ≥ t) = α. (Values computed from the t-distribution and rounded to 3 decimals. They agree with the standard printed tables.)

| df | 5% level (two-tailed) | 1% level (two-tailed) |
|---|---|---|
| 1 | 12.706 | 63.657 |
| 2 | 4.303 | 9.925 |
| 3 | 3.182 | 5.841 |
| 4 | 2.776 | 4.604 |
| 5 | 2.571 | 4.032 |
| 6 | 2.447 | 3.707 |
| 7 | 2.365 | 3.499 |
| 8 | 2.306 | 3.355 |
| 9 | 2.262 | 3.250 |
| 10 | 2.228 | 3.169 |
| 11 | 2.201 | 3.106 |
| 12 | 2.179 | 3.055 |
| 13 | 2.160 | 3.012 |
| 14 | 2.145 | 2.977 |
| 15 | 2.131 | 2.947 |
| 16 | 2.120 | 2.921 |
| 17 | 2.110 | 2.898 |
| 18 | 2.101 | 2.878 |
| 19 | 2.093 | 2.861 |
| 20 | 2.086 | 2.845 |
| 21 | 2.080 | 2.831 |
| 22 | 2.074 | 2.819 |
| 23 | 2.069 | 2.807 |
| 24 | 2.064 | 2.797 |
| 25 | 2.060 | 2.787 |
| 26 | 2.056 | 2.779 |
| 27 | 2.052 | 2.771 |
| 28 | 2.048 | 2.763 |
| 29 | 2.045 | 2.756 |
| 30 | 2.042 | 2.750 |
| ∞ (normal) | 1.960 | 2.576 |

How to read it: go down to the row of your df, then across to the column of your level. Example: n = 13 gives df = 12; t-critical = 2.179 at 5% and 3.055 at 1%. Notice that the values fall as df rises and approach the normal values 1.960 and 2.576.

### 8.3.7 The test statistic

For a one-sample t-test of H₀: μ = μ₀:

**t = (x̄ − μ₀)/(s/√n)**, with df = n − 1,

where x̄ = sample mean, μ₀ = hypothesised population mean, n = sample size and **s = √[Σ(x − x̄)²/(n − 1)]** (divisor n − 1). **This is the formula used throughout this chapter.**

**Equivalent form with the divisor-n SD.** Sometimes a question gives the SD of the sample calculated with divisor n; call it σₛ = √[Σ(x − x̄)²/n]. Since Σ(x − x̄)² = (n − 1)s² = nσₛ², we get s = σₛ√[n/(n − 1)], so

s/√n = σₛ√[n/(n − 1)]/√n = σₛ/√(n − 1).

Therefore **t = (x̄ − μ₀)√(n − 1)/σₛ**. Both forms give the same value of t. Use the first when s (divisor n − 1) is given or computed, and the second when the "standard deviation of the sample" is given with divisor n. If a question just says "standard deviation of the sample", read it carefully. In this chapter we state the divisor each time.

**Short-cut for computing s from raw data.** With an assumed mean A and d = x − A:

Σ(x − x̄)² = Σd² − (Σd)²/n, and s² = [Σd² − (Σd)²/n]/(n − 1).

(With A = 0 this is Σx² − (Σx)²/n.)

**Assumptions of the one-sample t-test:** the sample is random; the population is (approximately) normal; σ is unknown; the sample is small (n < 30).

### 8.3.8 Decision rule and steps of the test

**Decision rule (two-tailed):**

- If **|t| < t-critical**, the value falls in the acceptance region. The difference between x̄ and μ₀ is **not significant**; it may be due to sampling fluctuation. **Do not reject H₀.**
- If **|t| ≥ t-critical**, the value falls in the rejection region. The difference is **significant**. **Reject H₀** and accept H₁.

Note the wording: we say "do not reject H₀" (or "H₀ may be accepted"), not "H₀ is proved". The sample simply does not give enough evidence against it.

**Steps of a one-sample t-test:**

1. State H₀: μ = μ₀ and H₁: μ ≠ μ₀.
2. Fix the level of significance α (5% unless stated).
3. Compute x̄ and s (divisor n − 1) from the data.
4. Compute t = (x̄ − μ₀)/(s/√n).
5. Find df = n − 1 and the two-tailed critical value from the t-table.
6. Compare |t| with the critical value and decide.
7. Write the conclusion in the language of the problem.

### 8.3.9 Worked examples

**Example 8.19 (summary data, two levels).** A company claims that its LED bulbs last 1,250 hours on average. A random sample of 16 bulbs gave a mean life of 1,180 hours with s = 120 hours (divisor n − 1). Test the claim at (a) 5% and (b) 1% level of significance.

**Solution.** H₀: μ = 1,250 hours. H₁: μ ≠ 1,250 hours (two-tailed).
n = 16, x̄ = 1,180, s = 120.
SE = s/√n = 120/4 = 30.
t = (1,180 − 1,250)/30 = −70/30 = −2.333, so |t| = 2.333.
df = 16 − 1 = 15.
(a) At 5%, t-critical = 2.131. Since 2.333 > 2.131, **reject H₀**. The claim of 1,250 hours is not supported; the mean life appears to be different (lower).
(b) At 1%, t-critical = 2.947. Since 2.333 < 2.947, **do not reject H₀**. At the stricter 1% level the evidence is not strong enough to reject the claim.

This shows that the decision can depend on the level of significance chosen. That is why α must be fixed before the data are examined.

**Example 8.20 (raw data).** Tea packets are labelled 250 g. A consumer forum weighed 10 packets and found (in g): 248, 252, 247, 249, 251, 246, 250, 248, 245, 249. Is the label claim justified at the 5% level?

**Solution.** H₀: μ = 250 g. H₁: μ ≠ 250 g.
Σx = 2,485, n = 10, so x̄ = 248.5 g.

| x | x − x̄ | (x − x̄)² |
|---|---|---|
| 248 | −0.5 | 0.25 |
| 252 | 3.5 | 12.25 |
| 247 | −1.5 | 2.25 |
| 249 | 0.5 | 0.25 |
| 251 | 2.5 | 6.25 |
| 246 | −2.5 | 6.25 |
| 250 | 1.5 | 2.25 |
| 248 | −0.5 | 0.25 |
| 245 | −3.5 | 12.25 |
| 249 | 0.5 | 0.25 |
| Total | 0 | 42.5 |

s² = 42.5/9 = 4.722, so s = 2.173 g.
SE = 2.173/√10 = 2.173/3.162 = 0.687.
t = (248.5 − 250)/0.687 = −2.183, so |t| = 2.183.
df = 9; t-critical at 5% = 2.262.
Since 2.183 < 2.262, **do not reject H₀**. The shortfall of 1.5 g can be explained by chance variation; the label claim of 250 g is justified at the 5% level.

**Example 8.21 (divisor-n SD given).** A random sample of 9 students of a coaching centre scored a mean of 52 in a test, with standard deviation 6 calculated with divisor n. The state average for the test is 48. Do the centre's students differ significantly from the state average at the 5% level?

**Solution.** H₀: μ = 48. H₁: μ ≠ 48.
n = 9, x̄ = 52, σₛ = 6 (divisor n).
t = (x̄ − μ)√(n − 1)/σₛ = (52 − 48) × √8/6 = 4 × 2.828/6 = 1.886.
Check by the other form: s = 6 × √(9/8) = 6.364, s/√n = 6.364/3 = 2.121, t = 4/2.121 = 1.886. ✓ Same value.
df = 8; t-critical at 5% = 2.306.
Since 1.886 < 2.306, **do not reject H₀**. The centre's mean does not differ significantly from the state average; the 4-mark difference could be due to sampling.

**Example 8.22 (assumed-mean short-cut).** The weekly sales (₹ thousand) of a shop in 9 randomly chosen weeks were 42, 48, 45, 39, 51, 47, 44, 43, 46. The franchise company says its shops average ₹42 thousand a week. Test at the 5% and 1% levels whether this shop's mean differs from 42.

**Solution.** H₀: μ = 42. H₁: μ ≠ 42.
Take A = 44, d = x − 44:

| x | 42 | 48 | 45 | 39 | 51 | 47 | 44 | 43 | 46 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| d | −2 | 4 | 1 | −5 | 7 | 3 | 0 | −1 | 2 | 9 |
| d² | 4 | 16 | 1 | 25 | 49 | 9 | 0 | 1 | 4 | 109 |

x̄ = A + Σd/n = 44 + 9/9 = 45.
Σ(x − x̄)² = Σd² − (Σd)²/n = 109 − 81/9 = 109 − 9 = 100.
s² = 100/8 = 12.5, so s = 3.536.
SE = 3.536/√9 = 3.536/3 = 1.1785.
t = (45 − 42)/1.1785 = 2.546.
df = 8. At 5%, t-critical = 2.306. Since 2.546 > 2.306, **reject H₀** at 5%: the shop's mean sales differ significantly from ₹42 thousand (they are higher).
At 1%, t-critical = 3.355. Since 2.546 < 3.355, **do not reject H₀** at 1%.

**Example 8.23 (case-based).** A food-delivery app advertises an average delivery time of 30 minutes. A student records 12 of her orders (minutes): 34, 28, 31, 36, 29, 33, 38, 30, 35, 32, 37, 33. Test the claim at the 5% level. Would the decision change at 1%?

**Solution.** H₀: μ = 30 min. H₁: μ ≠ 30 min.
Σx = 396, n = 12, x̄ = 33.
Deviations x − 33: 1, −5, −2, 3, −4, 0, 5, −3, 2, −1, 4, 0.
Squares: 1, 25, 4, 9, 16, 0, 25, 9, 4, 1, 16, 0; total Σ(x − x̄)² = 110.
s² = 110/11 = 10, s = √10 = 3.162.
SE = 3.162/√12 = 3.162/3.464 = 0.913.
t = (33 − 30)/0.913 = 3.286.
df = 11. t-critical: 2.201 (5%), 3.106 (1%).
Since 3.286 > 2.201, **reject H₀** at 5%. Since 3.286 > 3.106, H₀ is rejected at 1% as well. The decision does not change. The mean delivery time is significantly different from 30 minutes; the sample suggests deliveries take longer than advertised.

**Example 8.24 (range of sample means).** A random sample of 25 items is to be drawn from a normal population to test H₀: μ = 60 at the 5% level. If s turns out to be 10, for what values of x̄ would H₀ be rejected?

**Solution.** SE = s/√n = 10/5 = 2. df = 24, t-critical = 2.064.
Reject H₀ if |x̄ − 60|/2 ≥ 2.064, that is |x̄ − 60| ≥ 4.128.
So H₀ is rejected if **x̄ ≤ 55.872 or x̄ ≥ 64.128**, and not rejected if 55.872 < x̄ < 64.128.

**Example 8.25 (reading the table).** Find the two-tailed critical values for (a) a sample of 20 at 5%, (b) a sample of 6 at 1%, (c) a sample of 31 at 5%, and compare (c) with the normal value.

**Solution.** (a) df = 19: 2.093. (b) df = 5: 4.032. (c) df = 30: 2.042, which is already close to the normal value 1.960. This shows that t approaches Z as df grows.

> **Not in scope:** the t-test comparing the means of two independent groups is not part of the 2026-27 Class XII syllabus.

## Summary

- A **population** is the whole group under study (size N); a **sample** is a part of it (size n). A **census** studies every unit; a **sample survey** studies a sample.
- Sampling saves time and cost, is the only option for destructive testing and infinite populations, and can give more carefully collected data.
- A **representative** sample mirrors the population. **Biased** sampling (judgement, convenience, voluntary response, faulty frame, non-response) gives systematically wrong results; **unbiased (random)** sampling gives every unit a fair chance.
- **Simple random sampling:** every unit and every sample has an equal chance; done by the **lottery method** or a **random number table** (skip numbers above N, 00 and repeats).
- **Systematic sampling:** k = N/n; choose a random start r from 1 to k; select r, r + k, r + 2k, …; beware periodicity in the list.
- A **parameter** (μ, σ, P) describes the population and is fixed but usually unknown; a **statistic** (x̄, s, p) describes a sample and varies from sample to sample.
- In this chapter s = √[Σ(x − x̄)²/(n − 1)]; the divisor-n SD σₛ satisfies s = σₛ√[n/(n − 1)].
- Generalising from a sample is limited by sampling error, bias, non-sampling error, the population actually sampled and time; conclusions are probable, not certain.
- **Statistical inference** = estimation + testing of hypotheses. A difference is **statistically significant** if it is too large to be explained by chance at the chosen level.
- The **sampling distribution of x̄** has mean μ and SD σ/√n; this SD is the **standard error**. SE falls as n rises (4 times n halves SE).
- **CLT:** for large n (n ≥ 30), x̄ is approximately normal with mean μ and SE σ/√n, whatever the shape of the population.
- **Student's t** (W. S. Gosset, 1908): symmetric about 0, bell-shaped, heavier tails than normal, one parameter df, tends to normal as df increases.
- One-sample t-test: H₀: μ = μ₀, H₁: μ ≠ μ₀, t = (x̄ − μ₀)/(s/√n), df = n − 1; if |t| < t-critical do not reject H₀, otherwise reject H₀.

## Key formulas

| Quantity | Formula |
|---|---|
| Sampling interval (systematic) | k = N/n |
| Systematic sample | r, r + k, r + 2k, …, r + (n − 1)k, with 1 ≤ r ≤ k |
| Number of samples (without replacement) | ᴺCₙ |
| Number of ordered samples (with replacement) | Nⁿ |
| Population mean and SD | μ = Σx/N, σ = √[Σ(x − μ)²/N] |
| Sample mean | x̄ = Σx/n = A + Σd/n |
| Sample SD (used in t-test) | s = √[Σ(x − x̄)²/(n − 1)] = √{[Σd² − (Σd)²/n]/(n − 1)} |
| Divisor-n sample SD | σₛ = √[Σ(x − x̄)²/n]; s = σₛ√[n/(n − 1)] |
| Mean of sampling distribution of x̄ | μ |
| Standard error of mean | SE = σ/√n (estimated by s/√n) |
| Sample size for a given SE | n ≥ (σ/SE)² |
| One-sample t statistic | t = (x̄ − μ₀)/(s/√n) |
| Equivalent form | t = (x̄ − μ₀)√(n − 1)/σₛ |
| Degrees of freedom | df = n − 1 |
| Decision (two-tailed) | numerical value of t (sign ignored) < t-critical: do not reject H₀; ≥ t-critical: reject H₀ |
| Common critical values | df 9: 2.262 (5%), 3.250 (1%); df 15: 2.131 (5%), 2.947 (1%); ∞: 1.960, 2.576 |

## Common mistakes

- Using divisor n for s and then also using √n in t = (x̄ − μ)/(s/√n). If σₛ (divisor n) is used, the denominator must be σₛ/√(n − 1). Mixing the two gives a wrong t.
- Taking df = n instead of n − 1 when reading the t-table.
- Reading the one-tailed column of a printed table for a two-tailed test. For a two-tailed test at 5%, use the value with 0.025 in each tail (2.262 for df 9, not 1.833).
- Comparing t (which may be negative) with the critical value without taking the absolute value. Always compare |t|.
- Writing "H₀ is proved" or "H₀ is true" when |t| < t-critical. The correct wording is "do not reject H₀" or "H₀ may be accepted".
- Writing H₁ as μ > μ₀ or μ < μ₀ when the question needs a non-directional test. In this syllabus, H₁: μ ≠ μ₀.
- In the random number table method, forgetting to skip numbers larger than N, 00 and repeated numbers.
- In systematic sampling, choosing the random start r larger than k, or starting always from 1 (the start must be random between 1 and k).
- Confusing standard deviation (spread of individual values) with standard error (spread of sample means).
- Thinking a larger population needs a proportionally larger sample. The SE depends on n, not on N (for large populations).
- Believing "statistically significant" means "large" or "important". It only means "unlikely to be due to chance at the chosen level".
- Saying the CLT makes the population normal. It is the distribution of the sample mean that becomes approximately normal.

## Exercise solutions

**1. Define population and sample. Distinguish between a census and a sample survey with one example of each.**

**Solution.** A population is the complete set of individuals or items about which information is required (size N). A sample is a part of the population selected to represent it (size n). In a census, data are collected from every unit of the population, for example the national population census that counts every person. In a sample survey, data are collected from a sample only and the results are generalised, for example a television rating agency recording the viewing of about 50 households in a town to estimate the viewing habits of all its households. A census is exact but costly and slow; a survey is quicker and cheaper but has sampling error.

**2. Give four reasons why sampling is preferred to a census.**

**Solution.** (i) Time: a sample can be studied quickly, giving timely results. (ii) Cost: fewer investigators and less material are needed. (iii) Destructive testing: when testing destroys the item (crash-testing helmets, life of batteries), only a sample can be tested. (iv) Infinite or inaccessible populations: all fish in a lake or all future buyers cannot be listed, so a sample is the only possibility. (Also: with a smaller workload, data can be collected more carefully, so non-sampling errors are reduced.)

**3. Classify each sample as biased or unbiased, with a reason.**
(a) To find the average daily water use of households of a city, only households of one posh colony are surveyed.
(b) A bank selects every 20th account from its list of 2,000 accounts after choosing the first account at random from 1 to 20.
(c) A radio station asks listeners to call in to give their opinion on a new traffic rule.
(d) Names of all 300 workers of a factory are put on slips, mixed and 15 are drawn blindly.

**Solution.** (a) Biased: wealthy households use more water than average, and other areas are left out. (b) Unbiased: systematic sampling with a random start; every account has an equal chance (1 in 20). (c) Biased: voluntary response; only people with strong opinions call in. (d) Unbiased: lottery method of simple random sampling.

**4. What is a representative sample? Explain with an example why a large sample may still be non-representative.**

**Solution.** A representative sample is one in which the important characteristics of the population (age, gender, income, region and so on) appear in about the same proportions as in the population. Size alone does not make a sample representative. For example, an online survey of 5,000 people about smartphone use would include only people who are already online, and would over-state smartphone ownership in a district where many villagers are offline. A smaller random sample from the voters' list would be more representative.

**5. Describe how the lottery method can be used to select 6 students out of a class of 50.**

**Solution.** (1) Assign roll numbers 1 to 50 to the students. (2) Write each number on a separate slip of identical size, colour and paper. (3) Fold the slips the same way, put them in a box and shake well. (4) Without looking, draw one slip and note its number; keep it aside (no replacement). (5) Mix again and repeat until 6 different slips have been drawn. The 6 students with these roll numbers form a simple random sample, since each student had an equal chance of selection.

**6. A group has 40 members numbered 01 to 40. Using the row of random numbers below, starting from the first digit and reading two digits at a time, select a random sample of 6 members.**
35623 01238 36077 76793 61730 48676 14116 96105

**Solution.** Two-digit numbers in order: 35, 62, 30, 12, 38, 36, 07, …
35 select; 62 skip (> 40); 30 select; 12 select; 38 select; 36 select; 07 select.
Sample: members **07, 12, 30, 35, 36, 38**.

**7. A list of 1,200 households is numbered 1 to 1,200. A systematic sample of 40 households is required. If the random start is 17, write the first five households selected and the last one.**

**Solution.** k = N/n = 1,200/40 = 30. The random start 17 lies between 1 and 30.
First five: 17, 47, 77, 107, 137.
Last (40th): 17 + 39 × 30 = 17 + 1,170 = 1,187.

**8. An auditor wants to check 5% of 600 invoices by systematic sampling. Find the sampling interval. If the 3rd invoice is selected first, which invoice will be the 12th in the sample, and which will be the last?**

**Solution.** n = 5% of 600 = 30. k = 600/30 = 20.
Sample: 3, 23, 43, …; 12th member = 3 + 11 × 20 = 223.
Last (30th) = 3 + 29 × 20 = 583.

**9. How many different samples of size 3 can be drawn from a population of 10 units (a) without replacement, (b) with replacement (ordered)?**

**Solution.** (a) ¹⁰C₃ = (10 × 9 × 8)/(3 × 2 × 1) = 120. (b) 10³ = 1,000.

**10. Explain the difference between a parameter and a statistic. Identify each: (a) the average age of all 85 employees of a firm is 34 years; (b) 12 out of 40 sampled customers were unhappy with the service; (c) the SD of marks of a random sample of 20 students is 7.4.**

**Solution.** A parameter is a measure of the population (μ, σ, P), fixed but usually unknown. A statistic is a measure computed from a sample (x̄, s, p) and varies from sample to sample; it is used to estimate the parameter. (a) Parameter (all employees). (b) Statistic: p = 12/40 = 0.3. (c) Statistic: s = 7.4.

**11. A random sample of 6 households spent the following amounts (₹ hundred) on milk in a week: 6, 9, 11, 8, 12, 14. Find the sample mean, s (divisor n − 1) and σₛ (divisor n), and verify s = σₛ√[n/(n − 1)].**

**Solution.** x̄ = 60/6 = 10. Deviations: −4, −1, 1, −2, 2, 4. Squares: 16, 1, 1, 4, 4, 16; Σ(x − x̄)² = 42.
s = √(42/5) = √8.4 = 2.898. σₛ = √(42/6) = √7 = 2.646.
Check: σₛ√(6/5) = 2.646 × 1.095 = 2.898 = s. ✓

**12. A population consists of 1, 3, 5. List all samples of size 2 drawn with replacement, and show that the mean of the sample means is μ and their SD is σ/√n.**

**Solution.** μ = 9/3 = 3; σ² = (4 + 0 + 4)/3 = 8/3, σ = 1.633.
Samples (9): (1,1), (1,3), (1,5), (3,1), (3,3), (3,5), (5,1), (5,3), (5,5).
Means: 1, 2, 3, 2, 3, 4, 3, 4, 5.
Mean of means = 27/9 = 3 = μ. ✓
Squared deviations from 3: 4, 1, 0, 1, 0, 1, 0, 1, 4; total 12. Variance = 12/9 = 4/3; SD = 1.155.
σ/√n = 1.633/√2 = 1.155. ✓

**13. The life of tyres made by a company has σ = 15 thousand km. (a) Find the SE of the mean for a sample of 25 tyres. (b) How large a sample is needed to make the SE 1.5 thousand km? (c) What happens to the SE if the sample size is made four times?**

**Solution.** (a) SE = 15/√25 = 15/5 = 3 thousand km. (b) 15/√n = 1.5 gives √n = 10, n = 100. (c) SE becomes σ/√(4n) = (σ/√n)/2, that is, it is halved (from 3 to 1.5 when n goes from 25 to 100).

**14. State the Central Limit Theorem. The weights of parcels handled by a courier are skewed, with mean 2.4 kg and SD 0.9 kg. Describe the distribution of the mean weight of random samples of 81 parcels.**

**Solution.** CLT: for large random samples from any population with mean μ and SD σ, the sample mean is approximately normally distributed with mean μ and SD σ/√n. Here n = 81 is large, so the mean weight is approximately normal (even though individual weights are skewed) with mean 2.4 kg and SE = 0.9/√81 = 0.9/9 = 0.1 kg. About 95% of such sample means will lie within 2.4 ± 1.96 × 0.1, that is between 2.204 kg and 2.596 kg.

**15. Explain (a) statistical inference, (b) statistical significance, (c) two limitations of generalising from a sample to a population.**

**Solution.** (a) Statistical inference is drawing conclusions about population parameters from sample statistics, with a probability statement of their reliability; it includes estimation and testing of hypotheses. (b) A difference between a sample result and a claimed value is statistically significant if it is too large to be explained by chance variation alone at the chosen level (such as 5%); otherwise it is not significant. (c) Any two: sampling error makes x̄ differ from μ; a biased sample cannot be corrected by calculation; the conclusion applies only to the population sampled and only at that time; conclusions are probable, never certain.

**16. Find the degrees of freedom and the two-tailed critical values at 5% and 1% for a one-sample t-test with (a) n = 13, (b) n = 26.**

**Solution.** (a) df = 12: 2.179 (5%), 3.055 (1%). (b) df = 25: 2.060 (5%), 2.787 (1%).

**17. The mean score of a random sample of 15 students in a reasoning test is 68, with s = 8 (divisor n − 1). Is this consistent with a population mean of 72? Use the 5% level.**

**Solution.** H₀: μ = 72; H₁: μ ≠ 72.
SE = 8/√15 = 8/3.873 = 2.066.
t = (68 − 72)/2.066 = −1.936; |t| = 1.936.
df = 14; t-critical (5%) = 2.145.
1.936 < 2.145, so **do not reject H₀**. The sample is consistent with a population mean of 72.

**18. A sample of 26 bolts has mean length 46.2 mm and standard deviation 5 mm calculated with divisor n. Test at 5% and 1% whether the population mean length can be 44 mm.**

**Solution.** H₀: μ = 44; H₁: μ ≠ 44.
t = (x̄ − μ)√(n − 1)/σₛ = (46.2 − 44) × √25/5 = 2.2 × 5/5 = 2.2.
df = 25. At 5%, t-critical = 2.060: 2.2 > 2.060, **reject H₀**. At 1%, t-critical = 2.787: 2.2 < 2.787, **do not reject H₀**.
So the mean differs significantly from 44 mm at the 5% level but not at the 1% level.

**19. A battery maker claims a mean life of 32 hours. Six batteries tested lasted 28, 32, 30, 27, 33, 30 hours. Test the claim at the 5% level.**

**Solution.** H₀: μ = 32; H₁: μ ≠ 32.
x̄ = 180/6 = 30. Deviations: −2, 2, 0, −3, 3, 0; squares: 4, 4, 0, 9, 9, 0; Σ = 26.
s² = 26/5 = 5.2, s = 2.280. SE = 2.280/√6 = 2.280/2.449 = 0.931.
t = (30 − 32)/0.931 = −2.148; |t| = 2.148.
df = 5; t-critical (5%) = 2.571.
2.148 < 2.571, so **do not reject H₀**. The claim of 32 hours cannot be rejected on this evidence.

**20. A juice machine is set to fill 500 ml. Eight bottles contained 497, 502, 495, 498, 501, 496, 499, 496 ml. Is the machine working properly? Use the 5% level.**

**Solution.** H₀: μ = 500 ml; H₁: μ ≠ 500 ml.
Σx = 3,984, x̄ = 498. Deviations: −1, 4, −3, 0, 3, −2, 1, −2; squares: 1, 16, 9, 0, 9, 4, 1, 4; Σ = 44.
s² = 44/7 = 6.286, s = 2.507. SE = 2.507/√8 = 2.507/2.828 = 0.8864.
t = (498 − 500)/0.8864 = −2.256; |t| = 2.256.
df = 7; t-critical (5%) = 2.365.
2.256 < 2.365, so **do not reject H₀**. The machine may be taken to be working properly.

**21. A bank says the average waiting time at its counter is 12 minutes. A consumer group timed 10 customers: 12, 15, 11, 14, 18, 13, 16, 12, 14, 15 minutes. Test the bank's statement at 5% and at 1%.**

**Solution.** H₀: μ = 12; H₁: μ ≠ 12.
x̄ = 140/10 = 14. Deviations: −2, 1, −3, 0, 4, −1, 2, −2, 0, 1; squares: 4, 1, 9, 0, 16, 1, 4, 4, 0, 1; Σ = 40.
s² = 40/9 = 4.444, s = 2.108. SE = 2.108/√10 = 0.667.
t = (14 − 12)/0.667 = 3.000.
df = 9: t-critical = 2.262 (5%), 3.250 (1%).
At 5%: 3.000 > 2.262, **reject H₀**; the waiting time differs significantly from 12 minutes. At 1%: 3.000 < 3.250, **do not reject H₀**.

**22. For testing H₀: μ = 50 at the 5% level with a sample of 16 and s = 8, find the range of sample means for which H₀ will not be rejected.**

**Solution.** SE = 8/√16 = 2. df = 15, t-critical = 2.131.
Do not reject if |x̄ − 50|/2 < 2.131, that is |x̄ − 50| < 4.262.
So 45.738 < x̄ < 54.262.

**23. State the properties of Student's t-distribution and explain why a t-test, not a z-test, is used for small samples.**

**Solution.** Properties: bell-shaped and symmetric about 0; mean 0; range −∞ to ∞; one parameter, df = n − 1; flatter at the centre with heavier tails than the standard normal curve (variance ν/(ν − 2) > 1); approaches the normal curve as df increases (almost the same for df ≥ 30). Reason: for small samples σ is unknown and must be replaced by s, which varies a lot from sample to sample. The statistic (x̄ − μ)/(s/√n) is then not normal but follows t with n − 1 df. Using z would give critical values that are too small (1.96 instead of, say, 2.262 for df 9), so true claims would be rejected too often.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** A researcher has a random sample of 12 observations from a normal population whose SD is unknown. Explain why she must use the t-distribution, and why her 5% two-tailed critical value is 2.201 and not 1.96.

::: solve
Step: σ is unknown, so it must be replaced by the sample estimate s with divisor n − 1.
Step: With only 12 values, s varies a lot between samples, so (x̄ − μ)/(s/√n) is more spread out than Z.
Step: This ratio follows Student's t with df = 12 − 1 = 11.
Step: The t-curve has heavier tails, so the 2.5% tail point is farther out: 2.201 for df 11, compared with 1.96 for Z.
Answer: Since σ is unknown, the researcher estimates it by s = √[Σ(x − x̄)²/(n − 1)]. For a small sample of 12, s itself fluctuates from sample to sample, so the statistic t = (x̄ − μ)/(s/√n) does not follow the normal distribution but Student's t-distribution with n − 1 = 11 degrees of freedom. The t-curve is symmetric like the normal curve but has fatter tails, so a larger value is needed to cut off 2.5% in each tail. From the t-table this is 2.201. Using 1.96 would reject a true H₀ more often than 5% of the time.
:::

**Q2.** A school has 400 students on a roll list and wants a systematic sample of 20. Find the sampling interval, write the sample if the random start is 13, and explain one situation in which this sample could be biased.

::: solve
Step: k = N/n = 400/20 = 20, and the random start must lie between 1 and 20; 13 is valid.
Step: Sample: 13, 33, 53, …, 13 + 19 × 20 = 393.
Step: Bias arises if the list repeats a pattern every 20 names, matching k.
Step: Example: if the roll list has 20 students per section arranged by rank, every pick would be the 13th-ranked student of a section.
Answer: The sampling interval is k = 400/20 = 20. With random start 13, the sample is 13, 33, 53, 73, 93, 113, 133, 153, 173, 193, 213, 233, 253, 273, 293, 313, 333, 353, 373 and 393 (the 20th unit is 13 + 19 × 20 = 393). Systematic sampling can be biased when the list has a periodic pattern that matches k. If each section has exactly 20 students listed in order of rank, every selected student would hold the same rank (13th) in his section, so the sample would not represent toppers or weaker students.
:::

### Long answer question (5 marks)

**Q3.** A rice mill packs bags labelled 5 kg. A consumer officer weighs 10 bags chosen at random and finds (in kg): 4.9, 5.1, 4.8, 4.7, 5.0, 4.9, 4.8, 4.6, 5.0, 4.7. Test at the 5% level whether the mean weight of bags is 5 kg. State your hypotheses, show all working and interpret the result. Would the conclusion change at the 1% level?

::: solve
Step: H₀: μ = 5 kg; H₁: μ ≠ 5 kg (two-tailed); α = 0.05; df = 10 − 1 = 9.
Step: Σx = 48.5, so x̄ = 4.85 kg; deviations from 4.85 give Σ(x − x̄)² = 0.225.
Step: s² = 0.225/9 = 0.025, s = 0.158 kg; SE = s/√n = 0.158/3.162 = 0.05 kg.
Step: t = (4.85 − 5)/0.05 = −3.0, so |t| = 3.0.
Step: t-critical (df 9): 2.262 at 5% and 3.250 at 1%.
Step: 3.0 > 2.262, so reject H₀ at 5%; 3.0 < 3.250, so H₀ is not rejected at 1%.
Answer: Let μ be the mean weight of all bags packed by the mill. We test H₀: μ = 5 kg (the label is correct) against the two-tailed alternative H₁: μ ≠ 5 kg at the 5% level of significance. Because the sample is small (n = 10) and the population SD is unknown, we use the one-sample t-test, t = (x̄ − μ)/(s/√n), with n − 1 = 9 degrees of freedom, assuming bag weights are normally distributed.
Answer: The total of the weights is 48.5 kg, so x̄ = 4.85 kg. The deviations from 4.85 are 0.05, 0.25, −0.05, −0.15, 0.15, 0.05, −0.05, −0.25, 0.15 and −0.15, and their squares add to 0.225. Hence s² = 0.225/9 = 0.025 and s = 0.158 kg. The standard error is s/√10 = 0.158/3.162 = 0.05 kg, so t = (4.85 − 5)/0.05 = −3.0 and |t| = 3.0. From the t-table, the two-tailed critical value for 9 df is 2.262 at 5%.
Answer: Since |t| = 3.0 is greater than 2.262, t falls in the rejection region, so H₀ is rejected at the 5% level. The shortfall of 0.15 kg is statistically significant and is unlikely to be due to chance; the bags appear to be under-filled, and the officer may ask the mill to adjust its machine. At the 1% level the critical value is 3.250. Since 3.0 is less than 3.250, H₀ would not be rejected at that stricter level. The conclusion therefore depends on the chosen level, which is why α must be fixed before testing.
:::

## Practice questions

1. (1 mark) What are the degrees of freedom for a one-sample t-test based on a sample of 18 observations?
2. (1 mark) Who introduced the t-distribution, and under what pen name?
3. (1 mark) A systematic sample of 45 is to be drawn from a list of 900 names. Find the sampling interval.
4. (1 mark) The population SD is 20. Find the standard error of the mean for a sample of 64.
5. (2 marks) Distinguish between a parameter and a statistic, giving the symbols for the mean and SD in each case.
6. (2 marks) State the Central Limit Theorem in words. Does it require the population to be normal?
7. (3 marks) A club has 30 members numbered 01 to 30. Using the row 31783 92918 07329 79748 56229 18557 89342 58481, reading two digits at a time from the start, select a simple random sample of 5 members. Explain each number you skip.
8. (3 marks) A sample of 10 observations has mean 27.5 and s = 3 (divisor n − 1). Test at 5% whether it could come from a population with mean 25.
9. (5 marks) The marks of 8 randomly chosen students in a new aptitude test are 62, 58, 71, 65, 60, 68, 64, 56. The test designer says the average for all students is 60. Test the claim at the 5% level of significance.
10. (Case-based, 4 marks) A mobile phone company claims its battery lasts 20 hours on a full charge. A tech magazine tests 17 phones and finds a mean life of 19.1 hours, with a standard deviation of 1.6 hours calculated with divisor n.
    (i) State the null and alternate hypotheses. (1)
    (ii) Find the degrees of freedom and the critical value at the 5% level. (1)
    (iii) Compute the test statistic and state the conclusion at 5%. Would it change at 1%? (2)

### Answers

1. df = n − 1 = 18 − 1 = **17**.
2. **William Sealy Gosset**, who published in 1908 under the pen name **"Student"** (hence Student's t-distribution).
3. k = N/n = 900/45 = **20**.
4. SE = σ/√n = 20/√64 = 20/8 = **2.5**.
5. A parameter is a fixed (usually unknown) measure of the whole population: mean μ, SD σ. A statistic is a measure calculated from a sample, which changes from sample to sample and is used to estimate the parameter: mean x̄, SD s (= √[Σ(x − x̄)²/(n − 1)]).
6. For large random samples (n ≥ 30) from any population with mean μ and SD σ, the sampling distribution of the sample mean is approximately normal with mean μ and standard error σ/√n. **No**, the population need not be normal; that is the strength of the theorem. (If the population is normal, x̄ is exactly normal for any n.)
7. Two-digit numbers: 31 (skip, > 30), 78 (skip, > 30), 39 (skip, > 30), **29** (select), **18** (select), **07** (select), 32 (skip), 97 (skip), 97 (skip), 48 (skip), 56 (skip), **22** (select), 91 (skip), 85 (skip), 57 (skip), 89 (skip), 34 (skip), **25** (select). Sample: members **07, 18, 22, 25, 29**.
8. H₀: μ = 25; H₁: μ ≠ 25. SE = 3/√10 = 3/3.162 = 0.9487. t = (27.5 − 25)/0.9487 = **2.635**. df = 9, t-critical (5%) = 2.262. Since 2.635 > 2.262, **reject H₀**: the sample is unlikely to come from a population with mean 25.
9. H₀: μ = 60; H₁: μ ≠ 60. Σx = 504, x̄ = 63. Deviations: −1, −5, 8, 2, −3, 5, 1, −7; squares: 1, 25, 64, 4, 9, 25, 1, 49; Σ(x − x̄)² = 178. s² = 178/7 = 25.43, s = 5.043. SE = 5.043/√8 = 5.043/2.828 = 1.783. t = (63 − 60)/1.783 = **1.683**. df = 7, t-critical (5%) = 2.365. Since 1.683 < 2.365, **do not reject H₀**. The designer's claim of an average of 60 is consistent with the sample.
10. (i) H₀: μ = 20 hours; H₁: μ ≠ 20 hours (two-tailed).
    (ii) df = 17 − 1 = **16**; t-critical at 5% = **2.120**.
    (iii) Since the SD is given with divisor n, t = (x̄ − μ)√(n − 1)/σₛ = (19.1 − 20) × √16/1.6 = −0.9 × 4/1.6 = **−2.25**, so |t| = 2.25. As 2.25 > 2.120, **reject H₀** at 5%: the mean battery life is significantly different from (less than) 20 hours. At 1%, t-critical = 2.921 and 2.25 < 2.921, so H₀ would **not** be rejected; the conclusion changes at the stricter level.
