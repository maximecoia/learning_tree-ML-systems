#!/usr/bin/env python3
import math

PROMPT: str = "Enter new coordinates as floats in format 'x,y,z': "


def parse_position(text: str) -> tuple[float, float, float] | None:
    """Return the 'x,y,z' coordinates in the text, or None if invalid."""
    if text.count(",") != 2:
        print("Invalid syntax")
        return None
    values: list[float] = []
    for part in text.split(","):
        try:
            values.append(float(part))
        except ValueError as error:
            print(f"Error on parameter '{part.strip()}': {error}")
            return None
    return (values[0], values[1], values[2])


def get_player_pos() -> tuple[float, float, float]:
    """Ask for coordinates until they are valid, then return them."""
    while True:
        position: tuple[float, float, float] | None = parse_position(
            input(PROMPT)
        )
        if position is not None:
            return position


def distance(
    a: tuple[float, float, float], b: tuple[float, float, float]
) -> float:
    """Return the distance between two points in 3D space."""
    x1, y1, z1 = a
    x2, y2, z2 = b
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2)


def main() -> None:
    """Show two positions entered by the player and their distances."""
    print("=== Game Coordinate System ===")
    print()

    print("Get a first set of coordinates")
    first: tuple[float, float, float] = get_player_pos()
    print(f"Got a first tuple: {first}")
    x, y, z = first
    print(f"It includes: X={x}, Y={y}, Z={z}")
    center: tuple[float, float, float] = (0.0, 0.0, 0.0)
    print(f"Distance to center: {round(distance(center, first), 4)}")
    print()

    print("Get a second set of coordinates")
    second: tuple[float, float, float] = get_player_pos()
    gap: float = round(distance(first, second), 4)
    print(f"Distance between the 2 sets of coordinates: {gap}")


if __name__ == "__main__":
    main()
