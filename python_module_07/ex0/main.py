from ex0.CreatureCard import CreatureCard


if __name__ == "__main__":
    try:
        print("\n=== DataDeck Card Foundation ===")
        print("\nTesting Abstract Base Class Design:")

        print("\nCreatureCard Info:")
        fire_dragon = CreatureCard(
                "Fire Dragon",
                cost=5,
                rarity="Legendary",
                attack=7,
                health=5,
            )
        goblin_warrior = CreatureCard(
                "Goblin Warrior",
                cost=5,
                rarity="Rare",
                attack=1,
                health=5,
            )
        print(fire_dragon.get_card_info())

        print("\nPlaying Fire Dragon with 6 mana available:")
        mana = 6
        playable = mana >= fire_dragon.cost
        print(f"Playable: {playable}")
        print(f'Play result: {fire_dragon.play({"current_mana": 6})}')

        print("\nFire Dragon attacks Goblin Warrior:")
        print(f'Attack result: {fire_dragon.attack_target(goblin_warrior)}')

        print("\nTesting insufficient mana (3 available):")
        mana = 3
        playable = mana >= fire_dragon.cost
        print(f"Playable: {playable}")

        print("\nAbstract pattern successfully demonstrated!")

    except Exception as e:
        print(e)
