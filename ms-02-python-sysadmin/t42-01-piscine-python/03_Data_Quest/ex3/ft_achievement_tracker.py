#!/usr/bin/env python3
import random

ACHIEVEMENTS: list[str] = [
    "Crafting Genius", "World Savior", "Master Explorer", "Collector Supreme",
    "Untouchable", "Boss Slayer", "Strategist", "Unstoppable", "Speed Runner",
    "Survivor", "Treasure Hunter", "First Steps", "Sharp Mind",
    "Hidden Path Finder", "Night Owl", "Pacifist", "Sharpshooter",
    "Dragon Tamer", "Lore Keeper", "Puzzle Solver", "Iron Will",
    "Lucky Strike", "Team Player", "Lone Wolf", "Perfectionist",
    "Early Bird", "Merchant Prince", "Ghost Walker", "Combo Master",
    "Last Stand",
]
PLAYERS: list[str] = ["Alice", "Bob", "Charlie", "Dylan"]


def gen_player_achievements() -> set[str]:
    """Return a random set of achievements unlocked by a player."""
    count: int = random.randint(13, 17)
    return set(random.sample(ACHIEVEMENTS, count))


def main() -> None:
    """Show the achievements of four players and compare them."""
    print("=== Achievement Tracker System ===")
    print()

    players: list[tuple[str, set[str]]] = []
    for name in PLAYERS:
        unlocked: set[str] = gen_player_achievements()
        players.append((name, unlocked))
        print(f"Player {name}: {unlocked}")
    print()

    distinct: set[str] = set()
    common: set[str] = set(ACHIEVEMENTS)
    for _, unlocked in players:
        distinct = distinct.union(unlocked)
        common = common.intersection(unlocked)
    print(f"All distinct achievements: {distinct}")
    print()
    print(f"Common achievements: {common}")
    print()

    for name, unlocked in players:
        others: set[str] = set()
        for other, theirs in players:
            if other != name:
                others = others.union(theirs)
        print(f"Only {name} has: {unlocked.difference(others)}")
    print()

    for name, unlocked in players:
        missing: set[str] = set(ACHIEVEMENTS).difference(unlocked)
        print(f"{name} is missing: {missing}")


if __name__ == "__main__":
    main()
