#!/usr/bin/env python3


def garden_operations(operation_number: int) -> None:
    """Run the faulty operation chosen by the number, or nothing."""
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        10 / 0
    elif operation_number == 2:
        open("/non/existent/file")
    elif operation_number == 3:
        # mypy reports this line on purpose, to test the TypeError
        "abc" + 1


def test_error_types() -> None:
    """Show each error type caught, then several caught by one except."""
    for operation in [0, 1, 2, 3, 4]:
        print(f"Testing operation {operation}...")
        try:
            garden_operations(operation)
            print("Operation completed successfully")
        except ValueError as error:
            print(f"Caught ValueError: {error}")
        except ZeroDivisionError as error:
            print(f"Caught ZeroDivisionError: {error}")
        except FileNotFoundError as error:
            print(f"Caught FileNotFoundError: {error}")
        except TypeError as error:
            print(f"Caught TypeError: {error}")
    print()
    print("Catching several types with a single except clause...")
    for operation in [1, 3]:
        try:
            garden_operations(operation)
        except (ZeroDivisionError, TypeError) as error:
            print(f"Caught {error.__class__.__name__}: {error}")


def main() -> None:
    """Show the error types caught one by one."""
    print("=== Garden Error Types Demo ===")
    test_error_types()
    print()

    print("All error types tested successfully!")


if __name__ == "__main__":
    main()
