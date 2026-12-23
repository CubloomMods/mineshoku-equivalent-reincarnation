"""The pack's own add-ons (equivalent_access, steadings), each pinned by the version, URL and SHA-256 of its published release jar in
pack/addons.lock.json.

  python tools/release/addon.py fetch       download the pinned jars into cache/own (skipped when already there and valid)
  python tools/release/addon.py verify      exit 1 unless every pinned jar is in cache/own and matches its hash
  python tools/release/addon.py pin --url URL   pin a published release jar (downloads it first)

After publishing a new add-on release, run `pin --url <the jar's asset url>` and commit pack/addons.lock.json together with the new
jar name in packwright.json's ownMods.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from lib.pinned import PinnedFile, ensure, http_download, is_current, read_lock, sha256_of, write_lock
from repo import ROOT

LOCK = ROOT / 'pack' / 'addons.lock.json'
CACHE = ROOT / 'cache' / 'own'
JAR_NAME = re.compile(r'^(?P<key>[a-z_]+)-(?P<version>[0-9][0-9A-Za-z.+-]*)\.jar$')


def pin_url(url, lock=LOCK, cache=CACHE, download=http_download):
    """Downloads a release jar and records it, replacing the pin of the same add-on."""
    name = url.rsplit('/', 1)[-1]
    match = JAR_NAME.match(name)
    if not match:
        raise ValueError('cannot read a version out of %r (expected something like steadings-0.1.0.jar)' % name)
    data = download(url)
    pin = PinnedFile(match.group('key'), name, match.group('version'), url, sha256_of(data))
    cache.mkdir(parents=True, exist_ok=True)
    (cache / name).write_bytes(data)
    pins = read_lock(lock) if lock.exists() else {}
    pins[pin.key] = pin
    write_lock(lock, pins)
    return pin


def own_mods(pins):
    """What packwright.json's ownMods must list for these pins."""
    return ['cache/own/%s' % pins[key].name for key in sorted(pins)]


def main(argv):
    try:
        if len(argv) == 3 and argv[:2] == ['pin', '--url']:
            pin = pin_url(argv[2])
            print('pinned %s %s sha256 %s' % (pin.key, pin.version, pin.sha256))
            print('ownMods in packwright.json must be %s' % own_mods(read_lock(LOCK)))
            return 0
        if argv not in (['fetch'], ['verify']):
            print(__doc__)
            return 2
        for pin in read_lock(LOCK).values():
            if argv == ['fetch']:
                print('%s -> %s' % (pin.name, ensure(pin, CACHE)))
            elif not is_current(pin, CACHE):
                print('MISSING or WRONG: cache/own/%s (run `fetch`)' % pin.name)
                return 1
            else:
                print('ok:', pin.name)
    except (ValueError, OSError, KeyError) as error:
        print('refused:', error)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
