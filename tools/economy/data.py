"""The pack's economy numbers, in one place. First drafts sized by a simulated efficient player; retune after play.

Consumers: tools/quests/build.py (generators.json, milestones.json, summon.json, locator.json, income.json, knowledge_sets.json)
           tools/library/make_library.py (shops/library.json)
"""
from economy.model import EmcMilestone, GeneratorSpec, SpellRank, TreatiseTier

BASE_EMC_PER_MINUTE = 10          # income every player has before owning any generator
INCOME_INTERVAL_TICKS = 10        # income is paid this often (lossless carry), so the UI feels live
LOCATOR_EMC_COST = 500            # Surveyor's Compass use
LOCATOR_SEARCH_RADIUS_CHUNKS = 100

GENERATORS = (
    GeneratorSpec('workshop', "Apprentice's Workshop", 'minecraft:crafting_table', 500, 20),
    GeneratorSpec('farmstead', 'Farmstead', 'minecraft:wheat', 8_000, 120),
    GeneratorSpec('smithy', 'Smithy', 'minecraft:anvil', 120_000, 1_000),
    GeneratorSpec('tower', "Alchemist's Tower", 'minecraft:brewing_stand', 2_000_000, 9_000),
    GeneratorSpec('spring', 'Mana Spring', 'mushoku_tensei:high_magic_stone', 30_000_000, 80_000),
    GeneratorSpec('hall', 'Guild Hall', 'minecraft:emerald', 500_000_000, 700_000),
    GeneratorSpec('vault', 'Labyrinth Vault', 'mushoku_tensei:labyrinth_core', 8_000_000_000, 6_000_000),
)

EMC_MILESTONES = (
    EmcMilestone('pocket_change', 2_500, 'tier_iron', 'equivalent_exchange', 'wealth1',
                 'Your soul remembers how to work iron, copper and coal.'),
    EmcMilestone('modest_savings', 25_000, 'tier_gold', 'equivalent_exchange', 'wealth2',
                 'You remember gold, redstone, lapis and quartz.'),
    EmcMilestone('small_fortune', 250_000, 'tier_gems', 'equivalent_exchange', 'wealth3',
                 'You now know gems and precious metals. Saving up for them is another matter.'),
)

KNOWLEDGE_SETS = {
    'starter': ['minecraft:cobblestone', 'minecraft:dirt', 'minecraft:sand', 'minecraft:gravel', 'minecraft:oak_log',
                'minecraft:oak_planks', 'minecraft:stick', 'minecraft:torch'],
    'tier_iron': ['minecraft:coal', 'minecraft:charcoal', 'minecraft:iron_ingot', 'minecraft:copper_ingot'],
    'tier_gold': ['minecraft:gold_ingot', 'minecraft:redstone', 'minecraft:lapis_lazuli', 'minecraft:quartz'],
    'tier_gems': ['minecraft:diamond', 'minecraft:emerald', 'minecraft:netherite_scrap'],
}

# Everything a player already owns at login (our kit in KubeJS + Mineshoku's own gifts). Item quests for these must be `crafted`,
# otherwise they would complete the moment the player logs in.
STARTING_ITEMS = frozenset({'ftbquests:book', 'mushoku_tensei:journal', 'mushoku_tensei:bestiary'})

# Creatures a Summoning Sigil may call (fightable monsters and dragons; NOT the story characters Orsted/Ghislaine/Kishirika)
SUMMONABLE = ('goblin', 'behemoth', 'fenris_wolf', 'elder_treant', 'blue_dragon', 'red_dragon', 'earth_dragon', 'snow_dragon',
              'snow_drake', 'wyvern', 'executioner', 'gigantic_jaw', 'twin_death_scorpion', 'terminate_boar', 'succubus',
              'almond_anaconda', 'giant_tortoise', 'luster_grizzly', 'acid_wolf', 'assault_dog', 'pax_coyote', 'wing_goat')

# Library prices. Elementary around hour 2, Intermediate ~7 h, Advanced ~20 h, Saint ~45 h, King ~90 h, Emperor ~200 h, God 300 h+.
SPELL_RANKS = (
    SpellRank('elementary', 15_000, 0),
    SpellRank('intermediate', 150_000, 100),
    SpellRank('advanced', 1_500_000, 1_000),
    SpellRank('saint', 15_000_000, 10_000),
    SpellRank('king', 150_000_000, 100_000),
    SpellRank('emperor', 1_500_000_000, 1_000_000),
    SpellRank('god', 15_000_000_000, 5_000_000),
)
# Design intent: online hours at which an efficient player should first afford a tome of each rank. NOT measured in play.
# tools/economy/simulate.py compares the simulated idle player with these; see docs/EMC_BALANCING.md for the gap.
TARGET_HOURS = {'elementary': 2, 'intermediate': 7, 'advanced': 20, 'saint': 45, 'king': 90, 'emperor': 200, 'god': 300}

TREATISE_TIERS = (
    TreatiseTier(1, 5_000, 10, 0, 0),
    TreatiseTier(2, 25_000, 40, 5, 100),
    TreatiseTier(3, 250_000, 120, 25, 1_000),
    TreatiseTier(4, 2_500_000, 250, 100, 10_000),
    TreatiseTier(5, 25_000_000, 500, 250, 100_000),
)
