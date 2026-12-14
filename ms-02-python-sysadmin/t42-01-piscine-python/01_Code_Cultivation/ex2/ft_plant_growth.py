#!/usr/bin/env python3


class Plant:
    """A plant that grows and ages day by day."""

    name: str
    height: float
    plant_age: int
    growth_rate: float

    def grow(self) -> None:
        """Increase plant height by its daily growth rate."""
        self.height = round(self.height + self.growth_rate, 1)

    def age(self) -> None:
        """Increase plant age by 1 day."""
        self.plant_age += 1

    def show(self) -> None:
        """Print current plant information."""
        print(f"{self.name}: {self.height}cm, {self.plant_age} days old")


def main() -> None:
    """Simulate one week of growth for a plant."""
    rose: Plant = Plant()
    rose.name = "Rose"
    rose.height = 25.0
    rose.plant_age = 30
    rose.growth_rate = 0.8
    starting_height: float = rose.height

    print("=== Garden Plant Growth ===")
    rose.show()
    for day in range(1, 8):
        print(f"=== Day {day} ===")
        rose.grow()
        rose.age()
        rose.show()

    growth: float = round(rose.height - starting_height, 1)
    print(f"Growth this week: {growth}cm")


if __name__ == "__main__":
    main()
