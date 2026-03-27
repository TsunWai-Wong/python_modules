from abc import ABC, abstractmethod
from typing import Self


class Magical(ABC):
    """abstract class of magical card"""
    @abstractmethod
    def cast_spell(self: Self, spell_name: str, targets: list) -> dict:
        """cast a spell"""
        pass

    @abstractmethod
    def channel_mana(self: Self, amount: int) -> dict:
        """channel the mana"""
        pass

    @abstractmethod
    def get_magic_stats(self: Self) -> dict:
        """get magic statistics"""
        pass
