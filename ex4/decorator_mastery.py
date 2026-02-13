# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  decorator_mastery.py                              :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/13 13:57:24 by qdecross        #+#    #+#               #
#  Updated: 2026/02/13 14:25:42 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

import functools
from typing import Callable, Any
import time


def spell_timer(func: Callable) -> Callable:

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"Casting {func.__name__}...")
        start_time = time.time()
        result = func(*args, **kwargs)

        end_time = time.time()
        duration = end_time - start_time

        print(f"Spell completed in {duration:.3f} seconds")

        return result

    return wrapper


def power_validator(min_power: int) -> Callable:

    def decorator(func: Callable) -> Callable:

        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            power_val = kwargs.get('power')

            if power_val is None:
                if args:
                    if isinstance(args[0], int):
                        power_val = args[0]
                    elif len(args) > 2 and isinstance(args[2], int):
                        power_val = args[2]

            if power_val is not None and power_val < min_power:
                return "Insufficient power for this spell"

            return func(*args, **kwargs)

        return wrapper

    return decorator


def retry_spell(max_attempts: int) -> Callable:

    def decorator(func: Callable) -> Callable:

        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:

            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:

                    if attempt < max_attempts:
                        print("Spell failed, retrying... "
                              f"(attempt {attempt}/{max_attempts})")
                    else:
                        return ("Spell casting failed after "
                                f"{max_attempts} attempts")

        return wrapper

    return decorator


class MageGuild:

    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if len(name) < 3:
            return False

        return name.replace(" ", "").isalpha()

    @power_validator(min_power=10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


def main():
    print("Testing spell timer...")

    @spell_timer
    def fireball():
        time.sleep(0.1)
        return "Fireball cast!"

    res = fireball()
    print(f"Result: {res}")

    print("\nTesting power validator...")

    @power_validator(min_power=50)
    def launch_missile(power: int):
        return f"Missile launched with {power}!"

    print(f"Test 40: {launch_missile(40)}")
    print(f"Test 60: {launch_missile(60)}")

    print("\nTesting retry spell...")

    @retry_spell(max_attempts=3)
    def broken_spell():
        raise ValueError("Magic fizzle")

    print(broken_spell())

    print("\nTesting MageGuild...")

    guild = MageGuild()

    print(MageGuild.validate_mage_name("Gandalf"))
    print(MageGuild.validate_mage_name("Al"))

    print(guild.cast_spell("Lightning", 15))
    print(guild.cast_spell("Spark", 5))


if __name__ == "__main__":
    main()
