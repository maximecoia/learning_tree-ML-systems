#!/usr/bin/env python3
from ex1 import HealingCreatureFactory, TransformCreatureFactory


def test_healing(factory: HealingCreatureFactory) -> None:
    """Show base and evolved creatures, each healing after its attack."""
    print("Testing Creature with healing capability")
    base = factory.create_base()
    print("base:")
    print(base.describe())
    print(base.attack())
    print(base.heal())
    evolved = factory.create_evolved()
    print("evolved:")
    print(evolved.describe())
    print(evolved.attack())
    print(evolved.heal())


def test_transform(factory: TransformCreatureFactory) -> None:
    """Show base and evolved creatures, each transforming and reverting."""
    print("Testing Creature with transform capability")
    base = factory.create_base()
    print("base:")
    print(base.describe())
    print(base.attack())
    print(base.transform())
    print(base.attack())
    print(base.revert())
    evolved = factory.create_evolved()
    print("evolved:")
    print(evolved.describe())
    print(evolved.attack())
    print(evolved.transform())
    print(evolved.attack())
    print(evolved.revert())


def main() -> None:
    """Run the healing test, then the transform test."""
    test_healing(HealingCreatureFactory())
    print()

    test_transform(TransformCreatureFactory())


if __name__ == "__main__":
    main()
