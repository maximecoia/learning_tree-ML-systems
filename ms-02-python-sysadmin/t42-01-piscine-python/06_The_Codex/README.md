# Module 06, The Codex

The seventh module of the 42 Python piscine, about imports, packages and circular dependencies. The programs themselves are short. What matters is where each function lives, and how a script reaches it.

All four parts are validated.

## How to run

No file takes an argument. From this folder:

```bash
python3 ft_alembic_0.py
```

The other scripts run the same way. Two of them end with a traceback on purpose: `ft_alembic_4.py` and `ft_kaboom_1.py`.

## The files

```text
06_The_Codex/
    elements.py              fire and water
    ft_*.py                  the scripts to run
    alchemy/                 a package
        __init__.py          what the package shows to the outside
        elements.py          earth and air
        potions.py
        transmutation/       a package inside the package
            __init__.py
            recipes.py
        grimoire/            light and dark spells
            __init__.py
            light_spellbook.py
            light_validator.py
            dark_spellbook.py
            dark_validator.py
```

Two files are named `elements.py`. They hold different functions, and the way they are imported decides which one answers.

## Notions

### Modules and packages

A module is one Python file. A package is a folder of modules with an `__init__.py` file. Python runs `__init__.py` the first time something imports the package.

### Four ways to import

| Form | What the script then writes |
| --- | --- |
| `import elements` | `elements.create_fire()` |
| `from elements import create_water` | `create_water()` |
| `import alchemy.elements` | `alchemy.elements.create_earth()` |
| `from alchemy.elements import create_air` | `create_air()` |

The first and third forms keep the origin of the function visible at each call. The other two are shorter, but the reader has to look at the top of the file to know where the name comes from.

### `__init__.py`, the front door of a package

`alchemy/__init__.py` chooses what the package shows:

```python
from .elements import create_air
from .potions import healing_potion, strength_potion
from .potions import healing_potion as heal
from . import transmutation
```

After `import alchemy`, the name `alchemy.create_air` exists. `alchemy.create_earth` does not, because this file never imports it. The function is still there, one level down, in `alchemy.elements`.

The third line gives a second name to the same function. `alchemy.heal` and `alchemy.healing_potion` are one object with two names.

`__all__` lists the public names. It tells a reader, and tools such as `flake8`, that these imports are there for others to use.

### Absolute and relative imports

An absolute import starts from the top: `from elements import create_fire`. A relative import starts from the current package, and each dot goes up one level.

`recipes.py` uses both kinds:

```python
from alchemy.potions import strength_potion
from elements import create_fire

from ..elements import create_air
```

`elements` is the file next to the scripts, because Python looks first in the folder of the script it runs. `..elements` is the one in `alchemy`, one level above `transmutation`. Same name, two files, no confusion.

### Circular imports

A circular import happens when file A needs file B, and B needs A. The grimoire holds both versions: one that breaks, one that works.

The dark pair breaks. Each file imports the other at the top:

```python
# dark_spellbook.py
from .dark_validator import validate_ingredients

# dark_validator.py
from .dark_spellbook import dark_spell_allowed_ingredients
```

Python starts `dark_spellbook`, stops at its first line to load `dark_validator`, and that file asks `dark_spellbook` for a function it has not defined yet. The import fails.

The light pair works. The validator imports inside the function:

```python
def validate_ingredients(ingredients: str) -> str:
    """Mark the ingredients of a light spell as VALID or INVALID."""
    from .light_spellbook import light_spell_allowed_ingredients
```

This line runs when the function is called, not when the file is loaded. By then both files are complete.

A late import is one way out. The other is to move what both files need into a third one, so that the circle disappears.

## The exercises

| Part | Files | What it shows |
| --- | --- | --- |
| Alembic | `ft_alembic_0.py` to `ft_alembic_5.py` | The import forms, and a name the package hides |
| Distillation | `ft_distillation_0.py`, `ft_distillation_1.py` | A module that imports from two places, and an alias |
| Transmutation | `ft_transmutation_0.py` to `ft_transmutation_2.py` | A package inside a package |
| Kaboom | `ft_kaboom_0.py`, `ft_kaboom_1.py` | A circular import, avoided then triggered |

### Alembic

Scripts 0 and 1 reach the `elements.py` next to them. Scripts 2 and 3 reach the one inside `alchemy`. Script 5 imports straight from the package.

```text
$ python3 ft_alembic_2.py
=== Alembic 2 ===
Accessing alchemy/elements.py using 'import ...' structure
Testing create_earth: Earth element created
```

Script 4 calls a function the package does not show, and stops there:

```text
$ python3 ft_alembic_4.py
=== Alembic 4 ===
Accessing the alchemy module using 'import alchemy'
Testing create_air: Air element created
Now show that not all functions can be reached
This will raise an exception!
Testing the hidden create_earth: Traceback (most recent call last):
  File "ft_alembic_4.py", line 17, in <module>
    main()
    ~~~~^^
  File "ft_alembic_4.py", line 13, in main
    print(f"{alchemy.create_earth()}")  # type: ignore[attr-defined]
             ^^^^^^^^^^^^^^^^^^^^
AttributeError: module 'alchemy' has no attribute 'create_earth'. Did you mean '.create_air' instead of '.create_earth'?
```

### Distillation

`potions.py` brews with four elements: fire and water come from the root file, earth and air from the package.

```text
$ python3 ft_distillation_1.py
=== Distillation 1 ===
Using: 'import alchemy' structure to access potions
Testing strength_potion: Strength potion brewed with 'Fire element created' and 'Water element created'
Testing heal alias: Healing potion brewed with 'Earth element created' and 'Air element created'
```

### Transmutation

The three scripts print the same recipe. Only the path to it gets shorter: through the file, through the `transmutation` package, then through `alchemy` alone.

```text
$ python3 ft_transmutation_2.py
=== Transmutation 2 ===
Import alchemy module only
Testing lead to gold: Recipe transmuting Lead to Gold: brew 'Air element created' and 'Strength potion brewed with 'Fire element created' and 'Water element created'' mixed with 'Fire element created'
```

### Kaboom

Script 0 records a light spell. An ingredient text is valid as soon as it names one allowed element.

```text
$ python3 ft_kaboom_0.py
=== Kaboom 0 ===
Using grimoire module directly
Testing record light spell: Spell recorded: Fantasy (Earth, wind and fire - VALID)
```

Script 1 imports the dark spellbook and triggers the circular import:

```text
$ python3 ft_kaboom_1.py
=== Kaboom 1 ===
Access to alchemy/grimoire/dark_spellbook.py directly
Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION
Traceback (most recent call last):
  File "ft_kaboom_1.py", line 17, in <module>
    main()
    ~~~~^^
  File "ft_kaboom_1.py", line 12, in main
    from alchemy.grimoire.dark_spellbook import dark_spell_record
  File "alchemy/grimoire/dark_spellbook.py", line 1, in <module>
    from .dark_validator import validate_ingredients
  File "alchemy/grimoire/dark_validator.py", line 1, in <module>
    from .dark_spellbook import dark_spell_allowed_ingredients
ImportError: cannot import name 'dark_spell_allowed_ingredients' from partially initialized module 'alchemy.grimoire.dark_spellbook' (most likely due to a circular import) (alchemy/grimoire/dark_spellbook.py)
```

The last line of the message names the cause: the module is only partially initialized.

## Check the code

```bash
flake8 .
mypy --strict .
```
