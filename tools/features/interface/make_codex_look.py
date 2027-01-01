"""Writes the pack's look for the Codex into the KubeJS resource pack.

The window, tabs, slots and buttons are drawn here; the rest are Equivalent Access's own, recoloured, so the mod
must be in the test server.
Run from the repository root:  python -m tools.features.interface.make_codex_look
"""

import io
import json
import zipfile
from pathlib import Path

from PIL import Image

from tools.core.constants.paths import OVERRIDES, ROOT
from tools.features.interface.codex_art import coins, colour, drawn, is_grey, parchment, recoloured, tablet

# Where Minecraft looks for the files that replace the mod's.
FOLDER = OVERRIDES / 'kubejs' / 'assets' / 'equivalent_access'
ASSETS = 'assets/equivalent_access/'
SPRITES = ('codex', 'compass', 'skills')
# Tinted by the mod in each rank's colour, or a light effect: recolouring them would change those.
UNTOUCHED = ('skills/tier', 'codex/sparkle')
# The tabs' names: the mod's words for a currency add-on do not suit a story pack.
WORDS = {
    'container.equivalent_access.codex': 'The Merchant',
    'tab.equivalent_access.collection': 'Merchant',
    'tab.equivalent_access.skills': 'Spellbooks',
    'skills.equivalent_access.title': 'Spellbooks',
}
ICONS = {
    'tab.collection': 'mushoku_tensei:merchant_coin',
    'tab.bestiary': 'mushoku_tensei:dragon_scale_red',
    'tab.chronicle': 'mushoku_tensei:journal',
    'tab.skills': 'equivalent_access:codex_tablet',
}


def themed(theme: dict[str, object]) -> dict[str, object]:
    """The mod's colours with their greys turned to wood and parchment, and the pack's tab icons."""
    out: dict[str, object] = {}
    for key, value in theme.items():
        out[key] = value
        if isinstance(value, str) and value.startswith('#'):
            # `#rrggbb`, or `#aarrggbb` with how see-through it is first.
            alpha, code = value[1:-6], '#' + value[-6:]
            channels = colour(code)
            if is_grey(channels):
                out[key] = '#' + alpha + ''.join(f'{part:02X}' for part in parchment(channels[0]))
    out['icons'] = ICONS
    return out


def _write_text(path: Path, data: object) -> None:
    """Writes JSON the same way on every system."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + '\n', encoding='utf-8', newline='\n')


def write(jar: Path, folder: Path) -> int:
    """Writes every replacement file from the mod's jar, and returns how many pictures."""
    written = 0
    with zipfile.ZipFile(jar) as mod:
        for name in sorted(mod.namelist()):
            if not name.startswith(ASSETS + 'textures/gui/sprites/') or not name.endswith(('.png', '.mcmeta')):
                continue
            short = name.removeprefix(ASSETS + 'textures/gui/sprites/').removesuffix('.mcmeta').removesuffix('.png')
            if short.split('/')[0] not in SPRITES or short in UNTOUCHED:
                continue
            target = folder / name.removeprefix(ASSETS)
            target.parent.mkdir(parents=True, exist_ok=True)
            if name.endswith('.mcmeta'):
                # Minecraft reads how to stretch a picture from the pack the picture comes from.
                target.write_bytes(mod.read(name))
                continue
            source = Image.open(io.BytesIO(mod.read(name)))
            (drawn(short, source.size) or recoloured(source)).save(target)
            written += 1
        theme = json.loads(mod.read(ASSETS + 'codex_theme.json'))
    for relative, picture in (('textures/font/coins.png', coins()), ('textures/item/codex_tablet.png', tablet())):
        (folder / relative).parent.mkdir(parents=True, exist_ok=True)
        picture.save(folder / relative)
        written += 1
    _write_text(folder / 'codex_theme.json', themed(theme))
    _write_text(folder / 'lang' / 'en_us.json', WORDS)
    return written


def main(folder: Path = FOLDER) -> None:
    """Finds the mod in the test server and writes the look."""
    jars = sorted((ROOT / 'test' / 'server' / 'mods').glob('equivalent_access-*.jar'))
    if len(jars) != 1:
        raise SystemExit('Sync the test server first: one Equivalent Access jar is needed in test/server/mods.')
    print(f'{write(jars[0], folder)} pictures')


if __name__ == '__main__':
    main()
