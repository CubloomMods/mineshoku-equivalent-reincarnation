import json
import unittest

from tests.features.shops.make_library.fixtures import SHOP
from tools.core.constants.paths import EA_CONFIG_DIR


class CommittedFileTests(unittest.TestCase):
    """Class CommittedFile behaves correctly"""

    def test_the_committed_library_equals_the_builder_output(self) -> None:
        committed = json.loads((EA_CONFIG_DIR / 'shops' / 'library.json').read_text(encoding='utf-8'))
        self.assertEqual(committed, json.loads(json.dumps(SHOP)))
