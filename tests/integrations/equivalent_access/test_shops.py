import json
import tempfile
import unittest
from pathlib import Path

from tools.integrations.equivalent_access import shops


def empty_shop(facts=None):
    return shops.shop(shop_id='s', title='T', icon='i', order=1, categories=[], entries=[], facts=facts)


class ShopsTests(unittest.TestCase):
    """Class Shops behaves correctly"""

    def test_shop_has_facts_only_when_given(self):
        self.assertNotIn('facts', empty_shop())
        self.assertEqual(list(empty_shop({'a': 'b'}))[4], 'facts')

    def test_write_shop_names_the_file_after_the_shop(self):
        with tempfile.TemporaryDirectory() as tmp:
            shops.write_shop(Path(tmp), empty_shop())
            written = json.loads((Path(tmp) / 'shops' / 's.json').read_text(encoding='utf-8'))
        self.assertEqual(written, empty_shop())
