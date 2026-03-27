from abc import ABC, abstractmethod
from ex0.Card import Card


class CardFactory(ABC):
    """interface of card factory"""

    @abstractmethod
    def create_creature(self,
                        name_or_power: str | int | None = None) -> Card:
        """create creature card"""
        pass

    @abstractmethod
    def create_spell(self,
                     name_or_power: str | int | None = None) -> Card:
        """create spell card"""
        pass

    @abstractmethod
    def create_artifact(self,
                        name_or_power: str | int | None = None) -> Card:
        """create artifact card"""
        pass

    @abstractmethod
    def create_themed_deck(self, size: int) -> dict:
        """create themed deck"""
        pass

    @abstractmethod
    def get_supported_types(self) -> dict:
        """get supported types"""
        pass
