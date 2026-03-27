from typing import Self
from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex3.GameStrategy import GameStrategy


class AggressiveStrategy(GameStrategy):
    """interface for game strategy"""

    def execute_turn(self: Self, hand: list, battlefield: list) -> dict:
        """execute the turn"""
        current_mana = 5
        game_state = {
            "current_mana": current_mana,
            "battlefield": battlefield,
            "artifacts": []
        }
        cards_played = []
        mana_used = 0
        targets_attacked = ['Enemy Player']
        damage_dealt = 0

        sorted_hand = sorted(hand, key=lambda c: c.cost)
        for card in sorted_hand:
            if current_mana < card.cost:
                break
            cards_played.append(card.name)
            card.play(game_state)
            mana_used += card.cost
            current_mana -= card.cost
            if isinstance(card, CreatureCard):
                damage_dealt += card.attack
            if isinstance(card, SpellCard) and card.effect_type == "damage":
                damage_dealt += 6

        if mana_used == 0:
            targets_attacked = []

        return {
            "cards_played": cards_played,
            "mana_used": mana_used,
            "targets_attacked": targets_attacked,
            "damage_dealt": damage_dealt
        }

    def get_strategy_name(self: Self) -> str:
        """get strategy name"""
        return "AggressiveStrategy"

    def prioritize_targets(self: Self, available_targets: list) -> list:
        """prioritize targets (Enemy Player always comes first)"""
        prioritized = sorted(
            available_targets,
            key=lambda target: str(target).lower() != "enemy player",
        )
        return prioritized
