#!/usr/bin/env python3
import alchemy


def main() -> None:
    """Show the strength potion and the heal alias of the alchemy package."""
    print("=== Distillation 1 ===")
    print("Using: 'import alchemy' structure to access potions")
    print(f"Testing strength_potion: {alchemy.strength_potion()}")
    print(f"Testing heal alias: {alchemy.heal()}")


if __name__ == "__main__":
    main()
