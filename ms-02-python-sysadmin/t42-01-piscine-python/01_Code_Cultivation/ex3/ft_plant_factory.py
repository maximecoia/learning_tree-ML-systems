#!/usr/bin/env python3


class Plant:
    """A plant created directly with its starting information."""

    def __init__(self, name: str, height: float, plant_age: int) -> None:
        """Initialize a plant with name, starting height and age."""
        self.name: str = name
        self.height: float = height
        self.plant_age: int = plant_age

    def grow(self, amount: float = 1.0) -> None:
        """Increase plant height by the given amount."""
        self.height = round(self.height + amount, 1)

    def age(self, days: int = 1) -> None:
        """Increase plant age by the given number of days."""
        self.plant_age += days

    def show(self) -> None:
        """Print current plant information."""
        print(
            f"{self.name}: {self.height}cm, "
            f"{self.plant_age} days old"
        )


def main() -> None:
    """Create five plants and display them."""
    plants: list[Plant] = [
        Plant("Rose", 25.0, 30),
        Plant("Oak", 200.0, 365),
        Plant("Cactus", 5.0, 90),
        Plant("Sunflower", 80.0, 45),
        Plant("Fern", 15.0, 120),
    ]

    print("=== Plant Factory Output ===")
    for plant in plants:
        print("Created:", end=" ")
        plant.show()


if __name__ == "__main__":
    main()
