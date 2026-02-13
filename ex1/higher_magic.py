# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  higher_magic.py                                   :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/13 09:21:01 by qdecross        #+#    #+#               #
#  Updated: 2026/02/13 10:27:33 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from typing import Callable, List


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def wrapper(*args, **kwargs):
        res1 = spell1(*args, **kwargs)
        res2 = spell2(*args, **kwargs)
        return (res1, res2)
    return wrapper


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def wrapper(*args, **kwargs):
        amplified = base_spell(*args, **kwargs) * multiplier
        return amplified
    return wrapper


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def wrapper(*args, **kwargs):
        if condition(*args, **kwargs):
            res = spell(*args, **kwargs)
            return res
        else:
            return "Spell fizzled"
    return wrapper


def spell_sequence(spells: List[Callable]) -> Callable:
    def wrapper(*args, **kwargs):
        res = []
        for spell in spells:
            res.append(spell(*args, **kwargs))
        return res
    return wrapper


def main():
    print("\nTesting spell combiner...")
    def feu(target: str) -> str: return f"Fireball hits {target}"
    def heal(target: str) -> str: return f"Heal {target}"
    combiner = spell_combiner(feu, heal)
    print(f'Combined spell result: {combiner("dragon")}')

    print("\nTesting power amplifier...")
    def fireball(power: int) -> int: return power
    power = 10
    multiplier = power_amplifier(fireball, 3)
    print(f'Original: {fireball(power)}, Amplified: {multiplier(power)}')

    print("\nTesting conditional caster...")
    def check_mana(mana: int) -> bool: return mana >= 50
    def cast_teleport(mana: int) -> str: return "Teleportation successful!"
    safe_teleport = conditional_caster(check_mana, cast_teleport)
    print(f"With 60 mana: {safe_teleport(60)}")
    print(f"With 10 mana: {safe_teleport(10)}")

    print("\nTesting spell sequence...")
    def clean(target: str) -> str: return f"Cleaning {target}"
    def cook(target: str) -> str: return f"Cooking {target}"
    def eat(target: str) -> str: return f"Eating {target}"

    dinner_ritual = spell_sequence([clean, cook, eat])

    print(f"Ritual results: {dinner_ritual('Apple')}")


if __name__ == "__main__":
    main()
