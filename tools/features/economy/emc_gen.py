"""Generates config/ProjectE/custom_emc.json for Mineshoku.
Inputs : data/all_items.json  (every registered item id, exported from a running game)
         data/emc_baseline.json (ProjectE pregenerated mapping with NO custom entries; used for reference values)
Output : pack/overrides/config/ProjectE/custom_emc.json  + docs/emc_sources.json (source of every value)
Priority: EXCLUDE > EXPLICIT > hand-written rules > PATTERNS (guesses, added in rounds). An item with no match gets no value.
No guess is made for what ProjectE derives from recipes (baseline), is crafted from rare parts, or was flagged by an exploit.
"""

import collections
import json
import os
import re
import sys
from pathlib import Path

from packwright.integrations.projecte.custom_emc import write_custom_emc

from tools.features.economy import emc_rarity, emc_workshop
from tools.features.economy.data import CONJURED_ITEMS  # items a spell can create: never worth EMC


def main() -> None:
    """Gives items their EMC and writes custom_emc.json and docs/emc_sources.json."""
    items = json.loads(Path('data/all_items.json').read_text(encoding='utf-8'))['items']
    LEVEL = int(sys.argv[1]) if len(sys.argv) > 1 else 2  # -1 = explicit only

    bfile = sys.argv[2] if len(sys.argv) > 2 else 'data/emc_baseline.json'
    base = {e['item']: e['emc'] for e in json.loads(Path(bfile).read_text(encoding='utf-8'))}

    EXCLUDE = re.compile(
        r'(^mysticalagriculture:|^mekanism:pellet_|^mekanism:reprocessed_|_ore$|:raw_[a-z_]+$|:block_raw_|:raw_[a-z_]+_block$|^minecraft:(raw_iron|raw_gold|raw_copper)|spawn_egg$|^minecraft:(air|command_block|chain_command_block|repeating_command_block|command_block_minecart|barrier|bedrock|debug_stick|structure_block|structure_void|jigsaw|light|knowledge_book|player_head|vault|trial_spawner|spawner|reinforced_deepslate|end_portal_frame|infested_.*|petrified_oak_slab|ominous_trial_key|trial_key|ominous_bottle|bundle|frogspawn|bee_nest|dragon_head|wither_skeleton_skull|budding_amethyst|amethyst_cluster|.*_amethyst_bud)$|creative_|^create:(debug|creative)|^mekanism:(creative_|bounding_block|cardboard_box)|admin_configurator|debug_item_gen|debug_tool|inaccessible_slot|sleeping_bag_preview|^ftbquests:|^ftblibrary:|^guideme:|ae2:guide$|^moonlight:|^mushoku_tensei:(auto_|ash_block|rune_pillar|secret_|training_dummy|journal|bestiary|spell_tome|treatise|engineering_treatise|merchant_coin|guild_emblem|ranoa_badge|asura_knight_crest|millis_knight_crest)|^lootr:|^waystones:(bound_scroll)|^create:(schedule|schematic|shopping_list|track_station|display_board|linked_controller|rare_.*_package|cardboard_package.*|incomplete_.*)|^projectexpansion:.*creative|^sophisticatedcore:xp_bucket)'
    )

    EXPLICIT = {
        # vanilla raw / ore gaps
        'minecraft:ancient_debris': 32768,
        'minecraft:elytra': 65536,
        'minecraft:totem_of_undying': 16384,
        'minecraft:experience_bottle': 1024,
        'minecraft:glass_pane': 1,
        'mekanism:dust_bronze': 160,
        'minecraft:mushroom_stem': 32,
        'minecraft:brown_mushroom_block': 32,
        'minecraft:red_mushroom_block': 32,
        # mekanism raws
        'mekanism:dust_lithium': 512,
        'mekanism:sawdust': 4,
        'mekanism:substrate': 16,
        'mekanism:bio_fuel': 1,
        'create:brass_block': 1728,
        'create:brass_nugget': 21,
        'create:brass_ingot': 192,
        # create raws
        'create:zinc_ingot': 256,
        'create:zinc_nugget': 28,
        'create:zinc_block': 2304,
        'create:powdered_obsidian': 64,
        'create:cinder_flour': 16,
        'create:wheat_flour': 24,
        'create:experience_nugget': 128,
        'create:crimsite': 16,
        'create:veridium': 16,
        'create:asurine': 16,
        'create:ochrum': 16,
        'create:limestone': 4,
        'create:refined_radiance': 8192,
        'create:shadow_steel': 8192,
        'create:chromatic_compound': 4096,
        'create:polished_rose_quartz': 256,
        'create:rose_quartz_tiles': 64,
        'create:electron_tube': 300,
        # ae2 foundations
        'ae2:certus_quartz_crystal': 256,
        'ae2:sky_stone_block': 8,
        'ae2:fluix_crystal': 512,
        'ae2:silicon': 64,
        'ae2:printed_silicon': 64,
        'ae2:matter_ball': 256,
        'ae2:quartz_fiber': 64,
        'ae2:quantum_entangled_singularity': 32768,
        # industrial foregoing foundations
        'industrialforegoing:plastic': 64,
        'industrialforegoing:pink_slime': 512,
        'industrialforegoing:pink_slime_ingot': 768,
        'industrialforegoing:dryrubber': 64,
        # flux networks
        'fluxnetworks:flux_dust': 256,
        # mineshoku foundations
        'mushoku_tensei:raw_mithril': 4096,
        'mushoku_tensei:mithril_ore': 4097,
        'mushoku_tensei:deepslate_mithril_ore': 4097,
        'mushoku_tensei:mithril_ingot': 4096,
        'mushoku_tensei:mithril_nugget': 455,
        'mushoku_tensei:mithril_block': 36864,
        'mushoku_tensei:steel_ingot': 512,
        'mushoku_tensei:steel_nugget': 57,
        'mushoku_tensei:steel_block': 4608,
        'mushoku_tensei:black_iron_ingot': 384,
        'mushoku_tensei:black_iron_nugget': 43,
        'mushoku_tensei:black_iron_block': 3456,
        'mushoku_tensei:magic_steel_ingot': 6144,
        'mushoku_tensei:magic_steel_nugget': 683,
        'mushoku_tensei:magic_steel_block': 55296,
        'mushoku_tensei:lesser_magic_stone': 512,
        'mushoku_tensei:greater_magic_stone': 2048,
        'mushoku_tensei:high_magic_stone': 8192,
        'mushoku_tensei:mana_crystal': 4096,
        'mushoku_tensei:magic_stone_dust': 128,
    }
    # Rare drop-only items and anything crafted from them: see tools/features/economy/emc_rarity.py and docs/EMC_TABLE.md
    EXPLICIT.update(emc_rarity.all_prices())
    EXPLICIT.update(emc_workshop.PRICES)
    RARE_DERIVED = emc_rarity.derived_items()  # crafted from rare parts: let ProjectE derive (never a heuristic value)

    # (regex, emc), first match wins; only for items no rule above has decided
    PATTERNS = [
        (
            r'^mushoku_tensei:.*_(spear|sword|dagger|axe|hoe|pickaxe|shovel|excavator|scythe|halberd|war_hammer|battleaxe|greatsword)$',
            3072,
        ),
        (r'^mushoku_tensei:forged_(helmet|chestplate|leggings|boots)$', 2560),
        (r'^mushoku_tensei:executioner_', 4096),
        (r'^mushoku_tensei:.*_staff$', 24576),
        (r'^mushoku_tensei:dragon_scale_', 16384),
        (r'^mushoku_tensei:dragon_bone$', 8192),
        (
            r'^mushoku_tensei:.*(dragon_pearl|heartstone|aqua_heartia|fenris_fang|wyrmfang|behemoth_core|treant_heartwood)$',
            32768,
        ),
        (r'^mushoku_tensei:labyrinth_', 262144),
        (r'^mushoku_tensei:.*_bracer$', 65536),
        (r'^mushoku_tensei:(crimson_katana|ice_blade|mirror_blade|demon_lord_axe)$', 65536),
        (
            r'^mushoku_tensei:.*_(blade|head|sheath|scabbard|fittings|shell|strap|binding|rod|guard|plate|cast|katana_saya|body|frame)$',
            256,
        ),
        (r'^mushoku_tensei:(cut_diamond|cut_emerald)$', 9000),
        (r'^mushoku_tensei:(imbued_gem)$', 16384),
        (
            r'^mushoku_tensei:(mage_|arcane_silk|silk_cloth|linen|circle_ink|.*_circle_scroll|spell_tome|carved_figurine|grout|hot_metal|inscribed)',
            1024,
        ),
        (
            r'^mushoku_tensei:(smeltery_|smithing_|casting_|melter|bellows|faucet|heater|ingot_tank|infusion_|gem_cutting|pattern_|tailors|research_desk|inscription|assembly|magic_stone_refinery|mana_reservoir|channel|sunken)',
            1024,
        ),
        (r'^mushoku_tensei:', 512),
        (r'^mekanism:module_', 65536),
        (r'^mekanism:mekasuit_', 262144),
        (r'^mekanism:meka_tool$', 524288),
        (r'^mekanism:(qio_drive_supermassive|qio_drive_time_dilating|qio_drive_hyper_dense)$', 1048576),
        (r'^mekanism:(clump|dirty_dust|crystal|shard)_(osmium|tin|lead|copper|iron|gold)$', 256),
        (r'^mekanism:(clump|dirty_dust|crystal|shard)_uranium$', 4096),
        (r'^mekanism:(clump|dirty_dust|crystal|shard)_(iron|gold|copper)$', 256),
        (r'^mekanism:(pellet_|reprocessed_)', 32768),
        (r'^mekanism:.*_bucket$', 64),
        (r'^mekanism:(supercharged_coil|dirty_netherite_scrap|hdpe_elytra)', 16384),
        (
            r'^mekanism:(antiprotonic_nucleosynthesizer|sps_|painting_machine|modification_station|portable_qio_dashboard)',
            65536,
        ),
        (r'^mekanismgenerators:(fusion_|module_)', 32768),
        (r'^mekanismgenerators:.*_bucket$', 64),
        (r'^create:crushed_raw_(zinc|tin|osmium|aluminum|nickel|silver|lead|platinum|uranium|quicksilver)', 256),
        (r'^create:crushed_raw_(copper|iron)', 128),
        (r'^create:crushed_raw_gold', 2048),
        (r'^create:(brass|golden|iron|copper)_sheet$', 256),
        (r'^create:(brass_ingot)$', 192),
        (r'^create:(brass_nugget)$', 21),
        (r'^create:.*(valve_handle|toolbox)$', 512),
        (r'^create:(cut_|polished_cut_|small_|layered_)?(ochrum|crimsite|veridium|asurine|limestone)(_.*)?$', 16),
        (r'^create:.*(casing|encased|gearbox|gearshift|clutch|cogwheel|shaft)', 160),
        (
            r'^create:(mechanical_|deployer|spout|encased_fan|millstone|crushing_wheel|depot|item_drain|chute|smart_chute|weighted_ejector|fluid_|hose_pulley|rope_pulley|steam_|blaze_|empty_blaze|portable_|clockwork|stressometer|speedometer|content_observer|nixie|redstone_|pulse_|analog|display_|transmitter|sequenced|rotation_speed|elevator|cuckoo|steam_whistle|stock_|packager|repackager|packager|factory_gauge|transmitter|propeller|whisk|extendo|wrench|potato|handheld|wand|goggles|super_glue|copper_backtank|netherite_backtank|haunted|peculiar|desk_bell|track|train_|minecart|chain_|contraption|brass_|copper_|andesite_|metal_girder|placard|controller_rail|framed|tiled|horizontal_framed|vertical_framed|copycat|honey|chocolate|sweet|builders|blaze_cake|bar_of|cardboard|pulp|sturdy_sheet|precision|unprocessed|item_vault|controls|experience_block|stockpile|attribute_filter|package_filter|crafter_slot|gantry|redstone_contact|schedule)',
            384,
        ),
        (r'^create:', 256),
        (r'^ae2:.*(_card|_press)$', 512),
        (r'^ae2:.*cell_component_', 1024),
        (r'^ae2:.*(item_storage_cell|fluid_storage_cell|portable_)', 4096),
        (r'^ae2:.*spatial', 32768),
        (r'^ae2:.*(processor)$', 768),
        (r'^ae2:.*(_cable|_smart_|_covered|_glass_cable|dense_cable)', 64),
        (r'^ae2:.*(paint_ball)$', 32),
        (r'^ae2:.*(crafting_storage)$', 2048),
        (r'^ae2:.*(sky_stone|quartz_|fluix_)', 64),
        (r'^ae2:(fluix_|certus_quartz_)(pickaxe|axe|shovel|hoe|sword)$', 1024),
        (r'^ae2:.*(p2p_tunnel)$', 2048),
        (r'^ae2:', 1024),
        (r'^industrialforegoing:.*laser_lens$', 2048),
        (r'^industrialforegoing:.*(range_addon|speed_addon|efficiency_addon)', 4096),
        (r'^industrialforegoing:mycelial_', 8192),
        (r'^industrialforegoing:infinity_', 2097152),
        (r'^industrialforegoing:.*_bucket$', 64),
        (r'^industrialforegoing:machine_frame_', 1024),
        (r'^industrialforegoing:conveyor', 256),
        (r'^industrialforegoing:', 16384),
        (r'^mysticalagriculture:.*_seeds$', 2048),
        (r'^mysticalagriculture:.*_essence$', 256),
        (r'^mysticalagriculture:.*augment$', 16384),
        (
            r'^mysticalagriculture:(inferium|prudentium)_(pickaxe|axe|shovel|hoe|sword|scythe|crossbow|bow|watering_can|chestplate|helmet|leggings|boots)$',
            4096,
        ),
        (r'^mysticalagriculture:(tertium|imperium)_', 32768),
        (r'^mysticalagriculture:(supremium|awakened_supremium)_', 262144),
        (r'^mysticalagriculture:.*(growth_accelerator|farmland)$', 2048),
        (r'^mysticalagriculture:.*_upgrade$', 8192),
        (r'^mysticalagriculture:', 2048),
        (r'^sophisticatedstorage:.*(upgrade)$', 4096),
        (r'^sophisticatedstorage:.*(chest|barrel|shulker_box|tank)', 2048),
        (r'^sophisticatedbackpacks:.*(upgrade)$', 4096),
        (r'^sophisticatedbackpacks:.*backpack$', 4096),
        (r'^fluxnetworks:', 4096),
        (r'^waystones:', 512),
        (r'^projectexpansion:.*ianthium', 16384),
        (r'^projecte:tome$', 1000000),
        (r'^pipez:', 2048),
        (r'^sophisticated', 2048),
        (r'^minecraft:.*_slab$', 16),
        (r'^minecraft:.*_stained_glass_pane$', 1),
        (r'^minecraft:.*', 256),
    ]
    PAT = [(re.compile(p), v) for p, v in PATTERNS]
    RES = {
        'iron': 256,
        'gold': 2048,
        'copper': 128,
        'diamond': 8192,
        'emerald': 16384,
        'coal': 128,
        'redstone': 64,
        'lapis': 864,
        'quartz': 256,
        'netherite': 57344,
        'tin': 256,
        'lead': 256,
        'osmium': 512,
        'uranium': 4096,
        'zinc': 256,
        'silver': 256,
        'nickel': 256,
        'aluminum': 256,
        'platinum': 512,
        'bronze': 160,
        'steel': 512,
        'brass': 192,
    }

    def special(it: str) -> int | None:
        """The value a hand-written rule gives this item, or None when no rule applies."""
        ns, n = it.split(':')
        m = re.match(r'^(dust|crushed_raw|clump|dirty_dust|crystal|shard)_(\w+)$', n)
        if m and m.group(2) in RES:
            return (
                base.get(ns + ':ingot_' + m.group(2))
                or base.get('minecraft:' + m.group(2) + '_ingot')
                or base.get('mekanism:ingot_' + m.group(2))
                or RES[m.group(2)]
            )
        m = re.match(r'^mysticalagriculture:(\w+)_essence$', it)
        if m:
            t = {
                'inferium': 16,
                'prudentium': 64,
                'tertium': 256,
                'imperium': 1024,
                'supremium': 4096,
                'awakened_supremium': 16384,
            }
            if m.group(1) in t:
                return t[m.group(1)]
            if m.group(1) in RES:
                return max(RES[m.group(1)] // 4, 1)
        return None

    for it in list(items):
        m = re.match(r'^minecraft:dead_(.*coral.*)$', it)
        if m and 'minecraft:' + m.group(1) in base:
            EXPLICIT[it] = base['minecraft:' + m.group(1)]

    def level(it: str) -> int:
        """In which round a guessed value is added: tools and armour wait for the later one."""
        n = it.split(':')[1]
        if re.search(
            r'(ingot|nugget|essence|dust|crystal|gem|shard|sheet|plastic|slime|flour|alloy|_bucket|seeds|pellet|clump|substrate|fragment|sawdust|lens|scale|bone|heart|core$|pearl|stone$)',
            n,
        ):
            return 0
        if re.search(
            r'(card|press|processor|component|circuit|plate|cell_housing|casing|frame|blade|head|sheath|scabbard|fitting|shell|strap|binding|rod|guard|cast|cable|tunnel|mechanism|cloth|ink|scroll|upgrade|addon|cogwheel|shaft)',
            n,
        ):
            return 1
        return 2

    drop = (
        set(json.loads(Path('data/emc_pattern_drop.json').read_text(encoding='utf-8')))
        if os.path.exists('data/emc_pattern_drop.json')
        else set()
    )
    prev = (
        json.loads(Path('cache/entries_prev.json').read_text(encoding='utf-8'))
        if LEVEL > 0 and os.path.exists('cache/entries_prev.json')
        else {}
    )
    entries = {}
    report: collections.Counter = collections.Counter()
    src: dict[str, tuple[str, int | None]] = {}
    for it in items:
        if EXCLUDE.search(it) or it in CONJURED_ITEMS:
            report['excluded'] += 1
            src[it] = ('excluded', None)
            continue
        sp = special(it)
        if it in EXPLICIT:
            entries[it] = EXPLICIT[it]
            src[it] = ('explicit', EXPLICIT[it])
            report['explicit'] += 1
            continue
        if sp is not None:
            entries[it] = sp
            src[it] = ('rule', sp)
            report['rule'] += 1
            continue
        if it in drop or it in RARE_DERIVED or it in emc_workshop.DERIVED:
            report['dropped_to_recipe'] += 1
            continue
        if it in prev:
            entries[it] = prev[it]
            src[it] = ('pattern', prev[it])
            report['pattern'] += 1
            continue
        if it in base:
            report['derived_by_projecte'] += 1
            continue
        if LEVEL < 0 or level(it) > LEVEL:
            report['deferred'] += 1
            continue
        for rx, v in PAT:
            if rx.search(it):
                entries[it] = v
                src[it] = ('pattern', v)
                report['pattern'] += 1
                break
        else:
            report['unassigned'] += 1
            src[it] = ('unassigned', None)
    Path('cache/entries_prev.json').write_text(
        json.dumps({k: v for k, v in entries.items() if src[k][0] == 'pattern'}), encoding='utf-8'
    )
    out = 'pack/overrides/config/ProjectE/custom_emc.json'
    write_custom_emc(Path(out), entries, 'Generated by tools/features/economy/emc_gen.py - do not edit by hand')
    Path('docs/emc_sources.json').write_text(json.dumps(src, indent=0), encoding='utf-8')
    print(dict(report), 'entries', len(entries))
    print('unassigned:', [k for k, v in src.items() if v[0] == 'unassigned'])


if __name__ == '__main__':
    main()
