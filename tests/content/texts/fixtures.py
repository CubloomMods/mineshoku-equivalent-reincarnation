import json

from tools.core.constants.paths import EA_CONFIG_DIR
from tools.features.progression.chapters.mage import MageChapter

SHOPS = {
    name: json.loads((EA_CONFIG_DIR / 'shops' / (name + '.json')).read_text(encoding='utf-8'))
    for name in ('library', 'locator', 'training')
}


MAGE = {q.key: q for q in MageChapter().quests()}
