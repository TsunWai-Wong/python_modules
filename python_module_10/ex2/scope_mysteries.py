from typing import Callable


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
    pass
def memory_vault() -> dict[str, Callable]:
    pass

def main() -> None:
    print("Testing mage counter...")
    counter_a = mage_counter()
    print(f"counter_a call 1: {counter_a()}")
    print(f"counter_a call 2: {counter_a()}")
    counter_b = mage_counter()
    print(f"counter_b call 1: {counter_b()}")

    print("\nTesting spell accumulator...")
    accumulator_a = spell_accumulator(100)
    print(f"Base 100, add 20: {accumulator_a(20)}")
    accumulator_b = spell_accumulator(100)
    print(f"Base 100, add 30: {accumulator_a(30)}")

    
if __name__ == "__main__":
    main()