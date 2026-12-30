---
title: Class 12 Informatics Practices practice paper (CBSE pattern, 2027)
---
> **Aarambh practice paper — not an official CBSE paper.** It follows the pattern of CBSE's official Informatics Practices (065) sample question paper for 2026-27 (pattern as of 2026-27). All questions are written by Aarambh for practice and stay within the current CBSE syllabus.

**Time allowed: 3 hours · Maximum marks: 70**

## General instructions

1. This question paper has **37 questions** in **5 sections**: **Section A** (Q1–21, 1 mark each, 21 marks), **Section B** (Q22–28, 2 marks each, 14 marks), **Section C** (Q29–32, 3 marks each, 12 marks), **Section D** (Q33–34, 4 marks each, 8 marks) and **Section E** (Q35–37, 5 marks each, 15 marks).
2. All questions are compulsory. There is no overall choice. Internal choice is given in Q22, Q25, Q27, Q28, Q30, Q32, Q34 and Q37. Attempt only one of the alternatives.
3. For multiple-choice questions, write the option and also the text of the correct answer.
4. All programming questions are to be answered in Python only. SQL questions use MySQL syntax.
5. In Questions 20 and 21, a statement of Assertion (A) is followed by a statement of Reason (R). Choose:
   (a) Both A and R are true, and R is the correct explanation of A.
   (b) Both A and R are true, but R is not the correct explanation of A.
   (c) A is true, but R is false.
   (d) A is false, but R is true.

**Tables used in Questions 31, 32, 34:**

**STAFF**

| SID | SName | Dept | Salary | DOJ |
|---|---|---|---|---|
| S01 | Arjun Mehta | Accounts | 45250.75 | 2015-06-12 |
| S02 | Bina Das | Sales | 38900.40 | 2019-02-01 |
| S03 | Chirag Rao | Sales | 41500.00 | 2017-11-20 |
| S04 | Divya Nair | IT | 62000.55 | 2012-08-05 |
| S05 | Ehsan Ali | IT | 58750.30 | 2020-01-15 |
| S06 | Farah Khan | Accounts | 36000.00 | 2021-07-30 |

**PROJECT**

| PID | SID | PName | Hours |
|---|---|---|---|
| P1 | S01 | Audit | 120 |
| P2 | S04 | Portal | 200 |
| P3 | S05 | Portal | 150 |
| P4 | S02 | Expo | 80 |
| P5 | S04 | Cloud | 90 |
| P6 | S03 | Expo | 60 |

(Salary is DECIMAL(9,2).)

## Section A (21 marks)

**1.** State True or False: For `s = pd.Series([5, 10, 15, 20], index=['a', 'b', 'c', 'd'])`, the expression `s['a':'c']` returns three elements. **[1]**

**2.** Which SQL function returns the number of characters in a string? **[1]**
(a) INSTR() (b) LENGTH() (c) MID() (d) COUNT()

**3.** Which intellectual property right protects the name and logo of a brand? **[1]**
(a) Copyright (b) Patent (c) Trademark (d) Licence

**4.** Which Matplotlib function adds a heading at the top of a plot? **[1]**
(a) plt.label() (b) plt.heading() (c) plt.title() (d) plt.legend()

**5.** Which device regenerates a weak signal so that it can travel farther along a cable? **[1]**
(a) Modem (b) Repeater (c) Gateway (d) Hub

**6.** Which of the following is a DDL command? **[1]**
(a) UPDATE (b) DELETE (c) ALTER (d) INSERT

**7.** The data collected about a user — such as browsing history and IP address — without the user deliberately sharing it is called: **[1]**
(a) active digital footprint (b) passive digital footprint (c) cookie policy (d) netiquette

**8.** What is the output of `print(pd.Series([3, 6, 9], index=['x', 'y', 'z']) * 2)`? **[1]**
(a) x 3, y 6, z 9, x 3, y 6, z 9 (b) x 6, y 12, z 18 (c) x 5, y 8, z 11 (d) Error

**9.** Fill in the blank: The ________ clause is used to arrange the rows of a query result in ascending or descending order. **[1]**

**10.** A small text file that a website stores on the user's computer through the browser, to remember the user's preferences, is called a: **[1]**
(a) plug-in (b) cookie (c) add-on (d) applet

**11.** What is the output of `SELECT ROUND(745.678, -1);`? **[1]**
(a) 745.7 (b) 740 (c) 750 (d) 745.68

**12.** `s1 = pd.Series([1, 2], index=['a', 'b'])` and `s2 = pd.Series([10, 20], index=['b', 'c'])`. The value of `(s1 + s2)['b']` is: **[1]**
(a) 11.0 (b) 12.0 (c) 22.0 (d) NaN

**13.** Which of the following is free and open source software? **[1]**
(a) Microsoft Office (b) LibreOffice (c) Adobe Photoshop (d) Microsoft Windows

**14.** Which SQL function returns the name of the weekday of a date? **[1]**
(a) DAY() (b) WEEKDAY() (c) DAYNAME() (d) DATE()

**15.** Which parameter of `read_csv()` is used to give our own column labels? **[1]**
(a) header (b) names (c) sep (d) index

**16.** Fill in the blank: The ________ method of a DataFrame displays its last n rows (5 by default). **[1]**

**17.** Which function counts all the rows of a table, including rows containing NULL values? **[1]**
(a) COUNT(column) (b) COUNT(*) (c) SUM(*) (d) MAX(*)

**18.** A DataFrame has 4 rows and 3 columns. What is the value of `df.shape`? **[1]**
(a) 12 (b) (3, 4) (c) (4, 3) (d) 7

**19.** State True or False: `df.loc['R1':'R3']` on a DataFrame with row labels R1 to R5 returns three rows. **[1]**

**20.** **Assertion (A):** `df.drop('Total', axis=1)` removes the column labelled Total from the DataFrame df.
**Reason (R):** In Pandas, axis=1 refers to columns. **[1]**

**21.** **Assertion (A):** In a busy network, a hub gives better performance than a switch.
**Reason (R):** A hub sends every incoming packet to all its ports. **[1]**

## Section B (14 marks)

**22.** (A) Give two differences between a Pandas Series and a DataFrame. **[2]**
**OR**
(B) Write a Python program to create a Series `Visits` from the dictionary `{'Mon': 12, 'Tue': 15, 'Wed': 9, 'Thu': 18}` and display only the days with more than 10 visits. **[2]**

**23.** What is plagiarism? Write two ways to avoid it in a school project. **[2]**

**24.** Differentiate between a static web page and a dynamic web page, with one example of each. **[2]**

**25.** (A) What is phishing? Write two precautions against it. **[2]**
**OR**
(B) Write any two hazards of e-waste to human health and one way to manage e-waste. **[2]**

**26.** Write the output of the following SQL statement: **[2]**
```
SELECT LEFT('INFORMATICS', 4), INSTR('PRACTICES', 'C'), LENGTH(TRIM('  IP 2027  ')), MOD(29, 6);
```

**27.** (A) Explain the purpose of the HAVING clause with an example. **[2]**
**OR**
(B) Differentiate between COUNT(*) and COUNT(column_name) with an example. **[2]**

**28.** (A) Write a Python program to read the file `marks.csv` into a DataFrame `M`, then display its first 3 rows and its number of rows and columns. **[2]**
**OR**
(B) Explain the parameters `index` and `header` of `to_csv()` with an example. **[2]**

## Section C (12 marks)

**29.** Read the situations and answer: **[3]**
(i) Rohan keeps posting mocking comments and edited photos of a classmate in a group chat even after being asked to stop. What is this act called?
(ii) Sana found her friend's email password written in a notebook and used it to read the friend's emails. Name the cyber crime.
(iii) Write one communication etiquette to be followed while emailing a teacher.

**30.** (A) Consider the DataFrame `df` with columns Name, Class and Marks. Write Python statements to: **[3]**
(i) add a new column `Grade` with the values `['A', 'B', 'A', 'C']`;
(ii) delete the column `Class`;
(iii) rename the column `Marks` as `Score`.
**OR**
(B) Write the output of the following code: **[3]**
```
import pandas as pd
S1 = pd.Series([20, 40, 60], index=['p', 'q', 'r'])
S2 = pd.Series([5, 10, 15], index=['q', 'r', 's'])
print(S1 + S2)
print(S1.sub(S2, fill_value=0))
```

**31.** Write SQL queries on the table STAFF to: **[3]**
(i) display the names, in capital letters, of the staff of the IT department;
(ii) display the name and the name of the month of joining of the staff who joined after the year 2018;
(iii) display the names and salaries rounded to the nearest whole number, in descending order of salary.

**32.** (A) Write the output of the following queries on the table STAFF: **[3]**
(i) `SELECT MID(SName, 1, INSTR(SName, ' ') - 1) FROM STAFF WHERE Dept = 'Sales';`
(ii) `SELECT YEAR(DOJ), DAYNAME(DOJ) FROM STAFF WHERE SID = 'S04';`
(iii) `SELECT ROUND(Salary, -3) FROM STAFF WHERE Salary < 40000;`
**OR**
(B) Write the output of the following queries on the table STAFF: **[3]**
(i) `SELECT LENGTH(SName), RIGHT(SName, 3) FROM STAFF WHERE SID IN ('S01', 'S05');`
(ii) `SELECT MONTHNAME(DOJ), DAY(DOJ) FROM STAFF WHERE Dept = 'IT';`
(iii) `SELECT LCASE(LEFT(Dept, 3)) FROM STAFF WHERE SID = 'S06';`

## Section D (8 marks)

**33.** The number of members of five school clubs is: Coding 45, Music 30, Art 25, Sports 60, Science 35. Write a Python program to draw a bar chart of this data with: **[4]**
- a different colour for each bar,
- the title "Club membership",
- the x-axis label "Club" and the y-axis label "Members",
- the chart saved as `clubs.png`.

**34.** (A) Write SQL queries on the tables STAFF and PROJECT to: **[4]**
(i) display each department with the average salary of its staff;
(ii) display the departments having more than one staff member, with the total salary of each;
(iii) display the name of each staff member with the name of the project he or she works on;
(iv) display each project name with its total hours, only where the total exceeds 100.
**OR**
(B) Write the output of: **[4]**
(i) `SELECT Dept, MAX(Salary) FROM STAFF GROUP BY Dept;`
(ii) `SELECT PName, SUM(Hours) FROM PROJECT GROUP BY PName HAVING COUNT(*) > 1;`
(iii) `SELECT S.SName, P.Hours FROM STAFF S, PROJECT P WHERE S.SID = P.SID AND P.Hours > 100;`
(iv) `SELECT COUNT(DISTINCT Dept) FROM STAFF;`

## Section E (15 marks)

**35.** "Prakriti Learning" is setting up a network in its campus of four blocks. **[5]**

| Block | Number of computers |
|---|---|
| Admin | 25 |
| Lab | 70 |
| Library | 15 |
| Hostel | 10 |

| Between | Distance |
|---|---|
| Admin – Lab | 90 m |
| Admin – Library | 40 m |
| Admin – Hostel | 150 m |
| Lab – Library | 60 m |
| Lab – Hostel | 120 m |
| Library – Hostel | 110 m |

(i) Suggest the most suitable block for the server, with a reason.
(ii) Suggest a cable layout connecting the blocks with the least total cable length.
(iii) Where should a repeater be placed in your layout? Why?
(iv) Which device should be used inside every block to connect its computers?
(v) The institute wants each student to see his or her own test results after logging in on its website. Should the website be static or dynamic? Justify.

**36.** Write Python statements for the following: **[5]**
(i) Create a DataFrame `Result` from a dictionary of Series, with row labels Amit, Bela and Charu and the columns Eng (78, 85, 92), Maths (88, 67, 95) and IP (91, 82, 98). **[2]**
(ii) Add a column `Total` holding the sum of the three subjects. **[1]**
(iii) Display the rows of students whose IP marks are more than 85. **[1]**
(iv) Add a row for Dev with Eng 70, Maths 75, IP 80 and Total 225. **[1]**

**37.** (A) Write SQL commands to: **[5]**
(i) create a table BOOK with the columns BookId (primary key), Title, Author, Price and Qty;
(ii) insert a row into BOOK;
(iii) increase the price of all books by 10%;
(iv) delete the books whose quantity is 0;
(v) add a column Publisher to the table.
**OR**
(B) Consider the table ITEM and write SQL queries for the tasks below. **[5]**

| ICode | IName | Price | Qty | Company |
|---|---|---|---|---|
| I01 | Keyboard | 799.50 | 30 | Zenith |
| I02 | Mouse | 349.99 | 55 | Zenith |
| I03 | Monitor | 7499.00 | 12 | Vista |
| I04 | Webcam | 1899.75 | 0 | Vista |
| I05 | Speaker | 1250.25 | 20 | Sonic |

(i) Display the names, and the prices rounded to one decimal place, of items costing more than 1000.
(ii) Display the names of items whose names start with 'M'.
(iii) Display the names of items whose quantity is between 10 and 30.
(iv) Display each company with the total value of its stock (Price × Qty).
(v) Display the first three letters of each item name in capital letters.

## Answers

### Section A

1. True — a label slice includes the end label (a, b, c).
2. (b) LENGTH()
3. (c) Trademark
4. (c) plt.title()
5. (b) Repeater
6. (c) ALTER
7. (b) passive digital footprint
8. (b) x 6, y 12, z 18
9. ORDER BY
10. (b) cookie
11. (c) 750 — rounding to tens; the units digit is 5, so it rounds up.
12. (b) 12.0 — b is common: 2 + 10; the result is float because a and c become NaN.
13. (b) LibreOffice
14. (c) DAYNAME()
15. (b) names
16. tail()
17. (b) COUNT(*)
18. (c) (4, 3)
19. True — a label slice with loc includes the end label (R1, R2, R3).
20. (a) Both true; R explains A.
21. (d) A is false (a switch performs better because it sends data only to the destination port); R is true.

### Section B

**22.** (A) (1) A Series is one-dimensional (a single column of values with an index); a DataFrame is two-dimensional (rows and columns). (2) A Series holds values of one data type; each column of a DataFrame may have a different data type. (Also: a DataFrame has both row and column labels; a DataFrame is a collection of Series.) *1 mark each.*
(B)
```python
import pandas as pd
Visits = pd.Series({'Mon': 12, 'Tue': 15, 'Wed': 9, 'Thu': 18})
print(Visits[Visits > 10])
```
Output: Mon 12, Tue 15, Thu 18. *1 mark creation, 1 mark condition.*

**23.** Plagiarism is presenting someone else's work, words or ideas as one's own without giving them credit. *(1)* To avoid it: cite the source (author, title, URL, date) of every piece of information or image used; write in your own words and use quotation marks for exact words (also: use material whose licence allows reuse). *(½ + ½)*

**24.** A static web page shows the same fixed content to every visitor and changes only when its HTML file is edited — e.g. a school's "About us" page. A dynamic web page's content is generated when requested and can change with the user, time or input, often using scripts and a database — e.g. a results page showing each student's own marks. *(1 + 1)*

**25.** (A) Phishing is a fraud in which fake emails, messages or websites that look genuine trick people into revealing sensitive information such as passwords, OTPs or bank details. *(1)* Precautions: never share a password, OTP or PIN, and check that the sender and link match the official domain before clicking; type the official address yourself (also: use two-factor authentication, report suspicious mail). *(½ + ½)*
(B) Hazards: lead damages the nervous system and kidneys; mercury and cadmium damage the brain and kidneys; beryllium causes lung disease; burning plastics release dioxins (any two). *(½ + ½)* Management: reduce (buy only when needed), reuse/refurbish, or recycle through an authorised e-waste recycler. *(1)*

**26.** `INFO`, `4`, `7`, `5` *(½ each)* — LEFT gives the first four letters; the first C in PRACTICES is the 4th letter; TRIM leaves 'IP 2027' (7 characters); 29 = 4 × 6 + 5.

**27.** (A) HAVING places a condition on the groups formed by GROUP BY, so that only the groups satisfying it are shown; unlike WHERE, it can use aggregate functions. *(1)* Example: `SELECT Dept, COUNT(*) FROM STAFF GROUP BY Dept HAVING COUNT(*) > 1;` lists only departments with more than one staff member. *(1)*
(B) COUNT(*) counts all rows, including rows with NULL values; COUNT(column) counts only the rows in which that column is not NULL. *(1)* Example: if a table has 5 rows and Phone is NULL in 2 of them, COUNT(*) = 5 but COUNT(Phone) = 3. *(1)*

**28.** (A)
```python
import pandas as pd
M = pd.read_csv('marks.csv')
print(M.head(3))
print(M.shape)          # (rows, columns)
```
*1 mark read_csv, ½ head, ½ shape (accept len(M) and len(M.columns)).*
(B) `index=False` stops the row labels from being written to the file; `header=False` stops the column labels from being written. *(1)* Example: `df.to_csv('out.csv', index=False, header=False)` writes only the data values, separated by commas. *(1)*

### Section C

**29.** (i) Cyberbullying. *(1)* (ii) Hacking — unauthorised access to another person's account (it can also lead to identity theft). *(1)* (iii) Any one: write a clear subject line; begin with a formal greeting; introduce yourself (name, class, roll number); keep the message brief and polite; mention the attachment; end with "Regards" and your name. *(1)*

**30.** (A) (i) `df['Grade'] = ['A', 'B', 'A', 'C']` (ii) `df = df.drop('Class', axis=1)` (or `del df['Class']`) (iii) `df = df.rename(columns={'Marks': 'Score'})` *(1 each)*
(B)
```
p     NaN
q    45.0
r    70.0
s     NaN
dtype: float64
p    20.0
q    35.0
r    50.0
s   -15.0
dtype: float64
```
*(1½ each)* — In S1 + S2 only q (40 + 5) and r (60 + 10) match. With fill_value=0: p = 20 − 0, q = 40 − 5, r = 60 − 10, s = 0 − 15.

**31.** *(1 each)*
(i) `SELECT UPPER(SName) FROM STAFF WHERE Dept = 'IT';` → DIVYA NAIR, EHSAN ALI
(ii) `SELECT SName, MONTHNAME(DOJ) FROM STAFF WHERE YEAR(DOJ) > 2018;` → Bina Das February, Ehsan Ali January, Farah Khan July
(iii) `SELECT SName, ROUND(Salary) FROM STAFF ORDER BY Salary DESC;` → Divya Nair 62001, Ehsan Ali 58750, Arjun Mehta 45251, Chirag Rao 41500, Bina Das 38900, Farah Khan 36000

**32.** (A) *(1 each)*
(i) Bina, Chirag
(ii) 2012, Sunday
(iii) 39000, 36000
(B) *(1 each)*
(i) 11 hta; 9 Ali
(ii) August 5; January 15
(iii) acc

### Section D

**33.**
```python
import matplotlib.pyplot as plt
clubs = ['Coding', 'Music', 'Art', 'Sports', 'Science']
members = [45, 30, 25, 60, 35]
plt.bar(clubs, members, color=['red', 'green', 'blue', 'orange', 'purple'])
plt.title('Club membership')
plt.xlabel('Club')
plt.ylabel('Members')
plt.savefig('clubs.png')
plt.show()
```
*1 import and data, 1 bar with colours, 1 title and labels, 1 savefig (before show).*

**34.** (A) *(1 each)*
(i) `SELECT Dept, AVG(Salary) FROM STAFF GROUP BY Dept;` → Accounts 40625.375, IT 60375.425, Sales 40200.20
(ii) `SELECT Dept, SUM(Salary) FROM STAFF GROUP BY Dept HAVING COUNT(*) > 1;` → Accounts 81250.75, IT 120750.85, Sales 80400.40
(iii) `SELECT S.SName, P.PName FROM STAFF S, PROJECT P WHERE S.SID = P.SID;` → Arjun Mehta Audit, Divya Nair Portal, Ehsan Ali Portal, Bina Das Expo, Divya Nair Cloud, Chirag Rao Expo (Farah Khan has no project)
(iv) `SELECT PName, SUM(Hours) FROM PROJECT GROUP BY PName HAVING SUM(Hours) > 100;` → Audit 120, Portal 350, Expo 140
(B) *(1 each)*
(i) Accounts 45250.75; IT 62000.55; Sales 41500.00
(ii) Portal 350; Expo 140
(iii) Arjun Mehta 120; Divya Nair 200; Ehsan Ali 150
(iv) 3

### Section E

**35.** *(1 each)*
(i) The Lab block, because it has the most computers (70), so most of the network traffic stays within that block.
(ii) Admin–Library (40 m), Library–Lab (60 m) and Library–Hostel (110 m): total 210 m, the shortest way to join all four blocks. (A star layout with the server in the Lab — Lab–Admin 90 m, Lab–Library 60 m, Lab–Hostel 120 m — is also accepted.)
(iii) On the Library–Hostel link (110 m), because Ethernet signals weaken beyond about 100 m (in the star layout, on the Lab–Hostel link of 120 m).
(iv) A switch.
(v) Dynamic, because the content shown differs for each student and must be fetched from a database after login; a static page shows the same content to everyone.

**36.**
(i)
```python
import pandas as pd
names = ['Amit', 'Bela', 'Charu']
Result = pd.DataFrame({'Eng': pd.Series([78, 85, 92], index=names),
                       'Maths': pd.Series([88, 67, 95], index=names),
                       'IP': pd.Series([91, 82, 98], index=names)})
```
(ii) `Result['Total'] = Result['Eng'] + Result['Maths'] + Result['IP']` → Amit 257, Bela 234, Charu 285
(iii) `print(Result[Result['IP'] > 85])` → rows Amit and Charu
(iv) `Result.loc['Dev'] = [70, 75, 80, 225]`

**37.** (A) *(1 each)*
(i) `CREATE TABLE BOOK (BookId CHAR(5) PRIMARY KEY, Title VARCHAR(40) NOT NULL, Author VARCHAR(30), Price DECIMAL(7,2), Qty INT);`
(ii) `INSERT INTO BOOK VALUES ('B0001', 'Data Stories', 'R. Iyer', 450.00, 12);`
(iii) `UPDATE BOOK SET Price = Price * 1.10;`
(iv) `DELETE FROM BOOK WHERE Qty = 0;`
(v) `ALTER TABLE BOOK ADD Publisher VARCHAR(30);`
(B) *(1 each)*
(i) `SELECT IName, ROUND(Price, 1) FROM ITEM WHERE Price > 1000;` → Monitor 7499.0, Webcam 1899.8, Speaker 1250.3
(ii) `SELECT IName FROM ITEM WHERE IName LIKE 'M%';` → Mouse, Monitor
(iii) `SELECT IName FROM ITEM WHERE Qty BETWEEN 10 AND 30;` → Keyboard, Monitor, Speaker
(iv) `SELECT Company, SUM(Price * Qty) FROM ITEM GROUP BY Company;` → Sonic 25005.00, Vista 89988.00, Zenith 43234.45
(v) `SELECT UPPER(LEFT(IName, 3)) FROM ITEM;` → KEY, MOU, MON, WEB, SPE

### Unit-wise marks

| Unit | Questions | Marks |
|---|---|---|
| 1. Data handling using Pandas and data visualisation | 1, 4, 8, 12, 15, 16, 18, 19, 20, 22, 28, 30, 33, 36 | 25 |
| 2. Database query using SQL | 2, 6, 9, 11, 14, 17, 26, 27, 31, 32, 34, 37 | 25 |
| 3. Introduction to computer networks | 5, 10, 21, 24, 35 | 10 |
| 4. Societal impacts | 3, 7, 13, 23, 25, 29 | 10 |
