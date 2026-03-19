from typing import Any, List, Optional, Dict, Union, Self
from abc import ABC, abstractmethod


# functions used
# split, float

class DataStream(ABC):
    """"""
    def __init__(self: Self, stream_id: int) -> None:
        """"""
        self.stream_id: str = stream_id
        self.process_count: int = 0

    @abstractmethod
    def process_batch(self: Self, data: List[Any]) -> str:
        """"""
        pass

    def filter_data(self: Self,
                    data_batch: List[Any],
                    keyword: Optional[str] = None
                    ) -> List[Any]:
        """"""
        if not keyword:
            return data_batch
        try:
            temp_list: List[Any] = []
            for data in data_batch:
                if data.split(":")[0] == keyword:
                    temp_list += [data]
            return temp_list

        except Exception:
            print("")

    def get_status(self: Self) -> Dict[str, Union[str, int, float]]:
        """"""
        return {
            "stream_id": self.stream_id,
            "process_count": self.process_count
        }


class SensorStream(DataStream):
    """Class of Sensor data stream"""
    stream_type: str = "Environmental Data"

    def process_batch(self: Self, data: List[Any]) -> str:
        """"""
        try:
            total_temp: float = 0
            item_count: int = 0

            for _ in data:
                self.process_count += 1
            temp_list: List[str] = super().filter_data(data, "temp")

            total_temp += float(temp_list[0].split(":")[1])
            item_count += 1
            return ("Initializing Sensor Stream...\n"
                    f"Stream ID: {self.stream_id}, Type: {self.stream_type}\n"
                    f"Processing sensor batch: {data}\n"
                    f"Sensor analysis: {self.process_count} "
                    "readings processed, "
                    f"avg temp: {total_temp / item_count}°C"
                    )
        except Exception as e:
            print(e)


class TransactionStream(DataStream):
    """Class of Transaction Data Stream"""
    stream_type: str = "Financial Data"

    def process_batch(self: Self, data: List[Any]) -> str:
        """Process the transaction data"""
        try:
            net_value: int = 0

            for transaction in data:
                self.process_count += 1
                type: str = transaction.split(":")[0]
                value: int = int(transaction.split(":")[1])
                if type == "buy":
                    net_value += value
                elif type == "sell":
                    net_value -= value

            sign: str = "+" if net_value > 0 else ""

            return ("Initializing Transaction Stream...\n"
                    f"Stream ID: {self.stream_id}, Type: {self.stream_type}\n"
                    f"Processing transaction batch: {data}\n"
                    f"Transaction analysis: {self.process_count} operations, "
                    f"net flow: {sign}{net_value} units"
                    )
        except Exception as e:
            print(e)


class EventStream(DataStream):
    """Class of Event Data Stream"""
    stream_type = "System Events"

    def process_batch(self: Self, data: List[Any]) -> str:
        """Process the event data"""
        try:
            error_count: int = 0
            error_list: List[str] = super().filter_data(data, "error")

            for _ in data:
                self.process_count += 1
            for _ in error_list:
                error_count += 1

            return ("Initializing Event Stream...\n"
                    f"Stream ID: {self.stream_id}, Type: {self.stream_type}\n"
                    f"Processing event batch: {data}\n"
                    f"Event analysis: {self.process_count} events, "
                    f"{error_count} error detected"
                    )
        except Exception as e:
            print(e)


class MixedStream():
    """Handle any stream type through polymorphism"""

    def __init__(self: Self) -> None:
        """Initialize nixed stream processor"""
        self.streams: List[DataStream] = []

    def add_stream(self: Self, stream: DataStream) -> None:
        """Add a stream to the processor"""
        self.streams += [stream]

    def process_mix_batch(self: Self, data: Dict[str, List[str]]) -> str:
        """Process the mix batch"""

        try:
            print("Processing mixed stream types through unified interface..."
                  "\n")
            result: str = ""
            num_critical_sensor: int = 0
            num_large_transaction: int = 0

            result += "Batch 1 Results:\n"
            for key in data.keys():
                for stream in self.streams:
                    if key == stream.__class__.__name__:
                        stream.process_batch(data[key])
                        length: int = stream.get_status()["process_count"]
                        if stream.__class__.__name__ == "SensorStream":
                            for _ in data[key]:
                                num_critical_sensor += 1
                            result += (f"- Sensor data: {length} "
                                       "readings processed\n")
                        elif stream.__class__.__name__ == "TransactionStream":
                            result += (f"- Transaction data: {length} "
                                       "operations processed\n")
                            for item in data[key]:
                                if int(item.split(":")[1]) > 100:
                                    num_large_transaction += 1
                        elif stream.__class__.__name__ == "EventStream":
                            result += (f"- Event data: {length} "
                                       "events processed\n")

            result += "\nStream filtering active: High-priority data only\n"
            result += f"Filtered results: {num_critical_sensor} "
            result += "critical sensor alerts, "
            result += f"{num_large_transaction} large transaction"

            return result

        except Exception as e:
            print(e)


def data_stream() -> None:
    print("=== CODE NEXUS - POLYMORPHIC STREAM SYSTEM ===\n")

    environment_stream: SensorStream = SensorStream("ID001")
    res_1: str = environment_stream.process_batch(
        ["temp:22.5", "humidity:65", "pressure:1013"]
        )
    print(res_1 + "\n")

    transaction_stream: TransactionStream = TransactionStream("TRANS_001")
    res_2: str = transaction_stream.process_batch(
        ["buy:100", "sell:150", "buy:75"]
        )
    print(res_2 + "\n")

    event_stream: EventStream = EventStream("EVENT_001")
    res_3: str = event_stream.process_batch(
         ["login", "error", "logout"]
        )
    print(res_3 + "\n")

    print("=== Polymorphic Stream Processing ===")

    # __class__.__name__
    mixed_batch: Dict[str, List[str]] = {
                "SensorStream": ["temp:22.5", "humidity:65"],
                "TransactionStream": ["buy:100", "sell:250", "buy:100",
                                      "sell:100"],
                "EventStream": ["login:ok", "error:timeout", "logout:ok"]
            }

    mixed_stream = MixedStream()
    environment_stream_2: SensorStream = SensorStream("ID002")
    event_stream_2: EventStream = EventStream("EVENT_002")
    transaction_stream_2: TransactionStream = TransactionStream("TRANS_002")
    mixed_stream.add_stream(environment_stream_2)
    mixed_stream.add_stream(event_stream_2)
    mixed_stream.add_stream(transaction_stream_2)
    res_4 = mixed_stream.process_mix_batch(mixed_batch)
    print(res_4)

    print("\nAll streams processed successfully. Nexus throughput optimal.")


if __name__ == "__main__":
    data_stream()
