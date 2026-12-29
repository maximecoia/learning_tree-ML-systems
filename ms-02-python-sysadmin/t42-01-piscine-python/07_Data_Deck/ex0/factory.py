from abc import ABC, abstractmethod

from .creature import Creature


class CreatureFactory(ABC):
    """A factory that creates the two forms of one family of creatures."""

    @abstractmethod
    def create_base(self) -> Creature:
        """Create the first form of the family."""

    @abstractmethod
    def create_evolved(self) -> Creature:
        """Create the evolved form of the family."""
