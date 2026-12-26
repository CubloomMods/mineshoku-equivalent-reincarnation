import json

from tools.core.constants.paths import EA_CONFIG_DIR
from tools.features.progression.chapters import ALL

MILESTONES = json.loads((EA_CONFIG_DIR / 'milestones.json').read_text(encoding='utf-8'))


MAGE = next(c for c in ALL if c.key == 'path_of_the_mage')


SWORD = next(c for c in ALL if c.key == 'path_of_the_swordsman')
