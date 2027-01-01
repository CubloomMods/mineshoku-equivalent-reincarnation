"""Every listed place has its own compass, and the pack holds what the tool draws."""

import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from tools.core.constants.paths import EA_CONFIG_DIR
from tools.features.interface.compass_art import SIZE
from tools.features.interface.make_compasses import FACES, FOLDER, write


def _pictures(folder: Path) -> dict[str, bytes]:
    """The pixels of every picture under the folder, by its path in it."""
    return {path.relative_to(folder).as_posix(): Image.open(path).tobytes() for path in folder.rglob('*.png')}


class MakeCompassesTests(unittest.TestCase):
    """Class MakeCompasses behaves correctly"""

    def test_every_listed_place_has_a_compass(self) -> None:
        places = json.loads((EA_CONFIG_DIR / 'compasses' / 'places.json').read_text(encoding='utf-8'))['places']
        self.assertEqual(sorted(face.look for face in FACES), sorted(place['id'].split(':', 1)[1] for place in places))

    def test_write_draws_what_the_pack_holds(self) -> None:
        with tempfile.TemporaryDirectory() as scratch:
            self.assertEqual(write(Path(scratch)), len(FACES))
            self.assertEqual(_pictures(Path(scratch)), _pictures(FOLDER))

    def test_no_two_compasses_look_the_same(self) -> None:
        faces = set()
        for face in FACES:
            whole = Image.new('RGBA', (SIZE, SIZE))
            for name in ('case', 'dial', 'needle'):
                whole.alpha_composite(Image.open(FOLDER / face.look / f'{name}.png').convert('RGBA'))
            faces.add(whole.tobytes())
        self.assertEqual(len(faces), len(FACES))


if __name__ == '__main__':
    unittest.main()
