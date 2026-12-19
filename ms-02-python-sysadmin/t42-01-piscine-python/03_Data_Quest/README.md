# Module 03, Data Quest

The fourth module of the 42 Python piscine, about data. A small game provides the theme: scores, positions, achievements, an inventory, a stream of events. Each exercise picks the built-in collection that fits the job, and the first two also read their data from the command line.

All seven exercises are validated.

## How to run

Every file runs on its own. From this folder:

```bash
python3 ex0/ft_command_quest.py hello 42
python3 ex1/ft_score_analytics.py 1500 2300 1800
python3 ex2/ft_coordinate_system.py          # asks for two positions, typed as x,y,z
python3 ex3/ft_achievement_tracker.py
python3 ex4/ft_inventory_system.py sword:1 potion:5 shield:2
python3 ex5/ft_data_stream.py
python3 ex6/ft_data_alchemist.py
```

`ex3`, `ex5` and `ex6` use `random`, so their output changes on every run.

## Notions

### Command-line arguments, `sys.argv`

`sys.argv` is the list of words typed to start the program. `sys.argv[0]` is the program's own name; the arguments follow. They are always strings, so a number must go through `int()`.

```text
python3 ft_command_quest.py hello 42
sys.argv == ["ft_command_quest.py", "hello", "42"]
```

`sys.argv[1:]` is a slice: the list from index 1 to the end, so the arguments without the program name.

### Lists

A list is an ordered sequence that can change: `append` adds to the end, `pop` removes. `sum`, `max`, `min` and `len` work on any list of numbers.

```python
scores: list[int] = [1500, 2300, 1800]
total: int = sum(scores)
average: float = total / len(scores)
```

### Tuples and unpacking

A tuple is a fixed sequence, written with parentheses. Once built, it cannot change, which suits a position: `(3.0, 4.0, 0.0)` is one point, not three values that move on their own. Unpacking gives each element a name in one line.

```python
x, y, z = position
```

### Sets

A set holds unique values with no order. Adding a value twice keeps one. Its strength is comparing groups:

| Operation | Gives |
| --- | --- |
| `a.union(b)` | everything in `a` or `b` |
| `a.intersection(b)` | only what is in both |
| `a.difference(b)` | what is in `a` but not in `b` |

### Dictionaries

A dict maps keys to values, like a name to a quantity. Looking up a key is direct, with no search through the whole collection.

```python
inventory: dict[str, int] = {"sword": 1, "potion": 5}
inventory["potion"]            # 5
"sword" in inventory           # True
inventory.update({"bow": 2})   # adds or replaces
```

`keys()` and `values()` give the two sides on their own.

### Generators and `yield`

A generator is a function that hands out values one at a time with `yield`, and pauses between them. It computes a value only when asked, with `next()` or a `for` loop. That is how `gen_event` can describe an endless stream without building an endless list:

```python
def gen_event() -> Generator[tuple[str, str], None, None]:
    while True:
        yield (random.choice(PLAYERS), random.choice(ACTIONS))
```

The `while True` never ends, but nothing hangs: the generator only runs to the next `yield` each time someone asks.

### Comprehensions

A comprehension builds a list or a dict from another collection in one expression, with an optional filter.

```python
capitalized = [name.capitalize() for name in players]
only_capitalized = [name for name in players if name == name.capitalize()]
scores = {name: random.randint(0, 1000) for name in capitalized}
```

Each one replaces a loop that creates an empty collection and fills it.

## The exercises

| Exercise | File | Data structure |
| --- | --- | --- |
| `ex0` | `ft_command_quest.py` | `sys.argv`, a list of strings |
| `ex1` | `ft_score_analytics.py` | a list of integers |
| `ex2` | `ft_coordinate_system.py` | tuples |
| `ex3` | `ft_achievement_tracker.py` | sets |
| `ex4` | `ft_inventory_system.py` | a dict |
| `ex5` | `ft_data_stream.py` | generators |
| `ex6` | `ft_data_alchemist.py` | list and dict comprehensions |

### ex0, ft_command_quest

Prints the program name, then each argument with its position, then the total count. The total includes the program name, so it is one more than the number of arguments.

```text
$ python3 ex0/ft_command_quest.py hello 42
=== Command Quest ===
Program name: ex0/ft_command_quest.py
Arguments received: 2
Argument 1: hello
Argument 2: 42
Total arguments: 3
```

### ex1, ft_score_analytics

Turns each argument into a score. A word that is not a number is reported and skipped through a `try` / `except`, a habit from module 02. With no valid score, it prints the usage line and stops.

```text
$ python3 ex1/ft_score_analytics.py 1500 2300 x 1800
=== Player Score Analytics ===
Invalid parameter: 'x'
Scores processed: [1500, 2300, 1800]
Total players: 3
Total score: 5600
Average score: 1866.6666666666667
High score: 2300
Low score: 1500
Score range: 800
```

### ex2, ft_coordinate_system

Asks for a position typed as `x,y,z` and returns it as a tuple of three floats. A wrong number of commas, or a part that is not a number, prints why and asks again. It then prints the distance to the center and between two positions, with the 3D distance formula: the square root of the summed squared differences.

```text
Get a first set of coordinates
Enter new coordinates as floats in format 'x,y,z': 10,20
Invalid syntax
Enter new coordinates as floats in format 'x,y,z': 3,4,0
Got a first tuple: (3.0, 4.0, 0.0)
It includes: X=3.0, Y=4.0, Z=0.0
Distance to center: 5.0
```

### ex3, ft_achievement_tracker

Each of four players unlocks a random set of 13 to 17 achievements out of 30. The program then prints the achievements anyone has (union), the ones everyone has (intersection), the ones only one player has, and what each player is missing (differences). Because it is random, the common set changes size: over 20,000 runs it held one to three achievements about four times in five, and none about one time in nine.

```text
Common achievements: {'Hidden Path Finder'}

Only Alice has: {'Combo Master', 'Strategist'}
```

### ex4, ft_inventory_system

Builds a dict from `item:quantity` arguments. It rejects a malformed argument, a repeated item, and a quantity that is not a number, each with its own message. Then it prints the item list, the total, each item's share in percent, the most and least abundant items, and adds one more item.

```text
$ python3 ex4/ft_inventory_system.py sword:1 potion:5 sword:3 bow:x shield:2
=== Inventory System Analysis ===
Redundant item 'sword' - discarding
Quantity error for 'bow': invalid literal for int() with base 10: 'x'
Got inventory: {'sword': 1, 'potion': 5, 'shield': 2}
Item list: ['sword', 'potion', 'shield']
Total quantity of the 3 items: 8
Item sword represents 12.5%
Item potion represents 62.5%
Item shield represents 25.0%
Item most abundant: potion with quantity 5
Item least abundant: sword with quantity 1
Updated inventory: {'sword': 1, 'potion': 5, 'shield': 2, 'magic_item': 1}
```

### ex5, ft_data_stream

Two generators. `gen_event` yields random `(player, action)` pairs forever; the program takes 1000 of them, then 10 more into a list. `consume_event` empties that list, removing one event at random each time it yields.

```text
=== Game Data Stream Processor ===
Event 0: Player alice did action climb
Event 1: Player bob did action release
...
Got event from list: ('bob', 'climb')
Remains in list: [('alice', 'use')]
Got event from list: ('alice', 'use')
Remains in list: []
```

### ex6, ft_data_alchemist

Comprehensions only. From a list of names with mixed case, it builds the list of all names capitalized and the list of names that already were. Then a dict of random scores, its average, and a second dict keeping only the scores above the average.

```text
Initial list of players: ['Alice', 'bob', 'Charlie', 'dylan', 'Emma', 'Gregory', 'john', 'kevin', 'Liam']
New list with all names capitalized: ['Alice', 'Bob', 'Charlie', 'Dylan', 'Emma', 'Gregory', 'John', 'Kevin', 'Liam']
New list of capitalized names only: ['Alice', 'Charlie', 'Emma', 'Gregory', 'Liam']
```

## Check the code

```bash
flake8 .
mypy --strict ex*/*.py
```

Both pass on the seven files.
