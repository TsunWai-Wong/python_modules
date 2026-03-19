from typing import Any, List, Self
from abc import ABC, abstractmethod


class DataProcessor(ABC):
    """Abstract base class defining the processing interface."""

    @abstractmethod
    def process(self: Self, data: Any) -> str:
        """Process input data and return result string."""
        pass

    @abstractmethod
    def validate(self: Self, data: Any) -> bool:
        """Validate input data before processing."""
        pass

    def format_output(self: Self, result: str) -> str:
        """Default formatting (can be overridden)."""
        return f"Output: {result}"


class NumericProcessor(DataProcessor):
    """Process numeric data"""

    def process(self: Self, data: List[int]) -> str:
        """Process input data and return the sum and avarage values"""
        if not self.validate(data):
            return "Error: invalid numeric data"

        self.data: List[int] = data
        count: int = 0
        total_sum: int = 0

        for item in data:
            count += 1
            total_sum += item
        avg: float = total_sum / count
        return (f"Processed {count} numeric values, "
                f"sum={total_sum:.0f}, avg={avg:.1f}")

    def validate(self: Self, data: List[int]) -> bool:
        """
        Validate all the values are number
        Try to calculate the sum.
        If it's not a list, or contains non-numbers, it raises an error
        """
        try:
            sum(data)
            return True
        except (TypeError, ValueError):
            return False

    def format_output(self: Self, result: str) -> str:
        """format the result"""
        return (
            "Initializing Numeric Processor...\n"
            f"Processing data: {self.data}\n"
            "Validation: Numeric data verified\n"
            f"{super().format_output(result)}\n"
        )


class TextProcessor(DataProcessor):
    """Process text data"""

    def process(self: Self, data: str) -> str:
        """"""
        if not self.validate(data):
            return "Error: invalid text data."

        self.data: List[str] = data
        char_count: int = 0
        word_count: int = 0
        inside_word: bool = False

        for ch in data:
            char_count = char_count + 1

            if ch != " ":
                if inside_word is False:
                    word_count = word_count + 1
                    inside_word = True
            else:
                inside_word = False
        return f"Processed text: {char_count} characters, {word_count} words"

    def validate(self: Self, data: str) -> bool:
        """Validate the text"""
        try:
            _ = data + ""
            return True
        except TypeError:
            return False

    def format_output(self: Self, result: str) -> str:
        """Format the result"""
        return (
            "Initializing Text Processor...\n"
            f'Processing data: "{self.data}"\n'
            "Validation: Text data verified\n"
            f"{super().format_output(result)}\n"
        )


class LogProcessor(DataProcessor):
    """Process log entries"""

    def process(self: Self, data: str) -> str:
        """Split the level and message"""
        if not self.validate(data):
            return "Error: invalid log data."

        self.data: List[str] = data
        level: str = ""
        message: str = ""
        found_colon: bool = False

        for ch in data:
            if ch == ":" and found_colon is False:
                found_colon = True
            elif found_colon is False:
                level = level + ch
            else:
                message = message + ch

        if level == "ERROR":
            status: str = "[ALERT] ERROR level detected"
        elif level == "OK":
            status: str = "[INFO] INFO level detected"
        else:
            return f"Log processor error: '{level}' not valid"

        return f"{status}: {message.strip()}"

    def validate(self: Self, data: str) -> bool:
        """Validate the error message"""
        """raise an error if it is not a string"""
        try:
            _ = data + ""
            return True
        except TypeError:
            return False

    def format_output(self: Self, result: str) -> str:
        """format the result"""
        return (
            "Initializing Log Processor...\n"
            f'Processing data: "{self.data}"\n'
            "Validation: Log entry verified\n"
            f"{super().format_output(result)}\n"
        )


def stream_processor() -> None:
    """Process the straming data of 3 types"""
    print("=== CODE NEXUS - DATA PROCESSOR FOUNDATION ===\n")

    processors: List[tuple[DataProcessor, Any]] = [
        (NumericProcessor(), [1, 2, 3, 4, 5]),
        (TextProcessor(), "Hello Nexus World"),
        (LogProcessor(), "ERROR: Connection timeout"),
    ]

    for processor, data in processors:
        result: str = processor.process(data)
        print(processor.format_output(result))

    print("=== Polymorphic Processing Demo ===")
    print("Processing multiple data types through same interface...")

    processors_pol: List[tuple[DataProcessor, Any]] = [
        (NumericProcessor(), [1, 2, 3]),
        (TextProcessor(), "Hello World!"),
        (LogProcessor(), "OK: System ready"),
    ]

    i: int = 1
    for processor, data in processors_pol:
        result: str = processor.process(data)
        print(f"Result {i}: {result}")
        i += 1

    print("\nFoundation systems online. Nexus ready for advanced streams.")


if __name__ == "__main__":
    stream_processor()
