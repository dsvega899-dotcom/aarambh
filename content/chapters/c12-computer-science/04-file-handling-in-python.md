---
title: File Handling in Python: Text and Binary Files
chapter: 4
summary: Text and binary files, open modes, reading, writing, seek() and tell(), the pickle module, paths, and board-style text and binary file programs.
---
## Chapter coverage

- ✅ 2.1 Introduction to Files · why programs need files, secondary storage
- ✅ 2.2 Types of Files · text files, EOL character, binary files
- ✅ 2.3 Opening and Closing a Text File · open(), file object, attributes (closed, mode, name), file modes table, close(), the with clause
- ✅ 2.4 Writing to a Text File · write(), writelines(), flush()
- ✅ 2.5 Reading from a Text File · read(n), readline(n), readlines(), Program 2-1
- ✅ 2.6 Setting Offsets in a File · tell(), seek(offset, reference_point), text-mode restriction, Program 2-2
- ✅ 2.7 Creating and Traversing a Text File · Programs 2-3, 2-4, 2-5
- ✅ 2.8 The Pickle Module · serialisation, dump(), load(), EOFError, Programs 2-6, 2-7, 2-8
- ✅ CBSE syllabus addition: relative and absolute paths (Windows and Linux)
- ✅ CBSE syllabus addition: manipulating data in a text file (counting, filtering, copying, replacing)
- ✅ CBSE syllabus addition: binary file operations on records (create, display, search, append, update, delete)
- ✅ NCERT exercise solutions (all 10 questions)
- ✅ NCERT Activities 2.1–2.4, Think and Reflect boxes and the Note on \n

> **CBSE 2026-27:** File handling is part of Unit 1, Computational Thinking and Programming-2 (40 marks), and it is one of the most heavily tested topics in the paper. The syllabus asks for: text, binary and CSV files; relative and absolute paths; text file modes r, r+, w, w+, a, a+; opening a file with and without the `with` clause; write(), writelines(), read(), readline(), readlines(); seek() and tell(); manipulation of data in a text file; binary file modes rb, rb+, wb, wb+, ab, ab+; pickle's dump() and load(); and read, write/create, search, append and update operations on a binary file. CSV files are covered in the next chapter. This chapter follows NCERT Class XII Chapter 2 and adds the CBSE topics the book does not cover in detail.

## 2.1 Introduction to Files

Every program you have written so far keeps its data in variables. Variables live in RAM (main memory), and RAM is **volatile**: the moment the program ends, or the computer is switched off, the values vanish. If a school's result program asks a teacher to type the marks of 40 students, all 40 entries are lost when the program stops, and the teacher must type them again next time.

To keep data for later use we store it on **secondary storage** such as a hard disk, SSD or pen drive. Data on secondary storage is organised into **files**.

**Definition.** A *file* is a named location on secondary storage where related data is stored permanently, so that it can be read again later.

You have already used files without thinking about them: every Python program you save is a file with the extension `.py`. In this chapter we learn how a Python program itself can create files, write data into them, and read the data back. This lets a program:

- save its output for later (results, reports, logs),
- take large amounts of input from a file instead of the keyboard,
- share data with other programs.

**Common mistake:** saying files are stored "in memory". Files are stored on secondary storage; only the part being worked on is brought into RAM.

## 2.2 Types of Files

At the lowest level every file, whatever it contains, is a sequence of bits (0s and 1s) grouped into bytes. What differs is how those bytes are meant to be interpreted. Python (and the CBSE syllabus) divides files into two broad types: **text files** and **binary files**.

### 2.2.1 Text file

A **text file** stores data as characters that a human can read. Each character is stored as a number using an encoding scheme such as ASCII or Unicode (UTF-8). For example, the word `Hello` is stored as the five byte values 72, 101, 108, 108, 111, because those are the ASCII codes of H, e, l, l, o:

```python
print([ord(c) for c in "Hello"])
print(list("Hello".encode()))
```

Output:

```
[72, 101, 108, 108, 111]
[72, 101, 108, 108, 111]
```

When you open a text file in an editor such as Notepad, the editor converts these codes back into characters, so you see readable text. Examples: `.txt` files, Python source files `.py`, `.csv` files, `.html` files.

A text file is organised as a sequence of **lines**. The end of each line is marked by a special **End of Line (EOL)** character. In Python the EOL character is the newline `'\n'`. (On disk, Windows actually stores a line ending as the two characters `\r\n`, but Python's text mode converts this to and from `'\n'` for you, so inside your program a line always ends with `'\n'`.)

### 2.2.2 Binary file

A **binary file** stores data in the same raw form in which it is held in memory, not as readable characters. Images (`.jpg`, `.png`), audio (`.mp3`), video (`.mp4`), executable programs (`.exe`), compressed archives (`.zip`) and Python's own pickled data files (`.dat`, by convention) are binary files.

If you open a binary file in a text editor you see strange symbols ("garbage"), because the editor tries to treat arbitrary bytes as character codes. A binary file can be used only by a program that knows its format: an image viewer for a `.jpg`, a media player for an `.mp3`. Binary files have no EOL characters and are not divided into lines. Because every byte matters, changing even one bit can corrupt a binary file so that it no longer opens.

| Point of comparison | Text file | Binary file |
|---|---|---|
| Contents | Characters encoded in ASCII/Unicode | Raw bytes, same as in memory |
| Human readable? | Yes, in any text editor | No; needs the right program |
| Lines and EOL | Organised in lines ending with `'\n'` | No lines, no EOL |
| Translation | Newline translation and encoding/decoding happen | No translation; bytes read exactly as stored |
| Speed and size | Slower, often larger (numbers stored as digits) | Faster, compact |
| Python data type read/written | `str` | `bytes` (or Python objects via pickle) |
| Modes | `r, w, a, r+, w+, a+` | `rb, wb, ab, rb+, wb+, ab+` |
| Examples | `.txt`, `.py`, `.csv` | `.jpg`, `.mp3`, `.exe`, `.dat` |

## 2.3 Opening and Closing a Text File

Working with any file always follows three steps:

1. **Open** the file. This connects the file on disk to a *file object* in your program.
2. **Process** the file: read from it, write to it, or both.
3. **Close** the file, so that all data is saved and the connection is released.

### 2.3.1 Opening a file

The built-in function `open()` opens a file and returns a **file object** (also called a **file handle**). All later reading and writing is done through this object.

Syntax:

```
file_object = open(file_name, access_mode)
```

- `file_name` is a string: the name of the file, for example `"myfile.txt"`. If the file is not in the current working directory, give its path as well (see the CBSE addition on paths below).
- `access_mode` is a string that says what you intend to do with the file: read, write, append, or a combination, and whether it is a text or binary file. It is **optional**; if you leave it out the file is opened in read mode `'r'` as a text file.

Example:

```python
myObject = open("myfile.txt", "a+")
```

This opens `myfile.txt` for appending and reading. If the file does not exist, it is created.

**The file object and its attributes.** A file object stores information about the open file. Three attributes are in the syllabus:

| Attribute | Meaning |
|---|---|
| `file.closed` | `True` if the file is closed, `False` if it is still open |
| `file.mode` | The access mode with which the file was opened |
| `file.name` | The name of the file |

```python
f = open("t.txt", "w")      # create a small file first
f.write("HELLO WORLD\n")
f.close()

f = open("t.txt")           # no mode given: 'r' is used
print(f.closed, f.mode, f.name)
f.close()
print(f.closed)
```

Output:

```
False r t.txt
True
```

Note that these are attributes, not methods: write `f.closed`, not `f.closed()`.

**The file offset (file pointer).** Every open file has a position called the *file offset* or *file pointer*. It marks where the next read or write will happen. Reading or writing moves it forward automatically. Where it starts depends on the mode: at the beginning of the file for read and write modes, and at the end for append modes.

### File open modes

The table below lists every mode in the syllabus. Each behaviour in it was checked by actually opening an existing six-byte file and a missing file in every mode and recording what happened.

| Mode | Description | If the file does not exist | If the file exists | Offset at opening |
|---|---|---|---|---|
| `r` | Text, read only (default mode) | `FileNotFoundError` | Contents kept | Beginning |
| `rb` | Binary, read only | `FileNotFoundError` | Contents kept | Beginning |
| `r+` | Text, read **and** write | `FileNotFoundError` | Contents kept; writing overwrites from the current position | Beginning |
| `rb+` | Binary, read and write | `FileNotFoundError` | Contents kept | Beginning |
| `w` | Text, write only | New file created | **All contents erased** (truncated to 0 bytes) | Beginning |
| `wb` | Binary, write only | New file created | All contents erased | Beginning |
| `w+` | Text, write and read | New file created | All contents erased | Beginning |
| `wb+` | Binary, write and read | New file created | All contents erased | Beginning |
| `a` | Text, append (write at end) | New file created | Contents kept; new data added at the end | End |
| `ab` | Binary, append | New file created | Contents kept | End |
| `a+` | Text, append and read | New file created | Contents kept | End |
| `ab+` | Binary, append and read | New file created | Contents kept | End |

![Table of the twelve Python file modes showing for each whether it reads, writes, what happens when the file is missing, whether old contents survive, and where the offset starts](diagrams/c12-computer-science/ch04-file-modes.svg)

How to remember the modes:

- The first letter says the main purpose: **r** = read (file must exist), **w** = write (fresh file, old data destroyed), **a** = append (add at the end, old data safe).
- **b** means binary. Without `b` the file is treated as text.
- **+** adds the missing operation: `r+` can also write, `w+` and `a+` can also read.
- The order of letters does not matter to Python: NCERT also writes `r+` as `+r`, `wb+` as `+wb`, and `a+` as `+a`. We tested `'+r'`, `'+wb'` and `'+a'` and they behave exactly like `'r+'`, `'wb+'` and `'a+'`. In exams, write the usual form (`r+`, `wb+`, `a+`).

Some behaviours that are easy to get wrong, all verified:

```python
with open('t.txt', 'w') as f:
    f.write('HELLO WORLD\n')

f = open('t.txt', 'a+')
print(repr(f.read()))     # offset is at the END, so nothing is left to read
f.seek(0)
print(repr(f.read()))     # after moving to the start we can read
f.seek(0)
f.write('XY')             # append mode: written at the end anyway
f.seek(0)
print(repr(f.read()))
f.close()

f = open('t.txt', 'r+')   # r+: offset at start, writing overwrites
f.write('ab')
f.seek(0)
print(repr(f.read()))
f.close()
```

Output:

```
''
'HELLO WORLD\n'
'HELLO WORLD\nXY'
'abLLO WORLD\nXY'
```

So: in any append mode, **writes always go to the end of the file**, even after `seek(0)`. In `r+`, writing at the start **overwrites** existing characters; it does not insert.

Using a mode for the wrong operation raises an error:

```python
f = open("t.txt", "r")
f.write("x")
```

```
Traceback (most recent call last):
  File "e6.py", line 2, in <module>
    f.write("x")
    ~~~~~~~^^^^^
io.UnsupportedOperation: not writable
```

Similarly, calling `read()` on a file opened in `'w'` mode gives `io.UnsupportedOperation: not readable`, and opening a missing file in `'r'` mode gives:

```
FileNotFoundError: [Errno 2] No such file or directory: 'nofile.txt'
```

### 2.3.2 Closing a file

When you have finished with a file, close it with the `close()` method:

```
file_object.close()
```

Why closing matters:

- **Data is saved.** Python does not write each piece of data to the disk immediately; it collects it in a memory area called a **buffer** and writes it in larger chunks. `close()` **flushes** (writes out) anything left in the buffer. If a program crashes before closing, data in the buffer can be lost.
- **Resources are released.** The operating system allows a program only a limited number of open files. Closing frees the file so that other programs (and your own program, in another mode) can use it.
- **The file object is no longer usable.** After closing, any read or write on it raises `ValueError: I/O operation on closed file.`

Python does close files automatically in some situations, for example when the program ends normally, or when the same file-object variable is reassigned to another opened file (the old object is then discarded and its file closed). But relying on this is poor practice; close files explicitly or use `with`.

### 2.3.3 Opening a file using the with clause

The `with` statement opens a file and **closes it automatically** when the indented block ends, even if an error (exception) occurs inside the block.

Syntax:

```
with open(file_name, access_mode) as file_object:
    statements that use file_object
```

Example:

```python
with open("with_demo.txt", "w") as f:
    f.write("abc")
    print(f.closed)        # still inside the block
print(f.closed)            # block over: closed automatically

try:
    with open("with_demo.txt") as g:
        x = 1 / 0          # an error inside the block
except ZeroDivisionError:
    print("error caught; closed =", g.closed)
```

Output:

```
False
True
error caught; closed = True
```

Advantages of `with`: no need to call `close()`, the file cannot be left open by mistake, and it is closed safely even when an exception interrupts the program. One `with` can open several files, separated by commas:

```
with open("a.txt") as fin, open("b.txt", "w") as fout:
    ...
```

## 2.4 Writing to a Text File

To write into a text file, open it in a mode that allows writing: `w`, `a`, `r+`, `w+` or `a+`.

- With `w` (or `w+`), any existing contents are **erased first**, and writing starts at the beginning.
- With `a` (or `a+`), existing contents are **kept** and new data is added at the end.

Python provides two methods for writing: `write()` and `writelines()`.

### 2.4.1 The write() method

`write()` takes **one string** as argument, writes it to the file and **returns the number of characters written**.

```python
myobject = open("myfile.txt", 'w')
n = myobject.write("Hey I have started using files in Python\n")
print(n)
marks = 58
print(myobject.write(str(marks)))    # numbers must be converted to str
myobject.close()
print(repr(open("myfile.txt").read()))
```

Output:

```
41
2
'Hey I have started using files in Python\n58'
```

Points to note:

- The sentence has 40 visible characters plus the newline `'\n'`, so `write()` returns 41. In the Python shell (interactive mode) this number is displayed automatically after the call.
- `write()` does **not** add a newline by itself. If you want the next data on a new line you must include `'\n'` yourself.
- `write()` accepts only a string. Passing a number is an error:

```
Traceback (most recent call last):
  File "e4.py", line 2, in <module>
    f.write(58)
    ~~~~~~~^^^^
TypeError: write() argument must be str, not int
```

So convert numbers with `str()` first, as in `myobject.write(str(marks))`.

- `write()` actually places the data in the buffer. The data reaches the disk when the buffer fills, when the file is closed, or when you call **`flush()`**. `file_object.flush()` forces the buffer to be written to disk immediately without closing the file; this is useful in long-running programs.

### 2.4.2 The writelines() method

`writelines()` writes **several strings at once**. It takes an iterable of strings, usually a list or tuple, and writes them one after another. It does **not** return the number of characters (it returns `None`), and like `write()` it does **not** add newlines between the strings.

```python
myobject = open("myfile.txt", 'w')
lines = ["Hello everyone\n", "Writing multiline strings\n", "This is the third line"]
r = myobject.writelines(lines)
print(r)
myobject.close()
print(repr(open("myfile.txt").read()))
```

Output:

```
None
'Hello everyone\nWriting multiline strings\nThis is the third line'
```

Opening `myfile.txt` in a text editor now shows three lines:

```
Hello everyone
Writing multiline strings
This is the third line
```

**Think and reflect: can we pass a tuple of numbers to writelines()?** A tuple is allowed as the container, but every item inside must be a string. A tuple of numbers gives an error, produced here:

```python
f = open("t.txt", "w")
f.writelines((1, 2, 3))
```

```
Traceback (most recent call last):
  File "e3.py", line 2, in <module>
    f.writelines((1,2,3))
    ~~~~~~~~~~~~^^^^^^^^^
TypeError: write() argument must be str, not int
```

A tuple of strings such as `("1\n", "2\n", "3\n")` works fine.

| write() | writelines() |
|---|---|
| Argument: a single string | Argument: an iterable (list/tuple) of strings |
| Returns the number of characters written | Returns `None` |
| Writes one string per call | Writes many strings in one call |

## 2.5 Reading from a Text File

To read a file, open it in a mode that allows reading: `r`, `r+`, `w+` or `a+`. (Remember that `w+` erases the file first, and `a+` starts at the end, so you must `seek(0)` before reading in `a+`.) Python offers three methods for reading. For the examples below, `myfile.txt` contains the three lines written by `writelines()` above.

### 2.5.1 The read() method

```
file_object.read(n)
```

`read(n)` reads and returns **n characters** (n bytes in a binary file) starting from the current position, and moves the offset forward by n. If `n` is omitted or negative, it reads **everything from the current position to the end** of the file and returns it as one string. At the end of the file it returns an empty string `''`.

```python
myobject = open("myfile.txt", 'r')
print(repr(myobject.read(10)))
print(repr(myobject.read(5)))
print(repr(myobject.read()))
print(repr(myobject.read()))      # already at end of file
myobject.close()
```

Output:

```
'Hello ever'
'yone\n'
'Writing multiline strings\nThis is the third line'
''
```

Notice that the second `read(5)` continued from where the first one stopped. The newline counts as one character.

### 2.5.2 The readline([n]) method

```
file_object.readline(n)
```

`readline()` reads **one complete line**, up to and including the newline character `'\n'`, and returns it as a string. If `n` is given, it reads at most `n` characters, but it never goes past the end of the current line. At the end of the file it returns `''`.

```python
myobject = open("myfile.txt", 'r')
print(repr(myobject.readline(10)))
print(repr(myobject.readline()))     # rest of line 1
print(repr(myobject.readline()))
print(repr(myobject.readline()))     # last line has no '\n'
print(repr(myobject.readline()))     # end of file
myobject.close()
```

Output:

```
'Hello ever'
'yone\n'
'Writing multiline strings\n'
'This is the third line'
''
```

**Reading a whole file line by line with readline().** Since `readline()` returns `''` at the end, and an empty string is false, a `while` loop can keep reading until the file is finished:

```python
myobject = open("myfile.txt", 'r')
line = myobject.readline()
while line:                  # '' is False, so the loop stops at end of file
    print(line)
    line = myobject.readline()
myobject.close()
```

Output:

```
Hello everyone

Writing multiline strings

This is the third line
```

Why the blank lines? Each `line` already ends with `'\n'`, and `print()` adds a second newline of its own. Use `print(line, end='')` to avoid the extra blank lines. (The last line has no `'\n'` in our file, so no blank line follows it.)

A file object is also **iterable**: a `for` loop gives one line per iteration, which is the simplest way to traverse a file:

```python
with open("myfile.txt") as f:
    for line in f:
        print(line, end='')
```

Output:

```
Hello everyone
Writing multiline strings
This is the third line
```

### 2.5.3 The readlines() method

`readlines()` reads **all the remaining lines** and returns them as a **list of strings**, one element per line. Each element keeps its `'\n'` (except possibly the last line).

```python
myobject = open("myfile.txt", 'r')
print(myobject.readlines())
myobject.close()
```

Output:

```
['Hello everyone\n', 'Writing multiline strings\n', 'This is the third line']
```

Once you have the list, normal string methods help. `split()` breaks each line into words; `splitlines()` removes the line ending:

```python
myobject = open("myfile.txt", 'r')
d = myobject.readlines()
for line in d:
    words = line.split()
    print(words)
for line in d:
    words = line.splitlines()
    print(words)
myobject.close()
```

Output:

```
['Hello', 'everyone']
['Writing', 'multiline', 'strings']
['This', 'is', 'the', 'third', 'line']
['Hello everyone']
['Writing multiline strings']
['This is the third line']
```

| Method | Reads | Returns | At end of file |
|---|---|---|---|
| `read()` | Whole remaining file | One string | `''` |
| `read(n)` | n characters | String of up to n characters | `''` |
| `readline()` | One line (including `'\n'`) | String | `''` |
| `readline(n)` | At most n characters of the current line | String | `''` |
| `readlines()` | All remaining lines | List of strings | `[]` |

### Program 2-1: Writing and reading to a text file

This program takes a sentence from the user, writes it into `testfile.txt`, closes the file, then reopens it in read mode and displays it.

```python
# Program 2-1: write a line typed by the user, then read it back
fobject = open("testfile.txt", "w")          # create / overwrite the file
sentence = input("Enter the contents to be written in the file: ")
fobject.write(sentence)                      # write the string
fobject.close()                              # flush and close

print("Now reading the contents of the file: ")
fobject = open("testfile.txt", "r")          # reopen for reading
for line in fobject:                         # a file object is iterable
    print(line)
fobject.close()
```

Output (user input shown after the prompt):

```
Enter the contents to be written in the file: I am interested to learn about Computer Science
Now reading the contents of the file: 
I am interested to learn about Computer Science
```

The file had to be closed and reopened because mode `'w'` does not allow reading. (With `'w+'` we could write and read using one file object, as Program 2-5 shows.)

## 2.6 Setting Offsets in a File

So far we have read and written **sequentially**: from the start, moving forward. Sometimes we need **random access**: to jump to a particular position, re-read something, or go back to the start. Python gives two methods for this.

### 2.6.1 The tell() method

```
file_object.tell()
```

`tell()` returns an integer: the **current position of the file offset**, counted in bytes from the beginning of the file (position 0). For plain ASCII text this equals the number of characters before the offset.

### 2.6.2 The seek() method

```
file_object.seek(offset, reference_point)
```

`seek()` moves the file offset to a new position.

- `offset` is the number of bytes to move.
- `reference_point` says where to count from:
  - `0` the beginning of the file (default, if omitted),
  - `1` the current position,
  - `2` the end of the file.

For example, `fileobject.seek(5, 0)` (or just `seek(5)`) places the offset at byte 5, so the next read starts with the sixth character. `seek()` returns the new position.

![Bytes of the text HELLO WORLD numbered 0 to 10, with arrows showing where the file offset is after seek(0), after read(5), after seek(6) and after seek(0, 2)](diagrams/c12-computer-science/ch04-file-offset.svg)

The positions in the diagram were checked by running:

```python
f = open('hw.txt', 'w'); f.write('HELLO WORLD'); f.close()
f = open('hw.txt')
f.seek(0); print(f.tell())
f.read(5); print(f.tell())
f.seek(6); print(f.tell(), f.read(5))
print(f.seek(0, 2), f.tell())
f.close()
```

Output:

```
0
5
6 WORLD
11 11
```

The offset always sits *between* bytes: offset 6 means "the next byte read will be byte 6", which is `W`.

**Text-mode restriction (important).** In a file opened in **text mode**, Python allows only these seeks:

- `seek(n)` or `seek(n, 0)`: an absolute position from the start (use a value from `tell()` or a known byte count),
- `seek(0, 1)`: stay where you are,
- `seek(0, 2)`: go to the end.

A **nonzero** offset relative to the current position or the end is refused. These are the real errors:

```python
f = open("t.txt")      # text mode
f.seek(5, 1)
```

```
Traceback (most recent call last):
  File "e1.py", line 2, in <module>
    f.seek(5,1)
    ~~~~~~^^^^^
io.UnsupportedOperation: can't do nonzero cur-relative seeks
```

and `f.seek(-3, 2)` in text mode gives `io.UnsupportedOperation: can't do nonzero end-relative seeks`. The reason is that in text mode a character may occupy more than one byte (UTF-8) and line endings may be translated, so Python cannot safely count backwards or forwards by bytes. In **binary mode** all three reference points work with any offset:

```python
f = open('t.txt', 'rb')        # t.txt contains HELLO WORLD\n
f.seek(-3, 2)                  # 3 bytes before the end
print(f.tell(), f.read())
f.seek(2, 0)
f.seek(3, 1)                   # 3 bytes ahead of current position
print(f.tell(), f.read(3))
f.close()
```

Output:

```
9 b'LD\n'
5 b' WO'
```

### Program 2-2: Application of seek() and tell()

Here `testfile.txt` contains the sentence written in Program 2-1.

```python
# Program 2-2: application of seek() and tell()
print("Learning to move the file object")
fileobject = open("testfile.txt", "r+")
text = fileobject.read()
print(text)
print("Initially, the position of the file object is: ", fileobject.tell())
fileobject.seek(0)
print("Now the file object is at the beginning of the file: ", fileobject.tell())
fileobject.seek(10)
print("We are moving to 10th byte position from the beginning of file")
print("The position of the file object is at", fileobject.tell())
text = fileobject.read()
print(text)
fileobject.close()
```

Output:

```
Learning to move the file object
I am interested to learn about Computer Science
Initially, the position of the file object is:  47
Now the file object is at the beginning of the file:  0
We are moving to 10th byte position from the beginning of file
The position of the file object is at 10
ested to learn about Computer Science
```

After reading the whole 47-character sentence the offset is at 47 (the end). `seek(0)` brings it back to 0; `seek(10)` moves it to byte 10, so the last `read()` starts from the 11th character, `e`.

(NCERT uses `str` as a variable name in its programs. We use `text` and `line` instead, because naming a variable `str` hides Python's built-in `str()` function for the rest of the program.)

## 2.7 Creating and Traversing a Text File

Now we put the methods together into complete programs: one to create a file from user input, one to traverse (read through) it, and one that does both.

### 2.7.1 Creating a file and writing data

Opening a file in `'w'` mode creates it (or empties it if it already exists). The program below keeps accepting data until the user says no.

```python
# Program 2-3: create a text file and write data typed by the user
fileobject = open("practice.txt", "w")
while True:
    data = input("Enter data to save in the text file: ")
    fileobject.write(data + "\n")            # one entry per line
    ans = input("Do you wish to enter more data?(y/n): ")
    if ans == 'n':
        break
fileobject.close()
```

Sample run:

```
Enter data to save in the text file: I am interested to learn about Computer Science
Do you wish to enter more data?(y/n): y
Enter data to save in the text file: Python is easy to learn
Do you wish to enter more data?(y/n): n
```

Contents of `practice.txt` afterwards:

```
I am interested to learn about Computer Science
Python is easy to learn
```

We add `"\n"` after each entry so that every entry is on its own line. Without it, both entries would be joined into one long line.

### 2.7.2 Traversing a file and displaying data

To traverse a file means to visit its contents from beginning to end. The program below reads `practice.txt` line by line with `readline()` until the empty string signals the end.

```python
# Program 2-4: display data from a text file, line by line
fileobject = open("practice.txt", "r")
line = fileobject.readline()                 # read the first line
while line:                                  # '' (empty string) means end of file
    print(line)
    line = fileobject.readline()
fileobject.close()
```

Output:

```
I am interested to learn about Computer Science

Python is easy to learn

```

(The blank lines come from the `'\n'` in each line plus print's own newline.)

### Program 2-5: Reading and writing in the same program

Mode `'w+'` lets one file object both write and read. After writing, the offset is at the end of the file, so we must `seek(0)` before reading, otherwise `read()` returns nothing.

```python
# Program 2-5: write and read in the same program using w+ mode
fileobject = open("report.txt", "w+")
print("WRITING DATA IN THE FILE")
print()
while True:
    line = input("Enter a sentence ")
    fileobject.write(line)
    fileobject.write('\n')
    choice = input("Do you wish to enter more data? (y/n): ")
    if choice in ('n', 'N'):
        break
print("The byte position of the file object is ", fileobject.tell())
fileobject.seek(0)                           # go back to the start before reading
print()
print("READING DATA FROM THE FILE")
text = fileobject.read()
print(text)
fileobject.close()
```

Sample run:

```
WRITING DATA IN THE FILE

Enter a sentence I am a student of class XII
Do you wish to enter more data? (y/n): y
Enter a sentence my school contact number is 4390xxx8
Do you wish to enter more data? (y/n): n
The byte position of the file object is  65

READING DATA FROM THE FILE
I am a student of class XII
my school contact number is 4390xxx8

```

Check: the first sentence has 27 characters + 1 newline = 28; the second has 36 + 1 = 37; 28 + 37 = 65. (On Windows each `'\n'` is stored as two bytes `\r\n`, so `tell()` there would report 67.)

## 2.8 The Pickle Module

Text files store only strings. Suppose a program has a list such as `[1, "Meenakshi", 'F', 26]` or a dictionary of student records. We could convert it to a string and write it, but reading it back would give a string, not a list, and we would have to rebuild the list ourselves. Python's **pickle** module solves this: it can store almost any Python object (numbers, strings, lists, tuples, dictionaries, sets, nested combinations) in a binary file and later give back **the same object with the same type**.

- **Serialisation (pickling)** is the process of converting a Python object in memory into a **stream of bytes** that can be stored in a file or sent over a network.
- **De-serialisation (unpickling)** is the reverse: converting the byte stream back into the original Python object.

To use it, first import the module:

```python
import pickle
```

![Pickling turns a Python object in memory into a byte stream that dump() writes to a binary file opened with wb; unpickling reads the bytes with load() from a file opened with rb and rebuilds the object](diagrams/c12-computer-science/ch04-pickle-flow.svg)

Pickled data is binary, so the file must be opened in a **binary mode** (`wb`, `ab`, `rb`, `rb+`, `wb+`, `ab+`). By convention such files are often given the extension `.dat`, but any name works.

### 2.8.1 The dump() method

```
pickle.dump(data_object, file_object)
```

`dump()` pickles `data_object` and writes the bytes into the file connected to `file_object`, which must be open in a binary write or append mode.

```python
# Program 2-6: pickling (serialising) a list into a binary file
import pickle
listvalues = [1, "Meenakshi", 'F', 26]
fileobject = open("mybinary.dat", "wb")      # binary write mode
pickle.dump(listvalues, fileobject)          # object -> bytes -> file
fileobject.close()
```

The program prints nothing, but `mybinary.dat` now exists. Its raw contents, displayed as a bytes value, are:

```
b'\x80\x04\x95\x19\x00\x00\x00\x00\x00\x00\x00]\x94(K\x01\x8c\tMeenakshi\x94\x8c\x01F\x94K\x1ae.'
```

The file is 36 bytes long. You can spot the text "Meenakshi" in it, but the rest is pickle's internal format, which is why a binary file is not meant to be read in a text editor.

Writing a string into a binary file directly with `write()` is not allowed; binary files take bytes:

```
TypeError: a bytes-like object is required, not 'str'
```

### 2.8.2 The load() method

```
store_object = pickle.load(file_object)
```

`load()` reads **one pickled object** from the file (open in a binary read mode), rebuilds it and returns it.

```python
# Program 2-7: unpickling (de-serialising) the list back
import pickle
print("The data that were stored in file are: ")
fileobject = open("mybinary.dat", "rb")      # binary read mode
objectvar = pickle.load(fileobject)          # file -> bytes -> object
fileobject.close()
print(objectvar)
print(type(objectvar))
```

Output:

```
The data that were stored in file are: 
[1, 'Meenakshi', 'F', 26]
<class 'list'>
```

The object comes back as a real list, with 1 and 26 still integers.

**EOFError.** Each call to `load()` reads exactly one object. If a file contains several objects (because `dump()` was called several times), we call `load()` repeatedly in a loop. When there is nothing left, `load()` does not return `''` the way `read()` does; it **raises `EOFError`**. Produced on an empty binary file:

```
Traceback (most recent call last):
  File "e5.py", line 4, in <module>
    pickle.load(f)
    ~~~~~~~~~~~^^^
EOFError: Ran out of input
```

So the standard pattern for reading all records is an infinite loop inside `try`, with `except EOFError` to stop:

```
try:
    while True:
        rec = pickle.load(f)
        ... process rec ...
except EOFError:
    pass          # end of file reached
```

This uses the exception handling you learnt in the previous chapter.

### 2.8.3 File handling using the pickle module

Program 2-8 puts it all together: it accepts employee records from the user, stores each record as a list with `dump()`, shows the size of the file using `tell()`, and then reads all records back with `load()` until `EOFError`.

```python
# Program 2-8: basic operations on a binary file using pickle
import pickle
print("WORKING WITH BINARY FILES")
bfile = open("empfile.dat", "ab")            # append; file created if absent
recno = 1
print("Enter Records of Employees")
print()
# take data from the user and dump each record as a list
while True:
    print("RECORD No.", recno)
    eno = int(input("\tEmployee number : "))
    ename = input("\tEmployee Name : ")
    ebasic = int(input("\tBasic Salary : "))
    allow = int(input("\tAllowances : "))
    totsal = ebasic + allow
    print("\tTOTAL SALARY : ", totsal)
    edata = [eno, ename, ebasic, allow, totsal]
    pickle.dump(edata, bfile)                # one dump() per record
    ans = input("Do you wish to enter more records (y/n)? ")
    recno = recno + 1
    if ans.lower() == 'n':
        print("Record entry OVER ")
        print()
        break
# tell() at the end of the file = size of the file in bytes
print("Size of binary file (in bytes):", bfile.tell())
bfile.close()

# read the records back with load() until the file runs out
print("Now reading the employee records from the file")
print()
readrec = 1
try:
    with open("empfile.dat", "rb") as bfile:
        while True:
            edata = pickle.load(bfile)       # raises EOFError at the end
            print("Record Number : ", readrec)
            print(edata)
            readrec = readrec + 1
except EOFError:
    pass                                     # end of file reached: stop quietly
```

Sample run (starting with no `empfile.dat`):

```
WORKING WITH BINARY FILES
Enter Records of Employees

RECORD No. 1
	Employee number : 11
	Employee Name : Ravi Kumar
	Basic Salary : 32600
	Allowances : 4400
	TOTAL SALARY :  37000
Do you wish to enter more records (y/n)? y
RECORD No. 2
	Employee number : 12
	Employee Name : Farida Khan
	Basic Salary : 12500
	Allowances : 2300
	TOTAL SALARY :  14800
Do you wish to enter more records (y/n)? n
Record entry OVER 

Size of binary file (in bytes): 81
Now reading the employee records from the file

Record Number :  1
[11, 'Ravi Kumar', 32600, 4400, 37000]
Record Number :  2
[12, 'Farida Khan', 12500, 2300, 14800]
```

Notes on this program:

- Mode `'ab'` is used so that running the program again adds to the old records instead of erasing them. Run it a second time and the "size" and the list of records grow.
- After the last `dump()` the offset is at the end of the file, so `tell()` gives the file size in bytes (81 here; the exact number depends on the data).
- Since the `with` block closes the file, no separate `close()` is needed for the reading part.

## CBSE syllabus addition: Relative and absolute paths

The NCERT chapter only mentions that a file outside the current folder needs its path. The CBSE syllabus names relative and absolute paths explicitly.

Files are arranged in **folders (directories)** inside one another, forming a tree. The **path** of a file is the route through this tree to reach it.

- The **current working directory (CWD)** is the folder from which your program is running. A bare file name like `"marks.txt"` means "the file `marks.txt` in the CWD". You can see it with `os.getcwd()` after `import os`.

### Absolute path

An **absolute path** gives the complete location of a file starting from the **root** of the file system. It does not depend on the CWD; it works from anywhere.

- Windows: begins with a drive letter, folders separated by backslash `\`: `C:\Users\Asha\Documents\cs\notes.txt`
- Linux/macOS: begins at the root `/`, folders separated by forward slash `/`: `/home/asha/cs/notes.txt`

### Relative path

A **relative path** gives the location **relative to the current working directory**. It does not start with a drive letter or `/`.

| Relative path | Meaning |
|---|---|
| `notes.txt` | `notes.txt` in the current folder |
| `data/marks.txt` (Windows: `data\marks.txt`) | `marks.txt` inside the sub-folder `data` of the current folder |
| `./notes.txt` | `.` means the current folder, so same as `notes.txt` |
| `../marks.txt` (Windows: `..\marks.txt`) | `..` means the parent folder (one level up) |
| `../../report.txt` | two levels up |

Example: if the CWD is `C:\School\Class12\project`, then the relative path `..\results.txt` refers to the absolute path `C:\School\Class12\results.txt`, and `data\marks.txt` refers to `C:\School\Class12\project\data\marks.txt`.

The program below was run from a folder named `project` containing a sub-folder `data`:

```python
import os
print(os.path.basename(os.getcwd()))
with open("data/marks.txt", "w") as f:      # relative: inside sub-folder data
    f.write("Asha 91\n")
with open("../up.txt", "w") as f:           # relative: one folder up (parent)
    f.write("parent folder\n")
print(os.path.exists("data/marks.txt"), os.path.exists("../up.txt"))
p = os.path.abspath("data/marks.txt")       # convert relative to absolute
print(os.path.isabs("data/marks.txt"), os.path.isabs(p))
```

Output:

```
project
True True
False True
```

Note: opening a file for writing creates the **file**, not missing **folders**. `open('data/nothere/x.txt', 'w')` fails with `FileNotFoundError: [Errno 2] No such file or directory: 'data/nothere/x.txt'` when the folder `nothere` does not exist.

### Writing Windows paths in Python strings

In a Python string the backslash starts an **escape sequence**: `\n` is newline and `\t` is tab. So a Windows path typed carelessly may silently change:

```python
s = "C:\new\test.txt"
print(len(s))           # 13, not 15: \n and \t became single characters
```

Worse, `"C:\Users\Asha\notes.txt"` is not even valid, because `\U` starts a Unicode escape:

```
SyntaxError: (unicode error) 'unicodeescape' codec can't decode bytes in position 2-3: truncated \UXXXXXXXX escape
```

Three safe ways to write a Windows path:

```
f = open(r"C:\Users\Asha\notes.txt")      # raw string: backslashes kept as they are
f = open("C:\\Users\\Asha\\notes.txt")    # each backslash doubled
f = open("C:/Users/Asha/notes.txt")       # forward slashes also work on Windows
```

## CBSE syllabus addition: Manipulating data in a text file

"Manipulation of data in a text file" in the CBSE syllabus means writing functions that read a text file and count, filter, copy or change its contents. These are the commonest 3-mark questions in the board paper. All programs below use this file, `story.txt`:

```
The sun rose over the hills of Shimla.
Asha opened the window and smiled.
A cool breeze carried the smell of pine.
She picked up her bag and ran to school.
The bell rang at eight sharp.
```

General plan for any such question:

1. Open the file in `'r'` mode (preferably with `with`).
2. Choose the unit: whole text (`read()`), lines (loop over the file or `readlines()`), words (`split()`), or characters (loop over the string).
3. Test each unit with an `if`, count or print it.
4. Print/return the result.

### Count lines, words and characters

```python
def count_all(fname):
    with open(fname, "r") as f:
        data = f.read()
    lines = data.splitlines()
    words = data.split()
    print("Lines      :", len(lines))
    print("Words      :", len(words))
    print("Characters :", len(data))

count_all("story.txt")
```

Output:

```
Lines      : 5
Words      : 37
Characters : 186
```

`len(data)` counts every character, including spaces and the five newline characters.

### Count vowels, consonants, uppercase and lowercase letters, digits

```python
def count_chars(fname):
    v = c = up = lo = dg = 0
    with open(fname) as f:
        for ch in f.read():
            if ch.isalpha():
                if ch in "aeiouAEIOU":
                    v += 1
                else:
                    c += 1
                if ch.isupper():
                    up += 1
                else:
                    lo += 1
            elif ch.isdigit():
                dg += 1
    print("Vowels:", v, "Consonants:", c)
    print("Uppercase:", up, "Lowercase:", lo, "Digits:", dg)

count_chars("story.txt")
```

Output:

```
Vowels: 54 Consonants: 90
Uppercase: 6 Lowercase: 138 Digits: 0
```

Testing `isalpha()` first is essential: otherwise spaces, full stops and newlines would be counted as consonants.

### Count occurrences of a word

```python
def count_the(fname):
    count = 0
    with open(fname) as f:
        for line in f:
            for word in line.split():
                if word.strip(".,!?").lower() == "the":
                    count += 1
    return count

print("Number of 'the':", count_the("story.txt"))
```

Output:

```
Number of 'the': 5
```

Two details matter: `strip(".,!?")` removes punctuation stuck to a word, and `lower()` makes "The" and "the" both count. Using `data.count("the")` instead would be wrong, because it also counts "the" inside other words such as "there" or "other".

### Display lines starting with a given letter

```python
def lines_T_or_A(fname):
    n = 0
    with open(fname) as f:
        for line in f:
            if line[0] in "TtAa":     # safe here: no blank lines in the file
                print(line, end="")
                n += 1
    print("Count:", n)

lines_T_or_A("story.txt")
```

Output:

```
The sun rose over the hills of Shimla.
Asha opened the window and smiled.
A cool breeze carried the smell of pine.
The bell rang at eight sharp.
Count: 4
```

`line.startswith("T")` is an equally good test. Note that an empty line in the middle of a file is `"\n"`, whose `line[0]` is `"\n"`, so it is never selected; only a completely empty string would make `line[0]` fail, and the loop never produces one.

### Display short words

```python
def short_words(fname):
    with open(fname) as f:
        for word in f.read().split():
            word = word.strip(".,")
            if len(word) < 4:
                print(word, end=" ")
    print()

short_words("story.txt")
```

Output:

```
The sun the of the and A the of She up her bag and ran to The at 
```

### Copy selected lines to another file

Open the source in `'r'` and the target in `'w'` together, and write only the lines that pass the test.

```python
def copy_short_lines(src, dst):
    copied = 0
    with open(src, "r") as fin, open(dst, "w") as fout:
        for line in fin:
            if len(line.split()) < 7:      # lines with fewer than 7 words
                fout.write(line)
                copied += 1
    print(copied, "line(s) copied")

copy_short_lines("story.txt", "short.txt")
with open("short.txt") as f:
    print(f.read(), end="")
```

Output:

```
2 line(s) copied
Asha opened the window and smiled.
The bell rang at eight sharp.
```

The same pattern copies lines starting with a letter, lines containing a word, and so on; only the `if` changes. Because each `line` already ends with `'\n'`, `write(line)` keeps the line structure.

### Replace a word in a file

A text file cannot be edited "in the middle" easily, because the new text may be longer or shorter than the old. The standard method is: read everything, change it in memory, write it all back.

```python
def replace_word(fname, old, new):
    with open(fname, "r") as f:          # 1. read everything into memory
        data = f.read()
    count = data.count(old)
    data = data.replace(old, new)        # 2. change the string
    with open(fname, "w") as f:          # 3. overwrite the file
        f.write(data)
    print(count, "replacement(s) made")

replace_word("story.txt", "school", "college")
print(open("story.txt").read(), end="")
```

Output:

```
1 replacement(s) made
The sun rose over the hills of Shimla.
Asha opened the window and smiled.
A cool breeze carried the smell of pine.
She picked up her bag and ran to college.
The bell rang at eight sharp.
```

### Delete lines containing a word

Same idea: read the lines, keep the ones you want, rewrite the file.

```python
def delete_lines(fname, word):
    with open(fname) as f:
        lines = f.readlines()
    keep = [ln for ln in lines if word not in ln.split()]
    with open(fname, "w") as f:
        f.writelines(keep)
    print(len(lines) - len(keep), "line(s) removed")

delete_lines("story.txt", "bell")
```

Output (on the original `story.txt`):

```
1 line(s) removed
```

The file now has the first four lines only. For very large files, write the kept lines to a temporary file and rename it, as shown for binary files below.

### Display the file's lines in reverse order

```python
with open("story.txt") as f:
    lines = f.readlines()
for line in reversed(lines):
    print(line, end="")
```

Output:

```
The bell rang at eight sharp.
She picked up her bag and ran to school.
A cool breeze carried the smell of pine.
Asha opened the window and smiled.
The sun rose over the hills of Shimla.
```

## CBSE syllabus addition: Binary file operations on records

The CBSE syllabus asks for **read, write/create, search, append and update** operations on a binary file; deleting a record is also a standard board question. A **record** is one unit of related data, usually stored as a list (`[101, "Aman", 78.5]`) or a dictionary (`{"roll": 101, "name": "Aman", "marks": 78.5}`). Each record is written with its own `dump()` call and read back with its own `load()` call.

The complete menu of operations on `students.dat`, where each record is a dictionary:

```python
import pickle, os

FILE = "students.dat"

def create():
    """Write fresh records (wb erases any old file)."""
    with open(FILE, "wb") as f:
        n = int(input("How many students? "))
        for i in range(n):
            roll = int(input("Roll no: "))
            name = input("Name: ")
            marks = float(input("Marks: "))
            rec = {"roll": roll, "name": name, "marks": marks}
            pickle.dump(rec, f)

def display():
    """Read and print every record until EOFError."""
    try:
        with open(FILE, "rb") as f:
            while True:
                rec = pickle.load(f)
                print(rec["roll"], rec["name"], rec["marks"], sep="\t")
    except EOFError:
        pass
    except FileNotFoundError:
        print("File does not exist yet")

def search(roll):
    """Print the record whose roll number matches."""
    found = False
    with open(FILE, "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                if rec["roll"] == roll:
                    print("Found:", rec)
                    found = True
                    break
        except EOFError:
            pass
    if not found:
        print("Roll no", roll, "not found")

def append():
    """Add one record at the end (ab keeps old data)."""
    with open(FILE, "ab") as f:
        roll = int(input("Roll no: "))
        name = input("Name: ")
        marks = float(input("Marks: "))
        pickle.dump({"roll": roll, "name": name, "marks": marks}, f)

def update(roll, new_marks):
    """Copy every record to a temp file, changing the matching one."""
    found = False
    with open(FILE, "rb") as fin, open("temp.dat", "wb") as fout:
        try:
            while True:
                rec = pickle.load(fin)
                if rec["roll"] == roll:
                    rec["marks"] = new_marks
                    found = True
                pickle.dump(rec, fout)
        except EOFError:
            pass
    os.remove(FILE)                 # delete the old file
    os.rename("temp.dat", FILE)     # temp file takes its name
    print("Updated" if found else "Not found")

def delete(roll):
    """Copy every record EXCEPT the matching one to a temp file."""
    found = False
    with open(FILE, "rb") as fin, open("temp.dat", "wb") as fout:
        try:
            while True:
                rec = pickle.load(fin)
                if rec["roll"] == roll:
                    found = True        # skip it: do not dump
                else:
                    pickle.dump(rec, fout)
        except EOFError:
            pass
    os.remove(FILE)
    os.rename("temp.dat", FILE)
    print("Deleted" if found else "Not found")

def count_above(limit):
    """Count records with marks above a limit."""
    c = 0
    with open(FILE, "rb") as f:
        try:
            while True:
                if pickle.load(f)["marks"] > limit:
                    c += 1
        except EOFError:
            pass
    return c

create()
print("--- all records"); display()
search(102); search(110)
append()
print("--- after append"); display()
update(103, 91.0)
print("--- after update"); display()
delete(101)
print("--- after delete"); display()
print("Students above 80:", count_above(80))
```

Sample run (input: 3 students 101 Aman 78.5, 102 Bhavya 88, 103 Chetan 67; then appended 104 Diya 95):

```
How many students? 3
Roll no: 101
Name: Aman
Marks: 78.5
Roll no: 102
Name: Bhavya
Marks: 88
Roll no: 103
Name: Chetan
Marks: 67
--- all records
101	Aman	78.5
102	Bhavya	88.0
103	Chetan	67.0
Found: {'roll': 102, 'name': 'Bhavya', 'marks': 88.0}
Roll no 110 not found
Roll no: 104
Name: Diya
Marks: 95
--- after append
101	Aman	78.5
102	Bhavya	88.0
103	Chetan	67.0
104	Diya	95.0
Updated
--- after update
101	Aman	78.5
102	Bhavya	88.0
103	Chetan	91.0
104	Diya	95.0
Deleted
--- after delete
102	Bhavya	88.0
103	Chetan	91.0
104	Diya	95.0
Students above 80: 3
```

How each operation works:

| Operation | Mode | Idea |
|---|---|---|
| Create (write) | `wb` | `dump()` each record; old file erased |
| Read / display | `rb` | `load()` in a `while True` loop; stop at `EOFError` |
| Search | `rb` | Load each record, compare the key field, set a `found` flag |
| Append | `ab` | `dump()` new records at the end; old records kept |
| Update | `rb` + `wb` (temp file) or `rb+` | Copy all records, modified one changed; or overwrite in place |
| Delete | `rb` + `wb` (temp file) | Copy all records **except** the one to delete; rename temp file |

**Why a temporary file?** A binary file of pickled records is a chain of objects of different sizes. We cannot remove an object from the middle or make one longer without disturbing all the bytes after it. Copying the records we want into a new file and then replacing the old file with it (`os.remove()` followed by `os.rename()`) is safe and always works. Both files must be **closed** before `os.remove()`/`os.rename()`; using `with` ensures this, because the `with` block has ended by then.

### Update in place using seek() and tell() (rb+ mode)

When the changed record occupies **exactly the same number of bytes** as before (for example, a float mark replaced by another float, with the name unchanged), we can overwrite it where it sits. Before each `load()`, remember the record's starting position with `tell()`; on finding the match, `seek()` back there and `dump()` the modified record.

```python
import pickle

def update_in_place(fname, roll, new_marks):
    """Overwrite one record where it sits (rb+). Safe only if its
    pickled size does not change (here: float marks -> float marks)."""
    found = False
    with open(fname, "rb+") as f:
        try:
            while True:
                pos = f.tell()                # remember where this record starts
                rec = pickle.load(f)
                if rec["roll"] == roll:
                    rec["marks"] = new_marks
                    f.seek(pos)               # go back to the record's start
                    pickle.dump(rec, f)       # overwrite it in place
                    found = True
                    break
        except EOFError:
            pass
    print("Updated in place" if found else "Not found")

def show(fname):
    with open(fname, "rb") as f:
        try:
            while True:
                print(pickle.load(f))
        except EOFError:
            pass

update_in_place("students.dat", 102, 99.5)
show("students.dat")
```

Output (on the file left by the previous program):

```
Updated in place
{'roll': 102, 'name': 'Bhavya', 'marks': 99.5}
{'roll': 103, 'name': 'Chetan', 'marks': 91.0}
{'roll': 104, 'name': 'Diya', 'marks': 95.0}
```

**Caution:** if the new record is a different size, this method damages the file. For example, the pickle of `{"roll":102,"name":"Bhavya","marks":88.0}` is 58 bytes but with the name `"Bhavya Sharma"` it is 65 bytes; writing it in place would overwrite the first 7 bytes of the next record. When in doubt, use the temporary-file method. (The `seek()` with a nonzero offset here is fine because the file is in binary mode.)

### Another method: the whole file as one object

Some board questions store all records as **one list** dumped once. Then a single `load()` gives the whole list; you change the list in memory and `dump()` it back in `wb` mode.

```python
import pickle
books = [[1, "Godaan", 250], [2, "Gitanjali", 180]]
with open("books.dat", "wb") as f:
    pickle.dump(books, f)

with open("books.dat", "rb") as f:
    books = pickle.load(f)          # one load gives the whole list
for b in books:
    if b[0] == 2:
        b[2] = 200                  # change price of book 2
books.append([3, "Malgudi Days", 320])
with open("books.dat", "wb") as f:
    pickle.dump(books, f)           # write the whole list back

with open("books.dat", "rb") as f:
    print(pickle.load(f))
```

Output:

```
[[1, 'Godaan', 250], [2, 'Gitanjali', 200], [3, 'Malgudi Days', 320]]
```

Read the question carefully: if it says "each record is a list", use one `dump()` per record and the `EOFError` loop; if the file "contains a list of records", one `load()` is enough.

## NCERT activities and Think and Reflect (answered)

**Activity 2.1: save the same name in a .txt file and a .docx file and compare their sizes.** The .txt file is tiny: it holds only the characters you typed. In a plain ASCII/UTF-8 text file each English letter takes 1 byte, so a 12-letter name takes about 12 bytes (13 if a newline is saved). The .docx file is many kilobytes, even for one word. A .docx is really a compressed package of several files that also store fonts, styles, page layout, author and date details. Lesson: a text file stores only human-readable characters, while a word-processor file stores a lot of extra formatting data in a binary form that only the right software can open.

**Activity 2.2: the other access modes and where the file offset starts.**

| Mode | Meaning | File must exist? | Existing contents | Offset at start |
|---|---|---|---|---|
| `rb+` | read and write, binary | yes (else `FileNotFoundError`) | kept | beginning |
| `w+` | write and read, text | no (created) | erased (truncated) | beginning |
| `wb+` | write and read, binary | no (created) | erased | beginning |
| `ab+` | append and read, binary | no (created) | kept | end of file |

In `a`/`a+`/`ab`/`ab+` modes every write goes to the end of the file, even if you move the offset with `seek()` before writing.

**Activity 2.3: replace writelines() with write() in the example.** `writelines()` takes a list (any iterable) of strings, but `write()` takes exactly one string. Passing the list to `write()` raises `TypeError: write() argument must be str, not list`. To use `write()` you must join the lines first, for example `f.write("".join(lines))`, or call `write()` once for each line in a loop.

**Activity 2.4: read a multiline file line by line.** Two ways, both tested:

```python
f = open("poem.txt")
line = f.readline()          # way 1: readline() in a while loop
while line:                  # an empty string '' means end of file
    print(line, end="")
    line = f.readline()
f.close()

with open("poem.txt") as f:  # way 2: the file object is an iterator
    for line in f:
        print(line, end="")
```

`end=""` stops `print()` from adding a second newline, because each line read from the file already ends with `'\n'`.

**Think and Reflect: is there a difference between w mode and a mode when the file does not exist?** No. Both create a new, empty file and start writing at the beginning. The difference appears only when the file already exists: `w` erases the old contents first, while `a` keeps them and adds the new data at the end.

**Think and Reflect: can writelines() take a tuple of numbers?** It accepts a tuple as the container, but every item must be a string. A tuple of numbers gives `TypeError: write() argument must be str, not int` (worked above in 2.4.2). Convert first: `f.writelines(str(n) + "\n" for n in nums)`.

**Think and Reflect: does seek() work the same way for text and binary files?** No. In binary mode `seek(offset, whence)` works with every reference point: 0 (start), 1 (current position) and 2 (end), with any offset, including negative offsets from 1 or 2. In text mode Python allows only offsets counted from the beginning (`seek(n)` or `seek(n, 0)`, with n taken from `tell()`) and `seek(0, 2)` (jump to the end). A nonzero offset from 1 or 2 raises `io.UnsupportedOperation: can't do nonzero cur-relative seeks` (or `end-relative seeks`). Tested: in a text file `f.seek(2, 1)` and `f.seek(-2, 2)` both fail, while the same calls on the file opened in `"rb"` mode work.

**Note: `'\n'` counts as one character.** When you `write("Hello\n")` Python reports 6 characters written. On Windows the newline is stored on disk as two bytes (`\r\n`), but Python's text mode turns it back into the single character `'\n'` when reading.

## Key terms

- **File:** a named location on secondary storage that stores related data permanently.
- **Text file:** a file of human-readable characters (ASCII/Unicode), organised in lines ending with the EOL character `'\n'`.
- **Binary file:** a file of raw bytes, not human readable, with no lines; needs a suitable program to interpret it.
- **EOL (End of Line):** the character marking the end of a line in a text file; `'\n'` in Python.
- **File object / file handle:** the object returned by `open()`, through which a program reads and writes a file.
- **Access mode:** the string passed to `open()` that fixes the allowed operations (read/write/append, text/binary).
- **File offset / file pointer:** the position in the file where the next read or write happens.
- **Buffer:** memory area where written data is collected before being saved to disk; emptied by `flush()` or `close()`.
- **Sequential access:** processing a file from start to end in order. **Random access:** jumping to any position using `seek()`.
- **Absolute path:** full location of a file from the root (`C:\...` or `/...`). **Relative path:** location relative to the current working directory.
- **Pickling (serialisation):** converting a Python object into a byte stream. **Unpickling (de-serialisation):** rebuilding the object from the byte stream.
- **EOFError:** exception raised by `pickle.load()` when there is no more data in the file.

## Summary / Key points to remember

- Files give **permanent** storage; variables in RAM are lost when the program ends.
- Text files hold characters in lines ending with `'\n'`; binary files hold raw bytes and are not human readable.
- `open(name, mode)` returns a file object; default mode is `'r'`. Attributes: `closed`, `mode`, `name`.
- `r` modes need an existing file; `w` modes create or **erase**; `a` modes create or **keep** and always write at the end. `+` adds the other operation; `b` means binary.
- Always `close()` files, or better, use `with`, which closes automatically even after an exception.
- `write(str)` returns the number of characters written; `writelines(list_of_str)` returns `None`. Neither adds `'\n'` automatically; neither accepts numbers.
- `read(n)` reads n characters, `read()` the rest of the file; `readline()` one line; `readlines()` a list of lines. All return empty (`''` or `[]`) at end of file.
- `tell()` gives the current offset; `seek(offset, ref)` moves it, with `ref` 0 (start, default), 1 (current), 2 (end). In text mode only zero offsets are allowed with references 1 and 2.
- `pickle.dump(obj, f)` writes an object; `pickle.load(f)` reads one object; files must be in binary mode; reading all records needs a loop ended by `except EOFError`.
- Updating or deleting records in a binary file: copy to a temporary file and rename, or overwrite in place with `tell()`/`seek()` in `rb+` mode only when the record size does not change.

## Common mistakes in the exam

- Opening a file in `'w'` mode "to add data": this erases the old data. Use `'a'`.
- Forgetting `'\n'` in `write()`, so all entries run together on one line.
- Passing an integer to `write()`: write `f.write(str(marks))`.
- Reading in `a+` mode without `seek(0)` first, and getting an empty string.
- Writing `f.closed()` instead of `f.closed`, or `f.tell` instead of `f.tell()`.
- Using `pickle.load()` in a loop without `try ... except EOFError`, so the program crashes at the end of the file.
- Opening a pickled file in text mode (`'r'`/`'w'`) instead of `'rb'`/`'wb'`.
- Using `seek(-5, 2)` or `seek(3, 1)` on a text file: this raises `io.UnsupportedOperation`.
- Counting a word with `data.count("the")`, which also counts it inside "there" and "other". Split into words first.
- Calling `os.rename()` on the temporary file before closing it.
- Writing Windows paths like `"C:\new\data.txt"` without `r` or doubled backslashes.

## NCERT exercise solutions

**1. Differentiate between:**

**(a) text file and binary file**

| Text file | Binary file |
|---|---|
| Stores data as characters encoded in ASCII/Unicode | Stores data as raw bytes, the same as in memory |
| Human readable; can be opened in any text editor | Not human readable; needs a specific program |
| Organised into lines, each ending with the EOL character `'\n'` | No lines or EOL character |
| Newline translation and encoding/decoding take place, so it is slower | No translation, so it is faster |
| A small change is easy to see and fix | Even a one-bit change can corrupt the file |
| Opened with modes such as `r`, `w`, `a` | Opened with modes such as `rb`, `wb`, `ab` |
| Examples: `.txt`, `.py`, `.csv` | Examples: `.jpg`, `.mp3`, `.exe`, `.dat` |

**(b) readline() and readlines()**

| readline() | readlines() |
|---|---|
| Reads one line (up to and including `'\n'`) | Reads all remaining lines |
| Returns a string | Returns a list of strings, one per line |
| `readline(n)` reads at most n characters of the line | Normally used without an argument |
| Returns `''` at end of file; used in a loop to read a whole file | Returns `[]` at end of file; one call reads everything |

Example: for a file with lines `"Hi\n"` and `"Bye"`, `readline()` returns `'Hi\n'`, while `readlines()` returns `['Hi\n', 'Bye']`.

**(c) write() and writelines()**

| write() | writelines() |
|---|---|
| Takes a single string as argument | Takes an iterable (list/tuple) of strings |
| Writes one string | Writes all the strings one after another |
| Returns the number of characters written | Returns `None` |
| Example: `f.write("Hello\n")` | Example: `f.writelines(["Hello\n", "World\n"])` |

Neither adds a newline automatically, and both raise `TypeError` if given a non-string.

**2. Write the use and syntax for the following methods:**

**(a) open()**: opens a file and returns a file object through which the file can be read or written. Syntax: `file_object = open(file_name, access_mode)`. `access_mode` is optional (default `'r'`). Example: `f = open("notes.txt", "r")`.

**(b) read()**: reads data from a file opened in a readable mode and returns it as a string (bytes in binary mode). Syntax: `file_object.read(n)`. With `n`, it reads n characters/bytes; without `n` (or with a negative n) it reads the whole remaining file. Example: `f.read(10)`.

**(c) seek()**: moves the file offset (file pointer) to a given position for random access. Syntax: `file_object.seek(offset, reference_point)`, where `reference_point` is 0 (beginning, default), 1 (current position) or 2 (end). Example: `f.seek(0)` moves to the beginning. In text mode, references 1 and 2 are allowed only with offset 0.

**(d) dump()**: a function of the `pickle` module that serialises (pickles) a Python object and writes it to a binary file opened in a write or append binary mode. Syntax: `pickle.dump(data_object, file_object)`. Example: `pickle.dump([1, "Aman", 78.5], f)` after `f = open("stu.dat", "wb")`.

**3. Write the file mode that will be used for opening the following files. Also, write the Python statements to open the following files:**

| File | Mode | Statement |
|---|---|---|
| (a) a text file "example.txt" in both read and write mode | `r+` (file must exist, contents kept) | `f = open("example.txt", "r+")` |
| (b) a binary file "bfile.dat" in write mode | `wb` | `f = open("bfile.dat", "wb")` |
| (c) a text file "try.txt" in append and read mode | `a+` | `f = open("try.txt", "a+")` |
| (d) a binary file "btry.dat" in read only mode | `rb` | `f = open("btry.dat", "rb")` |

(For (a), `w+` also allows reading and writing, but it erases the existing file, so `r+` is the usual answer.)

**4. Why is it advised to close a file after we are done with the read and write operations? What will happen if we do not close it? Will some error message be flashed?**

Data written to a file is first stored in a buffer in memory and is written to the disk in chunks. Closing the file flushes the buffer, so all data is saved. Closing also frees the operating system resources linked to the file and makes it safely available to other programs.

If we do not close a file, some written data may remain in the buffer and be lost if the program crashes or the system shuts down; the file may stay locked or unavailable to other programs; and too many open files can exhaust system limits. When a program ends normally, Python usually closes its files itself.

No error message is shown for forgetting to close a file; Python silently allows it. That is exactly why it is dangerous: the problem shows up later as missing data. Using the `with` statement removes the risk because it closes the file automatically.

**5. What is the difference between the following set of statements (a) and (b):**

```
(a) P = open("practice.txt", "r")
    P.read(10)

(b) with open("practice.txt", "r") as P:
        x = P.read()
```

- (a) opens the file and reads only the **first 10 characters**. The file is **not closed**; it stays open until `P.close()` is called or the program ends.
- (b) reads the **entire contents** of the file into `x`. Because the `with` clause is used, the file is **closed automatically** as soon as the indented block ends, even if an error occurs.

**6. Write a command(s) to write the following lines to the text file named hello.txt. Assume that the file is opened in append mode.**
"Welcome my class", "It is a fun place", "You will learn and play"

```python
fobj = open("hello.txt", "a")       # append mode: created if missing
fobj.write("Welcome my class\n")
fobj.write("It is a fun place\n")
fobj.write("You will learn and play\n")
fobj.close()
```

Alternatively, with one call:

```python
lines = ["Welcome my class\n", "It is a fun place\n", "You will learn and play\n"]
with open("hello.txt", "a") as fobj:
    fobj.writelines(lines)
```

**7. Write a Python program to open the file hello.txt used in question no 6 in read mode to display its contents. What will be the difference if the file was opened in write mode instead of append mode?**

```python
fobj = open("hello.txt", "r")
print(fobj.read())
fobj.close()
```

Output after the program of question 6 has been run once:

```
Welcome my class
It is a fun place
You will learn and play

```

Difference between write mode and append mode: in **append mode** (`'a'`) each run of question 6's program adds the three lines at the end, keeping old contents. We ran it twice and the file then showed the three lines **twice** (six lines). In **write mode** (`'w'`) the file is emptied every time it is opened, so whatever happened before, only the latest three lines remain; running the `'w'` version twice still left exactly three lines. In both modes the file is created if it does not exist.

**8. Write a program that accepts strings/sentences from the user until the user enters "END". Save the data in a text file and then display only those sentences which begin with an uppercase alphabet.**

```python
# store sentences until END, then show those starting with an uppercase letter
with open("sentences.txt", "w") as f:
    while True:
        s = input("Enter a sentence (END to stop): ")
        if s == "END":
            break
        f.write(s + "\n")

print("Sentences starting with an uppercase letter:")
with open("sentences.txt", "r") as f:
    for line in f:
        if line[0].isupper():
            print(line, end="")
```

Sample run (inputs: `Python is fun`, `files store data permanently`, `Delhi is the capital of India`, an empty line, `my name is Riya`, `The exam is near`, `END`):

```
Sentences starting with an uppercase letter:
Python is fun
Delhi is the capital of India
The exam is near
```

The word `END` itself is not saved. An empty input is stored as `"\n"`; its first character is `'\n'`, for which `isupper()` is `False`, so the program does not crash on it.

**9. Define pickling in Python. Explain serialization and deserialization of Python object.**

**Pickling** is the process, provided by Python's `pickle` module, of converting a Python object (such as a list, dictionary or tuple) into a stream of bytes so that it can be stored in a binary file (or sent over a network) and recreated later. The reverse process is called **unpickling**.

**Serialisation** means converting an object held in memory into a sequence of bytes that preserves its type and structure. In Python it is done with `pickle.dump(object, file_object)`, where the file is opened in a binary write/append mode (`wb`/`ab`).

**De-serialisation** means reading that byte stream back and reconstructing the original object, with the same type and values, in memory. It is done with `object = pickle.load(file_object)`, where the file is opened in binary read mode (`rb`). Each `load()` returns one object, and `EOFError` is raised when no objects remain.

Example: `pickle.dump([1, "Meenakshi", 'F', 26], f)` stores the list; `pickle.load(f)` later returns `[1, 'Meenakshi', 'F', 26]` as a list.

**10. Write a program to enter the following records in a binary file: Item No (integer), Item_Name (string), Qty (integer), Price (float). Number of records to be entered should be accepted from the user. Read the file to display the records in the following format: Item No, Item Name, Quantity, Price per item, Amount (to be calculated as Price × Qty).**

```python
import pickle

# Part 1: write the records
n = int(input("How many items? "))
with open("items.dat", "wb") as f:
    for i in range(n):
        print("Item", i + 1)
        item_no = int(input("  Item No   : "))
        item_name = input("  Item Name : ")
        qty = int(input("  Quantity  : "))
        price = float(input("  Price     : "))
        pickle.dump([item_no, item_name, qty, price], f)

# Part 2: read and display with amount
print()
print("ItemNo", "Name", "Qty", "Price", "Amount", sep="\t")
with open("items.dat", "rb") as f:
    try:
        while True:
            item_no, item_name, qty, price = pickle.load(f)
            amount = price * qty
            print(item_no, item_name, qty, price, amount, sep="\t")
    except EOFError:
        pass
```

Sample run (inputs: 3 items: 1 Pen 10 12.5; 2 Notebook 5 45; 3 Eraser 20 5.0), display part:

```
ItemNo	Name	Qty	Price	Amount
1	Pen	10	12.5	125.0
2	Notebook	5	45.0	225.0
3	Eraser	20	5.0	100.0
```

Each record is a list; unpacking `item_no, item_name, qty, price = pickle.load(f)` gives the four fields directly.

## Think deeper: short and long answers

### Short answer questions (3 marks each)

**Q1.** A file `letters.txt` is created by `f.write("ABCDEFGHIJ")` and closed. Find the output of: `f = open("letters.txt")`, `print(f.read(3))`, `f.seek(6)`, `print(f.read(2))`, `print(f.tell())`.

::: solve
Step: The file holds ten characters, A at position 0 up to J at position 9; the offset starts at 0 in read mode.
Step: read(3) returns the characters at positions 0, 1, 2, that is ABC, and leaves the offset at 3.
Step: seek(6) jumps to position 6 measured from the beginning, which is the letter G.
Step: read(2) returns G and H and moves the offset to 8, so tell() prints 8.
Answer: The output is three lines: ABC, then GH, then 8. Opening in read mode places the offset at 0, so read(3) returns the first three characters ABC and leaves the offset at 3. seek(6) moves the offset to byte 6 from the start (reference point 0 by default), where the character G is stored. read(2) then returns GH and advances the offset by two, so tell(), which reports the current position in bytes from the beginning, prints 8.
:::

**Q2.** A student writes a loop `while True: rec = pickle.load(f); print(rec)` to display all records of a binary file. All records are printed, but then the program crashes. Explain why, and how to fix it.

::: solve
Step: Each call of pickle.load() reads exactly one pickled object from the file.
Step: After the last record, there is nothing left, and load() raises EOFError instead of returning an empty value.
Step: The while True loop has no exit, so the unhandled EOFError stops the program with a traceback.
Step: Wrap the loop in try and catch EOFError with except EOFError: pass, which ends reading cleanly.
Answer: pickle.load() reads one object per call. Unlike read() or readline(), which return an empty string at the end of a file, load() raises the exception EOFError ("Ran out of input") when no object remains. Since the loop is while True and the exception is not handled, the program crashes after printing the last record. The fix is to place the loop inside a try block and add except EOFError: pass (or break), so that reaching the end of the file simply ends the loop.
:::

**Q3.** A file `poem.txt` contains two lines. A program opens it with `open("poem.txt", "a+")` and immediately calls `read()`, which returns an empty string. Explain why, and what the program must do to read the file.

::: solve
Step: Mode a+ allows appending and reading, and it keeps the existing contents of the file.
Step: In every append mode the file offset is placed at the end of the file when it is opened.
Step: read() reads from the current offset to the end, and here nothing lies after the offset, so it returns an empty string.
Step: Calling seek(0) first moves the offset to the beginning, after which read() returns both lines.
Answer: In a+ mode the existing contents are kept, but the file offset starts at the end of the file so that new data is appended. read() always starts at the current offset, and since the offset is already at the end, there is nothing to read and it returns the empty string ''. To read the file the program must first call seek(0) to move the offset to the beginning. Writes in a+ mode still go to the end even after seek(0), so appending is not affected.
:::

### Long answer question (5 marks)

**Q4.** A shop keeps its stock in a binary file `STOCK.DAT`, each record a list `[item_no, item_name, qty]` written with a separate `dump()`. Write a function `remove_out_of_stock()` that deletes all records whose quantity is 0 and returns how many were removed. Explain why a temporary file is used and why the files must be closed before renaming.

::: solve
Step: Open STOCK.DAT in rb mode and a new file TEMP.DAT in wb mode together using a with statement.
Step: In a while True loop inside try, load each record; if rec[2] is 0, add 1 to a counter, else dump it into TEMP.DAT.
Step: Catch EOFError to end the loop once every record has been read.
Step: After the with block closes both files, call os.remove("STOCK.DAT") and then os.rename("TEMP.DAT", "STOCK.DAT").
Step: Return the counter; with records Soap 40, Oil 0, Rice 12, Salt 0 the function returns 2.
Answer: The function imports pickle and os and sets removed = 0. Inside with open("STOCK.DAT", "rb") as fin, open("TEMP.DAT", "wb") as fout, a try block runs while True: rec = pickle.load(fin); if rec[2] == 0 the counter is increased, otherwise pickle.dump(rec, fout) copies the record. except EOFError: pass ends the loop. After the with block, os.remove("STOCK.DAT") and os.rename("TEMP.DAT", "STOCK.DAT") replace the old file, and the function returns removed. In the answer sheet each statement is written on its own, correctly indented line.
Answer: A temporary file is needed because the records in a pickled file are stored one after another as byte sequences of different lengths. There is no way to cut one object out of the middle of the file without shifting every byte that follows it. Copying only the wanted records into a new file produces a clean file without the deleted ones, and replacing the old file with it completes the deletion. The same copy-and-rename idea is used for updating a record whose size may change.
Answer: Both files must be closed before os.remove() and os.rename(), because data dumped into TEMP.DAT may still be in the buffer until the file is closed, and on Windows an open file cannot be deleted or renamed. Placing the copying inside a with statement guarantees both files are closed when the block ends. Testing with four records, two of them with quantity 0, the function returned 2 and the file kept only [1, 'Soap', 40] and [3, 'Rice', 12].
:::

## Practice questions

1. (1 mark) Which file mode opens an existing binary file for both reading and writing without erasing its contents?
2. (1 mark) What does `readlines()` return?
3. (1 mark) Name the exception raised when `pickle.load()` reaches the end of a file.
4. (2 marks) Differentiate between `'w'` and `'a'` modes with an example.
5. (2 marks) A file `data.txt` contains the three lines `Python`, `File`, `Handling`. Find the output:
   `f = open("data.txt")`, `a = f.readline()`, `b = f.readline(2)`, `print(a.strip(), b, f.tell())`, `print(f.readlines())`
6. (2 marks) What is the difference between an absolute path and a relative path? Give one example of each for a Windows computer.
7. (3 marks) Write a function `COUNT_ME()` that counts and displays how many times the words "Me" or "My" (exactly in this case) occur in the text file `STORY.TXT`.
8. (3 marks) Write a function that displays every word of `STORY.TXT` followed by the symbol `#`, keeping the original lines.
9. (3 marks) Write a function to count the lines of `STORY.TXT` that do not start with the letter `A`.
10. (4 marks, case-based) A company stores employee records `[eno, name, salary]` in a binary file `EMP.DAT`, one `dump()` per record.
    (a) Which module must be imported? (b) In which mode should the file be opened to add new records without losing old ones? (c) Write a function `high_salary()` that displays employees with salary above 50000. (d) Write the statement that moves the file pointer to the beginning of an open file `f`.
11. (5 marks) A binary file `BOOK.DAT` has records `[BookNo, Book_Name, Author, Price]`. (a) Write `CreateFile()` to input one record from the user and add it to the file. (b) Write `CountRec(Author)` that returns the number of books by the given author.

### Answers

1. `rb+` (the file must already exist; contents are kept and the offset starts at the beginning).
2. A list of strings, each string being one line of the file including its `'\n'` (an empty list at end of file).
3. `EOFError`.
4. `'w'` creates a new file or **erases** an existing one and writes from the beginning; `'a'` creates a new file or **keeps** the existing contents and writes at the end. Example: if `log.txt` contains `Day 1`, then `open("log.txt", "w").write("Day 2")` leaves only `Day 2`, while doing the same with `"a"` leaves `Day 1` followed by `Day 2`.
5. Output (tested):
   ```
   Python Fi 9
   ['le\n', 'Handling\n']
   ```
   `readline()` gives `'Python\n'` (7 characters, offset 7); `strip()` removes the newline. `readline(2)` gives `'Fi'`, offset 9. `readlines()` gives the rest of line 2 and line 3.
6. An absolute path gives the full location from the root/drive, independent of the current folder, e.g. `C:\School\CS\marks.txt`. A relative path gives the location relative to the current working directory, e.g. `data\marks.txt` (sub-folder `data`) or `..\marks.txt` (parent folder).
7. 
   ```python
   def COUNT_ME():
       count = 0
       with open("STORY.TXT") as f:
           for word in f.read().split():
               if word.strip(".,") in ("Me", "My"):
                   count += 1
       print("Count of Me/My:", count)
   ```
   With `STORY.TXT` containing `My friend told me a story.` / `Me and my sister loved it.` / `All of us laughed.` / `My mother smiled at me`, the output is `Count of Me/My: 3` (lowercase "me" and "my" are not counted).
8. 
   ```python
   def hash_words():
       with open("STORY.TXT") as f:
           for line in f:
               for w in line.split():
                   print(w, end="#")
               print()
   ```
   Output for the same file:
   ```
   My#friend#told#me#a#story.#
   Me#and#my#sister#loved#it.#
   All#of#us#laughed.#
   My#mother#smiled#at#me#
   ```
9. 
   ```python
   def not_A():
       c = 0
       with open("STORY.TXT") as f:
           for line in f:
               if not line.startswith("A"):
                   c += 1
       print("Lines not starting with A:", c)
   ```
   Output for the same file: `Lines not starting with A: 3`.
10. (a) `pickle`. (b) `'ab'` (append binary). (c)
    ```python
    import pickle
    def high_salary():
        with open("EMP.DAT", "rb") as f:
            try:
                while True:
                    eno, name, sal = pickle.load(f)
                    if sal > 50000:
                        print(eno, name, sal)
            except EOFError:
                pass
    ```
    With records `[1, "Isha", 62000]`, `[2, "Kabir", 41000]`, `[3, "Lata", 75000]` the output is:
    ```
    1 Isha 62000
    3 Lata 75000
    ```
    (d) `f.seek(0)`.
11. 
    ```python
    import pickle

    def CreateFile():
        with open("BOOK.DAT", "ab") as f:
            bno = int(input("Book No: "))
            bname = input("Book Name: ")
            author = input("Author: ")
            price = float(input("Price: "))
            pickle.dump([bno, bname, author, price], f)

    def CountRec(author):
        count = 0
        with open("BOOK.DAT", "rb") as f:
            try:
                while True:
                    rec = pickle.load(f)
                    if rec[2] == author:
                        count += 1
            except EOFError:
                pass
        return count
    ```
    Tested by calling `CreateFile()` three times with `1 River Tales Anita Rao 150`, `2 Sky High Vikram Sen 300`, `3 Hill Songs Anita Rao 199`; then `CountRec("Anita Rao")` returned `2`. Mode `'ab'` is used in `CreateFile()` so that earlier books are not erased.
