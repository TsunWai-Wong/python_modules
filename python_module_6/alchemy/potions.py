from .elements import create_earth, create_air, create_water, create_fire

def healing_potion() -> str:
    """"""
    element_1 = create_fire()
    element_2 = create_water()
    return f"Healing potion brewed with {element_1} and {element_2}"


def strength_potion() -> str:
    """"""
    element_1 = create_earth()
    element_2 = create_fire()
    return f"Strength potion brewed with {element_1} and {element_2}"


def invisibility_potion() -> str:
    """"""
    element_1 = create_air()
    element_2 = create_water()
    return f"Invisibility potion brewed with {element_1} and {element_2}"


def wisdom_potion() -> str:
    """"""
    element_1 = create_air()
    element_2 = create_water()
    element_3 = create_fire()
    element_4 = create_earth()
    return f"Wisdom potion brewed with {element_1}, {element_2}, {element_3} and {element_4}"