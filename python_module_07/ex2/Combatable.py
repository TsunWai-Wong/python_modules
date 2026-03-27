from abc import ABC, abstractmethod
from typing import Self, TYPE_CHECKING

if TYPE_CHECKING:
    from ex0.Card import Card


class Combatable(ABC):
    """abstract class of compatable card"""
    @abstractmethod
    def attack(self: Self, target: "Card") -> dict:
        """attack another card"""
        pass

    @abstractmethod
    def defend(self: Self, incoming_damage: int) -> dict:
        """defend itself"""
        pass

    @abstractmethod
    def get_combat_stats(self: Self) -> dict:
        """get combat statistics"""
        pass
