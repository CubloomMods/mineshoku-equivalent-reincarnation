"""The pack calls Equivalent Access's Estate the Chronicle, and its holdings stories."""

import json
import re
import unittest

from tools.core.constants.paths import ROOT

LANG = ROOT / 'pack' / 'overrides' / 'kubejs' / 'assets' / 'equivalent_access' / 'lang' / 'en_us.json'
RENAMED = (
    'item.equivalent_access.keepsake',
    'item.equivalent_access.keepsake.named',
    'tooltip.equivalent_access.keepsake',
    'message.equivalent_access.keepsake_unknown',
    'message.equivalent_access.story_bought',
    'tab.equivalent_access.chronicle',
    'screen.equivalent_access.chronicle.title',
    'screen.equivalent_access.chronicle.notice_many',
    'narration.equivalent_access.chronicle.previous',
    'narration.equivalent_access.chronicle.next',
    'screen.equivalent_access.chronicle.loading',
    'skills.equivalent_access.need.stories',
)
MOD_WORDS = re.compile(r'estate|holding|deed', re.I)


class ChronicleWordsTests(unittest.TestCase):
    """Class ChronicleWords behaves correctly"""

    def test_every_name_the_mod_gives_the_estate_is_the_packs_own(self) -> None:
        words = json.loads(LANG.read_text(encoding='utf-8'))
        for key in RENAMED:
            with self.subTest(key=key):
                self.assertIsNone(MOD_WORDS.search(words[key]))


if __name__ == '__main__':
    unittest.main()
