import json

from tools.core.constants.paths import DATA

SPELLS = json.loads((DATA / 'spells.json').read_text(encoding='utf-8'))
