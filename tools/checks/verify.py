"""Reproducibility gate: regenerate every generated file in a scratch copy and fail if it differs from the committed one.

Run from anywhere:  python -m tools.checks.verify
Exit code 0 = committed generated files are exactly what the generators produce.
"""

import shutil
import subprocess
import sys
import tempfile
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field
from pathlib import Path

from tools.core.constants.paths import ROOT

# Working folders that are large, regenerated, or irrelevant to generation.
IGNORED_DIRS = {'cache', 'test', 'dist', '.git', '.step-build', '__pycache__', '.venv', '.ruff_cache', '.mypy_cache'}

# Every generator and the paths (globs, relative to the repo root) it owns.
# NOT covered: tools/features/progression/quest_theme.py and tools/features/interface/* (they need the cached mod jar or art tooling); rerun them by hand.
DEFAULT_GENERATORS = (
    (
        'tools.features.progression.build',
        (
            'pack/overrides/config/ftbquests',
            'pack/overrides/config/equivalent_access',
            'pack/overrides/kubejs/assets/kubejs/textures/gui/quests/bg_*.png',
        ),
    ),
    ('tools.features.shops.make_library', ('pack/overrides/config/equivalent_access/shops/library.json',)),
    ('tools.features.places.make_locator', ('pack/overrides/config/equivalent_access/shops/locator.json',)),
    ('tools.features.shops.make_training', ('pack/overrides/config/equivalent_access/shops/training.json',)),
    ('tools.features.places.make_residents', ('pack/overrides/config/steadings/residents.json',)),
    ('tools.features.progression.outline', ('docs/QUEST_BOOK.md',)),
)


@dataclass(frozen=True)
class Generator:
    """A generator script and the paths it owns."""

    script: str
    owned: tuple


@dataclass
class Report:
    """What a verification found."""

    failed_generators: list = field(default_factory=list)
    differences: list = field(default_factory=list)

    @property
    def ok(self) -> bool:
        """Whether every generator ran and nothing differs."""
        return not self.failed_generators and not self.differences


def _normalised(path: Path) -> bytes:
    return path.read_bytes().replace(b'\r\n', b'\n')


def _content(path: Path) -> object:
    """What must match. PNGs are compared by their pixels: the same image compresses to different bytes under another zlib build
    (Windows and Linux Pillow wheels differ)."""
    if path.suffix == '.png':
        from PIL import Image

        with Image.open(path) as image:
            return image.mode, image.size, image.convert('RGBA').tobytes()
    return _normalised(path)


def expand(root: Path, pattern: str) -> dict[str, Path]:
    """Maps relative path -> file for a glob pattern under root; a matched directory contributes all files below it."""
    found = {}
    for hit in root.glob(pattern):
        files = [hit] if hit.is_file() else [p for p in hit.rglob('*') if p.is_file() and '__pycache__' not in p.parts]
        for f in files:
            found[f.relative_to(root).as_posix()] = f
    return found


def compare_paths(committed_root: Path, fresh_root: Path, owned: Iterable[str]) -> list[str]:
    """Names every file under the `owned` patterns that is missing, extra or different between the two trees (line endings ignored)."""
    problems = []
    for pattern in owned:
        a, b = expand(committed_root, pattern), expand(fresh_root, pattern)
        for name in sorted(set(a) | set(b)):
            if name not in b:
                problems.append('%s: committed but no longer generated' % name)
            elif name not in a:
                problems.append('%s: generated but not committed' % name)
            elif _content(a[name]) != _content(b[name]):
                problems.append('%s: differs from generator output' % name)
    return problems


def launch(script: str) -> list[str]:
    """A file runs by path, a module of this repository with -m."""
    return [script] if script.endswith('.py') else ['-m', script]


class Verifier:
    """Regenerates a copy of the repository and compares it with the committed files."""

    def __init__(self, root: Path, generators: Sequence) -> None:
        self.root = Path(root)
        self.generators = [Generator(*g) if not isinstance(g, Generator) else g for g in generators]

    def _copy_to(self, scratch: Path) -> None:
        def ignore(_dir: str, names: list[str]) -> list[str]:
            return [n for n in names if n in IGNORED_DIRS]

        shutil.copytree(self.root, scratch, ignore=ignore)

    def _clear_owned(self, scratch: Path) -> None:
        """Generators own their output: start from nothing so leftovers in the committed tree show up as stale."""
        for gen in self.generators:
            for pattern in gen.owned:
                for hit in list(scratch.glob(pattern)):
                    if hit.is_dir():
                        shutil.rmtree(hit)
                    elif hit.exists():
                        hit.unlink()

    def run(self) -> Report:
        """Verify and report; generator failures are reported, not raised."""
        report = Report()
        with tempfile.TemporaryDirectory(prefix='verify_') as tmp:
            scratch = Path(tmp) / 'repo'
            self._copy_to(scratch)
            self._clear_owned(scratch)
            for gen in self.generators:
                proc = subprocess.run(
                    [sys.executable, *launch(gen.script)], cwd=scratch, capture_output=True, text=True
                )
                if proc.returncode != 0:
                    report.failed_generators.append(
                        '%s: %s' % (gen.script, (proc.stderr or proc.stdout).strip()[-300:])
                    )
            report.differences = compare_paths(self.root, scratch, [p for g in self.generators for p in g.owned])
        return report


def main() -> int:
    """Run the tool; the module doc string says what it does."""
    report = Verifier(ROOT, DEFAULT_GENERATORS).run()
    for line in report.failed_generators:
        print('GENERATOR FAILED', line)
    for line in report.differences:
        print('STALE', line)
    print('verify: OK' if report.ok else 'verify: FAILED (regenerate and commit, or fix the generator)')
    return 0 if report.ok else 1


if __name__ == '__main__':
    sys.exit(main())
