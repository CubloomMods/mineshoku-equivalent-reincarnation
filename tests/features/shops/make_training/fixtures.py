import json

from tools.core.constants.paths import DATA
from tools.features.shops.make_training import build

RANKS = json.loads((DATA / 'mob_ranks.json').read_text(encoding='utf-8'))


SHOP = build()


ENTRIES = {e['id']: e for e in SHOP['entries']}
