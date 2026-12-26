import unittest

from tools.core.constants.paths import ROOT


class NoOldIdTests(unittest.TestCase):
    """Class NoOldId behaves correctly"""

    def test_nothing_in_the_repository_still_uses_the_old_namespace(self) -> None:
        old = 'equivalent_' + 'reincarnation:'  # split so that this file does not match itself
        hits = []
        for folder in ('tools', 'tests', 'data', 'pack/overrides/config', 'docs'):
            for path in (ROOT / folder).rglob('*'):
                if (
                    path.is_file()
                    and path.suffix in ('.py', '.json', '.snbt', '.md', '.txt')
                    and '__pycache__' not in path.parts
                    and old in path.read_text(encoding='utf-8', errors='ignore')
                ):
                    hits.append(path.relative_to(ROOT).as_posix())
        self.assertEqual(hits, [])


if __name__ == '__main__':
    unittest.main()
