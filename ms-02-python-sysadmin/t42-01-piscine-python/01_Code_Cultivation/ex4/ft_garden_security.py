#!/usr/bin/env python3


class Plant:
    """A plant whose height and age are protected from invalid values."""

    def __init__(self, name: str, height: float, plant_age: int) -> None:
        """Initialize a plant, using 0 for any negative starting value."""
        self.name: str = name
        self._height: float = 0.0
        self._plant_age: int = 0
        self.set_height(height)
        self.set_age(plant_age)

    def get_height(self) -> float:
        """Return the plant height."""
        return self._height

    def get_age(self) -> int:
        """Return the plant age."""
        return self._plant_age

    def set_height(self, height: float) -> bool:
        """Set the height if it is not negative, and say if it was set."""
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            return False
        self._height = height
        return True

    def set_age(self, plant_age: int) -> bool:
        """Set the age if it is not negative, and say if it was set."""
        if plant_age < 0:
            print(f"{self.name}: Error, age can't be negative")
            return False
        self._plant_age = plant_age
        return True

    def show(self) -> None:
        """Print current plant information."""
        print(f"{self.name}: {self._height}cm, " f"{self._plant_age} days old")


def main() -> None:
    """Show valid updates accepted and invalid ones rejected."""
    print("=== Garden Security System ===")
    rose: Plant = Plant("Rose", 15.0, 10)
    print("Plant created:", end=" ")
    rose.show()
    print()

    if rose.set_height(25.0):
        print(f"Height updated: {round(rose.get_height())}cm")
    if rose.set_age(30):
        print(f"Age updated: {rose.get_age()} days")
    print()

    if not rose.set_height(-5):
        print("Height update rejected")
    if not rose.set_age(-3):
        print("Age update rejected")
    print()

    print("Current state:", end=" ")
    rose.show()


if __name__ == "__main__":
    main()
