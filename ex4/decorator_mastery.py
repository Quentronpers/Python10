# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  decorator_mastery.py                              :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/13 13:57:24 by qdecross        #+#    #+#               #
#  Updated: 2026/03/13 11:28:53 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

import functools
from typing import Callable, Any, Union
import time


def spell_timer(func: Callable[..., Any]) -> Callable[..., Any]:
    """
    Decorator that measures and prints the execution time of a spell.

    Args:
        func: The function to decorate.

    Returns:
        The wrapped function with timing logic.
    """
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


def power_validator(min_power: int
                    ) -> Callable[[Callable[..., Any]],
                                  Callable[..., Union[Any, str]]]:
    """
    Decorator that ensures a spell is cast with sufficient power.

    Args:
        min_power: The minimum power required.

    Returns:
        A decorator checking for power in args or kwargs.
    """
    def decorator(func: Callable[..., Any]) -> Callable[..., Union[Any, str]]:

        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Union[Any, str]:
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


def retry_spell(max_attempts: int) -> Callable[[Callable[..., Any]],
                                               Callable[..., Union[Any, str]]]:
    """
    Decorator that retries a spell multiple times if it raises an exception.

    Args:
        max_attempts: The maximum number of attempts allowed.

    Returns:
        A decorator with retry logic.
    """
    def decorator(func: Callable[..., Any]) -> Callable[..., Union[Any, str]]:

        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Union[Any, str]:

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
            return "Unexpected error"

        return wrapper

    return decorator


class MageGuild:
    """
    Represents a guild utilizing magic helper methods.
    """

    @staticmethod
    def validate_mage_name(name: str) -> bool:
        """
        Validates if a name is acceptable for a mage.

        Args:
            name: The name to validate.

        Returns:
            True if the name is valid, False otherwise.
        """
        if len(name) < 3:
            return False

        return name.replace(" ", "").isalpha()

    @power_validator(min_power=10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        """
        Casts a spell with a specific power level.

        Args:
            spell_name: The name of the spell.
            power: The power of the spell.

        Returns:
            A success message.
        """
        return f"Successfully cast {spell_name} with {power} power"


def main() -> None:
    print("Testing spell timer...")

    @spell_timer
    def fireball() -> str:
        time.sleep(0.1)
        return "Fireball cast!"

    res = fireball()
    print(f"Result: {res}")

    print("\nTesting power validator...")

    @power_validator(min_power=50)
    def launch_missile(power: int) -> str:
        return f"Missile launched with {power}!"

    print(f"Test 40: {launch_missile(40)}")
    print(f"Test 60: {launch_missile(60)}")

    print("\nTesting retry spell...")

    @retry_spell(max_attempts=3)
    def broken_spell() -> None:
        raise ValueError("Magic fizzle")

    print(broken_spell())

    print("\nTesting MageGuild...")

    guild = MageGuild()

    print(MageGuild.validate_mage_name("Gandalf"))
    print(MageGuild.validate_mage_name("Al"))

    print(guild.cast_spell("Lightning", 15))
    print(guild.cast_spell("Spark", 5))
    print()


if __name__ == "__main__":
    main()
