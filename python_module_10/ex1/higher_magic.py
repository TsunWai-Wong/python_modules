from typing import Callable

# What makes functions "first-class citizens" in Python?
# functions can also be treated like any other variables (e.g. string, list)


def fireball(target: str, power: int) -> str:
    return f"Fireball hits {target} for {power} HP"


def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combiner(target: str, power: int) -> tuple:
        return spell1(target, power), spell2(target, power)
    return combiner


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amplifier(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)
    return amplifier


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def new_spell(target: str, power: int) -> str:
        if not condition(target, power):
            return "Spell fizzled"
        return spell(target, power)
    return new_spell


def spell_sequence(spells: list[Callable]) -> Callable:
    def sequence_caster(target: str, power: int) -> list[str]:
        return [s(target, power) for s in spells if callable(s)]
    return sequence_caster


def main() -> None:
    try:
        print("\nTesting spell combiner...")
        combined = spell_combiner(fireball, heal)
        print(f'Combined spell result: {", ".join(combined("Dragon", 5))}')

        print("\nTesting power amplifier...")
        amplified = power_amplifier(heal, 3)
        print(f"Original: {heal('Dragon', 10)}, "
              f"Amplified: {amplified('Dragon', 10)}")

        print("\nTesting conditional caster...")

        def match_condition(target: str, power: int) -> bool:
            return target == "Dragon" and power >= 50
        caster = conditional_caster(match_condition, heal)
        print(caster("Dragon", 60))

        print("\nTesting spell sequence...")
        sequence = spell_sequence([fireball, heal, fireball])
        print(sequence("Dragon", 60))

    except Exception as e:
        print(e)


if __name__ == "__main__":
    main()
