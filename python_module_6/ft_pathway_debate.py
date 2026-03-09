from typing import Callable
from alchemy.transmutation.basic import lead_to_gold, stone_to_gem
# from .alchemy.transmutation.advanced import philosophers_stone
import alchemy.transmutation

# What is the type hint
def safe_print(func: Callable) -> None:
    """"""
    try:
        print(f"{func.__name__}: {func()}")
    
    except AttributeError:
        print(f"{func.__name__}(): "
              "AttributeError - not exposed\n")

def safe_print2(func: Callable) -> None:
    """"""
    try:
        print(f"alchemy.transmutation.{func.__qualname__}(): {func()}")
    
    except AttributeError:
        print(f"alchemy.transmutation.{func.__qualname__}(): "
              "AttributeError - not exposed\n")

def ft_pathway_debate() -> None:
    """"""
    print("\n=== Pathway Debate Mastery ===")

    print("\nTesting Absolute Imports (from basic.py):")
    safe_print(lead_to_gold)
    safe_print(stone_to_gem)

    print("\nTesting Relative Imports (from advanced.py):")
    # safe_print(philosophers_stone)


    print("\nTesting Package Access:")
    safe_print2(alchemy.transmutation.lead_to_gold)
    safe_print2(alchemy.transmutation.philosophers_stone)

    print("\nBoth pathways work! Absolute: clear, Relative: concise")

if __name__ == "__main__":
    ft_pathway_debate()