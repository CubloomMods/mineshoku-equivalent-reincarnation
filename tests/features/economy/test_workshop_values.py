import json
import unittest

from tools.core.constants.paths import OVERRIDES, ROOT
from tools.features.economy import emc_workshop

ENTRIES = json.loads((OVERRIDES / 'config' / 'ProjectE' / 'custom_emc.json').read_text(encoding='utf-8'))['entries']
CUSTOM = {e['id']: e['emc'] for e in ENTRIES}
SOURCES = json.loads((ROOT / 'docs' / 'emc_sources.json').read_text(encoding='utf-8'))


class WorkshopValuesTests(unittest.TestCase):
    """Class WorkshopValues behaves correctly"""

    def test_prices_are_written_to_the_pack(self) -> None:
        for item, value in emc_workshop.PRICES.items():
            self.assertEqual(CUSTOM[item], value, item)

    def test_derived_items_get_no_value_of_their_own(self) -> None:
        for item in emc_workshop.DERIVED:
            self.assertNotIn(item, CUSTOM)

    def test_derived_items_are_never_guessed(self) -> None:
        guessed = {item for item, source in SOURCES.items() if source[0] == 'pattern'}
        self.assertEqual(guessed & emc_workshop.DERIVED, set())


if __name__ == '__main__':
    unittest.main()
