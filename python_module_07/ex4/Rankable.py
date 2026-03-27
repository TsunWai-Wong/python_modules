from abc import ABC, abstractmethod


class Rankable(ABC):
    """class of a Rankable card"""
    @abstractmethod
    def calculate_rating(self) -> int:
        """calculate the currebt rating"""
        pass

    @abstractmethod
    def update_wins(self, wins: int) -> None:
        """update winning records"""
        pass

    @abstractmethod
    def update_losses(self, losses: int) -> None:
        """update lossing records"""
        pass

    @abstractmethod
    def get_rank_info(self) -> dict:
        """get ranking information"""
        pass
