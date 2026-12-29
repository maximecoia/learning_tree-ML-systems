from abc import ABC, abstractmethod


class HealCapability(ABC):
    """A capability that lets a creature heal."""

    @abstractmethod
    def heal(self) -> str:
        """Return the healing as one sentence."""


class TransformCapability(ABC):
    """A capability that lets a creature change form and come back."""

    def __init__(self) -> None:
        """Initialize the capability, in the normal form."""
        self.transformed: bool = False

    @abstractmethod
    def transform(self) -> str:
        """Change into the battle form and return it as one sentence."""

    @abstractmethod
    def revert(self) -> str:
        """Come back to the normal form and return it as one sentence."""
