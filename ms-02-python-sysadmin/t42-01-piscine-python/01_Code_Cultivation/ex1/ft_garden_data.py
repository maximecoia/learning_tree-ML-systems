#!/usr/bin/env python3


class Plant:
    """Represent a plant with a name, height, and age."""

    name: str
    height: int
    age: int

    def show(self) -> None:
        """Print the plant information."""
        print(f"{self.name}: {self.height}cm, {self.age} days old")


def main() -> None:
    """Create three plants, set their attributes, display the registry."""
    rose: Plant = Plant()
    rose.name = "Rose"
    rose.height = 25
    rose.age = 30

    sunflower: Plant = Plant()
    sunflower.name = "Sunflower"
    sunflower.height = 80
    sunflower.age = 45

    cactus: Plant = Plant()
    cactus.name = "Cactus"
    cactus.height = 15
    cactus.age = 120

    print("=== Garden Plant Registry ===")
    rose.show()
    sunflower.show()
    cactus.show()


if __name__ == "__main__":
    main()
