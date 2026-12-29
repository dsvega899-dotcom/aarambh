---
title: Time-Based Data
chapter: 9
summary: Time series, its four components, additive and multiplicative models, secular trend, moving averages (odd and even period) and the least-squares straight-line trend with forecasting — CBSE Applied Mathematics Class 12, Unit VI, every syllabus topic, with worked examples and exercises solved.
---
## Chapter coverage

Every topic of the CBSE 2026-27 syllabus for this unit (Applied Mathematics, code 241), in syllabus order:

- ✅ 9.1 Meaning and definition of time series · chronological data, notation, examples, uses of time-series analysis (CBSE syllabus 6.1)
- ✅ 9.2 Components of time series · secular trend, seasonal variation, cyclical variation and the four phases of a business cycle, irregular variation, additive and multiplicative models (CBSE syllabus 6.2)
- ✅ 9.3 Time series analysis for univariate data · the straight-line trend y = a + bx, meaning of a and b, origin and unit, estimating values, shifting the origin (CBSE syllabus 6.3)
- ✅ 9.4 Secular trend · long-term increase or decrease, types of trend, graphs, freehand and semi-average methods in brief (CBSE syllabus 6.4)
- ✅ 9.5 Methods of measuring trend · moving averages (3-yearly, 5-yearly, 4-yearly centred), method of least squares with normal equations and shortcuts for odd and even n, forecasting, merits and demerits (CBSE syllabus 6.5)
- ✅ Worked exercises with full solutions

> **CBSE 2026-27:** Unit VI, Time-Based Data, carries 6 marks in Applied Mathematics (241). Index numbers were taught with this topic in the older 2021 support material ("Index Numbers and Time Based Data") but are not in the 2026-27 Class XII syllabus, so they are not covered here. The syllabus asks only for a straight-line trend (fitted by least squares) and moving averages of odd and even period; curve fitting and the measurement of seasonal indices are not listed.

## 9.1 Meaning and definition of time series

### 9.1.1 What is a time series?

Much of the data that a business or government studies is collected again and again over time: the sales of a shop every month, the production of a steel plant every year, the price of a share at the close of every trading day, the rainfall of a city every season. When such values are written in the order of time in which they occurred, the data is called a **time series**.

**Definition.** A **time series** is a set of observations of a variable recorded at successive points or periods of time, arranged in **chronological order** (the order of time).

The time points are usually **equally spaced**: every hour, day, week, month, quarter or year. A time series is therefore a set of ordered pairs

(t₁, y₁), (t₂, y₂), (t₃, y₃), …, (tₙ, yₙ)

where tᵢ is the time (the independent variable) and yᵢ is the value of the variable at that time (the dependent variable). We often write y = f(t): the value of y is regarded as a function of time.

Some standard definitions found in statistics books say the same thing in different words:
- a time series is a collection of readings belonging to different time periods of some economic or business variable;
- a time series is a sequence of values of a variable measured at equal intervals of time.

The key words are **one variable**, **different times** and **arranged in order of time**.

### 9.1.2 Examples of time series

| Area | Variable recorded | Time interval |
|---|---|---|
| Business | Monthly sales of a car company | Month |
| Industry | Annual production of cement in India | Year |
| Economics | Consumer price inflation | Month |
| Finance | Closing value of the Sensex | Trading day |
| Agriculture | Production of wheat | Crop year |
| Demography | Population of a state at each census | 10 years |
| Weather | Maximum temperature of Delhi | Day |
| Health | Number of patients visiting a hospital OPD | Week |

**Not a time series:** the marks of 40 students in one test, the heights of players in a team, or the sales of 10 different shops in March 2025. These values belong to different units at the **same** time (cross-sectional data), not to the same unit at different times.

### 9.1.3 Uses of time-series analysis

Studying a time series means separating and measuring the forces that make the values change over time. This is useful because:

1. **Understanding past behaviour.** It shows how the variable has behaved: whether it is growing, falling, steady, or moving in waves.
2. **Forecasting.** Once the pattern of the past is known, it can be extended to estimate future values: next year's sales, future demand for electricity, future population. Forecasting is the most important use for business planning.
3. **Planning and decision-making.** Governments plan production, imports, schools and hospitals from forecasts; firms plan inventory, staff and investment.
4. **Evaluating current performance.** Actual values can be compared with the trend (expected) values to judge whether performance is better or worse than normal.
5. **Comparison.** Two or more series (for example the sales of two branches) can be compared after their trends are measured.
6. **Isolating the effect of each component.** It separates the long-term trend from seasonal and cyclical swings, so that a seasonal rise is not mistaken for real growth.

### Worked examples (9.1)

**Example 9.1.** State which of the following are time series. Give a reason.

(a) Number of mobile phones sold by a dealer in each month of 2025.

(b) Weights of 30 newborn babies in a hospital on 1 March 2025.

(c) India's foreign exchange reserves at the end of each year from 2015 to 2024.

(d) Prices of a litre of milk in 12 different cities on the same day.

**Solution.**

(a) Time series: one variable (sales of one dealer) recorded month after month in time order.

(b) Not a time series: different babies at one point of time.

(c) Time series: one variable recorded at the end of each year in order of time.

(d) Not a time series: different cities at the same time.

**Example 9.2.** The following table gives the yearly production of a factory. Identify the independent and dependent variables and write the data as ordered pairs.

| Year | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|
| Production (thousand units) | 12 | 15 | 17 | 20 | 21 |

**Solution.** Time (year) is the independent variable t and production is the dependent variable y. The time series is (2020, 12), (2021, 15), (2022, 17), (2023, 20), (2024, 21). The values are equally spaced one year apart and arranged chronologically.

**Example 9.3.** Give three reasons why a company manufacturing air conditioners should analyse its monthly sales over the last ten years.

**Solution.** (i) To find the long-term growth of sales, so that the factory capacity can be planned. (ii) To measure the seasonal rise in summer months, so that production and stock can be built up before April and staff are hired in time. (iii) To forecast next year's monthly sales for budgeting and raw-material purchase, and to compare actual sales with the expected (trend) level to judge the performance of the sales team.

## 9.2 Components of time series

The value of a time series at any time is the result of several forces acting together. These forces are called the **components** of the time series. There are four of them.

| Component | Symbol | Duration | Nature |
|---|---|---|---|
| Secular trend | T | Long term (many years) | Smooth, general direction |
| Seasonal variation | S | Within one year | Regular, periodic, predictable |
| Cyclical variation | C | More than one year (several years) | Wave-like, oscillatory, not of fixed length |
| Irregular variation | I | Short, unpredictable | Random, erratic |

Seasonal and cyclical variations are together called **periodic** (or regular) variations, because they repeat; irregular variation is non-periodic.

### 9.2.1 Secular trend (T)

The **secular trend** (or simply **trend**) is the general tendency of a time series to **increase, decrease or remain steady over a long period of time**. "Secular" means long-lasting. The trend shows the smooth underlying movement of the data, ignoring short-term ups and downs.

Examples: steady growth of India's population; rising GDP; increase in the number of internet users; decline in the death rate due to better medical facilities; fall in the demand for landline telephones.

Causes: growth of population, changes in technology, changes in tastes and habits, improvements in medical and educational facilities, discovery of new resources. The trend is studied in detail in 9.4 and 9.5.

### 9.2.2 Seasonal variation (S)

**Seasonal variations** are the regular, repeating fluctuations that occur **within a period of one year** (or less) and repeat in almost the same way every year. Because they recur with a fixed period, they are predictable. Data must be monthly, quarterly, weekly or daily to show them; yearly data cannot show seasonal variation.

Main causes:
1. **Climate and weather:** sale of umbrellas and raincoats rises in the monsoon; woollen clothes and heaters sell in winter; ice cream, coolers and air conditioners sell in summer; agricultural output depends on the crop season.
2. **Customs, festivals and traditions:** sale of sweets, clothes, gold and electronics rises around Diwali; demand for wedding goods rises in the marriage season; book sales rise when the school session starts.

Seasonal patterns can also occur within a week or a day: traffic is heavy at office hours; cash withdrawals from ATMs rise in the first week of a month, after salaries are paid; cinema attendance is higher at weekends.

Uses of studying seasonal variation: a businessman can plan purchase, production, stock and advertising for the busy and slack seasons; it also lets one remove the seasonal effect to see the real trend.

### 9.2.3 Cyclical variation (C) and the business cycle

**Cyclical variations** are the wave-like up-and-down movements of a time series about the trend that **last for more than one year**. They are oscillatory but, unlike seasonal variation, their period and size are **not fixed**; one cycle may last a few years and the next a different length. In business and economic data the cyclical movement is called the **business cycle** (or trade cycle).

A business cycle has **four phases**:

1. **Prosperity (boom).** Economic activity is at its highest: production, employment, income, demand, prices and profits are high. The top of the cycle is the **peak**.
2. **Recession.** Activity begins to fall after the peak: demand slows, prices and profits fall, firms reduce production, investment drops and some workers lose jobs.
3. **Depression.** Activity is at its lowest: production and prices are low, unemployment is widespread, many businesses fail. The bottom of the cycle is the **trough**.
4. **Recovery (revival).** Activity starts rising again after the trough: demand picks up, employment and investment increase, prices rise; recovery leads to prosperity again and the cycle repeats.

![Wave-shaped business cycle drawn around a rising dashed trend line: peaks mark prosperity, the falling part is recession, troughs mark depression and the rising part is recovery](diagrams/c12-applied-mathematics/ch09-business-cycle.svg)

Importance: knowing the stage of the business cycle helps firms decide when to expand or cut production and helps governments frame policies (for example, increasing spending during a depression).

### 9.2.4 Irregular variation (I)

**Irregular variations** (also called random, erratic or accidental variations) are sudden, unpredictable changes that do not follow any pattern. They are caused by chance events such as **floods, droughts, earthquakes, cyclones, wars, strikes and lockouts, epidemics, fires, political upheavals** or a sudden change in government policy. They are usually short-lived but can be large. They cannot be predicted or measured directly; they are what remains after trend, seasonal and cyclical effects are removed.

Examples: a sharp fall in sales of restaurants during the COVID-19 lockdown of 2020; a sudden fall in the output of a factory because of a month-long strike; a spike in vegetable prices after crops are destroyed by floods.

### 9.2.5 Models of time series

If Y is the observed value and T, S, C, I are the four components, the way they combine is described by a **model**.

**(a) Additive model:**

**Y = T + S + C + I**

Here every component is measured in the **same units** as Y (for example ₹ lakh). T is the trend value, and S, C, I are positive or negative deviations added to it. Over a full year the seasonal effects add up to (about) zero: high seasons are balanced by slack ones. The additive model assumes that the four components are **independent** of each other: for example, the seasonal swing is the same size whether the trend is high or low.

**(b) Multiplicative model:**

**Y = T × S × C × I**

Here only T is in the units of Y; S, C and I are **relative values (ratios or indices)** around 1 (or 100%). For example, S = 1.08 means the season raises the value by 8%; C = 0.95 means the business cycle is pulling the value down by 5%. This model assumes that the components **interact**: the seasonal swing is a fixed percentage of the trend, so it grows as the trend grows. Most economic and business series follow this model.

Taking logarithms of the multiplicative model gives log Y = log T + log S + log C + log I, which is an additive model in logarithms.

| Point | Additive model | Multiplicative model |
|---|---|---|
| Form | Y = T + S + C + I | Y = T × S × C × I |
| Units of S, C, I | Same as Y (absolute amounts) | Pure numbers (ratios or percentages) |
| Assumption | Components independent | Components depend on each other |
| Seasonal swing | Constant in size | Proportional to the trend level |
| Typical use | Series with a steady level | Most business and economic series |

**Note.** If the data are yearly, there is no seasonal variation and the models reduce to Y = T + C + I or Y = T × C × I.

### Worked examples (9.2)

**Example 9.4.** Name the component of time series to which each of the following is mainly due.

(a) Sales of fans rise every summer.

(b) Production of a fertiliser plant falls sharply because of a fire.

(c) India's population has risen for the last 70 years.

(d) Unemployment rose for three years and then fell for four years.

(e) Sale of crackers increases before Diwali every year.

(f) The number of letters posted through the post office has declined over 20 years.

(g) Sale of cars dropped in the 2008–09 global slowdown and rose again afterwards.

(h) Prices of onions shot up after untimely heavy rain destroyed crops.

**Solution.** (a) Seasonal (climate). (b) Irregular (accident). (c) Secular trend (upward). (d) Cyclical (a cycle of several years). (e) Seasonal (festival/custom). (f) Secular trend (downward, due to email and mobile phones). (g) Cyclical (recession followed by recovery). (h) Irregular (natural calamity).

**Example 9.5 (additive model).** For a quarter, the trend value of sales of a firm is ₹600 lakh. The seasonal effect of that quarter is +₹25 lakh, the cyclical effect is +₹10 lakh and the irregular effect is +₹5 lakh. Find the observed sales, assuming the additive model.

**Solution.** Y = T + S + C + I = 600 + 25 + 10 + 5 = **₹640 lakh**.

**Example 9.6 (finding a missing component).** Under the additive model, the actual sales of a month were ₹520 thousand, the trend value was ₹500 thousand, the seasonal effect was −₹12 thousand and the irregular effect was +₹2 thousand. Find the cyclical effect.

**Solution.** C = Y − T − S − I = 520 − 500 − (−12) − 2 = 520 − 500 + 12 − 2 = **+₹30 thousand**. The business cycle raised sales by ₹30 thousand in that month.

**Example 9.7 (multiplicative model).** The trend value of production of a factory for a quarter is 800 tonnes. The seasonal index is 110%, the cyclical relative is 0.95 and the irregular relative is 1.02. Find the expected actual production, assuming the multiplicative model.

**Solution.** Y = T × S × C × I = 800 × 1.10 × 0.95 × 1.02.

800 × 1.10 = 880; 880 × 0.95 = 836; 836 × 1.02 = 852.72.

Actual production ≈ **852.72 tonnes**.

**Example 9.8 (choosing a model).** The quarterly sales of a soft-drink company rose from about ₹50 crore to ₹200 crore in ten years. The summer-quarter rise above trend was about ₹5 crore in the first year and about ₹20 crore in the last year. Which model is suitable? Why?

**Solution.** The seasonal rise grew from ₹5 crore to ₹20 crore as the trend grew from ₹50 crore to ₹200 crore, i.e. it stayed at about 10% of the trend. The seasonal component depends on the trend level, so the **multiplicative model** Y = T × S × C × I (with S ≈ 1.10 in summer) is suitable. An additive model would need a constant seasonal swing in rupees, which is not the case here.

## 9.3 Time series analysis for univariate data

### 9.3.1 Univariate time series

A time series is **univariate** when it records only **one variable** over time, such as the annual sales of one company. (A record of two or more variables together, such as sales and advertising expenditure, would be multivariate; this is not in the syllabus.) In a univariate series the only explanatory factor is time itself, so the analysis tries to describe the variable as a function of time: y = f(t).

**Steps in analysing a univariate time series**
1. Arrange the data in chronological order.
2. Draw the graph of the series: time on the x-axis, the variable on the y-axis, points joined by straight line segments. Such a graph is called a **historigram** (time-series graph). It shows at a glance the general direction and the fluctuations.
3. Decide the general direction (trend) and its form; in this syllabus the trend is taken as a **straight line**.
4. Measure the trend by a suitable method (moving averages or least squares, section 9.5).
5. Use the trend to **estimate** values for given years, to compare actual values with trend values, and to **forecast** future values.

### 9.3.2 The straight-line trend y = a + bx

When the values grow (or fall) by roughly the same amount each period, the trend is described by a straight line

**y = a + bx**

where:
- **x** is time measured from a chosen **origin** (a particular year, or a point midway between two years) in a chosen **unit** (1 year, or half a year);
- **y** is the **trend value** (written yₜ or ŷ) for that time;
- **a** is the **trend value at the origin** (when x = 0);
- **b** is the **slope**: the change in the trend value per unit of x. If b > 0 the trend is rising, if b < 0 it is falling, and b = 0 means no trend.

A trend equation must always be stated with its **origin and unit**, e.g. "y = 90 + 2x; origin 2021; x unit = 1 year; y = production in thousand units". Without these the equation cannot be used.

### 9.3.3 Estimating and forecasting from a straight-line trend

To estimate the value for a given year, find x for that year from the origin and unit, and substitute in y = a + bx.

- With origin at year t₀ and unit 1 year: x = t − t₀.
- With origin midway between two years and unit half a year: x = 2(t − t₀), where t₀ is the midpoint (for example t₀ = 2020.5 means midway between 2020 and 2021). Then x takes odd values …, −3, −1, 1, 3, …

Estimating for a year **inside** the data period is called **interpolation**; estimating a **future** year is **extrapolation** or forecasting. Forecasts assume that the past trend will continue, so they become less reliable the farther ahead we go.

### 9.3.4 Shifting the origin

If the trend is y = a + bx with origin t₀ (unit 1 year), and we want the origin at a new year t₁, put x = X + (t₁ − t₀):

y = a + b(t₁ − t₀) + bX.

So the new constant is the trend value at the new origin, and the slope stays b. If the old unit was half a year, the slope per year is 2b.

### Worked examples (9.3)

**Example 9.9.** The trend of the annual sales of a company is y = 250 + 12x, origin 2022, x unit = 1 year, y in ₹ lakh. (a) Interpret 250 and 12. (b) Estimate the sales for 2027. (c) In which year are the trend sales expected to reach ₹334 lakh?

**Solution.** (a) 250 is the trend sales (₹250 lakh) in 2022, the origin; 12 means trend sales rise by ₹12 lakh every year.

(b) For 2027, x = 2027 − 2022 = 5. y = 250 + 12 × 5 = **₹310 lakh**.

(c) 334 = 250 + 12x gives 12x = 84, x = 7. Year = 2022 + 7 = **2029**.

**Example 9.10.** For the trend y = 48 + 1.5x (origin midway between 2020 and 2021, x unit = half a year, y = sales in ₹ lakh), find (a) the yearly increase in trend, (b) the trend value for 2024, (c) the forecast for 2026.

**Solution.** (a) One year = 2 half-years, so the yearly increase = 2 × 1.5 = **₹3 lakh per year**.

(b) For 2024, x = 2(2024 − 2020.5) = 7. y = 48 + 1.5 × 7 = **₹58.5 lakh**.

(c) For 2026, x = 2(2026 − 2020.5) = 11. y = 48 + 1.5 × 11 = **₹64.5 lakh**.

**Example 9.11 (shifting the origin).** Rewrite the trend y = 48 + 1.5x of Example 9.10 with origin 2017 and x unit 1 year.

**Solution.** The trend value in 2017: x = 2(2017 − 2020.5) = −7, y = 48 + 1.5 × (−7) = 48 − 10.5 = 37.5. The slope per year = 3. So the new equation is **y = 37.5 + 3X, origin 2017, X unit 1 year**.

Check: for 2024, X = 7, y = 37.5 + 21 = 58.5, the same as before.

**Example 9.12.** The trend of production of a mill is y = 90 + 2x (origin 2021, unit 1 year). Find the trend equation with origin 2018.

**Solution.** In 2018, x = −3, so the trend value is 90 − 6 = 84. New equation: **y = 84 + 2X, origin 2018, X unit 1 year**.

**Example 9.13.** A trend line of exports of a firm is y = 140 − 6x (origin 2020, x unit 1 year, y in ₹ crore). Describe the trend and estimate the exports for 2025.

**Solution.** b = −6 < 0, so the trend is **downward**: exports fall by ₹6 crore every year. For 2025, x = 5: y = 140 − 30 = **₹110 crore**.

## 9.4 Secular trend

### 9.4.1 Meaning and characteristics

The **secular trend** is the long-term, smooth and regular tendency of a time series to **increase, decrease or stay constant**, after short-term fluctuations are averaged out. Its characteristics are:

- it is a **long-period** movement (usually studied over ten years or more);
- it shows the **general direction** of change, not every rise and fall;
- the change is **gradual**, not sudden;
- it does not necessarily mean the value rises or falls every single year; a series can fall in some years and still have an upward trend.

### 9.4.2 Types of trend

| Type | Description | Example |
|---|---|---|
| Upward (rising) trend | Values increase over the long run | Population, national income, prices |
| Downward (falling) trend | Values decrease over the long run | Death rate, infant mortality, sale of landline phones |
| Constant (no) trend | Values fluctuate around a fixed level | Rainfall of a region over decades |

By shape, a trend can be **linear** (a straight line: the series rises or falls by a roughly constant **amount** each year) or **non-linear** (a curve: for example, growth at a constant **rate**). This chapter deals with linear trend only.

### 9.4.3 Graphs of a time series and its trend

On a time-series graph (historigram), the actual values zigzag; the trend is a smooth line drawn through the middle of these zigzags. The line plot below shows the production data of Example 9.24 with the least-squares trend line fitted in section 9.5. Notice that production falls in 2021 and 2024, yet the trend is clearly upward.

![Line graph of yearly production from 2018 to 2024 with blue data points, a red straight least-squares trend line y = 90 + 2x, and a dashed extension giving a 2026 forecast of 100](diagrams/c12-applied-mathematics/ch09-least-squares-trend.svg)

**Hints for drawing time-series graphs:** take time on the x-axis and the variable on the y-axis; choose a scale that uses most of the graph paper; if the values are far from zero, the y-axis may start at a convenient value (show a break or "false base" near the origin); join points by straight segments; draw the trend line in a different colour or style and label both.

### 9.4.4 Methods of measuring trend: an overview

1. **Freehand (graphic) method.** Plot the data and draw, by eye, a smooth line through the middle of the fluctuations so that roughly equal numbers of points lie above and below it. It is quick, simple and flexible (it can follow a curve), but it is **subjective**: different people draw different lines, so it is not reliable for forecasting.
2. **Semi-average method.** Divide the data into two equal halves (if n is odd, leave out the middle year), find the average of each half, plot each average against the middle of its half, and join the two points by a straight line. It is simple and objective, but it assumes a straight-line trend and the averages are affected by extreme values.
3. **Moving average method** (sections 9.5.1–9.5.4).
4. **Method of least squares** (sections 9.5.5–9.5.8).

The CBSE syllabus focuses on methods 3 and 4; methods 1 and 2 are given here only for completeness.

### Worked examples (9.4)

**Example 9.14.** State the type of trend: (a) number of smartphone users in India from 2010 to 2024; (b) infant mortality rate in India over 30 years; (c) annual rainfall in a district over 40 years that keeps moving around 900 mm.

**Solution.** (a) Upward trend. (b) Downward trend. (c) No (constant) trend: the values move around a fixed level.

**Example 9.15 (semi-average method, briefly).** Fit a trend line by the semi-average method to the sales (₹ lakh) of a shop and estimate the sales for 2026.

| Year | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|---|---|---|
| Sales | 38 | 40 | 45 | 44 | 50 | 53 | 55 | 59 |

**Solution.** First half (2017–2020): average = (38 + 40 + 45 + 44)/4 = 167/4 = 41.75, plotted at the middle of the half, i.e. midway between 2018 and 2019 (2018.5).

Second half (2021–2024): average = (50 + 53 + 55 + 59)/4 = 217/4 = 54.25, plotted at 2022.5.

The two points are 4 years apart, so the slope = (54.25 − 41.75)/4 = 12.5/4 = 3.125 per year.

Trend: y = 41.75 + 3.125(t − 2018.5).

For 2026: y = 41.75 + 3.125 × 7.5 = 41.75 + 23.4375 = **₹65.19 lakh (approx.)**.

(The least-squares line for the same data, Example 9.26, gives ₹64.5 lakh; the two methods give close but not identical answers.)

**Example 9.16.** Why is the freehand method not used for forecasting in business?

**Solution.** The line is drawn by eye, so its position depends on the judgement of the person drawing it. Two analysts using the same data can draw different lines and get different forecasts. A forecast used for business decisions should be objective and repeatable, which the freehand method is not.

## 9.5 Methods of measuring trend

### 9.5.1 Moving average method: idea

A **moving average** is a series of averages of successive overlapping groups of k values, where k is the **period** of the moving average. Each average is placed at the **middle** of its group. As we move forward one period, the earliest value is dropped and the next value is added, so the average "moves" along the series.

Why it works: averaging k consecutive values smooths out short-term ups and downs. If the series has a regular cycle of length k, every group of k consecutive values contains one complete cycle, so the cyclical effect cancels out and the moving averages show the **trend**. Hence:

**The period of the moving average should be equal to the period (length) of the cycle in the data.** If there is no clear cycle, a period of 3, 4 or 5 is commonly used; a longer period gives a smoother result but loses more values.

**Shortcut for moving totals:** each new k-period total = previous total − value dropped + value added.

### 9.5.2 Odd-period moving averages (3-yearly, 5-yearly)

For an **odd period** k, the middle of each group is a year, so each moving average is placed directly against the middle year. Steps:

1. Add the first k values; write the total against the middle (the ((k+1)/2)-th) year of the group.
2. Drop the first value, add the (k+1)-th value; write this total against the next year. Continue to the end.
3. Divide each moving total by k to get the moving averages = trend values.

For a 3-yearly moving average, the averages are (y₁ + y₂ + y₃)/3, (y₂ + y₃ + y₄)/3, … placed against years 2, 3, …. No trend value is obtained for the **first and last (k − 1)/2 years**: one year at each end for k = 3, two at each end for k = 5.

**Example 9.17 (3-yearly moving average).** Compute the 3-yearly moving averages for the following production of sugar (lakh tonnes) of a mill.

| Year | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|---|---|---|---|
| Production | 42 | 48 | 45 | 51 | 57 | 54 | 60 | 66 | 63 |

**Solution.**

| Year | Production | 3-yearly moving total | 3-yearly moving average |
|---|---|---|---|
| 2016 | 42 | – | – |
| 2017 | 48 | 42 + 48 + 45 = 135 | 45 |
| 2018 | 45 | 48 + 45 + 51 = 144 | 48 |
| 2019 | 51 | 45 + 51 + 57 = 153 | 51 |
| 2020 | 57 | 51 + 57 + 54 = 162 | 54 |
| 2021 | 54 | 57 + 54 + 60 = 171 | 57 |
| 2022 | 60 | 54 + 60 + 66 = 180 | 60 |
| 2023 | 66 | 60 + 66 + 63 = 189 | 63 |
| 2024 | 63 | – | – |

The trend values are 45, 48, 51, …, 63: a steady rise of 3 lakh tonnes per year. The original data move in a regular 3-year pattern (rise, rise, fall); because the period of the moving average equals this cycle, the fluctuations disappear completely and a perfectly straight trend is left. No trend values exist for 2016 and 2024.

**Example 9.18 (5-yearly moving average).** Calculate the 5-yearly moving averages for the sales (₹ lakh) of a company.

| Year | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sales | 120 | 132 | 128 | 140 | 150 | 145 | 158 | 170 | 165 | 178 | 186 |

**Solution.** The first total 120 + 132 + 128 + 140 + 150 = 670 goes against 2016 (the middle of 2014–2018). Then each total = previous − dropped + new value.

| Year | Sales | 5-yearly moving total | 5-yearly moving average |
|---|---|---|---|
| 2014 | 120 | – | – |
| 2015 | 132 | – | – |
| 2016 | 128 | 670 | 134.0 |
| 2017 | 140 | 670 − 120 + 145 = 695 | 139.0 |
| 2018 | 150 | 695 − 132 + 158 = 721 | 144.2 |
| 2019 | 145 | 721 − 128 + 170 = 763 | 152.6 |
| 2020 | 158 | 763 − 140 + 165 = 788 | 157.6 |
| 2021 | 170 | 788 − 150 + 178 = 816 | 163.2 |
| 2022 | 165 | 816 − 145 + 186 = 857 | 171.4 |
| 2023 | 178 | – | – |
| 2024 | 186 | – | – |

The trend rises from ₹134 lakh (2016) to ₹171.4 lakh (2022). Two years at each end have no trend value.

**Example 9.19 (3-yearly, values not exact).** Find the 3-yearly moving averages for the wheat production (lakh tonnes) of a state: 2015: 52, 2016: 55, 2017: 51, 2018: 58, 2019: 61, 2020: 57, 2021: 64, 2022: 66, 2023: 63, 2024: 70.

**Solution.**

| Year | Production | 3-yearly total | 3-yearly moving average |
|---|---|---|---|
| 2015 | 52 | – | – |
| 2016 | 55 | 158 | 52.67 |
| 2017 | 51 | 164 | 54.67 |
| 2018 | 58 | 170 | 56.67 |
| 2019 | 61 | 176 | 58.67 |
| 2020 | 57 | 182 | 60.67 |
| 2021 | 64 | 187 | 62.33 |
| 2022 | 66 | 193 | 64.33 |
| 2023 | 63 | 199 | 66.33 |
| 2024 | 70 | – | – |

(158 = 52 + 55 + 51; 164 = 158 − 52 + 58; 170 = 164 − 55 + 61; 176 = 170 − 51 + 57; 182 = 176 − 58 + 64; 187 = 182 − 61 + 66; 193 = 187 − 57 + 63; 199 = 193 − 64 + 70.) The averages rise steadily, showing an upward trend of about 2 lakh tonnes per year.

### 9.5.3 Even-period moving averages (4-yearly, centred)

For an **even period** such as 4, the middle of a group of four years falls **between** two years (the middle of 2015, 2016, 2017, 2018 is between 2016 and 2017). A trend value placed between two years cannot be compared with any actual value. So the averages are **centred**: two successive 4-yearly values are averaged again, which brings the result back against a year.

**Steps for a 4-yearly centred moving average**
1. Find the 4-yearly moving totals and write each between the 2nd and 3rd years of its group.
2. Add each pair of successive 4-yearly totals to get **centred totals** (2-period totals of the 4-yearly totals); each is now against a year.
3. Divide each centred total by **8** (= 4 × 2) to get the centred moving average = trend value.

Equivalently: find the 4-yearly moving averages (totals ÷ 4) and then take 2-period averages of them. Both give the same result. A 4-yearly centred moving average loses **two years at each end**.

**Example 9.20 (4-yearly centred moving average).** Find the trend of the sales (₹ crore) of a company by the 4-yearly moving average method.

| Year | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|---|---|---|---|---|
| Sales | 30 | 34 | 32 | 38 | 42 | 40 | 46 | 50 | 48 | 54 |

**Solution.** The 4-yearly totals are placed between years (shown on in-between rows); centred totals are against years.

| Year | Sales | 4-yearly total | Centred total (2-period sum) | 4-yearly centred moving average (÷ 8) |
|---|---|---|---|---|
| 2015 | 30 | | | – |
| 2016 | 34 | | | – |
| (2016–17) | | 134 | | |
| 2017 | 32 | | 134 + 146 = 280 | 35.00 |
| (2017–18) | | 146 | | |
| 2018 | 38 | | 146 + 152 = 298 | 37.25 |
| (2018–19) | | 152 | | |
| 2019 | 42 | | 152 + 166 = 318 | 39.75 |
| (2019–20) | | 166 | | |
| 2020 | 40 | | 166 + 178 = 344 | 43.00 |
| (2020–21) | | 178 | | |
| 2021 | 46 | | 178 + 184 = 362 | 45.25 |
| (2021–22) | | 184 | | |
| 2022 | 50 | | 184 + 198 = 382 | 47.75 |
| (2022–23) | | 198 | | |
| 2023 | 48 | | | – |
| 2024 | 54 | | | – |

The 4-yearly totals: 30 + 34 + 32 + 38 = 134; 134 − 30 + 42 = 146; 146 − 34 + 40 = 152; 152 − 32 + 46 = 166; 166 − 38 + 50 = 178; 178 − 42 + 48 = 184; 184 − 40 + 54 = 198.

The trend values 35, 37.25, 39.75, 43, 45.25, 47.75 rise smoothly for 2017–2022; 2015, 2016, 2023 and 2024 have no trend value.

![Line graph of sales from 2015 to 2024 in blue with the smoother red dashed 4-yearly centred moving average running from 2017 to 2022](diagrams/c12-applied-mathematics/ch09-moving-average.svg)

**Example 9.21 (4-yearly centred, 11 years).** Calculate the 4-yearly centred moving averages for the production (thousand tonnes) of a steel plant.

| Year | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Production | 64 | 70 | 66 | 74 | 80 | 76 | 84 | 90 | 86 | 95 | 100 |

**Solution.** 4-yearly totals (placed between the 2nd and 3rd years of each group): 274 (2015–16), 290 (2016–17), 296 (2017–18), 314 (2018–19), 330 (2019–20), 336 (2020–21), 355 (2021–22), 371 (2022–23).

| Year | Production | Centred total | Centred moving average |
|---|---|---|---|
| 2014 | 64 | – | – |
| 2015 | 70 | – | – |
| 2016 | 66 | 274 + 290 = 564 | 70.50 |
| 2017 | 74 | 290 + 296 = 586 | 73.25 |
| 2018 | 80 | 296 + 314 = 610 | 76.25 |
| 2019 | 76 | 314 + 330 = 644 | 80.50 |
| 2020 | 84 | 330 + 336 = 666 | 83.25 |
| 2021 | 90 | 336 + 355 = 691 | 86.375 |
| 2022 | 86 | 355 + 371 = 726 | 90.75 |
| 2023 | 95 | – | – |
| 2024 | 100 | – | – |

**Example 9.22 (quarterly data, 4-quarterly centred).** Find the trend by 4-quarterly centred moving averages for the sales (₹ lakh) of a shop.

| Year | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|
| 2022 | 40 | 52 | 46 | 62 |
| 2023 | 44 | 56 | 50 | 66 |
| 2024 | 48 | 61 | 53 | 70 |

**Solution.** Quarterly data has a 4-quarter (one-year) seasonal pattern, so a 4-period moving average removes it. 4-quarterly totals: 200, 204, 208, 212, 216, 220, 225, 228, 232 (first = 40 + 52 + 46 + 62 = 200, then 200 − 40 + 44 = 204, 204 − 52 + 56 = 208, 208 − 46 + 50 = 212, 212 − 62 + 66 = 216, 216 − 44 + 48 = 220, 220 − 56 + 61 = 225, 225 − 50 + 53 = 228, 228 − 66 + 70 = 232).

Centred totals: 404, 412, 420, 428, 436, 445, 453, 460. Dividing by 8:

| Quarter | 2022 Q3 | 2022 Q4 | 2023 Q1 | 2023 Q2 | 2023 Q3 | 2023 Q4 | 2024 Q1 | 2024 Q2 |
|---|---|---|---|---|---|---|---|---|
| Trend (₹ lakh) | 50.5 | 51.5 | 52.5 | 53.5 | 54.5 | 55.625 | 56.625 | 57.5 |

The seasonal ups and downs (high in Q2 and Q4) are removed; the trend rises by about ₹1 lakh per quarter. No trend values exist for the first two and last two quarters.

### 9.5.4 Merits and demerits of the moving average method

**Merits**
1. **Simple** to understand and compute; needs no advanced mathematics.
2. **Objective**: everyone using the same period gets the same trend values (unlike the freehand method).
3. **Flexible**: if a few more years of data are added, the earlier values do not change; we just calculate a few more averages.
4. If the period equals the period of the cycle, it **removes cyclical (and seasonal) fluctuations** completely, as Example 9.17 shows.
5. It can follow a **non-linear** trend, because it does not force the trend into a fixed equation.

**Demerits**
1. **Loss of values at the ends**: no trend values for the first and last few years (one each end for 3-yearly, two each end for 5-yearly and 4-yearly centred). Unfortunately the most recent years matter most for forecasting.
2. **No equation**: it does not give a mathematical relation between time and value, so it **cannot be used for forecasting** future values.
3. **Choice of period** is difficult and somewhat subjective; a wrong period does not remove the cycle and can even create false waves.
4. It is affected by **extreme values**, as every arithmetic mean is.
5. It works well only when the fluctuations are regular in period and size, which is often not true for business cycles.

### 9.5.5 Method of least squares: the straight line of best fit

The **method of least squares** fits a straight-line trend y = a + bx to the data mathematically, so that the line is the **best fit**: among all straight lines, it makes the **sum of the squares of the deviations of the actual values from the trend values the least**.

If yₜ = a + bx is the trend value and y is the actual value, the deviation (error) is e = y − yₜ. The method chooses a and b so that

S = Σ(y − a − bx)² is minimum.

**Derivation of the normal equations (reason).** S is a function of two unknowns a and b. At a minimum, the derivative of S with respect to each of them is zero.
- Differentiating with respect to a (keeping b fixed): −2Σ(y − a − bx) = 0, i.e. Σy − na − bΣx = 0.
- Differentiating with respect to b (keeping a fixed): −2Σx(y − a − bx) = 0, i.e. Σxy − aΣx − bΣx² = 0.

So a and b are found from the two **normal equations**:

**Σy = na + bΣx**

**Σxy = aΣx + bΣx²**

where n is the number of years (observations).

**Properties of the least-squares line**
1. Σ(y − yₜ) = 0: the sum of deviations of actual from trend values is zero (this is the first normal equation). Positive and negative deviations balance.
2. Σ(y − yₜ)² is the least possible for any straight line.
3. The line passes through the point (x̄, ȳ), the means of x and y.

### 9.5.6 Shortcut: measuring x from the middle of the period

The arithmetic is much simpler if x is measured so that **Σx = 0**. Then the normal equations become

Σy = na  and  Σxy = bΣx²,

giving

**a = Σy / n,  b = Σxy / Σx²**.

**(a) n odd** (e.g. 5, 7, 9 years): take the **middle year** as origin and the unit as 1 year. Then x = t − (middle year) takes the values …, −3, −2, −1, 0, 1, 2, 3, …. Here a = ȳ is the trend value of the middle year and b is the yearly change.

**(b) n even** (e.g. 4, 6, 8 years): the middle falls between the two middle years. Take the origin midway between them and the unit as **half a year**: x = 2(t − t₀), where t₀ is the midpoint. Then x takes the odd values …, −5, −3, −1, 1, 3, 5, …. Here a = ȳ is the trend value at the midpoint, **b is the change per half-year**, and the **yearly change is 2b**. (One could instead keep the unit as 1 year with x = …, −1.5, −0.5, 0.5, 1.5, …; the half-year unit avoids fractions.)

**Steps of the method of least squares (shortcut)**
1. Write the years, values y, and x measured from the middle (odd n: unit 1 year; even n: unit half-year).
2. Compute x², xy and the totals Σy, Σx², Σxy (check Σx = 0).
3. a = Σy/n, b = Σxy/Σx².
4. Write the trend equation with its origin and unit.
5. Trend values: substitute each x. A quick check: successive trend values differ by b (odd n) or 2b (even n), and Σyₜ = Σy.
6. For a forecast, find x for the required year and substitute.

### 9.5.7 Worked examples on least squares

**Example 9.23 (normal equations, origin at first year).** Fit a straight-line trend by the method of least squares to the production (thousand units) of Example 9.2, taking 2020 as origin. Estimate the production for 2026.

| Year | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|
| Production y | 12 | 15 | 17 | 20 | 21 |

**Solution.** With origin 2020, x = t − 2020.

| Year | y | x | x² | xy |
|---|---|---|---|---|
| 2020 | 12 | 0 | 0 | 0 |
| 2021 | 15 | 1 | 1 | 15 |
| 2022 | 17 | 2 | 4 | 34 |
| 2023 | 20 | 3 | 9 | 60 |
| 2024 | 21 | 4 | 16 | 84 |
| Total | Σy = 85 | Σx = 10 | Σx² = 30 | Σxy = 193 |

Normal equations (n = 5):

85 = 5a + 10b  … (i)

193 = 10a + 30b  … (ii)

Multiply (i) by 2: 170 = 10a + 20b. Subtract from (ii): 23 = 10b, so **b = 2.3**. Then 5a = 85 − 23 = 62, **a = 12.4**.

Trend: **y = 12.4 + 2.3x** (origin 2020, x unit 1 year).

Trend values: 2020: 12.4; 2021: 14.7; 2022: 17.0; 2023: 19.3; 2024: 21.6.

For 2026, x = 6: y = 12.4 + 13.8 = **26.2 thousand units**.

**Same data by the shortcut.** With origin 2022 (middle year), x = −2, −1, 0, 1, 2; Σx = 0, Σx² = 10, xy = −24, −15, 0, 20, 42, Σxy = 23.

a = 85/5 = 17, b = 23/10 = 2.3. Trend: y = 17 + 2.3x (origin 2022). For 2026, x = 4: y = 17 + 9.2 = 26.2. Same answer, with much less work; also 17 + 2.3 × (−2) = 12.4, the 2020 value found above.

**Example 9.24 (odd n = 7).** The production (thousand units) of a factory is given below. Fit a straight-line trend by the method of least squares, find the trend values, and estimate the production for 2026.

| Year | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|---|---|
| Production | 80 | 90 | 92 | 83 | 94 | 99 | 92 |

**Solution.** n = 7 (odd); origin 2021 (middle year), x = t − 2021.

| Year | y | x | x² | xy | Trend yₜ = 90 + 2x | y − yₜ |
|---|---|---|---|---|---|---|
| 2018 | 80 | −3 | 9 | −240 | 84 | −4 |
| 2019 | 90 | −2 | 4 | −180 | 86 | 4 |
| 2020 | 92 | −1 | 1 | −92 | 88 | 4 |
| 2021 | 83 | 0 | 0 | 0 | 90 | −7 |
| 2022 | 94 | 1 | 1 | 94 | 92 | 2 |
| 2023 | 99 | 2 | 4 | 198 | 94 | 5 |
| 2024 | 92 | 3 | 9 | 276 | 96 | −4 |
| Total | 630 | 0 | 28 | 56 | 630 | 0 |

a = Σy/n = 630/7 = **90**; b = Σxy/Σx² = 56/28 = **2**.

Trend equation: **y = 90 + 2x**, origin 2021, x unit = 1 year, y = production in thousand units.

Check: Σyₜ = Σy = 630 and Σ(y − yₜ) = 0.

For 2026, x = 2026 − 2021 = 5: y = 90 + 2 × 5 = **100 thousand units**.

Interpretation: production shows an upward trend of 2 thousand units per year; the dips in 2021 and 2024 are short-term fluctuations around this trend. The graph in 9.4.3 shows this data with the trend line.

**Example 9.25 (odd n = 5, with comparison).** Fit a straight-line trend to the profits (₹ lakh) of a firm and estimate the profit for 2027. Also find the 3-yearly moving averages and compare.

| Year | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|
| Profit | 24 | 28 | 30 | 33 | 35 |

**Solution.** Origin 2022, x = −2, −1, 0, 1, 2.

| Year | y | x | x² | xy | yₜ |
|---|---|---|---|---|---|
| 2020 | 24 | −2 | 4 | −48 | 24.6 |
| 2021 | 28 | −1 | 1 | −28 | 27.3 |
| 2022 | 30 | 0 | 0 | 0 | 30.0 |
| 2023 | 33 | 1 | 1 | 33 | 32.7 |
| 2024 | 35 | 2 | 4 | 70 | 35.4 |
| Total | 150 | 0 | 10 | 27 | 150.0 |

a = 150/5 = 30, b = 27/10 = 2.7. Trend: **y = 30 + 2.7x** (origin 2022, unit 1 year).

2027: x = 5, y = 30 + 13.5 = **₹43.5 lakh**.

3-yearly moving averages: 2021: 82/3 = 27.33; 2022: 91/3 = 30.33; 2023: 98/3 = 32.67.

Comparison: both methods show an upward trend of nearly ₹3 lakh a year, but the moving averages give no values for 2020 and 2024 and no equation, so only the least-squares line can forecast 2027.

**Example 9.26 (even n = 8, half-year unit).** Fit a straight-line trend by the method of least squares to the sales (₹ lakh) of Example 9.15. Find the trend values and estimate the sales for 2025 and 2026.

| Year | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|---|---|---|
| Sales | 38 | 40 | 45 | 44 | 50 | 53 | 55 | 59 |

**Solution.** n = 8 (even). The middle lies between 2020 and 2021; take the origin there and the unit as half a year: x = 2(t − 2020.5).

| Year | y | x | x² | xy | yₜ = 48 + 1.5x |
|---|---|---|---|---|---|
| 2017 | 38 | −7 | 49 | −266 | 37.5 |
| 2018 | 40 | −5 | 25 | −200 | 40.5 |
| 2019 | 45 | −3 | 9 | −135 | 43.5 |
| 2020 | 44 | −1 | 1 | −44 | 46.5 |
| 2021 | 50 | 1 | 1 | 50 | 49.5 |
| 2022 | 53 | 3 | 9 | 159 | 52.5 |
| 2023 | 55 | 5 | 25 | 275 | 55.5 |
| 2024 | 59 | 7 | 49 | 413 | 58.5 |
| Total | 384 | 0 | 168 | 252 | 384.0 |

a = 384/8 = **48**, b = 252/168 = **1.5**.

Trend: **y = 48 + 1.5x**, origin midway between 2020 and 2021, x unit = half a year.

The trend rises by ₹1.5 lakh per half-year, i.e. **₹3 lakh per year** (successive trend values differ by 3).

2025: x = 2(2025 − 2020.5) = 9, y = 48 + 13.5 = **₹61.5 lakh**.

2026: x = 11, y = 48 + 16.5 = **₹64.5 lakh**.

**Example 9.27 (even n = 6).** Fit a straight-line trend to the number of visitors (thousand) at a museum and estimate the number for 2026.

| Year | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|---|
| Visitors | 15 | 18 | 19 | 22 | 25 | 27 |

**Solution.** Origin midway between 2021 and 2022, unit half a year: x = −5, −3, −1, 1, 3, 5.

| Year | y | x | x² | xy | yₜ |
|---|---|---|---|---|---|
| 2019 | 15 | −5 | 25 | −75 | 15.0 |
| 2020 | 18 | −3 | 9 | −54 | 17.4 |
| 2021 | 19 | −1 | 1 | −19 | 19.8 |
| 2022 | 22 | 1 | 1 | 22 | 22.2 |
| 2023 | 25 | 3 | 9 | 75 | 24.6 |
| 2024 | 27 | 5 | 25 | 135 | 27.0 |
| Total | 126 | 0 | 70 | 84 | 126.0 |

a = 126/6 = 21, b = 84/70 = 1.2. Trend: **y = 21 + 1.2x** (origin between 2021 and 2022, unit half-year); yearly increase = 2.4 thousand.

2026: x = 2(2026 − 2021.5) = 9, y = 21 + 10.8 = **31.8 thousand visitors**.

**Example 9.28 (from given totals).** For a time series of 7 years (2018–2024), with x measured from 2021 in years, it is given that Σy = 420, Σxy = 140, Σx² = 28. Find the trend line and estimate the value for 2025.

**Solution.** With origin at the middle year, Σx = 0. a = 420/7 = 60, b = 140/28 = 5. Trend: **y = 60 + 5x** (origin 2021). For 2025, x = 4: y = 60 + 20 = **80**.

### 9.5.8 Merits and demerits of the method of least squares

**Merits**
1. It is a **mathematical, objective** method: everyone gets the same line, and personal bias has no place.
2. It gives the **line of best fit**: Σ(y − yₜ) = 0 and Σ(y − yₜ)² is minimum.
3. It gives trend values for **every year**, including the first and last years (no loss of data at the ends).
4. It gives an **equation**, so values can be estimated for any year and future values can be **forecast**; the rate of change (b) is also obtained directly.

**Demerits**
1. Calculations are **lengthier** than in other methods.
2. If even one new observation is added, **all calculations must be done again** and a, b change.
3. It **assumes a straight-line trend**; if the actual trend is curved, the line fits badly. The choice of the type of trend is left to judgement.
4. It considers only the trend and **ignores cyclical, seasonal and irregular movements**; forecasts based on it assume that the past trend continues and may go wrong if conditions change (forecasts far into the future are unreliable).

### 9.5.9 Comparison of the two methods

| Point | Moving average | Least squares |
|---|---|---|
| Basis | Repeated averages of k values | Minimising Σ(y − yₜ)² |
| Trend values at ends | Lost ((k−1)/2 or 2 at each end) | Available for all years |
| Equation | None | y = a + bx |
| Forecasting | Not possible | Possible |
| Adding new data | Only a few new averages | Complete recalculation |
| Shape of trend | Can follow a curve | Straight line only (here) |
| Removes cycles | Yes, if period = cycle length | No, only fits the trend |

## Summary

- A **time series** is a set of values of one variable recorded at successive (usually equal) intervals of time and arranged in chronological order: (t₁, y₁), …, (tₙ, yₙ).
- Uses: understanding past behaviour, **forecasting**, planning, evaluating performance, comparison and separating the components.
- The four **components** are: **secular trend** (long-term direction), **seasonal variation** (regular, within a year; due to weather and customs), **cyclical variation** (waves of more than one year; business cycle) and **irregular variation** (random events such as floods, strikes, wars).
- A **business cycle** has four phases: prosperity (peak), recession, depression (trough), recovery.
- **Additive model:** Y = T + S + C + I (components in the same units, independent). **Multiplicative model:** Y = T × S × C × I (S, C, I as ratios; components interact); most business data follow it.
- A **univariate** series has one variable; its straight-line trend is y = a + bx, where a is the trend at the origin and b the change per unit of time. Always state origin and unit.
- **Methods of measuring trend:** freehand (subjective), semi-average (simple), **moving averages** and **least squares**.
- **Moving averages:** for odd period k, average k successive values and place against the middle year; for even period (4), take 4-yearly totals, add pairs (centring), divide by 8. Choose the period equal to the length of the cycle. Values are lost at both ends; no forecasting.
- **Least squares:** solve Σy = na + bΣx and Σxy = aΣx + bΣx². Taking x from the middle (odd n: unit 1 year; even n: unit half-year, x = …, −3, −1, 1, 3, …) gives a = Σy/n and b = Σxy/Σx². For even n the yearly change is 2b.
- Least-squares line: Σ(y − yₜ) = 0, Σ(y − yₜ)² minimum; gives trend for every year and allows forecasting.

## Key formulas

| Item | Formula / rule |
|---|---|
| Time series | (tᵢ, yᵢ), i = 1, 2, …, n, in chronological order; y = f(t) |
| Additive model | Y = T + S + C + I |
| Multiplicative model | Y = T × S × C × I; log Y = log T + log S + log C + log I |
| Yearly data | Y = T + C + I or Y = T × C × I (no S) |
| 3-yearly moving average | (y₁ + y₂ + y₃)/3, (y₂ + y₃ + y₄)/3, … placed against years 2, 3, … |
| 5-yearly moving average | (y₁ + … + y₅)/5, placed against year 3, and so on |
| Next moving total | previous total − value dropped + value added |
| 4-yearly centred moving average | (sum of two successive 4-yearly totals) ÷ 8 |
| Values lost | k odd: (k − 1)/2 at each end; 4-yearly centred: 2 at each end |
| Straight-line trend | yₜ = a + bx |
| Normal equations | Σy = na + bΣx ; Σxy = aΣx + bΣx² |
| Shortcut (Σx = 0) | a = Σy/n ; b = Σxy/Σx² |
| Odd n | x = t − middle year (…, −2, −1, 0, 1, 2, …) |
| Even n | x = 2(t − midpoint) (…, −3, −1, 1, 3, …); yearly change = 2b |
| Property of best fit | Σ(y − yₜ) = 0 ; Σ(y − yₜ)² minimum |
| Shift of origin (unit 1 year) | new a = a + b(t₁ − t₀); slope unchanged |
| Semi-average slope | (mean of 2nd half − mean of 1st half) ÷ (years between their mid-points) |

## Common mistakes

- **Placing a moving average against the wrong year.** A 3-yearly average belongs to the middle year of the three, not to the first or the last year.
- **Forgetting to centre an even-period moving average.** A 4-yearly average falls between two years; it must be centred (pair-sums ÷ 8) before it is used as a trend value.
- **Dividing centred totals by 4 instead of 8.** A centred total is the sum of two 4-year totals, i.e. of 8 values.
- **Forgetting that end years have no moving average.** Do not write trend values for the first and last (k − 1)/2 years (or two years for 4-yearly centred).
- **Using b as the yearly change when the unit is half a year.** For even n with x = …, −3, −1, 1, 3, …, the yearly change is 2b, and x for a future year is 2(t − midpoint), not (t − midpoint).
- **Writing the trend equation without origin and unit.** "y = 48 + 1.5x" alone is incomplete.
- **Using the shortcut a = Σy/n, b = Σxy/Σx² when Σx ≠ 0.** If x is counted from the first year, the full normal equations must be solved.
- **Confusing seasonal and cyclical variation.** Seasonal repeats within a year with a fixed period; cyclical lasts several years and its length varies.
- **Treating S, C, I as amounts in the multiplicative model.** There they are ratios (1.05, 0.98, …), not rupees.
- **Thinking a moving average can forecast.** It gives no equation; forecasting needs the least-squares line.

## Exercise solutions

**1. Define a time series. Give two examples from business and one from everyday life.**

A time series is a set of observations of one variable taken at successive, usually equal, intervals of time and arranged in chronological order, written (t₁, y₁), (t₂, y₂), …, (tₙ, yₙ). Examples: (i) quarterly sales of a cement company for 2020–2024; (ii) daily closing price of a company's share; (iii) daily maximum temperature of a city during May.

**2. State any four uses of time-series analysis.**

(i) It shows the past behaviour of the variable (growth, decline, fluctuations). (ii) It helps in forecasting future values, which is the basis of planning. (iii) It helps to evaluate current performance by comparing actual values with trend values. (iv) It allows comparison of two or more series and separates the effect of each component, e.g. a seasonal rise from a real increase.

**3. Name the component responsible for each: (a) rise in sale of school bags every April; (b) fall in tourist arrivals after a terror attack; (c) steady increase in the number of vehicles in a city over 25 years; (d) alternate periods of boom and slump in the share market over 12 years.**

(a) Seasonal variation (custom: new school session). (b) Irregular variation (sudden unpredictable event). (c) Secular trend (upward). (d) Cyclical variation (business cycle).

**4. Distinguish between seasonal and cyclical variations.**

| Basis | Seasonal variation | Cyclical variation |
|---|---|---|
| Period | Within one year (≤ 12 months) | More than one year |
| Regularity | Fixed period, very regular | Period and amplitude vary |
| Causes | Weather, festivals, customs | Business cycle (boom and slump) |
| Predictability | Easily predicted | Hard to predict |
| Data needed | Monthly/quarterly/weekly | Yearly data over many years |

**5. Explain the four phases of a business cycle.**

(i) Prosperity: highest level of output, employment, prices and profits (peak). (ii) Recession: demand and prices begin to fall, firms cut production and investment, unemployment begins. (iii) Depression: activity at its lowest, heavy unemployment, low prices, business failures (trough). (iv) Recovery: demand, employment, investment and prices rise again, leading back to prosperity. The phases repeat, but each cycle can be of a different length.

**6. (a) Under the additive model, Y = 880, T = 850, S = −15 and C = +40 (₹ thousand). Find I. (b) Under the multiplicative model, T = 500 units, S = 0.92, C = 1.05 and I = 0.98. Find Y.**

(a) I = Y − T − S − C = 880 − 850 − (−15) − 40 = 880 − 850 + 15 − 40 = **+₹5 thousand**.

(b) Y = 500 × 0.92 × 1.05 × 0.98 = 460 × 1.05 × 0.98 = 483 × 0.98 = **473.34 units**.

**7. Distinguish between the additive and multiplicative models. When is each used?**

In the additive model Y = T + S + C + I, all components are absolute amounts in the units of Y and are assumed independent; it suits a series whose seasonal and cyclical swings remain the same size whatever the trend level. In the multiplicative model Y = T × S × C × I, only T is in the units of Y and S, C, I are ratios; the components are assumed to interact, so swings are proportional to the trend. It suits most economic data, where a growing business also has growing seasonal swings.

**8. Calculate 3-yearly moving averages for the rice production (lakh tonnes) of a state: 2016: 30, 2017: 34, 2018: 31, 2019: 36, 2020: 40, 2021: 37, 2022: 42, 2023: 45, 2024: 43.**

| Year | Production | 3-yearly total | 3-yearly moving average |
|---|---|---|---|
| 2016 | 30 | – | – |
| 2017 | 34 | 30 + 34 + 31 = 95 | 31.67 |
| 2018 | 31 | 95 − 30 + 36 = 101 | 33.67 |
| 2019 | 36 | 101 − 34 + 40 = 107 | 35.67 |
| 2020 | 40 | 107 − 31 + 37 = 113 | 37.67 |
| 2021 | 37 | 113 − 36 + 42 = 119 | 39.67 |
| 2022 | 42 | 119 − 40 + 45 = 124 | 41.33 |
| 2023 | 45 | 124 − 37 + 43 = 130 | 43.33 |
| 2024 | 43 | – | – |

The trend rises by about 2 lakh tonnes a year; no trend values for 2016 and 2024.

**9. Compute the 5-yearly moving averages of the sales (₹ thousand) of a shop: 2013: 210, 2014: 225, 2015: 218, 2016: 240, 2017: 252, 2018: 245, 2019: 260, 2020: 275, 2021: 268, 2022: 290, 2023: 302, 2024: 296.**

| Year | Sales | 5-yearly total | 5-yearly moving average |
|---|---|---|---|
| 2013 | 210 | – | – |
| 2014 | 225 | – | – |
| 2015 | 218 | 1145 | 229.0 |
| 2016 | 240 | 1145 − 210 + 245 = 1180 | 236.0 |
| 2017 | 252 | 1180 − 225 + 260 = 1215 | 243.0 |
| 2018 | 245 | 1215 − 218 + 275 = 1272 | 254.4 |
| 2019 | 260 | 1272 − 240 + 268 = 1300 | 260.0 |
| 2020 | 275 | 1300 − 252 + 290 = 1338 | 267.6 |
| 2021 | 268 | 1338 − 245 + 302 = 1395 | 279.0 |
| 2022 | 290 | 1395 − 260 + 296 = 1431 | 286.2 |
| 2023 | 302 | – | – |
| 2024 | 296 | – | – |

(First total: 210 + 225 + 218 + 240 + 252 = 1145.)

**10. Find the 4-yearly centred moving averages for the production (thousand units) of a firm: 2015: 50, 2016: 56, 2017: 52, 2018: 60, 2019: 64, 2020: 61, 2021: 68, 2022: 72, 2023: 70, 2024: 77.**

4-yearly totals: 50 + 56 + 52 + 60 = 218 (between 2016 and 2017); 218 − 50 + 64 = 232; 232 − 56 + 61 = 237; 237 − 52 + 68 = 253; 253 − 60 + 72 = 265; 265 − 64 + 70 = 271; 271 − 61 + 77 = 287.

| Year | Production | Centred total | Centred moving average (÷ 8) |
|---|---|---|---|
| 2015 | 50 | – | – |
| 2016 | 56 | – | – |
| 2017 | 52 | 218 + 232 = 450 | 56.25 |
| 2018 | 60 | 232 + 237 = 469 | 58.625 |
| 2019 | 64 | 237 + 253 = 490 | 61.25 |
| 2020 | 61 | 253 + 265 = 518 | 64.75 |
| 2021 | 68 | 265 + 271 = 536 | 67.00 |
| 2022 | 72 | 271 + 287 = 558 | 69.75 |
| 2023 | 70 | – | – |
| 2024 | 77 | – | – |

**11. Why are even-period moving averages centred? Explain with the 4-yearly case.**

The average of four consecutive years, say 2015–2018, belongs to the middle of the group, which lies between 2016 and 2017. It cannot be compared with the actual value of any year. Averaging two successive 4-yearly averages (2015–18 and 2016–19) gives a value whose centre is exactly 2017. So centring places every trend value against an actual year. In practice, centred total = sum of two successive 4-yearly totals, and trend = centred total ÷ 8.

**12. A series has a regular cycle of 3 years. Which period of moving average should be used and why?**

A 3-yearly moving average. Each group of three consecutive years then contains exactly one complete cycle, so the ups and downs of the cycle cancel in each average and the moving averages show only the trend (as in Example 9.17, where the moving averages 45, 48, …, 63 form a perfectly straight trend). A different period would leave part of the cycle in the averages.

**13. Fit a straight-line trend by least squares to the profits (₹ lakh): 2020: 18, 2021: 21, 2022: 25, 2023: 26, 2024: 30. Find the trend values and estimate the profit for 2027.**

Origin 2022, x = −2, −1, 0, 1, 2. Σy = 120, Σx² = 10, xy = −36, −21, 0, 26, 60, so Σxy = 29.

a = 120/5 = 24, b = 29/10 = 2.9. Trend: **y = 24 + 2.9x** (origin 2022, unit 1 year).

Trend values: 18.2, 21.1, 24.0, 26.9, 29.8 (sum 120 = Σy ✓).

2027: x = 5, y = 24 + 14.5 = **₹38.5 lakh**.

**14. Fit a straight-line trend to the production (thousand units): 2018: 59, 2019: 65, 2020: 64, 2021: 70, 2022: 73, 2023: 74, 2024: 78. Show that Σ(y − yₜ) = 0 and estimate the production for 2027.**

| Year | y | x | x² | xy | yₜ = 69 + 3x | y − yₜ |
|---|---|---|---|---|---|---|
| 2018 | 59 | −3 | 9 | −177 | 60 | −1 |
| 2019 | 65 | −2 | 4 | −130 | 63 | 2 |
| 2020 | 64 | −1 | 1 | −64 | 66 | −2 |
| 2021 | 70 | 0 | 0 | 0 | 69 | 1 |
| 2022 | 73 | 1 | 1 | 73 | 72 | 1 |
| 2023 | 74 | 2 | 4 | 148 | 75 | −1 |
| 2024 | 78 | 3 | 9 | 234 | 78 | 0 |
| Total | 483 | 0 | 28 | 84 | 483 | 0 |

a = 483/7 = 69, b = 84/28 = 3; trend **y = 69 + 3x** (origin 2021, unit 1 year). The last column adds to 0, so Σ(y − yₜ) = 0.

2027: x = 6, y = 69 + 18 = **87 thousand units**.

**15. Fit a straight-line trend by least squares to the sales (₹ lakh): 2017: 19, 2018: 21, 2019: 26, 2020: 25, 2021: 31, 2022: 34, 2023: 36, 2024: 40. Estimate the sales for 2026.**

n = 8; origin midway between 2020 and 2021; x = 2(t − 2020.5) = −7, −5, −3, −1, 1, 3, 5, 7.

xy = −133, −105, −78, −25, 31, 102, 180, 280. Σy = 232, Σx² = 168, Σxy = 252.

a = 232/8 = 29, b = 252/168 = 1.5. Trend: **y = 29 + 1.5x** (unit half-year); yearly rise = ₹3 lakh. Trend values: 18.5, 21.5, 24.5, 27.5, 30.5, 33.5, 36.5, 39.5.

2026: x = 2(2026 − 2020.5) = 11, y = 29 + 16.5 = **₹45.5 lakh**.

**16. Fit a straight line trend to: 2021: 12, 2022: 15, 2023: 19, 2024: 22 (sales in ₹ lakh). Estimate the sales for 2026.**

n = 4 (even); origin between 2022 and 2023; unit half-year; x = −3, −1, 1, 3.

| Year | y | x | x² | xy |
|---|---|---|---|---|
| 2021 | 12 | −3 | 9 | −36 |
| 2022 | 15 | −1 | 1 | −15 |
| 2023 | 19 | 1 | 1 | 19 |
| 2024 | 22 | 3 | 9 | 66 |
| Total | 68 | 0 | 20 | 34 |

a = 68/4 = 17, b = 34/20 = 1.7. Trend: y = 17 + 1.7x. Trend values: 11.9, 15.3, 18.7, 22.1; yearly rise = 3.4.

2026: x = 2(2026 − 2022.5) = 7, y = 17 + 11.9 = **₹28.9 lakh**.

**17. Using the normal equations with origin 2020, fit y = a + bx to the output (thousand units): 2020: 8, 2021: 11, 2022: 15, 2023: 16, 2024: 20. Estimate the output for 2026.**

x = 0, 1, 2, 3, 4: Σx = 10, Σx² = 30, Σy = 70, xy = 0, 11, 30, 48, 80, Σxy = 169.

Normal equations: 70 = 5a + 10b … (i) and 169 = 10a + 30b … (ii). (i) × 2: 140 = 10a + 20b; subtracting from (ii): 29 = 10b, b = 2.9; then 5a = 70 − 29 = 41, a = 8.2.

Trend: **y = 8.2 + 2.9x** (origin 2020, unit 1 year). Trend values: 8.2, 11.1, 14.0, 16.9, 19.8.

2026: x = 6, y = 8.2 + 17.4 = **25.6 thousand units**.

**18. For 9 years (2016–2024), with x measured from 2020 in years, Σy = 810, Σxy = 300 and Σx² = 60. Find the trend line and the trend value for 2018.**

Origin at the middle year, so Σx = 0. a = 810/9 = 90, b = 300/60 = 5; y = 90 + 5x. For 2018, x = −2: y = 90 − 10 = **80**.

**19. The trend equation of sales is y = 180 + 9x (origin 2021, unit 1 year, ₹ lakh). (a) Estimate sales for 2027. (b) Shift the origin to 2025.**

(a) x = 2027 − 2021 = 6: y = 180 + 54 = **₹234 lakh**. (b) Trend value in 2025: 180 + 9 × 4 = 216. New equation: **y = 216 + 9X** (origin 2025, unit 1 year). Check: 2027 gives X = 2, y = 216 + 18 = 234.

**20. Convert y = 65 + 2.5x (origin midway between 2019 and 2020, unit half-year) to an equation with origin 2016 and unit one year.**

In 2016, x = 2(2016 − 2019.5) = −7, so the trend value = 65 − 17.5 = 47.5; slope per year = 2 × 2.5 = 5. New equation: **y = 47.5 + 5X**, origin 2016, unit 1 year. Check for 2020: old x = 1 gives 67.5; new X = 4 gives 47.5 + 20 = 67.5.

**21. Give three merits and three demerits of the moving average method.**

Merits: (i) simple and objective; (ii) flexible, since new data only add more averages; (iii) removes cyclical/seasonal fluctuations when the period equals the cycle length, and can follow a non-linear trend.

Demerits: (i) trend values are lost at both ends; (ii) gives no equation, so it cannot forecast; (iii) the choice of period is difficult, and averages are affected by extreme values.

**22. Give three merits and three demerits of the method of least squares.**

Merits: (i) objective mathematical method, the line of best fit with Σ(y − yₜ) = 0 and Σ(y − yₜ)² minimum; (ii) trend values for every year, none lost; (iii) provides an equation for estimation and forecasting.

Demerits: (i) lengthy calculation; (ii) the whole calculation must be repeated if new data are added; (iii) assumes a linear trend and ignores cyclical and other variations, so long-range forecasts may be unreliable.

**23. Calculate the trend by 4-quarterly centred moving averages for the sales (₹ lakh) of a shop: 2023: 30, 38, 34, 44; 2024: 33, 42, 37, 48 (Q1 to Q4).**

4-quarterly totals: 30 + 38 + 34 + 44 = 146; 146 − 30 + 33 = 149; 149 − 38 + 42 = 153; 153 − 34 + 37 = 156; 156 − 44 + 48 = 160.

Centred totals: 146 + 149 = 295; 149 + 153 = 302; 153 + 156 = 309; 156 + 160 = 316.

Trend (÷ 8): 2023 Q3: **36.875**; 2023 Q4: **37.75**; 2024 Q1: **38.625**; 2024 Q2: **39.5**. No trend values for 2023 Q1, Q2 and 2024 Q3, Q4.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** The production (thousand tonnes) of a mill was 20, 26, 23, 29, 35, 32, 38 in the years 2018 to 2024. The data seem to move in a 3-year pattern. Compute a suitable moving average and explain what it shows.

::: solve
Step: The pattern repeats every 3 years (up, up, down), so use a 3-yearly moving average.
Step: 3-yearly totals: 69, 78, 87, 96, 105, against 2019 to 2023.
Step: Moving averages = totals ÷ 3: 23, 26, 29, 32, 35.
Step: They rise by exactly 3 each year: the cycle has been removed, leaving a linear upward trend.
Answer: Since the fluctuations repeat every three years, the period of the moving average is taken as 3. The 3-yearly moving totals are 20 + 26 + 23 = 69, 78, 87, 96 and 105, placed against 2019, 2020, 2021, 2022 and 2023. Dividing by 3, the trend values are 23, 26, 29, 32 and 35 thousand tonnes. These increase by exactly 3 thousand tonnes every year, so the cyclical ups and downs cancel out completely and an upward linear trend remains. No trend values can be found for 2018 and 2024, which is a limitation of the method.
:::

**Q2.** A company selling air conditioners notices: (i) sales are highest every April–June; (ii) sales have grown over 12 years; (iii) sales fell sharply in April 2020 due to the lockdown; (iv) sales slumped for two years during an economic slowdown and then picked up. Identify the component in each case and suggest a suitable model, with a reason.

::: solve
Step: (i) Repeats every summer within a year: seasonal variation.
Step: (ii) Long-term growth: secular trend.
Step: (iii) Sudden, one-time event: irregular variation; (iv) slowdown then revival over years: cyclical variation.
Step: Seasonal swings grow as total sales grow, so the multiplicative model Y = T × S × C × I fits.
Answer: The yearly peak in April–June is seasonal variation caused by summer heat. The growth of sales over 12 years is the secular trend. The sharp fall in April 2020 due to the lockdown is irregular variation, since it was sudden and unpredictable. The two-year slump followed by revival during the economic slowdown is cyclical variation (recession, depression and recovery of a business cycle). Since the summer rise in sales becomes larger in absolute terms as the business grows, the components depend on the trend level; so the multiplicative model Y = T × S × C × I is more suitable than the additive model.
:::

### Long answer question (5 marks)

**Q3.** The profits (₹ lakh) of a company are: 2019: 43, 2020: 45, 2021: 48, 2022: 50, 2023: 55, 2024: 59. Fit a straight-line trend by the method of least squares, find the trend values, estimate the profit for 2026, and comment on the reliability of this estimate.

::: solve
Step: n = 6 is even; origin midway between 2021 and 2022, unit half-year, x = −5, −3, −1, 1, 3, 5.
Step: Σy = 300, Σx² = 70, Σxy = −215 − 135 − 48 + 50 + 165 + 295 = 112.
Step: a = 300/6 = 50, b = 112/70 = 1.6; trend y = 50 + 1.6x, yearly rise 3.2.
Step: Trend values: 42, 45.2, 48.4, 51.6, 54.8, 58.0 (sum 300).
Step: 2026: x = 2(2026 − 2021.5) = 9, y = 50 + 14.4 = 64.4.
Step: Reliable only if the past linear trend continues; ignores cycles and shocks.
Answer: Since the number of years n = 6 is even, the origin is taken midway between 2021 and 2022 and x is measured in half-years, x = 2(t − 2021.5), so that x = −5, −3, −1, 1, 3, 5 and Σx = 0. The trend line is y = a + bx, and with Σx = 0 the normal equations give a = Σy/n and b = Σxy/Σx². Here Σy = 43 + 45 + 48 + 50 + 55 + 59 = 300 and Σx² = 25 + 9 + 1 + 1 + 9 + 25 = 70.
Answer: The products xy are −215, −135, −48, 50, 165 and 295, so Σxy = 112. Hence a = 300/6 = 50 and b = 112/70 = 1.6. The trend equation is y = 50 + 1.6x, with origin midway between 2021 and 2022 and x unit half a year; profit rises by ₹1.6 lakh per half-year, i.e. ₹3.2 lakh per year. The trend values for 2019 to 2024 are 42, 45.2, 48.4, 51.6, 54.8 and 58.0 lakh; their total, 300, equals Σy, which checks the work. For 2026, x = 2(2026 − 2021.5) = 9, so the estimated profit is 50 + 1.6 × 9 = ₹64.4 lakh.
Answer: The estimate assumes that the upward linear trend of the last six years will continue for two more years. The least-squares line considers only the trend; it ignores cyclical changes (a recession could reduce profits) and irregular shocks such as a strike or a pandemic. Also, only six years of data are used. So ₹64.4 lakh should be treated as a reasonable planning figure for 2026, not a certain value, and it should be revised when new data become available.
:::

## Practice questions

1. (1 mark) Which component of a time series explains the rise in sale of woollen clothes every winter?
2. (1 mark) In the multiplicative model, T = 200, S = 1.1, C = 0.9 and I = 1. Find Y.
3. (1 mark) The trend of a series is y = 40 + 3x (origin 2021, unit 1 year). Find the trend value for 2025.
4. (1 mark) How many 5-yearly moving averages can be computed from data for 12 years?
5. (3 marks) Compute the 3-yearly moving averages: 2017: 15, 2018: 21, 2019: 18, 2020: 24, 2021: 30, 2022: 27, 2023: 33, 2024: 36.
6. (3 marks) Compute the 4-yearly centred moving averages: 2016: 25, 2017: 29, 2018: 27, 2019: 33, 2020: 36, 2021: 34, 2022: 40, 2023: 44.
7. (5 marks) Fit a straight-line trend by least squares to the sales (₹ lakh): 2018: 44, 2019: 47, 2020: 52, 2021: 50, 2022: 56, 2023: 60, 2024: 62. Find the trend values and estimate the sales for 2027.
8. (3 marks) Fit a straight-line trend to: 2021: 10, 2022: 14, 2023: 15, 2024: 21 and find the trend value for 2025.
9. (Case-based) A retail chain's analyst fitted the trend y = 120 + 8x to its annual sales, with origin 2020, x unit = 1 year and y in ₹ crore.
   (i) Interpret 120 and 8. (1 mark)
   (ii) Estimate the sales for 2026. (1 mark)
   (iii) Rewrite the trend equation with origin 2024 and find the year in which trend sales will first reach ₹200 crore. (2 marks)
10. (3 marks) Give two merits and two demerits of the moving average method, and state when the least-squares method is preferred.

### Answers

1. **Seasonal variation** (caused by weather).
2. Y = 200 × 1.1 × 0.9 × 1 = **198**.
3. x = 2025 − 2021 = 4; y = 40 + 12 = **52**.
4. Number = n − k + 1 = 12 − 5 + 1 = **8** (two years are lost at each end).
5. Totals: 2018: 54, 2019: 63, 2020: 72, 2021: 81, 2022: 90, 2023: 96. Moving averages: 2018: **18**, 2019: **21**, 2020: **24**, 2021: **27**, 2022: **30**, 2023: **32**. No values for 2017 and 2024.
6. 4-yearly totals: 114 (2017–18), 125 (2018–19), 130 (2019–20), 143 (2020–21), 154 (2021–22). Centred totals: 239, 255, 273, 297. Centred moving averages (÷ 8): 2018: **29.875**, 2019: **31.875**, 2020: **34.125**, 2021: **37.125**. No values for 2016, 2017, 2022, 2023.
7. Origin 2021, x = −3 to 3. Σy = 371, Σx² = 28, xy = −132, −94, −52, 0, 56, 120, 186, Σxy = 84. a = 371/7 = 53, b = 84/28 = 3. Trend **y = 53 + 3x** (origin 2021, unit 1 year). Trend values: 44, 47, 50, 53, 56, 59, 62. For 2027, x = 6: y = 53 + 18 = **₹71 lakh**.
8. Origin between 2022 and 2023, unit half-year, x = −3, −1, 1, 3. Σy = 60, Σx² = 20, Σxy = 34. a = 15, b = 1.7; y = 15 + 1.7x. For 2025, x = 2(2025 − 2022.5) = 5: y = 15 + 8.5 = **23.5**.
9. (i) ₹120 crore is the trend sales in 2020 (the origin); 8 means trend sales rise by ₹8 crore every year.
   (ii) x = 6: y = 120 + 48 = **₹168 crore**.
   (iii) Trend value in 2024 = 120 + 8 × 4 = 152, so y = **152 + 8X** (origin 2024). For ₹200 crore: 152 + 8X = 200 gives X = 6, so the year is **2030**.
10. Merits: simple and objective; removes cyclical/seasonal fluctuations when the period equals the cycle; flexible when new data are added. Demerits: trend values are lost at the ends; no equation, so no forecasting; the period is hard to choose. The least-squares method is preferred when a trend equation is needed for estimating or forecasting values and the trend is roughly linear.
