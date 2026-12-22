"""What exists in the game: the ids a quest may reference. Loaded from tools/data (dumped from the real 45-mod set)."""
import json
from dataclasses import dataclass

from repo import DATA

# Items from our own add-on are not in the vanilla item dump but are real.
OWN_ITEMS = frozenset({'equivalent_access:emc_voucher_' + t for t in ('bronze', 'silver', 'gold', 'platinum', 'diamond')}
                      | {'equivalent_access:knowledge_scroll', 'equivalent_access:generator_deed',
                         'equivalent_access:summon_sigil', 'equivalent_access:surveyor_compass'})
DIMENSIONS = frozenset({'minecraft:overworld', 'minecraft:the_nether', 'minecraft:the_end'})


@dataclass(frozen=True)
class Registry:
    items: frozenset
    structures: frozenset
    entities: frozenset
    dimensions: frozenset = DIMENSIONS

    @classmethod
    def load(cls, data_dir=DATA):
        ids = lambda name: frozenset((data_dir / name).read_text(encoding='utf-8').split())
        items = frozenset(json.loads((data_dir / 'all_items.json').read_text(encoding='utf-8'))['items'])
        return cls(items, ids('structure_ids.txt'), ids('entity_ids.txt'))

    def has_item(self, item_id):
        return item_id in self.items or item_id in OWN_ITEMS
