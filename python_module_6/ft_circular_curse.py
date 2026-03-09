from typing import Callable
from alchemy.grimoire.validator import validate_ingredients
from alchemy.grimoire.spellbook import record_spell

def safe_print(func: Callable, ingredients: str) -> None:
    """"""
    try:
        print(f'{func.__name__}("{ingredients}"): '
              f"{func(ingredients)}")
    
    except AttributeError:
        print(f'{func.__name__}("{ingredients}"): '
              "AttributeError - not exposed\n")


# What is the type hint
def safe_print_2(func: Callable, spell: str, ingredients:str) -> None:
    """"""
    try:
        print(f'{func.__name__}("{spell}", "{ingredients}"): {func(spell, ingredients)}')
    
    except AttributeError:
        print(f'{func.__name__}("{spell}", "{ingredients}"): '
              "AttributeError - not exposed\n")


def ft_circular_curse() -> None:
    """"""
    print("\n=== Circular Curse Breaking ===")

    print("\nTesting ingredient validation:")
    safe_print(validate_ingredients, "fire air")
    safe_print(validate_ingredients, "dragon scales")
    
    print("\nTesting spell recording with validation:")
    safe_print_2(record_spell, "Fireball", "fire air")
    safe_print_2(record_spell, "Dark Magic", "shadow")

    print("\nTesting late import technique:")
    safe_print_2(record_spell, "Lightning", "air")

    print("\nCircular dependency curse avoided using late imports!")
    print("All spells processed safely!")

if __name__ == "__main__":
    ft_circular_curse()

    
