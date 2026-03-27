from ex0.CreatureCard import CreatureCard


if __name__ == "__main__":
    print("\n=== DataDeck Card Foundation ===")

    print("\nCreatureCard Info:")
    fire_dragon = CreatureCard("Fire Dragon", 5, "Legendary",
                               7, 5)
    print(fire_dragon.get_card_info())

    print("\nPlaying Fire Dragon with 6 mana available:")
    mana = 6
    playable = mana >= fire_dragon.cost
    print(f"Playable: {playable}")
    print(fire_dragon.play({"current_mana": 6}))
