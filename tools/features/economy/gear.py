"""What Mineshoku's forged weapons, tools and armour sell for, by material and quality.

Players can forge this gear and the economy mod cannot see those recipes, so a piece must never sell for more than
the material in it. The mod adds one price for each part of a priced material.
"""

from tools.features.economy.values import MOD

COMPONENT = MOD + ':gear'

# A Common part's price in copper. Steel and its alloys hold one iron ingot each, so they are priced like iron.
MATERIAL_PRICES = {
    'copper': 75,
    'bone': 100,
    'iron': 200,
    'steel': 200,
    'black_iron': 200,
    'magic_steel': 200,
    'gold': 800,
    'mithril': 1500,
    'netherite': 10000,
    'dragon_bone': 10000,
}

# From Crude (0) to Divine (6).
QUALITY_TIMES = {'0': 0.5, '1': 1, '2': 1.25, '3': 1.5, '4': 2, '5': 3, '6': 4}

# The material units in each part of an item, as Mineshoku forges it. The first part is the head.
PARTS = {
    'sword': (2, 1, 1),
    'greatsword': (4, 1, 1),
    'dagger': (1, 1),
    'spear': (1, 1, 1),
    'axe': (3, 1),
    'pickaxe': (3, 1, 1),
    'shovel': (1, 1),
    'hoe': (2, 1),
    'halberd': (4, 1),
    'scythe': (3, 1, 1),
    'war_hammer': (5, 1),
    'battleaxe': (5, 1),
    'excavator': (3, 1),
    'helmet': (5, 1),
    'chestplate': (8, 1),
    'leggings': (7, 1),
    'boots': (4, 1),
}


def small(item: str) -> bool:
    """True when full prices could pay more than the item's materials, so its parts sell for half."""
    parts = PARTS[item]
    # A full price is half a unit; at the best quality each part then pays two units.
    return 2 * len(parts) > sum(parts)


def prices(item: str) -> dict[str, int]:
    """The price of each material in one of this item's parts."""
    return {material: price // 2 if small(item) else price for material, price in MATERIAL_PRICES.items()}


def gear_values() -> dict[str, object]:
    """The value entries of every forged item. Selling teaches nothing, so none can be bought."""
    return {
        f'{MOD}:forged_{item}': {
            'learns': False,
            'rules': [
                {'each': COMPONENT, 'field': 'materials', 'prices': prices(item)},
                {'by': COMPONENT, 'field': 'quality', 'times': QUALITY_TIMES},
            ],
        }
        for item in PARTS
    }
