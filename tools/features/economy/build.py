"""Writes the pack's Equivalent Access value file from `values.py` and the spell dump.

Run from the repository root:  python -m tools.features.economy.build
"""

import json
from pathlib import Path

from packwright.integrations.equivalent_access import config_files
from packwright.integrations.equivalent_access.values_file import VariantPrices, values_file

from tools.core.constants.paths import DATA, EA_CONFIG_DIR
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
    entries = content['values']
    assert isinstance(entries, dict)
    print(f'{len(entries)} item values')


if __name__ == '__main__':
    main()
