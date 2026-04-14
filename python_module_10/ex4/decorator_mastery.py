import functools
from typing import Callable, Any
import time


def spell_timer(func: Callable) -> Callable:
    # wraps: avoid lossing the metadata (e.g. func.__name__)
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> str:
        print(f"Casting {func.__name__}...")
        time_before = time.time()
        result = func(*args, **kwargs)
        time_used = time.time() - time_before
        print(f"Spell completed in {time_used:.3f} seconds")
        return result
    return wrapper


def power_validator(min_power: int) -> Callable:
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            # standalone function: (power)
            # MageGuild methods: (spell_name, power)
            power = kwargs.get("power")
            if power is None:
                if len(args) == 3:
                    power = args[2]
                elif len(args) == 1:
                    power = args[0]
            if power < min_power:
                return "Insufficient power for this spell"
            return func(*args, **kwargs)
        return wrapper
    return decorator


def retry_spell(max_attempts: int) -> callable:
    def decorator(func: callable) -> callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    print(
                        f"Spell failed, retrying... "
                        f"(attempt {attempt}/{max_attempts})"
                    )
            return f"Spell casting failed after {max_attempts} attempts"
        return wrapper
    return decorator


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if len(name) >= 3 and name.replace(" ", "").isalpha():
            return True
        return False

    @power_validator(min_power=10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


def main() -> None:
    try:
        print("Testing spell timer...")

        # fireball = spell_timer(fireball)
        @spell_timer
        def fireball(spell_name: str) -> str:
            time.sleep(0.101)
            return f"Result: {spell_name} cast!"
        print(fireball("Fireball"))

        print("\nTesting power validator...")

        # using power_validator decorator factory
        # spell = power_validator(10)(spell)
        @power_validator(min_power=10)
        def ice_lance(power: int) -> str:
            return f"Cast ice lance with {power} power"
        print(ice_lance(10))

        print("\nTesting retrying spell...")
        attempt_count = {"n": 0}

        @retry_spell(max_attempts=3)
        def unstable_spell() -> str:
            attempt_count["n"] += 1
            if attempt_count["n"] < 3:
                raise RuntimeError("Spell failed!")
            return "Spell succeeded!"

        print(unstable_spell())

        print("\nTesting MageGuild...")
        mage = MageGuild()
        print(mage.validate_mage_name("Fireball"))
        print(mage.validate_mage_name("ma"))
        print(mage.cast_spell("Lightning", 15))
        print(mage.cast_spell("Lightning", 9))

    except Exception as e:
        print(e)


if __name__ == "__main__":
    main()
