---
title: Database Concepts
chapter: 9
summary: Why a school's attendance files become hard to manage, the six limitations of a file system, what a DBMS is and where it is used, the key DBMS concepts (schema, constraint, data dictionary, instance, query, manipulation, engine), the relational data model (relation, attribute, tuple, domain, degree, cardinality, the three properties of a relation) and every kind of key, worked through the StudentAttendance database. NCERT Class 12 Computer Science, Chapter 8, with every exercise solved.
---
## Chapter coverage

Every part of NCERT Computer Science Class XII, Chapter 8 "Database Concepts", in book order:

- ✅ 8.1 Introduction · the class-teacher's attendance register and why it is moved to a computer
- ✅ 8.2 File System · STUDENT and ATTENDANCE files (Tables 8.1 and 8.2)
- ✅ 8.2.1 Limitations of a File System · (A) difficulty in access, (B) data redundancy, (C) data inconsistency, (D) data isolation, (E) data dependence, (F) controlled data sharing
- ✅ 8.3 Database Management System · database and DBMS defined, examples of DBMS software, use of databases in real-life applications (Table 8.3), converting the attendance files into the StudentAttendance database (STUDENT, GUARDIAN, ATTENDANCE)
- ✅ 8.3.1 Key Concepts in DBMS · (A) database schema, (B) data constraint, (C) meta-data or data dictionary, (D) database instance, (E) query, (F) data manipulation, (G) database engine
- ✅ 8.4 Relational Data Model · other data models, relation, attribute, tuple, domain, degree, cardinality, worked on GUARDIAN, STUDENT and ATTENDANCE
- ✅ 8.4.1 Three Important Properties of a Relation · rules on attributes, rules on tuples, rules on the state (atomic values, NULL)
- ✅ 8.5 Keys in a Relational Database
- ✅ 8.5.1 Candidate Key
- ✅ 8.5.2 Primary Key · alternate key
- ✅ 8.5.3 Composite Primary Key · {RollNumber, AttendanceDate}
- ✅ 8.5.4 Foreign Key · primary (master) relation, NULL in a foreign key, the complete StudentAttendance schema with keys
- ✅ CBSE syllabus addition · entity integrity and referential integrity, DBMS advantages and limitations, comparison table of all keys
- ✅ NCERT exercise solutions (all 13 questions, every part)
- ✅ NCERT Activity 8.1

> **CBSE 2026-27:** This chapter opens **Unit 3: Database Management (20 marks)** of the Class XII Computer Science (083) theory paper. The syllabus asks for database concepts (introduction to databases and why they are needed) and the relational data model: relation, attribute, tuple, domain, degree, cardinality and keys (candidate key, primary key, alternate key, foreign key). The same unit continues with SQL (Chapter 10 here) and the interface of Python with an SQL database (Chapter 11 here). Questions from this chapter usually come as 1-mark definitions, 2-mark "differentiate between" questions, and as the first parts of a 4-mark case-based question in which you are shown two tables and asked for degree, cardinality, primary key and foreign key.

## 8.1 Introduction

Think about the class teacher of Class XII-A, Ms Kavita. Every morning she takes attendance and marks each student "P" (present) or "A" (absent) in an **attendance register**. The register has one row per student (roll number and name) and one column per day of the month.

| Roll No. | Name | 01 | 02 | 03 | 04 | ... |
|---|---|---|---|---|---|---|
| 1 | Aarav Mehta | P | P | A | P | ... |
| 2 | Diya Sharma | P | P | P | P | ... |
| 3 | Kabir Sharma | P | A | P | P | ... |

At first this looks simple, but problems appear quickly:

- At the end of the month she has to **count** the P's of every student by hand to find attendance percentages. With 40 students and 25 working days that is 1,000 entries to read.
- The register of last year is a different book. To find a student's attendance across two years, she must search two registers.
- If the register is torn, wet or lost, the record is gone, and there is no backup copy.
- The register holds only attendance. Guardian names and phone numbers are kept somewhere else (the admission register), so calling the parents of absent students means opening a second book.
- Only one person can use the register at a time.

So the school decides to keep these records on a computer. The obvious first step is to store them in **files**, for example spreadsheets or text files. Section 8.2 shows what happens then, and why that is still not enough.

**Key idea.** *Data* means raw facts (a roll number, a date, a "P"). When data is organised so that it answers a question ("Which students were absent on 3 July?"), it becomes *information*. A good storage system must make it easy to turn data into information.

## 8.2 File System

A **file** is a named container in which a computer stores data on a storage device such as a hard disk or SSD. A file can hold text, a picture, a program, or rows of records. The data in a file is read or changed by **application programs**: a spreadsheet application, a Python program the school writes, and so on. Storing related data as a collection of separate files, each handled by its own programs, is called a **file system** approach (also called a file-processing system).

For the attendance problem the school creates two files.

**Table 8.1: The STUDENT file** (one record per student, guardian details stored with each student)

| RollNumber | SName | SDateofBirth | GName | GPhone | GAddress |
|---|---|---|---|---|---|
| 1 | Aarav Mehta | 2008-04-12 | Vikram Mehta | 9812345670 | 14, Lake Road, Bhopal |
| 2 | Diya Sharma | 2008-09-30 | Anita Sharma | 9823456781 | B-7, Civil Lines, Jaipur |
| 3 | Kabir Sharma | 2008-09-30 | Anita Sharma | 9823456781 | B-7, Civil Lines, Jaipur |
| 4 | Meera Iyer | 2008-11-05 | Suresh Iyer | | 22, Temple Street, Chennai |
| 5 | Rohan Das | 2008-06-21 | Mitali Das | 9845678903 | 9, Salt Lake, Kolkata |
| 6 | Sana Khan | 2008-12-02 | Farhan Khan | 9856789014 | 31, Hazratganj, Lucknow |

(Diya and Kabir are twins, so they have the same date of birth and the same guardian. Meera's guardian has not given a phone number.)

**Table 8.2: The ATTENDANCE file** (one record per student per day)

| AttendanceDate | RollNumber | SName | AttendanceStatus |
|---|---|---|---|
| 2025-07-01 | 1 | Aarav Mehta | P |
| 2025-07-01 | 2 | Diya Sharma | P |
| 2025-07-01 | 3 | Kabir Sharma | A |
| 2025-07-01 | 4 | Meera Iyer | P |
| 2025-07-01 | 5 | Rohan Das | P |
| 2025-07-01 | 6 | Sana Khan | A |
| 2025-07-02 | 1 | Aarav Mehta | P |
| ... | ... | ... | ... |

Now the teacher can sort, count with formulas and print. This is better than the paper register. But as the files grow and more people (teachers, office staff, parents) need the data, a file system shows serious weaknesses.

### 8.2.1 Limitations of a File System

#### (A) Difficulty in access

A file only *stores* data. It has no built-in way to answer a question. To get "the list of students whose attendance in July is below 75%", someone has to write a program that opens the ATTENDANCE file, counts, divides and prints. Next week the principal asks a slightly different question ("below 75% in July **and** August") and a new or changed program is needed. Every new kind of question means more programming, so getting information is slow and needs a programmer.

#### (B) Data redundancy

**Redundancy** means the same data is stored more than once. In our files:

- SName is stored in the STUDENT file **and** again in every row of the ATTENDANCE file. Aarav's name is written once per school day, about 220 times a year.
- The guardian details of the twins (Anita Sharma, her phone and her address) are written twice in the STUDENT file.

Redundant data wastes storage space, and, more dangerously, it opens the door to the next problem.

#### (C) Data inconsistency

**Inconsistency** means two copies of the same fact disagree. Suppose Anita Sharma changes her phone number. The office updates it in row 2 of the STUDENT file but forgets row 3. Now the file says the twins' guardian has two different phone numbers. Or a student's name spelling is corrected in STUDENT but not in the hundreds of ATTENDANCE rows. Which copy is right? Nobody can tell from the data alone. Inconsistency is the result of redundancy combined with incomplete updating.

#### (D) Data isolation

The STUDENT file and the ATTENDANCE file are obviously related (both talk about the same students), but the file system keeps them as **separate, unconnected** files. There is no built-in link saying "RollNumber 3 in ATTENDANCE means the student in row 3 of STUDENT". Files may even be in different formats (one a spreadsheet, one a text file). To produce "phone numbers of guardians of students absent today", a program must open both files, match the rows itself and handle the different formats. Such data scattered across unconnected files is said to be *isolated*.

#### (E) Data dependence

In a file system, the programs depend on the exact **structure (format) of the file**: which field comes first, how wide each field is, what separates them. If the school adds a new field, say the student's blood group, to the STUDENT file, every program that reads that file may have to be rewritten, even programs that never use blood group, because the position of the other fields has changed. The data and the programs are tightly tied together; this is called data dependence.

#### (F) Controlled data sharing

Different users should have different rights:

| User | Should be allowed to |
|---|---|
| Class teacher | read and update attendance of her own class |
| Office staff | update guardian phone numbers and addresses |
| Parent | only *view* attendance of his or her own ward |
| Principal | view everything |

A file is usually either open to a user or not. It is very hard to say "this parent may read only the rows of roll number 5, and may not change them". A file system cannot easily enforce such fine-grained access control, so sharing data safely among many users is difficult.

**Memory aid.** The six limitations can be remembered as **A-R-I-I-D-S**: Access difficulty, Redundancy, Inconsistency, Isolation, Dependence, Sharing (controlled). Do not mix up redundancy (duplicate copies exist) with inconsistency (duplicate copies disagree).

## 8.3 Database Management System

A **database** is an organised collection of **logically related data**, stored so that it can be accessed, managed and updated easily. "Logically related" is the key phrase: STUDENT, GUARDIAN and ATTENDANCE data all describe the same students of the same school.

A **Database Management System (DBMS)** is the **software** used to create a database, store data in it, and let users and programs retrieve, update and manage that data. The DBMS sits between the stored data and the people or programs that use it. Users do not open the files directly; they send their requests to the DBMS, which does the work.

Well-known DBMS software includes **MySQL, Oracle, PostgreSQL, SQL Server, Microsoft Access and MongoDB**. MySQL is the one used in the CBSE practical and in Chapters 10 and 11. MySQL, Oracle, PostgreSQL, SQL Server and Access store data as tables and are called **Relational DBMS (RDBMS)**; MongoDB stores data as documents instead.

![The file system makes every program read its own separate files, while a DBMS keeps one shared database and answers every user and program through a single managing layer](diagrams/c12-computer-science/ch09-file-vs-dbms.svg)

How a DBMS removes the six limitations:

| File-system limitation | How the DBMS handles it |
|---|---|
| Difficulty in access | Users write short **queries** (in SQL) instead of new programs for each question |
| Data redundancy | Data is designed into related tables so each fact is stored once |
| Data inconsistency | A fact stored once is updated once, so copies cannot disagree; constraints reject wrong values |
| Data isolation | Tables are linked through keys, so related data can be combined in one query |
| Data dependence | The structure is kept in the data dictionary; adding a column does not break programs that do not use it |
| Controlled data sharing | The DBMS gives each user his or her own permissions (read only, update, and so on) |

### Use of databases in real-life applications

**Table 8.3: Use of database in real-life applications**

| Application | Database is used to keep |
|---|---|
| Banking | customer information, account details, loan details, transaction details |
| Crop loan | Kisan credit card details, farmer's personal data, land area and cultivation details, loan history, repayment details |
| Inventory management | product details, customer information, order details, delivery data |
| Organisation resource management | employee records, salary details, department information, branch locations |
| Online shopping | item descriptions, user login details, user preferences |

Other everyday examples: railway and airline reservation, school admission and result systems, hospital patient records, libraries, and the contacts and messages on your phone.

### Converting the attendance files into a database

Let us redesign the two files of Section 8.2 so that the redundancy goes away. Three changes are made.

1. **Remove SName from ATTENDANCE.** The roll number already tells us who the student is. The name can always be looked up in STUDENT using the roll number. Attendance rows now hold only AttendanceDate, RollNumber and AttendanceStatus.
2. **Move guardian details to a separate GUARDIAN table.** Twins (or any brothers and sisters in the school) share one guardian, so storing guardian details with each student repeats them. A GUARDIAN table stores each guardian once.
3. **Give each guardian an identifier, GUID.** Two guardians can have the same name, so the name cannot be used to link a student to a guardian. A 12-digit guardian ID, GUID, is given to every guardian. STUDENT now stores only the GUID of the student's guardian.

The resulting database, named **StudentAttendance**, has three tables.

**STUDENT**

| RollNumber | SName | SDateofBirth | GUID |
|---|---|---|---|
| 1 | Aarav Mehta | 2008-04-12 | 512345678901 |
| 2 | Diya Sharma | 2008-09-30 | 623456789012 |
| 3 | Kabir Sharma | 2008-09-30 | 623456789012 |
| 4 | Meera Iyer | 2008-11-05 | 734567890123 |
| 5 | Rohan Das | 2008-06-21 | 845678901234 |
| 6 | Sana Khan | 2008-12-02 | 956789012345 |

**GUARDIAN**

| GUID | GName | GPhone | GAddress |
|---|---|---|---|
| 512345678901 | Vikram Mehta | 9812345670 | 14, Lake Road, Bhopal |
| 623456789012 | Anita Sharma | 9823456781 | B-7, Civil Lines, Jaipur |
| 734567890123 | Suresh Iyer | NULL | 22, Temple Street, Chennai |
| 845678901234 | Mitali Das | 9845678903 | 9, Salt Lake, Kolkata |
| 956789012345 | Farhan Khan | 9856789014 | 31, Hazratganj, Lucknow |

**ATTENDANCE**

| AttendanceDate | RollNumber | AttendanceStatus |
|---|---|---|
| 2025-07-01 | 1 | P |
| 2025-07-01 | 2 | P |
| 2025-07-01 | 3 | A |
| 2025-07-01 | 4 | P |
| 2025-07-01 | 5 | P |
| 2025-07-01 | 6 | A |
| 2025-07-02 | 1 | P |
| 2025-07-02 | 2 | A |
| 2025-07-02 | 3 | P |
| 2025-07-02 | 4 | P |
| 2025-07-02 | 5 | P |
| 2025-07-02 | 6 | P |

Check what has improved:

- Anita Sharma's phone number is stored **once**. If it changes, one update fixes it for both twins, so inconsistency cannot arise.
- A student's name is stored once (in STUDENT), not once per day.
- The tables are **linked** by RollNumber (ATTENDANCE to STUDENT) and GUID (STUDENT to GUARDIAN). "Phone numbers of guardians of students absent on 2025-07-01" can be answered in one query that follows these links: ATTENDANCE gives roll numbers 3 and 6, STUDENT gives their GUIDs, GUARDIAN gives the phones 9823456781 and 9856789014.

Notice that "redundancy is removed" does not mean *no value is ever repeated*. RollNumber 1 appears in STUDENT and in several ATTENDANCE rows, and GUID 623456789012 appears twice in STUDENT. These repeated values are the **links** between tables, and they are necessary. What is removed is the repetition of descriptive facts (names, phones, addresses).

### 8.3.1 Key Concepts in DBMS

#### (A) Database schema

The **schema** is the **design or skeleton** of the database. It lists the tables, the attributes (columns) of each table, the data type of each attribute, the constraints on them, and how the tables are related. It does not contain the data itself. A schema is like the blank format of an admission form; the filled forms are the data.

The schema of StudentAttendance, written in short form:

- STUDENT(RollNumber, SName, SDateofBirth, GUID)
- GUARDIAN(GUID, GName, GPhone, GAddress)
- ATTENDANCE(AttendanceDate, RollNumber, AttendanceStatus)

A schema is decided when the database is designed and **changes rarely** (for example, when a new column is added).

#### (B) Data constraint

A **constraint** is a rule that restricts the values that may be stored in an attribute. The DBMS checks every insertion and update against the constraints and rejects data that breaks them. Examples for our database:

- RollNumber must be present (NOT NULL) and must not repeat in STUDENT (UNIQUE / PRIMARY KEY).
- AttendanceStatus may only be "P" or "A".
- GPhone, if given, must be a 10-digit number.

Constraints keep the data correct and meaningful. SQL constraints (NOT NULL, UNIQUE, PRIMARY KEY, FOREIGN KEY, DEFAULT, CHECK) are written in Chapter 10.

#### (C) Meta-data or data dictionary

**Meta-data** means "data about data". The DBMS keeps the schema, the data types, the constraints and other details about the database in a special place called the **data dictionary** (or catalogue). For example, the data dictionary records "STUDENT has 4 columns; RollNumber is an integer and the primary key". When you type `DESC STUDENT;` in MySQL, the answer comes from this meta-data.

#### (D) Database instance

A **database instance** (also called the **database state** or snapshot) is the **actual data stored in the database at a particular moment**. Every time a row is inserted, deleted or updated, the instance changes. The instance shown in the three tables above has 6 students, 5 guardians and 12 attendance rows; tomorrow, after attendance is taken, ATTENDANCE will have 18 rows. The schema stays the same while the instance keeps changing.

| Schema | Instance (state) |
|---|---|
| Structure or design of the database | Data held in the database at a given moment |
| Decided at design time | Created when data is entered |
| Changes rarely | Changes frequently (every insert, delete, update) |
| Example: ATTENDANCE(AttendanceDate, RollNumber, AttendanceStatus) | Example: the 12 rows of ATTENDANCE listed above |

#### (E) Query

A **query** is a request made to the database to retrieve information or to change data. Queries are written in a **query language**; for relational databases this is **SQL (Structured Query Language)**. "Show the names of students absent on 2025-07-01" is a query in English; Chapter 10 shows how to write it in SQL.

#### (F) Data manipulation

**Data manipulation** means changing the data (the instance) of a database. It has three basic operations:

- **Insertion**: adding new records, such as the attendance of a new day.
- **Deletion**: removing records, such as a student who has left the school.
- **Update (modification)**: changing existing values, such as correcting a guardian's address.

Retrieving data with a query is also usually counted as part of data manipulation (SQL's Data Manipulation Language includes SELECT).

#### (G) Database engine

The **database engine** is the core component of the DBMS: the set of programs that actually creates the database, stores and fetches data on the disk, and executes the queries sent by users. When MySQL receives a query, its engine finds the rows, applies conditions and returns the result.

### DBMS: advantages and limitations (CBSE syllabus addition)

Advantages, collecting the points above: reduced redundancy, consistency of data, easy access through queries, related data linked through keys, data independence, controlled sharing with user permissions, constraints for correct data, and backup and recovery facilities.

A DBMS also has costs. It is a complex piece of software that needs trained people to design and manage the database; good DBMS software and hardware may be expensive; and because all data sits in one place, a failure or a security breach can affect all users at once, so regular backups and strong security are essential. For a very small, single-user task (a personal shopping list), a simple file is often enough.

## 8.4 Relational Data Model

Before building a database, its designer must decide *how* the data will be organised. A **data model** describes the structure of the database: what the data items are, how they are related to each other, and what constraints apply. Several data models exist, for example the **relational model**, the **hierarchical model**, the **object-oriented model**, the **entity-relationship (E-R) model** and the **document model**. The **relational data model** is by far the most widely used, and it is the one MySQL follows.

In the relational model, data is stored in **relations**. A relation is a **two-dimensional table** of rows and columns, and every relation in a database has a **unique name**. STUDENT, GUARDIAN and ATTENDANCE are three relations of the StudentAttendance database. Relations are linked to each other through common attributes (RollNumber, GUID).

### Terminology of the relational model

Take the GUARDIAN relation shown in Section 8.3 as the example.

| Term | Meaning | In GUARDIAN |
|---|---|---|
| **Relation** | A table with a unique name, holding data about one kind of thing | GUARDIAN |
| **Attribute** | A column; one property (characteristic) of the things stored. Each attribute has a name | GUID, GName, GPhone, GAddress |
| **Tuple** | A row; one complete record of one thing | (734567890123, Suresh Iyer, NULL, 22, Temple Street, Chennai) |
| **Domain** | The set of all values an attribute is allowed to take | GPhone: 10-digit numbers; GUID: 12-digit numbers |
| **Degree** | The number of attributes (columns) in a relation | 4 |
| **Cardinality** | The number of tuples (rows) in a relation | 5 |

Some more detail on each.

- **Attribute.** The heading of the table is the list of attribute names. In STUDENT the attributes are RollNumber, SName, SDateofBirth and GUID. An attribute is also called a *field* or a *column*.
- **Tuple.** Each row describes one entity: one student, one guardian, or one attendance entry. A tuple is also called a *record* or a *row*.
- **Domain.** The domain of AttendanceStatus is {P, A}. The domain of AttendanceDate is all valid calendar dates. The domain of SName is strings of letters and spaces. A value outside the domain (AttendanceStatus = "X") is not valid. In SQL a domain is partly expressed by the column's data type (INT, CHAR, DATE) and by constraints.
- **Degree** counts columns and **cardinality** counts rows. A way to remember: **c**ardinality is the **c**ount of re**c**ords (rows), so degree must be the number of columns (attributes).

Degree and cardinality of the three relations of StudentAttendance (with the instance shown in Section 8.3):

| Relation | Degree | Cardinality |
|---|---|---|
| STUDENT | 4 | 6 |
| GUARDIAN | 4 | 5 |
| ATTENDANCE | 3 | 12 |

![The GUARDIAN relation labelled: the heading row holds the attribute names, each data row is a tuple, the number of columns is the degree (4) and the number of rows is the cardinality (5)](diagrams/c12-computer-science/ch09-relation-terms.svg)

The degree depends only on the schema, so it rarely changes. The cardinality depends on the instance, so it changes with every insertion and deletion. Adding a column "BloodGroup" to STUDENT makes its degree 5; adding a new student makes its cardinality 7. The heading row is **not** counted in cardinality.

Other names you will meet:

| Relational model | Table view | File view |
|---|---|---|
| Relation | Table | File |
| Tuple | Row | Record |
| Attribute | Column | Field |

### 8.4.1 Three Important Properties of a Relation

A table in a relational database is not just any grid of values. It must satisfy three groups of rules.

#### Property 1: rules for the attributes (columns)

- **Each attribute in a relation has a unique name.** STUDENT cannot have two columns both called Name. Two different relations may, however, have attributes with the same name (RollNumber appears in both STUDENT and ATTENDANCE).
- **The order of attributes does not matter.** STUDENT(RollNumber, SName, SDateofBirth, GUID) and STUDENT(SName, GUID, RollNumber, SDateofBirth) describe the same relation, because every value is found by its attribute name, not by its position.

#### Property 2: rules for the tuples (rows)

- **Each tuple in a relation is distinct.** No two rows can be exactly identical in every attribute. A table holding the same row twice does not give any new information, and the two rows could not be told apart. This is why every relation must have at least one key (Section 8.5).
- **The order of tuples does not matter.** The rows of a relation form a *set*; sorting them by name or by roll number gives the same relation. So "the third row" has no special meaning in a relation.

#### Property 3: rules for the state (the data values)

- **All values of an attribute come from the same domain.** Every value in the AttendanceDate column is a date; a name cannot appear there.
- **Each value is atomic**, meaning it cannot be divided further in a meaningful way for the database. An attribute cannot hold a list of values in one cell. If a guardian has two phone numbers, you must not write "9812345670, 9001122334" in one GPhone cell; instead use two attributes (GPhone1, GPhone2) or a separate table of phone numbers.
- **NULL is used for a value that is unknown or does not apply.** Suresh Iyer did not give a phone number, so GPhone is NULL in his tuple. NULL is a special marker; it is **not** the number 0, not a space, and not the text "NULL". Two NULLs are not considered equal to each other, because two unknowns are not known to be the same.

**Quick check.** *Is it all right to keep a student's age as an attribute instead of the date of birth?* Age changes every year, so the stored value soon becomes wrong unless someone updates every row each year. Date of birth never changes, and age can be calculated from it whenever needed. Good design stores facts that stay true and calculates the rest.

## 8.5 Keys in a Relational Database

Property 2 says no two tuples may be identical. In practice we need something stronger: **one or more attributes whose values alone are enough to pick out exactly one tuple**. Such attributes are called **keys**. Keys also link relations to each other. The relational model defines several kinds of keys.

### 8.5.1 Candidate Key

A **candidate key** is an attribute (or a minimal set of attributes) whose values are **unique for every tuple** and which can therefore identify each tuple. A relation may have more than one candidate key; each is a "candidate" for becoming the primary key.

In GUARDIAN:

- **GUID** is a candidate key: every guardian has a different 12-digit ID.
- **GPhone** is also a candidate key *if* we assume no two guardians share a phone number. (In the instance shown, the phone values are all different.)
- GName is **not** a candidate key: two guardians may have the same name.
- GAddress is not a good candidate key either: two families could live at the same address, and an address may change.

A candidate key must be **minimal**: no attribute can be removed from it without losing uniqueness. {GUID, GName} is unique, but GName adds nothing, so {GUID, GName} is not a candidate key; GUID alone is.

### 8.5.2 Primary Key

Out of the candidate keys, the database designer chooses **one** to be the main identifier of the relation. This chosen key is the **primary key**. The remaining candidate keys are called **alternate keys**.

- In GUARDIAN, the designer chooses **GUID** as the primary key, because a phone number can change, may be missing (Suresh Iyer has none), or may be shared later. GPhone becomes an **alternate key**.
- In STUDENT, RollNumber is the primary key. SName is not a candidate key (two students can have the same name), and SDateofBirth is not (the twins share one).

Rules for a primary key:

1. Its value must be **unique** in every tuple.
2. Its value can **never be NULL**, because an unknown value cannot identify anything.
3. A relation has **only one** primary key (though it may consist of more than one attribute, see 8.5.3).
4. It should be a value that rarely or never changes.

In the schema, the primary key is shown underlined, or marked "PK".

So: **alternate key = candidate key − primary key**. If a relation has only one candidate key, that key becomes the primary key and there is no alternate key.

### 8.5.3 Composite Primary Key

Sometimes **no single attribute** is unique, but a **combination** of attributes is. A primary key made of two or more attributes is called a **composite primary key** (or composite key).

Look at ATTENDANCE(AttendanceDate, RollNumber, AttendanceStatus):

- AttendanceDate alone is not unique: on 2025-07-01 there are six rows.
- RollNumber alone is not unique: roll number 1 has one row for every school day.
- AttendanceStatus alone is obviously not unique (only two possible values).
- But **{RollNumber, AttendanceDate}** is unique: a student's attendance is recorded only once on a given date.

So the primary key of ATTENDANCE is the composite key {RollNumber, AttendanceDate}. Neither part is NULL in any row, and the pair (3, 2025-07-01) occurs only once. Trying to enter attendance of roll number 3 for 2025-07-01 a second time would be rejected, which is exactly what the school wants.

### 8.5.4 Foreign Key

A **foreign key** is an attribute (or set of attributes) in one relation whose values are taken from the **primary key of another relation**. It is used to represent the **relationship between two relations**. The relation that contains the primary key being referred to is called the **primary relation**, **master relation** or **referenced relation**; the relation that contains the foreign key is the **referencing** (or child) relation.

In StudentAttendance:

- **GUID in STUDENT** is a foreign key that refers to GUID, the primary key of GUARDIAN. GUARDIAN is the master relation. Every GUID written in STUDENT must belong to a guardian that exists in GUARDIAN.
- **RollNumber in ATTENDANCE** is a foreign key that refers to RollNumber, the primary key of STUDENT. Attendance cannot be recorded for roll number 9 if there is no student 9.

![Keys of the StudentAttendance database: RollNumber and GUID are primary keys; GUID in STUDENT refers to GUARDIAN, and RollNumber in ATTENDANCE (part of the composite key) refers to STUDENT](diagrams/c12-computer-science/ch09-keys.svg)

Points to remember about foreign keys:

1. A foreign key value must either **match an existing primary key value** in the master relation or be **NULL**. It can never point to a non-existent row.
2. A foreign key **can be NULL** (unless it is also part of the primary key of its own table or is declared NOT NULL). For example, if a new student is admitted before the guardian's details are entered, GUID in that student's row can be NULL for the time being: "guardian not yet known".
3. A foreign key **can repeat**. GUID 623456789012 appears twice in STUDENT (the twins). RollNumber 1 appears many times in ATTENDANCE. (A primary key can never repeat.)
4. The foreign key and the primary key it refers to should have the same domain (data type), but they need not have the same name.
5. RollNumber in ATTENDANCE is both a **part of the composite primary key** of ATTENDANCE and a **foreign key** referring to STUDENT. Because it is part of the primary key, it can never be NULL there.

The full schema of StudentAttendance with keys (primary keys in bold):

- STUDENT(**RollNumber**, SName, SDateofBirth, GUID) – GUID is a foreign key referring to GUARDIAN(GUID)
- GUARDIAN(**GUID**, GName, GPhone, GAddress) – GPhone is an alternate key
- ATTENDANCE(**AttendanceDate, RollNumber**, AttendanceStatus) – RollNumber is a foreign key referring to STUDENT(RollNumber)

### Entity integrity and referential integrity (CBSE syllabus addition)

Two rules follow from the keys and are often asked by name.

- **Entity integrity**: no attribute of the primary key may be NULL, and primary key values must be unique. Every tuple can therefore be identified.
- **Referential integrity**: every non-NULL foreign key value must match a primary key value in the referenced relation. The DBMS enforces this: it refuses to insert an ATTENDANCE row for a roll number that is not in STUDENT, and (by default) it refuses to delete a STUDENT row while ATTENDANCE rows still refer to it.

Worked check: which of these insertions would the StudentAttendance database reject?

| Insertion | Accepted? | Reason |
|---|---|---|
| STUDENT (7, 'Ishaan Roy', '2008-03-14', 512345678901) | Yes | 7 is a new roll number; the GUID exists in GUARDIAN |
| STUDENT (4, 'Nisha Pal', '2008-05-09', 956789012345) | No | Roll number 4 already exists (duplicate primary key) |
| STUDENT (8, 'Tara Bose', '2008-01-20', NULL) | Yes | A foreign key may be NULL (guardian not yet recorded) |
| ATTENDANCE ('2025-07-01', 2, 'A') | No | (2, 2025-07-01) already exists (duplicate composite key) |
| ATTENDANCE ('2025-07-03', 11, 'P') | No | No student with roll number 11 (referential integrity) |
| ATTENDANCE (NULL, 5, 'P') | No | AttendanceDate is part of the primary key and cannot be NULL |
| GUARDIAN (623456789012, 'Rakesh Sharma', 9811100000, 'Ajmer') | No | GUID already exists (duplicate primary key) |

### All keys at a glance

| Key | What it is | Can it be NULL? | Can it repeat? | How many per table? |
|---|---|---|---|---|
| Candidate key | Any minimal attribute set that uniquely identifies tuples | Should not be (it must identify each row) | No | One or more |
| Primary key | The candidate key chosen as the main identifier | Never | Never | Exactly one |
| Alternate key | A candidate key not chosen as primary key | Allowed unless declared NOT NULL | No (non-NULL values unique) | Zero or more |
| Composite key | A primary (or candidate) key made of two or more attributes | No part may be NULL (if primary) | The combination never repeats | – |
| Foreign key | Attribute referring to the primary key of another relation | Yes, unless declared otherwise | Yes | Zero or more |

## NCERT Activity 8.1 (answered)

**Activity 8.1: visit a few shops that keep their records by hand (a grocery store, a chemist, a small library) and list the problems of manual record keeping.** Typical findings:

- **Slow searching:** finding one customer's dues or one medicine's stock means turning many pages.
- **Duplication (redundancy):** the same customer's name and address are written again in several registers.
- **Inconsistency:** when an address changes it is corrected in one register but not in another.
- **Errors in totals:** sums and balances are worked out by hand, so mistakes creep in.
- **Damage and loss:** registers can be torn, soaked or lost, and there is usually no backup copy.
- **No sharing:** only one person can use a register at a time, and it cannot be read from another branch.
- **No security:** anyone who picks up the register can read or change it.
- **Hard reports:** a question like "which items sold most this month?" needs hours of manual counting.

These are the same limitations of a file system listed in 8.2.1, and they are exactly what a DBMS removes.

## Key terms

- **Data**: raw facts; **information**: data processed to be meaningful.
- **File system**: storing data in separate files handled by separate application programs.
- **Data redundancy**: the same data stored in more than one place.
- **Data inconsistency**: different copies of the same data not matching.
- **Data isolation**: related data kept in separate, unlinked files (maybe of different formats).
- **Data dependence**: programs tied to the file structure, so a change of structure forces program changes.
- **Database**: an organised collection of logically related data.
- **DBMS**: software to create, manage and use databases (MySQL, Oracle, PostgreSQL, SQL Server, Access, MongoDB).
- **RDBMS**: a DBMS based on the relational data model.
- **Schema**: the design/structure of a database (tables, attributes, types, constraints, relationships).
- **Constraint**: a rule restricting the values allowed in an attribute.
- **Meta-data / data dictionary**: data about data; where the DBMS stores the schema and constraints.
- **Database instance / state**: the data stored in the database at a particular moment.
- **Query**: a request for data or for a change, written in a query language such as SQL.
- **Data manipulation**: insertion, deletion and update of data.
- **Database engine**: the component that stores data and executes queries.
- **Data model**: a description of structure, relationships and constraints of data; relational is the most common.
- **Relation**: a table with a unique name. **Attribute**: a column. **Tuple**: a row.
- **Domain**: set of permissible values of an attribute.
- **Degree**: number of attributes. **Cardinality**: number of tuples.
- **NULL**: special value meaning unknown or not applicable.
- **Candidate key**, **primary key**, **alternate key**, **composite primary key**, **foreign key**: see Section 8.5.
- **Master / primary relation**: the relation whose primary key a foreign key refers to.

## Summary / Key points to remember

- A paper register, and then plain files, make it hard to answer questions, keep copies consistent and share data safely.
- The six file-system limitations: difficulty in access, data redundancy, data inconsistency, data isolation, data dependence, controlled data sharing.
- A database is a collection of logically related data; a DBMS is the software that manages it and offers query access, constraints and user permissions.
- Redesigning the attendance files gave STUDENT, GUARDIAN and ATTENDANCE: each fact stored once, tables linked by RollNumber and GUID.
- Schema = design (changes rarely); instance/state = data at a moment (changes often). The schema and constraints are kept in the data dictionary as meta-data.
- Data manipulation = insertion, deletion, update. A query is a request in SQL. The database engine executes it.
- In the relational model, data is kept in relations (tables). Attribute = column, tuple = row, domain = allowed values, degree = number of columns, cardinality = number of rows.
- Properties of a relation: attribute names unique, attribute order immaterial; tuples distinct, tuple order immaterial; values atomic and from one domain, NULL for unknown.
- Candidate keys can identify tuples; one is chosen as the primary key (unique, never NULL); the others are alternate keys.
- A composite primary key uses two or more attributes together, e.g. {RollNumber, AttendanceDate}.
- A foreign key refers to the primary key of another (master) relation, links the two, may repeat and may be NULL.

## Common mistakes in the exam

- **Swapping degree and cardinality.** Degree = columns, cardinality = rows. Do not count the heading row as a tuple.
- **Saying a primary key can be NULL**, or that a table can have two primary keys. One primary key, never NULL, never repeated (it may be composite).
- **Saying a foreign key must be unique.** A foreign key usually repeats (many students, one guardian).
- **Writing the foreign key in the wrong table.** The foreign key sits in the referencing table (STUDENT has GUID referring to GUARDIAN), not the other way round.
- **Treating NULL as zero or blank.** NULL means unknown or not applicable; 0 is a known value.
- **Confusing redundancy and inconsistency.** Redundancy causes inconsistency; they are not the same thing.
- **Calling every unique column a primary key.** A unique column is a candidate key; only the chosen one is primary, the rest are alternate keys.
- **Forgetting to update degree/cardinality after changes** in questions like "after adding two columns and deleting three rows, what are the degree and cardinality?"
- **Picking a name as a key.** Names (student, guardian, employee) can repeat, so they are almost never candidate keys.

## NCERT exercise solutions

**1. Give the terms for each of the following:**

a) A collection of logically related records.
**Answer: Database.** (A related collection of records of one kind is a relation/table; a database is a collection of logically related data.)

b) The file that the DBMS creates containing a description of the data stored in the database.
**Answer: Data dictionary** (it holds the meta-data, i.e. the schema and constraints).

c) An attribute that can uniquely identify the tuples of a relation.
**Answer: Candidate key** (the one actually chosen for the table is the **primary key**).

d) The special value stored when the actual data value of an attribute is not known.
**Answer: NULL.**

e) An attribute that can uniquely identify tuples of the table but is not defined as the primary key of the table.
**Answer: Alternate key.**

f) Software used to create, manipulate and maintain a relational database.
**Answer: Relational Database Management System (RDBMS)**, for example MySQL.

**2. Why are foreign keys allowed to have NULL values? Explain with an example.**

**Answer:** A foreign key's job is to say which row of the master relation a tuple is related to. Sometimes that related row is not known yet, or the relationship simply does not exist for that tuple. Forcing a value would mean storing a wrong or made-up value, which would break referential integrity. So NULL is allowed in a foreign key: it means "no related row / not yet known". Referential integrity only demands that a foreign key value, **when present**, must match an existing primary key value.

Example: In StudentAttendance, STUDENT(RollNumber, SName, SDateofBirth, GUID) has GUID as a foreign key referring to GUARDIAN. A student Tara Bose is admitted today, but her guardian's form has not been submitted. Her tuple can be stored as (8, 'Tara Bose', '2008-01-20', NULL). When the guardian's details are added to GUARDIAN, her GUID is updated. Another example: in an EMPLOYEE table, DeptNo (foreign key to DEPARTMENT) can be NULL for a trainee not yet assigned to any department.

(The exception: if the foreign key is also part of the primary key of its own table, like RollNumber in ATTENDANCE, it cannot be NULL.)

**3. Differentiate between:**

a) Database state and database schema

| Database schema | Database state (instance) |
|---|---|
| The design or structure of the database: names of relations, attributes, data types, constraints and relationships | The actual data stored in the database at a particular moment |
| Defined when the database is designed | Created and changed as data is inserted, deleted, updated |
| Changes rarely | Changes frequently |
| e.g. GUARDIAN(GUID, GName, GPhone, GAddress) | e.g. the five guardian tuples stored today |

b) Primary key and foreign key

| Primary key | Foreign key |
|---|---|
| Attribute(s) that uniquely identify each tuple of **its own** relation | Attribute(s) whose values come from the primary key of **another** relation |
| Can never be NULL | Can be NULL (unless part of the primary key or declared NOT NULL) |
| Values must be unique | Values may repeat |
| Only one per relation | A relation may have zero, one or many |
| Ensures entity integrity | Links relations and ensures referential integrity |
| e.g. GUID in GUARDIAN | e.g. GUID in STUDENT |

c) Degree and cardinality of a relation

| Degree | Cardinality |
|---|---|
| Number of attributes (columns) in a relation | Number of tuples (rows) in a relation |
| Depends on the schema; changes only when columns are added/removed | Depends on the state; changes with every insertion/deletion |
| GUARDIAN has degree 4 | GUARDIAN (instance above) has cardinality 5 |

**4. Compared to a file system, how does a database management system avoid redundancy in data through a database?**

**Answer:** In a file system each application keeps its own files, so the same facts get copied into many files (the student's name in both the STUDENT file and every ATTENDANCE record; a guardian's details once per child). A DBMS keeps all the data of the organisation in **one integrated database** shared by every application. The designer divides data into relations so that **each fact is stored only once**, in the relation where it belongs, and other relations refer to it through **keys**. In StudentAttendance, the name is stored only in STUDENT, and ATTENDANCE uses just the RollNumber (a foreign key); guardian details are stored once in GUARDIAN, and STUDENT holds only the GUID. Because a fact exists in one place, an update is made once and reflected for every user, so inconsistency is also avoided. Only key values are repeated, and these are needed to link the tables.

**5. What are the limitations of file system that can be overcome by a relational DBMS?**

**Answer:** (i) **Difficulty in access**: a file system needs a new program for each new question; an RDBMS answers ad-hoc questions with SQL queries. (ii) **Data redundancy**: the same data repeated in many files; an RDBMS stores each fact once in related tables. (iii) **Data inconsistency**: copies of the same data disagree after partial updates; with a single copy and constraints, the RDBMS keeps data consistent. (iv) **Data isolation**: related files are unlinked and in different formats; an RDBMS links tables through primary and foreign keys, so related data can be combined in one query. (v) **Data dependence**: programs must change whenever the file structure changes; an RDBMS keeps the structure in its data dictionary, so programs are independent of storage details. (vi) **Controlled data sharing**: files cannot give different users different rights; an RDBMS grants permissions user by user (read only, insert, update) and allows many users to work at the same time.

**6. A school has a rule that each student must participate in a sports activity, so each one gives only one preference. Suppose there are five students in a class, each with a unique roll number. The class representative has prepared the following list of sports preferences.**

**Table: Sports Preferences**

| Roll_no | Preference |
|---|---|
| 9 | Cricket |
| 13 | Football |
| 17 | Badminton |
| 17 | Football |
| 21 | Hockey |
| 24 | NULL |
| NULL | Kabaddi |

**a) Roll no 24 may not be interested in sports. Can a NULL value be assigned to that student's preference field?**

**Answer:** Yes, as far as the relation is concerned. Preference is not a key attribute and no NOT NULL constraint has been declared on it, so NULL (meaning "preference not known / not given") is a valid value. However, the school's rule says every student must play a sport. To enforce that rule, the designer should declare Preference as NOT NULL; then the DBMS would refuse a NULL preference, and roll no 24 would have to give a choice.

**b) Roll no 17 has given two preferences. Which property of a relational DBMS is violated here? Can we use any constraint or key in the relational DBMS to check against such a violation?**

**Answer:** The two tuples (17, Badminton) and (17, Football) are not identical, but they mean that one student (one entity) has **two values for the single-valued attribute Preference**. Roll_no is supposed to identify each student's tuple uniquely, and that uniqueness is broken: the relation no longer has a key that tells us student 17's one preference. In terms of the properties of a relation, an attribute of one entity must hold one atomic value, and each student must be represented by one distinct tuple.

Yes, it can be prevented: declare **Roll_no as the PRIMARY KEY** of Sports Preferences. The primary key cannot repeat, so the DBMS would reject the second tuple for roll no 17.

**c) Kabaddi was not chosen by any student. Is it possible to have this tuple in the Sports Preferences relation?**

**Answer:** No. The tuple (NULL, Kabaddi) has no roll number, so it does not describe any student's preference. Roll_no should be the primary key of this relation (it identifies the student), and a primary key **can never be NULL** (entity integrity). Therefore the tuple must not be stored. If the school wants a list of all sports offered (including Kabaddi), that should be a separate relation, e.g. SPORTS(SportName).

**7. In another class having 2 sections, the two class representatives have prepared 2 separate Sports Preferences tables as shown below.**

**Sports preferences of section 1 (arranged on the roll number column)**

| Roll_no | Sports |
|---|---|
| 9 | Cricket |
| 13 | Football |
| 17 | Badminton |
| 21 | Hockey |
| 24 | Cricket |

**Sports preferences of section 2 (arranged on the Sports column, with the column order also changed)**

| Sports | Roll_no |
|---|---|
| Badminton | 17 |
| Cricket | 9 |
| Cricket | 24 |
| Football | 13 |
| Hockey | 21 |

**Are the states of both the relations equivalent? Justify.**

**Answer:** Yes, the two states are equivalent. Both relations have the same attributes (Roll_no and Sports, with the same names and domains) and exactly the same five tuples: (9, Cricket), (13, Football), (17, Badminton), (21, Hockey), (24, Cricket). They differ only in the order in which the columns are written and the order in which rows are arranged. By the properties of a relation, **the sequence of attributes is immaterial** (values are identified by attribute name) and **the sequence of tuples is immaterial** (a relation is a set of tuples). Hence the two tables represent the same relation state.

**8. The school canteen wants to maintain records of items available in the canteen and generate bills when students purchase items. Design the canteen database by answering the following.**

**a) To store each item name along with its price, what relation should be used? Decide appropriate attribute names along with their data types. Each item and its price should be stored only once. What restriction should be used while defining the relation?**

**Answer:** Use a relation **ITEM**:

| Attribute | Data type | Constraint |
|---|---|---|
| ItemNo | INT | PRIMARY KEY |
| ItemName | VARCHAR(30) | NOT NULL, UNIQUE |
| Price | DECIMAL(6,2) | NOT NULL, Price > 0 |

ITEM(**ItemNo**, ItemName, Price). To make sure each item (with its price) is stored only once, ItemNo is declared the **primary key** (no duplicate, never NULL), and ItemName is declared **UNIQUE** so that the same item cannot be entered again under a new number. Price is NOT NULL so that no item is listed without a price.

**b) In order to generate a bill, we should know the quantity of an item purchased. Should this information be in a new relation or a part of the previous relation? If a new relation is required, decide its name and the data types of its attributes, and identify the primary key and foreign key so that: (i) the same bill cannot be generated for different orders; (ii) a bill can be generated only for available items in the canteen.**

**Answer:** It must be a **new relation**. Quantity belongs to an order, not to an item: the same item (say samosa) is bought by many students many times a day in different quantities. If quantity were added to ITEM, the item's name and price would have to be repeated for every purchase, which brings back redundancy and inconsistency.

New relation **SALE**:

| Attribute | Data type | Constraint |
|---|---|---|
| BillNo | INT | part of PRIMARY KEY |
| ItemNo | INT | part of PRIMARY KEY; FOREIGN KEY referring to ITEM(ItemNo) |
| Quantity | INT | NOT NULL, Quantity > 0 |
| SaleDate | DATE | NOT NULL |

SALE(**BillNo, ItemNo**, Quantity, SaleDate)

- (i) The primary key {BillNo, ItemNo} prevents the same bill entry from being generated twice: a bill number together with an item can appear only once, and a bill number identifies one order. (If every order is for one item only, BillNo alone can be the primary key, which makes every bill number unique.)
- (ii) **ItemNo is a foreign key** referring to the primary key of ITEM. The DBMS will not accept a sale for an ItemNo that does not exist in ITEM, so a bill can be generated only for items available in the canteen.

The bill amount is then calculated as Quantity × Price, taking the price from ITEM through ItemNo.

**c) The school wants to find out how many calories students take in when they order an item. In which relation should the attribute "calories" be stored?**

**Answer:** In **ITEM**. Calories are a property of the item itself (one samosa always has the same calories), just like its name and price, so it is stored once per item: ITEM(ItemNo, ItemName, Price, Calories). Calories consumed in an order are calculated as Quantity (from SALE) × Calories (from ITEM), joining the two relations on ItemNo. Storing calories in SALE would repeat the same value in every sale of that item.

**9. An organisation wants to create a database EMP-DEPENDENT to maintain the following details about its employees and their dependents.**

EMPLOYEE(AadharNumber, Name, Address, Department, EmployeeID)
DEPENDENT(EmployeeID, DependentName, Relationship)

**a) Name the attributes of EMPLOYEE which can be used as candidate keys.**

**Answer:** **AadharNumber** and **EmployeeID**. Every person has a different Aadhaar number, and the organisation gives each employee a different employee ID, so each of them uniquely identifies an employee. Name, Address and Department can repeat, so they are not candidate keys. (Usually EmployeeID is chosen as the primary key and AadharNumber becomes an alternate key.)

**b) The company wants to retrieve details of the dependents of a particular employee. Name the tables and the key which are required to retrieve this detail.**

**Answer:** Both tables, **EMPLOYEE** and **DEPENDENT**, are needed, linked by the key **EmployeeID**. EmployeeID is the primary key of EMPLOYEE and a **foreign key** in DEPENDENT referring to EMPLOYEE. To get the dependents of, say, the employee named Ravi Kumar, his EmployeeID is found in EMPLOYEE, and then all DEPENDENT tuples with that EmployeeID give his dependents' names and relationships. (If the EmployeeID is already known, DEPENDENT alone can be searched on EmployeeID.)

**c) What is the degree of the EMPLOYEE and DEPENDENT relations?**

**Answer:** EMPLOYEE has 5 attributes, so its **degree is 5**. DEPENDENT has 3 attributes, so its **degree is 3**.

(Extra point: in DEPENDENT, EmployeeID alone is not unique because an employee may have several dependents, so its primary key would be the composite key {EmployeeID, DependentName}.)

**10. School uniform is available at M/s Sheetal Private Limited. They have maintained the SCHOOL_UNIFORM database with two relations, UNIFORM and COST. The schema, constraints and state are:**

UNIFORM(UCode, UName, UColor) — UCode: primary key; UName: NOT NULL.
COST(UCode, Size, Price) — {UCode, Size}: composite primary key; Price: Price > 0.

**UNIFORM**

| UCode | UName | UColor |
|---|---|---|
| 1 | Shirt | White |
| 2 | Pant | Grey |
| 3 | Skirt | Grey |
| 4 | Tie | Blue |
| 5 | Socks | Blue |
| 6 | Belt | Blue |

**COST**

| UCode | Size | Price |
|---|---|---|
| 1 | M | 500 |
| 1 | L | 580 |
| 1 | XL | 620 |
| 2 | M | 810 |
| 2 | L | 890 |
| 2 | XL | 940 |
| 3 | M | 770 |
| 3 | L | 830 |
| 3 | XL | 910 |
| 4 | S | 150 |
| 4 | L | 170 |
| 5 | S | 180 |
| 5 | L | 210 |
| 6 | M | 110 |
| 6 | L | 140 |
| 6 | XL | 160 |

(Degree and cardinality, often asked with this table: UNIFORM has degree 3 and cardinality 6; COST has degree 3 and cardinality 16.)

**a) Can they insert the following tuples into the UNIFORM relation? Give reasons.**

i) 7, Handkerchief, NULL
**Answer: Yes.** UCode 7 does not exist yet, so the primary key stays unique and is not NULL. UName is given (NOT NULL satisfied). UColor has no NOT NULL constraint, so NULL (colour not known) is allowed.

ii) 4, Ribbon, Red
**Answer: No.** UCode 4 already belongs to "Tie". UCode is the primary key, so a duplicate value 4 violates the primary key (uniqueness) constraint and the tuple is rejected.

iii) 8, NULL, White
**Answer: No.** UCode 8 is new, but UName is declared NOT NULL, and here it is NULL, so the NOT NULL constraint is violated.

**b) Can they insert the following tuples into the COST relation? Give reasons.**

i) 7, S, 0
**Answer: No.** The constraint on Price is Price > 0; a price of 0 violates it. (The key {7, S} itself would be unique.)

ii) 9, XL, 100
**Answer:** Checking only the constraints listed for COST: {9, XL} does not exist in COST, so the composite primary key is unique and not NULL, and Price 100 > 0, so the tuple satisfies these constraints and can be inserted. **But** there is no uniform with UCode 9 in UNIFORM, so the database would then hold the price of a uniform that does not exist. Since UCode in COST refers to UCode of UNIFORM, a good design declares COST.UCode as a **foreign key** referring to UNIFORM(UCode); with that foreign key in place, this tuple would be **rejected** because of referential integrity. In the exam, write both points: allowed by the listed constraints, not allowed if UCode in COST is a foreign key.

**11. In a multiplex, movies are screened in different auditoriums. One movie can be shown in more than one auditorium. To maintain the record of movies, the multiplex keeps a relational database of two relations, MOVIE and AUDI:**

MOVIE(Movie_ID, MovieName, ReleaseDate)
AUDI(AudiNo, Movie_ID, Seats, ScreenType, TicketPrice)

**a) Is it correct to assign Movie_ID as the primary key of the MOVIE relation? If not, suggest an appropriate primary key.**

**Answer:** Yes. Each movie is given its own Movie_ID, so Movie_ID is unique and never NULL for every tuple of MOVIE. MovieName is not a safe choice (two films, or a film and its remake, can have the same name), and ReleaseDate repeats (many films release on the same Friday). So Movie_ID is the correct primary key.

**b) Is it correct to assign AudiNo as the primary key of the AUDI relation? If not, suggest an appropriate primary key.**

**Answer:** Yes. Each tuple of AUDI describes one auditorium (its number of seats, screen type, ticket price and the movie it is showing), and every auditorium of the multiplex has a different number, so AudiNo uniquely identifies each tuple. Movie_ID cannot be the primary key of AUDI, because one movie can be shown in more than one auditorium, so Movie_ID repeats in AUDI. (If the multiplex later kept the history of every movie shown in every auditorium, AudiNo would repeat and a composite key such as {AudiNo, Movie_ID} would be needed.)

**c) Is there any foreign key in any of these relations?**

**Answer:** Yes. **Movie_ID in AUDI is a foreign key** referring to Movie_ID, the primary key of MOVIE (the master relation). It tells which movie is running in each auditorium, and it ensures that an auditorium can only show a movie that exists in MOVIE. MOVIE has no foreign key.

**12. For the database STUDENT-PROJECT given below, answer the following.**

**STUDENT**

| Roll No | Name | Class | Section | Registration_ID |
|---|---|---|---|---|
| 11 | Mohan | XI | 1 | IP-101-15 |
| 12 | Sohan | XI | 2 | IP-104-15 |
| 21 | John | XII | 1 | CS-103-14 |
| 22 | Meena | XII | 2 | CS-101-14 |
| 23 | Juhi | XII | 2 | CS-101-10 |

**PROJECT**

| ProjectNo | PName | SubmissionDate |
|---|---|---|
| 101 | Airline Database | 12/01/2018 |
| 102 | Library Database | 12/01/2018 |
| 103 | Employee Database | 15/01/2018 |
| 104 | Student Database | 12/01/2018 |
| 105 | Inventory Database | 15/01/2018 |
| 106 | Railway Database | 15/01/2018 |

**PROJECT ASSIGNED**

| Registration_ID | ProjectNo |
|---|---|
| IP-101-15 | 101 |
| IP-104-15 | 103 |
| CS-103-14 | 102 |
| CS-101-14 | 105 |
| CS-101-10 | 104 |

(Degree and cardinality: STUDENT 5 and 5; PROJECT 3 and 6; PROJECT ASSIGNED 2 and 5.)

**a) Name the primary key of each table.**

**Answer:**
- STUDENT: **Roll No** (Registration_ID is also unique, so it is the other candidate key).
- PROJECT: **ProjectNo** (PName could also be unique, but a number is the better identifier; SubmissionDate repeats).
- PROJECT ASSIGNED: **Registration_ID**. Each student is assigned one project, so each registration ID appears once. (ProjectNo happens to be unique in this instance too, but in general one project could be given to more than one student, so ProjectNo is not a safe primary key. If a student could be given several projects, the composite key {Registration_ID, ProjectNo} would be used.)

**b) Find the foreign key(s) in the table PROJECT ASSIGNED.**

**Answer:** There are two foreign keys:
- **Registration_ID**, referring to Registration_ID of STUDENT (it identifies which student got the project);
- **ProjectNo**, referring to ProjectNo, the primary key of PROJECT.

(For Registration_ID to be referred to, it must be a unique key of STUDENT, which it is, as an alternate key.)

**c) Is there any alternate key in the table STUDENT? Give justification for your answer.**

**Answer:** Yes, **Registration_ID**. Every student has a different registration ID (all five values are different and it identifies each student), so it is a candidate key. Since Roll No has been chosen as the primary key, Registration_ID, the candidate key not chosen, is the alternate key. Name is not an alternate key, because two students can have the same name; Class and Section obviously repeat.

**d) Can a user assign a duplicate value to the field Roll No of the STUDENT table? Justify.**

**Answer:** No. Roll No is the primary key of STUDENT, and a primary key must be unique and non-NULL for every tuple. If a duplicate roll number were allowed, two tuples could not be told apart by roll number, so the DBMS rejects any insertion or update that repeats an existing Roll No.

**13. For the above given database STUDENT-PROJECT, can we perform the following operations?**

**a) Insert a student record with a missing roll number value.**

**Answer: No.** Roll No is the primary key of STUDENT; a primary key cannot be NULL (entity integrity). A record with no roll number would be rejected.

**b) Insert a student record with a missing registration number value.**

**Answer: Yes.** Registration_ID is not the primary key; it is an alternate key, and unless it has been declared NOT NULL, a NULL value is permitted (a UNIQUE attribute may contain NULL). The record, e.g. (24, 'Asha', 'XII', 1, NULL), is accepted. Of course, until a registration ID is given, this student cannot be entered in PROJECT ASSIGNED.

**c) Insert a project detail without a submission date.**

**Answer: Yes.** SubmissionDate is not a key attribute and has no NOT NULL constraint, so the tuple, e.g. (107, 'Hospital Database', NULL), can be inserted with NULL as the date (date not decided yet).

**d) Insert a record with registration ID IP-101-19 and ProjectNo 206 in the table PROJECT ASSIGNED.**

**Answer: No.** Both values are foreign keys. There is no student with Registration_ID IP-101-19 in STUDENT and no project numbered 206 in PROJECT. Referential integrity requires every foreign key value to match an existing value in the referenced table, so the DBMS rejects this record. (It could be inserted only after the student and the project are first added to their own tables.)

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** A relation BOOK has degree 6 and cardinality 40. The librarian adds two new columns, inserts 15 new books, deletes 5 old books and then removes one column. Find the new degree and cardinality, and explain which of the two depends on the schema.

::: solve
Step: Degree counts columns. Start with 6, add 2 columns to get 8, then remove 1 column: degree = 7.
Step: Cardinality counts rows. Start with 40, insert 15 to get 55, then delete 5: cardinality = 50.
Step: Adding or removing a column changes the structure, which is the schema; adding or deleting rows changes only the instance.
Step: So degree depends on the schema and cardinality depends on the state of the relation.
Answer: The new degree is 6 + 2 − 1 = 7 and the new cardinality is 40 + 15 − 5 = 50. Degree is the number of attributes, so only adding or removing columns changes it; inserting or deleting tuples has no effect on degree. Cardinality is the number of tuples, so it changes with every insertion and deletion but not when columns are added. Since columns are part of the design of the table, degree depends on the schema, which changes rarely, while cardinality depends on the database instance, which changes frequently.
:::

**Q2.** In the ATTENDANCE relation (AttendanceDate, RollNumber, AttendanceStatus), explain why no single attribute can be the primary key, which composite key is used, and what the DBMS does if a teacher marks the same student twice on one day.

::: solve
Step: AttendanceDate repeats, because every student has a row for the same date.
Step: RollNumber repeats, because each student has one row for every school day; AttendanceStatus has only P or A.
Step: The pair {RollNumber, AttendanceDate} is unique: a student is marked only once on a date, so it is the composite primary key.
Step: A second entry with the same roll number and date duplicates the key, so the DBMS rejects it.
Answer: No single attribute of ATTENDANCE is unique. Many students share the same AttendanceDate, the same RollNumber occurs once for every working day, and AttendanceStatus takes only the values P and A. A student's attendance is, however, recorded exactly once on each date, so the combination {RollNumber, AttendanceDate} identifies each tuple and is used as the composite primary key. If the teacher tries to enter attendance of roll number 3 for 2025-07-01 a second time, the new tuple would repeat an existing primary key value, so the DBMS rejects it. This prevents duplicate or contradictory attendance entries.
:::

**Q3.** A coaching centre keeps a FEES file (StudentName, Phone, Course, AmountPaid, Date) and a separate RESULTS file (StudentName, Phone, Course, Marks). Identify three file-system problems this design will cause and suggest how a database design fixes them.

::: solve
Step: StudentName, Phone and Course are written in both files and again for every payment, so the data is redundant.
Step: If a phone number changes in FEES but not RESULTS, the copies disagree, which is data inconsistency.
Step: The files are not linked, so finding marks of students who have not paid fees needs a special program (isolation and difficulty in access).
Step: Fix: STUDENT(StudentID, Name, Phone), COURSE, FEES(StudentID, Date, AmountPaid), RESULT(StudentID, Course, Marks), linked by the key StudentID.
Answer: The design stores StudentName, Phone and Course in both files and repeats them with every fee payment, which is data redundancy. When a phone number is corrected in one file but not the other, the two copies no longer agree, which is data inconsistency. The two files are not linked to each other, so a question such as "marks of students with pending fees" needs a specially written program, showing data isolation and difficulty in access. In a database, student details are kept once in STUDENT(StudentID, Name, Phone), and FEES and RESULT store only the StudentID as a foreign key, so each fact is stored once and a single query can combine them.
:::

### Long answer question (5 marks)

**Q4.** A city library wants a database to record its members, its books and the books issued. Design the relations, choose primary, alternate, composite and foreign keys, and explain how your design obeys the properties of a relation and the integrity rules. State the degree of each relation.

::: solve
Step: Identify the entities: members, books and issues. Each becomes a relation with only its own facts.
Step: MEMBER(MemberID, Name, Phone, Address): MemberID primary key, Phone alternate key if phones are unique. BOOK(AccNo, Title, Author, ISBN, Price): AccNo primary key.
Step: ISSUE(MemberID, AccNo, IssueDate, ReturnDate): the same member can borrow the same copy on different days, so {AccNo, IssueDate} is a composite primary key.
Step: MemberID in ISSUE refers to MEMBER and AccNo refers to BOOK, so both are foreign keys; ReturnDate may be NULL until the book comes back.
Step: Degrees: MEMBER 4, BOOK 5, ISSUE 4. Check attribute names unique, values atomic, no duplicate tuples.
Answer: The library data covers three kinds of things, so three relations are used. MEMBER(MemberID, Name, Phone, Address) stores each member once; MemberID is the primary key, and Phone, if every member has a different number, is a candidate key that becomes an alternate key. BOOK(AccNo, Title, Author, ISBN, Price) stores each physical copy; the accession number AccNo is the primary key. ISSUE(MemberID, AccNo, IssueDate, ReturnDate) records each loan. One copy is issued many times over the years, and on any day it can be issued only once, so {AccNo, IssueDate} is a composite primary key.
Answer: MemberID in ISSUE is a foreign key referring to MEMBER, and AccNo in ISSUE is a foreign key referring to BOOK. Referential integrity therefore stops the library from issuing a book that is not in BOOK, or to a person who is not a member. Entity integrity means MemberID, AccNo and IssueDate can never be NULL in their tables. ReturnDate is not a key, so it is NULL while the book is still out, which is the correct meaning of NULL: a value not yet known.
Answer: The design follows the properties of a relation. Every attribute name inside a relation is unique, each value is atomic (one phone per cell, one date per cell) and taken from its own domain, and keys guarantee that no two tuples are identical. Names, titles and authors are stored only once, so there is no redundancy and no chance of inconsistent copies. The degree of MEMBER is 4, of BOOK 5 and of ISSUE 4; cardinalities depend on how many members, books and loans are entered.
:::

## Practice questions

1. (1 mark) What is the term for the number of tuples in a relation?
2. (1 mark) Which key is used to link two relations?
3. (1 mark) A relation has 3 candidate keys. How many alternate keys does it have?
4. (2 marks) Differentiate between a candidate key and an alternate key with an example.
5. (2 marks) What is meta-data? Where does a DBMS store it?
6. (2 marks) Give two reasons why a NULL value may be stored in an attribute, with an example of each.
7. (3 marks) Explain data redundancy, data inconsistency and data isolation using a school example.
8. (3 marks) State the three properties of a relation.
9. (4 marks, case-based) Consider the relations below.

   CUSTOMER

   | CustID | CName | City | Phone |
   |---|---|---|---|
   | C01 | Riya Gupta | Pune | 9876500011 |
   | C02 | Anil Verma | Delhi | 9876500022 |
   | C03 | Riya Gupta | Indore | 9876500033 |
   | C04 | Kiran Rao | Pune | NULL |

   ORDERS

   | OrderNo | CustID | Amount |
   |---|---|---|
   | 501 | C02 | 1200 |
   | 502 | C01 | 450 |
   | 503 | C02 | 999 |

   (a) Find the degree and cardinality of each relation. (b) Name the candidate keys and the primary key of CUSTOMER. (c) Identify the foreign key with its master relation. (d) Can the tuple (504, 'C09', 700) be inserted into ORDERS? Why?
10. (5 marks) What is a DBMS? Explain any four limitations of a file system and how a DBMS overcomes them.

### Answers

1. **Cardinality.**
2. **Foreign key** (it refers to the primary key of the other relation).
3. **Two.** One candidate key is chosen as the primary key; the other two are alternate keys.
4. A **candidate key** is any attribute (or minimal set) that can uniquely identify tuples; a relation may have several. An **alternate key** is a candidate key that was *not* chosen as the primary key. Example: in EMPLOYEE(EmployeeID, AadharNumber, Name), both EmployeeID and AadharNumber are candidate keys; if EmployeeID is made the primary key, AadharNumber is the alternate key.
5. Meta-data is "data about data": the description of the database, such as the names of tables and attributes, their data types and constraints. The DBMS stores it in the **data dictionary** (catalogue).
6. (i) The value is **unknown** at the moment: a new student's guardian ID, GUID = NULL until the form arrives. (ii) The value is **not applicable**: a guardian with no phone, GPhone = NULL; or ReturnDate of a book that has not yet been returned.
7. **Redundancy**: a student's name stored in the student file and again in every attendance and fee record. **Inconsistency**: the name corrected in the student file but not in the fee file, so the two copies disagree. **Isolation**: attendance kept in a spreadsheet and fees in a text file with no link, so combining them needs a special program.
8. (i) **Attributes**: each attribute has a unique name; the order of attributes is immaterial. (ii) **Tuples**: each tuple is distinct; the order of tuples is immaterial. (iii) **State**: all values of an attribute come from the same domain, each value is atomic (no lists in a cell), and NULL is used for unknown or non-applicable values.
9. (a) CUSTOMER: degree 4, cardinality 4. ORDERS: degree 3, cardinality 3. (b) CName is not unique (Riya Gupta twice) and City repeats. CustID is a candidate key. Phone has a NULL and phones may be shared or change, so it is not a dependable key; CustID is the only safe candidate key and is the **primary key**. (c) **CustID in ORDERS** is a foreign key referring to CustID of CUSTOMER (the master relation). It repeats (C02 twice), which is allowed. (d) **No.** C09 does not exist in CUSTOMER, so referential integrity is violated and the DBMS rejects the tuple. (OrderNo 504 itself is a new, valid primary key value.)
10. A **DBMS** is software that creates and manages a database (an organised collection of logically related data) and lets users store, retrieve and update it through queries, for example MySQL. Limitations of file systems and the DBMS remedy: (i) **Difficulty in access**: each new question needs a new program; a DBMS answers with SQL queries. (ii) **Data redundancy**: the same data repeated in many files; a DBMS stores each fact once in related tables. (iii) **Data inconsistency**: partially updated copies disagree; with a single copy and constraints, data stays consistent. (iv) **Data dependence**: programs break when the file format changes; a DBMS keeps the structure in its data dictionary, so programs are independent of storage. (Also acceptable: data isolation, solved by linking tables with keys; controlled data sharing, solved by user permissions.)
