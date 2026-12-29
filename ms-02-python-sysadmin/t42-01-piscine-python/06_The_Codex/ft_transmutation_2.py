#!/usr/bin/env python3
import alchemy


def main() -> None:
    """Show the lead to gold recipe, taken from the alchemy package."""
    print("=== Transmutation 2 ===")
    print("Import alchemy module only")
    print(f"Testing lead to gold: {alchemy.transmutation.lead_to_gold()}")


if __name__ == "__main__":
    main()
