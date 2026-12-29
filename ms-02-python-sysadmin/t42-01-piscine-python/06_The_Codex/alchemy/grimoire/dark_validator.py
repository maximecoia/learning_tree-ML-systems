from .dark_spellbook import dark_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    """Mark the ingredients of a dark spell as VALID or INVALID."""
    lowered: str = ingredients.lower()
    if any(allowed in lowered
           for allowed in dark_spell_allowed_ingredients()):
        return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
