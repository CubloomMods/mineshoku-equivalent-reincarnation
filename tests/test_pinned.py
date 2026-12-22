import functools
import http.server
import json
import socketserver
import tempfile
import threading
import unittest
from pathlib import Path

import support
from lib import pinned
from lib.pinned import ChecksumMismatch, PinnedFile, ensure, is_current, read_lock, sha256_of, write_lock
from release import addon
from repo import ROOT

DATA = b'the exact bytes of a release'
PIN = PinnedFile('thing', 'thing-1.0.jar', '1.0', 'http://example.invalid/thing-1.0.jar', sha256_of(DATA))


class Counting:
    def __init__(self, data):
        self.data, self.calls = data, 0

    def __call__(self, url):
        self.calls += 1
        return self.data


class EnsureTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name) / 'own'

    def tearDown(self):
        self._tmp.cleanup()

    def test_a_missing_file_is_downloaded_and_checked(self):
        download = Counting(DATA)
        path = ensure(PIN, self.dir, download)
        self.assertEqual(path.read_bytes(), DATA)
        self.assertEqual(download.calls, 1)

    def test_a_valid_cached_file_is_not_downloaded_again(self):
        ensure(PIN, self.dir, Counting(DATA))
        again = Counting(DATA)
        ensure(PIN, self.dir, again)
        self.assertEqual(again.calls, 0)

    def test_a_corrupted_cached_file_is_replaced(self):
        ensure(PIN, self.dir, Counting(DATA))
        (self.dir / PIN.name).write_bytes(b'tampered')
        self.assertFalse(is_current(PIN, self.dir))
        ensure(PIN, self.dir, Counting(DATA))
        self.assertEqual((self.dir / PIN.name).read_bytes(), DATA)

    def test_bytes_that_do_not_match_the_pin_are_rejected_and_nothing_is_written(self):
        with self.assertRaises(ChecksumMismatch) as caught:
            ensure(PIN, self.dir, Counting(b'a different release'))
        self.assertIn(PIN.sha256, str(caught.exception))
        self.assertEqual(list(self.dir.glob('*')) if self.dir.exists() else [], [])

    def test_a_bad_download_does_not_destroy_a_good_cached_file(self):
        ensure(PIN, self.dir, Counting(DATA))
        (self.dir / PIN.name).write_bytes(b'tampered')
        with self.assertRaises(ChecksumMismatch):
            ensure(PIN, self.dir, Counting(b'wrong'))
        self.assertEqual((self.dir / PIN.name).read_bytes(), b'tampered')    # untouched: not replaced by unverified bytes

    def test_a_failing_download_leaves_no_partial_file(self):
        def broken(url):
            raise OSError('network down')
        with self.assertRaises(OSError):
            ensure(PIN, self.dir, broken)
        self.assertEqual(list(self.dir.glob('*')) if self.dir.exists() else [], [])

    def test_no_temporary_file_is_left_behind_on_success(self):
        ensure(PIN, self.dir, Counting(DATA))
        self.assertEqual([p.name for p in self.dir.iterdir()], [PIN.name])


class RealHttpTest(unittest.TestCase):
    def test_the_default_downloader_works_against_a_real_server(self):
        with tempfile.TemporaryDirectory() as tmp:
            served = Path(tmp) / 'served'
            served.mkdir()
            (served / PIN.name).write_bytes(DATA)
            class Quiet(http.server.SimpleHTTPRequestHandler):
                def log_message(self, *args):
                    pass
            handler = functools.partial(Quiet, directory=str(served))
            with socketserver.TCPServer(('127.0.0.1', 0), handler) as server:
                threading.Thread(target=server.serve_forever, daemon=True).start()
                pin = PinnedFile('thing', PIN.name, '1.0', 'http://127.0.0.1:%d/%s' % (server.server_address[1], PIN.name), PIN.sha256)
                path = ensure(pin, Path(tmp) / 'cache')
                server.shutdown()
            self.assertEqual(path.read_bytes(), DATA)


class LockFileTest(unittest.TestCase):
    def test_round_trip_and_stable_order(self):
        with tempfile.TemporaryDirectory() as tmp:
            lock = Path(tmp) / 'addons.lock.json'
            other = PinnedFile('another', 'another-2.jar', '2', 'http://x/another-2.jar', 'f' * 64)
            write_lock(lock, {'thing': PIN, 'another': other})
            self.assertEqual(list(json.loads(lock.read_text())), ['another', 'thing'])
            self.assertEqual(read_lock(lock), {'thing': PIN, 'another': other})


class AddonPinTest(unittest.TestCase):
    def test_version_and_url_come_from_the_jar_name(self):
        key, version, url = addon.pin_from_name('equivalent_access-0.1.0.jar')
        self.assertEqual((key, version), ('equivalent_access', '0.1.0'))
        self.assertEqual(url, 'https://github.com/CubloomMods/equivalent-access/releases/download/v0.1.0/equivalent_access-0.1.0.jar')

    def test_names_without_a_version_are_refused(self):
        for bad in ('equivalent_access.jar', 'readme.txt', 'equivalent_access-.jar'):
            with self.assertRaises(ValueError):
                addon.pin_from_name(bad)

    def test_pinning_a_local_jar_copies_it_and_records_its_hash(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            jar = tmp / 'equivalent_access-0.3.1.jar'
            jar.write_bytes(DATA)
            pin = addon.pin_local(jar, lock=tmp / 'lock.json', cache=tmp / 'own')
            self.assertEqual(pin.sha256, sha256_of(DATA))
            self.assertEqual((tmp / 'own' / jar.name).read_bytes(), DATA)
            self.assertEqual(read_lock(tmp / 'lock.json')['equivalent_access'], pin)

    def test_pinning_a_published_url_records_the_hash_of_what_was_downloaded(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            pin = addon.pin_url('http://host/releases/equivalent_access-0.2.0.jar', lock=tmp / 'lock.json', cache=tmp / 'own',
                                download=lambda url: DATA)
            self.assertEqual((pin.version, pin.sha256), ('0.2.0', sha256_of(DATA)))
            self.assertEqual(pin.url, 'http://host/releases/equivalent_access-0.2.0.jar')


class PackPinTest(unittest.TestCase):
    """packwright.json, the lock file and the add-on's own version must all name the same jar."""

    def lock(self):
        return read_lock(ROOT / 'pack' / 'addons.lock.json')['equivalent_access']

    def test_the_pack_installs_exactly_the_pinned_jar(self):
        own = json.loads((ROOT / 'packwright.json').read_text(encoding='utf-8'))['ownMods']
        self.assertEqual(own, ['cache/own/' + self.lock().name])

    def test_the_pin_is_a_full_hash_and_a_matching_release_url(self):
        pin = self.lock()
        self.assertRegex(pin.sha256, r'^[0-9a-f]{64}$')
        self.assertTrue(pin.url.endswith('/v%s/%s' % (pin.version, pin.name)), pin.url)
        self.assertIn('equivalent-access/releases/download', pin.url)

    def test_the_jar_name_carries_the_pinned_version(self):
        pin = self.lock()
        self.assertEqual(pin.name, 'equivalent_access-%s.jar' % pin.version)


if __name__ == '__main__':
    unittest.main()
