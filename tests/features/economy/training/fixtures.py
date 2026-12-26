import json

from tests.fake_chapter import M
from tools.core.constants.paths import DATA
from tools.features.shops.make_training import build

RANKS = json.loads((DATA / 'mob_ranks.json').read_text(encoding='utf-8'))


SHOP = build()


ENTRIES = {e['id']: e for e in SHOP['entries']}


def hunt(entity: str, paid: int) -> object:
    return M.Quest('q', 'Q', 'minecraft:stone', 0, 0, tasks=[M.Kill(entity)], rewards=[M.Voucher(paid)] if paid else [])
