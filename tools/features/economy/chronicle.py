"""The Chronicle's stories: places of the story, on the mod's default numbers.

The figurine workshop is a sixth, above the mod's dearest.
"""

from packwright.integrations.equivalent_access.story import Story

# The mod's own stories, which these replace.
REPLACED = ('farm', 'lumber_camp', 'fishery', 'iron_mine', 'trading_post')

# At 10 and 20 owned a story yields a quarter more and stores longer.
TIERS = ((10, 25, 240), (20, 25, 360))

STORIES = tuple(
    # Each draws its own scene, made by `features/interface/make_story_scenes.py`.
    Story(id, name, icon, cost, income, 'mineshoku:' + id, tiers=TIERS)
    for id, name, icon, cost, income in (
        ('first_water_ball', 'First Water Ball', 'minecraft:water_bucket', 130, 4),
        ('roxy_lessons', "Roxy's Lessons", 'minecraft:book', 480, 8),
        ('sylphie_tree', "Sylphie's Tree", 'minecraft:oak_sapling', 3000, 13),
        ('tutoring_eris', 'Tutoring Eris', 'minecraft:candle', 8000, 23),
        ('dead_end', 'Dead End', 'minecraft:trident', 20000, 40),
        ('zanoba_workshop', 'Zanoba Figurines', 'minecraft:armor_stand', 50000, 70),
    )
)
