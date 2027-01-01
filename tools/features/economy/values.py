"""What Mineshoku's items are worth. Vanilla items keep Equivalent Access's own values.

Only items that cannot be crafted get a value here; the mod prices crafted items from their recipes, so that no recipe
makes money. What Mineshoku's own stations make, such as mana crystals, dust, steels and forged parts, is left out and
cannot be sold: the mod cannot see those recipes, so a price could let cheap inputs become money.
"""

MOD = 'mushoku_tensei'
SPELL_TOME = MOD + ':spell_tome'
SPELL_COMPONENT = MOD + ':spell'
BOOK = 'minecraft:book'

# For scale: a diamond is 8,000 and an emerald 2,000 in the mod's values.
DRAGON_SCALES = {
    'red': 30000,
    'blue': 30000,
    'earth': 30000,
    'snow_dragon': 20000,
    'snow_drake': 20000,
    'wyvern': 10000,
}
WOODS = (
    'duskpine',
    'elderoak',
    'frostwood',
    'giantwood',
    'palmwood',
    'saintwood',
    'skywood',
    'sunwood',
    'thornwood',
)
ITEM_VALUES = {
    # Magic stones drop by a monster's guild rank.
    'lesser_magic_stone': 2000,
    'greater_magic_stone': 10000,
    'high_magic_stone': 40000,
    # Boss parts.
    'dragon_bone': 20000,
    **{'dragon_scale_' + kind: value for kind, value in DRAGON_SCALES.items()},
    'red_dragon_heartstone': 500000,
    'blue_dragon_pearl': 400000,
    'labyrinth_core': 400000,
    'behemoth_core': 300000,
    'fenris_fang': 200000,
    'treant_heartwood': 200000,
    'executioner_hood': 15000,
    'executioner_cuirass': 15000,
    'executioner_greaves': 15000,
    'executioner_boots': 15000,
    # Found in ruins and workshops.
    'ancient_fragment': 5000,
    'ancient_automaton_head': 10000,
    'ancient_automaton_core': 10000,
    'ancient_automaton_frame': 10000,
    'ancient_automaton_arm': 10000,
    'ancient_automaton_leg': 10000,
    'automaton_schematic': 8000,
    # Dug and gathered.
    'raw_mithril': 3000,
    'sokas_grass': 100,
    'treatise': 5000,
    **{wood + '_log': 20 for wood in WOODS},
    **{'stripped_%s_log' % wood: 20 for wood in WOODS},
    **{wood + '_sapling': 5 for wood in WOODS},
}

# A spell tome sells well by its spell's rank, and teaches only a plain book.
TOME_VALUES = {
    'elementary': 5000,
    'intermediate': 15000,
    'advanced': 40000,
    'saint': 120000,
    'king': 300000,
    'emperor': 750000,
    'god': 2000000,
}
