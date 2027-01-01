import unittest

from PIL import Image

from tools.features.economy.chronicle import STORIES
from tools.features.interface.make_story_scenes import FOLDER, SCENES, STAGES, animation, picture


class MakeStoryScenesTests(unittest.TestCase):
    """Class MakeStoryScenes behaves correctly"""

    def test_every_story_has_its_four_pictures_as_drawn(self) -> None:
        for story in STORIES:
            self.assertEqual(story.scene, 'mineshoku:' + story.id)
            for stage in range(STAGES):
                with Image.open(FOLDER / f'{story.id}_{stage + 1}.png') as saved:
                    self.assertEqual(saved.size, (152, 52 * SCENES[story.id].frames))
                    self.assertEqual(saved.convert('RGB').tobytes(), picture(story.id, stage).tobytes())

    def test_only_moving_sprites_have_animation_settings(self) -> None:
        for story in STORIES:
            for stage in range(STAGES):
                settings = FOLDER / f'{story.id}_{stage + 1}.png.mcmeta'
                self.assertEqual(settings.exists(), SCENES[story.id].frames > 1)
                if settings.exists():
                    self.assertEqual(settings.read_text(encoding='utf-8'), animation(story.id))

    def test_a_story_grows_from_stage_to_stage(self) -> None:
        for story in STORIES:
            pictures = {picture(story.id, stage).tobytes() for stage in range(STAGES)}
            self.assertEqual(len(pictures), STAGES, story.id)


if __name__ == '__main__':
    unittest.main()
