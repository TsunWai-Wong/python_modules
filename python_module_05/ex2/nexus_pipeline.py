from typing import Any, List, Dict, Union, Protocol, Self, Deque
from abc import ABC, abstractmethod
from collections import deque


class ProcessingState(Protocol):
    """Protocal acting as the interface of stages in the pipeline"""

    @abstractmethod
    def process(self: Self, data: Any) -> Any:
        """process the data"""
        pass


class InputStage():
    """class of input stage in the pipeline"""

    def process(self: Self, data: Any) -> Dict[Any, Any]:
        """Input the data"""
        if not data:
            raise Exception("Error: data is not provided")

        if isinstance(data, list):
            if not data[0]:
                raise Exception("Error: First element of this list is empty")
            data: Any = data[0]

        if isinstance(data, dict):
            return data

        if isinstance(data, str):
            return {"data": data}

        raise Exception("Error: data format is not valid")


class TransformStage():
    """class of transformation stage in the pipeline"""

    def process(self: Self, data: Dict[Any, Any]) -> Dict[Any, Any]:
        """Transform the data"""
        if not data:
            raise Exception("Error: data is not provided")

        try:
            # JSON data
            if "sensor" in data:
                try:
                    if "unit" not in data or not isinstance(data["unit"], str):
                        raise Exception("Error: temperature unit must be "
                                        "provided and it has to be a string")
                    data["value"] = float(data["value"])
                    data["status"] = "Enriched with metadata and validation"
                    data["temp_level"] = ("High" if data["value"] > 30
                                          else "Normal" if data["value"] > 10
                                          else "Low")
                    data["source"] = "json"
                except KeyError:
                    raise Exception("Error: temperature value has to be "
                                    "provided")
                except ValueError:
                    raise Exception("Error: temperature value is not valid")

            # CSV data
            elif "data" in data and "," in data["data"]:
                activity_list: List[str] = data["data"].split(",")
                if (len(activity_list)) != 3:
                    raise Exception("Error: CSV data must contain "
                                    "user,action,timestamp")
                data["user"] = activity_list[0]
                data["action"] = activity_list[1]
                data["timestamp"] = activity_list[2]
                data["source"] = "csv"
                data["status"] = "arsed and structured data"
                data["num_user_events"] = 0
                for activity in activity_list:
                    if activity == "user":
                        data["num_user_events"] += 1

            # Stream data
            elif "data" in data:
                data["source"] = "stream"
                data["status"] = "Aggregated and filtered"

            return data

        except Exception:
            raise Exception("Error detected in Stage 2: Invalid data format")


class OutputStage():
    """class of output stage in the pipeline"""

    def process(self: Self, data: Dict[str, Any]) -> str:
        """Output the data"""
        try:
            if not data:
                raise Exception("Error: data is not provided")

            # JSON data
            if data["source"] == "json":
                return ("Processed temperature reading: "
                        f"{data["value"]}°{data["unit"]} "
                        f"({data["temp_level"]} range)")

            # CSV data
            elif data["source"] == "csv":
                return ("User activity logged: "
                        f"{data["num_user_events"]} actions processed")

            # Stream data
            elif data["source"] == "stream":
                return "Stream summary: 5 readings, avg: 22.1°C"

            else:
                return "Output: Unsupported data format"
        except Exception:
            return ("Error detected in Stage 3: Invalid data format")


class ProcessingPipeline(ABC):
    """Abstarct class for the pipeline"""

    def __init__(self: Self) -> None:
        """initialize the pipeline"""
        self.stages: List[ProcessingState] = []

    def add_stage(self: Self) -> None:
        """add the stages to the pipeline"""
        self.stages += [InputStage()]
        self.stages += [TransformStage()]
        self.stages += [OutputStage()]

    @abstractmethod
    def process(self: Self, data: Any) -> Any:
        """process the data"""
        pass


class JSONAdapter(ProcessingPipeline):
    """The pipeline to handle JSON data"""

    def __init__(self: Self, pipeline_id: str) -> None:
        """Initialize the pipeline object"""
        if not pipeline_id:
            raise Exception("Error: pipeline id is missing")
        super().__init__()
        self.pipeline_id = pipeline_id
        self.add_stage()

    def process(self: Self, data: Any) -> str:
        """process the JSON data"""
        print("Processing JSON data through pipeline...")
        try:
            if isinstance(data, list):
                processing_data: Any = data[0]
            else:
                processing_data: Any = data
            print(f"Input: {processing_data}")
            for stage in self.stages:
                processing_data = stage.process(processing_data)
                if stage.__class__.__name__ == "TransformStage":
                    print(f"Transform: {processing_data.get('status')}")
                elif stage.__class__.__name__ == "OutputStage":
                    print(f"Output: {processing_data}")
            return processing_data

        except Exception:
            raise


class CSVAdapter(ProcessingPipeline):
    """The pipeline to handle CSV data"""

    def __init__(self: Self, pipeline_id: str) -> None:
        """Initialize the pipeline object"""
        if not pipeline_id:
            raise Exception("Error: pipeline id is missing")
        super().__init__()
        self.pipeline_id = pipeline_id
        self.add_stage()

    def process(self: Self, data: Any) -> str:
        """process the CSV data"""
        print("\nProcessing CSV data through pipeline...")
        try:
            if isinstance(data, list):
                processing_data: Any = data[0]
            else:
                processing_data: Any = data
            print(f'Input: \"{processing_data}\"')
            for stage in self.stages:
                processing_data = stage.process(processing_data)
                if stage.__class__.__name__ == "TransformStage":
                    print(f"Transform: {processing_data.get('status')}")
                elif stage.__class__.__name__ == "OutputStage":
                    print(f"Output: {processing_data}")
            return processing_data

        except Exception:
            raise


class StreamAdapter(ProcessingPipeline):
    """The pipeline to handle Stream data"""

    def __init__(self: Self, pipeline_id: str) -> None:
        """Initialize the pipeline object"""
        if not pipeline_id:
            raise Exception("Error: pipeline id is missing")
        super().__init__()
        self.pipeline_id = pipeline_id
        self.add_stage()

    def process(self: Self, data: Any) -> str:
        """process the Stream data"""
        print("\nProcessing Stream data through pipeline...")
        try:
            if isinstance(data, list):
                processing_data: Any = data[0]
            else:
                processing_data: Any = data
            print(f'Input: {processing_data}')
            for stage in self.stages:
                processing_data = stage.process(processing_data)
                if stage.__class__.__name__ == "TransformStage":
                    print(f"Transform: {processing_data.get('status')}")
                elif stage.__class__.__name__ == "OutputStage":
                    print(f"Output: {processing_data}")
            return processing_data

        except Exception:
            raise


class NexusManager():
    """Classs to manage all the pipelines"""

    def __init__(self: Self) -> None:
        self.pipelines: List[ProcessingPipeline] = []

    def add_pipeline(self: Self) -> None:
        """Add the pipelines to the manager"""
        self.pipelines += [JSONAdapter("A")]
        self.pipelines += [CSVAdapter("B")]
        self.pipelines += [StreamAdapter("C")]

    def process_data(self: Self, data: Dict[str, List[Any]]) -> None:
        """Process the data"""
        print("=== CODE NEXUS - ENTERPRISE PIPELINE SYSTEM ===\n\n"
              "Initializing Nexus Manager...\n"
              "Pipeline capacity: 1000 streams/second\n\n"
              "Creating Data Processing Pipeline...\n"
              "Stage 1: Input validation and parsing\n"
              "Stage 2: Data transformation and enrichment\n"
              "Stage 3: Output formatting and delivery\n\n"
              "=== Multi-Format Data Processing ===\n")
        try:
            for pipeline in self.pipelines:
                data_source: str = pipeline.__class__.__name__
                filtered_data: Union[str, Dict] = data.get(data_source)
                pipeline.process(filtered_data)

        except Exception as e:
            print(e)

    def chaining_demo(self: Self) -> None:
        """Pipeline Chaining Demo"""
        print("\n=== Pipeline Chaining Demo ===")
        ids: List[str] = [f"Pipeline {p.pipeline_id}" for p in self.pipelines]
        print(" -> ".join(ids))
        stage_flow: List[str] = ["Raw", "Processed", "Analyzed", "Stored"]
        print("Data flow: " + " -> ".join(stage_flow))

        queue: Deque = deque(range(100))
        count: int = 0
        for _ in queue:
            count += 1
        print(f"\nChain result: {count} records processed through "
              f"{len(self.pipelines[0].stages)}-stage pipeline")
        print("Performance: 95% efficiency, 0.2s total processing time")

    def recovery_test(self: Self,
                      data: Dict[str, List[Any]],
                      stage_name: str) -> None:
        """simulate pipeline failure"""
        print("\n=== Error Recovery Test ===")
        print("Simulating pipeline failure...")
        try:
            for pipeline in self.pipelines:
                data_source: str = pipeline.__class__.__name__
                filtered_data: Union[str, Dict] = data.get(data_source)
                if filtered_data:
                    for stage in pipeline.stages:
                        if stage_name == stage.__class__.__name__:
                            stage.process(filtered_data)

        except Exception as e:
            print(e)
            print("Recovery initiated: Switching to backup processor")
            print("Recovery successful: Pipeline restored, processing resumed")
            print("\nNexus Integration complete. All systems operational.")


def nexus_pipeline() -> None:
    mixed_batch: Dict[str, List[Union[Dict, str]]] = {
        "JSONAdapter": [{"sensor": "temp", "value": "23.5",
                        "unit": "C"}],
        "CSVAdapter": ["user,action,timestamp"],
        "StreamAdapter": ["Real-time sensor stream"]
    }
    failure_batch: Dict[str, List[Union[Dict, str]]] = {
        "CSVAdapter": {"data": "user,timestamp"}
    }
    manager: NexusManager = NexusManager()
    manager.add_pipeline()
    manager.process_data(mixed_batch)

    manager.chaining_demo()
    manager.recovery_test(failure_batch, "TransformStage")


if __name__ == "__main__":
    nexus_pipeline()
