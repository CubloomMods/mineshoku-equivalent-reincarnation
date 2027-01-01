"""Writes the holding pictures of the Estate into the pack's KubeJS resource pack.

Run from the repository root:  python -m tools.features.interface.make_holding_scenes
"""

from pathlib import Path

from PIL import Image

from tools.core.constants.paths import OVERRIDES
from tools.features.interface.holding_canvas import HoldingCanvas
from tools.features.interface.holding_scenes import SCENES

# Where `mineshoku:<holding>` looks for its four sprites.
FOLDER = OVERRIDES / 'kubejs' / 'assets' / 'mineshoku' / 'textures' / 'gui' / 'sprites' / 'estate'
STAGES = 4


def picture(holding: str, stage: int) -> Image.Image:
    """One holding's picture at a stage from 0 to 3."""
    art = HoldingCanvas()
    SCENES[holding](art, stage)
    return art.image


def main(folder: Path = FOLDER) -> None:
    """Writes every picture of every holding."""
    folder.mkdir(parents=True, exist_ok=True)
    for holding in SCENES:
        for stage in range(STAGES):
            picture(holding, stage).save(folder / f'{holding}_{stage + 1}.png')
    print(f'{len(SCENES) * STAGES} pictures')


if __name__ == '__main__':
    main()
