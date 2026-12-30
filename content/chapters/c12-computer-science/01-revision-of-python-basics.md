---
title: Revision of Python Basics (Class XI)
chapter: 1
summary: A complete revision of Class XI Python for the Class 12 board exam, covering features and execution modes, tokens, variables, data types, operators and precedence, expressions, type conversion, input/output and errors, flow of control (if, for, while, range, break, continue, pass, nested loops), strings, lists, tuples and dictionaries with all their common methods, sorted(), and mutable versus immutable objects with id(). Based on NCERT Class XI Computer Science Chapters 5, 6, 8, 9 and 10, with 30 solved exercise questions.
---
## Chapter coverage

There is no NCERT Class XII chapter for this topic. The CBSE syllabus asks for a revision of the Python covered in Class XI, so these notes follow the NCERT **Class XI** Computer Science book, chapter by chapter:

- ✅ 1.1 Python at a glance · features of Python, working with Python, interactive and script mode (NCERT XI 5.1)
- ✅ 1.2 Character set and tokens · keywords, identifiers, literals, operators, punctuators (NCERT XI 5.2, 5.3; tokens and character set are a CBSE syllabus addition)
- ✅ 1.3 Variables, l-value and r-value, comments, "everything is an object" (NCERT XI 5.4–5.6)
- ✅ 1.4 Data types · number, sequence, set, None, mapping, mutable and immutable types, choosing a type (NCERT XI 5.7)
- ✅ 1.5 Operators · arithmetic, relational, assignment, logical, identity, membership (NCERT XI 5.8)
- ✅ 1.6 Expressions and operator precedence (NCERT XI 5.9)
- ✅ 1.7 Statements, input and output (NCERT XI 5.10, 5.11)
- ✅ 1.8 Type conversion · explicit and implicit (NCERT XI 5.12)
- ✅ 1.9 Debugging · syntax, logical and runtime errors (NCERT XI 5.13)
- ✅ 1.10 Flow of control: selection and indentation · if, if-else, if-elif-else (NCERT XI 6.1–6.3)
- ✅ 1.11 Repetition · for loop, range(), while loop, break, continue, pass, nested loops (NCERT XI 6.4–6.6)
- ✅ 1.12 Strings · indexing, immutability, concatenation, repetition, membership, slicing, traversal, methods and built-in functions, string handling programs (NCERT XI 8.1–8.6)
- ✅ 1.13 Lists · indexing, mutability, operations, slicing, traversal, methods, nested lists, copying, list as argument, list manipulation (NCERT XI 9.1–9.8)
- ✅ 1.14 Tuples · indexing, immutability, operations, methods, tuple assignment (packing and unpacking), nested tuples (NCERT XI 10.1–10.6)
- ✅ 1.15 Dictionaries · creating, accessing, adding, modifying, membership, traversal, all methods including pop, popitem, setdefault, fromkeys and copy (NCERT XI 10.7–10.12; the extra methods are a CBSE syllabus addition)
- ✅ 1.16 sorted() and mutable versus immutable objects with id() (revision summary)
- ✅ Key terms, summary and common mistakes
- ✅ Exercise solutions (30 questions from NCERT XI Chapters 5, 6, 8, 9 and 10, all tested)

> **CBSE 2026-27:** This chapter belongs to **Unit 1: Computational Thinking and Programming-2**, which carries 40 of the 70 theory marks. The syllabus opens the unit with "Revision of Python topics covered in Class XI". Board papers regularly test this revision through output-finding questions, error-spotting, short programs on strings, lists, tuples and dictionaries, and questions on mutable and immutable types. Everything in Class 12 (functions, file handling, stacks, Python–SQL connectivity) is built on these basics, so make sure each idea here is solid.

## 1.1 Python at a glance

A **program** is an ordered set of instructions that a computer carries out. A **programming language** is the language in which we write those instructions. The computer itself only understands **machine language** (0s and 1s), so a program written in a **high-level language** such as Python has to be translated first. Python uses an **interpreter**, which translates and runs the program **one statement at a time**. If it meets an error, it stops at that line. (A **compiler**, used by languages such as C++, translates the whole program at once before running it.)

Python was created by **Guido van Rossum** and first released in 1991.

### 1.1.1 Features of Python

| Feature | What it means for you |
|---|---|
| High-level language | You write English-like statements; you do not handle memory or hardware details |
| Free and open source | Anyone can download, use and share it without paying |
| Interpreted | Runs line by line, so errors are easy to locate |
| Simple syntax | Programs are short and readable, so it suits beginners |
| Case-sensitive | `Marks`, `marks` and `MARKS` are three different names |
| Portable and platform independent | The same program runs on Windows, Linux or macOS |
| Rich library | Ready-made modules (math, random, statistics, csv, pickle and many more) |
| Indentation defines blocks | Spaces at the start of a line group statements; no curly brackets are needed |
| Widely used | Web development, data science, AI, automation, scientific computing |

### 1.1.2 Working with Python

To write and run Python programs you need the **Python interpreter** installed. It comes with **IDLE** (Integrated Development and Learning Environment), which has an editor and a shell. Other editors such as Spyder, PyCharm or Jupyter Notebook can also be used. When the shell starts it shows the **Python prompt** `>>>`, which means the interpreter is ready for your instruction.

### 1.1.3 Execution modes

Python can be used in two ways.

**(A) Interactive mode.** You type one statement at the `>>>` prompt and press Enter; the interpreter runs it immediately and shows the result.

```python
>>> 5 + 3
8
>>> print("Namaste")
Namaste
```

It is handy for testing a single line, but the statements are **not saved**, and it is awkward for long programs.

**(B) Script mode.** You type the whole program in a file, save it with the extension **.py**, and then run the file (in IDLE: Run → Run Module, or press F5). The program can be saved, edited and run again any number of times. All programs in board exams are written in script mode.

One difference to remember: in interactive mode, typing just an expression such as `x` shows its value. In script mode nothing is shown unless you use `print()`.

## 1.2 Character set and tokens

*CBSE syllabus addition (the NCERT Class XI book covers keywords and identifiers in 5.2 and 5.3; the token classification is expected by CBSE).*

### 1.2.1 Character set

The **character set** is the set of valid characters a language recognises. Python accepts:

- **Letters:** A–Z and a–z
- **Digits:** 0–9
- **Special symbols:** such as `+ - * / % = ( ) [ ] { } < > , . : ; ' " # _ @ ! & |`
- **White space:** blank space, tab, newline
- **Other characters:** Python 3 works with Unicode, so text in Hindi or any other script can be stored in strings

### 1.2.2 Tokens

A **token** (lexical unit) is the smallest individual unit of a program. Python has five kinds of tokens.

| Token | Meaning | Examples |
|---|---|---|
| Keyword | Reserved word with a fixed meaning | `if`, `for`, `def`, `True`, `None` |
| Identifier | Name given to a variable, function, list, etc. | `marks`, `total_2`, `_count` |
| Literal | A fixed data value written directly in code | `25`, `3.14`, `'Delhi'`, `True`, `None` |
| Operator | Symbol or word that performs an operation | `+`, `**`, `==`, `and`, `in`, `is` |
| Punctuator (delimiter) | Symbol that organises the code | `( ) [ ] { } , : . ; ' " # = @` |

### 1.2.3 Keywords (NCERT XI 5.2)

Keywords are reserved words. Each has a special meaning for the interpreter, so **a keyword cannot be used as an identifier**. Python is case-sensitive, so keywords must be typed exactly; note that only `True`, `False` and `None` begin with a capital letter.

| | | | | |
|---|---|---|---|---|
| False | class | finally | is | return |
| None | continue | for | lambda | try |
| True | def | from | nonlocal | while |
| and | del | global | not | with |
| as | elif | if | or | yield |
| assert | else | import | pass | async |
| break | except | in | raise | await |

NCERT's Table 5.1 lists 33 keywords. Recent versions of Python also reserve `async` and `await`, so in Python 3.13 the keyword list has 35 entries:

```python
import keyword
print(len(keyword.kwlist))
```

Output:

```
35
```

### 1.2.4 Identifiers (NCERT XI 5.3)

An **identifier** is a name used to identify a variable, function or any other object. Rules:

1. It may contain letters (a–z, A–Z), digits (0–9) and the underscore `_`.
2. It **must not begin with a digit**.
3. It **cannot be a keyword**.
4. **No special symbols** such as `!`, `@`, `#`, `$`, `%`, `.` or `-`, and **no spaces**.
5. It can be of any length, and it is case-sensitive.

Good practice: choose meaningful names (`total_marks` rather than `tm`).

| Identifier | Valid? | Reason |
|---|---|---|
| `marks1` | Valid | letters and digit, does not start with a digit |
| `_percentage` | Valid | may start with an underscore |
| `1st_term` | Invalid | starts with a digit |
| `total marks` | Invalid | contains a space |
| `total-marks` | Invalid | `-` is the minus operator |
| `Hundred$` | Invalid | `$` is not allowed |
| `for` | Invalid | keyword |
| `For` | Valid | Python is case-sensitive, so `For` is not the keyword |

### 1.2.5 Literals

A **literal** is a value written directly in the program.

- **String literals:** text in single, double or triple quotes, e.g. `'Ravi'`, `"Ravi's book"`, `'''multi-line text'''`.
- **Numeric literals:** integers (`45`, `-7`, `0o17` octal, `0x1F` hexadecimal, `0b101` binary), floats (`3.14`, `1.5e3` meaning 1500.0) and complex numbers (`3+4j`).
- **Boolean literals:** `True` and `False`.
- **Special literal:** `None`, meaning "no value".
- **Collection literals:** `[1, 2]` (list), `(1, 2)` (tuple), `{'a': 1}` (dictionary), `{1, 2}` (set).

### 1.2.6 Operators and punctuators

**Operators** are covered in 1.5. **Punctuators** are symbols that give structure: brackets group expressions and build lists, tuples and dictionaries; the comma separates items; the colon starts a block (after `if`, `for`, `def`) and separates key and value; the dot accesses a method (`s.upper()`); `#` starts a comment; quotes enclose strings.

## 1.3 Variables, comments and objects

### 1.3.1 Variables (NCERT XI 5.4)

A **variable** is a name that refers to a value stored in memory. In Python a variable is created the first time a value is **assigned** to it; there is no separate declaration and no type is written.

```python
gender = 'M'             # a string
message = "Keep Smiling"
price = 987.9            # a float
roll_no = 12             # an integer
```

The same variable can later refer to a value of another type, because the type belongs to the value, not to the name.

**Program 1-1 (NCERT XI style):** area of a rectangle.

```python
# Find the area of a rectangle
length = 10
breadth = 20
area = length * breadth
print(area)
```

Output:

```
200
```

### 1.3.2 l-value and r-value

*CBSE syllabus addition.* In an assignment `x = expression`:

- the **l-value** is what appears on the **left** of `=`. It must be something that can store a value (a variable, a list element `L[0]`, a dictionary entry `d['k']`).
- the **r-value** is what appears on the **right**. It is an expression that produces a value (a literal, a variable, a calculation, a function call).

```python
a = 20          # a is the l-value, 20 is the r-value
b = a + 5       # b is the l-value, a + 5 is the r-value
```

A literal can never be an l-value. `20 = a` gives `SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?`.

**Multiple assignment.** Python allows `x = y = z = 0` (same value to all) and `a, b, c = 1, 2.5, 'hi'` (values matched by position). The right side is evaluated completely before any assignment happens, which is why `a, b = b, a` swaps two values.

### 1.3.3 Comments (NCERT XI 5.5)

A **comment** is a note for the human reader; the interpreter ignores it. A comment starts with `#` and runs to the end of the line. Comments explain what the code does, who wrote it and why a step is there, which helps others (and you, later) understand the program.

```python
# Program to add two numbers
num1 = 10
num2 = 20
result = num1 + num2   # result holds the sum
print(result)
```

Output:

```
30
```

A string in triple quotes that is not assigned to anything (`'''...'''`) is often used for multi-line notes. Placed as the first line of a function or module it becomes a **docstring** (see Chapter 2).

### 1.3.4 Everything is an object (NCERT XI 5.6)

Every value in Python (a number, a string, a list, even a function) is an **object**. Each object has:

- an **identity**, a unique number that stays fixed while the object exists, given by `id()`;
- a **type**, given by `type()`;
- a **value**.

```python
num1 = 20
print(type(num1))
print(id(num1))       # a large number; it differs from run to run
```

Output (the id will be different on your computer):

```
<class 'int'>
20130096
```

## 1.4 Data types (NCERT XI 5.7)

A **data type** tells what kind of value a variable holds and which operations are allowed on it.

| Category | Type | Example |
|---|---|---|
| Number | `int` | `-12`, `0`, `7845` |
| | `float` | `-2.04`, `4.0`, `1.5e3` |
| | `complex` | `3 + 4j` |
| | `bool` (a sub-type of int) | `True`, `False` |
| Sequence | `str` | `'Hello'` |
| | `list` | `[5, 'a', 2.5]` |
| | `tuple` | `(5, 'a', 2.5)` |
| Set | `set` | `{1, 2, 3}` |
| None | `NoneType` | `None` |
| Mapping | `dict` | `{'Ravi': 89, 'Asha': 92}` |

### 1.4.1 Number

- **int**: whole numbers of any size (Python has no fixed limit).
- **float**: real numbers with a decimal point, or in exponent form (`2.5e-3` = 0.0025).
- **complex**: `a + bj`, where j stands for the square root of −1. `(3+4j).real` is `3.0` and `.imag` is `4.0`.
- **bool**: `True` and `False`, which behave like 1 and 0 in arithmetic (`True + True` gives `2`). Every value has a truth value: `0`, `0.0`, `''`, `[]`, `()`, `{}` and `None` are false; everything else (for example `-3` or `'0'`) is true.

```python
print(type(5), type(5.0), type(3+4j), type(True))
print(True + True, bool(0), bool('0'), bool([]))
```

Output:

```
<class 'int'> <class 'float'> <class 'complex'> <class 'bool'>
2 False True False
```

### 1.4.2 Sequence

A **sequence** is an ordered collection of items, each with an integer **index** starting at 0.

- **(A) String**: a group of characters in quotes, `'Hello'`. Strings are immutable.
- **(B) List**: items of any types in square brackets, `[10, 'Ravi', 3.5]`. Lists are mutable.
- **(C) Tuple**: items in round brackets, `(10, 'Ravi', 3.5)`. Tuples are immutable.

### 1.4.3 Set

A **set** is an **unordered** collection of **unique** items in curly brackets. Duplicates are removed automatically, and there is no indexing.

```python
s = {1, 2, 2, 3}
print(s)
```

Output:

```
{1, 2, 3}
```

### 1.4.4 None

`None` is a special value meaning "nothing" or "no value". It is of type `NoneType`. It is not the same as `0` or an empty string. A function that has no `return` statement gives back `None`.

### 1.4.5 Mapping: dictionary

A **dictionary** stores **key : value** pairs inside curly brackets, e.g. `{'Mohan': 95, 'Ram': 89}`. Items are reached through keys, not positions. Keys must be unique and immutable.

### 1.4.6 Mutable and immutable data types

- **Immutable** types cannot be changed after the object is made: `int`, `float`, `complex`, `bool`, `str`, `tuple`. "Changing" such a variable actually makes a **new object**, and the variable is made to refer to it, so its `id()` changes.
- **Mutable** types can be changed in place: `list`, `dict`, `set`. The `id()` stays the same after the change.

```python
num = 300
print(id(num))
num = num + 1
print(id(num))        # different: a new int object was created
lst = [1, 2, 3]
print(id(lst))
lst.append(4)
print(id(lst))        # same: the list was changed in place
```

Running it showed (your numbers will differ, but the pattern will not):

```
139989397643664
139989397641616
139989402314048
139989402314048
```

![Immutable versus mutable: changing an int makes a new object and moves the name, while appending to a list changes the same object](diagrams/c12-computer-science/ch01-mutable-immutable.svg)

### 1.4.7 Deciding which data type to use

- Use a **list** when the collection will change: adding, removing or editing items (marks of students being entered).
- Use a **tuple** when the data must not change (names of months, days of the week); it is also slightly faster and safer.
- Use a **set** when you need only unique items and order does not matter.
- Use a **dictionary** when each value is looked up by a meaningful key (roll number → name, item → price).

## 1.5 Operators (NCERT XI 5.8)

An **operator** performs an operation on values called **operands**. In `10 + num`, `+` is the operator and `10` and `num` are operands.

### 1.5.1 Arithmetic operators

| Operator | Operation | Example | Result |
|---|---|---|---|
| `+` | Addition (joins strings and lists too) | `5 + 3`, `'Hi' + 'ya'` | `8`, `'Hiya'` |
| `-` | Subtraction | `5 - 8` | `-3` |
| `*` | Multiplication (repeats strings/lists) | `5 * 3`, `'ab' * 3` | `15`, `'ababab'` |
| `/` | Division (always gives a float) | `7 / 2`, `4 / 2` | `3.5`, `2.0` |
| `//` | Floor division (rounds down) | `7 // 2`, `-7 // 2` | `3`, `-4` |
| `%` | Modulus (remainder) | `7 % 3`, `-7 % 3` | `1`, `2` |
| `**` | Exponent | `2 ** 10` | `1024` |

Points to note: `//` rounds **down** towards minus infinity, so `-17 // 5` is `-4`; the remainder `%` takes the sign of the divisor, so `-17 % 5` is `3` and `7 % -3` is `-2`.

### 1.5.2 Relational (comparison) operators

They compare two values and give `True` or `False`: `==` (equal to), `!=` (not equal to), `>`, `<`, `>=`, `<=`.

Strings are compared character by character using their Unicode (ASCII) values, so `'apple' < 'banana'` is `True`, `'Zebra' < 'apple'` is `True` (capital letters have smaller codes: `ord('Z')` is 90, `ord('a')` is 97) and `'Bye' == 'BYE'` is `False`.

Comparisons can be **chained**: `5 < x < 10` means `5 < x and x < 10`.

### 1.5.3 Assignment operators

| Operator | Meaning | Example (x = 10 first) | x becomes |
|---|---|---|---|
| `=` | assign | `x = 10` | 10 |
| `+=` | x = x + y | `x += 5` | 15 |
| `-=` | x = x - y | `x -= 5` | 5 |
| `*=` | x = x * y | `x *= 5` | 50 |
| `/=` | x = x / y | `x /= 4` | 2.5 |
| `//=` | x = x // y | `x //= 4` | 2 |
| `%=` | x = x % y | `x %= 4` | 2 |
| `**=` | x = x ** y | `x **= 2` | 100 |

In `x += y + z`, the whole right side is worked out first, then added to x.

### 1.5.4 Logical operators

`and`, `or`, `not` combine conditions.

| Operator | Result |
|---|---|
| `x and y` | True only if both are true |
| `x or y` | True if at least one is true |
| `not x` | reverses the truth value |

Python **short-circuits**: in `x and y`, if `x` is false, `y` is never evaluated; in `x or y`, if `x` is true, `y` is skipped. With non-Boolean operands the result is one of the operands itself: `3 and 7` gives `7`, `5 and 0` gives `0`, `0 or 'a'` gives `'a'`, while `not 5` gives `False`.

### 1.5.5 Identity operators

`is` and `is not` check whether two names refer to the **same object** (same `id()`), not just equal values.

```python
a = [1, 2]
b = a
c = [1, 2]
print(a == c, a is c, a is b)
```

Output:

```
True False True
```

`a` and `c` hold equal values, but they are two separate list objects.

### 1.5.6 Membership operators

`in` and `not in` check whether a value is present in a sequence or dictionary.

```python
print('W' in 'Hello World', 4 in [1, 2, 3], 'Ram' not in ('Sita', 'Gita'))
```

Output:

```
True False True
```

For a dictionary, `in` checks the **keys** only.

## 1.6 Expressions and precedence (NCERT XI 5.9)

An **expression** is a combination of values, variables and operators that Python evaluates to a single value. `100`, `num`, `num - 20.4`, `3.0 + 3.14` and `23/3 - 5*7*(14-2)` are all expressions. A lone value or variable is also an expression.

### 1.6.1 Precedence of operators

When an expression has more than one operator, **precedence** decides which is done first. Operators at the same level are worked **left to right**, except `**`, which works **right to left**. Parentheses override everything.

| Level (highest first) | Operators | Description |
|---|---|---|
| 1 | `( )` | parentheses |
| 2 | `**` | exponent (right to left) |
| 3 | `+x`, `-x`, `~x` | unary plus, unary minus, bitwise complement |
| 4 | `*`, `/`, `//`, `%` | multiplication, division, floor division, modulus |
| 5 | `+`, `-` | addition, subtraction |
| 6 | `<`, `<=`, `>`, `>=`, `==`, `!=`, `is`, `is not`, `in`, `not in` | comparison, identity, membership |
| 7 | `not` | logical NOT |
| 8 | `and` | logical AND |
| 9 | `or` | logical OR |

Notes:

- NCERT's Table 5.9 lists relational operators, then assignment operators, then identity, then membership. In Python itself, the comparison, identity and membership operators share **one** level, and assignment (`=`, `+=`, ...) is not part of an expression at all: it always happens last, after the right side has been fully evaluated.
- `**` binds more tightly than a unary minus on its left: `-2 ** 2` is `-4`, not `4`.
- `2 ** 3 ** 2` is `2 ** 9` = `512` (right to left).

**Worked examples**

1. `20 + 30 * 40` → `30 * 40` first = 1200 → `20 + 1200` = **1220**
2. `20 - 30 + 40` → same level, left to right → `-10 + 40` = **30**
3. `(20 + 30) * 40` → brackets first → `50 * 40` = **2000**
4. `15.0 / 4 + (8 + 3.0)` → brackets: 11.0; division: 3.75; sum = **14.75**
5. `2 + 9 * ((3 * 12) - 8) / 10` → innermost 36, then 28, then `9 * 28` = 252, `252 / 10` = 25.2, `2 + 25.2` = **27.2**

```python
print(20 + 30 * 40, 20 - 30 + 40, (20 + 30) * 40, 15.0 / 4 + (8 + 3.0))
print(2 + 9 * ((3 * 12) - 8) / 10, 2 ** 3 ** 2, -2 ** 2)
```

Output:

```
1220 30 2000 14.75
27.2 512 -4
```

## 1.7 Statements, input and output (NCERT XI 5.10, 5.11)

A **statement** is a unit of code that the interpreter can execute: `x = 4` (assignment), `print(x)`, `if ...:`, `for ...:` and so on. An expression produces a value; a statement does something. A simple statement fits on one line; a **compound statement** (if, for, while, def) has a header ending in a colon and an indented **block** (body).

### 1.7.1 input()

`input(prompt)` shows the prompt, waits for the user to type and press Enter, and returns what was typed **as a string**, always. To use the value as a number, convert it.

```python
fname = input("Enter your first name: ")
age = int(input("Enter your age: "))
print("Hello", fname, "- next year you will be", age + 1)
```

Sample run (user types Kiran and 16):

```
Enter your first name: Kiran
Enter your age: 16
Hello Kiran - next year you will be 17
```

### 1.7.2 print()

`print(value1, value2, ..., sep=' ', end='\n')` displays the values. `sep` is placed between the values (default one space) and `end` is printed at the end (default newline).

```python
print('Hi', 'there', sep='-', end='!\n')
print(1, 2, 3, sep='')
print('a')
print('b', end=' ')
print('c')
print("Total =", 5 + 3)
```

Output:

```
Hi-there!
123
a
b c
Total = 8
```

## 1.8 Type conversion (NCERT XI 5.12)

Changing a value from one data type to another is **type conversion**.

### 1.8.1 Explicit conversion (type casting)

The programmer asks for the conversion by calling a function.

| Function | Converts to | Example | Result |
|---|---|---|---|
| `int(x)` | integer (decimal part is cut off, not rounded) | `int(7.9)`, `int('25')` | `7`, `25` |
| `float(x)` | float | `float(4)`, `float('3.5')` | `4.0`, `3.5` |
| `str(x)` | string | `str(45) + '6'` | `'456'` |
| `chr(x)` | character for a Unicode code | `chr(65)` | `'A'` |
| `ord(x)` | Unicode code of a character | `ord('a')` | `97` |
| `bool(x)` | True/False | `bool(1)` | `True` |
| `list(x)`, `tuple(x)` | list / tuple | `list('ab')` | `['a', 'b']` |

`int('3.14')` fails with `ValueError: invalid literal for int() with base 10: '3.14'`, because the string is not a whole number. Use `int(float('3.14'))` instead.

Joining a string and a number without conversion is a common error:

```python
print('Age: ' + 16)
```

```
TypeError: can only concatenate str (not "int") to str
```

The fix is `print('Age: ' + str(16))` or simply `print('Age:', 16)`.

### 1.8.2 Implicit conversion (coercion)

Python converts automatically when it is safe, always towards the "wider" type so that no information is lost: `bool → int → float → complex`.

```python
print(10 + 2.5, True + 2, type(3 + 2.0), 5 / 1)
```

Output:

```
12.5 3 <class 'float'> 5.0
```

## 1.9 Debugging (NCERT XI 5.13)

An error in a program is called a **bug**, and finding and removing errors is **debugging**. Errors are of three kinds.

### 1.9.1 Syntax errors

The code breaks the grammar rules of Python, so the interpreter refuses to run **any** of it. Examples: a missing colon, unmatched brackets or quotes, using a keyword as a name, wrong indentation.

```python
if 5 > 2
    print('yes')
```

```
SyntaxError: expected ':'
```

Other real messages: `print('hi)` gives `SyntaxError: unterminated string literal (detected at line 1)`; `True = 5` gives `SyntaxError: cannot assign to True`; a missing indented block gives `IndentationError: expected an indented block after 'if' statement on line 1`.

### 1.9.2 Logical errors

The program runs without crashing but gives a **wrong answer**, because the logic is wrong. Python gives no message, so these are the hardest to find. Example: to find the average of 10 and 12, writing `10 + 12 / 2` gives 16.0 instead of 11.0; the correct expression is `(10 + 12) / 2`.

### 1.9.3 Runtime errors

The syntax is correct and the program starts, but something goes wrong **while it is running**, and the program stops abnormally. Python calls such an error an **exception**.

| Code | Error message |
|---|---|
| `print(25 / 0)` | `ZeroDivisionError: division by zero` |
| `print(totl)` (name never assigned) | `NameError: name 'totl' is not defined` |
| `int('abc')` | `ValueError: invalid literal for int() with base 10: 'abc'` |
| `'Age' + 16` | `TypeError: can only concatenate str (not "int") to str` |
| `[1, 2][5]` | `IndexError: list index out of range` |
| `{'a': 1}['b']` | `KeyError: 'b'` |

Handling such exceptions with `try` and `except` is the subject of the next chapter of the Class 12 syllabus (Exception Handling).

## 1.10 Flow of control: selection (NCERT XI 6.1–6.3)

The order in which statements run is the **flow of control**. Python supports three kinds: **sequential** (one after another, the default), **selection** (choose a path based on a condition) and **repetition** (repeat a block).

### 1.10.1 The if statement

```python
age = 20
if age >= 18:
    print("Eligible to vote")
```

The block runs only if the condition is `True`.

### 1.10.2 if-else

```python
num = 7
if num % 2 == 0:
    print(num, "is even")
else:
    print(num, "is odd")
```

Output:

```
7 is odd
```

### 1.10.3 if-elif-else

`elif` ("else if") lets you test several conditions in order. As soon as one condition is true, its block runs and **the rest are skipped**. The final `else` (optional) runs if none was true.

**Program 1-2:** grade from percentage.

```python
pct = float(input("Enter percentage: "))
if pct >= 90:
    grade = 'A'
elif pct >= 75:
    grade = 'B'
elif pct >= 60:
    grade = 'C'
elif pct >= 33:
    grade = 'D'
else:
    grade = 'E'
print("Grade:", grade)
```

Sample run:

```
Enter percentage: 72
Grade: C
```

Ifs can be **nested** (an if inside another if's block) when a second decision depends on the first.

### 1.10.4 Indentation

Python uses **indentation** (leading spaces, conventionally 4) to show which statements belong to a block. All statements of one block must have the same indentation. Wrong indentation causes an `IndentationError` or, worse, a logical error (a statement silently moves in or out of a block).

## 1.11 Repetition (NCERT XI 6.4–6.6)

Repeating a set of statements is called **iteration** or a **loop**.

### 1.11.1 The for loop

The `for` loop takes each item of a sequence (string, list, tuple, dictionary, range) in turn.

```python
for letter in 'Hi!':
    print(letter, end='*')
print()
for colour in ['Red', 'Green']:
    print(colour)
```

Output:

```
H*i*!*
Red
Green
```

### 1.11.2 The range() function

`range(start, stop, step)` produces a sequence of integers from `start` up to but **not including** `stop`, moving by `step`. `start` defaults to 0 and `step` to 1; `step` can be negative but not 0. All arguments must be integers.

```python
print(list(range(5)))
print(list(range(2, 8)))
print(list(range(10, 0, -3)))
print(list(range(5, 1)))
print(list(range(0, -5, -1)))
```

Output:

```
[0, 1, 2, 3, 4]
[2, 3, 4, 5, 6, 7]
[10, 7, 4, 1]
[]
[0, -1, -2, -3, -4]
```

`range(5, 1)` is empty because counting up from 5 can never reach 1.

### 1.11.3 The while loop

`while condition:` repeats its block **as long as the condition is true**. The condition is checked before each repetition, so if it is false at the start, the block never runs. Something in the body must eventually make the condition false, or the loop never ends (an **infinite loop**).

```python
n = 1
while n <= 5:
    print(n * n, end=' ')
    n += 1        # without this line the loop would never end
print()
```

Output:

```
1 4 9 16 25 
```

`for` is used when the number of repetitions is known (or there is a sequence to walk through); `while` is used when repetition depends on a condition (for example, "keep asking until the user types 0").

### 1.11.4 break, continue and pass (NCERT XI 6.5)

- `break` **ends the loop immediately**; control jumps to the first statement after the loop.
- `continue` **skips the rest of the current iteration** and goes to the next one.
- `pass` does **nothing**. It is a placeholder where Python needs a statement but you have nothing to write yet (an empty `if`, loop or function body).

```python
for i in range(1, 6):
    if i == 4:
        break
    print(i, end=' ')
print()
for i in range(1, 6):
    if i == 3:
        continue
    print(i, end=' ')
print()
for i in range(3):
    pass
print('pass done', i)
```

Output:

```
1 2 3 
1 2 4 5 
pass done 2
```

*Extra point:* a loop may have an `else` block, which runs when the loop finishes normally (not through `break`).

### 1.11.5 Nested loops (NCERT XI 6.6)

A loop inside another loop. For every single iteration of the outer loop, the inner loop runs completely.

```python
for i in range(1, 4):
    for j in range(1, i + 1):
        print('*', end='')
    print()
```

Output:

```
*
**
***
```

A `break` inside the inner loop stops only the inner loop; the outer loop carries on.

## 1.12 Strings (NCERT XI Chapter 8)

### 1.12.1 What a string is

A **string** is a sequence of characters enclosed in single (`'...'`), double (`"..."`) or triple (`'''...'''` or `"""..."""`) quotes. Triple quotes allow the string to run over several lines. Use double quotes when the text contains an apostrophe: `"Ravi's pen"`.

### 1.12.2 Accessing characters (indexing)

Each character has an **index**. From the left, indices are 0, 1, 2, ...; from the right, they are −1, −2, −3, .... The last character is at index `len(s) - 1` or `-1`. An index outside the range gives `IndexError: string index out of range`. The index must be an integer (it may be an expression such as `s[2+4]`).

![Positive and negative indices of the string "COMPUTER"](diagrams/c12-computer-science/ch01-string-index.svg)

```python
str1 = 'Hello World!'
print(str1[0], str1[6], str1[11], str1[-1], str1[-12], str1[2+4], len(str1))
```

Output:

```
H W ! ! H W 12
```

### 1.12.3 Strings are immutable

You can read a character, but you cannot change it in place:

```python
s = 'Hello'
s[0] = 'J'
```

```
TypeError: 'str' object does not support item assignment
```

To "change" a string, build a new one: `s = 'J' + s[1:]` gives `'Jello'`.

### 1.12.4 String operations

- **Concatenation** `+` joins strings: `'Hello' + 'World'` → `'HelloWorld'`.
- **Repetition** `*` repeats: `'Hi' * 3` → `'HiHiHi'`.
- **Membership** `in`, `not in`: `'W' in 'Hello World'` → `True`; `'w' in 'Hello World'` → `False` (case matters).
- **Slicing** `s[start:end:step]` gives the part from `start` up to `end - 1`. Missing `start` means the beginning, missing `end` means the end, and a negative step walks backwards. **Slicing never gives an IndexError**; an index past the end is simply trimmed.

```python
str1 = 'Hello World!'
print(str1[1:5])      # index 1 to 4
print(str1[7:10])
print(str1[3:20])     # end beyond length: trimmed
print(str1[7:2])      # start after end: empty string
print(str1[:5], str1[6:])
print(str1[0:10:2])   # every second character
print(str1[::-1])     # reversed
print(str1[-6:-1])
```

Output:

```
ello
orl
lo World!

Hello World!
HloWr
!dlroW olleH
World
```

(The fourth line is empty.) A handy fact: `s[:n] + s[n:]` always gives back the whole string `s`.

### 1.12.5 Traversing a string

Visiting each character one by one:

```python
s = 'Python'
for ch in s:              # method 1: for loop over characters
    print(ch, end=' ')
print()
i = 0
while i < len(s):         # method 2: while loop over indices
    print(s[i], end=' ')
    i += 1
print()
```

Output:

```
P y t h o n 
P y t h o n 
```

### 1.12.6 String methods and built-in functions

A method is called with a dot: `s.upper()`. Because strings are immutable, **every string method returns a new string (or a value); the original is unchanged**.

| Method / function | What it returns | Example | Result |
|---|---|---|---|
| `len(s)` | number of characters | `len('Hello')` | `5` |
| `title()` | first letter of every word capital | `'hello WORLD'.title()` | `'Hello World'` |
| `capitalize()` | first letter of the string capital, rest small | `'hello WORLD'.capitalize()` | `'Hello world'` |
| `lower()`, `upper()` | all small / all capital | `'Hi'.upper()` | `'HI'` |
| `swapcase()` | swaps the case of every letter | `'Hi'.swapcase()` | `'hI'` |
| `count(sub, start, end)` | number of times `sub` occurs | `'banana'.count('a')` | `3` |
| `find(sub, start, end)` | first index of `sub`, or **−1** if absent | `'banana'.find('n')`, `'banana'.find('z')` | `2`, `-1` |
| `rfind(sub)` | last index of `sub`, or −1 | `'banana'.rfind('a')` | `5` |
| `index(sub, start, end)` | like find, but raises **ValueError** if absent | `'banana'.index('z')` | `ValueError: substring not found` |
| `startswith(x)`, `endswith(x)` | True/False | `'Hello'.endswith('lo')` | `True` |
| `isalnum()` | True if all characters are letters or digits (no space) | `'abc 123'.isalnum()` | `False` |
| `isalpha()` | True if all are letters | `'Computer Science'.isalpha()` | `False` (space) |
| `isdigit()` | True if all are digits | `'12.5'.isdigit()` | `False` |
| `islower()`, `isupper()` | True if all cased letters are small / capital (needs at least one letter) | `'HELLO 12'.isupper()` | `True` |
| `isspace()` | True if all characters are white space (not empty) | `''.isspace()` | `False` |
| `istitle()` | True if in title case | `'Hello world'.istitle()` | `False` |
| `lstrip()`, `rstrip()`, `strip()` | removes spaces (or given characters) from left / right / both ends | `'***Hi**'.strip('*')` | `'Hi'` |
| `replace(old, new)` | replaces every `old` with `new` (an optional third argument limits the count) | `'Hello'.replace('l', 'L')` | `'HeLLo'` |
| `join(seq)` | joins the items of a sequence of strings, putting the string in between | `'-'.join('abc')` | `'a-b-c'` |
| `partition(sep)` | tuple: (before, sep, after) at the **first** sep | `'India is great'.partition('is')` | `('India ', 'is', ' great')` |
| `split(sep)` | list of words; default splits on white space | `'a,b,,c'.split(',')` | `['a', 'b', '', 'c']` |

More tested examples:

```python
t = 'hello WORLD, hello python'
print(t.count('hello'), t.count('hello', 10, 25))
print(t.find('hello'), t.find('hello', 10), t.find('java'), t.rfind('hello'))
s2 = '   Hello  '
print('[' + s2.lstrip() + ']', '[' + s2.rstrip() + ']', '[' + s2.strip() + ']')
print(' '.join(['I', 'love', 'Python']))
print('India'.partition('z'))
print('one  two'.split(' '), 'a b c d'.split(' ', 2))
print(max('python'), min('python'), sorted('python'))
```

Output:

```
2 1
0 13 -1 13
[Hello  ] [   Hello] [Hello]
I love Python
('India', '', '')
['one', '', 'two'] ['a', 'b', 'c d']
y h ['h', 'n', 'o', 'p', 't', 'y']
```

Notice: when the separator is not found, `partition` returns the whole string followed by two empty strings; `split(' ')` with an explicit single space keeps an empty string between two spaces, while `split()` with no argument treats any run of spaces as one separator.

### 1.12.7 Handling strings (NCERT XI 8.6)

Most string programs combine traversal with a test on each character. **Program 1-3:** count vowels.

```python
text = input("Enter a string: ")
count = 0
for ch in text:
    if ch.lower() in 'aeiou':    # works for capital vowels too
        count += 1
print("Number of vowels:", count)
```

Sample run:

```
Enter a string: Education In India
Number of vowels: 9
```

## 1.13 Lists (NCERT XI Chapter 9)

### 1.13.1 Introduction and indexing

A **list** is an ordered, **mutable** sequence of items, written in square brackets and separated by commas. Items can be of different types, including other lists: `[2, 'Ravi', 4.5, [1, 2]]`. Indexing works exactly as for strings.

```python
list1 = [2, 4, 6, 8, 10, 12]
print(list1[0], list1[3], list1[-1], list1[len(list1)-1])
```

Output:

```
2 8 12 12
```

### 1.13.2 Lists are mutable

```python
list1[3] = 'Eight'
print(list1)
```

Output:

```
[2, 4, 6, 'Eight', 10, 12]
```

### 1.13.3 List operations

- **Concatenation:** `[1, 2] + [3]` → `[1, 2, 3]`. Both operands must be lists; `[1, 2] + 3` is a TypeError.
- **Repetition:** `[1, 2] * 3` → `[1, 2, 1, 2, 1, 2]`.
- **Membership:** `'Red' in ['Red', 'Green']` → `True`.
- **Slicing:** same rules as strings.

```python
L = ['Red', 'Green', 'Blue', 'Cyan', 'Magenta', 'Yellow', 'Black']
print(L[2:6])
print(L[2:10])
print(L[7:2])
print(L[0:6:2])
print(L[-6:-2])
print(L[::-1])
```

Output:

```
['Blue', 'Cyan', 'Magenta', 'Yellow']
['Blue', 'Cyan', 'Magenta', 'Yellow', 'Black']
[]
['Red', 'Blue', 'Magenta']
['Green', 'Blue', 'Cyan', 'Magenta']
['Black', 'Yellow', 'Magenta', 'Cyan', 'Blue', 'Green', 'Red']
```

Because lists are mutable, a slice can also be replaced (`L[1:3] = ['x']`) or deleted (`del L[1:3]`).

### 1.13.4 Traversing a list

```python
colours = ['Red', 'Green', 'Blue']
for item in colours:              # by item
    print(item)
for i in range(len(colours)):     # by index
    print(i, colours[i])
```

Output:

```
Red
Green
Blue
0 Red
1 Green
2 Blue
```

### 1.13.5 List methods and built-in functions

| Method / function | Action | Example | Result |
|---|---|---|---|
| `len(L)` | number of items | `len([10, 20, 30])` | `3` |
| `list(x)` | makes a list from a sequence; `list()` is empty | `list('aeiou')` | `['a', 'e', 'i', 'o', 'u']` |
| `append(x)` | adds **one** item at the end (a list is added as one item) | `[10, 20].append([30, 40])` | `[10, 20, [30, 40]]` |
| `extend(seq)` | adds **each** item of a sequence at the end | `[10, 20].extend([30, 40])` | `[10, 20, 30, 40]` |
| `insert(i, x)` | inserts x at index i | `[10, 20, 30].insert(2, 25)` | `[10, 20, 25, 30]` |
| `count(x)` | how many times x occurs | `[10, 20, 10].count(10)` | `2` |
| `index(x)` | index of the first x; ValueError if absent | `[10, 20, 30].index(30)` | `2` |
| `remove(x)` | removes the **first** occurrence of the value x; ValueError if absent | `[10, 20, 10].remove(10)` | `[20, 10]` |
| `pop(i)` | removes and **returns** the item at index i (last item if no index) | `[10, 20, 30].pop()` | returns `30` |
| `reverse()` | reverses the list in place | `[1, 2, 3].reverse()` | `[3, 2, 1]` |
| `sort()` | sorts the list in place (`reverse=True` for descending) | `[3, 1, 2].sort()` | `[1, 2, 3]` |
| `sorted(L)` | returns a **new** sorted list; the original is unchanged | `sorted([3, 1, 2])` | `[1, 2, 3]` |
| `min(L)`, `max(L)`, `sum(L)` | smallest, largest, total | `sum([23, 45, 11])` | `79` |
| `clear()` | removes all items | `L.clear()` | `[]` |
| `del L[i]`, `del L[i:j]` | deletes an item or a slice (statement, not method) | | |

The methods `append`, `extend`, `insert`, `remove`, `reverse`, `sort` and `clear` change the list and **return None**. So `x = L.sort()` makes x equal to `None`, a classic exam trap.

```python
c = [10, 20, 30, 10, 40, 10]
print(c.count(10), c.index(30), c.index(10, 1))
c.remove(10)
print(c)
print(c.pop(), c)
print(c.pop(0), c)
d = [34, 66, 12, 89, 28, 99]
d.sort(reverse=True)
print(d)
words = ['Tiger', 'zebra', 'Lion', 'ant']
words.sort()
print(words)
e = [23, 45, 11, 67, 85, 56]
f = sorted(e)
print(e, f, min(e), max(e), sum(e))
```

Output:

```
3 2 3
[20, 30, 10, 40, 10]
10 [20, 30, 10, 40]
20 [30, 10, 40]
[99, 89, 66, 34, 28, 12]
['Lion', 'Tiger', 'ant', 'zebra']
[23, 45, 11, 67, 85, 56] [11, 23, 45, 56, 67, 85] 11 85 287
```

Strings sort by character codes, so all capitalised words come before lowercase ones.

### 1.13.6 Nested lists (NCERT XI 9.5)

A list inside a list. Use two indices: the first picks the inner list, the second picks an item in it.

```python
nested = [[1, 2, 3], ['a', 'b'], 6]
print(nested[1], nested[1][0], nested[0][2], len(nested))
```

Output:

```
['a', 'b'] a 3 3
```

### 1.13.7 Copying lists (NCERT XI 9.6)

`list2 = list1` does **not** copy. Both names refer to the **same** list, so a change through one name shows through the other. To make an independent copy use slicing, `list()`, the `copy()` method, or `copy.copy()`.

```python
l1 = [1, 2, 3]
l2 = l1               # same object, just a second name
l2.append(10)
print(l1, l2, l1 is l2)
l1 = [1, 2, 3]
l3 = l1[:]            # real copy (also: list(l1), l1.copy())
l3.append(99)
print(l1, l3, l1 is l3)
```

Output:

```
[1, 2, 3, 10] [1, 2, 3, 10] True
[1, 2, 3] [1, 2, 3, 99] False
```

### 1.13.8 List as argument to a function (NCERT XI 9.7)

When a list is passed to a function, the function receives a reference to the **same** list. Changes made inside the function (append, item assignment) are therefore seen by the caller. If the function instead assigns a brand-new list to its parameter, the link is broken and the caller's list is not affected. Chapter 2 treats this in detail.

### 1.13.9 List manipulation (NCERT XI 9.8)

NCERT builds a menu-driven program that appends, inserts, deletes, modifies, sorts and displays a list. The same tools appear in the programs of the Exercise solutions below (second largest, removing duplicates, positive and negative lists).

## 1.14 Tuples (NCERT XI 10.1–10.6)

### 1.14.1 Introduction

A **tuple** is an ordered, **immutable** sequence of items in round brackets: `(1, 2, 3)`, `('Economics', 87, 'Accountancy', 89.6)`. A tuple with **one** item needs a trailing comma, `(20,)`; without the comma, `(20)` is just the integer 20 in brackets. Brackets are optional: `seq = 1, 2, 3` also makes a tuple.

```python
t5 = (20,)
print(type(t5), type((20)))
seq = 1, 2, 3
print(seq, type(seq))
```

Output:

```
<class 'tuple'> <class 'int'>
(1, 2, 3) <class 'tuple'>
```

### 1.14.2 Accessing elements and immutability

Indexing and slicing work as for lists. But `t[0] = 5` gives `TypeError: 'tuple' object does not support item assignment`. However, if a tuple **contains** a mutable item such as a list, that inner list can still be changed:

```python
t3 = (10, 20, [30, 40])
t3[2][0] = 300
print(t3)
```

Output:

```
(10, 20, [300, 40])
```

### 1.14.3 Tuple operations

Concatenation `(1, 3) + (5, 7)` → `(1, 3, 5, 7)`; repetition `('Hi',) * 3` → `('Hi', 'Hi', 'Hi')`; membership `3 in (1, 2, 3)` → `True`; slicing `t[1:4]`. Concatenation creates a **new** tuple; the old one is untouched.

### 1.14.4 Tuple methods and built-in functions

| Function / method | Result for `t = (10, 20, 30, 10, 40, 10)` |
|---|---|
| `len(t)` | `6` |
| `tuple(seq)` | `tuple('abc')` → `('a', 'b', 'c')`; `tuple()` → `()` |
| `t.count(10)` | `3` |
| `t.index(30)` | `2` (ValueError if absent) |
| `sorted(t)` | `[10, 10, 10, 20, 30, 40]` (a **list**) |
| `min(t)`, `max(t)`, `sum(t)` | `10`, `40`, `120` |

Tuples have only two methods, `count()` and `index()`, because nothing else can change them.

### 1.14.5 Tuple assignment: packing and unpacking

**Packing** is putting several values into one tuple: `rec = ('Asha', 12, 91.5)`. **Unpacking** is assigning the items of a tuple to the same number of variables in one statement.

```python
name, roll, marks = ('Asha', 12, 91.5)   # unpacking
print(name, roll, marks)
a, b = 5, 9
a, b = b, a                              # swap: pack (b, a), then unpack
print(a, b)
```

Output:

```
Asha 12 91.5
9 5
```

The number of variables must equal the number of items; `x, y = (1, 2, 3)` gives `ValueError: too many values to unpack (expected 2)`.

### 1.14.6 Nested tuples and tuple handling

A tuple can hold tuples, which is handy for records:

```python
st = ((101, 'Aman', 98), (102, 'Geet', 95))
for s in st:
    print(s[0], s[1], s[2])
```

Output:

```
101 Aman 98
102 Geet 95
```

## 1.15 Dictionaries (NCERT XI 10.7–10.12)

### 1.15.1 Creating a dictionary

A **dictionary** is a **mutable** collection of **key : value** pairs in curly brackets. Keys must be **unique** and of an **immutable** type (number, string, tuple); values can be anything. Since Python 3.7, a dictionary remembers the order in which keys were inserted.

```python
d0 = {}                       # empty dictionary
d1 = dict()                   # also empty
dict3 = {'Mohan': 95, 'Ram': 89, 'Suhel': 92, 'Sangeeta': 85}
print(dict([('a', 1), ('b', 2)]), dict(name='Ravi', age=17))
```

Output:

```
{'a': 1, 'b': 2} {'name': 'Ravi', 'age': 17}
```

A list cannot be a key: `{[1, 2]: 'x'}` gives `TypeError: unhashable type: 'list'`.

### 1.15.2 Accessing, adding and modifying items

Items are reached by key in square brackets, `dict3['Ram']` → `89`. A missing key gives `KeyError`. Assigning to a new key **adds** an item; assigning to an existing key **changes** its value.

```python
dict3 = {'Mohan': 95, 'Ram': 89, 'Suhel': 92, 'Sangeeta': 85}
dict3['Meena'] = 78          # new key: item added
dict3['Suhel'] = 93.5        # existing key: value replaced
print(dict3)
print('Suhel' in dict3, 85 in dict3)   # membership checks keys only
```

Output:

```
{'Mohan': 95, 'Ram': 89, 'Suhel': 93.5, 'Sangeeta': 85, 'Meena': 78}
True False
```

### 1.15.3 Traversing a dictionary

```python
for key in dict3:
    print(key, ':', dict3[key])
for k, v in dict3.items():
    print(k, v, end='; ')
print()
```

Output:

```
Mohan : 95
Ram : 89
Suhel : 93.5
Sangeeta : 85
Meena : 78
Mohan 95; Ram 89; Suhel 93.5; Sangeeta 85; Meena 78; 
```

### 1.15.4 Dictionary methods and built-in functions

NCERT's Table 10.2 gives `len()`, `dict()`, `keys()`, `values()`, `items()`, `get()`, `update()`, `del` and `clear()`. The CBSE syllabus also expects `pop()`, `popitem()`, `setdefault()`, `fromkeys()`, `copy()`, and `max()`, `min()`, `sorted()` on dictionaries (*CBSE syllabus addition*).

| Method | Action |
|---|---|
| `len(d)` | number of key-value pairs |
| `d.keys()` | view of all keys |
| `d.values()` | view of all values |
| `d.items()` | view of all (key, value) tuples |
| `d.get(k)` | value for k; **None** (no error) if k is absent; `d.get(k, default)` returns default instead |
| `d.update(d2)` | adds the pairs of d2; existing keys get d2's values |
| `del d[k]` | deletes the pair with key k (KeyError if absent); `del d` deletes the whole dictionary |
| `d.pop(k)` | removes key k and **returns its value**; `d.pop(k, default)` avoids the KeyError |
| `d.popitem()` | removes and returns the **last inserted** pair as a tuple; KeyError if empty |
| `d.setdefault(k, v)` | if k exists, returns its value and changes nothing; otherwise adds k with value v and returns v |
| `dict.fromkeys(keys, v)` | new dictionary with the given keys, all with value v (None if v is omitted) |
| `d.copy()` | a new, separate (shallow) copy |
| `d.clear()` | removes all items, leaving `{}` |
| `max(d)`, `min(d)`, `sorted(d)` | work on the **keys** |

```python
d = {'Mohan': 95, 'Ram': 89}
print(d.get('Ram'), d.get('Sohan'), d.get('Sohan', 0))
d.update({'Ram': 90, 'Gita': 70})
print(d)
del d['Mohan']
print(d)
print(d.pop('Ram'), d)
print(d.pop('Zara', 'not found'))
d = {'a': 1, 'b': 2, 'c': 3}
print(d.popitem(), d)
print(d.setdefault('a', 100), d.setdefault('z', 26), d)
print(dict.fromkeys(['x', 'y']), dict.fromkeys(('Maths', 'CS'), 0))
e = d.copy()
e['a'] = 'changed'
print(d, e)
d.clear()
print(d)
```

Output:

```
89 None 0
{'Mohan': 95, 'Ram': 90, 'Gita': 70}
{'Ram': 90, 'Gita': 70}
90 {'Gita': 70}
not found
('c', 3) {'a': 1, 'b': 2}
1 26 {'a': 1, 'b': 2, 'z': 26}
{'x': None, 'y': None} {'Maths': 0, 'CS': 0}
{'a': 1, 'b': 2, 'z': 26} {'a': 'changed', 'b': 2, 'z': 26}
{}
```

### 1.15.5 Manipulating dictionaries (NCERT XI 10.12)

**Program 1-4:** frequency of each character in a string.

```python
text = input("Enter a string: ")
freq = {}
for ch in text:
    if ch in freq:
        freq[ch] += 1      # seen before: add one
    else:
        freq[ch] = 1       # first time: start at one
print(freq)
```

Sample run:

```
Enter a string: w3resource
{'w': 1, '3': 1, 'r': 2, 'e': 2, 's': 1, 'o': 1, 'u': 1, 'c': 1}
```

(`freq[ch] = freq.get(ch, 0) + 1` does the same in one line.)

## 1.16 sorted() and mutable versus immutable: a summary

### 1.16.1 sorted()

`sorted(iterable, reverse=False)` works on **any** iterable (string, list, tuple, dictionary) and **always returns a new list**, leaving the original as it was. `list.sort()` works only on lists, sorts in place and returns None.

```python
print(sorted([3, 1, 2], reverse=True), sorted('cab'), sorted((3, 1)), sorted({'b': 1, 'a': 2}))
print(sorted(['banana', 'Apple', 'cherry']), sorted(['kiwi', 'fig', 'banana'], key=len))
```

Output:

```
[3, 2, 1] ['a', 'b', 'c'] [1, 3] ['a', 'b']
['Apple', 'banana', 'cherry'] ['fig', 'kiwi', 'banana']
```

The optional `key=` argument names a function used to compare items (here `len`, so shorter words come first).

### 1.16.2 Mutable versus immutable at a glance

| | Immutable | Mutable |
|---|---|---|
| Types | int, float, complex, bool, str, tuple | list, dict, set |
| Change in place? | No: a new object is created | Yes: same object is altered |
| `id()` after a "change" | changes | stays the same |
| Can be a dictionary key? | Yes (a tuple only if all its items are immutable) | No |
| Passed to a function | the function cannot alter the caller's object | the function can alter the caller's object |

```python
t = (1, 2, 3)
old = id(t)
t = t + (4,)
print(t, "same object?", id(t) == old)
lst = [1, 2, 3]
old = id(lst)
lst.append(4)
print(lst, "same object?", id(lst) == old)
```

Output:

```
(1, 2, 3, 4) same object? False
[1, 2, 3, 4] same object? True
```

## Key terms

- **Interpreter:** translates and executes a program one statement at a time.
- **Token:** smallest unit of a program: keyword, identifier, literal, operator or punctuator.
- **Keyword:** reserved word with a fixed meaning, which cannot be used as a name.
- **Identifier:** user-defined name for a variable, function or other object.
- **Literal:** a constant value written directly in code.
- **l-value / r-value:** the target on the left of `=` / the value-producing expression on the right.
- **Data type:** the kind of value and the operations allowed on it.
- **Mutable / immutable:** can / cannot be changed in place after creation.
- **Expression:** combination of operands and operators that evaluates to one value.
- **Precedence:** the order in which operators in an expression are applied.
- **Type casting (explicit conversion):** converting a value with a function such as int(); **coercion (implicit conversion)** is done automatically by Python.
- **Syntax / logical / runtime error:** grammar mistake / wrong logic giving wrong results / failure while running (exception).
- **Indentation:** leading spaces that mark a block.
- **Infinite loop:** a loop whose condition never becomes false.
- **Slicing:** extracting a part of a sequence with `[start:end:step]`.
- **Packing / unpacking:** combining values into a tuple / spreading a tuple's values into variables.

## Summary / Key points to remember

- Python is a high-level, interpreted, case-sensitive, portable language that uses indentation for blocks. It runs in interactive mode (`>>>`, not saved) or script mode (.py file).
- Tokens: keywords, identifiers, literals, operators, punctuators. Identifiers cannot start with a digit, contain spaces or symbols other than `_`, or be keywords.
- Every value is an object with an identity (`id()`), a type (`type()`) and a value.
- Immutable: int, float, complex, bool, str, tuple. Mutable: list, dict, set.
- `/` always gives a float; `//` rounds down; `%` takes the sign of the divisor; `**` works right to left.
- Precedence: `()` > `**` > unary `-` > `* / // %` > `+ -` > comparisons, `is`, `in` > `not` > `and` > `or`.
- `input()` always returns a string; convert with `int()` or `float()`.
- `if-elif-else` runs only the first true branch. `range(start, stop, step)` stops before `stop`.
- `break` leaves the loop; `continue` skips to the next iteration; `pass` does nothing.
- Strings and tuples cannot be changed in place; lists and dictionaries can.
- `find()` returns −1 when not found, `index()` raises ValueError. `get()` returns None, `d[k]` raises KeyError.
- `append()` adds one item, `extend()` adds each item; `remove()` deletes by value, `pop()` by index and returns it.
- `sort()` changes the list and returns None; `sorted()` returns a new list from any iterable.
- `list2 = list1` makes an alias, not a copy; use `list1[:]`, `list(list1)` or `list1.copy()`.
- A one-item tuple needs a comma: `(5,)`.

## Common mistakes in the exam

- Writing `if x = 5:` instead of `if x == 5:` (assignment is not comparison).
- Forgetting that `input()` returns a string, then writing `age + 1` without `int()`.
- Thinking `range(1, 10)` includes 10.
- Writing `x = L.sort()` and then printing x (it is None).
- Expecting `s.upper()` to change `s` itself; strings are immutable, so write `s = s.upper()`.
- Confusing `append([50, 60])` (one nested item) with `extend([50, 60])` (two items).
- Writing `(5)` for a single-item tuple.
- Calling `d['key']` for a key that may be missing (use `get()` or check with `in`).
- Saying `int(7.9)` is 8; int() cuts off the decimal part, giving 7.
- Saying `-7 // 2` is −3; floor division rounds down to −4.
- Forgetting that membership `in` on a dictionary checks keys, not values.
- Assuming `list2 = list1` makes a copy.
- Mixing up `is` (same object) with `==` (equal values).

## Exercise solutions

These are the important questions from the end-of-chapter exercises of NCERT Class XI Computer Science, Chapters 5, 6, 8, 9 and 10, plus programming problems from the same chapters. Every output below was produced by running the code in Python 3.13.

**Q1. (Ch 5, Q1) Which of the following identifier names are invalid and why? `Serial_no.`, `1st_Room`, `Hundred$`, `Total Marks`, `Total_Marks`, `total-Marks`, `_Percentage`, `True`**

| Identifier | Valid? | Reason |
|---|---|---|
| `Serial_no.` | Invalid | contains the special symbol `.` |
| `1st_Room` | Invalid | begins with a digit |
| `Hundred$` | Invalid | contains `$` |
| `Total Marks` | Invalid | contains a space |
| `Total_Marks` | Valid | letters and underscore |
| `total-Marks` | Invalid | `-` is an operator |
| `_Percentage` | Valid | may begin with an underscore |
| `True` | Invalid | it is a keyword |

(Some copies print the second name as `lst_Room`, beginning with the letter l; that version is valid.)

**Q2. (Ch 5, Q4) Add a pair of parentheses to each expression so that it evaluates to True: (a) `0 == 1 == 2` (b) `2 + 3 == 4 + 5 == 7` (c) `1 < -1 == 3 > 4`**

Without brackets all three are False (chained comparisons). With brackets:

- (a) `0 == (1 == 2)` → `1 == 2` is False, and `0 == False` is True.
- (b) `2 + (3 == 4) + 5 == 7` → `(3 == 4)` is False, i.e. 0, so `2 + 0 + 5 == 7` is True.
- (c) `(1 < -1) == (3 > 4)` → False == False is True.

```python
print(0 == (1 == 2), 2 + (3 == 4) + 5 == 7, (1 < -1) == (3 > 4))
```

Output:

```
True True True
```

**Q3. (Ch 5, Q5) Write the output:**

(a) `num1 = 4; num2 = num1 + 1; num1 = 2; print(num1, num2)` → **`2 5`**. num2 was calculated when num1 was 4; changing num1 later does not change num2.

(b) `num1, num2 = 2, 6; num1, num2 = num2, num1 + 2; print(num1, num2)` → **`6 4`**. The right side `(6, 2 + 2)` is evaluated first with the old values.

(c) `num1, num2 = 2, 3; num3, num2 = num1, num3 + 1; print(num1, num2, num3)` → **error**: `NameError: name 'num3' is not defined`, because the right side uses num3 before it has been given any value.

**Q4. (Ch 5, Q7) Given num1 = 4, num2 = 3, num3 = 2 (reset before each part), give the output:**

| Part | Code | Output | Reason |
|---|---|---|---|
| a | `num1 += num2 + num3; print(num1)` | `9` | 4 + 5 |
| b | `num1 = num1 ** (num2 + num3); print(num1)` | `1024` | 4⁵ |
| c | `num1 *= num2 + num3` | nothing printed; num1 becomes `20` | 4 × 5 |
| d | `num1 = '5' + '5'; print(num1)` | `55` | string concatenation |
| e | `print(4.00 / (2.0 + 2.0))` | `1.0` | float division |
| f | `num1 = 2 + 9 * ((3 * 12) - 8) / 10; print(num1)` | `27.2` | see 1.6.1 |
| g | `num1 = 24 // 4 // 2; print(num1)` | `3` | (24 // 4) // 2 = 6 // 2 |
| h | `num1 = float(10); print(num1)` | `10.0` | |
| i | `num1 = int('3.14'); print(num1)` | `ValueError: invalid literal for int() with base 10: '3.14'` | not a whole-number string |
| j | `print('Bye' == 'BYE')` | `False` | case-sensitive |
| k | `print(10 != 9 and 20 >= 20)` | `True` | True and True |
| l | `print(10 + 6 * 2 ** 2 != 9 // 4 - 3 and 29 >= 29 / 9)` | `True` | 34 != −1 is True; 29 >= 3.22 is True |
| m | `print(5 < 10 + 10 < 50 and 29 <= 29)` | `True` | the chain 5 < 20 < 50 is True, and 29 <= 29 is True |
| n | `print((0 < 6) or (not (10 == 6) and (10 < 0)))` | `True` | first operand is True, so `or` short-circuits |

(For part l the printed book has spacing errors; the intended expression is shown.)

**Q5. (Ch 5, Q8) Categorise the errors: (a) `25 / 0` (b) `num1 = 25; num2 = 0; num1 / num2`**

Both are **runtime errors**: the syntax is fine, but dividing by zero fails while the program runs, raising `ZeroDivisionError: division by zero`.

**Q6. (Ch 5, Q6) Name the most suitable data type:** number of months in a year: `int`; whether a person is a resident of Delhi: `bool`; mobile number: `str` (it is not used for arithmetic and may start with + or 0); pocket money: `float`; volume of a sphere: `float`; perimeter of a square: `float` (or `int` if sides are whole numbers); name of a student: `str`; address of a student: `str`.

**Q7. (Ch 5, Q9) A dartboard of radius 10 units is centred at (0, 0). Write a Python expression that is True if a dart at (x, y) hits the board, and evaluate it for (0, 0), (10, 10), (6, 6), (7, 8).**

The dart hits if its distance from the centre is at most 10: `x**2 + y**2 <= 10**2`.

```python
for x, y in [(0, 0), (10, 10), (6, 6), (7, 8)]:
    print((x, y), x**2 + y**2 <= 100)
```

Output:

```
(0, 0) True
(10, 10) False
(6, 6) True
(7, 8) False
```

(7, 8): 49 + 64 = 113 > 100, so it misses.

**Q8. (Ch 5, Q12) Three persons A, B and C can finish a job alone in x, y and z days. Write a program to find the days needed if they work together: x·y·z / (x·y + y·z + x·z).**

```python
x = float(input("Days A alone: "))
y = float(input("Days B alone: "))
z = float(input("Days C alone: "))
days = (x * y * z) / (x * y + y * z + x * z)
print("Working together they need", round(days, 2), "days")
```

Sample run:

```
Days A alone: 3
Days B alone: 6
Days C alone: 9
Working together they need 1.64 days
```

**Q9. (Ch 5, Q15) Swap two numbers without using a third variable.**

```python
a = int(input("Enter a: "))
b = int(input("Enter b: "))
a = a + b      # a now holds the sum
b = a - b      # sum - old b = old a
a = a - b      # sum - old a = old b
print("After swapping: a =", a, "b =", b)
```

Sample run:

```
Enter a: 15
Enter b: 40
After swapping: a = 40 b = 15
```

In Python the simplest way is `a, b = b, a`.

**Q10. (Ch 5, Q21) Find the height reached by a ladder of length L leaning at angle A with the ground (height = L × sin A) for 16 ft at 75°, 20 ft at 0°, 24 ft at 45° and 24 ft at 80°.**

```python
import math
for length, angle in [(16, 75), (20, 0), (24, 45), (24, 80)]:
    height = length * math.sin(math.radians(angle))   # sin() needs radians
    print("Ladder", length, "ft at", angle, "degrees reaches", round(height, 2), "ft")
```

Output:

```
Ladder 16 ft at 75 degrees reaches 15.45 ft
Ladder 20 ft at 0 degrees reaches 0.0 ft
Ladder 24 ft at 45 degrees reaches 16.97 ft
Ladder 24 ft at 80 degrees reaches 23.64 ft
```

**Q11. (Ch 6, Q1) What is the difference between else and elif?**

`else` has no condition; it runs only when every condition above it is false, and there can be at most one `else`, at the end. `elif` has its own condition, is checked only if the earlier conditions were false, and there can be any number of `elif` parts. Example: `if m >= 90: g = 'A'` / `elif m >= 75: g = 'B'` / `else: g = 'C'`.

**Q12. (Ch 6, Q3) Differentiate between break and continue with examples.**

`break` ends the whole loop at once; `continue` abandons only the current pass and moves to the next. For `i` in `range(1, 6)`, using `if i == 3: break` before `print(i)` prints `1 2`, while `if i == 3: continue` prints `1 2 4 5`.

**Q13. (Ch 6, Q4) What is an infinite loop? Give an example.**

A loop whose condition never becomes false, so it runs forever (until stopped with Ctrl+C). Example: `n = 1` then `while n > 0: print(n)`; n is never changed, so `n > 0` stays True. `while True:` without a `break` is also infinite.

**Q14. (Ch 6, Q5) Find the output of the program segments.**

(i)

```python
a = 110
while a > 100:
    print(a)
    a -= 2
```

Output: `110 108 106 104 102`, each on a new line (102 − 2 = 100 fails the test).

(ii) `for i in range(20, 30, 2): print(i)` → `20 22 24 26 28` on separate lines.

(iii) `country = 'INDIA'` / `for i in country: print(i)` → `I N D I A`, one letter per line.

(iv)

```python
i = 0; sum = 0
while i < 9:
    if i % 4 == 0:
        sum = sum + i
    i = i + 2
print(sum)
```

i takes 0, 2, 4, 6, 8; of these 0, 4 and 8 are divisible by 4, so the output is **12**.

(v)

```python
for x in range(1, 4):
    for y in range(2, 5):
        if x * y > 10:
            break
        print(x * y)
```

Output (one per line): `2 3 4 4 6 8 6 9`. For x = 3, y = 4 gives 12 > 10, so the inner loop breaks.

(vi)

```python
var = 7
while var > 0:
    print('Current variable value: ', var)
    var = var - 1
    if var == 3:
        break
    else:
        if var == 6:
            var = var - 1
            continue
        print("Good bye!")
```

Output:

```
Current variable value:  7
Current variable value:  5
Good bye!
Current variable value:  4
```

Trace: 7 printed, var becomes 6, then 5 and `continue`; 5 printed, var becomes 4, "Good bye!"; 4 printed, var becomes 3, `break`.

**Q15. (Ch 6, Programming exercise 4) Check whether a year is a leap year.**

A year is a leap year if it is divisible by 4 but not by 100, or if it is divisible by 400.

```python
year = int(input("Enter a year: "))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(year, "is a leap year")
else:
    print(year, "is not a leap year")
```

Runs with 2024, 1900 and 2000:

```
Enter a year: 2024
2024 is a leap year
Enter a year: 1900
1900 is not a leap year
Enter a year: 2000
2000 is a leap year
```

**Q16. (Ch 6, Programming exercise 5) Generate the sequence −5, 10, −15, 20, −25, ... up to n terms.**

```python
n = int(input("How many terms? "))
for i in range(1, n + 1):
    term = 5 * i
    if i % 2 == 1:          # odd position -> negative
        term = -term
    print(term, end=' ')
print()
```

Sample run:

```
How many terms? 6
-5 10 -15 20 -25 30 
```

**Q17. (Ch 6, Programming exercises 7 and 8) Find the sum of the digits of an integer and check whether it is a palindrome.**

```python
num = int(input("Enter a positive integer: "))
temp = num
total = 0
reverse = 0
while temp > 0:
    digit = temp % 10          # last digit
    total = total + digit
    reverse = reverse * 10 + digit
    temp = temp // 10          # drop the last digit
print("Sum of digits =", total)
if reverse == num:
    print(num, "is a palindrome")
else:
    print(num, "is not a palindrome")
```

Two runs:

```
Enter a positive integer: 12321
Sum of digits = 9
12321 is a palindrome
Enter a positive integer: 4072
Sum of digits = 13
4072 is not a palindrome
```

**Q18. (Ch 8, Q1) Given `mySubject = "Computer Science"`, find the output.**

| Statement | Output |
|---|---|
| `print(mySubject[0:len(mySubject)])` | `Computer Science` |
| `print(mySubject[-7:-1])` | `Scienc` |
| `print(mySubject[::2])` | `Cmue cec` |
| `print(mySubject[len(mySubject)-1])` | `e` |
| `print(2*mySubject)` | `Computer ScienceComputer Science` |
| `print(mySubject[::-2])` | `eniSrtpo` |
| `print(mySubject[:3] + mySubject[3:])` | `Computer Science` |
| `print(mySubject.swapcase())` | `cOMPUTER sCIENCE` |
| `print(mySubject.startswith('Comp'))` | `True` |
| `print(mySubject.isalpha())` | `False` (the space is not a letter) |

**Q19. (Ch 8, Q2) Given `myAddress = "WZ-1,New Ganga Nagar,New Delhi"`, find the output.**

| Statement | Output |
|---|---|
| `print(myAddress.lower())` | `wz-1,new ganga nagar,new delhi` |
| `print(myAddress.upper())` | `WZ-1,NEW GANGA NAGAR,NEW DELHI` |
| `print(myAddress.count('New'))` | `2` |
| `print(myAddress.find('New'))` | `5` |
| `print(myAddress.rfind('New'))` | `21` |
| `print(myAddress.split(','))` | `['WZ-1', 'New Ganga Nagar', 'New Delhi']` |
| `print(myAddress.split(' '))` | `['WZ-1,New', 'Ganga', 'Nagar,New', 'Delhi']` |
| `print(myAddress.replace('New','Old'))` | `WZ-1,Old Ganga Nagar,Old Delhi` |
| `print(myAddress.partition(','))` | `('WZ-1', ',', 'New Ganga Nagar,New Delhi')` |
| `print(myAddress.index('Agra'))` | `ValueError: substring not found` |

**Q20. (Ch 8, Programming problem 1) Read a line of text and count the total characters, alphabets, digits, special symbols and words.**

```python
text = input("Enter a line of text: ")
alphabets = digits = special = 0
for ch in text:
    if ch.isalpha():
        alphabets += 1
    elif ch.isdigit():
        digits += 1
    elif ch != ' ':
        special += 1          # not a letter, digit or space
words = len(text.split())
print("Total characters :", len(text))
print("Alphabets        :", alphabets)
print("Digits           :", digits)
print("Special symbols  :", special)
print("Words            :", words)
```

Sample run:

```
Enter a line of text: Class 12-A has 40 students!
Total characters : 27
Alphabets        : 17
Digits           : 4
Special symbols  : 2
Words            : 5
```

**Q21. (Ch 8, Programming problem 3) Write `deleteChar()` that takes a string and a character and returns the string with every occurrence of that character removed.**

```python
def deleteChar(text, ch):
    result = ''
    for c in text:
        if c != ch:
            result = result + c   # keep every other character
    return result

s = input("Enter a string: ")
c = input("Character to delete: ")
print("New string:", deleteChar(s, c))
```

Sample run:

```
Enter a string: banana bread
Character to delete: a
New string: bnn bred
```

**Q22. (Ch 8, Programming problem 5) Write a function that replaces each blank in a sentence with a hyphen.**

```python
def addHyphen(sentence):
    new = ''
    for ch in sentence:
        if ch == ' ':
            new += '-'
        else:
            new += ch
    return new

print(addHyphen("Python is easy to learn"))
print("Python is easy to learn".replace(' ', '-'))   # same job with a method
```

Output:

```
Python-is-easy-to-learn
Python-is-easy-to-learn
```

**Q23. (Ch 9, Q1) Write the output.**

- (i) `list1 = [12,32,65,26,80,10]; list1.sort(); print(list1)` → `[10, 12, 26, 32, 65, 80]`
- (ii) `list1 = [12,32,65,26,80,10]; sorted(list1); print(list1)` → `[12, 32, 65, 26, 80, 10]`. sorted() returned a new list that was thrown away, so list1 is unchanged.
- (iii) `list1 = [1,2,3,4,5,6,7,8,9,10]`: `list1[::-2]` → `[10, 8, 6, 4, 2]`; `list1[:3] + list1[3:]` → `[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]`
- (iv) `list1 = [1,2,3,4,5]; list1[len(list1)-1]` → `5`

**Q24. (Ch 9, Q2 and Q5) Starting with `myList = [10,20,30,40]`, give the list after (i) `myList.append([50,60])` (ii) `myList.extend([80,90])`. Explain the difference between append() and extend().**

- (i) `[10, 20, 30, 40, [50, 60]]`
- (ii) (applied after i) `[10, 20, 30, 40, [50, 60], 80, 90]`

`append()` adds its argument as **one** element, so a list becomes a nested list and the length grows by 1. `extend()` takes a sequence and adds **each** of its elements separately, so the length grows by the length of that sequence.

**Q25. (Ch 9, Q3 and Q4) Outputs with `myList = [1,2,3,4,5,6,7,8,9,10]` (fresh each time).**

```python
for i in range(0, len(myList)):
    if i % 2 == 0:
        print(myList[i])
```

prints the items at even indices: `1 3 5 7 9`, one per line.

- `del myList[3:]` → `[1, 2, 3]`
- `del myList[:5]` → `[6, 7, 8, 9, 10]`
- `del myList[::2]` → `[2, 4, 6, 8, 10]` (items at indices 0, 2, 4, 6, 8 are deleted)

**Q26. (Ch 9, Q6) With `list1 = [6,7,8,9]`, what is the difference between `list1 * 2`, `list1 *= 2` and `list1 = list1 * 2`?**

- `list1 * 2` creates a new list `[6, 7, 8, 9, 6, 7, 8, 9]` but does not store it; list1 is unchanged.
- `list1 *= 2` changes **the same list object** in place; list1 becomes `[6, 7, 8, 9, 6, 7, 8, 9]` and its id() stays the same, so any other name for that list also sees the change.
- `list1 = list1 * 2` builds a **new** list and makes list1 refer to it; the value is the same, but the id() changes and another name still pointing at the old list sees `[6, 7, 8, 9]`.

```python
list1 = [6, 7, 8, 9]; a = list1
list1 *= 2
print(list1, a, a is list1)
list1 = [6, 7, 8, 9]; a = list1
list1 = list1 * 2
print(list1, a, a is list1)
```

Output:

```
[6, 7, 8, 9, 6, 7, 8, 9] [6, 7, 8, 9, 6, 7, 8, 9] True
[6, 7, 8, 9, 6, 7, 8, 9] [6, 7, 8, 9] False
```

**Q27. (Ch 9, Q7) `stRecord = ['Raman', 'A-36', [56, 98, 99, 72, 69], 78.8]`. Write statements to get (a) the percentage (b) marks in the fifth subject (c) maximum marks (d) roll number (e) change the name to 'Raghav'.**

- (a) `stRecord[3]` → `78.8`
- (b) `stRecord[2][4]` → `69`
- (c) `max(stRecord[2])` → `99`
- (d) `stRecord[1]` → `'A-36'`
- (e) `stRecord[0] = 'Raghav'` → `['Raghav', 'A-36', [56, 98, 99, 72, 69], 78.8]`

**Q28. (Ch 9, Programming problems 3, 4 and 6) Find the largest and second largest element of a list, and remove duplicates.**

```python
nums = eval(input("Enter a list of numbers: "))
largest = second = None
for n in nums:
    if largest is None or n > largest:
        second = largest        # old largest moves down
        largest = n
    elif n != largest and (second is None or n > second):
        second = n
print("Largest:", largest)
print("Second largest:", second)

data = [3, 5, 3, 8, 5, 1, 8, 9]
unique = []
for x in data:
    if x not in unique:         # keep the first occurrence only
        unique.append(x)
print("Without duplicates:", unique)
```

Sample run:

```
Enter a list of numbers: [45, 12, 89, 67, 89, 30]
Largest: 89
Second largest: 67
Without duplicates: [3, 5, 8, 1, 9]
```

(`eval()` turns the typed text `[45, 12, ...]` into a real list.)

**Q29. (Ch 10, Q1 and Q2) Find the output.** `tuple1 = (23,1,45,67,45,9,55,45)`, `tuple2 = (100,200)` and the dictionary `stateCapital = {"AndhraPradesh":"Hyderabad", "Bihar":"Patna", "Maharashtra":"Mumbai", "Rajasthan":"Jaipur"}`.

| Statement | Output |
|---|---|
| `print(tuple1.index(45))` | `2` |
| `print(tuple1.count(45))` | `3` |
| `print(tuple1 + tuple2)` | `(23, 1, 45, 67, 45, 9, 55, 45, 100, 200)` |
| `print(len(tuple2))` | `2` |
| `print(max(tuple1))`, `print(min(tuple1))` | `67`, `1` |
| `print(sum(tuple2))` | `300` |
| `print(sorted(tuple1))` | `[1, 9, 23, 45, 45, 45, 55, 67]` |
| `print(tuple1)` | `(23, 1, 45, 67, 45, 9, 55, 45)` (unchanged) |
| `print(stateCapital.get("Bihar"))` | `Patna` |
| `print(stateCapital.keys())` | `dict_keys(['AndhraPradesh', 'Bihar', 'Maharashtra', 'Rajasthan'])` |
| `print(stateCapital.values())` | `dict_values(['Hyderabad', 'Patna', 'Mumbai', 'Jaipur'])` |
| `print(stateCapital.items())` | `dict_items([('AndhraPradesh', 'Hyderabad'), ('Bihar', 'Patna'), ('Maharashtra', 'Mumbai'), ('Rajasthan', 'Jaipur')])` |
| `print(len(stateCapital))` | `4` |
| `print("Maharashtra" in stateCapital)` | `True` |
| `print(stateCapital.get("Assam"))` | `None` |
| `del stateCapital["Rajasthan"]; print(stateCapital)` | `{'AndhraPradesh': 'Hyderabad', 'Bihar': 'Patna', 'Maharashtra': 'Mumbai'}` |

**Q30. (Ch 10, Q3, Q5, Q7 and Q8) Short answers on tuples.**

- **Why are lists and tuples called ordered?** Their items keep the position in which they were stored, and each position has a fixed index. `(1, 2) == (2, 1)` is False because order matters, and `t[0]` always gives the same item.
- **Advantages of tuples over lists:** they cannot be changed by mistake, so they are safe for fixed data; they use less memory and are slightly faster to process; a tuple of immutable items can be a dictionary key, a list never can.
- **Prove that a variable is rebuilt when an immutable type is changed:** run `t = (5, 6)`, print `id(t)`, then `t = t + (7,)` and print `id(t)` again; the ids differ (on one run they were 139995299708352 and then 139995299702528), showing that a new tuple was created and t now refers to it.
- **Statement 1: `tuple1 = (5)`, statement 2: `len(tuple1)` gives a TypeError. Why?** Without a comma, `(5)` is just the integer 5 in brackets, so tuple1 is an int, and `len()` cannot be applied to an int: `TypeError: object of type 'int' has no len()`. Correct it with a trailing comma: `tuple1 = (5,)`, after which `len(tuple1)` is 1.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** Predict the output and explain the role of identity: `a = [1, 2, 3]`, `b = a`, `b += [4]`, `c = a + [5]`, then `print(a, b, c, a is b, a is c)`.

::: solve
Step: `b = a` does not copy the list; a and b are two names for one list object.
Step: `b += [4]` extends that same list in place, so through either name the list is now [1, 2, 3, 4].
Step: `c = a + [5]` uses the + operator, which always builds a brand-new list [1, 2, 3, 4, 5]; a is untouched.
Step: `a is b` compares identity, giving True; `a is c` gives False because c is a different object.
Answer: The output is `[1, 2, 3, 4] [1, 2, 3, 4] [1, 2, 3, 4, 5] True False`. Assigning b = a only creates a second name (an alias) for the same list. Since lists are mutable, the augmented assignment b += [4] changes that one object in place, so the change is visible through a as well. The expression a + [5], however, creates a new list object and stores it in c. The `is` operator checks whether two names refer to the same object, so a is b is True while a is c is False even though their contents are related.
:::

**Q2.** A student wants to capitalise the first letter of `s = "python"` and writes `s[0] = 'P'`. Explain what happens, why, and give two correct ways to get "Python".

::: solve
Step: Strings are immutable: once created, their characters cannot be replaced in place.
Step: So item assignment on a string fails at runtime with TypeError: 'str' object does not support item assignment.
Step: Fix 1: build a new string with concatenation and slicing, `s = 'P' + s[1:]`.
Step: Fix 2: use a method that returns a new string, `s = s.capitalize()` (or `s.title()`), and store the result back in s.
Answer: The statement raises a runtime error, `TypeError: 'str' object does not support item assignment`, because str is an immutable type and no character of an existing string object can be changed. To obtain "Python" a new string must be made and the name s rebound to it. One way is `s = 'P' + s[1:]`, which joins 'P' with the slice 'ython'. Another is `s = s.capitalize()`; string methods never change the original, they return a new string, so the result must be assigned back. After either fix, id(s) is different from before.
:::

### Long answer question (5 marks)

**Q3.** Write a program that inputs the names and marks of n students into a dictionary (name as key), then displays the students who scored above 75, the topper with marks, the names in alphabetical order and the class average. Explain which dictionary features your program uses.

::: solve
Step: Read n, then loop n times; read each name and marks and store them with `result[name] = marks`, which adds a new key-value pair.
Step: Traverse with `for name, marks in result.items():` and print those with marks above 75.
Step: Find the topper by looping over the keys, remembering the largest value seen and its key.
Step: Use sorted(result) for names in alphabetical order, since sorting a dictionary sorts its keys.
Step: Average = sum(result.values()) / len(result), rounded to 2 decimal places.
Answer: Program: `n = int(input("Number of students: "))`, `result = {}`, then `for i in range(n):` read `name = input("Name: ")` and `marks = float(input("Marks: "))` and store `result[name] = marks`. Next, `for name, marks in result.items(): if marks > 75: print(name, marks)`. For the topper set `topper = ''` and `best = -1`, then `for name in result: if result[name] > best: best = result[name]; topper = name`, and print both. Finally print `sorted(result)` and `round(sum(result.values()) / len(result), 2)`.
Answer: With the input Asha 82, Ravi 67, Meena 91 and Tarun 76, the program printed Asha 82.0, Meena 91.0 and Tarun 76.0 as scoring above 75, then "Topper: Meena 91.0", then the names ['Asha', 'Meena', 'Ravi', 'Tarun'] and the class average 79.0. Marks are floats because they were converted with float().
Answer: Dictionary features used: an empty dictionary is created with {}; assigning to a new key adds an item; items() gives (key, value) pairs that can be unpacked in the for loop; looping over a dictionary directly gives its keys; values() gives the marks for sum(); len() counts the pairs; sorted() on a dictionary returns a list of its keys in order. Names act as keys, so they must be unique; a repeated name would overwrite the earlier marks, which is a limitation worth noting.
:::

## Practice questions

1. (1 mark) Which of these is not a valid identifier: `_total`, `2ndTerm`, `total_2`, `Total`?
2. (1 mark) What is the output of `print(2 ** 3 ** 2)`?
3. (1 mark) What is the type of `(5,)` and of `(5)`?
4. (2 marks) Find the output: `s = 'Board Exam'` then `print(s[-4:], s[::3])`.
5. (2 marks) Differentiate between `pop()` and `remove()` of a list, with an example.
6. (2 marks) Find the output: `d = {'x': 1}`, `d.setdefault('y', 2)`, `d.setdefault('x', 9)`, `d.update({'x': 5})`, `print(d)`.
7. (3 marks) Find the output: `x = 'Kendriya'` then `print(x.upper()[::-2], x.find('d'), x.count('a'), x.replace('a', 'A', 1))`.
8. (3 marks) Rewrite using a while loop: `for i in range(10, 0, -2): print(i, end=' ')`.
9. (3 marks) Find the final list: `L = [5, 10, 15, 20]`, `L.insert(1, 7)`, `L.pop()`, `L.extend([1, 2])`, `L.remove(10)`, `print(L)`.
10. (4 marks, case-based) A stationery shop stores `stock = {'Pen': (10, 50), 'Pencil': (5, 100), 'Eraser': (3, 0)}`, where each value is (price, quantity). Write statements to (a) print the price of a Pencil (b) print the items that are out of stock (c) find the total value of the stock (d) add 'Sharpener' with price 8 and quantity 20.
11. (5 marks) Write a program that inputs a sentence and displays the number of words, the longest word, the sentence in title case and the words in sorted order.

### Answers

1. `2ndTerm`, because an identifier cannot begin with a digit.
2. `512`. `**` is evaluated right to left: 3 ** 2 = 9, then 2 ** 9 = 512.
3. `(5,)` is a `tuple`; `(5)` is an `int`, since the comma, not the bracket, makes a tuple.
4. `Exam BrEm`. `s[-4:]` is the last four characters; `s[::3]` takes indices 0, 3, 6, 9: B, r, E, m.
5. `remove(x)` deletes the first occurrence of the **value** x and returns None, raising ValueError if x is absent. `pop(i)` deletes the item at **index** i (the last item by default) and returns it. For `L = [10, 20, 30]`, `L.remove(20)` leaves `[10, 30]`; `L.pop(0)` then returns 10 and leaves `[30]`.
6. `{'x': 5, 'y': 2}`. setdefault adds 'y' because it is missing, does nothing for the existing 'x', and update then changes 'x' to 5.
7. `AIDE 3 1 KendriyA`. Upper case is 'KENDRIYA'; stepping back by 2 from the end gives A, I, D, E. 'd' is at index 3; 'a' occurs once; replace changes only the first 'a'.
8. 
```python
i = 10
while i > 0:
    print(i, end=' ')
    i -= 2
```
Output: `10 8 6 4 2`.
9. `[5, 7, 15, 1, 2]`. After insert: [5, 7, 10, 15, 20]; pop removes 20; extend gives [5, 7, 10, 15, 1, 2]; remove deletes 10.
10. 
```python
stock = {'Pen': (10, 50), 'Pencil': (5, 100), 'Eraser': (3, 0)}
print(stock['Pencil'][0])                     # (a) 5
for item, (price, qty) in stock.items():      # (b)
    if qty == 0:
        print(item, "is out of stock")
total = 0                                     # (c)
for price, qty in stock.values():
    total += price * qty
print("Stock value:", total)
stock['Sharpener'] = (8, 20)                  # (d)
print(stock)
```
Output:
```
5
Eraser is out of stock
Stock value: 1000
{'Pen': (10, 50), 'Pencil': (5, 100), 'Eraser': (3, 0), 'Sharpener': (8, 20)}
```
11. 
```python
text = input("Enter a sentence: ")
words = text.split()
print("Number of words:", len(words))
longest = ''
for w in words:
    if len(w) > len(longest):      # keeps the first longest word
        longest = w
print("Longest word:", longest)
print("Title case:", text.title())
print("Sorted words:", sorted(words))
```
Sample run:
```
Enter a sentence: python makes coding fun and simple
Number of words: 6
Longest word: python
Title case: Python Makes Coding Fun And Simple
Sorted words: ['and', 'coding', 'fun', 'makes', 'python', 'simple']
```
