#!/usr/bin/env python3
from alchemy.elements import create_air


def main() -> None:
    """Show the air element, imported by name from the alchemy file."""
    print("=== Alembic 3 ===")
    print(
        "Accessing alchemy/elements.py using "
        "'from ... import ...' structure"
    )
    print(f"Testing create_air: {create_air()}")


if __name__ == "__main__":
    main()
