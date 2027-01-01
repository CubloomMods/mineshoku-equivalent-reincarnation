"""The Estate's holdings: places of the story, on the mod's default numbers.

The figurine workshop is a sixth, above the mod's dearest.
"""

from packwright.integrations.equivalent_access.holding import Holding

# The mod's own holdings, which these replace.
REPLACED = ('farm', 'lumber_camp', 'fishery', 'iron_mine', 'trading_post')

# At 10 and 20 owned a holding yields a quarter more and stores longer.
TIERS = ((10, 25, 240), (20, 25, 360))

HOLDINGS = tuple(
    Holding(id, name, icon, cost, income, 'equivalent_access:' + scene, tiers=TIERS)
    for id, name, icon, cost, income, scene in (
        ('buena_farm', 'Buena Farm', 'minecraft:wheat', 130, 4, 'farm'),
        ('forest_lumber', 'Forest Lumber', 'minecraft:iron_axe', 480, 8, 'lumber_camp'),
        ('wind_port_boats', 'Wind Port Boats', 'minecraft:fishing_rod', 3000, 13, 'fishery'),
        ('rapan_dig', 'Rapan Dig', 'minecraft:iron_pickaxe', 8000, 23, 'mine'),
        ('adventurer_guild', 'Adventurer Guild', 'minecraft:emerald', 20000, 40, 'trading_post'),
        ('zanoba_workshop', 'Zanoba Figurines', 'minecraft:armor_stand', 50000, 70, 'workshop'),
    )
)
