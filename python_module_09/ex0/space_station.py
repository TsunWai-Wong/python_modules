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
    notes: Optional[str] = Field(max_length=200)


def create_station(station_data: dict) -> None:
    """create a space station"""
    try:
        station = SpaceStation(**station_data)
        print("Valid station created:")
        print(f"ID: {station.station_id}")
        print(f"Name: {station.name}")
        print(f"Crew: {station.crew_size} people")
        print(f"Power: {station.oxygen_level}%")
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
            'is_operational': None,
            'notes': None
        },
        {
            'station_id': 'LGW125',
            'name': 'Titan Mining Outpost',
            'crew_size': 6,
            'power_level': 76.4,
            'oxygen_level': 95.5,
            'last_maintenance': '2023-07-11T00:00:00',
            'is_operational': True,
            'notes': None
        },
        {
            'station_id': 'QCH189',
            'name': 'Deep Space Observatory',
            'crew_size': 3,
            'power_level': 70.8,
            'oxygen_level': 88.1,
            'last_maintenance': '2023-08-24T00:00:00',
            'is_operational': False,
            'notes': 'System diagnostics required'
        },
        {
            'station_id': 'ISS674',
            'name': 'Europa Research Station',
            'crew_size': 11,
            'power_level': 82.0,
            'oxygen_level': 91.4,
            'last_maintenance': '2023-10-21T00:00:00',
            'is_operational': True,
            'notes': None
        },
        {
            'station_id': 'ISS877',
            'name': 'Mars Orbital Platform',
            'crew_size': 9,
            'power_level': 79.7,
            'oxygen_level': 87.2,
            'last_maintenance': '2023-10-06T00:00:00',
            'is_operational': False,
            'notes': 'System diagnostics required'
        },
        {
            'station_id': 'LGW194',
            'name': 'Deep Space Observatory',
            'crew_size': 4,
            'power_level': 80.2,
            'oxygen_level': 89.9,
            'last_maintenance': '2023-10-25T00:00:00',
            'is_operational': False,
            'notes': 'System diagnostics required'
        },
        {
            'station_id': 'ISS847',
            'name': 'Solar Wind Monitor',
            'crew_size': 11,
            'power_level': 73.6,
            'oxygen_level': 98.1,
            'last_maintenance': '2023-12-11T00:00:00',
            'is_operational': False,
            'notes': 'System diagnostics required'
        },
        {
            'station_id': 'QCH400',
            'name': 'Asteroid Belt Relay',
            'crew_size': 12,
            'power_level': 75.5,
            'oxygen_level': 86.0,
            'last_maintenance': '2023-07-15T00:00:00',
            'is_operational': False,
            'notes': 'System diagnostics required'
        },
        {
            'station_id': 'ERS891',
            'name': 'Titan Mining Outpost',
            'crew_size': 4,
            'power_level': 94.4,
            'oxygen_level': 97.3,
            'last_maintenance': '2023-09-25T00:00:00',
            'is_operational': True,
            'notes': 'All systems nominal'
        },
        {
            'station_id': 'ABR266',
            'name': 'Asteroid Belt Relay',
            'crew_size': 8,
            'power_level': 76.0,
            'oxygen_level': 88.8,
            'last_maintenance': '2023-07-10T00:00:00',
            'is_operational': False,
            'notes': 'System diagnostics required'
        },
        {
            'station_id': 'LGW723',
            'name': 'Mars Orbital Platform',
            'crew_size': 11,
            'power_level': 90.8,
            'oxygen_level': 87.3,
            'last_maintenance': '2023-09-25T00:00:00',
            'is_operational': False,
            'notes': 'System diagnostics required'
        }
    ]
    invalid_stations = [
        {
            "station_id": "TOOLONG123456",
            "name": "Test Station",
            "crew_size": 25,
            "power_level": 85.0,
            "oxygen_level": 92.0,
            "last_maintenance": "2024-01-15T10:30:00",
            "is_operational": True
        },
        {
            "station_id": "TS",
            "name": "",
            "crew_size": 0,
            "power_level": -10.0,
            "oxygen_level": 150.0,
            "last_maintenance": "2024-01-15T10:30:00",
            "is_operational": True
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
