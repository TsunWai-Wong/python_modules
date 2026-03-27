from typing import Self
from abc import ABC, abstractmethod


class GameStrategy(ABC):
    """interface for game strategy"""
    @abstractmethod
    def execute_turn(self: Self, hand: list, battlefield: list) -> dict:
        """execute the turn"""
        pass

    @abstractmethod
    def get_strategy_name(self: Self) -> str:
        """get strategy name"""
        pass

    @abstractmethod
    def prioritize_targets(self: Self, available_targets: list) -> list:
        """prioritize targets"""
        pass
