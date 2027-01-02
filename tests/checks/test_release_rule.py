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

    def test_our_own_mods_are_locked_or_built_locally(self) -> None:
        """Equivalent Access is a local build until its next release; Steadings stays on CurseForge."""
        lock = json.loads((ROOT / 'pack' / 'mods.lock.json').read_text(encoding='utf-8'))
        own = {row['projectID']: row['file'] for row in lock if row['cat'] == 'own'}
        pack = json.loads((ROOT / 'packwright.json').read_text(encoding='utf-8'))
        self.assertEqual(own, {1895675: 'steadings-neoforge-1.21.1-0.4.2.jar'})
        self.assertEqual(pack['ownMods'], ['cache/own/equivalent_access-0.2.1-stories.jar'])


if __name__ == '__main__':
    unittest.main()
