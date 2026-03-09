from .basic import lead_to_gold
from ..potions import healing_potion

def philosophers_stone() -> str:
    """"""
    res_1 = lead_to_gold()
    res_2 = healing_potion()
    return f"Philosopher's stone created using {res_1} and {res_2}"


def elixir_of_life() -> str:
    """"""
    return "Elixir of life: eternal youth achieved!"