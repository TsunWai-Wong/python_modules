from typing import Callable, Any


def mage_counter() -> Callable:
    count = 0

    def stateful_counter() -> int:
        nonlocal count
        count += 1
        return count
    return stateful_counter


def spell_accumulator(initial_power: int) -> Callable:
    total_power = initial_power

    def accumulator(value_added: int) -> int:
        nonlocal total_power
        total_power += value_added
        return total_power
    return accumulator


def enchantment_factory(enchantment_type: str) -> Callable:
    factory_type = ""

    def factory(item_name: str) -> str:
        nonlocal factory_type
        factory_type = enchantment_type
        return f"{factory_type} {item_name}"
    return factory


def memory_vault() -> dict[str, Callable]:
    memory = {}

    def store(key: str, value: Any) -> Any:
        nonlocal memory
        memory = {**memory, key: value}
        return value

    def recall(key: str) -> Any:
        if key in memory:
            return memory.get(key)
        return "Memory not found"
    return {"store": store, "recall": recall}


def main() -> None:
    try:
        print("Testing mage counter...")
        counter_a = mage_counter()
        print(f"counter_a call 1: {counter_a()}")
        print(f"counter_a call 2: {counter_a()}")
        counter_b = mage_counter()
        print(f"counter_b call 1: {counter_b()}")

        print("\nTesting spell accumulator...")
        accumulator_a = spell_accumulator(100)
        print(f"Base 100, add 20: {accumulator_a(20)}")
        print(f"Base 100, add 30: {accumulator_a(30)}")

        print("\nTesting enchantment factory...")
        factory_a = enchantment_factory("Flaming")
        print(factory_a("Sword"))
        factory_b = enchantment_factory("Frozen")
        print(factory_b("Shield"))

        print("\nTesting memory vault...")
        memory_functions = memory_vault()
        print(f"Store 'secret' = {memory_functions['store']('secret', 42)}")
        print(f"Recall 'secret': {memory_functions['recall']('secret')}")
        print(f"Recall 'unknown': {memory_functions['recall']('unknown')}")

    except Exception as e:
        print(e)


if __name__ == "__main__":
    main()
