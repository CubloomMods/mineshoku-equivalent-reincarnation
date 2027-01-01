"""Mineshoku UI widget reskin (wood + gold + parchment), original pixel art drawn from the palette in docs/UI_STYLE_GUIDE.md.
Writes into the always-on KubeJS resource pack: pack/overrides/kubejs/assets/minecraft/textures/gui/...
Sizes and 9-slice rules mirror vanilla 1.21.1 exactly (read from the vanilla jar) so every widget keeps scaling correctly."""

import json
import os
import random
from pathlib import Path

from PIL import Image, ImageDraw


def main() -> None:
    """Paints the wood and gold replacements of Minecraft's buttons and menus."""
    ROOT = 'pack/overrides/kubejs/assets/minecraft/textures/gui'
    SP = ROOT + '/sprites'
    random.seed(7)

    # palette (docs/UI_STYLE_GUIDE.md)
    OUTLINE = (42, 26, 12, 255)
    WOOD_D = (80, 48, 24, 255)
    WOOD_L = (160, 112, 64, 255)
    GOLD = (184, 136, 48, 255)
    GOLD_B = (232, 192, 96, 255)
    NIGHT = (28, 20, 16, 255)
    NIGHT_L = (44, 32, 22, 255)
    DISABLED = (74, 59, 44, 255)
    DISABLED_O = (50, 40, 30, 255)
    # The wood of the Codex's buttons, and the same under the pointer.
    ROLLER = (104, 72, 40)
    ROLLER_LIT = (132, 92, 50)

    def save(img: Image.Image, rel: str, meta: dict | None = None) -> None:
        """Writes one button image, with how Minecraft should stretch it."""
        path = f'{SP}/{rel}.png'
        os.makedirs(os.path.dirname(path), exist_ok=True)
        img.save(path)
        if meta is not None:
            Path(path + '.mcmeta').write_text(json.dumps({'gui': {'scaling': meta}}), encoding='utf-8')

    def nine(w: int, h: int, border: int | dict) -> dict:
        """Tells Minecraft to stretch the middle of an image and keep its corners."""
        return {'type': 'nine_slice', 'width': w, 'height': h, 'border': border}

    def block(w: int, h: int, fill_top: tuple, fill_bot: tuple, outline: tuple, hi: tuple, lo: tuple) -> Image.Image:
        """beveled box: 1px outline, light top/left bevel, dark bottom/right bevel, vertical gradient fill."""
        im = Image.new('RGBA', (w, h), outline)
        d = ImageDraw.Draw(im)
        for y in range(1, h - 1):
            t = (y - 1) / max(h - 3, 1)
            c = tuple(int(fill_top[i] + (fill_bot[i] - fill_top[i]) * t) for i in range(3)) + (255,)
            d.line([(1, y), (w - 2, y)], fill=c)
        d.line([(1, 1), (w - 2, 1)], fill=hi)
        d.line([(1, 1), (1, h - 2)], fill=hi)
        d.line([(1, h - 2), (w - 2, h - 2)], fill=lo)
        d.line([(w - 2, 1), (w - 2, h - 2)], fill=lo)
        return im

    # ---------------- buttons ----------------
    save(block(200, 20, ROLLER, ROLLER, OUTLINE, GOLD, GOLD), 'widget/button', nine(200, 20, 3))
    save(
        block(200, 20, ROLLER_LIT, ROLLER_LIT, GOLD_B, GOLD_B, GOLD_B),
        'widget/button_highlighted',
        nine(200, 20, 3),
    )
    save(
        block(200, 20, DISABLED, DISABLED, DISABLED_O, (92, 76, 58, 255), (60, 48, 36, 255)),
        'widget/button_disabled',
        nine(200, 20, 1),
    )

    # ---------------- sliders ----------------
    track = block(200, 20, NIGHT, NIGHT_L, OUTLINE, GOLD, GOLD)
    save(track, 'widget/slider', nine(200, 20, 1))
    tr_h = block(200, 20, NIGHT, NIGHT_L, GOLD, (60, 44, 30, 255), (20, 14, 10, 255))
    save(tr_h, 'widget/slider_highlighted', nine(200, 20, 1))
    handle_border = {'left': 2, 'top': 2, 'right': 2, 'bottom': 3}
    save(
        block(8, 20, GOLD, GOLD, OUTLINE, GOLD_B, GOLD),
        'widget/slider_handle',
        nine(8, 20, handle_border),
    )
    save(
        block(8, 20, (190, 146, 70), (150, 108, 48), GOLD_B, GOLD_B, GOLD),
        'widget/slider_handle_highlighted',
        nine(8, 20, handle_border),
    )

    # ---------------- text fields ----------------
    save(
        block(200, 20, NIGHT, NIGHT, OUTLINE, (40, 30, 22, 255), (20, 14, 10, 255)),
        'widget/text_field',
        nine(200, 20, 1),
    )
    save(
        block(200, 20, NIGHT, NIGHT, GOLD_B, (40, 30, 22, 255), (20, 14, 10, 255)),
        'widget/text_field_highlighted',
        nine(200, 20, 1),
    )

    # ---------------- scroll bars ----------------
    bg = Image.new('RGBA', (6, 32), NIGHT)
    ImageDraw.Draw(bg).rectangle([0, 0, 5, 31], outline=OUTLINE)
    save(bg, 'widget/scroller_background', nine(6, 32, 1))
    save(block(6, 32, GOLD_B, GOLD, OUTLINE, GOLD_B, WOOD_D), 'widget/scroller', nine(6, 32, 1))

    # ---------------- tabs (130x24) ----------------
    tab_b = {'left': 2, 'top': 2, 'right': 2, 'bottom': 0}

    def tab(top: tuple, bot: tuple, line: tuple) -> Image.Image:
        """A tab of the options screen."""
        im = block(130, 24, top, bot, OUTLINE, line, WOOD_D)
        ImageDraw.Draw(im).line([(0, 23), (129, 23)], fill=(0, 0, 0, 0))
        return im

    save(tab((92, 62, 32), (70, 46, 24), WOOD_L), 'widget/tab', nine(130, 24, tab_b))
    save(tab((120, 84, 46), (96, 66, 34), GOLD_B), 'widget/tab_highlighted', nine(130, 24, tab_b))
    save(tab((150, 108, 56), (120, 82, 42), GOLD_B), 'widget/tab_selected', nine(130, 24, tab_b))
    save(tab((170, 124, 62), (136, 96, 48), GOLD_B), 'widget/tab_selected_highlighted', nine(130, 24, tab_b))

    # ---------------- checkboxes (20x20, no scaling meta) ----------------
    def checkbox(selected: bool, hover: bool) -> Image.Image:
        """A checkbox, ticked or not."""
        im = block(20, 20, NIGHT, NIGHT_L, GOLD_B if hover else OUTLINE, (60, 44, 30, 255), (20, 14, 10, 255))
        if selected:
            d = ImageDraw.Draw(im)
            pts = [(5, 10), (8, 14), (15, 5)]
            d.line(pts, fill=GOLD_B, width=2)
        return im

    save(checkbox(False, False), 'widget/checkbox')
    save(checkbox(False, True), 'widget/checkbox_highlighted')
    save(checkbox(True, False), 'widget/checkbox_selected')
    save(checkbox(True, True), 'widget/checkbox_selected_highlighted')

    # ---------------- menu backgrounds (tiled 16x16) + separators (32x2) ----------------
    def tile(base: tuple[int, int, int], var: int) -> Image.Image:
        """A small repeating background with some grain."""
        im = Image.new('RGBA', (16, 16), base)
        px = im.load()
        assert px is not None
        for y in range(16):
            for x in range(16):
                n = random.randint(-var, var)
                px[x, y] = tuple(max(0, min(255, base[i] + n)) for i in range(3)) + (255,)
        return im

    os.makedirs(ROOT, exist_ok=True)

    def tile_a(base: tuple[int, int, int], var: int, alpha: int) -> Image.Image:
        """The same, partly see-through."""
        im = Image.new('RGBA', (16, 16))
        px = im.load()
        assert px is not None
        for y in range(16):
            for x in range(16):
                n = random.randint(-var, var)
                px[x, y] = tuple(max(0, min(255, base[i] + n)) for i in range(3)) + (alpha,)
        return im

    # vanilla uses black at alpha 64 so the blurred world / panorama shows through; keep it see-through, just warm-tinted
    tile_a((40, 26, 12), 6, 96).save(ROOT + '/menu_background.png')
    tile_a((30, 18, 8), 5, 80).save(ROOT + '/inworld_menu_background.png')

    def sep(top: tuple, bot: tuple) -> Image.Image:
        """The line that separates two parts of a menu."""
        im = Image.new('RGBA', (32, 2), top)
        ImageDraw.Draw(im).line([(0, 1), (31, 1)], fill=bot)
        return im

    for n in ('header_separator', 'footer_separator', 'inworld_header_separator', 'inworld_footer_separator'):
        sep(GOLD, WOOD_D).save(f'{ROOT}/{n}.png')

    print('widget pack written')


if __name__ == '__main__':
    main()
