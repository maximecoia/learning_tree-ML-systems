from abc import ABC, abstractmethod

from ex0.creature import Creature


class StrategyError(Exception):
    """The error raised when a strategy acts on a creature it does not suit."""


class BattleStrategy(ABC):
    """A way for a creature to fight, as the tournament sees it."""

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        """Check that the creature can fight this way."""

    @abstractmethod
    def act(self, creature: Creature) -> list[str]:
        """Return one line per action, and raise StrategyError if unsuited."""
