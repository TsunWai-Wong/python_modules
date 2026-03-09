from typing import Any, List, Optional, Dict, Union
from abc import ABC, abstractmethod

#functions useds
# split, float

# sample input
mixed_batch = {
                    "SensorStream": ["temp:22.5", "humidity:65"],
                    "TransactionStream": ["buy:100", "sell:250"],
                    "EventStream": ["login:ok", "error:timeout", "logout:ok"]
                }

class DataStream(ABC):
    """"""
    def __init__(self, stream_id: int) -> None:
        """"""
        self.stream_id = stream_id
        self.process_count = 0
    
    @abstractmethod
    def process_batch(self) -> None:
        """"""
        pass

    def filter_data(self, data_batch: list[Any], keyword: str = None) -> list[Any]:
        if keyword == None:
            return data_batch
        try:
            temp_list = []
            for data in data_batch:
                if data.split(":")[0] == keyword:
                    temp_list += [data]
            return temp_list

        except:
            print("") 

    #how to get the type of stream
    def get_status(self) -> Dict[str, Union[str, int, float]]:
        """"""
        return {
            "stream_id": self.stream_id,
            "process_count": self.process_count
        }


class SensorStream(DataStream):
    """"""

    def process_batch(self, data: list[Any]) -> str:
        """"""
        self.type = "Environmental Data"
        total_temp = 0
        item_count = 0

        for item in data:
            self.process_count += 1
        temp_list = self.filter_data(data, "temp")

        total_temp += float(temp_list[0].split(":")[1])
        item_count += 1
        return ("Initializing Sensor Stream...\n"
                f"Stream ID: {self.stream_id}, Type: {self.type}\n"
                f"Processing sensor batch: {data}\n"
                f"Sensor analysis: {self.process_count} readings processed, "
                f"avg temp: {total_temp/ item_count}°C"
        )
    

if __name__ == "__main__":
    stream = SensorStream("ID001")
    res = stream.process_batch(["temp:22.5", "humidity:65", "pressure:1013"])
    print(res)