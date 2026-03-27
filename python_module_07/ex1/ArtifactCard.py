from typing import Self
from ex0.Card import Card


class ArtifactCard(Card):
    """class of a artifact card"""
    def __init__(self: Self, name: str, cost: int, rarity: str,
                 durability: int, effect: str) -> None:
        """initialize the artifact card"""
        super().__init__(name, cost, rarity)
        if not durability or durability <= 0:
            raise ValueError("error: durability must be non-negative integer")
        if not effect:
            raise ValueError("error: artifact effect is not provided")
        self.durability = durability
        self.effect = effect

    def play(self: Self, game_state: dict) -> dict:
        """play a card"""
        current_mana = game_state.get("current_mana")
        if not current_mana:
            raise ValueError("Error: current mana is not available"
                             " in game state")
        if not self.is_playable(current_mana):
            raise ValueError("error: current mana is not enough")

        game_state["current_mana"] -= self.cost
        game_state.setdefault("artifacts", [])
        game_state["artifacts"].append(self)

        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": self.effect
        }

    def activate_ability(self: Self) -> dict:
        """activate the ability"""
        if self.durability <= 0:
            raise ValueError("error: Artifact is destroyed")

        self.durability -= 1
        return {
            "artifact": self.name,
            "effect": self.effect,
            "durability_remaining": self.durability
        }

    def get_card_info(self: Self) -> dict:
        """get card informtion"""
        basic_info = super().get_card_info()
        basic_info.update({
            "type": "Artifact",
            "effect": self.effect
        })
        return basic_info
