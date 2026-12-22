"""The pack's own add-ons (equivalent_access, steadings), each pinned by the Git commit it is built from (pack/addons.lock.json) until it
has a published release.

  python tools/release/addon.py fetch [--key K] [--source DIR] [--offline]   build the pinned commits into cache/own (skipped when built)
  python tools/release/addon.py verify [--key K]                            exit 1 unless cache/own holds a build of each pinned commit
  python tools/release/addon.py pin --key K --source DIR                    pin the commit a clean local checkout is at
  python tools/release/addon.py pin --key K --commit SHA [--repo URL]       pin a commit that is already pushed

`--key` picks one add-on (default for `pin`: equivalent_access); `fetch --source` needs it as soon as more than one add-on is pinned.
`fetch` without --source clones the pinned repository into cache/src (the commit must be pushed); with --source it uses your checkout,
which must be exactly the pinned commit and have no local changes. The built jar is stored as cache/own/<key>.jar next to a
`<key>.commit` file that records what it was built from.
"""
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from lib.sourcepin import GradleJar, SourceCheckout, SourceError, SourcePin, read_lock, write_lock
from repo import ROOT

LOCK = ROOT / 'pack' / 'addons.lock.json'
CACHE = ROOT / 'cache' / 'own'
SOURCES = ROOT / 'cache' / 'src'
KEY = 'equivalent_access'     # the add-on `pin` means without --key
REPOS = {'equivalent_access': 'https://github.com/CubloomMods/equivalent-access.git',
         'steadings': 'https://github.com/CubloomMods/Steadings.git'}
DEFAULT_REPO = REPOS[KEY]


class Addon:
    """One pinned add-on and where its build lives in the cache."""

    def __init__(self, pin, cache=CACHE, sources=SOURCES, checkout=None, gradle=None):
        self.pin, self.cache, self.sources = pin, Path(cache), Path(sources)
        self.checkout = checkout or SourceCheckout()
        self.gradle = gradle or GradleJar()

    @property
    def jar(self):
        return self.cache / (self.pin.key + '.jar')

    @property
    def marker(self):
        return self.cache / (self.pin.key + '.commit')

    def is_current(self):
        return self.jar.is_file() and self.marker.is_file() and self.marker.read_text(encoding='utf-8').strip() == self.pin.commit

    def fetch(self, source=None):
        """The built jar of the pinned commit, building it only when the cache does not already hold it."""
        if self.is_current():
            return self.jar
        if source:
            directory = Path(source)
            self.checkout.require(self.pin, directory)
        else:
            directory = self.sources / self.pin.key
            self.checkout.clone(self.pin, directory)
        built = self.gradle.build(directory)
        self.cache.mkdir(parents=True, exist_ok=True)
        shutil.copy(built, self.jar)
        self.marker.write_text(self.pin.commit + '\n', encoding='utf-8', newline='\n')
        return self.jar


def pin_commit(commit, repo=DEFAULT_REPO, lock=LOCK, key=KEY):
    pin = SourcePin(key, repo, commit)
    pins = read_lock(lock) if Path(lock).exists() else {}
    pins[key] = pin
    write_lock(lock, pins)
    return pin


def pin_source(directory, repo=DEFAULT_REPO, lock=LOCK, key=KEY, checkout=None):
    checkout = checkout or SourceCheckout()
    if not checkout.is_clean(directory):
        raise SourceError('%s has uncommitted changes; commit them before pinning' % directory)
    return pin_commit(checkout.head(directory), repo, lock, key)


def option(args, name):
    return args[args.index(name) + 1] if name in args and args.index(name) + 1 < len(args) else None


def own_mods(pins):
    """What packwright.json's ownMods must list for these pins."""
    return ['cache/own/%s.jar' % key for key in sorted(pins)]


def chosen(pins, key):
    """The pins a command acts on: all of them, or the one named by --key (an unknown key is an error)."""
    if key is None:
        return list(pins.values())
    if key not in pins:
        raise SourceError('no add-on %r is pinned (pinned: %s)' % (key, ', '.join(sorted(pins)) or 'none'))
    return [pins[key]]


def main(argv):
    if not argv or argv[0] not in ('fetch', 'verify', 'pin'):
        print(__doc__)
        return 2
    command, args = argv[0], argv[1:]
    key = option(args, '--key')
    try:
        if command == 'pin':
            key = key or KEY
            repo = option(args, '--repo') or REPOS.get(key)
            if repo is None:
                raise SourceError('no repository known for %r: pass --repo URL' % key)
            if option(args, '--source'):
                pin = pin_source(option(args, '--source'), repo, key=key)
            elif option(args, '--commit'):
                pin = pin_commit(option(args, '--commit'), repo, key=key)
            else:
                print(__doc__)
                return 2
            print('pinned %s at %s' % (pin.key, pin.commit))
            print('ownMods in packwright.json must be %s' % own_mods(read_lock(LOCK)))
            return 0
        pins = read_lock(LOCK)
        if option(args, '--source') and key is None and len(pins) > 1:
            raise SourceError('--source needs --key when several add-ons are pinned (%s)' % ', '.join(sorted(pins)))
        for pin in chosen(pins, key):
            addon = Addon(pin, gradle=GradleJar(extra_args=['--offline'] if '--offline' in args else []))
            if command == 'fetch':
                print('%s -> %s' % (pin.key, addon.fetch(option(args, '--source'))))
            elif addon.is_current():
                print('ok:', pin.key, pin.commit[:12])
            else:
                print('MISSING or WRONG build of %s in cache/own (run `fetch`)' % pin.key)
                return 1
    except (SourceError, OSError, KeyError) as error:
        print('refused:', error)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
