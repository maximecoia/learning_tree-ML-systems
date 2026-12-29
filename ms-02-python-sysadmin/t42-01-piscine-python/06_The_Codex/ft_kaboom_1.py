#!/usr/bin/env python3


def main() -> None:
    """Show that importing the dark spellbook explodes."""
    print("=== Kaboom 1 ===")
    print("Access to alchemy/grimoire/dark_spellbook.py directly")
    print(
        "Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION",
        flush=True
    )
    from alchemy.grimoire.dark_spellbook import dark_spell_record
    print(f"Testing record dark spell: {dark_spell_record('Hex', 'bats')}")


if __name__ == "__main__":
    main()
