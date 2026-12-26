import json
import re
import unittest
import zipfile

from tools.core.constants.paths import ROOT
from tools.features.progression.chapters import ALL


# Quest text names a key binding by its language id ({key.<id>}), never by the letter, so it stays true after a rebind.
class QuestTextKeyNamesTests(unittest.TestCase):
    """Class QuestTextKeyNames behaves correctly"""

    ALLOWED = {
        line.strip()
        for line in (ROOT / 'data' / 'key_lang_ids.txt').read_text(encoding='utf-8').splitlines()
        if line.strip() and not line.startswith('#')
    }
    SUBSTITUTE = re.compile(r'\{(key\.[A-Za-z0-9_.]+)\}')
    HARDCODED = [
        re.compile(p)
        for p in (
            r'(?i)\bapostrophe\b',
            r'\bLeft Alt\b',
            r'(?i)\bmiddle mouse\b',
            r'\b(?:[Pp]ress|[Hh]old|[Tt]ap|[Ww]ith|[Kk]ey)\s+\(?[A-Z]\)?(?![\w\'])',
            r'\([A-Z]\)',
        )
    ]

    def texts(self) -> object:
        """Every piece of quest text the player reads."""
        for chapter in ALL:
            for quest in chapter.quests():
                for line in [quest.title, quest.subtitle or ''] + list(quest.desc):
                    yield '%s/%s' % (chapter.key, quest.key), line

    def test_no_key_letter_or_key_name_is_written_into_the_text(self) -> None:
        for where, line in self.texts():
            for pattern in self.HARDCODED:
                self.assertIsNone(pattern.search(line), '%s: %r' % (where, line))

    def test_every_key_substitute_is_a_known_binding(self) -> None:
        found = 0
        for where, line in self.texts():
            for key in self.SUBSTITUTE.findall(line):
                found += 1
                self.assertIn(key, self.ALLOWED, where)
        self.assertGreater(found, 0)

    def test_every_listed_binding_has_a_language_entry_in_its_mod(self) -> None:
        mods = {
            'key.mushoku_tensei.': 'cache/jars/10372391-mushoku_tensei-0.1.0-alpha-m195.jar',
            'key.ftbchunks.': 'cache/jars/10122163-ftb-chunks-neoforge-2101.1.25.jar',
        }
        for prefix, jar in mods.items():
            path = ROOT / jar
            if not path.exists():
                self.skipTest('mod jars are not fetched')
            namespace = prefix.split('.')[1]
            with zipfile.ZipFile(path) as z:
                lang = json.loads(z.read('assets/%s/lang/en_us.json' % namespace).decode('utf-8'))
            for key in (k for k in self.ALLOWED if k.startswith(prefix)):
                self.assertIn(key, lang, key)
