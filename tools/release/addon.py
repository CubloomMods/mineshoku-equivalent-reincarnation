"""The pack's own add-on jars, pinned by version, URL and SHA-256 in pack/addons.lock.json.

  python tools/release/addon.py fetch              download the pinned jars into cache/own (skipped when already there and valid)
  python tools/release/addon.py verify             exit 1 unless every pinned jar is in cache/own and matches its hash
  python tools/release/addon.py pin --from JAR     pin a locally built jar (copies it to cache/own and writes the lock file)
  python tools/release/addon.py pin --url URL      pin a published release asset (downloads it first)

After publishing a new add-on release, run `pin --url <the asset url>` and commit pack/addons.lock.json and the ownMods name in packwright.json.
"""
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from lib.pinned import ChecksumMismatch, PinnedFile, ensure, http_download, is_current, read_lock, sha256_of, sha256_of_file, write_lock
from repo import ROOT

LOCK = ROOT / 'pack' / 'addons.lock.json'
CACHE = ROOT / 'cache' / 'own'
KEY = 'equivalent_access'
RELEASE_URL = 'https://github.com/CubloomMods/equivalent-access/releases/download/v{version}/{name}'
JAR_NAME = re.compile(r'^(?P<key>[a-z_]+)-(?P<version>[0-9][0-9A-Za-z.+-]*)\.jar$')


def pin_from_name(name, url=None):
    match = JAR_NAME.match(name)
    if not match:
        raise ValueError('cannot read a version out of %r (expected something like equivalent_access-0.1.0.jar)' % name)
    version = match.group('version')
    return match.group('key'), version, url or RELEASE_URL.format(version=version, name=name)


def pin_local(jar, lock=LOCK, cache=CACHE):
    jar = Path(jar)
    key, version, url = pin_from_name(jar.name)
    data = jar.read_bytes()
    pin = PinnedFile(key, jar.name, version, url, sha256_of(data))
    cache.mkdir(parents=True, exist_ok=True)
    shutil.copy(jar, cache / jar.name)
    pins = read_lock(lock) if lock.exists() else {}
    pins[key] = pin
    write_lock(lock, pins)
    return pin


def pin_url(url, lock=LOCK, cache=CACHE, download=http_download):
    name = url.rsplit('/', 1)[-1]
    key, version, _ = pin_from_name(name)
    data = download(url)
    pin = PinnedFile(key, name, version, url, sha256_of(data))
    cache.mkdir(parents=True, exist_ok=True)
    (cache / name).write_bytes(data)
    pins = read_lock(lock) if lock.exists() else {}
    pins[key] = pin
    write_lock(lock, pins)
    return pin


def main(argv):
    if not argv or argv[0] not in ('fetch', 'verify', 'pin'):
        print(__doc__)
        return 2
    command, args = argv[0], argv[1:]
    try:
        if command == 'pin':
            if len(args) == 2 and args[0] == '--from':
                pin = pin_local(args[1])
            elif len(args) == 2 and args[0] == '--url':
                pin = pin_url(args[1])
            else:
                print(__doc__)
                return 2
            print('pinned %s %s sha256 %s' % (pin.key, pin.version, pin.sha256))
            print('also set ownMods in packwright.json to ["cache/own/%s"]' % pin.name)
            return 0
        pins = read_lock(LOCK)
        for pin in pins.values():
            if command == 'fetch':
                print('%s -> %s' % (pin.name, ensure(pin, CACHE)))
            elif not is_current(pin, CACHE):
                print('MISSING or WRONG: cache/own/%s (run `fetch`)' % pin.name)
                return 1
            else:
                print('ok:', pin.name)
    except (ChecksumMismatch, ValueError, OSError) as error:
        print('refused:', error)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
