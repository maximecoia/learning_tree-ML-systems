#!/usr/bin/env python3


class Plant:
    """A plant that keeps statistics about the calls made on it."""

    class _Stats:
        """The number of grow(), age() and show() calls of one plant."""

        def __init__(self) -> None:
            """Start every counter at 0."""
            self._grow_calls: int = 0
            self._age_calls: int = 0
            self._show_calls: int = 0

        def count_grow(self) -> None:
            """Count one grow() call."""
            self._grow_calls += 1

        def count_age(self) -> None:
            """Count one age() call."""
            self._age_calls += 1

        def count_show(self) -> None:
            """Count one show() call."""
            self._show_calls += 1

        def display(self) -> None:
            """Print the three counters."""
            print(
                f"Stats: {self._grow_calls} grow, {self._age_calls} age, "
                f"{self._show_calls} show"
            )

    def __init__(self, name: str, height: float, plant_age: int) -> None:
        """Initialize a plant and its statistics; negatives become 0."""
        self.name: str = name
        self._height: float = 0.0
        self._plant_age: int = 0
        self.set_height(height)
        self.set_age(plant_age)
        self._stats: Plant._Stats = Plant._Stats()

    @staticmethod
    def is_older_than_year(days: int) -> bool:
        """Say if an age in days is more than a year."""
        return days > 365

    @classmethod
    def anonymous(cls) -> "Plant":
        """Create a plant before its information is known."""
        return cls("Unknown plant", 0.0, 0)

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
        self._stats.count_grow()
        self._height = round(self._height + amount, 1)

    def age(self, days: int = 1) -> None:
        """Increase plant age by the given number of days."""
        self._stats.count_age()
        self._plant_age += days

    def show(self) -> None:
        """Print the standard plant information."""
        self._stats.count_show()
        print(
            f"{self.name}: {self._height}cm, "
            f"{self._plant_age} days old"
        )

    def display_stats(self) -> None:
        """Print the plant statistics."""
        self._stats.display()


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


class Seed(Flower):
    """A flower that holds its seeds once it has bloomed."""

    def __init__(
        self, name: str, height: float, plant_age: int, color: str,
        seeds: int
    ) -> None:
        """Initialize the flower; it has no seeds before blooming."""
        super().__init__(name, height, plant_age, color)
        self._seeds_after_bloom: int = seeds
        self.seeds: int = 0

    def bloom(self) -> None:
        """Bloom, and hold the seeds."""
        super().bloom()
        self.seeds = self._seeds_after_bloom

    def show(self) -> None:
        """Print the flower information, then the seeds."""
        super().show()
        print(f"Seeds: {self.seeds}")


class Tree(Plant):
    """A plant with a trunk, that also counts the shade it produces."""

    def __init__(
        self, name: str, height: float, plant_age: int,
        trunk_diameter: float
    ) -> None:
        """Initialize the plant part, then the trunk and its counter."""
        super().__init__(name, height, plant_age)
        self.trunk_diameter: float = trunk_diameter
        self._shade_calls: int = 0

    def produce_shade(self) -> None:
        """Print the shade the tree produces, and count it."""
        self._shade_calls += 1
        print(
            f"Tree {self.name} now produces a shade of {self._height}cm "
            f"long and {self.trunk_diameter}cm wide."
        )

    def show(self) -> None:
        """Print the plant information, then the trunk."""
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")

    def display_stats(self) -> None:
        """Print the plant statistics, then the shade counter."""
        super().display_stats()
        print(f"{self._shade_calls} shade")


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


def display_statistics(plant: Plant) -> None:
    """Print the statistics of any kind of plant."""
    print(f"[statistics for {plant.name}]")
    plant.display_stats()


def main() -> None:
    """Show the statistics of each kind of plant."""
    print("=== Garden statistics ===")
    print("=== Check year-old")
    for days in [30, 400]:
        print(
            f"Is {days} days more than a year? -> "
            f"{Plant.is_older_than_year(days)}"
        )
    print()

    print("=== Flower")
    rose: Flower = Flower("Rose", 15.0, 10, "red")
    rose.show()
    display_statistics(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow(8.0)
    rose.bloom()
    rose.show()
    display_statistics(rose)
    print()

    print("=== Tree")
    oak: Tree = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    display_statistics(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    display_statistics(oak)
    print()

    print("=== Seed")
    sunflower: Seed = Seed("Sunflower", 80.0, 45, "yellow", 42)
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow(30.0)
    sunflower.age(20)
    sunflower.bloom()
    sunflower.show()
    display_statistics(sunflower)
    print()

    print("=== Anonymous")
    unknown: Plant = Plant.anonymous()
    unknown.show()
    display_statistics(unknown)


if __name__ == "__main__":
    main()
