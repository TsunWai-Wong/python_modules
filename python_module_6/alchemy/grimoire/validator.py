def validate_ingredients(ingredients: str) -> str:
    """"""
    ingredients_list = ingredients.split()
    for iterm in ingredients_list:
        if iterm not in ["fire", "water", "earth", "air"]:
            return f"{ingredients} - INVALID"
    return f"{ingredients} - VALID"