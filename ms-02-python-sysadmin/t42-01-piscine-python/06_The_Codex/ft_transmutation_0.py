#!/usr/bin/env python3
import alchemy.transmutation.recipes


def main() -> None:
    """Show the lead to gold recipe, taken from its own file."""
    print("=== Transmutation 0 ===")
    print("Using file alchemy/transmutation/recipes.py directly")
    gold: str = alchemy.transmutation.recipes.lead_to_gold()
    print(f"Testing lead to gold: {gold}")


if __name__ == "__main__":
    main()
