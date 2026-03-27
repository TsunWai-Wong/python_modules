from typing import Self
from ex0.Card import Card
from ex2.Combatable import Combatable
from ex2.Magical import Magical


class EliteCard(Card, Combatable, Magical):
    """class of elite card"""

    def __init__(self: None, name: str, cost: int,
                 rarity: str, health: int, attack: int,
                 defense: int, mana_pool: int
                 ) -> None:
        super().__init__(name, cost, rarity)
        if not isinstance(health, int) or health < 0:
            raise ValueError("error: health must be an positive integer")
        if not isinstance(attack, int) or attack < 0:
            raise ValueError("error: attack must be an positive integer")
        if not isinstance(defense, int) or defense < 0:
            raise ValueError("error: defense must be an integer")
        self.health = health
        self.attack_value = attack
        self.defense = defense
        self.mana_pool = mana_pool

    def play(self: Self, game_state: dict) -> dict:
        """play a card"""
        game_state.setdefault("battlefield", [])
        game_state.setdefault("current_mana", 0)
        battlefield = game_state.get("battlefield")
        if not isinstance(battlefield, list):
            raise ValueError("error: battlefield must be a list")
        current_mana = game_state.get("current_mana")
        if not isinstance(current_mana, int):
            raise ValueError("error: current_mana must be an integer")
        if not self.is_playable(current_mana):
            raise ValueError("error: current mana is not enough")

        game_state["battlefield"].append(self)
        game_state["current_mana"] -= self.cost

        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": "Elite card deployed to battlefield"
        }

    def attack(self: Self, target: "Card") -> dict:
        """attack another card"""
        if not target or not isinstance(target, Card):
            raise TypeError("error: the target must be a card")
        return {
            "attacker": self.name,
            "target": target.name,
            "damage": self.attack_value,
            "combat_type": "melee"
        }

    def defend(self: Self, incoming_damage: int) -> dict:
        """defend itself"""
        if not isinstance(incoming_damage, int) or incoming_damage < 0:
            raise ValueError("error: incoming damage must be "
                             "a positive integer")
        damage_blocked = min(incoming_damage, self.defense)
        damage_taken = max(incoming_damage - self.defense, 0)
        self_alive = self.health - damage_taken
        return {
            "defender": self.name,
            "damage_taken": damage_taken,
            "damage_blocked": damage_blocked,
            "still_alive": self_alive > 0
        }

    def get_combat_stats(self: Self) -> dict:
        """get combat statistics"""
        return {
            "attack": self.attack_value,
            "defense": self.defense,
            "health": self.health,
        }

    def cast_spell(self: Self, spell_name: str, targets: list) -> dict:
        """cast a spell"""
        if not targets:
            raise ValueError("error: target list cannot be empty")
        if not spell_name:
            raise ValueError("error: spell name cannot be empty")
        mana_cost = {"Fireball": 4, "Arcane Blast": 3, "Barrier": 2}
        mana_used = mana_cost.get(spell_name)
        self.mana_pool -= mana_used
        return {
            "caster": self.name,
            "spell": spell_name,
            "targets": targets,
            "mana_used": mana_used
        }

    def channel_mana(self: Self, amount: int) -> dict:
        """channel the mana"""
        if not isinstance(amount, int) or amount <= 0:
            raise ValueError("error: amount must be a positive integer")
        self.mana_pool += amount
        return {
            "channeled": amount,
            "total_mana": self.mana_pool
        }

    def get_magic_stats(self: Self) -> dict:
        """get magic statistics"""
        return {
            "total_mana": self.mana_pool,
            "known_spells": ["Fireball", "Arcane Blast", "Barrier"]
        }

    def get_card_info(self: Self) -> dict:
        """get card informtion"""
        basic_info = super().get_card_info()
        basic_info.update({
            "type": "Elite",
            "health": self.health,
            "attack": self.attack_value,
            "defense": self.defense,
            "total_mana": self.mana_pool
        })
        return basic_info
