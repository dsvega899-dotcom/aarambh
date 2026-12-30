---
title: Querying and SQL Functions
chapter: 1
summary: Revision of Class XI SQL, then single-row functions (math, string, date), aggregate functions, GROUP BY with HAVING, ORDER BY, set operations, Cartesian product and equi-join — every NCERT example, activity and exercise solved on the CARSHOWROOM database.
---
## Chapter coverage

- ✅ CBSE revision block · database concepts and Class XI SQL (DDL, DML, constraints, SELECT with WHERE, IN, BETWEEN, LIKE, IS NULL, ORDER BY, DISTINCT, aliases)
- ✅ 1.1 Introduction · the CARSHOWROOM database (INVENTORY, CUSTOMER, SALE, EMPLOYEE)
- ✅ 1.2 Functions in SQL · single-row vs multiple-row functions
- ✅ 1.2.1 Single row functions · (A) numeric: POWER, ROUND, MOD · Example 1.1 (GST and EMI) · Example 1.2 (commission) · Activity 1.1
- ✅ (B) string functions: UCASE/UPPER, LCASE/LOWER, MID/SUBSTRING/SUBSTR, LENGTH, LEFT, RIGHT, INSTR, LTRIM, RTRIM, TRIM · Example 1.3 · Activities 1.2 and 1.3
- ✅ (C) date and time functions: NOW, DATE, MONTH, MONTHNAME, YEAR, DAY, DAYNAME · Example 1.4 · Activity 1.4 · Think and Reflect
- ✅ 1.2.2 Aggregate functions · Table 1.8 (single-row vs aggregate) · Table 1.9 (MAX, MIN, AVG, SUM, COUNT, COUNT(*)) · Example 1.5 · Activity 1.5
- ✅ 1.3 GROUP BY in SQL · HAVING · Example 1.6 · Activity 1.6
- ✅ 1.4 Operations on relations · 1.4.1 UNION · 1.4.2 INTERSECT · 1.4.3 MINUS · 1.4.4 Cartesian product
- ✅ 1.5 Using two relations in a query · 1.5.1 Cartesian product in SQL (Example 1.7) · 1.5.2 JOIN (WHERE, JOIN … ON, NATURAL JOIN)
- ✅ CBSE-style "write the query / write the output" practice
- ✅ NCERT exercise solutions (Q1 to Q5, every part)

> **CBSE 2026-27:** This chapter is Unit 2, *Database Query using SQL*, worth **25 of the 70 theory marks**, and SQL is also 7 marks of the practical exam plus at least 15 queries in the practical file. The syllabus asks for a revision of Class XI SQL; the math functions POWER(), ROUND(), MOD(); the text functions UCASE()/UPPER(), LCASE()/LOWER(), MID()/SUBSTRING()/SUBSTR(), LENGTH(), LEFT(), RIGHT(), INSTR(), LTRIM(), RTRIM(), TRIM(); the date functions NOW(), DATE(), MONTH(), MONTHNAME(), YEAR(), DAY(), DAYNAME(); the aggregate functions MAX(), MIN(), AVG(), SUM(), COUNT() and COUNT(*); GROUP BY, HAVING and ORDER BY; and an equi-join of two tables. In the 2026-27 sample paper SQL appears in every section: one-mark MCQs on functions and clauses, two- and three-mark "write the query" and "write the output" questions, a four-mark GROUP BY/HAVING/join question, and a five-mark DDL + DML question.

## Revision: database concepts and Class XI SQL

The Class XII syllabus begins with "revision of database concepts and SQL commands covered in Class XI". Board papers test these directly (DML vs DDL, BETWEEN, IS NOT NULL, ALTER TABLE …), so revise them first.

### Database terms you must know

| Term | Meaning | Example (STUDENT table) |
|---|---|---|
| Database | An organised collection of related data | the SCHOOL database |
| DBMS | Software to create, store, change and query databases | MySQL, Oracle, PostgreSQL |
| RDBMS | A DBMS that stores data in related tables (relations) | MySQL, Oracle, MS SQL Server |
| Relation | A table of rows and columns | STUDENT |
| Attribute | A column | RollNo, Name |
| Tuple | A row (one record) | (1, 'Anu', 12) |
| Domain | Set of allowed values of an attribute | Class ∈ {9, 10, 11, 12} |
| Degree | Number of attributes (columns) | 3 |
| Cardinality | Number of tuples (rows) | 40 |
| Primary key | Attribute(s) that uniquely identify each row; never NULL, never repeated | RollNo |
| Candidate key | Every attribute set that could be the primary key | RollNo, AadhaarNo |
| Alternate key | A candidate key not chosen as primary key | AadhaarNo |
| Foreign key | An attribute that refers to the primary key of another (or the same) table | StCode in STUDENT referring to STREAM |

### Categories of SQL commands

- **DDL (Data Definition Language)** — defines or changes the structure: `CREATE`, `ALTER`, `DROP`.
- **DML (Data Manipulation Language)** — changes the data: `INSERT`, `UPDATE`, `DELETE` (and `SELECT` is often grouped here too as a query command; NCERT Class XI calls SELECT the data query command).
- Rule of thumb for MCQs: if the command works on **rows**, it is DML; if it works on the **table/database itself**, it is DDL. `DELETE` removes rows (DML); `DROP TABLE` removes the whole table (DDL).

### Data types and constraints (MySQL)

| Data type | Use | Note |
|---|---|---|
| `CHAR(n)` | fixed-length text up to n characters (0–255) | shorter values are padded with spaces |
| `VARCHAR(n)` | variable-length text up to n characters | stores only the characters used |
| `INT` | whole numbers | 4 bytes |
| `FLOAT` | numbers with decimals | |
| `DECIMAL(p,s)` / `NUMERIC(p,s)` | exact decimals: p digits in all, s after the point | `NUMERIC(7,2)` holds up to 99999.99 |
| `DATE` | a date written `'YYYY-MM-DD'` | `'2026-12-30'` |

| Constraint | Effect |
|---|---|
| `NOT NULL` | the column must always have a value |
| `UNIQUE` | no two rows may have the same value (NULLs allowed) |
| `DEFAULT` | value used when none is given |
| `PRIMARY KEY` | NOT NULL + UNIQUE; one per table |
| `FOREIGN KEY … REFERENCES` | value must exist in the referenced primary key |

### Core statements (with the CARSHOWROOM style)

```sql
CREATE DATABASE CARSHOWROOM;          -- DDL
USE CARSHOWROOM;
SHOW TABLES;
CREATE TABLE CUSTOMER (
    CustId   CHAR(5) PRIMARY KEY,
    CustName VARCHAR(25) NOT NULL,
    CustAdd  VARCHAR(50),
    Phone    CHAR(10),
    Email    VARCHAR(30) UNIQUE );
DESCRIBE CUSTOMER;                     -- or DESC CUSTOMER
ALTER TABLE CUSTOMER ADD City VARCHAR(20);          -- add a column
ALTER TABLE CUSTOMER MODIFY CustAdd VARCHAR(60);    -- change its type
ALTER TABLE CUSTOMER DROP City;                     -- remove a column
INSERT INTO CUSTOMER VALUES ('C0005','Ravi','Sector 9, Dwarka','9811111111','ravi@mail.com');
UPDATE CUSTOMER SET Phone = '9822222222' WHERE CustId = 'C0005';
DELETE FROM CUSTOMER WHERE CustId = 'C0005';
DROP TABLE CUSTOMER;                   -- removes data AND structure
```

### SELECT, the clauses and the operators

```sql
SELECT [DISTINCT] column_list | *
FROM   table
[WHERE  row_condition]
[GROUP BY column] [HAVING group_condition]
[ORDER BY column [ASC|DESC]];
```

- Arithmetic operators `+ - * / %`, relational `= <> != < > <= >=`, logical `AND OR NOT`.
- **Alias:** `SELECT EmpName AS "Employee", Salary*12 AS "Annual" FROM EMPLOYEE;`
- **DISTINCT** removes duplicate values from the result: `SELECT DISTINCT Designation FROM EMPLOYEE;`
- **IN** — matches any value in a list: `WHERE PaymentMode IN ('Online','Cheque')`.
- **BETWEEN a AND b** — a range that **includes both ends**: `WHERE Salary BETWEEN 25000 AND 30000` keeps 25000 and 30000 too.
- **LIKE** with wildcards: `%` = any number of characters (including none), `_` = exactly one character. `WHERE CustName LIKE 'G%'` (starts with G); `LIKE '%a'` (ends with a); `LIKE '_a%'` (second letter a).
- **NULL** means "unknown/missing". Test it with `IS NULL` / `IS NOT NULL`, never with `= NULL`.
- **ORDER BY** sorts the output; `ASC` is the default and `DESC` sorts in descending order. Several keys are allowed: `ORDER BY Designation, Salary DESC`.
- SQL keywords are not case-sensitive (`select` = `SELECT`); text values in quotes are compared without case in MySQL's default settings.

## 1.1 Introduction

In Class XI we learnt to create a database and to insert, update, delete and select data. This chapter goes further: we use **built-in functions** to compute values from the data (prices with tax, the month in which someone joined, the email user name), **group** rows to get totals and counts, and fetch data that is spread over **two tables**.

All the examples use the **CARSHOWROOM** database of a car dealer. It has four relations:

**Table 1.1 INVENTORY** — cars in stock

| CarId | CarName | Price | Model | YearManufacture | FuelType |
|---|---|---|---|---|---|
| D001 | Car 1 | 582613.00 | LXI | 2017 | Petrol |
| D002 | Car 1 | 673112.00 | VXI | 2018 | Petrol |
| B001 | Car 2 | 567031.00 | Sigma 1.2 | 2019 | Petrol |
| B002 | Car 2 | 647858.00 | Delta 1.2 | 2018 | Petrol |
| E001 | Car 3 | 355205.00 | 5 STR STD | 2017 | CNG |
| E002 | Car 3 | 654914.00 | CARE | 2018 | CNG |
| S001 | Car 4 | 514000.00 | LXI | 2017 | Petrol |
| S002 | Car 4 | 614000.00 | VXI | 2018 | Petrol |

**Table 1.2 CUSTOMER**

| CustId | CustName | CustAdd | Phone | Email |
|---|---|---|---|---|
| C0001 | Amit Saha | L-10, Pitampura | 4564587857 | amitsaha2@mail.com |
| C0002 | Rehnuma | J-12, SAKET | 5527688761 | rehnuma@hotmail.com |
| C0003 | Charvi Nayyar | 10/9, FF, Rohini | 6811635425 | charvi123@yahoo.com |
| C0004 | Gurpreet | A-10/2, SF, Mayur Vihar | 3511056125 | gursingh@yahoo.com |

**Table 1.3 SALE** — cars sold (CarId, CustId and EmpID are foreign keys)

| InvoiceNo | CarId | CustId | SaleDate | PaymentMode | EmpID | SalePrice |
|---|---|---|---|---|---|---|
| I00001 | D001 | C0001 | 2019-01-24 | Credit Card | E004 | 613247.00 |
| I00002 | S001 | C0002 | 2018-12-12 | Online | E001 | 590321.00 |
| I00003 | S002 | C0004 | 2019-01-25 | Cheque | E010 | 604000.00 |
| I00004 | D002 | C0001 | 2018-10-15 | Bank Finance | E007 | 659982.00 |
| I00005 | E001 | C0003 | 2018-12-20 | Credit Card | E002 | 369310.00 |
| I00006 | S002 | C0002 | 2019-01-30 | Bank Finance | E007 | 620214.00 |

**Table 1.4 EMPLOYEE**

| EmpId | EmpName | DOB | DOJ | Designation | Salary |
|---|---|---|---|---|---|
| E001 | Rushi | 1994-07-10 | 2017-12-12 | Salesman | 25550 |
| E002 | Sanjay | 1990-03-12 | 2016-06-05 | Salesman | 33100 |
| E003 | Zohar | 1975-08-30 | 1999-01-08 | Peon | 20000 |
| E004 | Arpit | 1989-06-06 | 2010-12-02 | Salesman | 39100 |
| E006 | Sanjucta | 1985-11-03 | 2012-07-01 | Receptionist | 27350 |
| E007 | Mayank | 1993-04-03 | 2017-01-01 | Salesman | 27352 |
| E010 | Rajkumar | 1987-02-26 | 2013-10-23 | Salesman | 31111 |

Keys: INVENTORY(CarId), CUSTOMER(CustId), SALE(InvoiceNo), EMPLOYEE(EmpId) are the primary keys. In SALE, CarId → INVENTORY, CustId → CUSTOMER and EmpID → EMPLOYEE are foreign keys. (The same car model can be sold more than once — S002 appears in two invoices — because INVENTORY lists models in stock.)

## 1.2 Functions in SQL

A **function** is a named, ready-made operation that takes zero or more values (arguments) and **returns a value**. We already used one kind in Class XI — `COUNT()`. MySQL functions fall into two families:

![Single-row functions work on each row separately; aggregate functions take a whole column or group and return one value](diagrams/c12-informatics-practices/ch01-sql-functions.svg)

1. **Single-row (scalar) functions** — applied to each row separately, so they give **one output per row**. Example: `UPPER(CustName)` gives four results for four customers.
2. **Multiple-row (aggregate / group) functions** — applied to a set of rows, giving **one output for the whole set**. Example: `SUM(SalePrice)` gives one total.

## 1.2.1 Single row functions

Single-row functions are grouped as **numeric (math)**, **string (text)** and **date and time** functions. They can be used in the SELECT list, in WHERE and in ORDER BY.

### (A) Numeric functions

| Function | What it returns | Example | Output |
|---|---|---|---|
| `POWER(X, Y)` or `POW(X, Y)` | X raised to the power Y | `SELECT POWER(2,3);` | 8 |
| `ROUND(N, D)` | N rounded to D digits after the decimal point; D = 0 (or omitted) rounds to a whole number; a **negative D rounds to the left** of the point (tens, hundreds …) | `SELECT ROUND(2912.564, 1);` | 2912.6 |
| | | `SELECT ROUND(283.2);` | 283 |
| | | `SELECT ROUND(1456.7, -2);` | 1500 |
| `MOD(A, B)` | remainder when A is divided by B | `SELECT MOD(21, 2);` | 1 |

How ROUND decides: look at the first digit that is dropped — 5 or more rounds up, less than 5 leaves the kept digit as it is. `ROUND(2912.564,1)`: kept digit 5, next digit 6 → 2912.6. `ROUND(342.9234,-1)`: round to tens; the units digit is 2 → 340.

`MOD` is used to test even/odd (`MOD(n,2) = 0` means even), divisibility, and to split an amount into a round part and a remainder, as in the EMI example below.

**Example 1.1 — GST and EMI on INVENTORY.** The showroom adds 12% GST to every car's price and stores the result in a new column FinalPrice, then works out an EMI plan.

(a) Show each car's price with 12% GST added (rounded to one decimal):

```sql
SELECT CarId, Price, ROUND(Price + Price*12/100, 1) AS "Price with GST" FROM INVENTORY;
```

(b) Store it permanently: add a column and fill it.

```sql
ALTER TABLE INVENTORY ADD (FinalPrice NUMERIC(10,1));
UPDATE INVENTORY SET FinalPrice = Price + ROUND(Price*12/100, 1);
```

(c) Calculate an EMI plan: the car is paid in **10 instalments** for the part that is a multiple of ₹10,000, and the remaining amount (less than ₹10,000) is paid in the first instalment.

```sql
SELECT CarId, FinalPrice,
       ROUND((FinalPrice - MOD(FinalPrice,10000))/10, 0) AS "EMI",
       MOD(FinalPrice, 10000) AS "Remaining Amount"
FROM INVENTORY;
```

| CarId | FinalPrice | EMI | Remaining Amount |
|---|---|---|---|
| D001 | 652526.6 | 65000 | 2526.6 |
| D002 | 753885.4 | 75000 | 3885.4 |
| B001 | 635074.7 | 63000 | 5074.7 |
| B002 | 725601.0 | 72000 | 5601.0 |
| E001 | 397829.6 | 39000 | 7829.6 |
| E002 | 733503.7 | 73000 | 3503.7 |
| S001 | 575680.0 | 57000 | 5680.0 |
| S002 | 687680.0 | 68000 | 7680.0 |

Check one row: D001 → 12% of 582613 = 69913.56, rounded to 69913.6, so FinalPrice = 652526.6. MOD(652526.6, 10000) = 2526.6; (652526.6 − 2526.6)/10 = 65000.

**Example 1.2 — salesman commission on SALE.** Each salesman gets 12% of the sale price as commission.

```sql
ALTER TABLE SALE ADD (Commission NUMERIC(7,2));
UPDATE SALE SET Commission = 12/100 * SalePrice;
SELECT InvoiceNo, SalePrice, Commission FROM SALE WHERE Commission > 73000;
SELECT InvoiceNo, SalePrice, ROUND(Commission, 0) FROM SALE;
```

| InvoiceNo | SalePrice | Commission | ROUND(Commission,0) |
|---|---|---|---|
| I00001 | 613247.00 | 73589.64 | 73590 |
| I00002 | 590321.00 | 70838.52 | 70839 |
| I00003 | 604000.00 | 72480.00 | 72480 |
| I00004 | 659982.00 | 79197.84 | 79198 |
| I00005 | 369310.00 | 44317.20 | 44317 |
| I00006 | 620214.00 | 74425.68 | 74426 |

The query with `WHERE Commission > 73000` returns I00001, I00004 and I00006.

**Activity 1.1 (answered)**

(a) Invoice number with the commission rounded to a whole number: `SELECT InvoiceNo, ROUND(Commission,0) FROM SALE;` (output: the last column of the table above).
(b) Details of sales paid by credit card: `SELECT * FROM SALE WHERE PaymentMode = 'Credit Card';` → I00001 and I00005.

### (B) String functions

Text values are written in quotes. Positions in MySQL strings **start at 1**, not 0 (unlike Python).

| Function | Returns | Example | Output |
|---|---|---|---|
| `UCASE(s)` / `UPPER(s)` | s in capitals | `UPPER('Informatics')` | INFORMATICS |
| `LCASE(s)` / `LOWER(s)` | s in small letters | `LOWER('Informatics')` | informatics |
| `MID(s, pos, n)` / `SUBSTRING(s, pos, n)` / `SUBSTR(s, pos, n)` | n characters starting at position pos; without n, everything to the end | `MID('Informatics', 3, 4)` | form |
| | | `SUBSTR('Informatics', 7)` | atics |
| | negative pos counts from the end | `SUBSTR('Informatics', -3, 2)` | ic |
| `LENGTH(s)` | number of characters (spaces count) | `LENGTH('Informatics')` | 11 |
| `LEFT(s, n)` | first n characters | `LEFT('Informatics', 3)` | Inf |
| `RIGHT(s, n)` | last n characters | `RIGHT('Informatics', 4)` | tics |
| `INSTR(s, sub)` | position of the **first** occurrence of sub in s; **0 if absent** | `INSTR('Informatics', 'ma')` | 6 |
| `LTRIM(s)` | s without leading (left) spaces | `LTRIM('  DELHI  ')` | 'DELHI  ' |
| `RTRIM(s)` | s without trailing (right) spaces | `RTRIM('  DELHI  ')` | '  DELHI' |
| `TRIM(s)` | s without leading and trailing spaces (inner spaces stay) | `TRIM('  New Delhi  ')` | 'New Delhi' |

Position check for INSTR: I-1 n-2 f-3 o-4 r-5 **m-6** a-7 → 'ma' starts at 6.

`TRIM` can also remove other characters: `TRIM(LEADING 'x' FROM 'xxabc')` → abc; `TRIM(TRAILING '.com' FROM 'abc.com')` → abc; `TRIM(BOTH '*' FROM '**hi**')` → hi.

**Example 1.3 — CUSTOMER.**

(a) Customer names in lower case and emails in upper case:

```sql
SELECT LOWER(CustName), UPPER(Email) FROM CUSTOMER;
```

| LOWER(CustName) | UPPER(Email) |
|---|---|
| amit saha | AMITSAHA2@MAIL.COM |
| rehnuma | REHNUMA@HOTMAIL.COM |
| charvi nayyar | CHARVI123@YAHOO.COM |
| gurpreet | GURSINGH@YAHOO.COM |

(b) Length of each email and the part before "@" (the user name). INSTR finds the position of "@"; LEFT takes everything before it:

```sql
SELECT LENGTH(Email), LEFT(Email, INSTR(Email, "@") - 1) FROM CUSTOMER;
```

| LENGTH(Email) | LEFT(Email, INSTR(Email,"@")-1) |
|---|---|
| 18 | amitsaha2 |
| 19 | rehnuma |
| 19 | charvi123 |
| 18 | gursingh |

(c) The domain of each email (the part after "@" and before ".com"): `SELECT MID(Email, INSTR(Email,'@')+1, LENGTH(Email)-INSTR(Email,'@')-4) FROM CUSTOMER;` → mail, hotmail, yahoo, yahoo.

**Activity 1.2 (answered)**

1. Display CarMake (CarName) in capitals for cars whose name starts with "C": `SELECT UPPER(CarName) FROM INVENTORY WHERE CarName LIKE 'C%';` (all eight rows here, since every name is "Car n").
2. Display the Model from the 3rd character onwards for models longer than 4 characters: `SELECT SUBSTR(Model, 3) FROM INVENTORY WHERE LENGTH(Model) > 4;` → gma 1.2, lta 1.2, STR STD.
3. Show the part of each email before a given character, e.g. before the dot of ".com": `SELECT LEFT(Email, INSTR(Email,'.')-1) FROM CUSTOMER;` → amitsaha2@mail, rehnuma@hotmail, charvi123@yahoo, gursingh@yahoo.

**Activity 1.3 (answered)**

1. Last two characters of each EmpId: `SELECT RIGHT(EmpId, 2) FROM EMPLOYEE;` → 01, 02, 03, 04, 06, 07, 10.
2. Position of "e" in each Designation: `SELECT Designation, INSTR(Designation, 'e') FROM EMPLOYEE;` → Salesman 4, Peon 2, Receptionist 2.
3. The four-digit area code (3rd to 6th digit) of the phone of the customer living in Rohini: `SELECT MID(Phone, 3, 4) FROM CUSTOMER WHERE CustAdd LIKE '%Rohini%';` → 1163.
4. Email IDs without ".com": `SELECT TRIM(TRAILING '.com' FROM Email) FROM CUSTOMER;` → amitsaha2@mail, rehnuma@hotmail, charvi123@yahoo, gursingh@yahoo.
5. Customers using Yahoo mail: `SELECT CustName FROM CUSTOMER WHERE Email LIKE '%yahoo%';` → Charvi Nayyar, Gurpreet.

### (C) Date and time functions

MySQL stores dates as `'YYYY-MM-DD'`. Date functions extract parts of a date or give the current date/time.

| Function | Returns | Example | Output |
|---|---|---|---|
| `NOW()` | current date **and** time | `SELECT NOW();` | e.g. 2026-12-30 09:45:12 |
| `DATE(dt)` | only the date part of a date-time | `SELECT DATE(NOW());` | 2026-12-30 |
| `MONTH(d)` | month number 1–12 | `MONTH('2003-11-28')` | 11 |
| `MONTHNAME(d)` | month name | `MONTHNAME('2003-11-28')` | November |
| `YEAR(d)` | year | `YEAR('2003-10-03')` | 2003 |
| `DAY(d)` | day of the month 1–31 | `DAY('2003-03-24')` | 24 |
| `DAYNAME(d)` | name of the weekday | `DAYNAME('2019-07-11')` | Thursday |

(`CURDATE()` gives today's date and `SYSDATE()` the time the function itself runs — useful to know, but not in the syllabus.)

**Example 1.4 — EMPLOYEE.**

(a) Day, month number and year of joining of all employees:

```sql
SELECT DAY(DOJ), MONTH(DOJ), YEAR(DOJ) FROM EMPLOYEE;
```

| DAY(DOJ) | MONTH(DOJ) | YEAR(DOJ) |
|---|---|---|
| 12 | 12 | 2017 |
| 5 | 6 | 2016 |
| 8 | 1 | 1999 |
| 2 | 12 | 2010 |
| 1 | 7 | 2012 |
| 1 | 1 | 2017 |
| 23 | 10 | 2013 |

(b) Day name, day, month name and year of joining for employees who did **not** join on a Sunday:

```sql
SELECT DAYNAME(DOJ), DAY(DOJ), MONTHNAME(DOJ), YEAR(DOJ)
FROM EMPLOYEE WHERE DAYNAME(DOJ) != 'Sunday';
```

| DAYNAME(DOJ) | DAY(DOJ) | MONTHNAME(DOJ) | YEAR(DOJ) |
|---|---|---|---|
| Tuesday | 12 | December | 2017 |
| Friday | 8 | January | 1999 |
| Thursday | 2 | December | 2010 |
| Wednesday | 23 | October | 2013 |

Sanjay (5 June 2016), Sanjucta (1 July 2012) and Mayank (1 January 2017) joined on Sundays, so they are left out.

**Activity 1.4 (answered)**

1. Day of birth of employees earning more than 25000: `SELECT EmpName, DAY(DOB), DAYNAME(DOB) FROM EMPLOYEE WHERE Salary > 25000;` → Rushi 10 Sunday, Sanjay 12 Monday, Arpit 6 Tuesday, Sanjucta 3 Sunday, Mayank 3 Saturday, Rajkumar 26 Thursday.
2. Joining date as "Day, DD Month YYYY" for non-Sunday joiners: `SELECT CONCAT(DAYNAME(DOJ), ', ', DAY(DOJ), ' ', MONTHNAME(DOJ), ' ', YEAR(DOJ)) FROM EMPLOYEE WHERE DAYNAME(DOJ) <> 'Sunday';` → "Tuesday, 12 December 2017" and so on. (CONCAT joins strings; it is a helper here, not a syllabus function.)

**Think and Reflect — can we use + − * / on dates?** Not safely. `'2019-01-24' + 1` treats the date as a number or text and gives a meaningless result such as 20190125 or 2020. MySQL has dedicated functions for date arithmetic — `DATEDIFF(d1, d2)` gives the number of days between two dates and `DATE_ADD(d, INTERVAL 10 DAY)` adds days — and simple comparisons such as `SaleDate < '2019-01-01'` do work. For the exam, remember that dates are compared, not added, with ordinary operators.

## 1.2.2 Aggregate functions

Aggregate (multiple-row) functions work on **a whole column or group of rows** and return **one value**.

**Table 1.8 — single-row vs aggregate functions**

| Single-row functions | Aggregate (multiple-row) functions |
|---|---|
| Work on one row at a time | Work on a group of rows |
| Return one result per row | Return one result per group |
| Can be used in SELECT, WHERE and ORDER BY | Used in SELECT, and in HAVING to test groups — **not in WHERE** |
| Examples: math, string and date functions | Examples: MAX, MIN, AVG, SUM, COUNT |

**Table 1.9 — the aggregate functions** (examples on INVENTORY)

| Function | Returns | Example | Output |
|---|---|---|---|
| `MAX(col)` | largest value (numbers, text or dates) | `SELECT MAX(Price) FROM INVENTORY;` | 673112.00 |
| `MIN(col)` | smallest value | `SELECT MIN(Price) FROM INVENTORY;` | 355205.00 |
| `AVG(col)` | average of non-NULL numbers | `SELECT AVG(Price) FROM INVENTORY;` | 576091.625 |
| `SUM(col)` | total of non-NULL numbers | `SELECT SUM(Price) FROM INVENTORY;` | 4608733.00 |
| `COUNT(col)` | number of **non-NULL** values in the column | `SELECT COUNT(Model) FROM INVENTORY;` | 8 |
| `COUNT(*)` | number of **rows**, NULLs included | `SELECT COUNT(*) FROM INVENTORY;` | 8 |

Sum check: 582613 + 673112 + 567031 + 647858 + 355205 + 654914 + 514000 + 614000 = 4,608,733; ÷ 8 = 576,091.625.

Important rules:

- AVG and SUM work only on numbers; MAX, MIN and COUNT also work on text and dates (MAX of names gives the alphabetically last one).
- All aggregate functions **ignore NULLs**, except `COUNT(*)`. If a column has values 10, NULL, 20 then `COUNT(col)` = 2, `COUNT(*)` = 3, `AVG(col)` = 15 (not 10).
- `COUNT(DISTINCT col)` counts different values only.

**Example 1.5.**

(a) How many VXI cars are in stock? `SELECT COUNT(*) FROM INVENTORY WHERE Model = 'VXI';` → 2.
(b) How many different models? `SELECT COUNT(DISTINCT Model) FROM INVENTORY;` → 6 (LXI, VXI, Sigma 1.2, Delta 1.2, 5 STR STD, CARE).

**Activity 1.5 (answered)**

1. Total sale price of all cars bought by customer C0001: `SELECT SUM(SalePrice) FROM SALE WHERE CustId = 'C0001';` → 613247 + 659982 = **1273229.00**.
2. Maximum and minimum commission: `SELECT MAX(Commission), MIN(Commission) FROM SALE;` → **79197.84** and **44317.20**.
3. Average price of LXI cars: `SELECT AVG(Price) FROM INVENTORY WHERE Model = 'LXI';` → (582613 + 514000)/2 = **548306.50**.

## 1.3 GROUP BY in SQL

Often we want a total or count **for each category** — cars per customer, sales per salesman. `GROUP BY column` collects rows with the same value of that column into one group; an aggregate function in the SELECT list is then computed **once per group**.

![GROUP BY splits the SALE rows into one group per CustId and COUNT(*) gives one number per group; HAVING keeps only groups that pass its condition](diagrams/c12-informatics-practices/ch01-group-by.svg)

**HAVING** puts a condition on the **groups** (after grouping), just as WHERE puts a condition on **rows** (before grouping). An aggregate function can appear in HAVING but not in WHERE.

Order in which MySQL processes a query: FROM → WHERE (filter rows) → GROUP BY (form groups) → HAVING (filter groups) → SELECT (compute output) → ORDER BY (sort).

Rule for the SELECT list with GROUP BY: write only the grouping column(s) and aggregate functions. Writing another column (say CustName while grouping by CustId) gives an arbitrary value or, in strict mode, an error.

**Example 1.6 — SALE.**

(a) Number of cars bought by each customer:

```sql
SELECT CustId, COUNT(*) "Number of Cars" FROM SALE GROUP BY CustId;
```

| CustId | Number of Cars |
|---|---|
| C0001 | 2 |
| C0002 | 2 |
| C0003 | 1 |
| C0004 | 1 |

(b) Customers who bought more than one car:

```sql
SELECT CustId, COUNT(*) FROM SALE GROUP BY CustId HAVING COUNT(*) > 1;
```

| CustId | COUNT(*) |
|---|---|
| C0001 | 2 |
| C0002 | 2 |

(c) GROUP BY with ORDER BY — number of sales per payment mode, most-used first:

```sql
SELECT PaymentMode, COUNT(*) FROM SALE GROUP BY PaymentMode ORDER BY COUNT(*) DESC;
```

gives Credit Card 2 and Bank Finance 2 (in either order, since they tie), then Online 1 and Cheque 1.

**Activity 1.6 (answered)**

1. Number of cars sold by each employee: `SELECT EmpID, COUNT(*) FROM SALE GROUP BY EmpID;` → E001 1, E002 1, E004 1, E007 2, E010 1.
2. Maximum sale made by each employee: `SELECT EmpID, MAX(SalePrice) FROM SALE GROUP BY EmpID;` → E001 590321, E002 369310, E004 613247, E007 659982, E010 604000.
3. Number of payments in each payment mode: `SELECT PaymentMode, COUNT(*) FROM SALE GROUP BY PaymentMode;` → Bank Finance 2, Cheque 1, Credit Card 2, Online 1.
4. Payment modes used more than once: `SELECT PaymentMode, COUNT(*) FROM SALE GROUP BY PaymentMode HAVING COUNT(*) > 1;` → Bank Finance 2, Credit Card 2.

### WHERE and HAVING together

```sql
SELECT EmpID, SUM(SalePrice) FROM SALE
WHERE SaleDate >= '2019-01-01'
GROUP BY EmpID
HAVING SUM(SalePrice) > 600000;
```

WHERE first keeps only 2019 sales (I00001, I00003, I00006); grouping gives E004 613247, E010 604000, E007 620214; all three exceed 600000, so all three are shown.

## 1.4 Operations on relations

Relations are sets of tuples, so set operations can be applied to them. **Union, intersection and set difference** need the two relations to be **union-compatible**: the same number of attributes, with matching domains (data types) in the same order. Cartesian product has no such condition.

Example relations — students in the dance and music clubs:

**DANCE**

| SNo | Name | Class |
|---|---|---|
| 1 | Aastha | 7A |
| 2 | Mahira | 6A |
| 3 | Mohit | 7B |
| 4 | Sanjay | 7A |

**MUSIC**

| SNo | Name | Class |
|---|---|---|
| 1 | Mehak | 8A |
| 2 | Mahira | 6A |
| 3 | Lavanya | 7A |
| 4 | Sanjay | 7A |
| 5 | Abhay | 8A |

![Union, intersection and difference of the DANCE and MUSIC relations shown as overlapping sets](diagrams/c12-informatics-practices/ch01-set-operations.svg)

### 1.4.1 UNION (∪)

DANCE ∪ MUSIC has every tuple that is in DANCE **or** MUSIC or both; a tuple in both appears **once**. Result: 7 tuples — (1, Aastha, 7A), (2, Mahira, 6A), (3, Mohit, 7B), (4, Sanjay, 7A), (1, Mehak, 8A), (3, Lavanya, 7A), (5, Abhay, 8A).

```sql
SELECT * FROM DANCE UNION SELECT * FROM MUSIC;      -- UNION ALL keeps duplicates
```

### 1.4.2 INTERSECT (∩)

DANCE ∩ MUSIC has tuples present in **both**: (2, Mahira, 6A) and (4, Sanjay, 7A) — students in both clubs.

### 1.4.3 MINUS / set difference (−)

DANCE − MUSIC has tuples in DANCE but **not** in MUSIC: (1, Aastha, 7A) and (3, Mohit, 7B) — dance-only students. Note MUSIC − DANCE is different: Mehak, Lavanya, Abhay.

> MySQL note: NCERT says MySQL supports UNION but not INTERSECT and MINUS. Newer MySQL (8.0.31 and later) has `INTERSECT` and `EXCEPT` (its name for MINUS); Oracle uses `MINUS`. Board questions test the **result** of these operations, not the MySQL keyword.

### 1.4.4 Cartesian product (×)

The Cartesian product pairs **every** tuple of the first relation with **every** tuple of the second, whatever the values.

- **Degree** of the result = degree(A) + degree(B)
- **Cardinality** of the result = cardinality(A) × cardinality(B)

DANCE × MUSIC: degree 3 + 3 = **6**, cardinality 4 × 5 = **20**. Most of these 20 rows are meaningless pairings (Aastha with Mehak), which is why we filter them with a condition — that filtered product is a join.

## 1.5 Using two relations in a query

### 1.5.1 Cartesian product on two tables

Listing two tables in FROM, separated by a comma, gives their Cartesian product.

**Example 1.7**

(a) `SELECT * FROM DANCE, MUSIC;` → 20 rows, 6 columns.

(b) Students in both clubs, using the product with a condition. Both tables have a column called Name, so we must say which table we mean — a **table alias** (D, M) keeps it short:

```sql
SELECT * FROM DANCE D, MUSIC M WHERE D.Name = M.Name;
```

| SNo | Name | Class | SNo | Name | Class |
|---|---|---|---|---|---|
| 2 | Mahira | 6A | 2 | Mahira | 6A |
| 4 | Sanjay | 7A | 4 | Sanjay | 7A |

### 1.5.2 JOIN

A **JOIN** combines rows of two tables based on a condition on their related columns — usually the **foreign key of one equals the primary key of the other**. When that condition uses `=`, it is an **equi-join**.

![The UNIFORM and COST tables are joined where UCode matches: four matching pairs survive out of twelve combinations, and Tie has no price so it does not appear](diagrams/c12-informatics-practices/ch01-equi-join.svg)

**UNIFORM** (UCode is the primary key)

| UCode | UName | UColor |
|---|---|---|
| 1 | Shirt | White |
| 2 | Pant | Grey |
| 3 | Tie | Blue |

**COST** (UCode + Size is the primary key; UCode is a foreign key)

| UCode | Size | Price |
|---|---|---|
| 1 | L | 580 |
| 1 | M | 500 |
| 2 | L | 890 |
| 2 | M | 810 |

Three equivalent ways to show UCode, UName, UColor, Size and Price:

(a) Condition in WHERE (equi-join on the Cartesian product):

```sql
SELECT * FROM UNIFORM U, COST C WHERE U.UCode = C.UCode;
```

(b) Explicit JOIN … ON:

```sql
SELECT * FROM UNIFORM U JOIN COST C ON U.UCode = C.UCode;
```

Both give 4 rows and **6 columns** (UCode appears twice):

| UCode | UName | UColor | UCode | Size | Price |
|---|---|---|---|---|---|
| 1 | Shirt | White | 1 | L | 580 |
| 1 | Shirt | White | 1 | M | 500 |
| 2 | Pant | Grey | 2 | L | 890 |
| 2 | Pant | Grey | 2 | M | 810 |

(c) NATURAL JOIN — equates all columns with the same name automatically and shows the common column **once** (5 columns):

```sql
SELECT * FROM UNIFORM NATURAL JOIN COST;
```

| UCode | UName | UColor | Size | Price |
|---|---|---|---|---|
| 1 | Shirt | White | L | 580 |
| 1 | Shirt | White | M | 500 |
| 2 | Pant | Grey | L | 890 |
| 2 | Pant | Grey | M | 810 |

Points to remember:

- In the SELECT list, a column present in both tables must be **qualified**: `U.UCode`, not just `UCode`, or MySQL reports it as ambiguous.
- Joining **N tables** needs at least **N − 1** join conditions.
- Rows without a match (the Tie) do not appear in an equi-join.
- A join query can use WHERE, GROUP BY, HAVING and ORDER BY like any other query.

**Join on the CARSHOWROOM database.** Names of customers with the car they bought and the salesman who sold it:

```sql
SELECT C.CustName, S.CarId, E.EmpName
FROM SALE S, CUSTOMER C, EMPLOYEE E
WHERE S.CustId = C.CustId AND S.EmpID = E.EmpId;     -- 3 tables, 2 join conditions
```

| CustName | CarId | EmpName |
|---|---|---|
| Amit Saha | D001 | Arpit |
| Rehnuma | S001 | Rushi |
| Gurpreet | S002 | Rajkumar |
| Amit Saha | D002 | Mayank |
| Charvi Nayyar | E001 | Sanjay |
| Rehnuma | S002 | Mayank |

Total sales by each salesman's name (join + GROUP BY):

```sql
SELECT E.EmpName, SUM(S.SalePrice) FROM SALE S, EMPLOYEE E
WHERE S.EmpID = E.EmpId GROUP BY E.EmpName;
```

→ Arpit 613247, Rushi 590321, Rajkumar 604000, Mayank 1280196, Sanjay 369310.

## CBSE-style practice: write the queries and outputs

Use these two tables (the board style of a small "two tables" question).

**TEACHER**

| TID | TName | Dept | Salary | DOJ |
|---|---|---|---|---|
| T1 | Anita Rao | CS | 52000 | 2015-04-10 |
| T2 | Dev Kumar | Maths | 48000 | 2018-07-02 |
| T3 | Esha Gill | CS | 61000 | 2012-01-16 |
| T4 | Farid Khan | Physics | 45000 | 2020-08-21 |
| T5 | Gita Iyer | Maths | 57000 | 2016-11-30 |

**CLASSES**

| CID | TID | Section | Periods |
|---|---|---|---|
| C1 | T1 | 12A | 6 |
| C2 | T3 | 12B | 5 |
| C3 | T2 | 11A | 7 |
| C4 | T1 | 11B | 4 |
| C5 | T5 | 12A | 6 |

| # | Query | Output |
|---|---|---|
| 1 | `SELECT UPPER(LEFT(TName,4)) FROM TEACHER WHERE Dept='CS';` | ANIT, ESHA |
| 2 | `SELECT TName, MONTHNAME(DOJ) FROM TEACHER WHERE YEAR(DOJ) > 2016;` | Dev Kumar July; Farid Khan August |
| 3 | `SELECT Dept, AVG(Salary) FROM TEACHER GROUP BY Dept;` | CS 56500; Maths 52500; Physics 45000 |
| 4 | `SELECT Dept, COUNT(*) FROM TEACHER GROUP BY Dept HAVING COUNT(*) > 1;` | CS 2; Maths 2 |
| 5 | `SELECT INSTR(TName,'a'), LENGTH(TName) FROM TEACHER WHERE TID='T4';` | 2, 10 |
| 6 | `SELECT ROUND(Salary/7, -2) FROM TEACHER WHERE TID='T2';` | 6900 (48000/7 = 6857.14…) |
| 7 | `SELECT MOD(Periods, 4) FROM CLASSES WHERE Section='12A';` | 2, 2 |
| 8 | `SELECT T.TName, C.Section FROM TEACHER T, CLASSES C WHERE T.TID = C.TID AND C.Periods > 5;` | Anita Rao 12A; Dev Kumar 11A; Gita Iyer 12A |
| 9 | `SELECT T.TName, SUM(C.Periods) FROM TEACHER T, CLASSES C WHERE T.TID=C.TID GROUP BY T.TName;` | Anita Rao 10; Esha Gill 5; Dev Kumar 7; Gita Iyer 6 |
| 10 | `SELECT DAYNAME(DOJ) FROM TEACHER WHERE TID='T5';` | Wednesday (30 Nov 2016) |
| 11 | `SELECT TName FROM TEACHER WHERE Salary BETWEEN 48000 AND 57000 ORDER BY Salary DESC;` | Gita Iyer, Anita Rao, Dev Kumar |
| 12 | `SELECT MAX(DOJ), MIN(TName) FROM TEACHER;` | 2020-08-21, Anita Rao |

Farid Khan has 10 characters including the space (F-a-r-i-d = 5, space = 1, K-h-a-n = 4); the first "a" is at position 2. Farid Khan (T4) teaches no class, so he never appears in the join results.

## Key terms

- **Single-row function** — returns one value for each row (UPPER, ROUND, MONTH).
- **Aggregate function** — returns one value for a set of rows (SUM, COUNT).
- **GROUP BY** — forms groups of rows with equal values in a column.
- **HAVING** — condition on groups.
- **Union-compatible** — same number of attributes with matching domains.
- **Cartesian product** — all combinations of tuples of two relations.
- **Equi-join** — join with an equality condition on related columns.
- **Natural join** — equi-join on all same-named columns, showing them once.

## Summary / Key points to remember

- Functions return values; single-row functions act per row, aggregate functions per group.
- ROUND with a negative second argument rounds to tens, hundreds…; MOD gives the remainder.
- String positions in MySQL start at 1; INSTR returns 0 when the substring is missing.
- MID, SUBSTRING and SUBSTR are the same function; without a length they go to the end.
- DAYNAME and MONTHNAME return names; DAY, MONTH, YEAR return numbers; NOW returns date and time.
- Aggregates ignore NULL except COUNT(*).
- WHERE filters rows before grouping; HAVING filters groups after grouping; aggregates are not allowed in WHERE.
- Union, intersection and difference need union-compatible relations; Cartesian product degree adds, cardinality multiplies.
- A join is a Cartesian product filtered by a condition; N tables need N − 1 join conditions.

## Common mistakes in the exam

1. Writing `WHERE COUNT(*) > 1` instead of `HAVING COUNT(*) > 1`.
2. Writing `= NULL` instead of `IS NULL`.
3. Counting string positions from 0 (Python habit). In SQL `MID('INDIA',1,1)` is 'I'.
4. Forgetting that BETWEEN includes both end values.
5. Giving `ROUND(342.9234,-1)` as 342.9 — a negative D rounds to the **left** of the point: 340.
6. Using an ambiguous column in a join without the table name or alias.
7. Writing DELETE when the question says "remove the table" (that is DROP TABLE) — or the reverse.
8. Mixing up degree (columns) and cardinality (rows) for a Cartesian product.

## NCERT exercise solutions

### Q1. Answer the following questions.

**(a) Define RDBMS. Name any two RDBMS software.**
A Relational Database Management System is a DBMS that stores data in the form of related tables (relations) of rows and columns, and lets users define, change and query the data with SQL, keeping the links between tables through keys (primary and foreign keys). Examples: MySQL, Oracle, PostgreSQL, Microsoft SQL Server (any two).

**(b) What is the purpose of the following clauses in a SELECT statement? (i) ORDER BY (ii) HAVING**
(i) ORDER BY sorts the rows of the result on one or more columns, in ascending order by default or descending with DESC; e.g. `SELECT * FROM EMPLOYEE ORDER BY Salary DESC;`.
(ii) HAVING applies a condition to the groups formed by GROUP BY, so that only groups satisfying it are shown; it can use aggregate functions; e.g. `SELECT CustId, COUNT(*) FROM SALE GROUP BY CustId HAVING COUNT(*) > 1;`.

**(c) Two differences between single-row and aggregate functions.**
1. A single-row function works on one row at a time and returns one value per row; an aggregate function works on a set of rows and returns one value for the set.
2. Single-row functions can be used in SELECT, WHERE and ORDER BY; aggregate functions are used in SELECT and HAVING, not in WHERE. (Examples: UPPER(), ROUND() vs SUM(), COUNT().)

**(d) What do you understand by Cartesian product on two tables?**
It is the operation that combines every row of the first table with every row of the second, giving all possible pairs. The degree of the result is the sum of the two degrees and its cardinality is the product of the two cardinalities. In SQL it is obtained by listing both tables in FROM: `SELECT * FROM DANCE, MUSIC;` gives 4 × 5 = 20 rows and 3 + 3 = 6 columns.

**(e) Differentiate between the following statements: (i) ALTER and UPDATE (ii) DELETE and DROP**
(i) ALTER TABLE is a DDL command that changes a table's **structure** (add, modify or drop a column or constraint). UPDATE is a DML command that changes **values** in existing rows. `ALTER TABLE SALE ADD Commission NUMERIC(7,2);` vs `UPDATE SALE SET Commission = SalePrice*0.12;`.
(ii) DELETE (DML) removes some or all **rows** but keeps the table structure: `DELETE FROM SALE WHERE InvoiceNo='I00005';`. DROP (DDL) removes the whole table — structure and data — from the database: `DROP TABLE SALE;`.

**(f) Write the name of the functions to perform the following operations:**
(i) Display the day-of-week name from a date — `DAYNAME()`, e.g. `DAYNAME('2026-12-30')` → Wednesday.
(ii) Display a specified number of characters from a particular position of a string — `MID()` / `SUBSTRING()` / `SUBSTR()`, e.g. `MID('Informatics',3,4)` → form.
(iii) Display the name of the month in which you were born — `MONTHNAME()`, e.g. `MONTHNAME('2008-03-14')` → March.
(iv) Display your name in capital letters — `UPPER()` or `UCASE()`.

### Q2. Write the output of the following SQL statements.

| Statement | Output | Working |
|---|---|---|
| (a) `SELECT POW(2,3);` | 8 | 2 × 2 × 2 |
| (b) `SELECT ROUND(123.2345, 2), ROUND(342.9234, -1);` | 123.23, 340 | third decimal 4 < 5; units digit 2 < 5 |
| (c) `SELECT LENGTH("Informatics Practices");` | 21 | 11 + 1 space + 9 |
| (d) `SELECT YEAR("1979/11/26"), MONTH("1979/11/26"), DAY("1979/11/26"), MONTHNAME("1979/11/26");` | 1979, 11, 26, November | MySQL accepts '/' as a date separator |
| (e) `SELECT LEFT("INDIA",3), RIGHT("Computer Science",4);` | IND, ence | last four of "Science" |
| (f) `SELECT MID("Informatics",3,4), SUBSTR("Practices",3);` | form, actices | P-1 r-2 a-3 … to the end |

### Q3. Consider the table Product and answer.

| PCode | PName | UPrice | Manufacturer |
|---|---|---|---|
| P01 | Washing Powder | 120 | Surf |
| P02 | Tooth Paste | 54 | Colgate |
| P03 | Soap | 25 | Lux |
| P04 | Tooth Paste | 65 | Pepsodant |
| P05 | Soap | 38 | Dove |
| P06 | Shampoo | 245 | Dove |

**(a)(i) Create the table with suitable data types and constraints.**

```sql
CREATE TABLE Product (
    PCode        CHAR(3)      PRIMARY KEY,
    PName        VARCHAR(20)  NOT NULL,
    UPrice       DECIMAL(8,2) NOT NULL,
    Manufacturer VARCHAR(20)
);
INSERT INTO Product VALUES ('P01','Washing Powder',120,'Surf'), ('P02','Tooth Paste',54,'Colgate'),
 ('P03','Soap',25,'Lux'), ('P04','Tooth Paste',65,'Pepsodant'), ('P05','Soap',38,'Dove'), ('P06','Shampoo',245,'Dove');
```

**(ii) Identify the primary key.** PCode — it is unique for every product and never empty. (PName repeats: Tooth Paste and Soap occur twice; Manufacturer repeats: Dove.)

**(iii) List PCode, PName and UPrice in descending order of PName, and ascending order of UPrice for equal names.**

```sql
SELECT PCode, PName, UPrice FROM Product ORDER BY PName DESC, UPrice ASC;
```

| PCode | PName | UPrice |
|---|---|---|
| P01 | Washing Powder | 120 |
| P02 | Tooth Paste | 54 |
| P04 | Tooth Paste | 65 |
| P03 | Soap | 25 |
| P05 | Soap | 38 |
| P06 | Shampoo | 245 |

**(iv) Add a new column Discount.** `ALTER TABLE Product ADD Discount DECIMAL(6,2);`

**(v) Discount = 10% of UPrice if UPrice > 100, otherwise 0.**

```sql
UPDATE Product SET Discount = UPrice * 0.10 WHERE UPrice > 100;
UPDATE Product SET Discount = 0 WHERE UPrice <= 100;
```

Result: P01 → 12.00, P06 → 24.50, every other product → 0.

**(vi) Increase the price by 12% for all products made by Dove.**
`UPDATE Product SET UPrice = UPrice * 1.12 WHERE Manufacturer = 'Dove';` → P05 becomes 42.56, P06 becomes 274.40. (Discount of P06 was computed before, so it stays 24.50 unless step (v) is run again.)

**(vii) Display the total number of products of each manufacturer.**
`SELECT Manufacturer, COUNT(*) FROM Product GROUP BY Manufacturer;` → Colgate 1, Dove 2, Lux 1, Pepsodant 1, Surf 1.

**(b) Write the output** (on the table as originally given):

(i) `SELECT PName, AVG(UPrice) FROM Product GROUP BY PName;`

| PName | AVG(UPrice) |
|---|---|
| Washing Powder | 120.00 |
| Tooth Paste | 59.50 |
| Soap | 31.50 |
| Shampoo | 245.00 |

(ii) `SELECT DISTINCT Manufacturer FROM Product;` → Surf, Colgate, Lux, Pepsodant, Dove (five rows; Dove once).

(iii) `SELECT COUNT(DISTINCT PName) FROM Product;` → 4.

(iv) `SELECT PName, MAX(UPrice), MIN(UPrice) FROM Product GROUP BY PName;`

| PName | MAX(UPrice) | MIN(UPrice) |
|---|---|---|
| Washing Powder | 120 | 120 |
| Tooth Paste | 65 | 54 |
| Soap | 38 | 25 |
| Shampoo | 245 | 245 |

(If the queries are run after part (a)(vi), the Dove values change: Soap average 33.78, Soap max 42.56, Shampoo 274.40.)

### Q4. Using the CARSHOWROOM database (INVENTORY)

**(a) Add a new column Discount in the INVENTORY table.**
`ALTER TABLE INVENTORY ADD Discount NUMERIC(10,2);`

**(b) Set appropriate discount values: no discount for LXI; 10% for VXI; 12% for all other models.**

```sql
UPDATE INVENTORY SET Discount = 0 WHERE Model = 'LXI';
UPDATE INVENTORY SET Discount = Price * 0.10 WHERE Model = 'VXI';
UPDATE INVENTORY SET Discount = Price * 0.12 WHERE Model NOT IN ('LXI', 'VXI');
```

| CarId | Model | Price | Discount |
|---|---|---|---|
| D001 | LXI | 582613.00 | 0.00 |
| D002 | VXI | 673112.00 | 67311.20 |
| B001 | Sigma 1.2 | 567031.00 | 68043.72 |
| B002 | Delta 1.2 | 647858.00 | 77742.96 |
| E001 | 5 STR STD | 355205.00 | 42624.60 |
| E002 | CARE | 654914.00 | 78589.68 |
| S001 | LXI | 514000.00 | 0.00 |
| S002 | VXI | 614000.00 | 61400.00 |

**(c) Display the name of the costliest car with fuel type "Petrol".**

```sql
SELECT CarName FROM INVENTORY
WHERE FuelType = 'Petrol' AND Price = (SELECT MAX(Price) FROM INVENTORY WHERE FuelType = 'Petrol');
```

→ Car 1 (D002, ₹673112). A simpler form accepted in class: `SELECT CarName FROM INVENTORY WHERE FuelType='Petrol' ORDER BY Price DESC LIMIT 1;`.

**(d) Calculate the average discount and total discount for Car 4.**
`SELECT AVG(Discount), SUM(Discount) FROM INVENTORY WHERE CarName = 'Car 4';` → average **30700.00**, total **61400.00** (S001 = 0, S002 = 61400).

**(e) List the total number of cars having no discount.**
`SELECT COUNT(*) FROM INVENTORY WHERE Discount = 0;` → **2** (D001, S001). (If "no discount" had been stored as NULL, the condition would be `Discount IS NULL`.)

### Q5. Streams_Of_Students database

Student(AdmNo, Name, StCode) and Stream(StCode, Stream):

| AdmNo | Name | StCode |
|---|---|---|
| 211 | Jay | NULL |
| 241 | Aditya | S03 |
| 290 | Diksha | S01 |
| 333 | Jasqueen | S02 |
| 356 | Vedika | S01 |
| 380 | Ashpreet | S03 |

| StCode | Stream |
|---|---|
| S01 | Science |
| S02 | Commerce |
| S03 | Humanities |

**(a) Create the database.** `CREATE DATABASE Streams_Of_Students; USE Streams_Of_Students;`

**(b) Create the tables with suitable data types and insert the rows.**

```sql
CREATE TABLE Stream (
    StCode CHAR(3) PRIMARY KEY,
    Stream VARCHAR(15) NOT NULL );
CREATE TABLE Student (
    AdmNo  INT PRIMARY KEY,
    Name   VARCHAR(20) NOT NULL,
    StCode CHAR(3),
    FOREIGN KEY (StCode) REFERENCES Stream(StCode) );
INSERT INTO Stream VALUES ('S01','Science'), ('S02','Commerce'), ('S03','Humanities');
INSERT INTO Student VALUES (211,'Jay',NULL), (241,'Aditya','S03'), (290,'Diksha','S01'),
 (333,'Jasqueen','S02'), (356,'Vedika','S01'), (380,'Ashpreet','S03');
```

(Stream is created first because Student's foreign key refers to it.)

**(c) Primary and foreign keys.** Primary key of Student: AdmNo. Primary key of Stream: StCode. Foreign key: StCode in **Student** refers to StCode in Stream. (The textbook's wording places the foreign key in "Stream"; logically it must be in Student, the table that refers to the other.) A foreign key may be NULL, which is why Jay's row is allowed.

**(d) Jay has decided to take Humanities. Write the query.**
`UPDATE Student SET StCode = 'S03' WHERE Name = 'Jay';`

**(e) Names of students whose names end with 'a', in alphabetical order.**
`SELECT Name FROM Student WHERE Name LIKE '%a' ORDER BY Name;` → Aditya, Diksha, Vedika.

**(f) Names of students in Science and Humanities, ordered by name, and by admission number for equal names.**

```sql
SELECT Name FROM Student WHERE StCode IN ('S01', 'S03') ORDER BY Name, AdmNo;
```

→ Aditya, Ashpreet, Diksha, Jay, Vedika (Jay is included because of the update in (d)). Using stream names instead of codes needs a join: `SELECT S.Name FROM Student S, Stream T WHERE S.StCode = T.StCode AND T.Stream IN ('Science','Humanities') ORDER BY S.Name, S.AdmNo;`.

**(g) Streams with more than one student, with the count.**

```sql
SELECT StCode, COUNT(*) FROM Student GROUP BY StCode HAVING COUNT(*) > 1;
```

→ S01 2, S03 3 (after Jay's update; before it S03 had 2 and Jay's NULL formed a group of 1).

**(h) Names of students in descending order of admission number.**
`SELECT Name FROM Student ORDER BY AdmNo DESC;` → Ashpreet, Vedika, Jasqueen, Diksha, Aditya, Jay.

**(i) Cartesian product of Student and Stream, with degree and cardinality.**
`SELECT * FROM Student, Stream;` → degree 3 + 2 = **5**, cardinality 6 × 3 = **18**.

**(j) Add a column TeacherIncharge to Stream and insert values.**

```sql
ALTER TABLE Stream ADD TeacherIncharge VARCHAR(20);
UPDATE Stream SET TeacherIncharge = 'Mr. Verma'  WHERE StCode = 'S01';
UPDATE Stream SET TeacherIncharge = 'Ms. Kapoor' WHERE StCode = 'S02';
UPDATE Stream SET TeacherIncharge = 'Mr. Nair'   WHERE StCode = 'S03';
```

(Values are sample names; any names may be used. UPDATE is used because the rows already exist — INSERT would add new rows.)

**(k) List the names of teachers and students.**

```sql
SELECT T.TeacherIncharge, S.Name FROM Student S, Stream T WHERE S.StCode = T.StCode;
```

→ Mr. Nair–Jay, Mr. Nair–Aditya, Mr. Verma–Diksha, Ms. Kapoor–Jasqueen, Mr. Verma–Vedika, Mr. Nair–Ashpreet.

**(l) If the Cartesian product is applied again on these tables, what will be the degree and cardinality?**
Stream now has 3 columns, so degree = 3 + 3 = **6**; the number of rows has not changed, so cardinality = 6 × 3 = **18**.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** A student wants the user name (the part before "@") of every email in CUSTOMER and writes `SELECT MID(Email, 0, INSTR(Email,'@')) FROM CUSTOMER;`. Explain the two mistakes and write the correct query with its output for "rehnuma@hotmail.com".

::: solve
Step: MySQL string positions start at 1, so a start position of 0 returns an empty string.
Step: INSTR(Email,'@') gives the position of "@" itself; taking that many characters would include "@".
Step: The user name has INSTR(Email,'@') − 1 characters, starting at position 1.
Step: For rehnuma@hotmail.com, "@" is at 8, so 7 characters are taken: rehnuma.
Answer: In MySQL, positions in a string start from 1, not 0, so MID(Email, 0, …) returns an empty string. Secondly, INSTR(Email,'@') is the position of the "@" sign, so using it as the length would also include "@". The user name has INSTR(Email,'@') − 1 characters from position 1. The correct query is `SELECT LEFT(Email, INSTR(Email,'@') - 1) FROM CUSTOMER;` (or `MID(Email, 1, INSTR(Email,'@') - 1)`). For rehnuma@hotmail.com the "@" is the 8th character, so the output is the first 7 characters: rehnuma.
:::

**Q2.** Explain why `SELECT CustId, COUNT(*) FROM SALE WHERE COUNT(*) > 1 GROUP BY CustId;` gives an error. Correct it and give the output for the SALE table.

::: solve
Step: WHERE is applied to individual rows before any groups exist.
Step: COUNT(*) only has a value for a group, so it cannot be used in WHERE.
Step: Conditions on groups go in HAVING, written after GROUP BY.
Step: SALE has C0001 and C0002 with 2 invoices each; C0003 and C0004 have 1.
Answer: The query is wrong because an aggregate function such as COUNT(*) cannot be used in a WHERE clause. WHERE filters single rows before grouping, while COUNT(*) gets a value only after rows are grouped. A condition on groups must be written in HAVING after GROUP BY: `SELECT CustId, COUNT(*) FROM SALE GROUP BY CustId HAVING COUNT(*) > 1;`. In the SALE table, customers C0001 (I00001, I00004) and C0002 (I00002, I00006) bought two cars each, so the output is two rows: C0001 2 and C0002 2.
:::

### Long answer question (5 marks)

**Q3.** For the CARSHOWROOM database, write queries (with outputs) to show (i) each salesman's name with the total value of cars he sold, (ii) only those whose total exceeds ₹6,00,000, sorted by total in descending order. Explain why a join is needed and how WHERE, GROUP BY, HAVING and ORDER BY work together here.

::: solve
Step: Salesman names are in EMPLOYEE but sale prices are in SALE, so the two tables must be joined on SALE.EmpID = EMPLOYEE.EmpId.
Step: GROUP BY EmpName makes one group per salesman, and SUM(SalePrice) adds his sales.
Step: Totals: Arpit 613247, Rushi 590321, Rajkumar 604000, Mayank 659982 + 620214 = 1280196, Sanjay 369310.
Step: HAVING SUM(SalePrice) > 600000 keeps Mayank, Arpit and Rajkumar.
Step: ORDER BY SUM(SalePrice) DESC lists Mayank, Arpit, Rajkumar.
Answer: The salesman's name is stored in EMPLOYEE, while the price of each sale is stored in SALE; EmpID in SALE is a foreign key referring to EmpId in EMPLOYEE. To use both in one result we join the tables with the equality condition S.EmpID = E.EmpId (an equi-join). Without this condition we would get a Cartesian product of 6 × 7 = 42 meaningless rows.
Answer: (i) `SELECT E.EmpName, SUM(S.SalePrice) AS Total FROM SALE S, EMPLOYEE E WHERE S.EmpID = E.EmpId GROUP BY E.EmpName;` gives Arpit 613247, Rushi 590321, Rajkumar 604000, Mayank 1280196 and Sanjay 369310. (ii) `SELECT E.EmpName, SUM(S.SalePrice) AS Total FROM SALE S, EMPLOYEE E WHERE S.EmpID = E.EmpId GROUP BY E.EmpName HAVING SUM(S.SalePrice) > 600000 ORDER BY Total DESC;` gives Mayank 1280196, Arpit 613247, Rajkumar 604000.
Answer: MySQL first forms the joined rows, then WHERE keeps only matching pairs, GROUP BY collects the rows of each salesman, SUM computes one total per group, HAVING drops groups whose total is not above 6,00,000 (Rushi and Sanjay), and ORDER BY finally sorts the remaining rows. WHERE works on rows and HAVING on groups, which is why the total condition cannot be written in WHERE. Such queries are how a showroom finds its best performers for incentives.
:::

## Practice questions

1. (1 mark) Which function returns the position of the first occurrence of a substring: (a) MID() (b) INSTR() (c) LEFT() (d) LENGTH()?
2. (1 mark) Write the output: `SELECT MOD(47, 5), ROUND(15.75, 1);`
3. (1 mark) Fill in the blank: The ______ clause is used to filter groups made by GROUP BY.
4. (2 marks) Write the output: `SELECT RIGHT('MATPLOTLIB', 3), INSTR('MATPLOTLIB', 'L'), LENGTH(TRIM('  SQL  '));`
5. (2 marks) Differentiate between COUNT(*) and COUNT(column) with an example where they give different results.
6. (3 marks) Using EMPLOYEE, write queries to: (a) show names in capitals of employees who joined in December; (b) show the year of birth of salesmen; (c) show the average salary of each designation.
7. (3 marks) Tables A(3 columns, 5 rows) and B(4 columns, 3 rows) are given. Find the degree and cardinality of A × B. Can A UNION B be performed? Why?
8. (4 marks) Using SALE and CUSTOMER, write queries to show: (a) each customer's name and the number of cars bought; (b) names of customers who paid by Bank Finance; (c) the total sale value of 2019 invoices; (d) the invoice with the lowest SalePrice.
9. (5 marks) Write SQL commands to: create table BOOK(BookId primary key, Title, Author, Price, Qty); insert one row; increase all prices by 5%; delete books with Qty 0; add a column Publisher.

### Answers

1. (b) INSTR().
2. 2 and 15.8 (47 = 9 × 5 + 2; 15.75 rounded to one decimal is 15.8).
3. HAVING.
4. LIB; 5; 3. ("MATPLOTLIB": M1 A2 T3 P4 L5, so the first L is at 5; TRIM leaves "SQL", 3 characters.)
5. COUNT(*) counts all rows; COUNT(column) counts rows where that column is not NULL. If a table has 5 rows and the column Bonus is NULL in 2 of them, `COUNT(*)` = 5 but `COUNT(Bonus)` = 3.
6. (a) `SELECT UPPER(EmpName) FROM EMPLOYEE WHERE MONTH(DOJ) = 12;` → RUSHI, ARPIT. (b) `SELECT EmpName, YEAR(DOB) FROM EMPLOYEE WHERE Designation = 'Salesman';` → Rushi 1994, Sanjay 1990, Arpit 1989, Mayank 1993, Rajkumar 1987. (c) `SELECT Designation, AVG(Salary) FROM EMPLOYEE GROUP BY Designation;` → Salesman 31242.6, Peon 20000, Receptionist 27350. (Salesman: 25550 + 33100 + 39100 + 27352 + 31111 = 156213; ÷ 5 = 31242.6.)
7. Degree = 3 + 4 = 7; cardinality = 5 × 3 = 15. UNION cannot be performed because A and B have different numbers of attributes, so they are not union-compatible.
8. (a) `SELECT C.CustName, COUNT(*) FROM SALE S, CUSTOMER C WHERE S.CustId = C.CustId GROUP BY C.CustName;` → Amit Saha 2, Rehnuma 2, Charvi Nayyar 1, Gurpreet 1. (b) `SELECT C.CustName FROM SALE S, CUSTOMER C WHERE S.CustId = C.CustId AND S.PaymentMode = 'Bank Finance';` → Amit Saha, Rehnuma. (c) `SELECT SUM(SalePrice) FROM SALE WHERE YEAR(SaleDate) = 2019;` → 613247 + 604000 + 620214 = 1837461. (d) `SELECT InvoiceNo FROM SALE WHERE SalePrice = (SELECT MIN(SalePrice) FROM SALE);` → I00005.
9. `CREATE TABLE BOOK (BookId CHAR(5) PRIMARY KEY, Title VARCHAR(40) NOT NULL, Author VARCHAR(30), Price DECIMAL(7,2), Qty INT);` · `INSERT INTO BOOK VALUES ('B0001','Python Basics','R. Mehta',450.00,12);` · `UPDATE BOOK SET Price = Price * 1.05;` · `DELETE FROM BOOK WHERE Qty = 0;` · `ALTER TABLE BOOK ADD Publisher VARCHAR(30);`.
