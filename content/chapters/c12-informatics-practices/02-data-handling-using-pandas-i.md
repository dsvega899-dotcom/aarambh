---
title: Data Handling using Pandas – I
chapter: 2
summary: Python libraries for data, Pandas Series (creation, indexing, slicing, attributes, head/tail/count, arithmetic with alignment) and DataFrames (creation in six ways, adding/deleting/renaming rows and columns, loc and Boolean indexing, slicing, joining, attributes, iteration), CSV import/export, and Series vs NumPy arrays — with every NCERT exercise solved and every output run.
---
## Chapter coverage

- ✅ 2.1 Introduction to Python libraries · NumPy, Pandas, Matplotlib · Pandas vs NumPy · 2.1.1 Installing Pandas · 2.1.2 Data structures in Pandas
- ✅ 2.2 Series · 2.2.1 creation (A) from scalar values / lists (B) from NumPy arrays (C) from a dictionary · 2.2.2 accessing elements (A) indexing (B) slicing · 2.2.3 attributes · 2.2.4 methods head(), tail(), count() · 2.2.5 mathematical operations (add, sub, mul, div with fill_value)
- ✅ 2.3 DataFrame · 2.3.1 creation (A) empty (B) NumPy arrays (C) list of dictionaries (D) dictionary of lists (E) list of Series (F) dictionary of Series · 2.3.2 operations on rows and columns (add column, add row, delete, rename rows, rename columns) · 2.3.3 label-based and Boolean indexing · 2.3.4 slicing · 2.3.5 joining (append / concat) · 2.3.6 attributes
- ✅ CBSE additions · DataFrame from a text/CSV file · display and iteration (iterrows, items) · head() and tail() of DataFrames · iloc
- ✅ 2.4 Importing and exporting data between CSV files and DataFrames · read_csv (sep, header, names) · to_csv (sep, header, index)
- ✅ 2.5 Pandas Series vs NumPy ndarray
- ✅ NCERT exercise solutions (Q1 to Q11, every part)

> **CBSE 2026-27:** Pandas is part of Unit 1, *Data Handling using Pandas and Data Visualization* — **25 theory marks** — and 8 practical marks are for Pandas and Matplotlib programs (the practical file needs at least 15 Pandas programs). The syllabus lists: Series creation from ndarray, dictionary and scalar value; mathematical operations; head and tail; selection, indexing and slicing; DataFrame creation from a dictionary of Series, a list of dictionaries and text/CSV files; display; iteration; operations on rows and columns (add, select, delete, rename); head and tail; indexing using labels and Boolean indexing; importing/exporting between CSV files and DataFrames. The 2026-27 sample paper asked about Series slicing (label vs position), a Series built from a scalar, adding Series with non-matching indices, drop() and axis, to_csv(index=False), head(), Boolean indexing, a DataFrame from a list of dictionaries, read_csv(sep), and a 5-mark program building a DataFrame from a dictionary of Series.

> **Version note:** NCERT was written for pandas 1.x. Three things behave differently in today's pandas (2.x/3.x): `s[1]` on a Series with text labels no longer means "position 1" — use `s.iloc[1]`; `DataFrame.append()` was removed in pandas 2.0 — use `pd.concat()`; and pandas 3 prints the type of text data as `str` instead of `object`. These notes show the NCERT form for the exam and the modern form so your programs run.

## 2.1 Introduction to Python libraries

Python has thousands of free **libraries** (packages of ready-made modules). Three are used for data work in this course:

| Library | Used for | Key structure |
|---|---|---|
| **NumPy** (Numerical Python) | fast mathematics on numeric arrays | `ndarray` — all elements of one type |
| **Pandas** (PANel DAta) | loading, cleaning, analysing tabular data | `Series` (1-D) and `DataFrame` (2-D) |
| **Matplotlib** | plotting graphs and charts | `pyplot` module |

Pandas was built on top of NumPy by Wes McKinney (2008). It is the standard tool for data analysis in Python because it:

- reads and writes data in many formats (CSV, Excel, SQL databases, JSON …);
- handles **labelled** data — rows and columns have names, not just numbers;
- handles **missing values** (shown as `NaN`, "Not a Number") gracefully;
- can hold **different data types in different columns** (names as text, marks as numbers);
- makes selecting, filtering, grouping, sorting and merging very short to write.

**Pandas vs NumPy**

| NumPy array | Pandas Series / DataFrame |
|---|---|
| homogeneous: all elements of one type | a DataFrame can have a different type in each column |
| accessed by integer position only | accessed by position **or** by labels |
| arithmetic needs matching shapes | arithmetic **aligns on labels** |
| faster and uses less memory | more memory, more convenience |
| best for numerical computing | best for tabular data analysis |

### 2.1.1 Installing Pandas

Pandas is not part of standard Python, so it is installed once with pip (Python must already be installed):

```
pip install pandas
```

(Matplotlib: `pip install matplotlib`. NumPy is installed automatically with Pandas.) In a program we import it, by convention as `pd`:

```python
import pandas as pd
import numpy as np
```

### 2.1.2 Data structures in Pandas

A **data structure** is a way of storing and organising data so that it can be accessed and changed efficiently. Pandas has two main ones:

- **Series** — a one-dimensional labelled array (one column of data with an index).
- **DataFrame** — a two-dimensional labelled table (rows and columns), like a spreadsheet or an SQL table.

## 2.2 Series

A Series is a **one-dimensional array of values of any data type** (int, float, str, bool …) together with an associated array of **labels called its index**. If we do not give labels, Pandas uses the default index **0 to N−1**.

![A Series has an index (labels) on the left and data values on the right; a DataFrame has a row index, column labels, and one Series per column](diagrams/c12-informatics-practices/ch02-series-dataframe.svg)

| Index | Value |
|---|---|
| 0 | Arnab |
| 1 | Samridhi |
| 2 | Ramit |

### 2.2.1 Creation of Series

**(A) From scalar values or a list**

```python
>>> series1 = pd.Series([10, 20, 30])        # a list of values
>>> print(series1)
0    10
1    20
2    30
dtype: int64
```

User-defined labels go in the `index` argument; they may be numbers or strings:

```python
>>> series2 = pd.Series(["Kavi", "Shyam", "Ravi"], index=[3, 5, 1])
>>> print(series2)
3     Kavi
5    Shyam
1     Ravi
dtype: object
```

A **single scalar** value is repeated for every label (an index is then compulsory):

```python
>>> s = pd.Series(5, index=['x', 'y', 'z'])
>>> print(s)
x    5
y    5
z    5
dtype: int64
```

**(B) From a NumPy array**

```python
>>> array1 = np.array([1, 2, 3, 4])
>>> series3 = pd.Series(array1)              # index 0..3
>>> series4 = pd.Series(array1, index=["Jan", "Feb", "Mar", "Apr"])
>>> print(series4)
Jan    1
Feb    2
Mar    3
Apr    4
dtype: int64
```

The number of labels must equal the number of values: `pd.Series(array1, index=["Jan","Feb","Mar"])` raises **ValueError: Length of values (4) does not match length of index (3)**.

**(C) From a dictionary**

The dictionary **keys become the index** and the values become the data:

```python
>>> dict1 = {'India': 'NewDelhi', 'UK': 'London', 'Japan': 'Tokyo'}
>>> series8 = pd.Series(dict1)
>>> print(series8)
India    NewDelhi
UK         London
Japan       Tokyo
dtype: object
```

If an `index` is also given with a dictionary, pandas picks values by key and gives **NaN** for a label that is not a key: `pd.Series({'a':1,'b':2}, index=['a','c'])` → a 1.0, c NaN.

### 2.2.2 Accessing elements of a Series

**(A) Indexing** — two kinds of index can be used:

- **Positional index**: the integer position 0, 1, 2 … (always exists).
- **Labelled index**: the user-defined label.

```python
>>> seriesNum = pd.Series([10, 20, 30])
>>> seriesNum[2]                 # default labels are the positions
30
>>> seriesMnths = pd.Series([2, 3, 4], index=["Feb", "Mar", "Apr"])
>>> seriesMnths["Mar"]           # by label
3
>>> seriesCapCntry = pd.Series(['NewDelhi', 'WashingtonDC', 'London', 'Paris'],
...                            index=['India', 'USA', 'UK', 'France'])
>>> seriesCapCntry['India']
'NewDelhi'
>>> seriesCapCntry.iloc[1]       # by position (NCERT writes seriesCapCntry[1])
'WashingtonDC'
>>> seriesCapCntry[['UK', 'USA']]   # several labels: a list inside []
UK            London
USA     WashingtonDC
dtype: object
```

- `.loc[label]` always means a label and `.iloc[position]` always means a position — use them to avoid confusion.
- Writing `seriesCapCntry[1]` (position on a text-labelled Series) worked in old pandas and is how NCERT and many board answers write it; in pandas 3 it raises a KeyError, so use `.iloc[1]` in your programs.
- The index labels themselves can be changed: `seriesCapCntry.index = [10, 20, 30, 40]`.

**(B) Slicing** — to get a part of a Series, give `[start:end]`:

- With **positions**, the end position is **excluded** (as in Python lists).
- With **labels**, the end label is **included**.

```python
>>> seriesCapCntry[1:3]              # positions 1 and 2
USA     WashingtonDC
UK            London
dtype: object
>>> seriesCapCntry['USA':'France']   # label slice: France included
USA       WashingtonDC
UK              London
France           Paris
dtype: object
>>> seriesCapCntry[::-1]             # reverse order
France           Paris
UK              London
USA       WashingtonDC
India         NewDelhi
dtype: object
```

Slicing can also **change values**:

```python
>>> seriesAlph = pd.Series(np.arange(10, 16, 1), index=['a', 'b', 'c', 'd', 'e', 'f'])
>>> seriesAlph[1:3] = 50          # positions 1, 2 → b and c
>>> seriesAlph['c':'e'] = 500     # labels c, d, e (e included)
>>> print(seriesAlph)
a     10
b     50
c    500
d    500
e    500
f     15
dtype: int64
```

### 2.2.3 Attributes of a Series

An attribute is written `series.attribute` (no brackets). Using `seriesCapCntry`:

| Attribute | Meaning | Example | Result |
|---|---|---|---|
| `name` | gives the Series a name | `seriesCapCntry.name = 'Capitals'` | name shown below the data |
| `index.name` | name of the index | `seriesCapCntry.index.name = 'Countries'` | shown above the labels |
| `values` | the data as a NumPy array | `seriesCapCntry.values` | `array(['NewDelhi', 'WashingtonDC', 'London', 'Paris'], dtype=object)` |
| `size` | number of values | `seriesCapCntry.size` | 4 |
| `empty` | True if the Series has no elements | `seriesCapCntry.empty` | False |
| `index` | the labels | `seriesCapCntry.index` | `Index(['India', 'USA', 'UK', 'France'], …)` |
| `dtype`, `ndim`, `shape` | data type, number of dimensions (1), shape as a tuple | `seriesCapCntry.shape` | (4,) |

An empty Series: `seriesEmpt = pd.Series(dtype=float)`; `seriesEmpt.empty` → True. A Series of NaN values is **not** empty — it has elements.

### 2.2.4 Methods of a Series

```python
>>> seriesTenTwenty = pd.Series(np.arange(10, 20, 1))      # 10 … 19
>>> seriesTenTwenty.head(2)      # first n rows; default n = 5
0    10
1    11
dtype: int64
>>> seriesTenTwenty.tail(2)      # last n rows; default n = 5
8    18
9    19
dtype: int64
>>> seriesTenTwenty.count()      # number of non-NaN values
10
```

`count()` differs from `size`: for `pd.Series([12, np.nan, 7, 25, np.nan, 3])`, `size` = 6 but `count()` = 4.

### 2.2.5 Mathematical operations on Series

Arithmetic between two Series is done **label by label** (this is called **alignment**), not position by position. When a label is present in only one Series, the result for it is **NaN**.

```python
>>> seriesA = pd.Series([1, 2, 3, 4, 5], index=['a', 'b', 'c', 'd', 'e'])
>>> seriesB = pd.Series([10, 20, -10, -50, 100], index=['z', 'y', 'a', 'c', 'e'])
>>> seriesA + seriesB
a     -9.0
b      NaN
c    -47.0
d      NaN
e    105.0
y      NaN
z      NaN
dtype: float64
```

Matching labels: a → 1 + (−10) = −9, c → 3 + (−50) = −47, e → 5 + 100 = 105. The labels of the result are the **union** of both indexes, sorted. The result becomes float because NaN is a float.

To avoid NaN, use the **method** form with `fill_value`, which stands in for the missing value:

| Operation | Operator | Method | Example with fill_value |
|---|---|---|---|
| Addition | `+` | `add()` | `seriesA.add(seriesB, fill_value=0)` → a −9, b 2, c −47, d 4, e 105, y 20, z 10 |
| Subtraction | `-` | `sub()` | `seriesA.sub(seriesB, fill_value=1000)` → a 11, b −998, c 53, d −996, e −95, y 980, z 990 |
| Multiplication | `*` | `mul()` | `seriesA.mul(seriesB, fill_value=0)` → a −10, b 0, c −150, d 0, e 500, y 0, z 0 |
| Division | `/` | `div()` | `seriesA.div(seriesB, fill_value=0)` → a −0.1, b inf, c −0.06, d inf, e 0.05, y 0.0, z 0.0 |

(For b: 2 ÷ 0 = inf; for y: 0 ÷ 20 = 0.) A **scalar** is applied to every element: `seriesMnths * 2` → Feb 4, Mar 6, Apr 8. Comparisons give a Boolean Series: `seriesA > 2` → False, False, True, True, True.

## 2.3 DataFrame

A **DataFrame** is a **two-dimensional labelled data structure** like a table: it has a **row index** (labels for rows) and **column labels**, and each column is a Series that can have its own data type. Like a Series it is **mutable** in values, and unlike a Series it is also size-mutable (columns and rows can be added or removed).

Two axes: **axis = 0** runs down the rows (row index), **axis = 1** runs across the columns.

### 2.3.1 Creation of a DataFrame

**(A) An empty DataFrame**

```python
>>> dFrameEmt = pd.DataFrame()
>>> print(dFrameEmt)
Empty DataFrame
Columns: []
Index: []
```

**(B) From NumPy ndarrays** — each array becomes a **row**:

```python
>>> array1 = np.array([10, 20, 30])
>>> array2 = np.array([100, 200, 300])
>>> array3 = np.array([-10, -20, -30, -40])
>>> dFrame4 = pd.DataFrame([array1, array2, array3], columns=['A', 'B', 'C', 'D'])
>>> print(dFrame4)
     A    B    C     D
0   10   20   30   NaN
1  100  200  300   NaN
2  -10  -20  -30 -40.0
```

Shorter rows are padded with NaN, so column D becomes float.

**(C) From a list of dictionaries** — each dictionary is a **row**; the **keys become column labels**; a key missing from a dictionary gives NaN:

```python
>>> listDict = [{'a': 10, 'b': 20}, {'a': 5, 'b': 10, 'c': 20}]
>>> dFrameListDict = pd.DataFrame(listDict)
>>> print(dFrameListDict)
    a   b     c
0  10  20   NaN
1   5  10  20.0
```

**(D) From a dictionary of lists** — each key is a **column label** and its list is that column:

```python
>>> dictForest = {'State': ['Assam', 'Delhi', 'Kerala'],
...               'GArea': [78438, 1483, 38852],
...               'VDF':   [2797, 6.72, 1663]}
>>> dFrameForest = pd.DataFrame(dictForest)
>>> print(dFrameForest)
    State  GArea      VDF
0   Assam  78438  2797.00
1   Delhi   1483     6.72
2  Kerala  38852  1663.00
```

The `columns` argument selects and orders columns: `pd.DataFrame(dictForest, columns=['State', 'VDF'])`. (All lists must have the same length.)

**(E) From a list of Series** — each Series is a **row**; Series labels become column labels:

```python
>>> seriesA = pd.Series([1, 2, 3], index=['a', 'b', 'c'])
>>> seriesB = pd.Series([10, 20], index=['a', 'd'])
>>> print(pd.DataFrame([seriesA, seriesB]))
      a    b    c     d
0   1.0  2.0  3.0   NaN
1  10.0  NaN  NaN  20.0
```

**(F) From a dictionary of Series** — each key is a **column**, and the Series labels form the **row index** (the union of all of them):

```python
>>> ResultSheet = {
...   'Arnab':    pd.Series([90, 91, 97], index=['Maths', 'Science', 'Hindi']),
...   'Ramit':    pd.Series([92, 81, 96], index=['Maths', 'Science', 'Hindi']),
...   'Samridhi': pd.Series([89, 91, 88], index=['Maths', 'Science', 'Hindi']),
...   'Riya':     pd.Series([81, 71, 67], index=['Maths', 'Science', 'Hindi']),
...   'Mallika':  pd.Series([94, 95, 99], index=['Maths', 'Science', 'Hindi'])}
>>> ResultDF = pd.DataFrame(ResultSheet)
>>> print(ResultDF)
         Arnab  Ramit  Samridhi  Riya  Mallika
Maths       90     92        89    81       94
Science     91     81        91    71       95
Hindi       97     96        88    67       99
```

This "dictionary of Series" form is a favourite 5-mark question. If one Series had an extra label (say 'English'), every other column would get NaN for it.

**(G) From a CSV / text file** (CBSE syllabus) — `pd.read_csv('file.csv')` returns a DataFrame; see section 2.4.

### 2.3.2 Operations on rows and columns

**(A) Adding a new column** — assign a list (or Series, or scalar) to a new label. If the label already exists, the column is **replaced**.

```python
>>> ResultDF['Preeti'] = [89, 78, 76]
>>> ResultDF['Ramit'] = 90          # every value of Ramit becomes 90 (scalar)
```

**(B) Adding a new row** — use `loc[]` with a new row label; the list must have one value per column, otherwise **ValueError: cannot set a row with mismatched columns**. If the label exists, the row is replaced.

```python
>>> ResultDF = pd.DataFrame(ResultSheet)
>>> ResultDF['Preeti'] = [89, 78, 76]
>>> ResultDF.loc['English'] = [85, 86, 83, 80, 90, 89]
>>> print(ResultDF)
         Arnab  Ramit  Samridhi  Riya  Mallika  Preeti
Maths       90     92        89    81       94      89
Science     91     81        91    71       95      78
Hindi       97     96        88    67       99      76
English     85     86        83    80       90      89
```

`ResultDF.loc['Maths'] = 0` sets every value in that row to 0; `ResultDF[:] = 0` sets the whole table to 0.

**(C) Deleting rows or columns** — `drop()` returns a new DataFrame (unless `inplace=True`). `axis=0` (default) deletes **rows**, `axis=1` deletes **columns**.

```python
>>> ResultDF = ResultDF.drop('Hindi', axis=0)               # one row
>>> ResultDF = ResultDF.drop(['Samridhi', 'Riya'], axis=1)  # two columns
```

If a label occurs in more than one row, `drop()` deletes all of them. Alternatives: `del ResultDF['Preeti']` or `ResultDF.pop('Preeti')` (pop also returns the column). Board MCQ: "drop() removes rows by default because the default axis is 0."

**(D) Renaming row labels** — `rename()` with a dictionary {old: new} and `axis='index'` (or `index={…}`):

```python
>>> ResultDF.rename({'Maths': 'Sub1', 'Science': 'Sub2', 'English': 'Sub3', 'Hindi': 'Sub4'},
...                 axis='index')
```

A label not in the dictionary stays unchanged. Renaming does **not** reorder rows.

**(E) Renaming column labels** — the same with `axis='columns'` (or `columns={…}`):

```python
>>> ResultDF.rename({'Arnab': 'Student1', 'Ramit': 'Student2'}, axis='columns')
```

To replace all column labels at once: `ResultDF.columns = ['S1', 'S2', 'S3', 'S4', 'S5', 'S6']` (the count must match).

### 2.3.3 Accessing DataFrame elements through indexing

(Using the ResultDF with Preeti and English added.)

**(A) Label-based indexing with `loc[]`**

```python
>>> ResultDF.loc['Science']          # one row → a Series
Arnab       91
Ramit       81
Samridhi    91
Riya        71
Mallika     95
Preeti      78
Name: Science, dtype: int64
>>> ResultDF['Arnab']                # one column → a Series (also ResultDF.loc[:, 'Arnab'] or ResultDF.Arnab)
>>> ResultDF[['Arnab', 'Samridhi']]  # several columns → a DataFrame
>>> ResultDF.loc[['Science', 'Hindi']]  # several rows
>>> ResultDF.loc['Maths', 'Riya']    # a single value
81
```

When the row labels are the default integers, `loc[1]` means the label 1 (which is also the position) — another reason to remember that `loc` is always labels.

Position-based access uses `iloc[]` (end excluded): `ResultDF.iloc[0:2, 1:3]` → rows Maths, Science and columns Ramit, Samridhi.

**(B) Boolean indexing** — a condition gives True/False for each element, and the True/False list can then pick rows.

```python
>>> ResultDF.loc['Maths'] > 90       # who scored above 90 in Maths?
Arnab       False
Ramit        True
Samridhi    False
Riya        False
Mallika      True
Preeti      False
Name: Maths, dtype: bool
>>> ResultDF.loc[:, 'Arnab'] > 90    # in which subjects did Arnab score above 90?
Maths      False
Science     True
Hindi       True
English    False
Name: Arnab, dtype: bool
>>> ResultDF[ResultDF['Arnab'] > 90] # rows where Arnab > 90: Science and Hindi
```

A list of Booleans can be given directly: `ResultDF.loc[[True, False, True, False]]` keeps rows 1 and 3 (Maths and Hindi). Conditions are combined with `&` (and), `|` (or), `~` (not), each condition in brackets: `df[(df['Marks'] > 80) & (df['Class'] == 12)]`.

### 2.3.4 Accessing DataFrame elements through slicing

With `loc`, a label slice **includes** the end label:

```python
>>> ResultDF.loc['Maths':'Hindi']                     # rows Maths, Science, Hindi
>>> ResultDF.loc['Maths':'Hindi', 'Arnab':'Samridhi'] # rows and columns
         Arnab  Ramit  Samridhi
Maths       90     92        89
Science     91     81        91
Hindi       97     96        88
>>> ResultDF.loc['Maths':'Science', ['Arnab', 'Riya']]   # slice of rows, list of columns
```

`ResultDF[0:2]` (plain brackets with integers) slices **rows** by position, end excluded.

### 2.3.5 Joining, merging and concatenation

**(A) Joining (appending)** — NCERT uses `append()` to add the rows of one DataFrame to another:

```python
>>> dFrame1 = pd.DataFrame([[1, 2, 3], [4, 5], [6]], columns=['C1', 'C2', 'C3'], index=['R1', 'R2', 'R3'])
>>> dFrame2 = pd.DataFrame([[10, 20], [30], [40, 50]], columns=['C2', 'C5'], index=['R4', 'R2', 'R5'])
>>> dFrame1 = dFrame1.append(dFrame2)         # pandas 1.x (NCERT)
>>> dFrame1 = pd.concat([dFrame1, dFrame2])   # pandas 2.x and later
```

The result has all columns of both (C1, C2, C3, C5), missing entries become NaN, and the row label R2 appears twice (labels are not merged). Useful options: `sort=True` sorts the column labels; `ignore_index=True` renumbers the rows 0, 1, 2 …; `verify_integrity=True` raises an error if a row label would repeat. To join side by side (as new columns), use `pd.concat([df1, df2], axis=1)`.

### 2.3.6 Attributes of DataFrames

Using `ForestAreaDF`, a table of three states' forest cover:

```python
>>> ForestArea = {'Assam': pd.Series([78438, 2797, 10192, 15116],
...                                  index=['GeoArea', 'VeryDense', 'ModeratelyDense', 'OpenForest']),
...               'Kerala': pd.Series([38852, 1663, 9407, 9251],
...                                   index=['GeoArea', 'VeryDense', 'ModeratelyDense', 'OpenForest']),
...               'Delhi': pd.Series([1483, 6.72, 56.24, 129.45],
...                                  index=['GeoArea', 'VeryDense', 'ModeratelyDense', 'OpenForest'])}
>>> ForestAreaDF = pd.DataFrame(ForestArea)
```

| Attribute | Returns | Value here |
|---|---|---|
| `index` | row labels | `Index(['GeoArea', 'VeryDense', 'ModeratelyDense', 'OpenForest'])` |
| `columns` | column labels | `Index(['Assam', 'Kerala', 'Delhi'])` |
| `dtypes` | data type of each column | Assam int64, Kerala int64, Delhi float64 |
| `values` | the data as a 2-D NumPy array | a 4 × 3 array |
| `shape` | (rows, columns) | (4, 3) |
| `size` | number of values = rows × columns | 12 |
| `ndim` | number of dimensions | 2 |
| `T` | transpose (rows ↔ columns) | states become rows |
| `head(n)` | first n rows (default 5) | `ForestAreaDF.head(2)` → GeoArea, VeryDense |
| `tail(n)` | last n rows (default 5) | `ForestAreaDF.tail(2)` → ModeratelyDense, OpenForest |
| `empty` | True if the DataFrame has no data | False |

### Displaying and iterating over a DataFrame (CBSE)

`print(df)` shows the table; `df.head()`/`df.tail()` show parts. To process one row or column at a time:

```python
>>> df = pd.DataFrame({'Name': ['Asha', 'Bilal', 'Chetna'], 'Marks': [88, 72, 95]},
...                   index=[101, 102, 103])
>>> for label, row in df.iterrows():          # row-wise: (row label, row as a Series)
...     print(label, row['Name'], row['Marks'])
101 Asha 88
102 Bilal 72
103 Chetna 95
>>> for col, values in df.items():            # column-wise: (column label, column as a Series)
...     print(col, list(values))
Name ['Asha', 'Bilal', 'Chetna']
Marks [88, 72, 95]
```

(`iteritems()` was the old name of `items()`; it was removed in pandas 2.0.) Looping over `df` directly (`for c in df:`) gives the **column labels**.

## 2.4 Importing and exporting data between CSV files and DataFrames

A **CSV (comma-separated values)** file is a plain text file in which each line is a row and values are separated by commas; the first line usually holds the column names. It can be made in a text editor or saved from a spreadsheet.

![read_csv() loads a CSV file into a DataFrame and to_csv() writes a DataFrame back to a CSV file; the key parameters are sep, header, names and index](diagrams/c12-informatics-practices/ch02-csv-flow.svg)

### 2.4.1 Importing a CSV file into a DataFrame

Suppose `ResultData.csv` contains:

```
RollNo,Name,Eco,Maths
1,Arnab,18,57
2,Kritika,23,45
3,Divyam,51,37
4,Vivaan,40,60
5,Aaroosh,18,27
```

```python
>>> marks = pd.read_csv("C:/NCERT/ResultData.csv", sep=",", header=0)
>>> print(marks)
   RollNo     Name  Eco  Maths
0       1    Arnab   18     57
1       2  Kritika   23     45
2       3   Divyam   51     37
3       4   Vivaan   40     60
4       5  Aaroosh   18     27
```

- The first argument is the file **path** (use `/` or `\\` in Windows paths).
- `sep` — the separator; default `','`. A file separated by tabs needs `sep='\t'`, by semicolons `sep=';'`.
- `header` — the row number to use as column names; default 0 (first line). `header=None` means the file has no header row, and pandas numbers the columns 0, 1, 2 ….
- `names` — our own column labels: `pd.read_csv("ResultData.csv", header=0, names=['RNo', 'StudentName', 'Sub1', 'Sub2'])` replaces the header line with these names.
- `index_col='RollNo'` makes a column the row index; `usecols=['Name','Maths']` reads only some columns; `nrows=3` reads only the first 3 data rows.

### 2.4.2 Exporting a DataFrame to a CSV file

```python
>>> ResultDF.to_csv(path_or_buf='C:/NCERT/resultout.csv', sep=',')
```

The file gets the column labels as the first line and the row labels as the first column. Options:

- `sep='@'` — use another separator: values are then written like `Maths@90@92…`.
- `header=False` — do not write the column labels.
- `index=False` — do not write the row labels (the 2026-27 sample-paper MCQ).

```python
>>> ResultDF.to_csv('C:/NCERT/resultonly.txt', sep='@', header=False, index=False)
```

writes only the data values separated by @. A DataFrame can be written to a `.txt` file the same way.

## 2.5 Pandas Series vs NumPy ndarray

| Pandas Series | NumPy ndarray |
|---|---|
| Can have our own labels as index (numbers or text) | Only integer positions 0 … n−1 |
| Arithmetic aligns on labels; non-matching labels give NaN | Arithmetic is element-by-element by position; arrays must have the same (or broadcastable) shape, else an error |
| Elements can be accessed by label or position | Elements accessed only by position |
| Uses more memory (stores the index too) | Uses less memory |
| Has data-analysis methods: head, tail, count, describe … | Mainly numerical methods |

```python
>>> s1 = pd.Series([1, 2, 3], index=['a', 'b', 'c'])
>>> s2 = pd.Series([10, 20, 30], index=['b', 'c', 'd'])
>>> s1 + s2          # a NaN, b 12, c 23, d NaN  (label alignment)
>>> np.array([1, 2, 3]) + np.array([10, 20, 30])    # array([11, 22, 33]) (positions)
>>> np.array([1, 2, 3]) + np.array([10, 20])        # ValueError: shapes (3,) (2,) mismatch
```

## Key terms

- **Series** — 1-D labelled array; **DataFrame** — 2-D labelled table.
- **Index** — the labels of rows (or of a Series).
- **NaN** — "Not a Number", Pandas' marker for a missing value.
- **Alignment** — matching values by label during arithmetic.
- **loc / iloc** — label-based / position-based selection.
- **Boolean indexing** — selecting with True/False conditions.
- **axis 0 / axis 1** — rows (down) / columns (across).
- **CSV** — comma-separated values text file.

## Summary / Key points to remember

- Import with `import pandas as pd`; install with `pip install pandas`.
- Series can be made from a list, a scalar (index required), a NumPy array or a dictionary (keys → index).
- Positional slices exclude the end; label slices include the end.
- Series attributes: name, index.name, values, size, empty; methods: head(), tail(), count().
- Series arithmetic aligns on labels; use add/sub/mul/div with fill_value to avoid NaN.
- DataFrames can be made from arrays, a list of dicts, a dict of lists, a list of Series, a dict of Series, or a CSV file.
- New column: `df['new'] = …`; new row: `df.loc['new'] = …`; delete: `drop(label, axis=0/1)`; rename: `rename({...}, axis='index'/'columns')`.
- DataFrame attributes: index, columns, dtypes, values, shape, size, ndim, T, empty.
- `read_csv(file, sep, header, names)`; `to_csv(file, sep, header, index)`.

## Common mistakes in the exam

1. Saying a label slice excludes its end (it **includes** it: `s['b':'d']` gives b, c, d).
2. Forgetting that adding Series with different labels produces NaN — and that the result is float.
3. Calling attributes with brackets: `df.shape()` is wrong; it is `df.shape`. Methods need brackets: `df.head()`.
4. Thinking `drop('Maths')` drops a column — without axis=1 it looks for a **row** label.
5. Writing `df.loc['English'] = [...]` with the wrong number of values.
6. Confusing `size` (all values) with `count()` (non-NaN values) or with `shape`.
7. Using `pd.series` / `pd.dataframe` — Python is case-sensitive: `pd.Series`, `pd.DataFrame`.

## NCERT exercise solutions

**Q1. What is a Series and how is it different from a 1-D array, a list and a dictionary?**
A Series is a one-dimensional labelled array in Pandas that holds values of any one type together with an index of labels.
- vs a 1-D NumPy array: an array has only integer positions; a Series can have user-defined labels as well, and arithmetic between Series aligns values by label (unmatched labels give NaN), whereas arrays combine element by element by position.
- vs a list: a list is a general Python container indexed only by position 0 … n−1 and has no vectorised arithmetic (`[1,2]*2` repeats the list); a Series supports labels and element-wise mathematics (`s*2` doubles each value) and many analysis methods.
- vs a dictionary: a dictionary maps keys to values but has no positional access, no slicing and no vectorised operations; a Series keeps an order, can be accessed by label **and** by position, and supports slicing and arithmetic. A dictionary can be converted to a Series — its keys become the index.

**Q2. What is a DataFrame and how is it different from a 2-D array?**
A DataFrame is a two-dimensional labelled data structure of rows and columns, like a table, in which each column can have a different data type. A 2-D NumPy array is homogeneous (one data type for all elements) and is accessed only through integer positions. A DataFrame has row labels and column labels, aligns data on labels, can grow or shrink by adding or deleting rows and columns, handles missing values as NaN, and offers methods for selection, statistics and file input/output.

**Q3. How are DataFrames related to Series?**
A DataFrame is a collection of Series that share the same row index: every column of a DataFrame is a Series, and each row can also be obtained as a Series (`df.loc['Maths']`). A DataFrame can be created from a dictionary of Series or a list of Series. In short, a Series is one-dimensional and a DataFrame is its two-dimensional container.

**Q4. What do you understand by the size of (i) a Series, (ii) a DataFrame?**
(i) The size of a Series is the number of elements in it (NaN values included): `pd.Series([10,20,30]).size` = 3.
(ii) The size of a DataFrame is the total number of values = number of rows × number of columns: a DataFrame of shape (4, 6) has size 24.

**Q5. Create the following Series and do the specified operations.**

(a) EngAlph, with the 26 letters as values and the default index:

```python
import pandas as pd, numpy as np, string
EngAlph = pd.Series(list(string.ascii_lowercase))       # or pd.Series(list('abcdefghijklmnopqrstuvwxyz'))
print(EngAlph)          # 0 a, 1 b, …, 25 z
```

(b) Vowels, with labels a, e, i, o, u and all values 0; check if it is empty:

```python
Vowels = pd.Series(0, index=['a', 'e', 'i', 'o', 'u'])
print(Vowels.empty)     # False
```

(c) Friends, from a dictionary of five friends' roll numbers keyed by first name (sample data):

```python
Friends = pd.Series({'Aman': 3, 'Bina': 7, 'Chirag': 12, 'Dia': 18, 'Esha': 21})
```

(d) An empty Series MTseries; check if it is empty:

```python
MTseries = pd.Series(dtype=float)
print(MTseries.empty)   # True
```

(e) MonthDays, from a NumPy array of the days in the 12 months, with labels 1 to 12:

```python
MonthDays = pd.Series(np.array([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]), index=range(1, 13))
```

**Q6. Using the Series created in Q5:**

(a) Set all values of Vowels to 10: `Vowels[:] = 10` (or `Vowels = pd.Series(10, index=Vowels.index)`); `print(Vowels)` → a 10, e 10, i 10, o 10, u 10.

(b) Divide all values of Vowels by 2: `print(Vowels / 2)` → 5.0 for each of a, e, i, o, u.

(c) Vowels1 with labels a, e, i, o, u and values 2, 5, 6, 3, 8:
`Vowels1 = pd.Series([2, 5, 6, 3, 8], index=['a', 'e', 'i', 'o', 'u'])`

(d) Add Vowels and Vowels1 into Vowels3: `Vowels3 = Vowels + Vowels1` → a 12, e 15, i 16, o 13, u 18.

(e) Subtract, multiply and divide Vowels by Vowels1 (Vowels = 10 each):
- `Vowels - Vowels1` → a 8, e 5, i 4, o 7, u 2
- `Vowels * Vowels1` → a 20, e 50, i 60, o 30, u 80
- `Vowels / Vowels1` → a 5.000000, e 2.000000, i 1.666667, o 3.333333, u 1.250000

(f) Change the labels of Vowels1 to capitals: `Vowels1.index = ['A', 'E', 'I', 'O', 'U']`.

**Q7. Using the Series of Q5:**

(a) Dimensions, size and values:

```python
for s in [EngAlph, Vowels, Friends, MTseries, MonthDays]:
    print(s.ndim, s.size, s.values)
```

→ EngAlph: 1, 26, array of 'a' … 'z'; Vowels: 1, 5, [10 10 10 10 10] (after Q6); Friends: 1, 5, [3 7 12 18 21]; MTseries: 1, 0, [] ; MonthDays: 1, 12, [31 28 31 30 31 30 31 31 30 31 30 31].

(b) Rename MTseries as SeriesEmpty: `SeriesEmpty = MTseries` (a new variable name), or give the Series a name attribute: `MTseries.name = 'SeriesEmpty'`.

(c) Name the indexes: `MonthDays.index.name = 'monthno'` and `Friends.index.name = 'Fname'`.

(d) The 3rd and 2nd values of Friends, in that order: `print(Friends.iloc[2], Friends.iloc[1])` → 12 7 (NCERT form: `Friends[2]`, `Friends[1]`).

(e) Alphabets 'e' to 'p' from EngAlph: positions 4 to 15 → `print(EngAlph[4:16])` → e f g h i j k l m n o p (12 values; the end position 16 is excluded).

(f) First 10 values: `print(EngAlph.head(10))` → a to j.

(g) Last 10 values: `print(EngAlph.tail(10))` → q to z (positions 16 to 25).

(h) Display MTseries: `print(MTseries)` → `Series([], dtype: float64)`.

**Q8. Using the Series of Q5:**

(a) Display the entries of months 3 to 7 (March to July) from MonthDays. The labels are 1–12, so a label slice includes 7: `print(MonthDays.loc[3:7])` →

```
3    31
4    30
5    31
6    30
7    31
```

(The same with positions: `MonthDays[2:7]`.)

(b) MonthDays in reverse order: `print(MonthDays[::-1])` → 12 31, 11 30, 10 31, 9 30, 8 31, 7 31, 6 30, 5 31, 4 30, 3 31, 2 28, 1 31.

**Q9. Create the DataFrame Sales** (sales in ₹ of five salespersons in four years; years are the column labels, names the row labels):

```python
Sales = pd.DataFrame({2014: [100.5, 150.8, 200.9, 30000, 40000],
                      2015: [12000, 18000, 22000, 30000, 45000],
                      2016: [20000, 50000, 70000, 100000, 125000],
                      2017: [50000, 60000, 70000, 80000, 90000]},
                     index=['Madhu', 'Kusum', 'Kinshuk', 'Ankit', 'Shruti'])
print(Sales)
```

```
            2014   2015    2016   2017
Madhu      100.5  12000   20000  50000
Kusum      150.8  18000   50000  60000
Kinshuk    200.9  22000   70000  70000
Ankit    30000.0  30000  100000  80000
Shruti   40000.0  45000  125000  90000
```

(The year labels may equally be strings '2014' … — then use quotes in every later step.)

**Q10. Using Sales:**

(a) Row labels: `print(Sales.index)` → Index(['Madhu', 'Kusum', 'Kinshuk', 'Ankit', 'Shruti']).
(b) Column labels: `print(Sales.columns)` → Index([2014, 2015, 2016, 2017]).
(c) Data type of each column: `print(Sales.dtypes)` → 2014 float64, 2015 int64, 2016 int64, 2017 int64 (2014 is float because of 100.5 etc.).
(d) Dimensions, shape, size and values: `print(Sales.ndim, Sales.shape, Sales.size)` → 2 (5, 4) 20; `print(Sales.values)` → the 5 × 4 NumPy array of figures.
(e) Last two rows: `print(Sales.tail(2))` → Ankit and Shruti.
(f) First two columns: `print(Sales[[2014, 2015]])` or `Sales.iloc[:, 0:2]` or `Sales.loc[:, 2014:2015]`.
(g) Dictionary of 2018 sales and DataFrame Sales2:

```python
d2018 = {2018: [160000, 110000, 500000, 340000, 900000]}
Sales2 = pd.DataFrame(d2018, index=['Madhu', 'Kusum', 'Kinshuk', 'Ankit', 'Shruti'])
```

(h) Check whether Sales2 is empty: `print(Sales2.empty)` → False.

**Q11. Using Sales and Sales2:**

(a) Append Sales2 to Sales. Sales2 holds one new **year column** for the same five people, so it is joined side by side:

```python
Sales = pd.concat([Sales, Sales2], axis=1)     # or Sales[2018] = Sales2[2018]
```

(The old `Sales.append(Sales2)` adds rows, not columns, and would leave NaN in every cell of the new rows; `append()` also no longer exists in pandas 2.x.)

(b) Change Sales so that it becomes its own transpose: `Sales = Sales.T` → years become the row labels (2014 … 2018) and names the columns.

From here Sales is the transposed table.

(c) Sales of all salespersons in 2017: `print(Sales.loc[2017])` → Madhu 50000.0, Kusum 60000.0, Kinshuk 70000.0, Ankit 80000.0, Shruti 90000.0.

(d) Sales of Madhu and Ankit in 2017 and 2018:

```python
print(Sales.loc[[2017, 2018], ['Madhu', 'Ankit']])
```

```
         Madhu     Ankit
2017   50000.0   80000.0
2018  160000.0  340000.0
```

(e) Shruti's sales in 2016: `print(Sales.loc[2016, 'Shruti'])` → 125000.0.

(f) Add Sumeet with sales 196.2, 37800, 52000, 78438, 38852 for 2014–2018: in the transposed table a salesperson is a column, so `Sales['Sumeet'] = [196.2, 37800, 52000, 78438, 38852]`.

(g) Delete the data for 2014: `Sales = Sales.drop(2014, axis=0)`.

(h) Delete Kinshuk: `Sales = Sales.drop('Kinshuk', axis=1)`.

(i) Rename Ankit as Vivaan and Madhu as Shailesh: `Sales = Sales.rename({'Ankit': 'Vivaan', 'Madhu': 'Shailesh'}, axis='columns')`.

(j) Update Shailesh's 2018 sale to 100000: `Sales.loc[2018, 'Shailesh'] = 100000`.

```
      Shailesh     Kusum    Vivaan    Shruti   Sumeet
2015   12000.0   18000.0   30000.0   45000.0  37800.0
2016   20000.0   50000.0  100000.0  125000.0  52000.0
2017   50000.0   60000.0   80000.0   90000.0  78438.0
2018  100000.0  110000.0  340000.0  900000.0  38852.0
```

(k) Write the values to SalesFigures.csv without labels, read them into SalesRetrieved, and restore the labels:

```python
Sales.to_csv('SalesFigures.csv', index=False, header=False)
SalesRetrieved = pd.read_csv('SalesFigures.csv', header=None)
print(SalesRetrieved)                    # rows 0-3, columns 0-4, same numbers
SalesRetrieved.index = Sales.index       # 2015 … 2018
SalesRetrieved.columns = Sales.columns   # Shailesh, Kusum, Vivaan, Shruti, Sumeet
print(SalesRetrieved)
```

`header=None` is essential: without it the first data line would be taken as column names. (If you did **not** transpose in (b), do the same steps the other way round — years as columns: `Sales.loc['Sumeet'] = [...]`, `drop(2014, axis=1)`, `drop('Kinshuk', axis=0)`, `rename(..., axis='index')`, `Sales.loc['Shailesh', 2018] = 100000`.)

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** `s1 = pd.Series([5, 10, 15], index=['p', 'q', 'r'])` and `s2 = pd.Series([1, 2, 3], index=['q', 'r', 's'])`. Predict `s1 + s2` and `s1.add(s2, fill_value=0)`, and explain the difference.

::: solve
Step: Pandas adds Series label by label, not position by position.
Step: Common labels: q → 10 + 1 = 11 and r → 15 + 2 = 17.
Step: p is only in s1 and s from only in s2, so s1 + s2 gives NaN for them, and the result becomes float.
Step: With fill_value=0 the missing side counts as 0: p → 5 and s → 3.
Answer: Series arithmetic aligns on index labels. The labels of the result are the union p, q, r, s. For the common labels q and r the values are added: q = 10 + 1 = 11 and r = 15 + 2 = 17. Label p exists only in s1 and s only in s2, so `s1 + s2` gives p NaN, q 11.0, r 17.0, s NaN (float because NaN is a float). The method `s1.add(s2, fill_value=0)` treats a missing value as 0, so the result is p 5.0, q 11.0, r 17.0, s 3.0. The method form is used when we do not want missing labels to produce NaN.
:::

**Q2.** For `S = pd.Series([10, 20, 30, 40, 50], index=['a', 'b', 'c', 'd', 'e'])`, explain why `S[1:3]` and `S['b':'d']` give different numbers of elements.

::: solve
Step: S[1:3] is a positional slice, and a positional slice stops before the end position.
Step: So it takes positions 1 and 2 — labels b and c — giving 2 elements: 20, 30.
Step: S['b':'d'] is a label slice, and a label slice includes the end label.
Step: So it takes b, c and d — 3 elements: 20, 30, 40.
Answer: A Series can be sliced by position or by label, and the two follow different rules for the end point. `S[1:3]` uses positions and, like a Python list, excludes the end position, so it returns positions 1 and 2: b 20 and c 30. `S['b':'d']` uses labels, and a label slice includes the end label, because labels need not be numbers and there may be no "next" label to stop at. So it returns b 20, c 30 and d 40. To avoid confusion, write `S.iloc[1:3]` for positions and `S.loc['b':'d']` for labels.
:::

### Long answer question (5 marks)

**Q3.** Write a program to create a DataFrame `Marks` from a dictionary of Series for three students (Asha: Eng 78, Maths 92, Sci 85; Bilal: Eng 66, Maths 74, Sci 81; Chetna: Eng 90, Maths 88, Sci 95). Then (i) add a row 'IP' with 95, 89, 98; (ii) display the students who scored more than 85 in Maths; (iii) delete Bilal; (iv) write the result to marks.csv without row labels. Show the outputs.

::: solve
Step: Each student is a key whose value is a Series indexed by subject, so subjects become rows and students columns.
Step: df.loc['IP'] = [95, 89, 98] adds a row; it needs one value per column.
Step: df.loc['Maths'] > 85 gives Asha True, Bilal False, Chetna True; selecting those columns shows Asha and Chetna.
Step: df.drop('Bilal', axis=1) removes the column of Bilal.
Step: to_csv('marks.csv', index=False) writes column labels and data, without subject names.
Answer: A DataFrame built from a dictionary of Series takes the dictionary keys as column labels and the Series index as row labels: `import pandas as pd`, `sub = ['Eng','Maths','Sci']`, `Marks = pd.DataFrame({'Asha': pd.Series([78,92,85], index=sub), 'Bilal': pd.Series([66,74,81], index=sub), 'Chetna': pd.Series([90,88,95], index=sub)})`. Printing it shows rows Eng, Maths, Sci and columns Asha, Bilal, Chetna.
Answer: (i) `Marks.loc['IP'] = [95, 89, 98]` adds a fourth row; the list has one value per column, otherwise a ValueError would occur. (ii) `Marks.loc['Maths'] > 85` gives Asha True, Bilal False, Chetna True, so `print(Marks.loc[:, Marks.loc['Maths'] > 85])` shows only the Asha and Chetna columns (92 and 88 in Maths). (iii) `Marks = Marks.drop('Bilal', axis=1)` deletes the column Bilal; axis=1 is needed because drop() works on rows by default.
Answer: (iv) `Marks.to_csv('marks.csv', index=False)` creates a text file whose first line is `Asha,Chetna` followed by the lines `78,90`, `92,88`, `85,95` and `95,98`; the subject names are not written because index=False. Reading it back with `pd.read_csv('marks.csv')` gives the same numbers with a default index 0–3. This program uses creation, row addition, Boolean indexing, deletion and export — the five skills most often combined in a board programming question.
:::

## Practice questions

1. (1 mark) What is the output of `pd.Series(7, index=[1, 2, 3])`?
2. (1 mark) Which parameter of `to_csv()` stops row labels from being written?
3. (1 mark) True or False: `df.drop('X')` deletes the column X.
4. (2 marks) Write two ways to create a DataFrame having columns Name and Age with two rows.
5. (2 marks) Differentiate between `size` and `count()` of a Series with an example.
6. (3 marks) Given `df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]}, index=['x', 'y', 'z'])`, write the output of `df.loc['y':'z', 'B']`, `df.shape`, and `df.T`.
7. (3 marks) Write a program to read `stock.csv` (columns Item, Qty, Price) into a DataFrame, add a column Amount = Qty × Price, and display items whose Amount exceeds 5000.
8. (4 marks) Create a Series of the populations (in lakh) of four cities from a dictionary {'Delhi': 190, 'Mumbai': 200, 'Kolkata': 150, 'Chennai': 110}. Display (a) cities with population above 160, (b) the first two cities, (c) the Series in reverse order, (d) populations increased by 10%.

### Answers

1. 1 7, 2 7, 3 7 with dtype: int64 (the scalar is repeated for each label).
2. `index=False`.
3. False — without `axis=1`, drop() looks for a **row** labelled X (and raises a KeyError if there is none).
4. `pd.DataFrame({'Name': ['Ira', 'Om'], 'Age': [16, 17]})` (dictionary of lists) and `pd.DataFrame([{'Name': 'Ira', 'Age': 16}, {'Name': 'Om', 'Age': 17}])` (list of dictionaries).
5. `size` gives the number of elements including NaN; `count()` gives the number of non-NaN elements. For `pd.Series([4, np.nan, 9])`, size = 3, count() = 2.
6. `df.loc['y':'z', 'B']` → y 5, z 6 (Name: B). `df.shape` → (3, 2). `df.T` → rows A and B, columns x, y, z: A 1 2 3; B 4 5 6.
7. `import pandas as pd` · `st = pd.read_csv('stock.csv')` · `st['Amount'] = st['Qty'] * st['Price']` · `print(st[st['Amount'] > 5000])`.
8. `pop = pd.Series({'Delhi': 190, 'Mumbai': 200, 'Kolkata': 150, 'Chennai': 110})`. (a) `pop[pop > 160]` → Delhi 190, Mumbai 200. (b) `pop.head(2)` → Delhi 190, Mumbai 200. (c) `pop[::-1]` → Chennai 110, Kolkata 150, Mumbai 200, Delhi 190. (d) `pop * 1.10` → Delhi 209.0, Mumbai 220.0, Kolkata 165.0, Chennai 121.0.
