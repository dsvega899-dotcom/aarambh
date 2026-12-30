---
title: Plotting Data using Matplotlib
chapter: 4
summary: Why we visualise data, the parts of a Matplotlib figure, plot() and show()/savefig(), customising with labels, title, legend, grid, ticks, markers, colours, line width and style, and the Pandas plot() function for line, bar, histogram, scatter, box and pie charts — with every NCERT exercise answered and board-style programs.
---
## Chapter coverage

- ✅ 4.1 Introduction · what data visualisation is and where it is used
- ✅ 4.2 Plotting using Matplotlib · installing, importing pyplot · anatomy of a figure (Figure 4.1) · plot(), show(), savefig() · Program 4-1 · Table 4.1 plot functions
- ✅ 4.3 Customisation of plots · Table 4.2 (grid, legend, savefig, show, title, xlabel, xticks, ylabel, yticks) · Program 4-2 · Think and Reflect · 4.3.1 marker (Table 4.3) · 4.3.2 colour (Table 4.4) · 4.3.3 linewidth and line style · Program 4-3 · continuous vs discrete data
- ✅ 4.4 The Pandas plot function · Table 4.5 kinds · 4.4.1 line chart (Programs 4-4, 4-5, xticks, Activity 4.1) · 4.4.2 bar chart (Programs 4-6, 4-7) · 4.4.3 histogram (Programs 4-8 to 4-11, bins, edgecolor, fill, hatch, open data, frequency polygon) · 4.4.4 scatter chart (Programs 4-12, 4-13, Activity 4.2, Think and Reflect) · 4.4.5 quartiles and box plot (Programs 4-14, 4-15, vert, Think and Reflect) · 4.4.6 pie chart (Programs 4-16 to 4-18, explode, autopct, Activity 4.3)
- ✅ CBSE focus · line plot, bar graph, histogram drawn with pyplot directly (plt.plot, plt.bar, plt.hist), with labels, title, legend and saving
- ✅ NCERT exercise solutions (Q1 to Q16)

> **CBSE 2026-27:** Data visualisation is part of Unit 1 (25 marks, together with Pandas). The syllabus asks for: the purpose of plotting; drawing and saving a **line plot, bar graph and histogram** with Matplotlib; and customising plots by **adding a label, title and legend**. Your practical file needs at least **4 Matplotlib programs**. In the 2026-27 sample paper, an MCQ asked which function sets the y-axis label, and a 4-mark question asked for a line graph of monthly sales with title, axis labels and legend. Scatter, box and pie charts (NCERT 4.4.4–4.4.6) are useful for projects and viva but are not separately listed in the theory syllabus.

## 4.1 Introduction

**Data visualisation** means showing data in a graphical or pictorial form — charts, graphs, maps — so that patterns, trends, comparisons and unusual values can be seen quickly. A table of 365 daily temperatures is hard to read; a line graph of the same numbers shows the summer peak and the winter dip at a glance.

Visualisation helps in two ways:

1. **Understanding** — the analyst spots trends (rising sales), relationships (taller children are heavier), comparisons (which store sells most) and outliers (one unusually high bill).
2. **Communicating** — results can be shown to people who are not data experts.

Everyday examples: traffic signs and symbols, a car's speedometer, a weather map, an ECG or ultrasound report, an election-result bar chart, a stock-price line graph. Fields that depend on it include health, finance, science, mathematics, engineering, business and government.

A visualisation shows the **variation** of a variable or the **relationship** between variables, and choosing the right chart type is part of the skill: a line for change over time, bars for comparing categories, a histogram for a distribution, a scatter for a relationship, a box plot for a statistical summary, a pie for parts of a whole.

## 4.2 Plotting using Matplotlib

**Matplotlib** is a Python library for creating **static, animated and interactive 2-D plots**. It is installed with pip:

```
pip install matplotlib
```

Its **pyplot** module contains the plotting functions. It is imported, by convention, with the alias `plt` (any alias is allowed):

```python
import matplotlib.pyplot as plt
```

![The parts of a Matplotlib figure: title, plotting area, x and y axes with ticks and tick labels, axis labels, legend and grid](diagrams/c12-informatics-practices/ch04-plot-anatomy.svg)

The **figure** is the whole window or page that holds the plot. It contains the **plotting area** (axes) and around it the **title**, the **x-axis and y-axis** with their **ticks** (marks on an axis) and **tick labels**, the **axis labels**, the **legend** (key) and optional **grid lines**.

Three basic functions:

- `plt.plot(x, y)` — draws the graph (a line by default) with x values on the x-axis and y values on the y-axis.
- `plt.show()` — displays the figure.
- `plt.savefig('name.png')` — saves the figure as an image file (.png, .jpg, .pdf, .svg …); call it **before** `show()`, because show() clears the figure.

**Program 4-1 — a simple line chart** (our sample data: maximum temperature on three dates):

```python
import matplotlib.pyplot as plt
date = ["25/12", "26/12", "27/12"]
temp = [8.5, 10.5, 6.8]
plt.plot(date, temp)        # x = dates, y = temperatures
plt.show()
```

The output is a single line joining the three points; with no labels or title, it is hard for a reader to know what it shows — which is why we customise.

**Table 4.1 — pyplot functions for different plots**

| Function | Draws |
|---|---|
| `plot(x, y)` | line plot (also markers only, with a marker and no line) |
| `bar(x, height)` | vertical bar chart (`barh` for horizontal) |
| `hist(x, bins)` | histogram |
| `boxplot(x)` | box-and-whisker plot |
| `pie(x, labels)` | pie chart |
| `scatter(x, y)` | scatter plot |

## 4.3 Customisation of plots

**Table 4.2 — customisation functions**

| Function | Purpose | Example |
|---|---|---|
| `grid(True)` | shows grid lines | `plt.grid(True)` |
| `legend()` | shows the legend (uses each line's `label=`) | `plt.legend(loc='upper left')` |
| `savefig()` | saves the figure | `plt.savefig('temp.png')` |
| `show()` | displays the figure | `plt.show()` |
| `title()` | sets the title | `plt.title('Date-wise temperature')` |
| `xlabel()` / `ylabel()` | label for the x / y axis | `plt.ylabel('Temperature (°C)')` |
| `xticks()` / `yticks()` | sets tick positions and labels | `plt.yticks([6, 8, 10, 12])` |

**Program 4-2 — the temperature chart, customised:**

```python
import matplotlib.pyplot as plt
date = ["25/12", "26/12", "27/12"]
temp = [8.5, 10.5, 6.8]
plt.plot(date, temp)
plt.xlabel("Date")                         # x-axis label
plt.ylabel("Temperature (°C)")             # y-axis label
plt.title("Date-wise Maximum Temperature") # title
plt.grid(True)                             # grid lines
plt.yticks(temp)                           # ticks only at the plotted values
plt.show()
```

**Think and Reflect — if plot() gets only one list, does Matplotlib generate both x and y?** It treats the single list as the **y values** and generates the x values itself as 0, 1, 2, … (the positions). `plt.plot([8.5, 10.5, 6.8])` draws the same shape with x = 0, 1, 2.

### 4.3.1 Marker

A **marker** is a symbol drawn at each data point of a line or scatter plot. Set it with `marker=` and its size with `markersize=` (or `ms`), colour with `markeredgecolor`/`markerfacecolor`.

**Table 4.3 — common markers**

| Code | Marker | Code | Marker |
|---|---|---|---|
| `'.'` | point | `'s'` | square |
| `','` | pixel | `'p'` | pentagon |
| `'o'` | circle | `'*'` | star |
| `'v'` `'^'` `'<'` `'>'` | triangles (down, up, left, right) | `'h'` `'H'` | hexagons |
| `'1'` `'2'` `'3'` `'4'` | tri-markers | `'+'` | plus |
| `'8'` | octagon | `'x'` / `'X'` | cross / filled cross |
| `'D'` / `'d'` | diamond / thin diamond | `'|'` / `'_'` | vertical / horizontal line |

### 4.3.2 Colour

Colours can be given as a **single-character code**, a **full name** (`'orange'`, `'purple'`, `'brown'`), or a hex code (`'#1f4e79'`).

**Table 4.4 — colour codes**

| Code | Colour | Code | Colour |
|---|---|---|---|
| `'b'` | blue | `'m'` | magenta |
| `'g'` | green | `'y'` | yellow |
| `'r'` | red | `'k'` | black |
| `'c'` | cyan | `'w'` | white |

### 4.3.3 Linewidth and line style

- `linewidth=` (or `lw`) — thickness of the line in points; the default is 1, larger is thicker.
- `linestyle=` (or `ls`) — `'solid'` (`'-'`, default), `'dotted'` (`':'`), `'dashed'` (`'--'`), `'dashdot'` (`'-.'`).

A **format string** combines colour, marker and line style in one: `plt.plot(x, y, 'r--o')` = red dashed line with circle markers.

**Program 4-3 — average weight against average height of children aged 8 to 16** (sample data):

```python
import matplotlib.pyplot as plt
import pandas as pd
height = [121.9, 124.5, 129.5, 134.6, 139.7, 147.3, 152.4, 157.5, 162.6]   # cm
weight = [19.7, 21.3, 23.5, 25.9, 28.5, 32.1, 35.7, 39.6, 43.2]            # kg
df = pd.DataFrame({"height": height, "weight": weight})
plt.xlabel("Weight in kg")
plt.ylabel("Height in cm")
plt.title("Average weight vs height of children aged 8-16")
plt.plot(df.weight, df.height, marker='*', markersize=10, color='green',
         linewidth=2, linestyle='dashdot')
plt.show()
```

The output is a green dash-dot line with large star markers at each point, rising steadily: as average weight increases, so does average height.

**Continuous and discrete data.** Data like height, weight or temperature are **continuous** — they are measured and can take any value in a range, including decimals (147.3 cm). Data like the number of students in a class or goals scored are **discrete** — they are counted and take whole-number values. Line plots and histograms suit continuous data; bar charts suit discrete or category data.

## 4.4 The Pandas plot function (Pandas visualisation)

Pandas Series and DataFrames have their own `plot()` method (since pandas 0.17.0). It is a wrapper around pyplot's plot(): Pandas draws the chart using Matplotlib, taking the index as the x-axis and each column as a line, and adds a legend automatically. We still import pyplot to add labels, a title and to call show().

```python
df.plot(kind='line')         # the default kind
```

**Table 4.5 — values of `kind`**

| kind | Plot |
|---|---|
| `'line'` | line plot (default) |
| `'bar'` | vertical bar plot |
| `'barh'` | horizontal bar plot |
| `'hist'` | histogram |
| `'box'` | box plot |
| `'area'` | area plot |
| `'pie'` | pie chart |
| `'scatter'` | scatter plot (needs x and y) |

### 4.4.1 Plotting a line chart

A **line plot** shows the frequency or value of data along a number line or over time: points are joined by straight lines. It suits continuous data and trends over time.

**Activity 4.1 / Table 4.6 — `MelaSales.csv`** (sample data: sales in ₹ at a school mela on the seven days of three weeks):

```
Week 1,Week 2,Week 3
5000,4000,4000
5900,3000,5800
6500,5000,3500
3500,5500,2500
4000,3000,3000
5300,4300,5300
7900,5900,6000
```

**Program 4-4 — line plot of the three weeks:**

```python
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('MelaSales.csv')
df.plot(kind='line', color=['red', 'blue', 'brown'])   # one colour per column
plt.title('Mela Sales Report')
plt.xlabel('Days')
plt.ylabel('Sales in Rs')
plt.show()
```

Three lines appear, one per week, with x = 0 to 6 (the default index) and a legend Week 1, Week 2, Week 3 added automatically.

**Customising the x-axis ticks.** `plt.xticks(ticks, labels)` places our own labels at given positions — e.g. day names instead of 0–6.

**Program 4-5 — line plot with markers, styles and day names:**

```python
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('MelaSales.csv')
df.plot(kind='line', color=['red', 'blue', 'brown'], marker='*', markersize=10,
        linewidth=3, linestyle='--')
plt.title('Mela Sales Report')
plt.xlabel('Days')
plt.ylabel('Sales in Rs')
ticks = df.index.tolist()                          # [0, 1, 2, 3, 4, 5, 6]
plt.xticks(ticks, ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'])
plt.show()
```

**The same with pyplot directly (the CBSE board style)** — monthly sales of two shops with a legend:

```python
import matplotlib.pyplot as plt
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
shopA = [42, 48, 45, 53, 60, 58]        # sales in thousand Rs
shopB = [38, 40, 47, 50, 49, 55]
plt.plot(months, shopA, color='b', marker='o', label='Shop A')
plt.plot(months, shopB, color='r', marker='s', linestyle='--', label='Shop B')
plt.title('Monthly Sales, January to June')
plt.xlabel('Month')
plt.ylabel('Sales (thousand Rs)')
plt.legend()                  # uses the label= of each line
plt.savefig('sales.png')      # save before show()
plt.show()
```

### 4.4.2 Plotting a bar chart

A **bar chart** compares values of **categories** using rectangular bars whose lengths are proportional to the values. Unlike a line plot, the x-axis can hold **text categories** and the order of bars does not imply continuity. Bars can be vertical (`kind='bar'`, `plt.bar`) or horizontal (`kind='barh'`, `plt.barh`).

**Table 4.7** adds a Day column to MelaSales.csv:

```
Week 1,Week 2,Week 3,Day
5000,4000,4000,Monday
5900,3000,5800,Tuesday
6500,5000,3500,Wednesday
3500,5500,2500,Thursday
4000,3000,3000,Friday
5300,4300,5300,Saturday
7900,5900,6000,Sunday
```

**Program 4-6 — bar chart with the days on the x-axis:**

```python
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('MelaSales.csv')
df.plot(kind='bar', x='Day', title='Mela Sales Report')   # x= picks the column for the x-axis
plt.ylabel('Sales in Rs')
plt.show()
```

Each day gets a group of three bars (Week 1, 2, 3) — **grouped bars**.

**Program 4-7 — customised bars:**

```python
df.plot(kind='bar', x='Day', title='Mela Sales Report',
        color=['red', 'yellow', 'purple'], edgecolor='Green', linewidth=2, linestyle='--')
```

**The same with pyplot directly** — strength of each stream in a school:

```python
import matplotlib.pyplot as plt
streams = ['Science', 'Commerce', 'Humanities']
students = [120, 95, 80]
plt.bar(streams, students, color=['g', 'b', 'm'], width=0.5, edgecolor='k')
plt.title('Students in each stream')
plt.xlabel('Stream')
plt.ylabel('Number of students')
plt.show()
```

`width` sets bar thickness (default 0.8). For two series side by side with pyplot, shift the x positions: `x = range(3)`, `plt.bar([i - 0.2 for i in x], boys, width=0.4, label='Boys')`, `plt.bar([i + 0.2 for i in x], girls, width=0.4, label='Girls')`, then `plt.xticks(x, streams)` and `plt.legend()`.

### 4.4.3 Plotting a histogram

A **histogram** shows the **distribution** of continuous numerical data. The range of values is divided into intervals called **bins**; the height of each bar is the **number of values (frequency)** falling in that bin. Bars touch each other because the bins are continuous. (A bar chart compares categories; a histogram shows how one numeric variable is spread.)

![A histogram of 15 students' marks with bins of width 10: bar heights are the counts in each interval](diagrams/c12-informatics-practices/ch04-histogram.svg)

**Program 4-8 — histogram of heights and weights with Pandas:**

```python
import pandas as pd
import matplotlib.pyplot as plt
data = {'Name': ['Arnav', 'Sheela', 'Azhar', 'Bincy', 'Yash', 'Nazar'],
        'Height': [60, 61, 63, 65, 61, 60],
        'Weight': [47, 89, 52, 58, 50, 47]}
df = pd.DataFrame(data)
df.plot(kind='hist')            # bins chosen automatically (10)
plt.show()
```

Both numeric columns are drawn as overlapping histograms in different colours; Name is ignored.

**Program 4-9 — choosing bins.** `bins` can be an integer (number of equal bins) or a list/range of bin edges:

```python
df.plot(kind='hist', bins=20)
df.plot(kind='hist', bins=[45, 50, 55, 60, 65, 70, 75, 80, 85, 90])
df.plot(kind='hist', bins=range(45, 96, 5))
```

**Customising a histogram:** `edgecolor` (bar borders), `linestyle` and `linewidth` (border style and thickness), `fill=False` (hollow bars), `hatch` (a fill pattern such as `'o'`, `'/'`, `'*'`, `'-'`), `alpha` (transparency 0–1):

```python
df.plot(kind='hist', edgecolor='Green', linewidth=2, linestyle=':', fill=False, hatch='o')
```

**The CBSE style with pyplot:**

```python
import matplotlib.pyplot as plt
marks = [34, 45, 56, 67, 72, 38, 49, 51, 63, 77, 82, 58, 61, 44, 90]
plt.hist(marks, bins=[30, 40, 50, 60, 70, 80, 90, 100], color='orange', edgecolor='black')
plt.title('Distribution of marks')
plt.xlabel('Marks')
plt.ylabel('Number of students')
plt.show()
```

Counts per bin: 30–40: 2 (34, 38); 40–50: 3 (44, 45, 49); 50–60: 3 (51, 56, 58); 60–70: 3 (61, 63, 67); 70–80: 2 (72, 77); 80–90: 1 (82); 90–100: 1 (90). Each bin includes its left edge and excludes its right edge, except the last bin, which includes both (so 90 falls in 90–100). `bins=4` would instead make four equal bins from the minimum 34 to the maximum 90 (width 14). Other options: `histtype='step'` (outline only), `cumulative=True`, `orientation='horizontal'`.

**Using open data.** **Open data** is data that anyone can freely access, use and share. The Government of India's **Open Government Data Platform, data.gov.in**, publishes thousands of datasets from ministries and departments. NCERT uses the India Meteorological Department dataset "Seasonal and Annual Min/Max Temp Series – India from 1901 to 2017".

**Program 4-10 — histograms of annual minimum and maximum temperatures:**

```python
import pandas as pd
import matplotlib.pyplot as plt
data = pd.read_csv("Min_Max_Seasonal_IMD_2017.csv", usecols=['ANNUAL - MIN', 'ANNUAL - MAX'])
df = pd.DataFrame(data)
df.plot(kind='hist', alpha=0.5, title='Annual Min and Max Temperature (1901-2017)', color=['blue', 'red'])
plt.xlabel('Temperature in degree Celsius')
plt.show()
```

`usecols` reads only the columns we need. The two histograms show that annual maximum temperatures lie in a band far above the minimum ones, with no overlap.

**Program 4-11 — frequency polygon.** A **frequency polygon** joins the mid-points of the tops of histogram bars with straight lines. Using NumPy to get the counts and bin edges:

```python
import numpy as np
y, edges = np.histogram(df['ANNUAL - MIN'], bins=15)
mid = 0.5 * (edges[1:] + edges[:-1])    # midpoint of each bin
df['ANNUAL - MIN'].plot(kind='hist', bins=15, alpha=0.5)
plt.plot(mid, y, '-*')                 # the polygon over the bars
plt.show()
```

### 4.4.4 Plotting a scatter chart

A **scatter chart** plots pairs of values as dots, one variable on each axis, to show whether and how the two are **related** (correlated). Dots rising from left to right show a positive relationship, falling show a negative one, a shapeless cloud shows no relationship. A third variable can be shown by the **size, shape or colour** of the dots — a **bubble chart** when size is used.

**Program 4-12 — discount vs sales of a designer-bag seller:**

```python
import matplotlib.pyplot as plt
discount = [10, 20, 30, 40, 50]
saleInRs = [40000, 45000, 48000, 50100, 54000]
plt.scatter(discount, saleInRs)
plt.title('Sales vs Discount')
plt.xlabel('Discount offered (%)')
plt.ylabel('Sales in Rs')
plt.show()
```

The dots rise with the discount: higher discounts go with higher sales (a positive relationship).

**Program 4-13 — bubble sizes and colours:**

```python
size = [d * 10 for d in discount]          # bubble size proportional to discount
plt.scatter(discount, saleInRs, s=size, color='red', linewidth=1, marker='*', edgecolor='blue')
```

**Activity 4.2 — what does each bubble represent?** Each bubble is one discount offer: its x-position is the discount percentage, its y-position the sales at that discount, and its size grows with the discount.

**Think and Reflect — `df.plot(kind='scatter')` instead of `plt.scatter()`?** It draws the same kind of chart from a DataFrame, but `x=` and `y=` column names must be given: `df.plot(kind='scatter', x='discount', y='saleInRs')`; without them pandas raises an error, since a scatter needs two variables.

### 4.4.5 Plotting quartiles and box plot

Quartiles divide the **sorted** data into four equal parts (Chapter 3): **Q1** (25% of data below), **Q2 = median**, **Q3** (75% below). The **interquartile range (IQR) = Q3 − Q1** holds the middle 50% of the data.

A **box plot** (box-and-whisker plot) draws the **five-number summary** — minimum, Q1, median, Q3, maximum:

![A box plot: the box runs from Q1 to Q3 with a line at the median, whiskers reach the smallest and largest values within 1.5 × IQR, and points beyond are outliers](diagrams/c12-informatics-practices/ch04-boxplot.svg)

- the **box** runs from Q1 to Q3, with a line at the **median**;
- the **whiskers** extend to the smallest and largest values that are not outliers;
- **outliers** — values more than 1.5 × IQR beyond the box — are drawn as separate points.

Worked example: weekly screen time (hours) of ten students — 12, 15, 18, 20, 22, 25, 28, 30, 35, 60. Pandas gives Q1 = 18.5, median = 23.5, Q3 = 29.5, so IQR = 11 and the upper limit is 29.5 + 1.5 × 11 = 46. The value 60 is above 46, so it is plotted as an **outlier**; the upper whisker stops at 35.

**Program 4-14 — box plots of subject marks (`Marks.csv`, marks of 13 students in five subjects):**

```python
import pandas as pd
import matplotlib.pyplot as plt
data = pd.read_csv('Marks.csv')
df = pd.DataFrame(data)
df.plot(kind='box')
plt.title('Performance analysis')
plt.xlabel('Subjects')
plt.ylabel('Marks')
plt.show()
```

One box per subject, side by side: the subject whose box is highest has the best typical marks, a tall box means widely spread marks, and isolated dots are students far from the rest.

**Think and Reflect — what if a label or index passed is not in the DataFrame?** Pandas raises a **KeyError** naming the missing label (e.g. `df['Maths ']` with an extra space), so the column names must be typed exactly as in the file.

**Program 4-15 — resort ratings.** Five years of ratings of three resorts are drawn as box plots: `df.plot(kind='box', title='Compare resort ratings', color='red', vert=False)` (`vert=False` draws horizontal boxes). **Think and Reflect — which resort deserves the award?** The one whose box is highest **and** shortest: a high median rating with little spread means consistently good service. A resort with a high maximum but a long box is unreliable.

**Customising:** `vert=False` (horizontal), `color='red'`, `patch_artist=True` with pyplot to fill boxes, `showmeans=True` to mark the mean. With pyplot: `plt.boxplot([list1, list2], labels=['A', 'B'])`.

### 4.4.6 Plotting a pie chart

A **pie chart** is a circle divided into **sectors (wedges)**, each showing a part of the whole; a sector's angle is proportional to its share (share × 360°). It suits a small number of categories that add up to a meaningful total.

With Pandas, either name the column (`y='column'`) or use `subplots=True`; labels come from the index.

**Program 4-16 — the mass of the planets (index = planet names):**

```python
df.plot(kind='pie', y='mass')
```

**Program 4-17 — forest cover of the north-eastern states (Table 4.10):**

```python
df.plot(kind='pie', y='ForestCover', title='Forest cover of North Eastern states', legend=False)
```

**Think and Reflect — effect of `legend=False`?** The legend box is not drawn; the wedges are still labelled with the state names from the index, so the chart is cleaner.

**Program 4-18 — explode and percentages:**

```python
exp = [0.1, 0, 0, 0, 0, 0, 0, 0]          # pull out the first wedge
df.plot(kind='pie', y='ForestCover', explode=exp, autopct="%.2f", legend=False,
        colors=['red', 'yellow', 'green', 'orange', 'blue', 'pink', 'purple', 'brown'])
```

- `explode` — a list with one value per wedge; a non-zero value pulls that wedge out by that fraction of the radius.
- `autopct="%.2f"` — writes each wedge's percentage on it, with 2 decimals (`"%1.1f%%"` adds a % sign).

**Activity 4.3 — planets' radii as a pie chart:** `df.plot(kind='pie', y='radius', title='Radius of planets')` with the planet names as the index.

With pyplot: `plt.pie(values, labels=names, autopct='%1.1f%%', explode=exp)`, then `plt.axis('equal')` to keep the pie circular.

### Which chart when?

| Question | Chart |
|---|---|
| How does something change over time? | line |
| Which category is biggest? | bar |
| How are values of one variable distributed? | histogram |
| Are two variables related? | scatter |
| What are the median, spread and outliers? | box plot |
| What share does each part have of the whole? | pie |

## Key terms

- **Data visualisation** — showing data graphically to reveal patterns.
- **Figure** — the whole plot window; **axes** — the plotting area.
- **Tick / tick label** — mark on an axis / its text.
- **Legend** — key explaining colours or markers.
- **Marker** — symbol at each data point.
- **Bin** — interval of a histogram.
- **Frequency polygon** — line joining mid-points of histogram bars.
- **Outlier** — value far from the rest (beyond 1.5 × IQR in a box plot).
- **Open data** — data free for anyone to use (data.gov.in).

## Summary / Key points to remember

- `import matplotlib.pyplot as plt`; draw with plot/bar/hist/scatter/boxplot/pie; show() displays; savefig() saves (call before show()).
- xlabel, ylabel, title, legend, grid, xticks, yticks customise a plot; legend() needs `label=` on each plotted series.
- marker, markersize, color, linewidth, linestyle style a line.
- Pandas `df.plot(kind=...)` draws from a DataFrame: index on x, one series per column, legend automatic.
- Bar charts compare categories; histograms show distributions with bins; bars of a histogram touch.
- Box plots show min, Q1, median, Q3, max and outliers; pie charts show parts of a whole.

## Common mistakes in the exam

1. Calling `plt.legend()` without giving `label=` to the lines — the legend is empty (Matplotlib warns "No artists with labels found").
2. Writing `plt.xlabel = 'Month'` instead of calling `plt.xlabel('Month')`.
3. Calling savefig() after show() — the saved file is blank.
4. Confusing bar chart and histogram (categories vs bins of numbers).
5. Forgetting `import matplotlib.pyplot as plt`.
6. Giving x and y lists of different lengths to plot() — ValueError.

## NCERT exercise solutions

**Q1. What is the purpose of the Matplotlib library?**
Matplotlib is a Python library used to create static, animated and interactive 2-D visualisations — line plots, bar charts, histograms, scatter plots, box plots, pie charts and more — from data, and to customise and save them as image files. Its pyplot module provides simple functions (plot, bar, hist, show, savefig) for this, and Pandas uses it for `df.plot()`.

**Q2. What are some of the major components of any graph or plot?**
Figure (the overall window), plotting area/axes, x-axis and y-axis, ticks and tick labels, axis labels, title, legend, grid lines, and the plotted data itself (lines, markers, bars).

**Q3. Name the function used to save a plot.**
`savefig()` — e.g. `plt.savefig('sales.png')`.

**Q4. Write short notes on different customisation options available with any plot.**
- Labels and title: `xlabel()`, `ylabel()`, `title()` describe the axes and the chart.
- Legend: `legend()` shows which colour/marker stands for which series, using `label=`.
- Grid: `grid(True)` adds grid lines for easier reading.
- Ticks: `xticks()`/`yticks()` set tick positions and their labels (e.g. day names).
- Marker and size: `marker='o'`, `markersize=10`.
- Colour: `color='r'` or a name or hex code.
- Line width and style: `linewidth=2`, `linestyle='dashed'`.
- For bars and histograms: `width`, `edgecolor`, `fill`, `hatch`, `bins`; for pies: `explode`, `autopct`; for box plots: `vert`.

**Q5. What is the purpose of a legend?**
A legend is a key that identifies what each line, bar or marker in a plot represents — essential when several data series share one plot (e.g. Week 1, Week 2, Week 3 lines). It is shown with `plt.legend()` and takes its text from the `label` of each series (Pandas adds it automatically).

**Q6. Define Pandas visualisation.**
Pandas visualisation means drawing plots directly from Pandas Series and DataFrames with their `plot()` method, which internally uses Matplotlib. The `kind` argument chooses the chart ('line', 'bar', 'barh', 'hist', 'box', 'area', 'pie', 'scatter'); the index becomes the x-axis, columns become series, and a legend is added automatically, so a chart can be drawn from tabular data in one line.

**Q7. What is open data? Name any two websites from which we can download open data.**
Open data is data that is freely available for anyone to access, use, modify and share, usually published by governments and organisations. Sources: data.gov.in (Open Government Data Platform India) and data.worldbank.org (World Bank Open Data); others include the UCI Machine Learning Repository and kaggle.com datasets.

**Q8. Give an example of data comparison where a scatter plot is suitable.**
Comparing the hours each student studied with the marks they scored: each student is a dot (x = study hours, y = marks), and the cloud of dots shows whether more study goes with higher marks. Other examples: discount offered vs sales, height vs weight, temperature vs ice-cream sales.

**Q9. Name the plot that displays a statistical summary.**
The **box plot** (box-and-whisker plot), which displays the minimum, first quartile, median, third quartile, maximum and outliers.

*Plot the following data with a title and axis labels.*

**Q10. Tickets sold on days 1 to 7: 2000, 2800, 3000, 2500, 2300, 2500, 1000. Replace day numbers with Monday–Sunday, magenta line.**

```python
import matplotlib.pyplot as plt
days = [1, 2, 3, 4, 5, 6, 7]
tickets = [2000, 2800, 3000, 2500, 2300, 2500, 1000]
plt.plot(days, tickets, color='m', marker='o')
plt.xticks(days, ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'])
plt.title('Tickets sold in a week')
plt.xlabel('Day')
plt.ylabel('Number of tickets sold')
plt.show()
```

The line peaks on Wednesday (3000) and drops sharply on Sunday (1000); 16,100 tickets in all, 2,300 a day on average.

**Q11. Number of Science, Commerce and Humanities courses in different colleges of a university — store in CSV, draw a bar plot.** (Use the data you collect; sample `courses.csv`:)

```
College,Science,Commerce,Humanities
College A,12,8,10
College B,9,11,14
College C,15,6,7
```

```python
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('courses.csv')
df.plot(kind='bar', x='College', color=['green', 'blue', 'orange'])
plt.title('Courses offered by colleges')
plt.xlabel('College')
plt.ylabel('Number of courses')
plt.show()
```

**Q12. Screen time of boys and girls of the class — store in CSV, draw a box plot.** Sample `screentime.csv` (hours per day):

```
Boys,Girls
3,2
4,3.5
5,2.5
2.5,4
6,3
3.5,2
8,3
```

```python
df = pd.read_csv('screentime.csv')
df.plot(kind='box')
plt.title('Daily screen time')
plt.xlabel('Group')
plt.ylabel('Hours per day')
plt.show()
```

Read the result: the higher median line shows which group spends more time on screens, the taller box shows more variation, and a point beyond a whisker (here 8 hours) is an outlier.

**Q13. Using the box plot of Figure 4.18, fill in the blanks** (medians, highest and lowest values, subject with two outliers, subject with least variation). The answers are read from the figure using these rules: the **median** is the line inside each box; the **highest and lowest** non-outlier values are the ends of the whiskers (and an outlier point, if any, beyond them); a subject with **two outliers** shows two separate dots outside its whiskers; the subject with the **least variation** has the shortest box (smallest IQR) and shortest whiskers. Locate each feature on the printed figure and read its value off the y-axis.

**Q14. Minimum and maximum temperature of your city for a month — histogram.** Sample program (fill in the 30 values you record):

```python
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('city_temp.csv')          # columns: Date, MinTemp, MaxTemp
df[['MinTemp', 'MaxTemp']].plot(kind='hist', bins=8, alpha=0.6, color=['blue', 'red'], edgecolor='black')
plt.title('Daily min and max temperatures in December')
plt.xlabel('Temperature (°C)')
plt.ylabel('Number of days')
plt.show()
```

**Q15. Questionnaire of at least five questions; compile the answers as percentages; show a bar chart and a scatter diagram.** Steps: (1) frame questions such as hours of sleep, travel time to school, number of family members, marks in the last test, minutes of exercise; (2) collect answers from classmates (anonymously); (3) store them in `survey.csv`; (4) compute percentages, e.g. `pct = df['Sleep'].value_counts(normalize=True) * 100`; (5) draw `pct.plot(kind='bar')` with title and labels; (6) draw a scatter of two numeric answers, e.g. `df.plot(kind='scatter', x='ExerciseMin', y='Marks')`, to see whether they are related.

```python
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('survey.csv')
pct = df['SleepHours'].value_counts(normalize=True).sort_index() * 100
pct.plot(kind='bar', color='teal')
plt.title('Hours of sleep (% of students)')
plt.xlabel('Hours of sleep')
plt.ylabel('Percentage of students')
plt.show()
df.plot(kind='scatter', x='ExerciseMin', y='Marks', color='red')
plt.title('Exercise time vs marks')
plt.show()
```

**Q16. Population and literacy of states from data.gov.in — scatter by region with diamond markers sized by √literacy, then the average literacy of each region as a bar chart.**

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df = pd.read_csv('state_data.csv')      # columns: State, Population, LiteracyRate, Region
colours = {'East': 'red', 'West': 'blue', 'North': 'green', 'South': 'orange'}
for region, grp in df.groupby('Region'):
    plt.scatter(grp['Population'], grp['LiteracyRate'], marker='D',
                s=np.sqrt(grp['LiteracyRate']) * 10, color=colours[region], label=region)
plt.title('Population vs literacy rate of states')
plt.xlabel('Population')
plt.ylabel('Literacy rate (%)')
plt.legend()
plt.show()
df.groupby('Region')['LiteracyRate'].mean().plot(kind='bar', color='purple')
plt.title('Average literacy rate by region')
plt.xlabel('Region')
plt.ylabel('Average literacy rate (%)')
plt.show()
```

(The marker size `s` is in points²; multiplying √literacy by a constant such as 10 makes the bubbles visible. Download the "final population totals" and "state-wise literacy rate" files from data.gov.in, merge them on the state name, and add the Region column yourself.)

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** A student wants to show (a) how the price of petrol changed over 12 months, (b) how many students chose each of five sports, and (c) how the heights of 200 students are spread. Which chart suits each, and why?

::: solve
Step: (a) Price over months is continuous change over time, so a line plot shows the trend.
Step: (b) Five sports are separate categories with counts, so a bar chart compares them.
Step: (c) Heights of 200 students are continuous values whose spread we want, so a histogram with bins fits.
Step: Functions: plt.plot(), plt.bar(), plt.hist().
Answer: (a) A line plot, `plt.plot(months, price)`, because the data is a value changing over time and joining the points shows rises and falls month by month. (b) A bar chart, `plt.bar(sports, count)`, because sports are separate categories and bar lengths make the comparison of counts easy; the order of the bars has no meaning. (c) A histogram, `plt.hist(heights, bins=10)`, because height is a continuous variable and we want its distribution — how many students fall in each height interval — which a histogram shows with touching bars.
:::

**Q2.** Find and correct the errors: `import matplotlib as plt`, `plt.plot(x, y, colour='red', label='Sales')`, `plt.xlabel = 'Month'`, `plt.show()`, `plt.savefig('a.png')`.

::: solve
Step: The plotting functions are in matplotlib.pyplot, so the import must be import matplotlib.pyplot as plt.
Step: The keyword is spelt color (American spelling), not colour.
Step: xlabel is a function: plt.xlabel('Month'); assigning to it replaces the function.
Step: savefig() must come before show(), otherwise an empty image may be saved; legend() is also needed to show the label.
Answer: Corrected code: `import matplotlib.pyplot as plt` (pyplot holds plot, xlabel and the rest); `plt.plot(x, y, color='red', label='Sales')` (the parameter is color); `plt.xlabel('Month')` (xlabel is called, not assigned); `plt.legend()` (so that the label 'Sales' is actually displayed); `plt.savefig('a.png')` and then `plt.show()`, because show() displays and then clears the figure, so saving afterwards would give a blank image.
:::

### Long answer question (5 marks)

**Q3.** Write a program to plot the monthly sales (in ₹ lakh) of two products for January–June — Product A: 12, 15, 14, 18, 21, 19; Product B: 10, 11, 16, 15, 17, 22 — as a line chart with markers, title, axis labels, legend and grid, and save it. Then state two conclusions a manager can draw from the chart.

::: solve
Step: Import pyplot and store months and the two sales lists.
Step: Call plt.plot() twice, each with a colour, marker and label.
Step: Add title, xlabel, ylabel, legend and grid, then savefig before show.
Step: A rises from 12 to a peak of 21 in May and dips to 19 in June; B rises from 10 to 22.
Step: B overtakes A in March (16 vs 14) and again in June (22 vs 19): B is growing faster.
Answer: The program is: `import matplotlib.pyplot as plt`; `months = ['Jan','Feb','Mar','Apr','May','Jun']`; `A = [12,15,14,18,21,19]`; `B = [10,11,16,15,17,22]`; `plt.plot(months, A, color='b', marker='o', label='Product A')`; `plt.plot(months, B, color='g', marker='s', linestyle='--', label='Product B')`; `plt.title('Monthly sales, Jan-Jun')`; `plt.xlabel('Month')`; `plt.ylabel('Sales (Rs lakh)')`; `plt.legend()`; `plt.grid(True)`; `plt.savefig('sales.png')`; `plt.show()`.
Answer: The two plot() calls draw two lines on the same axes; label= gives each line its name, and legend() displays the key so the reader knows which line is which. savefig() is called before show() because show() clears the figure after displaying it. Markers make the six monthly values easy to read, and the grid helps compare heights across months.
Answer: Conclusions: (1) Both products grew over the six months — A from 12 to 19 lakh and B from 10 to 22 lakh — but B grew faster, more than doubling, and ended above A in June. (2) Product A peaked in May (21) and fell in June, while B kept rising, so the manager may increase stock and promotion for B and investigate A's June drop. Total sales were A 99 lakh and B 91 lakh, so A still sold more over the period. A line chart makes such trends and cross-overs visible at a glance, which a table of numbers does not.
:::

## Practice questions

1. (1 mark) Which function sets the label of the y-axis? (a) ylabel() (b) yticks() (c) ylabels() (d) label()
2. (1 mark) Which `kind` draws a horizontal bar chart in Pandas?
3. (1 mark) What does `autopct` do in a pie chart?
4. (2 marks) Differentiate between a bar chart and a histogram.
5. (2 marks) Write the statement to draw a histogram of the list `ages` with 5 bins and black bar edges.
6. (3 marks) Write a program to draw a bar chart of the population (in crore) of four states: UP 24, Maharashtra 12.5, Bihar 12.8, West Bengal 10. Give a title, axis labels and different colours.
7. (4 marks) The marks of a class are 45, 52, 58, 61, 63, 67, 70, 72, 75, 98. Find Q1, median and Q3 (pandas method), decide whether 98 is an outlier, and write the statement to draw its box plot.

### Answers

1. (a) ylabel().
2. `kind='barh'`.
3. It writes the percentage value of each wedge on the wedge, in the given format (e.g. `"%.2f"`).
4. A bar chart compares values of separate categories (text on the x-axis), with gaps between bars; a histogram shows the distribution of a continuous numeric variable divided into bins, with touching bars whose heights are frequencies.
5. `plt.hist(ages, bins=5, edgecolor='black')` followed by `plt.show()`.
6. `import matplotlib.pyplot as plt` · `states = ['UP', 'Maharashtra', 'Bihar', 'West Bengal']` · `pop = [24, 12.5, 12.8, 10]` · `plt.bar(states, pop, color=['r', 'g', 'b', 'm'])` · `plt.title('Population of states')` · `plt.xlabel('State')` · `plt.ylabel('Population (crore)')` · `plt.show()`.
7. Sorted already; n = 10. Pandas' quantile: Q1 at position 0.25 × 9 = 2.25 → 58 + 0.25 × (61 − 58) = 58.75; median = (63 + 67)/2 = 65; Q3 at position 6.75 → 70 + 0.75 × (72 − 70) = 71.5. IQR = 12.75; upper limit = 71.5 + 1.5 × 12.75 = 90.625, so 98 is an outlier (drawn as a dot; the whisker stops at 75). Statement: `plt.boxplot([45, 52, 58, 61, 63, 67, 70, 72, 75, 98])` then `plt.show()`.
