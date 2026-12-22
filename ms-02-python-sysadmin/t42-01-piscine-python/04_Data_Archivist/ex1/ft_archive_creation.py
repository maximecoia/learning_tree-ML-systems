#!/usr/bin/env python3
import sys
import typing


def recover(file_name: str) -> str | None:
    """Show a file and return its content, or None if it cannot be read."""
    print(f"Accessing file '{file_name}'")
    try:
        vault: typing.IO[str] = open(file_name, "r")
    except OSError as error:
        print(f"Error opening file '{file_name}': {error}")
        return None
    try:
        content: str = vault.read()
    except (OSError, ValueError) as error:
        print(f"Error reading file '{file_name}': {error}")
        return None
    finally:
        vault.close()
    print("---\n")
    print(content, end="")
    print("\n---")
    print(f"File '{file_name}' closed.")
    return content


def transform(content: str) -> str:
    """Add the archive mark '#' at the end of every line."""
    lines: list[str] = content.split("\n")
    tail: str = lines.pop()
    marked: str = "".join(line + "#\n" for line in lines)
    if tail:
        marked += tail + "#"
    return marked


def save(file_name: str, content: str) -> None:
    """Write the content to a file, replacing the file if it exists."""
    print(f"Saving data to '{file_name}'")
    try:
        archive: typing.IO[str] = open(file_name, "w")
    except OSError as error:
        print(f"Error opening file '{file_name}': {error}")
        print("Data not saved.")
        return
    try:
        archive.write(content)
    except OSError as error:
        print(f"Error writing file '{file_name}': {error}")
        print("Data not saved.")
        return
    finally:
        archive.close()
    print(f"Data saved in file '{file_name}'.")


def main() -> None:
    """Show a file, mark it, and offer to save the marked copy."""
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    content: str | None = recover(sys.argv[1])
    if content is None:
        return
    marked: str = transform(content)
    print("\nTransform data:")
    print("---\n")
    print(marked, end="")
    print("\n---")
    name: str = input("Enter new file name (or empty): ")
    if name == "":
        print("Not saving data.")
        return
    save(name, marked)


if __name__ == "__main__":
    main()
