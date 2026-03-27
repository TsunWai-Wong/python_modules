from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex1.Deck import Deck

if __name__ == "__main__":
    try:
        print("\n=== DataDeck Deck Builder ===")

        game_state = {"current_mana": 100}

        print("\nBuilding deck with different card types...")
        creature_0 = CreatureCard("Fire Dragon", 5, "Legendary",
                                  attack=7, health=5)
        spell_0 = SpellCard("Lightning Bolt", 3, "Rare",
                            effect_type="damage")
        artifact_0 = ArtifactCard("Mana Crystal", 2, "Common",
                                  durability=3,
                                  effect="Permanent: +1 mana per turn")
        deck = Deck()
        deck.add_card(creature_0)
        deck.add_card(spell_0)
        deck.add_card(artifact_0)
        print(f"Deck stats: {deck.get_deck_stats()}")

        print("\nDrawing and playing cards:")

        for _ in range(3):
            deck.shuffle()
            card_drawn = deck.draw()
            print(f"\nDrew: {card_drawn.name}"
                  f"({card_drawn.get_card_info()['type']})")
            play_result = card_drawn.play(game_state)
            print(f"Play result: {play_result}")

        print("\nPolymorphism in action: Same interface, "
              "different card behaviors!")
    except Exception as e:
        print(e)
