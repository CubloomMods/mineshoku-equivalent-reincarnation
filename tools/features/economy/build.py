"""Writes the pack's Equivalent Access files: item values, compasses, schools, Bestiary, Estate and rewards.

Run from the repository root:  python -m tools.features.economy.build
"""

import json
from pathlib import Path

from packwright.integrations.equivalent_access import config_files
from packwright.integrations.equivalent_access.bestiary_files import bestiary_files
from packwright.integrations.equivalent_access.holdings_file import holdings_file
from packwright.integrations.equivalent_access.values_file import VariantPrices, values_file

from tools.core.constants.paths import DATA, EA_CONFIG_DIR
from tools.features.economy.compasses import compasses
from tools.features.economy.creatures import SUMMONABLE
from tools.features.economy.estate import HOLDINGS, REPLACED
from tools.features.economy.rewards import KNOWLEDGE_SETS, rewards
from tools.features.economy.schools import schools
from tools.features.economy.values import BOOK, ITEM_VALUES, MOD, SPELL_COMPONENT, SPELL_TOME, TOME_VALUES


def spell_tome(data: Path = DATA) -> VariantPrices:
    """Every spell's tome, priced by the spell's rank. Raises ValueError on a rank with no price."""
    spells = json.loads((data / 'spells.json').read_text(encoding='utf-8'))
    unknown = sorted({spell['rank'] for spell in spells} - set(TOME_VALUES))
    if unknown:
        raise ValueError(f'no tome price for the ranks {unknown}')
    prices = {spell['id']: TOME_VALUES[spell['rank']] for spell in spells}
    return VariantPrices(SPELL_TOME, SPELL_COMPONENT, prices, BOOK)


def values() -> dict[str, object]:
    """The content of the pack's value file."""
    plain = {'%s:%s' % (MOD, name): value for name, value in ITEM_VALUES.items()}
    entries = values_file(plain, (spell_tome(),))['values']
    assert isinstance(entries, dict)
    # A treatise is a book too: selling one must not let the player buy treatises.
    entries[MOD + ':treatise'] = {'value': ITEM_VALUES['treatise'], 'learns': BOOK}
    return {'values': entries}


def main() -> None:
    """Writes the value file into the pack."""
    content = values()
    config_files.write(EA_CONFIG_DIR / 'economy' / 'values', {'mineshoku.json': content})
    config_files.write(EA_CONFIG_DIR / 'compasses', {'places.json': compasses()})
    config_files.write(EA_CONFIG_DIR / 'skills', schools())
    for folder, files in bestiary_files(MOD, SUMMONABLE).items():
        config_files.write(EA_CONFIG_DIR / 'bestiary' / folder, files)
    config_files.write(EA_CONFIG_DIR / 'estate', {'holdings.json': holdings_file(HOLDINGS, REPLACED)})
    config_files.write(EA_CONFIG_DIR / 'rewards', {'rewards.json': rewards(), 'knowledge_sets.json': KNOWLEDGE_SETS})
    entries = content['values']
    assert isinstance(entries, dict)
    print(f'{len(entries)} item values')


if __name__ == '__main__':
    main()
