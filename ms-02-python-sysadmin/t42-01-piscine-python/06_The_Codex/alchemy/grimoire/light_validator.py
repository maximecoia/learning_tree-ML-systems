def validate_ingredients(ingredients: str) -> str:
    """Mark the ingredients of a light spell as VALID or INVALID."""
    from .light_spellbook import light_spell_allowed_ingredients

    lowered: str = ingredients.lower()
    if any(allowed in lowered
           for allowed in light_spell_allowed_ingredients()):
        return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
