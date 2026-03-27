from typing import Self
from ex0.Card import Card


class CreatureCard(Card):
    """class of a creature card"""
    def __init__(self: Self, name: str, cost: int, rarity: str,
                 attack: int, health: int) -> None:
        """initialize a creature card"""
        if not isinstance(attack, int) or attack < 0:
            raise ValueError("Error: attack "
                             "must be positive integer")
        if not isinstance(health, int) or health < 0:
            raise ValueError("Error: health "
                             "must be positive integer")

        super().__init__(name, cost, rarity)
        self.attack = attack
        self.health = health

    # Find out: how to deal with game state
    def play(self: Self, game_state: dict) -> dict:
        """play a creature card"""
        current_mana = game_state.get("current_mana")
        if not current_mana:
            raise ValueError("Error: current mana is not available"
                             " in game state")
        if not self.is_playable(current_mana):
            return {"error": "current mana is not enough"}

        game_state["current_mana"] -= self.cost
        game_state.setdefault("battlefield", [])

        game_state["battlefield"].append(self)
        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": "Creature summoned to battlefield"
        }

    def attack_target(self: Self, target: "CreatureCard") -> dict:
        """attack a target"""
        if not isinstance(target, CreatureCard):
            raise Exception("Error: the target must be a "
                            "creature card")
        target.health -= self.attack
        # will it die?
        # if target.health < 0:
        return {
            "attacker": self.name,
            "target": target.name,
            "damage_dealt": self.attack,
            "combat_resolved": True
        }

    def get_card_info(self: Self) -> dict:
        """get card informtion"""
        basic_info = super().get_card_info()
        basic_info.update({
            "type": "Creature",
            "attack": self.attack,
            "health": self.health
        })
        return basic_info
