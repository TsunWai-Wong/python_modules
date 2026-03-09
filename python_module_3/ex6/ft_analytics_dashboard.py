def list_comprehension(data: list) -> None:
    """"""
    print("\n=== List Comprehension Examples ===")
    try:
        high_scorers = [i["name"] for i in data if i["score"] > 2000]
        print(f"High scorers (>2000): {high_scorers}")
        scores_doubled = [i["score"] * 2 for i in data]
        print(f"Scores doubled: {scores_doubled}")
        active_players = [i["name"] for i in data if i["active"]]
        print(f"Active players: {active_players}")
    except Exception as e:
        print(e)


def dict_comprehension(data: list) -> None:
    """"""
    print("\n=== Dict Comprehension Examples ===")
    try:
        player_scores = {i["name"]: i["score"] for i in data}
        print(f"Player scores: {player_scores}")
        score_categories_list = [
            ("high" if i["score"] > 2000
            else "medium" if i["score"] > 200
            else "low") for i in data
        ]
        score_categories = {cat: sum(1 for i in score_categories_list if i == cat)
                            for cat in ["high", "medium", "low"]}
        print(f"Score categories: {score_categories}")
        achievement_count = {i["name"]: sum(1 for a in i["achievements"]) for i in data}
        print(f"Achievement counts: {achievement_count}")
    except Exception as e:
        print(e)    

def set_comprehension(data: list) -> None:
    """"""
    print("\n=== Set Comprehension Examples ===")
    try:
        unique_players = {i["name"] for i in data}
        print(f"Unique players: {unique_players}")
        unique_achievements = {ach for i in data for ach in i["achievements"]}
        print(f"Unique achievements: {unique_achievements}")
        active_regions = {i["region"] for i in data}
        print(f"Active regions: {active_regions}")
    except Exception as e:
        print(e)    


def analyze(data: list) -> None:
    try:
        print("\n=== Combined Analysis ===")
        print(f"Total players: {len(data)}")
        num_unique_achievements = len({ach for i in data for ach in i["achievements"]})
        print(f"Total unique achievements: {num_unique_achievements}")
        total_scores = sum([i["score"] for i in data])
        print(f"Average score: {total_scores / len(data)}")
        sorted_data = sorted(data, key=lambda i:i["score"], reverse=True)
        print(f"Top performer: {sorted_data[0]['name']} ({sorted_data[0]['score']} points, {len(sorted_data[0]['achievements'])} achievements)")
    except Exception as e:
        print(e)


def ft_analytics_dashboard():
    game_data = [
        {
            "name": "alice",
            "score": 2300,
            "region": "north",
            "achievements": ["first_kill", "level_10",
                                "boss_slayer", "treasure_hunter",
                                "speed_demon"],
            "active": True
        },
        {
            "name": "bob",
            "score": 1800,
            "region": "east",
            "achievements": ["first_kill", "level_10", "collector"],
            "active": True
        },
        {
            "name": "charlie",
            "score": 2150,
            "region": "north",
            "achievements": ["first_kill", "level_10", "boss_slayer",
                                "perfectionist", "treasure_hunter",
                                "speed_demon", "raid_master"],
            "active": True
        },
        {
            "name": "diana",
            "score": 2050,
            "region": "central",
            "achievements": ["first_kill", "level_10"],
            "active": False
        }
    ]
    print("=== Game Analytics Dashboard ===")
    list_comprehension(game_data)
    dict_comprehension(game_data)
    set_comprehension(game_data)
    analyze(game_data)


if __name__ == "__main__":

    ft_analytics_dashboard()