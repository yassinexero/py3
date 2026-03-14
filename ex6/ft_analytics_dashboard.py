def list_comprehension_examples(
    players: list[dict[str, object]]
) -> None:
    print("=== List Comprehension Examples ===")

    high_scorers: list[str] = [
        str(p["name"]) for p in players if int(str(p["score"])) > 2000
    ]
    print(f"High scorers (>2000): {high_scorers}")

    doubled_scores: list[int] = [
        int(str(p["score"])) * 2
        for p in players
        if int(str(p["score"])) > 1000
    ]
    print(f"Scores doubled: {doubled_scores}")

    active_players: list[str] = [
        str(p["name"]) for p in players if p["active"]
    ]
    print(f"Active players: {active_players}")


def dict_comprehension_examples(
    players: list[dict[str, object]]
) -> None:
    print("\n=== Dict Comprehension Examples ===")

    player_scores: dict[str, int] = {
        str(p["name"]): int(str(p["score"])) for p in players
    }
    print(f"Player scores: {player_scores}")

    score_categories: dict[str, int] = {
        "high": len([p for p in players if int(str(p["score"])) >= 2000]),
        "medium": len(
            [p for p in players if 1500 <= int(str(p["score"])) < 2000]
        ),
        "low": len([p for p in players if int(str(p["score"])) < 1500]),
    }
    print(f"Score categories: {score_categories}")

    achievement_counts: dict[str, int] = {
        str(p["name"]): len(list(p["achievements"])) for p in players
    }
    print(f"Achievement counts: {achievement_counts}")


def set_comprehension_examples(
    players: list[dict[str, object]]
) -> None:
    print("\n=== Set Comprehension Examples ===")

    unique_players: set[str] = {str(p["name"]) for p in players}
    print(f"Unique players: {unique_players}")

    unique_achievements: set[str] = {
        achievement
        for p in players
        for achievement in list(p["achievements"])
    }
    print(f"Unique achievements: {unique_achievements}")

    active_regions: set[str] = {
        str(p["region"]) for p in players if p["active"]
    }
    print(f"Active regions: {active_regions}")


def combined_analysis(
    players: list[dict[str, object]]
) -> None:
    print("\n=== Combined Analysis ===")

    total_players: int = len({str(p["name"]) for p in players})
    print(f"Total players: {total_players}")

    all_achievements: set[str] = {
        a for p in players for a in list(p["achievements"])
    }
    print(f"Total unique achievements: {len(all_achievements)}")

    scores: list[int] = [int(str(p["score"])) for p in players]
    average: float = sum(scores) / len(scores)
    print(f"Average score: {average}")

    player_scores: dict[str, int] = {
        str(p["name"]): int(str(p["score"])) for p in players
    }
    achievement_counts: dict[str, int] = {
        str(p["name"]): len(list(p["achievements"])) for p in players
    }
    top_name: str = ""
    top_score: int = -1
    for name, score in player_scores.items():
        if score > top_score:
            top_score = score
            top_name = name
    print(
        f"Top performer: {top_name} "
        f"({player_scores[top_name]} points, "
        f"{achievement_counts[top_name]} achievements)"
    )


if __name__ == "__main__":
    print("=== Game Analytics Dashboard ===\n")

    players: list[dict[str, object]] = [
        {
            "name": "alice",
            "score": 2300,
            "active": True,
            "region": "north",
            "achievements": ["first_kill", "level_10", "boss_slayer",
                             "speed_demon", "collector"],
        },
        {
            "name": "bob",
            "score": 1800,
            "active": True,
            "region": "east",
            "achievements": ["first_kill", "level_10", "treasure_hunter"],
        },
        {
            "name": "charlie",
            "score": 2150,
            "active": True,
            "region": "central",
            "achievements": ["level_10", "boss_slayer", "perfectionist",
                             "speed_demon", "treasure_hunter",
                             "first_kill", "collector"],
        },
        {
            "name": "diana",
            "score": 2050,
            "active": False,
            "region": "north",
            "achievements": ["first_kill", "level_10"],
        },
    ]

    list_comprehension_examples(players)
    dict_comprehension_examples(players)
    set_comprehension_examples(players)
    combined_analysis(players)
