"""Values of the new items ProjectE cannot work out: built at a workshop station, grown, written, or no longer made.

A part built at a station is worth what goes into it, so building it neither prints EMC nor makes it cheap to buy.
"""

PRICES = {
    'mushoku_tensei:calibrated_hinge': 192,
    'mushoku_tensei:calibrated_limb': 192,
    'mushoku_tensei:limb_assembly': 192,
    'mushoku_tensei:engraved_core_stone': 400_072,
    'mushoku_tensei:assembled_core': 2_827_960,
    'mushoku_tensei:automaton_core': 2_827_960,
    'mushoku_tensei:layered_circle': 426,
    'mushoku_tensei:circle_floor': 72,
    # its recipe takes a part nothing makes, so ProjectE cannot work it out: the sum of the other parts
    'mushoku_tensei:artificer_arm': 1_024_904,
    'mushoku_tensei:sokas_grass': 64,
    'mushoku_tensei:formula_scroll': 32,
    'mushoku_tensei:formula_tablet': 1,
    # registered by the mod, but nothing in it makes them
    'mushoku_tensei:automaton_frame': 1152,
    'mushoku_tensei:broken_automaton': 1152,
    'mushoku_tensei:porcelain_shell': 64,
    'mushoku_tensei:sensor_head': 320,
}

# Crafted at a table: ProjectE adds up the recipe, so these never get a guessed value.
DERIVED = frozenset(
    'mushoku_tensei:' + name
    for name in (
        'artificers_loupe',
        'artificial_flesh',
        'blade_arm',
        'core_frame',
        'core_stone_blank',
        'doll_research_notes',
        'engravers_loupe',
        'grip_hand',
        'harvest_shears',
        'hinge_assembly',
        'lantern_circle',
        'lens_head',
        'magic_armor_cuirass',
        'magic_armor_greaves',
        'magic_armor_helm',
        'magic_armor_sabatons',
        'mana_gauge',
        'moulding_clay',
        'reserve_cell',
        'sentinel_circle',
        'sokas_tea',
        'spirit_scroll',
        'spring_circle',
        'surveyors_chart',
        'treant_sap',
        'ward_circle',
        'arcane_device',
        'artificer_bench',
        'assembly_cradle',
        'barrier_gauge',
        'experiment_bench',
        'flesh_table',
        'gait_frame',
        'joint_stand',
        'mana_conduit',
        'teleport_anchor',
    )
)
