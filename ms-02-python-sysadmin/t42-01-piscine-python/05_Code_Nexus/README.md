# Module 05, Code Nexus

The sixth module of the 42 Python piscine, about abstract classes and polymorphism. The programs receive data of mixed types: numbers, texts and log entries. Each type goes to the class that knows how to handle it, and the results come out through interchangeable export plugins.

All three exercises are validated.

## How to run

No file takes an argument. From this folder:

```bash
python3 ex0/data_processor.py
python3 ex1/data_stream.py
python3 ex2/data_pipeline.py
```

Each file runs on its own. That is why `ex1` and `ex2` repeat the classes of the previous exercise instead of importing them.

## Notions

### Abstract classes

An abstract class describes what a family of classes must be able to do, without saying how. It inherits from `ABC`, and each method left to the children carries `@abstractmethod`.

```python
class DataProcessor(ABC):
    @abstractmethod
    def validate(self, data: Any) -> bool:
        """Say if this processor can ingest the data."""

    @abstractmethod
    def ingest(self, data: Any) -> None:
        """Store the data, or raise an exception when it is invalid."""
```

Python refuses to create a `DataProcessor` directly. It raises a `TypeError`. It also refuses a child class that forgets one of the two methods. The mistake shows when the object is created, not later in the middle of the program.

An abstract class can still hold ordinary methods. Here `output` is written once, and every child inherits it.

### Overriding a method

Each child writes its own version of `validate` and `ingest`. `NumericProcessor` accepts numbers, `TextProcessor` accepts strings, `LogProcessor` accepts dictionaries made of strings. All three also accept a list of what they handle.

```python
def validate(self, data: Any) -> bool:
    """Say if the data is a string or a list of strings."""
    if isinstance(data, list):
        return all(isinstance(item, str) for item in data)
    return isinstance(data, str)
```

`isinstance` asks if a value is of a given type. `all` is true when every item passes the test.

Numbers need one more check. In Python `True` counts as an `int`, so `bool` is excluded by name:

```python
return isinstance(value, (int, float)) and not isinstance(value, bool)
```

### First in, first out

Each processor keeps its data in a list of `(rank, text)` pairs. The rank counts the items since the start and never goes back. `output` removes the oldest pair and returns it.

```python
def output(self) -> tuple[int, str]:
    """Remove and return the oldest piece of data with its rank."""
    if not self._queue:
        raise IndexError("No data left on processor")
    return self._queue.pop(0)
```

The leading underscore of `_queue` and `_rank` marks them as internal. Code outside the class goes through the methods.

### Polymorphism

Polymorphism means calling the same method on different objects, each answering in its own way. The stream below never asks which processor it holds. It only knows that each one has `validate` and `ingest`.

```python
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
```

Adding a new type of data means writing one new class and registering it. This loop does not change.

The `else` belongs to the inner `for`, not to the `if`. It runs only when the loop ends without a `break`, so when no processor took the element.

### Protocols, or duck typing with types

A `Protocol` also describes what an object must be able to do. The difference is that nobody has to inherit from it.

```python
class ExportPlugin(Protocol):
    """An export plugin, known by its method and not by inheritance."""

    def process_output(self, data: list[tuple[int, str]]) -> None:
        """Export the pieces of data taken from a processor."""
        ...
```

`CSVExportPlugin` and `JSONExportPlugin` never mention `ExportPlugin`. They have a `process_output` method with the right types, and that is enough. This is duck typing: what matters is what the object can do. `mypy` checks the match before the program runs.

| | Abstract class | Protocol |
| --- | --- | --- |
| The child must inherit from it | yes | no |
| A missing method is found | when the object is created | when `mypy` runs |
| Can share code with its children | yes | not its purpose |

### Escaping

A CSV row separates its values with commas. A value that holds a comma would look like two values, so it goes between quotes, and each quote inside is doubled.

```python
if any(char in value for char in ',"\r\n'):
    return '"' + value.replace('"', '""') + '"'
return value
```

JSON has the same problem with quotes, backslashes and line breaks. It escapes them with a backslash, so a line break becomes `\n`. The class does this by hand, without the `json` module.

## The exercises

| Exercise | File | What it adds |
| --- | --- | --- |
| `ex0` | `data_processor.py` | An abstract class and three children |
| `ex1` | `data_stream.py` | A stream that picks the right processor |
| `ex2` | `data_pipeline.py` | Export plugins described by a protocol |

### ex0, data_processor

Tests each processor alone: valid data, invalid data, then a few items taken back out.

```text
$ python3 ex0/data_processor.py
=== Code Nexus - Data Processor ===

Testing Numeric Processor...
Trying to validate input '42': True
Trying to validate input 'Hello': False
Test invalid ingestion of string 'foo' without prior validation:
Got exception: Improper numeric data
Processing data: [1, 2, 3, 4, 5]
Extracting 3 values...
Numeric value 0: 1
Numeric value 1: 2
Numeric value 2: 3

Testing Text Processor...
Trying to validate input '42': False
Processing data: ['Hello', 'Nexus', 'World']
Extracting 1 value...
Text value 0: Hello

Testing Log Processor...
Trying to validate input 'Hello': False
Processing data: [{'log_level': 'NOTICE', 'log_message': 'Connection to server'}, {'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'}]
Extracting 2 values...
Log entry 0: NOTICE: Connection to server
Log entry 1: ERROR: Unauthorized access!!
```

`'foo'` is sent without calling `validate` first. `ingest` checks again by itself and raises a `ValueError`, which the program catches.

### ex1, data_stream

Adds `DataStream`, which receives a mixed list and gives each element to the first processor that accepts it. The same list is sent twice: first with only the numeric processor registered, then with all three.

```text
$ python3 ex1/data_stream.py
=== Code Nexus - Data Stream ===

Initialize Data Stream...
== DataStream statistics ==
No processor found, no data

Registering Numeric Processor

Send first batch of data on stream: ['Hello world', [3.14, -1, 2.71], [{'log_level': 'WARNING', 'log_message': 'Telnet access! Use ssh instead'}, {'log_level': 'INFO', 'log_message': 'User wil is connected'}], 42, ['Hi', 'five']]
DataStream error - Can't process element in stream: Hello world
DataStream error - Can't process element in stream: [{'log_level': 'WARNING', 'log_message': 'Telnet access! Use ssh instead'}, {'log_level': 'INFO', 'log_message': 'User wil is connected'}]
DataStream error - Can't process element in stream: ['Hi', 'five']
== DataStream statistics ==
Numeric Processor: total 4 items processed, remaining 4 on processor

Registering other data processors
Send the same batch again
== DataStream statistics ==
Numeric Processor: total 8 items processed, remaining 8 on processor
Text Processor: total 3 items processed, remaining 3 on processor
Log Processor: total 2 items processed, remaining 2 on processor

Consume some elements from the data processors: Numeric 3, Text 2, Log 1
== DataStream statistics ==
Numeric Processor: total 8 items processed, remaining 5 on processor
Text Processor: total 3 items processed, remaining 1 on processor
Log Processor: total 2 items processed, remaining 1 on processor
```

The first time, three elements find no processor and each prints an error. The second time, every element finds one. The numeric processor reaches a total of 8 because it received its four numbers twice. At the end, `total` stays the same and `remaining` goes down.

### ex2, data_pipeline

Adds `output_pipeline`, which takes up to a given number of items from each processor and hands them to an export plugin. The program uses a CSV plugin, then a JSON one.

```text
$ python3 ex2/data_pipeline.py
=== Code Nexus - Data Pipeline ===

Initialize Data Stream...

== DataStream statistics ==
No processor found, no data

Registering Processors

Send first batch of data on stream: ['Hello world', [3.14, -1, 2.71], [{'log_level': 'WARNING', 'log_message': 'Telnet access! Use ssh instead'}, {'log_level': 'INFO', 'log_message': 'User wil is connected'}], 42, ['Hi', 'five']]

== DataStream statistics ==
Numeric Processor: total 4 items processed, remaining 4 on processor
Text Processor: total 3 items processed, remaining 3 on processor
Log Processor: total 2 items processed, remaining 2 on processor

Send 3 processed data from each processor to a CSV plugin:
CSV Output:
3.14,-1,2.71
CSV Output:
Hello world,Hi,five
CSV Output:
WARNING: Telnet access! Use ssh instead,INFO: User wil is connected

== DataStream statistics ==
Numeric Processor: total 4 items processed, remaining 1 on processor
Text Processor: total 3 items processed, remaining 0 on processor
Log Processor: total 2 items processed, remaining 0 on processor

Send another batch of data: [21, ['I love AI', 'LLMs are wonderful', 'Stay healthy'], [{'log_level': 'ERROR', 'log_message': '500 server crash'}, {'log_level': 'NOTICE', 'log_message': 'Certificate expires in 10 days'}], [32, 42, 64, 84, 128, 168], 'World hello']

== DataStream statistics ==
Numeric Processor: total 11 items processed, remaining 8 on processor
Text Processor: total 7 items processed, remaining 4 on processor
Log Processor: total 4 items processed, remaining 2 on processor

Send 5 processed data from each processor to a JSON plugin:
JSON Output:
{"item_3": "42", "item_4": "21", "item_5": "32", "item_6": "42", "item_7": "64"}
JSON Output:
{"item_3": "I love AI", "item_4": "LLMs are wonderful", "item_5": "Stay healthy", "item_6": "World hello"}
JSON Output:
{"item_2": "ERROR: 500 server crash", "item_3": "NOTICE: Certificate expires in 10 days"}

== DataStream statistics ==
Numeric Processor: total 11 items processed, remaining 3 on processor
Text Processor: total 7 items processed, remaining 0 on processor
Log Processor: total 4 items processed, remaining 0 on processor
```

The JSON keys use the rank of each item. The first numeric key is `item_3`, because items 0 to 2 already left through the CSV plugin. A processor with fewer items than asked gives what it has.

## Check the code

```bash
flake8 .
mypy --strict ex*/*.py
```
