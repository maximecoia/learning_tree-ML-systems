# Module 00, Growing Code

The first module of the 42 Python piscine. Each exercise is one small function about a garden: print a line, read a number, add, compare, count. Nothing here is hard on its own. The point is to write a typed function in its own file, the way every later module expects.

All eight exercises are validated.

## What a file looks like here

Every exercise is one file that defines one function, and nothing else. The file does not call its function. Running it directly prints nothing:

```bash
python3 ex0/ft_hello_garden.py      # prints nothing, on purpose
```

The grader imports the file and calls the function itself. To do the same, go into the exercise folder and call it:

```bash
cd ex2
python3 -c "from ft_plot_area import ft_plot_area; ft_plot_area()"
```

`main.py`, at the root of the [Python_Modules](https://github.com/maximecoia/Python_Modules) repository, is an interactive tester that does this for all eight.

## Notions

### Functions and type hints

A function is a named block of code. `def` creates it, the body is indented under it, and the function runs only when something calls it.

Every function here carries type hints. They state what goes in and what comes out. `-> None` means the function returns nothing; it only prints.

```python
def ft_hello_garden() -> None:
    print("Hello, Garden Community!")
```

Python does not check hints when the code runs. `mypy --strict` reads them and refuses the code when a value does not match its declared type.

### Reading input and printing

`input()` shows a prompt, waits for the user, and returns what they typed, always as a string. `print()` writes a line. An f-string, written `f"..."`, puts the value of a variable inside text with `{}`.

```python
name: str = input("Enter garden name: ")
print(f"Garden: {name}")
```

### Converting text to numbers

Because `input()` returns text, `"5" * "3"` would fail. `int()` turns the text into a whole number before any arithmetic.

```python
length: int = int(input("Enter length: "))
width: int = int(input("Enter width: "))
area: int = length * width
```

If the user types `abc`, `int()` raises a `ValueError` and the program stops. This module does not handle that yet. Module 02 is about exactly that.

### Conditions

`if` runs its block when the test is true. `else` runs otherwise. `elif` adds another test in between. The tests use comparison operators like `>` and `==`.

```python
if age > 60:
    print("Plant is ready to harvest!")
else:
    print("Plant needs more time to grow.")
```

### Loops

`for` repeats a block once per value. `range(1, days + 1)` gives the numbers from 1 to `days`: the end of a `range` is excluded, so it needs the `+ 1`.

```python
for day in range(1, days + 1):
    print(f"Day {day}")
```

### Recursion

A recursive function calls itself on a smaller problem. It needs a base case, the test that stops the calls, or it recurses until Python gives up with a `RecursionError`.

```python
def count_from(day: int) -> None:
    if day > days:          # base case: nothing left to print
        return
    print(f"Day {day}")
    count_from(day + 1)     # the same job, one day later
```

### Parameters and string methods

A parameter is a value the caller passes in, instead of the function reading it from the keyboard. A string method is a function attached to a string: `"tomato".capitalize()` returns `"Tomato"`.

## The exercises

| Exercise | File | What it practices |
| --- | --- | --- |
| `ex0` | `ft_hello_garden.py` | a first function and `print` |
| `ex1` | `ft_garden_name.py` | `input` and f-strings |
| `ex2` | `ft_plot_area.py` | `int()` and multiplication |
| `ex3` | `ft_harvest_total.py` | three inputs and a sum |
| `ex4` | `ft_plant_age.py` | `if` and `else` |
| `ex5` | `ft_water_reminder.py` | another threshold test |
| `ex6` | `ft_count_harvest_iterative.py`, `ft_count_harvest_recursive.py` | the same count with a loop and with recursion |
| `ex7` | `ft_seed_inventory.py` | parameters, `elif`, a string method |

### ex0, ft_hello_garden

Prints one greeting. The whole exercise is the shape: a typed function in a file named after it.

```text
Hello, Garden Community!
```

### ex1, ft_garden_name

Asks for a garden name and prints it with a fixed status line.

```text
Enter garden name: Rosebud
Garden: Rosebud
Status: Growing well!
```

### ex2, ft_plot_area

Asks for a length and a width, converts both with `int()`, prints their product.

```text
Enter length: 5
Enter width: 3
Plot area: 15
```

### ex3, ft_harvest_total

Asks for the harvest of three days and prints the total. Each `input` is converted on its own line before the sum.

```text
Day 1 harvest: 5
Day 2 harvest: 8
Day 3 harvest: 3
Total harvest: 16
```

### ex4, ft_plant_age

Asks for an age in days. Above 60, the plant is ready; otherwise it needs more time. Exactly 60 is not ready, because the test is `>`, not `>=`.

```text
Enter plant age in days: 75
Plant is ready to harvest!
```

### ex5, ft_water_reminder

Asks how many days since the last watering. More than 2 means water now.

```text
Days since last watering: 4
Water the plants!
```

### ex6, ft_count_harvest

The same job written twice: ask how many days until harvest, print each day, then `Harvest time!`.

The iterative version uses a `for` loop over `range`. The recursive version defines a small inner function, `count_from`, which prints one day and calls itself for the next. It is nested inside `ft_count_harvest_recursive` so it can read `days` without the function taking a parameter.

```text
Days until harvest: 3
Day 1
Day 2
Day 3
Harvest time!
```

### ex7, ft_seed_inventory

The only exercise that takes parameters instead of reading input: a seed type, a quantity and a unit. The seed name is capitalized, and the unit picks the sentence. Any other unit gets a fallback line.

```python
ft_seed_inventory("tomato", 15, "packets")   # Tomato seeds: 15 packets available
ft_seed_inventory("carrot", 8, "grams")      # Carrot seeds: 8 grams total
ft_seed_inventory("lettuce", 12, "area")     # Lettuce seeds: covers 12 square meters
ft_seed_inventory("pepper", 3, "boxes")      # Unknown unit type
```

## Check the code

```bash
flake8 .
mypy --strict ex*/*.py
```

Both pass on the nine files.
