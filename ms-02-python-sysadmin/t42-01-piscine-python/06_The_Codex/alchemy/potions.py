from elements import create_fire, create_water
from .elements import create_air, create_earth


def healing_potion() -> str:
    """Return the healing potion, made from earth and air."""
    return (f"Healing potion brewed with '{create_earth()}' "
            f"and '{create_air()}'")


def strength_potion() -> str:
    """Return the strength potion, made from fire and water."""
    return (f"Strength potion brewed with '{create_fire()}' "
            f"and '{create_water()}'")
