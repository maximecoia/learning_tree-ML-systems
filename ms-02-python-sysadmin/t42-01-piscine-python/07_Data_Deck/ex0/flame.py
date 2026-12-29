from .creature import Creature
from .factory import CreatureFactory


class Flameling(Creature):
    """The base form of the Fire family."""

    def __init__(self) -> None:
        """Initialize Flameling, a Fire creature."""
        super().__init__("Flameling", "Fire")

    def attack(self) -> str:
        """Return the attack of Flameling."""
        return f"{self.name} uses Ember!"


class Pyrodon(Creature):
    """The evolved form of the Fire family."""

    def __init__(self) -> None:
        """Initialize Pyrodon, a Fire/Flying creature."""
        super().__init__("Pyrodon", "Fire/Flying")

    def attack(self) -> str:
        """Return the attack of Pyrodon."""
        return f"{self.name} uses Flamethrower!"


class FlameFactory(CreatureFactory):
    """A factory that creates the two Fire creatures."""

    def create_base(self) -> Creature:
        """Create Flameling."""
        return Flameling()

    def create_evolved(self) -> Creature:
        """Create Pyrodon."""
        return Pyrodon()
