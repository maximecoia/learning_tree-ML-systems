#!/usr/bin/env python3


class GardenError(Exception):
    """The base error of every garden problem."""

    def __init__(self, message: str = "Unknown garden error") -> None:
        """Initialize the error, with a default garden message."""
        Exception.__init__(self, message)


class PlantError(GardenError):
    """A garden error about plants."""

    def __init__(self, message: str = "Unknown plant error") -> None:
        """Initialize the error, with a default plant message."""
        GardenError.__init__(self, message)


def water_plant(plant_name: str) -> None:
    """Water the plant, or raise if its name is not capitalized."""
    if plant_name != plant_name.capitalize():
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")
    print(f"Watering {plant_name}: [OK]")


def test_watering_system() -> None:
    """Show the watering system always closing, even after an error."""
    tests: list[tuple[str, list[str]]] = [
        ("valid", ["Tomato", "Lettuce", "Carrots"]),
        ("invalid", ["Tomato", "lettuce", "Carrots"]),
    ]
    for label, plants in tests:
        print(f"Testing {label} plants...")
        print("Opening watering system")
        try:
            for plant in plants:
                water_plant(plant)
        except PlantError as error:
            print(f"Caught PlantError: {error}")
            print(".. ending tests and returning to main")
            return
        finally:
            print("Closing watering system")
        print()


def main() -> None:
    """Show the watering tests and the cleanup that always happens."""
    print("=== Garden Watering System ===")
    print()

    test_watering_system()
    print()

    print("Cleanup always happens, even with errors!")


if __name__ == "__main__":
    main()
