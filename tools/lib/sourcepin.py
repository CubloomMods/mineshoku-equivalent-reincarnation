"""A dependency pinned by the Git commit it is built from.

Reusable: nothing here knows what the project is. Until a dependency has a published release (a URL and a hash, see pinned.py) the build
needs the exact sources, not whatever a sibling checkout happens to contain, so the lock file names a repository and a commit.
"""
import json
import os
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path

COMMIT = re.compile(r'^[0-9a-f]{40}$')


class SourceError(ValueError):
    """The sources are not the pinned ones, or a command that had to succeed did not."""


@dataclass(frozen=True)
class SourcePin:
    key: str       # what it is called in the lock file, e.g. "equivalent_access"
    repo: str      # where its sources can be cloned from
    commit: str    # the full 40-character commit that is built

    def __post_init__(self):
        if not COMMIT.match(self.commit):
            raise SourceError('a pin needs the full 40-character commit, not %r' % self.commit)

    def to_json(self):
        return {'repo': self.repo, 'commit': self.commit}

    @classmethod
    def from_json(cls, key, data):
        return cls(key, data['repo'], data['commit'])


def read_lock(path):
    raw = json.loads(Path(path).read_text(encoding='utf-8'))
    return {key: SourcePin.from_json(key, data) for key, data in raw.items()}


def write_lock(path, pins):
    raw = {key: pins[key].to_json() for key in sorted(pins)}
    Path(path).write_text(json.dumps(raw, indent=2) + '\n', encoding='utf-8', newline='\n')


def shell(args, cwd=None):
    """Runs a command and returns its output; a failing command raises SourceError with what it printed."""
    done = subprocess.run(args, cwd=cwd, capture_output=True, text=True)
    if done.returncode != 0:
        raise SourceError('%s failed (%d): %s' % (' '.join(map(str, args)), done.returncode, (done.stderr or done.stdout).strip()[-600:]))
    return done.stdout.strip()


class SourceCheckout:
    """Git checkouts of pinned sources. `run` is injectable so tests need no repository."""

    def __init__(self, run=shell):
        self.run = run

    def head(self, directory):
        return self.run(['git', 'rev-parse', 'HEAD'], cwd=directory)

    def is_clean(self, directory):
        return self.run(['git', 'status', '--porcelain'], cwd=directory) == ''

    def require(self, pin, directory):
        """Accepts a local checkout only when it is exactly the pinned commit with no local changes."""
        head = self.head(directory)
        if head != pin.commit:
            raise SourceError('%s is at %s, the pin is %s' % (directory, head[:12], pin.commit[:12]))
        if not self.is_clean(directory):
            raise SourceError('%s has uncommitted changes; the pinned build must be reproducible' % directory)

    def clone(self, pin, directory):
        """Clones the pinned repository into `directory` (when it is not there yet) and checks the pinned commit out."""
        directory = Path(directory)
        if not (directory / '.git').exists():
            directory.parent.mkdir(parents=True, exist_ok=True)
            self.run(['git', 'clone', '--quiet', pin.repo, str(directory)])
        else:
            self.run(['git', 'fetch', '--quiet', 'origin'], cwd=directory)
        self.run(['git', 'checkout', '--quiet', '--detach', pin.commit], cwd=directory)


class GradleJar:
    """Builds a Gradle mod project and returns the jar named by its gradle.properties (`mod_id`-`mod_version`.jar)."""

    def __init__(self, run=shell, extra_args=(), windows=os.name == 'nt'):
        self.run, self.extra_args, self.windows = run, tuple(extra_args), windows

    @staticmethod
    def properties(directory):
        props = {}
        for line in (Path(directory) / 'gradle.properties').read_text(encoding='utf-8').splitlines():
            if '=' in line and not line.lstrip().startswith('#'):
                key, value = line.split('=', 1)
                props[key.strip()] = value.strip()
        return props

    def build(self, directory):
        directory = Path(directory)
        props = self.properties(directory)
        wrapper = [str(directory / 'gradlew.bat')] if self.windows else ['sh', str(directory / 'gradlew')]
        self.run(wrapper + ['build'] + list(self.extra_args), cwd=directory)
        jar = directory / 'build' / 'libs' / ('%s-%s.jar' % (props['mod_id'], props['mod_version']))
        if not jar.is_file():
            raise SourceError('the build did not produce %s' % jar)
        return jar
