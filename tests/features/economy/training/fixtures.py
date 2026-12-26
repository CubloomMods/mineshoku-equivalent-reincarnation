import json

from packwright.integrations.equivalent_access.rewards import Voucher

from tests.fake_chapter import M
from tools.core.constants.paths import DATA
from tools.features.shops.make_training import build

RANKS = json.loads((DATA / 'mob_ranks.json').read_text(encoding='utf-8'))


SHOP = build()


ENTRIES = {e['id']: e for e in SHOP['entries']}


def hunt(entity: str, paid: int) -> object:
    """A quest to kill a creature, paying a voucher when `paid` is not zero."""
    return M.Quest('q', 'Q', 'minecraft:stone', 0, 0, tasks=[M.Kill(entity)], rewards=[Voucher(paid)] if paid else [])
