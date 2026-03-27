from typing import Self
from ex0.Card import Card
from ex2.Combatable import Combatable
from ex4.Rankable import Rankable


class TournamentCard(Card, Combatable, Rankable):
    """class of a Tournament card"""
    def __init__(self: Self, name: str, cost: int, rarity: str,
                 health: int, attack: int, defend: int, rating: int) -> None:
        super().__init__(name, cost, rarity)
        if rating < 0:
            raise ValueError("error: rating must be non-negative")
        if health < 0:
            raise ValueError("error: health must be non-negative")
        if attack < 0:
            raise ValueError("error: attack must be non-negative")
        self.health = health
        self.attack_value = attack
        self.defense = defend
        self.base_rating = rating
        self.win_time = 0
        self.loss_time = 0

    def play(self: Self, game_state: dict) -> dict:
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

    def attack(self: Self, target: Card) -> dict:
        """attack another card"""
        if not target or not isinstance(target, Card):
            raise TypeError("error: the target must be a card")
        return {
            "attacker": self.name,
            "target": target.name,
            "damage": self.attack_value,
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

    def calculate_rating(self: Self) -> int:
        """calculate the current rating"""
        rating = self.base_rating + 16 * self.win_time - 16 * self.loss_time
        return max(rating, 0)

    def update_wins(self: Self, wins: int) -> None:
        """update winning records"""
        if wins < 0:
            raise ValueError("error: wins must be positive")
        self.win_time += wins

    def update_losses(self: Self, losses: int) -> None:
        """update lossing records"""
        if losses < 0:
            raise ValueError("error: losses must be positive")
        self.loss_time += losses

    def get_rank_info(self: Self) -> dict:
        """get ranking information"""
        return {
            "rating": self.calculate_rating(),
            "wins": self.win_time,
            "losses": self.loss_time,
        }

    def get_tournament_stats(self: Self) -> dict:
        """get tournament statistics"""
        info = self.get_card_info()
        info.update(self.get_rank_info())
        info.update(self.get_combat_stats())
        info["record"] = f"{self.win_time}-{self.loss_time}"
        return info
