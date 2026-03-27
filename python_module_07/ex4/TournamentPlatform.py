from typing import Self
from ex4.TournamentCard import TournamentCard


class TournamentPlatform():
    """class of Tournament Platform"""
    def __init__(self: Self) -> None:
        self.cards = {}
        self.matches_played = 0
        self._next_id = {}

    def register_card(self: Self, card: TournamentCard) -> str:
        """register card into the system"""
        if not isinstance(card, TournamentCard):
            raise TypeError("Only TournamentCard instances can be registered")
        name = card.name.split()[-1].lower()
        id_num = self._next_id.get(name)
        if id_num:
            id_str = f"{id_num:03d}"
            self._next_id.update({name: id_num + 1})
        else:
            id_str = "001"
            self._next_id.update({name: 2})
        id = f"{name}_{id_str}"
        self.cards.update({id: card})
        return id

    def create_match(self: Self, card1_id: str, card2_id: str) -> dict:
        """create a match"""
        if card1_id not in self.cards or card2_id not in self.cards:
            raise ValueError("error: not all tournament cards are registered")

        card1 = self.cards.get(card1_id)
        card2 = self.cards.get(card2_id)
        card1_power = card1.health + card1.attack_value
        card2_power = card2.health + card2.attack_value
        self.matches_played += 1

        if card1_power >= card2_power:
            winner_id = card1_id
            losser_id = card2_id
            card1.update_wins(1)
            card2.update_losses(1)
            winner_rating = card1.calculate_rating()
            losser_rating = card2.calculate_rating()
        else:
            winner_id = card2_id
            losser_id = card1_id
            card2.update_wins(1)
            card1.update_losses(1)
            winner_rating = card2.calculate_rating()
            losser_rating = card1.calculate_rating()
        return {
            'winner': winner_id, 'loser': losser_id,
            'winner_rating': winner_rating, 'loser_rating': losser_rating
            }

    def get_leaderboard(self: Self) -> list:
        """get the leaderboard"""
        result = []
        ordered_list = sorted(self.cards.values(),
                              key=lambda card: card.calculate_rating(),
                              reverse=True)
        for card in ordered_list:
            result.append(
                {
                    "name": card.name,
                    "rating": card.calculate_rating(),
                    "record": card.get_tournament_stats().get("record")
                }
            )
        return result

    def generate_tournament_report(self: Self) -> dict:
        """generate a report """
        num_cards = len(self.cards)
        if num_cards == 0:
            avg_rating = 0
        else:
            total_rating = sum([self.cards[card].calculate_rating()
                                for card in self.cards])
            avg_rating = int(round(total_rating / num_cards))

        return {
            'total_cards': num_cards,
            'matches_played': self.matches_played,
            'avg_rating': avg_rating,
            'platform_status': 'active'
            }
