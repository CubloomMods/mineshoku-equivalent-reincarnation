import json
import unittest


class PackPinTests(unittest.TestCase):
    """Class PackPin behaves correctly"""

    def test_a_jar_of_our_own_is_listed_by_one_exact_file_name(self) -> None:
        from tools.core.constants.paths import ROOT

        patterns = json.loads((ROOT / 'packwright.json').read_text(encoding='utf-8'))['ownMods']
        for pattern in patterns:
            self.assertNotIn('*', pattern, 'pin the exact jar so two versions can never be installed')


if __name__ == '__main__':
    unittest.main()
