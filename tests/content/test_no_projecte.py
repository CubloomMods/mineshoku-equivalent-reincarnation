import unittest

from tools.core.constants.paths import OVERRIDES, ROOT

# Gone with the move to Equivalent Access 0.2: the ProjectE mods and the old add-on's EMC items.
OLD_IDS = ('projecte:', 'projectexpansion:', 'equivalent_access:emc_voucher', 'equivalent_access:surveyor_compass')


class NoProjectETests(unittest.TestCase):
    """Class NoProjectE behaves correctly"""

    def test_the_mod_list_asks_for_no_projecte_mod(self) -> None:
        mods = (ROOT / 'pack' / 'mods.txt').read_text(encoding='utf-8')
        self.assertNotIn('projecte', mods)
        self.assertNotIn('project-expansion', mods)

    def test_no_shipped_file_names_an_old_id(self) -> None:
        hits = [
            path.relative_to(ROOT).as_posix()
            for path in OVERRIDES.rglob('*')
            if path.suffix in ('.js', '.json', '.snbt', '.toml')
            and any(old in path.read_text(encoding='utf-8', errors='ignore') for old in OLD_IDS)
        ]
        self.assertEqual(hits, [])


if __name__ == '__main__':
    unittest.main()
