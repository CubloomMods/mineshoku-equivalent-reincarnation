"""The Estate's holdings: places of the story, on the mod's default numbers.

The figurine workshop is a sixth, above the mod's dearest.
"""

from packwright.integrations.equivalent_access.holding import Holding

# The mod's own holdings, which these replace.
REPLACED = ('farm', 'lumber_camp', 'fishery', 'iron_mine', 'trading_post')

# At 10 and 20 owned a holding yields a quarter more and stores longer.
TIERS = ((10, 25, 240), (20, 25, 360))

HOLDINGS = tuple(
    # Each draws its own scene, made by `features/interface/make_holding_scenes.py`.
    Holding(id, name, icon, cost, income, 'mineshoku:' + id, tiers=TIERS)
    for id, name, icon, cost, income in (
        ('first_water_ball', 'First Water Ball', 'minecraft:water_bucket', 130, 4),
        ('forest_lumber', 'Forest Lumber', 'minecraft:iron_axe', 480, 8),
        ('wind_port_boats', 'Wind Port Boats', 'minecraft:fishing_rod', 3000, 13),
        ('rapan_dig', 'Rapan Dig', 'minecraft:iron_pickaxe', 8000, 23),
        ('adventurer_guild', 'Adventurer Guild', 'minecraft:emerald', 20000, 40),
        ('zanoba_workshop', 'Zanoba Figurines', 'minecraft:armor_stand', 50000, 70),
    )
)
