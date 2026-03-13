# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  functools_artifacts.py                            :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/13 11:44:23 by qdecross        #+#    #+#               #
#  Updated: 2026/03/13 11:27:28 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from typing import Dict, Callable, List, Any
import functools
import operator


def spell_reducer(spells: List[int], operation: str) -> int:
    """
    Reduces a list of spell power values into a single
    value based on an operation.

    Args:
        spells: List of integer power values.
        operation: The operation to perform ('add', 'multiply', 'max', 'min').

    Returns:
        The result of the reduction, or 0 if operation is invalid.
    """
    ops: Dict[str, Callable[[int, int], int]] = {
        "add": operator.add,
        "multiply": operator.mul,
        "max": max,
        "min": min
    }

    if operation not in ops:
        return 0

    selected_op = ops[operation]

    return functools.reduce(selected_op, spells)


def partial_enchanter(base_enchantment: Callable[..., str]
                      ) -> Dict[str, Callable[..., str]]:
    """
    Creates pre-configured spell functions using partial application.

    Args:
        base_enchantment: The base function to create partials from.

    Returns:
        A dictionary of specialized enchantment functions.
    """
    fire_spell = functools.partial(base_enchantment, power=50, element="Fire")
    ice_spell = functools.partial(base_enchantment, power=50, element="Ice")
    lightning_spell = functools.partial(base_enchantment, power=50,
                                        element="Lightning")

    return {
        "fire_enchant": fire_spell,
        "ice_enchant": ice_spell,
        "lightning_enchant": lightning_spell
    }


@functools.lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    """
    Calculates the nth Fibonacci number efficiently using memoization.

    Args:
        n: The position in the Fibonacci sequence.

    Returns:
        The Fibonacci number at position n.
    """
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:
    """
    Creates a single-dispatch function to handle spells of different
    types (int, str, list).

    Returns:
        The dispatching function.
    """
    @functools.singledispatch
    def cast(arg: Any) -> str:
        return f"Unknown spell type: {type(arg)}"

    @cast.register(int)
    def _(damage: int) -> str:
        return f"Dealing {damage} damage"

    @cast.register(str)
    def _(enchantment: str) -> str:
        return f"Casting enchantment: {enchantment}"

    @cast.register(list)
    def _(spells: List[Any]) -> str:
        return (f"Multi-casting {len(spells)} spells: "
                f"{', '.join(map(str, spells))}")

    return cast


def main() -> None:
    print("\nTesting spell reducer...")
    spells_power = [40, 30, 20, 10]

    print(f"Sum: {spell_reducer(spells_power, 'add')}")
    print(f"Product: {spell_reducer(spells_power, 'multiply')}")
    print(f"Max: {spell_reducer(spells_power, 'max')}")
    print(f"Min: {spell_reducer(spells_power, 'min')}")

    print("\nTesting partial enchanter...")

    def enchant_weapon(power: int, element: str, target: str) -> str:
        return f"Enchanted {target} with {element} (Power: {power})"

    spells = partial_enchanter(enchant_weapon)
    fire_fn = spells["fire_enchant"]
    print(fire_fn(target="Sword"))
    print(spells["ice_enchant"](target="Shield"))

    print("\nTesting memoized fibonacci...")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(f"Fib(50): {memoized_fibonacci(15)}")

    print("\nTesting spell dispatcher...")
    cast_spell = spell_dispatcher()

    print(cast_spell(100))
    print(cast_spell("Invisibility"))
    print(cast_spell(["Fireball", "Frostbolt", 42]))
    print(cast_spell(3.14))
    print()


if __name__ == "__main__":
    main()
