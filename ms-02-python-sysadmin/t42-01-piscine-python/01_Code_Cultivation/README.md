# Module 01, Code Cultivation

The second module of the 42 Python piscine, and the introduction to object-oriented programming. A plant starts as three loose variables and ends as a family of classes: a `Plant` that protects its own data, subclasses that add features, and a nested class that keeps statistics.

Each exercise builds on the one before, so reading them in order shows one design growing step by step. All seven are validated.

## How to run

Unlike module 00, every file here has a `main` and runs on its own. From this folder:

```bash
python3 ex4/ft_garden_security.py
```

The last lines of each file are the usual guard:

```python
if __name__ == "__main__":
    main()
```

`__name__` equals `"__main__"` only when the file is run directly. When another file imports it, `main` does not run.

## Notions

### Class and object

A class is a template. An object, or instance, is one thing built from it. `Plant` describes what every plant has; `rose` and `cactus` are two plants with their own values.

```python
class Plant:
    name: str
    height: int
    age: int

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")
```

A method is a function defined inside a class. `self` is the object the method was called on: `rose.show()` runs `show` with `self` set to `rose`.

### The constructor, `__init__`

Setting attributes one by one after creating the object is easy to forget. `__init__` runs automatically when the object is created, so a plant cannot exist without its name, height and age.

```python
def __init__(self, name: str, height: float, plant_age: int) -> None:
    self.name: str = name
    self.height: float = height
    self.plant_age: int = plant_age

rose: Plant = Plant("Rose", 25.0, 30)
```

### Default arguments

A parameter can have a default value. The caller may leave it out.

```python
def grow(self, amount: float = 1.0) -> None:
    self.height = round(self.height + amount, 1)

rose.grow()       # grows by 1.0
rose.grow(8.0)    # grows by 8.0
```

The `round(..., 1)` is there because floats are not exact. Without it, the rose of ex2 would reach `27.400000000000002` on day 3 instead of `27.4`.

### Encapsulation

Encapsulation means the object guards its own data. Python has no truly private attributes. The convention is a leading underscore: `_height` says "do not touch this from outside". Access goes through methods instead. A getter returns the value; a setter checks it before storing it.

```python
def set_height(self, height: float) -> bool:
    if height < 0:
        print(f"{self.name}: Error, height can't be negative")
        return False
    self._height = height
    return True
```

My setters return `True` or `False`, so the caller knows whether the change happened. The constructor goes through the same setters, so a plant cannot even be created with a negative height.

### Inheritance and `super()`

A subclass takes everything from its parent class and adds or changes what it needs. `class Flower(Plant)` gets the name, height, age, getters and setters of `Plant` for free.

`super()` calls the parent's version of a method. The subclass constructor uses it to let `Plant` set up its part first; `show` uses it to print the common line before adding its own.

```python
class Flower(Plant):
    def __init__(self, name: str, height: float, plant_age: int,
                 color: str) -> None:
        super().__init__(name, height, plant_age)
        self.color: str = color

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
```

Redefining a parent method in a subclass is called overriding. `Vegetable.age` overrides `Plant.age`: it still ages the plant through `super()`, then also raises the nutritional value.

### Static methods, class methods, nested classes

- A `@staticmethod` belongs to the class but uses no object. `Plant.is_older_than_year(400)` is a plain function filed under `Plant`.
- A `@classmethod` receives the class itself, `cls`, instead of an object. It is often used as an alternative constructor: `Plant.anonymous()` builds a plant before its details are known.
- A nested class is a class defined inside another. `Plant._Stats` only makes sense as part of a plant, so it lives inside `Plant`, and the underscore marks it as internal.

### Polymorphism

One function can work on any kind of plant, because every subclass is still a `Plant`. Each object runs its own version of the method.

```python
def display_statistics(plant: Plant) -> None:
    print(f"[statistics for {plant.name}]")
    plant.display_stats()     # a Tree also prints its shade counter
```

## The exercises

| Exercise | File | What it practices |
| --- | --- | --- |
| `ex0` | `ft_garden_intro.py` | a script with typed variables and the `__main__` guard |
| `ex1` | `ft_garden_data.py` | a first class, attributes and a method |
| `ex2` | `ft_plant_growth.py` | methods that change the object |
| `ex3` | `ft_plant_factory.py` | `__init__` and default arguments |
| `ex4` | `ft_garden_security.py` | encapsulation with getters and setters |
| `ex5` | `ft_plant_types.py` | inheritance, `super()`, overriding |
| `ex6` | `ft_garden_analytics.py` | static and class methods, a nested class, polymorphism |

### ex0, ft_garden_intro

No class yet. Three typed variables printed as a plant card. The new thing is that the file runs on its own.

```text
=== Welcome to My Garden ===
Plant: Rose
Height: 25cm
Age: 30 days

=== End of Program ===
```

### ex1, ft_garden_data

The first `Plant` class. `main` creates three plants, sets their attributes one by one, and calls `show` on each.

```text
=== Garden Plant Registry ===
Rose: 25cm, 30 days old
Sunflower: 80cm, 45 days old
Cactus: 15cm, 120 days old
```

### ex2, ft_plant_growth

`Plant` gains `grow` and `age`, two methods that change the object instead of only reading it. `main` simulates a week, then prints the growth by comparing the final height with the starting one.

```text
=== Garden Plant Growth ===
Rose: 25.0cm, 30 days old
=== Day 1 ===
Rose: 25.8cm, 31 days old
...
=== Day 7 ===
Rose: 30.6cm, 37 days old
Growth this week: 5.6cm
```

### ex3, ft_plant_factory

`__init__` replaces the attribute-by-attribute setup. Five plants are built in one list, each in a single call like `Plant("Oak", 200.0, 365)`. `grow` and `age` now take an amount, with a default.

```text
=== Plant Factory Output ===
Created: Rose: 25.0cm, 30 days old
Created: Oak: 200.0cm, 365 days old
Created: Cactus: 5.0cm, 90 days old
Created: Sunflower: 80.0cm, 45 days old
Created: Fern: 15.0cm, 120 days old
```

### ex4, ft_garden_security

Height and age become `_height` and `_plant_age`, reachable only through getters and setters. `main` tries two valid updates and two negative ones; the negative ones are refused and the plant keeps its last valid state.

```text
=== Garden Security System ===
Plant created: Rose: 15.0cm, 10 days old

Height updated: 25cm
Age updated: 30 days

Rose: Error, height can't be negative
Height update rejected
Rose: Error, age can't be negative
Age update rejected

Current state: Rose: 25.0cm, 30 days old
```

### ex5, ft_plant_types

Three subclasses of the protected `Plant`:

- `Flower` adds a color and `bloom()`, and its `show` says whether it has bloomed.
- `Tree` adds a trunk diameter and `produce_shade()`.
- `Vegetable` adds a harvest season and a nutritional value that rises each time the plant ages, by overriding `age`.

```text
=== Vegetable
Tomato: 5.0cm, 10 days old
Harvest season: April
Nutritional value: 0
[make tomato grow and age for 20 days]
Tomato: 47.0cm, 30 days old
Harvest season: April
Nutritional value: 20
```

### ex6, ft_garden_analytics

The full design. Each plant owns a `_Stats` object that counts its calls to `grow`, `age` and `show`. On top of ex5:

- `is_older_than_year` is a static method and `anonymous` a class method.
- `Seed` inherits from `Flower`, which inherits from `Plant`: a chain of three. A seed holds its seeds only once it has bloomed.
- `Tree` also counts its shade calls, by overriding `display_stats`.
- One function, `display_statistics`, prints the stats of any plant.

```text
=== Seed
Sunflower: 80.0cm, 45 days old
Color: yellow
Sunflower has not bloomed yet
Seeds: 0
[make sunflower grow, age and bloom]
Sunflower: 110.0cm, 65 days old
Color: yellow
Sunflower is blooming beautifully!
Seeds: 42
[statistics for Sunflower]
Stats: 1 grow, 1 age, 2 show
```

## Check the code

```bash
flake8 .
mypy --strict ex*/*.py
```

Both pass on the seven files.
