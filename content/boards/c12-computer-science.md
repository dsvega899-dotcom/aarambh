---
title: Class 12 Computer Science practice paper (CBSE pattern, 2027)
---
> **Aarambh practice paper — not an official CBSE paper.** It follows the pattern of CBSE's official Computer Science (083) sample question paper for 2026-27 (pattern as of 2026-27). All questions are written by Aarambh for practice and stay within the current CBSE syllabus.

**Time allowed: 3 hours · Maximum marks: 70**

## General instructions

1. This question paper has **37 questions** in **5 sections**: **Section A** (Q1–21, 1 mark each, 21 marks), **Section B** (Q22–28, 2 marks each, 14 marks), **Section C** (Q29–31, 3 marks each, 9 marks), **Section D** (Q32–35, 4 marks each, 16 marks) and **Section E** (Q36–37, 5 marks each, 10 marks).
2. All questions are compulsory. There is no overall choice. Internal choice is given in Q22, Q24, Q25, Q27 and Q28 (Section B), Q29 and Q31 (Section C), Q32 and part (iv) of Q34 (Section D) and part (v) of Q37 (Section E). Attempt only one of the alternatives.
3. Questions 1–19 are multiple-choice questions. For a multiple-choice question, write the option letter and also the text of the correct answer.
4. All programming questions are to be answered in Python only. SQL questions use MySQL syntax.
5. In Questions 20 and 21, a statement of Assertion (A) is followed by a statement of Reason (R). Choose:
   (a) Both A and R are true, and R is the correct explanation of A.
   (b) Both A and R are true, but R is not the correct explanation of A.
   (c) A is true, but R is false.
   (d) A is false, but R is true.

## Section A (21 marks)

**1.** What is the output of the following code? **[1]**
```
L = [4, 9, 2, 9, 7]
L.remove(9)
L.insert(1, 5)
print(L)
```
(a) [4, 5, 2, 9, 7] (b) [4, 5, 2, 7] (c) [4, 2, 5, 9, 7] (d) [5, 4, 2, 9, 7]

**2.** What is the output of the following code? **[1]**
```
s = "Green-Valley-Public-School"
print(s.split("-", 2))
```
(a) ['Green', 'Valley', 'Public', 'School'] (b) ['Green', 'Valley', 'Public-School'] (c) ['Green', 'Valley-Public-School'] (d) ['Green-Valley', 'Public-School']

**3.** Which of the following data types in Python is mutable? **[1]**
(a) tuple (b) string (c) dictionary (d) integer

**4.** In a relational database, a candidate key that is not chosen as the primary key of a table is called: **[1]**
(a) a foreign key (b) an alternate key (c) a composite key (d) a super key

**5.** What is the output of the following code? **[1]**
```
T = (10, 20, 30, 40)
print(T[1:3] * 2)
```
(a) (20, 30, 20, 30) (b) (40, 60) (c) (20, 30, 40, 20, 30, 40) (d) Error

**6.** Which of the following is a possible output of the program given below? **[1]**
```
import random
colours = ["RED", "BLUE", "PINK", "GOLD", "GREY"]
start = random.randint(1, 2)
stop = random.randint(3, 4)
for i in range(start, stop + 1):
    print(colours[i], end="#")
```
(a) RED#BLUE#PINK# (b) PINK#GOLD#GREY# (c) BLUE#PINK# (d) GOLD#GREY#

**7.** What is the output of the following code? **[1]**
```
d = {"Asha": 91, "Ravi": 78, "Meena": 85}
print(91 in d, "Ravi" in d)
```
(a) True True (b) False True (c) True False (d) False False

**8.** Which wireless transmission medium needs the sending and receiving antennas to be in line of sight of each other? **[1]**
(a) Twisted-pair cable (b) Radio waves (c) Microwaves (d) Optical fibre

**9.** The table STUDENT has the columns Name and Marks. Which query displays the names of students whose name starts with the letter S and whose marks are from 60 to 80 (both included)? **[1]**
(a) `SELECT Name FROM STUDENT WHERE Name LIKE 'S%' AND Marks BETWEEN 60 AND 80;`
(b) `SELECT Name FROM STUDENT WHERE Name LIKE '%S' AND Marks BETWEEN 60 AND 80;`
(c) `SELECT Name FROM STUDENT WHERE Name = 'S%' AND Marks BETWEEN 60 AND 80;`
(d) `SELECT Name FROM STUDENT WHERE Name LIKE 'S%' AND Marks BETWEEN (60, 80);`

**10.** What is the value of the expression `2 ** 3 ** 2 // 10 + 7 % 3` in Python? **[1]**
(a) 52 (b) 7 (c) 51 (d) 6

**11.** What is the output of `print(type(15 // 4.0))`? **[1]**
(a) <class 'int'> (b) <class 'float'> (c) <class 'str'> (d) Error

**12.** Which address is a 48-bit address given to the network interface card (NIC) of a device by its manufacturer? **[1]**
(a) IP address (b) MAC address (c) URL (d) Port number

**13.** A relation has 6 attributes and 25 tuples. Two new columns are added to it and 5 rows are deleted. The degree and the cardinality of the relation now are: **[1]**
(a) degree 8, cardinality 20 (b) degree 20, cardinality 8 (c) degree 4, cardinality 30 (d) degree 8, cardinality 25

**14.** What will the file log.txt contain after the following code is run? **[1]**
```
f = open("log.txt", "w")
try:
    f.write("Start ")
    x = 10 / 0
    f.write("Middle ")
except ZeroDivisionError:
    f.write("Error ")
finally:
    f.write("End")
    f.close()
```
(a) Start Middle End (b) Start Error End (c) Error End (d) Start Middle Error End

**15.** Which SQL clause is used with an aggregate function to put a condition on groups formed by GROUP BY? **[1]**
(a) WHERE (b) HAVING (c) ORDER BY (d) LIKE

**16.** What is the output of the following code? **[1]**
```
x = 5
def change():
    global x
    x = x + 3
    y = x * 2
    return y
y = 1
print(change(), x, y)
```
(a) 16 8 1 (b) 16 8 16 (c) 16 5 1 (d) Error

**17.** In which switching technique is a dedicated path set up between the sender and the receiver for the whole duration of the communication? **[1]**
(a) Packet switching (b) Circuit switching (c) Message switching (d) None of these

**18.** What is the output of the following code? **[1]**
```
s = "KENDRIYA"
print(s[-6:-1:2])
```
(a) NRY (b) NDR (c) ERY (d) NRA

**19.** Which command adds a new column Email of type VARCHAR(40) to an existing table MEMBER? **[1]**
(a) `ALTER TABLE MEMBER ADD Email VARCHAR(40);`
(b) `UPDATE MEMBER ADD Email VARCHAR(40);`
(c) `ALTER MEMBER ADD COLUMN Email VARCHAR(40);`
(d) `INSERT INTO MEMBER (Email) VARCHAR(40);`

**20.** Assertion (A): Opening an existing text file in 'w' mode erases its earlier contents.
Reason (R): In 'w' mode, the file pointer is placed at the end of the existing data in the file. **[1]**

**21.** Assertion (A): The query `SELECT * FROM STUDENT WHERE Bonus = NULL;` displays no rows, even if the Bonus of some students is NULL.
Reason (R): NULL stands for a missing or unknown value, so it cannot be tested with the = operator; IS NULL must be used instead. **[1]**

## Section B (14 marks)

**22.** (A) Differentiate between positional parameters and default parameters of a function in Python. Give an example of each. **[2]**
**OR**
(B) Differentiate between the readline() and readlines() methods of a text file object. Give an example of each.

**23.** Rohan wrote the following code to count the even numbers in a list, but it has errors. Rewrite the correct code and underline each correction. **[2]**
```
Def count_even(L)
    c = 0
    for n in range(L):
        if n % 2 = 0:
            c += 1
    return c
nums = [12, 7, 30, 5]
print(count_even(nums))
```

**24.** (A) Write a function `big_cities(P)`, where P is a dictionary with city names as keys and their population (in lakh) as values. The function should display the names of the cities whose population is more than 50. For example, for `P = {"Mumbai": 124, "Indore": 32, "Pune": 62, "Kochi": 21}` it should display Mumbai and Pune. **[2]**
**OR**
(B) Write a function `vowel_words(s)` that returns a list of the words in the string s that begin with a vowel (in either case). For example, for `s = "An apple a day keeps illness away"` it should return `['An', 'apple', 'a', 'illness', 'away']`.

**25.** (A) For `S = "Practice Paper 2027"`, write the output of each statement: **[2]**
(i) `print(S.find("Paper"))` (ii) `print(S.isalnum())` (iii) `print(S.lower().count("p"))` (iv) `print(S.replace("2027", "Board"))`
**OR**
(B) Write the output of the following code:
```
L = [5, 10, 15, 20]
for i in range(len(L)):
    if L[i] % 10 == 0:
        L[i] //= 5
    else:
        L[i] *= 2
print(L)
print(L[::-1] + L[1:2])
```

**26.** Write the output of the following code: **[2]**
```
stock = {"pen": 40, "pencil": 25, "eraser": 12, "sharpener": 30}
total = 0
for item in stock:
    if len(item) > 5:
        stock[item] -= 10
        total += stock[item]
    else:
        print(item, stock[item], sep=":")
print(total)
print(stock)
```

**27.** (A) A school records its visitors in a table VISITOR. **[2]**
(i) Write an SQL command to create the table VISITOR with the columns VisitorID (integer, primary key), VName (VARCHAR(30), cannot be left empty), VisitDate (date) and Purpose (VARCHAR(40)).
(ii) Write an SQL command to remove the column Purpose from the table VISITOR.
**OR**
(B) Differentiate between the DELETE and DROP commands of SQL. Give an example of each.

**28.** (A) (i) Expand TCP/IP and PPP. (ii) Give one difference between a hub and a switch. **[2]**
**OR**
(B) (i) Name the network topology in which every node is connected to a central device, and give one advantage of it. (ii) What is the use of a modem?

## Section C (9 marks)

**29.** (A) Write a Python function `vowel_lines()` that reads the text file POEM.TXT and displays only those lines that begin with a vowel (A, E, I, O or U, in either case). At the end, it should display the number of such lines. **[3]**
For example, if POEM.TXT contains:
```
Early birds sing at dawn
The river hums along
In the fields the farmers smile
Old trees give us shade
Rain brings the monsoon song
```
the output should be:
```
Early birds sing at dawn
In the fields the farmers smile
Old trees give us shade
Lines starting with a vowel: 3
```
**OR**
(B) Write a Python function `count_the()` that reads the text file ARTICLE.TXT and displays how many times the word "the" (in any case, as a whole word) occurs in it. Words are separated by spaces or new lines. For example, if ARTICLE.TXT contains:
```
The school fair was held in the main ground.
The students of Class XII ran the book stall
and there was a quiz in the evening.
```
the output should be: `Number of times 'the' occurs: 5`

**30.** A school canteen keeps a list `orders` of the day's orders. Each element is a list [OrderID, StudentName, Amount]. For example: **[3]**
```
orders = [[101, "Tanvi", 180], [102, "Harsh", 90], [103, "Zoya", 240],
          [104, "Dev", 150], [105, "Kiran", 175]]
```
Write the following functions to work on a stack `stk` (a list):
(i) `push_big(orders, stk)`: pushes [OrderID, StudentName] of every order whose Amount is more than 150 onto the stack. (1)
(ii) `pop_order(stk)`: pops and returns the top element of the stack. If the stack is empty, it displays "Stack is empty" and returns None. (1)
(iii) `show(stk)`: displays all the elements of the stack from top to bottom without removing them. If the stack is empty, it displays "None". (1)
For the list above, after `push_big(orders, stk)`, calling `show(stk)` should display:
```
[105, 'Kiran']
[103, 'Zoya']
[101, 'Tanvi']
```

**31.** (A) Write a function `make_dict(names)` that takes a list of names and returns a dictionary in which each key is a first letter and its value is the number of names that begin with that letter. For example, for `["Ishaan", "Riya", "Isha", "Kabir", "Rohan", "Ira"]` it should return `{'I': 3, 'R': 2, 'K': 1}`. **[3]**
**OR**
(B) Write the output of the following code:
```
def update(nums, k=2):
    for i in range(len(nums)):
        if i % k == 0:
            nums[i] = nums[i] + i
        else:
            nums[i] = nums[i] * k
    return sum(nums)

values = [3, 5, 2, 8, 6]
s1 = update(values)
print(values, s1)
s2 = update(values[1:4], 3)
print(values, s2)
word = "MONSOON"
print(word[::2].lower() + str(word.count("O")))
```

## Section D (16 marks)

**32.** A school runs summer workshops. Their details are stored in the table WORKSHOP given below. **[4]**

| WID | Title | Trainer | Category | Days | Fee |
|---|---|---|---|---|---|
| W101 | Robotics Basics | Neha Kulkarni | Technology | 5 | 1500 |
| W102 | Clay Modelling | Arjun Rao | Art | 3 | 600 |
| W103 | Python Games | Farah Siddiqui | Technology | 4 | 1200 |
| W104 | Kathak Steps | Ritika Das | Dance | 6 | 900 |
| W105 | Watercolour Art | Arjun Rao | Art | 5 | 800 |
| W106 | App Making | Neha Kulkarni | Technology | 7 | 1800 |
| W107 | Folk Dance | Ritika Das | Dance | 3 | 700 |
| W108 | Public Speaking | Kabir Mehta | Language | 2 | 500 |

(A) Write SQL queries to:
(i) display each Category and the number of workshops in it.
(ii) display the names of all the trainers, without repetition.
(iii) display the titles of the workshops whose title ends with "ing".
(iv) display the Title and Fee of all the workshops, with the highest fee first.
**OR**
(B) Write the output of the following queries:
(i) `SELECT Category, SUM(Fee) FROM WORKSHOP GROUP BY Category HAVING COUNT(*) > 1 ORDER BY Category;`
(ii) `SELECT Title FROM WORKSHOP WHERE Trainer LIKE '%Rao' AND Days > 3;`
(iii) `SELECT COUNT(DISTINCT Trainer) FROM WORKSHOP;`
(iv) `SELECT WID, Title FROM WORKSHOP WHERE Fee BETWEEN 700 AND 1200 ORDER BY Days DESC;`

**33.** The Eco Club of a school stores the data of its tree-plantation drive in a CSV file PLANT.CSV. Each record is [VolunteerID, Name, House, Saplings], and the file has no header row. Write the following functions: **[4]**
(i) `add_volunteer()`: accepts the details of one volunteer from the user and appends the record to PLANT.CSV. (2)
(ii) `top_planters()`: reads PLANT.CSV, displays the names of the volunteers who planted more than 10 saplings, and then displays the total number of saplings planted by all the volunteers. (2)

**34.** A school library uses the tables BOOK and ISSUE given below. **[4]**

Table: BOOK

| BookNo | Title | Author | Subject | Price |
|---|---|---|---|---|
| B201 | Light and Lenses | R. Menon | Physics | 450 |
| B202 | Calculus Made Clear | S. Iyer | Maths | 520 |
| B203 | Organic Reactions | P. Ghosh | Chemistry | 380 |
| B204 | Waves Around Us | R. Menon | Physics | 300 |
| B205 | Algebra Workbook | S. Iyer | Maths | 260 |
| B206 | Monsoon Stories | A. Thapar | Geography | 340 |

Table: ISSUE

| IssueNo | BookNo | StudentName | IssueDate |
|---|---|---|---|
| I01 | B201 | Aditi Sharma | 2026-11-10 |
| I02 | B203 | Faizan Ali | 2026-11-18 |
| I03 | B204 | Meher Kaur | 2026-11-20 |
| I04 | B202 | Aditi Sharma | 2026-12-02 |
| I05 | B206 | Tenzin Dorjee | 2026-12-05 |

Write SQL queries for the following:
(i) Increase the price of every Physics book by 10%. (1)
(ii) Display the Title and Price of the books whose Subject is Maths or Chemistry, using the IN operator. (1)
(iii) Display the Title, StudentName and IssueDate of every book that has been issued. (1)
(iv) (A) Display the names of the students who have been issued books written by R. Menon. (1)
**OR**
(iv) (B) Display each Subject and the number of books in it, only for the subjects that have more than one book. (1)

**35.** The database CANTEEN on a MySQL server has a table ITEMS with the columns ItemCode (VARCHAR(5)), ItemName (VARCHAR(20)), Price (integer) and Qty (integer). Write a Python function `update_stock()` that: **[4]**
- connects to the database using host "localhost", user "root" and password "tiffin@26";
- accepts an ItemCode and a new quantity from the user, and updates the Qty of that item in the table;
- then displays all the records of the items whose Qty is less than 20.

## Section E (10 marks)

**36.** The transport office of a school stores bus-pass records in a binary file BUSPASS.DAT. Each record is a list [PassNo, StudentName, Route, Fee]. Using the pickle module, write the following functions: **[5]**
(i) `add_pass()`: accepts one record from the user and appends it to BUSPASS.DAT. (2)
(ii) `update_fee(route, new_fee)`: changes the Fee of every pass for the given route to new_fee, and then displays the number of records updated. (3)

**37.** Vasundhara Vidya Niketan, a school in Nagpur, is setting up a network on its campus. The campus has four blocks: ADMIN, SCIENCE, LIBRARY and HOSTEL. The distances between the blocks and the number of computers in each block are given below. **[5]**

| Between blocks | Distance |
|---|---|
| ADMIN and SCIENCE | 80 m |
| ADMIN and LIBRARY | 60 m |
| ADMIN and HOSTEL | 150 m |
| SCIENCE and LIBRARY | 50 m |
| SCIENCE and HOSTEL | 120 m |
| LIBRARY and HOSTEL | 110 m |

| Block | Number of computers |
|---|---|
| ADMIN | 30 |
| SCIENCE | 90 |
| LIBRARY | 25 |
| HOSTEL | 15 |

(i) Suggest the most suitable block for the server, with a reason. (1)
(ii) Suggest a cable layout to connect the four blocks, and name its topology. (1)
(iii) The blocks are to be joined with twisted-pair Ethernet cable. In your layout, between which blocks should a repeater be placed? Also state where a switch is needed. (1)
(iv) The cable to the HOSTEL runs past the school's generator room, which causes heavy electrical interference. Which guided medium is best for this link? Give a reason. (1)
(v) (A) The school wants to send circulars to parents by e-mail. Which protocol is used to send e-mail? (1)
**OR**
(v) (B) What is VoIP? How can the school use it?

## Answers

Marking-scheme style answers. Award marks for the key steps shown; any correct method or equivalent correct code gets full credit.

### Section A

1. (a) [4, 5, 2, 9, 7] — remove(9) deletes only the first 9, giving [4, 2, 9, 7]; insert(1, 5) then puts 5 at index 1.
2. (b) ['Green', 'Valley', 'Public-School'] — with maxsplit 2, the string is split at the first two hyphens only, so the rest stays as one piece.
3. (c) dictionary — a dictionary can be changed in place (items added, removed or changed). Tuples, strings and integers are immutable.
4. (b) an alternate key — every candidate key other than the one chosen as the primary key is an alternate key.
5. (a) (20, 30, 20, 30) — T[1:3] is (20, 30), and `* 2` repeats it.
6. (b) PINK#GOLD#GREY# — start is 1 or 2 and stop is 3 or 4, so the output always begins at BLUE or PINK and ends at GOLD or GREY. The only possible outputs are BLUE#PINK#GOLD#, BLUE#PINK#GOLD#GREY#, PINK#GOLD# and PINK#GOLD#GREY#. RED (index 0) can never print, (c) would need stop = 2 and (d) would need start = 3.
7. (b) False True — the in operator checks only the keys of a dictionary. 91 is a value, not a key, so 91 in d is False; "Ravi" is a key, so the second test is True.
8. (c) Microwaves — microwave antennas must face each other in line of sight. Radio waves spread in all directions, and twisted pair and optical fibre are wired (guided) media.
9. (a) `SELECT Name FROM STUDENT WHERE Name LIKE 'S%' AND Marks BETWEEN 60 AND 80;` — 'S%' matches names beginning with S, and BETWEEN includes both end values. '%S' matches names ending with S, = does not use wildcards, and BETWEEN (60, 80) is wrong syntax.
10. (a) 52 — the `**` operator is evaluated right to left and before `//` and `%`, so `2 ** 3 ** 2` = `2 ** 9` = 512. Then 512 // 10 = 51 and 7 % 3 = 1, and 51 + 1 = 52.
11. (b) <class 'float'> — floor division with a float operand gives a float: 15 // 4.0 = 3.0.
12. (b) MAC address — the Media Access Control address is a 48-bit physical address burnt into the NIC by its manufacturer.
13. (a) degree 8, cardinality 20 — degree is the number of attributes (6 + 2 = 8) and cardinality is the number of tuples (25 − 5 = 20).
14. (b) Start Error End — "Start " is written, then 10 / 0 raises ZeroDivisionError, so "Middle " is skipped. The except block writes "Error " and the finally block always runs and writes "End".
15. (b) HAVING — WHERE filters rows before grouping; HAVING puts a condition on the groups, for example HAVING COUNT(*) > 1.
16. (a) 16 8 1 — global x makes the function change the global x to 8 and return y = 16. The y inside the function is local, so the global y stays 1.
17. (b) Circuit switching — a dedicated physical path is set up before data is sent and is kept until the communication ends (as in a telephone call).
18. (a) NRY — the indices of "KENDRIYA" are K0 E1 N2 D3 R4 I5 Y6 A7. s[-6:-1:2] is s[2:7:2], that is, indices 2, 4 and 6: N, R, Y.
19. (a) `ALTER TABLE MEMBER ADD Email VARCHAR(40);` — ALTER TABLE is the DDL command that changes the structure of a table; UPDATE and INSERT change data, not structure.
20. (c) — A is true: 'w' mode creates a new empty file, erasing an existing file's contents. R is false: in 'w' mode the file pointer is at the beginning of the (now empty) file; it is 'a' mode that places it at the end.
21. (a) — Both are true. Any comparison with NULL using = gives an unknown result, not true, so no row is selected; the correct condition is Bonus IS NULL. R correctly explains A.

### Section B

**22.** (A) Positional parameters receive values in the order in which the arguments are passed, and a value must be supplied for each of them. A default parameter has a value given in the function header, so its argument may be left out in the call; default parameters must come after the non-default ones. (1)
Example: in `def fee(amount, rate=5):`, amount is positional and rate is a default parameter. `fee(1000)` uses rate = 5, while `fee(1000, 8)` uses rate = 8. (1)
**OR** (B) readline() reads one line from the file (up to and including the newline character) and returns it as a string. readlines() reads all the remaining lines and returns them as a list of strings, one string per line. (1)
Example: `first = f.readline()` gives the first line as a string; `lines = f.readlines()` gives a list such as ['line 1\n', 'line 2\n']. (1)

**23.** Corrected code (the four corrections, underlined in the answer sheet, are marked here with comments): (½ mark for each correction)
```
def count_even(L):          # 'def' in lower case, and colon added
    c = 0
    for n in L:             # loop over the list itself, not range(L)
        if n % 2 == 0:      # == for comparison, not =
            c += 1
    return c
nums = [12, 7, 30, 5]
print(count_even(nums))
```
The corrected program prints 2.

**24.** (A) (½ mark for the function header, ½ for the loop, ½ for the condition, ½ for display)
```
def big_cities(P):
    for city in P:
        if P[city] > 50:
            print(city)
```
For the example dictionary, this displays Mumbai and Pune, each on its own line.
**OR** (B) (½ mark for the header, ½ for split(), ½ for the vowel check, ½ for building and returning the list)
```
def vowel_words(s):
    result = []
    for w in s.split():
        if w[0] in "AEIOUaeiou":
            result.append(w)
    return result
```

**25.** (A) (½ mark for each correct output)
(i) 9 (ii) False (the string contains spaces) (iii) 3 (iv) Practice Paper Board
**OR** (B) (1 mark for each correct line)
```
[10, 2, 30, 4]
[4, 30, 2, 10, 2]
```
10 and 20 are divisible by 10, so they become 10 // 5 = 2 and 20 // 5 = 4; 5 and 15 are doubled to 10 and 30. L[::-1] is [4, 30, 2, 10] and L[1:2] is [2].

**26.** (½ mark for the first line, ½ for the second, 1 for the dictionary)
```
pen:40
37
{'pen': 40, 'pencil': 15, 'eraser': 2, 'sharpener': 20}
```
Only "pen" has 5 or fewer letters, so only it is printed. pencil, eraser and sharpener each lose 10, and total = 15 + 2 + 20 = 37.

**27.** (A) (1 mark for each correct command)
(i) `CREATE TABLE VISITOR (VisitorID INT PRIMARY KEY, VName VARCHAR(30) NOT NULL, VisitDate DATE, Purpose VARCHAR(40));`
(ii) `ALTER TABLE VISITOR DROP COLUMN Purpose;`
**OR** (B) DELETE is a DML command that removes rows (all rows, or those matching a WHERE condition); the table structure stays. DROP is a DDL command that removes the whole table, both its structure and its data. (1)
Examples: `DELETE FROM VISITOR WHERE VisitorID = 7;` and `DROP TABLE VISITOR;` (½ mark each)

**28.** (A) (i) TCP/IP: Transmission Control Protocol/Internet Protocol. PPP: Point-to-Point Protocol. (½ mark each)
(ii) A hub sends the incoming data to all its ports, whereas a switch sends the data only to the port of the destination device (it uses MAC addresses). (1)
**OR** (B) (i) Star topology. (½) Advantage: a fault in one node or its cable does not affect the rest of the network, and faults are easy to find (any one). (½)
(ii) A modem converts digital signals from a computer into analog signals for sending over a telephone line, and converts the received analog signals back into digital form (modulation and demodulation). (1)

### Section C

**29.** (A) (½ mark for opening the file, ½ for reading lines, 1 for the vowel check and display, ½ for the count, ½ for closing)
```
def vowel_lines():
    f = open("POEM.TXT", "r")
    count = 0
    for line in f:
        if line[0] in "AEIOUaeiou":
            print(line, end="")
            count += 1
    f.close()
    print("Lines starting with a vowel:", count)
```
**OR** (B) (½ mark for opening the file, ½ for reading, ½ for split(), 1 for the case-insensitive comparison and count, ½ for display)
```
def count_the():
    f = open("ARTICLE.TXT", "r")
    data = f.read()
    f.close()
    count = 0
    for w in data.split():
        if w.lower() == "the":
            count += 1
    print("Number of times 'the' occurs:", count)
```
For the example file, this displays 5. "there" is not counted, because it is not the whole word "the".

**30.** (1 mark for each function)
```
def push_big(orders, stk):
    for rec in orders:
        if rec[2] > 150:
            stk.append([rec[0], rec[1]])

def pop_order(stk):
    if len(stk) == 0:
        print("Stack is empty")
        return None
    return stk.pop()

def show(stk):
    if len(stk) == 0:
        print("None")
    else:
        for i in range(len(stk) - 1, -1, -1):
            print(stk[i])
```
For the given list, orders 101, 103 and 105 are pushed (104 has Amount 150, which is not more than 150). Successive calls of pop_order(stk) return [105, 'Kiran'], [103, 'Zoya'] and [101, 'Tanvi']; a fourth call displays "Stack is empty" and returns None.

**31.** (A) (½ mark for the header and empty dictionary, ½ for the loop, 1½ for updating the count of the first letter, ½ for returning)
```
def make_dict(names):
    d = {}
    for n in names:
        first = n[0]
        if first in d:
            d[first] += 1
        else:
            d[first] = 1
    return d
```
**OR** (B) (1 mark for each correct line)
```
[3, 10, 4, 16, 10] 43
[3, 10, 4, 16, 10] 70
mnon3
```
First call (k = 2): even indices 0, 2, 4 get i added (3, 4, 10) and odd indices 1, 3 are doubled (10, 16); the list is changed in place and the sum is 43. Second call: the slice values[1:4] is a new list [10, 4, 16], so values does not change; with k = 3, index 0 gets 0 added (10) and indices 1, 2 are tripled (12, 48), so the sum is 70. word[::2] is "MNON", and "MONSOON" has three O's.

### Section D

**32.** (A) (1 mark for each correct query)
(i) `SELECT Category, COUNT(*) FROM WORKSHOP GROUP BY Category;`
(ii) `SELECT DISTINCT Trainer FROM WORKSHOP;`
(iii) `SELECT Title FROM WORKSHOP WHERE Title LIKE '%ing';`
(iv) `SELECT Title, Fee FROM WORKSHOP ORDER BY Fee DESC;`
**OR** (B) (1 mark for each correct output)
(i)

| Category | SUM(Fee) |
|---|---|
| Art | 1400 |
| Dance | 1600 |
| Technology | 4500 |

(ii)

| Title |
|---|
| Watercolour Art |

(iii)

| COUNT(DISTINCT Trainer) |
|---|
| 5 |

(iv)

| WID | Title |
|---|---|
| W104 | Kathak Steps |
| W105 | Watercolour Art |
| W103 | Python Games |
| W107 | Folk Dance |

**33.** (i) (½ mark for importing csv and opening in append mode, ½ for the writer object, ½ for input, ½ for writerow)
(ii) (½ mark for opening in read mode and the reader object, ½ for the loop, ½ for the condition and display, ½ for the total)
```
import csv

def add_volunteer():
    f = open("PLANT.CSV", "a", newline="")
    w = csv.writer(f)
    vid = input("Volunteer ID: ")
    name = input("Name: ")
    house = input("House: ")
    saplings = int(input("Saplings planted: "))
    w.writerow([vid, name, house, saplings])
    f.close()

def top_planters():
    f = open("PLANT.CSV", "r", newline="")
    r = csv.reader(f)
    total = 0
    for rec in r:
        total += int(rec[3])
        if int(rec[3]) > 10:
            print(rec[1])
    f.close()
    print("Total saplings planted:", total)
```
Check: if PLANT.CSV holds V01, Nitya Joshi, Ganga, 12; V02, Aarav Pillai, Yamuna, 8; V03, Simran Gill, Kaveri, 15 and V04, Rohit Yadav, Ganga, 10, then top_planters() displays Nitya Joshi and Simran Gill, followed by "Total saplings planted: 45".

**34.** (1 mark for each correct query)
(i) `UPDATE BOOK SET Price = Price + Price * 0.10 WHERE Subject = 'Physics';`
(This changes the prices of B201 to 495 and B204 to 330.)
(ii) `SELECT Title, Price FROM BOOK WHERE Subject IN ('Maths', 'Chemistry');`
(iii) `SELECT Title, StudentName, IssueDate FROM BOOK, ISSUE WHERE BOOK.BookNo = ISSUE.BookNo;`
(iv) (A) `SELECT StudentName FROM BOOK, ISSUE WHERE BOOK.BookNo = ISSUE.BookNo AND Author = 'R. Menon';`
(This displays Aditi Sharma and Meher Kaur.)
**OR** (iv) (B) `SELECT Subject, COUNT(*) FROM BOOK GROUP BY Subject HAVING COUNT(*) > 1;`
(This displays Maths 2 and Physics 2.)

**35.** (1 mark for importing the module and connecting, ½ for the cursor, ½ for input, 1 for the UPDATE with commit(), 1 for the SELECT, fetchall() and display)
```
import mysql.connector

def update_stock():
    con = mysql.connector.connect(host="localhost", user="root",
                                  password="tiffin@26", database="CANTEEN")
    cur = con.cursor()
    code = input("Enter item code: ")
    qty = int(input("Enter new quantity: "))
    cur.execute("UPDATE ITEMS SET Qty = %s WHERE ItemCode = %s", (qty, code))
    con.commit()
    cur.execute("SELECT * FROM ITEMS WHERE Qty < %s", (20,))
    rows = cur.fetchall()
    for row in rows:
        print(row)
    con.close()
```
Without commit(), the change made by UPDATE is not saved in the database. (The query may also be built with format() or an f-string, for example `"UPDATE ITEMS SET Qty = {} WHERE ItemCode = '{}'".format(qty, code)`.)

### Section E

**36.** (i) (½ mark for importing pickle and opening in "ab" mode, ½ for input, ½ for pickle.dump(), ½ for closing)
(ii) (½ mark for opening in "rb" mode, 1 for reading all records with the EOFError check, ½ for changing the fee and counting, ½ for writing all records back in "wb" mode, ½ for displaying the count)
```
import pickle

def add_pass():
    f = open("BUSPASS.DAT", "ab")
    pno = int(input("Pass number: "))
    name = input("Student name: ")
    route = input("Route: ")
    fee = int(input("Monthly fee: "))
    rec = [pno, name, route, fee]
    pickle.dump(rec, f)
    f.close()

def update_fee(route, new_fee):
    records = []
    count = 0
    f = open("BUSPASS.DAT", "rb")
    try:
        while True:
            rec = pickle.load(f)
            if rec[2] == route:
                rec[3] = new_fee
                count += 1
            records.append(rec)
    except EOFError:
        f.close()
    f = open("BUSPASS.DAT", "wb")
    for rec in records:
        pickle.dump(rec, f)
    f.close()
    print(count, "record(s) updated")
```
Check: with the records [501, 'Ishita Bose', 'R1', 1100], [502, 'Manav Goyal', 'R2', 1200], [503, 'Anaya Reddy', 'R2', 1200] and [504, 'Yash Thakur', 'R3', 900] in the file, `update_fee("R2", 1350)` displays "2 record(s) updated" and the two R2 passes now have Fee 1350.

**37.** (i) SCIENCE block, because it has the largest number of computers (90). Placing the server there keeps most of the network traffic inside one block. (1)
(ii) Star topology with the SCIENCE block (server) at the centre: SCIENCE–ADMIN (80 m), SCIENCE–LIBRARY (50 m) and SCIENCE–HOSTEL (120 m). (1)
```
                 ADMIN
                   |  80 m
LIBRARY --50 m-- SCIENCE (server) --120 m-- HOSTEL
```
(Also accept a correctly drawn layout that uses the least cable, such as SCIENCE–LIBRARY, LIBRARY–ADMIN and LIBRARY–HOSTEL, 220 m in all.)
(iii) A repeater should be placed on the SCIENCE–HOSTEL link, because it is 120 m long, more than the 100 m that a twisted-pair Ethernet segment can carry without the signal weakening. (In the least-cable layout, it goes on the LIBRARY–HOSTEL link, 110 m.) A switch is needed in every block, to connect the computers of that block to one another and to the network. (1)
(iv) Optical fibre, because it carries data as light and so is not affected by electrical (electromagnetic) interference; it also gives very high speed over long distances (so no repeater is needed on a fibre link of this length). (1)
(v) (A) SMTP (Simple Mail Transfer Protocol) is used to send e-mail. (1)
**OR** (v) (B) VoIP (Voice over Internet Protocol) lets voice calls be made over the Internet or a computer network instead of ordinary telephone lines. The school can use it for low-cost calls between its blocks (for example, from ADMIN to HOSTEL) and to talk to parents over the Internet. (1)

### Unit-wise marks

Only one alternative of each internal choice is counted.

| Unit | Questions | Marks |
|---|---|---|
| I. Computational Thinking and Programming – 2 | 1, 2, 3, 5, 6, 7, 10, 11, 14, 16, 18, 20, 22, 23, 24, 25, 26, 29, 30, 31, 33, 36 | 40 |
| II. Computer Networks | 8, 12, 17, 28, 37 | 10 |
| III. Database Management | 4, 9, 13, 15, 19, 21, 27, 32, 34, 35 | 20 |
| **Total** | 37 questions | **70** |

---

*Aarambh practice paper for revision. Check the latest official sample paper and marking scheme on CBSE's academic website before the exam.*
