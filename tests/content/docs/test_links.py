import re
import unittest

from tests.content.docs.fixtures import CURRENT
from tools.core.constants.paths import ROOT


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
