from typing import Self
from enum import Enum
from ex0.Card import Card
from ex0.CreatureCard import CreatureCard


class EffectType(Enum):
    DAMAGE = "damage"
    HEAL = "heal"
    BUFF = "buff"
    DEBUF = "debuff"


class SpellCard(Card):
    """class of a spell card"""
    def __init__(self: Self, name: str, cost: int,
                 rarity: str, effect_type: str) -> None:
        """initialize a spell card"""
        if effect_type not in [effect.value for effect in EffectType]:
            raise ValueError("Error: name of effect type is not valid")
        super().__init__(name, cost, rarity)
        self.effect_type = effect_type

    def play(self: Self, game_state: dict) -> dict:
        """play a spell card"""
        current_mana = game_state.get("current_mana")
        if not current_mana:
            raise ValueError("Error: current mana is not available"
                             " in game state")
        if not self.is_playable(current_mana):
            raise ValueError("error: current mana is not enough")

        effect_messages = {
            "damage": f"Deal {self.cost} damage to target",
            "heal": f"Restore {self.cost} health to target",
            "buff": f"Buff target with +{self.cost} power",
            "debuff": f"Debuff target with -{self.cost} power",
        }
        game_state["current_mana"] -= self.cost
        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": effect_messages.get(self.effect_type)
        }

    def resolve_effect(self: Self, targets: list) -> dict:
        """resolve an effect"""
        if not targets:
            raise ValueError("error: no target is provided")

        for target in targets:
            if not isinstance(target, CreatureCard):
                raise TypeError("error: spell can only be used on creature")

        resolved: list[str] = []

        for target in targets:
            resolved.append(
                f"{self.effect_type} applied to {target}"
            )

        return {
            "spell": self.name,
            "effect_type": self.effect_type,
            "targets_affected": len(targets),
            "results": resolved,
        }

    def get_card_info(self: Self) -> dict:
        """get card informtion"""
        basic_info = super().get_card_info()
        basic_info.update({
            "type": "Spell",
            "effect_type": self.effect_type
        })
        return basic_info
