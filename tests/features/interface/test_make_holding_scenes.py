import unittest

from PIL import Image

from tools.features.economy.estate import HOLDINGS
from tools.features.interface.make_holding_scenes import FOLDER, SCENES, STAGES, animation, picture


class MakeHoldingScenesTests(unittest.TestCase):
    """Class MakeHoldingScenes behaves correctly"""

    def test_every_holding_has_its_four_pictures_as_drawn(self) -> None:
        for holding in HOLDINGS:
            self.assertEqual(holding.scene, 'mineshoku:' + holding.id)
            for stage in range(STAGES):
                with Image.open(FOLDER / f'{holding.id}_{stage + 1}.png') as saved:
                    self.assertEqual(saved.size, (152, 52 * SCENES[holding.id].frames))
                    self.assertEqual(saved.convert('RGB').tobytes(), picture(holding.id, stage).tobytes())

    def test_only_moving_sprites_have_animation_settings(self) -> None:
        for holding in HOLDINGS:
            for stage in range(STAGES):
                settings = FOLDER / f'{holding.id}_{stage + 1}.png.mcmeta'
                self.assertEqual(settings.exists(), SCENES[holding.id].frames > 1)
                if settings.exists():
                    self.assertEqual(settings.read_text(encoding='utf-8'), animation(holding.id))

    def test_a_holding_grows_from_stage_to_stage(self) -> None:
        for holding in HOLDINGS:
            pictures = {picture(holding.id, stage).tobytes() for stage in range(STAGES)}
            self.assertEqual(len(pictures), STAGES, holding.id)


if __name__ == '__main__':
    unittest.main()
