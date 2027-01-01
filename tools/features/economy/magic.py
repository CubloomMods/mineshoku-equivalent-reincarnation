"""The nine schools of magic on the Skills page: how they look and what their ranks cost.

Coins are on the mod's scale, where a diamond is 8,000. A spell costs what its tome sells for, and opening a rank costs
about as much again. These are first numbers, to be tuned by play.
"""

import re

from tools.features.economy.values import TOME_VALUES

# Each school's id, name and colour, in the order of the page.
SCHOOLS = (
    ('water', 'Water', '#3C80C8'),
    ('fire', 'Fire', '#D05828'),
    ('earth', 'Earth', '#8C6438'),
    ('wind', 'Wind', '#6CB4A0'),
    ('healing', 'Healing', '#D8B038'),
    ('detoxification', 'Detox', '#78A838'),
    ('barrier', 'Barrier', '#7080A0'),
    ('summoning', 'Summoning', '#288870'),
    ('unique', 'Unique', '#9858B8'),
)

# Coins for each point of Knowledge a rank still misses.
STUDY_PRICES = {
    'elementary': 100,
    'intermediate': 500,
    'advanced': 500,
    'saint': 700,
    'king': 1000,
    'emperor': 1200,
    'god': 1500,
}

# The mod's own schools that have no place in this pack: the page is for spells only.
REMOVED_SCHOOLS = ('blade', 'body', 'craft', 'road', 'sea', 'wild')

# Spells the schools do not teach.
UNSOLD = re.compile(r'^mushoku_tensei:(formula_[a-z]+_\d+|stone_needle)$')


def rank_prices() -> dict[str, tuple[int, int]]:
    """Each rank's price of a Knowledge point and of a spell."""
    return {rank: (STUDY_PRICES[rank], TOME_VALUES[rank]) for rank in STUDY_PRICES}
