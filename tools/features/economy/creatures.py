"""The Mineshoku creatures that can be summoned with a Sigil, and what hunting more of them pays.

People and story characters cannot be summoned. The great ones count as bosses: their sigil unlocks after 3 kills.
"""

from packwright.integrations.equivalent_access.bestiary_creature import BestiaryCreature
from packwright.integrations.equivalent_access.kill_milestone import KillMilestone

from tools.features.economy.values import MOD

# Coins, on the mod's scale where 10,000 is a gold coin.
COMMON_MILESTONES = (KillMilestone('Hunter', 25, 5000), KillMilestone('Slayer', 100, 20000))
STRONG_MILESTONES = (KillMilestone('Veteran Hunter', 20, 30000), KillMilestone('Veteran Slayer', 50, 80000))
GREAT_MILESTONES = (KillMilestone('Champion', 5, 100000), KillMilestone('Legend', 10, 300000))

COMMON = (
    'goblin',
    'acid_wolf',
    'assault_dog',
    'pax_coyote',
    'terminate_boar',
    'wing_goat',
    'giant_tortoise',
    'luster_grizzly',
    'almond_anaconda',
    'twin_death_scorpion',
)
STRONG = ('gigantic_jaw', 'succubus', 'executioner', 'wyvern', 'snow_drake')
GREAT = ('red_dragon', 'blue_dragon', 'earth_dragon', 'snow_dragon', 'behemoth', 'fenris_wolf', 'elder_treant')

CREATURES = tuple(
    BestiaryCreature(f'{MOD}:{name}', milestones, boss)
    for names, milestones, boss in (
        (COMMON, COMMON_MILESTONES, False),
        (STRONG, STRONG_MILESTONES, False),
        (GREAT, GREAT_MILESTONES, True),
    )
    for name in names
)
SUMMONABLE = tuple(creature.id for creature in CREATURES)
