from abc import ABC, abstractmethod
from enum import Enum
from typing import Self


class Rarity(Enum):
    """Enum class for rarity"""
    COMMON = "Common"
    RARE = "Rare"
    LEGENDARY = "Legendary"


class Card(ABC):
    """abstract class of a card"""
    def __init__(self: Self, name: str, cost: int, rarity: str) -> None:
        """initialize a class"""
        if not name:
            raise ValueError("Error: card name is not provided")
        if cost < 0:
            raise ValueError("Error: cost must be non-negative")
        if rarity not in [level.value for level in Rarity]:
            raise ValueError("Error: rarity value is not valid")
        self.name = name
        self.cost = cost
        self.rarity = rarity

    @abstractmethod
    def play(self: Self, game_state: dict) -> dict:
        """play a card"""
        pass

    def get_card_info(self: Self) -> dict:
        """get card information"""
        return {
            "name": self.name,
            "cost": self.cost,
            "rarity": self.rarity
        }

    def is_playable(self: Self, available_mana: int) -> bool:
        """check whether the card is playable"""
        if available_mana >= self.cost:
            return True
        return False
