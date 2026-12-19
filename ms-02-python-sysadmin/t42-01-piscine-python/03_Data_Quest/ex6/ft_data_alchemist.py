#!/usr/bin/env python3
import random


def main() -> None:
    """Show player names and scores built with comprehensions."""
    print("=== Game Data Alchemist ===")
    print()

    players: list[str] = [
        "Alice", "bob", "Charlie", "dylan", "Emma", "Gregory", "john",
        "kevin", "Liam"
    ]
    print(f"Initial list of players: {players}")
    capitalized: list[str] = [name.capitalize() for name in players]
    print(f"New list with all names capitalized: {capitalized}")
    only_capitalized: list[str] = [
        name for name in players if name == name.capitalize()
    ]
    print(f"New list of capitalized names only: {only_capitalized}")
    print()

    scores: dict[str, int] = {
        name: random.randint(0, 1000) for name in capitalized
    }
    print(f"Score dict: {scores}")
    average: float = sum([scores[name] for name in scores]) / len(scores)
    print(f"Score average is {round(average, 2)}")
    high: dict[str, int] = {
        name: scores[name] for name in scores if scores[name] > average
    }
    print(f"High scores: {high}")


if __name__ == "__main__":
    main()
