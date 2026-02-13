# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  lambda_spells.py                                  :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: qdecross <qdecross@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/13 08:16:59 by qdecross        #+#    #+#               #
#  Updated: 2026/02/13 10:26:50 by qdecross        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from typing import List, Dict


def artifact_sorter(artifacts: List[Dict]) -> List[Dict]:
    sorted_artifacts = sorted(artifacts, key=lambda index: index["power"],
                              reverse=True)
    return sorted_artifacts


def power_filter(mages: List[Dict], min_power: int) -> List[Dict]:
    filtered_mages = list(filter(lambda m: m["power"] >= min_power, mages))
    return filtered_mages


def spell_transformer(spells: List[str]) -> List[str]:
    mapped_spell = list(map(lambda n: "* " + n + " *", spells))
    return mapped_spell


def mage_stats(mages: List[Dict]) -> Dict:
    max_power = max(map(lambda m: m["power"], mages))
    min_power = min(map(lambda m: m["power"], mages))
    total = sum(map(lambda m: m["power"], mages))
    avg_power = round(total / len(mages), 2)
    return {"max_power": max_power, "min_power": min_power,
            "avg_power": avg_power}


def main():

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
