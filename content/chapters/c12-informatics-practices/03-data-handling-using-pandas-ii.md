---
title: Data Handling using Pandas – II
chapter: 3
summary: Descriptive statistics (max, min, sum, count, mean, median, mode, quartiles, variance, standard deviation, describe), aggregation, sorting, GROUP BY (split–apply–combine), altering the index, reshaping with pivot and pivot_table, handling missing values, and moving data between Pandas and MySQL — every output computed on the NCERT unit-test case study, with all exercises solved.
---
## Chapter coverage

- ✅ 3.1 Introduction · the unit-test case study (Table 3.1: four students, three unit tests, five subjects)
- ✅ 3.2 Descriptive statistics · 3.2.1 max · 3.2.2 min · 3.2.3 sum · 3.2.4 count · 3.2.5 mean · 3.2.6 median · 3.2.7 mode · 3.2.8 quartile · 3.2.9 variance · 3.2.10 standard deviation · describe() · Programs 3.1–3.8 · Activities 3.1–3.4
- ✅ 3.3 Data aggregations · aggregate() with one and several functions, axis
- ✅ 3.4 Sorting a DataFrame · sort_values() with by, ascending, several columns · Program 3.9
- ✅ 3.5 GROUP BY functions · split–apply–combine · first(), size(), groups, get_group() · grouping on several columns · agg() · Program 3.10 · Activity 3.5
- ✅ 3.6 Altering the index · reset_index(), set_index(), drop
- ✅ 3.7 Other DataFrame operations · 3.7.1 reshaping data: pivot() and pivot_table() · Example 3.1 (store sales) · Program 3.11 · Activity 3.6
- ✅ 3.8 Handling missing values · 3.8.1 checking (isnull, any, sum) · 3.8.2 deleting (dropna) · 3.8.3 estimating (fillna with a constant, forward and backward fill) · Programs 3.12–3.13
- ✅ 3.9 Import and export of data between Pandas and MySQL · pymysql, sqlalchemy, create_engine · read_sql_query / read_sql_table / read_sql · to_sql with if_exists
- ✅ CBSE practical-list additions · drop_duplicates(), filtering by quantile
- ✅ NCERT exercise solutions (Q1 to Q14 and the auto-mpg case study)

> **CBSE 2026-27:** The theory syllabus for Unit 1 (25 marks) names Series and DataFrame creation, indexing, row/column operations and CSV import/export — the content of Chapter 2. The statistics, grouping, sorting, pivoting and missing-value tools of this chapter are **not listed as separate theory topics**, but the **practical list** asks for programs such as "group sales by category and total them", "filter values above a percentile", "remove duplicate rows" and "show a DataFrame's properties", and these methods are what you will use in your practical file and project. Learn them well for the practical exam (Pandas + Matplotlib programs: 8 marks) and the viva.

## 3.1 Introduction

Chapter 2 taught us to create Series and DataFrames and to select, add and delete data. Real analysis needs more: summarising thousands of numbers into a few meaningful ones, grouping, sorting, reshaping tables and dealing with gaps in the data. This chapter does that on one running example.

**Case study (Table 3.1):** the marks (out of 25) of four students in three unit tests (UT) in five subjects.

| Name | UT | Maths | Science | S.St | Hindi | Eng |
|---|---|---|---|---|---|---|
| Raman | 1 | 22 | 21 | 18 | 20 | 21 |
| Raman | 2 | 21 | 20 | 17 | 22 | 24 |
| Raman | 3 | 14 | 19 | 15 | 24 | 23 |
| Zuhaire | 1 | 20 | 17 | 22 | 24 | 19 |
| Zuhaire | 2 | 23 | 15 | 21 | 25 | 15 |
| Zuhaire | 3 | 22 | 18 | 19 | 23 | 13 |
| Ashravy | 1 | 23 | 19 | 20 | 15 | 22 |
| Ashravy | 2 | 24 | 22 | 24 | 17 | 21 |
| Ashravy | 3 | 12 | 25 | 19 | 21 | 23 |
| Mishti | 1 | 15 | 22 | 25 | 22 | 22 |
| Mishti | 2 | 18 | 21 | 25 | 24 | 23 |
| Mishti | 3 | 17 | 18 | 20 | 25 | 20 |

**Program 3.1 — create the DataFrame `df`:**

```python
import pandas as pd
marksUT = {'Name': ['Raman','Raman','Raman','Zuhaire','Zuhaire','Zuhaire',
                    'Ashravy','Ashravy','Ashravy','Mishti','Mishti','Mishti'],
           'UT': [1,2,3,1,2,3,1,2,3,1,2,3],
           'Maths':   [22,21,14,20,23,22,23,24,12,15,18,17],
           'Science': [21,20,19,17,15,18,19,22,25,22,21,18],
           'S.St':    [18,17,15,22,21,19,20,24,19,25,25,20],
           'Hindi':   [20,22,24,24,25,23,15,17,21,22,24,25],
           'Eng':     [21,24,23,19,15,13,22,21,23,22,23,20]}
df = pd.DataFrame(marksUT)
print(df)
```

## 3.2 Descriptive statistics

**Descriptive statistics** summarise a set of values: the largest and smallest, the total, the centre (mean, median, mode) and the spread (quartiles, variance, standard deviation). Pandas computes them column-wise by default (`axis=0`); `axis=1` computes them row-wise. Text columns are skipped with `numeric_only=True` (needed in pandas 2.x and later when the table has a text column such as Name).

![Statistics on a DataFrame run down each column with axis 0 and across each row with axis 1](diagrams/c12-informatics-practices/ch03-axis-stats.svg)

### 3.2.1 Calculating maximum values

```python
>>> print(df.max(numeric_only=True))
UT          3
Maths      24
Science    25
S.St       25
Hindi      25
Eng        24
dtype: int64
```

Highest marks in each subject in **UT 2** only (Program 3.2) — first select the rows, then take max:

```python
>>> dfUT2 = df[df.UT == 2]
>>> print(dfUT2[['Maths','Science','S.St','Hindi','Eng']].max())
Maths      24
Science    22
S.St       25
Hindi      25
Eng        24
```

`df.max(axis=1, numeric_only=True)` gives the maximum of each **row** (each student-test): 22, 24, 24, 24, 25, 23, 23, 24, 25, 25, 25, 25.

### 3.2.2 Calculating minimum values

`df.min(numeric_only=True)` → UT 1, Maths 12, Science 15, S.St 15, Hindi 15, Eng 13.

Mishti's minimum in each subject across the three tests (Program 3.3):

```python
>>> dfMishti = df.loc[df.Name == 'Mishti']
>>> print(dfMishti[['Maths','Science','S.St','Hindi','Eng']].min())
Maths      15
Science    18
S.St       20
Hindi      22
Eng        20
```

### 3.2.3 Calculating the sum of values

`df.sum(numeric_only=True)` → Maths 231, Science 237, S.St 245, Hindi 262, Eng 246 (and UT 24, which is meaningless — select only the subject columns to avoid it). With text columns, `sum()` without `numeric_only` would join the names into one long string.

Total marks of each student in each test (Program 3.4) — row-wise:

```python
>>> df['Total'] = df[['Maths','Science','S.St','Hindi','Eng']].sum(axis=1)
```

Totals by row: Raman 102, 104, 95; Zuhaire 102, 99, 95; Ashravy 99, 108, 100; Mishti 106, 111, 100.

**Activity 3.1 — total of Mishti's English marks:** `df[df.Name == 'Mishti']['Eng'].sum()` → 22 + 23 + 20 = **65**.

### 3.2.4 Calculating the number of values

`df.count()` gives the number of **non-missing** values in each column (12 each here); `df.count(axis=1)` gives it for each row (7 each). It differs from `size` only when there are NaNs.

### 3.2.5 Calculating the mean

The mean (average) = sum of values ÷ number of values.

```python
>>> print(df.mean(numeric_only=True))
Maths      19.250000
Science    19.750000
S.St       20.416667
Hindi      21.833333
Eng        20.500000
```

(Maths: 231 ÷ 12 = 19.25.) Ashravy's average across the five subjects in each test (Program 3.6): `df[df.Name=='Ashravy'][['Maths','Science','S.St','Hindi','Eng']].mean(axis=1)` → UT1 19.8, UT2 21.6, UT3 20.0 (99/5, 108/5, 100/5).

### 3.2.6 Calculating the median

The **median** is the middle value of the data **arranged in order**. For an odd number n of values it is the ((n+1)/2)th value; for an even n it is the average of the two middle values. It is not pulled by one very large or small value, unlike the mean.

`df.median(numeric_only=True)` → Maths 20.5, Science 19.5, S.St 20.0, Hindi 22.5, Eng 21.5.

Check Maths: sorted marks 12, 14, 15, 17, 18, 20, 21, 22, 22, 23, 23, 24 → 6th and 7th values are 20 and 21 → median 20.5.

Median of Maths in UT 1 (Program 3.7): `df[df.UT == 1].Maths.median()` → values 22, 20, 23, 15 → sorted 15, 20, 22, 23 → (20 + 22)/2 = **21.0**.

**Activity 3.2 — median of each row:** `df[['Maths','Science','S.St','Hindi','Eng']].median(axis=1)` (Raman UT1: 18, 20, 21, 21, 22 → 21).

### 3.2.7 Calculating the mode

The **mode** is the value that occurs **most often**. A set can have more than one mode; `mode()` returns all of them as a Series.

`df['Hindi'].mode()` → **24** (it occurs three times: Raman UT3, Zuhaire UT1, Mishti UT2).

**Activity 3.3 — mode of Maths marks:** `df['Maths'].mode()` → **22 and 23** (each occurs twice), so Maths is bimodal.

### 3.2.8 Calculating the quartiles

**Quartiles** divide ordered data into four equal parts: Q1 (25th percentile, `quantile(0.25)`) has a quarter of the values below it, Q2 = median (`quantile(0.5)`), and Q3 (`quantile(0.75)`) has three quarters below it. In general `quantile(q)` with 0 ≤ q ≤ 1 gives the value below which a fraction q of the data lies (pandas uses linear interpolation between neighbouring values).

```python
>>> print(df[['Maths','Science','S.St','Hindi','Eng']].quantile([0.25, 0.75]))
      Maths  Science   S.St  Hindi    Eng
0.25  16.50    18.00  18.75  20.75  19.75
0.75  22.25    21.25  22.50  24.00  23.00
```

Maths Q1: position = 0.25 × (12 − 1) = 2.75 in the sorted list (counting from 0) → between 15 (index 2) and 17 (index 3): 15 + 0.75 × 2 = 16.5.

**Practical use (CBSE list):** students in the top 25% of Maths scores: `df[df.Maths > df.Maths.quantile(0.75)]` → rows with Maths above 22.25: Zuhaire UT2 (23), Ashravy UT1 (23), Ashravy UT2 (24).

### 3.2.9 Calculating the variance

**Variance** measures how far values are spread from the mean: the average of the squared deviations from the mean. Pandas' `var()` divides by **n − 1** (sample variance).

`df[['Maths','Science','S.St','Hindi','Eng']].var()` → Maths 15.840909, Science 7.113636, S.St 9.901515, Hindi 9.969697, Eng 11.363636. Maths marks vary the most.

**Activity 3.4** — variance and standard deviation of 92, 95, 85, 80, 75, 50: mean = 477 ÷ 6 = 79.5; squared deviations 156.25, 240.25, 30.25, 0.25, 20.25, 870.25, total 1317.5. Sample variance (pandas `var()`, ÷ 5) = **263.5**, standard deviation = √263.5 ≈ **16.23**. (Dividing by n = 6 gives the population variance 219.58, which is what NumPy's `np.var()` returns by default.)

### 3.2.10 Calculating the standard deviation

**Standard deviation** = square root of the variance; it is in the same unit as the data, so it is easier to interpret. `df[...].std()` → Maths 3.98, Science 2.67, S.St 3.15, Hindi 3.16, Eng 3.37.

**describe()** gives count, mean, std, min, 25%, 50%, 75% and max for every numeric column in one call:

```python
>>> print(df.describe())
              UT      Maths   Science       S.St      Hindi        Eng
count  12.000000  12.000000  12.00000  12.000000  12.000000  12.000000
mean    2.000000  19.250000  19.75000  20.416667  21.833333  20.500000
std     0.852803   3.980064   2.66714   3.146667   3.157483   3.370999
min     1.000000  12.000000  15.00000  15.000000  15.000000  13.000000
25%     1.000000  16.500000  18.00000  18.750000  20.750000  19.750000
50%     2.000000  20.500000  19.50000  20.000000  22.500000  21.500000
75%     3.000000  22.250000  21.25000  22.500000  24.000000  23.000000
max     3.000000  24.000000  25.00000  25.000000  25.000000  24.000000
```

| Method | Gives | Maths value |
|---|---|---|
| max() / min() | largest / smallest | 24 / 12 |
| sum() | total | 231 |
| count() | number of non-NaN values | 12 |
| mean() | average | 19.25 |
| median() | middle value | 20.5 |
| mode() | most frequent value(s) | 22, 23 |
| quantile(q) | value below which a fraction q lies | Q1 16.5, Q3 22.25 |
| var() | spread (squared units) | 15.84 |
| std() | spread (same units) | 3.98 |
| describe() | summary of all the above | — |

## 3.3 Data aggregations

**Aggregation** applies one or more summary functions to a column or the whole DataFrame and returns a single value (per column) — it condenses data. `aggregate()` (alias `agg()`) takes the name of a function, or a list of names:

```python
>>> df.aggregate('max')                          # same as df.max()
>>> print(df[['Maths','Science','S.St','Hindi','Eng']].aggregate(['max', 'sum']))
     Maths  Science  S.St  Hindi  Eng
max     24       25    25     25   24
sum    231      237   245    262  246
>>> df['Maths'].aggregate(['max', 'min'])        # 24, 12
>>> df[['Maths','Science']].aggregate('sum', axis=1)   # row-wise: Maths + Science of each row
```

Functions can be 'max', 'min', 'sum', 'count', 'mean', 'median', 'std', 'var' and others.

## 3.4 Sorting a DataFrame

`sort_values(by=column, ascending=True)` arranges rows by the values of a column; `ascending=False` sorts in descending order. The original DataFrame is unchanged unless `inplace=True` is given or the result is reassigned.

```python
>>> print(df.sort_values(by=['Name']))           # alphabetically: Ashravy, Mishti, Raman, Zuhaire
>>> dfUT2 = df[df.UT == 2]
>>> print(dfUT2.sort_values(by=['Science'], ascending=False))   # Program 3.9: UT2 by Science, highest first
```

UT 2 Science marks: Raman 20, Zuhaire 15, Ashravy 22, Mishti 21 → descending: Ashravy 22, Mishti 21, Raman 20, Zuhaire 15.

**Sorting on several columns** — rows are sorted on the first column, and ties are broken by the next; each column can have its own direction:

```python
>>> df.sort_values(by=['Science', 'Hindi'], ascending=[True, False])
```

Science 18 occurs twice (Mishti UT3 with Hindi 25, Zuhaire UT3 with Hindi 23), so Mishti comes first because Hindi is sorted descending. `sort_index()` sorts by the row labels instead.

## 3.5 GROUP BY functions

`groupby()` follows the **split–apply–combine** strategy:

1. **Split** the data into groups by the values of one or more columns (e.g. by Name).
2. **Apply** a function to each group independently (mean, sum, max …).
3. **Combine** the results into a new DataFrame/Series.

![Split–apply–combine: the rows are split into one group per student, a function is applied to each group, and the results are combined into one table](diagrams/c12-informatics-practices/ch03-split-apply-combine.svg)

```python
>>> g1 = df.groupby('Name')
>>> g1.first()            # first row of each group
         UT  Maths  Science  S.St  Hindi  Eng
Name
Ashravy   1     23       19    20     15   22
Mishti    1     15       22    25     22   22
Raman     1     22       21    18     20   21
Zuhaire   1     20       17    22     24   19
>>> g1.size()             # rows in each group: 3 each
>>> g1.groups             # {'Ashravy': [6, 7, 8], 'Mishti': [9, 10, 11], 'Raman': [0, 1, 2], 'Zuhaire': [3, 4, 5]}
>>> g1.get_group('Raman') # all rows of one group (rows 0, 1, 2)
```

Group keys are sorted by default. **Grouping on several columns** — `df.groupby(['Name', 'UT'])` makes one group per student per test (12 groups of one row each here).

**Group-wise statistics:**

```python
>>> df.groupby('UT')[['Maths','Science','S.St','Hindi','Eng']].mean()
    Maths  Science   S.St  Hindi    Eng
UT
1   20.00    19.75  21.25  20.25  21.00
2   21.50    19.50  21.75  22.00  20.75
3   16.25    20.00  18.25  23.25  19.75
>>> df.groupby('UT').Maths.mean()      # only Maths: UT1 20.00, UT2 21.50, UT3 16.25
```

Average Maths fell to 16.25 in UT 3 — a signal for the teacher.

**Program 3.10 — several statistics per group with agg():**

```python
>>> df.groupby('Name').Maths.agg(['mean', 'var', 'std'])
              mean        var       std
Name
Ashravy  19.666667  44.333333  6.658328
Mishti   16.666667   2.333333  1.527525
Raman    19.000000  19.000000  4.358899
Zuhaire  21.666667   2.333333  1.527525
```

Ashravy's Maths marks (23, 24, 12) are the most inconsistent — large variance — while Mishti and Zuhaire are steady. `df.groupby('Name').Maths.quantile(0.5)` gives each student's median (Ashravy 23, Mishti 17, Raman 21, Zuhaire 22).

**Activity 3.5 — average Science marks in each UT:** `df.groupby('UT').Science.mean()` → UT1 19.75, UT2 19.50, UT3 20.00.

**CBSE practical — category totals:** with a sales table having columns Category and Amount, `sales.groupby('Category')['Amount'].sum()` gives the total sales of each category.

## 3.6 Altering the index

By default a DataFrame has the index 0, 1, 2 …. After filtering, the original labels remain (e.g. 1, 4, 7, 10 for UT 2 rows), which can be inconvenient.

```python
>>> dfUT2 = df[df.UT == 2]                      # index 1, 4, 7, 10
>>> dfUT2.reset_index(inplace=True)             # new index 0..3; old index kept as a column 'index'
>>> dfUT2.drop(columns=['index'], inplace=True) # remove that column
>>> dfUT2 = df[df.UT == 2].reset_index(drop=True)   # one step: renumber and discard the old index
>>> dfUT2.set_index('Name', inplace=True)       # make a column the index (Raman, Zuhaire, Ashravy, Mishti)
>>> dfUT2.reset_index(inplace=True)             # Name goes back to being a column
```

`set_index()` turns a column into the row labels (the column is removed from the data); `reset_index()` does the reverse and restores the default 0-based index.

## 3.7 Other DataFrame operations

### 3.7.1 Reshaping data

**Reshaping** changes the layout of a table — which values form rows and which form columns — without changing the data, so that it is easier to read or analyse. Pandas has two functions: `pivot()` and `pivot_table()`.

**Example 3.1 — sales of stores over three years:**

| Store | Year | Total_sales(Rs) | Total_profit(Rs) |
|---|---|---|---|
| S1 | 2016 | 12000 | 1100 |
| S4 | 2016 | 330000 | 5500 |
| S3 | 2016 | 420000 | 21000 |
| S1 | 2017 | 20000 | 32000 |
| S2 | 2017 | 10000 | 9000 |
| S3 | 2017 | 450000 | 45000 |
| S1 | 2018 | 30000 | 3000 |
| S2 | 2018 | 11000 | 1900 |
| S3 | 2018 | 89000 | 23000 |

**(A) pivot()** — `index` gives the new row labels, `columns` the new column labels, `values` the data to fill in:

```python
>>> pivot1 = salesdf.pivot(index='Store', columns='Year', values='Total_sales(Rs)')
>>> print(pivot1)
Year       2016      2017     2018
Store
S1      12000.0   20000.0  30000.0
S2          NaN   10000.0  11000.0
S3     420000.0  450000.0  89000.0
S4     330000.0       NaN      NaN
```

Now one row per store shows its sales trend at a glance. NaN appears where a store has no record for a year (S2 in 2016, S4 in 2017 and 2018). Passing a list to `values` (`values=['Total_sales(Rs)', 'Total_profit(Rs)']`) gives both measures, each with three year columns; leaving `values` out uses all remaining columns.

**Limitation:** `pivot()` needs each (index, column) pair to occur **only once**. If two rows had store S1 and year 2016, it raises **ValueError: Index contains duplicate entries, cannot reshape**.

**(B) pivot_table()** — works even with duplicate entries, because it **aggregates** them with `aggfunc` (default `'mean'`; also 'sum', 'max', 'min', 'count' …):

```python
>>> salesdf.pivot_table(index='Store', values='Total_sales(Rs)', aggfunc='sum')
       Total_sales(Rs)
Store
S1               62000
S2               21000
S3              959000
S4              330000
```

(S1: 12000 + 20000 + 30000 = 62000.) Several functions: `aggfunc=['sum', 'mean']` gives both, e.g. S3 mean sales 319666.67.

**Program 3.11 / Activity 3.6 — each student's Maths marks in each UT:**

```python
>>> df.pivot_table(index='Name', columns='UT', values='Maths')
UT          1     2     3
Name
Ashravy  23.0  24.0  12.0
Mishti   15.0  18.0  17.0
Raman    22.0  21.0  14.0
Zuhaire  20.0  23.0  22.0
```

| pivot() | pivot_table() |
|---|---|
| Only reshapes | Reshapes and aggregates |
| Fails if an index–column pair repeats | Handles repeats with aggfunc |
| No aggfunc | aggfunc default 'mean' |

## 3.8 Handling missing values

A **missing value** is a value that is not available for an attribute of a record — the student was absent, a sensor failed, a form field was left blank. Pandas shows it as **NaN**. Missing values can mislead analysis (a total treats them as absent, an average ignores them), so they must be found and handled. Two strategies: **drop** the rows/columns that have them, or **estimate** (fill) them.

Example (our own data, in the style of the NCERT unit-test table): Unit Test 4 marks, where Raman was absent for Maths, Science and English.

| Name | Maths | Science | S.St | Hindi | Eng |
|---|---|---|---|---|---|
| Raman | NaN | NaN | 18 | 21 | NaN |
| Zuhaire | 20 | 18 | 22 | 24 | 17 |
| Ashravy | 21 | 23 | 19 | 22 | 20 |
| Mishti | 19 | 20 | 23 | 21 | 24 |

### 3.8.1 Checking missing values

```python
>>> ut4.isnull()                 # True where a value is missing (Raman: Maths, Science, Eng)
>>> ut4['Science'].isnull().any()   # True — is any value missing in Science?
>>> ut4.isnull().any()           # per column: Maths True, Science True, S.St False, Hindi False, Eng True
>>> ut4.isnull().sum()           # missing count per column: Maths 1, Science 1, Eng 1, others 0
>>> ut4.isnull().sum().sum()     # total missing values: 3
```

`notnull()` is the opposite of `isnull()`.

**Programs 3.12–3.13 — percentage with missing marks treated as zero.** Each test is out of 5 × 25 = 125:

```python
>>> subj = ['Maths', 'Science', 'S.St', 'Hindi', 'Eng']
>>> (ut4[subj].sum(axis=1) / 125 * 100)       # sum() skips NaN, i.e. counts it as 0
```

→ Raman 31.2 (39/125), Zuhaire 80.8, Ashravy 84.0, Mishti 85.6. Raman's 31.2% is clearly unfair — he did not fail, he was absent — which shows why missing values need care.

### 3.8.2 Dropping missing values

`dropna()` removes every **row** that has at least one NaN; `dropna(axis=1)` removes every **column** that has one; `dropna(how='all')` removes only rows that are completely empty.

```python
>>> ut4.dropna()         # Raman's row is removed; 3 rows remain
>>> ut4.dropna(axis=1)   # only Name, S.St and Hindi remain
```

Dropping is simple but loses information (Raman's S.St and Hindi marks disappear too), so it suits large datasets with few gaps.

### 3.8.3 Estimating missing values

`fillna()` replaces NaN with an estimate:

```python
>>> ut4.fillna(0)        # absent = 0 marks
>>> ut4.ffill()          # forward fill ("pad"): copy the value from the row above
>>> ut4.bfill()          # backward fill: copy the value from the row below
>>> ut4['Maths'].fillna(ut4['Maths'].mean())   # replace with the column mean: (20+21+19)/3 = 20.0
```

NCERT writes `fillna(method='pad')` and `fillna(method='bfill')`; newer pandas uses the methods `ffill()` and `bfill()` directly. Here forward fill changes nothing for Raman, because his row is the first and has no row above it; backward fill gives him Zuhaire's 20, 18 and 17. Filling with the column mean (20.0 for Maths) is usually the more sensible estimate for marks. Which estimate is right depends on the data — that judgement is part of analysis.

### Removing duplicate rows (CBSE practical list)

```python
>>> df.duplicated()        # True for a row that repeats an earlier one
>>> df = df.drop_duplicates()   # keep the first copy of each row
>>> df.drop_duplicates(subset=['Name'])   # judge duplicates by the Name column only
```

## 3.9 Import and export of data between Pandas and MySQL

Data often lives in a database. Pandas can read a MySQL table into a DataFrame and write a DataFrame back as a table. Two extra libraries are needed:

```
pip install pymysql
pip install sqlalchemy
```

- **pymysql** — a driver that lets Python talk to a MySQL server.
- **sqlalchemy** — a toolkit that creates a database **engine** (a connection object) for many databases; Pandas uses this engine.

### 3.9.1 Importing data from MySQL to Pandas

```python
import pandas as pd
from sqlalchemy import create_engine
engine = create_engine('mysql+pymysql://root:yourpassword@localhost:3306/CARSHOWROOM')
# pattern: 'mysql+pymysql://username:password@host:port/database'
df1 = pd.read_sql_query('SELECT * FROM INVENTORY', engine)   # result of a query
df2 = pd.read_sql_table('INVENTORY', engine)                 # a whole table
df3 = pd.read_sql('SELECT CarName, Price FROM INVENTORY', engine)   # query or table name
print(df1)
```

- `read_sql_query(query, engine)` — runs a SELECT and returns its result.
- `read_sql_table(table_name, engine)` — reads a whole table.
- `read_sql(query_or_table, engine)` — accepts either.
- `localhost` means the MySQL server on the same computer; 3306 is MySQL's default port.

### 3.9.2 Exporting data from Pandas to MySQL

```python
df.to_sql('showroom_info', engine, if_exists='replace', index=False)
```

`if_exists` decides what happens if the table already exists:

| Value | Effect |
|---|---|
| `'fail'` (default) | raises an error and writes nothing |
| `'replace'` | drops the old table and creates a new one with this data |
| `'append'` | adds the rows to the existing table |

`index=False` stops the DataFrame's row labels from being written as an extra column.

## Key terms

- **Descriptive statistics** — values that summarise data (mean, median, mode, spread).
- **Quartile** — values dividing ordered data into four equal parts (Q1, Q2 = median, Q3).
- **Variance / standard deviation** — measures of spread; std = √variance.
- **Aggregation** — condensing data with summary functions.
- **Split–apply–combine** — the GROUP BY strategy.
- **Pivot** — reshaping rows into columns; **pivot_table** also aggregates.
- **NaN** — missing value; **dropna/fillna** — remove/estimate missing values.
- **Engine** — sqlalchemy connection object used by read_sql/to_sql.

## Summary / Key points to remember

- Statistics run column-wise by default; axis=1 makes them row-wise; numeric_only=True skips text columns.
- Median: middle of sorted values (average of the two middle values for even n). Mode may have several values.
- var() and std() in pandas divide by n − 1.
- describe() reports count, mean, std, min, quartiles and max.
- sort_values(by, ascending) — lists allowed for several columns.
- groupby() splits, a function applies, results combine; get_group(), size(), first(), agg().
- pivot() reshapes but fails on duplicate pairs; pivot_table() aggregates with aggfunc (default mean).
- isnull().sum() counts gaps; dropna() deletes; fillna()/ffill()/bfill() estimate.
- create_engine('mysql+pymysql://user:pwd@host:port/db'); read_sql_query / read_sql_table; to_sql(if_exists=fail/replace/append).

## Common mistakes in the exam

1. Saying the median is "the middle of the unsorted list" — always sort first.
2. Saying pivot() can handle duplicate index–column pairs.
3. Forgetting that `sort_values()` does not change the original unless reassigned or inplace=True.
4. Using `df.mean()` on a DataFrame with a Name column without `numeric_only=True` in new pandas.
5. Writing `to_sql(..., if_exists='update')` — the options are fail, replace, append.
6. Treating NaN as 0 without saying so — the meaning of a result changes.

## NCERT exercise solutions

**Q1. Write the statement to install the Python connector to connect MySQL with Python.**
`pip install pymysql` (typed at the command prompt; sqlalchemy is installed with `pip install sqlalchemy`).

**Q2. Explain the difference between pivot() and pivot_table() with an example.**
Both reshape a DataFrame by taking one column's values as the new row labels and another's as the new column labels. `pivot()` only rearranges data and requires every index–column combination to be unique; if, for example, store S1 had two rows for 2016, `salesdf.pivot(index='Store', columns='Year', values='Total_sales(Rs)')` would raise "Index contains duplicate entries". `pivot_table()` also aggregates: duplicate combinations are combined with `aggfunc` (default mean), so `salesdf.pivot_table(index='Store', columns='Year', values='Total_sales(Rs)', aggfunc='sum')` works even with repeats, and `salesdf.pivot_table(index='Store', values='Total_sales(Rs)', aggfunc='sum')` gives S1 62000, S2 21000, S3 959000, S4 330000.

**Q3. What is sqlalchemy?**
SQLAlchemy is a Python library (an SQL toolkit and object-relational mapper) that provides a common way to connect Python programs to many relational databases. Its `create_engine()` function creates an engine — a connection object for a database URL such as `mysql+pymysql://root:pwd@localhost:3306/CARSHOWROOM` — which Pandas uses in `read_sql()` and `to_sql()`.

**Q4. Can you sort a DataFrame with respect to multiple columns?**
Yes. Pass a list of columns to `by`; rows are sorted on the first column and ties are broken by the next, and `ascending` can be a matching list: `df.sort_values(by=['Science', 'Hindi'], ascending=[True, False])` sorts by Science (low to high) and, for equal Science marks, by Hindi (high to low).

**Q5. What are missing values? What are the strategies to handle them?**
Missing values are values that are not available for some attributes of some records (shown as NaN in Pandas) — e.g. a student absent for a test. Strategies: (i) **drop** them — remove the rows (`dropna()`) or columns (`dropna(axis=1)`) that contain NaN, suitable when few values are missing; (ii) **estimate** them — replace NaN with a suitable value using `fillna()`: a constant such as 0, the column mean/median, or the previous or next value (`ffill()`/`bfill()`).

**Q6. Define the following terms: median, standard deviation, variance.**
- **Median** — the middle value of data arranged in ascending or descending order; for an even number of values, the average of the two middle values (median of 15, 20, 22, 23 is 21).
- **Variance** — the average of the squared differences of the values from their mean; it measures how spread out the data is (pandas `var()` divides by n − 1).
- **Standard deviation** — the positive square root of the variance; it measures spread in the same unit as the data (`std()`).

**Q7. What do you understand by the term MODE? Name the function used to calculate it.**
The mode is the value that appears most frequently in a set of data; there may be more than one mode. In Pandas it is calculated with `mode()`, e.g. `df['Hindi'].mode()` → 24.

**Q8. Write the purpose of data aggregation.**
Data aggregation summarises a large amount of data into a few meaningful values by applying functions such as sum, mean, max, min or count to a column, a group or the whole dataset. It turns raw data into information for decisions — e.g. total sales of each store, average marks of each test — and is done with `aggregate()`/`agg()` or with groupby.

**Q9. Explain the concept of GROUP BY with an example.**
GROUP BY splits the rows into groups according to the values of one or more columns, applies a function to each group separately, and combines the results (split–apply–combine). Example: `df.groupby('UT').Maths.mean()` splits the unit-test table into three groups (UT 1, 2, 3), takes the mean Maths marks in each and returns UT1 20.00, UT2 21.50, UT3 16.25.

**Q10. Write the steps required to read data from a MySQL database into a DataFrame.**
1. Install the libraries: `pip install pymysql sqlalchemy`.
2. Import them: `import pandas as pd` and `from sqlalchemy import create_engine`.
3. Create an engine with the connection URL: `engine = create_engine('mysql+pymysql://root:pwd@localhost:3306/CARSHOWROOM')`.
4. Read with `df = pd.read_sql_query('SELECT * FROM INVENTORY', engine)` (or `read_sql_table('INVENTORY', engine)`).
5. Display or process the DataFrame: `print(df)`.

**Q11. Explain the importance of reshaping data with an example.**
Data is often recorded in a "long" form (one row per store per year), which is hard to compare. Reshaping rearranges it into a layout that suits the analysis without changing the data. Example: `salesdf.pivot(index='Store', columns='Year', values='Total_sales(Rs)')` turns nine rows into a 4 × 3 table with one row per store, so S3's fall from 450000 (2017) to 89000 (2018) is visible at a glance, and gaps (S4 after 2016) show up as NaN.

**Q12. Why is estimation an important concept in data analysis?**
Dropping every record with a missing value can throw away a lot of useful data and bias the result (Raman's S.St and Hindi marks would be lost). Estimating missing values — with the mean, median, a neighbouring value or a constant — keeps the record and gives a reasonable approximation, so totals, averages and charts are not distorted. Choosing a sensible estimate is therefore an important part of preparing data for analysis.

**Q13. Product table** (Item, Company, Rupees, USD):

(a) Create the DataFrame:

```python
import pandas as pd
prod = pd.DataFrame({'Item': ['TV', 'TV', 'TV', 'AC'],
                     'Company': ['LG', 'VIDEOCON', 'LG', 'SONY'],
                     'Rupees': [12000, 10000, 15000, 14000],
                     'USD': [700, 650, 800, 750]})
```

(b) Add new rows (sample values): `prod.loc[4] = ['AC', 'LG', 13000, 720]` and `prod.loc[5] = ['TV', 'SONY', 16000, 850]` (or `pd.concat` with a DataFrame of new rows).

(c) Maximum price of LG TVs: `prod[(prod.Item == 'TV') & (prod.Company == 'LG')].Rupees.max()` → **15000**.

(d) Sum of all products: `prod[['Rupees', 'USD']].sum()` → Rupees 80000, USD 4470 (with the two new rows; for the original four rows: 51000 and 2900).

(e) Median of the USD prices of Sony products: `prod[prod.Company == 'SONY'].USD.median()` → (750 + 850)/2 = **800.0** (with the new Sony TV; 750 for the original table).

(f) Sort by Rupees and transfer to MySQL:

```python
prod = prod.sort_values(by='Rupees')
from sqlalchemy import create_engine
engine = create_engine('mysql+pymysql://root:pwd@localhost:3306/shop')
prod.to_sql('product', engine, if_exists='replace', index=False)
```

Sorted order: VIDEOCON TV 10000, LG TV 12000, LG AC 13000, SONY AC 14000, LG TV 15000, SONY TV 16000.

(g) Create a new DataFrame with new values and transfer it to MySQL: `newprod = pd.DataFrame({'Item': ['Fridge'], 'Company': ['LG'], 'Rupees': [22000], 'USD': [1250]})` then `newprod.to_sql('product', engine, if_exists='append', index=False)` (append adds the rows to the existing table).

**Q14. Student table** (Name, Degree, Score) with NaN entries:

(a) Create it:

```python
import pandas as pd, numpy as np
st = pd.DataFrame({'Name': ['Aparna','Pankaj','Ram','Ramesh','Naveen','Krrishnav','Bhawna'],
                   'Degree': ['MBA','BCA','M.Tech','MBA',np.nan,'BCA','MBA'],
                   'Score': [90.0, np.nan, 80.0, 98.0, 97.0, 78.0, 89.0]})
```

(b) Each degree with its maximum score: `st.groupby('Degree').Score.max()` → BCA 78.0, M.Tech 80.0, MBA 98.0 (Naveen's row is left out because his degree is NaN; Pankaj's NaN score is skipped).

(c) Replace the missing score with 76: `st['Score'] = st['Score'].fillna(76)` → Pankaj 76.0.

(d) Set Name as the index: `st = st.set_index('Name')`.

(e) Average score of each student by name and degree: `st.groupby(['Name', 'Degree']).Score.mean()` → Aparna MBA 90.0, Bhawna MBA 89.0, Krrishnav BCA 78.0, Pankaj BCA 76.0, Ram M.Tech 80.0, Ramesh MBA 98.0 (Naveen is excluded because his Degree is NaN).

(f) Number of students in MBA: `(st['Degree'] == 'MBA').sum()` or `st[st.Degree == 'MBA'].shape[0]` → **3**.

(g) Mode of BCA marks: `st[st.Degree == 'BCA'].Score.mode()` → **76.0 and 78.0** — each occurs once, so both are returned (no single mode).

**Case study — the auto-mpg dataset** (398 cars; columns mpg, cylinders, displacement, horsepower, weight, acceleration, model year, origin, car name; from the UCI Machine Learning Repository):

```python
import pandas as pd
autodf = pd.read_csv('auto-mpg.csv')                  # 1. load
print(autodf.describe())                              # 2. describe
print(autodf.head(10))                                # 3. first 10 rows
print(autodf.isnull().sum())                          # 4. attributes with missing values
filled  = autodf.ffill()                              #    (a) fill with the preceding value
dropped = autodf.dropna()                             #    (b) drop rows with missing values
print(autodf[autodf.mpg == autodf.mpg.max()])         # 5. car with the highest mileage
print(autodf.groupby('cylinders').displacement.mean())   # 6. mean displacement per cylinder count
print(autodf.cylinders.mean())                        # 7. average number of cylinders
print((autodf.weight > autodf.weight.mean()).sum())   # 8. cars heavier than average
```

Note for step 4: in the original UCI file, missing horsepower values are written as "?" (in 6 records), so read the file with `pd.read_csv('auto-mpg.csv', na_values='?')` to make Pandas treat them as NaN. Exact numerical answers depend on the copy of the file you download, so run the program and report its output.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** For the case-study DataFrame, Maths has mean 19.25 and median 20.5, while Science has standard deviation 2.67 and Maths 3.98. What do these numbers tell a teacher about the class's Maths performance?

::: solve
Step: The mean (19.25) is below the median (20.5), so a few low scores pull the average down.
Step: The low scores are 12 (Ashravy UT3) and 14 (Raman UT3), far below the rest.
Step: Maths has a larger standard deviation (3.98) than Science (2.67), so Maths marks are more spread out.
Step: So most students are doing fine in Maths, but performance is inconsistent and UT3 needs attention.
Answer: The median of 20.5 shows that half the Maths scores are above 20.5 out of 25, but the mean is only 19.25 because a few very low marks — 12 by Ashravy and 14 by Raman, both in UT 3 — pull the average down; the mean is sensitive to extreme values, the median is not. Maths also has the largest standard deviation (3.98 against 2.67 for Science), meaning its marks are the most spread out. The teacher should conclude that most students are doing well, but results are inconsistent, and the dip in UT 3 (group mean 16.25) should be investigated.
:::

**Q2.** A shop's sales table has columns Store, Year and Sales, and store S1 has two rows for 2016 (two branches). Explain what happens with `pivot()` and how `pivot_table()` solves it.

::: solve
Step: pivot() places each (Store, Year) value in exactly one cell of the new table.
Step: Two rows for (S1, 2016) would need two values in one cell, so pivot() raises "Index contains duplicate entries".
Step: pivot_table() aggregates duplicate pairs with aggfunc before placing them.
Step: With aggfunc='sum', S1's two 2016 figures are added into one cell.
Answer: pivot() only rearranges data: every combination of the index value (Store) and the column value (Year) must be unique, because it becomes exactly one cell. Since S1 has two rows for 2016, pandas cannot decide which value to place in the S1–2016 cell and raises "ValueError: Index contains duplicate entries, cannot reshape". pivot_table() first aggregates the duplicate rows using aggfunc and then reshapes. Writing `df.pivot_table(index='Store', columns='Year', values='Sales', aggfunc='sum')` adds the two branch figures into one total for S1 in 2016 (the default aggfunc, mean, would average them instead).
:::

### Long answer question (5 marks)

**Q3.** Using the Unit Test 4 table in which Raman has NaN in Maths, Science and English, compare three ways of handling the missing marks — treating them as 0, dropping the row, and filling with the column mean — by their effect on Raman's percentage and the class Maths average. Which would you recommend, and why?

::: solve
Step: As 0: Raman's total = 18 + 21 = 39 out of 125 → 31.2%; class Maths average = (0 + 20 + 21 + 19)/4 = 15.
Step: Dropping (dropna) removes Raman entirely: Maths average = (20 + 21 + 19)/3 = 20, but his S.St and Hindi marks are lost.
Step: Mean fill: Maths 20.0, Science 20.33, Eng 20.33 for Raman → total ≈ 99.7 → about 79.7%.
Step: Filling with 0 punishes absence as failure; dropping loses data; mean-fill keeps the record with a fair estimate.
Step: Recommend dropping or mean-fill for class statistics and marking Raman "absent" rather than 0 for the report card.
Answer: Missing values must be handled before analysis because each method changes the result. Using `fillna(0)` treats an absence as zero marks: Raman's total becomes 18 + 21 = 39 out of 125, i.e. 31.2%, and the class Maths average falls to (0 + 20 + 21 + 19)/4 = 15, which wrongly suggests the class did badly.
Answer: `dropna()` removes Raman's whole row. The class Maths average becomes (20 + 21 + 19)/3 = 20.0, which correctly describes the students who wrote the test, but we also lose Raman's genuine S.St (18) and Hindi (21) marks and cannot compute any percentage for him. Filling with column means (`fillna(df.mean(numeric_only=True))`) gives him Maths 20.0, Science (18 + 23 + 20)/3 ≈ 20.33 and English (17 + 20 + 24)/3 ≈ 20.33, a total of about 99.7, i.e. about 79.7%, and leaves the class Maths average unchanged at 20.
Answer: For class statistics, dropping the absent student or filling with the mean gives an undistorted picture, while filling with 0 does not. For Raman's own report card no estimate should be shown as a real score; he should be marked absent or given a re-test. The lesson is that the estimate depends on the purpose: data analysts choose and state their method, because it changes the conclusions.
:::

## Practice questions

1. (1 mark) Which method gives count, mean, std, min, quartiles and max in one call?
2. (1 mark) What is the default value of `aggfunc` in `pivot_table()`?
3. (1 mark) Which `if_exists` option of `to_sql()` adds rows to an existing table?
4. (2 marks) Find the median and mode of 7, 3, 9, 3, 5, 8.
5. (2 marks) Write statements to (a) count the missing values in each column of df, (b) replace all missing values with 0.
6. (3 marks) For `emp` with columns Dept and Salary, write statements to show (a) the total salary of each department, (b) the number of employees in each department, (c) departments sorted by total salary, highest first.
7. (3 marks) Using the case-study df, write the output of `df.groupby('Name').Eng.max()` and `df[df.UT==3].Hindi.mean()`.
8. (4 marks) Explain the split–apply–combine strategy with a diagram-style example of your own.

### Answers

1. `describe()`.
2. `'mean'`.
3. `'append'`.
4. Sorted: 3, 3, 5, 7, 8, 9 → median = (5 + 7)/2 = 6; mode = 3 (occurs twice).
5. (a) `df.isnull().sum()` (b) `df = df.fillna(0)`.
6. (a) `emp.groupby('Dept')['Salary'].sum()` (b) `emp.groupby('Dept').size()` or `emp.groupby('Dept')['Salary'].count()` (c) `emp.groupby('Dept')['Salary'].sum().sort_values(ascending=False)`.
7. Eng max per student: Ashravy 23, Mishti 23, Raman 24, Zuhaire 19. UT 3 Hindi mean = (24 + 23 + 21 + 25)/4 = 23.25.
8. Example: a canteen's bills with columns Item (Tea, Samosa, Tea, Juice, Samosa) and Amount (10, 15, 10, 30, 15). **Split** by Item into three groups: Tea [10, 10], Samosa [15, 15], Juice [30]. **Apply** sum to each: Tea 20, Samosa 30, Juice 30. **Combine** into one Series indexed by Item: Juice 30, Samosa 30, Tea 20 (keys sorted). Code: `bills.groupby('Item')['Amount'].sum()`. The same pattern answers "total per category" questions in sales, marks or expenses data.
