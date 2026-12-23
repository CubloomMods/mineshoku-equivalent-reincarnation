import json
import tempfile
import unittest
from pathlib import Path

import support
from lib.pinned import PinnedFile, read_lock, sha256_of, write_lock
from release import addon
from repo import ROOT

URL = 'https://example.invalid/releases/steadings-1.2.0.jar'
OTHER = PinnedFile('equivalent_access', 'equivalent_access-1.0.jar', '1.0', 'http://x/equivalent_access-1.0.jar', 'f' * 64)


class PinTest(unittest.TestCase):
    def test_a_release_jar_is_recorded_by_its_name_and_hash_beside_the_other_pins(self):
        with tempfile.TemporaryDirectory() as tmp:
            lock, cache = Path(tmp) / 'lock.json', Path(tmp) / 'own'
            write_lock(lock, {OTHER.key: OTHER})
            pin = addon.pin_url(URL, lock=lock, cache=cache, download=lambda url: b'jar')
            self.assertEqual((pin.key, pin.version, pin.sha256), ('steadings', '1.2.0', sha256_of(b'jar')))
            self.assertEqual(read_lock(lock), {OTHER.key: OTHER, 'steadings': pin})
            self.assertEqual((cache / pin.name).read_bytes(), b'jar')
            self.assertEqual(addon.own_mods(read_lock(lock)),
                             ['cache/own/equivalent_access-1.0.jar', 'cache/own/steadings-1.2.0.jar'])

    def test_a_url_without_a_versioned_jar_name_is_refused_before_downloading(self):
        def download(url):
            self.fail('downloaded ' + url)
        with self.assertRaises(ValueError):
            addon.pin_url('https://example.invalid/steadings.jar', download=download)


class PackPinTest(unittest.TestCase):
    """packwright.json and the lock file must name the same jars, and the real lock must pin published releases."""

    def test_the_pack_installs_exactly_the_pinned_jars(self):
        own = json.loads((ROOT / 'packwright.json').read_text(encoding='utf-8'))['ownMods']
        self.assertEqual(sorted(own), addon.own_mods(read_lock(ROOT / 'pack' / 'addons.lock.json')))

    def test_the_committed_lock_pins_both_add_ons_to_release_jars(self):
        pins = read_lock(ROOT / 'pack' / 'addons.lock.json')
        self.assertEqual(sorted(pins), ['equivalent_access', 'steadings'])
        for pin in pins.values():
            self.assertRegex(pin.sha256, r'^[0-9a-f]{64}$')
            self.assertEqual(pin.name, '%s-%s.jar' % (pin.key, pin.version))
            self.assertTrue(pin.url.endswith('/releases/download/v%s/%s' % (pin.version, pin.name)))


if __name__ == '__main__':
    unittest.main()
