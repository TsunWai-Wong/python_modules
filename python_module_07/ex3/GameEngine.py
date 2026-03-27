from typing import Self
from ex3.CardFactory import CardFactory
from ex3.GameStrategy import GameStrategy


class GameEngine():
    """class of the game engine"""
    def __init__(self):
        self.hand = []
        self.turns_taken = 0
        self.cards_created = 0

    def configure_engine(self: Self, factory: CardFactory,
                         strategy: GameStrategy) -> None:
        """configure card factory and game strategy"""
        self.factory = factory
        self.strategy = strategy
        self.hand = [
            self.factory.create_creature("Dragon"),
            self.factory.create_creature("Goblin"),
            self.factory.create_spell("Lightning"),
        ]
        self.cards_created = len(self.hand)

    def simulate_turn(self: Self) -> dict:
        """simulate turn taking"""
        if self.factory is None or self.strategy is None:
            raise Exception("error: Engine not configured")
        battlefield = []

        self.strategy_result = self.strategy.execute_turn(self.hand,
                                                          battlefield)
        self.turns_taken += 1
        return {
            "hand": "[" + ", ".join(card.name + " (" + str(card.cost)
                                    + ")" for card in self.hand) + "]",
            "strategy": self.strategy.__class__.__name__,
            "actions": self.strategy_result
        }

    def get_engine_status(self: Self) -> dict:
        """get engine status"""
        return {'turns_simulated': self.turns_taken,
                'strategy_used': self.strategy.__class__.__name__,
                'total_damage': self.strategy_result.get("damage_dealt"),
                'cards_created': self.cards_created
                }
