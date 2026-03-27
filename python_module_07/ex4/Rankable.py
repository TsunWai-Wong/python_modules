from typing import Self
from abc import ABC, abstractmethod


class Rankable(ABC):
    """class of a Rankable card"""
    @abstractmethod
    def calculate_rating(self: Self) -> int:
        """calculate the currebt rating"""
        pass

    @abstractmethod
    def update_wins(self: Self, wins: int) -> None:
        """update winning records"""
        pass

    @abstractmethod
    def update_losses(self: Self, losses: int) -> None:
        """update lossing records"""
        pass

    @abstractmethod
    def get_rank_info(self: Self) -> dict:
        """get ranking information"""
        pass
