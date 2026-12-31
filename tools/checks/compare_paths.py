"""Compares the committed generated files with freshly generated ones."""

from collections.abc import Iterable
from pathlib import Path


def _normalised(path: Path) -> bytes:
    """A file's bytes with Windows line endings removed, so the same text compares equal."""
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
    """A file runs by path, a module with -m; words after the first are its arguments."""
    name, *arguments = script.split()
    return [name, *arguments] if name.endswith('.py') else ['-m', name, *arguments]
