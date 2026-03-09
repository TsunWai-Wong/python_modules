from typing import Any
from abc import ABC, abstractmethod


class DataProcessor(ABC):
    """Abstract base class defining the processing interface."""

    @abstractmethod
    def process(self, data: Any) -> str:
        """Process input data and return result string."""
        pass

    @abstractmethod
    def validate(self, data: Any) -> bool:
        """Validate input data before processing."""
        pass

    def format_output(self, result: str) -> str:
        """Default formatting (can be overridden)."""
        return f"Output: {result}"


class NumericProcessor(DataProcessor):
    """Process numeric data."""

    def process(self, data: Any) -> str:
        """Process input data and return result string."""
        if not self.validate(data):
            return "Error: invalid numeric data."
        
        self.data = data
        count = 0
        total_sum = 0

        for item in data:
            count += 1
            total_sum += item
        avg = total_sum / count
        return f"Processed {count} numeric values, sum={total_sum:.0f}, avg={avg:.1f}"

    def validate(self, data: Any) -> bool:
        '''
        fails if not numeric when try to +0
        '''
        try:
            for item in data:
                item + 0
            return True
        except:
            return False

    def format_output(self, result: str) -> str:
        """"""
        return (
            "Initializing Numeric Processor...\n"
            f"Processing data: {self.data}\n"
            #f"Processing data: {result if result.startswith('Error') else ''}\n"
            "Validation: Numeric data verified\n"
            f"{super().format_output(result)}\n"
        )


class TextProcessor(DataProcessor):
    """Process text data."""

    def process(self, data: Any) -> str:
        """"""
        if not self.validate(data):
            return "Error: invalid text data."

        self.data = data
        char_count = 0
        word_count = 0
        inside_word = False

        for ch in data:
            char_count = char_count + 1

            if ch != " ":
                if inside_word == False:
                    word_count = word_count + 1
                    inside_word = True
            else:
                inside_word = False
        return f"Processed text: {char_count} characters, {word_count} words"

    def validate(self, data: Any) -> bool:
        """"""
        try:
            if data.__class__ is str:
                return True
            else:
                return False
        except:
            return False

    def format_output(self, result: str) -> str:
        """"""
        return (
            "Initializing Text Processor...\n"
            f'Processing data: "{self.data}"\n'
            "Validation: Text data verified\n"
            f"{super().format_output(result)}\n"
        )


class LogProcessor(DataProcessor):
    """Process log entries."""

    def process(self, data: Any) -> str:
        """Split the level and message"""
        if not self.validate(data):
            return "Error: invalid log data."

        self.data = data
        level = ""
        message = ""
        found_colon = False

        for ch in data:
            if ch == ":" and found_colon == False:
                found_colon = True
            elif found_colon == False:
                level = level + ch
            else:
                message = message + ch

        if level == "ERROR":
            status = "[ALERT] ERROR level detected"
        elif level == "OK":
            status = "[INFO] INFO level detected"
        else:
            return f"Log processor error: '{level}' not valid"

        return f"{status}: {message.strip()}"

    def validate(self, data: Any) -> bool:
        """"""
        try:
            if data.__class__ is str and ":" in data:
                return True
            else:
                return False
        except:
            return False

    def format_output(self, result: str) -> str:
        """"""
        return (
            "Initializing Log Processor...\n"
            f'Processing data: "{self.data}"\n'
            "Validation: Log entry verified\n"
            f"{super().format_output(result)}\n"
        )


def stream_processor():
    """"""
    print("=== CODE NEXUS - DATA PROCESSOR FOUNDATION ===\n")

    processors = [
        (NumericProcessor(), [1, 2, 3, 4, 5]),
        (TextProcessor(), "Hello Nexus World"),
        (LogProcessor(), "ERROR: Connection timeout"),
    ]

    for processor, data in processors:
        result = processor.process(data)
        print(processor.format_output(result))

    print("=== Polymorphic Processing Demo ===")
    print("Processing multiple data types through same interface...")

    processors_pol = [
        (NumericProcessor(), [1, 2, 3]),
        (TextProcessor(), "Hello World!"),
        (LogProcessor(), "OK: System ready"),
    ]

    i = 1
    for processor, data in processors_pol:
        result = processor.process(data)
        print(f"Result {i}: {result}")
        i += 1

    print("Foundation systems online. Nexus ready for advanced streams.")


if __name__ == "__main__":
    stream_processor()
