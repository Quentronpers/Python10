# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  lambda_spells.py                                  :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/13 08:16:59 by qdecross        #+#    #+#               #
#  Updated: 2026/03/13 11:27:01 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from typing import List, Dict, Any, Union


def artifact_sorter(artifacts: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Sorts a list of artifacts by their power in descending order.

    Args:
        artifacts: A list of dictionaries representing artifacts.

    Returns:
        The sorted list of artifacts.
    """
    sorted_artifacts = sorted(artifacts, key=lambda index: index["power"],
                              reverse=True)
    return sorted_artifacts


def power_filter(mages: List[Dict[str, Any]],
                 min_power: int) -> List[Dict[str, Any]]:
    """
    Filters a list of mages explicitly keeping only those with
    power >= min_power.

    Args:
        mages: A list of dictionaries representing mages.
        min_power: The minimum power required.

    Returns:
        A list of filtered mages.
    """
    filtered_mages = list(filter(lambda m: m["power"] >= min_power, mages))
    return filtered_mages


def spell_transformer(spells: List[str]) -> List[str]:
    """
    Transforms a list of spell names by adding asterisks around them.

    Args:
        spells: A list of spell names.

    Returns:
        A list of transformed spell names.
    """
    mapped_spell = list(map(lambda n: "* " + n + " *", spells))
    return mapped_spell


def mage_stats(mages: List[Dict[str, Any]]) -> Dict[str, Union[int, float]]:
    """
    Calculates statistics (max, min, average power) for a group of mages.

    Args:
        mages: A list of mages.

    Returns:
        A dictionary containing the calculated statistics.
    """
    max_power = max(map(lambda m: m["power"], mages))
    min_power = min(map(lambda m: m["power"], mages))
    total = sum(map(lambda m: m["power"], mages))
    avg_power = round(total / len(mages), 2)
    return {"max_power": max_power, "min_power": min_power,
            "avg_power": avg_power}


def main() -> None:

    artifacts = [
        {"name": "Crystal Orb", "power": 85, "type": "tool"},
        {"name": "Fire Staff", "power": 92, "type": "weapon"},
        {"name": "Stone", "power": 10, "type": "debris"}
    ]

    print("\nTesting artifact sorter..")
    sorted_artifacts = artifact_sorter(artifacts)

    if len(sorted_artifacts) >= 2:
        print(f"{sorted_artifacts[0]['name']} ({sorted_artifacts[0]['power']}"
              f" power) comes before {sorted_artifacts[1]['name']}"
              f" ({sorted_artifacts[1]['power']} power)")
    else:
        print(sorted_artifacts)

    print("\nTesting power filter..")
    mages = [
        {"name": "Gandalf", "power": 200, "element": "light"},
        {"name": "Saruman", "power": 190, "element": "dark"},
        {"name": "Radagast", "power": 50, "element": "nature"}
    ]
    min_pow = 100
    filtered = power_filter(mages, min_pow)
    print(f"Mages with power >= {min_pow}: {filtered}")

    print("\nTesting spell transformer....")
    spells = ["fireball", "heal", "shield"]
    transformed_spells = spell_transformer(spells)

    for spell in transformed_spells:
        print(spell)

    print("\nTesting mage stats...")
    stats = mage_stats(mages)
    print(stats, "\n")


if __name__ == "__main__":
    main()
