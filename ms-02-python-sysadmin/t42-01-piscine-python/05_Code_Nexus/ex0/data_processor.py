#!/usr/bin/env python3
from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    """The abstract interface shared by every data processor."""

    def __init__(self) -> None:
        """Initialize an empty queue, with no piece processed yet."""
        self._queue: list[tuple[int, str]] = []
        self._rank: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        """Say if this processor can ingest the data."""

    @abstractmethod
    def ingest(self, data: Any) -> None:
        """Store the data, or raise an exception when it is invalid."""

    def _store(self, items: list[str]) -> None:
        """Queue each item with its processing rank."""
        for item in items:
            self._queue.append((self._rank, item))
            self._rank += 1

    def output(self) -> tuple[int, str]:
        """Remove and return the oldest piece of data with its rank."""
        if not self._queue:
            raise IndexError("No data left on processor")
        return self._queue.pop(0)


class NumericProcessor(DataProcessor):
    """A processor for integers, floats, and lists of both."""

    @staticmethod
    def _is_number(value: Any) -> bool:
        """Say if the value is an int or a float, and not a bool."""
        return isinstance(value, (int, float)) and not isinstance(value, bool)

    def validate(self, data: Any) -> bool:
        """Say if the data is a number or a list of numbers."""
        if isinstance(data, list):
            return all(self._is_number(item) for item in data)
        return self._is_number(data)

    def ingest(self, data: int | float | list[int | float]) -> None:
        """Store the numbers, or raise an exception if they are invalid."""
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        items: list[int | float] = data if isinstance(data, list) else [data]
        self._store([str(item) for item in items])


class TextProcessor(DataProcessor):
    """A processor for strings, and lists of strings."""

    def validate(self, data: Any) -> bool:
        """Say if the data is a string or a list of strings."""
        if isinstance(data, list):
            return all(isinstance(item, str) for item in data)
        return isinstance(data, str)

    def ingest(self, data: str | list[str]) -> None:
        """Store the strings, or raise an exception if they are invalid."""
        if not self.validate(data):
            raise ValueError("Improper text data")
        self._store(data if isinstance(data, list) else [data])


class LogProcessor(DataProcessor):
    """A processor for log entries, and lists of them."""

    @staticmethod
    def _is_entry(value: Any) -> bool:
        """Say if the value is a log entry made of string pairs."""
        return isinstance(value, dict) and all(
            isinstance(key, str) and isinstance(text, str)
            for key, text in value.items()
        )

    @staticmethod
    def _format(entry: dict[str, str]) -> str:
        """Turn a log entry into one line of text."""
        if "log_level" in entry and "log_message" in entry:
            return f"{entry['log_level']}: {entry['log_message']}"
        return ", ".join(f"{key}: {text}" for key, text in entry.items())

    def validate(self, data: Any) -> bool:
        """Say if the data is a log entry or a list of log entries."""
        if isinstance(data, list):
            return all(self._is_entry(item) for item in data)
        return self._is_entry(data)

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        """Store the log entries, or raise an exception if they are invalid."""
        if not self.validate(data):
            raise ValueError("Improper log data")
        entries: list[dict[str, str]] = (
            data if isinstance(data, list) else [data]
        )
        self._store([self._format(entry) for entry in entries])


def extract(proc: DataProcessor, count: int, label: str) -> None:
    """Print the next count pieces of data taken from a processor."""
    print(f"Extracting {count} value{'s' if count > 1 else ''}...")
    for _ in range(count):
        rank, value = proc.output()
        print(f"{label} {rank}: {value}")


def main() -> None:
    """Show each processor accepting valid data and rejecting invalid."""
    print("=== Code Nexus - Data Processor ===")
    print("\nTesting Numeric Processor...")
    numeric: NumericProcessor = NumericProcessor()
    print(f"Trying to validate input '42': {numeric.validate(42)}")
    print(f"Trying to validate input 'Hello': {numeric.validate('Hello')}")
    print("Test invalid ingestion of string 'foo' without prior validation:")
    try:
        numeric.ingest("foo")  # type: ignore[arg-type]
    except ValueError as error:
        print(f"Got exception: {error}")
    numbers: list[int | float] = [1, 2, 3, 4, 5]
    print(f"Processing data: {numbers}")
    numeric.ingest(numbers)
    extract(numeric, 3, "Numeric value")

    print("\nTesting Text Processor...")
    text: TextProcessor = TextProcessor()
    print(f"Trying to validate input '42': {text.validate(42)}")
    words: list[str] = ["Hello", "Nexus", "World"]
    print(f"Processing data: {words}")
    text.ingest(words)
    extract(text, 1, "Text value")

    print("\nTesting Log Processor...")
    log: LogProcessor = LogProcessor()
    print(f"Trying to validate input 'Hello': {log.validate('Hello')}")
    entries: list[dict[str, str]] = [
        {"log_level": "NOTICE", "log_message": "Connection to server"},
        {"log_level": "ERROR", "log_message": "Unauthorized access!!"},
    ]
    print(f"Processing data: {entries}")
    log.ingest(entries)
    extract(log, 2, "Log entry")


if __name__ == "__main__":
    main()
