from ex0.creature import Creature
from ex0.factory import CreatureFactory

from .capability import TransformCapability


class Shiftling(Creature, TransformCapability):
    """The base form of the transforming family."""

    def __init__(self) -> None:
        """Initialize Shiftling, a Normal creature."""
        Creature.__init__(self, "Shiftling", "Normal")
        TransformCapability.__init__(self)

    def attack(self) -> str:
        """Return a boosted attack when transformed, else a normal one."""
        if self.transformed:
            return f"{self.name} performs a boosted strike!"
        return f"{self.name} attacks normally."

    def transform(self) -> str:
        """Shift into a sharper form and return the action."""
        self.transformed = True
        return f"{self.name} shifts into a sharper form!"

    def revert(self) -> str:
        """Go back to the normal form and return the action."""
        self.transformed = False
        return f"{self.name} returns to normal."


class Morphagon(Creature, TransformCapability):
    """The evolved form of the transforming family."""

    def __init__(self) -> None:
        """Initialize Morphagon, a Normal/Dragon creature."""
        Creature.__init__(self, "Morphagon", "Normal/Dragon")
        TransformCapability.__init__(self)

    def attack(self) -> str:
        """Return a morph strike when transformed, else a normal one."""
        if self.transformed:
            return f"{self.name} unleashes a devastating morph strike!"
        return f"{self.name} attacks normally."

    def transform(self) -> str:
        """Morph into a dragonic battle form and return the action."""
        self.transformed = True
        return f"{self.name} morphs into a dragonic battle form!"

    def revert(self) -> str:
        """Stabilize back to the normal form and return the action."""
        self.transformed = False
        return f"{self.name} stabilizes its form."


class TransformCreatureFactory(CreatureFactory):
    """A factory that creates the two transforming creatures."""

    def create_base(self) -> Shiftling:
        """Create Shiftling."""
        return Shiftling()

    def create_evolved(self) -> Morphagon:
        """Create Morphagon."""
        return Morphagon()
