from abc import ABC, abstractmethod


class GameStrategy(ABC):
    """interface for game strategy"""
    @abstractmethod
    def execute_turn(self, hand: list, battlefield: list) -> dict:
        """execute the turn"""
        pass

    @abstractmethod
    def get_strategy_name(self) -> str:
        """get strategy name"""
        pass

    @abstractmethod
    def prioritize_targets(self, available_targets: list) -> list:
        """prioritize targets"""
        pass
