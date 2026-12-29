#!/usr/bin/env python3
from ex0 import AquaFactory, CreatureFactory, FlameFactory
from ex0.creature import Creature


def test_factory(factory: CreatureFactory) -> None:
    """Describe and attack with the base and the evolved creature."""
    print("Testing factory")
    for creature in (factory.create_base(), factory.create_evolved()):
        print(creature.describe())
        print(creature.attack())


def test_battle(first: CreatureFactory, second: CreatureFactory) -> None:
    """Make the two base creatures fight."""
    print("Testing battle")
    one: Creature = first.create_base()
    two: Creature = second.create_base()
    print(one.describe())
    print("vs.")
    print(two.describe())
    print("fight!")
    print(one.attack())
    print(two.attack())


def main() -> None:
    """Create the two factories and run the three tests."""
    flame: FlameFactory = FlameFactory()
    aqua: AquaFactory = AquaFactory()
    test_factory(flame)
    print()

    test_factory(aqua)
    print()

    test_battle(flame, aqua)


if __name__ == "__main__":
    main()
