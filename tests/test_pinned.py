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


if __name__ == '__main__':
    unittest.main()
