"""The pack's economy numbers, in one place. First drafts sized by a simulated efficient player; retune after play.

Consumers: tools/features/progression/build.py (generators.json, milestones.json, summon.json, locator.json, income.json, knowledge_sets.json)
           tools/features/shops/make_library.py (shops/library.json)
"""

from packwright.features.economy.model import ActiveStage, ChapterWindow, GeneratorSpec, Haul
from packwright.integrations.equivalent_access.emc_milestone import EmcMilestone
from packwright.integrations.mushoku_tensei.constants import VANILLA_LESSER_STONE_CHANCE
from packwright.integrations.mushoku_tensei.drops import GREATER, HIGH, LESSER, stone_drop
from packwright.integrations.mushoku_tensei.playstyle import Playstyle
from packwright.integrations.mushoku_tensei.rank_price import RankPrice

from tools.core.constants.places import SWORD_GOD_DOJO

BASE_EMC_PER_MINUTE = 10  # income every player has before owning any generator
INCOME_INTERVAL_TICKS = 10  # income is paid this often (lossless carry), so the UI feels live
LOCATOR_EMC_COST = (
    0  # Surveyor's Compass use: free. A compass is bought once (Places shop), using it is not a purchase.
)
LOCATOR_SEARCH_RADIUS_CHUNKS = 100
ITEM_REWARD_WARN_EMC = 5_000  # the reward policy warns about a quest reward item worth more than this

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
    EmcMilestone(
        'pocket_change',
        2_500,
        'tier_iron',
        'equivalent_exchange',
        'wealth1',
        'Your soul remembers how to work iron, copper and coal.',
    ),
    EmcMilestone(
        'modest_savings',
        25_000,
        'tier_gold',
        'equivalent_exchange',
        'wealth2',
        'You remember gold, redstone, lapis and quartz.',
    ),
    EmcMilestone(
        'small_fortune',
        250_000,
        'tier_gems',
        'equivalent_exchange',
        'wealth3',
        'You now know gems and precious metals. Saving up for them is another matter.',
    ),
)

KNOWLEDGE_SETS = {
    'starter': [
        'minecraft:cobblestone',
        'minecraft:dirt',
        'minecraft:sand',
        'minecraft:gravel',
        'minecraft:oak_log',
        'minecraft:oak_planks',
        'minecraft:stick',
        'minecraft:torch',
    ],
    'tier_iron': ['minecraft:coal', 'minecraft:charcoal', 'minecraft:iron_ingot', 'minecraft:copper_ingot'],
    'tier_gold': ['minecraft:gold_ingot', 'minecraft:redstone', 'minecraft:lapis_lazuli', 'minecraft:quartz'],
    'tier_gems': ['minecraft:diamond', 'minecraft:emerald', 'minecraft:netherite_scrap'],
}

# Everything a player already owns at login (our kit in KubeJS + Mineshoku's own gifts). Item quests for these must be `crafted`,
# otherwise they would complete the moment the player logs in.
STARTING_ITEMS = frozenset({'ftbquests:book', 'mushoku_tensei:journal', 'mushoku_tensei:bestiary'})

# Items a SPELL can conjure into the caster's hand. They look like rare drops (no recipe, a huge ProjectE value would be derived from the
# rarity tables), but anyone can make one for a few mana, so they must never have EMC and never be a quest task or reward.
# Found by reading Mineshoku: IceBladeItem.make() is called by the Ice Blade spell (Elementary Water) and melts after a while.
CONJURED_ITEMS = frozenset({'mushoku_tensei:ice_blade'})

# Chat lines the pack hides (regular expressions, client side). Mineshoku prints a raw "Learned spell: mushoku_tensei:water_arrow"
# line when a spell is taught by command, in addition to the friendlier "You learned Water Arrow." the Library shows above the hotbar.
HIDDEN_CHAT = (r'^Learned spell: mushoku_tensei:', r'^[A-Z]+ knowledge: [0-9.]+$')

# Creatures a Summoning Sigil may call (fightable monsters and dragons; NOT the story characters Orsted/Ghislaine/Kishirika)
SUMMONABLE = (
    'goblin',
    'behemoth',
    'fenris_wolf',
    'elder_treant',
    'blue_dragon',
    'red_dragon',
    'earth_dragon',
    'snow_dragon',
    'snow_drake',
    'wyvern',
    'executioner',
    'gigantic_jaw',
    'twin_death_scorpion',
    'terminate_boar',
    'succubus',
    'almond_anaconda',
    'giant_tortoise',
    'luster_grizzly',
    'acid_wolf',
    'assault_dog',
    'pax_coyote',
    'wing_goat',
)

# Training: Summoning Sigils are sold again and again, each one only to a player who has defeated that creature once. A summon keeps its
# normal loot table, but what Mineshoku adds in code (magic stones, dragon bones and scales) drops only SUMMON_CODE_DROP_KEEP as often as from
# a wild creature (summon.json `lootCuts`). A sigil costs TRAINING_MARGIN times what that reduced drop rate is expected to give, so a sigil
# is always a small win on average, and a hard fight to collect it: summoning is a way to farm EMC, but a slower one than the wild, and
# nothing else raises the price (the Guild bounty of a kill quest is paid once, and only after a first kill, which a sigil requires anyway).
SUMMON_NO_LOOT = False
SUMMON_CODE_DROP_KEEP = 0.2  # a wild goblin drops a lesser stone half of the time, a summoned one one time in ten
TRAINING_FLOOR_EMC = 500
BOUNTY_VALUE_LIMIT = (
    0.5  # a kill quest's one-time bounty may be at most this share of the creature's wild expected drops
)
TRAINING_MARGIN = 0.7
TRAINING_UNLOCK_KILLS = 1
# Locator: a lost Surveyor's Compass can be bought again for any place the book has given one for. The price follows how far and how
# dangerous the place is (early 1,000, middle 5,000, dangerous 25,000) and the name is short enough for a shop row (COMPASS_NAME_MAX).
COMPASS_NAME_MAX = 14
COMPASS_EARLY_EMC, COMPASS_MIDDLE_EMC, COMPASS_DANGEROUS_EMC = 1_000, 5_000, 25_000
COMPASS_PLACES = {  # structure id or #tag: (name, price)
    '#minecraft:village': ('Any Village', COMPASS_EARLY_EMC),
    'minecraft:village_plains': ('Plains Village', COMPASS_EARLY_EMC),
    'betterdungeons:small_dungeon': ('Small Dungeon', COMPASS_EARLY_EMC),
    'bettermineshafts:mineshaft_oak': ('Oak Mineshaft', COMPASS_EARLY_EMC),
    'minecraft:desert_pyramid': ('Desert Pyramid', COMPASS_EARLY_EMC),
    'minecraft:pillager_outpost': ('Outpost', COMPASS_EARLY_EMC),
    'minecraft:shipwreck': ('Shipwreck', COMPASS_EARLY_EMC),
    'mushoku_tensei:labyrinth_e': ('E Labyrinth', COMPASS_MIDDLE_EMC),
    'mushoku_tensei:labyrinth_d': ('D Labyrinth', COMPASS_MIDDLE_EMC),
    'mushoku_tensei:labyrinth_c': ('C Labyrinth', COMPASS_MIDDLE_EMC),
    SWORD_GOD_DOJO: ('Sword God Dojo', COMPASS_MIDDLE_EMC),
    'mushoku_tensei:goblin_village': ('Goblin Village', COMPASS_MIDDLE_EMC),
    'mushoku_tensei:artificer_workshop': ('Workshop', COMPASS_MIDDLE_EMC),
    'minecraft:mansion': ('Mansion', COMPASS_MIDDLE_EMC),
    'minecraft:ancient_city': ('Ancient City', COMPASS_MIDDLE_EMC),
    'minecraft:monument': ('Ocean Monument', COMPASS_MIDDLE_EMC),
    'minecraft:trial_chambers': ('Trial Chambers', COMPASS_MIDDLE_EMC),
    'mushoku_tensei:labyrinth_b': ('B Labyrinth', COMPASS_DANGEROUS_EMC),
    'mushoku_tensei:labyrinth_a': ('A Labyrinth', COMPASS_DANGEROUS_EMC),
    'mushoku_tensei:labyrinth_s': ('S Labyrinth', COMPASS_DANGEROUS_EMC),
    'mushoku_tensei:red_dragon_nest': ('Dragon Nest', COMPASS_DANGEROUS_EMC),
    'mushoku_tensei:red_dragon_lair': ('Dragon Lair', COMPASS_DANGEROUS_EMC),
    'minecraft:bastion_remnant': ('Bastion', COMPASS_DANGEROUS_EMC),
    'minecraft:stronghold': ('Stronghold', COMPASS_DANGEROUS_EMC),
}

TRAINING_CATEGORIES = (  # (id, shop tab name, icon, creatures)
    (
        'beasts',
        'Beasts',
        'minecraft:bone',
        (
            'goblin',
            'terminate_boar',
            'acid_wolf',
            'assault_dog',
            'pax_coyote',
            'wing_goat',
            'luster_grizzly',
            'giant_tortoise',
            'almond_anaconda',
            'gigantic_jaw',
            'twin_death_scorpion',
        ),
    ),
    ('monsters', 'Monsters', 'minecraft:iron_sword', ('succubus', 'executioner', 'snow_drake', 'wyvern')),
    (
        'dragons',
        'Bosses',
        'minecraft:dragon_breath',
        ('red_dragon', 'blue_dragon', 'earth_dragon', 'snow_dragon', 'behemoth', 'fenris_wolf', 'elder_treant'),
    ),
)

# Library: Study buys the Knowledge a rank needs and each spell is bought separately, both gated by Mineshoku's own thresholds
# (Packwright, integrations/mushoku_tensei/native_rules/). Study charges `per_knowledge` for each point still missing; a spell costs `spell_price`. These are the first
# inputs of the price model, to be tuned by simulation, not solved to hit a target hour.
RANK_PRICES = (
    RankPrice('elementary', 60, 1_200),
    RankPrice('intermediate', 120, 8_000),
    RankPrice('advanced', 300, 80_000),
    RankPrice('saint', 800, 400_000),
    RankPrice('king', 2_000, 1_600_000),
    RankPrice('emperor', 4_000, 6_400_000),
    RankPrice('god', 8_000, 25_600_000),
)

# ACTIVE income: what a player earns by playing (not by waiting), provisional until measured. The item values are ProjectE's in this
# pack (docs/EMC_TABLE.md); the counts per hour are assumptions about a decent player and are the numbers to replace with real
# play data. Raw ores have no EMC here, so ores count as the ingots they smelt into.
HAUL_EFFICIENCY = 0.5

# The magic stones are worth these (pack/overrides/config/ProjectE/custom_emc.json; a test keeps the two equal).
STONE_EMC = {LESSER: 100_000, GREATER: 400_000, HIGH: 1_500_000}


def stone_hauls(vanilla_kills: float, mineshoku_kills: float = 0, rank_mix: dict[str, float] | None = None) -> tuple:
    """The magic stones an hour of fighting brings home, by Mineshoku's drop rules (Packwright, integrations/mushoku_tensei/drops.py): a vanilla hostile mob drops a lesser stone
    5% of the time, a Mineshoku creature one by the rank it rolls. `rank_mix` is the share of those kills at each rank, e.g. {'C': 1}.
    The kills per hour and the mix are assumptions about a decent player (nothing was timed)."""
    per_hour = {LESSER: vanilla_kills * VANILLA_LESSER_STONE_CHANCE, GREATER: 0.0, HIGH: 0.0}
    for rank, share in (rank_mix or {}).items():
        drop = stone_drop(rank)
        if drop:
            per_hour[drop[0]] += mineshoku_kills * share * drop[1]
    return tuple(Haul(item, STONE_EMC[item], count) for item, count in per_hour.items() if count)


ACTIVE_STAGES = (
    ActiveStage(
        'surface and first caves',
        0,
        (
            Haul('minecraft:coal', 128, 40),
            Haul('minecraft:iron_ingot', 256, 30),
            Haul('minecraft:redstone', 64, 30),
            Haul('minecraft:lapis_lazuli', 864, 3),
            Haul('minecraft:bone', 144, 20),
            Haul('minecraft:gunpowder', 192, 8),
            Haul('minecraft:spider_eye', 128, 6),
            Haul('minecraft:rotten_flesh', 32, 30),
            Haul('minecraft:string', 12, 20),
        )
        + stone_hauls(30),
    ),
    ActiveStage(
        'diamonds, the Nether and structures',
        3,
        (
            Haul('minecraft:diamond', 8192, 6),
            Haul('minecraft:gold_ingot', 2048, 12),
            Haul('minecraft:ender_pearl', 1024, 4),
            Haul('minecraft:blaze_rod', 1536, 6),
            Haul('minecraft:quartz', 256, 30),
            Haul('minecraft:netherite_scrap', 12288, 0.5),
            Haul('minecraft:iron_ingot', 256, 30),
            Haul('minecraft:coal', 128, 40),
        )
        + stone_hauls(30),
    ),
    ActiveStage(
        'first labyrinths',
        6,
        (
            Haul('minecraft:diamond', 8192, 6),
            Haul('minecraft:gold_ingot', 2048, 12),
            Haul('minecraft:blaze_rod', 1536, 6),
            Haul('mushoku_tensei:mana_crystal', 1_000_000, 0.05),
        )
        + stone_hauls(30, 10, {'E': 0.4, 'D': 0.2, 'C': 0.4}),
    ),
    ActiveStage(
        'dragons and the great beasts',
        14,
        (
            Haul('mushoku_tensei:mana_crystal', 1_000_000, 0.2),
            Haul('mushoku_tensei:dragon_scale_red', 1_500_000, 0.1),
            Haul('mushoku_tensei:behemoth_core', 6_000_000, 0.08),
            Haul('mushoku_tensei:fenris_fang', 8_000_000, 0.05),
            Haul('minecraft:diamond', 8192, 6),
        )
        + stone_hauls(20, 8, {'B': 0.4, 'A': 0.3, 'S': 0.3}),
    ),
    ActiveStage(
        'labyrinth cores and relic hunting',
        24,
        (
            Haul('mushoku_tensei:mana_crystal', 1_000_000, 0.2),
            Haul('mushoku_tensei:dragon_scale_red', 1_500_000, 0.1),
            Haul('mushoku_tensei:behemoth_core', 6_000_000, 0.15),
            Haul('mushoku_tensei:fenris_fang', 8_000_000, 0.1),
            Haul('mushoku_tensei:labyrinth_core', 40_000_000, 0.05),
        )
        + stone_hauls(20, 10, {'B': 0.4, 'A': 0.3, 'S': 0.3}),
    ),
)

# Three ways through magic. The explorer has read the treatises of tiers 1 to 4 for one school (10 + 40 + 120 + 250 Knowledge) by exploring,
# which natively come from chests and librarians; the specialist buys everything for one school; the generalist does all nine schools.
PLAYSTYLES = (Playstyle('specialist', 1), Playstyle('generalist', 9), Playstyle('explorer', 1, found_knowledge=420))

# When each chapter's quests are done (ESTIMATES, nothing was timed): chapters overlap, the first takes an hour, later ones take longer. Quest
# rewards are paid inside the window in the order the quests unlock. tests/features/economy/rewards/test_real_book.py makes sure every chapter has one.
CHAPTER_WINDOWS = {
    'welcome_guide': ChapterWindow(0, 1),
    'tutorial': ChapterWindow(0, 1),
    'comfortable_life': ChapterWindow(0.5, 5),
    'equivalent_exchange': ChapterWindow(0.5, 24),
    'path_of_the_mage': ChapterWindow(0.5, 24),
    'path_of_the_swordsman': ChapterWindow(0.5, 24),
    'forge': ChapterWindow(2, 22),
    'artificer': ChapterWindow(3, 25),
    'exploration': ChapterWindow(1, 20),
    'emc_empire': ChapterWindow(3, 30),
    'adventurer': ChapterWindow(4, 20),
    'labyrinths': ChapterWindow(5, 30),
    'estate': ChapterWindow(1, 40),
    'relics': ChapterWindow(12, 30),
    'transcendence': ChapterWindow(30, 25),
}
