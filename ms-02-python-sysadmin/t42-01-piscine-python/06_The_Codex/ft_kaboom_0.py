#!/usr/bin/env python3
from alchemy.grimoire import light_spell_record


def main() -> None:
    """Show a light spell recorded with the grimoire package."""
    print("=== Kaboom 0 ===")
    print("Using grimoire module directly")
    spell: str = light_spell_record("Fantasy", "Earth, wind and fire")
    print(f"Testing record light spell: {spell}")


if __name__ == "__main__":
    main()
