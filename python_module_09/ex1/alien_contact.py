from pydantic import BaseModel, Field, ValidationError, model_validator
from enum import Enum
from datetime import datetime
from typing import Optional, Self


class ContactType(Enum):
    """Enum of different contact types"""
    radio = "radio"
    visual = "visual"
    physical = "physical"
    telepathic = "telepathic"


class AlienContact(BaseModel):
    """class of alien contact"""
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=300)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: Optional[str] = Field(default=None, max_length=500)
    is_verified: bool = Field(default=False)

    @model_validator(mode='after')
    def check_contact_id(self) -> Self:
        """check the contact id"""
        if not self.contact_id.startswith("AC"):
            raise ValueError('Contact ID must start with "AC"')
        return self

    @model_validator(mode='after')
    def check_physical_contact(self) -> Self:
        """check physical contact"""
        if self.contact_type == ContactType.physical and not self.is_verified:
            raise ValueError("Physical contact reports must be verified")
        return self

    @model_validator(mode='after')
    def check_telepathic_contact(self) -> Self:
        """check telepathic contact"""
        if (
            self.contact_type == ContactType.telepathic
            and self.witness_count < 3
        ):
            raise ValueError("Telepathic contact requires "
                             "at least 3 witnesses")
        return self

    @model_validator(mode='after')
    def check_signal_strength(self) -> Self:
        """check messages available for strong signal"""
        if (self.signal_strength or 0) > 7.0 and not self.message_received:
            raise ValueError("Strong signals (> 7.0) "
                             "should include received messages")
        return self


def report_contact(contact_data: dict) -> None:
    """report a contact"""
    try:
        contact = AlienContact(**contact_data)
        print("Valid contact report:")
        print(f"ID: {contact.contact_id}")
        print(f"Type: {contact.contact_type.value}")
        print(f"Location: {contact.location}")
        print(f"Signal: {contact.signal_strength}/10")
        print(f"Duration: {contact.duration_minutes} minutes")
        print(f"Witnesses: {contact.witness_count}")
        print(f"Message: '{contact.message_received}'\n")
    except ValidationError as e:
        for item in e.errors():
            msg = item.get("msg", "")
            if msg.startswith("Value error, "):
                msg = msg[len("Value error, "):]
            print(msg)


def main() -> None:
    """main function"""
    print("Alien Contact Log Validation")
    print("======================================")

    valid_contacts = [
        {
            'contact_id': 'AC_2024_001',
            'timestamp': '2024-01-20T00:00:00',
            'location': ' Area 51, Nevada',
            'contact_type': 'radio',
            'signal_strength': 8.5,
            'duration_minutes': 45,
            'witness_count': 5,
            'message_received': 'Greetings from Zeta Reticuli',
            'is_verified': False
        }
    ]
    invalid_contacts = [
        {
            "contact_id": "AC_2024_002",
            "timestamp": "2024-01-15T14:30:00",
            "location": "Area 51",
            "contact_type": "telepathic",
            "signal_strength": 8.5,
            "duration_minutes": 45,
            "witness_count": 2,
            "message_received": None,
            "is_verified": False
        }
    ]
    for contact_data in valid_contacts:
        report_contact(contact_data)

    print("======================================")
    print("Expected validation error:")

    for contact_data in invalid_contacts:
        report_contact(contact_data)


if __name__ == "__main__":
    main()
