---
title: Interface of Python with an SQL Database
chapter: 11
summary: Connecting a Python program to a MySQL database with mysql.connector - installing the connector, connect() and is_connected(), cursor(), execute() for DDL and DML, commit() and rollback(), fetchone(), fetchmany() and fetchall(), rowcount, closing, %s parameters versus format() strings and SQL injection, exception handling, and complete create/insert/display/search/update/delete and menu-driven programs, with the CBSE 4-mark "complete the statements" pattern. A CBSE syllabus topic that is not in the NCERT Class XII book.
---
## Chapter coverage

This topic is part of the CBSE Class XII Computer Science syllabus, but the NCERT Class XII Computer Science textbook does **not** have a chapter on it. These notes are written from the CBSE syllabus and the style of CBSE sample and board papers.

- ✅ 11.1 Why connect Python to an SQL database (front end and back end)
- ✅ 11.2 Installing and importing the connector · `pip install mysql-connector-python`, `import mysql.connector`, alias
- ✅ 11.3 Opening a connection · `connect()` with host, user, passwd/password, database · `is_connected()`
- ✅ 11.4 The cursor object · `cursor()`
- ✅ 11.5 Running SQL with `execute()` · DDL (create database and table) and DML · program to create database and table
- ✅ 11.6 Saving changes · `commit()` and why INSERT/UPDATE/DELETE need it · `rollback()` · insert records from input in a loop · what happens without commit
- ✅ 11.7 Putting Python values into a query · `format()`, f-strings, `%` operator · parameterised queries with `%s` and a tuple · SQL injection explained · `executemany()`
- ✅ 11.8 Reading the result of a SELECT · `fetchall()`, `fetchone()`, `fetchmany(n)` · display all records · reading row by row
- ✅ 11.9 The `rowcount` attribute
- ✅ 11.10 Closing the cursor and the connection
- ✅ 11.11 Handling errors · `try`/`except mysql.connector.Error` · rollback after a failed statement
- ✅ 11.12 Complete programs · search by key, update, delete, menu-driven program
- ✅ 11.13 CBSE 4-mark question patterns (complete Statement 1/2/3)
- ✅ 11.14 Practising without MySQL: Python's sqlite3 module and its `?` placeholder
- ✅ Exercise solutions (19 CBSE-style questions, all programs worked with output)

> **CBSE 2026-27:** This chapter is the last part of **Unit 3: Database Management (20 marks)**. The syllabus asks for: connecting SQL with Python; performing insert, update and delete queries using a cursor; displaying data using `connect()`, `cursor()`, `execute()`, `commit()`, `fetchone()`, `fetchall()` and `rowcount`; creating database connectivity applications; and using the `%s` format specifier or `format()` to put values into queries. In the board paper it almost always appears as a 4-mark question in which you complete missing statements (Statement 1, 2, 3...) of a Python–MySQL program, or write a short program, and it is also part of the practical exam (Python–SQL connectivity programs). It builds on SQL (Chapter 10), exception handling and functions.

## 11.1 Why connect Python to an SQL database

So far you have used MySQL directly: you open the MySQL command-line client, type an SQL command and see the result. That is fine for a programmer, but a school clerk, a shopkeeper or a student should not have to type `SELECT * FROM student WHERE rollno = 5;`. They want a simple program that asks "Enter roll number:" and shows the result.

Real applications are therefore built in two layers:

| Layer | Also called | Job | In our programs |
|---|---|---|---|
| Front end | user interface | Talks to the user: shows menus, takes input, prints results | Python program |
| Back end | database | Stores the data safely, applies constraints, runs queries | MySQL database |

The Python program builds an SQL command, sends it to MySQL, receives the answer and shows it in a friendly form. Python alone cannot talk to MySQL; it needs a **connector** (driver) library that knows how to send commands to the MySQL server and bring back results. The connector we use is **MySQL Connector/Python**, imported as `mysql.connector`.

Why this is useful:

- Users never type SQL; the program does it for them.
- Python can **check and process** data before storing it (validation) and after reading it (calculations, reports, charts).
- Data is stored **permanently** in the database, unlike Python lists and dictionaries, which vanish when the program ends; and unlike text, binary or CSV files, the database gives keys, constraints, fast searching and multi-user access.
- The same database can be used by many programs (a Python program, a website, the MySQL client) at the same time.

## 11.2 Installing and importing the connector

MySQL Connector/Python is not part of standard Python. It is installed once with **pip** from the command prompt (not inside the Python shell):

```
pip install mysql-connector-python
```

(Some older books write `pip install mysql-connector`; the package maintained by MySQL is `mysql-connector-python`.) You also need a MySQL server running, with a user name and password you know.

In the program, import the module:

```python
import mysql.connector
```

or with a short alias, as CBSE papers often do:

```python
import mysql.connector as sqltor      # any alias name: sqltor, mycon, ms, mysql ...
```

After `import mysql.connector as sqltor`, you write `sqltor.connect(...)` instead of `mysql.connector.connect(...)`.

If the connector is not installed, the import itself fails. This is the real error Python gives:

```
ModuleNotFoundError: No module named 'mysql'
```

## 11.3 Opening a connection: connect() and is_connected()

The first real step is to open a **connection** to the MySQL server with `connect()`. It returns a **connection object** that represents the link between the program and the database.

```python
con = mysql.connector.connect(host="localhost",
                              user="root",
                              passwd="tiger",
                              database="school")
```

| Argument | Meaning |
|---|---|
| `host` | Name or address of the computer running the MySQL server. `"localhost"` means this same computer |
| `user` | MySQL user name (often `"root"` on a school computer) |
| `passwd` or `password` | Password of that MySQL user. Both keyword names are accepted |
| `database` | (Optional) The database to use, e.g. `"school"`. If left out, you are connected to the server but no database is selected; use `USE dbname` or create one first |

All arguments are given as keyword arguments, and the values are strings.

**`is_connected()`** is a method of the connection object. It returns `True` if the connection to the server is open and `False` otherwise. It is used to confirm that `connect()` worked.

**Program 11.1: Check the connection**

```python
import mysql.connector

# connect to the MySQL server running on this computer
con = mysql.connector.connect(host="localhost",
                              user="root",
                              passwd="tiger")
if con.is_connected():
    print("Connected to MySQL successfully")
else:
    print("Connection failed")
con.close()
```

Output:

```
Connected to MySQL successfully
```

If the password is wrong, the server is not running, or the database named in `database=` does not exist, `connect()` does not return at all: it **raises an exception** (a subclass of `mysql.connector.Error`). Section 11.11 shows how to catch it.

## 11.4 The cursor object

A connection is like a telephone line to the database. To actually send SQL commands and receive their results, you need a **cursor**. A cursor is an object created from the connection with the `cursor()` method:

```python
cur = con.cursor()
```

The cursor:

- **sends** an SQL statement to the server through `execute()`;
- **holds** the rows returned by a SELECT query (the *result set*) and lets you read them with `fetchone()`, `fetchmany()` and `fetchall()`, keeping track of which row comes next;
- records how many rows were affected or fetched in `rowcount`.

You can create more than one cursor from one connection, but one is enough for school programs.

![Flow of a Python–MySQL program: import the connector, connect, create a cursor, execute a query, then commit for INSERT/UPDATE/DELETE or fetch rows for SELECT, repeat for the next query, and finally close the cursor and the connection](diagrams/c12-computer-science/ch11-python-mysql-flow.svg)

Every connectivity program follows these steps:

1. `import mysql.connector`
2. `con = mysql.connector.connect(...)` – open the connection
3. `cur = con.cursor()` – create a cursor
4. `cur.execute(query)` – run an SQL statement
5. For INSERT/UPDATE/DELETE: `con.commit()`. For SELECT: `cur.fetchall()` / `fetchone()` / `fetchmany(n)`
6. `cur.close()` and `con.close()` – release the cursor and the connection

## 11.5 Running SQL with execute()

`cursor.execute(query)` sends one SQL statement, written as a Python **string**, to the MySQL server. The semicolon at the end of the SQL command is not needed. Any SQL statement can be run this way:

- **DDL** (Data Definition Language): `CREATE DATABASE`, `CREATE TABLE`, `ALTER TABLE`, `DROP TABLE` – change the structure.
- **DML** (Data Manipulation Language): `INSERT`, `UPDATE`, `DELETE` – change the data; `SELECT` – read the data.

A second form, `cursor.execute(query, values)`, takes the values separately in a tuple; it is explained in Section 11.7.

**Program 11.2: Create a database and a table**

```python
import mysql.connector as sqltor

con = sqltor.connect(host="localhost", user="root", passwd="tiger")
cur = con.cursor()

cur.execute("CREATE DATABASE IF NOT EXISTS school")
cur.execute("USE school")                     # make school the current database
cur.execute("""CREATE TABLE IF NOT EXISTS student(
                   rollno INT PRIMARY KEY,
                   name   VARCHAR(30) NOT NULL,
                   class  CHAR(3),
                   marks  INT)""")
print("Database school and table student are ready")

cur.close()
con.close()
```

Output:

```
Database school and table student are ready
```

Points to note:

- The connection was opened **without** `database=` because the database did not exist yet. `USE school` then selects it. From now on, programs connect with `database="school"` directly.
- `IF NOT EXISTS` makes the program safe to run again; without it, running the program a second time raises an error because the database and table already exist.
- A long SQL statement can be written in a triple-quoted string over several lines.
- DDL statements do not need `commit()`: in MySQL a CREATE, ALTER or DROP statement is committed automatically (it also commits any pending changes).
- You can also run `cur.execute("SHOW TABLES")` or `cur.execute("DESC student")` and read the result with `fetchall()` like any SELECT.

## 11.6 Saving changes: commit() and rollback()

### Why INSERT, UPDATE and DELETE need commit()

MySQL works in **transactions**. A transaction is a group of changes that should either all happen or not happen at all. When a Python program connects through mysql.connector, **autocommit is off**: the INSERT, UPDATE and DELETE statements you execute are kept as *pending* changes of the current transaction. They become permanent, and visible to other users and other programs, only when you call

```python
con.commit()
```

Note that `commit()` is a method of the **connection** object (`con.commit()`), not of the cursor. If the program ends or the connection is closed without `commit()`, the pending changes are **discarded** (rolled back).

`con.rollback()` does the opposite of commit: it **cancels** all changes made since the last commit. It is used when something goes wrong halfway, for example when one of several related inserts fails.

| Statement type | Needs `commit()`? |
|---|---|
| SELECT | No (nothing is changed) |
| INSERT, UPDATE, DELETE | **Yes** |
| CREATE, ALTER, DROP (DDL) | No (committed automatically by MySQL) |

**Program 11.3: Insert records entered by the user (in a loop)**

```python
import mysql.connector

con = mysql.connector.connect(host="localhost", user="root",
                              passwd="tiger", database="school")
cur = con.cursor()

query = "INSERT INTO student (rollno, name, class, marks) VALUES (%s, %s, %s, %s)"
n = int(input("How many students? "))
for i in range(n):
    print("Student", i + 1)
    rno = int(input("  Roll number: "))
    name = input("  Name: ")
    cls = input("  Class: ")
    marks = int(input("  Marks: "))
    cur.execute(query, (rno, name, cls, marks))   # values go in a tuple

con.commit()                    # save all the new rows permanently
print(n, "record(s) saved")
cur.close()
con.close()
```

Output (sample run; the values after the prompts are typed by the user):

```
How many students? 3
Student 1
  Roll number: 1
  Name: Aarav
  Class: 12A
  Marks: 88
Student 2
  Roll number: 2
  Name: Diya
  Class: 12A
  Marks: 92
Student 3
  Roll number: 3
  Name: Kabir
  Class: 12B
  Marks: 67
3 record(s) saved
```

One `commit()` after the loop saves all three rows together. You may also commit inside the loop, after every insert; then each row is saved as soon as it is entered.

### What happens if you forget commit()

**Program 11.4: Insert without commit**

```python
import mysql.connector

def count_rows():
    con = mysql.connector.connect(host="localhost", user="root",
                                  passwd="tiger", database="school")
    cur = con.cursor()
    cur.execute("SELECT COUNT(*) FROM student")
    n = cur.fetchall()[0][0]       # result is [(count,)]
    cur.close()
    con.close()
    return n

print("Rows before:", count_rows())
con = mysql.connector.connect(host="localhost", user="root",
                              passwd="tiger", database="school")
cur = con.cursor()
cur.execute("INSERT INTO student VALUES (9, 'Tara', '12C', 77)")
print("rowcount after INSERT:", cur.rowcount)
cur.close()
con.close()                      # closed WITHOUT con.commit()
print("Rows after :", count_rows())
```

Output (run right after Program 11.3, when the table held 3 rows):

```
Rows before: 3
rowcount after INSERT: 1
Rows after : 3
```

The INSERT ran without any error and `rowcount` even says 1 row was inserted, but because the connection was closed without `commit()`, the row was thrown away. A new connection still sees 3 rows. This is the most common reason for "my program runs but the data is not in the table".

## 11.7 Putting Python values into a query

The values to insert or search for are usually in Python variables (often typed by the user). There are two ways to put them into the SQL statement. CBSE accepts both, and question papers use both.

### Method 1: build the query string with format(), an f-string or %

The query is built as an ordinary Python string, with the values pasted into it, and then executed.

**Program 11.5: Insert using format()**

```python
import mysql.connector as mysql

con = mysql.connect(host="localhost", user="root",
                    password="tiger", database="school")
cur = con.cursor()

rno = int(input("Roll number: "))
name = input("Name: ")
cls = input("Class: ")
marks = int(input("Marks: "))

# building the query text with format(); note the quotes around string values
query = "INSERT INTO student VALUES({}, '{}', '{}', {})".format(rno, name, cls, marks)
print(query)
cur.execute(query)
con.commit()
print("Record added")
cur.close()
con.close()
```

Output:

```
Roll number: 4
Name: Meera
Class: 12B
Marks: 75
INSERT INTO student VALUES(4, 'Meera', '12B', 75)
Record added
```

The printed query shows exactly what MySQL receives. Because the values are pasted as text, **string and date values must be enclosed in quotes inside the query** (`'{}'`), while numbers are written without quotes. Forgetting the quotes produces wrong SQL such as `VALUES(4, Meera, 12B, 75)`, which MySQL rejects.

The same can be done with an f-string:

**Program 11.6: Insert using an f-string**

```python
import mysql.connector

con = mysql.connector.connect(host="localhost", user="root",
                              passwd="tiger", database="school")
cur = con.cursor()
rno, name, cls, marks = 5, "Rohan", "12A", 81

# same idea with an f-string (string values still need quotes)
query = f"INSERT INTO student VALUES({rno}, '{name}', '{cls}', {marks})"
print(query)
cur.execute(query)
con.commit()
print(cur.rowcount, "record inserted")
cur.close()
con.close()
```

Output:

```
INSERT INTO student VALUES(5, 'Rohan', '12A', 81)
1 record inserted
```

Older CBSE papers also use Python's `%` string operator to build the string:

```python
query = "INSERT INTO student VALUES(%s, '%s', '%s', %s)" % (rno, name, cls, marks)
cur.execute(query)
```

Here `%` is Python's **string formatting operator** working on the string *before* it is sent: the result is the same text as with `format()`, and the quotes around strings are again your job. Note the difference from Method 2 below: there is a `%` between the string and the tuple, and only **one** argument is passed to `execute()`.

### Method 2: parameterised query with %s placeholders (recommended)

In a **parameterised query**, the SQL text contains the placeholder `%s` wherever a value is needed, and the values are passed **separately** to `execute()` as a **tuple** (the second argument):

```python
query = "INSERT INTO student (rollno, name, class, marks) VALUES (%s, %s, %s, %s)"
cur.execute(query, (rno, name, cls, marks))
```

Rules:

- mysql.connector uses `%s` for **every** data type: integers, decimals, strings and dates. Do not use `%d` or `%f`.
- Do **not** put quotes around `%s`. The connector adds the quoting and escaping itself. Write `WHERE name = %s`, not `WHERE name = '%s'`.
- The values must be in a **tuple** (or list), in the same order as the placeholders, one value per `%s`.
- For a single value, write a one-element tuple with a comma: `(rno,)`. Writing `(rno)` gives just an integer, not a tuple, and `execute()` raises an error.
- There is **no** `%` operator between the query and the tuple; there is a comma, because they are two separate arguments of `execute()`.

To insert many rows with one call, `executemany(query, list_of_tuples)` runs the same query once for each tuple in the list:

```python
rows = [(1, "Aarav", "12A", 88), (2, "Diya", "12A", 92)]
cur.executemany("INSERT INTO student VALUES (%s, %s, %s, %s)", rows)
con.commit()
```

### Why %s parameters are safer: SQL injection

With Method 1, whatever the user types becomes **part of the SQL command**. A user who types SQL symbols can change the meaning of the command. This attack is called **SQL injection**.

**Program 11.7: SQL injection demonstration**

```python
import mysql.connector

con = mysql.connector.connect(host="localhost", user="root",
                              passwd="tiger", database="school")
cur = con.cursor()
name = input("Enter name to search: ")

# UNSAFE: the typed text becomes part of the SQL command
query = "SELECT * FROM student WHERE name = '{}'".format(name)
print("Query sent:", query)
cur.execute(query)
print("Unsafe version found:", cur.fetchall())

# SAFE: the typed text is sent only as a value
cur.execute("SELECT * FROM student WHERE name = %s", (name,))
print("Safe version found  :", cur.fetchall())

cur.close()
con.close()
```

Output 1 (a normal user):

```
Enter name to search: Diya
Query sent: SELECT * FROM student WHERE name = 'Diya'
Unsafe version found: [(2, 'Diya', '12A', 92)]
Safe version found  : [(2, 'Diya', '12A', 92)]
```

Output 2 (a user who types `x' OR '1'='1`):

```
Enter name to search: x' OR '1'='1
Query sent: SELECT * FROM student WHERE name = 'x' OR '1'='1'
Unsafe version found: [(1, 'Aarav', '12A', 88), (2, 'Diya', '12A', 92), (3, 'Kabir', '12B', 67), (4, 'Meera', '12B', 75), (5, 'Rohan', '12A', 81)]
Safe version found  : []
```

What happened: the quote typed by the user **closed** the string in the query, and `OR '1'='1'` became a new condition that is true for every row. The unsafe query therefore returned the whole table, although no student has that name. An attacker could use the same trick to bypass a password check or, with other input, to change or delete data. With `%s`, the connector sends the typed text purely as a **value** (with its quotes escaped), so MySQL looks for a student literally named `x' OR '1'='1` and finds none.

A related everyday problem: a perfectly honest name such as `D'Souza` contains a quote, so the `format()` version builds broken SQL and fails, while the `%s` version stores it correctly. (In the exercises, a book by "K. D'Souza" is inserted with `%s` without any trouble.)

| Building the string (format / f-string / %) | Parameterised query (%s + tuple) |
|---|---|
| Values are pasted into the SQL text by Python | Values are passed separately to `execute()` |
| You must add quotes around strings and dates | No quotes; the connector handles them |
| Open to SQL injection | Protects against SQL injection |
| Breaks on values containing quotes (D'Souza) | Works for any value |
| `cur.execute(query)` – one argument | `cur.execute(query, values)` – two arguments |

## 11.8 Reading the result of a SELECT

When a SELECT statement is executed, MySQL sends back a **result set**. The cursor gives it to you row by row. **Each row is a tuple** (values in the order of the selected columns), and several rows come as a **list of tuples**. The three fetch methods:

| Method | Returns | When no rows are left |
|---|---|---|
| `fetchall()` | All the (remaining) rows as a list of tuples | an empty list `[]` |
| `fetchone()` | The next single row as a tuple | `None` |
| `fetchmany(n)` | The next *n* rows as a list of tuples (fewer if fewer remain) | an empty list `[]` |

The cursor remembers its position: each fetch continues from where the previous one stopped, and a row once fetched is not given again (to read it again, execute the query again).

**Program 11.8: Display all records**

```python
import mysql.connector

con = mysql.connector.connect(host="localhost", user="root",
                              passwd="tiger", database="school")
cur = con.cursor()

cur.execute("SELECT * FROM student ORDER BY rollno")
data = cur.fetchall()                 # list of tuples, one tuple per row
print("Total records:", cur.rowcount)
print(f"{'Roll':<6}{'Name':<10}{'Class':<7}{'Marks':>5}")
for row in data:
    print(f"{row[0]:<6}{row[1]:<10}{row[2]:<7}{row[3]:>5}")

cur.close()
con.close()
```

Output:

```
Total records: 5
Roll  Name      Class  Marks
1     Aarav     12A       88
2     Diya      12A       92
3     Kabir     12B       67
4     Meera     12B       75
5     Rohan     12A       81
```

`row[0]` is rollno, `row[1]` is name, and so on, following the column order of the table (for `SELECT *`) or of the column list in the query. Numbers come back as Python `int` and text as `str`. (Columns of type DATE come back as Python `datetime.date` objects and DECIMAL columns as `decimal.Decimal`.)

**Program 11.9: fetchone(), fetchmany() and fetchall() on one result**

```python
import mysql.connector

con = mysql.connector.connect(host="localhost", user="root",
                              passwd="tiger", database="school")
cur = con.cursor()
cur.execute("SELECT rollno, name FROM student ORDER BY rollno")

row = cur.fetchone()
print("fetchone()   :", row, "  rowcount =", cur.rowcount)
rows = cur.fetchmany(2)
print("fetchmany(2) :", rows, "  rowcount =", cur.rowcount)
rows = cur.fetchall()
print("fetchall()   :", rows, "  rowcount =", cur.rowcount)
print("fetchone()   :", cur.fetchone())

cur.close()
con.close()
```

Output:

```
fetchone()   : (1, 'Aarav')   rowcount = 1
fetchmany(2) : [(2, 'Diya'), (3, 'Kabir')]   rowcount = 3
fetchall()   : [(4, 'Meera'), (5, 'Rohan')]   rowcount = 5
fetchone()   : None
```

Notice that `fetchone()` returns a **tuple** while `fetchmany()` and `fetchall()` return a **list** of tuples, that `fetchall()` gave only the **remaining** two rows, and that once all rows are used up `fetchone()` returns `None`.

**Program 11.10: Reading rows one at a time with fetchone()**

```python
import mysql.connector

con = mysql.connector.connect(host="localhost", user="root",
                              passwd="tiger", database="school")
cur = con.cursor()
cur.execute("SELECT name, marks FROM student WHERE marks >= 80")

row = cur.fetchone()
while row is not None:            # fetchone() gives None after the last row
    print(row[0], "scored", row[1])
    row = cur.fetchone()
print("Rows read:", cur.rowcount)

cur.close()
con.close()
```

Output:

```
Aarav scored 88
Diya scored 92
Rohan scored 81
Rows read: 3
```

This style is useful when the result is very large, because only one row is held in memory at a time. A cursor can also be used directly in a `for` loop (`for row in cur: print(row)`), which fetches the rows one by one in the same way.

**Read the whole result before the next query.** With the default cursor, mysql.connector does not let you execute a new statement on a cursor while rows of the previous SELECT are still unread; it may raise an "unread result" error. So always finish reading a result (with `fetchall()`, or `fetchone()` until it returns `None`) before running the next query on the same cursor. Creating the cursor as `con.cursor(buffered=True)` makes it read the whole result at once and also avoids the problem.

## 11.9 The rowcount attribute

`cursor.rowcount` is an **attribute** (written without brackets) of the cursor that tells how many rows the last statement dealt with:

- After **INSERT, UPDATE or DELETE**: the number of rows **affected** (inserted, changed or deleted). If an UPDATE or DELETE matches no row, it is 0, which is how a program can tell the user "no such record".
- After a **SELECT**: the number of rows **fetched so far** from the cursor. After `fetchall()` it equals the total number of rows in the result. After one `fetchone()` it is 1, after a further `fetchmany(2)` it is 3, and so on (see Program 11.9).

Common exam trap: `rowcount` is not the number of rows *in the table*; it is about the last statement executed on that cursor. To count rows of a table, run `SELECT COUNT(*) FROM table` and fetch the answer.

## 11.10 Closing the cursor and the connection

When the work is finished:

```python
cur.close()      # release the cursor
con.close()      # disconnect from the MySQL server
```

Closing frees the resources held on the server and in the program; a MySQL server allows only a limited number of connections at once. Remember the order: commit first, then close. Closing the connection without committing loses the pending changes (Program 11.4). After `con.close()`, `con.is_connected()` returns `False` and the connection cannot be used again.

## 11.11 Handling errors with mysql.connector.Error

Many things can go wrong: a wrong password, the server not running, a mistyped SQL statement, a duplicate primary key, a NULL in a NOT NULL column. In each case mysql.connector **raises an exception**. All its exceptions are subclasses of **`mysql.connector.Error`**, for example `IntegrityError` (a constraint such as the primary key is violated) and `ProgrammingError` (for example an error in the SQL syntax). Catching `mysql.connector.Error` catches all of them. The exception object carries the MySQL error number in `errno` and the message in `msg` (for example, 1062 is MySQL's error number for a duplicate entry).

**Program 11.11: Catching a duplicate-key error**

```python
import mysql.connector
from mysql.connector import Error

try:
    con = mysql.connector.connect(host="localhost", user="root",
                                  passwd="tiger", database="school")
    cur = con.cursor()
    for rec in [(6, "Sana", "12B", 59), (2, "Dev", "12C", 70)]:
        try:
            cur.execute("INSERT INTO student VALUES (%s, %s, %s, %s)", rec)
            con.commit()
            print("Inserted", rec)
        except Error:
            con.rollback()          # undo the failed statement
            print("Could not insert", rec, "- roll number already used?")
    cur.close()
    con.close()
except Error as e:
    print("Database error:", e)
```

Output:

```
Inserted (6, 'Sana', '12B', 59)
Could not insert (2, 'Dev', '12C', 70) - roll number already used?
```

Roll number 2 already belongs to Diya, so the second INSERT violates the primary key. Without `try`/`except`, the program would stop with a traceback. The outer `try` catches connection errors (wrong password, server not running), and `print("Database error:", e)` shows MySQL's own message. A `finally:` block can be added to close the connection whether or not an error happened.

## 11.12 Complete programs

The programs below continue with the same `student` table. After Programs 11.3 to 11.11 the table holds roll numbers 1 to 6 (roll 6 is Sana).

**Program 11.12: Search a record by roll number (the key)**

```python
import mysql.connector

con = mysql.connector.connect(host="localhost", user="root",
                              passwd="tiger", database="school")
cur = con.cursor()

rno = int(input("Enter roll number to search: "))
cur.execute("SELECT * FROM student WHERE rollno = %s", (rno,))  # (rno,) is a 1-tuple
data = cur.fetchall()
if len(data) == 0:
    print("No student with roll number", rno)
else:
    r = data[0]
    print("Name :", r[1])
    print("Class:", r[2])
    print("Marks:", r[3])

cur.close()
con.close()
```

Output (two runs, made before the update in Program 11.13):

```
Enter roll number to search: 3
Name : Kabir
Class: 12B
Marks: 67
```

```
Enter roll number to search: 9
No student with roll number 9
```

Because rollno is the primary key, the result has at most one row. `fetchall()` returns `[]` when nothing matches, so `len(data) == 0` (or `not data`) tells us the record does not exist. Using `fetchone()` and testing `if row is None` is equally correct.

**Program 11.13: Update a record**

```python
import mysql.connector

con = mysql.connector.connect(host="localhost", user="root",
                              passwd="tiger", database="school")
cur = con.cursor()

rno = int(input("Roll number: "))
cur.execute("SELECT name, marks FROM student WHERE rollno = %s", (rno,))
data = cur.fetchall()
if not data:
    print("No such student")
else:
    print("Current record:", data[0])
    new_marks = int(input("New marks: "))
    cur.execute("UPDATE student SET marks = %s WHERE rollno = %s", (new_marks, rno))
    con.commit()
    print(cur.rowcount, "record updated")

cur.close()
con.close()
```

Output (two runs):

```
Roll number: 3
Current record: ('Kabir', 67)
New marks: 71
1 record updated
```

```
Roll number: 8
No such student
```

**Program 11.14: Delete a record (with confirmation)**

```python
import mysql.connector

con = mysql.connector.connect(host="localhost", user="root",
                              passwd="tiger", database="school")
cur = con.cursor()

rno = int(input("Roll number to delete: "))
cur.execute("SELECT name FROM student WHERE rollno = %s", (rno,))
data = cur.fetchall()
if not data:
    print("No such student")
else:
    ans = input("Delete " + data[0][0] + "? (y/n): ")
    if ans.lower() == "y":
        cur.execute("DELETE FROM student WHERE rollno = %s", (rno,))
        con.commit()
        print(cur.rowcount, "record deleted")
    else:
        print("Nothing deleted")

cur.close()
con.close()
```

Output (two runs):

```
Roll number to delete: 6
Delete Sana? (y/n): y
1 record deleted
```

```
Roll number to delete: 7
No such student
```

**Program 11.15: Menu-driven program**

All the operations are put in functions and called from a menu. One connection is opened at the start and used by every function.

```python
import mysql.connector

def add_student(con):
    cur = con.cursor()
    rno = int(input("Roll number: "))
    name = input("Name: ")
    cls = input("Class: ")
    marks = int(input("Marks: "))
    try:
        cur.execute("INSERT INTO student VALUES (%s, %s, %s, %s)",
                    (rno, name, cls, marks))
        con.commit()
        print("Record added")
    except mysql.connector.Error:
        con.rollback()
        print("Could not add the record (is the roll number already used?)")
    cur.close()

def show_all(con):
    cur = con.cursor()
    cur.execute("SELECT * FROM student ORDER BY rollno")
    data = cur.fetchall()
    if not data:
        print("Table is empty")
    for r in data:
        print(r)
    cur.close()

def search(con):
    cur = con.cursor()
    rno = int(input("Roll number to search: "))
    cur.execute("SELECT * FROM student WHERE rollno = %s", (rno,))
    data = cur.fetchall()
    print(data[0] if data else "Not found")
    cur.close()

def update_marks(con):
    cur = con.cursor()
    rno = int(input("Roll number: "))
    marks = int(input("New marks: "))
    cur.execute("UPDATE student SET marks = %s WHERE rollno = %s", (marks, rno))
    con.commit()
    print(cur.rowcount, "record(s) updated")
    cur.close()

def delete_student(con):
    cur = con.cursor()
    rno = int(input("Roll number to delete: "))
    cur.execute("DELETE FROM student WHERE rollno = %s", (rno,))
    con.commit()
    print(cur.rowcount, "record(s) deleted")
    cur.close()

con = mysql.connector.connect(host="localhost", user="root",
                              passwd="tiger", database="school")
while True:
    print("--- STUDENT MENU ---")
    print("1 Add  2 Show all  3 Search  4 Update marks  5 Delete  6 Exit")
    ch = input("Enter choice: ")
    if ch == "1":
        add_student(con)
    elif ch == "2":
        show_all(con)
    elif ch == "3":
        search(con)
    elif ch == "4":
        update_marks(con)
    elif ch == "5":
        delete_student(con)
    elif ch == "6":
        print("Bye")
        break
    else:
        print("Invalid choice")
con.close()
```

Output (sample session):

```
--- STUDENT MENU ---
1 Add  2 Show all  3 Search  4 Update marks  5 Delete  6 Exit
Enter choice: 1
Roll number: 6
Name: Sana
Class: 12B
Marks: 59
Record added
--- STUDENT MENU ---
1 Add  2 Show all  3 Search  4 Update marks  5 Delete  6 Exit
Enter choice: 2
(1, 'Aarav', '12A', 88)
(2, 'Diya', '12A', 92)
(3, 'Kabir', '12B', 71)
(4, 'Meera', '12B', 75)
(5, 'Rohan', '12A', 81)
(6, 'Sana', '12B', 59)
--- STUDENT MENU ---
1 Add  2 Show all  3 Search  4 Update marks  5 Delete  6 Exit
Enter choice: 3
Roll number to search: 6
(6, 'Sana', '12B', 59)
--- STUDENT MENU ---
1 Add  2 Show all  3 Search  4 Update marks  5 Delete  6 Exit
Enter choice: 4
Roll number: 6
New marks: 64
1 record(s) updated
--- STUDENT MENU ---
1 Add  2 Show all  3 Search  4 Update marks  5 Delete  6 Exit
Enter choice: 5
Roll number to delete: 6
1 record(s) deleted
--- STUDENT MENU ---
1 Add  2 Show all  3 Search  4 Update marks  5 Delete  6 Exit
Enter choice: 9
Invalid choice
--- STUDENT MENU ---
1 Add  2 Show all  3 Search  4 Update marks  5 Delete  6 Exit
Enter choice: 6
Bye
```

Here update and delete report `rowcount`; if the roll number does not exist, they print "0 record(s) updated/deleted". Checking with a SELECT first, as in Program 11.13, lets the program show the old record and give a clearer message.

## 11.13 CBSE 4-mark question patterns

In the board paper, a Python–MySQL program is given with some lines missing, marked Statement 1, Statement 2, ... and the connection details (user, password, database) are stated. You write only the missing statements. The missing lines are almost always among these:

| Task in the question | Statement to write |
|---|---|
| create the cursor object | `mycursor = con1.cursor()` |
| execute the query | `mycursor.execute(querry)` or `mycursor.execute(query, values)` |
| make changes permanent | `con1.commit()` |
| read all records into `data` | `data = mycursor.fetchall()` |
| read one record | `row = mycursor.fetchone()` |
| number of rows affected/fetched | `mycursor.rowcount` |
| write the query with placeholders | `"... WHERE marks > %s"` |
| close the connection | `con1.close()` |

Always use the exact object names given in the question (`con1`, `mycursor`, `querry`...).

### Pattern 1: insert a record entered by the user

The code below inserts a record into the table Student(RollNo integer, Name string, Clas string, Marks integer) of the database `school`. User name: root, password: tiger. Write Statement 1 to create the cursor object, Statement 2 to execute the command that inserts the record, and Statement 3 to make the insertion permanent.

```python
import mysql.connector as mysql

def sql_data():
    con1 = mysql.connect(host="localhost", user="root",
                         password="tiger", database="school")
    mycursor = ________________                             # Statement 1
    rno = int(input("Enter Roll Number :: "))
    name = input("Enter Name :: ")
    clas = input("Enter Class :: ")
    marks = int(input("Enter Marks :: "))
    querry = "INSERT INTO student VALUES({}, '{}', '{}', {})".format(rno, name, clas, marks)
    ________________                                        # Statement 2
    ________________                                        # Statement 3
    print("Data Added successfully")

sql_data()
```

Answer: Statement 1: `con1.cursor()`  Statement 2: `mycursor.execute(querry)`  Statement 3: `con1.commit()`

Completed program and output:

```python
import mysql.connector as mysql

def sql_data():
    con1 = mysql.connect(host="localhost", user="root",
                         password="tiger", database="school")
    mycursor = con1.cursor()                                # Statement 1
    rno = int(input("Enter Roll Number :: "))
    name = input("Enter Name :: ")
    clas = input("Enter Class :: ")
    marks = int(input("Enter Marks :: "))
    querry = "INSERT INTO student VALUES({}, '{}', '{}', {})".format(rno, name, clas, marks)
    mycursor.execute(querry)                                # Statement 2
    con1.commit()                                           # Statement 3
    print("Data Added successfully")

sql_data()
```

```
Enter Roll Number :: 7
Enter Name :: Ishita
Enter Class :: 12C
Enter Marks :: 85
Data Added successfully
```

### Pattern 2: display records satisfying a condition

Write Statement 1 to create the cursor, Statement 2 to execute the query that extracts the records of students whose marks are greater than 75, and Statement 3 to read the complete result into the object `data`.

```python
import mysql.connector as mysql

def sql_data():
    con1 = mysql.connect(host="localhost", user="root",
                         password="tiger", database="school")
    mycursor = con1.cursor()                                 # Statement 1
    print("Students with marks greater than 75 are :")
    mycursor.execute("SELECT * FROM student WHERE marks > 75")   # Statement 2
    data = mycursor.fetchall()                               # Statement 3
    for i in data:
        print(i)

sql_data()
```

Output (table as at the end of Pattern 1):

```
Students with marks greater than 75 are :
(1, 'Aarav', '12A', 88)
(2, 'Diya', '12A', 92)
(5, 'Rohan', '12A', 81)
(7, 'Ishita', '12C', 85)
```

### Pattern 3: update with a placeholder and report rowcount

Write Statement 1, the UPDATE query that raises by 5 the marks of all students of a class entered by the user (use a placeholder); Statement 2 to execute it; Statement 3 to save the change.

```python
import mysql.connector

con = mysql.connector.connect(host="localhost", user="root",
                              passwd="tiger", database="school")
cur = con.cursor()
cls = input("Class whose marks are to be raised by 5: ")
query = "UPDATE student SET marks = marks + 5 WHERE class = %s"   # Statement 1
cur.execute(query, (cls,))                                        # Statement 2
con.commit()                                                      # Statement 3
print(cur.rowcount, "record(s) updated")
cur.close()
con.close()
```

Output:

```
Class whose marks are to be raised by 5: 12B
2 record(s) updated
```

(Class 12B had Kabir and Meera, so two rows changed: Kabir 71 → 76 and Meera 75 → 80.)

**How marks are given in these questions:** usually 1 mark for each correct statement (sometimes ½ + ½). Writing `mycursor.commit()` instead of `con1.commit()`, forgetting the brackets in `con1.cursor()`, or using a name not given in the question loses the mark.

## 11.14 Practising without MySQL: the sqlite3 module

If MySQL is not installed on your home computer, you can still practise the cursor–execute–fetch–commit pattern with **sqlite3**, a small database module that comes with Python. The methods have the same names. The main visible difference is the placeholder: **sqlite3 uses `?`**, while **mysql.connector uses `%s`**. In the exam, always write the MySQL version with `%s`.

```python
import sqlite3

con = sqlite3.connect(":memory:")          # a temporary database in memory
cur = con.cursor()
cur.execute("CREATE TABLE student(rollno INT PRIMARY KEY, name VARCHAR(30), marks INT)")
cur.execute("INSERT INTO student VALUES (?, ?, ?)", (1, "Aarav", 88))   # ? not %s
cur.execute("INSERT INTO student VALUES (?, ?, ?)", (2, "Diya", 92))
con.commit()
cur.execute("SELECT * FROM student WHERE marks > ?", (90,))
print(cur.fetchall())
con.close()
```

Output:

```
[(2, 'Diya', 92)]
```

(Another difference: in sqlite3, `rowcount` after a SELECT is always -1, whereas in mysql.connector it gives the number of rows fetched.)

## Key terms

- **Front end / back end**: the user-facing program (Python) / the data store (MySQL).
- **Connector (driver)**: library that lets Python talk to a database server; for MySQL, `mysql-connector-python`, imported as `mysql.connector`.
- **Connection object**: returned by `connect()`; represents the link to the server; has `cursor()`, `commit()`, `rollback()`, `is_connected()`, `close()`.
- **Cursor**: object created by `con.cursor()` that executes SQL statements and holds and returns the result rows.
- **Result set**: the rows returned by a SELECT.
- **`execute(query[, values])`**: runs one SQL statement.
- **`executemany(query, list_of_tuples)`**: runs one statement for each tuple.
- **`fetchone()` / `fetchmany(n)` / `fetchall()`**: return the next row (tuple or None) / next n rows (list) / all remaining rows (list).
- **`rowcount`**: number of rows affected by the last INSERT/UPDATE/DELETE, or fetched so far after a SELECT.
- **Transaction**: group of changes that are saved together.
- **`commit()`**: makes pending changes permanent. **`rollback()`**: cancels changes since the last commit.
- **Autocommit**: saving every statement automatically; off by default in mysql.connector.
- **Parameterised query**: SQL with `%s` placeholders whose values are passed separately as a tuple.
- **SQL injection**: attack in which typed input changes the meaning of an SQL command built by string formatting.
- **`mysql.connector.Error`**: base class of all exceptions raised by the connector.

## Summary / Key points to remember

- A Python program (front end) works with a MySQL database (back end) through the connector `mysql.connector`, installed with `pip install mysql-connector-python`.
- Steps: import → `connect(host, user, passwd/password, database)` → `cursor()` → `execute()` → `commit()` (for changes) or fetch (for SELECT) → `close()`.
- `is_connected()` returns True when the connection is open.
- `execute()` runs any SQL statement given as a string: DDL (CREATE, ALTER, DROP) or DML (INSERT, UPDATE, DELETE, SELECT).
- INSERT, UPDATE and DELETE must be followed by `con.commit()`; otherwise the changes are lost when the connection closes. `con.rollback()` undoes uncommitted changes. DDL is committed automatically by MySQL; SELECT needs no commit.
- `fetchone()` returns one tuple or None; `fetchmany(n)` returns a list of up to n tuples; `fetchall()` returns a list of all remaining tuples ([] if none). Fetching continues from the current position.
- `rowcount` = rows affected (DML) or rows fetched so far (SELECT).
- Values can be put into queries with `format()`/f-strings/`%` (you add the quotes) or, better, with `%s` placeholders and a tuple passed to `execute()` (no quotes, safe from SQL injection). A single value needs `(value,)`.
- Catch database errors with `try`/`except mysql.connector.Error`, and roll back after a failed change.
- Complete programs: create database/table, insert in a loop, display, search, update, delete, menu-driven.

## Common mistakes in the exam

- **Forgetting `con.commit()`** after INSERT/UPDATE/DELETE, or writing `cur.commit()` (commit belongs to the connection, not the cursor).
- **Missing brackets**: `con.cursor` instead of `con.cursor()`, `cur.fetchall` instead of `cur.fetchall()`. But `rowcount` has **no** brackets: `cur.rowcount`, not `cur.rowcount()`.
- **One-value tuple without a comma**: `cur.execute("... WHERE rollno = %s", (5))` is wrong; write `(5,)`.
- **Using `%d` or quoting `%s`** in a parameterised query. mysql.connector uses plain `%s` for all types, with no quotes.
- **Mixing the two methods**: `cur.execute("... %s" % (x,))` is string formatting (needs quotes for strings), while `cur.execute("... %s", (x,))` is parameter passing. Note the `%` versus the comma.
- **Forgetting quotes around strings** in a `format()` query: `"... VALUES({}, {})".format(1, "Aarav")` builds `VALUES(1, Aarav)`, which MySQL rejects.
- **Expecting `fetchone()` to return a list** or `fetchall()` to return a tuple. fetchone → tuple (or None); fetchall/fetchmany → list of tuples.
- **Thinking `fetchall()` returns all rows after some were already fetched**: it returns only the remaining rows.
- **Reading `rowcount` as the number of rows in the table**: it refers only to the last statement (and, after SELECT, to rows fetched so far).
- **Spelling the method `connect()` as `connection()`**, or importing `mysql.connecter`/`MySQLdb` when the question uses `mysql.connector`.
- **Running a new query while rows of the previous SELECT are unread** on the same cursor; fetch all rows first.

## Exercise solutions

For the program questions, assume a MySQL database `library` (user `root`, password `admin`) with the table `book` created in Question 14:

| bno | title | author | price | qty |
|---|---|---|---|---|
| 101 | Python Basics | R. Gupta | 450 | 10 |
| 102 | Learn SQL | S. Rao | 380 | 4 |
| 103 | Data Structures | A. Khan | 520 | 0 |
| 104 | Networking | P. Nair | 300 | 7 |
| 105 | AI for All | R. Gupta | 610 | 0 |

Questions 7, 12, 13, 15 and 18 use the table exactly as shown. Questions 19, 16 and 17 change the table; their outputs are for that order of running (19, then 16, then 17).

**1. Why do we need to connect Python with an SQL database? (2 marks)**

**Answer:** A database such as MySQL stores data permanently and safely, with keys, constraints and fast searching, but working with it directly needs SQL commands that ordinary users do not know. Python is good at building user-friendly programs: menus, input checking, calculations and reports. By connecting the two, Python acts as the **front end** that takes input from the user, builds the SQL command and shows the result, while MySQL acts as the **back end** that stores the data. Users can then add, search, update and delete records without typing SQL, and the data remains in the database after the program ends.

**2. Name the library used to connect Python with MySQL. Write the command to install it and the statement to import it with the alias `mycon`. (2 marks)**

**Answer:** MySQL Connector/Python, the module `mysql.connector`.
Install (at the command prompt): `pip install mysql-connector-python`
Import: `import mysql.connector as mycon`

**3. Write the statement to connect to the MySQL database `library` on the same computer, with user name `root` and password `admin`. Explain each argument. (2 marks)**

**Answer:**

```python
import mysql.connector
con = mysql.connector.connect(host="localhost", user="root",
                              passwd="admin", database="library")
```

`host="localhost"`: the MySQL server runs on this computer. `user="root"`: the MySQL user name. `passwd="admin"` (or `password="admin"`): that user's password. `database="library"`: the database to be used. `connect()` returns a connection object, stored in `con`.

**4. What is the use of `is_connected()`? Write code that prints "Connected" or "Not connected". (2 marks)**

**Answer:** `is_connected()` is a method of the connection object that returns `True` if the connection with the MySQL server is open and `False` otherwise. It is used to check that the connection was made successfully before running queries.

```python
if con.is_connected():
    print("Connected")
else:
    print("Not connected")
```

**5. What is a cursor? How is it created? (2 marks)**

**Answer:** A cursor is an object, created from the connection, through which SQL statements are executed and their results are read. It sends a query to the server with `execute()`, holds the rows returned by a SELECT (the result set), remembers which row comes next, and returns rows with `fetchone()`, `fetchmany()` and `fetchall()`. It also records the number of rows affected or fetched in `rowcount`. It is created with the `cursor()` method of the connection object: `cur = con.cursor()`.

**6. Differentiate between `fetchone()`, `fetchmany(n)` and `fetchall()`. (3 marks)**

**Answer:**

| | `fetchone()` | `fetchmany(n)` | `fetchall()` |
|---|---|---|---|
| Rows returned | the next one row | the next n rows (fewer if fewer remain) | all the remaining rows |
| Return type | a tuple | a list of tuples | a list of tuples |
| When no row is left | `None` | `[]` | `[]` |
| Typical use | reading row by row in a loop, or one-row results | reading in batches | reading the whole result at once |

All three continue from the current position of the cursor, so rows already fetched are not returned again.

**7. The `book` table is as shown above. Find the output. (3 marks)**

```python
import mysql.connector

con = mysql.connector.connect(host="localhost", user="root",
                              passwd="admin", database="library")
cur = con.cursor()
cur.execute("SELECT bno, title FROM book ORDER BY bno")
a = cur.fetchone()
b = cur.fetchmany(2)
print(a)
print(len(b), cur.rowcount)
c = cur.fetchall()
print(c[-1][1], len(c), cur.rowcount)
cur.close()
con.close()
```

**Answer:**

```
(101, 'Python Basics')
2 3
AI for All 2 5
```

Working: `fetchone()` gives the first row as a tuple. `fetchmany(2)` gives rows 102 and 103 (a list of 2), and 3 rows have now been fetched, so `rowcount` is 3. `fetchall()` gives the remaining 2 rows (104 and 105); the last of these is book 105, whose title is "AI for All"; all 5 rows have been fetched, so `rowcount` is 5.

**8. Why is `commit()` needed? Which SQL statements need it? What happens if it is not called? (3 marks)**

**Answer:** mysql.connector starts with autocommit off, so changes made by INSERT, UPDATE and DELETE are only pending changes of the current transaction. `con.commit()` (a method of the connection object) makes them permanent in the database and visible to other users. It is needed after **INSERT, UPDATE and DELETE**. A SELECT changes nothing, so it does not need commit; DDL statements such as CREATE TABLE are committed automatically by MySQL. If `commit()` is not called, the changes are discarded when the connection is closed or the program ends, so the program appears to work, `rowcount` may even show 1, but the table is unchanged (Program 11.4).

**9. What is the use of `rollback()`? Give an example. (2 marks)**

**Answer:** `con.rollback()` cancels all changes made since the last `commit()`, returning the database to its last saved state. It is used when an error occurs partway through a group of changes, so that a half-done set of changes is not saved. Example:

```python
try:
    cur.execute("UPDATE book SET qty = qty - 1 WHERE bno = %s", (101,))
    cur.execute("INSERT INTO issue VALUES (%s, %s)", (101, "M17"))
    con.commit()          # both changes saved together
except mysql.connector.Error:
    con.rollback()        # neither change is saved
```

If the INSERT fails, the UPDATE that reduced the quantity is also undone, so the stock count stays correct.

**10. What is a parameterised query? Rewrite the following using `%s` placeholders. (3 marks)**

```python
q = "INSERT INTO book VALUES({}, '{}', '{}', {}, {})".format(bno, title, author, price, qty)
cur.execute(q)
```

**Answer:** A parameterised query is an SQL statement in which the values are not written into the text; instead placeholders (`%s` in mysql.connector) mark where values go, and the actual values are passed separately to `execute()` as a tuple. The connector inserts them safely, adding quotes and escaping special characters itself.

```python
q = "INSERT INTO book VALUES (%s, %s, %s, %s, %s)"
cur.execute(q, (bno, title, author, price, qty))
con.commit()
```

Tested with a title and author that contain apostrophes:

```python
import mysql.connector

con = mysql.connector.connect(host="localhost", user="root",
                              passwd="admin", database="library")
cur = con.cursor()
bno, title, author, price, qty = 106, "O'Reilly Tales", "K. D'Souza", 350, 3
cur.execute("INSERT INTO book VALUES (%s, %s, %s, %s, %s)",
            (bno, title, author, price, qty))
con.commit()
cur.execute("SELECT title, author FROM book WHERE bno = %s", (bno,))
print(cur.fetchall())
cur.close()
con.close()
```

Output:

```
[("O'Reilly Tales", "K. D'Souza")]
```

(The `format()` version would have built `'O'Reilly Tales'`, which is broken SQL.)

**11. What is SQL injection? How does the use of `%s` parameters prevent it? (3 marks)**

**Answer:** SQL injection is an attack in which a user types input containing SQL symbols (such as a quote followed by `OR '1'='1`) so that, when the program pastes the input into a query string with `format()` or `+`, the input changes the structure of the SQL command. For example, `"SELECT * FROM users WHERE name = '{}'".format(name)` with the input `x' OR '1'='1` becomes `... WHERE name = 'x' OR '1'='1'`, a condition true for every row, so all records are shown; similar tricks can bypass logins or modify data. With a parameterised query, `cur.execute("SELECT * FROM users WHERE name = %s", (name,))`, the SQL text is fixed and the input is sent only as a **data value**; the connector escapes its quotes, so the typed text can never become part of the command. MySQL simply searches for a user with that strange name and finds none (Program 11.7).

**12. Find and correct the errors in the following code. (3 marks)**

```python
import mysql.connector as m
con = m.connect(host="localhost", user="root", passwd="admin", database="library")
cur = con.cursor
cur.execute("SELECT * FROM book WHERE bno = %d", (101))
row = cur.fetchall
print(row)
```

**Answer:** (i) `con.cursor` must be called: `con.cursor()`. (ii) mysql.connector uses `%s` for all values, not `%d`. (iii) `(101)` is just the integer 101; a one-value tuple needs a comma: `(101,)`. (iv) `cur.fetchall` must be called: `cur.fetchall()`. Corrected code and output:

```python
import mysql.connector as m

con = m.connect(host="localhost", user="root", passwd="admin", database="library")
cur = con.cursor()
cur.execute("SELECT * FROM book WHERE bno = %s", (101,))
row = cur.fetchall()
print(row)
con.close()
```

```
[(101, 'Python Basics', 'R. Gupta', 450, 10)]
```

**13. Find the output, given the `book` table above. (3 marks)**

```python
import mysql.connector

con = mysql.connector.connect(host="localhost", user="root",
                              passwd="admin", database="library")
cur = con.cursor()
cur.execute("SELECT title, price FROM book WHERE price > 400 ORDER BY price DESC")
while True:
    rows = cur.fetchmany(2)
    if not rows:
        break
    print(rows)
print("Total:", cur.rowcount)
cur.close()
con.close()
```

**Answer:**

```
[('AI for All', 610), ('Data Structures', 520)]
[('Python Basics', 450)]
Total: 3
```

Working: three books cost more than 400 (610, 520, 450), in descending order of price. The first `fetchmany(2)` returns two of them, the second returns the one remaining, and the third returns `[]`, which ends the loop. Three rows were fetched in all, so `rowcount` is 3.

**14. Write a program to create the database `library` and the table `book`, and insert the five records shown above. (4 marks)**

**Answer:**

```python
import mysql.connector

con = mysql.connector.connect(host="localhost", user="root", passwd="admin")
cur = con.cursor()
cur.execute("CREATE DATABASE IF NOT EXISTS library")
cur.execute("USE library")
cur.execute("""CREATE TABLE IF NOT EXISTS book(
                   bno    INT PRIMARY KEY,
                   title  VARCHAR(40) NOT NULL,
                   author VARCHAR(30),
                   price  INT,
                   qty    INT)""")
books = [(101, "Python Basics", "R. Gupta", 450, 10),
         (102, "Learn SQL", "S. Rao", 380, 4),
         (103, "Data Structures", "A. Khan", 520, 0),
         (104, "Networking", "P. Nair", 300, 7),
         (105, "AI for All", "R. Gupta", 610, 0)]
query = "INSERT INTO book VALUES (%s, %s, %s, %s, %s)"
for b in books:
    cur.execute(query, b)
con.commit()
print(len(books), "books added")
cur.close()
con.close()
```

Output:

```
5 books added
```

(The loop can be replaced by `cur.executemany(query, books)`.)

**15. Write a program that accepts a lowest and a highest price from the user and displays the books whose price lies in that range. (3 marks)**

**Answer:**

```python
import mysql.connector

con = mysql.connector.connect(host="localhost", user="root",
                              passwd="admin", database="library")
cur = con.cursor()
low = int(input("Lowest price : "))
high = int(input("Highest price: "))
cur.execute("SELECT bno, title, price FROM book WHERE price BETWEEN %s AND %s",
            (low, high))
data = cur.fetchall()
if not data:
    print("No book in this range")
for bno, title, price in data:
    print(bno, title, price, sep=" | ")
print(len(data), "book(s) found")
cur.close()
con.close()
```

Output (two runs):

```
Lowest price : 350
Highest price: 500
101 | Python Basics | 450
102 | Learn SQL | 380
2 book(s) found
```

```
Lowest price : 700
Highest price: 900
No book in this range
0 book(s) found
```

(The order of rows without ORDER BY depends on MySQL; add `ORDER BY price` if a fixed order is wanted.)

**16. Write a program to increase by ₹50 the price of every book of an author entered by the user, and display how many books were updated. (3 marks)**

**Answer:**

```python
import mysql.connector

con = mysql.connector.connect(host="localhost", user="root",
                              passwd="admin", database="library")
cur = con.cursor()
auth = input("Author: ")
cur.execute("UPDATE book SET price = price + 50 WHERE author = %s", (auth,))
con.commit()
print("Price raised for", cur.rowcount, "book(s)")
cur.close()
con.close()
```

Output (run after Question 19's issues):

```
Author: R. Gupta
Price raised for 2 book(s)
```

**17. Write a program to delete all books that are out of stock (qty = 0), report how many were deleted, and display the remaining books. (3 marks)**

**Answer:**

```python
import mysql.connector

con = mysql.connector.connect(host="localhost", user="root",
                              passwd="admin", database="library")
cur = con.cursor()
cur.execute("DELETE FROM book WHERE qty = 0")
con.commit()
print(cur.rowcount, "out-of-stock book(s) removed")
cur.execute("SELECT bno, title, qty FROM book")
for row in cur.fetchall():
    print(row)
cur.close()
con.close()
```

Output (run after Questions 19 and 16; three copies of book 102 had been issued, leaving 1):

```
2 out-of-stock book(s) removed
(101, 'Python Basics', 10)
(102, 'Learn SQL', 1)
(104, 'Networking', 7)
```

**18. Write a function `count_costly(limit)` that returns the number of books whose price is more than `limit`, using `COUNT(*)`. (2 marks)**

**Answer:**

```python
import mysql.connector

def count_costly(limit):
    con = mysql.connector.connect(host="localhost", user="root",
                                  passwd="admin", database="library")
    cur = con.cursor()
    cur.execute("SELECT COUNT(*) FROM book WHERE price > %s", (limit,))
    n = cur.fetchall()[0][0]      # the result is [(n,)]
    cur.close()
    con.close()
    return n

print("Books costing more than 400:", count_costly(400))
```

Output (original five books):

```
Books costing more than 400: 3
```

`COUNT(*)` returns one row with one value, so the result is `[(3,)]`, and `[0][0]` takes out the number. (`cur.fetchone()[0]` is also commonly written.)

**19. (Case-based, 4 marks) The librarian issues copies of a book. The program below accepts the book number and number of copies issued, checks the stock and reduces `qty`. Write Statement 1 to execute a query that fetches the qty of the given book (use a placeholder), Statement 2 to read the result into `data`, and Statement 3 to save the change. Also state what is printed for the inputs (102, 3), (104, 9) and (120, 1).**

```python
import mysql.connector as ms

con = ms.connect(host="localhost", user="root", passwd="admin", database="library")
cur = con.cursor()
bno = int(input("Book number: "))
issued = int(input("Copies issued: "))
________________________________________                           # Statement 1
data = ________________                                             # Statement 2
if not data:
    print("No such book")
elif data[0][0] < issued:
    print("Only", data[0][0], "copies available")
else:
    cur.execute("UPDATE book SET qty = qty - %s WHERE bno = %s", (issued, bno))
    ________________                                                # Statement 3
    print("Issued. Copies left:", data[0][0] - issued)
cur.close()
con.close()
```

**Answer:**
Statement 1: `cur.execute("SELECT qty FROM book WHERE bno = %s", (bno,))`
Statement 2: `cur.fetchall()`
Statement 3: `con.commit()`

Outputs (book 102 had 4 copies, book 104 had 7, and there is no book 120):

```
Book number: 102
Copies issued: 3
Issued. Copies left: 1
```

```
Book number: 104
Copies issued: 9
Only 7 copies available
```

```
Book number: 120
Copies issued: 1
No such book
```

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** The `student` table holds (1, Aarav, 12A, 88), (2, Diya, 12A, 92), (3, Kabir, 12B, 67), (4, Meera, 12B, 75), (5, Rohan, 12A, 81). Find the output: `cur.execute("SELECT name, marks FROM student WHERE marks > 70 ORDER BY marks DESC")`, then `r1 = cur.fetchmany(2)`, `r2 = cur.fetchone()`, `print(r1[1][0], r2)`, `print(cur.rowcount)`, `rest = cur.fetchall()`, `print(len(rest), cur.rowcount)`.

::: solve
Step: Marks above 70 in descending order: Diya 92, Aarav 88, Rohan 81, Meera 75. Kabir (67) is left out.
Step: fetchmany(2) gives [('Diya', 92), ('Aarav', 88)], so r1[1][0] is 'Aarav'. fetchone() gives the tuple ('Rohan', 81).
Step: Three rows have been fetched, so rowcount is 3.
Step: fetchall() returns only the remaining row [('Meera', 75)], so len(rest) is 1 and rowcount becomes 4.
Answer: The output is three lines: `Aarav ('Rohan', 81)`, then `3`, then `1 4`. The query selects four students with marks above 70, ordered from highest to lowest: Diya, Aarav, Rohan, Meera. fetchmany(2) takes the first two rows as a list, so r1[1][0] is the name in the second tuple, Aarav. fetchone() then returns the next row as a tuple. After a SELECT, rowcount counts the rows fetched so far, which is 3. fetchall() gives only the one remaining row, so its length is 1, and rowcount becomes 4.
:::

**Q2.** A student's program runs without any error message and prints "Record saved", but next day the new record is not in the table. Explain the likely cause and the fix.

::: solve
Step: mysql.connector works with autocommit off, so an INSERT is only a pending change in the current transaction.
Step: The change becomes permanent only when con.commit() is called on the connection object.
Step: If the program closes the connection or ends without commit(), MySQL discards the pending insert.
Step: Fix: call con.commit() after the INSERT (before closing), and use con.rollback() in the except block if something fails.
Answer: The program almost certainly executed the INSERT but never called `con.commit()`. Through mysql.connector, autocommit is off, so INSERT, UPDATE and DELETE only create pending changes in the current transaction. Even `rowcount` shows 1, because the statement itself succeeded. When the connection closed at the end of the program, the uncommitted change was rolled back, so the table never kept the record. The fix is to write `con.commit()` (on the connection, not the cursor) after the INSERT and before `con.close()`. In error handling, `con.rollback()` should be used to cancel a failed change.
:::

**Q3.** A login program checks a password with `"SELECT * FROM users WHERE uname = '{}' AND pwd = '{}'".format(u, p)`. Explain how a user could log in without knowing the password and how to rewrite the statement safely.

::: solve
Step: The typed text is pasted inside quotes, so a quote typed by the user closes the string and the rest becomes SQL.
Step: If the password typed is `x' OR '1'='1`, the condition becomes `pwd = 'x' OR '1'='1'`, which is true for every row.
Step: Rows are returned, so the program thinks the login succeeded. This attack is SQL injection.
Step: Safe form: `cur.execute("SELECT * FROM users WHERE uname = %s AND pwd = %s", (u, p))`, which sends the input only as values.
Answer: The query is built with `format()`, so whatever the user types becomes part of the SQL command. If a user enters any user name and types `x' OR '1'='1` as the password, the query becomes `... AND pwd = 'x' OR '1'='1'`. Because AND is evaluated before OR, the condition `'1'='1'` makes the WHERE clause true for every row, so rows come back and the login succeeds without the real password. This is SQL injection. The safe version is the parameterised query `cur.execute("SELECT * FROM users WHERE uname = %s AND pwd = %s", (u, p))`. Here the connector sends the input as plain values with the quotes escaped, so it can never change the command.
:::

### Long answer question (5 marks)

**Q4.** Write and explain a Python program, using mysql.connector, that keeps a table `emp(empno INT PRIMARY KEY, ename VARCHAR(25), dept VARCHAR(15), salary INT)` in database `office` (user root, password tiger): add an employee entered by the user, and display all employees of a department entered by the user. Explain the role of each connectivity statement and how errors are handled.

::: solve
Step: Import and connect: `import mysql.connector` and `con = mysql.connector.connect(host="localhost", user="root", passwd="tiger", database="office")`. Then `cur = con.cursor()`.
Step: Adding: read empno, ename, dept and salary with input(), then run `cur.execute("INSERT INTO emp VALUES (%s, %s, %s, %s)", (eno, name, dept, sal))` and `con.commit()`.
Step: Put the insert in try/except mysql.connector.Error. On error (such as a duplicate empno), call con.rollback() and print a message.
Step: Displaying: `cur.execute("SELECT * FROM emp WHERE dept = %s", (d,))`, then `data = cur.fetchall()`. Print each tuple, or "No employee" if data is empty.
Step: Finish with cur.close() and con.close(). The two tasks are written as functions add_emp() and show_dept() called from the main part.
Answer: The program begins with `import mysql.connector` and opens a connection with `con = mysql.connector.connect(host="localhost", user="root", passwd="tiger", database="office")`. connect() returns a connection object, and `cur = con.cursor()` creates the cursor that will carry SQL statements to MySQL and bring back the results. Two functions are written. add_emp() reads the employee number, name, department and salary with input() and converts the numbers with int(). show_dept() reads a department name.
Answer: In add_emp(), the statement `cur.execute("INSERT INTO emp VALUES (%s, %s, %s, %s)", (eno, name, dept, sal))` sends a parameterised query. The %s placeholders receive the tuple values in order, and the connector quotes the strings itself, which also protects against SQL injection. Because autocommit is off, `con.commit()` must follow, or the new row is lost when the connection closes. The insert is placed in a try block. If MySQL raises mysql.connector.Error, for example an IntegrityError because the empno already exists, the except block calls `con.rollback()` and prints "Employee number already exists", so the program does not crash.
Answer: In show_dept(), `cur.execute("SELECT * FROM emp WHERE dept = %s", (d,))` runs the search. The comma in (d,) makes a one-element tuple. `data = cur.fetchall()` returns a list of tuples, which is an empty list if no employee works in that department. The program prints "No employee in this department" for an empty list, or loops through data and prints each employee's fields. SELECT needs no commit. Finally `cur.close()` and `con.close()` release the cursor and the connection. The whole program therefore follows the standard sequence: connect, cursor, execute, commit or fetch, and close.
:::

## Practice questions

1. (1 mark) Which method of the connection object makes the changes made by an UPDATE permanent?
2. (1 mark) What does `fetchone()` return when there are no more rows in the result set?
3. (1 mark) Which placeholder is used for an integer value in a mysql.connector parameterised query?
4. (1 mark) Is `rowcount` a method or an attribute? Write the correct way to print it for cursor `cur`.
5. (2 marks) Write the statements to (a) connect to database `shop` on localhost with user `admin` and password `pass123`, and (b) create a cursor.
6. (2 marks) The student table holds roll numbers 1 to 5. Find the output:
   `cur.execute("SELECT * FROM student ORDER BY rollno")`, `d = cur.fetchmany(3)`, `print(len(d), cur.rowcount)`, `d = cur.fetchall()`, `print(len(d), cur.rowcount)`, `print(d[0][1])` (row 4 is Meera).
7. (3 marks) Rewrite safely and explain why: `cur.execute("DELETE FROM student WHERE name = '" + n + "'")`
8. (3 marks) Write a function `show_toppers(cls, cutoff)` that displays roll number, name and marks of students of class `cls` with marks above `cutoff`, highest first, and the count of such students.
9. (4 marks, case-based) Complete the program that deletes all students whose marks are below a value entered by the user: Statement 1 – the DELETE query with a placeholder; Statement 2 – execute it; Statement 3 – save the change; Statement 4 – print how many records were deleted.
10. (5 marks) Write a menu-driven program for a table `item(ino INT PRIMARY KEY, iname VARCHAR(25), price INT)` in database `shop` (user root, password tiger) with options 1. Add 2. Show 3. Delete 4. Exit. Handle a duplicate item number and a non-existent item number.

### Answers

1. `commit()`, called as `con.commit()`.
2. `None`.
3. `%s` (mysql.connector uses `%s` for every data type).
4. An attribute: `print(cur.rowcount)` (no brackets).
5. (a) `con = mysql.connector.connect(host="localhost", user="admin", passwd="pass123", database="shop")` (b) `cur = con.cursor()`
6. Output:

   ```
   3 3
   2 5
   Meera
   ```

   `fetchmany(3)` returns 3 rows, and 3 rows have been fetched. `fetchall()` returns the remaining 2 rows (4 and 5), so 5 rows have now been fetched in total. `d[0][1]` is the name in the first of the remaining rows, roll 4, Meera.
7. `cur.execute("DELETE FROM student WHERE name = %s", (n,))` followed by `con.commit()`. Joining the input into the SQL text lets a user change the command through SQL injection. For example, the input `x' OR '1'='1` would turn the statement into a DELETE of every row. A name containing an apostrophe would also break the SQL. With `%s`, the input is sent only as a value, so neither problem can occur.
8. Program and output (for class 12A with cutoff 85, on the 5-row table):

   ```python
   import mysql.connector

   def show_toppers(cls, cutoff):
       con = mysql.connector.connect(host="localhost", user="root",
                                     passwd="tiger", database="school")
       cur = con.cursor()
       cur.execute("SELECT rollno, name, marks FROM student "
                   "WHERE class = %s AND marks > %s ORDER BY marks DESC", (cls, cutoff))
       data = cur.fetchall()
       for r in data:
           print(r)
       print(len(data), "student(s)")
       cur.close()
       con.close()

   show_toppers("12A", 85)
   ```

   ```
   (2, 'Diya', 92)
   (1, 'Aarav', 88)
   2 student(s)
   ```

9. Completed program and output (on the 5-row table, where only Kabir has marks below 70):

   ```python
   import mysql.connector as mycon

   con = mycon.connect(host="localhost", user="root", passwd="tiger", database="school")
   cur = con.cursor()
   cutoff = int(input("Delete students with marks below: "))
   query = "DELETE FROM student WHERE marks < %s"      # Statement 1
   cur.execute(query, (cutoff,))                       # Statement 2
   con.commit()                                        # Statement 3
   print(cur.rowcount, "record(s) deleted")            # Statement 4
   cur.close()
   con.close()
   ```

   ```
   Delete students with marks below: 70
   1 record(s) deleted
   ```

10. Program and sample session:

   ```python
   import mysql.connector

   con = mysql.connector.connect(host="localhost", user="root",
                                 passwd="tiger", database="shop")
   cur = con.cursor()
   cur.execute("""CREATE TABLE IF NOT EXISTS item(
                      ino   INT PRIMARY KEY,
                      iname VARCHAR(25) NOT NULL,
                      price INT)""")

   def add_item():
       ino = int(input("Item no: "))
       iname = input("Item name: ")
       price = int(input("Price: "))
       try:
           cur.execute("INSERT INTO item VALUES (%s, %s, %s)", (ino, iname, price))
           con.commit()
           print("Item added")
       except mysql.connector.Error:
           con.rollback()
           print("Item number already exists")

   def show_items():
       cur.execute("SELECT * FROM item ORDER BY ino")
       data = cur.fetchall()
       if not data:
           print("No items")
       for ino, iname, price in data:
           print(ino, iname, price, sep="\t")

   def delete_item():
       ino = int(input("Item no to delete: "))
       cur.execute("DELETE FROM item WHERE ino = %s", (ino,))
       con.commit()
       if cur.rowcount == 0:
           print("No such item")
       else:
           print("Item deleted")

   while True:
       ch = input("1.Add 2.Show 3.Delete 4.Exit : ")
       if ch == "1":
           add_item()
       elif ch == "2":
           show_items()
       elif ch == "3":
           delete_item()
       elif ch == "4":
           break
       else:
           print("Wrong choice")
   cur.close()
   con.close()
   ```

   ```
   1.Add 2.Show 3.Delete 4.Exit : 1
   Item no: 11
   Item name: Pen
   Price: 20
   Item added
   1.Add 2.Show 3.Delete 4.Exit : 1
   Item no: 12
   Item name: Notebook
   Price: 45
   Item added
   1.Add 2.Show 3.Delete 4.Exit : 1
   Item no: 11
   Item name: Pencil
   Price: 5
   Item number already exists
   1.Add 2.Show 3.Delete 4.Exit : 2
   11	Pen	20
   12	Notebook	45
   1.Add 2.Show 3.Delete 4.Exit : 3
   Item no to delete: 15
   No such item
   1.Add 2.Show 3.Delete 4.Exit : 3
   Item no to delete: 11
   Item deleted
   1.Add 2.Show 3.Delete 4.Exit : 2
   12	Notebook	45
   1.Add 2.Show 3.Delete 4.Exit : 4
   ```

   The `try`/`except` in `add_item()` catches the duplicate primary key (item 11), and `rowcount == 0` in `delete_item()` detects a non-existent item (15). The CREATE TABLE statement uses IF NOT EXISTS, so the program can be run again and again.
