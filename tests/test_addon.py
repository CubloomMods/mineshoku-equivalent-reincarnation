import json
import tempfile
import unittest
from pathlib import Path

import support
from lib.sourcepin import GradleJar, SourceCheckout, SourceError, SourcePin, read_lock, write_lock
from release import addon
from repo import ROOT

COMMIT = 'a' * 40
OTHER = 'b' * 40
PIN = SourcePin('equivalent_access', 'https://example.invalid/ea.git', COMMIT)


class FakeRun:
    """Records every command and answers from a table keyed by the git sub-command."""

    def __init__(self, answers=None, on_run=None):
        self.calls, self.answers, self.on_run = [], answers or {}, on_run

    def __call__(self, args, cwd=None):
        self.calls.append((list(args), cwd))
        if self.on_run:
            self.on_run(args, cwd)
        return self.answers.get(' '.join(args[:2]), '')


class SourcePinTest(unittest.TestCase):
    def test_only_a_full_commit_can_be_pinned(self):
        for bad in ('main', 'abc123', 'A' * 40, ''):
            with self.assertRaises(SourceError):
                SourcePin('k', 'r', bad)

    def test_lock_round_trip_in_stable_order(self):
        with tempfile.TemporaryDirectory() as tmp:
            lock = Path(tmp) / 'lock.json'
            other = SourcePin('another', 'https://example.invalid/x.git', OTHER)
            write_lock(lock, {'equivalent_access': PIN, 'another': other})
            self.assertEqual(list(json.loads(lock.read_text())), ['another', 'equivalent_access'])
            self.assertEqual(read_lock(lock), {'equivalent_access': PIN, 'another': other})


class SourceCheckoutTest(unittest.TestCase):
    def test_a_checkout_at_another_commit_is_refused(self):
        run = FakeRun({'git rev-parse': OTHER})
        with self.assertRaises(SourceError) as caught:
            SourceCheckout(run).require(PIN, 'src')
        self.assertIn('the pin is', str(caught.exception))

    def test_a_checkout_with_local_changes_is_refused(self):
        run = FakeRun({'git rev-parse': COMMIT, 'git status': ' M file.java'})
        with self.assertRaises(SourceError) as caught:
            SourceCheckout(run).require(PIN, 'src')
        self.assertIn('uncommitted', str(caught.exception))

    def test_the_pinned_clean_checkout_is_accepted(self):
        SourceCheckout(FakeRun({'git rev-parse': COMMIT, 'git status': ''})).require(PIN, 'src')

    def test_a_missing_clone_is_cloned_then_checked_out_detached(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = FakeRun()
            SourceCheckout(run).clone(PIN, Path(tmp) / 'src' / 'ea')
            commands = [' '.join(c[0][:3]) for c in run.calls]
            self.assertEqual(commands[0], 'git clone --quiet')
            self.assertEqual(run.calls[1][0], ['git', 'checkout', '--quiet', '--detach', COMMIT])

    def test_an_existing_clone_is_fetched_not_cloned_again(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp) / 'ea'
            (directory / '.git').mkdir(parents=True)
            run = FakeRun()
            SourceCheckout(run).clone(PIN, directory)
            self.assertEqual([c[0][1] for c in run.calls], ['fetch', 'checkout'])


class GradleJarTest(unittest.TestCase):
    def project(self, tmp, with_jar=True):
        directory = Path(tmp)
        (directory / 'gradle.properties').write_text('# comment\nmod_id=thing\nmod_version=1.2.3\n', encoding='utf-8')
        if with_jar:
            (directory / 'build' / 'libs').mkdir(parents=True)
            (directory / 'build' / 'libs' / 'thing-1.2.3.jar').write_bytes(b'jar')
        return directory

    def test_the_jar_named_by_the_properties_is_returned(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = self.project(tmp)
            run = FakeRun()
            jar = GradleJar(run, extra_args=['--offline'], windows=False).build(directory)
            self.assertEqual(jar, directory / 'build' / 'libs' / 'thing-1.2.3.jar')
            self.assertEqual(run.calls[0][0], ['sh', str(directory / 'gradlew'), 'build', '--offline'])

    def test_windows_uses_the_batch_wrapper(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = FakeRun()
            GradleJar(run, windows=True).build(self.project(tmp))
            self.assertTrue(run.calls[0][0][0].endswith('gradlew.bat'))

    def test_a_build_without_the_expected_jar_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(SourceError):
                GradleJar(FakeRun(), windows=False).build(self.project(tmp, with_jar=False))


class AddonTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        built = self.tmp / 'built.jar'
        built.write_bytes(b'built')
        self.builds = 0
        outer = self

        class Gradle:
            def build(self, directory):
                outer.builds += 1
                return built

        class Checkout:
            def __init__(self):
                self.required, self.cloned = [], []

            def require(self, pin, directory):
                self.required.append(directory)

            def clone(self, pin, directory):
                self.cloned.append(directory)

        self.checkout = Checkout()
        self.addon = addon.Addon(PIN, cache=self.tmp / 'own', sources=self.tmp / 'src', checkout=self.checkout, gradle=Gradle())

    def tearDown(self):
        self._tmp.cleanup()

    def test_fetch_builds_once_and_records_the_commit(self):
        jar = self.addon.fetch()
        self.assertEqual(jar.read_bytes(), b'built')
        self.assertEqual(self.addon.marker.read_text().strip(), COMMIT)
        self.addon.fetch()
        self.assertEqual(self.builds, 1)
        self.assertTrue(self.addon.is_current())

    def test_a_build_of_another_commit_is_rebuilt(self):
        self.addon.fetch()
        self.addon.marker.write_text(OTHER + '\n')
        self.assertFalse(self.addon.is_current())
        self.addon.fetch()
        self.assertEqual(self.builds, 2)

    def test_a_local_source_must_pass_the_checkout_check_and_is_not_cloned(self):
        self.addon.fetch(source=self.tmp / 'mine')
        self.assertEqual(self.checkout.required, [self.tmp / 'mine'])
        self.assertEqual(self.checkout.cloned, [])

    def test_without_a_source_the_pinned_repository_is_cloned_into_the_cache(self):
        self.addon.fetch()
        self.assertEqual(self.checkout.cloned, [self.tmp / 'src' / 'equivalent_access'])


class PinTest(unittest.TestCase):
    def test_pin_source_refuses_uncommitted_changes(self):
        with tempfile.TemporaryDirectory() as tmp:
            checkout = SourceCheckout(FakeRun({'git status': ' M x', 'git rev-parse': COMMIT}))
            with self.assertRaises(SourceError):
                addon.pin_source('src', lock=Path(tmp) / 'lock.json', checkout=checkout)

    def test_pin_source_records_the_head_commit(self):
        with tempfile.TemporaryDirectory() as tmp:
            lock = Path(tmp) / 'lock.json'
            checkout = SourceCheckout(FakeRun({'git status': '', 'git rev-parse': OTHER}))
            pin = addon.pin_source('src', lock=lock, checkout=checkout)
            self.assertEqual(read_lock(lock)['equivalent_access'], pin)
            self.assertEqual(pin.commit, OTHER)

    def test_pin_commit_keeps_other_pins(self):
        with tempfile.TemporaryDirectory() as tmp:
            lock = Path(tmp) / 'lock.json'
            write_lock(lock, {'other': SourcePin('other', 'r', COMMIT)})
            addon.pin_commit(OTHER, lock=lock)
            self.assertEqual(sorted(read_lock(lock)), ['equivalent_access', 'other'])


class PackPinTest(unittest.TestCase):
    """packwright.json and the lock file must name the same jar, and the real lock must be a valid pin."""

    def test_the_pack_installs_exactly_the_jar_the_tool_builds(self):
        own = json.loads((ROOT / 'packwright.json').read_text(encoding='utf-8'))['ownMods']
        self.assertEqual(own, ['cache/own/equivalent_access.jar'])

    def test_the_committed_lock_is_a_valid_pin(self):
        pin = read_lock(ROOT / 'pack' / 'addons.lock.json')['equivalent_access']
        self.assertRegex(pin.commit, r'^[0-9a-f]{40}$')
        self.assertTrue(pin.repo.endswith('equivalent-access.git'), pin.repo)


if __name__ == '__main__':
    unittest.main()
