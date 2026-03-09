from typing import Callable
import alchemy.elements
from alchemy.elements import create_water
from alchemy.potions import healing_potion as heal
from alchemy.elements import create_fire, create_earth
from alchemy.potions import strength_potion


def safe_print_1(func: Callable) -> None:
    """"""
    try:
        print(f"{func.__module__}.{func.__qualname__}(): {func()}")
    except AttributeError:
        print(f"{func.__module__}.{func.__qualname__}(): "
              "AttributeError - not exposed\n")

def safe_print_2(func: Callable) -> None:
    """"""
    try:
        print(f"{func.__name__}(): {func()}")
    except AttributeError:
        print(f"{func.__name__}(): "
              "AttributeError - not exposed\n")

def ft_import_transmutation() -> None:
    """"""
    print("=== Import Transmutation Mastery ===")

    print("\nMethod 1 - Full module import:")
    safe_print_1(alchemy.elements.create_fire)

    print("\nMethod 2 - Specific function import:")
    safe_print_2(create_water)

    print("\nMethod 3 - Aliased import:")
    safe_print_2(heal)

    print("\nMethod 4 - Multiple imports:")
    safe_print_2(create_earth)
    safe_print_2(create_fire)
    safe_print_2(strength_potion)

    print("\nAll import transmutation methods mastered!")

if __name__ == "__main__":
    ft_import_transmutation()