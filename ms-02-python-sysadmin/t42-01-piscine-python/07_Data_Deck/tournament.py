#!/usr/bin/env python3
from ex0 import AquaFactory, CreatureFactory, FlameFactory
from ex0.creature import Creature
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex2 import (AggressiveStrategy, BattleStrategy, DefensiveStrategy,
                 NormalStrategy, StrategyError)

Opponent = tuple[CreatureFactory, BattleStrategy]


def battle(opponents: list[Opponent]) -> None:
    """Make every opponent fight every other once, by its own strategy."""
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    cards: list[tuple[Creature, BattleStrategy]] = [
        (factory.create_base(), strategy) for factory, strategy in opponents
    ]
    for i, (first, first_strategy) in enumerate(cards):
        for second, second_strategy in cards[i + 1:]:
            print()
            print("* Battle *")
            print(first.describe())
            print("vs.")
            print(second.describe())
            print("now fight!")
            try:
                actions: list[str] = (
                    first_strategy.act(first) + second_strategy.act(second)
                )
            except StrategyError as error:
                print(f"Battle error, aborting tournament: {error}")
                return
            for action in actions:
                print(action)


def main() -> None:
    """Run the basic, error and multiple tournaments."""
    normal: NormalStrategy = NormalStrategy()
    aggressive: AggressiveStrategy = AggressiveStrategy()
    defensive: DefensiveStrategy = DefensiveStrategy()
    flame: FlameFactory = FlameFactory()
    aqua: AquaFactory = AquaFactory()
    healing: HealingCreatureFactory = HealingCreatureFactory()
    transform: TransformCreatureFactory = TransformCreatureFactory()
    tournaments: list[tuple[str, str, list[Opponent]]] = [
        (
            "basic",
            "[ (Flameling+Normal), (Healing+Defensive) ]",
            [(flame, normal), (healing, defensive)],
        ),
        (
            "error",
            "[ (Flameling+Aggressive), (Healing+Defensive) ]",
            [(flame, aggressive), (healing, defensive)],
        ),
        (
            "multiple",
            "[ (Aquabub+Normal), (Healing+Defensive), "
            "(Transform+Aggressive) ]",
            [(aqua, normal), (healing, defensive), (transform, aggressive)],
        ),
    ]
    for number, (kind, lineup, opponents) in enumerate(tournaments):
        if number:
            print()
        print(f"Tournament {number} ({kind})")
        print(lineup)
        battle(opponents)


if __name__ == "__main__":
    main()
