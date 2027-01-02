"""Every picture the content names is in the pack."""

import json
import unittest

from packwright.integrations.mushoku_tensei.economy_content.story_list import stories
from PIL import Image

from tools.core.constants.paths import OVERRIDES, ROOT

ASSETS = OVERRIDES / 'kubejs' / 'assets'
SCENES = ASSETS / 'mineshoku' / 'textures' / 'gui' / 'sprites' / 'chronicle'
COMPASSES = ASSETS / 'equivalent_access' / 'textures' / 'item' / 'compass'
PARTS = ('case', 'dial', 'needle')
# A scene is this large; a moving one stacks a frame under the other.
SCENE = (152, 52)
# The Chronicle draws a story more fully as more of it is owned.
STAGES = 4


def content(name: str) -> dict:
    """One of the pack's economy files."""
    return json.loads((ROOT / 'content' / 'economy' / name).read_text(encoding='utf-8'))


class PicturesContentTests(unittest.TestCase):
    """Class PicturesContent behaves correctly"""

    def test_every_story_has_its_four_scenes(self) -> None:
        for story in content('chronicle.json')['stories']:
            for stage in range(1, STAGES + 1):
                file = SCENES / f'{story["id"]}_{stage}.png'
                with self.subTest(file=file.name), Image.open(file) as picture:
                    self.assertEqual((picture.width, picture.height % SCENE[1]), (SCENE[0], 0))
                    # Only a moving scene has animation settings.
                    moving = picture.height > SCENE[1]
                    self.assertEqual(file.with_name(file.name + '.mcmeta').exists(), moving)

    def test_every_scene_can_be_reached(self) -> None:
        """The mod draws the next scene at each tier, so a scene needs a tier that can be owned."""
        for story in stories(content('chronicle.json')):
            reachable = [at for at, _, _ in story.tiers if at <= story.max_owned]
            self.assertEqual(len(reachable), STAGES - 1, story.id)

    def test_every_compass_has_a_face_of_its_own(self) -> None:
        places = content('compasses.json')
        wanted = [*places['landmarks'], *places['places']]
        missing = [f'{place}/{part}' for place in wanted for part in PARTS]
        missing = [name for name in missing if not (COMPASSES / f'{name}.png').is_file()]
        self.assertEqual(missing, [])
        faces = set()
        for place in wanted:
            faces.add(tuple((COMPASSES / place / f'{part}.png').read_bytes() for part in PARTS))
        self.assertEqual(len(faces), len(wanted))


if __name__ == '__main__':
    unittest.main()
