from functools import reduce, partial, lru_cache, singledispatch
from operator import add, mul
from typing import Callable, Any


def spell_reducer(spells: list[int], operation: str) -> int:
    if not spells:
        return 0
    if operation == "add":
        return reduce(add, spells)
    elif operation == "multiply":
        return reduce(mul, spells)
    elif operation == "max":
        return reduce(max, spells)
    elif operation == "min":
        return reduce(min, spells)
    else:
        raise ValueError("error: the operation is not registered")


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    fire_enchant = partial(base_enchantment, power=50, element="fire")
    water_enchant = partial(base_enchantment, power=50, element="water")
    air_enchant = partial(base_enchantment, power=50, element="air")
    return {"fire_enchant": fire_enchant, "water_enchant": water_enchant,
            "air_enchant": air_enchant}


@lru_cache
def memoized_fibonacci(n: int) -> int:
    if n < 0:
        raise ValueError("Only non-negative integer is accepted")
    elif n <= 1:
        return n
    else:
        return memoized_fibonacci(n - 2) + memoized_fibonacci(n - 1)


def spell_dispatcher() -> Callable[[Any], str]:
    @singledispatch
    def cast(spell: Any) -> str:
        return "Unknown spell type"

    @cast.register(int)
    def _(damage_spell: int) -> str:
        return f"Damage spell: {damage_spell} damage"

    @cast.register(str)
    def _(enchantment: str) -> str:
        return f"Enchantment: {enchantment}"

    @cast.register(list)
    def _(multi_cast: list) -> str:
        return f"Multi-cast: {len(multi_cast)} spells"

    return cast


def main() -> None:
    print("\nTesting spell reducer...")
    try:
        print(f'Sum: {spell_reducer([10, 20, 30, 40], "add")}')
        print(f'Product: {spell_reducer([10, 20, 30, 40], "multiply")}')
        print(f'Max: {spell_reducer([10, 20, 30, 40], "max")}')
    except Exception as e:
        print(e)

    print("\nTesting partial enchanter...")
    try:
        def base_function(power: int, element: str, target: str) -> str:
            return f"Creates {element} element for {target} with {power} HP"
        enchanted_functions = partial_enchanter(base_function)
        print(enchanted_functions["fire_enchant"](target="Dragon"))
        print(enchanted_functions["water_enchant"](target="Dragon"))
        print(enchanted_functions["air_enchant"](target="Dragon"))
    except Exception as e:
        print(e)

    print("\nTesting memoized fibonacci...")
    try:
        print(f"Fib(0): {memoized_fibonacci(0)}")
        print(f"Fib(1): {memoized_fibonacci(1)}")
        print(f"Fib(10): {memoized_fibonacci(10)}")
        print(f"Fib(15): {memoized_fibonacci(15)}")
        print(memoized_fibonacci.cache_info())
    except Exception as e:
        print(e)

    print("\nTesting spell dispatcher...")
    try:
        dispathcer = spell_dispatcher()
        print(dispathcer(42))
        print(dispathcer("fireball"))
        print(dispathcer(["fireball", "heal", "fireball"]))
        print(dispathcer(42.2))
    except Exception as e:
        print(e)


if __name__ == "__main__":
    main()
