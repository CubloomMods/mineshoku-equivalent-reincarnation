"""What exists in the game: the ids a quest (or any generator) may reference, loaded from id dumps taken from the real mod set.

Reusable across packs: pass your own data directory, extra item ids and the namespaces of mods you removed.
Layout of the data directory: all_items.json ({"items": [...]}), structure_ids.txt, entity_ids.txt (whitespace separated ids).
"""
import json
from dataclasses import dataclass

DEFAULT_DIMENSIONS = frozenset({'minecraft:overworld', 'minecraft:the_nether', 'minecraft:the_end'})


class StaleRegistryError(ValueError):
    """The id dumps still contain ids of mods that are no longer installed, so validation would accept dead references."""


@dataclass(frozen=True)
class Registry:
    items: frozenset
    structures: frozenset
    entities: frozenset
    dimensions: frozenset = DEFAULT_DIMENSIONS
    extra_items: frozenset = frozenset()   # real items missing from the dump, e.g. those of a mod built in the same pack

    @classmethod
    def load(cls, data_dir, extra_items=(), removed_namespaces=()):
        read_ids = lambda name: frozenset((data_dir / name).read_text(encoding='utf-8').split())
        items = frozenset(json.loads((data_dir / 'all_items.json').read_text(encoding='utf-8'))['items'])
        registry = cls(items, read_ids('structure_ids.txt'), read_ids('entity_ids.txt'), extra_items=frozenset(extra_items))
        stale = registry.ids_in_namespaces(removed_namespaces)
        if stale:
            raise StaleRegistryError('id dumps list %d ids of removed mods (re-dump or prune): %s' % (len(stale), ', '.join(sorted(stale)[:6])))
        return registry

    def ids_in_namespaces(self, namespaces):
        wanted = set(namespaces)
        everything = self.items | self.structures | self.entities
        return sorted(i for i in everything if i.split(':')[0] in wanted)

    def has_item(self, item_id):
        return item_id in self.items or item_id in self.extra_items
