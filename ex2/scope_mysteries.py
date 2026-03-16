# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  scope_mysteries.py                                :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/13 10:27:57 by qdecross        #+#    #+#               #
#  Updated: 2026/03/16 08:39:00 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from typing import Callable, Dict, Any


def mage_counter() -> Callable[[], int]:
    """
    Creates a counter closure to track the number of mage invocations.

    Returns:
        A function that increments and returns the count when called.
    """
    count = 0

    def wrapper() -> int:
        nonlocal count
        count += 1
        return count
    return wrapper


def spell_accumulator(initial_power: int) -> Callable[[int], int]:
    """
    Creates an accumulator closure to track total spell power.

    Args:
        initial_power: The starting power value.

    Returns:
        A function that adds to the total power and returns the new total.
    """
    total_power = initial_power

    def wrapper(amount_to_add: int) -> int:
        nonlocal total_power
        total_power += amount_to_add
        return total_power
    return wrapper


def enchantment_factory(enchantment_type: str) -> Callable[[str], str]:
    """
    Creates a factory for applying a specific enchantment prefix.

    Args:
        enchantment_type: The name of the enchantment (e.g., "Fire").

    Returns:
        A function that applies the enchantment to an item name.
    """
    def wrapper(item_name: str) -> str:
        res = enchantment_type + " " + item_name
        return res
    return wrapper


def memory_vault() -> Dict[str, Callable[..., Any]]:
    """
    Creates a vault closure with methods to store and recall memories.

    Returns:
        A dictionary containing 'store' and 'recall' functions.
    """
    saved_memories: Dict[str, Any] = {}

    def store(key: str, value: Any) -> None:
        saved_memories[key] = value

    def recall(key: str) -> Any:
        if key in saved_memories:
            return saved_memories[key]
        return "Memory not found"

    return {"store": store, "recall": recall}


def main() -> None:
    print("\nTesting mage counter...")
    counter = mage_counter()
    print(f"Call 1: {counter()}")
    print(f"Call 2: {counter()}")
    print(f"Call 3: {counter()}")

    counter_b = mage_counter()
    print(f"\nNew counter call 1: {counter_b()}")

    print("\nTesting spell accumulator...")
    accumulator = spell_accumulator(10)
    print(f"Call 1: {accumulator(10)}")
    print(f"Call 2: {accumulator(20)}")
    print(f"Call 3: {accumulator(30)}")

    print("\nTesting enchantment factory...")
    fire = enchantment_factory("Flaming")
    ice = enchantment_factory("Frozen")
    print(fire("Sword"))
    print(fire("Hammer"))
    print(ice("Shield"))
    print(ice("Axe"))

    print("\nTesting memory vault...")
    vault = memory_vault()
    store_fn = vault["store"]
    recall_fn = vault["recall"]
    store_fn("secret_code", 4242)
    store_fn("spell_location", "Tower")
    print(f"Recall code: {recall_fn('secret_code')}")
    print(f"Recall location: {recall_fn('spell_location')}")
    print(f"Recall map: {recall_fn('map')}")
    print()


if __name__ == "__main__":
    main()
