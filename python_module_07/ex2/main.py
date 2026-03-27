from ex2.EliteCard import EliteCard


if __name__ == "__main__":
    try:
        print("\n=== DataDeck Ability System ===")

        elite = EliteCard("Arcane Warrior", 10, "Legendary",
                          10, 5, 3, 8)
        enemy_1 = EliteCard("Enemy1", 10, "Legendary",
                            10, 5, 3, 4)
        enemy_2 = EliteCard("Enemy2", 10, "Legendary",
                            10, 5, 3, 4)
        game_state = {"current_mana": 100}

        print("\nEliteCard capabilities:")
        for class_obj in EliteCard.__mro__:
            if class_obj is EliteCard:
                continue

            methods = [method for method in dir(class_obj)
                       if callable(getattr(class_obj, method))
                       and not method.startswith("__")
                       ]
            if methods:
                print(f"- {class_obj.__name__}: {methods}")

        print(f"\nPlaying {elite.name} "
              f"({elite.get_card_info()["type"]} Card):")

        print("\nCombat phase:")
        print(f"Attack result: {elite.attack(enemy_1)}")
        print(f"Defense result: {elite.defend(enemy_1.attack_value)}")

        print("\nMagic phase:")
        print(f"Spell cast: {elite.cast_spell('Fireball',
                                              [enemy_1.name, enemy_2.name])}")
        print(f"Mana channel: {elite.channel_mana(3)}")

        print("\nMultiple interface implementation successful!")

    except Exception as e:
        print(e)
