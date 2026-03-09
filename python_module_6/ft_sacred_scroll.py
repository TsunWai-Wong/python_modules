import alchemy
import alchemy.elements

def ft_sacred_scroll() -> None:
    """"""
    print("=== Sacred Scroll Mastery ===\n")

    print("Testing direct module access:")
    for name in ["create_fire", "create_water", "create_earth", "create_air"]:
        try:
            create_element = getattr(alchemy.elements, name)
            print(f"alchemy.elements.{name}(): {create_element()}")
        except AttributeError:
            print(f"alchemy.elements.{name}(): AttributeError - not exposed")

    print("\nTesting package-level access (controlled by __init__.py):")
    for name in ["create_fire", "create_water", "create_earth", "create_air"]:
        try:
            create_element = getattr(alchemy, name)
            print(f"alchemy.{name}(): {create_element()}")
        except AttributeError:
            print(f"alchemy.{name}(): AttributeError - not exposed")

    print("\nPackage metadata:")
    print(f"Version: {alchemy.__version__}")
    print(f"Author: {alchemy.__author__}")

if __name__ == "__main__":
    ft_sacred_scroll()
