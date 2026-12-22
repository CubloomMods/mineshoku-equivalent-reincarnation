"""Files pinned by URL and SHA-256: fetch them, check them, never keep one that does not match.

Reusable: nothing here knows what the file is. A pack pins its own add-on jars this way, so a build needs the exact bytes of a published
release and not a sibling repository that happens to be checked out.
"""
import hashlib
import json
import os
import tempfile
import urllib.request
from dataclasses import dataclass
from pathlib import Path


class ChecksumMismatch(ValueError):
    """The downloaded bytes are not the ones that were pinned."""


@dataclass(frozen=True)
class PinnedFile:
    key: str        # what it is called in the lock file, e.g. "equivalent_access"
    name: str       # file name it is stored under, e.g. "equivalent_access-0.1.0.jar"
    version: str
    url: str
    sha256: str

    def to_json(self):
        return {'name': self.name, 'version': self.version, 'url': self.url, 'sha256': self.sha256}

    @classmethod
    def from_json(cls, key, data):
        return cls(key, data['name'], data['version'], data['url'], data['sha256'])


def sha256_of(data):
    return hashlib.sha256(data).hexdigest()


def sha256_of_file(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            digest.update(chunk)
    return digest.hexdigest()


def http_download(url, timeout=60):
    request = urllib.request.Request(url, headers={'User-Agent': 'pinned-file-fetch'})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read()


def is_current(pin, directory):
    target = Path(directory) / pin.name
    return target.is_file() and sha256_of_file(target) == pin.sha256


def ensure(pin, directory, download=http_download):
    """The pinned file inside `directory`, downloading it only when it is missing or its hash is wrong.
    A download that does not match the pin is rejected and nothing is written."""
    directory = Path(directory)
    target = directory / pin.name
    if is_current(pin, directory):
        return target
    data = download(pin.url)
    digest = sha256_of(data)
    if digest != pin.sha256:
        raise ChecksumMismatch('%s from %s has sha256 %s, but %s is pinned' % (pin.name, pin.url, digest, pin.sha256))
    directory.mkdir(parents=True, exist_ok=True)
    handle, temp = tempfile.mkstemp(dir=directory, prefix='.' + pin.name)
    try:
        with os.fdopen(handle, 'wb') as f:
            f.write(data)
        os.replace(temp, target)     # a reader never sees a half-written file
    except BaseException:
        if os.path.exists(temp):
            os.unlink(temp)
        raise
    return target


def read_lock(path):
    data = json.loads(Path(path).read_text(encoding='utf-8'))
    return {key: PinnedFile.from_json(key, value) for key, value in data.items()}


def write_lock(path, pins):
    data = {key: pin.to_json() for key, pin in sorted(pins.items())}
    Path(path).write_text(json.dumps(data, indent=2) + '\n', encoding='utf-8', newline='\n')
