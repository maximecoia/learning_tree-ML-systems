#!/usr/bin/env python3
import alchemy.elements


def main() -> None:
    """Show the earth element, reached with a dotted 'import ...'."""
    print("=== Alembic 2 ===")
    print("Accessing alchemy/elements.py using 'import ...' structure")
    print(f"Testing create_earth: {alchemy.elements.create_earth()}")


if __name__ == "__main__":
    main()
