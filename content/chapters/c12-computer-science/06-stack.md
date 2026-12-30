---
title: Stack
chapter: 6
summary: Data structures and the stack (LIFO), PUSH and POP with overflow and underflow, a list-based stack in Python, infix/prefix/postfix notation, infix-to-postfix conversion and postfix evaluation, and CBSE-style stack programs.
---
## Chapter coverage

- ✅ 3.1 Introduction · what a data structure is, common data structures, linear and non-linear
- ✅ 3.2 Stack · LIFO principle, real-life examples · 3.2.1 Applications of stack
- ✅ 3.3 Operations on Stack · PUSH, POP, overflow, underflow, TOP/PEEK, isEmpty, size, display
- ✅ 3.4 Implementation of Stack in Python · every function of the NCERT program tested · full menu-driven version
- ✅ 3.5 Notations for Arithmetic Expressions · infix, prefix (Polish), postfix (reverse Polish), comparison table
- ✅ 3.6 Conversion from Infix to Postfix Notation · algorithm · fully traced tables for the NCERT example and two more · Python program
- ✅ 3.7 Evaluation of Postfix Expression · algorithm · traced tables · Python program
- ✅ CBSE syllabus addition · CBSE-style stack programs (5 tested programs: even numbers, long names, dictionary with marks > 75, records with a condition, words starting with a vowel)
- ✅ NCERT exercise solutions (all 7 questions, every part)
- ✅ NCERT Think and Reflect boxes (function calls, memory, infix to prefix, prefix evaluation)

> **CBSE 2026-27:** Stack is part of Unit 1, Computational Thinking and Programming-2 (40 marks). The syllabus says "Data Structure: Stack, operations on stack (push and pop), implementation of stack using list". In the board paper this almost always appears as a 3-mark question asking you to write two user-defined functions, a PUSH function that pushes elements meeting a condition (from a list, a dictionary or a list of records) and a POP function that pops and displays them and prints a message when the stack is empty. Infix/postfix conversion and evaluation are in the NCERT chapter and are useful for understanding, but the board question is mainly the Python program.

## 3.1 Introduction

In Class XI you stored data in lists, tuples, dictionaries and strings. Each of these is a way of **organising** data in memory. When data is organised in a particular way so that it can be stored, accessed and changed efficiently, that arrangement is called a **data structure**.

A data structure is not only a way of storing values. It also defines:

- how the elements are related to each other (one after another, in a hierarchy, in a network), and
- which **operations** are allowed on them (insert, delete, search, traverse, sort) and how they behave.

Choosing the right data structure makes a program simpler and faster. A dictionary is perfect for looking up a phone number by name; it would be a poor choice for keeping the order in which customers arrived.

Commonly used data structures:

| Data structure | Idea in one line |
|---|---|
| Array / list | Elements stored in sequence and accessed by position (index) |
| Stack | Elements added and removed only at one end, the top |
| Queue | Elements added at one end (rear) and removed from the other (front) |
| Linked list | Elements (nodes) connected by links, each pointing to the next |
| Tree | Elements arranged in a hierarchy (parent and children) |
| Graph | Elements (vertices) connected by edges in any pattern |

**Linear and non-linear data structures.** In a **linear** data structure the elements form a sequence: every element (except the first and last) has exactly one element before it and one after it. Lists, stacks, queues and linked lists are linear. In a **non-linear** data structure an element can be connected to several others, as in trees and graphs.

This chapter studies the stack. The queue is studied in the next NCERT chapter, but it is not part of the CBSE 083 exam syllabus.

## 3.2 Stack

Think of a pile of plates in a school canteen. A washed plate is always placed on the top of the pile, and a student always takes the plate from the top. The plate placed last is the one taken first; the plate at the bottom was placed first and will be taken last. A stack in programming works in exactly this way.

A **stack** is a linear data structure in which elements are inserted and deleted at **only one end**, called the **top** of the stack. The other end, the **bottom**, is never touched directly. Because the element inserted last is the first one to be removed, a stack follows the **LIFO** principle: **Last In, First Out**. (Some books say FILO: First In, Last Out. It means the same thing.)

Everyday examples of the LIFO arrangement:

- a pile of plates, books or folded clothes,
- bangles worn on a wrist: the bangle put on last comes off first,
- a stack of chairs or glasses kept one inside another,
- a tube of tennis balls closed at one end.

In each case, to reach an item in the middle you must first remove everything above it.

![Stack states during PUSH and POP: the element pushed last is popped first](diagrams/c12-computer-science/ch06-push-pop.svg)

The diagram shows a stack, starting empty, after PUSH 10, PUSH 20, PUSH 30, one POP and PUSH 40. Note how POP removes 30, the element pushed most recently, and how the top moves up and down with each operation.

### 3.2.1 Applications of Stack

Real-life situations that follow LIFO were listed above. In computing, stacks are used wherever the most recent item must be dealt with first:

- **Reversing a string or a list.** Push every character, then pop them all; they come out in reverse order (NCERT Exercise Q3).
- **Undo and redo in editors.** A text or image editor pushes every change onto a stack. Undo pops the most recent change and reverses it. A second stack holds undone changes so that redo can bring them back.
- **Back button of a web browser.** Each page you leave is pushed onto a history stack; pressing Back pops the most recently visited page.
- **Matching parentheses.** While a compiler or interpreter reads an expression such as `((2+3)*(4/2))+2`, it pushes every `(` and pops one for every `)`. If a `)` arrives when the stack is empty, or `(` symbols are left over at the end, the brackets are unbalanced (NCERT Exercise Q4).
- **Converting and evaluating expressions.** Infix expressions are converted to postfix, and postfix expressions are evaluated, using a stack (Sections 3.6 and 3.7).
- **Function calls.** When a function calls another, the details of the caller (where to return, its local variables) are pushed onto the **call stack**; when the called function finishes, they are popped so that the caller continues. You saw this call stack in the Exception Handling chapter, where Python searches it for an exception handler.

## 3.3 Operations on Stack

Only two operations change a stack, and both work at the top.

### PUSH

**PUSH** inserts a new element at the top of the stack. The new element becomes the top; the previous top is now just below it.

A stack built in a fixed-size memory area can become full. Trying to PUSH onto a **full** stack is an error called **overflow**. (A Python list grows automatically, so a list-based stack overflows only when the computer runs out of memory. In programs we may fix a maximum size, as in the menu-driven program below, to see overflow in action.)

### POP

**POP** removes the element at the top of the stack and (usually) returns it. The element just below it becomes the new top.

Trying to POP from an **empty** stack is an error called **underflow**. A program must therefore check whether the stack is empty before popping. (In Python, `[].pop()` raises `IndexError: pop from empty list`, which is exactly an underflow.)

### Supporting operations

| Operation | What it does | Changes the stack? |
|---|---|---|
| `isEmpty` | Returns True if the stack has no elements | No |
| `TOP` / `PEEK` | Returns the top element without removing it | No |
| `size` | Returns the number of elements | No |
| `display` | Shows all elements, usually from top to bottom | No |
| `isFull` | For a fixed-size stack, returns True if no more space | No |

**Overflow vs underflow at a glance**

| | Overflow | Underflow |
|---|---|---|
| Happens during | PUSH | POP (or PEEK) |
| Condition | stack is full | stack is empty |
| How to avoid | check `isFull` (or size limit) before pushing | check `isEmpty` before popping |

## 3.4 Implementation of Stack in Python

Python has no separate stack type, but a **list** makes an excellent stack:

- `append(x)` adds `x` at the end of the list → use the **end of the list as the top**, so `append()` is PUSH.
- `pop()` with no argument removes and returns the last element → it is POP.
- `L[-1]` (or `L[len(L)-1]`) is the top element → PEEK.
- `len(L)` is the size, and `len(L) == 0` (or `L == []`) tests for an empty stack.

Why use the end and not the beginning? `append()` and `pop()` at the end are fast, while `insert(0, x)` and `pop(0)` have to shift every other element. Also, the index of the top is simply `len(L) - 1`.

The NCERT program builds a stack of glasses (each glass is just a string such as `'glass1'`). Each operation is written as a separate function that receives the list as a parameter. The logic below follows NCERT; the comments and minor wording are our own.

```python
# Stack of glasses implemented with a Python list (logic of the NCERT program)
# The END of the list (highest index) is treated as the TOP of the stack.

def isEmpty(glassStack):
    # returns True when the stack has no elements
    if len(glassStack) == 0:
        return True
    else:
        return False

def opPush(glassStack, element):
    # PUSH: add element at the top
    glassStack.append(element)

def size(glassStack):
    # number of elements currently in the stack
    return len(glassStack)

def top(glassStack):
    # PEEK: read the top element without removing it
    if isEmpty(glassStack):
        print("Stack is empty")
        return None
    else:
        x = len(glassStack)
        element = glassStack[x - 1]
        return element

def opPop(glassStack):
    # POP: remove and return the top element; report underflow if empty
    if isEmpty(glassStack):
        print("underflow")
        return None
    else:
        return glassStack.pop()

def display(glassStack):
    # show elements from TOP to BOTTOM
    x = len(glassStack)
    print("Current elements in the stack are: ")
    for a in range(x - 1, -1, -1):
        print(glassStack[a])

# ---------------- main program ----------------
glassStack = list()          # create an empty stack
element = 'glass1'
print("Pushing element", element)
opPush(glassStack, element)
element = 'glass2'
print("Pushing element", element)
opPush(glassStack, element)
print("Current number of elements in stack is", size(glassStack))
element = opPop(glassStack)
print("Popped element is", element)
element = 'glass3'
print("Pushing element", element)
opPush(glassStack, element)
print("top element is", top(glassStack))
display(glassStack)
# delete all the elements from the stack
while True:
    item = opPop(glassStack)
    if item == None:
        print("Stack is empty now")
        break
    else:
        print("Popped element is", item)
```

Output:

```
Pushing element glass1
Pushing element glass2
Current number of elements in stack is 2
Popped element is glass2
Pushing element glass3
top element is glass3
Current elements in the stack are: 
glass3
glass1
Popped element is glass3
Popped element is glass1
underflow
Stack is empty now
```

### Function-by-function explanation

| Function | Logic | Tested result in the run above |
|---|---|---|
| `isEmpty(glassStack)` | `len() == 0` means no element | Returned True at the very end, which triggered "underflow" |
| `opPush(glassStack, element)` | `append()` puts the element at the end (top) | glass1, then glass2, then glass3 were pushed |
| `size(glassStack)` | `len()` of the list | 2 after two pushes |
| `top(glassStack)` | If not empty, return the element at index `len - 1`; does not remove it | glass3 |
| `opPop(glassStack)` | If empty, print "underflow" and return None; else `pop()` | glass2 popped first (LIFO), later glass3 and glass1 |
| `display(glassStack)` | Loop index from `len-1` down to 0, so the top is printed first | glass3 above glass1 |

Trace of the list during the run:

| Statement | `glassStack` after it | Top |
|---|---|---|
| `glassStack = list()` | `[]` | none |
| push glass1 | `['glass1']` | glass1 |
| push glass2 | `['glass1', 'glass2']` | glass2 |
| pop | `['glass1']` | glass1 |
| push glass3 | `['glass1', 'glass3']` | glass3 |
| pop | `['glass1']` | glass1 |
| pop | `[]` | none |
| pop | `[]` (underflow reported) | none |

Two points students often miss:

- The functions **change the original list** because a list is mutable and is passed by reference. That is why `opPush()` needs no `return`.
- `top()` and `display()` do not remove anything; only `opPop()` does.

### A complete menu-driven stack program

Board practicals and many board questions ask for a menu-driven program. This version stores integers, gives the stack a maximum size of 3 so that overflow can be demonstrated, and uses `is None` to check for a missing value.

```python
# Menu-driven stack of integers using a list
MAXSIZE = 3                  # a fixed capacity, only to demonstrate OVERFLOW

def isEmpty(stk):
    return len(stk) == 0

def isFull(stk):
    return len(stk) == MAXSIZE

def push(stk, item):
    if isFull(stk):
        print("Stack Overflow! Cannot push", item)
    else:
        stk.append(item)
        print(item, "pushed")

def pop(stk):
    if isEmpty(stk):
        print("Stack Underflow! Nothing to pop")
        return None
    return stk.pop()

def peek(stk):
    if isEmpty(stk):
        return None
    return stk[-1]

def display(stk):
    if isEmpty(stk):
        print("Stack is empty")
    else:
        print("TOP ->", end=" ")
        for i in range(len(stk) - 1, -1, -1):
            print(stk[i], end="  ")
        print("<- BOTTOM")

stack = []
while True:
    print("1.Push 2.Pop 3.Peek 4.Display 5.Size 6.Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        item = int(input("Enter integer to push: "))
        push(stack, item)
    elif choice == "2":
        item = pop(stack)
        if item is not None:
            print("Popped:", item)
    elif choice == "3":
        item = peek(stack)
        if item is None:
            print("Stack is empty")
        else:
            print("Top element:", item)
    elif choice == "4":
        display(stack)
    elif choice == "5":
        print("Size:", len(stack))
    elif choice == "6":
        print("Bye")
        break
    else:
        print("Invalid choice")
```

Sample run (choices: pop on empty, push 10, 20, 30, try 40, display, peek, pop, display, size, exit):

```
1.Push 2.Pop 3.Peek 4.Display 5.Size 6.Exit
Enter choice: 2
Stack Underflow! Nothing to pop
1.Push 2.Pop 3.Peek 4.Display 5.Size 6.Exit
Enter choice: 1
Enter integer to push: 10
10 pushed
1.Push 2.Pop 3.Peek 4.Display 5.Size 6.Exit
Enter choice: 1
Enter integer to push: 20
20 pushed
1.Push 2.Pop 3.Peek 4.Display 5.Size 6.Exit
Enter choice: 1
Enter integer to push: 30
30 pushed
1.Push 2.Pop 3.Peek 4.Display 5.Size 6.Exit
Enter choice: 1
Enter integer to push: 40
Stack Overflow! Cannot push 40
1.Push 2.Pop 3.Peek 4.Display 5.Size 6.Exit
Enter choice: 4
TOP -> 30  20  10  <- BOTTOM
1.Push 2.Pop 3.Peek 4.Display 5.Size 6.Exit
Enter choice: 3
Top element: 30
1.Push 2.Pop 3.Peek 4.Display 5.Size 6.Exit
Enter choice: 2
Popped: 30
1.Push 2.Pop 3.Peek 4.Display 5.Size 6.Exit
Enter choice: 4
TOP -> 20  10  <- BOTTOM
1.Push 2.Pop 3.Peek 4.Display 5.Size 6.Exit
Enter choice: 5
Size: 2
1.Push 2.Pop 3.Peek 4.Display 5.Size 6.Exit
Enter choice: 6
Bye
```

Why `is None` rather than just `if item:`? If 0 were pushed, `if item:` would treat the popped 0 as "nothing popped". Comparing with `None` avoids that bug. (Remove the `MAXSIZE` check if your question does not mention a size limit; an ordinary Python list stack never needs it.)

## 3.5 Notations for Arithmetic Expressions

An arithmetic expression contains **operands** (values or variables such as `x`, `5`) and **operators** (`+`, `-`, `*`, `/`). The position of the operator relative to its two operands gives three notations.

**Infix notation.** The operator is written **between** its operands: `x + y`, `(x + y) * z`. This is the everyday notation. Its drawback: to know the order of evaluation we need precedence rules (`*` and `/` before `+` and `-`), associativity rules (left to right for operators of equal precedence) and parentheses to override them. `x + y * z` and `(x + y) * z` mean different things.

**Prefix notation (Polish notation).** The operator is written **before** its operands: `+xy`. It was introduced by the Polish mathematician Jan Łukasiewicz in the 1920s, which is why it is called Polish notation.

**Postfix notation (Reverse Polish notation).** The operator is written **after** its operands: `xy+`. It is the reverse arrangement of prefix, hence "reverse Polish".

The great advantage of prefix and postfix: **they never need parentheses**, and no precedence rules are needed to evaluate them. The order of evaluation is fixed by the order of the symbols themselves. This is why computers convert infix to postfix and then evaluate the postfix using a stack.

| Infix | Prefix | Postfix |
|---|---|---|
| `x + y` | `+xy` | `xy+` |
| `x + y * z` | `+x*yz` | `xyz*+` |
| `(x + y) * z` | `*+xyz` | `xy+z*` |
| `a + b - c` | `-+abc` | `ab+c-` |
| `a * b + c / d` | `+*ab/cd` | `ab*cd/+` |
| `(a + b) * (c - d)` | `*+ab-cd` | `ab+cd-*` |
| `(x + y)/(z*8)` | `/+xy*z8` | `xy+z8*/` |

(All prefix and postfix forms in this table were checked with a Python program that builds them from Python's own reading of each infix expression.)

**How to convert by hand (bracketing method).** Fully bracket the infix expression according to precedence, then move each operator to the place of its closing bracket (for postfix) or opening bracket (for prefix), and drop the brackets. Example: `x + y * z` → `(x + (y * z))` → postfix: `x (y z *) +` = `xyz*+`; prefix: `+ x (* y z)` = `+x*yz`. Notice that the **order of the operands never changes** in any notation (x, y, z stay in that order); only the operators move.

## 3.6 Conversion from Infix to Postfix Notation

Converting by hand is easy for short expressions, but a computer needs a mechanical method. The method uses a **stack to hold operators** (and opening brackets) until it is the right time to write them into the output, which is a string we call the **postfix string**.

Precedence used: `*`, `/`, `%` (higher) > `+`, `-` (lower). Operators of equal precedence are evaluated left to right.

### Algorithm: infix to postfix

1. Create an empty stack for operators and an empty string `postExp` for the result.
2. Read the infix expression symbol by symbol, from left to right, ignoring spaces. For each symbol:
   - **Operand** (letter or digit): append it to `postExp`.
   - **Left parenthesis `(`**: push it onto the stack.
   - **Right parenthesis `)`**: pop operators from the stack and append them to `postExp` until a `(` is at the top. Pop that `(` and discard it (parentheses never appear in postfix).
   - **Operator**: while the stack is not empty, the top is not `(`, and the operator on top has **higher or equal precedence** than the current operator, pop it and append it to `postExp`. Then push the current operator.
3. After the whole expression is read, pop every remaining operator from the stack and append it to `postExp`.
4. `postExp` is the postfix expression.

The rule "pop while the top has higher **or equal** precedence" makes equal-precedence operators come out left to right, matching how infix is evaluated.

### Example 1 (NCERT example): `(x + y)/(z*8)`

| Step | Symbol | Action | Stack (bottom → top) | Postfix string |
|---|---|---|---|---|
| 1 | `(` | Push ( onto stack | `(` | (empty) |
| 2 | `x` | Operand: add to postfix | `(` | `x` |
| 3 | `+` | Top is (; push + | `( +` | `x` |
| 4 | `y` | Operand: add to postfix | `( +` | `xy` |
| 5 | `)` | Pop + to postfix; pop ( and discard | (empty) | `xy+` |
| 6 | `/` | Stack empty; push / | `/` | `xy+` |
| 7 | `(` | Push ( onto stack | `/ (` | `xy+` |
| 8 | `z` | Operand: add to postfix | `/ (` | `xy+z` |
| 9 | `*` | Top is (; push * | `/ ( *` | `xy+z` |
| 10 | `8` | Operand: add to postfix | `/ ( *` | `xy+z8` |
| 11 | `)` | Pop * to postfix; pop ( and discard | `/` | `xy+z8*` |
| end | – | Pop remaining: / | (empty) | `xy+z8*/` |

Postfix: **`xy+z8*/`**

![Trace table of the stack and postfix string while converting (x + y)/(z*8) to postfix](diagrams/c12-computer-science/ch06-infix-postfix.svg)

### Example 2: `a + b * c - d` (precedence without brackets)

| Step | Symbol | Action | Stack (bottom → top) | Postfix string |
|---|---|---|---|---|
| 1 | `a` | Operand: add to postfix | (empty) | `a` |
| 2 | `+` | Stack empty; push + | `+` | `a` |
| 3 | `b` | Operand: add to postfix | `+` | `ab` |
| 4 | `*` | Top + has lower precedence; push * | `+ *` | `ab` |
| 5 | `c` | Operand: add to postfix | `+ *` | `abc` |
| 6 | `-` | Pop * and then + (both have precedence ≥ -); push - | `-` | `abc*+` |
| 7 | `d` | Operand: add to postfix | `-` | `abc*+d` |
| end | – | Pop remaining: - | (empty) | `abc*+d-` |

Postfix: **`abc*+d-`**. Step 6 is the key step: `*` is popped because it has higher precedence, and `+` is popped because it has **equal** precedence and came earlier (left-to-right rule).

### Example 3: `(p + q) * (r - s) / t`

| Step | Symbol | Action | Stack (bottom → top) | Postfix string |
|---|---|---|---|---|
| 1 | `(` | Push ( onto stack | `(` | (empty) |
| 2 | `p` | Operand: add to postfix | `(` | `p` |
| 3 | `+` | Top is (; push + | `( +` | `p` |
| 4 | `q` | Operand: add to postfix | `( +` | `pq` |
| 5 | `)` | Pop + to postfix; pop ( and discard | (empty) | `pq+` |
| 6 | `*` | Stack empty; push * | `*` | `pq+` |
| 7 | `(` | Push ( onto stack | `* (` | `pq+` |
| 8 | `r` | Operand: add to postfix | `* (` | `pq+r` |
| 9 | `-` | Top is (; push - | `* ( -` | `pq+r` |
| 10 | `s` | Operand: add to postfix | `* ( -` | `pq+rs` |
| 11 | `)` | Pop - to postfix; pop ( and discard | `*` | `pq+rs-` |
| 12 | `/` | Pop * (precedence ≥ /); push / | `/` | `pq+rs-*` |
| 13 | `t` | Operand: add to postfix | `/` | `pq+rs-*t` |
| end | – | Pop remaining: / | (empty) | `pq+rs-*t/` |

Postfix: **`pq+rs-*t/`**. At step 12, `*` and `/` have equal precedence, so `*` (which came first) is popped before `/` is pushed.

### Python program: infix to postfix

```python
# Convert an infix expression to postfix using a stack
def precedence(op):
    if op in "*/%":
        return 2
    if op in "+-":
        return 1
    return 0                      # '(' has the lowest priority inside the stack

def in_to_post(infix):
    stack = []
    postfix = ""
    for ch in infix:
        if ch == " ":
            continue                          # ignore blanks
        if ch == "(":
            stack.append(ch)
        elif ch == ")":
            while stack[-1] != "(":           # pop till the matching '('
                postfix = postfix + stack.pop()
            stack.pop()                       # remove '(' itself
        elif ch in "+-*/%":
            while stack and precedence(stack[-1]) >= precedence(ch):
                postfix = postfix + stack.pop()
            stack.append(ch)
        else:                                 # an operand (letter or digit)
            postfix = postfix + ch
    while stack:                              # empty whatever is left
        postfix = postfix + stack.pop()
    return postfix

for e in ["(x + y)/(z*8)", "A + B - C * D", "A * (( C + D)/E)",
          "a + b * c - d", "(p + q) * (r - s) / t"]:
    print(e, "  ->  ", in_to_post(e))
```

Output:

```
(x + y)/(z*8)   ->   xy+z8*/
A + B - C * D   ->   AB+CD*-
A * (( C + D)/E)   ->   ACD+E/*
a + b * c - d   ->   abc*+d-
(p + q) * (r - s) / t   ->   pq+rs-*t/
```

Giving `(` precedence 0 means an operator never pops a `(`; that is how the rule "stop at a left parenthesis" is built in. `while stack` means "while the stack is not empty". The program handles single-character operands only, which is enough for textbook expressions.

## 3.7 Evaluation of Postfix Expression

A postfix expression can be evaluated in a single left-to-right scan with a stack, this time a **stack of operands (values)**.

### Algorithm: evaluate a postfix expression

1. Create an empty stack.
2. Read the postfix expression symbol by symbol from left to right. For each symbol:
   - **Operand**: push its value onto the stack.
   - **Binary operator**: pop the top element (call it B), then pop the next element (call it A). Compute **A operator B** and push the result onto the stack.
3. At the end, if the stack contains exactly **one** element, that element is the value of the expression. Otherwise (more than one element left, or too few operands for an operator) the expression is invalid.

**Order matters.** The first value popped is the **right** operand, the second is the **left** operand. For `8 2 /` we pop 2, then 8, and compute 8 / 2 = 4, not 2 / 8. For `+` and `*` the order does not change the answer, but for `-` and `/` it does.

### Example 1 (NCERT example): `7 8 2 * 4 / +`

| Step | Symbol | Action | Stack (bottom → top) |
|---|---|---|---|
| 1 | `7` | Operand: push 7 | `7` |
| 2 | `8` | Operand: push 8 | `7 8` |
| 3 | `2` | Operand: push 2 | `7 8 2` |
| 4 | `*` | Pop 2 and 8; compute 8 * 2 = 16; push 16 | `7 16` |
| 5 | `4` | Operand: push 4 | `7 16 4` |
| 6 | `/` | Pop 4 and 16; compute 16 / 4 = 4; push 4 | `7 4` |
| 7 | `+` | Pop 4 and 7; compute 7 + 4 = 11; push 11 | `11` |

Only one element remains: the value is **11**. (In infix, this is `7 + 8 * 2 / 4`.)

### Example 2: `5 6 2 + * 12 4 / -`

| Step | Symbol | Action | Stack (bottom → top) |
|---|---|---|---|
| 1 | `5` | Operand: push 5 | `5` |
| 2 | `6` | Operand: push 6 | `5 6` |
| 3 | `2` | Operand: push 2 | `5 6 2` |
| 4 | `+` | Pop 2 and 6; compute 6 + 2 = 8; push 8 | `5 8` |
| 5 | `*` | Pop 8 and 5; compute 5 * 8 = 40; push 40 | `40` |
| 6 | `12` | Operand: push 12 | `40 12` |
| 7 | `4` | Operand: push 4 | `40 12 4` |
| 8 | `/` | Pop 4 and 12; compute 12 / 4 = 3; push 3 | `40 3` |
| 9 | `-` | Pop 3 and 40; compute 40 - 3 = 37; push 37 | `37` |

Value: **37**. (Infix: `5 * (6 + 2) - 12 / 4`.) Here 12 is a two-digit operand, which is why postfix expressions with numbers are written with spaces between symbols.

### Python program: evaluating postfix

```python
# Evaluate a postfix expression (tokens separated by spaces) using a stack
def evaluate_postfix(expr):
    stack = []
    for token in expr.split():
        if token in "+-*/":
            if len(stack) < 2:
                return "Invalid expression"
            b = stack.pop()          # first pop  = RIGHT operand
            a = stack.pop()          # second pop = LEFT operand
            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            elif token == "*":
                stack.append(a * b)
            else:
                stack.append(a / b)
        else:
            stack.append(int(token))  # operand: push its value
    if len(stack) == 1:
        return stack.pop()
    return "Invalid expression"

print(evaluate_postfix("7 8 2 * 4 / +"))
print(evaluate_postfix("5 6 2 + * 12 4 / -"))
print(evaluate_postfix("3 5 + 1 *"))
print(evaluate_postfix("3 5 * 1 / 4 *"))
print(evaluate_postfix("4 +"))
print(evaluate_postfix("2 3 4 +"))
```

Output:

```
11.0
37.0
8
60.0
Invalid expression
Invalid expression
```

The results 11.0, 37.0 and 60.0 are floats because Python's `/` always gives a float; mathematically they are 11, 37 and 60. `"4 +"` has too few operands for `+`, and `"2 3 4 +"` leaves two values on the stack, so both are invalid.

## CBSE-style stack programs (CBSE syllabus addition)

The board's favourite stack question: "Write a function PUSH(...) that pushes the elements satisfying a condition onto a stack, and a function POP(...) that pops and displays them, also displaying a message when the stack is empty." The recipe is always the same:

- **PUSH function:** loop over the given list/dictionary/records, test the condition, `append()` the element (or the required part of it).
- **POP function:** check for an empty stack first (underflow); otherwise `pop()` and return or display. Popping "all" elements means a loop until the stack is empty, followed by the "Stack Empty" message.
- Keep the stack as a list, either passed as a parameter or created as a global list (both are accepted; follow the question's wording).

### Program 1: push even numbers from a list

```python
# CBSE-style 1: push the even numbers of a list, then pop and display them
def PushEven(N, stack):
    for num in N:
        if num % 2 == 0:
            stack.append(num)

def PopEven(stack):
    if stack == []:
        return None              # underflow
    return stack.pop()

EvenStack = []
N = [12, 7, 25, 40, 18, 3, 66]
PushEven(N, EvenStack)
print("Stack after pushing:", EvenStack)
while True:
    x = PopEven(EvenStack)
    if x is None:
        print("Stack Empty")
        break
    print(x, end=" ")
```

Output:

```
Stack after pushing: [12, 40, 18, 66]
66 18 40 12 Stack Empty
```

### Program 2: push names longer than 5 characters

```python
# CBSE-style 2: push names having more than 5 characters
def push_names(names, stk):
    for nm in names:
        if len(nm) > 5:
            stk.append(nm)

def pop_name(stk):
    if len(stk) == 0:
        print("Underflow")
        return None
    return stk.pop()

students = ["Aman", "Sanjana", "Ishaan", "Rohit", "Gurpreet", "Neha"]
NameStack = []
push_names(students, NameStack)
print("Stack:", NameStack)
print("Popped:", pop_name(NameStack))
print("Popped:", pop_name(NameStack))
print("Stack now:", NameStack)
```

Output:

```
Stack: ['Sanjana', 'Ishaan', 'Gurpreet']
Popped: Gurpreet
Popped: Ishaan
Stack now: ['Sanjana']
```

"Rohit" has exactly 5 letters, so `len(nm) > 5` is False and it is not pushed.

### Program 3: dictionary of marks, push names scoring more than 75

```python
# CBSE-style 3: dictionary of {name: marks}; push names scoring more than 75
def PUSH(R, stk):
    for name in R:
        if R[name] > 75:
            stk.append(name)

def POP(stk):
    if stk != []:
        return stk.pop()
    return None

R = {"Om": 76, "Jai": 45, "Bob": 89, "Ali": 65, "Anu": 90, "Tom": 82}
ST = []
PUSH(R, ST)
while True:
    name = POP(ST)
    if name is None:
        break
    print(name, end=" ")
print()
print("Stack is empty:", ST == [])
```

Output:

```
Tom Anu Bob Om 
Stack is empty: True
```

Looping `for name in R` gives the keys in insertion order (Om, Jai, Bob, Ali, Anu, Tom). Om, Bob, Anu and Tom qualify and are pushed in that order, so they pop in the reverse order.

### Program 4: stack of records with a condition

Each record is a list `[title, author, price]`. Push `[title, price]` of every book costing more than ₹500, then pop and display all of them, followed by "Stack Empty".

```python
# CBSE-style 4: stack of records. Each book record is [title, author, price].
# Push_book() pushes [title, price] of books costing more than 500;
# Pop_book() pops and displays them, then shows "Stack Empty".
books = [["Python Basics", "R. Mehta", 450],
         ["Data Structures", "S. Rao", 720],
         ["Networks Made Easy", "K. Das", 560],
         ["SQL Handbook", "P. Iyer", 380],
         ["Algorithms", "M. Khan", 899]]
BookStack = []

def Push_book(blist):
    for rec in blist:
        if rec[2] > 500:
            BookStack.append([rec[0], rec[2]])

def Pop_book():
    while len(BookStack) > 0:
        print(BookStack.pop())
    print("Stack Empty")

Push_book(books)
print("Top record:", BookStack[-1])
Pop_book()
```

Output:

```
Top record: ['Algorithms', 899]
['Algorithms', 899]
['Networks Made Easy', 560]
['Data Structures', 720]
Stack Empty
```

Here the stack is a global list; the functions can change it without a `global` statement because they only call its methods (`append`, `pop`) and never assign a new value to the name `BookStack`.

### Program 5: push words that begin with a vowel; peek and count

```python
# CBSE-style 5: push words that begin with a vowel; also count and peek
def push_vowel_words(sentence, stk):
    for word in sentence.split():
        if word[0].upper() in "AEIOU":
            stk.append(word)

def peek(stk):
    if stk == []:
        return "Stack Empty"
    return stk[-1]

def pop_all(stk):
    count = 0
    while stk != []:
        print(stk.pop())
        count = count + 1
    print("Words popped:", count)

W = []
push_vowel_words("An apple a day keeps the Doctor away in India", W)
print("Stack:", W)
print("Top:", peek(W))
pop_all(W)
print("Top:", peek(W))
```

Output:

```
Stack: ['An', 'apple', 'a', 'away', 'in', 'India']
Top: India
India
in
away
a
apple
An
Words popped: 6
Top: Stack Empty
```

`word[0].upper()` makes the test work for both "An" and "apple".

### Marking scheme hints for these questions

- Correct function header(s) with the parameters the question names.
- Correct loop and condition (½–1 mark).
- `append()` for push, `pop()` for pop.
- An empty-stack check before popping and the required message ("Stack Empty", "Underflow").
- Popping happens from the end, so output is in reverse order of pushing; never use `pop(0)` (that would be a queue).

## NCERT Think and Reflect (answered)

**How does a compiler or interpreter handle function calls?** It uses a stack called the **call stack**. When a function is called, a record (frame) holding its return address, parameters and local variables is pushed on the stack. If that function calls another, a new frame is pushed on top. When a function finishes, its frame is popped and control returns to the address stored in the frame below it. So the function called last finishes first: LIFO. Very deep or endless recursion fills this stack, which is why Python stops with `RecursionError: maximum recursion depth exceeded`.

**How does an operating system keep track of memory for programs?** The memory each running function needs for its local data is given out and taken back in LIFO order on the program's stack area: a call pushes (allocates) space, a return pops (frees) it, so the OS and run-time only need to move one pointer, the top of the stack. Memory that must live longer (objects, buffers) comes from a separate area, the heap, which the OS manages with tables or lists of free and used blocks.

**Write an algorithm to convert an infix expression to prefix using a stack.**

1. Reverse the infix expression, and swap every `(` with `)` and every `)` with `(`.
2. Scan the reversed expression from left to right, using an empty stack and an empty output string.
3. Operand: add it to the output.
4. `(`: push it. `)`: pop operators to the output until `(` is on top, then pop and discard the `(`.
5. Operator: while the top of the stack is an operator of **strictly higher** precedence, pop it to the output; then push the scanned operator.
6. At the end, pop all remaining operators to the output.
7. Reverse the output string: this is the prefix expression.

Example (tested with a Python version of these steps): `A*(B+C)/D` gives `/*A+BCD`; `A+B-C*D` gives `-+AB*CD`; `(A+B)*(C-D)` gives `*+AB-CD`.

**Write an algorithm to evaluate a prefix expression using a stack.**

1. Scan the prefix expression from **right to left**.
2. Operand: push it on the stack.
3. Operator: pop the top element as **operand 1**, pop the next as **operand 2**, compute operand 1 *operator* operand 2, and push the result.
4. At the end the single value left on the stack is the answer.

Example: `- + 8 / 6 3 2`. Scanning from the right: push 2, push 3, push 6 → stack [2, 3, 6]; `/` pops 6 and 3 and pushes 6/3 = 2 → [2, 2]; push 8 → [2, 2, 8]; `+` pops 8 and 2 and pushes 10 → [2, 10]; `-` pops 10 and 2 and pushes 10 − 2 = 8 → [8]. Answer: **8**, the same as the infix form (8 + 6/3) − 2.

## Key terms

- **Data structure:** a way of organising data in memory, together with the operations allowed on it.
- **Linear data structure:** elements form a sequence (list, stack, queue).
- **Non-linear data structure:** an element may be connected to many others (tree, graph).
- **Stack:** a linear data structure where insertion and deletion take place only at one end, the top.
- **LIFO:** Last In, First Out; the principle followed by a stack.
- **Top:** the end of the stack where PUSH and POP happen; in a Python list stack, the last element.
- **PUSH:** insert an element at the top.
- **POP:** remove (and return) the top element.
- **PEEK / TOP:** read the top element without removing it.
- **Overflow:** attempting PUSH on a full stack.
- **Underflow:** attempting POP on an empty stack.
- **Operand / operator:** the values, and the symbols that act on them, in an expression.
- **Infix / prefix / postfix:** operator between / before / after its operands.
- **Polish notation:** prefix notation; **Reverse Polish notation:** postfix notation.

## Summary / Key points to remember

- A data structure organises data so that it can be used efficiently; it defines both storage and operations.
- A stack is linear and follows LIFO; all insertions and deletions happen at the top.
- PUSH adds at the top; POP removes from the top. PUSH on a full stack is overflow; POP on an empty stack is underflow.
- A Python list is used as a stack: `append()` = PUSH, `pop()` = POP, `L[-1]` = PEEK, `len(L)` = size, `L == []` = empty test. The end of the list is the top.
- Stack applications: reversing data, undo/redo, browser back button, matching parentheses, expression conversion and evaluation, function call management.
- Infix needs precedence rules and parentheses; prefix and postfix need neither, which makes them easy for a computer to evaluate.
- Infix → postfix: operands go straight to the output; `(` is pushed; `)` pops till `(`; an operator first pops all stacked operators of higher or equal precedence, then is pushed; leftovers are popped at the end.
- Postfix evaluation: operands are pushed; an operator pops B then A, pushes A op B; the single value left at the end is the answer.

## Common mistakes in the exam

- Popping with `pop(0)`: that removes the bottom (first) element, so the structure behaves as a queue, not a stack.
- Forgetting the empty-stack check in the POP function. `[].pop()` raises `IndexError: pop from empty list`.
- Writing `return` inside the loop of a PUSH function, so only the first qualifying element is pushed.
- Displaying the stack from bottom to top when the question says "display the stack" (show the top first, or state the order clearly).
- In postfix evaluation, computing B op A instead of A op B. The second popped value is the left operand.
- In infix-to-postfix, forgetting to pop operators of **equal** precedence (giving `ABC-+` for `A + B - C` instead of the correct `AB+C-`).
- Writing parentheses in the postfix answer; postfix never contains brackets.
- Changing the order of operands while converting; only operators move.
- In trace tables, skipping the final "pop remaining operators" step.

## NCERT exercise solutions

**1. State TRUE or FALSE for the following cases:**

(a) Stack is a linear data structure. **TRUE.** Elements form a sequence from bottom to top, each element having one element above and one below it (except at the ends).

(b) Stack does not follow the LIFO rule. **FALSE.** A stack follows LIFO: the last element pushed is the first one popped.

(c) PUSH operation may result in underflow condition. **FALSE.** PUSH can cause **overflow** (pushing onto a full stack). Underflow is caused by POP on an empty stack.

(d) In POSTFIX notation for expression, operators are placed after operands. **TRUE.** For example, `x + y` is written `xy+`.

**2. Find the output of the following code:**

(a)

```python
result = 0
numberList = [10, 20, 30]
numberList.append(40)
result = result + numberList.pop()
result = result + numberList.pop()
print("Result=", result)
```

Output:

```
Result= 70
```

Working: after `append(40)` the list (stack) is `[10, 20, 30, 40]`. The first `pop()` returns 40 (result = 40), the second returns 30 (result = 70).

(b)

```python
answer = []; output = ''
answer.append('T')
answer.append('A')
answer.append('M')
ch = answer.pop()
output = output + ch
ch = answer.pop()
output = output + ch
ch = answer.pop()
output = output + ch
print("Result=", output)
```

Output:

```
Result= MAT
```

Working: the stack becomes `['T', 'A', 'M']`. Pops return M, A, T in that order (LIFO), so `output` grows "M" → "MA" → "MAT". The word is reversed.

**3. Write a program to reverse a string using stack.**

```python
# Reverse a string using a stack
def push(stk, item):
    stk.append(item)

def pop(stk):
    if len(stk) == 0:
        return None
    return stk.pop()

def reverse_string(text):
    stk = []
    for ch in text:              # push every character
        push(stk, ch)
    rev = ""
    while len(stk) > 0:          # pop till the stack is empty
        rev = rev + pop(stk)
    return rev

s = input("Enter a string: ")
print("Reversed string:", reverse_string(s))
```

Output:

```
Enter a string: Hello world
Reversed string: dlrow olleH
```

All characters are pushed in order; since the last one pushed comes out first, popping until empty gives the characters in reverse order.

**4. For the following arithmetic expression: `((2+3)*(4/2))+2`, show step-by-step process for matching parentheses using stack data structure.**

Rule: scan from left to right; push every `(`; for every `)` pop one `(` (if the stack is empty at that moment, there is an unmatched `)`); ignore all other symbols. The parentheses are balanced if the stack is empty at the end and no `)` ever found it empty.

| Step | Symbol | Action | Stack (bottom → top) |
|---|---|---|---|
| 1 | `(` | Push | `(` |
| 2 | `(` | Push | `( (` |
| 3 | `2` | Ignore | `( (` |
| 4 | `+` | Ignore | `( (` |
| 5 | `3` | Ignore | `( (` |
| 6 | `)` | Pop (matches step 2) | `(` |
| 7 | `*` | Ignore | `(` |
| 8 | `(` | Push | `( (` |
| 9 | `4` | Ignore | `( (` |
| 10 | `/` | Ignore | `( (` |
| 11 | `2` | Ignore | `( (` |
| 12 | `)` | Pop (matches step 8) | `(` |
| 13 | `)` | Pop (matches step 1) | (empty) |
| 14 | `+` | Ignore | (empty) |
| 15 | `2` | Ignore | (empty) |
| End | – | Stack is empty | (empty) |

The stack is empty at the end and every `)` found a `(` to pop, so the parentheses are **balanced (matched)**.

Program used to verify the trace, with two unbalanced cases as well:

```python
# Check matching parentheses using a stack, printing every step
def check_parentheses(expr):
    stk = []
    for ch in expr:
        if ch == "(":
            stk.append(ch)
            print(repr(ch), "push   ->", stk)
        elif ch == ")":
            if len(stk) == 0:
                print(repr(ch), "no '(' to match: UNBALANCED")
                return False
            stk.pop()
            print(repr(ch), "pop    ->", stk)
    if len(stk) == 0:
        print("End: stack empty -> parentheses are BALANCED")
        return True
    print("End: stack not empty -> UNBALANCED")
    return False

check_parentheses("((2+3)*(4/2))+2")
print()
check_parentheses("((2+3)*(4/2")
print()
check_parentheses("(2+3))")
```

Output:

```
'(' push   -> ['(']
'(' push   -> ['(', '(']
')' pop    -> ['(']
'(' push   -> ['(', '(']
')' pop    -> ['(']
')' pop    -> []
End: stack empty -> parentheses are BALANCED

'(' push   -> ['(']
'(' push   -> ['(', '(']
')' pop    -> ['(']
'(' push   -> ['(', '(']
End: stack not empty -> UNBALANCED

'(' push   -> ['(']
')' pop    -> []
')' no '(' to match: UNBALANCED
```

**5. Evaluate the following postfix expressions while showing the status of the stack after each operation, given A = 3, B = 5, C = 1, D = 4.**

(a) `A B + C *`

| Step | Symbol | Action | Stack (bottom → top) |
|---|---|---|---|
| 1 | `A` | Push 3 | `3` |
| 2 | `B` | Push 5 | `3 5` |
| 3 | `+` | Pop 5 and 3; compute 3 + 5 = 8; push 8 | `8` |
| 4 | `C` | Push 1 | `8 1` |
| 5 | `*` | Pop 1 and 8; compute 8 * 1 = 8; push 8 | `8` |

Result: **8** (infix form `(A + B) * C`).

(b) `A B * C / D *`

| Step | Symbol | Action | Stack (bottom → top) |
|---|---|---|---|
| 1 | `A` | Push 3 | `3` |
| 2 | `B` | Push 5 | `3 5` |
| 3 | `*` | Pop 5 and 3; compute 3 * 5 = 15; push 15 | `15` |
| 4 | `C` | Push 1 | `15 1` |
| 5 | `/` | Pop 1 and 15; compute 15 / 1 = 15; push 15 | `15` |
| 6 | `D` | Push 4 | `15 4` |
| 7 | `*` | Pop 4 and 15; compute 15 * 4 = 60; push 60 | `60` |

Result: **60** (infix form `A * B / C * D`).

Verification program (operands are variable names looked up in a dictionary):

```python
# Evaluate a postfix expression whose operands are variable names
def eval_postfix(expr, values):
    stack = []
    for token in expr.split():
        if token in "+-*/":
            b = stack.pop()
            a = stack.pop()
            if token == "+":   stack.append(a + b)
            elif token == "-": stack.append(a - b)
            elif token == "*": stack.append(a * b)
            else:              stack.append(a / b)
        else:
            stack.append(values[token])
        print(token, "->", stack)
    return stack.pop()

vals = {"A": 3, "B": 5, "C": 1, "D": 4}
print("Result:", eval_postfix("A B + C *", vals))
print()
print("Result:", eval_postfix("A B * C / D *", vals))
```

Output:

```
A -> [3]
B -> [3, 5]
+ -> [8]
C -> [8, 1]
* -> [8]
Result: 8

A -> [3]
B -> [3, 5]
* -> [15]
C -> [15, 1]
/ -> [15.0]
D -> [15.0, 4]
* -> [60.0]
Result: 60.0
```

(15.0 and 60.0 appear because `/` gives a float in Python; the values are 15 and 60.)

**6. Convert the following infix notations to postfix notations, showing stack and string contents at each step.**

(a) `A + B - C * D`

| Step | Symbol | Action | Stack (bottom → top) | Postfix string |
|---|---|---|---|---|
| 1 | `A` | Operand: add to postfix | (empty) | `A` |
| 2 | `+` | Stack empty; push + | `+` | `A` |
| 3 | `B` | Operand: add to postfix | `+` | `AB` |
| 4 | `-` | Pop + (equal precedence); push - | `-` | `AB+` |
| 5 | `C` | Operand: add to postfix | `-` | `AB+C` |
| 6 | `*` | Top - has lower precedence; push * | `- *` | `AB+C` |
| 7 | `D` | Operand: add to postfix | `- *` | `AB+CD` |
| end | – | Pop remaining: * then - | (empty) | `AB+CD*-` |

Postfix: **`AB+CD*-`**

(b) `A * (( C + D)/E)`

| Step | Symbol | Action | Stack (bottom → top) | Postfix string |
|---|---|---|---|---|
| 1 | `A` | Operand: add to postfix | (empty) | `A` |
| 2 | `*` | Stack empty; push * | `*` | `A` |
| 3 | `(` | Push ( | `* (` | `A` |
| 4 | `(` | Push ( | `* ( (` | `A` |
| 5 | `C` | Operand: add to postfix | `* ( (` | `AC` |
| 6 | `+` | Top is (; push + | `* ( ( +` | `AC` |
| 7 | `D` | Operand: add to postfix | `* ( ( +` | `ACD` |
| 8 | `)` | Pop + to postfix; pop ( and discard | `* (` | `ACD+` |
| 9 | `/` | Top is (; push / | `* ( /` | `ACD+` |
| 10 | `E` | Operand: add to postfix | `* ( /` | `ACD+E` |
| 11 | `)` | Pop / to postfix; pop ( and discard | `*` | `ACD+E/` |
| end | – | Pop remaining: * | (empty) | `ACD+E/*` |

Postfix: **`ACD+E/*`**

Both answers were confirmed with the `in_to_post()` program in Section 3.6 (see its output).

**7. Write a program to create a Stack for storing only odd numbers out of all the numbers entered by the user. Display the content of the Stack along with the largest odd number in the Stack. (Hint: Keep popping out the elements from the stack and maintain the largest element retrieved so far in a variable. Repeat till the Stack is empty.)**

```python
# Stack of odd numbers entered by the user; display it and the largest odd number
def push(stk, item):
    stk.append(item)

def pop(stk):
    if stk == []:
        return None
    return stk.pop()

stack = []
n = int(input("How many numbers? "))
for i in range(n):
    num = int(input("Enter number: "))
    if num % 2 != 0:                 # store only odd numbers
        push(stack, num)

if stack == []:
    print("No odd number was entered")
else:
    print("Stack of odd numbers (top to bottom):", stack[::-1])
    largest = pop(stack)             # first popped element
    while stack != []:               # keep popping, remember the largest
        item = pop(stack)
        if item > largest:
            largest = item
    print("Largest odd number:", largest)
```

Sample run 1 (numbers 1 to 8):

```
How many numbers? 8
Enter number: 1
Enter number: 2
Enter number: 3
Enter number: 4
Enter number: 5
Enter number: 6
Enter number: 7
Enter number: 8
Stack of odd numbers (top to bottom): [7, 5, 3, 1]
Largest odd number: 7
```

Sample run 2 (largest not on top, negative odd number included):

```
How many numbers? 6
Enter number: 21
Enter number: -5
Enter number: 8
Enter number: 47
Enter number: 13
Enter number: 10
Stack of odd numbers (top to bottom): [13, 47, -5, 21]
Largest odd number: 47
```

Sample run 3 (no odd number):

```
How many numbers? 2
Enter number: 4
Enter number: 6
No odd number was entered
```

`num % 2 != 0` also works for negative numbers in Python (`-5 % 2` is 1). Starting `largest` with the first popped value (instead of 0) keeps the answer right even if every odd number is negative.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** Find the output of the following code and explain it in terms of stack operations.

```python
S = []
for x in [5, 8, 3, 9]:
    if x > 4:
        S.append(x)
    else:
        S.pop()
print(S)
print(S[-1], len(S))
```

::: solve
Step: 5 is greater than 4, so it is pushed: S = [5].
Step: 8 is pushed: S = [5, 8]. 3 is not greater than 4, so a pop removes the top, 8: S = [5].
Step: 9 is pushed: S = [5, 9].
Step: `S[-1]` is the top element 9 and `len(S)` is 2.
Answer: The output is [5, 9] on the first line and 9 2 on the second. The list is used as a stack with append() as PUSH and pop() as POP. The values 5 and 8 are pushed; when 3 arrives, the else branch pops the most recent element, which is 8, because a stack removes from the top (LIFO). Then 9 is pushed. Finally S[-1] peeks at the top element, 9, without removing it, and len(S) gives the size, 2.
:::

**Q2.** Convert `(A + B) * C - D / E` into postfix using a stack, and explain the steps where operators are popped.

::: solve
Step: `(` is pushed, A goes to the output, + is pushed above `(`, B goes to the output; `)` pops + and discards `(`, giving AB+.
Step: * is pushed onto the empty stack and C is output: AB+C.
Step: - arrives; * on top has higher precedence, so * is popped (AB+C*) and - is pushed. D is output.
Step: / has higher precedence than - on top, so / is pushed; E is output. At the end / then - are popped.
Answer: The postfix expression is AB+C*DE/-. Operators are popped at three moments: when the right parenthesis arrives, the + inside the brackets is popped till the left parenthesis; when - arrives, the * on top is popped because its precedence is higher than or equal to that of -; and at the end of the scan the remaining operators are popped from the top, first / and then -, so that division is done before subtraction.
:::

**Q3.** A student evaluates the postfix expression `9 3 - 2 /` and gets -3. Find the mistake and give the correct value.

::: solve
Step: Push 9 and 3. On `-`, the first popped value 3 is the right operand and the second popped value 9 is the left operand.
Step: The correct result of that step is 9 - 3 = 6, which is pushed. The student computed 3 - 9 = -6 instead.
Step: Push 2. On `/`, pop 2 then 6 and compute 6 / 2 = 3. The student's -6 / 2 gave -3.
Answer: The student reversed the operands. In postfix evaluation, when an operator is met, the first value popped is the right operand and the second value popped is the left operand, so the result pushed is second-popped operator first-popped. For 9 3 -, this is 9 - 3 = 6, not 3 - 9 = -6. Then 6 2 / gives 6 / 2 = 3. The correct value is 3 (Python prints 3.0 because / gives a float); the order matters only for - and /.
:::

### Long answer question (5 marks)

**Q4.** Write a Python function `is_balanced(expr)` that uses a stack to check whether the brackets (), [] and {} in an expression are balanced and correctly nested. Explain how the stack helps, and show the results for `{a*[b+(c-d)]}`, `(a+b]`, `((a)` and `a+b)`.

::: solve
Step: Keep a dictionary that maps each closing bracket to its opening bracket, and an empty list as the stack.
Step: For each opening bracket, push it. Other characters are ignored.
Step: For each closing bracket, if the stack is empty or the popped bracket is not its partner, return False.
Step: After the loop, return True only if the stack is empty; leftover openers mean unclosed brackets.
Step: Results: the first expression is balanced; (a+b] has a wrong pair; ((a) leaves one opener; a+b) finds an empty stack.
Answer: Function: def is_balanced(expr): pairs = {")": "(", "]": "[", "}": "{"}; stk = []; for ch in expr: if ch in "([{": stk.append(ch); elif ch in ")]}": if stk == [] or stk.pop() != pairs[ch]: return False; after the loop, return stk == []. Each statement goes on its own line with proper indentation in the actual program.
Answer: The stack is the natural tool because brackets close in the reverse order in which they open: the bracket opened last must be closed first, which is exactly LIFO. Pushing every opener keeps the most recent unmatched opener on top, so every closer only needs to be compared with the top. An empty stack at a closer means there is nothing to match (underflow), and a non-empty stack at the end means some opener was never closed.
Answer: Tested output: {a*[b+(c-d)]} gives Balanced, since every closer pops its own partner and the stack ends empty. (a+b] gives Not balanced, because ] pops ( which is the wrong type. ((a) gives Not balanced, because one ( is left on the stack. a+b) gives Not balanced, because ) arrives when the stack is empty.
:::

## Practice questions

1. (1 mark) Which principle does a stack follow?
2. (1 mark) Which list method is used to implement the POP operation of a stack in Python?
3. (1 mark) Write the postfix form of `A * B + C`.
4. (1 mark) What is underflow?
5. (2 marks) Find the output:

```python
stk = []
for ch in "STACK":
    stk.append(ch)
stk.pop()
stk.pop()
stk.append("R")
print(stk)
print("".join(stk[::-1]))
```

6. (2 marks) Evaluate the postfix expression `6 3 / 2 4 * +` showing the stack after each step.
7. (3 marks) Convert `((A - B) * C + D) / E` to postfix, showing the stack and postfix string at each step.
8. (3 marks) Write functions `PushDiv3(T, stk)` that pushes the numbers of tuple `T` divisible by 3 onto `stk`, and `PopDiv3(stk)` that pops and returns the top element, or prints "Stack Empty" and returns None if the stack is empty. Show the result for `T = (10, 9, 21, 4, 30, 7)` when PopDiv3 is called four times.
9. (4 marks, case-based) An online shop keeps orders as lists `[order_id, item, amount]`. Orders worth ₹1000 or more are pushed onto a global stack `Orders` for special packing; the packer always packs the most recently pushed order first. (a) Why is a stack suitable here? (b) Write `push_order(order)` and `pop_order()`; `pop_order()` should print "Packing order <id> - <item>", or "No pending orders" when the stack is empty. (c) Show the output when orders `[101, "Shoes", 1800]`, `[102, "Socks", 250]`, `[103, "Watch", 3200]` are pushed and `pop_order()` is called three times.
10. (5 marks) Write a menu-driven program to maintain a stack of student records `[roll, name]` with options Push, Pop, Peek, Display (top to bottom) and Exit. Show a sample run.

### Answers

1. LIFO: Last In, First Out.
2. `pop()` (with no argument, it removes and returns the last element, the top).
3. `AB*C+`
4. Underflow is the error condition that occurs when a POP (or PEEK) is attempted on an empty stack.
5. Output:

```
['S', 'T', 'A', 'R']
RATS
```

After pushing S, T, A, C, K, two pops remove K and C; R is pushed. Reading the stack from the top gives R, A, T, S.

6. Trace:

| Step | Symbol | Action | Stack (bottom → top) |
|---|---|---|---|
| 1 | `6` | Push 6 | `6` |
| 2 | `3` | Push 3 | `6 3` |
| 3 | `/` | Pop 3 and 6; 6 / 3 = 2; push 2 | `2` |
| 4 | `2` | Push 2 | `2 2` |
| 5 | `4` | Push 4 | `2 2 4` |
| 6 | `*` | Pop 4 and 2; 2 * 4 = 8; push 8 | `2 8` |
| 7 | `+` | Pop 8 and 2; 2 + 8 = 10; push 10 | `10` |

Value = 10.

7. Trace (verified with the `in_to_post()` program, which prints `AB-C*D+E/`):

| Step | Symbol | Action | Stack (bottom → top) | Postfix string |
|---|---|---|---|---|
| 1 | `(` | Push ( | `(` | (empty) |
| 2 | `(` | Push ( | `( (` | (empty) |
| 3 | `A` | Operand: add to postfix | `( (` | `A` |
| 4 | `-` | Top is (; push - | `( ( -` | `A` |
| 5 | `B` | Operand: add to postfix | `( ( -` | `AB` |
| 6 | `)` | Pop - to postfix; pop ( and discard | `(` | `AB-` |
| 7 | `*` | Top is (; push * | `( *` | `AB-` |
| 8 | `C` | Operand: add to postfix | `( *` | `AB-C` |
| 9 | `+` | Pop * (higher precedence); push + | `( +` | `AB-C*` |
| 10 | `D` | Operand: add to postfix | `( +` | `AB-C*D` |
| 11 | `)` | Pop + to postfix; pop ( and discard | (empty) | `AB-C*D+` |
| 12 | `/` | Stack empty; push / | `/` | `AB-C*D+` |
| 13 | `E` | Operand: add to postfix | `/` | `AB-C*D+E` |
| end | – | Pop remaining: / | (empty) | `AB-C*D+E/` |

Postfix: `AB-C*D+E/`

8. Program and output:

```python
def PushDiv3(T, stk):
    for n in T:
        if n % 3 == 0:
            stk.append(n)

def PopDiv3(stk):
    if stk == []:
        print("Stack Empty")
        return None
    return stk.pop()

S = []
PushDiv3((10, 9, 21, 4, 30, 7), S)
print(S)
print(PopDiv3(S), PopDiv3(S), PopDiv3(S))
print(PopDiv3(S))
```

```
[9, 21, 30]
30 21 9
Stack Empty
None
```

The fourth call finds the stack empty, prints "Stack Empty" and returns None, which the outer `print()` then displays.

9. (a) The packer always handles the most recently added order first, which is exactly Last In, First Out, so a stack fits. (b) and (c):

```python
# Case study: stack of orders as [order_id, item, amount]
Orders = []

def push_order(order):
    if order[2] >= 1000:          # only big orders are stacked for special packing
        Orders.append(order)

def pop_order():
    if Orders == []:
        print("No pending orders")
    else:
        rec = Orders.pop()
        print("Packing order", rec[0], "-", rec[1])

for o in [[101, "Shoes", 1800], [102, "Socks", 250], [103, "Watch", 3200]]:
    push_order(o)
print(Orders)
pop_order()
pop_order()
pop_order()
```

```
[[101, 'Shoes', 1800], [103, 'Watch', 3200]]
Packing order 103 - Watch
Packing order 101 - Shoes
No pending orders
```

Order 102 (₹250) is not pushed. The third call finds the stack empty (underflow is avoided by the check).

10. Program and sample run:

```python
# Menu-driven stack of student records [roll, name]
def push(stk):
    roll = int(input("Roll number: "))
    name = input("Name: ")
    stk.append([roll, name])

def pop(stk):
    if stk == []:
        print("Underflow: stack is empty")
    else:
        print("Popped record:", stk.pop())

def peek(stk):
    if stk == []:
        print("Stack is empty")
    else:
        print("Top record:", stk[-1])

def display(stk):
    if stk == []:
        print("Stack is empty")
    else:
        for i in range(len(stk) - 1, -1, -1):
            print(stk[i])

students = []
while True:
    ch = input("1 Push 2 Pop 3 Peek 4 Display 5 Exit: ")
    if ch == "1":
        push(students)
    elif ch == "2":
        pop(students)
    elif ch == "3":
        peek(students)
    elif ch == "4":
        display(students)
    elif ch == "5":
        break
    else:
        print("Wrong choice")
```

```
1 Push 2 Pop 3 Peek 4 Display 5 Exit: 1
Roll number: 1
Name: Kavya
1 Push 2 Pop 3 Peek 4 Display 5 Exit: 1
Roll number: 2
Name: Arjun
1 Push 2 Pop 3 Peek 4 Display 5 Exit: 4
[2, 'Arjun']
[1, 'Kavya']
1 Push 2 Pop 3 Peek 4 Display 5 Exit: 3
Top record: [2, 'Arjun']
1 Push 2 Pop 3 Peek 4 Display 5 Exit: 2
Popped record: [2, 'Arjun']
1 Push 2 Pop 3 Peek 4 Display 5 Exit: 2
Popped record: [1, 'Kavya']
1 Push 2 Pop 3 Peek 4 Display 5 Exit: 2
Underflow: stack is empty
1 Push 2 Pop 3 Peek 4 Display 5 Exit: 5
```
