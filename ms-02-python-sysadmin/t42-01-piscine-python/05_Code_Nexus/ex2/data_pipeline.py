#!/usr/bin/env python3
from abc import ABC, abstractmethod
from typing import Any, Protocol


class DataProcessor(ABC):
    """The abstract interface of a processor that also reports statistics."""

    name: str = "Data Processor"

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

    def stats(self) -> tuple[int, int]:
        """Return the items processed so far and the items still queued."""
        return self._rank, len(self._queue)


class NumericProcessor(DataProcessor):
    """A processor for integers, floats, and lists of both."""

    name: str = "Numeric Processor"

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

    name: str = "Text Processor"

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

    name: str = "Log Processor"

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


class ExportPlugin(Protocol):
    """An export plugin, known by its method and not by inheritance."""

    def process_output(self, data: list[tuple[int, str]]) -> None:
        """Export the pieces of data taken from a processor."""
        ...


class CSVExportPlugin:
    """An export plugin that prints the data as one CSV row."""

    @staticmethod
    def _field(value: str) -> str:
        """Quote a value if it holds a comma, a quote or a line break."""
        if any(char in value for char in ',"\r\n'):
            return '"' + value.replace('"', '""') + '"'
        return value

    def process_output(self, data: list[tuple[int, str]]) -> None:
        """Print the values as one CSV row."""
        print("CSV Output:")
        print(",".join(self._field(value) for _, value in data))


class JSONExportPlugin:
    """An export plugin that prints the data as one JSON object."""

    @staticmethod
    def _string(value: str) -> str:
        """Return the value as a quoted and escaped JSON string."""
        escaped: str = ""
        for char in value:
            if char in '"\\':
                escaped += "\\" + char
            elif char == "\n":
                escaped += "\\n"
            elif ord(char) < 0x20:
                escaped += f"\\u{ord(char):04x}"
            else:
                escaped += char
        return f'"{escaped}"'

    def process_output(self, data: list[tuple[int, str]]) -> None:
        """Print the pieces as one JSON object."""
        pairs: list[str] = [
            f"{self._string(f'item_{rank}')}: {self._string(value)}"
            for rank, value in data
        ]
        print("JSON Output:")
        print("{" + ", ".join(pairs) + "}")


class DataStream:
    """A stream that sends each element to the first processor taking it."""

    def __init__(self) -> None:
        """Initialize a stream with no registered processor."""
        self._processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        """Add a processor to the ones that receive the stream."""
        self._processors.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        """Send each element to the first processor that validates it."""
        for element in stream:
            for proc in self._processors:
                if proc.validate(element):
                    try:
                        proc.ingest(element)
                    except Exception as error:
                        print(f"DataStream error - {proc.name}: {error}")
                    break
            else:
                print(
                    "DataStream error - "
                    f"Can't process element in stream: {element}"
                )

    def print_processors_stats(self) -> None:
        """Print how many items each processor handled and still holds."""
        print("== DataStream statistics ==")
        if not self._processors:
            print("No processor found, no data")
        for proc in self._processors:
            total, remaining = proc.stats()
            print(
                f"{proc.name}: total {total} items processed, "
                f"remaining {remaining} on processor"
            )

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        """Take up to nb pieces from each processor and export them."""
        for proc in self._processors:
            batch: list[tuple[int, str]] = []
            while len(batch) < nb and proc.stats()[1] > 0:
                batch.append(proc.output())
            if batch:
                plugin.process_output(batch)


def main() -> None:
    """Show a stream exported through a CSV plugin, then a JSON one."""
    print("=== Code Nexus - Data Pipeline ===")
    print("\nInitialize Data Stream...\n")
    stream: DataStream = DataStream()
    stream.print_processors_stats()

    print("\nRegistering Processors\n")
    stream.register_processor(NumericProcessor())
    stream.register_processor(TextProcessor())
    stream.register_processor(LogProcessor())

    first: list[Any] = [
        "Hello world",
        [3.14, -1, 2.71],
        [
            {
                "log_level": "WARNING",
                "log_message": "Telnet access! Use ssh instead",
            },
            {"log_level": "INFO", "log_message": "User wil is connected"},
        ],
        42,
        ["Hi", "five"],
    ]
    print(f"Send first batch of data on stream: {first}\n")
    stream.process_stream(first)
    stream.print_processors_stats()

    print("\nSend 3 processed data from each processor to a CSV plugin:")
    stream.output_pipeline(3, CSVExportPlugin())
    print()
    stream.print_processors_stats()

    second: list[Any] = [
        21,
        ["I love AI", "LLMs are wonderful", "Stay healthy"],
        [
            {"log_level": "ERROR", "log_message": "500 server crash"},
            {
                "log_level": "NOTICE",
                "log_message": "Certificate expires in 10 days",
            },
        ],
        [32, 42, 64, 84, 128, 168],
        "World hello",
    ]
    print(f"\nSend another batch of data: {second}\n")
    stream.process_stream(second)
    stream.print_processors_stats()

    print("\nSend 5 processed data from each processor to a JSON plugin:")
    stream.output_pipeline(5, JSONExportPlugin())
    print()
    stream.print_processors_stats()


if __name__ == "__main__":
    main()
