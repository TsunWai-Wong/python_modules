from pydantic import BaseModel, Field, ValidationError
from datetime import datetime
from typing import Optional


class SpaceStation(BaseModel):
    """class of a space station"""
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = Field(default=True)
    notes: Optional[str] = Field(default=None, max_length=200)


def create_station(station_data: dict) -> None:
    """create a space station"""
    try:
        station = SpaceStation(**station_data)
        print("Valid station created:")
        print(f"ID: {station.station_id}")
        print(f"Name: {station.name}")
        print(f"Crew: {station.crew_size} people")
        print(f"Power: {station.power_level}%")
        print(f"Oxygen: {station.oxygen_level}%")
        print(f"""Status: {'Operational'
                           if station.is_operational
                           else 'Not operational'}\n""")
    except ValidationError as e:
        for item in e.errors():
            print(item.get("msg"))


def main() -> None:
    """main function"""
    print("Space Station Data Validation")
    print("========================================")

    valid_stations = [
        {
            'station_id': 'ISS001',
            'name': 'International Space Station',
            'crew_size': 6,
            'power_level': 85.5,
            'oxygen_level': 92.3,
            'last_maintenance': '2023-07-11T00:00:00',
            'is_operational': True,
            'notes': None
        }
    ]
    invalid_stations = [
        {
            "station_id": "Testing",
            "name": "Test Station",
            "crew_size": 21,
            "power_level": 85.0,
            "oxygen_level": 92.0,
            "last_maintenance": "2024-01-15T10:30:00",
            "is_operational": True,
            'notes': None
        }
    ]

    for station_data in valid_stations:
        create_station(station_data)

    print("========================================")
    print("Expected validation error:")

    for station_data in invalid_stations:
        create_station(station_data)


if __name__ == "__main__":
    main()
