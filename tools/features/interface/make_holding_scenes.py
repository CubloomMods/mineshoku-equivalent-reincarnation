"""Writes the holding pictures of the Estate into the pack's KubeJS resource pack.

Run from the repository root:  python -m tools.features.interface.make_holding_scenes
"""

import json
from pathlib import Path

from PIL import Image

from tools.core.constants.paths import OVERRIDES
from tools.features.interface.holding_canvas import HEIGHT, WIDTH, HoldingCanvas
from tools.features.interface.holding_scenes import SCENES

# Where `mineshoku:<holding>` looks for its four sprites.
FOLDER = OVERRIDES / 'kubejs' / 'assets' / 'mineshoku' / 'textures' / 'gui' / 'sprites' / 'estate'
STAGES = 4


def picture(holding: str, stage: int) -> Image.Image:
    """One holding's sprite at a stage from 0 to 3: its frames, top to bottom."""
    scene = SCENES[holding]
    strip = Image.new('RGB', (WIDTH, HEIGHT * scene.frames))
    for frame in range(scene.frames):
        art = HoldingCanvas()
        scene.draw(art, stage, frame)
        strip.paste(art.image, (0, HEIGHT * frame))
    return strip


def animation(holding: str) -> str | None:
    """The settings Minecraft needs to play a moving sprite; None for a still."""
    scene = SCENES[holding]
    if scene.frames == 1:
        return None
    settings = {'animation': {'width': WIDTH, 'height': HEIGHT, 'frametime': scene.frametime}}
    return json.dumps(settings) + '\n'


def main(folder: Path = FOLDER) -> None:
    """Writes every picture of every holding, and drops those of holdings that are gone."""
    folder.mkdir(parents=True, exist_ok=True)
    for old in folder.iterdir():
        old.unlink()
    for holding in SCENES:
        for stage in range(STAGES):
            name = f'{holding}_{stage + 1}.png'
            picture(holding, stage).save(folder / name)
            settings = animation(holding)
            if settings:
                (folder / f'{name}.mcmeta').write_text(settings, encoding='utf-8', newline='\n')
    print(f'{len(SCENES) * STAGES} pictures')


if __name__ == '__main__':
    main()
