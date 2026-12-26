"""FTB Quests/Library theme override (wood + gold + parchment; docs/UI_STYLE_GUIDE.md).
Takes the mod's own ftb_quests_theme.txt and replaces ONLY the look keys, so every other key keeps its stock value.
Output: pack/overrides/kubejs/assets/ftbquests/ftb_quests_theme.txt + tile textures in kubejs/assets/kubejs/textures/gui/quests/"""

import glob
import os
import random
import re
import zipfile
from pathlib import Path

from PIL import Image, ImageFilter


def main() -> None:
    """Recolours the quest screen: writes its theme file and two background textures."""
    random.seed(11)
    TEX = 'pack/overrides/kubejs/assets/kubejs/textures/gui/quests'
    os.makedirs(TEX, exist_ok=True)

    def tile(name: str, base: tuple[int, int, int], grain_dir: str, var: int) -> None:
        """Writes one background texture of the quest screen, grained like wood or leather."""
        im = Image.new('RGB', (64, 64), base)
        px = im.load()
        assert px is not None
        for x in range(64):
            col = random.randint(-var, var)
            for y in range(64):
                n = col if grain_dir == 'v' else random.randint(-var, var)
                if grain_dir == 'h':
                    n = random.randint(-var, var) // 2 + (y % 16 < 2) * -10
                px[x, y] = tuple(max(0, min(255, base[i] + n)) for i in range(3))
        im.filter(ImageFilter.GaussianBlur(0.6)).save(f'{TEX}/{name}.png')

    tile('sidebar', (62, 40, 22), 'v', 10)  # wood planks (chapter list)
    tile('map_bg', (30, 22, 16), 'h', 5)  # dark leather around the parchment map

    src = (
        zipfile.ZipFile(glob.glob('cache/jars/*ftb-quests-neoforge*')[0])
        .read('assets/ftbquests/ftb_quests_theme.txt')
        .decode()
    )

    NEW = {
        'background': 'kubejs:textures/gui/quests/map_bg.png; tile_size=64',
        'chapter_panel_background': 'hollow_rectangle:{{widget_border}}; round_edges + kubejs:textures/gui/quests/sidebar.png; tile_size=64; padding=1',
        'key_reference_background': 'kubejs:textures/gui/quests/map_bg.png; tile_size=64',
        'selected_chapter_highlight_1': '#80E8C060',
        'selected_chapter_highlight_2': '#30E8C060',
        'text_color': '#F2D98A',
        'hover_text_color': '#9FEAFF',
        'disabled_text_color': '#8A7860',
        'widget_border': '#B88830',
        'widget_background': '#66201408',
        'tasks_text_color': '#5CC8E8',
        'rewards_text_color': '#E8C060',
        'quest_view_title': '#E8C060',
        'quest_completed_color': '#E6E8C060',
        'quest_started_color': '#E65CC8E8',
        'quest_not_started_color': '#C8D8C898',
        'quest_locked_color': '#FF6A5A48',
    }
    out = []
    done = set()
    for line in src.splitlines():
        m = re.match(r'^(\w+)\s*:', line)
        if m and m.group(1) in NEW:
            key = m.group(1)
            out.append(f'{key}: {NEW[key]}')
            done.add(key)
        else:
            out.append(line)
    missing = set(NEW) - done
    d = 'pack/overrides/kubejs/assets/ftbquests'
    os.makedirs(d, exist_ok=True)
    Path(d + '/ftb_quests_theme.txt').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
    print('replaced', len(done), 'keys; not found in stock theme:', sorted(missing))


if __name__ == '__main__':
    main()
