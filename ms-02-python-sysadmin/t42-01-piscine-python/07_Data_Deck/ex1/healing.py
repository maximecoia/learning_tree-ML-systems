from ex0.creature import Creature
from ex0.factory import CreatureFactory

from .capability import HealCapability


class Sproutling(Creature, HealCapability):
    """The base form of the healing family."""

    def __init__(self) -> None:
        """Initialize Sproutling, a Grass creature."""
        super().__init__("Sproutling", "Grass")

    def attack(self) -> str:
        """Return the attack of Sproutling."""
        return f"{self.name} uses Vine Whip!"

    def heal(self) -> str:
        """Return the healing of Sproutling."""
        return f"{self.name} heals itself for a small amount"


class Bloomelle(Creature, HealCapability):
    """The evolved form of the healing family."""

    def __init__(self) -> None:
        """Initialize Bloomelle, a Grass/Fairy creature."""
        super().__init__("Bloomelle", "Grass/Fairy")

    def attack(self) -> str:
        """Return the attack of Bloomelle."""
        return f"{self.name} uses Petal Dance!"

    def heal(self) -> str:
        """Return the healing of Bloomelle."""
        return f"{self.name} heals itself and others for a large amount"


class HealingCreatureFactory(CreatureFactory):
    """A factory that creates the two healing creatures."""

    def create_base(self) -> Sproutling:
        """Create Sproutling."""
        return Sproutling()

    def create_evolved(self) -> Bloomelle:
        """Create Bloomelle."""
        return Bloomelle()
