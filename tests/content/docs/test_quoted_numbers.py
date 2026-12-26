import json
import re
import unittest

from tests.content.docs.fixtures import CURRENT
from tools.core.constants.paths import ROOT
from tools.features.progression.chapters import ALL
from tools.features.shops.make_library import sold


class QuotedNumbersTests(unittest.TestCase):
    """Class QuotedNumbers behaves correctly"""

    def text(self) -> object:
        """What each document says about the pack today: released changelog entries and the test report are history."""
        texts = {p: p.read_text(encoding='utf-8') for p in CURRENT if p.name not in ('QUEST_BOOK.md', 'TEST_REPORT.md')}
        changelog = ROOT / 'CHANGELOG.md'
        texts[changelog] = re.split(r'(?m)^## \d', texts[changelog])[0]
        return texts

    def test_chapter_and_quest_counts_match_the_book(self) -> None:
        chapters, quests = len(ALL), sum(len(c.quests()) for c in ALL)
        found = 0
        for path, text in self.text().items():
            for c, q in re.findall(r'(\d+) chapters?,? (?:and )?(\d+) quests', text):
                found += 1
                self.assertEqual((int(c), int(q)), (chapters, quests), path.name)
        self.assertGreater(found, 0, 'at least one document should state the size of the book')

    def test_pinned_mod_count_matches_the_lock_file(self) -> None:
        mods = len(json.loads((ROOT / 'pack' / 'mods.lock.json').read_text(encoding='utf-8')))
        found = 0
        for path, text in self.text().items():
            for n in re.findall(r'(\d+) pinned mods', text):
                found += 1
                self.assertEqual(int(n), mods, path.name)
        self.assertGreater(found, 0)

    def test_spell_count_matches_the_library(self) -> None:
        spells = len(sold(json.loads((ROOT / 'data' / 'spells.json').read_text(encoding='utf-8'))))
        for path, text in self.text().items():
            for n in re.findall(r'(\d+) (?:Mineshoku )?spells\b', text):
                if int(n) > 20:
                    self.assertEqual(int(n), spells, path.name)
