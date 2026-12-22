"""This pack's view of the game registry: its own add-on items are real, and the machine mods that were removed must not linger."""
from lib.registry import Registry
from repo import DATA

# Items from our own add-on are not in the item dump but are real.
OWN_ITEMS = frozenset({'equivalent_access:emc_voucher_' + t for t in ('bronze', 'silver', 'gold', 'platinum', 'diamond')}
                      | {'equivalent_access:knowledge_scroll', 'equivalent_access:generator_deed',
                         'equivalent_access:summon_sigil', 'equivalent_access:surveyor_compass'})

# Removed on purpose (adventure focus, no machine mods). Their ids must never appear in the dumps.
REMOVED_MOD_NAMESPACES = ('create', 'mekanism', 'mekanismgenerators', 'industrialforegoing', 'titanium', 'mysticalagriculture',
                          'mysticalagradditions', 'cucumber', 'ae2', 'guideme', 'fluxnetworks', 'pipez')


def load_registry(data_dir=DATA):
    return Registry.load(data_dir, extra_items=OWN_ITEMS, removed_namespaces=REMOVED_MOD_NAMESPACES)
