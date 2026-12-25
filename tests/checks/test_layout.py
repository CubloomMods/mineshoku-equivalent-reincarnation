"""The layout rules that a file move could silently break (PY-003, PACK-016)."""

import ast
import unittest

from tools.core.constants.paths import ROOT


class LayoutTests(unittest.TestCase):
    """Class Layout behaves correctly"""

    def sources(self):
        return [p for folder in ('tools', 'tests') for p in (ROOT / folder).rglob('*.py')]

    def test_sources_never_edit_the_import_path(self):
        needle = 'sys.' + 'path'  # split so that this file does not match itself
        hits = [p.relative_to(ROOT).as_posix() for p in self.sources() if needle in p.read_text(encoding='utf-8')]
        self.assertEqual(hits, [])

    def test_every_folder_with_code_is_a_package(self):
        missing = {
            p.parent.relative_to(ROOT).as_posix() for p in self.sources() if not (p.parent / '__init__.py').is_file()
        }
        self.assertEqual(missing, set())

    def test_integrations_take_only_typed_models_from_features(self):
        hits = []
        for path in (ROOT / 'tools' / 'integrations').rglob('*.py'):
            for node in ast.walk(ast.parse(path.read_text(encoding='utf-8'))):
                if isinstance(node, ast.ImportFrom) and (node.module or '').startswith('tools.features'):
                    names = [node.module + '.' + a.name for a in node.names]
                    hits += [name for name in names if not name.endswith('.model') and '.model.' not in name]
        self.assertEqual(hits, [])
