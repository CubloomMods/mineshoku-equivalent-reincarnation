"""This pack's view of the game registry: its own add-on items are real, and the machine mods that were removed must not linger."""

import json
from pathlib import Path

from packwright.shared.registry import Registry

from tools.core.constants.paths import DATA
from tools.core.constants.places import SWORD_GOD_DOJO

# Items from our own add-on are not in the item dump but are real.
OWN_ITEMS = frozenset(
    {'equivalent_access:emc_voucher_' + t for t in ('bronze', 'silver', 'gold', 'platinum', 'diamond')}
    | {
        'equivalent_access:knowledge_scroll',
        'equivalent_access:generator_deed',
        'equivalent_access:summon_sigil',
        'equivalent_access:surveyor_compass',
    }
)

# Landmarks this pack gives Steadings (config/steadings/landmarks) are not in the structure dump but are real.
OWN_STRUCTURES = frozenset({SWORD_GOD_DOJO})

# Removed on purpose (adventure focus, no machine mods). Their ids must never appear in the dumps.
REMOVED_MOD_NAMESPACES = (
    'create',
    'mekanism',
    'mekanismgenerators',
    'industrialforegoing',
    'titanium',
    'mysticalagriculture',
    'mysticalagradditions',
    'cucumber',
    'ae2',
    'guideme',
    'fluxnetworks',
    'pipez',
)


def load_registry(data_dir: Path = DATA) -> Registry:
    """What exists in the game, including the pack's own additions."""
    return Registry.load(
        data_dir, extra_items=OWN_ITEMS, removed_namespaces=REMOVED_MOD_NAMESPACES, extra_structures=OWN_STRUCTURES
    )


def load_spell_ids(data_dir: Path = DATA) -> frozenset[str]:
    """Every Mineshoku spell id, from the dump of the game's spell registry."""
    return frozenset(s['id'] for s in json.loads((data_dir / 'spells.json').read_text(encoding='utf-8')))


def load_technique_ids(data_dir: Path = DATA) -> frozenset[str]:
    """Every Mineshoku sword technique id, from data/techniques.json (read from the mod's `ModTechniques`)."""
    return frozenset(t['id'] for t in json.loads((data_dir / 'techniques.json').read_text(encoding='utf-8')))
