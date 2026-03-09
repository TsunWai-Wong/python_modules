from alchemy.elements import create_fire, create_earth

def lead_to_gold() -> str:
    """"""
    element = create_fire()
    return f"Lead transmuted to gold using {element}"


def stone_to_gem() -> str:
    """"""
    element = create_earth()
    return f"Stone transmuted to gem using {element}"