from typing import Self
from random import shuffle
from ex0.Card import Card


class Deck():
    """class of a deck"""
    def __init__(self: Self) -> None:
        self.cards: list[Card] = []

    def add_card(self: Self, card: Card) -> None:
        """add a card to the deck"""
        if not Card or not isinstance(card, Card):
            raise TypeError("Only Card instances can be added to the deck")
        self.cards.append(card)

    def remove_card(self: Self, card_name: str) -> bool:
        """remove card(s) with particular name"""
        original_len = len(self.cards)
        self.cards = [
            card
            for card in self.cards
            if card.name != card_name
        ]
        return original_len != len(self.cards)

    def shuffle(self: Self) -> None:
        """shuffle the deck"""
        shuffle(self.cards)

    def draw(self: Self) -> Card:
        """draw a card"""
        if not self.cards:
            raise Exception("Error: there is no card"
                            " in the deck")
        card = self.cards.pop()
        return card

    def get_deck_stats(self: Self) -> dict:
        """get the deck statistics"""
        num_cards = len(self.cards)
        num_creature = sum([1 for card in self.cards
                            if card.get_card_info()["type"] == "Creature"])
        num_spell = sum([1 for card in self.cards
                         if card.get_card_info()["type"] == "Spell"])
        num_artifact = sum([1 for card in self.cards
                            if card.get_card_info()["type"] == "Artifact"])
        average_cost = sum([card.cost for card in self.cards]) / num_cards
        rounded_avg_cost = int(average_cost * 10 + 0.5) / 10
        return {
            "total_cards": num_cards,
            "creatures": num_creature,
            "spells": num_spell,
            "artifacts": num_artifact,
            "avg_cost": rounded_avg_cost
        }
