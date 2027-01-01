"""The nine schools of magic on the Skills page: how they look and what their ranks cost.

Coins are on the mod's scale, where a diamond is 8,000. A spell costs what its tome sells for, and opening a rank costs
about as much again. These are first numbers, to be tuned by play.
"""

import re

from tools.features.economy.values import TOME_VALUES

# Each school's id, name, icon and colour, in the order of the page.
SCHOOLS = (
    ('water', 'Water', 'minecraft:water_bucket', '#3C80C8'),
    ('fire', 'Fire', 'minecraft:blaze_powder', '#D05828'),
    ('earth', 'Earth', 'minecraft:dirt', '#8C6438'),
    ('wind', 'Wind', 'minecraft:feather', '#6CB4A0'),
    ('healing', 'Healing', 'minecraft:golden_apple', '#D8B038'),
    ('detoxification', 'Detox', 'minecraft:milk_bucket', '#78A838'),
    ('barrier', 'Barrier', 'minecraft:shield', '#7080A0'),
    ('summoning', 'Summoning', 'minecraft:ender_pearl', '#288870'),
    ('unique', 'Unique', 'minecraft:nether_star', '#9858B8'),
)

# Coins for each point of Knowledge a rank still misses.
STUDY_PRICES = {
    'elementary': 500,
    'intermediate': 500,
    'advanced': 500,
    'saint': 700,
    'king': 1000,
    'emperor': 1200,
    'god': 1500,
}

# The mod's schools that have no place in this pack.
REMOVED_SCHOOLS = ('blade', 'sea', 'wild')

# Spells the schools do not teach.
UNSOLD = re.compile(r'^mushoku_tensei:(formula_[a-z]+_\d+|stone_needle)$')


def rank_prices() -> dict[str, tuple[int, int]]:
    """Each rank's price of a Knowledge point and of a spell."""
    return {rank: (STUDY_PRICES[rank], TOME_VALUES[rank]) for rank in STUDY_PRICES}
