"""Importing a tool reads and writes nothing (PY-005)."""

import subprocess
import sys
import unittest

from tools.core.constants.paths import ROOT

# Runs in its own interpreter: records every file a tool module opens for itself while it is imported.
PROBE = """
import importlib, pathlib, sys

opened = []

def watch(event, args):
    if event == 'open' and isinstance(args[0], str) and not args[0].endswith(('.py', '.pyc', '.pyd')):
        frame = sys._getframe(1)
        while frame is not None:
            if 'tools' in pathlib.Path(frame.f_code.co_filename).parts:
                opened.append(args[0])
                return
            frame = frame.f_back

names = [p.with_suffix('').as_posix().replace('/', '.') for p in pathlib.Path('tools').rglob('*.py')]
sys.addaudithook(watch)
for name in sorted(names):
    if not name.endswith(('close_window', 'shot_window')):  # ctypes.windll exists only on Windows
        importlib.import_module(name.removesuffix('.__init__'))
print(chr(10).join(opened))
"""


class ImportsTests(unittest.TestCase):
    """Class Imports behaves correctly"""

    def test_importing_every_tool_opens_no_file(self) -> None:
        done = subprocess.run(
            [sys.executable, '-B', '-c', PROBE], cwd=ROOT, capture_output=True, text=True, check=False
        )
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(done.stdout.strip(), '')
