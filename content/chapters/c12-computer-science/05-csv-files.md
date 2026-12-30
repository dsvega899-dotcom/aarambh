---
title: Working with CSV Files
chapter: 5
summary: CSV files and Python's csv module, writer(), writerow(), writerows(), reader(), newline='', header rows, and board-style programs to search, count, append, update and copy records.
---
## Chapter coverage

- ✅ 5.1 What is a CSV file · records, fields, header row, delimiter, uses
- ✅ 5.2 CSV compared with text and binary files
- ✅ 5.3 The csv module · import csv
- ✅ 5.4 Opening and closing a CSV file · modes, with clause
- ✅ 5.5 The newline='' argument · what goes wrong without it on Windows
- ✅ 5.6 Writing: csv.writer(), delimiter, writerow(), writerows(), quoting
- ✅ 5.7 Reading: csv.reader(), iterating rows, everything is a string, type conversion
- ✅ 5.8 Skipping the header with next()
- ✅ 5.9 Searching and counting records
- ✅ 5.10 Appending records
- ✅ 5.11 Updating and deleting records (read all, change, rewrite)
- ✅ 5.12 Copying records to another CSV file
- ✅ 5.13 Common board programs (employee records via input, conditions, counting)
- ✅ 5.14 Beyond syllabus: csv.DictWriter and csv.DictReader
- ✅ Exercise solutions (17 questions, theory and programs)

> **CBSE 2026-27:** CSV files are part of the file handling topic in Unit 1, Computational Thinking and Programming-2 (40 marks). The syllabus lists: import csv, open/close a CSV file, write into a CSV file using writer(), writerow() and writerows(), and read from a CSV file using reader(). **This topic is a CBSE syllabus addition: the NCERT Class XII Computer Science book does not have a chapter or section on CSV files**, so this whole chapter is written from the CBSE syllabus and the standard Python `csv` module. Board papers regularly include a 4–5 mark CSV program (add records and display/count/search them), and case-based questions that ask you to complete missing statements in a CSV program.

## 5.1 What is a CSV file?

**CSV** stands for **Comma Separated Values**. A CSV file is a **plain text file** that stores **tabular data** (data in rows and columns, like a table or a spreadsheet). Each line of the file is one row, and the values inside a row are separated by commas.

Here is a small CSV file, `student.csv`:

```
RollNo,Name,Marks
1,Aditi,88
2,Bharat,72
3,Chitra,95
4,Dev,64
```

The vocabulary of CSV files:

- **Record:** one row of data, written as one line of the file. `2,Bharat,72` is a record.
- **Field:** one value inside a record. `Bharat` is the Name field of the second record.
- **Header row:** an optional first line that gives the field (column) names, here `RollNo,Name,Marks`. It is not data, so programs often skip it while processing.
- **Delimiter (separator):** the character that separates fields. In a CSV file it is a comma by default. Other characters such as a semicolon `;`, a pipe `|` or a tab `\t` can also be used; a file with tab delimiters is often called TSV (tab-separated values).

![The same CSV file shown as stored plain text, with commas and a line ending after each record, and as a table in a spreadsheet, with labels for header row, record, field and delimiter](diagrams/c12-computer-science/ch05-csv-structure.svg)

### Why CSV files are so widely used

- They are **simple text**, so they can be opened in any text editor and also in spreadsheet software such as MS Excel or LibreOffice Calc, which display them as a table.
- Almost every database, spreadsheet and programming language can **import and export** CSV. It is a common way to move data between different programs, for example exporting a table from MySQL and opening it in a spreadsheet.
- They are **compact**: no formatting, formulas or styles are stored, only the data.
- Large amounts of data (results of a whole school, daily sales) can be stored and processed easily.

Limitations: a CSV file stores only text; it has no data types (a number is just a string of digits), no formatting, and only one table (sheet) per file.

### What if a value itself contains a comma?

A name such as `Pen, blue` contains the delimiter. The CSV format handles this by putting such a field in **double quotes**: `P01,"Pen, blue",10`. The `csv` module adds and removes these quotes automatically (see 5.6), which is one big reason to use it instead of splitting lines yourself.

## 5.2 CSV compared with text and binary files

A CSV file **is a text file**, opened in text mode (`'r'`, `'w'`, `'a'`, with `newline=''`), but its contents follow a fixed structure of records and fields, and Python reads and writes it through the `csv` module.

| Point | Text file | Binary file | CSV file |
|---|---|---|---|
| Stores | Free-form characters in lines | Raw bytes (e.g. pickled Python objects) | Tabular data: records in lines, fields separated by a delimiter |
| Human readable | Yes | No | Yes (text editor or spreadsheet) |
| Python module | None needed | `pickle` | `csv` |
| Open modes | `r, w, a, r+, w+, a+` | `rb, wb, ab, rb+, wb+, ab+` | Text modes, usually `r, w, a` with `newline=''` |
| Write with | `write()`, `writelines()` | `pickle.dump()` | `writer.writerow()`, `writer.writerows()` |
| Read with | `read()`, `readline()`, `readlines()` | `pickle.load()` | iterate over `csv.reader()` |
| Data read back as | Strings | Original Python objects with types | A list of strings for each record |
| End of data | Empty string `''` | `EOFError` raised | The `for` loop over the reader simply ends |
| Opens in spreadsheet | Not as a table | No | Yes, as a table |
| Typical extension | `.txt` | `.dat`, `.bin` | `.csv` |

## 5.3 The csv module

Python comes with a built-in module named `csv` for reading and writing CSV files. Import it before use:

```python
import csv
```

The module provides:

| Function / class | Purpose | Syllabus |
|---|---|---|
| `csv.writer(fileobj, delimiter=',')` | Returns a writer object that converts lists into delimited lines | Yes |
| `writer.writerow(row)` | Writes one record | Yes |
| `writer.writerows(rows)` | Writes many records | Yes |
| `csv.reader(fileobj, delimiter=',')` | Returns a reader object that gives each line as a list of strings | Yes |
| `csv.DictWriter`, `csv.DictReader` | Work with records as dictionaries | Beyond syllabus (5.14) |

## 5.4 Opening and closing a CSV file

A CSV file is opened with the same `open()` function as any text file, and closed with `close()` or automatically by a `with` block.

```
f = open("student.csv", "w", newline="")     # to create/overwrite
f = open("student.csv", "a", newline="")     # to add records at the end
f = open("student.csv", "r", newline="")     # to read
...
f.close()
```

or, preferably:

```
with open("student.csv", "r", newline="") as f:
    ...                                      # closed automatically afterwards
```

The modes mean exactly what they meant for text files:

| Mode | Use with CSV |
|---|---|
| `'w'` | Create a new CSV file, or erase an existing one and write fresh records |
| `'a'` | Add records at the end of an existing file (created if missing) |
| `'r'` | Read records (file must exist; `FileNotFoundError` otherwise) |
| `'r+'`, `'w+'`, `'a+'` | Allowed but rarely needed; CSV updates are done by rewriting the file (5.11) |

Closing the file is as important as ever: the rows you write are held in a buffer, and `close()` flushes them to disk.

## 5.5 The newline='' argument and why it is needed

Every program in this chapter opens CSV files with `newline=""`. This is what the Python documentation recommends for the `csv` module, and here is the reason.

**Step 1: the csv writer ends every record with `\r\n`.** By default the writer uses the two characters carriage return + line feed (`\r\n`) as the record terminator, because that is what the CSV standard and spreadsheet programs expect. Checked:

```python
import csv
print(repr(csv.excel.lineterminator), repr(csv.excel.delimiter))
```

Output:

```
'\r\n' ','
```

**Step 2: text mode on Windows translates every `\n` you write into `\r\n`.** This is the normal behaviour of text files on Windows (on Linux and macOS, `\n` is written unchanged).

**Step 3: the two together give `\r\r\n`.** Without `newline=""` on Windows, the writer's `\r\n` passes through the translation: `\r` is kept and `\n` becomes `\r\n`, so every record ends with `\r\r\n`. A spreadsheet or a reader then sees an extra line break, which shows up as a **blank row after every record**.

We can reproduce exactly what Windows does on any computer by passing `newline="\r\n"`, which tells Python to translate each `\n` into `\r\n` while writing, just like Windows text mode:

```python
import csv
rows = [["RollNo", "Name"], [1, "Aditi"], [2, "Bharat"]]
# newline='\r\n' makes Python translate every '\n' written into '\r\n',
# which is exactly what text mode does by default on Windows.
with open("win_default.csv", "w", newline="\r\n") as f:
    csv.writer(f).writerows(rows)
print(open("win_default.csv", "rb").read())
with open("win_default.csv") as f:       # read back, default newline handling
    for row in csv.reader(f):
        print(row)
print("---- with newline=''")
with open("ok.csv", "w", newline="") as f:
    csv.writer(f).writerows(rows)
print(open("ok.csv", "rb").read())
with open("ok.csv", newline="") as f:
    for row in csv.reader(f):
        print(row)
```

Output:

```
b'RollNo,Name\r\r\n1,Aditi\r\r\n2,Bharat\r\r\n'
['RollNo', 'Name']
[]
['1', 'Aditi']
[]
['2', 'Bharat']
[]
---- with newline=''
b'RollNo,Name\r\n1,Aditi\r\n2,Bharat\r\n'
['RollNo', 'Name']
['1', 'Aditi']
['2', 'Bharat']
```

The raw bytes show the doubled `\r\r\n`, and reading such a file produces an **empty list `[]` after every record**: the blank rows. With `newline=""`, Python does no translation at all, the file contains exactly one `\r\n` per record, and reading gives clean rows.

So what does `newline=""` do? It switches **off** Python's newline translation for that file, letting the `csv` module itself control line endings:

- **While writing**, the writer's `\r\n` reaches the disk unchanged, on every operating system.
- **While reading**, the reader receives the line endings as they are, so it can also correctly read a field that contains a line break inside quotes (such as an address written on two lines).

On Linux or macOS, forgetting `newline=""` happens not to produce blank rows (because `\n` is not translated there), but the program is then wrong on Windows. CBSE practicals are usually done on Windows, so **always write `newline=""`** for CSV files, in all modes.

Blank rows in a file cause trouble in your own programs too: a reader loop that does `int(row[0])` will crash on an empty row `[]` with `IndexError`.

## 5.6 Writing to a CSV file

Writing takes three steps:

1. Open the file in `'w'` or `'a'` mode with `newline=""`.
2. Create a **writer object** with `csv.writer(file_object)`.
3. Call `writerow()` or `writerows()` on the writer.

### csv.writer()

```
writer_object = csv.writer(file_object, delimiter=',')
```

`csv.writer()` takes the opened file object and returns a writer object. The writer's job is to convert each record you give it (a list or tuple) into a single delimited line, with quotes where needed, and write it to the file. The optional `delimiter` argument chooses the separator (comma by default); it must be a single character.

### writerow()

```
writer_object.writerow(row)
```

Writes **one record**. `row` is a list or tuple of values; numbers are converted to strings automatically. (It returns the number of characters written, including the line ending, though programs rarely use this.)

### writerows()

```
writer_object.writerows(rows)
```

Writes **many records** in one call. `rows` is a nested list or tuple: a list of lists, list of tuples, etc. Each inner sequence becomes one line.

### Example: creating student.csv

```python
import csv
header = ["RollNo", "Name", "Marks"]
rows = [[1, "Aditi", 88], [2, "Bharat", 72], [3, "Chitra", 95], [4, "Dev", 64]]
f = open("student.csv", "w", newline="")
w = csv.writer(f)
w.writerow(header)          # one row
w.writerows(rows)           # many rows
f.close()
print(open("student.csv", newline="").read(), end="")
print(open("student.csv", "rb").read())
```

Output:

```
RollNo,Name,Marks
1,Aditi,88
2,Bharat,72
3,Chitra,95
4,Dev,64
b'RollNo,Name,Marks\r\n1,Aditi,88\r\n2,Bharat,72\r\n3,Chitra,95\r\n4,Dev,64\r\n'
```

The raw bytes confirm one `\r\n` after each record.

| writerow() | writerows() |
|---|---|
| Writes a single record | Writes several records |
| Argument: a one-level list/tuple, e.g. `[1, "Aditi", 88]` | Argument: a nested list/tuple, e.g. `[[1, "Aditi", 88], [2, "Bharat", 72]]` |
| Usually called inside a loop for user input | Called once when all records are ready |

### Using a different delimiter, and automatic quoting

```python
import csv
with open("items.csv", "w", newline="") as f:
    w = csv.writer(f, delimiter="|")
    w.writerow(["Code", "Item", "Price"])
    w.writerow(["P01", "Pen, blue", 10])
    w.writerow(["N02", "Notebook", 45.5])
print(open("items.csv").read(), end="")
with open("items.csv", newline="") as f:
    for row in csv.reader(f, delimiter="|"):
        print(row)
print("--- read with wrong delimiter (default comma)")
with open("items.csv", newline="") as f:
    for row in csv.reader(f):
        print(row)
```

Output:

```
Code|Item|Price
P01|Pen, blue|10
N02|Notebook|45.5
['Code', 'Item', 'Price']
['P01', 'Pen, blue', '10']
['N02', 'Notebook', '45.5']
--- read with wrong delimiter (default comma)
['Code|Item|Price']
['P01|Pen', ' blue|10']
['N02|Notebook|45.5']
```

Lesson: **read with the same delimiter used for writing**. With the wrong delimiter the fields come out wrong. Note also that with `|` as delimiter, the comma inside `Pen, blue` is ordinary text and needs no quotes.

With the default comma delimiter, a field containing a comma is quoted automatically, and a double quote inside a field is doubled:

```python
import csv
with open("quote.csv", "w", newline="") as f:
    csv.writer(f).writerow(["P01", "Pen, blue", 'He said "hi"'])
print(open("quote.csv").read(), end="")
with open("quote.csv", newline="") as f:
    print(next(csv.reader(f)))
```

Output:

```
P01,"Pen, blue","He said ""hi"""
['P01', 'Pen, blue', 'He said "hi"']
```

The reader removes the quotes again, giving back the original values. Splitting the line yourself with `line.split(",")` would break `"Pen, blue"` into two wrong pieces (`'"Pen'` and `' blue"'`); this is why the `csv` module is used.

A tab-delimited file is written with `delimiter="\t"`; its bytes look like `b'A\t1\r\nB\t2\r\n'`.

### A common mistake: passing a string to writerow()

`writerow()` treats its argument as a sequence of fields. A string is a sequence of characters, so each character becomes a separate field:

```python
import csv
with open("bad.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow("Aditi")          # a string, not a list!
    w.writerow(["Aditi"])
print(open("bad.csv").read(), end="")
```

Output:

```
A,d,i,t,i
Aditi
```

Always put the values in a list (or tuple), even when there is only one.

## 5.7 Reading from a CSV file

Reading takes three steps:

1. Open the file in `'r'` mode with `newline=""`.
2. Create a **reader object** with `csv.reader(file_object)`.
3. Iterate over the reader with a `for` loop: each iteration gives **one record as a list of strings**.

```
reader_object = csv.reader(file_object, delimiter=',')
```

```python
import csv
with open("student.csv", "r", newline="") as f:
    r = csv.reader(f)
    print(type(r))
    for row in r:
        print(row)
```

Output:

```
<class '_csv.reader'>
['RollNo', 'Name', 'Marks']
['1', 'Aditi', '88']
['2', 'Bharat', '72']
['3', 'Chitra', '95']
['4', 'Dev', '64']
```

Points to notice:

- The header row comes out like any other row.
- **Every value is a string**, including the roll numbers and marks, even though we wrote them as integers. A CSV file is text; it does not remember data types.
- The reader is an **iterator**: it can be traversed only once. After a complete loop, looping again gives nothing (we checked: `len(list(r))` gave 5 the first time and 0 the second time) unless you move the file back with `f.seek(0)`.
- The reader reads from the open file, so the loop must be **inside** the `with` block. Looping after the block has closed the file fails:

```python
import csv
with open("student.csv", newline="") as f:
    r = csv.reader(f)
for row in r:
    print(row)
```

```
Traceback (most recent call last):
  File "r3.py", line 4, in <module>
    for row in r:
               ^
ValueError: I/O operation on closed file.
```

### All values are strings: type conversion

Since fields are strings, arithmetic on them needs conversion with `int()` or `float()`. Without conversion you get an error or a wrong answer. Both cases, produced:

```python
total = 0
...
    total = total + row[2]       # int + str
```

```
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

and if `total` starts as `""`, the `+` joins the strings instead of adding: the four marks 88, 72, 95, 64 give `88729564`.

**To store all records in a list** in one go, pass the reader to `list()`:

```python
import csv
with open('student.csv', newline='') as f:
    data = list(csv.reader(f))
print(data)
print(len(data) - 1)            # number of records, excluding header
```

Output:

```
[['RollNo', 'Name', 'Marks'], ['1', 'Aditi', '88'], ['2', 'Bharat', '72'], ['3', 'Chitra', '95'], ['4', 'Dev', '64']]
4
```

This "list of lists" is very useful for updating a file (5.11).

## 5.8 Skipping the header row with next()

The built-in function `next()` takes the next item from an iterator. Calling `next(reader)` once, before the loop, reads the header row and moves past it, so that the loop sees only data rows. It also lets you keep the header if you need it.

```python
import csv
with open("student.csv", "r", newline="") as f:
    r = csv.reader(f)
    header = next(r)              # first row = column names, skipped
    print("Header:", header)
    total = 0
    count = 0
    for row in r:
        marks = int(row[2])       # '88' -> 88
        total += marks
        count += 1
        print(row[0], row[1], marks, sep="\t")
print("Records:", count, "Average:", total / count)
```

Output:

```
Header: ['RollNo', 'Name', 'Marks']
1	Aditi	88
2	Bharat	72
3	Chitra	95
4	Dev	64
Records: 4 Average: 79.75
```

Without `next(r)`, the loop would try `int('Marks')` on the header row and crash with `ValueError`. If the file has no header (as in some board questions), do not call `next()`, or you will lose the first real record.

## 5.9 Searching and counting records

The examples in 5.9 to 5.13 use an employee file `emp.csv` with **no header row**, where each record is `[EmpID, Name, Department, Salary]`. It was created by the input program in 5.13 and contains:

```
101,Neha,Sales,38000
102,Arjun,Accounts,52000
103,Zoya,Sales,45000
104,Manav,IT,61000
```

**Searching** means reading records one by one and comparing a field with the value wanted; **counting** means adding 1 for each record that meets a condition. Remember to convert fields before numeric comparisons.

```python
import csv

def high_earners(limit):
    """Display employees earning more than limit."""
    with open("emp.csv", newline="") as f:
        for eid, name, dept, salary in csv.reader(f):   # unpack the 4 fields
            if int(salary) > limit:
                print(eid, name, dept, salary)

def count_dept(d):
    """Count employees of one department."""
    n = 0
    with open("emp.csv", newline="") as f:
        for row in csv.reader(f):
            if row[2].lower() == d.lower():
                n += 1
    return n

def search(eid):
    """Return the record of an employee ID, or None."""
    with open("emp.csv", newline="") as f:
        for row in csv.reader(f):
            if int(row[0]) == eid:
                return row
    return None

print("--- salary > 40000"); high_earners(40000)
print("Sales staff:", count_dept("sales"))
print("Search 103:", search(103))
print("Search 200:", search(200))
```

Output:

```
--- salary > 40000
102 Arjun Accounts 52000
103 Zoya Sales 45000
104 Manav IT 61000
Sales staff: 2
Search 103: ['103', 'Zoya', 'Sales', '45000']
Search 200: None
```

Notes:

- `for eid, name, dept, salary in csv.reader(f)` unpacks each four-field list straight into variables. It works only if every record has exactly four fields.
- Comparing `row[2].lower()` with `d.lower()` makes the search case-insensitive.
- Returning from inside the `with` block is fine: the file is still closed automatically.
- To **count all records**, add 1 for every row (and skip the header first if there is one):

```python
import csv
def count_records(fname):
    with open(fname, newline="") as f:
        r = csv.reader(f)
        next(r)                     # skip header
        n = 0
        for row in r:
            n += 1
    return n
print("Number of records:", count_records("student.csv"))
```

Output:

```
Number of records: 4
```

## 5.10 Appending records

Opening in `'a'` mode keeps all existing records and adds new ones at the end. This is the mode for "add a record" functions, so that every call adds to the file instead of wiping it.

```python
import csv
def append_student(row):
    with open("student.csv", "a", newline="") as f:   # 'a' keeps old rows
        csv.writer(f).writerow(row)

append_student([5, "Esha", 81])
```

`student.csv` now ends with the line `5,Esha,81`. Opening in `'w'` mode here would have destroyed the header and all four earlier records.

## 5.11 Updating and deleting records

A CSV file is plain text with records of different lengths, so we cannot safely change one record "in place" (the new line may be longer or shorter than the old one). The standard method has three steps:

1. **Read** all records into a list with `list(csv.reader(f))`.
2. **Change** the list in memory: modify a field, or leave out a record.
3. **Rewrite** the whole file in `'w'` mode with `writerows()`.

```python
import csv

def update_marks(roll, new_marks):
    """Read all rows, change the matching one, rewrite the file."""
    with open("student.csv", "r", newline="") as f:
        rows = list(csv.reader(f))
    found = False
    for row in rows[1:]:                 # rows[0] is the header
        if int(row[0]) == roll:
            row[2] = new_marks
            found = True
    with open("student.csv", "w", newline="") as f:
        csv.writer(f).writerows(rows)
    return found

def delete_student(roll):
    """Rewrite the file without the record of this roll number."""
    with open("student.csv", "r", newline="") as f:
        rows = list(csv.reader(f))
    keep = [rows[0]] + [r for r in rows[1:] if int(r[0]) != roll]
    with open("student.csv", "w", newline="") as f:
        csv.writer(f).writerows(keep)
    return len(rows) - len(keep)

print("Updated:", update_marks(2, 78))
print("Updated:", update_marks(9, 50))
print("Deleted:", delete_student(4))
print(open("student.csv").read(), end="")
```

Output (run after appending Esha in 5.10):

```
Updated: True
Updated: False
Deleted: 1
RollNo,Name,Marks
1,Aditi,88
2,Bharat,78
3,Chitra,95
5,Esha,81
```

Bharat's marks changed from 72 to 78, roll number 9 did not exist, and Dev (roll 4) was removed.

Why `rows[1:]`? Because `rows[0]` is the header, and `int('RollNo')` would raise `ValueError`. Note that the file must be closed after reading (the first `with` block ends) before it is reopened in `'w'` mode. For very large files, the same job can be done by writing the kept/changed records to a temporary file and renaming it, as with binary files in the previous chapter.

Another update example, raising the salary of every employee of one department by a percentage in `emp.csv` (no header):

```python
import csv
def raise_salary(dept, percent):
    with open("emp.csv", newline="") as f:
        rows = list(csv.reader(f))
    changed = 0
    for row in rows:
        if row[2] == dept:
            row[3] = round(int(row[3]) * (100 + percent) / 100)
            changed += 1
    with open("emp.csv", "w", newline="") as f:
        csv.writer(f).writerows(rows)
    return changed
print("Changed:", raise_salary("Sales", 10))
print(open("emp.csv").read(), end="")
```

Output:

```
Changed: 2
101,Neha,Sales,41800
102,Arjun,Accounts,52000
103,Zoya,Sales,49500
104,Manav,IT,61000
```

## 5.12 Copying records to another CSV file

Open the source for reading and the target for writing in one `with` statement, copy the header, then write only the records that meet the condition.

```python
import csv

def copy_toppers(src, dst, cutoff):
    """Copy header + rows with marks >= cutoff to another CSV file."""
    n = 0
    with open(src, newline="") as fin, open(dst, "w", newline="") as fout:
        r = csv.reader(fin)
        w = csv.writer(fout)
        w.writerow(next(r))              # copy the header
        for row in r:
            if int(row[2]) >= cutoff:
                w.writerow(row)
                n += 1
    return n

print("Copied:", copy_toppers("student.csv", "toppers.csv", 80))
print(open("toppers.csv").read(), end="")
```

Output (on the updated `student.csv` from 5.11):

```
Copied: 3
RollNo,Name,Marks
1,Aditi,88
3,Chitra,95
5,Esha,81
```

Each `row` read is a list, which is exactly what `writerow()` needs, so records can be copied without any conversion.

## 5.13 Common board programs

### Adding employee records typed by the user, then processing them

This is the most typical board question: one function adds records using `input()`, others display or count records meeting a condition.

```python
import csv

def add_employees():
    """Append employee records typed by the user to emp.csv."""
    with open("emp.csv", "a", newline="") as f:
        w = csv.writer(f)
        while True:
            eid = int(input("Employee ID : "))
            name = input("Name        : ")
            dept = input("Department  : ")
            salary = int(input("Salary      : "))
            w.writerow([eid, name, dept, salary])
            if input("More (y/n)? ").lower() != "y":
                break

def show_all():
    """Display every record."""
    with open("emp.csv", newline="") as f:
        for row in csv.reader(f):
            print(row)

add_employees()
print("--- all"); show_all()
```

Sample run (starting with no `emp.csv`):

```
Employee ID : 101
Name        : Neha
Department  : Sales
Salary      : 38000
More (y/n)? y
Employee ID : 102
Name        : Arjun
Department  : Accounts
Salary      : 52000
More (y/n)? y
Employee ID : 103
Name        : Zoya
Department  : Sales
Salary      : 45000
More (y/n)? y
Employee ID : 104
Name        : Manav
Department  : IT
Salary      : 61000
More (y/n)? n
--- all
['101', 'Neha', 'Sales', '38000']
['102', 'Arjun', 'Accounts', '52000']
['103', 'Zoya', 'Sales', '45000']
['104', 'Manav', 'IT', '61000']
```

The functions `high_earners()`, `count_dept()` and `search()` from 5.9 were run on this same file.

### Finding the record with the highest value

```python
import csv
def topper():
    with open("student.csv", newline="") as f:
        r = csv.reader(f)
        next(r)
        best = None
        for row in r:
            if best is None or int(row[2]) > int(best[2]):
                best = row
    print("Topper:", best[1], "with", best[2], "marks")
topper()
```

Output (on the original four-student file):

```
Topper: Chitra with 95 marks
```

### A checklist for any CSV program

1. `import csv` at the top.
2. Choose the mode: `'w'` to create, `'a'` to add, `'r'` to read. Always `newline=""`.
3. Writing: `w = csv.writer(f)`, then `w.writerow(list)` or `w.writerows(list_of_lists)`.
4. Reading: `r = csv.reader(f)`, `next(r)` if there is a header, then `for row in r:`.
5. Convert with `int()`/`float()` before comparing or adding numbers.
6. Keep reading/writing inside the `with` block (or close the file at the end).

## 5.14 Beyond syllabus: csv.DictWriter and csv.DictReader

*This section is beyond the CBSE syllabus. Read it for understanding; board questions use writer() and reader().*

`DictWriter` writes records given as **dictionaries**, and `DictReader` returns each record as a dictionary whose keys come from the header row. Fields are then accessed by name (`rec["Marks"]`) instead of position (`row[2]`).

```python
import csv
fields = ["RollNo", "Name", "Marks"]
with open("dstudent.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()                                    # writes the header row
    w.writerow({"RollNo": 1, "Name": "Aditi", "Marks": 88})
    w.writerows([{"RollNo": 2, "Name": "Bharat", "Marks": 72},
                 {"Name": "Chitra", "RollNo": 3, "Marks": 95}])
print(open("dstudent.csv").read(), end="")
with open("dstudent.csv", newline="") as f:
    for rec in csv.DictReader(f):                      # header used as keys
        print(rec["Name"], int(rec["Marks"]) + 2)
with open("dstudent.csv", newline="") as f:
    print(next(csv.DictReader(f)))
```

Output:

```
RollNo,Name,Marks
1,Aditi,88
2,Bharat,72
3,Chitra,95
Aditi 90
Bharat 74
Chitra 97
{'RollNo': '1', 'Name': 'Aditi', 'Marks': '88'}
```

Notes: `fieldnames` fixes the column order, so the third dictionary, written with keys in a different order, still lands in the right columns. `DictReader` uses the first row as keys automatically, so no `next()` is needed to skip it. Values are still strings.

## Key terms

- **CSV (Comma Separated Values) file:** a plain text file that stores tabular data, one record per line, with fields separated by a delimiter.
- **Record:** one row of data (one line of the file).
- **Field:** one value within a record.
- **Header row:** an optional first line holding the field names.
- **Delimiter:** the character separating fields; comma by default, set with the `delimiter` argument.
- **csv module:** Python's built-in module for reading and writing CSV files.
- **Writer object:** returned by `csv.writer()`; converts lists/tuples into delimited lines using `writerow()` and `writerows()`.
- **Reader object:** returned by `csv.reader()`; an iterator that gives each line as a list of strings.
- **newline="":** argument to `open()` that switches off newline translation, so that the csv module controls line endings itself.
- **Line terminator:** the characters written at the end of each record; `\r\n` by default for csv.writer.

## Summary / Key points to remember

- A CSV file is a text file holding a table: records in lines, fields separated by commas (or another delimiter).
- CSV files open in text editors and spreadsheets and are used to exchange data between programs.
- `import csv`; open the file with `open(name, mode, newline="")` in `'w'`, `'a'` or `'r'` mode; close it or use `with`.
- `newline=""` prevents `\r\n` from becoming `\r\r\n` on Windows, which would show as blank rows (empty lists when read).
- `csv.writer(f, delimiter=",")` gives a writer; `writerow(list)` writes one record; `writerows(list_of_lists)` writes many.
- `csv.reader(f, delimiter=",")` gives a reader; a `for` loop over it gives each record as a **list of strings**.
- Convert with `int()`/`float()` before calculations or numeric comparisons.
- `next(reader)` skips (and returns) the header row.
- Search/count: loop over records with an `if`. Append: `'a'` mode. Update/delete: read all into a list, change it, rewrite in `'w'` mode. Copy: read from one file, write selected rows to another.
- Read with the same delimiter you wrote with; let the csv module handle commas inside values (it adds quotes).

## Common mistakes in the exam

- Forgetting `import csv`, or writing `csv.Writer`/`csv.Reader` (the functions are lowercase: `csv.writer`, `csv.reader`).
- Calling `writerow()` on the file object (`f.writerow(...)`); it is a method of the writer object (`w.writerow(...)`).
- Passing a string to `writerow()`: `writerow("Aditi")` writes `A,d,i,t,i`.
- Using `writerow()` with a nested list meant for `writerows()`, or vice versa.
- Opening in `'w'` mode inside an "add record" function, so every call erases the earlier records. Use `'a'`.
- Omitting `newline=""`, giving blank rows on Windows.
- Comparing `row[2] > 50` without `int()`: in Python 3 comparing `str` with `int` raises `TypeError`.
- Forgetting `next()` when the file has a header, so `int('Marks')` raises `ValueError`; or calling `next()` when there is no header, losing a record.
- Iterating over the reader after the `with` block has closed the file (`ValueError: I/O operation on closed file.`).
- Reading a `;` or `|` delimited file without passing the same `delimiter`.

## Exercise solutions

**1. What is a CSV file? Write any two advantages of storing data in CSV format.**

A CSV (Comma Separated Values) file is a plain text file that stores tabular data. Each line of the file is one record (row), and the fields (columns) within a record are separated by a delimiter, which is a comma by default. Its extension is `.csv`.

Advantages: (i) It is simple, human-readable text, and opens directly in spreadsheet software such as Excel, which shows it as a table. (ii) Almost all databases, spreadsheets and programming languages can import and export CSV, so it is convenient for transferring data between programs. (Also: it is compact, as it stores only data without formatting.)

**2. What is a delimiter? What is the default delimiter used by csv.writer()? Write a statement to create a writer object that uses a semicolon as the delimiter for a file object `f`.**

A delimiter is the character that separates one field from the next within a record of a CSV file. The default delimiter of `csv.writer()` (and `csv.reader()`) is the comma `,`. Statement:

```
w = csv.writer(f, delimiter=";")
```

**3. Is a CSV file a text file or a binary file? Justify your answer.**

A CSV file is a **text file**. It contains only characters (letters, digits, commas and line endings) encoded in ASCII/Unicode, it is organised in lines, it can be opened and read in any text editor, and Python opens it in text mode (`'r'`, `'w'`, `'a'`), not in a binary mode. Unlike a pickled binary file, the values are stored as readable text and are read back as strings.

**4. Differentiate between a text file, a binary file and a CSV file (any three points).**

| Text file | Binary file | CSV file |
|---|---|---|
| Free-form characters in lines | Raw bytes, e.g. pickled objects | Tabular data: records in lines, fields separated by a delimiter |
| Human readable | Not human readable | Human readable; also opens as a table in a spreadsheet |
| Read/written with `read()`, `write()` etc.; no module needed | Uses the `pickle` module: `dump()`, `load()` | Uses the `csv` module: `writer()`, `writerow()`, `writerows()`, `reader()` |
| Modes `r, w, a` | Modes `rb, wb, ab` | Text modes with `newline=""` |

**5. Why is the argument `newline=""` used while opening a CSV file? What happens if it is omitted on Windows?**

`csv.writer` ends every record with `\r\n` itself. In text mode, Python normally translates each `\n` written into the operating system's line ending; on Windows that is `\r\n`. If `newline=""` is omitted, the writer's `\r\n` becomes `\r\r\n` on disk. Spreadsheets and `csv.reader` then see an extra line break after every record, which appears as a **blank row** between records (an empty list `[]` when read in Python). Writing `newline=""` turns off this translation so the csv module controls the line endings, giving exactly one `\r\n` per record; while reading, it also lets the reader correctly handle line breaks inside quoted fields.

**6. Differentiate between writerow() and writerows() with an example.**

| writerow() | writerows() |
|---|---|
| Writes one record | Writes multiple records in one call |
| Argument: a single list/tuple | Argument: a list/tuple of lists/tuples |
| `w.writerow([1, "Aditi", 88])` | `w.writerows([[2, "Bharat", 72], [3, "Chitra", 95]])` |

Both belong to the writer object returned by `csv.writer()`.

**7. What does csv.reader() return? What is the data type of the values obtained when a CSV file is read? Explain with an example.**

`csv.reader(file_object)` returns a **reader object**, an iterator over the lines of the file. Each iteration of a `for` loop over it gives **one record as a list**, and **every element of the list is a string**, whatever was originally written. For example, the record written as `[1, "Aditi", 88]` is read back as `['1', 'Aditi', '88']`. To use the marks as a number we must write `int(row[2])`; `row[2] + 5` raises `TypeError: can only concatenate str (not "int") to str`.

**8. Write the contents of the file `marks.csv` and the output produced by the following code.**

```python
import csv
f = open("marks.csv", "w", newline="")
w = csv.writer(f, delimiter=";")
w.writerow(["Name", "Maths", "CS"])
w.writerows([("Ira", 90, 85), ("Om", 76, 92)])
w.writerow(["Pia"])
f.close()
f = open("marks.csv", newline="")
r = csv.reader(f, delimiter=";")
next(r)
for row in r:
    print(len(row), row)
f.close()
```

Contents of `marks.csv`:

```
Name;Maths;CS
Ira;90;85
Om;76;92
Pia
```

Output:

```
3 ['Ira', '90', '85']
3 ['Om', '76', '92']
1 ['Pia']
```

The header is skipped by `next(r)`; tuples are accepted by `writerows()`; the numbers come back as strings; the last record has only one field.

**9. Write a function `count_records(fname)` that returns the number of records in a CSV file that has a header row.**

```python
import csv
def count_records(fname):
    with open(fname, newline="") as f:
        r = csv.reader(f)
        next(r)                     # skip header
        n = 0
        for row in r:
            n += 1
    return n
print("Number of records:", count_records("student.csv"))
```

Output for `student.csv` (header + 4 students):

```
Number of records: 4
```

**10. Write two functions for a file `product.csv` storing `[ProductID, Name, Price]` without a header: `add_record()` to input one product from the user and add it to the file, and `display_low()` to display products whose price is below 100.**

```python
import csv

def add_record():
    pid = input("Product ID: ")
    pname = input("Name: ")
    price = float(input("Price: "))
    with open("product.csv", "a", newline="") as f:
        csv.writer(f).writerow([pid, pname, price])

def display_low():
    with open("product.csv", newline="") as f:
        for pid, pname, price in csv.reader(f):
            if float(price) < 100:
                print(pid, pname, price)

for _ in range(3):
    add_record()
print("Products under 100:")
display_low()
```

Sample run (inputs: P1 Pencil box 85; P2 Geometry set 140; P3 Glue stick 30), final output:

```
Products under 100:
P1 Pencil box 85.0
P3 Glue stick 30.0
```

`product.csv` holds `P1,Pencil box,85.0`, `P2,Geometry set,140.0`, `P3,Glue stick,30.0`. Mode `'a'` ensures each call adds a product instead of erasing earlier ones.

**11. A file `contacts.csv` has a header `Name,Phone`. Write a function `find_phone(name)` that displays the phone number of the given name (case-insensitive), or a "not found" message.**

```python
import csv
def find_phone(name):
    found = False
    with open("contacts.csv", newline="") as f:
        r = csv.reader(f)
        next(r)                                  # skip header
        for row in r:
            if row[0].lower() == name.lower():
                print(row[0], ":", row[1])
                found = True
    if not found:
        print(name, "not found")

find_phone("kavya")
find_phone("Meera")
```

Output, with records `Kavya,98100xxxx1`, `Rohan,98110xxxx2`, `Kavya Jain,98120xxxx3`:

```
Kavya : 98100xxxx1
Meera not found
```

Only the exact name "Kavya" matches; "Kavya Jain" is a different value. Phone numbers are kept as strings, which is correct, since they are not used in calculations.

**12. Write a function `make_merit()` that copies the header and the records of students scoring more than 90 from `student.csv` (`RollNo,Name,Marks`) into a new file `merit.csv`.**

```python
import csv
def make_merit():
    n = 0
    with open("student.csv", newline="") as fin, \
         open("merit.csv", "w", newline="") as fout:
        r = csv.reader(fin)
        w = csv.writer(fout)
        w.writerow(next(r))            # header
        for row in r:
            if int(row[2]) > 90:
                w.writerow(row)
                n += 1
    print(n, "record(s) copied")
make_merit()
print(open("merit.csv").read(), end="")
```

Output (original four students):

```
1 record(s) copied
RollNo,Name,Marks
3,Chitra,95
```

**13. Write a function `raise_salary(dept, percent)` that increases the salary of all employees of a given department in `emp.csv` (`[EmpID, Name, Department, Salary]`, no header) by the given percentage, and returns how many records were changed.**

```python
import csv
def raise_salary(dept, percent):
    with open("emp.csv", newline="") as f:
        rows = list(csv.reader(f))             # 1. read all
    changed = 0
    for row in rows:                           # 2. change in memory
        if row[2] == dept:
            row[3] = round(int(row[3]) * (100 + percent) / 100)
            changed += 1
    with open("emp.csv", "w", newline="") as f:
        csv.writer(f).writerows(rows)          # 3. rewrite
    return changed
print("Changed:", raise_salary("Sales", 10))
```

Output: `Changed: 2`. The Sales salaries 38000 and 45000 become 41800 and 49500; the other records are written back unchanged. The whole file is rewritten because a CSV line cannot be changed in place safely.

**14. Write a program that asks how many books to enter, stores `BookID, Title, Price, Qty` with a header in `books.csv`, then reads the file and displays each book's stock value (Price × Qty) and the total.**

```python
import csv
n = int(input("How many books? "))
with open("books.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["BookID", "Title", "Price", "Qty"])
    for i in range(n):
        bid = input("Book ID: ")
        title = input("Title: ")
        price = float(input("Price: "))
        qty = int(input("Qty: "))
        w.writerow([bid, title, price, qty])

total = 0
with open("books.csv", newline="") as f:
    r = csv.reader(f)
    next(r)
    for bid, title, price, qty in r:
        value = float(price) * int(qty)
        print(bid, title, value)
        total += value
print("Total stock value:", total)
```

Sample run (inputs: 2 books; B1 Python Basics 250 4; B2 Data Stories 199.5 2), output after the prompts:

```
B1 Python Basics 1000.0
B2 Data Stories 399.0
Total stock value: 1399.0
```

**15. Write a function `topper()` that displays the name and marks of the student with the highest marks in `student.csv`.**

```python
import csv
def topper():
    with open("student.csv", newline="") as f:
        r = csv.reader(f)
        next(r)
        best = None
        for row in r:
            if best is None or int(row[2]) > int(best[2]):
                best = row
    print("Topper:", best[1], "with", best[2], "marks")
topper()
```

Output: `Topper: Chitra with 95 marks`. The marks are converted with `int()`; comparing them as strings would give wrong results in general (as strings, `'100' < '95'`).

**16. Write user-defined functions for a file `record.csv` storing `[EmpID, Name, Mobile]`: (i) `ADD()` to input a record from the user and add it to the file; (ii) `COUNTR()` to count and display the number of records.**

```python
import csv
def ADD():
    with open("record.csv", "a", newline="") as f:
        w = csv.writer(f)
        empid = input("Employee ID: ")
        name = input("Name: ")
        mobile = input("Mobile: ")
        w.writerow([empid, name, mobile])

def COUNTR():
    with open("record.csv", newline="") as f:
        count = 0
        for row in csv.reader(f):
            count += 1
    print("Number of records:", count)

ADD()
ADD()
COUNTR()
```

Sample run (inputs: E1 Tanvi 90000xxxx1; E2 Yash 90000xxxx2), final output:

```
Number of records: 2
```

**17. Explain why a CSV record cannot normally be updated "in place", and describe the method used to update a CSV file.**

Records in a CSV file are lines of text of different lengths. If one field is changed, the line usually becomes longer or shorter, so writing it back at the same position would either overwrite the start of the next record or leave leftover characters. There is also no direct way to locate the start of record number n without reading all the lines before it. So the standard method is: (1) open the file in `'r'` mode and read all records into a list with `list(csv.reader(f))`; (2) change the required field(s) in that list, or remove a record to delete it; (3) reopen the file in `'w'` mode and write the whole list back with `writerows()`. For a very large file, the records can instead be streamed into a temporary file which then replaces the original.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** Find the contents of `s.csv` and the output: a writer `w` (default comma) calls `w.writerow(["CS"])`, `w.writerow("CS")`, `w.writerows([["A", 1], ("B", 2)])`; the file is closed and read with `rows = list(csv.reader(f))`; then `print(rows[2][0] + rows[3][1], len(rows))`.

::: solve
Step: writerow(["CS"]) writes one record with one field, so the first line is CS.
Step: writerow("CS") treats the string as a sequence of characters, so it writes two fields and the line is C,S.
Step: writerows writes A,1 and B,2; the tuple is accepted like a list.
Step: Read back, rows is [['CS'], ['C', 'S'], ['A', '1'], ['B', '2']]; rows[2][0] is 'A' and rows[3][1] is the string '2'.
Answer: The file contains four lines: CS, then C,S, then A,1, then B,2. The second line splits into two fields because writerow() iterates over whatever it is given, and a string is iterated character by character. Reading with csv.reader gives every value as a string, so rows[2][0] + rows[3][1] is 'A' + '2', which is the string concatenation A2, and there are 4 records. The output is A2 4.
:::

**Q2.** A student's program reads `student.csv` (with header) and computes `total = total + row[2]` with `total = 0`. It crashes. When she changes the start to `total = ""` it runs but prints `88729564` instead of 319. Explain both behaviours and correct the code.

::: solve
Step: csv.reader returns every field as a string, so row[2] is '88', not 88.
Step: With total = 0 the expression is int + str, which Python does not allow, so TypeError is raised.
Step: With total = "" the + operator joins strings, so the four marks are concatenated into 88729564.
Step: The fix is total = 0 with total = total + int(row[2]), after skipping the header with next(r).
Answer: A CSV file stores only text, and csv.reader gives every field as a string. Starting with total = 0, the statement adds an int to a str and raises TypeError: unsupported operand type(s) for +: 'int' and 'str'. Starting with total = "", the + operator performs string concatenation, so '88', '72', '95' and '64' are joined into 88729564. The correct code starts with total = 0, skips the header with next(r) and uses total = total + int(row[2]), which gives 319.
:::

**Q3.** A program written on Windows creates a CSV file with `open("data.csv", "w")` and `csv.writer`. When the file is opened in a spreadsheet, there is a blank row after every record, and reading it with `csv.reader` gives empty lists. Explain why and how to fix it.

::: solve
Step: csv.writer ends each record with the two characters \r\n by default.
Step: In text mode on Windows, Python converts every \n written into \r\n.
Step: So each record ends with \r\r\n on disk, and the extra \r is seen as one more line break, producing a blank row.
Step: Opening the file with newline="" turns off the translation, so exactly one \r\n is written per record.
Answer: The csv writer already terminates every record with \r\n. Because the file was opened in text mode without newline="", Windows newline translation changed the \n into \r\n as well, so each record ended with \r\r\n. Spreadsheets and csv.reader treat the extra \r as an additional line ending, giving an empty row ([] in Python) after each record. The fix is to open the file with open("data.csv", "w", newline=""), which disables translation and lets the csv module control the line endings.
:::

### Long answer question (5 marks)

**Q4.** A school stores results in `result.csv` with header `RollNo,Name,Marks`. Explain, with the steps of the code, how you would (a) display students with marks of 90 and above, (b) add a new student without losing old data, and (c) change the marks of a given roll number. Justify the file mode used in each case.

::: solve
Step: For display, open the file in r mode with newline="", create r = csv.reader(f), skip the header using next(r), and loop over the rows.
Step: Convert the marks with int(row[2]) and print the row when the value is at least 90.
Step: To add a student, open in a mode, create w = csv.writer(f) and call w.writerow([roll, name, marks]).
Step: To update, read all rows with list(csv.reader(f)) and change row[2] where int(row[0]) equals the roll number, skipping the header row.
Step: Reopen in w mode and write the whole list back with writerows(), then report whether the roll number was found.
Answer: (a) Displaying needs only reading, so the file is opened in "r" mode with newline="", which also raises FileNotFoundError if the file is missing rather than silently creating an empty one. A reader object is created with csv.reader(f), and next(r) skips the header row so that int() is never applied to the word Marks. Inside the loop, int(row[2]) >= 90 selects the students, because every field arrives as a string and must be converted for a numeric comparison.
Answer: (b) Adding a student uses "a" (append) mode with newline="". Append mode places the file pointer at the end and keeps every existing record, whereas "w" would erase the header and all earlier results. The new record is passed to writerow() as a list such as [21, "Kiran", 84]; the writer converts the numbers to text and ends the line with \r\n.
Answer: (c) Updating cannot be done in place, because the edited line may be longer or shorter than before and would overwrite or leave behind characters of the next record. So the whole file is read into a list of lists in "r" mode, the matching record's marks are changed in memory (starting from rows[1:] to skip the header), and the file is then opened in "w" mode, which empties it, and the complete list is written back with writerows(). The read block must finish, closing the file, before it is reopened for writing.
:::

## Practice questions

1. (1 mark) What is the default delimiter used by `csv.writer()`?
2. (1 mark) Which built-in function is used to skip the header row while reading a CSV file with a reader object?
3. (1 mark) Name the writer method that writes several records in one call.
4. (2 marks) Differentiate between `csv.reader()` and `csv.writer()`.
5. (2 marks) Find the error and correct it:
   ```
   import csv
   with open("student.csv", newline="") as f:
       r = csv.reader(f)
   for row in r:
       print(row)
   ```
6. (2 marks) What will be written in the file by `w.writerow("CS")`, where `w` is a csv writer with the default delimiter? Why?
7. (3 marks) Write a function `between()` that displays the names of students in `student.csv` (header `RollNo,Name,Marks`) whose marks are from 70 to 90, both inclusive.
8. (3 marks) Write a function `total_salary()` that returns the total salary of all employees in `emp.csv` (`[EmpID, Name, Department, Salary]`, no header).
9. (4 marks, case-based) Ritika is writing a program to store usernames and passwords in `users.csv` and display them. Fill in the blanks.
   ```
   import ______                                  # Statement 1
   def add_user(username, password):
       f = open("users.csv", ______, newline="")  # Statement 2: keep old data
       w = csv.______(f)                          # Statement 3
       w.______([username, password])             # Statement 4
       f.close()
   def read_users():
       with open("users.csv", "r", newline="") as f:
           r = csv.______(f)                      # Statement 5
           for row in r:
               print(row[0], row[1])
   ```
10. (5 marks) Write a menu-driven program for `flight.csv` storing `[FlightNo, Destination, Fare]` with functions to (1) add a flight, (2) display flights to a given destination (case-insensitive), (3) count flights with fare above 5000.

### Answers

1. The comma `,`.
2. `next()`, e.g. `header = next(r)`.
3. `writerows()`.
4. `csv.reader(f)` returns a reader object used to read a CSV file opened in `'r'` mode; iterating over it gives each record as a list of strings. `csv.writer(f)` returns a writer object used to write to a file opened in `'w'` or `'a'` mode; its methods `writerow()` and `writerows()` convert lists/tuples into delimited lines.
5. The loop runs after the `with` block has closed the file, so it raises `ValueError: I/O operation on closed file.` Correct by indenting the loop inside the block:
   ```
   import csv
   with open("student.csv", newline="") as f:
       r = csv.reader(f)
       for row in r:
           print(row)
   ```
6. The line `C,S` is written. `writerow()` treats its argument as a sequence of fields, and a string is a sequence of characters, so each character becomes a separate field. To write `CS` as one field, use `w.writerow(["CS"])`.
7. 
   ```python
   import csv
   def between():
       with open("student.csv", newline="") as f:
           r = csv.reader(f)
           next(r)
           for roll, name, marks in r:
               if 70 <= int(marks) <= 90:
                   print(name)
   ```
   For the four-student file (88, 72, 95, 64) the output is:
   ```
   Aditi
   Bharat
   ```
8. 
   ```python
   import csv
   def total_salary():
       t = 0
       with open("emp.csv", newline="") as f:
           for row in csv.reader(f):
               t += int(row[3])
       return t
   print("Total salary:", total_salary())
   ```
   For the four employees in 5.9 the output is `Total salary: 196000`.
9. Statement 1: `csv`; Statement 2: `"a"`; Statement 3: `writer`; Statement 4: `writerow`; Statement 5: `reader`. After `add_user("arnav", "Ar@123")` and `add_user("diya", "Di#456")` on a new file, `read_users()` printed:
   ```
   arnav Ar@123
   diya Di#456
   ```
10. 
    ```python
    import csv

    def add_flight():
        fno = input("Flight No: ")
        dest = input("Destination: ")
        fare = int(input("Fare: "))
        with open("flight.csv", "a", newline="") as f:
            csv.writer(f).writerow([fno, dest, fare])

    def show_destination(city):
        with open("flight.csv", newline="") as f:
            for fno, dest, fare in csv.reader(f):
                if dest.lower() == city.lower():
                    print(fno, dest, fare)

    def count_costly():
        c = 0
        with open("flight.csv", newline="") as f:
            for row in csv.reader(f):
                if int(row[2]) > 5000:
                    c += 1
        return c

    while True:
        print("1. Add  2. Show by destination  3. Count fare > 5000  4. Exit")
        ch = input("Choice: ")
        if ch == "1":
            add_flight()
        elif ch == "2":
            show_destination(input("City: "))
        elif ch == "3":
            print("Flights with fare above 5000:", count_costly())
        elif ch == "4":
            break
    ```
    Tested by adding F101 Mumbai 4500, F202 Chennai 6200 and F303 Mumbai 7100, then choosing 2 with city `mumbai`, which displayed `F101 Mumbai 4500` and `F303 Mumbai 7100`, and choice 3, which displayed `Flights with fare above 5000: 2`.
