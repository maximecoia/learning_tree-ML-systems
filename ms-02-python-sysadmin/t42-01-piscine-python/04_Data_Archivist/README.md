# Module 04, Data Archivist

The fifth module of the 42 Python piscine, about files. The programs open a text file, read it, change its content and write it back. They also handle what can go wrong on the way: a missing file, a forbidden one, a folder that does not exist.

All four exercises are validated.

## How to run

The first three files take one text file as argument. Any text file works. This creates the one used in the examples below. From this folder:

```bash
cat > ancient_fragment.txt << 'END'
[FRAGMENT 001] Digital preservation protocols established 2087
[FRAGMENT 002] Knowledge must survive the entropy wars
[FRAGMENT 003] Every byte saved is a victory against oblivion
END
python3 ex0/ft_ancient_text.py ancient_fragment.txt
python3 ex1/ft_archive_creation.py ancient_fragment.txt
python3 ex2/ft_stream_management.py ancient_fragment.txt
python3 ex3/ft_vault_security.py
```

`ex3` takes no argument. It looks for `ancient_fragment.txt` in the folder you run it from, and writes `vault_copy.txt` there.

## Notions

### Opening, reading, closing

`open` asks the system for access to a file and returns a file object. `read` returns the whole content as one string. `close` gives the file back to the system. The second argument of `open` is the mode:

| Mode | Meaning | If the file does not exist | If it exists |
| --- | --- | --- | --- |
| `"r"` | read | raises `FileNotFoundError` | reads from the start |
| `"w"` | write | creates it | erases its content first |

The type of a text file object is `typing.IO[str]`.

### Errors, and `finally`

Any of these steps can fail. A failed `open` raises an `OSError`. `FileNotFoundError` and `PermissionError` are both kinds of `OSError`, so one `except` catches them all. Reading a file that is not valid text raises a `UnicodeDecodeError`, which is a kind of `ValueError`.

```python
try:
    vault: typing.IO[str] = open(file_name, "r")
except OSError as error:
    print(f"Error opening file '{file_name}': {error}")
    return
try:
    content: str = vault.read()
except (OSError, ValueError) as error:
    print(f"Error reading file '{file_name}': {error}")
    return
finally:
    vault.close()
```

There are two `try` blocks because there are two situations. If `open` fails, there is no file to close. If `read` fails, the file is open and must be closed. The `finally` block runs in every case, even after a `return`.

### Splitting a text into lines

A text file is one long string, where `\n` marks the end of each line. `split("\n")` cuts it at each mark. When the text ends with `\n`, the last piece is an empty string, not a line.

```python
lines: list[str] = content.split("\n")
tail: str = lines.pop()
marked: str = "".join(line + "#\n" for line in lines)
if tail:
    marked += tail + "#"
return marked
```

`pop` takes that last piece out. It only gets a `#` when it holds text, which means the file did not end with `\n`.

### The three standard streams

Every program starts with three open streams. They are file objects too, so they have `read` and `write`.

| Stream | Role | Usual shortcut |
| --- | --- | --- |
| `sys.stdin` | what the user types | `input()` |
| `sys.stdout` | normal output | `print()` |
| `sys.stderr` | error messages | `print(..., file=sys.stderr)` |

Keeping errors on their own stream lets the shell separate them. `2> errors.txt` sends only the errors to a file.

`input()` can be rebuilt from the first two streams:

```python
def ask(prompt: str) -> str:
    sys.stdout.write(prompt)
    sys.stdout.flush()
    return sys.stdin.readline().rstrip("\n")
```

Python keeps output in memory and sends it in blocks. The prompt has no `\n`, so it could stay there while the program waits. `flush` sends it now. `readline` keeps the `\n` typed by the user, and `rstrip` removes it.

### `with`, which closes for you

`with` closes the file when its block ends, whether it ends normally, by a `return` or by an error. It replaces the `finally` block.

```python
try:
    with open(file_name, "r") as vault:
        return (True, vault.read())
except (OSError, ValueError) as error:
    return (False, str(error))
```

### Returning success and a result together

The function above returns a `tuple[bool, str]`. The first value says whether it worked. The second is the content, or the error message. The caller always gets the same shape and does not need its own `try`.

## The exercises

| Exercise | File | What it adds |
| --- | --- | --- |
| `ex0` | `ft_ancient_text.py` | Reading a file |
| `ex1` | `ft_archive_creation.py` | Writing a new file |
| `ex2` | `ft_stream_management.py` | The three standard streams |
| `ex3` | `ft_vault_security.py` | The `with` statement |

### ex0, ft_ancient_text

Reads the file given as argument and prints its content between two lines of dashes.

```text
$ python3 ex0/ft_ancient_text.py ancient_fragment.txt
=== Cyber Archives Recovery ===
Accessing file 'ancient_fragment.txt'
---

[FRAGMENT 001] Digital preservation protocols established 2087
[FRAGMENT 002] Knowledge must survive the entropy wars
[FRAGMENT 003] Every byte saved is a victory against oblivion

---
File 'ancient_fragment.txt' closed.
```

A missing file gives a message, not a crash:

```text
$ python3 ex0/ft_ancient_text.py missing.txt
=== Cyber Archives Recovery ===
Accessing file 'missing.txt'
Error opening file 'missing.txt': [Errno 2] No such file or directory: 'missing.txt'
```

Without an argument, it prints how to use it:

```text
$ python3 ex0/ft_ancient_text.py
Usage: ft_ancient_text.py <file>
```

### ex1, ft_archive_creation

Does the same, then adds a `#` at the end of every line and offers to save the result. Here the user types `new.txt`:

```text
$ python3 ex1/ft_archive_creation.py ancient_fragment.txt
=== Cyber Archives Recovery & Preservation ===
Accessing file 'ancient_fragment.txt'
---

[FRAGMENT 001] Digital preservation protocols established 2087
[FRAGMENT 002] Knowledge must survive the entropy wars
[FRAGMENT 003] Every byte saved is a victory against oblivion

---
File 'ancient_fragment.txt' closed.

Transform data:
---

[FRAGMENT 001] Digital preservation protocols established 2087#
[FRAGMENT 002] Knowledge must survive the entropy wars#
[FRAGMENT 003] Every byte saved is a victory against oblivion#

---
Enter new file name (or empty): new.txt
Saving data to 'new.txt'
Data saved in file 'new.txt'.
```

An empty answer prints `Not saving data.` and writes nothing. An existing file is replaced without a warning, because of the `"w"` mode.

### ex2, ft_stream_management

The same program, with errors sent to `sys.stderr` and `input()` replaced by `sys.stdin`. The normal output is identical. The difference shows when saving fails. Here the user types `/nope/x.txt`, and the errors go to a file:

```text
$ python3 ex2/ft_stream_management.py ancient_fragment.txt 2> errors.txt
...
Enter new file name (or empty): /nope/x.txt
Saving data to '/nope/x.txt'
Data not saved.
$ cat errors.txt
[STDERR] Error opening file '/nope/x.txt': [Errno 2] No such file or directory: '/nope/x.txt'
```

### ex3, ft_vault_security

One function, `secure_archive`, reads or writes a file with `with` and returns a tuple. The program calls it four times: a file that does not exist, a file it may not read, a normal file, then a copy.

```text
$ python3 ex3/ft_vault_security.py
=== Cyber Archives Security ===

Using 'secure_archive' to read from a nonexistent file:
(False, "[Errno 2] No such file or directory: '/not/existing/file'")

Using 'secure_archive' to read from an inaccessible file:
(False, "[Errno 13] Permission denied: '/etc/master.passwd'")

Using 'secure_archive' to read from a regular file:
(True, '[FRAGMENT 001] Digital preservation protocols established 2087\n[FRAGMENT 002] Knowledge must survive the entropy wars\n[FRAGMENT 003] Every byte saved is a victory against oblivion\n')

Using 'secure_archive' to write previous content to a new file:
(True, 'Content successfully written to file')
```

`print` shows the tuple itself, so the line breaks appear as `\n`. `/etc/master.passwd` exists on macOS. On Linux the second call reports a missing file instead.

## Check the code

```bash
flake8 .
mypy --strict ex*/*.py
```
