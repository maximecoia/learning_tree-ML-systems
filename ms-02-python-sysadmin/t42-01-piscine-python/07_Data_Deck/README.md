# Module 07, Data Deck

The eighth module of the 42 Python piscine, about design patterns built on abstract classes. A deck of creatures grows in three steps: factories that create them, capabilities that some of them have, and strategies that decide how they fight.

All three exercises are validated.

## How to run

No file takes an argument. From this folder:

```bash
python3 battle.py
python3 capacitor.py
python3 tournament.py
```

Each exercise is a package, `ex0`, `ex1` or `ex2`, with one script at the root to test it. `ex1` builds on `ex0`, and `ex2` on both.

## Notions

### Abstract factory

A factory is an object whose job is to create other objects. `CreatureFactory` says what every factory can do, without saying which creature comes out.

```python
class CreatureFactory(ABC):
    @abstractmethod
    def create_base(self) -> Creature:
        """Create the first form of the family."""

    @abstractmethod
    def create_evolved(self) -> Creature:
        """Create the evolved form of the family."""
```

`FlameFactory` returns `Flameling` and `Pyrodon`. `AquaFactory` returns `Aquabub` and `Torragon`. The code that uses a factory never names those four classes:

```python
def test_factory(factory: CreatureFactory) -> None:
    """Describe and attack with the base and the evolved creature."""
    print("Testing factory")
    for creature in (factory.create_base(), factory.create_evolved()):
        print(creature.describe())
        print(creature.attack())
```

A new family means one new file. This function does not change. The package helps too: `ex0/__init__.py` shows the factories and leaves the creature classes out.

### Capabilities, by multiple inheritance

Some creatures heal, others transform, most do neither. Putting `heal` in `Creature` would force every creature to have it. Instead, each capability is its own abstract class, and a creature inherits from both.

```python
class Sproutling(Creature, HealCapability):
```

A `Sproutling` is a creature, and it can heal. `isinstance` answers yes to both questions.

### Two parents, two initializers

`HealCapability` holds no data. `TransformCapability` does: it remembers if the creature is transformed. Its `__init__` must therefore run as well. `super().__init__` would only reach `Creature`, which does not pass the call on, so the class calls both parents by name:

```python
def __init__(self) -> None:
    """Initialize Shiftling, a Normal creature."""
    Creature.__init__(self, "Shiftling", "Normal")
    TransformCapability.__init__(self)
```

Without the second line, the first attack would fail, because `self.transformed` would not exist.

### A more precise return type

`HealingCreatureFactory` promises more than its parent:

```python
def create_base(self) -> Sproutling:
```

The parent says `Creature`. A child may return something more specific, since a `Sproutling` is a `Creature`. Thanks to this, `mypy` accepts `factory.create_base().heal()`.

### Strategy

A strategy is a way of doing something, kept in its own object. The tournament does not know how a creature fights. It asks the strategy.

| Strategy | Suits | What it does |
| --- | --- | --- |
| `NormalStrategy` | any creature | attack |
| `AggressiveStrategy` | a creature that transforms | transform, attack, revert |
| `DefensiveStrategy` | a creature that heals | attack, heal |

Each opponent is a pair, a factory and a strategy. Changing how a creature fights means changing the pair, not the creature.

### An exception of its own

A strategy given to the wrong creature raises `StrategyError`. A dedicated class lets the tournament catch this case alone. Any other error would still show.

```python
if not isinstance(creature, TransformCapability):
    raise StrategyError(
        f"Invalid Creature '{creature.name}' "
        "for this aggressive strategy"
    )
return [creature.transform(), creature.attack(), creature.revert()]
```

The test has a second use. After it, `mypy` knows the creature has `transform` and `revert`.

## The exercises

| Exercise | Package | Script | What it adds |
| --- | --- | --- | --- |
| `ex0` | `ex0/` | `battle.py` | Creatures and their factories |
| `ex1` | `ex1/` | `capacitor.py` | Healing and transforming |
| `ex2` | `ex2/` | `tournament.py` | Strategies, and an error that stops the tournament |

### ex0, battle

Tests each factory, then makes the two base creatures fight.

```text
$ python3 battle.py
Testing factory
Flameling is a Fire type Creature
Flameling uses Ember!
Pyrodon is a Fire/Flying type Creature
Pyrodon uses Flamethrower!

Testing factory
Aquabub is a Water type Creature
Aquabub uses Water Gun!
Torragon is a Water type Creature
Torragon uses Hydro Pump!

Testing battle
Flameling is a Fire type Creature
vs.
Aquabub is a Water type Creature
fight!
Flameling uses Ember!
Aquabub uses Water Gun!
```

### ex1, capacitor

Shows both forms of each family. The transforming creatures attack twice, before and after they change, and the attack is not the same.

```text
$ python3 capacitor.py
Testing Creature with healing capability
base:
Sproutling is a Grass type Creature
Sproutling uses Vine Whip!
Sproutling heals itself for a small amount
evolved:
Bloomelle is a Grass/Fairy type Creature
Bloomelle uses Petal Dance!
Bloomelle heals itself and others for a large amount

Testing Creature with transform capability
base:
Shiftling is a Normal type Creature
Shiftling attacks normally.
Shiftling shifts into a sharper form!
Shiftling performs a boosted strike!
Shiftling returns to normal.
evolved:
Morphagon is a Normal/Dragon type Creature
Morphagon attacks normally.
Morphagon morphs into a dragonic battle form!
Morphagon unleashes a devastating morph strike!
Morphagon stabilizes its form.
```

### ex2, tournament

Every opponent meets every other once. Three tournaments run: a normal one, one with a strategy that does not suit its creature, and one with three opponents.

```text
$ python3 tournament.py
Tournament 0 (basic)
[ (Flameling+Normal), (Healing+Defensive) ]
*** Tournament ***
2 opponents involved

* Battle *
Flameling is a Fire type Creature
vs.
Sproutling is a Grass type Creature
now fight!
Flameling uses Ember!
Sproutling uses Vine Whip!
Sproutling heals itself for a small amount

Tournament 1 (error)
[ (Flameling+Aggressive), (Healing+Defensive) ]
*** Tournament ***
2 opponents involved

* Battle *
Flameling is a Fire type Creature
vs.
Sproutling is a Grass type Creature
now fight!
Battle error, aborting tournament: Invalid Creature 'Flameling' for this aggressive strategy

Tournament 2 (multiple)
[ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]
*** Tournament ***
3 opponents involved

* Battle *
Aquabub is a Water type Creature
vs.
Sproutling is a Grass type Creature
now fight!
Aquabub uses Water Gun!
Sproutling uses Vine Whip!
Sproutling heals itself for a small amount

* Battle *
Aquabub is a Water type Creature
vs.
Shiftling is a Normal type Creature
now fight!
Aquabub uses Water Gun!
Shiftling shifts into a sharper form!
Shiftling performs a boosted strike!
Shiftling returns to normal.

* Battle *
Sproutling is a Grass type Creature
vs.
Shiftling is a Normal type Creature
now fight!
Sproutling uses Vine Whip!
Sproutling heals itself for a small amount
Shiftling shifts into a sharper form!
Shiftling performs a boosted strike!
Shiftling returns to normal.
```

In the second tournament, `Flameling` cannot transform. The strategy raises its error, the tournament prints it and stops, and the third one still runs.

## Check the code

```bash
flake8 .
mypy --strict .
```
