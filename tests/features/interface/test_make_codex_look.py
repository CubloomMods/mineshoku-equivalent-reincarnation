"""The Codex look: the theme takes the pack's colours, and the files land where Minecraft looks for them."""

import io
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

from PIL import Image

from tools.features.interface.codex_art import parchment
from tools.features.interface.make_codex_look import ASSETS, themed, write


def _png(*pixels: tuple[int, int, int, int]) -> bytes:
    """A one-row PNG of these pixels."""
    picture = Image.new('RGBA', (len(pixels), 1))
    for x, pixel in enumerate(pixels):
        picture.putpixel((x, 0), pixel)
    stream = io.BytesIO()
    picture.save(stream, 'PNG')
    return stream.getvalue()


class MakeCodexLookTests(unittest.TestCase):
    """Class MakeCodexLook behaves correctly"""

    def test_theme_keeps_alpha_colours_and_numbers(self) -> None:
        out = themed({'card': '#A0C6C6C6', 'good': '#206E20', 'inkTicks': 24})
        red, green, blue = parchment(198)
        self.assertEqual(out['card'], f'#A0{red:02X}{green:02X}{blue:02X}')
        self.assertEqual(out['good'], '#206E20')
        self.assertEqual(out['inkTicks'], 24)
        self.assertIn('icons', out)

    def test_writes_the_replacements_and_skips_tinted_pictures(self) -> None:
        sprites = ASSETS + 'textures/gui/sprites/'
        with tempfile.TemporaryDirectory() as scratch:
            jar, folder = Path(scratch) / 'mod.jar', Path(scratch) / 'out'
            with zipfile.ZipFile(jar, 'w') as mod:
                mod.writestr(sprites + 'codex/paper.png', _png((198, 198, 198, 255)))
                mod.writestr(sprites + 'codex/paper.png.mcmeta', '{}')
                mod.writestr(sprites + 'skills/tier.png', _png((255, 255, 255, 255)))
                mod.writestr(sprites + 'chronicle/farm_1.png', _png((0, 0, 0, 255)))
                mod.writestr(ASSETS + 'codex_theme.json', json.dumps({'text': '#3F3F3F'}))
            self.assertEqual(write(jar, folder), 3)
            made = sorted(path.relative_to(folder).as_posix() for path in folder.rglob('*') if path.is_file())
        self.assertEqual(
            made,
            [
                'codex_theme.json',
                'lang/en_us.json',
                'textures/font/coins.png',
                'textures/gui/sprites/codex/paper.png',
                'textures/gui/sprites/codex/paper.png.mcmeta',
                'textures/item/codex_tablet.png',
            ],
        )


if __name__ == '__main__':
    unittest.main()
