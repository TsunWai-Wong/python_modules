

def analyze(players) -> None:
    """"""
    print("=== Achievement Analytics ===")
    
    union_set = set()
    for i in players:
        union_set = union_set.union(i[1])
    print(f"All unique achievements: {union_set}")
    print(f"Total unique achievements: {len(union_set)}\n")

    unique_set = union_set
    for i in players:
        unique_set = unique_set.intersection(i[1])
    print(f"Common to all players: {unique_set}")
    
    rare_set = set()
    for achievement in union_set:
        count = 0
        for i in players:
            if achievement in i[1]:
                count += 1
        if count == 1:
            rare_set = rare_set.union({achievement})
    print(f"Rare achievements (1 player): {rare_set}")


def ft_achievement_tracker() -> None:
    """"""
    print("=== Achievement Tracker System ===")
    players = [
        ("alice", {'first_kill', 'level_10', 'treasure_hunter', 'speed_demon'}),
        ("bob", {'first_kill', 'level_10', 'boss_slayer', 'collector'}),
        ("charlie", {'level_10', 'treasure_hunter', 'boss_slayer', 'speed_demon', 'perfectionist'})
    ]
    for i in players:
        print(f"Player {i[0]} achievements: {i[1]}")
    

    print("")
    analyze(players)

    print(f"\nAlice vs Bob common: {players[0][1].intersection(players[1][1])}")
    print(f"Alice unique: {players[0][1].difference(players[1][1])}")
    print(f"Bob unique: {players[1][1].difference(players[0][1])}")

if __name__ == "__main__":
    ft_achievement_tracker()