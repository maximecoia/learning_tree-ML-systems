from .dark_validator import validate_ingredients


def dark_spell_allowed_ingredients() -> list[str]:
    """Return the ingredients a dark spell accepts."""
    return ["bats", "frogs", "arsenic", "eyeball"]


def dark_spell_record(spell_name: str, ingredients: str) -> str:
    """Check a dark spell and say if it is recorded or rejected."""
    validation: str = validate_ingredients(ingredients)
    if validation.endswith("INVALID"):
        return f"Spell rejected: {spell_name} ({validation})"
    return f"Spell recorded: {spell_name} ({validation})"
