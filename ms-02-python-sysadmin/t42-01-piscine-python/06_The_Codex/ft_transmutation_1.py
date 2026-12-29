#!/usr/bin/env python3
import alchemy.transmutation


def main() -> None:
    """Show the lead to gold recipe, taken from the transmutation package."""
    print("=== Transmutation 1 ===")
    print("Import transmutation module directly")
    print(f"Testing lead to gold: {alchemy.transmutation.lead_to_gold()}")


if __name__ == "__main__":
    main()
