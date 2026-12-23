import unittest

import support
from release import check_release


class ReleaseRuleTest(unittest.TestCase):
    def test_every_bundled_jar_blocks_a_release(self):
        self.assertEqual(check_release.bundled_jars({'ownMods': ['cache/own/a.jar']}), ['cache/own/a.jar'])

    def test_a_pack_that_bundles_nothing_may_be_released(self):
        self.assertEqual(check_release.bundled_jars({'ownMods': []}), [])
        self.assertEqual(check_release.bundled_jars({}), [])


if __name__ == '__main__':
    unittest.main()
