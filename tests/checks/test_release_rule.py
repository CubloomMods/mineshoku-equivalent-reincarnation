import json
import unittest

from tools.checks import check_release
from tools.core.constants.paths import ROOT


class ReleaseRuleTests(unittest.TestCase):
    """Class ReleaseRule behaves correctly"""

    def test_every_bundled_jar_blocks_a_release(self) -> None:
        self.assertEqual(check_release.bundled_jars({'ownMods': ['cache/own/a.jar']}), ['cache/own/a.jar'])

    def test_a_pack_that_bundles_nothing_may_be_released(self) -> None:
        self.assertEqual(check_release.bundled_jars({'ownMods': []}), [])
        self.assertEqual(check_release.bundled_jars({}), [])

    def test_our_own_mods_are_locked_to_curseforge_files(self) -> None:
        lock = json.loads((ROOT / 'pack' / 'mods.lock.json').read_text(encoding='utf-8'))
        own = {row['projectID']: row['file'] for row in lock if row['cat'] == 'own'}
        self.assertEqual(own, {1895762: 'equivalent_access-0.2.1.jar', 1895675: 'steadings-neoforge-1.21.1-0.4.2.jar'})


if __name__ == '__main__':
    unittest.main()
