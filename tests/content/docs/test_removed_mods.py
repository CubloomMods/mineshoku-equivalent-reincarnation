import unittest

from tests.content.docs.fixtures import CURRENT, EXPLAINS_REMOVAL, GENERATED, NOT_THE_MOD, REMOVED, lines
from tools.core.constants.paths import ROOT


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
