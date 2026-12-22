#!/usr/bin/env python3
import sys
import typing


def recover(file_name: str) -> None:
    """Show a file between two separators, then close it."""
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{file_name}'")
    try:
        vault: typing.IO[str] = open(file_name, "r")
    except OSError as error:
        print(f"Error opening file '{file_name}': {error}")
        return
    try:
        content: str = vault.read()
    except (OSError, ValueError) as error:
        print(f"Error reading file '{file_name}': {error}")
        return
    finally:
        vault.close()
    print("---\n")
    print(content, end="")
    print("\n---")
    print(f"File '{file_name}' closed.")


def main() -> None:
    """Show the file named on the command line."""
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return
    recover(sys.argv[1])


if __name__ == "__main__":
    main()
