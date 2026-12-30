---
title: Structured Query Language (SQL)
chapter: 10
summary: MySQL for CBSE Class 12 — data types, constraints, CREATE/ALTER/DROP, INSERT/UPDATE/DELETE, SELECT with WHERE, IN, BETWEEN, LIKE, NULL and ORDER BY, single-row and aggregate functions, GROUP BY with HAVING, set operations, Cartesian product and joins.
---
## Chapter coverage

- ✅ 9.1 Introduction · why a DBMS needs a query language
- ✅ 9.2 Structured Query Language (SQL) · 9.2.1 Installing MySQL, rules for writing SQL statements, categories of commands (DDL, DML, DQL)
- ✅ 9.3 Data types and constraints in MySQL · 9.3.1 data types (CHAR, VARCHAR, INT, FLOAT, DATE) · 9.3.2 constraints (NOT NULL, UNIQUE, DEFAULT, PRIMARY KEY, FOREIGN KEY)
- ✅ 9.4 SQL for data definition · 9.4.1 CREATE DATABASE, USE, SHOW TABLES · 9.4.2 CREATE TABLE · 9.4.3 DESCRIBE · 9.4.4 ALTER TABLE (add primary key, foreign key, unique, attribute; modify data type, constraint, default; drop attribute, drop primary key) · 9.4.5 DROP
- ✅ 9.5 SQL for data manipulation · 9.5.1 INSERT (StudentAttendance database)
- ✅ 9.6 SQL for data query · 9.6.1 SELECT · 9.6.2 querying the OFFICE database: column alias, DISTINCT, WHERE, IN, ORDER BY, handling NULL, LIKE with % and _
- ✅ 9.7 Data updation and deletion · 9.7.1 UPDATE · 9.7.2 DELETE
- ✅ 9.8 Functions in SQL · 9.8.1 single-row functions (math, string, date) · 9.8.2 aggregate functions, COUNT(*) vs COUNT(column)
- ✅ 9.9 GROUP BY clause and HAVING
- ✅ 9.10 Operations on relations · UNION, INTERSECT, MINUS, Cartesian product
- ✅ 9.11 Using two relations in a query · Cartesian product with WHERE, JOIN … ON, equi-join, NATURAL JOIN
- ✅ CBSE syllabus additions · SHOW DATABASES, DROP DATABASE, operators (arithmetic, relational, logical), BETWEEN, IS NULL / IS NOT NULL
- ✅ CBSE-style query practice (two tables, 15 queries with outputs)
- ✅ NCERT Activities 9.1–9.15 and Think and Reflect boxes
- ✅ NCERT exercise solutions (all questions)

> **CBSE 2026-27:** This chapter belongs to Unit 3, Database Management (20 marks with the relational-model chapter and the Python–MySQL interface). The syllabus asks for SQL as DDL and DML; the data types char(n), varchar(n), int, float and date; the constraints not null, unique and primary key; CREATE, USE, SHOW and DROP DATABASE; SHOW TABLES, CREATE TABLE, DESCRIBE, ALTER TABLE (add/remove an attribute, add/remove a primary key), DROP TABLE; INSERT, DELETE, UPDATE and SELECT; mathematical, relational and logical operators; aliasing, DISTINCT, WHERE, IN, BETWEEN, ORDER BY, NULL with IS NULL / IS NOT NULL, LIKE; the aggregate functions MAX, MIN, AVG, SUM, COUNT; GROUP BY and HAVING; and joins (Cartesian product, equi-join, natural join). The single-row functions of NCERT 9.8.1 are part of the prescribed textbook, so they are covered fully here too. Board papers regularly carry "write the query" and "write the output" questions on two small tables — the practice section near the end is built for exactly that.

## 9.1 Introduction

A database management system stores data in tables, but the data is useful only if we can *talk* to the DBMS: tell it what tables to create, what rows to add, and what information to fetch. In the previous chapter we met relations, attributes, tuples and keys. This chapter teaches the language used to work with them in a relational DBMS such as MySQL.

Older file-based programs had to be told *how* to find data (open this file, read line by line, compare …). With a relational DBMS we only describe *what* we want, for example "names of all students born in 2003", and the DBMS works out how to fetch it. A language that works this way is called a **declarative** (non-procedural) language, and SQL is the standard one.

## 9.2 Structured Query Language (SQL)

**SQL (Structured Query Language)** is the standard language for creating, changing and querying relational databases. Almost every RDBMS — MySQL, Oracle, PostgreSQL, Microsoft SQL Server, SQLite — understands SQL, with small differences between products. CBSE uses **MySQL**, an open-source RDBMS, so every statement in these notes is written in MySQL syntax.

Why SQL is popular:

- It is easy to read: statements look like simple English (`SELECT name FROM student WHERE class = 12;`).
- It is declarative: we state the result we want, not the steps to get it.
- One language does everything — defining tables, adding and changing data, querying, and controlling access.
- It is portable: the same core statements work on all major RDBMSs.

### 9.2.1 Installing MySQL

MySQL Community Server is free to download from the official MySQL website for Windows, Linux and macOS. After installation we open the **MySQL command-line client** (or MySQL Shell / Workbench), enter the root password set during installation, and the prompt changes to:

```
mysql>
```

Every SQL statement is typed at this prompt. If a statement is not finished when you press Enter, MySQL shows the continuation prompt `->` and waits for the rest.

### Rules for writing SQL statements in MySQL

1. SQL keywords are **not case sensitive**: `SELECT`, `select` and `Select` are the same. (By convention keywords are written in capitals.)
2. Every statement ends with a **semicolon** `;`. A statement may run over several lines; MySQL executes it only when it sees the semicolon.
3. Text (string) values and dates are written inside **single quotes**, e.g. `'Delhi'`, `'2003-05-15'`. Numbers are written without quotes.
4. Whether table and database **names** are case sensitive depends on the operating system (case sensitive on Linux, not on Windows), so always type a name exactly as you created it.
5. Comments: `-- comment` (a space after the two dashes) or `# comment` till the end of the line, and `/* … */` for several lines.

### Categories of SQL commands

SQL statements are grouped by the job they do.

| Category | Full form | Job | Commands |
|---|---|---|---|
| DDL | Data Definition Language | creates, changes and removes the *structure* (schema) of databases and tables | CREATE, ALTER, DROP |
| DML | Data Manipulation Language | adds, changes and removes the *data* (rows) inside tables | INSERT, UPDATE, DELETE |
| DQL | Data Query Language | retrieves data | SELECT |

Many books (NCERT included) treat SELECT as part of DML because it also works on the data, not the structure. Either way, remember: DDL touches the *schema*, DML touches the *rows*.

![SQL commands grouped into DDL (CREATE, ALTER, DROP), DML (INSERT, UPDATE, DELETE) and DQL (SELECT)](diagrams/c12-computer-science/ch10-sql-command-types.svg)

## 9.3 Data types and constraints in MySQL

Before creating a table we must decide, for each attribute, **what kind of value** it will hold (its data type) and **which rules** its values must obey (its constraints).

### 9.3.1 Data type of an attribute

The data type fixes the kind of values an attribute can store and the operations allowed on it (we can add two INT values, but not two dates in the same way). The commonly used MySQL data types are:

| Data type | What it stores | Notes and examples |
|---|---|---|
| CHAR(n) | fixed-length text of exactly n characters, n from 0 to 255 | `CHAR(10)` for a phone number. If a shorter value is stored, MySQL pads it with spaces up to n, so the full n characters of space are always used. |
| VARCHAR(n) | variable-length text of up to n characters (n can go up to 65535, subject to the row-size limit) | `VARCHAR(30)` for an address. Only the actual characters (plus 1–2 bytes for the length) are stored, so `'Delhi'` uses 5 characters, not 30. |
| INT | whole numbers, 4 bytes | range −2147483648 to 2147483647. For larger whole numbers use BIGINT (8 bytes). |
| FLOAT | numbers with a fractional part (approximate value), 4 bytes | marks like 87.5. FLOAT is stored approximately; for money, `DECIMAL(p, s)` (exact, p digits with s after the point) is preferred, e.g. `DECIMAL(10,2)` for 582613.00. |
| DATE | a calendar date in the format `'YYYY-MM-DD'` | supported range '1000-01-01' to '9999-12-31'. `'2003-05-15'` is 15 May 2003. |

**CHAR vs VARCHAR** — use CHAR when every value has the same length (PIN code, roll code, Aadhaar-like 12-digit IDs, gender 'M'/'F'); use VARCHAR when lengths differ a lot (names, addresses, e-mail IDs).

### 9.3.2 Constraints

A **constraint** is a rule applied on an attribute (or a group of attributes) that MySQL checks every time data is inserted or changed. A row breaking the rule is rejected, so constraints protect the correctness (integrity) of data.

| Constraint | Meaning |
|---|---|
| NOT NULL | the column cannot be left empty; every row must have a value |
| UNIQUE | no two rows can have the same value in this column (NULLs are allowed, and several NULLs do not clash) |
| DEFAULT | the value stored automatically when no value is given for the column |
| PRIMARY KEY | the column(s) that uniquely identify each row; it is UNIQUE **and** NOT NULL together; a table has only one primary key |
| FOREIGN KEY | the column's values must match values of the primary key of another (referenced) table, or be NULL |

MySQL 8.0.16 and later also *enforce* a **CHECK** constraint, e.g. `CHECK (Price > 0)`; older versions accepted the syntax but ignored it.

## 9.4 SQL for data definition

The schema of a database is defined with DDL statements. Through this section we build the **StudentAttendance** database that a school uses to record daily attendance. It has three relations:

- **STUDENT** (RollNumber, SName, SDateofBirth, GUID) — GUID is the guardian's 12-digit ID
- **GUARDIAN** (GUID, GName, GPhone, GAddress)
- **ATTENDANCE** (AttendanceDate, RollNumber, AttendanceStatus) — status 'P' or 'A'

Keys: RollNumber is the primary key of STUDENT, GUID of GUARDIAN, and the pair (AttendanceDate, RollNumber) is the composite primary key of ATTENDANCE (one student has one status per day). STUDENT.GUID is a foreign key referring to GUARDIAN, and ATTENDANCE.RollNumber is a foreign key referring to STUDENT.

### 9.4.1 CREATE DATABASE

```sql
CREATE DATABASE StudentAttendance;
```

This creates an empty database (a named container for tables). Creating a database does not select it. Before working inside it we must say which database to use:

```sql
USE StudentAttendance;
```

MySQL replies `Database changed`. Now list the tables present in the current database:

```sql
SHOW TABLES;
```

Output: `Empty set` — the database is new and has no tables yet.

**CBSE syllabus addition — SHOW DATABASES and DROP DATABASE.** `SHOW DATABASES;` lists every database on the server (including MySQL's own system databases such as `mysql`, `information_schema`, `performance_schema` and `sys`). `CREATE DATABASE IF NOT EXISTS StudentAttendance;` avoids an error if the database already exists. `DROP DATABASE StudentAttendance;` permanently deletes the database **with all its tables and data** — use it with great care.

### 9.4.2 CREATE TABLE

Syntax:

```sql
CREATE TABLE tablename (
    attribute1 datatype [constraint],
    attribute2 datatype [constraint],
    ...
    [table-level constraints]
);
```

- The number of columns is the **degree** of the relation; each column needs a name and a data type.
- A constraint written next to a column is a *column-level* constraint; one written after all the columns (needed when it involves two or more columns, like a composite primary key) is a *table-level* constraint.

Create STUDENT with RollNumber as primary key:

```sql
CREATE TABLE STUDENT (
    RollNumber INT,
    SName VARCHAR(20),
    SDateofBirth DATE,
    GUID CHAR(12),
    PRIMARY KEY (RollNumber)
);
```

MySQL replies `Query OK, 0 rows affected`. Now the other two tables, deliberately created *without* keys so that we can add the keys later with ALTER TABLE:

```sql
CREATE TABLE GUARDIAN (
    GUID CHAR(12),
    GName VARCHAR(20),
    GPhone CHAR(10),
    GAddress VARCHAR(30)
);

CREATE TABLE ATTENDANCE (
    AttendanceDate DATE,
    RollNumber INT,
    AttendanceStatus CHAR(1)
);
```

```sql
SHOW TABLES;
```

| Tables_in_studentattendance |
|---|
| attendance |
| guardian |
| student |

(On Windows MySQL stores names in lower case by default, which is why the list appears in lower case.)

> **Note:** Writing the same CREATE TABLE twice gives an error because the table already exists. `CREATE TABLE IF NOT EXISTS …` avoids the error.

### 9.4.3 DESCRIBE table

`DESCRIBE tablename;` (or the short form `DESC tablename;`) shows the structure of a table: column names, types, whether NULL is allowed, keys and defaults.

```sql
DESCRIBE STUDENT;
```

| Field | Type | Null | Key | Default | Extra |
|---|---|---|---|---|---|
| RollNumber | int | NO | PRI | NULL | |
| SName | varchar(20) | YES | | NULL | |
| SDateofBirth | date | YES | | NULL | |
| GUID | char(12) | YES | | NULL | |

`PRI` marks the primary key, and its Null column is automatically `NO`. (MySQL versions before 8.0.19 print `int(11)` instead of `int`.)

### 9.4.4 ALTER TABLE

After a table is created we may need to add or remove a column, change a type, or add a key. `ALTER TABLE` changes the **structure** of an existing table without losing its data.

**(a) Add a primary key to a relation**

```sql
ALTER TABLE GUARDIAN ADD PRIMARY KEY (GUID);
```

For a composite primary key, list both columns:

```sql
ALTER TABLE ATTENDANCE ADD PRIMARY KEY (AttendanceDate, RollNumber);
```

**(b) Add a foreign key to a relation**

```sql
ALTER TABLE STUDENT
ADD FOREIGN KEY (GUID) REFERENCES GUARDIAN (GUID);

ALTER TABLE ATTENDANCE
ADD FOREIGN KEY (RollNumber) REFERENCES STUDENT (RollNumber);
```

Points to remember: the referenced table (GUARDIAN) must already exist, the referenced column should be its primary key (or a unique column), and both columns must have the same data type. After this, DESCRIBE STUDENT shows `MUL` in the Key column of GUID (the index created for the foreign key allows repeated values — two siblings have the same guardian).

**(c) Add a UNIQUE constraint** — no two guardians may share a phone number:

```sql
ALTER TABLE GUARDIAN ADD UNIQUE (GPhone);
```

**(d) Add an attribute (column)**

```sql
ALTER TABLE GUARDIAN ADD Income INT;
```

The new column is added at the end and is NULL in all existing rows.

**(e) Modify the data type of an attribute** — allow longer addresses:

```sql
ALTER TABLE GUARDIAN MODIFY GAddress VARCHAR(40);
```

**(f) Modify a constraint of an attribute** — make the student name compulsory:

```sql
ALTER TABLE STUDENT MODIFY SName VARCHAR(20) NOT NULL;
```

With MODIFY we must repeat the data type; the column is redefined completely.

**(g) Add a default value**

```sql
ALTER TABLE STUDENT MODIFY SDateofBirth DATE DEFAULT '2000-05-15';
```

Now, if a row is inserted without a date of birth, '2000-05-15' is stored.

**(h) Remove an attribute**

```sql
ALTER TABLE GUARDIAN DROP Income;
```

**(i) Remove the primary key**

```sql
ALTER TABLE GUARDIAN DROP PRIMARY KEY;
```

Only the key is removed; the column and its data stay. If another table has a foreign key referring to this primary key, MySQL refuses — the foreign key must be dropped first. (We keep the key in our database, so think of (i) as a demonstration.)

Other useful forms: `ALTER TABLE T RENAME TO NewName;` renames a table, and `ALTER TABLE T RENAME COLUMN OldCol TO NewCol;` (MySQL 8.0) or `ALTER TABLE T CHANGE OldCol NewCol datatype;` renames a column.

After (a) to (g), DESCRIBE STUDENT shows:

| Field | Type | Null | Key | Default | Extra |
|---|---|---|---|---|---|
| RollNumber | int | NO | PRI | NULL | |
| SName | varchar(20) | NO | | NULL | |
| SDateofBirth | date | YES | | 2000-05-15 | |
| GUID | char(12) | YES | MUL | NULL | |

### 9.4.5 DROP statement

`DROP` removes a database object permanently — its structure and all its data.

```sql
DROP TABLE tablename;
DROP DATABASE databasename;
```

DROP cannot be undone. A table that is referred to by another table's foreign key (like GUARDIAN) cannot be dropped until the referring table or its foreign key is removed.

> **Quick check:** How is `ALTER TABLE GUARDIAN DROP GPhone;` different from `DROP TABLE GUARDIAN;`? *Answer:* The first removes only one column from the table; the second removes the whole table along with every row.

## 9.5 SQL for data manipulation

Once the structure exists we fill it with data. DML statements insert, change and delete rows; the structure is not affected.

### 9.5.1 Insertion of records

```sql
INSERT INTO tablename VALUES (value1, value2, ...);
INSERT INTO tablename (column1, column2, ...) VALUES (value1, value2, ...);
```

- The first form needs a value for **every** column, in the order the columns were created.
- The second form names the columns; the values go into those columns in the given order, and every column not named gets NULL (or its DEFAULT).
- Text and dates go in single quotes; dates as 'YYYY-MM-DD'.
- Because of the foreign keys, rows must be inserted in the right order: **GUARDIAN first**, then STUDENT, then ATTENDANCE. A student whose GUID is not present in GUARDIAN is rejected.

Insert the first guardian:

```sql
INSERT INTO GUARDIAN VALUES ('444444444444', 'Rakesh Ahuja', '5711492685', 'G-35, Ashok Vihar, Delhi');
```

```sql
SELECT * FROM GUARDIAN;
```

| GUID | GName | GPhone | GAddress |
|---|---|---|---|
| 444444444444 | Rakesh Ahuja | 5711492685 | G-35, Ashok Vihar, Delhi |

Three more guardians with all values:

```sql
INSERT INTO GUARDIAN VALUES ('111111111111', 'Pema Bhutia', '7110047139', 'Flat 5, Hill View Apts, Shimla');
INSERT INTO GUARDIAN VALUES ('101010101010', 'Hitesh Shah', '9818184855', '26/77, Patel Nagar, Ahmedabad');
INSERT INTO GUARDIAN VALUES ('466444444666', 'Sujata Pillai', '3802643251', 'H-13, Anna Nagar, Madurai');
```

Suppose Denzil Dsouza has not given a phone number. Name only the columns we have values for; GPhone gets NULL:

```sql
INSERT INTO GUARDIAN (GUID, GName, GAddress) VALUES ('333333333333', 'Denzil Dsouza', 'S-13, Ashok Village, Daman');
```

The same effect is obtained with `INSERT INTO GUARDIAN VALUES ('333333333333', 'Denzil Dsouza', NULL, 'S-13, Ashok Village, Daman');`.

```sql
SELECT * FROM GUARDIAN;
```

| GUID | GName | GPhone | GAddress |
|---|---|---|---|
| 101010101010 | Hitesh Shah | 9818184855 | 26/77, Patel Nagar, Ahmedabad |
| 111111111111 | Pema Bhutia | 7110047139 | Flat 5, Hill View Apts, Shimla |
| 333333333333 | Denzil Dsouza | NULL | S-13, Ashok Village, Daman |
| 444444444444 | Rakesh Ahuja | 5711492685 | G-35, Ashok Vihar, Delhi |
| 466444444666 | Sujata Pillai | 3802643251 | H-13, Anna Nagar, Madurai |

Now the students. Taleem Shah's guardian ID is not known yet, so NULL is inserted (a foreign key may be NULL):

```sql
INSERT INTO STUDENT VALUES (1, 'Atharv Ahuja', '2003-05-15', '444444444444');
INSERT INTO STUDENT VALUES (2, 'Daizy Bhutia', '2002-02-28', '111111111111');
INSERT INTO STUDENT VALUES (3, 'Taleem Shah', '2002-02-28', NULL);
INSERT INTO STUDENT VALUES (4, 'John Dsouza', '2003-08-18', '333333333333');
INSERT INTO STUDENT VALUES (5, 'Ali Shah', '2003-07-05', '101010101010');
INSERT INTO STUDENT VALUES (6, 'Manika Pillai', '2002-03-10', '466444444666');
```

```sql
SELECT * FROM STUDENT;
```

| RollNumber | SName | SDateofBirth | GUID |
|---|---|---|---|
| 1 | Atharv Ahuja | 2003-05-15 | 444444444444 |
| 2 | Daizy Bhutia | 2002-02-28 | 111111111111 |
| 3 | Taleem Shah | 2002-02-28 | NULL |
| 4 | John Dsouza | 2003-08-18 | 333333333333 |
| 5 | Ali Shah | 2003-07-05 | 101010101010 |
| 6 | Manika Pillai | 2002-03-10 | 466444444666 |

Some attendance records:

```sql
INSERT INTO ATTENDANCE VALUES ('2024-07-01', 1, 'P'), ('2024-07-01', 2, 'P'), ('2024-07-01', 3, 'A'),
('2024-07-01', 4, 'P'), ('2024-07-01', 5, 'A'), ('2024-07-01', 6, 'P'), ('2024-07-02', 1, 'P'), ('2024-07-02', 2, 'A');
```

MySQL allows several rows in one INSERT, separated by commas, as above.

What MySQL rejects:

- `INSERT INTO STUDENT VALUES (7, 'Kiran Rao', '2003-01-11', '999999999999');` — rejected, because no guardian with GUID 999999999999 exists (foreign key violation).
- `INSERT INTO STUDENT VALUES (1, 'Neha Jain', '2003-04-02', NULL);` — rejected, because RollNumber 1 already exists (duplicate primary key).
- `INSERT INTO GUARDIAN VALUES ('121212121212', 'Asha Rao', '9818184855', 'Pune');` — rejected, because GPhone is UNIQUE and this number belongs to Hitesh Shah.

> **Activity:** Insert the attendance of all six students for 3 July 2024 using a single INSERT statement.

## 9.6 SQL for data query

Storing data is only half the job; the real power of SQL is in fetching exactly the rows and columns we need.

### 9.6.1 SELECT statement

```sql
SELECT attribute1, attribute2, ...
FROM table_name
WHERE condition;
```

- The **FROM** clause names the table to read.
- The list after **SELECT** names the columns to show (`*` means all columns). This is the relational *projection*.
- The **WHERE** clause keeps only the rows for which the condition is true (the relational *selection*). It is optional.

The order in which MySQL logically processes a full query is FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY.

**Row order:** a relation is a *set* of rows, so without ORDER BY the order of output rows is not guaranteed. MySQL's default storage engine (InnoDB) keeps a table's rows arranged by primary key, so a plain `SELECT * FROM table;` usually lists them in primary-key order — this is why GUARDIAN above came out sorted by GUID and not in the order of insertion. The outputs in these notes follow that order.

Show the name and date of birth of the student with roll number 1:

```sql
SELECT SName, SDateofBirth FROM STUDENT WHERE RollNumber = 1;
```

| SName | SDateofBirth |
|---|---|
| Atharv Ahuja | 2003-05-15 |

Show the names of all students:

```sql
SELECT SName FROM STUDENT;
```

| SName |
|---|
| Atharv Ahuja |
| Daizy Bhutia |
| Taleem Shah |
| John Dsouza |
| Ali Shah |
| Manika Pillai |

### 9.6.2 Querying using database OFFICE

To practise queries we use the database **OFFICE**, whose table EMPLOYEE holds employee number, name, salary, bonus and department ID. Some employees have not been given a bonus yet, so their Bonus is NULL.

```sql
SELECT * FROM EMPLOYEE;
```

| EmpNo | Ename | Salary | Bonus | DeptId |
|---|---|---|---|---|
| 101 | Aaliya | 10000 | 234 | D02 |
| 102 | Kritika | 60000 | 123 | D01 |
| 103 | Shabbir | 45000 | 566 | D01 |
| 104 | Gurpreet | 19000 | 565 | D04 |
| 105 | Joseph | 34000 | 875 | D03 |
| 106 | Sanya | 48000 | 695 | D02 |
| 107 | Vergese | 15000 | NULL | D01 |
| 108 | Nachaobi | 29000 | NULL | D05 |
| 109 | Daribha | 42000 | NULL | D04 |
| 110 | Tanya | 50000 | 467 | D05 |

### (A) Retrieve selected columns and use arithmetic

```sql
SELECT EmpNo, Ename, Salary FROM EMPLOYEE WHERE DeptId = 'D01';
```

| EmpNo | Ename | Salary |
|---|---|---|
| 102 | Kritika | 60000 |
| 103 | Shabbir | 45000 |
| 107 | Vergese | 15000 |

Arithmetic operators can be used on columns in the SELECT list. The table itself is not changed.

```sql
SELECT Ename, Salary * 12 FROM EMPLOYEE WHERE DeptId = 'D02';
```

| Ename | Salary * 12 |
|---|---|
| Aaliya | 120000 |
| Sanya | 576000 |

### (B) Renaming a column — column alias

The heading `Salary * 12` is not friendly. An **alias** gives a column a temporary name in the output using `AS`. An alias containing a space must be inside quotes.

```sql
SELECT Ename AS Name, Salary * 12 AS 'Annual Income' FROM EMPLOYEE WHERE DeptId = 'D02';
```

| Name | Annual Income |
|---|---|
| Aaliya | 120000 |
| Sanya | 576000 |

The keyword AS is optional (`SELECT Ename Name …` also works), but writing it is clearer. A table can have an alias too (`FROM EMPLOYEE E`) — very useful in joins (9.11).

### (C) DISTINCT clause

`SELECT DeptId FROM EMPLOYEE;` prints ten department IDs, with repeats. **DISTINCT** removes duplicate rows from the result:

```sql
SELECT DISTINCT DeptId FROM EMPLOYEE;
```

| DeptId |
|---|
| D02 |
| D01 |
| D04 |
| D03 |
| D05 |

When several columns follow DISTINCT, it removes rows in which the *combination* of all those columns repeats.

### (D) WHERE clause and operators

**CBSE syllabus addition — operators used in conditions and expressions:**

| Type | Operators | Example |
|---|---|---|
| Arithmetic (mathematical) | `+`  `-`  `*`  `/`  `%` or MOD (remainder), DIV (integer division) | `Salary + Bonus`, `17 % 5` gives 2, `17 DIV 5` gives 3 |
| Relational (comparison) | `=`  `<>` or `!=`  `<`  `>`  `<=`  `>=` | `Salary >= 40000`, `DeptId <> 'D01'` |
| Logical | `AND`, `OR`, `NOT` | `Salary > 40000 AND DeptId = 'D01'` |
| Special | `BETWEEN … AND …`, `IN (…)`, `LIKE`, `IS NULL` | explained below |

Precedence: NOT is applied before AND, and AND before OR; use brackets to make your meaning clear.

Employees of D04 earning more than 5000:

```sql
SELECT * FROM EMPLOYEE WHERE Salary > 5000 AND DeptId = 'D04';
```

| EmpNo | Ename | Salary | Bonus | DeptId |
|---|---|---|---|---|
| 104 | Gurpreet | 19000 | 565 | D04 |
| 109 | Daribha | 42000 | NULL | D04 |

Employees **not** in department D01:

```sql
SELECT Ename, DeptId FROM EMPLOYEE WHERE NOT DeptId = 'D01';
```

| Ename | DeptId |
|---|---|
| Aaliya | D02 |
| Gurpreet | D04 |
| Joseph | D03 |
| Sanya | D02 |
| Nachaobi | D05 |
| Daribha | D04 |
| Tanya | D05 |

The same result comes from `WHERE DeptId <> 'D01'` or `WHERE DeptId != 'D01'`.

**BETWEEN (CBSE syllabus addition).** `BETWEEN a AND b` checks a range **including both ends**, so it is the same as `>= a AND <= b`.

```sql
SELECT Ename, Salary FROM EMPLOYEE WHERE Salary BETWEEN 20000 AND 50000;
```

| Ename | Salary |
|---|---|
| Shabbir | 45000 |
| Joseph | 34000 |
| Sanya | 48000 |
| Nachaobi | 29000 |
| Daribha | 42000 |
| Tanya | 50000 |

`NOT BETWEEN 20000 AND 50000` gives the other five employees. BETWEEN also works on dates: `WHERE SDateofBirth BETWEEN '2003-01-01' AND '2003-12-31'`.

### (E) Membership operator IN

`IN` checks whether a value is one of a list. It replaces a chain of ORs. Employees working in D01, D02 or D04:

```sql
SELECT EmpNo, Ename, DeptId FROM EMPLOYEE WHERE DeptId IN ('D01', 'D02', 'D04');
```

| EmpNo | Ename | DeptId |
|---|---|---|
| 101 | Aaliya | D02 |
| 102 | Kritika | D01 |
| 103 | Shabbir | D01 |
| 104 | Gurpreet | D04 |
| 106 | Sanya | D02 |
| 107 | Vergese | D01 |
| 109 | Daribha | D04 |

This is the same as `WHERE DeptId = 'D01' OR DeptId = 'D02' OR DeptId = 'D04'`. `NOT IN` keeps the rows whose value is *not* in the list:

```sql
SELECT EmpNo, Ename, DeptId FROM EMPLOYEE WHERE DeptId NOT IN ('D01', 'D02', 'D04');
```

| EmpNo | Ename | DeptId |
|---|---|---|
| 105 | Joseph | D03 |
| 108 | Nachaobi | D05 |
| 110 | Tanya | D05 |

### (F) ORDER BY clause

ORDER BY arranges the output rows. Ascending order (`ASC`) is the default; `DESC` gives descending order. ORDER BY is always the last clause of the query.

```sql
SELECT EmpNo, Ename, Salary FROM EMPLOYEE ORDER BY Salary;
```

| EmpNo | Ename | Salary |
|---|---|---|
| 101 | Aaliya | 10000 |
| 107 | Vergese | 15000 |
| 104 | Gurpreet | 19000 |
| 108 | Nachaobi | 29000 |
| 105 | Joseph | 34000 |
| 109 | Daribha | 42000 |
| 103 | Shabbir | 45000 |
| 106 | Sanya | 48000 |
| 110 | Tanya | 50000 |
| 102 | Kritika | 60000 |

```sql
SELECT EmpNo, Ename, Salary FROM EMPLOYEE ORDER BY Salary DESC;
```

| EmpNo | Ename | Salary |
|---|---|---|
| 102 | Kritika | 60000 |
| 110 | Tanya | 50000 |
| 106 | Sanya | 48000 |
| 103 | Shabbir | 45000 |
| 109 | Daribha | 42000 |
| 105 | Joseph | 34000 |
| 108 | Nachaobi | 29000 |
| 104 | Gurpreet | 19000 |
| 107 | Vergese | 15000 |
| 101 | Aaliya | 10000 |

Sorting on two columns — department in ascending order and, within the same department, salary in descending order:

```sql
SELECT DeptId, Ename, Salary FROM EMPLOYEE ORDER BY DeptId, Salary DESC;
```

| DeptId | Ename | Salary |
|---|---|---|
| D01 | Kritika | 60000 |
| D01 | Shabbir | 45000 |
| D01 | Vergese | 15000 |
| D02 | Sanya | 48000 |
| D02 | Aaliya | 10000 |
| D03 | Joseph | 34000 |
| D04 | Daribha | 42000 |
| D04 | Gurpreet | 19000 |
| D05 | Tanya | 50000 |
| D05 | Nachaobi | 29000 |

Text is sorted alphabetically, dates chronologically. You may also sort by an alias: `ORDER BY 'Annual Income'` does *not* work as intended (a quoted string is a constant), so either write an alias without spaces such as `AS AnnualIncome` and use `ORDER BY AnnualIncome`, or quote the alias with backticks: ``ORDER BY `Annual Income` ``.

### (G) Handling NULL values

**NULL** means "value not known / not applicable". It is not zero and not an empty string. Two rules follow:

1. Any arithmetic with NULL gives NULL: `Salary + NULL` is NULL.
2. NULL cannot be tested with `=` or `<>`. A comparison with NULL is neither true nor false (it is "unknown"), so `WHERE Bonus = NULL` selects **no** rows. Use **IS NULL** and **IS NOT NULL** (CBSE syllabus addition).

```sql
SELECT * FROM EMPLOYEE WHERE Bonus IS NULL;
```

| EmpNo | Ename | Salary | Bonus | DeptId |
|---|---|---|---|---|
| 107 | Vergese | 15000 | NULL | D01 |
| 108 | Nachaobi | 29000 | NULL | D05 |
| 109 | Daribha | 42000 | NULL | D04 |

```sql
SELECT Ename, Bonus FROM EMPLOYEE WHERE Bonus IS NOT NULL AND Salary > 40000;
```

| Ename | Bonus |
|---|---|
| Kritika | 123 |
| Shabbir | 566 |
| Sanya | 695 |
| Tanya | 467 |

Watch the NULLs spread through arithmetic:

```sql
SELECT Ename, Salary + Bonus AS Total FROM EMPLOYEE WHERE DeptId IN ('D01', 'D04');
```

| Ename | Total |
|---|---|
| Kritika | 60123 |
| Shabbir | 45566 |
| Gurpreet | 19565 |
| Vergese | NULL |
| Daribha | NULL |

```sql
SELECT * FROM EMPLOYEE WHERE Bonus = NULL;
```

Output: `Empty set` (no row satisfies the condition).

(MySQL's IFNULL function can replace NULL by a value, e.g. `Salary + IFNULL(Bonus, 0)`, but it is not part of the syllabus.)

### (H) Substring pattern matching — LIKE

Sometimes we know only part of a value: "names starting with K". `LIKE` compares text with a **pattern** made of two wildcard characters:

| Wildcard | Matches | Example pattern | Matches |
|---|---|---|---|
| `%` | any sequence of zero or more characters | `'K%'` | Kritika, K, Kabir |
| `_` (underscore) | exactly one character | `'_a%'` | any value whose 2nd letter is a |

In MySQL's default setting, LIKE comparisons on text ignore case ('k%' also finds Kritika).

Names starting with K:

```sql
SELECT * FROM EMPLOYEE WHERE Ename LIKE 'K%';
```

| EmpNo | Ename | Salary | Bonus | DeptId |
|---|---|---|---|---|
| 102 | Kritika | 60000 | 123 | D01 |

Names ending with a:

```sql
SELECT Ename, DeptId FROM EMPLOYEE WHERE Ename LIKE '%a';
```

| Ename | DeptId |
|---|---|
| Aaliya | D02 |
| Kritika | D01 |
| Sanya | D02 |
| Daribha | D04 |
| Tanya | D05 |

Names of exactly five letters (five underscores):

```sql
SELECT Ename FROM EMPLOYEE WHERE Ename LIKE '_____';
```

| Ename |
|---|
| Sanya |
| Tanya |

Names with a as the second letter:

```sql
SELECT Ename FROM EMPLOYEE WHERE Ename LIKE '_a%';
```

| Ename |
|---|
| Aaliya |
| Sanya |
| Nachaobi |
| Daribha |
| Tanya |

Names containing the letter e anywhere, and names that do *not* contain the letter i:

```sql
SELECT Ename FROM EMPLOYEE WHERE Ename LIKE '%e%';
```

| Ename |
|---|
| Gurpreet |
| Joseph |
| Vergese |

```sql
SELECT Ename FROM EMPLOYEE WHERE Ename NOT LIKE '%i%';
```

| Ename |
|---|
| Gurpreet |
| Joseph |
| Sanya |
| Vergese |
| Tanya |

> **Quick check:** What does `LIKE '%'` match? *Answer:* every non-NULL value, because % allows any number of characters, even zero. It does not match NULL.

## 9.7 Data updation and deletion

### 9.7.1 Data updation

`UPDATE` changes values in existing rows.

```sql
UPDATE table_name
SET attribute1 = value1, attribute2 = value2, ...
WHERE condition;
```

Taleem Shah (roll 3) turns out to be the sibling of Ali Shah, so his guardian is Hitesh Shah (GUID 101010101010):

```sql
UPDATE STUDENT SET GUID = '101010101010' WHERE RollNumber = 3;
```

```sql
SELECT * FROM STUDENT;
```

| RollNumber | SName | SDateofBirth | GUID |
|---|---|---|---|
| 1 | Atharv Ahuja | 2003-05-15 | 444444444444 |
| 2 | Daizy Bhutia | 2002-02-28 | 111111111111 |
| 3 | Taleem Shah | 2002-02-28 | 101010101010 |
| 4 | John Dsouza | 2003-08-18 | 333333333333 |
| 5 | Ali Shah | 2003-07-05 | 101010101010 |
| 6 | Manika Pillai | 2002-03-10 | 466444444666 |

Several columns can be changed in one statement. Sujata Pillai has moved and changed her number:

```sql
UPDATE GUARDIAN SET GAddress = 'WZ-68, Azad Avenue, Bhopal', GPhone = '9010810547' WHERE GUID = '466444444666';
```

```sql
SELECT * FROM GUARDIAN WHERE GUID = '466444444666';
```

| GUID | GName | GPhone | GAddress |
|---|---|---|---|
| 466444444666 | Sujata Pillai | 9010810547 | WZ-68, Azad Avenue, Bhopal |

The new value can be an expression using the old value, e.g. `UPDATE EMPLOYEE SET Salary = Salary + 1000 WHERE DeptId = 'D01';`.

**Caution:** without a WHERE clause, UPDATE changes **every** row: `UPDATE STUDENT SET GUID = '101010101010';` would give all students the same guardian.

### 9.7.2 Data deletion

`DELETE` removes whole rows (never part of a row) from a table.

```sql
DELETE FROM table_name WHERE condition;
```

Daizy Bhutia (roll 2) has left the school. The statement `DELETE FROM STUDENT WHERE RollNumber = 2;` is **refused** at first, because rows of ATTENDANCE still refer to roll 2 through the foreign key (deleting the student would leave "orphan" attendance rows). So her attendance is deleted first, then her record:

```sql
DELETE FROM ATTENDANCE WHERE RollNumber = 2;
DELETE FROM STUDENT WHERE RollNumber = 2;
```

```sql
SELECT * FROM STUDENT;
```

| RollNumber | SName | SDateofBirth | GUID |
|---|---|---|---|
| 1 | Atharv Ahuja | 2003-05-15 | 444444444444 |
| 3 | Taleem Shah | 2002-02-28 | 101010101010 |
| 4 | John Dsouza | 2003-08-18 | 333333333333 |
| 5 | Ali Shah | 2003-07-05 | 101010101010 |
| 6 | Manika Pillai | 2002-03-10 | 466444444666 |

**Caution:** `DELETE FROM STUDENT;` with no WHERE removes all rows but keeps the (now empty) table; `DROP TABLE STUDENT;` removes the table itself.

## 9.8 Functions in SQL

A **function** takes one or more values (arguments), does a fixed job, and returns a value. MySQL has two kinds:

| Single-row (scalar) functions | Multiple-row (aggregate / group) functions |
|---|---|
| work on one row at a time and return **one result per row** | work on a set of rows and return **one result for the whole set** (or for each group) |
| e.g. 10 rows in → 10 values out | e.g. 10 rows in → 1 value out |
| can be used in SELECT, WHERE and ORDER BY | used in SELECT and HAVING, not in WHERE |
| math, string and date functions: ROUND, UCASE, MONTH … | MAX, MIN, AVG, SUM, COUNT |

For this section we use the database **CARSHOWROOM** of a car dealer, with four tables. Prices are stored as DECIMAL(10,2).

```sql
SELECT * FROM INVENTORY;
```

| CarId | CarName | Price | Model | YearManufacture | FuelType | FinalPrice |
|---|---|---|---|---|---|---|
| B001 | Baleno | 567031.00 | Sigma1.2 | 2019 | Petrol | NULL |
| B002 | Baleno | 647858.00 | Delta1.2 | 2018 | Petrol | NULL |
| D001 | Dzire | 582613.00 | LXI | 2017 | Petrol | NULL |
| D002 | Dzire | 673112.00 | VXI | 2018 | Petrol | NULL |
| E001 | EECO | 355205.00 | 5 STR STD | 2017 | CNG | NULL |
| E002 | EECO | 654914.00 | CARE | 2018 | CNG | NULL |
| S001 | SWIFT | 514000.00 | LXI | 2017 | Petrol | NULL |
| S002 | SWIFT | 614000.00 | VXI | 2018 | Petrol | NULL |

FinalPrice is still empty; we will fill it using a function.

```sql
SELECT * FROM CUSTOMER;
```

| CustId | CustName | CustAdd | Phone | Email |
|---|---|---|---|---|
| C0001 | Amit Saha | L-10, Pitampura | 4564587852 | amitsaha2@mymail.in |
| C0002 | Rehnuma | J-12, Saket | 5527688761 | rehnuma@webpost.in |
| C0003 | Charvi | 10/9, FF, Rohini | 6811635425 | charvi123@mymail.in |
| C0004 | Gurpreet | A-10/2, SF, Mayur Vihar | 3511056125 | gur_singh@webpost.in |

```sql
SELECT * FROM SALE;
```

| InvoiceNo | CarId | CustId | SaleDate | PaymentMode | EmpID | SalePrice |
|---|---|---|---|---|---|---|
| I00001 | D001 | C0001 | 2019-01-24 | Credit Card | E004 | 613248.00 |
| I00002 | S001 | C0002 | 2018-12-12 | Online | E001 | 590321.00 |
| I00003 | S002 | C0004 | 2019-01-25 | Cheque | E010 | 604000.00 |
| I00004 | D002 | C0001 | 2018-10-15 | Bank Finance | E007 | 659982.00 |
| I00005 | E001 | C0003 | 2018-12-20 | Credit Card | E002 | 369310.00 |
| I00006 | S002 | C0002 | 2019-01-30 | Bank Finance | E007 | 620214.00 |

```sql
SELECT * FROM EMPLOYEE;
```

| EmpID | EmpName | DOB | DOJ | Designation | Salary |
|---|---|---|---|---|---|
| E001 | Rushil | 1994-07-10 | 2017-12-12 | Salesman | 25550 |
| E002 | Sanjay | 1990-03-12 | 2016-06-05 | Salesman | 33100 |
| E003 | Zohar | 1975-08-30 | 1999-01-08 | Peon | 20000 |
| E004 | Arpit | 1989-06-06 | 2010-12-02 | Salesman | 39100 |
| E006 | Sanjucta | 1985-11-03 | 2012-07-01 | Receptionist | 27350 |
| E007 | Mayank | 1993-04-03 | 2017-01-01 | Salesman | 27352 |
| E010 | Rajkumar | 1987-02-26 | 2013-10-23 | Salesman | 31111 |

### 9.8.1 Single-row functions

### (A) Math (numeric) functions

| Function | Returns | Example | Output |
|---|---|---|---|
| POWER(x, y) or POW(x, y) | x raised to the power y | POWER(2, 3) | 8 |
| ROUND(n, d) | n rounded to d digits after the decimal point; d = 0 if omitted; a negative d rounds to the left of the point | ROUND(2912.564, 1) | 2912.6 |
| MOD(a, b) | remainder when a is divided by b | MOD(21, 2) | 1 |

```sql
SELECT POWER(2, 3), POW(5, 2), ROUND(2912.564, 1), ROUND(283.2), ROUND(2.5), ROUND(567.46, -1), MOD(21, 2), MOD(17, 5);
```

| POWER(2, 3) | POW(5, 2) | ROUND(2912.564, 1) | ROUND(283.2) | ROUND(2.5) | ROUND(567.46, -1) | MOD(21, 2) | MOD(17, 5) |
|---|---|---|---|---|---|---|---|
| 8 | 25 | 2912.6 | 283 | 3 | 570 | 1 | 2 |

How ROUND decides: look at the first digit being dropped; 5 or more rounds up, less than 5 drops. So ROUND(283.2) = 283, ROUND(2.5) = 3 (for exact numbers MySQL rounds a half away from zero), and ROUND(567.46, -1) rounds to the nearest ten, 570.

The showroom charges 12% GST. Show the GST on each car rounded to one decimal place:

```sql
SELECT CarId, Price, ROUND(Price * 0.12, 1) AS GST FROM INVENTORY;
```

| CarId | Price | GST |
|---|---|---|
| B001 | 567031.00 | 68043.7 |
| B002 | 647858.00 | 77743.0 |
| D001 | 582613.00 | 69913.6 |
| D002 | 673112.00 | 80773.4 |
| E001 | 355205.00 | 42624.6 |
| E002 | 654914.00 | 78589.7 |
| S001 | 514000.00 | 61680.0 |
| S002 | 614000.00 | 73680.0 |

Fill the FinalPrice column (price plus GST) and look at the result:

```sql
UPDATE INVENTORY SET FinalPrice = Price + ROUND(Price * 0.12, 1);
```

```sql
SELECT CarId, CarName, Price, FinalPrice FROM INVENTORY;
```

| CarId | CarName | Price | FinalPrice |
|---|---|---|---|
| B001 | Baleno | 567031.00 | 635074.7 |
| B002 | Baleno | 647858.00 | 725601.0 |
| D001 | Dzire | 582613.00 | 652526.6 |
| D002 | Dzire | 673112.00 | 753885.4 |
| E001 | EECO | 355205.00 | 397829.6 |
| E002 | EECO | 654914.00 | 733503.7 |
| S001 | SWIFT | 514000.00 | 575680.0 |
| S002 | SWIFT | 614000.00 | 687680.0 |

For an advertisement, the dealer quotes prices in full thousands. MOD gives the part beyond the last full thousand, which is then knocked off:

```sql
SELECT CarId, Price, MOD(Price, 1000) AS Extra, Price - MOD(Price, 1000) AS Quoted FROM INVENTORY WHERE FuelType = 'CNG';
```

| CarId | Price | Extra | Quoted |
|---|---|---|---|
| E001 | 355205.00 | 205.00 | 355000.00 |
| E002 | 654914.00 | 914.00 | 654000.00 |

### (B) String functions

Positions inside a string are counted from **1**.

| Function | Returns | Example | Output |
|---|---|---|---|
| UCASE(s) / UPPER(s) | s in capital letters | UCASE('Informatics') | INFORMATICS |
| LCASE(s) / LOWER(s) | s in small letters | LCASE('CompuTER') | computer |
| MID(s, p, n) / SUBSTRING(s, p, n) / SUBSTR(s, p, n) | n characters of s starting at position p; with SUBSTRING/SUBSTR, if n is left out, everything from p to the end is returned | MID('Informatics', 3, 4) | form |
| LENGTH(s) | number of characters (strictly, bytes) in s | LENGTH('Hello World') | 11 |
| LEFT(s, n) | first n characters | LEFT('Computer', 4) | Comp |
| RIGHT(s, n) | last n characters | RIGHT('Computer', 3) | ter |
| INSTR(s, t) | position of the first occurrence of t in s; **0 if not found** | INSTR('Informatics', 'for') | 3 |
| LTRIM(s) | s without leading (left) spaces | LTRIM('  DELHI  ') | 'DELHI  ' |
| RTRIM(s) | s without trailing (right) spaces | RTRIM('  DELHI  ') | '  DELHI' |
| TRIM(s) | s without leading and trailing spaces | TRIM('  DELHI  ') | 'DELHI' |

```sql
SELECT UCASE('Informatics Practices'), LCASE('CompuTER'), LENGTH('Hello World'), INSTR('Informatics', 'for'), INSTR('Informatics', 'x');
```

| UCASE('Informatics Practices') | LCASE('CompuTER') | LENGTH('Hello World') | INSTR('Informatics', 'for') | INSTR('Informatics', 'x') |
|---|---|---|---|---|
| INFORMATICS PRACTICES | computer | 11 | 3 | 0 |

```sql
SELECT MID('Informatics', 3, 4), SUBSTRING('Informatics', 5), LEFT('Computer', 4), RIGHT('Computer', 3);
```

| MID('Informatics', 3, 4) | SUBSTRING('Informatics', 5) | LEFT('Computer', 4) | RIGHT('Computer', 3) |
|---|---|---|---|
| form | rmatics | Comp | ter |

Spaces cannot be seen in output, so we check the trim functions with LENGTH. '  DELHI  ' has 2 + 5 + 2 = 9 characters:

```sql
SELECT LENGTH('  DELHI  '), LENGTH(LTRIM('  DELHI  ')), LENGTH(RTRIM('  DELHI  ')), LENGTH(TRIM('  DELHI  '));
```

| LENGTH('  DELHI  ') | LENGTH(LTRIM('  DELHI  ')) | LENGTH(RTRIM('  DELHI  ')) | LENGTH(TRIM('  DELHI  ')) |
|---|---|---|---|
| 9 | 7 | 7 | 5 |

String functions on the CUSTOMER table — names in capitals and their lengths:

```sql
SELECT CustName, UCASE(CustName) AS UpperName, LENGTH(CustName) AS NameLength FROM CUSTOMER;
```

| CustName | UpperName | NameLength |
|---|---|---|
| Amit Saha | AMIT SAHA | 9 |
| Rehnuma | REHNUMA | 7 |
| Charvi | CHARVI | 6 |
| Gurpreet | GURPREET | 8 |

Split each e-mail ID into the user name (before @) and the domain (after @). INSTR finds the @; LEFT takes the part before it, SUBSTRING the part after it:

```sql
SELECT CustName, INSTR(Email, '@') AS AtPos, LEFT(Email, INSTR(Email, '@') - 1) AS UserName, SUBSTRING(Email, INSTR(Email, '@') + 1) AS Domain FROM CUSTOMER;
```

| CustName | AtPos | UserName | Domain |
|---|---|---|---|
| Amit Saha | 10 | amitsaha2 | mymail.in |
| Rehnuma | 8 | rehnuma | webpost.in |
| Charvi | 10 | charvi123 | mymail.in |
| Gurpreet | 10 | gur_singh | webpost.in |

Show the first three digits of each phone number and the last four letters of the address, for customers whose name has an 'a' as the last letter:

```sql
SELECT CustName, LEFT(Phone, 3), RIGHT(CustAdd, 4) FROM CUSTOMER WHERE CustName LIKE '%a';
```

| CustName | LEFT(Phone, 3) | RIGHT(CustAdd, 4) |
|---|---|---|
| Amit Saha | 456 | pura |
| Rehnuma | 552 | aket |

Single-row functions can also appear in WHERE: `SELECT CustName FROM CUSTOMER WHERE LENGTH(CustName) > 7;` gives Amit Saha (9 characters, the space counts) and Gurpreet (8).

### (C) Date functions

| Function | Returns | Example (with '2024-08-15') | Output |
|---|---|---|---|
| NOW() | current date and time of the computer | NOW() | e.g. 2026-12-30 10:42:15 |
| DATE(dt) | date part of a date-time | DATE('2024-08-15 10:30:00') | 2024-08-15 |
| MONTH(d) | month number 1–12 | MONTH('2024-08-15') | 8 |
| MONTHNAME(d) | month name | MONTHNAME('2024-08-15') | August |
| YEAR(d) | year | YEAR('2024-08-15') | 2024 |
| DAY(d) | day of the month 1–31 | DAY('2024-08-15') | 15 |
| DAYNAME(d) | name of the weekday | DAYNAME('2024-08-15') | Thursday |

```sql
SELECT NOW(), DATE(NOW());
```

| NOW() | DATE(NOW()) |
|---|---|
| 2026-12-30 10:42:15 | 2026-12-30 |

(The output depends on the clock of the computer at the moment the query runs, so yours will be different.)

```sql
SELECT DATE('2024-08-15 10:30:00'), MONTH('2024-08-15'), MONTHNAME('2024-08-15'), YEAR('2024-08-15'), DAY('2024-08-15'), DAYNAME('2024-08-15');
```

| DATE('2024-08-15 10:30:00') | MONTH('2024-08-15') | MONTHNAME('2024-08-15') | YEAR('2024-08-15') | DAY('2024-08-15') | DAYNAME('2024-08-15') |
|---|---|---|---|---|---|
| 2024-08-15 | 8 | August | 2024 | 15 | Thursday |

On which weekday did each employee join, and in which month were they born?

```sql
SELECT EmpName, DOJ, DAYNAME(DOJ) AS JoinDay, MONTHNAME(DOB) AS BirthMonth FROM EMPLOYEE;
```

| EmpName | DOJ | JoinDay | BirthMonth |
|---|---|---|---|
| Rushil | 2017-12-12 | Tuesday | July |
| Sanjay | 2016-06-05 | Sunday | March |
| Zohar | 1999-01-08 | Friday | August |
| Arpit | 2010-12-02 | Thursday | June |
| Sanjucta | 2012-07-01 | Sunday | November |
| Mayank | 2017-01-01 | Sunday | April |
| Rajkumar | 2013-10-23 | Wednesday | February |

Employees who joined after 2015, with the year of joining:

```sql
SELECT EmpName, YEAR(DOJ) FROM EMPLOYEE WHERE YEAR(DOJ) > 2015;
```

| EmpName | YEAR(DOJ) |
|---|---|
| Rushil | 2017 |
| Sanjay | 2016 |
| Mayank | 2017 |

Sales made in January (of any year):

```sql
SELECT InvoiceNo, SaleDate, DAY(SaleDate) FROM SALE WHERE MONTH(SaleDate) = 1;
```

| InvoiceNo | SaleDate | DAY(SaleDate) |
|---|---|---|
| I00001 | 2019-01-24 | 24 |
| I00003 | 2019-01-25 | 25 |
| I00006 | 2019-01-30 | 30 |

### 9.8.2 Aggregate functions

Aggregate functions summarise a column. **All of them ignore NULL values**, except `COUNT(*)`, which counts rows.

| Function | Returns |
|---|---|
| MAX(column) | largest value (also works on text and dates) |
| MIN(column) | smallest value |
| AVG(column) | average of the non-NULL values (numbers only) |
| SUM(column) | total of the non-NULL values (numbers only) |
| COUNT(column) | number of non-NULL values in the column |
| COUNT(*) | number of rows, whatever they contain |

```sql
SELECT MAX(Price), MIN(Price), SUM(Price), AVG(Price) FROM INVENTORY;
```

| MAX(Price) | MIN(Price) | SUM(Price) | AVG(Price) |
|---|---|---|---|
| 673112.00 | 355205.00 | 4608733.00 | 576091.625000 |

MySQL shows the average of a DECIMAL(10,2) column with four extra decimal places. Some more:

```sql
SELECT COUNT(*) AS TotalSales, COUNT(DISTINCT CustId) AS Customers, MAX(SaleDate), MIN(SaleDate) FROM SALE;
```

| TotalSales | Customers | MAX(SaleDate) | MIN(SaleDate) |
|---|---|---|---|
| 6 | 4 | 2019-01-30 | 2018-10-15 |

Total and average sale amount of cars sold on bank finance:

```sql
SELECT SUM(SalePrice), AVG(SalePrice) FROM SALE WHERE PaymentMode = 'Bank Finance';
```

| SUM(SalePrice) | AVG(SalePrice) |
|---|---|
| 1280196.00 | 640098.000000 |

### COUNT(*) vs COUNT(column) — the effect of NULL

In the OFFICE database three employees have a NULL bonus.

```sql
SELECT COUNT(*), COUNT(Bonus), SUM(Bonus), AVG(Bonus) FROM EMPLOYEE;
```

| COUNT(*) | COUNT(Bonus) | SUM(Bonus) | AVG(Bonus) |
|---|---|---|---|
| 10 | 7 | 3525 | 503.5714 |

- COUNT(*) counts all 10 rows; COUNT(Bonus) counts only the 7 non-NULL bonuses.
- AVG(Bonus) = 3525 / 7 = 503.5714 — it divides by 7, not 10, because NULLs are ignored. If NULL were treated as 0, the average would be 3525 / 10 = 352.5.

An aggregate function cannot be placed directly in WHERE (`WHERE Salary > AVG(Salary)` is an error); conditions on aggregates go in HAVING (next section).

## 9.9 GROUP BY clause in SQL

Often we want a summary **for each category**: number of cars sold by each salesman, total sale for each payment mode. `GROUP BY column` collects the rows having the same value in that column into one group, and an aggregate function then gives one value per group. The output has **one row per group**.

```sql
SELECT column, aggregate_function(column)
FROM table
[WHERE condition on rows]
GROUP BY column
[HAVING condition on groups]
[ORDER BY ...];
```

Rule: every column in the SELECT list must either be in GROUP BY or be inside an aggregate function. (MySQL 8 rejects `SELECT PaymentMode, CustId, COUNT(*) FROM SALE GROUP BY PaymentMode;` because CustId has several values in a group.)

**Note on row order:** MySQL does not promise any particular order for grouped output unless you add ORDER BY. Grouped results below are shown sorted on the grouping column.

How many times has each car been sold?

```sql
SELECT CarId, COUNT(*) FROM SALE GROUP BY CarId;
```

| CarId | COUNT(*) |
|---|---|
| D001 | 1 |
| D002 | 1 |
| E001 | 1 |
| S001 | 1 |
| S002 | 2 |

Number of sales and total amount for each payment mode:

```sql
SELECT PaymentMode, COUNT(*) AS NoOfSales, SUM(SalePrice) AS Amount FROM SALE GROUP BY PaymentMode;
```

| PaymentMode | NoOfSales | Amount |
|---|---|---|
| Bank Finance | 2 | 1280196.00 |
| Cheque | 1 | 604000.00 |
| Credit Card | 2 | 982558.00 |
| Online | 1 | 590321.00 |

![GROUP BY PaymentMode: the six SALE rows fall into four groups, and COUNT and SUM give one row per group](diagrams/c12-computer-science/ch10-group-by.svg)

Number of cars of each fuel type, with average price:

```sql
SELECT FuelType, COUNT(*), AVG(Price) FROM INVENTORY GROUP BY FuelType;
```

| FuelType | COUNT(*) | AVG(Price) |
|---|---|---|
| CNG | 2 | 505059.500000 |
| Petrol | 6 | 599769.000000 |

Sales in each month (grouping on a function):

```sql
SELECT MONTHNAME(SaleDate) AS Month, COUNT(*) FROM SALE GROUP BY MONTHNAME(SaleDate) ORDER BY COUNT(*) DESC, Month;
```

| Month | COUNT(*) |
|---|---|
| January | 3 |
| December | 2 |
| October | 1 |

### HAVING clause

**WHERE** filters individual rows *before* grouping; **HAVING** filters groups *after* grouping, so HAVING can use aggregate functions.

Customers who bought more than one car:

```sql
SELECT CustId, COUNT(*) FROM SALE GROUP BY CustId HAVING COUNT(*) > 1;
```

| CustId | COUNT(*) |
|---|---|
| C0001 | 2 |
| C0002 | 2 |

Salesmen whose total sales exceed 6,00,000 (ordered by total):

```sql
SELECT EmpID, COUNT(*), SUM(SalePrice) FROM SALE GROUP BY EmpID HAVING SUM(SalePrice) > 600000 ORDER BY SUM(SalePrice);
```

| EmpID | COUNT(*) | SUM(SalePrice) |
|---|---|---|
| E010 | 1 | 604000.00 |
| E004 | 1 | 613248.00 |
| E007 | 2 | 1280196.00 |

All the clauses together (OFFICE database): ignore employees earning 15000 or less, group by department, keep departments with at least two such employees, list in order of department:

```sql
SELECT DeptId, COUNT(*), AVG(Salary) FROM EMPLOYEE WHERE Salary > 15000 GROUP BY DeptId HAVING COUNT(*) >= 2 ORDER BY DeptId;
```

| DeptId | COUNT(*) | AVG(Salary) |
|---|---|---|
| D01 | 2 | 52500.0000 |
| D04 | 2 | 30500.0000 |
| D05 | 2 | 39500.0000 |

Trace: WHERE removes Aaliya (10000) and Vergese (15000). D01 keeps Kritika and Shabbir (2), D02 only Sanya (1, dropped by HAVING), D03 only Joseph (1, dropped), D04 Gurpreet and Daribha (2), D05 Nachaobi and Tanya (2).

| WHERE | HAVING |
|---|---|
| works on individual rows, before grouping | works on groups, after grouping |
| cannot contain aggregate functions | usually contains aggregate functions |
| can be used without GROUP BY | normally used with GROUP BY |

## 9.10 Operations on relations

Relational algebra defines operations that take relations as input and give a new relation as output. Suppose a school keeps the students of its Dance club and its Music club in two tables with the same structure. A student such as Mahira may be in both.

```sql
SELECT * FROM DANCE;
```

| SNo | Name | Class |
|---|---|---|
| 1 | Aastha | 7A |
| 2 | Mahira | 6A |
| 3 | Mohit | 7B |
| 4 | Sanjay | 7A |

```sql
SELECT * FROM MUSIC;
```

| SNo | Name | Class |
|---|---|---|
| 1 | Mehak | 8A |
| 2 | Mahira | 6A |
| 3 | Lavanya | 7A |
| 4 | Sanjay | 7A |
| 5 | Abhay | 8A |

UNION, INTERSECT and MINUS are **set operations**. They need the two relations to be **union-compatible**: the same number of attributes, with matching domains (data types), taken in the same order.

### UNION (∪)

DANCE ∪ MUSIC contains every row that is in DANCE, in MUSIC or in both. Duplicate rows appear only once.

```sql
SELECT * FROM DANCE
UNION
SELECT * FROM MUSIC;
```

| SNo | Name | Class |
|---|---|---|
| 1 | Aastha | 7A |
| 2 | Mahira | 6A |
| 3 | Mohit | 7B |
| 4 | Sanjay | 7A |
| 1 | Mehak | 8A |
| 3 | Lavanya | 7A |
| 5 | Abhay | 8A |

(2, Mahira, 6A) and (4, Sanjay, 7A) are in both tables but appear once — 4 + 5 − 2 = 7 rows. `UNION ALL` keeps duplicates and would give 9 rows.

### INTERSECT (∩)

DANCE ∩ MUSIC contains only the rows present in **both** relations — students in both clubs.

| SNo | Name | Class |
|---|---|---|
| 2 | Mahira | 6A |
| 4 | Sanjay | 7A |

### MINUS (set difference, −)

DANCE − MUSIC contains the rows of DANCE that are **not** in MUSIC — students only in the Dance club. Note that DANCE − MUSIC and MUSIC − DANCE are different.

| SNo | Name | Class |
|---|---|---|
| 1 | Aastha | 7A |
| 3 | Mohit | 7B |

MUSIC − DANCE would give (1, Mehak, 8A), (3, Lavanya, 7A) and (5, Abhay, 8A).

**MySQL note:** MySQL has supported UNION for a long time. INTERSECT and EXCEPT (MySQL's keyword for MINUS) were added only in MySQL 8.0.31; the keyword MINUS itself is used by Oracle, not MySQL. In MySQL 8.0.31 or later:

```sql
SELECT * FROM DANCE INTERSECT SELECT * FROM MUSIC;
SELECT * FROM DANCE EXCEPT SELECT * FROM MUSIC;
```

These two statements give exactly the INTERSECT and MINUS results shown above. (The UNION, INTERSECT and EXCEPT outputs shown here were also checked by running the queries.)

### Cartesian product (×)

The **Cartesian product** of two relations pairs **every** row of the first with **every** row of the second. The relations need not be union-compatible.

- Degree of A × B = degree of A + degree of B
- Cardinality of A × B = cardinality of A × cardinality of B

For DANCE × MUSIC: degree 3 + 3 = 6, cardinality 4 × 5 = 20.

```sql
SELECT * FROM DANCE, MUSIC;
```

| SNo | Name | Class | SNo | Name | Class |
|---|---|---|---|---|---|
| 1 | Aastha | 7A | 1 | Mehak | 8A |
| 1 | Aastha | 7A | 2 | Mahira | 6A |
| 1 | Aastha | 7A | 3 | Lavanya | 7A |
| 1 | Aastha | 7A | 4 | Sanjay | 7A |
| 1 | Aastha | 7A | 5 | Abhay | 8A |
| 2 | Mahira | 6A | 1 | Mehak | 8A |
| 2 | Mahira | 6A | 2 | Mahira | 6A |
| 2 | Mahira | 6A | 3 | Lavanya | 7A |
| 2 | Mahira | 6A | 4 | Sanjay | 7A |
| 2 | Mahira | 6A | 5 | Abhay | 8A |
| 3 | Mohit | 7B | 1 | Mehak | 8A |
| 3 | Mohit | 7B | 2 | Mahira | 6A |
| 3 | Mohit | 7B | 3 | Lavanya | 7A |
| 3 | Mohit | 7B | 4 | Sanjay | 7A |
| 3 | Mohit | 7B | 5 | Abhay | 8A |
| 4 | Sanjay | 7A | 1 | Mehak | 8A |
| 4 | Sanjay | 7A | 2 | Mahira | 6A |
| 4 | Sanjay | 7A | 3 | Lavanya | 7A |
| 4 | Sanjay | 7A | 4 | Sanjay | 7A |
| 4 | Sanjay | 7A | 5 | Abhay | 8A |

*20 rows in set*

Most of these rows are meaningless pairings; the product becomes useful only when we keep the pairs that satisfy a condition — that is a join (next section). The row order of a Cartesian product is not fixed and may differ on your computer; the set of rows is the same.

> **Quick check:** If A has 3 columns and 10 rows and B has 4 columns and 0 rows, what are the degree and cardinality of A × B? *Answer:* degree 7, cardinality 0 — an empty relation gives an empty product.

## 9.11 Using two relations in a query

Real queries usually need data from more than one table: the name of a uniform comes from one table and its price from another. A shop selling school uniforms keeps the database **SchoolUniform** with two relations. UCode is the primary key of UNIFORM and (UCode, Size) is the composite primary key of COST. COST.UCode holds the codes of UNIFORM items (Exercise 6 turns it into a proper foreign key).

```sql
SELECT * FROM UNIFORM;
```

| UCode | UName | UColor |
|---|---|---|
| 1 | Shirt | White |
| 2 | Pant | Grey |
| 3 | Tie | Blue |

```sql
SELECT * FROM COST;
```

| UCode | Size | Price |
|---|---|---|
| 1 | L | 580 |
| 1 | M | 500 |
| 2 | L | 890 |
| 2 | M | 810 |

### 9.11.1 Cartesian product on two tables

Writing two tables in FROM, separated by a comma, gives their Cartesian product: 3 × 4 = 12 rows and 3 + 3 = 6 columns. When both tables have a column with the same name, the output shows both, and in a query we must write *table.column* (or *alias.column*) to say which one we mean.

```sql
SELECT * FROM UNIFORM, COST;
```

| UCode | UName | UColor | UCode | Size | Price |
|---|---|---|---|---|---|
| 1 | Shirt | White | 1 | L | 580 |
| 1 | Shirt | White | 1 | M | 500 |
| 1 | Shirt | White | 2 | L | 890 |
| 1 | Shirt | White | 2 | M | 810 |
| 2 | Pant | Grey | 1 | L | 580 |
| 2 | Pant | Grey | 1 | M | 500 |
| 2 | Pant | Grey | 2 | L | 890 |
| 2 | Pant | Grey | 2 | M | 810 |
| 3 | Tie | Blue | 1 | L | 580 |
| 3 | Tie | Blue | 1 | M | 500 |
| 3 | Tie | Blue | 2 | L | 890 |
| 3 | Tie | Blue | 2 | M | 810 |

*12 rows in set*

MySQL also accepts `SELECT * FROM UNIFORM CROSS JOIN COST;` and `SELECT * FROM UNIFORM JOIN COST;` (no condition) for the same product.

### 9.11.2 JOIN on two tables

A **join** combines rows of two tables that satisfy a **join condition**. The condition usually equates the foreign key of one table with the primary key of the other.

**(a) Cartesian product with a WHERE condition.** Keep only the pairs where the uniform codes match. Table aliases U and C keep the query short:

```sql
SELECT * FROM UNIFORM U, COST C WHERE U.UCode = C.UCode;
```

| UCode | UName | UColor | UCode | Size | Price |
|---|---|---|---|---|---|
| 1 | Shirt | White | 1 | L | 580 |
| 1 | Shirt | White | 1 | M | 500 |
| 2 | Pant | Grey | 2 | L | 890 |
| 2 | Pant | Grey | 2 | M | 810 |

Only 4 of the 12 rows survive. A join whose condition uses only the equality operator `=` is called an **equi-join**. Notice that UCode appears twice in its output.

**(b) JOIN … ON.** The explicit JOIN keyword gives the same equi-join; the condition goes after ON:

```sql
SELECT * FROM UNIFORM U JOIN COST C ON U.UCode = C.UCode;
```

| UCode | UName | UColor | UCode | Size | Price |
|---|---|---|---|---|---|
| 1 | Shirt | White | 1 | L | 580 |
| 1 | Shirt | White | 1 | M | 500 |
| 2 | Pant | Grey | 2 | L | 890 |
| 2 | Pant | Grey | 2 | M | 810 |

We can select particular columns and add further conditions:

```sql
SELECT U.UCode, UName, UColor, Size, Price FROM UNIFORM U, COST C WHERE U.UCode = C.UCode AND Size = 'M';
```

| UCode | UName | UColor | Size | Price |
|---|---|---|---|---|
| 1 | Shirt | White | M | 500 |
| 2 | Pant | Grey | M | 810 |

Here UName, UColor, Size and Price exist in only one table, so no prefix is needed, but UCode must be written as U.UCode or C.UCode — plain `UCode` gives an "ambiguous column" error.

**(c) NATURAL JOIN.** A natural join joins on **all columns with the same name** in both tables, using equality, and shows each such common column **only once**. No condition is written.

```sql
SELECT * FROM UNIFORM NATURAL JOIN COST;
```

| UCode | UName | UColor | Size | Price |
|---|---|---|---|---|
| 1 | Shirt | White | L | 580 |
| 1 | Shirt | White | M | 500 |
| 2 | Pant | Grey | L | 890 |
| 2 | Pant | Grey | M | 810 |

The result has 5 columns instead of 6: the duplicate UCode is gone.

![Cartesian product pairs all 3 × 4 rows of UNIFORM and COST (12 rows); the equi-join keeps only the 4 pairs whose UCode values match](diagrams/c12-computer-science/ch10-joins.svg)

A join on the CARSHOWROOM tables — invoice, customer name and sale price:

```sql
SELECT S.InvoiceNo, C.CustName, S.SalePrice FROM SALE S, CUSTOMER C WHERE S.CustId = C.CustId ORDER BY S.InvoiceNo;
```

| InvoiceNo | CustName | SalePrice |
|---|---|---|
| I00001 | Amit Saha | 613248.00 |
| I00002 | Rehnuma | 590321.00 |
| I00003 | Gurpreet | 604000.00 |
| I00004 | Amit Saha | 659982.00 |
| I00005 | Charvi | 369310.00 |
| I00006 | Rehnuma | 620214.00 |

Joins and GROUP BY together — number of cars and total amount sold by each salesman, with their names:

```sql
SELECT E.EmpName, COUNT(*), SUM(S.SalePrice) FROM SALE S, EMPLOYEE E WHERE S.EmpID = E.EmpID GROUP BY E.EmpName ORDER BY E.EmpName;
```

| EmpName | COUNT(*) | SUM(S.SalePrice) |
|---|---|---|
| Arpit | 1 | 613248.00 |
| Mayank | 2 | 1280196.00 |
| Rajkumar | 1 | 604000.00 |
| Rushil | 1 | 590321.00 |
| Sanjay | 1 | 369310.00 |

| | Cartesian product | Equi-join | Natural join |
|---|---|---|---|
| Condition | none | written by us, using `=` | none written; equality on all same-named columns |
| Rows | m × n | only matching pairs | only matching pairs |
| Common column in output | appears twice | appears twice | appears once |

> **Quick check:** Why is the Cartesian product of large tables avoided? *Answer:* two tables of 1,000 rows each give 10,00,000 rows, almost all meaningless. Always give a join condition when using two tables.

## CBSE-style query practice

This set imitates the board's "write the output" and "write the query" questions. Study the two tables, cover the outputs and attempt each query yourself first. In STAFF, Meena Iyer's salary is not yet fixed (NULL). DEPARTMENT has no row for D4, and no staff member works in D5.

```sql
SELECT * FROM STAFF;
```

| SID | SName | Dept | Gender | Salary | DOJ | City |
|---|---|---|---|---|---|---|
| S01 | Ritu Sharma | D1 | F | 52000 | 2015-06-12 | Delhi |
| S02 | Arjun Mehta | D2 | M | 45000 | 2018-11-03 | Mumbai |
| S03 | Nisha Rao | D1 | F | 61000 | 2012-02-20 | Chennai |
| S04 | Kabir Khan | D3 | M | 38000 | 2020-07-15 | Delhi |
| S05 | Meena Iyer | D2 | F | NULL | 2021-01-10 | Pune |
| S06 | Vikram Singh | D3 | M | 47000 | 2016-09-25 | Jaipur |
| S07 | Tanvi Joshi | D1 | F | 39500 | 2019-04-01 | Mumbai |
| S08 | Rohan Das | D4 | M | 55000 | 2014-12-08 | Kolkata |

```sql
SELECT * FROM DEPARTMENT;
```

| Dept | DName | Floor |
|---|---|---|
| D1 | Sales | 2 |
| D2 | Accounts | 1 |
| D3 | Marketing | 3 |
| D5 | HR | 1 |

**Q1.**

```sql
SELECT Dept, COUNT(*) FROM STAFF GROUP BY Dept;
```

| Dept | COUNT(*) |
|---|---|
| D1 | 3 |
| D2 | 2 |
| D3 | 2 |
| D4 | 1 |

**Q2.**

```sql
SELECT Dept, MAX(Salary), MIN(Salary) FROM STAFF GROUP BY Dept HAVING COUNT(*) > 2;
```

| Dept | MAX(Salary) | MIN(Salary) |
|---|---|---|
| D1 | 61000 | 39500 |

Only D1 has more than two members.

**Q3.**

```sql
SELECT SName, Salary FROM STAFF WHERE Salary BETWEEN 40000 AND 55000 ORDER BY Salary DESC;
```

| SName | Salary |
|---|---|
| Rohan Das | 55000 |
| Ritu Sharma | 52000 |
| Vikram Singh | 47000 |
| Arjun Mehta | 45000 |

Both ends are included, so 55000 (Rohan Das) appears; the NULL salary never satisfies BETWEEN.

**Q4.**

```sql
SELECT SName, City FROM STAFF WHERE SName LIKE '%a';
```

| SName | City |
|---|---|
| Ritu Sharma | Delhi |
| Arjun Mehta | Mumbai |

**Q5.**

```sql
SELECT SName, City FROM STAFF WHERE City IN ('Delhi', 'Mumbai') AND Gender = 'F';
```

| SName | City |
|---|---|
| Ritu Sharma | Delhi |
| Tanvi Joshi | Mumbai |

**Q6.**

```sql
SELECT COUNT(*), COUNT(Salary), AVG(Salary) FROM STAFF;
```

| COUNT(*) | COUNT(Salary) | AVG(Salary) |
|---|---|---|
| 8 | 7 | 48214.2857 |

AVG divides the total 337500 by 7 (the NULL is ignored), giving 48214.2857.

**Q7.**

```sql
SELECT SID, SName FROM STAFF WHERE Salary IS NULL;
```

| SID | SName |
|---|---|
| S05 | Meena Iyer |

**Q8.**

```sql
SELECT DISTINCT City FROM STAFF WHERE Dept <> 'D1';
```

| City |
|---|
| Mumbai |
| Delhi |
| Pune |
| Jaipur |
| Kolkata |

**Q9.**

```sql
SELECT UCASE(LEFT(SName, 4)), LENGTH(SName), INSTR(SName, ' ') FROM STAFF WHERE Dept = 'D3';
```

| UCASE(LEFT(SName, 4)) | LENGTH(SName) | INSTR(SName, ' ') |
|---|---|---|
| KABI | 10 | 6 |
| VIKR | 12 | 7 |

**Q10.**

```sql
SELECT SName, YEAR(DOJ), MONTHNAME(DOJ) FROM STAFF WHERE YEAR(DOJ) < 2016;
```

| SName | YEAR(DOJ) | MONTHNAME(DOJ) |
|---|---|---|
| Ritu Sharma | 2015 | June |
| Nisha Rao | 2012 | February |
| Rohan Das | 2014 | December |

**Q11.**

```sql
SELECT S.SName, D.DName FROM STAFF S, DEPARTMENT D WHERE S.Dept = D.Dept AND S.Gender = 'F';
```

| SName | DName |
|---|---|
| Ritu Sharma | Sales |
| Nisha Rao | Sales |
| Meena Iyer | Accounts |
| Tanvi Joshi | Sales |

**Q12.**

```sql
SELECT SName, Dept, DName, Floor FROM STAFF NATURAL JOIN DEPARTMENT WHERE Salary > 45000;
```

| SName | Dept | DName | Floor |
|---|---|---|---|
| Ritu Sharma | D1 | Sales | 2 |
| Nisha Rao | D1 | Sales | 2 |
| Vikram Singh | D3 | Marketing | 3 |

Rohan Das (55000) is missing because his department D4 has no matching row in DEPARTMENT.

**Q13.**

```sql
SELECT D.DName, COUNT(*), SUM(S.Salary) FROM STAFF S, DEPARTMENT D WHERE S.Dept = D.Dept GROUP BY D.DName ORDER BY D.DName;
```

| DName | COUNT(*) | SUM(S.Salary) |
|---|---|---|
| Accounts | 2 | 45000 |
| Marketing | 2 | 85000 |
| Sales | 3 | 152500 |

SUM ignores Meena Iyer's NULL, but COUNT(*) still counts her row in Accounts.

**Q14.**

```sql
SELECT COUNT(*) FROM STAFF, DEPARTMENT;
```

| COUNT(*) |
|---|
| 32 |

No join condition, so this counts the Cartesian product: 8 × 4 = 32.

**Q15.**

```sql
SELECT Gender, COUNT(Salary), ROUND(AVG(Salary)) FROM STAFF GROUP BY Gender;
```

| Gender | COUNT(Salary) | ROUND(AVG(Salary)) |
|---|---|---|
| F | 3 | 50833 |
| M | 4 | 46250 |

For F: (52000 + 61000 + 39500) / 3 = 50833.33…, rounded to 50833. For M: 185000 / 4 = 46250.

## NCERT activities and Think and Reflect (answered)

The NCERT chapter has short Activity and Think and Reflect boxes between its sections. Each one is answered below, in NCERT order, using this chapter's tables.

**Activity 9.1 — Database types other than RDBMS.** Besides relational databases, there are:

- *hierarchical* databases, which store records in a tree of parent and child records (IBM's IMS is the classic example);
- *network* databases, in which a record can have several parents;
- *object-oriented* databases, which store objects with their attributes and methods;
- *NoSQL* databases: document stores (MongoDB), key–value stores (Redis), column-family stores (Cassandra) and graph databases (Neo4j).

**Activity 9.2 — More MySQL data types.**

| Group | Types | Notes |
|---|---|---|
| Integer | TINYINT (1 byte), SMALLINT (2), MEDIUMINT (3), INT/INTEGER (4), BIGINT (8) | each can be UNSIGNED, which gives non-negative values only and doubles the upper limit |
| Fractional | FLOAT (4 bytes, approximate), DOUBLE (8 bytes, approximate), DECIMAL(p, s) (exact) | use DECIMAL for money |
| Text | CHAR, VARCHAR, TEXT, ENUM('a','b',…), SET | ENUM allows exactly one value from a fixed list |
| Date/time | DATE, TIME, DATETIME, TIMESTAMP, YEAR | DATETIME is 'YYYY-MM-DD hh:mm:ss' |
| Binary | BLOB, BINARY, VARBINARY | images or files stored as bytes |
| Others | BOOLEAN (a synonym for TINYINT(1)) | stores 0 for false and 1 for true |

**Think and Reflect — Which two constraints together act as a primary key?** NOT NULL and UNIQUE. NOT NULL makes sure every row has a value, and UNIQUE makes sure no two rows share it, which is exactly what a primary key needs. A table can still have only one PRIMARY KEY, though. Any other NOT NULL UNIQUE columns are its alternate keys.

**Think and Reflect — CHAR or VARCHAR for a mobile number?** CHAR(10). Every Indian mobile number has exactly 10 digits, so fixed-length CHAR wastes no space and checks are simpler. VARCHAR only helps when lengths vary. A numeric type is also wrong here: we never do arithmetic on phone numbers, and 9818184855 is larger than the INT limit of 2147483647.

**Activity 9.3 — List the databases and confirm StudentAttendance is there.**

```sql
SHOW DATABASES;
```

| Database |
|---|
| information_schema |
| mysql |
| performance_schema |
| studentattendance |
| sys |

Besides MySQL's own system databases, the list contains studentattendance, so `CREATE DATABASE` worked. The exact list depends on the computer, and on Windows names are shown in lower case.

**Activity 9.4 — Create GUARDIAN and ATTENDANCE without constraints and describe them.** The CREATE TABLE statements are the ones given in 9.4.2.

```sql
DESCRIBE GUARDIAN;
```

| Field | Type | Null | Key | Default | Extra |
|---|---|---|---|---|---|
| GUID | char(12) | YES | | NULL | |
| GName | varchar(20) | YES | | NULL | |
| GPhone | char(10) | YES | | NULL | |
| GAddress | varchar(30) | YES | | NULL | |

```sql
DESCRIBE ATTENDANCE;
```

| Field | Type | Null | Key | Default | Extra |
|---|---|---|---|---|---|
| AttendanceDate | date | YES | | NULL | |
| RollNumber | int | YES | | NULL | |
| AttendanceStatus | char(1) | YES | | NULL | |

The Key column is empty and every column allows NULL, because no constraint has been added yet.

**Activity 9.5 — Referencing and referenced tables for the foreign key in ATTENDANCE.** In `ALTER TABLE ATTENDANCE ADD FOREIGN KEY (RollNumber) REFERENCES STUDENT (RollNumber);`:

- ATTENDANCE is the **referencing** (child) table, because it holds the foreign key;
- STUDENT is the **referenced** (parent) table, and its primary key RollNumber is the column being referred to.

So attendance can be recorded only for a roll number that already exists in STUDENT.

**Think and Reflect — Name the foreign keys.**

- ATTENDANCE: RollNumber, which refers to STUDENT(RollNumber).
- STUDENT: GUID, which refers to GUARDIAN(GUID).
- GUARDIAN: none. It refers to no other table, so it is only ever a parent table, which is why its rows must be inserted first.

**Think and Reflect — Range of an INT income attribute.** A signed INT takes 4 bytes, so its range is −2147483648 (−2³¹) to 2147483647 (2³¹ − 1). An income cannot be negative, so `Income INT UNSIGNED` would be sensible: its range is 0 to 4294967295. For larger amounts use BIGINT, or DECIMAL if paise are needed.

**Activity 9.6 — Insert the remaining guardians.** These are the three rows given with all values in 9.5.1:

```sql
INSERT INTO GUARDIAN VALUES ('111111111111', 'Pema Bhutia', '7110047139', 'Flat 5, Hill View Apts, Shimla');
INSERT INTO GUARDIAN VALUES ('101010101010', 'Hitesh Shah', '9818184855', '26/77, Patel Nagar, Ahmedabad');
INSERT INTO GUARDIAN VALUES ('466444444666', 'Sujata Pillai', '3802643251', 'H-13, Anna Nagar, Madurai');
```

MySQL replies `Query OK, 1 row affected` to each. After Denzil Dsouza's row is also added, GUARDIAN holds the five rows shown in 9.5.1.

**Activity 9.7 — Insert the remaining students.** Roll numbers 1 and 2 are already in the table, so these are the other four:

```sql
INSERT INTO STUDENT VALUES (3, 'Taleem Shah', '2002-02-28', NULL);
INSERT INTO STUDENT VALUES (4, 'John Dsouza', '2003-08-18', '333333333333');
INSERT INTO STUDENT VALUES (5, 'Ali Shah', '2003-07-05', '101010101010');
INSERT INTO STUDENT VALUES (6, 'Manika Pillai', '2002-03-10', '466444444666');
```

Each GUID must already be in GUARDIAN, or be NULL. The resulting six-row STUDENT table is shown in 9.5.1.

**Think and Reflect — Column order unknown? Can a roll number repeat?** If we do not know the order in which the columns were created, we use the form that names the columns, for example `INSERT INTO STUDENT (SName, RollNumber, GUID, SDateofBirth) VALUES ('Ria Sen', 7, NULL, '2003-02-11');`. Each value goes into the column named in the same position, whatever the table's own column order is. A roll number cannot repeat: RollNumber is the primary key, so `INSERT INTO STUDENT VALUES (1, …)` is rejected as a duplicate while roll 1 exists.

**Think and Reflect — Everyday situations where storing and querying data helps.**

- A school finds students whose attendance is below 75%.
- A library lists books that are overdue.
- A shop checks which items are running out of stock.
- A bank prints a month's transactions for one account.
- A railway shows the seats still available on a train.
- A hospital looks up a patient's earlier visits.
- A phone lists the calls made to one contact.

In each case the data is stored once and many different questions are answered from it with queries.

**Think and Reflect — Does changing the case of a name in WHERE change the result?** No. MySQL's default collation compares text without regard to case, so these two queries return the same row:

```sql
SELECT * FROM EMPLOYEE WHERE Ename = 'kritika';
```

| EmpNo | Ename | Salary | Bonus | DeptId |
|---|---|---|---|---|
| 102 | Kritika | 60000 | 123 | D01 |

`WHERE Ename = 'KRITIKA'` and `WHERE Ename = 'Kritika'` give the same output. (A column defined with a binary or case-sensitive collation would behave differently.)

**Activity 9.8 — BETWEEN compared with AND and with OR.** The BETWEEN query of 9.6.2 (D) returned six employees. The same condition written with AND gives exactly the same rows, because BETWEEN includes both ends:

```sql
SELECT Ename, Salary FROM EMPLOYEE WHERE Salary >= 20000 AND Salary <= 50000;
```

| Ename | Salary |
|---|---|
| Shabbir | 45000 |
| Joseph | 34000 |
| Sanya | 48000 |
| Nachaobi | 29000 |
| Daribha | 42000 |
| Tanya | 50000 |

Change AND to OR and the meaning changes completely:

```sql
SELECT Ename, Salary FROM EMPLOYEE WHERE Salary >= 20000 OR Salary <= 50000;
```

| Ename | Salary |
|---|---|
| Aaliya | 10000 |
| Kritika | 60000 |
| Shabbir | 45000 |
| Gurpreet | 19000 |
| Joseph | 34000 |
| Sanya | 48000 |
| Vergese | 15000 |
| Nachaobi | 29000 |
| Daribha | 42000 |
| Tanya | 50000 |

With AND a row must satisfy both conditions, so only salaries inside the range qualify. With OR one condition is enough, and every salary is either at least 20000 or at most 50000, so all 10 rows appear. In the same way, `DeptId = 'D01' OR DeptId = 'D02' OR DeptId = 'D04'` gives the same seven rows as `DeptId IN ('D01', 'D02', 'D04')`. Writing AND there would give no rows, because one employee cannot be in two departments.

**Activity 9.9 — ORDER BY on two columns.** The first query sorts departments in descending order and, within a department, bonus in ascending order. In ascending order MySQL lists NULL before any value.

```sql
SELECT DeptId, Ename, Bonus FROM EMPLOYEE ORDER BY DeptId DESC, Bonus;
```

| DeptId | Ename | Bonus |
|---|---|---|
| D05 | Nachaobi | NULL |
| D05 | Tanya | 467 |
| D04 | Daribha | NULL |
| D04 | Gurpreet | 565 |
| D03 | Joseph | 875 |
| D02 | Aaliya | 234 |
| D02 | Sanya | 695 |
| D01 | Vergese | NULL |
| D01 | Kritika | 123 |
| D01 | Shabbir | 566 |

The second sorts cars by name, and the costlier model of the same car comes first:

```sql
SELECT CarName, Model, Price FROM INVENTORY ORDER BY CarName, Price DESC;
```

| CarName | Model | Price |
|---|---|---|
| Baleno | Delta1.2 | 647858.00 |
| Baleno | Sigma1.2 | 567031.00 |
| Dzire | VXI | 673112.00 |
| Dzire | LXI | 582613.00 |
| EECO | CARE | 654914.00 |
| EECO | 5 STR STD | 355205.00 |
| SWIFT | VXI | 614000.00 |
| SWIFT | LXI | 514000.00 |

**Think and Reflect — LIKE compared with searching phone contacts.** Typing "ra" in the phone's contact search lists Rahul, Rajesh and Tara, that is, every name containing "ra". That is the same as `WHERE Name LIKE '%ra%'`. A search that only matches the start of a name is like `LIKE 'ra%'`. Like MySQL's default comparison, the phone ignores case. LIKE is more exact, though: with `_` we can fix the number of characters (`'R____'` for five-letter names starting with R). A phone search usually also matches surnames and numbers, while LIKE checks only the column we name.

**Activity 9.10 — Commission on SALE, and credit-card sales.** NCERT's SALE table also records the salesperson's commission, 12% of the sale price. Add the column and fill it first:

```sql
ALTER TABLE SALE ADD Commission DECIMAL(10,2);
UPDATE SALE SET Commission = 12/100 * SalePrice;
```

```sql
SELECT InvoiceNo, SalePrice, Commission FROM SALE;
```

| InvoiceNo | SalePrice | Commission |
|---|---|---|
| I00001 | 613248.00 | 73589.76 |
| I00002 | 590321.00 | 70838.52 |
| I00003 | 604000.00 | 72480.00 |
| I00004 | 659982.00 | 79197.84 |
| I00005 | 369310.00 | 44317.20 |
| I00006 | 620214.00 | 74425.68 |

(a) Show InvoiceNo and the commission rounded to zero decimal places:

```sql
SELECT InvoiceNo, ROUND(Commission, 0) FROM SALE;
```

| InvoiceNo | ROUND(Commission, 0) |
|---|---|
| I00001 | 73590 |
| I00002 | 70839 |
| I00003 | 72480 |
| I00004 | 79198 |
| I00005 | 44317 |
| I00006 | 74426 |

(b) Show the sales paid by credit card:

```sql
SELECT InvoiceNo, CarId, CustId, SaleDate, SalePrice FROM SALE WHERE PaymentMode = 'Credit Card';
```

| InvoiceNo | CarId | CustId | SaleDate | SalePrice |
|---|---|---|---|---|
| I00001 | D001 | C0001 | 2019-01-24 | 613248.00 |
| I00005 | E001 | C0003 | 2018-12-20 | 369310.00 |

**Activity 9.11 — Upper case and substrings on INVENTORY.** (a) Show car names in capitals for cars whose name starts with B:

```sql
SELECT CarId, UCASE(CarName) FROM INVENTORY WHERE CarName LIKE 'B%';
```

| CarId | UCASE(CarName) |
|---|---|
| B001 | BALENO |
| B002 | BALENO |

(b) If a model name is longer than 4 characters, show it from the 3rd character to the end:

```sql
SELECT CarId, Model, SUBSTRING(Model, 3) FROM INVENTORY WHERE LENGTH(Model) > 4;
```

| CarId | Model | SUBSTRING(Model, 3) |
|---|---|---|
| B001 | Sigma1.2 | gma1.2 |
| B002 | Delta1.2 | lta1.2 |
| E001 | 5 STR STD | STR STD |

In '5 STR STD' the 2nd character is a space, so the substring starts at 'S'. Models LXI, VXI and CARE have 4 or fewer characters, so they are left out.

**Activity 9.12 — EMPLOYEE: ID suffix and position of a character.** (a) Show each employee's name and the last two characters of the EmpID:

```sql
SELECT EmpName, RIGHT(EmpID, 2) FROM EMPLOYEE;
```

| EmpName | RIGHT(EmpID, 2) |
|---|---|
| Rushil | 01 |
| Sanjay | 02 |
| Zohar | 03 |
| Arpit | 04 |
| Sanjucta | 06 |
| Mayank | 07 |
| Rajkumar | 10 |

(b) Show each designation and the position of the letter 'e' in it, if present:

```sql
SELECT DISTINCT Designation, INSTR(Designation, 'e') FROM EMPLOYEE WHERE INSTR(Designation, 'e') > 0;
```

| Designation | INSTR(Designation, 'e') |
|---|---|
| Salesman | 4 |
| Peon | 2 |
| Receptionist | 2 |

The condition `INSTR(...) > 0` drops any designation without an 'e', because INSTR gives 0 when the letter is not found.

**Activity 9.13 — Dates of birth of employees earning more than 25000.**

```sql
SELECT EmpName, DOB, Salary FROM EMPLOYEE WHERE Salary > 25000;
```

| EmpName | DOB | Salary |
|---|---|---|
| Rushil | 1994-07-10 | 25550 |
| Sanjay | 1990-03-12 | 33100 |
| Arpit | 1989-06-06 | 39100 |
| Sanjucta | 1985-11-03 | 27350 |
| Mayank | 1993-04-03 | 27352 |
| Rajkumar | 1987-02-26 | 31111 |

Only Zohar (20000) is excluded.

**Think and Reflect — Can arithmetic operators be used on the results of date functions?** Yes. YEAR, MONTH and DAY return ordinary numbers, so they can be added, subtracted and compared. For example, each employee's approximate age when they joined:

```sql
SELECT EmpName, YEAR(DOJ) - YEAR(DOB) AS AgeAtJoining FROM EMPLOYEE;
```

| EmpName | AgeAtJoining |
|---|---|
| Rushil | 23 |
| Sanjay | 26 |
| Zohar | 24 |
| Arpit | 21 |
| Sanjucta | 27 |
| Mayank | 24 |
| Rajkumar | 26 |

Similarly, `YEAR(NOW()) - YEAR(DOJ)` gives years of service. This is only approximate, because it ignores whether the birthday has already come that year. Subtracting two DATE values directly (`DOJ - DOB`) does *not* give a number of days in MySQL: the dates are treated as numbers like 20171212 and 19940710, so the result is meaningless. MySQL's DATEDIFF function is used for that.

**Activity 9.14 — Total for one customer; highest and lowest commission.**

```sql
SELECT SUM(SalePrice) FROM SALE WHERE CustId = 'C0001';
```

| SUM(SalePrice) |
|---|
| 1273230.00 |

(613248.00 + 659982.00, for invoices I00001 and I00004.)

```sql
SELECT MAX(Commission), MIN(Commission) FROM SALE;
```

| MAX(Commission) | MIN(Commission) |
|---|---|
| 79197.84 | 44317.20 |

**Activity 9.15 — Cars sold by each employee, and each employee's largest sale.**

```sql
SELECT EmpID, COUNT(*) FROM SALE GROUP BY EmpID;
```

| EmpID | COUNT(*) |
|---|---|
| E001 | 1 |
| E002 | 1 |
| E004 | 1 |
| E007 | 2 |
| E010 | 1 |

```sql
SELECT EmpID, MAX(SalePrice) FROM SALE GROUP BY EmpID;
```

| EmpID | MAX(SalePrice) |
|---|---|
| E001 | 590321.00 |
| E002 | 369310.00 |
| E004 | 613248.00 |
| E007 | 659982.00 |
| E010 | 604000.00 |

E007 (Mayank) made two sales, of 659982.00 and 620214.00, so his maximum is 659982.00.

## Key terms

- **SQL** — Structured Query Language, the standard declarative language for relational databases.
- **DDL** — statements that define structure: CREATE, ALTER, DROP.
- **DML** — statements that change data: INSERT, UPDATE, DELETE (SELECT is often included too).
- **Data type** — the kind of values a column can hold (CHAR, VARCHAR, INT, FLOAT, DATE …).
- **Constraint** — a rule on a column checked on every insert/update (NOT NULL, UNIQUE, DEFAULT, PRIMARY KEY, FOREIGN KEY, CHECK).
- **Primary key** — column(s) uniquely identifying a row; NOT NULL + UNIQUE.
- **Foreign key** — column(s) whose values must exist in the primary key of the referenced table (or be NULL).
- **Composite key** — a primary key made of two or more columns.
- **Alias** — temporary name for a column or table in a query, given with AS.
- **NULL** — a missing or unknown value; tested with IS NULL / IS NOT NULL.
- **Wildcards** — `%` (any number of characters) and `_` (one character), used with LIKE.
- **Single-row function** — returns one value per row (ROUND, UCASE, MONTH …).
- **Aggregate function** — returns one value for a group of rows (MAX, MIN, AVG, SUM, COUNT).
- **GROUP BY / HAVING** — form groups of rows / filter those groups.
- **Union-compatible** — two relations with the same number of columns and matching domains.
- **Cartesian product** — every row of one relation combined with every row of the other.
- **Equi-join** — join with an equality condition; **natural join** — equi-join on same-named columns, common column shown once.
- **Degree / cardinality** — number of columns / number of rows of a relation.

## Summary / Key points to remember

- SQL is declarative; MySQL keywords are case-insensitive and every statement ends with `;`.
- CREATE DATABASE, then USE it; SHOW TABLES lists tables; DESCRIBE shows a table's structure.
- CHAR(n) is fixed length, VARCHAR(n) variable length; DATE is 'YYYY-MM-DD'.
- PRIMARY KEY = UNIQUE + NOT NULL, one per table; a composite key is declared at table level.
- ALTER TABLE … ADD / MODIFY / DROP changes structure; DROP TABLE removes the table; DELETE removes rows; UPDATE changes values.
- Insert into the referenced (parent) table before the referring (child) table; delete in the reverse order.
- UPDATE or DELETE without WHERE affects every row.
- BETWEEN includes both ends; IN tests a list; LIKE uses % and _.
- NULL is compared only with IS NULL / IS NOT NULL; arithmetic with NULL gives NULL.
- ORDER BY sorts (ASC default) and comes last.
- Aggregate functions ignore NULLs; COUNT(*) counts all rows.
- WHERE filters rows before grouping; HAVING filters groups after grouping.
- UNION / INTERSECT / MINUS need union-compatible relations; UNION removes duplicates.
- Cartesian product: degree adds, cardinality multiplies. Equi-join adds an equality condition; natural join shows the common column once.

## Common mistakes in the exam

- Writing `WHERE Bonus = NULL` instead of `WHERE Bonus IS NULL`.
- Putting an aggregate in WHERE (`WHERE COUNT(*) > 2`) instead of HAVING.
- Forgetting quotes around text and dates, or using the date format DD-MM-YYYY instead of 'YYYY-MM-DD'.
- Writing `LIKE 'A*'` (the wildcard is %, not *), or using `=` with a pattern (`Name = 'A%'` looks for the literal text A%).
- Forgetting that BETWEEN includes both limits, and writing the larger value first (`BETWEEN 50000 AND 20000` returns nothing).
- Counting NULLs in COUNT(column) or AVG — they are ignored; only COUNT(*) counts every row.
- Writing a column in SELECT that is neither grouped nor aggregated in a GROUP BY query.
- Leaving out the join condition and getting a Cartesian product; or writing an unqualified common column (`UCode`) in a join.
- Confusing DELETE (rows), DROP (whole table) and ALTER … DROP (a column).
- Taking positions in MID/SUBSTR/INSTR from 0 — they start at 1, and INSTR returns 0 when the text is not found.
- In output questions, forgetting the column headings: an unaliased expression is shown with its own text as the heading, e.g. `COUNT(*)`.

## NCERT exercise solutions

**1. Answer the following questions.**

**(a) Define RDBMS. Name any two RDBMS software.**

A Relational Database Management System is software that stores data as related tables (relations) of rows and columns, links the tables through keys, enforces constraints and lets users create and query the data using SQL. Examples: MySQL, Oracle, PostgreSQL, Microsoft SQL Server (any two).

**(b) What is the purpose of the following clauses in a SELECT statement? (i) ORDER BY (ii) GROUP BY**

(i) ORDER BY arranges the rows of the result in ascending (default, ASC) or descending (DESC) order of one or more columns, e.g. `SELECT * FROM EMPLOYEE ORDER BY Salary DESC;`.

(ii) GROUP BY collects rows having the same value in a column into groups so that an aggregate function gives one result per group, e.g. `SELECT DeptId, COUNT(*) FROM EMPLOYEE GROUP BY DeptId;` gives the number of employees in each department. HAVING can be used with it to filter groups.

**(c) Cite any two differences between single-row functions and aggregate functions.**

| Single-row functions | Aggregate functions |
|---|---|
| operate on one row at a time and return one value for each row | operate on a group of rows and return one value for the whole group |
| can be used in SELECT, WHERE and ORDER BY clauses | can be used in SELECT and HAVING but not in WHERE |
| examples: UCASE(), ROUND(), MONTH() | examples: SUM(), AVG(), COUNT() |

**(d) What do you understand by Cartesian product?**

The Cartesian product of two relations A and B is a relation containing every possible combination of a row of A with a row of B. Its degree is the sum of the degrees and its cardinality is the product of the cardinalities. For DANCE (4 rows, 3 columns) and MUSIC (5 rows, 3 columns), `SELECT * FROM DANCE, MUSIC;` gives 20 rows and 6 columns.

**(e) Differentiate between the following statements: (i) ALTER and UPDATE (ii) DELETE and DROP**

| ALTER | UPDATE |
|---|---|
| DDL statement | DML statement |
| changes the structure of a table: add/drop/modify columns and constraints | changes the data values in existing rows |
| `ALTER TABLE STUDENT ADD Phone CHAR(10);` | `UPDATE STUDENT SET SName = 'Ali' WHERE RollNumber = 5;` |

| DELETE | DROP |
|---|---|
| DML statement | DDL statement |
| removes some or all rows; the table structure remains | removes the whole table (structure and data) or database |
| can use WHERE to choose rows | no WHERE clause |
| `DELETE FROM STUDENT WHERE RollNumber = 2;` | `DROP TABLE STUDENT;` |

**(f) Write the name of the functions to perform the following operations:**

1. To display the day like "Monday", "Tuesday" from the date when India got independence — `DAYNAME()`: `SELECT DAYNAME('1947-08-15');` gives Friday.
2. To display the specified number of characters from a particular position of the given string — `MID()` (same as `SUBSTRING()` / `SUBSTR()`), e.g. `SELECT MID('Informatics', 3, 4);` gives form.
3. To display the name of the month in which you were born — `MONTHNAME()`, e.g. `SELECT MONTHNAME('2009-11-26');` gives November.
4. To display your name in capital letters — `UCASE()` or `UPPER()`, e.g. `SELECT UCASE('Ananya');` gives ANANYA.

**2. Write the output produced by the following SQL statements:**

```sql
SELECT POW(2, 3);
```

| POW(2, 3) |
|---|
| 8 |

```sql
SELECT ROUND(342.9234, -1);
```

| ROUND(342.9234, -1) |
|---|
| 340 |

A negative second argument rounds to the left of the decimal point: to the nearest ten, so 342.9234 becomes 340.

```sql
SELECT LENGTH("Informatics Practices");
```

| LENGTH("Informatics Practices") |
|---|
| 21 |

The space is also counted (11 + 1 + 9).

```sql
SELECT YEAR("1979/11/26"), MONTH("1979/11/26"), DAY("1979/11/26"), MONTHNAME("1979/11/26");
```

| YEAR("1979/11/26") | MONTH("1979/11/26") | DAY("1979/11/26") | MONTHNAME("1979/11/26") |
|---|---|---|---|
| 1979 | 11 | 26 | November |

MySQL accepts '/' as the separator in a date string, so all four functions work.

```sql
SELECT LEFT("INDIA", 3), RIGHT("ComputerScience", 4), MID("Informatics", 3, 4), SUBSTR("Practices", 3);
```

| LEFT("INDIA", 3) | RIGHT("ComputerScience", 4) | MID("Informatics", 3, 4) | SUBSTR("Practices", 3) |
|---|---|---|---|
| IND | ence | form | actices |

**3. Consider the following MOVIE table and write the SQL queries based on it.** (Movies 5 and 6 are not yet released, so their ReleaseDate and BusinessCost are NULL.)

**(a) Display all information from the movie.**

```sql
SELECT * FROM MOVIE;
```

| MovieID | MovieName | Category | ReleaseDate | ProductionCost | BusinessCost |
|---|---|---|---|---|---|
| 1 | Hindi_Movie | Musical | 2018-04-23 | 124500 | 130000 |
| 2 | Tamil_Movie | Action | 2016-05-17 | 112000 | 118000 |
| 3 | English_Movie | Horror | 2017-08-06 | 245000 | 360000 |
| 4 | Bengali_Movie | Adventure | 2017-01-04 | 72000 | 100000 |
| 5 | Telugu_Movie | Action | NULL | 100000 | NULL |
| 6 | Punjabi_Movie | Comedy | NULL | 30500 | NULL |

**(b) Display MovieID, MovieName and total earning (production cost + business cost) of released movies.** For an unreleased movie BusinessCost is NULL, so the sum would be NULL; hence the condition.

```sql
SELECT MovieID, MovieName, ProductionCost + BusinessCost AS Total_Earning FROM MOVIE WHERE ReleaseDate IS NOT NULL;
```

| MovieID | MovieName | Total_Earning |
|---|---|---|
| 1 | Hindi_Movie | 254500 |
| 2 | Tamil_Movie | 230000 |
| 3 | English_Movie | 605000 |
| 4 | Bengali_Movie | 172000 |

**(c) Display the types (categories) of movies.**

```sql
SELECT DISTINCT Category FROM MOVIE;
```

| Category |
|---|
| Musical |
| Action |
| Horror |
| Adventure |
| Comedy |

**(d) Display MovieID, MovieName and net profit (business cost − production cost) of released movies.**

```sql
SELECT MovieID, MovieName, BusinessCost - ProductionCost AS NetProfit FROM MOVIE WHERE ReleaseDate IS NOT NULL;
```

| MovieID | MovieName | NetProfit |
|---|---|---|
| 1 | Hindi_Movie | 5500 |
| 2 | Tamil_Movie | 6000 |
| 3 | English_Movie | 115000 |
| 4 | Bengali_Movie | 28000 |

**(e) Display MovieID, MovieName and ProductionCost of movies with production cost greater than 10,000 and less than 1,00,000.**

```sql
SELECT MovieID, MovieName, ProductionCost FROM MOVIE WHERE ProductionCost > 10000 AND ProductionCost < 100000;
```

| MovieID | MovieName | ProductionCost |
|---|---|---|
| 4 | Bengali_Movie | 72000 |
| 6 | Punjabi_Movie | 30500 |

Telugu_Movie (exactly 100000) is excluded because the condition is "less than".

**(f) Display the list of movies of the Comedy or Action category.**

```sql
SELECT * FROM MOVIE WHERE Category IN ('Comedy', 'Action');
```

| MovieID | MovieName | Category | ReleaseDate | ProductionCost | BusinessCost |
|---|---|---|---|---|---|
| 2 | Tamil_Movie | Action | 2016-05-17 | 112000 | 118000 |
| 5 | Telugu_Movie | Action | NULL | 100000 | NULL |
| 6 | Punjabi_Movie | Comedy | NULL | 30500 | NULL |

**(g) Display the list of movies which are not released.**

```sql
SELECT * FROM MOVIE WHERE ReleaseDate IS NULL;
```

| MovieID | MovieName | Category | ReleaseDate | ProductionCost | BusinessCost |
|---|---|---|---|---|---|
| 5 | Telugu_Movie | Action | NULL | 100000 | NULL |
| 6 | Punjabi_Movie | Comedy | NULL | 30500 | NULL |

**4. Sports database (matches between teams of Class XI and XII).**

**(a) Create a database "Sports".**

```sql
CREATE DATABASE Sports;
USE Sports;
```

**(b) and (c) Create table TEAM — TeamID an integer from 1 to 9 identifying a team, TeamName a string of not less than 10 characters; TeamID as primary key using a table-level constraint.**

```sql
CREATE TABLE TEAM (
    TeamID INT CHECK (TeamID BETWEEN 1 AND 9),
    TeamName VARCHAR(20) CHECK (CHAR_LENGTH(TeamName) >= 10),
    PRIMARY KEY (TeamID)
);
```

`PRIMARY KEY (TeamID)` written after the columns is the table-level constraint. The CHECK constraints are enforced in MySQL 8.0.16 and later (CHAR_LENGTH counts characters).

**(d) Show the structure of table TEAM.**

```sql
DESCRIBE TEAM;
```

| Field | Type | Null | Key | Default | Extra |
|---|---|---|---|---|---|
| TeamID | int | NO | PRI | NULL | |
| TeamName | varchar(20) | YES | | NULL | |

**(e) Insert the four teams.**

```sql
INSERT INTO TEAM VALUES (1, 'Team Titan');
INSERT INTO TEAM VALUES (2, 'Team Rockers');
INSERT INTO TEAM VALUES (3, 'Team Magnet');
INSERT INTO TEAM VALUES (4, 'Team Hurricane');
```

('Team Titan' has exactly 10 characters, so it passes the check.)

**(f) Show the contents of TEAM using a DML statement.**

```sql
SELECT * FROM TEAM;
```

| TeamID | TeamName |
|---|---|
| 1 | Team Titan |
| 2 | Team Rockers |
| 3 | Team Magnet |
| 4 | Team Hurricane |

**(g) Create MATCH_DETAILS and insert the given data.**

```sql
CREATE TABLE MATCH_DETAILS (
    MatchID CHAR(2) PRIMARY KEY,
    MatchDate DATE NOT NULL,
    FirstTeamID INT NOT NULL,
    SecondTeamID INT NOT NULL,
    FirstTeamScore INT,
    SecondTeamScore INT,
    FOREIGN KEY (FirstTeamID) REFERENCES TEAM (TeamID),
    FOREIGN KEY (SecondTeamID) REFERENCES TEAM (TeamID)
);
```

```sql
INSERT INTO MATCH_DETAILS VALUES
('M1', '2018-07-17', 1, 2, 90, 86),
('M2', '2018-07-18', 3, 4, 45, 48),
('M3', '2018-07-19', 1, 3, 78, 56),
('M4', '2018-07-19', 2, 4, 56, 67),
('M5', '2018-07-18', 1, 4, 32, 87),
('M6', '2018-07-17', 2, 3, 67, 51);
```

```sql
SELECT * FROM MATCH_DETAILS;
```

| MatchID | MatchDate | FirstTeamID | SecondTeamID | FirstTeamScore | SecondTeamScore |
|---|---|---|---|---|---|
| M1 | 2018-07-17 | 1 | 2 | 90 | 86 |
| M2 | 2018-07-18 | 3 | 4 | 45 | 48 |
| M3 | 2018-07-19 | 1 | 3 | 78 | 56 |
| M4 | 2018-07-19 | 2 | 4 | 56 | 67 |
| M5 | 2018-07-18 | 1 | 4 | 32 | 87 |
| M6 | 2018-07-17 | 2 | 3 | 67 | 51 |

**5. Queries on the Sports database.**

**(a) MatchID of matches where both teams scored more than 70.**

```sql
SELECT MatchID FROM MATCH_DETAILS WHERE FirstTeamScore > 70 AND SecondTeamScore > 70;
```

| MatchID |
|---|
| M1 |

**(b) MatchID of matches where the first team scored less than 70 but the second team scored more than 70.**

```sql
SELECT MatchID FROM MATCH_DETAILS WHERE FirstTeamScore < 70 AND SecondTeamScore > 70;
```

| MatchID |
|---|
| M5 |

**(c) MatchID and date of matches played by Team 1 and won by it.** Team 1 may be the first or the second team, so both cases are checked.

```sql
SELECT MatchID, MatchDate FROM MATCH_DETAILS WHERE (FirstTeamID = 1 AND FirstTeamScore > SecondTeamScore) OR (SecondTeamID = 1 AND SecondTeamScore > FirstTeamScore);
```

| MatchID | MatchDate |
|---|---|
| M1 | 2018-07-17 |
| M3 | 2018-07-19 |

(Team 1 lost M5, 32 to 87.)

**(d) MatchID of matches played by Team 2 and not won by it.**

```sql
SELECT MatchID FROM MATCH_DETAILS WHERE (FirstTeamID = 2 AND FirstTeamScore <= SecondTeamScore) OR (SecondTeamID = 2 AND SecondTeamScore <= FirstTeamScore);
```

| MatchID |
|---|
| M1 |
| M4 |

Team 2 lost M1 (86 vs 90, as second team) and M4 (56 vs 67); it won M6. Using `<=` also treats a tie as "not won".

**(e) Rename TEAM to T_DATA, and its attributes TeamID and TeamName to T_ID and T_NAME.**

```sql
ALTER TABLE TEAM RENAME TO T_DATA;
ALTER TABLE T_DATA RENAME COLUMN TeamID TO T_ID;
ALTER TABLE T_DATA RENAME COLUMN TeamName TO T_NAME;
```

RENAME COLUMN needs MySQL 8.0; in older versions use `ALTER TABLE T_DATA CHANGE TeamID T_ID INT;` and `ALTER TABLE T_DATA CHANGE TeamName T_NAME VARCHAR(20);`. `RENAME TABLE TEAM TO T_DATA;` is another way to rename the table.

**6. The shop "Wonderful Garments" maintains the database SCHOOLUNIFORM with relations UNIFORM (UCode primary key) and COST ((UCode, Size) composite primary key), as in Section 9.11. Write SQL to rectify the following.**

**(a) The shop also keeps handkerchiefs of red colour, medium size, at Rs. 100 each.** The item must first be added to UNIFORM, then its price to COST:

```sql
INSERT INTO UNIFORM VALUES (7, 'Handkerchief', 'Red');
INSERT INTO COST VALUES (7, 'M', 100);
```

```sql
SELECT * FROM UNIFORM NATURAL JOIN COST WHERE UCode = 7;
```

| UCode | UName | UColor | Size | Price |
|---|---|---|---|---|
| 7 | Handkerchief | Red | M | 100 |

**(b) The query `INSERT INTO COST (UCode, Size, Price) VALUES (7, 'M', 100);` could be run even before the handkerchief was entered in UNIFORM. Make a provision so that data can be entered in COST only if the item already exists in UNIFORM.** Add a foreign key on COST.UCode referring to UNIFORM:

```sql
ALTER TABLE COST
ADD FOREIGN KEY (UCode) REFERENCES UNIFORM (UCode);
```

Now a COST row with a UCode not present in UNIFORM is rejected.

**(c) A new UCode can be entered in UNIFORM only with a valid UName (it must not be left empty).**

```sql
ALTER TABLE UNIFORM MODIFY UName VARCHAR(20) NOT NULL;
```

**(d) Add a constraint so that the price of an item is always greater than zero.**

```sql
ALTER TABLE COST ADD CHECK (Price > 0);
```

(Enforced in MySQL 8.0.16 and later. A name can be given: `ALTER TABLE COST ADD CONSTRAINT chk_price CHECK (Price > 0);`.)

**7. Consider the table Product and answer the following.**

```sql
SELECT * FROM Product;
```

| PCode | PName | UPrice | Manufacturer |
|---|---|---|---|
| P01 | Washing Powder | 120.00 | Surf |
| P02 | Toothpaste | 54.00 | Colgate |
| P03 | Soap | 25.00 | Lux |
| P04 | Toothpaste | 65.00 | Pepsodent |
| P05 | Soap | 38.00 | Dove |
| P06 | Shampoo | 245.00 | Dove |

**(a) Create the table Product with appropriate data types and constraints.**

```sql
CREATE TABLE Product (
    PCode CHAR(3) PRIMARY KEY,
    PName VARCHAR(20) NOT NULL,
    UPrice DECIMAL(8,2) NOT NULL,
    Manufacturer VARCHAR(20)
);
```

**(b) Identify the primary key in Product.** PCode — it is different for every product, whereas PName, UPrice and Manufacturer repeat (two Toothpastes, two Dove products).

**(c) List the product code, product name and price in descending order of product name; if PName is the same, in ascending order of price.**

```sql
SELECT PCode, PName, UPrice FROM Product ORDER BY PName DESC, UPrice ASC;
```

| PCode | PName | UPrice |
|---|---|---|
| P01 | Washing Powder | 120.00 |
| P02 | Toothpaste | 54.00 |
| P04 | Toothpaste | 65.00 |
| P03 | Soap | 25.00 |
| P05 | Soap | 38.00 |
| P06 | Shampoo | 245.00 |

**(d) Add a new column Discount to the table Product.**

```sql
ALTER TABLE Product ADD Discount DECIMAL(6,2);
```

**(e) Calculate the discount as 10 per cent of UPrice for products whose UPrice is more than 100; otherwise the discount is 0.**

```sql
UPDATE Product SET Discount = UPrice * 0.10 WHERE UPrice > 100;
UPDATE Product SET Discount = 0 WHERE UPrice <= 100;
```

```sql
SELECT * FROM Product;
```

| PCode | PName | UPrice | Manufacturer | Discount |
|---|---|---|---|---|
| P01 | Washing Powder | 120.00 | Surf | 12.00 |
| P02 | Toothpaste | 54.00 | Colgate | 0.00 |
| P03 | Soap | 25.00 | Lux | 0.00 |
| P04 | Toothpaste | 65.00 | Pepsodent | 0.00 |
| P05 | Soap | 38.00 | Dove | 0.00 |
| P06 | Shampoo | 245.00 | Dove | 24.50 |

**(f) Increase the price by 12 per cent for all products manufactured by Dove.**

```sql
UPDATE Product SET UPrice = UPrice * 1.12 WHERE Manufacturer = 'Dove';
```

This changes P05 to 42.56 and P06 to 274.40.

**(g) Display the total number of products manufactured by each manufacturer.**

```sql
SELECT Manufacturer, COUNT(*) AS TotalProducts FROM Product GROUP BY Manufacturer;
```

| Manufacturer | TotalProducts |
|---|---|
| Colgate | 1 |
| Dove | 2 |
| Lux | 1 |
| Pepsodent | 1 |
| Surf | 1 |

**Write the outputs of (h) to (k) on the original data of the table Product** (prices as first given):

**(h)**

```sql
SELECT PName, AVG(UPrice) FROM Product GROUP BY PName;
```

| PName | AVG(UPrice) |
|---|---|
| Shampoo | 245.000000 |
| Soap | 31.500000 |
| Toothpaste | 59.500000 |
| Washing Powder | 120.000000 |

(UPrice is DECIMAL(8,2), so MySQL shows the average with six decimal places; if UPrice were INT it would show four, e.g. 59.5000. The order of the groups may differ.)

**(i)**

```sql
SELECT DISTINCT Manufacturer FROM Product;
```

| Manufacturer |
|---|
| Surf |
| Colgate |
| Lux |
| Pepsodent |
| Dove |

**(j)**

```sql
SELECT COUNT(DISTINCT PName) FROM Product;
```

| COUNT(DISTINCT PName) |
|---|
| 4 |

Four different names: Washing Powder, Toothpaste, Soap, Shampoo. (Write no space between COUNT and the bracket.)

**(k)**

```sql
SELECT PName, MAX(UPrice), MIN(UPrice) FROM Product GROUP BY PName;
```

| PName | MAX(UPrice) | MIN(UPrice) |
|---|---|---|
| Shampoo | 245.00 | 245.00 |
| Soap | 38.00 | 25.00 |
| Toothpaste | 65.00 | 54.00 |
| Washing Powder | 120.00 | 120.00 |

**8. Using the CARSHOWROOM database of this chapter, write SQL queries for the following.**

**(a) Add a new column Discount to the INVENTORY table.**

```sql
ALTER TABLE INVENTORY ADD Discount DECIMAL(10,2);
```

**(b) Set discount values: no discount on model LXI, 10% (of Price) on model VXI, and 12% on all other models.**

```sql
UPDATE INVENTORY SET Discount = 0 WHERE Model = 'LXI';
UPDATE INVENTORY SET Discount = Price * 0.10 WHERE Model = 'VXI';
UPDATE INVENTORY SET Discount = Price * 0.12 WHERE Model NOT IN ('LXI', 'VXI');
```

```sql
SELECT CarId, CarName, Model, Price, Discount FROM INVENTORY;
```

| CarId | CarName | Model | Price | Discount |
|---|---|---|---|---|
| B001 | Baleno | Sigma1.2 | 567031.00 | 68043.72 |
| B002 | Baleno | Delta1.2 | 647858.00 | 77742.96 |
| D001 | Dzire | LXI | 582613.00 | 0.00 |
| D002 | Dzire | VXI | 673112.00 | 67311.20 |
| E001 | EECO | 5 STR STD | 355205.00 | 42624.60 |
| E002 | EECO | CARE | 654914.00 | 78589.68 |
| S001 | SWIFT | LXI | 514000.00 | 0.00 |
| S002 | SWIFT | VXI | 614000.00 | 61400.00 |

**(c) Display the name of the costliest car with fuel type "Petrol".**

```sql
SELECT CarName, Model, Price FROM INVENTORY WHERE FuelType = 'Petrol' ORDER BY Price DESC LIMIT 1;
```

| CarName | Model | Price |
|---|---|---|
| Dzire | VXI | 673112.00 |

`LIMIT 1` keeps only the first row of the sorted result. (First check the highest price with `SELECT MAX(Price) FROM INVENTORY WHERE FuelType = 'Petrol';` — it is 673112.00, the Dzire VXI.)

**(d) Calculate the average discount and the total discount available on Baleno cars.**

```sql
SELECT AVG(Discount), SUM(Discount) FROM INVENTORY WHERE CarName = 'Baleno';
```

| AVG(Discount) | SUM(Discount) |
|---|---|
| 72893.340000 | 145786.68 |

(567031 × 0.12 = 68043.72 and 647858 × 0.12 = 77742.96.)

**(e) List the total number of cars having no discount.**

```sql
SELECT COUNT(*) FROM INVENTORY WHERE Discount = 0;
```

| COUNT(*) |
|---|
| 2 |

Two LXI cars: D001 and S001.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** In the OFFICE database, a student writes `SELECT Ename FROM EMPLOYEE WHERE Bonus = NULL;` to list employees without a bonus and gets an empty set, although three employees have no bonus. Explain why, and correct the query.

::: solve
Step: NULL means an unknown value, so MySQL cannot say whether an unknown bonus equals anything.
Step: Any comparison such as Bonus = NULL therefore evaluates to unknown, never to true, for every row.
Step: WHERE keeps only rows whose condition is true, so no row is selected and the result is an empty set.
Step: The special operator IS NULL tests for missing values: `WHERE Bonus IS NULL` lists Vergese, Nachaobi and Daribha.
Answer: NULL stands for a missing or unknown value, not for zero or blank. When a column is compared with NULL using = or <>, the result is "unknown" rather than true or false, and WHERE keeps only rows for which the condition is true. So `Bonus = NULL` is never true and the query returns an empty set. The correct query is `SELECT Ename FROM EMPLOYEE WHERE Bonus IS NULL;`, which returns Vergese, Nachaobi and Daribha. Similarly, IS NOT NULL must be used to find rows that do have a bonus.
:::

**Q2.** Find the error in `SELECT DeptId, COUNT(*) FROM EMPLOYEE WHERE COUNT(*) > 2 GROUP BY DeptId;` and rewrite it. What will the corrected query show for the OFFICE database?

::: solve
Step: WHERE is applied to single rows before any group is formed, so an aggregate like COUNT(*) has nothing to count there.
Step: MySQL therefore rejects an aggregate function inside WHERE with an error.
Step: A condition on groups belongs in HAVING, written after GROUP BY.
Step: Department counts are D01 = 3, D02 = 2, D04 = 2, D03 = 1, D05 = 2, so only D01 has more than 2.
Answer: The query is wrong because an aggregate function cannot be used in the WHERE clause. WHERE filters individual rows before grouping, while COUNT(*) has a meaning only after the rows have been grouped. The condition on groups must be written in HAVING: `SELECT DeptId, COUNT(*) FROM EMPLOYEE GROUP BY DeptId HAVING COUNT(*) > 2;`. In the OFFICE database D01 has three employees (Kritika, Shabbir, Vergese) and every other department has one or two, so the output is a single row: D01, 3.
:::

### Long answer question (5 marks)

**Q3.** Using UNIFORM (3 rows: UCode, UName, UColor) and COST (4 rows: UCode, Size, Price), explain the Cartesian product, the equi-join and the natural join. Write a query for each, give the degree and cardinality of each result, and say when each is useful.

::: solve
Step: The Cartesian product pairs every UNIFORM row with every COST row: degree 3 + 3 = 6, cardinality 3 × 4 = 12.
Step: Most of these 12 rows are meaningless, for example Shirt paired with a Pant's price.
Step: An equi-join keeps only pairs whose UCode values are equal: `WHERE U.UCode = C.UCode`, giving 4 rows and 6 columns.
Step: A natural join equates all same-named columns automatically and shows UCode once: 4 rows, 5 columns.
Step: Tie never appears in the joins because COST has no row for UCode 3.
Answer: The Cartesian product of two relations combines each row of the first with each row of the second. `SELECT * FROM UNIFORM, COST;` gives 3 × 4 = 12 rows and 3 + 3 = 6 columns. It is rarely wanted by itself, because most of the combinations, such as a Shirt row joined to the price of a Pant, have no real meaning; it is the starting point from which joins are built.
Answer: An equi-join adds an equality condition between the matching columns, normally the foreign key and the primary key: `SELECT * FROM UNIFORM U, COST C WHERE U.UCode = C.UCode;` or `SELECT * FROM UNIFORM U JOIN COST C ON U.UCode = C.UCode;`. Only 4 rows survive (Shirt L 580, Shirt M 500, Pant L 890, Pant M 810), and the degree stays 6 because UCode appears twice. The common column must be qualified as U.UCode or C.UCode in the query.
Answer: A natural join, `SELECT * FROM UNIFORM NATURAL JOIN COST;`, needs no condition: MySQL equates all columns having the same name, here UCode, and shows that column only once, so the result has 4 rows and 5 columns. The Tie (UCode 3) appears in no join result because COST has no price for it. Joins are used whenever one answer needs data stored in two related tables, such as the name and price of each item; the natural join is convenient only when the common columns have the same names and no other columns share a name by accident.
:::

## Practice questions

1. (1 mark) Which SQL command is used to show the structure of a table?
2. (1 mark) What will `SELECT INSTR('Database', 'z');` return?
3. (1 mark) Name the constraint that allows NULL values but not repeated values.
4. (2 marks) Differentiate between CHAR and VARCHAR with an example.
5. (2 marks) Write the output: `SELECT MID('Computer Science', 4, 5), ROUND(76.457, 2), MOD(45, 7);`
6. (2 marks) Table A has 5 rows and 3 columns; table B has 4 rows and 2 columns. Give the degree and cardinality of A × B.
7. (3 marks) Using the OFFICE database, write queries to (i) display names of employees whose salary is between 30000 and 50000 in descending order of salary, (ii) display the number of employees who get a bonus, (iii) increase the bonus of department D05 employees by 100.
8. (3 marks) Write the output of the following on the CARSHOWROOM table SALE: (i) `SELECT PaymentMode, MAX(SalePrice) FROM SALE GROUP BY PaymentMode HAVING COUNT(*) = 2;` (ii) `SELECT COUNT(DISTINCT EmpID) FROM SALE;` (iii) `SELECT InvoiceNo, MONTHNAME(SaleDate) FROM SALE WHERE SalePrice < 600000;`
9. (4 marks, case-based) A library keeps a table BOOK (BookID CHAR(4) primary key, Title VARCHAR(30) not null, Author VARCHAR(25), Price INT, Copies INT default 1). (i) Write the CREATE TABLE statement. (ii) Add a column PubYear of type INT. (iii) Display titles whose author's name starts with 'R'. (iv) Remove books whose Copies is 0.
10. (5 marks) Using STAFF and DEPARTMENT (CBSE-style practice section), write queries to: (i) display each department name with the average salary of its staff; (ii) display staff names and department names for staff on floor 2 or 3; (iii) display the number of staff in each city having more than one staff member; (iv) display the details of staff who joined in 2019 or later, in alphabetical order of name; (v) delete the department that has no staff.

### Answers

1. `DESCRIBE tablename;` (or `DESC tablename;`).
2. 0 — INSTR returns 0 when the substring is not found.
3. UNIQUE.
4. CHAR(n) is fixed length: every value uses n characters, shorter ones are padded with spaces (CHAR(10) for a phone number). VARCHAR(n) is variable length: only the characters actually entered are stored, up to n (VARCHAR(30) for a name). CHAR suits values of equal length; VARCHAR saves space when lengths vary.
5. | MID('Computer Science', 4, 5) | ROUND(76.457, 2) | MOD(45, 7) |
   |---|---|---|
   | puter | 76.46 | 3 |

   (Positions 4–8 of "Computer Science" are p, u, t, e, r; 45 = 7 × 6 + 3.)
6. Degree = 3 + 2 = 5; cardinality = 5 × 4 = 20.
7. (i) `SELECT Ename FROM EMPLOYEE WHERE Salary BETWEEN 30000 AND 50000 ORDER BY Salary DESC;` gives Tanya, Sanya, Shabbir, Daribha, Joseph.
   (ii) `SELECT COUNT(Bonus) FROM EMPLOYEE;` gives 7 (COUNT on the column skips the three NULLs).
   (iii) `UPDATE EMPLOYEE SET Bonus = Bonus + 100 WHERE DeptId = 'D05';` — Tanya's bonus becomes 567; Nachaobi's stays NULL because NULL + 100 is NULL.
8. (i)

   | PaymentMode | MAX(SalePrice) |
   |---|---|
   | Bank Finance | 659982.00 |
   | Credit Card | 613248.00 |

   (ii) `COUNT(DISTINCT EmpID)` = 5 (E004, E001, E010, E007, E002).
   (iii)

   | InvoiceNo | MONTHNAME(SaleDate) |
   |---|---|
   | I00002 | December |
   | I00005 | December |
9. (i) `CREATE TABLE BOOK (BookID CHAR(4) PRIMARY KEY, Title VARCHAR(30) NOT NULL, Author VARCHAR(25), Price INT, Copies INT DEFAULT 1);`
   (ii) `ALTER TABLE BOOK ADD PubYear INT;`
   (iii) `SELECT Title FROM BOOK WHERE Author LIKE 'R%';`
   (iv) `DELETE FROM BOOK WHERE Copies = 0;`
10. (i) `SELECT D.DName, AVG(S.Salary) FROM STAFF S, DEPARTMENT D WHERE S.Dept = D.Dept GROUP BY D.DName;` — Accounts 45000.0000, Marketing 42500.0000, Sales 50833.3333 (Meena Iyer's NULL is ignored).
    (ii) `SELECT S.SName, D.DName FROM STAFF S, DEPARTMENT D WHERE S.Dept = D.Dept AND D.Floor IN (2, 3);` — Ritu Sharma, Nisha Rao, Tanvi Joshi (Sales); Kabir Khan, Vikram Singh (Marketing).
    (iii) `SELECT City, COUNT(*) FROM STAFF GROUP BY City HAVING COUNT(*) > 1;` — Delhi 2, Mumbai 2.
    (iv) `SELECT * FROM STAFF WHERE YEAR(DOJ) >= 2019 ORDER BY SName;` (or `WHERE DOJ >= '2019-01-01'`) — Kabir Khan, Meena Iyer, Tanvi Joshi.
    (v) `DELETE FROM DEPARTMENT WHERE Dept = 'D5';` — HR has no staff.
