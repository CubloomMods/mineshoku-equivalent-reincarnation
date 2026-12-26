"""The documents must not rot: removed mods stay in history, quoted counts match the data, links resolve."""

import json
import re
import unittest
from pathlib import Path

from tools.core.constants.paths import ROOT
from tools.features.progression.chapters import ALL

CURRENT = [ROOT / 'README.md', ROOT / 'PLAN.md', ROOT / 'CHANGELOG.md', ROOT / 'tools' / 'README.md'] + [
    p for p in sorted((ROOT / 'docs').glob('*.md'))
]
GENERATED = {
    'QUEST_BOOK.md',
    'MOD_INVENTORY.md',
}  # written by tools; the first lists chapters, the second the rejected mods
REMOVED = re.compile(
    r'\b(Create|Mekanism|Industrial Foregoing|Titanium|Mystical Agriculture|Cucumber|AE2|Applied Energistics|GuideME|'
    r'Flux Networks|Pipez)\b|\b(ae2|mekanism|industrialforegoing|mysticalagriculture|fluxnetworks|pipez):'
)
EXPLAINS_REMOVAL = re.compile(r'removed|no longer|rejected|earlier|older|52-mod|machine mods|history|was|were', re.I)
NOT_THE_MOD = re.compile(r'Create Custom Profile|Create one back|Create a ')


def lines(path: Path) -> object:
    return path.read_text(encoding='utf-8').splitlines()


class RemovedModsTests(unittest.TestCase):
    """Class RemovedMods behaves correctly"""

    def test_current_documents_mention_a_removed_mod_only_to_say_it_was_removed(self) -> None:
        for path in CURRENT:
            if path.name in GENERATED:
                continue
            for number, line in enumerate(lines(path), 1):
                if REMOVED.search(line) and not NOT_THE_MOD.search(line):
                    self.assertRegex(
                        line,
                        EXPLAINS_REMOVAL,
                        '%s:%d talks about a removed mod as if it were installed: %s'
                        % (path.name, number, line.strip()[:100]),
                    )

    def test_history_is_marked_as_history(self) -> None:
        readme = (ROOT / 'docs' / 'history' / 'README.md').read_text(encoding='utf-8')
        self.assertIn('different pack', readme)
        for path in (ROOT / 'docs' / 'history').glob('*.md'):
            self.assertTrue(
                path.name == 'README.md' or path.name in readme, '%s is not listed in the history README' % path.name
            )


class QuotedNumbersTests(unittest.TestCase):
    """Class QuotedNumbers behaves correctly"""

    def text(self) -> object:
        return {p: p.read_text(encoding='utf-8') for p in CURRENT if p.name != 'QUEST_BOOK.md'}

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
        spells = len(json.loads((ROOT / 'data' / 'spells.json').read_text(encoding='utf-8')))
        for path, text in self.text().items():
            for n in re.findall(r'(\d+) (?:Mineshoku )?spells\b', text):
                if int(n) > 20:
                    self.assertEqual(int(n), spells, path.name)


class LinksTests(unittest.TestCase):
    """Class Links behaves correctly"""

    def test_relative_links_in_current_documents_resolve(self) -> None:
        for path in CURRENT:
            for target in re.findall(r'\]\(([^)#\s]+)(?:#[^)]*)?\)', path.read_text(encoding='utf-8')):
                if re.match(r'[a-z]+://', target) or target.startswith('mailto:'):
                    continue
                self.assertTrue(
                    (path.parent / target).exists(), '%s links to %s which does not exist' % (path.name, target)
                )

    def test_every_document_the_readme_names_exists(self) -> None:
        text = (ROOT / 'README.md').read_text(encoding='utf-8')
        for name in re.findall(r'\b(docs/[A-Za-z_]+\.md|PLAN\.md|CHANGELOG\.md)', text):
            self.assertTrue((ROOT / name).exists(), name)


if __name__ == '__main__':
    unittest.main()
