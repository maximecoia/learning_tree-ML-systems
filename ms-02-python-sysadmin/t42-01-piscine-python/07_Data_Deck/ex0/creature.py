from abc import ABC, abstractmethod


class Creature(ABC):
    """A card with a name, a type and an attack of its own."""

    def __init__(self, name: str, creature_type: str) -> None:
        """Initialize the creature with its name and its type."""
        self.name: str = name
        self.creature_type: str = creature_type

    @abstractmethod
    def attack(self) -> str:
        """Return the attack of the creature as one sentence."""

    def describe(self) -> str:
        """Return "<name> is a <type> type Creature"."""
        return f"{self.name} is a {self.creature_type} type Creature"
