---
title: Exception Handling in Python
chapter: 3
summary: Syntax errors versus exceptions, Python's built-in exceptions, raising them with raise and assert, and handling them with try, except, else and finally.
---
## Chapter coverage

- ✅ 1.1 Introduction · three kinds of errors (syntax, runtime, logical)
- ✅ 1.2 Syntax Errors · shell mode and script mode, how Python reports them
- ✅ 1.3 Exceptions · runtime errors, the exception object, why a program stops
- ✅ 1.4 Built-in Exceptions · all 12 exceptions in NCERT Table 1.1, each with a real example and traceback, how to read a traceback
- ✅ 1.5 Raising Exceptions · 1.5.1 the raise statement · 1.5.2 the assert statement (Program 1-1)
- ✅ 1.6 Handling Exceptions · 1.6.1 need · 1.6.2 process (exception object, throwing, call stack, catching) · 1.6.3 catching exceptions with try...except, multiple except clauses, except without an exception name (Programs 1-2 to 1-4) · 1.6.4 try...except...else (Program 1-5)
- ✅ 1.7 Finally Clause · Program 1-6 · 1.7.1 recovering and continuing with finally (Program 1-7)
- ✅ CBSE syllabus addition · the complete try-except-finally statement: rules, order, four flow cases, `except ... as`, tuples of exceptions, finally with files and with return
- ✅ NCERT exercise solutions (all 9 questions)

> **CBSE 2026-27:** This chapter belongs to Unit 1, Computational Thinking and Programming-2 (40 marks). The syllabus lists "Exception Handling: Introduction, handling exceptions using try-except-finally blocks". Expect 1-mark questions on the name of an exception or the block that always runs, 2–3 mark questions on the difference between a syntax error and an exception or on finding the output of a try...except...finally program, and exception handling inside longer file-handling programs (for example, catching `EOFError` while reading a binary file with pickle).

## 1.1 Introduction

Even a carefully written program can go wrong. When it does, the cause is almost always one of three kinds of error.

| Kind of error | When it is found | Example | What happens |
|---|---|---|---|
| Syntax error | Before the program starts running (while Python reads the code) | `if marks > 33 print("Pass")` (colon missing) | Python refuses to run the program at all |
| Runtime error (exception) | While the program is running | `50 / 0`, `int("abc")`, opening a file that does not exist | The program stops at that line unless the error is handled |
| Logical error | Never reported by Python; found by testing | `avg = a + b / 2` instead of `(a + b) / 2` | The program runs but gives a wrong answer |

A logical error is the hardest to find, because Python sees nothing wrong. For marks 40 and 60, `40 + 60 / 2` gives `70.0` instead of the correct average `50.0`. Only careful testing with known answers reveals it.

This chapter is about the first two kinds. Python has a uniform way of dealing with them: whenever something goes wrong, it creates an **exception**. Python raises exceptions automatically, the programmer can raise them on purpose, and, most importantly, the programmer can write code that **handles** an exception so that the program does not crash. That last idea, exception handling, is what keeps real software (a banking app, a railway reservation site, an exam portal) running even when a user types something unexpected.

## 1.2 Syntax Errors

A **syntax error** happens when a statement breaks the grammar rules of Python: a missing colon, a bracket that is never closed, a misspelt keyword, wrong indentation. Syntax errors are also called **parsing errors**, because they are detected while Python is parsing (reading and analysing) the code, before a single statement is executed.

When Python meets a syntax error, it shows the name of the error, the line number and a small marker (`^`) pointing near the place where it got confused. The programmer must correct the code and run it again; a program with a syntax error never runs.

### Syntax error in shell (interactive) mode

In the Python shell, each statement is checked as soon as you press Enter. Here a bracket is left open and the next line is not a valid continuation:

```
>>> print("Hello"
... if marks > 33 print("Pass")
  File "<stdin>", line 1
    print("Hello"
          ^^^^^^^
SyntaxError: expected 'else' after 'if' expression
```

Notice that the message is not perfectly "about" the real mistake: Python tried to read the second line as part of the first one, because the `(` was still open. The lesson: look at the line shown, **and the line just before it**.

### Syntax error in script mode

In script mode (a `.py` file run from IDLE or the terminal), the whole file is checked first. If any line has a syntax error, **no line runs**, not even the correct ones above it. IDLE shows the message in a small dialog box and highlights the place in red; the terminal prints it as text.

```python
# syn1.py
print("Welcome to the exam portal")
print("Hello"
```

Output when the file is run:

```
  File "syn1.py", line 2
    print("Hello"
         ^
SyntaxError: '(' was never closed
```

"Welcome to the exam portal" is never printed, which proves that the error was caught before execution began.

A second file with a missing colon:

```python
# syn2.py
marks = 45
if marks > 33 print("Pass")
```

```
  File "syn2.py", line 2
    if marks > 33 print("Pass")
                  ^^^^^
SyntaxError: invalid syntax
```

(In every script output in these notes, Python actually prints the full path of your file, such as `C:\Users\...\syn2.py`. Only the file name is shown here to save space.)

### Common syntax errors in board programs

- Missing `:` after `if`, `elif`, `else`, `for`, `while`, `def`, `try`, `except`, `finally`.
- Unclosed brackets or quotes.
- Using `=` instead of `==` in a condition (`if x = 5:`).
- Using a keyword as a variable name (`class = 12`).
- Wrong indentation (this gives `IndentationError`, which is a special kind of `SyntaxError`).

## 1.3 Exceptions

A program can be perfectly correct in grammar and still fail while running. Dividing by zero, converting the text `"abc"` into an integer, opening a file that is not on the disk, using an index that is past the end of a list: none of these can be noticed while the code is being read, because they depend on the data at run time. Such run-time errors are called **exceptions**.

In Python, an **exception is an object** that represents an error. When something goes wrong at run time, Python:

1. stops the normal execution at the faulty statement,
2. creates an exception object that stores the type of error (for example `ZeroDivisionError`), a message and the location (file name and line number),
3. looks for code that can handle this exception (Section 1.6),
4. if no such code exists, prints a **traceback** and terminates the program.

Because the error is now an object with a type, the programmer can decide in advance: "if a `ValueError` happens here, do this; if a `ZeroDivisionError` happens, do that". This is the heart of exception handling.

**Is a syntax error an exception?** Yes. When Python finds a syntax error it too raises an exception object of class `SyntaxError`. So every syntax error is an exception, but most exceptions (division by zero, wrong index, missing file) are not syntax errors; they happen in code that is grammatically correct. A syntax error, however, cannot be handled by a `try` block in the same program, because the program never starts running.

An exception that is not handled is said to be **unhandled** or **uncaught**, and it ends the program abnormally. The programmer's job is to anticipate likely exceptions and handle them, so that the user sees a helpful message instead of a crash.

## 1.4 Built-in Exceptions

Python comes with a large set of ready-made exception classes for errors that occur commonly. These are called **built-in exceptions**. When one of these situations arises, Python automatically raises the matching exception and shows its name together with a message. Programmers can also define their own exceptions (user-defined exceptions), but the built-in ones cover almost every situation at school level.

NCERT Table 1.1 lists twelve of them:

| S.No | Built-in exception | Raised when |
|---|---|---|
| 1 | `SyntaxError` | The code breaks the grammar (syntax) of Python |
| 2 | `ValueError` | A function receives an argument of the right type but an unacceptable value, e.g. `int("abc")`, `math.sqrt(-4)` |
| 3 | `IOError` | An input/output operation fails, e.g. a file to be opened cannot be found (in Python 3 `IOError` is another name for `OSError`; a missing file actually shows `FileNotFoundError`, a sub-type of it) |
| 4 | `KeyboardInterrupt` | The user interrupts the running program, usually by pressing Ctrl+C |
| 5 | `ImportError` | An `import` fails: the module cannot be found (shown as `ModuleNotFoundError`, a sub-type) or a name cannot be imported from it |
| 6 | `EOFError` | `input()` reaches the end of the input (end-of-file) without reading any data |
| 7 | `ZeroDivisionError` | The second operand of `/`, `//` or `%` is zero |
| 8 | `IndexError` | A sequence index is out of range |
| 9 | `NameError` | A local or global name (variable, function) is used before it is defined |
| 10 | `IndentationError` | The indentation of a statement is wrong (a sub-type of `SyntaxError`) |
| 11 | `TypeError` | An operation or function is applied to a value of the wrong type, or a function gets the wrong number of arguments |
| 12 | `OverflowError` | The result of a numeric calculation is too large to be represented |

### How to read a traceback

When an exception is not handled, Python prints a **traceback**. Take this one:

```
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    10/0
    ~~^~
ZeroDivisionError: division by zero
```

- `Traceback (most recent call last):` means the list of calls that follows ends with the call that failed.
- `File "<stdin>", line 1, in <module>` gives the file (`<stdin>` means typed in the shell), the line number and the function in which the error happened (`<module>` means the main program, not inside any function).
- The next line repeats the faulty statement; the `~` and `^` marks underline the part that failed (Python 3.11 and later).
- The **last line** is the most important: the exception's name, a colon, and a message.

All the shell examples below were produced with Python 3.13. Older versions print the same exception name and almost the same message, but may not show the `~~^~` markers or the "Did you mean" hint.

### SyntaxError

Already seen in Section 1.2. One more point: `SyntaxError` is the only exception in the table that is raised before the program runs.

### ValueError

The type of the argument is right (a string is a perfectly good argument for `int()`), but its value cannot be used.

```
>>> int("abc")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    int("abc")
    ~~~^^^^^^^
ValueError: invalid literal for int() with base 10: 'abc'
```

This is the exception you will meet most often, because `int(input(...))` raises it whenever the user types something that is not a whole number (`"12.5"`, `"twelve"`, an empty line).

### IOError

Opening a file in read mode when it does not exist is the classic input/output failure.

```
>>> open("marks.txt")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    open("marks.txt")
    ~~~~^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'marks.txt'
>>> IOError is OSError
True
```

In Python 3, `IOError` and `OSError` are the same class, and `FileNotFoundError` is one of its sub-types. So `except IOError:` (as written in NCERT) still catches a missing file, as this tested program shows:

```python
try:
    f = open("marks.txt", "r")
except IOError:
    print("Could not open marks.txt - check the file name")
```

Output:

```
Could not open marks.txt - check the file name
```

### KeyboardInterrupt

Raised when the user presses the interrupt key (Ctrl+C) while the program is running, for example to stop an endless loop:

```python
# kbd.py
count = 0
while True:
    count = count + 1
```

Output after pressing Ctrl+C:

```
^CTraceback (most recent call last):
  File "kbd.py", line 2, in <module>
    while True:
          ^^^^
KeyboardInterrupt
```

The same happens if Ctrl+C is pressed while `input()` is waiting for the user. `KeyboardInterrupt` has no message. Interestingly it is not a sub-class of `Exception` (`issubclass(KeyboardInterrupt, Exception)` gives `False`), so `except Exception:` does not catch it, but a bare `except:` does.

### ImportError

Raised when an `import` statement fails.

```
>>> from math import squareroot
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    from math import squareroot
ImportError: cannot import name 'squareroot' from 'math' (unknown location)
>>> import maths
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    import maths
ModuleNotFoundError: No module named 'maths'
```

`ModuleNotFoundError` (a misspelt or uninstalled module) is a sub-type of `ImportError`, so `except ImportError:` catches both.

### EOFError

`input()` reads one line. If the input stream ends before any line arrives (the user presses Ctrl+D on Linux/macOS or Ctrl+Z then Enter on Windows, or a program's input is redirected from an empty file), `input()` raises `EOFError`.

```python
# eof1.py
name = input("Enter your name: ")
print("Hello", name)
```

Run with empty input:

```
Enter your name: Traceback (most recent call last):
  File "eof1.py", line 1, in <module>
    name = input("Enter your name: ")
EOFError: EOF when reading a line
```

The same name is used by `pickle.load()` when it reaches the end of a binary file. That is why CBSE binary-file programs read records in a loop inside `try ... except EOFError:` (you will use this in the File Handling chapter).

### ZeroDivisionError

```
>>> 10/0
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    10/0
    ~~^~
ZeroDivisionError: division by zero
```

`10 // 0` and `10 % 0` raise the same exception (with the messages `integer division or modulo by zero` and `integer modulo by zero` in Python 3.13).

### IndexError

```
>>> marks = [40, 50, 60]
>>> marks[3]
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    marks[3]
    ~~~~~^^^
IndexError: list index out of range
```

The list has three elements, so the valid indices are 0, 1, 2 (and -1, -2, -3). Index 3 is out of range. Strings and tuples raise the same exception (`string index out of range`, `tuple index out of range`). Note that `pop()` on an empty list also raises `IndexError` (`pop from empty list`); this matters in the Stack chapter.

### NameError

```
>>> print(var + 40)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    print(var + 40)
          ^^^
NameError: name 'var' is not defined. Did you mean: 'vars'?
```

`var` was never assigned a value. Typing mistakes in variable names (`Total` vs `total`) are the usual cause. The "Did you mean" hint is added by newer Python versions.

### IndentationError

Python uses indentation to mark blocks. Three common messages, each produced by a small file:

```python
# ind1.py : body of if not indented
marks = 45
if marks > 33:
print("Pass")
```

```
  File "ind1.py", line 3
    print("Pass")
    ^^^^^
IndentationError: expected an indented block after 'if' statement on line 2
```

```python
# ind2.py : indentation where no block starts
marks = 45
print("Marks:", marks)
    print("Checked")
```

```
  File "ind2.py", line 3
    print("Checked")
IndentationError: unexpected indent
```

```python
# ind3.py : the line goes back to a level that never existed
total = 0
for i in range(3):
    total = total + i
  print(total)
```

```
  File "ind3.py", line 4
    print(total)
                ^
IndentationError: unindent does not match any outer indentation level
```

`issubclass(IndentationError, SyntaxError)` is `True`: an indentation error is a particular kind of syntax error, so it too is detected before the program runs.

### TypeError

```
>>> 10 + '5'
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    10 + '5'
    ~~~^~~~~
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

An integer cannot be added to a string. Calling a function with the wrong number of arguments also raises `TypeError` (for example `math.sqrt(16, 2)` gives `TypeError: math.sqrt() takes exactly one argument (2 given)`).

**ValueError or TypeError?** Ask: "Is it the wrong kind of thing, or the right kind with a bad value?" `int([1, 2])` is the wrong kind (a list) → `TypeError`. `int("abc")` is the right kind (a string) with a bad value → `ValueError`.

### OverflowError

Python integers can grow as large as memory allows, so integer arithmetic does not overflow. Floating-point numbers have a limit (about 1.8 × 10³⁰⁸), and exceeding it in some operations raises `OverflowError`:

```
>>> import math
>>> math.exp(1000)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    math.exp(1000)
    ~~~~~~~~^^^^^^
OverflowError: math range error
>>> 2.0 ** 10000
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    2.0 ** 10000
    ~~~~^^~~~~~~
OverflowError: (34, 'Numerical result out of range')
```

### A few more built-in exceptions you will meet (beyond NCERT Table 1.1)

```
>>> student = {"name": "Riya", "marks": 91}
>>> student["grade"]
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    student["grade"]
    ~~~~~~~^^^^^^^^^
KeyError: 'grade'
>>> "cbse".push("x")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    "cbse".push("x")
    ^^^^^^^^^^^
AttributeError: 'str' object has no attribute 'push'
```

| Exception | Raised when |
|---|---|
| `KeyError` | A dictionary key that does not exist is looked up with `d[key]` |
| `AttributeError` | A method or attribute that the object does not have is used |
| `AssertionError` | The condition in an `assert` statement is false (Section 1.5.2) |
| `FileNotFoundError` | A file opened for reading does not exist (sub-type of `OSError`/`IOError`) |
| `ModuleNotFoundError` | The module named in `import` cannot be found (sub-type of `ImportError`) |

### Exceptions form a family

Exception classes are arranged in a hierarchy. A handler for a parent class also catches its children. The relationships useful at this level (all checked with `issubclass()` in Python 3.13):

| Child | Parent |
|---|---|
| `IndentationError` | `SyntaxError` |
| `ZeroDivisionError`, `OverflowError` | `ArithmeticError` |
| `FileNotFoundError` | `OSError` (same as `IOError`) |
| `ModuleNotFoundError` | `ImportError` |
| almost all of the above | `Exception` |
| `KeyboardInterrupt`, `Exception` | `BaseException` |

## 1.5 Raising Exceptions

So far Python raised the exceptions on its own. A program can also raise an exception deliberately when it detects a situation that should not be allowed, even if Python itself sees nothing wrong (a negative age, marks above 100, an empty name). Raising an exception is also called **throwing** an exception. Once an exception is raised, the normal flow stops at that point and control jumps to the exception handler, if there is one. Python gives two statements for this: `raise` and `assert`.

### 1.5.1 The raise Statement

Syntax:

```
raise exception-name[(optional argument)]
```

The exception name is a built-in (or user-defined) exception class. The optional argument is usually a string message, which is shown when the exception is displayed.

Raising the general `Exception` class with a custom message in the shell:

```
>>> raise Exception("OOPS : An Exception has occurred")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    raise Exception("OOPS : An Exception has occurred")
Exception: OOPS : An Exception has occurred
```

Raising a built-in exception from a program when a position is beyond the end of a list:

```python
# raise1.py : raising a built-in exception on purpose
scores = [40, 50, 60, 70]
position = 10
if position > len(scores):
    raise IndexError("position is beyond the end of the list")
print("NO EXECUTION")     # never reached when the exception is raised
```

Output:

```
Traceback (most recent call last):
  File "raise1.py", line 5, in <module>
    raise IndexError("position is beyond the end of the list")
IndexError: position is beyond the end of the list
```

"NO EXECUTION" is not printed: the statement after `raise` is skipped because the program stops (no handler exists). If you write just `raise IndexError` without brackets, the last line is only `IndexError` with no message.

A practical use: refusing invalid data that Python itself would happily accept.

```python
# raise2.py : reject an invalid age
age = int(input("Enter age of the student: "))
if age < 0:
    raise ValueError("age cannot be negative")
print("Age accepted:", age)
```

Two sample runs:

```
Enter age of the student: 15
Age accepted: 15
```

```
Enter age of the student: -4
Traceback (most recent call last):
  File "raise2.py", line 4, in <module>
    raise ValueError("age cannot be negative")
ValueError: age cannot be negative
```

Points to remember about `raise`:

- The exception named must be an exception class (or object); `raise "error"` with a plain string is itself a `TypeError`.
- The message should explain the problem to the user.
- A raised exception can be handled by `try...except` exactly like one raised by Python (see Exercise Q3).

### 1.5.2 The assert Statement

An **assertion** is a check that the programmer expects to be true at a certain point in the program. If it is true, nothing happens and execution continues. If it is false, Python raises `AssertionError`. Assertions are typically placed at the start of a function to check that its inputs are valid, or after a calculation to check that the result makes sense.

Syntax:

```
assert Expression[, arguments]
```

The optional argument (usually a message string) becomes the message of the `AssertionError`.

```
>>> x = 7
>>> assert x % 2 == 0, "x must be even"
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    assert x % 2 == 0, "x must be even"
           ^^^^^^^^^^
AssertionError: x must be even
>>> assert x > 0
>>>
```

The second assertion is true, so it does nothing.

#### Program 1-1: Use of the assert statement

```python
# Program 1-1: using the assert statement
def negative_check(number):
    # stop the function if number is negative
    assert number >= 0, "OOPS... Negative Number"
    print(number * number)

print(negative_check(100))
print(negative_check(-350))
```

Output:

```
10000
None
Traceback (most recent call last):
  File "p1_1.py", line 8, in <module>
    print(negative_check(-350))
          ~~~~~~~~~~~~~~^^^^^^
  File "p1_1.py", line 4, in negative_check
    assert number >= 0, "OOPS... Negative Number"
           ^^^^^^^^^^^
AssertionError: OOPS... Negative Number
```

Explanation:

- `negative_check(100)`: the assertion `100 >= 0` is true, so `10000` is printed. The function has no `return`, so it returns `None`, and the outer `print()` prints `None`.
- `negative_check(-350)`: the assertion is false, so `AssertionError` is raised with the given message. `print(number * number)` is never executed. The traceback shows two levels: the call in the main program (line 8) and the failing line inside the function (line 4).

**raise vs assert**

| `raise` | `assert` |
|---|---|
| Raises any exception you name | Always raises `AssertionError` |
| Needs an `if` to decide when to raise | The condition is part of the statement |
| Used for errors the program must always check (invalid user data) | Used mainly as a debugging check of conditions that "should never be false" |
| Always active | Skipped completely if Python is run with the `-O` (optimise) option |

## 1.6 Handling Exceptions

Every exception has to be dealt with somewhere, or the program stops. Writing extra code that detects the exception, shows a suitable message to the user and lets the program carry on (or end gracefully) is called **exception handling**.

### 1.6.1 Need for Exception Handling

Exception handling is useful (and in real software, essential) for these reasons:

- **Separate handling for each type of error.** Python classifies errors into named types. You can write one block for `ValueError`, another for `ZeroDivisionError`, and so on, and give the user a precise message for each.
- **Main logic stays clean.** The statements that might fail are written together in one block (`try`), and the recovery code is written separately (`except`). Earlier languages mixed error checks into every line; separating them makes programs easier to read and change.
- **Exact location is known.** When an error occurs, Python records where it happened, so the right handler can be chosen and, if needed, the location can be reported for debugging.
- **Works for every kind of exception.** The same mechanism handles built-in exceptions and exceptions that programmers define for their own applications.
- **The program does not crash.** Instead of an alarming traceback and lost data, the user gets a helpful message and a chance to try again; open files can be closed properly.

### 1.6.2 Process of Handling Exception

When an error occurs at run time, the following happens:

1. **Exception object.** Python creates an object containing information about the error: its type, the file name and the position in the program where it occurred.
2. **Throwing (raising) the exception.** This object is handed over to the Python runtime system. Throwing is just another word for raising.
3. **Searching the call stack.** The runtime now looks for a piece of code that can deal with this type of exception. Such code is called an **exception handler**. To search, it uses the **call stack**: the list of functions that have been called, in order, to reach the point where the error happened. The search starts in the function where the exception was raised. If no suitable handler is found there, the runtime moves to the function that called it, then to the caller of that function, and so on, in the reverse order of the calls.
4. **Catching the exception.** As soon as a suitable handler is found, it is executed. Executing a handler for a raised exception is called **catching** the exception. Execution then continues after that handler's try statement; the functions that were "passed through" are abandoned.
5. **No handler anywhere.** If the search reaches the main program and still finds no handler, the program terminates and Python prints the traceback.

![Call stack being searched for a handler: the exception is raised in average(), report() has no handler, and main() catches it](diagrams/c12-computer-science/ch03-call-stack-search.svg)

The following program shows the search in action. `main()` calls `report()`, which calls `average()`, where the division fails.

```python
# The runtime searches the call stack for a handler
def average(total, count):
    print("average() started")
    result = total / count          # exception is raised HERE
    print("average() finished")    # skipped
    return result

def report(total, count):
    print("report() started")
    avg = average(total, count)     # no handler in report()
    print("report() finished")      # skipped
    return avg

def main():
    try:
        print("Average =", report(450, 0))
    except ZeroDivisionError:
        print("main() caught it: number of students cannot be zero")
    print("main() continues normally")

main()
```

Output:

```
report() started
average() started
main() caught it: number of students cannot be zero
main() continues normally
```

The two "finished" lines never print: once the exception was thrown in `average()`, the rest of `average()` and `report()` was skipped, and control jumped straight to the handler in `main()`.

Now remove the handler:

```python
# Same chain of calls, but nobody handles the exception
def average(total, count):
    return total / count

def report(total, count):
    return average(total, count)

def main():
    print("Average =", report(450, 0))

main()
print("This line is never reached")
```

Output:

```
Traceback (most recent call last):
  File "stack2.py", line 11, in <module>
    main()
    ~~~~^^
  File "stack2.py", line 9, in main
    print("Average =", report(450, 0))
                       ~~~~~~^^^^^^^^
  File "stack2.py", line 6, in report
    return average(total, count)
  File "stack2.py", line 3, in average
    return total / count
           ~~~~~~^~~~~~~
ZeroDivisionError: division by zero
```

The traceback is a printout of the call stack at the moment of the error: main program → `main()` → `report()` → `average()`. This is why it says "most recent call last".

NCERT Figure 1.8 summarises the steps: an error occurs → an exception object is created → it is thrown to the runtime → the runtime searches the call stack for a handler → if found, the handler runs (exception caught) and the program continues; if not found, the program stops.

### 1.6.3 Catching Exceptions

An exception is **caught** when the code written to handle it runs. In Python this is done with the `try...except` statement.

- The **try block** contains the statements that might raise an exception (the "suspicious" code).
- Each **except block** contains the code to run if a particular exception occurs in the try block.

Syntax:

```
try:
    [ statements that may raise an exception ]
except [exception-name]:
    [ code to run if that exception is raised ]
```

How it works:

1. The statements in the try block are executed one by one.
2. If none raises an exception, all except blocks are skipped, and execution continues after the whole try...except statement.
3. If a statement raises an exception, the remaining statements of the try block are **skipped** immediately. Python checks the except clauses from top to bottom; the first one whose name matches the exception (or a parent of it) is executed. Then execution continues after the whole try...except statement.
4. If no except clause matches, the exception is passed on (up the call stack). If nobody handles it, the program stops with a traceback.

#### Program 1-2: Using try...except block

```python
# Program 1-2: a single try...except block
print("Practising the try block")
try:
    numerator = 50
    denom = int(input("Enter the denominator: "))
    quotient = numerator / denom
    print("Division performed successfully")
except ZeroDivisionError:
    print("Denominator as ZERO.... not allowed")
print("OUTSIDE try..except block")
```

Sample run 1 (valid input):

```
Practising the try block
Enter the denominator: 5
Division performed successfully
OUTSIDE try..except block
```

Sample run 2 (zero):

```
Practising the try block
Enter the denominator: 0
Denominator as ZERO.... not allowed
OUTSIDE try..except block
```

In run 2, `numerator / denom` raised `ZeroDivisionError`, so "Division performed successfully" was skipped and the except block ran. The program did not crash: the last line still printed.

Sample run 3 (text instead of a number):

```
Practising the try block
Enter the denominator: abc
Traceback (most recent call last):
  File "p1_2.py", line 5, in <module>
    denom = int(input("Enter the denominator: "))
ValueError: invalid literal for int() with base 10: 'abc'
```

The only handler is for `ZeroDivisionError`; it does not match a `ValueError`, so the exception is unhandled and the program stops. This leads to the next idea.

#### Multiple except clauses

A single try block can be followed by several except clauses, one for each kind of exception you expect. Only one of them runs: the first that matches.

#### Program 1-3: Use of multiple except clauses

```python
# Program 1-3: one try block with two except clauses
print("Handling multiple exceptions")
try:
    numerator = 50
    denom = int(input("Enter the denominator: "))
    print(numerator / denom)
    print("Division performed successfully")
except ZeroDivisionError:
    print("Denominator as ZERO is not allowed")
except ValueError:
    print("Only INTEGERS should be entered")
```

Outputs for three inputs:

```
Handling multiple exceptions
Enter the denominator: 5
10.0
Division performed successfully
```

```
Handling multiple exceptions
Enter the denominator: 0
Denominator as ZERO is not allowed
```

```
Handling multiple exceptions
Enter the denominator: abc
Only INTEGERS should be entered
```

#### except without specifying an exception

Sometimes you cannot predict every exception. An `except:` clause with no exception name catches **any** exception that the earlier clauses did not catch. Rules:

- It must be the **last** except clause. Putting it earlier is a syntax error (shown below).
- Use it as a safety net, after the specific clauses. Because it hides the type of error, it should not replace specific handlers.

#### Program 1-4: Use of except without specifying an exception

```python
# Program 1-4: except clause without naming an exception (catch-all)
print("Handling exceptions without naming them")
try:
    numerator = 50
    denom = int(input("Enter the denominator: "))
    quotient = numerator / denom
    print("Division performed successfully")
except ValueError:
    print("Only INTEGERS should be entered")
except:
    print("OOPS.....SOME EXCEPTION RAISED")
```

Outputs:

```
Handling exceptions without naming them
Enter the denominator: 5
Division performed successfully
```

```
Handling exceptions without naming them
Enter the denominator: 0
OOPS.....SOME EXCEPTION RAISED
```

```
Handling exceptions without naming them
Enter the denominator: abc
Only INTEGERS should be entered
```

With input 0, `ZeroDivisionError` does not match `ValueError`, so the general `except:` caught it.

What happens if the catch-all is not last?

```python
try:
    n = int(input("Enter n: "))
except:
    print("Some error")
except ValueError:
    print("Not a number")
```

```
  File "td2.py", line 3
    except:
    ^^^^^^^
SyntaxError: default 'except:' must be last
```

#### One except clause for several exceptions, and `except ... as` (CBSE syllabus addition)

Two useful forms that appear in board papers and sample papers:

- `except (ValueError, ZeroDivisionError):` handles any exception listed in the tuple with the same code.
- `except ValueError as err:` stores the exception object in the variable `err`, so its message can be printed. `type(err).__name__` gives its class name.

```python
# One except clause for several exceptions, and 'as' to see the message
values = ["12", "0", "seven"]
for v in values:
    try:
        n = int(v)
        print(v, "->", 100 / n)
    except (ValueError, ZeroDivisionError) as err:
        print(v, "-> problem:", type(err).__name__, "-", err)
```

Output:

```
12 -> 8.333333333333334
0 -> problem: ZeroDivisionError - division by zero
seven -> problem: ValueError - invalid literal for int() with base 10: 'seven'
```

Notice that the loop continued after each exception: the try statement is inside the loop, so one bad value does not stop the processing of the others.

### 1.6.4 try...except...else Clause

An optional `else` clause may follow the last except clause. Its block runs **only when the try block finished without any exception**. If an exception occurred (handled or not), the else block is skipped.

Why not just put those statements at the end of the try block? Because then an exception raised by them would also be caught by the except clauses, possibly by mistake. The else block keeps the "risky" statements (in try) separate from the "what to do after success" statements.

#### Program 1-5: Use of else clause

```python
# Program 1-5: try...except...else
print("Handling exception using try...except...else")
try:
    numerator = 50
    denom = int(input("Enter the denominator: "))
    quotient = numerator / denom
    print("Division performed successfully")
except ZeroDivisionError:
    print("Denominator as ZERO is not allowed")
except ValueError:
    print("Only INTEGERS should be entered")
else:
    print("The result of division operation is", quotient)
```

Outputs:

```
Handling exception using try...except...else
Enter the denominator: 5
Division performed successfully
The result of division operation is 10.0
```

```
Handling exception using try...except...else
Enter the denominator: 0
Denominator as ZERO is not allowed
```

```
Handling exception using try...except...else
Enter the denominator: abc
Only INTEGERS should be entered
```

The result line appears only in the first run, where no exception occurred.

## 1.7 Finally Clause

The `try` statement can end with a `finally` clause. The statements in the finally block are executed **always**: whether the try block raised an exception or not, whether that exception was handled or not, and even if the try block contains a `return` or `break`. Because of this guarantee, finally is the right place for clean-up work: closing a file, closing a database connection, printing a closing message.

If present, finally must be written **after** all except clauses and after the else clause.

#### Program 1-6: Use of finally clause

```python
# Program 1-6: try...except...else...finally
print("Handling exception using try...except...else...finally")
try:
    numerator = 50
    denom = int(input("Enter the denominator: "))
    quotient = numerator / denom
    print("Division performed successfully")
except ZeroDivisionError:
    print("Denominator as ZERO is not allowed")
except ValueError:
    print("Only INTEGERS should be entered")
else:
    print("The result of division operation is", quotient)
finally:
    print("OVER AND OUT")
```

Outputs:

```
Handling exception using try...except...else...finally
Enter the denominator: 5
Division performed successfully
The result of division operation is 10.0
OVER AND OUT
```

```
Handling exception using try...except...else...finally
Enter the denominator: 0
Denominator as ZERO is not allowed
OVER AND OUT
```

```
Handling exception using try...except...else...finally
Enter the denominator: abc
Only INTEGERS should be entered
OVER AND OUT
```

"OVER AND OUT" appears in all three runs.

### 1.7.1 Recovering and continuing with finally clause

What if the exception raised in the try block has **no matching except clause**? Python does the following:

1. It runs the finally block anyway.
2. Then it **raises the same exception again** (re-raises it), passing it up to the enclosing try statement or the calling function.
3. If nothing up the call stack handles it, the program stops with the traceback, which appears **after** the output of finally.

So, unlike except, finally does not stop an exception; it only guarantees that its own statements run before the exception continues on its way.

#### Program 1-7: Recovering through finally clause

```python
# Program 1-7: finally runs even when the exception is NOT handled
print("Practising for try block")
try:
    numerator = 50
    denom = int(input("Enter the denominator: "))
    quotient = numerator / denom
    print("Division performed successfully")
except ZeroDivisionError:
    print("Denominator as ZERO is not allowed")
else:
    print("The result of division operation is", quotient)
finally:
    print("OVER AND OUT")
```

Outputs:

```
Practising for try block
Enter the denominator: 5
Division performed successfully
The result of division operation is 10.0
OVER AND OUT
```

```
Practising for try block
Enter the denominator: 0
Denominator as ZERO is not allowed
OVER AND OUT
```

```
Practising for try block
Enter the denominator: abc
OVER AND OUT
Traceback (most recent call last):
  File "p1_7.py", line 5, in <module>
    denom = int(input("Enter the denominator: "))
ValueError: invalid literal for int() with base 10: 'abc'
```

In the third run there is no handler for `ValueError`. "OVER AND OUT" is printed first (finally ran), and only then does the unhandled `ValueError` end the program.

#### Recovering and continuing: ask again until the input is valid

The real power of handling exceptions is that the program can **recover**: correct the situation and carry on. The usual pattern is a loop that repeats the try statement until it succeeds.

```python
# Recovering and continuing: keep asking until the input is valid
while True:
    try:
        marks = int(input("Enter marks out of 100: "))
        if marks < 0 or marks > 100:
            raise ValueError("marks must be between 0 and 100")
    except ValueError as err:
        print("Invalid input:", err)
        print("Please try again.")
    else:
        print("Marks recorded:", marks)
        break
    finally:
        print("-- one attempt over --")
print("Program continues after recovery")
```

Sample run with inputs `abc`, `150`, `78`:

```
Enter marks out of 100: abc
Invalid input: invalid literal for int() with base 10: 'abc'
Please try again.
-- one attempt over --
Enter marks out of 100: 150
Invalid input: marks must be between 0 and 100
Please try again.
-- one attempt over --
Enter marks out of 100: 78
Marks recorded: 78
-- one attempt over --
Program continues after recovery
```

Observe that in the last attempt `break` is executed inside else, yet finally still prints "-- one attempt over --" before the loop ends.

## The try-except-finally statement in full (CBSE syllabus addition)

The CBSE syllabus names the topic "handling exceptions using try-except-finally blocks". Here is everything about the complete statement in one place.

### General form

```
try:
    statements that may raise exceptions
except ExceptionType1:
    handler for ExceptionType1
except (ExceptionType2, ExceptionType3) as e:
    handler for either of these, e is the exception object
except:
    handler for any other exception (must be the last except)
else:
    runs only if the try block raised no exception
finally:
    runs in every case
```

### Rules of combination

| Rule | Detail |
|---|---|
| `try` cannot stand alone | It must have at least one `except` or a `finally`. `try` with nothing after it gives `SyntaxError: expected 'except' or 'finally' block` |
| Order is fixed | try → except clause(s) → else → finally |
| `else` needs `except` | An else clause is allowed only if there is at least one except clause |
| Bare `except:` is last | Otherwise `SyntaxError: default 'except:' must be last` |
| Only one handler runs | The first matching except clause; the rest are skipped |
| `try...finally` is valid | With no except, the exception is not handled, but the clean-up still happens |

![Flow of control through try, except, else and finally](diagrams/c12-computer-science/ch03-try-except-flow.svg)

### The four possible paths

| Situation in the try block | try block | matching except | else | finally | after the statement |
|---|---|---|---|---|---|
| No exception | runs completely | skipped | runs | runs | program continues |
| Exception, matching except exists | stops at the faulty line | that one runs | skipped | runs | program continues |
| Exception, no matching except | stops at the faulty line | none | skipped | runs | exception passes to the caller; program stops if nobody handles it |
| Exception raised inside an except or else block | (already over) | (current handler stops) | – | runs | the new exception passes to the caller |

### finally for closing a file

The most important practical use of finally in the CBSE syllabus is with files: a file should be closed whether or not the reading succeeded.

```python
# finally is the right place to release a resource such as a file
f = open("notes.txt", "w")
f.write("Exception handling\n")
f.close()

f = None
try:
    f = open("notes.txt", "r")
    line = f.readline()
    value = int(line)            # the line is text, so ValueError is raised
    print("Value:", value)
except ValueError:
    print("The file does not contain a number")
finally:
    if f is not None:
        f.close()
        print("File closed:", f.closed)
```

Output:

```
The file does not contain a number
File closed: True
```

(`f` is first set to `None` so that, if `open()` itself fails, finally does not try to close a file that never opened. The `with open(...)` statement, covered in File Handling, closes the file automatically and is the modern alternative.)

### finally even beats return

```python
# finally runs even when try contains a return statement
def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Cannot divide by zero")
        return None
    finally:
        print("finally block of divide() executed")

print("Result:", divide(9, 3))
print("Result:", divide(9, 0))
```

Output:

```
finally block of divide() executed
Result: 3.0
Cannot divide by zero
finally block of divide() executed
Result: None
```

Even though `return` is reached inside try (and inside except), the finally block runs before the function actually returns. That is why its message is printed before "Result: ...".

### Handling EOFError while reading a binary file (preview)

In the File Handling chapter, binary files are read with `pickle.load()` in a loop. When no records are left, `pickle.load()` raises `EOFError`, and the loop is ended by catching it:

```
try:
    while True:
        record = pickle.load(f)
        print(record)
except EOFError:
    f.close()
```

This is exception handling used as a normal end-of-data signal, and it is asked in board programs every year.

## Key terms

- **Syntax error (parsing error):** violation of Python's grammar rules, detected before the program runs.
- **Exception:** an error that occurs during execution; in Python, an object representing that error.
- **Logical error:** a mistake in the logic, giving wrong output without any error message.
- **Built-in exception:** an exception class already defined in Python, e.g. `ValueError`, `IndexError`.
- **Traceback:** the report Python prints for an unhandled exception, listing the calls that led to it and ending with the exception name and message.
- **Raising / throwing an exception:** creating an exception object and handing it to the runtime system (automatically, or with `raise`/`assert`).
- **Assertion:** a condition checked by `assert`; if false, `AssertionError` is raised.
- **Exception handler:** the code (an except block) written to deal with an exception.
- **Call stack:** the ordered list of functions called to reach the current point; searched in reverse to find a handler.
- **Catching an exception:** executing a suitable handler for a raised exception.
- **try block:** the block of statements that may raise an exception.
- **except clause:** a block that runs when a matching exception is raised in the try block.
- **else clause:** a block that runs only if the try block raised no exception.
- **finally clause:** a block that always runs, used for clean-up.
- **Unhandled exception:** an exception for which no handler is found; it terminates the program.

## Summary / Key points to remember

- Errors are of three kinds: syntax errors (found before running), runtime errors or exceptions (found while running) and logical errors (wrong output, never reported).
- A syntax error stops the whole program from running; Python shows the error name, line and a `^` marker.
- An exception is a Python object representing a run-time error. Every syntax error is also an exception (`SyntaxError`), but most exceptions are not syntax errors.
- NCERT's built-in exceptions: `SyntaxError`, `ValueError`, `IOError`, `KeyboardInterrupt`, `ImportError`, `EOFError`, `ZeroDivisionError`, `IndexError`, `NameError`, `IndentationError`, `TypeError`, `OverflowError`.
- `raise ExceptionName("message")` throws an exception deliberately; statements after it in the same block do not run.
- `assert condition, "message"` raises `AssertionError` if the condition is false.
- When an exception is thrown, the runtime searches the call stack, starting from the current function and moving to its callers, for a handler. If found, the exception is caught; if not, the program stops.
- `try` holds risky code; `except` handles a named exception; several except clauses may follow one try; a bare `except:` catches anything and must be last.
- `else` runs only when no exception occurred in try.
- `finally` always runs. If the exception was not handled, it is re-raised after finally.
- Exception handling lets a program recover (for example, ask the user again) and continue instead of crashing.

## Common mistakes in the exam

- Writing that a syntax error can be "handled with try...except" in the same program. It cannot; the program never starts.
- Calling `int("abc")` a `TypeError`. It is a `ValueError` (right type, wrong value). `10 + "5"` is the `TypeError`.
- Expecting the statements after the faulty line in a try block to run. They are skipped.
- Thinking more than one except clause runs. Only the first matching one runs.
- Writing a bare `except:` before a specific one, or `else` before `except`. Both are syntax errors.
- Writing that finally runs "only when there is an exception" or "only when there is no exception". It runs in every case.
- Forgetting that, for an unhandled exception, finally's output appears **before** the traceback.
- In output questions, forgetting the `None` printed by `print(f())` when `f()` has no return statement (as in Program 1-1).
- Spelling: it is `ZeroDivisionError` (not `DivideByZero`), `IndexError` (not `IndexOutOfRange`), `OverflowError` (lower-case f).

## NCERT exercise solutions

**1. "Every syntax error is an exception but every exception cannot be a syntax error." Justify the statement.**

An exception is any error that Python reports by raising an exception object. When Python finds a mistake in the grammar of a program, it too raises an exception object, of class `SyntaxError` (or its sub-class `IndentationError`). Hence every syntax error is an exception. However, many exceptions occur in programs whose syntax is completely correct: `50/0` raises `ZeroDivisionError`, `int("abc")` raises `ValueError`, `L[10]` on a 3-element list raises `IndexError`, opening a missing file raises `FileNotFoundError`. These depend on data available only at run time and have nothing to do with grammar. So not every exception is a syntax error. Also, syntax errors are detected before execution starts, while these other exceptions are raised during execution.

**2. When are the following built-in exceptions raised? Give examples to support your answers. (a) ImportError (b) IOError (c) NameError (d) ZeroDivisionError**

(a) **ImportError** is raised when an `import` statement fails: either the module cannot be found or the name asked for does not exist in the module.

```
>>> from math import squareroot
ImportError: cannot import name 'squareroot' from 'math' (unknown location)
>>> import maths
ModuleNotFoundError: No module named 'maths'
```

(`ModuleNotFoundError` is a sub-class of `ImportError`; the traceback lines before the last line are omitted here.)

(b) **IOError** is raised when an input/output operation fails, for example opening a non-existent file in read mode. In Python 3, `IOError` is the same as `OSError`, and the specific error shown is `FileNotFoundError`:

```
>>> open("marks.txt")
FileNotFoundError: [Errno 2] No such file or directory: 'marks.txt'
```

(c) **NameError** is raised when a variable or function name is used that has not been defined:

```
>>> print(var + 40)
NameError: name 'var' is not defined. Did you mean: 'vars'?
```

(d) **ZeroDivisionError** is raised when the second operand of a division or modulo operation is zero:

```
>>> 10/0
ZeroDivisionError: division by zero
```

**3. What is the use of a raise statement? Write a code to accept two numbers and display the quotient. Appropriate exception should be raised if the user enters the second number (denominator) as zero (0).**

The `raise` statement is used to throw an exception deliberately when the program detects an unacceptable situation. Its syntax is `raise ExceptionName("message")`. Once it is executed, the remaining statements of the block are skipped and control goes to a matching handler; if there is none, the program stops and displays the exception with the message.

```python
# Exercise Q3: use raise when the denominator is zero
num1 = float(input("Enter the numerator: "))
num2 = float(input("Enter the denominator: "))
if num2 == 0:
    raise ZeroDivisionError("denominator must not be zero")
print("Quotient =", num1 / num2)
```

Output:

```
Enter the numerator: 10
Enter the denominator: 4
Quotient = 2.5
```

```
Enter the numerator: 10
Enter the denominator: 0
Traceback (most recent call last):
  File "q3.py", line 5, in <module>
    raise ZeroDivisionError("denominator must not be zero")
ZeroDivisionError: denominator must not be zero
```

A more user-friendly version raises the exception inside try and catches it:

```python
try:
    num1 = float(input("Enter the numerator: "))
    num2 = float(input("Enter the denominator: "))
    if num2 == 0:
        raise ZeroDivisionError("denominator must not be zero")
    print("Quotient =", num1 / num2)
except ZeroDivisionError as err:
    print("Error:", err)
except ValueError:
    print("Error: please enter numbers only")
```

```
Enter the numerator: 10
Enter the denominator: 0
Error: denominator must not be zero
```

```
Enter the numerator: ten
Error: please enter numbers only
```

**4. Use assert statement in Question No. 3 to test the division expression in the program.**

```python
# Exercise Q4: use assert to test the denominator
num1 = float(input("Enter the numerator: "))
num2 = float(input("Enter the denominator: "))
assert num2 != 0, "denominator must not be zero"
print("Quotient =", num1 / num2)
```

Output:

```
Enter the numerator: 9
Enter the denominator: 2
Quotient = 4.5
```

```
Enter the numerator: 9
Enter the denominator: 0
Traceback (most recent call last):
  File "q4.py", line 4, in <module>
    assert num2 != 0, "denominator must not be zero"
           ^^^^^^^^^
AssertionError: denominator must not be zero
```

When the condition `num2 != 0` is false, `AssertionError` is raised with the message, and the division is never attempted.

**5. Define the following: (a) Exception Handling (b) Throwing an exception (c) Catching an exception**

(a) **Exception handling** is the process of writing additional code that detects run-time errors (exceptions), takes suitable action such as showing a message or asking for input again, and lets the program continue or end gracefully instead of crashing. In Python it is done with `try`, `except`, `else` and `finally`.

(b) **Throwing an exception**: when an error occurs, Python creates an exception object containing the error type, message and location, and hands it over to the runtime system to find a handler. This handing over is called throwing (or raising) the exception. A programmer can throw one deliberately with `raise` or `assert`.

(c) **Catching an exception**: when the runtime finds an exception handler (an except block) suitable for the thrown exception, searching from the current function back through its callers in the call stack, and executes it, the exception is said to be caught.

**6. Explain catching exceptions using try and except block.**

The statements that might raise an exception are placed in a `try` block. Immediately after it, one or more `except` blocks are written, each naming an exception it handles:

```
try:
    statements that may raise an exception
except ExceptionName:
    statements to handle it
```

Python executes the try block. If no exception occurs, the except blocks are skipped. If an exception occurs, the rest of the try block is skipped and Python looks at the except clauses in order; the first whose exception name matches is executed, and the program continues after the whole try...except statement. An `except:` without a name catches any remaining exception and must be the last. If no clause matches, the exception goes to the caller, and the program stops if no handler is found. Example (Program 1-2 above): entering 0 as the denominator prints "Denominator as ZERO.... not allowed" instead of crashing, and the program continues to "OUTSIDE try..except block".

**7. Consider the code given below and fill in the blanks.**

```
print("Learning Exceptions...")
try:
    num1 = int(input("Enter the first number"))
    num2 = int(input("Enter the second number"))
    quotient = (num1/num2)
    print("Both the numbers entered were correct")
except _____________: # to enter only integers
    print("Please enter only numbers")
except ____________: # Denominator should not be zero
    print("Number 2 should not be zero")
else:
    print("Great .. you are a good programmer")
___________: # to be executed at the end
    print("JOB OVER... GO GET SOME REST")
```

Blanks: (i) `ValueError` (ii) `ZeroDivisionError` (iii) `finally`

Completed and tested program:

```python
print("Learning Exceptions...")
try:
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    quotient = num1 / num2
    print("Both the numbers entered were correct")
except ValueError:              # to enter only integers
    print("Please enter only numbers")
except ZeroDivisionError:       # denominator should not be zero
    print("Number 2 should not be zero")
else:
    print("Great .. you are a good programmer")
finally:                        # to be executed at the end
    print("JOB OVER... GO GET SOME REST")
```

Outputs:

```
Learning Exceptions...
Enter the first number: 20
Enter the second number: 5
Both the numbers entered were correct
Great .. you are a good programmer
JOB OVER... GO GET SOME REST
```

```
Learning Exceptions...
Enter the first number: 20
Enter the second number: 0
Number 2 should not be zero
JOB OVER... GO GET SOME REST
```

```
Learning Exceptions...
Enter the first number: twenty
Please enter only numbers
JOB OVER... GO GET SOME REST
```

**8. You have learnt how to use the math module in Class XI. Write a code where you use the wrong number of arguments for a method (say sqrt() or pow()). Use the exception handling process to catch the ValueError exception.**

An important correction first: when a function is called with the **wrong number of arguments**, Python raises `TypeError`, not `ValueError`. `ValueError` is raised when the number of arguments is right but a **value** is unacceptable, such as the square root of a negative number. The program below shows both, catching each one correctly:

```python
# Exercise Q8: calling math functions wrongly
import math

# Case 1: wrong number of arguments -> Python raises TypeError
try:
    print(math.sqrt(16, 2))
except TypeError as err:
    print("TypeError caught:", err)

try:
    print(math.pow(2))
except TypeError as err:
    print("TypeError caught:", err)

# Case 2: correct number of arguments, but an unacceptable value -> ValueError
try:
    print(math.sqrt(-16))
except ValueError as err:
    print("ValueError caught:", err)

try:
    print(math.pow(-8, 0.5))
except ValueError as err:
    print("ValueError caught:", err)

# A correct call for comparison
print("math.pow(2, 5) =", math.pow(2, 5))
```

Output:

```
TypeError caught: math.sqrt() takes exactly one argument (2 given)
TypeError caught: pow expected 2 arguments, got 1
ValueError caught: math domain error
ValueError caught: math domain error
math.pow(2, 5) = 32.0
```

A short program that catches `ValueError` from `sqrt()` with user input:

```python
import math
try:
    x = float(input("Enter a number: "))
    print("Square root is", math.sqrt(x))
except ValueError:
    print("ValueError caught: square root of a negative number is not defined")
```

```
Enter a number: 25
Square root is 5.0
```

```
Enter a number: -25
ValueError caught: square root of a negative number is not defined
```

(Here `float()` also raises `ValueError` if the user types letters, and the same handler catches it.)

**9. What is the use of finally clause? Use finally clause in the problem given in Question No. 7.**

The finally clause is written at the end of a try statement. Its block is executed every time the try statement finishes: when no exception occurs, when an exception occurs and is handled, and even when an exception occurs that is not handled (in that case finally runs first and then the exception is passed on). It is therefore used for statements that must run in all cases, such as closing files or connections, releasing resources or printing a final message.

The program in Question 7, completed with finally, is shown in the answer to Q7 above. The three sample runs show that "JOB OVER... GO GET SOME REST" is printed whether the input was correct (20, 5), caused `ZeroDivisionError` (20, 0) or caused `ValueError` (twenty). If an unexpected exception occurred that matched neither clause, the finally message would still appear, followed by the traceback.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** Find the output of the following program and explain it.

```python
def f(x):
    try:
        print(10 // x)
    except ZeroDivisionError:
        print("Z")
    else:
        print("E")
    finally:
        print("F")
f(5)
f(0)
```

::: solve
Step: For `f(5)`, the try block computes `10 // 5`, which is 2, and prints it without any exception.
Step: Because no exception occurred, the except block is skipped, the else block prints E, and finally prints F.
Step: For `f(0)`, `10 // 0` raises ZeroDivisionError, so print inside try never completes.
Step: The matching except prints Z, else is skipped, and finally still prints F.
Answer: The output is five lines: 2, E, F, Z, F. In the call `f(5)` the try block runs completely and prints 2; since there was no exception the else clause runs and prints E, and then finally prints F. In the call `f(0)` the floor division by zero raises ZeroDivisionError, so the matching except clause prints Z; the else clause is skipped because an exception occurred, but the finally clause runs in every case and prints F again.
:::

**Q2.** A student wrote the following code. Python refuses to run it. Identify the error, explain why Python treats it as an error and correct the code.

```python
try:
    n = int(input("Enter n: "))
except:
    print("Some error")
except ValueError:
    print("Not a number")
```

::: solve
Step: Running it gives `SyntaxError: default 'except:' must be last`, before any input is asked.
Step: A bare `except:` catches every exception, so any clause written after it could never be reached.
Step: Python therefore insists that the bare except is the last except clause.
Step: Fix: move `except ValueError:` above the bare `except:`.
Answer: The code has a syntax error: the default (bare) except clause appears before `except ValueError`. A bare except matches every exception, so if it came first the ValueError clause would be unreachable; Python reports this as SyntaxError: default 'except:' must be last, and the program does not run at all. The correction is to write `except ValueError:` with its message first and the bare `except:` last, so that a non-numeric input prints "Not a number" and any other unexpected exception prints "Some error".
:::

**Q3.** A program asks the user for a number with `int(input())` and has only `except ZeroDivisionError:` and a finally block. Explain exactly what the user sees if they type "abc", and why.

::: solve
Step: `int("abc")` raises ValueError inside the try block, so the rest of the try block is skipped.
Step: Python checks the except clauses; ZeroDivisionError does not match ValueError, so no handler runs.
Step: The finally block runs anyway, so its message is printed first.
Step: Then the ValueError is re-raised; with no handler further up, the program stops and the traceback is printed.
Answer: The user first sees the message from the finally block and then a traceback ending in ValueError: invalid literal for int() with base 10: 'abc'. The conversion fails inside try, and since the only except clause handles ZeroDivisionError, the exception is unhandled. A finally block runs whether or not an exception is handled, so its output appears; but finally does not stop the exception. After finally completes, the ValueError continues up the call stack, finds no handler, and terminates the program, exactly as in Program 1-7.
:::

### Long answer question (5 marks)

**Q4.** Write a program that reads the total amount of a bill and the number of items, and prints the average price per item. It must handle non-numeric input and zero items, print the average only when there is no error, and always print "Billing check complete". Show the output for the inputs (900, 4), (900, 0) and ("nine"), and explain the role of each block.

::: solve
Step: Put both input conversions and the division in the try block, because each of them can raise an exception.
Step: Add `except ValueError` for non-numeric input and `except ZeroDivisionError` for zero items.
Step: Print the average in the else block so it appears only when the try block succeeded.
Step: Print "Billing check complete" in the finally block so it appears in every run.
Step: Trace the three inputs: 225.0 then the message; zero-items message then the message; numeric-only message then the message.
Answer: Program: `try:` total = float(input("Enter total bill amount: ")), items = int(input("Enter number of items: ")), average = total / items; `except ValueError:` print("Please enter numeric values only"); `except ZeroDivisionError:` print("Number of items cannot be zero"); `else:` print("Average price per item:", round(average, 2)); `finally:` print("Billing check complete").
Answer: For 900 and 4 the try block finishes normally, so the except clauses are skipped, else prints "Average price per item: 225.0" and finally prints "Billing check complete". For 900 and 0 the division raises ZeroDivisionError, the second except prints "Number of items cannot be zero", else is skipped, and finally prints its message. For "nine", float() raises ValueError at once, the second input is never asked, the first except prints "Please enter numeric values only", and finally prints its message.
Answer: The try block isolates the risky statements; each except block gives a precise message for one kind of error, and only the first matching one runs; the else block holds the work to be done only after success, so a wrong average is never printed; and the finally block holds the closing step that must happen in every case. Together they make the program recover from bad input instead of crashing with a traceback.
:::

## Practice questions

1. (1 mark) Name the exception raised by `int("12a")`.
2. (1 mark) Which clause of a try statement is executed whether or not an exception occurs?
3. (1 mark) Which exception is raised when the condition in an `assert` statement is false?
4. (1 mark) Name the exception raised when `input()` reaches end-of-file, and also when `pickle.load()` finds no more data.
5. (2 marks) Differentiate between a syntax error and an exception, with one example of each.
6. (2 marks) Find the output:

```python
try:
    L = [1, 2, 3]
    print(L[3])
except IndexError:
    print("Index")
except:
    print("Other")
finally:
    print("Done")
```

7. (2 marks) What error does Python report for the code below, and why?

```python
try:
    x = 5
print(x)
```

8. (3 marks) Find the output:

```python
def check(n):
    assert n > 0, "non-positive"
    return n * 2
for v in [3, -1, 4]:
    try:
        print(check(v))
    except AssertionError as e:
        print("Caught:", e)
```

9. (3 marks) Write a function `safe_divide(a, b)` that returns `a / b`, prints a message and returns `None` if `b` is zero, and prints a message and returns `None` if either value is not a number. Show the output for `(20, 4)`, `(20, 0)` and `(20, "4")`.
10. (4 marks, case-based) Meera stores the prices of items, one per line, in a text file `prices.txt`. She wants a function `total_price(filename)` that prints the total of all prices, prints "File ... not found" if the file is missing, prints a message if any line is not a number, and in all cases closes the file (if it was opened) and prints "Check over". (a) Which exceptions should she handle? (b) Write the function. (c) Show the output when the file is missing, when it contains 120, 80, 45, and when it contains 120 and "fifty".
11. (5 marks) Write a program that reads 5 integers from the user into a list. If the user types something that is not an integer, it should print a message and ask again for the same number, so that exactly 5 valid integers are stored. Then print the list and their average, and finally print "Thank you". Show a sample run.

### Answers

1. `ValueError` (the argument is a string, the right type, but "12a" is not a valid integer literal).
2. The `finally` clause.
3. `AssertionError`.
4. `EOFError` in both cases.
5. A syntax error breaks the grammar of Python and is detected before the program runs, so no statement executes; e.g. `if x > 5 print(x)` (missing colon). An exception occurs while a syntactically correct program is running, because of the data or situation at that time; e.g. `a = 10 / b` when `b` is 0 raises `ZeroDivisionError`. Syntax errors must be corrected in the code; exceptions can be handled with try...except.
6. Output:

```
Index
Done
```

`L[3]` raises `IndexError` (valid indices are 0 to 2), the first except clause matches and prints Index, the bare except is skipped, and finally prints Done.

7. Python reports `SyntaxError: expected 'except' or 'finally' block` at the line `print(x)`. A try block cannot stand alone; it must be followed by at least one except clause or a finally clause. Adding, for example, `except:` with a handler (or `finally:`) after the try block removes the error.
8. Output:

```
6
Caught: non-positive
8
```

For 3 the assertion is true and 6 is printed. For -1 the assertion fails, `AssertionError` with the message "non-positive" is caught and printed. The loop continues and 4 gives 8.

9. Program and output:

```python
def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Cannot divide", a, "by zero")
        result = None
    except TypeError:
        print("Both values must be numbers")
        result = None
    return result

print(safe_divide(20, 4))
print(safe_divide(20, 0))
print(safe_divide(20, "4"))
```

```
5.0
Cannot divide 20 by zero
None
Both values must be numbers
None
```

10. (a) `FileNotFoundError` (or `IOError`) for the missing file and `ValueError` for a line that is not a number. (b) and (c):

```python
def total_price(filename):
    f = None
    total = 0
    try:
        f = open(filename, "r")
        for line in f:
            total = total + int(line)
        print("Total =", total)
    except FileNotFoundError:
        print("File", filename, "not found")
    except ValueError:
        print("File has a non-numeric line")
    finally:
        if f is not None:
            f.close()
        print("Check over")

total_price("prices.txt")
```

File missing:

```
File prices.txt not found
Check over
```

File containing 120, 80, 45:

```
Total = 245
Check over
```

File containing 120 and fifty:

```
File has a non-numeric line
Check over
```

(`int(line)` accepts a line such as `"80\n"` because `int()` ignores surrounding whitespace, including the newline.)

11. Program and a sample run (inputs 4, x, 7, 2.5, 10, 3, 6):

```python
# Read 5 valid integers into a list, then show the average
numbers = []
while len(numbers) < 5:
    try:
        n = int(input("Enter integer " + str(len(numbers) + 1) + ": "))
        numbers.append(n)
    except ValueError:
        print("That was not an integer, try again")
try:
    print("List:", numbers)
    print("Average:", sum(numbers) / len(numbers))
finally:
    print("Thank you")
```

```
Enter integer 1: 4
Enter integer 2: x
That was not an integer, try again
Enter integer 2: 7
Enter integer 3: 2.5
That was not an integer, try again
Enter integer 3: 10
Enter integer 4: 3
Enter integer 5: 6
List: [4, 7, 10, 3, 6]
Average: 6.0
Thank you
```

Because `append()` comes after the conversion in the try block, an invalid entry is never added, and the loop asks again for the same position.
