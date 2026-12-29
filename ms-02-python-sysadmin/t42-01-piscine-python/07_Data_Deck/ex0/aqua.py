from .creature import Creature
from .factory import CreatureFactory


class Aquabub(Creature):
    """The base form of the Water family."""

    def __init__(self) -> None:
        """Initialize Aquabub, a Water creature."""
        super().__init__("Aquabub", "Water")

    def attack(self) -> str:
        """Return the attack of Aquabub."""
        return f"{self.name} uses Water Gun!"


class Torragon(Creature):
    """The evolved form of the Water family."""

    def __init__(self) -> None:
        """Initialize Torragon, a Water creature."""
        super().__init__("Torragon", "Water")

    def attack(self) -> str:
        """Return the attack of Torragon."""
        return f"{self.name} uses Hydro Pump!"


class AquaFactory(CreatureFactory):
    """A factory that creates the two Water creatures."""

    def create_base(self) -> Creature:
        """Create Aquabub."""
        return Aquabub()

    def create_evolved(self) -> Creature:
        """Create Torragon."""
        return Torragon()
