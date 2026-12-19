#!/usr/bin/env python3


def input_temperature(temp_str: str) -> int:
    """Return the temperature read from a text."""
    return int(temp_str)


def test_temperature() -> None:
    """Show a valid and an invalid input, and keep running after the error."""
    for data in ["25", "abc"]:
        print()
        print(f"Input data is '{data}'")
        try:
            temperature: int = input_temperature(data)
            print(f"Temperature is now {temperature}°C")
        except ValueError as error:
            print(f"Caught input_temperature error: {error}")
    print()
    print("All tests completed - program didn't crash!")


def main() -> None:
    """Show the garden temperature tests."""
    print("=== Garden Temperature ===")
    test_temperature()


if __name__ == "__main__":
    main()
