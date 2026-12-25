"""The release rule (CLAUDE.md): a pack release takes every mod from CurseForge, so it bundles no jar of its own.

  python tools/release/check_release.py     exit 1 while packwright.json lists any jar in ownMods

CI runs it on `v*` tags and on pull requests from `release/*` branches.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from repo import ROOT


def bundled_jars(config):
    """The jars packwright.json would put inside the ZIP instead of having CurseForge download them."""
    return list(config.get('ownMods', []))


def main():
    jars = bundled_jars(json.loads((ROOT / 'packwright.json').read_text(encoding='utf-8')))
    for jar in jars:
        print('NOT FROM CURSEFORGE', jar)
    if jars:
        print('release: FAILED (publish these mods on CurseForge, list them in pack/mods.txt and empty ownMods)')
        return 1
    print('release: OK')
    return 0


if __name__ == '__main__':
    sys.exit(main())
