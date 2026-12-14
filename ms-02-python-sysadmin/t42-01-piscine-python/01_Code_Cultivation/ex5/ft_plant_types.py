#!/usr/bin/env python3


class Plant:
    """The common features of every plant: name, height and age."""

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

    def grow(self, amount: float = 1.0) -> None:
        """Increase plant height by the given amount."""
        self._height = round(self._height + amount, 1)

    def age(self, days: int = 1) -> None:
        """Increase plant age by the given number of days."""
        self._plant_age += days

    def show(self) -> None:
        """Print the standard plant information."""
        print(
            f"{self.name}: {self._height}cm, "
            f"{self._plant_age} days old"
        )


class Flower(Plant):
    """A plant with a color, that can bloom."""

    def __init__(
        self, name: str, height: float, plant_age: int, color: str
    ) -> None:
        """Initialize the plant part, then the flower's own features."""
        super().__init__(name, height, plant_age)
        self.color: str = color
        self._blooming: bool = False

    def bloom(self) -> None:
        """Make the flower bloom."""
        self._blooming = True

    def show(self) -> None:
        """Print the plant information, then the flower's."""
        super().show()
        print(f"Color: {self.color}")
        if self._blooming:
            print(f"{self.name} is blooming beautifully!")
        else:
            print(f"{self.name} has not bloomed yet")


class Tree(Plant):
    """A plant with a trunk, that can produce shade."""

    def __init__(
        self, name: str, height: float, plant_age: int,
        trunk_diameter: float
    ) -> None:
        """Initialize the plant part, then the trunk."""
        super().__init__(name, height, plant_age)
        self.trunk_diameter: float = trunk_diameter

    def produce_shade(self) -> None:
        """Print the shade the tree produces."""
        print(
            f"Tree {self.name} now produces a shade of {self._height}cm "
            f"long and {self.trunk_diameter}cm wide."
        )

    def show(self) -> None:
        """Print the plant information, then the trunk."""
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")


class Vegetable(Plant):
    """A plant with a harvest season and a growing nutritional value."""

    def __init__(
        self, name: str, height: float, plant_age: int,
        harvest_season: str
    ) -> None:
        """Initialize the plant part; nutritional value starts at 0."""
        super().__init__(name, height, plant_age)
        self.harvest_season: str = harvest_season
        self.nutritional_value: int = 0

    def age(self, days: int = 1) -> None:
        """Age the vegetable: each day adds to its nutritional value."""
        super().age(days)
        self.nutritional_value += days

    def show(self) -> None:
        """Print the plant information, then the vegetable's."""
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")


def main() -> None:
    """Create one plant of each type and make each one act."""
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose: Flower = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()
    print()

    print("=== Tree")
    oak: Tree = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print()

    print("=== Vegetable")
    tomato: Vegetable = Vegetable("Tomato", 5.0, 10, "April")
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    for _ in range(20):
        tomato.grow(2.1)
        tomato.age()
    tomato.show()


if __name__ == "__main__":
    main()
