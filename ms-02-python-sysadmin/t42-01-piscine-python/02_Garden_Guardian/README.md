# Module 02, Garden Guardian

The third module of the 42 Python piscine, about errors. A program that reads input or opens files will meet bad data sooner or later. Python's answer is the exception: an error that travels up the program until some code catches it. Without a catch, the program stops with a traceback.

This module goes from catching one error to raising my own, defining an error family, and cleaning up whatever happens. All five exercises are validated.

## How to run

Every file runs on its own and needs no input. From this folder:

```bash
python3 ex0/ft_first_exception.py
```

## Notions

### `try` and `except`

Code that may fail goes in a `try` block. If it raises, Python jumps to the matching `except` block, and the program goes on after it instead of crashing.

```python
try:
    temperature: int = input_temperature(data)
    print(f"Temperature is now {temperature}°C")
except ValueError as error:
    print(f"Caught input_temperature error: {error}")
```

`as error` keeps the exception object. Printing it gives its message. Code after the failing line inside `try` does not run: here, the `Temperature is now` line is skipped.

### Raising an error

`raise` creates an error on purpose. A function uses it when it gets a value it cannot work with, and lets the caller decide what to do.

```python
if temperature > 40:
    raise ValueError(f"{temperature}°C is too hot for plants (max 40°C)")
```

`int("100")` succeeds, so Python itself sees nothing wrong. Only the function knows 100°C is not a valid garden temperature, so it has to raise.

### Python's built-in error types

Each kind of failure has its own class. The four this module triggers:

| Error | Raised when | Triggered here by |
| --- | --- | --- |
| `ValueError` | the type is right but the value is not | `int("abc")` |
| `ZeroDivisionError` | dividing by zero | `10 / 0` |
| `FileNotFoundError` | opening a path that does not exist | `open("/non/existent/file")` |
| `TypeError` | an operation gets the wrong type | `"abc" + 1` |

Several `except` blocks can follow one `try`; Python takes the first that matches. One `except` can also list several types in a tuple:

```python
except (ZeroDivisionError, TypeError) as error:
    print(f"Caught {error.__class__.__name__}: {error}")
```

`error.__class__.__name__` gives the name of the error's class, so one line can report either type.

### Exceptions are classes, so they inherit

Every error type is a class, and they form a tree. `ZeroDivisionError` is a kind of `ArithmeticError`, which is a kind of `Exception`. An `except` catches the named class and every subclass of it.

That makes my own error family possible:

```python
class GardenError(Exception):
    ...

class PlantError(GardenError):
    ...

class WaterError(GardenError):
    ...
```

`except PlantError` catches only plant problems. `except GardenError` catches both, because both are garden errors. Each class gives itself a default message in its `__init__`, so `raise PlantError()` still says something useful.

### `finally`

A `finally` block runs whether the `try` succeeded, failed, or left early with `return`. It is where cleanup goes: closing a file, a connection, or here a watering system.

```python
print("Opening watering system")
try:
    for plant in plants:
        water_plant(plant)
except PlantError as error:
    print(f"Caught PlantError: {error}")
    return
finally:
    print("Closing watering system")
```

The `return` inside `except` leaves the function, and `Closing watering system` is still printed before it does.

## The exercises

| Exercise | File | What it practices |
| --- | --- | --- |
| `ex0` | `ft_first_exception.py` | a first `try` / `except` |
| `ex1` | `ft_raise_exception.py` | `raise` with my own message |
| `ex2` | `ft_different_errors.py` | four built-in error types, one `except` for several |
| `ex3` | `ft_custom_errors.py` | a custom error hierarchy |
| `ex4` | `ft_finally_block.py` | cleanup with `finally` |

### ex0, ft_first_exception

`input_temperature` converts a text to an `int`. The test feeds it `"25"` then `"abc"`. The second raises a `ValueError`, which is caught, and the loop goes on to the end.

```text
=== Garden Temperature ===

Input data is '25'
Temperature is now 25°C

Input data is 'abc'
Caught input_temperature error: invalid literal for int() with base 10: 'abc'

All tests completed - program didn't crash!
```

### ex1, ft_raise_exception

The same function now also refuses temperatures above 40 or below 0, by raising a `ValueError` with its own message. The caller catches the two kinds of failure, bad text and bad value, with the same `except`.

```text
Input data is '100'
Caught input_temperature error: 100°C is too hot for plants (max 40°C)

Input data is '-50'
Caught input_temperature error: -50°C is too cold for plants (min 0°C)
```

### ex2, ft_different_errors

`garden_operations(n)` triggers one of the four errors for `n` from 0 to 3, and nothing for 4. The test runs all five, catches each error in its own `except`, then shows one `except` catching two types.

```text
=== Garden Error Types Demo ===
Testing operation 0...
Caught ValueError: invalid literal for int() with base 10: 'abc'
Testing operation 1...
Caught ZeroDivisionError: division by zero
Testing operation 2...
Caught FileNotFoundError: [Errno 2] No such file or directory: '/non/existent/file'
Testing operation 3...
Caught TypeError: can only concatenate str (not "int") to str
Testing operation 4...
Operation completed successfully
```

`mypy` refuses `"abc" + 1`, and it should: that line exists to raise the `TypeError`. It is the one mypy error in this module, marked by a comment in the code.

### ex3, ft_custom_errors

`GardenError`, with `PlantError` and `WaterError` under it. `check_plant` raises a `PlantError` for a wilting plant, `check_tank` a `WaterError` for a tank that holds too little. Each is caught first by its own type, then both by `GardenError`.

```text
Testing PlantError...
Caught PlantError: The tomato plant is wilting!

Testing WaterError...
Caught WaterError: Not enough water in the tank!

Testing catching all garden errors...
Caught GardenError: The tomato plant is wilting!
Caught GardenError: Not enough water in the tank!
```

### ex4, ft_finally_block

A watering system opens, waters a list of plants, and must close whatever happens. `water_plant` raises a `PlantError` for a name that is not capitalized. The first list is valid. In the second, `lettuce` stops the watering, but `finally` still closes the system.

```text
Testing valid plants...
Opening watering system
Watering Tomato: [OK]
Watering Lettuce: [OK]
Watering Carrots: [OK]
Closing watering system

Testing invalid plants...
Opening watering system
Watering Tomato: [OK]
Caught PlantError: Invalid plant name to water: 'lettuce'
.. ending tests and returning to main
Closing watering system

Cleanup always happens, even with errors!
```

## Check the code

```bash
flake8 .
mypy --strict ex*/*.py
```

`flake8` passes on the five files. `mypy` reports the one intended error in `ex2`.
