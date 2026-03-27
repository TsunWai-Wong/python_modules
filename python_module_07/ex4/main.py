from ex4.TournamentPlatform import TournamentPlatform
from ex4.TournamentCard import TournamentCard


if __name__ == "__main__":
    try:
        print("\n=== DataDeck Tournament Platform ===")

        print("\nRegistering Tournament Cards...")
        platform = TournamentPlatform()

        fire_dragon = TournamentCard(
            name="Fire Dragon",
            cost=5,
            rarity="Legendary",
            health=6,
            attack=7,
            defend=0,
            rating=1200,
        )
        ice_wizard = TournamentCard(
            name="Ice Wizard",
            cost=4,
            rarity="Rare",
            health=5,
            attack=5,
            defend=0,
            rating=1150,
        )

        dragon_id = platform.register_card(fire_dragon)
        print(f"\n{fire_dragon.name} "
              f"(ID: {dragon_id}):\n"
              "- Interfaces: [Card, Combatable, Rankable]\n"
              f"- Rating: {fire_dragon.calculate_rating()}\n"
              f"- Record: {fire_dragon.get_tournament_stats().get('record')}"
              )

        wizard_id = platform.register_card(ice_wizard)
        print(f"\n{ice_wizard.name}"
              f"(ID: {wizard_id}):\n"
              "- Interfaces: [Card, Combatable, Rankable]\n"
              f"- Rating: {ice_wizard.calculate_rating()}\n"
              f"- Record: {ice_wizard.get_tournament_stats().get('record')}"
              )

        print("\nCreating tournament match...")
        print('Match result: '
              f'{platform.create_match("dragon_001", "wizard_001")}')

        print("\nTournament Leaderboard:")
        leaderbaord = platform.get_leaderboard()
        i = 1
        for entry in leaderbaord:
            print(f"{i}. {entry['name']}"
                  f"- Rating: {entry['rating']} ({entry['record']})")

        print("\nPlatform Report:")
        print(platform.generate_tournament_report())

        print("\n=== Tournament Platform Successfully Deployed! ===")
        print("All abstract patterns working together harmoniously!")

    except Exception as e:
        print(e)
