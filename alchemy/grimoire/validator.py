def validate_ingredients(ingredients: str) -> str:
    elements = ['fire', 'water', 'earth', 'air']
    for ingredient in ingredients.split(' '):
        if ingredient not in elements:
            return f"{ingredients} -INVALID"
    return f"{ingredients} -VALID"