from ex0.creature import Creature
from ex1.capability import HealCapability, TransformCapability

from .strategy import BattleStrategy, StrategyError


class NormalStrategy(BattleStrategy):
    """A plain attack, suited to any creature."""

    def is_valid(self, creature: Creature) -> bool:
        """Check that the object is a creature."""
        return isinstance(creature, Creature)

    def act(self, creature: Creature) -> list[str]:
        """Return the plain attack of the creature."""
        if not self.is_valid(creature):
            raise StrategyError(
                f"Invalid Creature '{creature.name}' for this normal strategy"
            )
        return [creature.attack()]


class AggressiveStrategy(BattleStrategy):
    """A strategy for transforming creatures: transform, attack, revert."""

    def is_valid(self, creature: Creature) -> bool:
        """Check that the creature can transform."""
        return isinstance(creature, TransformCapability)

    def act(self, creature: Creature) -> list[str]:
        """Return the transform, the attack and the revert."""
        if not isinstance(creature, TransformCapability):
            raise StrategyError(
                f"Invalid Creature '{creature.name}' "
                "for this aggressive strategy"
            )
        return [creature.transform(), creature.attack(), creature.revert()]


class DefensiveStrategy(BattleStrategy):
    """A strategy for healing creatures: attack, then heal."""

    def is_valid(self, creature: Creature) -> bool:
        """Check that the creature can heal."""
        return isinstance(creature, HealCapability)

    def act(self, creature: Creature) -> list[str]:
        """Return the attack and the healing."""
        if not isinstance(creature, HealCapability):
            raise StrategyError(
                f"Invalid Creature '{creature.name}' "
                "for this defensive strategy"
            )
        return [creature.attack(), creature.heal()]
