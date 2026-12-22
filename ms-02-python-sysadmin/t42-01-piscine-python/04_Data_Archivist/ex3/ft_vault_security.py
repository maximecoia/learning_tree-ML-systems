#!/usr/bin/env python3


def secure_archive(
    file_name: str, action: str = "read", content: str = ""
) -> tuple[bool, str]:
    """Read or write a file, and return whether it worked with a message."""
    if action == "read":
        try:
            with open(file_name, "r") as vault:
                return (True, vault.read())
        except (OSError, ValueError) as error:
            return (False, str(error))
    if action == "write":
        try:
            with open(file_name, "w") as vault:
                vault.write(content)
        except (OSError, ValueError) as error:
            return (False, str(error))
        return (True, "Content successfully written to file")
    return (False, f"Unknown action '{action}': use 'read' or 'write'")


def main() -> None:
    """Show three reads and one write of secure_archive."""
    print("=== Cyber Archives Security ===")
    print("\nUsing 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))
    print("\nUsing 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/master.passwd"))
    print("\nUsing 'secure_archive' to read from a regular file:")
    recovered: tuple[bool, str] = secure_archive("ancient_fragment.txt")
    print(recovered)
    print("\nUsing 'secure_archive' to write previous content to a new file:")
    print(secure_archive("vault_copy.txt", "write", recovered[1]))


if __name__ == "__main__":
    main()
