"""The layout rules that a file move could silently break (PY-003, PACK-016)."""

import ast
import unittest

from tools.core.constants.paths import ROOT


class LayoutTests(unittest.TestCase):
    """Class Layout behaves correctly"""

    def sources(self) -> object:
        """Every Python file of the tools and tests."""
        return [p for folder in ('tools', 'tests') for p in (ROOT / folder).rglob('*.py')]

    def test_sources_never_edit_the_import_path(self) -> None:
        needle = 'sys.' + 'path'  # split so that this file does not match itself
        hits = [p.relative_to(ROOT).as_posix() for p in self.sources() if needle in p.read_text(encoding='utf-8')]
        self.assertEqual(hits, [])

    def test_every_folder_with_code_is_a_package(self) -> None:
        missing = {
            p.parent.relative_to(ROOT).as_posix() for p in self.sources() if not (p.parent / '__init__.py').is_file()
        }
        self.assertEqual(missing, set())

    def test_integrations_take_only_typed_models_from_features(self) -> None:
        hits = []
        for path in (ROOT / 'tools' / 'integrations').rglob('*.py'):
            for node in ast.walk(ast.parse(path.read_text(encoding='utf-8'))):
                if isinstance(node, ast.ImportFrom) and (node.module or '').startswith('tools.features'):
                    names = [node.module + '.' + a.name for a in node.names]
                    hits += [name for name in names if not name.endswith('.model') and '.model.' not in name]
        self.assertEqual(hits, [])

    def test_every_test_class_is_named_after_its_group(self) -> None:
        wrong = []
        for path in (ROOT / 'tests').rglob('test_*.py'):
            for node in ast.parse(path.read_text(encoding='utf-8')).body:
                if isinstance(node, ast.ClassDef) and any('TestCase' in ast.unparse(b) for b in node.bases):
                    subject = node.name.removesuffix('Tests')
                    if ast.get_docstring(node) != 'Class %s behaves correctly' % subject or subject == node.name:
                        wrong.append(node.name)
        self.assertEqual(wrong, [])
