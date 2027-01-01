"""Writes the story pictures of the Chronicle into the pack's KubeJS resource pack.

Run from the repository root:  python -m tools.features.interface.make_story_scenes
"""

import json
from pathlib import Path

from PIL import Image

from tools.core.constants.paths import OVERRIDES
from tools.features.interface.story_canvas import HEIGHT, WIDTH, StoryCanvas
from tools.features.interface.story_scenes import SCENES

# Where `mineshoku:<story>` looks for its four sprites.
FOLDER = OVERRIDES / 'kubejs' / 'assets' / 'mineshoku' / 'textures' / 'gui' / 'sprites' / 'chronicle'
STAGES = 4


def picture(story: str, stage: int) -> Image.Image:
    """One story's sprite at a stage from 0 to 3: its frames, top to bottom."""
    scene = SCENES[story]
    strip = Image.new('RGB', (WIDTH, HEIGHT * scene.frames))
    for frame in range(scene.frames):
        art = StoryCanvas()
        scene.draw(art, stage, frame)
        strip.paste(art.image, (0, HEIGHT * frame))
    return strip


def animation(story: str) -> str | None:
    """The settings Minecraft needs to play a moving sprite; None for a still."""
    scene = SCENES[story]
    if scene.frames == 1:
        return None
    settings = {'animation': {'width': WIDTH, 'height': HEIGHT, 'frametime': scene.frametime}}
    return json.dumps(settings) + '\n'


def main(folder: Path = FOLDER) -> None:
    """Writes every picture of every story, and drops those of stories that are gone."""
    folder.mkdir(parents=True, exist_ok=True)
    for old in folder.iterdir():
        old.unlink()
    for story in SCENES:
        for stage in range(STAGES):
            name = f'{story}_{stage + 1}.png'
            picture(story, stage).save(folder / name)
            settings = animation(story)
            if settings:
                (folder / f'{name}.mcmeta').write_text(settings, encoding='utf-8', newline='\n')
    print(f'{len(SCENES) * STAGES} pictures')


if __name__ == '__main__':
    main()
