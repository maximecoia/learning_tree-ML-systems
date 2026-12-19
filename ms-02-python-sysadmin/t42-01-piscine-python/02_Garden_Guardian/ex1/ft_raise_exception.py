#!/usr/bin/env python3


def input_temperature(temp_str: str) -> int:
    """Return the temperature, or raise if plants cannot take it."""
    temperature: int = int(temp_str)
    if temperature > 40:
        raise ValueError(f"{temperature}°C is too hot for plants (max 40°C)")
    if temperature < 0:
        raise ValueError(f"{temperature}°C is too cold for plants (min 0°C)")
    return temperature


def test_temperature() -> None:
    """Show valid and invalid inputs, and keep running after each error."""
    for data in ["25", "abc", "100", "-50"]:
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
    """Show the temperature checker accepting and rejecting inputs."""
    print("=== Garden Temperature Checker ===")
    test_temperature()


if __name__ == "__main__":
    main()
