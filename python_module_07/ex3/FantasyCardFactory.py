import random
from typing import Self
from ex0.Card import Card
from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex3.CardFactory import CardFactory


class FantasyCardFactory(CardFactory):
    """interface of card factory"""
    def __init__(self: Self) -> None:
        self._creature_templates = [
            ("Fire Dragon", 5, "Legendary", 7, 5),
            ("Goblin Warrior", 2, "Common", 2, 2),
        ]
        self._spell_templates = [
            ("Lightning Bolt", 3, "Rare", "damage"),
            ("Frost Shield", 2, "Common", "buff"),
        ]
        self._artifact_templates = [
            ("Mana Ring", 2, "Rare", 3, "+1 mana per turn"),
            ("Ancient Staff", 4, "Legendary", 4, "+2 spell damage"),
        ]

    def create_creature(self: Self,
                        name_or_power: str | int | None = None) -> Card:
        """create creature card"""
        if isinstance(name_or_power, str):
            filtered_creature = [c
                                 for c in self._creature_templates
                                 if name_or_power.lower()
                                 in c[0].lower().split()]
            if filtered_creature:
                return CreatureCard(*filtered_creature[0])
        elif isinstance(name_or_power, int):
            return CreatureCard(
                name="Custom Beast",
                cost=max(1, name_or_power // 2),
                rarity="Rare",
                attack=max(1, name_or_power),
                health=max(1, name_or_power + 1),
            )
        selected = random.choice(self._creature_templates)
        return CreatureCard(*selected)

    def create_spell(self: Self,
                     name_or_power: str | int | None = None) -> Card:
        """create spell card"""
        if isinstance(name_or_power, str):
            filtered_spell = [c for c in self._spell_templates
                              if name_or_power.lower() == c[0].lower()]
            if filtered_spell:
                return SpellCard(*filtered_spell[0])
        elif isinstance(name_or_power, int):
            return SpellCard(
                name="Arcane Burst",
                cost=max(1, name_or_power // 2),
                rarity="Rare",
                effect_type="damage",
            )
        selected = random.choice(self._spell_templates)
        return SpellCard(*selected)

    def create_artifact(self: Self,
                        name_or_power: str | int | None = None) -> Card:
        """create artifact card"""
        if isinstance(name_or_power, str):
            filtered_artifact = [c for c in self._artifact_templates
                                 if name_or_power.lower() == c[0].lower()]
            if filtered_artifact:
                return ArtifactCard(*filtered_artifact[0])
        elif isinstance(name_or_power, int):
            return ArtifactCard(
                name="Arcane Burst",
                cost=max(1, name_or_power // 2),
                rarity="Rare",
                effect_type="damage",
            )
        selected = random.choice(self._artifact_templates)
        return ArtifactCard(*selected)

    def create_themed_deck(self: Self, size: int) -> dict:
        """create themed deck"""
        result = {"theme": "fantasy", "cards": [], "size": 0}
        if size <= 0:
            return result

        types = ["creature", "spell", "artifact"]
        for _ in range(size):
            choice = random.choice(types)
            if choice == "creature":
                result["cards"].append(self.create_creature())
            elif choice == "spell":
                result["cards"].append(self.create_spell())
            elif choice == "artifact":
                result["cards"].append(self.create_artifact())
            result["size"] += 1
        return result

    def get_supported_types(self: Self) -> dict:
        """get supported types"""
        return {
            "creatures": ["dragon", "goblin"],
            "spells": ["fireball", "lightning", "frost"],
            "artifacts": ["mana_ring", "ancient_staff"],
        }
