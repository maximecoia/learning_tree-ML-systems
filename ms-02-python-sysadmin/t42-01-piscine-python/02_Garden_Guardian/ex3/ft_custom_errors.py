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


class WaterError(GardenError):
    """A garden error about watering."""

    def __init__(self, message: str = "Unknown water error") -> None:
        """Initialize the error, with a default water message."""
        GardenError.__init__(self, message)


def check_plant(plant: str, wilting: bool) -> None:
    """Raise a PlantError if the plant is wilting."""
    if wilting:
        raise PlantError(f"The {plant} plant is wilting!")


def check_tank(liters: int, needed: int) -> None:
    """Raise a WaterError if the tank holds less than needed."""
    if liters < needed:
        raise WaterError("Not enough water in the tank!")


def test_plant_error() -> None:
    """Show a PlantError caught by its own type."""
    print("Testing PlantError...")
    try:
        check_plant("tomato", True)
    except PlantError as error:
        print(f"Caught PlantError: {error}")


def test_water_error() -> None:
    """Show a WaterError caught by its own type."""
    print("Testing WaterError...")
    try:
        check_tank(10, 50)
    except WaterError as error:
        print(f"Caught WaterError: {error}")


def test_garden_errors() -> None:
    """Show GardenError catching both kinds of error."""
    print("Testing catching all garden errors...")
    try:
        check_plant("tomato", True)
    except GardenError as error:
        print(f"Caught GardenError: {error}")
    try:
        check_tank(10, 50)
    except GardenError as error:
        print(f"Caught GardenError: {error}")


def main() -> None:
    """Show the custom garden errors, one section after the other."""
    print("=== Custom Garden Errors Demo ===")
    print()

    test_plant_error()
    print()

    test_water_error()
    print()

    test_garden_errors()
    print()

    print("All custom error types work correctly!")


if __name__ == "__main__":
    main()
