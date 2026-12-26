import shutil
import subprocess
import sys
import tempfile
from collections.abc import Sequence
from pathlib import Path

from tools.checks.compare_paths import compare_paths, launch
from tools.checks.generator import Generator
from tools.checks.report import Report
from tools.core.constants.checks import IGNORED_DIRS


class Verifier:
    """Regenerates a copy of the repository and compares it with the committed files."""

    def __init__(self, root: Path, generators: Sequence) -> None:
        """`root` is the repository to check."""
        self.root = Path(root)
        self.generators = [Generator(*g) if not isinstance(g, Generator) else g for g in generators]

    def _copy_to(self, scratch: Path) -> None:
        """Copies the repository to a temporary folder, without downloads and caches."""

        def ignore(_dir: str, names: list[str]) -> list[str]:
            """Tells the copy which folders to skip."""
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
