---
title: Functions
chapter: 2
summary: Why programs are divided into functions; creating user-defined functions; arguments and parameters, string parameters, default, positional and keyword arguments; passing mutable and immutable objects; functions returning one or many values; flow of execution; global and local scope with the global keyword and UnboundLocalError; built-in functions, the math, random and statistics modules, import versus from-import, and creating your own module. Based on NCERT Class XI Computer Science Chapter 7, with every exercise solved and tested.
---
## Chapter coverage

The NCERT Class XII Computer Science book has no chapter on functions; the CBSE syllabus topic is taught from **NCERT Class XI Computer Science, Chapter 7 "Functions"**. These notes follow that chapter section by section, renumbered 2.x but in the same order (7.1 → 2.1, 7.2 → 2.2, and so on). Programs 2-1 to 2-16 follow the logic of NCERT Programs 7-1 to 7-16.

- ✅ 2.1 Introduction (NCERT 7.1) · tent-cost problem, Program 2-1 without functions, Figures 7.1 and 7.2 explained
- ✅ 2.2 Functions (NCERT 7.2) · Program 2-2 with functions · 2.2.1 Advantages of functions (NCERT 7.2.1)
- ✅ 2.3 User Defined Functions (NCERT 7.3)
- ✅ 2.3.1 Creating a user defined function (NCERT 7.3.1) · def syntax, function header and body, calling, Program 2-3, docstrings
- ✅ 2.3.2 Arguments and parameters (NCERT 7.3.2) · actual and formal parameters, Programs 2-4 to 2-7, Figures 7.3 and 7.4 (ids), (A) string as parameters, Program 2-8, (B) default parameter, Program 2-9 · CBSE syllabus addition: (C) positional and keyword arguments, (D) passing mutable and immutable objects
- ✅ 2.3.3 Functions returning value (NCERT 7.3.3) · return statement, void functions and None, Program 2-10, four kinds of functions
- ✅ 2.3.4 Flow of execution (NCERT 7.3.4) · Program 2-11, Figure 7.5, Program 2-12 (returning multiple values as a tuple), Program 2-13 (traffic light)
- ✅ 2.4 Scope of a variable (NCERT 7.4) · (A) global variable, (B) local variable, Figure 7.6, Programs 2-14 and 2-15, the global keyword · CBSE syllabus addition: (C) shadowing and UnboundLocalError
- ✅ 2.5 Python Standard Library (NCERT 7.5) · Figure 7.7 types of functions
- ✅ 2.5.1 Built-in functions (NCERT 7.5.1) · Table 7.1 and the wider list of built-ins
- ✅ 2.5.2 Module (NCERT 7.5.2) · (A) built-in modules: import, math (Table 7.2), random (Table 7.3), statistics (Table 7.4), dir() and Figure 7.8 · (B) from statement · creating your own module (Program 2-16, docstrings) · CBSE syllabus addition: import versus from-import compared
- ✅ Key terms, summary and common mistakes
- ✅ NCERT exercise solutions: Exercise Q1–Q7, Activity-based questions 1–5, Suggested lab exercises 1–8, Case study 7.1 and 7.2 (all programs tested)

> **CBSE 2026-27:** Functions are part of **Unit 1: Computational Thinking and Programming-2** (40 of the 70 theory marks). The syllabus lists: types of functions (built-in functions, functions defined in modules, user-defined functions); creating user-defined functions; arguments and parameters; default parameters and positional parameters; function returning value(s); flow of execution; and scope of a variable (global scope, local scope). Board papers ask for output prediction with global and local variables and default arguments, error-finding in function definitions and calls, "possible outputs" questions using the random module, and short programs written as functions (also needed in file handling and stack questions later).

## 2.1 Introduction

As programs grow, writing every statement one after another in a single block becomes hard to read, test and correct. The solution is to break the work into smaller named pieces, each doing one clear job. Such a named piece is a **function**.

NCERT introduces the idea with a tent-making company. A tent is a **cylinder with a cone on top** (Figure 7.1 shows this shape). To find the cost of one tent, the company needs:

1. the curved surface area of the cylindrical part, 2πrh;
2. the curved surface area of the conical part, πrl (l is the slant height);
3. the canvas area = sum of the two;
4. the cost = canvas area × price of 1 m² of canvas;
5. the amount payable = cost + 18% tax.

**Program 2-1: tent cost without functions** (NCERT Program 7-1 logic; 3.14 is used for π).

```python
# Program 2-1: cost of a tent WITHOUT functions
h = float(input("Height of cylindrical part (m): "))
r = float(input("Radius (m): "))
l = float(input("Slant height of conical part (m): "))
price = float(input("Cost of 1 sq m of canvas (Rs): "))
csa_cone = 3.14 * r * l              # curved surface of the cone
csa_cyl = 2 * 3.14 * r * h           # curved surface of the cylinder
canvas = csa_cone + csa_cyl
total = price * canvas
tax = 0.18 * total                   # 18% tax
print("Canvas area:", round(canvas, 2), "sq m")
print("Net amount payable (Rs):", round(total + tax, 2))
```

Sample run:

```
Height of cylindrical part (m): 3
Radius (m): 4
Slant height of conical part (m): 5
Cost of 1 sq m of canvas (Rs): 50
Canvas area: 138.16 sq m
Net amount payable (Rs): 8151.44
```

Check: cone 3.14 × 4 × 5 = 62.8; cylinder 2 × 3.14 × 4 × 3 = 75.36; total area 138.16 m²; cost 6908; tax 1243.44; payable 8151.44.

The program works, but every step is mixed into one long sequence. If the company later makes tents of other shapes, or a different tax rate, parts of this code would have to be copied and edited in many places. Figure 7.2 of NCERT shows the better plan: split the calculation into **separate blocks** (cylinder area, cone area, tax) that are written once and used whenever needed.

## 2.2 Functions

A **function** is a named group of statements that performs a specific task and runs only when it is **called**. Once defined, it can be called any number of times, from anywhere in the program, by writing its name followed by brackets.

**Program 2-2: tent cost with functions** (NCERT Program 7-2 logic).

```python
# Program 2-2: cost of a tent WITH user defined functions
def cyl(h, r):
    """Curved surface area of the cylindrical part"""
    return 2 * 3.14 * r * h

def con(l, r):
    """Curved surface area of the conical part"""
    return 3.14 * r * l

def post_tax_price(cost):
    """Cost after adding 18% tax"""
    tax = 0.18 * cost
    return cost + tax

h = float(input("Height of cylindrical part (m): "))
r = float(input("Radius (m): "))
l = float(input("Slant height of conical part (m): "))
canvas = cyl(h, r) + con(l, r)
price = float(input("Cost of 1 sq m of canvas (Rs): "))
total = price * canvas
print("Canvas area:", round(canvas, 2), "sq m")
print("Net amount payable (Rs):", round(post_tax_price(total), 2))
```

With the same inputs (3, 4, 5, 50) it prints the same result:

```
Canvas area: 138.16 sq m
Net amount payable (Rs): 8151.44
```

The main part of the program now reads almost like the plan in words: canvas = cylinder area + cone area; payable = price after tax.

### 2.2.1 The advantages of functions

1. **Readability:** a long program becomes a set of small, well-named blocks, so it is easier to read and organise.
2. **Shorter code and easier debugging:** a task written once in a function need not be repeated; a mistake is corrected in one place only.
3. **Reusability:** the same function can be called many times in one program, and placed in a module it can be used by other programs too.
4. **Division of work:** different team members can write different functions at the same time, and the pieces are joined later.

## 2.3 User defined functions

Python provides many ready-made functions (`print()`, `len()`, `input()`), but we can also write our own. A function written by the programmer for a particular need is a **user defined function**.

### 2.3.1 Creating a user defined function

Syntax:

```
def function_name(comma-separated list of parameters):
    """optional docstring"""
    statement(s)
    [return value(s)]
```

- The line starting with the keyword **`def`** and ending with a **colon** is the **function header**.
- The function name follows the same rules as any identifier and should be unique in the program.
- The **parameters** in brackets are optional; the brackets are not. A function may take no parameters at all: `def greet():`.
- The indented statements below the header form the **function body**. A statement that is not indented under the header is not part of the function.
- A `return` statement is optional; a function may or may not send a value back.

Defining a function only **creates** it; nothing in its body runs. The body runs when the function is **called**: `function_name(arguments)`.

**Program 2-3: a function with no parameters and no return value** (NCERT Program 7-3 logic).

```python
# Program 2-3: function with no parameters and no return value
def addnum():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    total = a + b
    print("The sum of", a, "and", b, "is", total)

addnum()          # function call
```

Sample run:

```
Enter first number: 5
Enter second number: 6
The sum of 5 and 6 is 11
```

Note: a function must be **defined before the statement that calls it is executed**; otherwise Python does not yet know the name (see Program 2-11).

**Docstring.** A string in triple quotes written as the first line of the body is the function's **documentation string**. It describes what the function does and can be read with `function_name.__doc__` or `help(function_name)`.

```python
def area(r):
    '''Return the area of a circle of radius r.'''
    return 3.14 * r * r

print(area.__doc__)
print(area(10))
```

Output:

```
Return the area of a circle of radius r.
314.0
```

### 2.3.2 Arguments and parameters

- A **parameter** (also called a **formal parameter** or formal argument) is the variable named **in the function header**. It receives a value when the function is called.
- An **argument** (also called an **actual parameter** or actual argument) is the value or variable **given in the function call**.

In `def sumNatural(n):` the parameter is `n`; in the call `sumNatural(num)` the argument is `num`. Arguments are matched to parameters and the value is passed in. An argument may be a literal, a variable or an expression; an expression such as `sumNatural(num + 1)` is **evaluated first**, and the result is passed.

**Program 2-4: sum of the first n natural numbers** (NCERT Program 7-4 logic).

```python
# Program 2-4: sum of first n natural numbers, n passed as an argument
def sumNatural(n):            # n is the parameter
    total = 0
    for i in range(1, n + 1):
        total = total + i
    print("Sum of first", n, "natural numbers is", total)

num = int(input("Enter n: "))
sumNatural(num)               # num is the argument
```

Sample run:

```
Enter n: 10
Sum of first 10 natural numbers is 55
```

**Argument and parameter refer to the same object.** When `sumNatural(num)` runs, the parameter `n` is not a copy; it is a second name for the **same object** that `num` refers to. NCERT's Figure 7.3 shows both names pointing at one value. Program 2-5 proves it with `id()`.

**Program 2-5: ids of argument and parameter** (NCERT Program 7-5 logic).

```python
# Program 2-5: argument and parameter refer to the same object at first
def incrValue(num):
    print("Parameter num =", num, " id:", id(num))
    num = num + 5                     # int is immutable: a new object is made
    print("After +5, num =", num, " id:", id(num))

number = 8
print("Argument number =", number, " id:", id(number))
incrValue(number)
print("Back in caller, number =", number)
```

Output (the id numbers differ on every computer, but notice which ones match):

```
Argument number = 8  id: 20129712
Parameter num = 8  id: 20129712
After +5, num = 13  id: 20129872
Back in caller, number = 8
```

The first two ids are the same: argument and parameter share one object. After `num = num + 5` the id changes, because an integer is **immutable**: a new object 13 is created and only the local name `num` moves to it (Figure 7.4). The caller's `number` still refers to 8.

**Program 2-6: mean of a list passed as an argument** (NCERT Program 7-6 logic).

```python
# Program 2-6: mean of a list of floats
def myMean(myList):
    total = 0
    for value in myList:
        total = total + value
    mean = total / len(myList)
    print("Mean of", myList, "is", mean)

myMean([1.3, 2.4, 3.5, 6.9])
```

Output:

```
Mean of [1.3, 2.4, 3.5, 6.9] is 3.5250000000000004
```

The exact mean is 3.525. The tiny extra digit appears because decimal fractions such as 1.3 cannot be stored exactly in binary; `round(mean, 3)` would display 3.525.

**Program 2-7: factorial** (NCERT Program 7-7 logic).

```python
# Program 2-7: factorial
def calcFact(num):
    fact = 1
    for i in range(num, 0, -1):
        fact = fact * i
    print("Factorial of", num, "is", fact)

n = int(input("Enter a number: "))
calcFact(n)
```

Sample run:

```
Enter a number: 5
Factorial of 5 is 120
```

#### (A) String as parameters

Any type of value can be passed, including strings.

**Program 2-8: full name from first and last name** (NCERT Program 7-8 logic).

```python
# Program 2-8: strings as parameters
def fullname(first, last):
    name = first + " " + last      # + joins strings
    print("Hello", name)

f = input("Enter first name: ")
l = input("Enter last name: ")
fullname(f, l)
```

Sample run:

```
Enter first name: Anika
Enter last name: Rao
Hello Anika Rao
```

#### (B) Default parameter

A parameter can be given a **default value** in the header, `def f(a, b=1):`. If the call supplies an argument for it, that value is used; if the call leaves it out, the default is used. This makes the parameter optional.

**Rule:** parameters with defaults must come **after** all parameters without defaults. `def f(a=1, b):` is a syntax error: `SyntaxError: parameter without a default follows parameter with a default`.

**Program 2-9: mixed fraction with a default denominator** (NCERT Program 7-9 logic).

```python
# Program 2-9: default parameter
def mixedFraction(num, deno=1):     # deno gets 1 if not supplied
    remainder = num % deno
    if remainder != 0:              # a proper fraction part exists
        quotient = int(num / deno)
        print("The mixed fraction =", quotient, "(", remainder, "/", deno, ")")
    else:
        print("The given fraction evaluates to a whole number")

num = int(input("Enter the numerator: "))
deno = int(input("Enter the denominator: "))
print("You entered:", num, "/", deno)
if num > deno:                      # only improper fractions
    mixedFraction(num, deno)
else:
    print("It is a proper fraction")
mixedFraction(9)                    # deno takes the default value 1
```

Sample run:

```
Enter the numerator: 17
Enter the denominator: 2
You entered: 17 / 2
The mixed fraction = 8 ( 1 / 2 )
The given fraction evaluates to a whole number
```

The last line comes from `mixedFraction(9)`: the denominator defaulted to 1, and 9/1 is a whole number.

#### (C) Positional and keyword arguments (CBSE syllabus addition)

- **Positional arguments** are matched to parameters **by position**: first argument to first parameter, and so on. Their number and order must match the header (unless defaults fill the gaps).
- **Keyword (named) arguments** are written as `parameter_name=value` in the call. They are matched **by name**, so their order does not matter.
- In one call, all positional arguments must come **before** any keyword argument.

```python
def interest(principal, rate=8, time=2):
    si = principal * rate * time / 100
    print("P =", principal, "R =", rate, "T =", time, "SI =", si)

interest(5000)                       # rate and time take default values
interest(5000, 10)                   # time takes its default
interest(5000, 10, 3)                # all positional
interest(time=4, principal=2000)     # keyword arguments, any order
interest(3000, time=1)               # positional first, then keyword
```

Output:

```
P = 5000 R = 8 T = 2 SI = 800.0
P = 5000 R = 10 T = 2 SI = 1000.0
P = 5000 R = 10 T = 3 SI = 1500.0
P = 2000 R = 8 T = 4 SI = 640.0
P = 3000 R = 8 T = 1 SI = 240.0
```

Errors when calls do not match a header `def f(a, b):` (all produced in Python 3.13):

| Call | Error |
|---|---|
| `f(1)` | `TypeError: f() missing 1 required positional argument: 'b'` |
| `f(1, 2, 3)` | `TypeError: f() takes 2 positional arguments but 3 were given` |
| `f(a=1, 2)` | `SyntaxError: positional argument follows keyword argument` |
| `f(1, a=2)` | `TypeError: f() got multiple values for argument 'a'` |
| `f(1, c=2)` | `TypeError: f() got an unexpected keyword argument 'c'` |

#### (D) Passing mutable and immutable objects (CBSE syllabus addition)

Because the parameter refers to the same object as the argument:

- If the object is **immutable** (int, float, str, tuple), the function cannot change it. Any "change" such as `num = num + 10` makes a new object for the local name only. The caller's variable is unaffected.
- If the object is **mutable** (list, dictionary), the function **can change it in place** with methods like `append()` or by item assignment (`lst[i] = ...`), and the caller **will** see the change.
- But if the function **assigns a whole new object** to the parameter (`lst = [100, 200]`), the parameter now points elsewhere and the caller's object is not touched.

```python
def change(num, lst):
    num = num + 10            # rebinding the local name: caller's int unchanged
    lst.append(10)            # changing the list object itself: caller sees it
    print("Inside :", num, lst)

n = 5
L = [1, 2]
change(n, L)
print("Outside:", n, L)
```

Output:

```
Inside : 15 [1, 2, 10]
Outside: 5 [1, 2, 10]
```

```python
def replace(lst):
    lst = [100, 200]          # new list; the parameter now refers elsewhere
    print("Inside :", lst)

def updateMarks(marks):
    for i in range(len(marks)):
        marks[i] = marks[i] + 5   # item assignment changes the caller's list

L = [1, 2]
replace(L)
print("Outside:", L)
m = [60, 72, 85]
updateMarks(m)
print("After grace marks:", m)
```

Output:

```
Inside : [100, 200]
Outside: [1, 2]
After grace marks: [65, 77, 90]
```

A string passed in also cannot be altered: inside `def show(s): s = s.upper()`, the caller's string stays in lowercase; the function must `return` the new string and the caller must store it.

### 2.3.3 Functions returning value

The **`return` statement** ends the function and sends a value back to the place where it was called. The call can then be used like a value: stored in a variable, printed or used in an expression.

- `return` can appear anywhere in the body; statements after it in the same path are never executed.
- `return` with no value, or reaching the end of the body without any `return`, sends back the special value **`None`**. A function that returns nothing useful is often called a **void function**.

```python
def h():
    return
    print('never')        # unreachable: return already ended the function

def fun(n):
    if n % 2 == 0:
        return 'even'     # for odd n, no return is reached

print(h())
print(fun(4), fun(5))
```

Output:

```
None
even None
```

So, strictly, **every Python function returns a value**; when the programmer does not give one, it is `None`.

**Program 2-10: power by repeated multiplication** (NCERT Program 7-10 logic).

```python
# Program 2-10: function returning a value
def calcpow(number, power):
    result = 1
    for i in range(1, power + 1):
        result = result * number
    return result                 # send the answer back to the caller

base = int(input("Enter the base: "))
expo = int(input("Enter the exponent: "))
answer = calcpow(base, expo)      # returned value is stored
print(base, "raised to the power", expo, "is", answer)
```

Sample run:

```
Enter the base: 5
Enter the exponent: 4
5 raised to the power 4 is 625
```

**Four kinds of user defined functions** (by parameters and return value):

| Kind | Example from this chapter |
|---|---|
| No argument, no return value | `addnum()` (Program 2-3) |
| No argument, with return value | a function that reads input inside and returns it, e.g. `def getAge(): return int(input("Age: "))` |
| With argument(s), no return value | `calcFact(num)` (Program 2-7), `fullname(first, last)` (Program 2-8) |
| With argument(s), with return value | `calcpow(number, power)` (Program 2-10), `cyl(h, r)` (Program 2-2) |

### 2.3.4 Flow of execution

**Flow of execution** is the order in which Python executes the statements of a program. Python starts at the first statement and goes downward, one statement at a time. For functions:

1. When the interpreter meets a `def` statement, it reads the header and **remembers the function**, but **skips its body**.
2. When a **function call** is met, control **jumps to the first statement of the function body**. The arguments are passed to the parameters first.
3. The body runs until a `return` statement or the end of the body.
4. Control then **returns to the statement that made the call**. If the call is part of an expression or assignment, that statement is now completed using the returned value, and execution continues with the next statement.

![Flow of execution: the def header is read, then lines 4, 5 and 6 run; the call on line 6 jumps into the body (lines 2 and 3), and the returned value comes back to line 6 before line 7 runs](diagrams/c12-computer-science/ch02-flow-of-execution.svg)

NCERT's Figure 7.5 numbers the statements of a program in exactly this way. Because the body runs only when called, a call must come **after** the definition in the order of execution.

**Program 2-11: calling a function before defining it** (NCERT Program 7-11 logic).

```python
# Program 2-11: calling a function before it is defined
print("Before calling")
helloPython()                 # not yet defined at this point
def helloPython():
    print("I love Programming")
```

Output:

```
Before calling
Traceback (most recent call last):
  File "p11.py", line 3, in <module>
    helloPython()                 # not yet defined at this point
    ^^^^^^^^^^^
NameError: name 'helloPython' is not defined
```

The first line ran, so this is a **runtime** error. Moving the `def` above the call fixes it, and the output becomes `Before calling` / `I love Programming`.

**Program 2-12: returning more than one value** (NCERT Program 7-12 logic). A `return` statement may list several values separated by commas. Python **packs** them into a **tuple**. The caller can keep the tuple or **unpack** it into separate variables.

```python
# Program 2-12: returning more than one value
def calcAreaPeri(length, breadth):
    area = length * breadth
    perimeter = 2 * (length + breadth)
    return area, perimeter        # packed into a tuple

l = float(input("Enter length of the rectangle: "))
b = float(input("Enter breadth of the rectangle: "))
area, perimeter = calcAreaPeri(l, b)      # unpacked into two variables
print("Area is:", area)
print("Perimeter is:", perimeter)
print("Returned object:", calcAreaPeri(l, b), type(calcAreaPeri(l, b)))
```

Sample run:

```
Enter length of the rectangle: 45
Enter breadth of the rectangle: 66
Area is: 2970.0
Perimeter is: 222.0
Returned object: (2970.0, 222.0) <class 'tuple'>
```

**Program 2-13: traffic light using two functions** (NCERT Program 7-13 logic). One function can call another. Here `trafficLight()` reads the colour and calls `light()`, which returns a code 0, 1 or 2.

```python
# Program 2-13: traffic light using two functions
def trafficLight():
    signal = input("Enter the colour of the traffic light: ")
    if signal not in ("RED", "YELLOW", "GREEN"):
        print("Please enter a valid traffic light colour in CAPITALS")
    else:
        value = light(signal)         # call the second function
        if value == 0:
            print("STOP, your life is precious.")
        elif value == 1:
            print("PLEASE GO SLOW.")
        else:
            print("GO! Thank you for being patient.")

def light(colour):
    if colour == "RED":
        return 0
    elif colour == "YELLOW":
        return 1
    else:
        return 2

trafficLight()
print("SPEED THRILLS BUT KILLS")
```

Sample run:

```
Enter the colour of the traffic light: YELLOW
PLEASE GO SLOW.
SPEED THRILLS BUT KILLS
```

Notice that `trafficLight()` calls `light()` even though `light` is defined **below** it in the file. That is allowed, because by the time `trafficLight()` is **called** (second-last line), both `def` statements have already been executed.

## 2.4 Scope of a variable

The **scope** of a variable is the part of the program in which the variable can be used. A variable created inside a function is not the same as one created outside it, even if the two have the same name.

### (A) Global variable

A variable defined **outside all functions** (at the top level of the program) is a **global variable**. It can be **read** anywhere in the program after its creation, including inside functions.

### (B) Local variable

A variable created **inside a function** (including the function's parameters) is a **local variable**. It exists only while the function is running: it is created when the function is called and destroyed when the function returns. It **cannot be used outside** that function.

![Global and local scope: num is global and can be read inside myFunc1, while y is local to myFunc1 and gives a NameError outside](diagrams/c12-computer-science/ch02-scope.svg)

**Program 2-14: a local variable used outside its function** (NCERT Program 7-14 logic).

```python
# Program 2-14: a local variable cannot be used outside its function
num = 5                       # global variable
def myFunc1():
    y = num + 5               # y is local; the global num can be read
    print("Accessing num ->", num)
    print("Accessing y   ->", y)

myFunc1()
print("Accessing num outside ->", num)
print("Accessing y outside ->", y)    # error: y exists only inside myFunc1
```

Output:

```
Accessing num -> 5
Accessing y   -> 10
Accessing num outside -> 5
Traceback (most recent call last):
  File "p14.py", line 10, in <module>
    print("Accessing y outside ->", y)    # error: y exists only inside myFunc1
                                    ^
NameError: name 'y' is not defined
```

**The global keyword.** Reading a global variable inside a function is allowed, but **assigning** to it creates a new local variable instead. To change the global variable from inside a function, declare it first with **`global variable_name`**.

**Program 2-15: using global** (NCERT Program 7-15 logic).

```python
# Program 2-15: changing a global variable with the global keyword
num = 5
def myfunc1():
    global num                # refer to the global num, do not make a local one
    print("Accessing num =", num)
    num = 10                  # changes the global variable
    print("num reassigned =", num)

myfunc1()
print("Accessing num outside myfunc1 =", num)
```

Output:

```
Accessing num = 5
num reassigned = 10
Accessing num outside myfunc1 = 10
```

Points to note:

- Any variable assigned inside a function (without `global`) is local to that function.
- The same name may be used for a local and a global variable; inside the function, the local one is used.
- Use globals sparingly: a function that changes global variables is harder to test and reuse. Passing values as arguments and returning results is cleaner.

### (C) Shadowing and UnboundLocalError (CBSE syllabus addition)

**Shadowing.** If a function assigns to a name that also exists globally, it creates a separate local variable that **hides** the global one inside the function. The global is untouched.

```python
x = 50                        # global x
def show():
    x = 20                    # a NEW local x; it hides (shadows) the global one
    print("Inside :", x)

show()
print("Outside:", x)          # global x is untouched
```

Output:

```
Inside : 20
Outside: 50
```

**UnboundLocalError.** Python decides whether a name is local **for the whole function** before running it: if the name is assigned **anywhere** in the function body, it is local **everywhere** in that body. So using it before the assignment fails, even if a global variable with that name exists.

```python
count = 0
def increment():
    count = count + 1         # count is local here, but it has no value yet
    print(count)

increment()
```

```
UnboundLocalError: cannot access local variable 'count' where it is not associated with a value
```

The same error arises if `print(total)` comes first and `total = 200` comes later in the same function. The fix is either `global count` at the start of the function, or (better) passing the value in and returning the result: `def increment(c): return c + 1`.

## 2.5 Python Standard Library

Python comes with a large collection of ready-made functions and modules called the **standard library**. NCERT's Figure 7.7 classifies functions into three types:

1. **Built-in functions**, always available without any import (`print()`, `len()`, `abs()`).
2. **Functions defined in modules**, available after importing the module (`math.sqrt()`, `random.randint()`, `statistics.mean()`).
3. **User defined functions**, written by the programmer with `def`.

### 2.5.1 Built-in functions

Built-in functions are part of the interpreter, so they can be called directly. Grouped by use:

| Group | Built-in functions |
|---|---|
| Input / output | `input()`, `print()` |
| Data type conversion | `bool()`, `chr()`, `dict()`, `float()`, `int()`, `list()`, `ord()`, `set()`, `str()`, `tuple()` |
| Mathematical | `abs()`, `divmod()`, `max()`, `min()`, `pow()`, `sum()`, `round()` |
| Others | `len()`, `range()`, `type()`, `id()`, `help()`, `dir()`, `sorted()`, `eval()` |

**Table 7.1 (commonly used built-in functions), with tested examples:**

| Function | Returns | Example | Output |
|---|---|---|---|
| `abs(x)` | absolute value of x | `abs(-50)`, `abs(30.5)` | `50`, `30.5` |
| `divmod(x, y)` | tuple (x // y, x % y) | `divmod(19, 5)`, `divmod(-7, 2)` | `(3, 4)`, `(-4, 1)` |
| `max(seq)` or `max(x, y, ...)` | largest item | `max([1, 5, 3])`, `max('abc', 'abd')` | `5`, `'abd'` |
| `min(seq)` or `min(x, y, ...)` | smallest item | `min(4, 2, 9)` | `2` |
| `pow(x, y[, z])` | x raised to y; with z, (x ** y) % z | `pow(2, 3)`, `pow(2, 3, 5)`, `pow(2, -1)` | `8`, `3`, `0.5` |
| `sum(seq[, start])` | total of the items (plus start) | `sum([1, 2, 3])`, `sum([1, 2, 3], 10)` | `6`, `16` |
| `len(x)` | number of items | `len('Hello')` | `5` |
| `round(x[, n])` | x rounded to n decimal places | `round(3.14159, 2)`, `round(7.567, 1)` | `3.14`, `7.6` |

(`round(2.5)` gives `2` and `round(3.5)` gives `4`: Python rounds an exact half to the nearest **even** number.)

### 2.5.2 Module

A **module** is a Python file (`.py`) containing a group of related functions, variables and other definitions, which other programs can use. Splitting code into modules keeps related functions together and lets many programs reuse them.

#### (A) Built-in modules

To use a module, **import** it. The usual form is

```
import modulename1 [, modulename2, ...]
```

Then call its functions as `modulename.functionname()`, using the **dot notation**. A module needs to be imported only once in a program; importing it again has no further effect.

```python
import math
print(math.sqrt(144), math.pi)
```

Output:

```
12.0 3.141592653589793
```

Calling `sqrt(144)` without the module name after `import math` gives `NameError: name 'sqrt' is not defined`.

**math module (Table 7.2)** for mathematical work. All examples were run in Python 3.13.

| Function | Description | Example → output |
|---|---|---|
| `math.ceil(x)` | smallest integer ≥ x | `ceil(-9.7)` → `-9`; `ceil(9.7)` → `10`; `ceil(9)` → `9` |
| `math.floor(x)` | largest integer ≤ x | `floor(-4.5)` → `-5`; `floor(4.5)` → `4`; `floor(4)` → `4` |
| `math.fabs(x)` | absolute value as a float | `fabs(6.7)` → `6.7`; `fabs(-6.7)` → `6.7`; `fabs(-4)` → `4.0` |
| `math.factorial(x)` | x! for a non-negative integer | `factorial(5)` → `120` |
| `math.fmod(x, y)` | remainder of x/y with the sign of x, as a float | `fmod(4, 4.9)` → `4.0`; `fmod(4.9, 4.9)` → `0.0`; `fmod(-4.9, 2.5)` → about `-2.4` (printed `-2.4000000000000004`) |
| `math.gcd(x, y)` | greatest common divisor of integers | `gcd(10, 2)` → `2` |
| `math.pow(x, y)` | x raised to y, **always a float** | `pow(3, 2)` → `9.0`; `pow(4, 2.5)` → `32.0`; `pow(6.5, 2)` → `42.25`; `pow(5.5, 3.2)` → about `233.97` |
| `math.sqrt(x)` | square root of x ≥ 0, a float | `sqrt(144)` → `12.0`; `sqrt(.64)` → `0.8` |
| `math.sin(x)`, `math.cos(x)`, `math.tan(x)` | trigonometric ratios; **x in radians** | `sin(0)` → `0.0`; `sin(6)` → about `-0.279`; `cos(0)` → `1.0` |
| `math.log10(x)` | logarithm to base 10 | `log10(100)` → `2.0` |
| `math.radians(x)`, `math.degrees(x)` | convert degrees ↔ radians | `radians(180)` → `3.141592653589793` |
| constants | `math.pi`, `math.e` | `3.141592653589793`, `2.718281828459045` |

`math.sqrt(-1)` raises `ValueError: math domain error`; `math.factorial(-3)` raises `ValueError: factorial() not defined for negative values`.

**random module (Table 7.3)** generates random (strictly, pseudo-random) numbers, useful for games, simulations and lucky draws. Outputs change on every run.

| Function | Returns | Example |
|---|---|---|
| `random.random()` | a float in the range 0.0 ≤ x < 1.0 | one run gave `0.669200250269729` |
| `random.randint(x, y)` | an integer N with x ≤ N ≤ y (**both ends included**; needs x ≤ y) | `randint(3, 7)` → one of 3, 4, 5, 6, 7 |
| `random.randrange(y)` | an integer from 0 to y − 1 | `randrange(5)` → one of 0–4 |
| `random.randrange(x, y)` | an integer from x to y − 1 (**y excluded**, like range) | `randrange(2, 7)` → one of 2–6 |
| `random.randrange(x, y, step)` | a random item of `range(x, y, step)` | `randrange(10, 50, 5)` → one of 10, 15, ..., 45 |
| `random.choice(seq)` | a random item of a non-empty sequence | `choice(['a', 'b', 'c'])` |
| `random.shuffle(list)` | shuffles a list in place (returns None) | |

**statistics module (Table 7.4)** for simple statistics on a list or tuple of numbers.

| Function | Returns | Example → output |
|---|---|---|
| `statistics.mean(x)` | arithmetic mean | `mean([11, 24, 32, 45, 51])` → `32.6` |
| `statistics.median(x)` | middle value of the sorted data (average of the two middle values for an even count) | `median([11, 24, 32, 45, 51])` → `32`; `median([10, 20, 30, 40])` → `25.0` |
| `statistics.mode(x)` | most frequent value | `mode([11, 24, 11, 45, 11])` → `11`; `mode(("red", "blue", "red"))` → `'red'` |

**Seeing what a module contains.** `dir(modulename)` lists all the names defined in a module (NCERT's Figure 7.8 shows this list for `math`), and `help(modulename)` displays its documentation. `print(modulename.__doc__)` shows the module's docstring.

**Good programming practice:** import only the functions you actually need (see the from statement below) rather than everything, which saves memory, and keep imports at the top of the program so the reader can see at once which modules it depends on.

#### (B) From statement

Instead of loading the whole module, specific functions can be brought in directly:

```
from modulename import functionname [, functionname, ...]
from modulename import *
```

After `from math import sqrt`, the function is called **without** the module name: `sqrt(81)`. `from math import *` imports every public name. A module can also be given a short alias with `as`.

```python
from math import sqrt as root
print(root(81))
from math import *
print(floor(2.7), pi)
```

Output:

```
9.0
2 3.141592653589793
```

**import versus from-import (CBSE syllabus addition)**

| `import math` | `from math import sqrt` |
|---|---|
| Loads the module and creates one name, `math` | Brings only the named function(s) into the program |
| Call as `math.sqrt(25)` | Call as `sqrt(25)` |
| No clash with your own names: `math.sqrt` and your own `sqrt` can coexist | If your program also defines `sqrt`, whichever came later replaces the other |
| Clear where each function comes from | Shorter to type; `from math import *` can hide where a name came from |

#### Creating your own module

Any `.py` file is a module. Save related functions in a file such as `basic_math.py`, keep it **in the same folder** as the program that uses it, and import it by the file name **without** `.py`. A triple-quoted string at the very top of the file becomes the module's **docstring**.

**Program 2-16: the basic_math module and a program that uses it** (NCERT Program 7-16 logic).

File `basic_math.py`:

```python
"""
basic_math Module
*****************
This module contains basic arithmetic operations
that can be carried out on numbers.
"""
# Beginning of module
def addnum(x, y):
    return x + y

def subnum(x, y):
    return x - y

def multnum(x, y):
    return x * y

def divnum(x, y):
    if y == 0:
        print("Division by Zero Error")
    else:
        return x / y
# End of module
```

Program using it:

```
import basic_math              # file basic_math.py must be in the same folder
print(basic_math.__doc__)
a = basic_math.addnum(2, 5)
print(a)
print(basic_math.subnum(2, 5))
print(basic_math.multnum(2, 5))
print(basic_math.divnum(2, 5))
print(basic_math.divnum(2, 0))
```

Output:

```

basic_math Module
*****************
This module contains basic arithmetic operations
that can be carried out on numbers.

7
-3
10
0.4
Division by Zero Error
None
```

The last line is `None`: when y is 0, `divnum` prints a message but returns no value, so `print()` displays None. The same module can be used with `from basic_math import addnum, multnum` (then `addnum(10, 3)` gives 13) or `import basic_math as bm` (then `bm.subnum(10, 3)` gives 7). `dir(basic_math)`, ignoring the names that start with two underscores, lists `['addnum', 'divnum', 'multnum', 'subnum']`.

## Key terms

- **Function:** a named block of statements that performs a task when called.
- **Function header / body:** the `def` line ending in a colon / the indented statements below it.
- **Function call:** the statement or expression that runs a function, `name(arguments)`.
- **Parameter (formal parameter):** a variable in the function header that receives a value.
- **Argument (actual parameter):** the value passed in a function call.
- **Default parameter:** a parameter with a value in the header, used when the call omits it.
- **Positional argument:** matched to a parameter by position. **Keyword argument:** matched by name, `name=value`.
- **return statement:** ends the function and sends a value (or a tuple of values) back; without it the function returns None.
- **Void function:** a function that returns no value (returns None).
- **Flow of execution:** the order in which statements are executed, including jumps into and out of functions.
- **Scope:** the region of a program where a variable can be used. **Global variable:** defined outside all functions. **Local variable:** defined inside a function, exists only during the call.
- **global keyword:** lets a function assign to a global variable.
- **UnboundLocalError:** using a local variable in a function before it has been given a value.
- **Module:** a .py file of related definitions that can be imported. **Standard library:** the modules supplied with Python.
- **Docstring:** a triple-quoted string at the start of a function or module that documents it.

## Summary / Key points to remember

- Functions make programs readable, shorter, reusable and easier to divide among a team.
- Three types: built-in (always available), defined in modules (need import) and user defined (written with def).
- `def name(parameters):` then an indented body. The body runs only when the function is called, and a call must be executed after the def.
- Parameters in the header; arguments in the call. Argument expressions are evaluated before the call.
- Default parameters must come after non-default ones. Positional arguments must come before keyword arguments in a call.
- Immutable arguments cannot be changed by the function; mutable ones (lists, dictionaries) can be changed in place, and the caller sees it.
- `return a, b` returns a tuple; unpack it with `x, y = f()`. No return means the function returns None.
- A variable assigned inside a function is local unless declared `global`. Local variables vanish when the function ends. Using one outside gives NameError; using it before assignment inside gives UnboundLocalError.
- math: ceil, floor, fabs, factorial, fmod, gcd, pow (float), sqrt, sin, cos, tan, log10, pi, e. random: random, randint (both ends), randrange (end excluded). statistics: mean, median, mode.
- `import m` → call `m.f()`; `from m import f` → call `f()`.
- A module you write is just a .py file in the same folder, imported by its name without .py.

## Common mistakes in the exam

- Putting a default parameter before a non-default one: `def f(a=1, b):` is a SyntaxError.
- Writing a keyword argument before a positional one in a call: `f(a=1, 2)`.
- Forgetting that a function without `return` gives None, so `x = f()` stores None.
- Writing statements after `return` and expecting them to run.
- Assigning to a global variable inside a function without `global` (it becomes local, often causing UnboundLocalError).
- Saying a function can change an integer or string argument passed to it.
- Using `math.sin(30)` for 30 degrees; convert with `math.radians(30)` first.
- Saying `randrange(1, 6)` can give 6 (it cannot), or that `randint(1, 6)` cannot (it can).
- Saying `math.pow(2, 3)` is 8; it is 8.0 (built-in `pow(2, 3)` is 8).
- Calling `sqrt()` after `import math` without writing `math.`.
- Naming your own file `math.py` or `random.py`, which then hides the standard module of that name.

## NCERT exercise solutions

### Exercise

**1. Observe the following programs carefully, and identify the error.**

**a)**

```
def create (text, freq):
    for i in range (1, freq):
        print text
create(5) #function call
```

Errors: (i) `print text` is Python 2 style; in Python 3 print is a function, so it gives `SyntaxError: Missing parentheses in call to 'print'. Did you mean print(...)?`. (ii) After fixing print, the call passes only one argument for two parameters: `TypeError: create() missing 1 required positional argument: 'freq'`. Corrected:

```python
def create(text, freq):
    for i in range(1, freq):
        print(text)
create("Hello", 3)        # prints Hello twice (i = 1, 2)
```

**b)**

```
from math import sqrt,ceil
def calc():
    print cos(0)
calc() #function call
```

Errors: (i) `print cos(0)` needs brackets (same SyntaxError as above). (ii) Only `sqrt` and `ceil` were imported, so `cos` is unknown: `NameError: name 'cos' is not defined`. Corrected: `from math import sqrt, ceil, cos` and `print(cos(0))`, which prints `1.0`.

**c)**

```
mynum = 9
def add9():
    mynum = mynum + 9
    print mynum
add9() #function call
```

Errors: (i) `print mynum` needs brackets. (ii) Because `mynum` is assigned inside `add9`, it is local to the whole function, so reading it on the right of `=` fails: `UnboundLocalError: cannot access local variable 'mynum' where it is not associated with a value`. Corrected: add `global mynum` as the first line of the function body and write `print(mynum)`; the output is `18`.

**d)**

```
def findValue( vall = 1.1, val2, val3):
    final = (val2 + val3)/ vall
    print(final)
findvalue() #function call
```

Errors: (i) A parameter with a default value (`vall = 1.1`) comes before parameters without defaults: `SyntaxError: parameter without a default follows parameter with a default`. (ii) The call uses `findvalue` with a small v, but Python is case-sensitive: `NameError: name 'findvalue' is not defined. Did you mean: 'findValue'?`. (iii) The call passes no arguments for `val2` and `val3`. Corrected:

```python
def findValue(val2, val3, vall=1.1):
    final = (val2 + val3) / vall
    print(final)
findValue(4, 7)           # (4 + 7) / 1.1
```

Output: `10.0`.

**e)**

```
def greet():
    return("Good morning")
greet() = message #function call
```

Error: a function call cannot be on the left side of an assignment (it is not an l-value): `SyntaxError: cannot assign to function call here. Maybe you meant '==' instead of '='?`. Corrected: `message = greet()` and then `print(message)`, which prints `Good morning`.

**2. How is math.ceil(89.7) different from math.floor(89.7)?**

`math.ceil(x)` returns the smallest integer **greater than or equal to** x, so `math.ceil(89.7)` is **90**. `math.floor(x)` returns the largest integer **less than or equal to** x, so `math.floor(89.7)` is **89**. Ceil rounds up and floor rounds down (for negatives too: `ceil(-9.7)` is −9, `floor(-4.5)` is −5).

**3. Out of random() and randint(), which function should we use to generate random numbers between 1 and 5? Justify.**

`randint()` should be used: `random.randint(1, 5)` returns a whole number from 1 to 5, both included. `random()` takes no arguments and returns a float between 0.0 and 1.0 (excluding 1.0), so it cannot directly give integers 1 to 5; it would need extra work such as `int(random.random() * 5) + 1`.

**4. How is built-in function pow() different from function math.pow()? Explain with an example.**

| Built-in `pow()` | `math.pow()` |
|---|---|
| Available without import | Needs `import math` |
| Keeps integer type for integer inputs: `pow(2, 3)` → `8` | Always returns a float: `math.pow(2, 3)` → `8.0` |
| Takes an optional third argument: `pow(2, 3, 5)` → `3` (i.e. 8 % 5) | Takes exactly two arguments |

**5. Using an example, show how a function in Python can return multiple values.**

List the values after `return`, separated by commas; Python returns them as a tuple, which the caller can unpack. Program 2-12 above is the full example: `return area, perimeter` gave `(2970.0, 222.0)` for 45 and 66, and `area, perimeter = calcAreaPeri(l, b)` unpacked it. A shorter one:

```python
def minmax(nums):
    return min(nums), max(nums)

low, high = minmax([7, 2, 9, 4])
print(low, high)
print(minmax([7, 2, 9, 4]))
```

Output:

```
2 9
(2, 9)
```

**6. Differentiate between the following with the help of an example: a) Argument and Parameter b) Global and Local variable**

a) A **parameter** is the variable listed in the function **header**; it receives a value. An **argument** is the actual value given in the function **call**. In `def square(n): return n * n` and the call `square(7)`, `n` is the parameter and `7` is the argument.

b) A **global variable** is created outside all functions and can be read throughout the program. A **local variable** is created inside a function, exists only while the function runs and cannot be used outside it. In Program 2-14, `num = 5` is global and `y = num + 5` inside `myFunc1()` is local; printing `y` outside the function gave `NameError: name 'y' is not defined`.

**7. Does a function always return a value? Explain with an example.**

Yes, in Python every function returns something. If there is no `return` statement, or `return` is written without a value, the function returns **None** automatically. Such functions are called void functions because they return no useful value.

```python
def show(msg):
    print(msg)          # no return statement

x = show("Hi")
print(x)
```

Output:

```
Hi
None
```

### Activity-based questions

**1. Create a function login(uid, pwd) that accepts a user ID and password. Login succeeds for user ID "ADMIN" and password "St0rE@1" ("login successful"); after three wrong attempts display "account blocked".**

```python
# Activity 1: login with three attempts
def login(uid, pwd):
    """Return True if the user ID and password are correct."""
    return uid == "ADMIN" and pwd == "St0rE@1"

attempts = 0
while attempts < 3:
    uid = input("User ID : ")
    pwd = input("Password: ")
    if login(uid, pwd):
        print("login successful")
        break
    attempts += 1
    print("Wrong user ID or password. Attempts left:", 3 - attempts)
else:
    print("account blocked")      # runs only if the loop was never broken
```

Run 1 (wrong, then right):

```
User ID : admin
Password: 123
Wrong user ID or password. Attempts left: 2
User ID : ADMIN
Password: St0rE@1
login successful
```

Run 2 (three wrong attempts):

```
User ID : a
Password: b
Wrong user ID or password. Attempts left: 2
User ID : c
Password: d
Wrong user ID or password. Attempts left: 1
User ID : e
Password: f
Wrong user ID or password. Attempts left: 0
account blocked
```

The `else` attached to the `while` loop runs only when the loop ends without `break`, that is, after three failures.

**2. A store gives a festival discount: 5% on shopping of Rs 500 to below 1000, 8% on 1000 to below 2000, 10% on 2000 and above, plus an additional 5% for members. Write a function that takes the shopping amount and returns the discount and the net payable amount (Net = Total − Discount).**

```python
# Activity 2: festival discount
def festivalDiscount(amount, member):
    if amount >= 2000:
        rate = 10
    elif amount >= 1000:
        rate = 8
    elif amount >= 500:
        rate = 5
    else:
        rate = 0
    if member == 'Y':
        rate = rate + 5              # extra 5% for members
    discount = amount * rate / 100
    net = amount - discount
    return discount, net

amt = float(input("Total shopping amount (Rs): "))
mem = input("Member of the store? (Y/N): ").upper()
d, n = festivalDiscount(amt, mem)
print("Discount (Rs):", d)
print("Net payable amount (Rs):", n)
```

Three runs:

```
Total shopping amount (Rs): 1500
Member of the store? (Y/N): y
Discount (Rs): 195.0
Net payable amount (Rs): 1305.0

Total shopping amount (Rs): 2500
Member of the store? (Y/N): N
Discount (Rs): 250.0
Net payable amount (Rs): 2250.0

Total shopping amount (Rs): 300
Member of the store? (Y/N): Y
Discount (Rs): 15.0
Net payable amount (Rs): 285.0
```

(Here the member's extra 5% is given on every bill; if the store means it only for bills that already get a discount, test `rate > 0` before adding 5.)

**3. "Play and learn": write a program with user defined functions that helps young children master two- and three-letter English words and the addition of single-digit numbers.**

The word game hides one letter of a short word for the child to complete; the addition game asks sums of two random digits. Each function returns the score.

```python
# Activity 3: "Play and learn" for young children
import random

WORDS = ['at', 'in', 'up', 'on', 'cat', 'dog', 'sun', 'bat', 'pen', 'cup']

def wordGame(rounds):
    """Show a word with one letter hidden; the child types the full word."""
    score = 0
    for i in range(rounds):
        word = random.choice(WORDS)
        pos = random.randint(0, len(word) - 1)        # letter to hide
        puzzle = word[:pos] + '_' + word[pos + 1:]
        answer = input("Complete the word " + puzzle + " : ")
        if answer.lower() == word:
            print("Well done!")
            score += 1
        else:
            print("Oops! The word is", word)
    return score

def additionGame(rounds):
    """Ask sums of two single-digit numbers."""
    score = 0
    for i in range(rounds):
        a = random.randint(0, 9)
        b = random.randint(0, 9)
        answer = int(input(str(a) + " + " + str(b) + " = "))
        if answer == a + b:
            print("Correct!")
            score += 1
        else:
            print("Not quite. The answer is", a + b)
    return score

print("1. Words   2. Addition")
choice = input("Choose a game: ")
if choice == '1':
    s = wordGame(3)
else:
    s = additionGame(3)
print("You scored", s, "out of 3")
```

Two sample runs (the questions are random, so yours will differ):

```
1. Words   2. Addition
Choose a game: 1
Complete the word _og : dog
Well done!
Complete the word su_ : sum
Oops! The word is sun
Complete the word _t : at
Well done!
You scored 2 out of 3

1. Words   2. Addition
Choose a game: 2
3 + 9 = 12
Correct!
8 + 2 = 10
Correct!
5 + 9 = 13
Not quite. The answer is 14
You scored 2 out of 3
```

**4. The series 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, ... starts with 1 and 1, and each later number is the sum of the previous two (the Fibonacci sequence). Write a function to generate it.**

```python
# Activity 4: Fibonacci series
def fibonacci(n):
    """Return a list of the first n Fibonacci numbers."""
    series = []
    a, b = 1, 1                  # the first two terms
    for i in range(n):
        series.append(a)
        a, b = b, a + b          # next term = sum of the previous two
    return series

terms = int(input("How many terms? "))
print(fibonacci(terms))
```

Sample run:

```
How many terms? 10
[1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
```

**5. Create a menu-driven calculator using user defined functions for a) +, −, ×, ÷ b) log10(x), sin(x), cos(x).**

```python
# Activity 5: menu-driven calculator
import math

def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b == 0:
        return "Error: division by zero"
    return a / b

def menu():
    print("1.Add 2.Subtract 3.Multiply 4.Divide 5.log10 6.sin 7.cos 0.Exit")

while True:
    menu()
    ch = int(input("Your choice: "))
    if ch == 0:
        print("Bye")
        break
    elif 1 <= ch <= 4:
        x = float(input("First number : "))
        y = float(input("Second number: "))
        if ch == 1:
            print("Result:", add(x, y))
        elif ch == 2:
            print("Result:", subtract(x, y))
        elif ch == 3:
            print("Result:", multiply(x, y))
        else:
            print("Result:", divide(x, y))
    elif ch == 5:
        x = float(input("Number (> 0): "))
        print("log10 =", math.log10(x))
    elif ch in (6, 7):
        deg = float(input("Angle in degrees: "))
        rad = math.radians(deg)          # sin() and cos() need radians
        if ch == 6:
            print("sin =", round(math.sin(rad), 4))
        else:
            print("cos =", round(math.cos(rad), 4))
    else:
        print("Invalid choice")
```

Sample run (menu lines shortened to "..." after the first):

```
1.Add 2.Subtract 3.Multiply 4.Divide 5.log10 6.sin 7.cos 0.Exit
Your choice: 1
First number : 12
Second number: 8
Result: 20.0
...
Your choice: 4
First number : 7
Second number: 0
Result: Error: division by zero
...
Your choice: 5
Number (> 0): 1000
log10 = 3.0
...
Your choice: 6
Angle in degrees: 30
sin = 0.5
...
Your choice: 7
Angle in degrees: 60
cos = 0.5
...
Your choice: 0
Bye
```

### Suggested lab exercises

**1. Check the divisibility of a number by 7, the number being passed as a parameter to a user defined function.**

```python
# Lab 1: divisibility by 7
def divisibleBy7(num):
    if num % 7 == 0:
        print(num, "is divisible by 7")
    else:
        print(num, "is not divisible by 7")

n = int(input("Enter a number: "))
divisibleBy7(n)
```

Two runs:

```
Enter a number: 343
343 is divisible by 7
Enter a number: 100
100 is not divisible by 7
```

**2. A user defined function accepts a name and gender (M for Male, F for Female) and prefixes Mr/Ms accordingly.**

```python
# Lab 2: prefix Mr/Ms according to gender
def addPrefix(name, gender):
    if gender.upper() == 'M':
        return "Mr " + name
    elif gender.upper() == 'F':
        return "Ms " + name
    else:
        return name               # unknown code: no prefix

name = input("Enter name: ")
g = input("Enter gender (M/F): ")
print(addPrefix(name, g))
```

Two runs:

```
Enter name: Rohan Mehta
Enter gender (M/F): M
Mr Rohan Mehta
Enter name: Kavya Iyer
Enter gender (M/F): f
Ms Kavya Iyer
```

**3. A user defined function accepts the coefficients a, b, c of a quadratic equation and calculates its determinant b² − 4ac (the discriminant). Output whether it is positive, zero or negative.**

```python
# Lab 3: discriminant (determinant) of a quadratic equation ax^2 + bx + c = 0
def discriminant(a, b, c):
    return b * b - 4 * a * c

a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))
d = discriminant(a, b, c)
print("Determinant (b*b - 4ac) =", d)
if d > 0:
    print("Positive: two distinct real roots")
elif d == 0:
    print("Zero: two equal real roots")
else:
    print("Negative: no real roots")
```

Runs for (1, −5, 6), (1, 4, 4) and (2, 1, 3):

```
Determinant (b*b - 4ac) = 1.0
Positive: two distinct real roots
Determinant (b*b - 4ac) = 0.0
Zero: two equal real roots
Determinant (b*b - 4ac) = -23.0
Negative: no real roots
```

**4. A school has given token IDs 1 to 600 to parents for a lucky draw. Write a program (using the random module) that picks the winning token.**

```python
# Lab 4: lucky draw among token IDs 1 to 600
import random

def luckyDraw():
    return random.randint(1, 600)     # both 1 and 600 are possible

print("The lucky token ID is", luckyDraw())
```

Two runs gave:

```
The lucky token ID is 8
The lucky token ID is 266
```

`randint(1, 600)` is right because both ends are included; `randrange(1, 600)` would never pick 600.

**5. Accept principal, rate, time and the number of times interest is compounded per year, and calculate compound interest. (CI = P(1 + r/n)^(nt) − P)**

```python
# Lab 5: compound interest
def compoundInterest(p, r, t, n):
    """p principal, r rate % per year, t years, n compoundings per year"""
    amount = p * (1 + r / (100 * n)) ** (n * t)
    return amount - p

p = float(input("Principal (Rs): "))
r = float(input("Rate (% per annum): "))
t = float(input("Time (years): "))
n = int(input("Times compounded per year: "))
ci = compoundInterest(p, r, t, n)
print("Compound interest (Rs):", round(ci, 2))
```

Runs for Rs 10000 at 10% for 2 years, compounded yearly and then quarterly:

```
Compound interest (Rs): 2100.0
Compound interest (Rs): 2184.03
```

(r is entered as a percentage, so the formula uses r/100.)

**6. A user defined function accepts 2 numbers; if number 1 is less than number 2 they are swapped and returned, otherwise returned in the same order.**

```python
# Lab 6: swap if the first number is smaller
def swapIfSmaller(num1, num2):
    if num1 < num2:
        return num2, num1        # swapped order
    return num1, num2            # same order

a = int(input("Number 1: "))
b = int(input("Number 2: "))
a, b = swapIfSmaller(a, b)
print("Returned order:", a, b)
```

Runs with (12, 45) and (45, 12): both print `Returned order: 45 12`.

**7. Write user defined functions to calculate area, perimeter or surface area (whichever applies) of a square, rectangle, triangle, circle and cylinder. The functions accept values as parameters and return the result. Put them in a module, import it and use the functions.**

Module file `shapes.py`:

```python
"""shapes: area, perimeter and surface area of common shapes"""
import math

def square_area(side):
    return side * side

def square_perimeter(side):
    return 4 * side

def rectangle_area(length, breadth):
    return length * breadth

def rectangle_perimeter(length, breadth):
    return 2 * (length + breadth)

def triangle_area(a, b, c):
    s = (a + b + c) / 2                    # Heron's formula
    return math.sqrt(s * (s - a) * (s - b) * (s - c))

def triangle_perimeter(a, b, c):
    return a + b + c

def circle_area(r):
    return math.pi * r * r

def circle_perimeter(r):
    return 2 * math.pi * r                 # circumference

def cylinder_surface_area(r, h):
    return 2 * math.pi * r * (r + h)       # total surface area
```

Program in the same folder:

```
import shapes

print("Square side 5       : area", shapes.square_area(5), "perimeter", shapes.square_perimeter(5))
print("Rectangle 8 x 3     : area", shapes.rectangle_area(8, 3), "perimeter", shapes.rectangle_perimeter(8, 3))
print("Triangle 3, 4, 5    : area", shapes.triangle_area(3, 4, 5), "perimeter", shapes.triangle_perimeter(3, 4, 5))
print("Circle r = 7        : area", round(shapes.circle_area(7), 2), "circumference", round(shapes.circle_perimeter(7), 2))
print("Cylinder r = 7, h = 10: total surface area", round(shapes.cylinder_surface_area(7, 10), 2))
```

Output:

```
Square side 5       : area 25 perimeter 20
Rectangle 8 x 3     : area 24 perimeter 22
Triangle 3, 4, 5    : area 6.0 perimeter 12
Circle r = 7        : area 153.94 circumference 43.98
Cylinder r = 7, h = 10: total surface area 747.7
```

**8. Create a GK quiz of five questions displayed in random order. A function score() calculates the score and a function remark(scorevalue) displays: 5 Outstanding, 4 Excellent, 3 Good, 2 Read more to score more, 1 Needs to take interest, 0 General knowledge will always help you. Take it seriously.**

```python
# Lab 8: GK quiz with random question order
import random

QUIZ = [("Capital of India", "new delhi"),
        ("Largest planet of the solar system", "jupiter"),
        ("National animal of India", "tiger"),
        ("Number of states in India", "28"),
        ("Gas that plants absorb", "carbon dioxide")]

def score(questions):
    """Ask the questions in random order and return the number answered correctly."""
    marks = 0
    order = list(range(len(questions)))
    random.shuffle(order)                     # random order of question numbers
    for i in order:
        question, correct = questions[i]
        reply = input(question + "? ")
        if reply.strip().lower() == correct:
            marks += 1
    return marks

def remark(scorevalue):
    remarks = {5: "Outstanding", 4: "Excellent", 3: "Good",
               2: "Read more to score more", 1: "Needs to take interest",
               0: "General knowledge will always help you. Take it seriously."}
    print("Remark:", remarks[scorevalue])

s = score(QUIZ)
print("Your score:", s, "/ 5")
remark(s)
```

Sample run (order is random):

```
Number of states in India? 28
Gas that plants absorb? Carbon dioxide
Capital of India? New Delhi
National animal of India? Lion
Largest planet of the solar system? Jupiter
Your score: 4 / 5
Remark: Excellent
```

### Case study-based questions

**7.1 Convert all the functionality of the Student Management Information System (SMIS) from Chapters 5 and 6 into user defined functions. 7.2 Add a function that accepts the total number of working days in a month and checks whether the student has short attendance (attendance = days present / working days). If attendance is below 78% it returns 1 (short), otherwise 0.**

In Chapters 5 and 6 the SMIS accepted a student's details and marks in five subjects and calculated the total, percentage and grade through a menu. Each of those jobs becomes a function below; `shortAttendance()` answers 7.2.

```python
# Case study 7.1 and 7.2: Student Management Information System (SMIS) using functions
def acceptDetails():
    """Read and return a student's details as a dictionary."""
    student = {}
    student['roll'] = int(input("Roll number: "))
    student['name'] = input("Name: ")
    student['class'] = input("Class and section: ")
    marks = []
    for i in range(5):
        marks.append(float(input("Marks in subject " + str(i + 1) + ": ")))
    student['marks'] = marks
    student['present'] = int(input("Days present this month: "))
    return student

def total(marks):
    return sum(marks)

def percentage(marks):
    return total(marks) / len(marks)       # each subject out of 100

def grade(pct):
    if pct >= 90:
        return 'A'
    elif pct >= 75:
        return 'B'
    elif pct >= 60:
        return 'C'
    elif pct >= 33:
        return 'D'
    else:
        return 'Reappear'

def shortAttendance(present, workingDays):
    """7.2: return 1 if attendance is below 78%, else 0."""
    attendance = present / workingDays * 100
    if attendance < 78:
        return 1
    return 0

def display(student, workingDays):
    pct = percentage(student['marks'])
    print("----- Report -----")
    print("Roll:", student['roll'], " Name:", student['name'], " Class:", student['class'])
    print("Total:", total(student['marks']), " Percentage:", round(pct, 2), " Grade:", grade(pct))
    if shortAttendance(student['present'], workingDays) == 1:
        print("Attendance: SHORT (defaulter)")
    else:
        print("Attendance: not short")

students = []
while True:
    print("1. Add student  2. Show reports  3. Exit")
    choice = input("Choice: ")
    if choice == '1':
        students.append(acceptDetails())
    elif choice == '2':
        days = int(input("Total working days in the month: "))
        for s in students:
            display(s, days)
    elif choice == '3':
        break
    else:
        print("Invalid choice")
```

Test run: two students were added (Priya Nair, roll 7, marks 88, 92, 79, 95, 85, present 18 days; Arjun Das, roll 12, marks 55, 61, 48, 70, 66, present 24 days), then reports were shown for 25 working days:

```
----- Report -----
Roll: 7  Name: Priya Nair  Class: XI-A
Total: 439.0  Percentage: 87.8  Grade: B
Attendance: SHORT (defaulter)
----- Report -----
Roll: 12  Name: Arjun Das  Class: XI-A
Total: 300.0  Percentage: 60.0  Grade: C
Attendance: not short
```

18/25 = 72% is below 78%, so Priya's attendance is short; 24/25 = 96% is not. (The grade cut-offs used here are sample values; use the criteria table of your SMIS case study.)

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** Find the output and explain: `x = 10`; `def change(y, z=5):` with body `global x`, `x = x + y`, `y = y * 2`, `return y + z`; then `a = 3`, `print(change(a), x, a)` and `print(change(a, z=1), x)`.

::: solve
Step: In the first print, change(a) is evaluated first: y = 3, z takes its default 5. Because of `global x`, x becomes 10 + 3 = 13.
Step: y becomes 6 locally and 6 + 5 = 11 is returned; then x is read (13) and a is still 3, since an int argument cannot be changed. Line 1: 11 13 3.
Step: In the second call z = 1 by keyword. x becomes 13 + 3 = 16, y is 6, and 6 + 1 = 7 is returned.
Step: Line 2: 7 16.
Answer: The output is `11 13 3` on the first line and `7 16` on the second. The parameter z has a default value 5, used in the first call and overridden by the keyword argument z=1 in the second. The `global x` statement makes the function change the global x, so it grows from 10 to 13 and then to 16. The parameter y is local: doubling it does not affect the caller's a, which stays 3 because integers are immutable. Print evaluates its arguments left to right, so the function runs before x is read.
:::

**Q2.** A student writes `count = 0`, then `def tally():` with the body `count += 1`, and calls `tally()`. Explain the error and give two ways to correct it.

::: solve
Step: `count += 1` is an assignment to count inside tally(), so Python treats count as a local variable for the whole function.
Step: The statement must first read the local count, which has not been given a value yet.
Step: So Python raises UnboundLocalError: cannot access local variable 'count' where it is not associated with a value. The global count = 0 is not used.
Step: Fix 1: write `global count` as the first statement of tally(). Fix 2: pass and return, `def tally(c): return c + 1` with `count = tally(count)`.
Answer: The call fails with UnboundLocalError. Any variable that is assigned anywhere inside a function is local to that function, unless declared global. Here `count += 1` means `count = count + 1`, so count is local, and reading it before it has a value is an error, even though a global variable with the same name exists. One correction is to add `global count` at the start of the function, which makes the assignment change the global variable. A cleaner correction is to pass count as an argument and return the new value, avoiding global variables altogether.
:::

### Long answer question (5 marks)

**Q3.** Write a program with (i) a function `analyse(marks)` that returns the highest, lowest and mean of a list of marks, using the statistics module for the mean, and (ii) a function `result(m, cutoff=33)` that returns "Pass" or "Fail". Use them for the list [78, 45, 92, 30, 66], printing each mark's result with the default cut-off and with a cut-off of 50. Explain the function concepts used.

::: solve
Step: Import statistics; define analyse(marks) to return max(marks), min(marks), statistics.mean(marks), which Python packs into one tuple.
Step: Define result(m, cutoff=33) with a default parameter; return "Pass" if m >= cutoff, else "Fail".
Step: Unpack with `high, low, avg = analyse(scores)` and print the three values: 92, 30 and 62.2.
Step: Loop over scores and print m, result(m) and result(m, cutoff=50); 45 passes at 33 but fails at 50, and 30 fails both.
Step: Identify the concepts: module function, multiple return values, default and keyword arguments, local variables.
Answer: Program: `import statistics`. `def analyse(marks): return max(marks), min(marks), statistics.mean(marks)`. `def result(m, cutoff=33):` with body `if m >= cutoff: return "Pass"` and then `return "Fail"`. Main part: `scores = [78, 45, 92, 30, 66]`, `high, low, avg = analyse(scores)`, `print("Highest:", high, "Lowest:", low, "Mean:", avg)`, then `for m in scores: print(m, result(m), result(m, cutoff=50))`.
Answer: Output: "Highest: 92 Lowest: 30 Mean: 62.2", then 78 Pass Pass, 45 Pass Fail, 92 Pass Pass, 30 Fail Fail and 66 Pass Pass. The mean is 310/5 = 62.2. The mark 45 passes with the default cut-off of 33 but fails when the cut-off is raised to 50.
Answer: Concepts used: statistics.mean is a function defined in a module, made available by import and called with dot notation, while max and min are built-in functions. analyse returns three values, which Python packs into a tuple; the caller unpacks it into high, low and avg. cutoff is a default parameter, so result(m) uses 33, while result(m, cutoff=50) overrides it with a keyword argument; the default parameter is placed after the non-default one, as required. marks, m and cutoff are local to their functions, and the list is only read, never modified.
:::

## Practice questions

1. (1 mark) What does a function return if it has no return statement?
2. (1 mark) Which is correct: `def f(a=2, b):` or `def f(a, b=2):`?
3. (1 mark) What is the output of `import math` followed by `print(math.ceil(4.0001), math.floor(-0.5))`?
4. (2 marks) Find the output: `def f(a, b=2, c=3): return a * b + c` then `print(f(1), f(1, 5), f(1, c=10), f(c=1, a=2, b=0))`.
5. (2 marks) Differentiate between `import random` and `from random import randint` with an example call.
6. (2 marks) Find the output: `t = 'cbse'`, `def show(s):` with body `s = s.upper()` and `return s`, then `print(show(t), t)`.
7. (3 marks) Find the output and explain: `def g(L):` with body `L.append(len(L))`, `L = [0]`, `L.append(9)`, `return L`; then `M = [5, 6]`, `N = g(M)`, `print(M, N)`.
8. (3 marks, possible outputs) `import random`, `colours = ['RED', 'GREEN', 'BLUE', 'YELLOW']`, `start = random.randint(1, 2)`, then `for i in range(start, 4): print(colours[i], end='#')`. Which outputs are possible? (a) `RED#GREEN#` (b) `GREEN#BLUE#YELLOW#` (c) `BLUE#YELLOW#` (d) `YELLOW#`
9. (3 marks) Write a function `countVowels(s)` that returns the number of vowels in the string s, and call it.
10. (4 marks, case-based) A canteen app has `prices = {'samosa': 15, 'tea': 10, 'sandwich': 30}`. Write (a) a function `bill(order)` that takes a dictionary of item: quantity and returns the total; (b) a call for 2 samosas and 1 tea; (c) a default parameter `discount=0` (percent) added to bill; (d) state whether bill can change the `order` dictionary passed to it.
11. (5 marks) Create a module `conversions.py` with functions `c_to_f(c)` and `km_to_miles(km)` (1 km = 0.621371 miles). Write a program that imports it in two different ways and uses both functions.

### Answers

1. It returns `None`.
2. `def f(a, b=2):`. A default parameter cannot be followed by a non-default one; `def f(a=2, b):` is a SyntaxError.
3. `5 -1`. ceil rounds 4.0001 up to 5; floor rounds −0.5 down to −1.
4. `5 8 12 1`. f(1) = 1×2+3; f(1, 5) = 1×5+3; f(1, c=10) = 1×2+10; f(c=1, a=2, b=0) = 2×0+1.
5. `import random` loads the module, and functions are called with the module name: `random.randint(1, 6)`. `from random import randint` brings only that function into the program, and it is called directly: `randint(1, 6)`. Other functions of the module (such as `random.random()`) are not available after the from-import alone.
6. `CBSE cbse`. Strings are immutable; the function creates a new uppercase string and returns it, while t is unchanged.
7. `[5, 6, 2] [0, 9]`. L first refers to the same list as M, so `L.append(len(L))` appends 2 to M itself. Then `L = [0]` makes L refer to a brand-new list; appending 9 changes only that new list, which is returned into N.
8. (b) and (c). start can be only 1 or 2 (randint includes both ends). With start 1 the loop prints indices 1–3: `GREEN#BLUE#YELLOW#`; with start 2: `BLUE#YELLOW#`. RED (index 0) can never print, and the loop always reaches index 3, so (d) is impossible too.
9. 
```python
def countVowels(s):
    count = 0
    for ch in s.lower():
        if ch in 'aeiou':
            count += 1
    return count

print(countVowels("Functions In Python"))
```
Output: `5` (u, i, o, I, o).
10. 
```python
prices = {'samosa': 15, 'tea': 10, 'sandwich': 30}

def bill(order, discount=0):              # (a) and (c)
    total = 0
    for item, qty in order.items():
        total += prices[item] * qty
    return total - total * discount / 100

print(bill({'samosa': 2, 'tea': 1}))                 # (b)
print(bill({'samosa': 2, 'tea': 1}, discount=10))
```
Output:
```
40.0
36.0
```
(d) A dictionary is mutable, so bill could change `order` in place (for example with `order['tea'] = 0`); this function only reads it, so the caller's dictionary is unchanged.
11. File `conversions.py`:
```python
"""Simple unit conversions"""
def c_to_f(c):
    return c * 9 / 5 + 32

def km_to_miles(km):
    return km * 0.621371
```
Program in the same folder:
```
import conversions
print(conversions.c_to_f(100), conversions.c_to_f(37))
from conversions import km_to_miles
print(round(km_to_miles(42.195), 2))
```
Output:
```
212.0 98.6
26.22
```
