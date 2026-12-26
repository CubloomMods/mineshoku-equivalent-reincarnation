import json

from tools.core.constants.paths import DATA
from tools.features.economy.ladder import RANKS
from tools.features.shops.make_library import library_builder, sold

SPELLS = sold(json.loads((DATA / 'spells.json').read_text(encoding='utf-8')))


NAMES = json.loads((DATA / 'spell_names.json').read_text(encoding='utf-8'))


SHOP = library_builder(SPELLS, NAMES).build()


SPELL_ROWS = {e['id']: e for e in SHOP['entries'] if not e['id'].startswith('study_')}


STUDY_ROWS = {e['id']: e for e in SHOP['entries'] if e['id'].startswith('study_')}


RANK = {s['id'].split(':')[1]: s['rank'] for s in SPELLS}


SCHOOL = {s['id'].split(':')[1]: s['school'] for s in SPELLS}


RANK_BY_NAME = {r.name: r for r in RANKS}


ROW_CHARS = 16


def conditions(entry: dict, key: str) -> object:
    """The requirements of a shop row that look at one player value."""
    return [r for r in entry['requires'] if key in r]


def minimum(entry: dict, fact: str) -> object:
    """The minimum a row asks of one player value."""
    return [r['min'] for r in entry['requires'] if r.get('fact') == fact and 'min' in r]
