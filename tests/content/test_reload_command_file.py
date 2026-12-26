import unittest


class ReloadCommandFileTests(unittest.TestCase):
    """Class ReloadCommandFile behaves correctly"""

    def test_the_reload_script_only_contains_valid_commands(self) -> None:
        from packwright.features.testing.instance import parse_commands

        from tools.core.constants.paths import ROOT

        commands = parse_commands((ROOT / 'tools/features/economy/cmds_reload.txt').read_text())
        self.assertEqual([c for _, c in commands], ['reload'], 'ProjectE 1.1.0 has no reloadEMC command')


if __name__ == '__main__':
    unittest.main()
