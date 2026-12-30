---
title: Project Based Learning
chapter: 7
summary: What project-based learning is, the modular approach and the five steps of a project, teamwork and its components, the NCERT project ideas (online shopping, books donation camp, social-networking survey, open data analysis) worked out as Pandas–Matplotlib–SQL projects, and the CBSE 2026-27 project, practical-file and viva requirements.
---
## Chapter coverage

- ✅ 7.1 Introduction · what project-based learning (PBL) is and what it develops
- ✅ 7.2 Approaches for solving projects · modular, top-down and bottom-up thinking · the five steps: identify the project, define a plan, fix a time frame, guidance and monitoring, outcome and feedback
- ✅ 7.3 Teamwork · 7.3.1 components of teamwork (communication, listening, constructive feedback, problem solving, respect, roles)
- ✅ 7.4 Project descriptions · Project 1 online shopping platform · Project 2 books donation camp · Project 3 impact of social networking on teenagers (survey) · Project 4 analysing open data
- ✅ Two fully worked mini-projects with code and computed outputs
- ✅ CBSE 2026-27 practical exam, practical file, project report format and viva
- ✅ Exercise-style questions answered

> **CBSE 2026-27:** The practical exam is worth **30 marks**: programs using Pandas and Matplotlib (8), SQL queries (7), practical file (5), **project work (5)** and viva voce (5). The practical file must contain at least **15 Pandas programs, 4 Matplotlib programs and 15 SQL queries**. The project uses what you learnt in this book — Pandas for data handling, Matplotlib for visualisation, and SQL for storage and queries — and CBSE asks that it be started early (at least six months before the submission date) and be done individually or in small groups.

## 7.1 Introduction

**Project-based learning (PBL)** is a way of learning in which students gain knowledge and skills by working, usually in groups and over an extended period, on a **real-world problem or question** and producing a concrete result — a program, a report, a website, a set of charts. Instead of only reading about Pandas or SQL, students use them to answer a question that matters to them.

PBL develops more than subject knowledge:

- **practical exposure** — applying concepts to real data and real problems;
- **problem-solving and critical thinking** — breaking a vague problem into solvable parts;
- **research skills** — finding data, reading documentation, checking facts;
- **decision-making** — choosing tools, methods and designs;
- **teamwork, communication and time management** — working with others to a deadline;
- **creativity and presentation** — showing results clearly to an audience.

The general process: **analyse** the problem, **break it into modules** (smaller parts), **solve each module**, and **integrate** the solutions into a complete product, which is then tested and improved.

## 7.2 Approaches for solving projects

A large problem is easier when it is divided. In the **modular approach**, a project is split into **modules** — independent parts, each with a clear purpose, defined **inputs** and **outputs**. Each module can be built and tested separately (even by different team members) and the modules are then joined. Two related ways of thinking:

- **Top-down** — start from the whole problem and keep breaking it into smaller sub-problems until each is simple ("build a donation-camp system" → "record donations", "store in database", "produce reports" → …).
- **Bottom-up** — build and test small, basic components first and combine them into larger ones (a function to read the CSV, a function to draw a chart …).

![The five steps of a project: identify the project, define a plan, fix a time frame, guide and monitor, then evaluate the outcome and revise with feedback](diagrams/c12-informatics-practices/ch07-pbl-steps.svg)

**The five steps of project-based learning:**

1. **Identifying a project.** Choose a problem from real life that interests the team and is feasible — e.g. organising a seminar in school, analysing canteen sales, a survey of screen time. Define the goal and the expected outcome clearly.
2. **Defining a plan.** Decide what has to be done and by whom: choose a **project leader**, divide the work into modules, assign a **clear role to each member** (data collection, coding, testing, documentation, presentation), and decide the tools (Python, Pandas, Matplotlib, MySQL) and data sources.
3. **Fixing a time frame and processing.** Set a schedule with **deadlines** for each module (a timeline or Gantt chart), and carry out the work — collecting data, writing and testing code, recording progress. Keep some buffer time for problems.
4. **Providing guidance and monitoring.** The teacher (and, where useful, experts, books and websites) guides the team; the leader and teacher monitor progress against the plan, sort out problems and keep the project on track.
5. **Outcome of the project.** The final product is presented and evaluated. Feedback from teachers, classmates or real users is used to **revise and improve** it; the team also reflects on what it learnt.

## 7.3 Teamwork

**Teamwork** is the collective effort of a group of people working together towards a common goal, combining their skills to complete a task that would be difficult for one person. Technical skill alone is not enough: a project succeeds when members work well together.

### 7.3.1 Components of teamwork

- **Communication** — share ideas, progress and problems clearly and regularly (meetings, a shared group, a shared document).
- **Listening** — pay attention to others' ideas and concerns; good listeners avoid misunderstandings.
- **Constructive feedback** — comment on work, not on people; suggest improvements politely and accept suggestions openly.
- **Problem solving** — when stuck, analyse the problem together and try alternatives instead of blaming anyone.
- **Respect and trust** — value every member's contribution, opinions and differences; trust them to do their part.
- **Clear roles and responsibility** — every member knows what he or she must do and by when, and owns it.
- **Cooperation and commitment** — help others when they need it and keep to deadlines.

**Example roles in a four-member IP project:** leader and integrator (plans, merges modules, keeps the timeline); data collector (survey or dataset, cleaning); programmer (Pandas analysis and SQL); designer and presenter (Matplotlib charts, report and presentation). All members should understand the whole project — the viva may ask anyone about any part.

## 7.4 Project descriptions

NCERT suggests projects that use **Python Pandas for data handling and Matplotlib for visualisation**, with emphasis on analysing data and presenting it graphically. Below, each idea is laid out as modules (the module plans and sample data are our own suggestions).

### Project 1: An online shopping platform (data analysis of orders)

**Goal:** analyse the orders of a small online store to help it decide what to stock and promote.

| Module | Input | Output |
|---|---|---|
| Data | orders.csv: OrderId, Date, Customer, City, Product, Category, Qty, Price | DataFrame (cleaned: no duplicates, missing values handled) |
| Storage | the DataFrame | MySQL table `orders` (`to_sql`) and SQL queries |
| Analysis | DataFrame | total revenue, revenue by category and city, top 5 products, monthly trend |
| Visualisation | analysis results | bar chart of category revenue, line chart of monthly sales, histogram of order values |
| Report | all of the above | conclusions and recommendations |

Key code: `df['Amount'] = df['Qty'] * df['Price']`; `df.groupby('Category')['Amount'].sum()`; `df['Month'] = pd.to_datetime(df['Date']).dt.month`; SQL: `SELECT Category, SUM(Qty*Price) FROM orders GROUP BY Category HAVING SUM(Qty*Price) > 50000;`.

### Project 2: Automating a books donation camp

**Goal:** a school collects used textbooks for needy students. Record donations, track stock, and report.

**Worked mini-project.** Donations recorded in `donations.csv`:

| DonorClass | Subject | Condition | Qty |
|---|---|---|---|
| 9 | Maths | Good | 3 |
| 10 | Science | Fair | 2 |
| 12 | Physics | Good | 4 |
| 11 | Maths | Good | 1 |
| 9 | English | Poor | 2 |
| 12 | Chemistry | Good | 3 |
| 10 | Maths | Fair | 5 |
| 11 | Physics | Good | 2 |
| 12 | Maths | Good | 1 |
| 9 | Science | Good | 4 |

```python
import pandas as pd
import matplotlib.pyplot as plt
don = pd.read_csv('donations.csv')
print('Total books:', don['Qty'].sum())                       # 27
bySubject = don.groupby('Subject')['Qty'].sum().sort_values(ascending=False)
print(bySubject)          # Maths 10, Science 6, Physics 6, Chemistry 3, English 2
byClass = don.groupby('DonorClass')['Qty'].sum()
print(byClass)            # 9: 9, 10: 7, 11: 3, 12: 8
usable = don[don['Condition'] != 'Poor']['Qty'].sum()
print('Usable books:', usable)                                # 25
bySubject.plot(kind='bar', color='teal')
plt.title('Books donated by subject')
plt.xlabel('Subject')
plt.ylabel('Number of books')
plt.savefig('donations.png')
plt.show()
```

Results: 27 books were donated, of which 25 are usable (2 English books are in poor condition). Maths books are donated most (10); Class 9 donated the most books (9). The MySQL version stores donations in a table `DONATION(DonationId, DonorClass, Subject, Condition, Qty, Date)` and answers queries such as `SELECT Subject, SUM(Qty) FROM DONATION WHERE `Condition` <> 'Poor' GROUP BY Subject;` (Condition is a reserved word in MySQL, so it is written in back-quotes — or name the column BookCondition instead). Extension: a second table `REQUEST(StudentClass, Subject, Qty)` joined with donations shows which requests can be met.

### Project 3: Impact of social networking on teenagers (a survey)

**Goal:** find out how much time teenagers in the school spend on social networking, and whether it is linked with sleep or studies.

Steps: design a short **anonymous** questionnaire (age, daily hours on social media, main platform, hours of sleep, whether it affects study time); get permission from the school; collect responses (paper or an online form); enter them in a CSV; clean the data; analyse; present charts and conclusions. **Never collect names, phone numbers or other personal details** — they are not needed and must be protected.

**Worked mini-project.** Twelve responses in `survey.csv`:

| Age | Hours | SleepHrs | Platform |
|---|---|---|---|
| 14 | 2 | 8 | Instagram |
| 15 | 3 | 7.5 | YouTube |
| 16 | 4 | 7 | Instagram |
| 17 | 5 | 6 | Instagram |
| 15 | 1 | 8.5 | YouTube |
| 16 | 3 | 7 | WhatsApp |
| 17 | 6 | 5.5 | Instagram |
| 14 | 1.5 | 8 | YouTube |
| 16 | 2.5 | 7.5 | WhatsApp |
| 15 | 4 | 6.5 | Instagram |
| 17 | 3 | 7 | YouTube |
| 16 | 5 | 6 | Instagram |

```python
import pandas as pd
import matplotlib.pyplot as plt
sv = pd.read_csv('survey.csv')
print('Average daily hours:', round(sv['Hours'].mean(), 2))          # 3.33
print(sv.groupby('Age')['Hours'].mean())     # 14: 1.75, 15: 2.67, 16: 3.625, 17: 4.67
print(sv['Platform'].value_counts())         # Instagram 6, YouTube 4, WhatsApp 2
print('More than 3 hours a day:', (sv['Hours'] > 3).sum())          # 5 of 12
print('Correlation hours-sleep:', round(sv['Hours'].corr(sv['SleepHrs']), 2))   # -0.98
sv.groupby('Age')['Hours'].mean().plot(kind='bar', color='orange')
plt.title('Average daily social-media hours by age')
plt.xlabel('Age (years)')
plt.ylabel('Hours per day')
plt.show()
plt.scatter(sv['Hours'], sv['SleepHrs'], color='red')
plt.title('Social-media time vs sleep')
plt.xlabel('Social-media hours per day')
plt.ylabel('Hours of sleep')
plt.show()
```

Findings from this sample: students spend on average 3.33 hours a day on social networking; the average rises with age (1.75 hours at 14 to 4.67 hours at 17); Instagram is the most used platform (6 of 12); 5 of 12 students spend more than 3 hours a day; and the correlation between social-media hours and sleep is −0.98 — strongly negative: in this sample, more screen time goes with less sleep. A careful report adds that **correlation does not prove causation** and that 12 responses are too few to generalise; a real survey needs many more students.

### Project 4: Analysing data from open data sources

**Goal:** answer a real question with government open data. Example: "How has the literacy rate of the states changed, and is it related to population?" or "How has rainfall in our state varied over the years?"

Steps: download a dataset from **data.gov.in** (or the IMD, RBI or Census sites); read the description of every column and the unit used; load it with `read_csv` (with `usecols` for the needed columns); clean it (rename columns, convert types, handle missing values); analyse it with Pandas (describe, groupby, sort_values, pivot_table); visualise it with Matplotlib (line chart for trends over years, bar chart to compare states, histogram for distribution, scatter for relationships); and write conclusions **with the source cited** (dataset name, publisher, URL, date accessed), respecting the licence under which the data is published.

## CBSE 2026-27: practical exam, file and project

| Component | Marks | What is expected |
|---|---|---|
| Programs using Pandas and Matplotlib | 8 | write and run a program on the spot: create/manipulate a DataFrame, read a CSV, draw and customise a plot |
| SQL queries | 7 | write and run queries: create a table, insert, update, delete, select with conditions, functions, GROUP BY/HAVING, ORDER BY, join |
| Practical file | 5 | at least 15 Pandas programs, 4 Matplotlib programs and 15 SQL queries, with code and output |
| Project work | 5 | project report and working code, demonstrated |
| Viva voce | 5 | questions on the project and the syllabus |
| **Total** | **30** | |

**A good project report contains:** a certificate and acknowledgement; an introduction (the problem and why it matters); objectives; the hardware and software used (Python version, Pandas, Matplotlib, MySQL); the data source and a description of the data; the design — modules with their inputs and outputs, table structures; the source code with comments; sample outputs and charts; conclusions, limitations and future scope; and a bibliography (every website, dataset and book used, properly cited).

**Viva tips:** be able to explain every line of your code; know why you chose each chart type; know your data source and how you cleaned it; be ready for basic questions such as "difference between Series and DataFrame", "what does groupby do", "WHERE vs HAVING", "what is a primary key", "what is a CSV file".

**Ethics in projects:** use only data you are allowed to use and cite it; do not copy someone else's project (plagiarism); collect survey data anonymously and with consent; do not publish anyone's personal information.

## Key terms

- **Project-based learning** — learning by working on a real problem to produce a real result.
- **Module** — a part of a project with a defined purpose, input and output.
- **Modular / top-down / bottom-up approach** — ways of dividing and building a project.
- **Teamwork** — collective effort of a group towards a common goal.
- **Constructive feedback** — helpful, specific, respectful suggestions for improvement.
- **Open data** — data freely available for anyone to use, with attribution as required.

## Summary / Key points to remember

- PBL builds practical skills, problem-solving, research, teamwork and communication.
- Break a project into modules with clear inputs and outputs; integrate and test them.
- Five steps: identify the project → define a plan (leader, roles) → fix a time frame → guidance and monitoring → outcome, feedback and revision.
- Teamwork needs communication, listening, constructive feedback, problem solving, respect and clear roles.
- NCERT project ideas: online shopping analysis, books donation camp, social-networking survey, open-data analysis — all with Pandas and Matplotlib (and SQL).
- CBSE practicals: 30 marks; project 5; file with 15 Pandas + 4 Matplotlib programs + 15 SQL queries.

## Exercise-style questions (answered)

**Q1. What is project-based learning? List four skills it develops.**
PBL is an approach in which students learn by working on a real-world problem over a period, usually in a team, and producing a concrete outcome such as a program or report. It develops problem-solving, research, teamwork and communication, time management and decision-making (any four).

**Q2. Describe the modular approach to solving a project with an example.**
The project is divided into independent modules, each with a defined purpose, input and output; each module is built and tested separately, possibly by different members, and the modules are then integrated. Example: a canteen-sales analysis split into (i) data entry and cleaning (input: bills; output: clean CSV), (ii) storage in MySQL (input: CSV; output: table), (iii) analysis with Pandas (input: table; output: totals by item and day), (iv) charts with Matplotlib (input: totals; output: bar and line charts), and (v) the report.

**Q3. Explain the five steps of project-based learning.**
(1) Identify a real, feasible problem and define its goal; (2) define a plan — leader, roles, modules, tools and data; (3) fix a time frame with deadlines for each module and carry out the work; (4) guidance and monitoring by the teacher/experts, tracking progress and solving problems; (5) present the outcome, collect feedback, and revise and improve the product.

**Q4. Why is teamwork important in a project? Name its components.**
A project has many parts that need different skills and must be done to a deadline; teamwork lets members divide the work, combine their strengths, solve problems together and produce a better result than any one person could. Components: communication, listening, constructive feedback, problem solving, respect and trust, clear roles and responsibility, cooperation and commitment.

**Q5. You are the leader of a team analysing your city's rainfall data from data.gov.in. Give a plan of modules and the Pandas/Matplotlib functions each would use.**
(i) Data module — download the CSV, `read_csv(usecols=...)`, rename columns, `isnull().sum()` and `fillna()`/`dropna()`. (ii) Analysis module — `describe()`, `groupby('Year')['Rainfall'].sum()`, `sort_values()` for the wettest and driest years, `pivot_table(index='Year', columns='Month', values='Rainfall')`. (iii) Visualisation module — line chart of annual rainfall (`plot`), bar chart of monthly averages (`bar`), histogram of annual totals (`hist`), each with `title`, `xlabel`, `ylabel`, `legend`, `savefig`. (iv) Report module — conclusions, limitations and the citation of the dataset. Roles are assigned per module with deadlines, and the leader integrates and tests.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** In a four-member project, one member does all the coding and the others only write the report. During the viva, two members cannot explain the code. What went wrong in the team's planning, and how should the work have been divided?

::: solve
Step: The plan gave one person all the technical work, so learning was not shared.
Step: Roles were unbalanced, and there was no integration or review step where everyone went through the whole project.
Step: Better: split the coding into modules (data, analysis, charts, SQL) so that each member owns one.
Step: Hold regular meetings in which each member explains their module, so that everyone understands the whole project before the viva.
Answer: The team failed at planning and at the communication part of teamwork. Giving all the coding to one member made the roles unbalanced and meant that the other members never learnt the main part of the project, although the viva tests each member on all of it. The project should have been divided by the modular approach, with one technical module per member — for example data collection and cleaning, Pandas analysis, Matplotlib charts, and SQL storage and queries — while the report and presentation were shared. Regular meetings in which each member explains their module to the others, and a final integration step in which everyone runs the full program, would ensure that every member can explain the whole project.
:::

**Q2.** A survey project finds that students who use social media longer sleep less (correlation −0.98 in 12 responses). A team member wants to write "Social media causes lack of sleep in all teenagers." Is this a valid conclusion? Explain.

::: solve
Step: A correlation of −0.98 shows a strong negative relationship in this sample only.
Step: Correlation does not prove causation; other factors (exam stress, late tuition, gaming) may reduce sleep.
Step: Twelve responses from one school are far too few to generalise to "all teenagers".
Step: A valid statement: "In our sample, longer social-media use was strongly associated with less sleep."
Answer: The conclusion is not valid. The correlation of −0.98 shows that, among these 12 students, longer social-media use goes together with fewer hours of sleep; it does not show that social media causes the lack of sleep. Other factors — exam stress, late tuition classes, gaming or a habit of staying up late — may affect both. Also, 12 responses from one school cannot represent all teenagers. A responsible report would say: "In our sample, students who used social media longer slept less (strong negative correlation); a larger study is needed to find out why." Stating such limitations is part of honest data analysis.
:::

### Long answer question (5 marks)

**Q3.** Plan a complete IP project titled "Canteen Sales Analysis" for your school: state the objective, the data and its structure (CSV and MySQL table), the modules, at least four Pandas operations, three charts, two SQL queries, and how you would apply the five PBL steps and teamwork.

::: solve
Step: Objective: find which items sell most, on which days, and the revenue trend, so the canteen can reduce waste.
Step: Data: daily bills as sales.csv with Date, Day, Item, Category, Qty, Rate; MySQL table SALES with the same columns plus BillNo as the primary key.
Step: Pandas: read_csv; a new column Amount = Qty × Rate; groupby('Item')['Amount'].sum(); sort_values for the top items; pivot_table of Day against Category; fillna and drop_duplicates for cleaning.
Step: Charts: a bar chart of revenue by item, a line chart of daily revenue, a histogram of bill amounts; SQL with GROUP BY/HAVING and ORDER BY.
Step: PBL steps: identify, plan with a leader and roles, a timeline, teacher monitoring, then present and revise with the canteen staff's feedback.
Answer: Objective: to analyse a month of canteen sales to find the best- and worst-selling items, the busiest days and the revenue trend, so that the canteen can prepare the right quantities and reduce food waste. Data: daily sales are recorded in sales.csv with the columns BillNo, Date, Day, Item, Category, Qty and Rate, and stored in a MySQL table SALES(BillNo primary key, Date, Day, Item, Category, Qty, Rate) using to_sql.
Answer: Modules and code: (1) Data — `df = pd.read_csv('sales.csv')`, `df.drop_duplicates()`, `df.fillna(0)`, `df['Amount'] = df['Qty'] * df['Rate']`. (2) Analysis — `df.groupby('Item')['Amount'].sum().sort_values(ascending=False)` for the top items, `df.groupby('Day')['Amount'].sum()` for the busiest days, and `df.pivot_table(index='Day', columns='Category', values='Qty', aggfunc='sum')`. (3) Charts — a bar chart of revenue by item, a line chart of daily revenue over the month and a histogram of bill amounts, each with a title, axis labels and a legend, saved with savefig. (4) SQL — `SELECT Item, SUM(Qty*Rate) AS Revenue FROM SALES GROUP BY Item HAVING SUM(Qty*Rate) > 5000 ORDER BY Revenue DESC;` and `SELECT DAYNAME(Date), COUNT(*) FROM SALES GROUP BY DAYNAME(Date);`.
Answer: Applying PBL: (i) identify — the problem comes from the canteen's food waste; (ii) plan — a leader is chosen and one module is given to each of the four members, with the Python libraries and MySQL as tools; (iii) time frame — data collection in weeks 1–4, analysis and charts in weeks 5–6, the report in week 7, with deadlines in a shared timeline; (iv) guidance — weekly review with the IP teacher; (v) outcome — the findings are presented to the canteen staff, and their feedback (for example, adding the weather as a factor) is used to improve the project. Teamwork needs regular communication, constructive feedback and respect, and every member should be able to explain all the modules in the viva.
:::

## Practice questions

1. (1 mark) How many marks does project work carry in the CBSE IP practical exam?
2. (1 mark) Name the approach in which a project is divided into independent parts with defined inputs and outputs.
3. (2 marks) List any four components of teamwork.
4. (2 marks) Write two ethical rules to follow while collecting survey data for a project.
5. (3 marks) What should the bibliography of a project report contain? Give one correctly written entry for a dataset.

### Answers

1. 5 marks (out of the 30-mark practical exam).
2. The modular approach.
3. Communication, listening, constructive feedback, problem solving (also respect, clear roles, cooperation).
4. Take consent and keep responses anonymous — collect no names, phone numbers or other personal details; use the data only for the stated project and store it securely (also report honestly and do not alter responses).
5. Every source used — books, websites, datasets and documentation — with the author/publisher, title, URL and date accessed, so that readers can verify and credit them. Example: "Ministry of Earth Sciences, India Meteorological Department. *Seasonal and Annual Min/Max Temp Series – India from 1901 to 2017*. Open Government Data Platform India, data.gov.in (accessed 30 December 2026)."
