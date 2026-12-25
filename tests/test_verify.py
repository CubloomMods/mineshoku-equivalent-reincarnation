import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))
import verify

GENERATOR = "import pathlib; pathlib.Path('out').mkdir(exist_ok=True); pathlib.Path('out/a.txt').write_text('one\\n', newline='')\n"


class VerifierTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        (self.root / 'gen.py').write_text(GENERATOR)
        (self.root / 'out').mkdir()
        self.generated = self.root / 'out' / 'a.txt'
        self.generated.write_bytes(b'one\n')

    def tearDown(self):
        self._tmp.cleanup()

    def run_verify(self, generators=(('gen.py', ('out',)),)):
        return verify.Verifier(self.root, generators).run()

    def test_clean_tree_passes(self):
        self.assertTrue(self.run_verify().ok)

    def test_tampered_file_is_named(self):
        self.generated.write_bytes(b'edited by hand\n')
        report = self.run_verify()
        self.assertFalse(report.ok)
        self.assertEqual(report.differences, ['out/a.txt: differs from generator output'])

    def test_line_endings_are_ignored(self):
        self.generated.write_bytes(b'one\r\n')
        self.assertTrue(self.run_verify().ok)

    def test_missing_committed_file_is_reported(self):
        self.generated.unlink()
        self.assertEqual(self.run_verify().differences, ['out/a.txt: generated but not committed'])

    def test_stale_committed_file_is_reported(self):
        (self.root / 'out' / 'old.txt').write_text('leftover')
        self.assertEqual(self.run_verify().differences, ['out/old.txt: committed but no longer generated'])

    def test_failing_generator_is_reported_not_raised(self):
        (self.root / 'bad.py').write_text('raise SystemExit("boom")')
        report = self.run_verify((('bad.py', ('out',)),))
        self.assertFalse(report.ok)
        self.assertIn('bad.py', report.failed_generators[0])

    def test_ignored_folders_are_not_copied_to_scratch(self):
        (self.root / 'cache').mkdir()
        (self.root / 'cache' / 'big.jar').write_text('x')
        (self.root / 'probe.py').write_text(
            "import pathlib, sys\nif pathlib.Path('cache').exists(): sys.exit('cache was copied')\n" + GENERATOR
        )
        self.assertTrue(self.run_verify((('probe.py', ('out',)),)).ok)

    def test_glob_ownership_ignores_unowned_files(self):
        (self.root / 'out' / 'hand_made.txt').write_text('not generated')
        self.assertTrue(self.run_verify((('gen.py', ('out/a*.txt',)),)).ok)

    def test_images_are_compared_by_their_pixels_not_their_compression(self):
        from PIL import Image

        for folder, colour, level in (('a', 'red', 0), ('b', 'red', 9), ('c', 'blue', 9)):
            (self.root / folder).mkdir()
            Image.new('RGB', (32, 32), colour).save(self.root / folder / 'art.png', compress_level=level)
        a, b, c = (self.root / name for name in 'abc')
        self.assertNotEqual((a / 'art.png').read_bytes(), (b / 'art.png').read_bytes())
        self.assertEqual(verify.compare_paths(a, b, ('*.png',)), [])
        self.assertEqual(verify.compare_paths(a, c, ('*.png',)), ['art.png: differs from generator output'])

    def test_single_file_ownership(self):
        report = self.run_verify((('gen.py', ('out/a.txt',)),))
        self.assertTrue(report.ok)


if __name__ == '__main__':
    unittest.main()
