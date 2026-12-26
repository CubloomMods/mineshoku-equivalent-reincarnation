"""Mineshoku title-screen HUB for FancyMenu (all art original). Generates textures + the layout file.
Run order: python -m tools.features.interface.make_menu_scene ; python -m tools.features.interface.make_menu
Layout units are GUI units (scale-independent); designed to fit a 427x240 GUI area and still look right at larger sizes."""

import os
import shutil
from collections.abc import Sequence
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from tools.features.interface import menu_text


def main() -> None:
    """Paints the title screen textures and writes the FancyMenu layouts."""
    A = 'pack/overrides/config/fancymenu/assets'
    C = 'pack/overrides/config/fancymenu/customization'
    os.makedirs(A, exist_ok=True)
    os.makedirs(C, exist_ok=True)

    def font(sz: int) -> ImageFont.ImageFont | ImageFont.FreeTypeFont:
        """The first installed font of this size, or Pillow's plain one."""
        for p in ('C:/Windows/Fonts/georgiab.ttf', 'C:/Windows/Fonts/arialbd.ttf'):
            try:
                return ImageFont.truetype(p, sz)
            except Exception:
                pass
        return ImageFont.load_default()

    # ---------------- logo (text sized to FIT the canvas; transparent) ----------------
    LW, LH = 1600, 500
    L = Image.new('RGBA', (LW, LH), (0, 0, 0, 0))
    ld = ImageDraw.Draw(L)

    def fit(text: str, max_w: int, start: int) -> ImageFont.ImageFont | ImageFont.FreeTypeFont:
        """The largest font at which the text still fits the width."""
        sz = start
        while sz > 10:
            f = font(sz)
            if ld.textlength(text, font=f) <= max_w:
                return f
            sz -= 4
        return font(10)

    def centered(text: str, y: float, f: ImageFont.ImageFont | ImageFont.FreeTypeFont, fill: tuple) -> None:
        """Writes text centred at this height."""
        w = ld.textlength(text, font=f)
        x = (LW - w) / 2
        ld.text((x + 7, y + 7), text, font=f, fill=(0, 0, 0, 200))
        ld.text((x, y), text, font=f, fill=fill)

    f1 = fit('MINESHOKU', 1480, 300)
    centered('MINESHOKU', 40, f1, (255, 222, 130, 255))
    f2 = fit('EQUIVALENT REINCARNATION', 1480, 100)
    centered('EQUIVALENT REINCARNATION', 350, f2, (170, 230, 255, 255))
    ld.line([(200, 330), (1400, 330)], fill=(255, 205, 90, 220), width=5)
    L.save(A + '/mineshoku_logo.png')

    # ---------------- 9-slice textures ----------------
    def box(
        name: str, fill: tuple, border: tuple, accent: tuple, size: tuple[int, int] = (48, 48), thick: int = 2
    ) -> None:
        """Saves a panel or button image with a border."""
        w, h = size
        im = Image.new('RGBA', size, (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, w - 1, h - 1], fill=border)
        d.rectangle([thick, thick, w - 1 - thick, h - 1 - thick], fill=fill)
        d.line([(thick, thick), (w - 1 - thick, thick)], fill=accent)
        for cx, cy in [(0, 0), (w - 4, 0), (0, h - 4), (w - 4, h - 4)]:
            d.rectangle([cx, cy, cx + 3, cy + 3], fill=accent)
        im.save(f'{A}/{name}.png')

    box('panel', (8, 10, 32, 205), (214, 170, 70, 255), (255, 226, 140, 255))
    box('btn_normal', (16, 20, 50, 225), (150, 120, 55, 255), (214, 170, 70, 255), (96, 24), 2)
    box('btn_hover', (36, 52, 112, 240), (120, 225, 255, 255), (190, 245, 255, 255), (96, 24), 2)

    # ---------------- layout ----------------
    # Designed on a 480x270 GUI-unit canvas. FancyMenu auto-scale (setscale + autoscale) makes 1 unit = min(W/480, H/270) pixels,
    # so the same layout fills 1080p, 1440p and 3440x1440 identically (extra ultrawide width just extends the scene).
    def SRC(f: str) -> str:
        """The path FancyMenu uses for one of the menu images."""
        return f'[source:local]/config/fancymenu/assets/{f}'

    BASE_W, BASE_H = 480, 270
    out = [
        'type = fancymenu_layout',
        '',
        'layout-meta {',
        '  identifier = net.minecraft.client.gui.screens.TitleScreen',
        '  render_custom_elements_behind_vanilla = false',
        '  is_enabled = true',
        '  randommode = false',
        '  randomgroup = 1',
        '  randomonlyfirsttime = false',
        '  layout_index = 1000',
        '}',
        '',
        'menu_background {',
        '  instance_identifier = mineshoku_scene',
        '  background_type = image',
        f'  image_path = {SRC("mineshoku_menu_bg.png")}',
        '}',
        '',
        'customization {',
        '  action = backgroundoptions',
        '  keepaspectratio = false',
        '}',
        '',
        'customization {',
        '  action = setscale',
        '  scale = 1',
        '}',
        '',
        'customization {',
        '  action = autoscale',
        f'  basewidth = {BASE_W}',
        f'  baseheight = {BASE_H}',
        '}',
        '',
    ]

    def hide(ident: str) -> None:
        """Removes one of Minecraft's own buttons from the title screen."""
        out.extend(
            [
                'vanilla_button {',
                '  element_type = vanilla_button',
                f'  instance_identifier = {ident}',
                '  is_hidden = true',
                '}',
                '',
            ]
        )

    for i_ in (
        'minecraft_logo_widget',
        'minecraft_splash_widget',
        'minecraft_branding_widget',
        'minecraft_realms_notification_icons_widget',
        'mc_titlescreen_realms_button',
    ):
        hide(i_)

    def el(typ: str, ident: str, anchor: str, x: float, y: float, w: int, h: int, extra: Sequence = ()) -> None:
        """Adds one element to the title screen layout."""
        sticky = ['sticky_anchor = true'] if anchor != 'top-left' else []
        out.extend(
            [
                'element {',
                f'  element_type = {typ}',
                f'  instance_identifier = {ident}',
                f'  anchor_point = {anchor}',
                f'  x = {x}',
                f'  y = {y}',
                f'  width = {w}',
                f'  height = {h}',
                *[f'  {e}' for e in sticky + list(extra)],
                '}',
                '',
            ]
        )

    def text(ident: str, anchor: str, x: float, y: float, w: int, h: int, md: str) -> None:
        """Adds a block of text to the title screen."""
        el(
            'text_v2',
            ident,
            anchor,
            x,
            y,
            w,
            h,
            ['source_mode = direct', 'source = ' + md.replace('\n', '%n%'), 'interactable = false'],
        )

    def panel(ident: str, x: float, y: float, w: int, h: int) -> None:
        """Adds a framed panel behind some text."""
        el(
            'image',
            ident,
            'top-right',
            x,
            y,
            w,
            h,
            [
                f'source = {SRC("panel.png")}',
                'nine_slice_texture = true',
                'nine_slice_texture_border_x = 6',
                'nine_slice_texture_border_y = 6',
            ],
        )

    # left column: logo, tagline, buttons
    el('image', 'mineshoku_logo', 'top-left', 24, 22, 200, 62, [f'source = {SRC("mineshoku_logo.png")}'])
    text('mineshoku_tagline', 'top-left', 28, 88, 200, 26, '*Reborn into a world of magic.*')

    def vb(ident: str, label: str, y: float, x: float = 32, w: int = 150, h: int = 20) -> None:
        """Moves and renames one of Minecraft's buttons."""
        out.extend(
            [
                'vanilla_button {',
                '  element_type = vanilla_button',
                f'  instance_identifier = {ident}',
                '  anchor_point = top-left',
                f'  x = {x}',
                f'  y = {y}',
                f'  width = {w}',
                f'  height = {h}',
                f'  label = {label}',
                f'  backgroundnormal = {SRC("btn_normal.png")}',
                f'  backgroundhovered = {SRC("btn_hover.png")}',
                '  nine_slice_custom_background = true',
                '  nine_slice_border_x = 3',
                '  nine_slice_border_y = 3',
                '  label_base_color = #F2D98A',
                '  label_hover_color = #9FEAFF',
                '  is_hidden = false',
                '}',
                '',
            ]
        )

    vb('mc_titlescreen_singleplayer_button', 'Singleplayer', 120)
    vb('mc_titlescreen_multiplayer_button', 'Multiplayer', 144)
    vb('titlescreen_mods_button', 'Mods', 168)
    vb('mc_titlescreen_options_button', 'Options', 192)
    vb('mc_titlescreen_quit_button', 'Quit Game', 216)

    def pos(ident: str, x: float, y: float) -> None:
        """Places one of the small icon buttons."""
        out.extend(
            [
                'vanilla_button {',
                '  element_type = vanilla_button',
                f'  instance_identifier = {ident}',
                '  anchor_point = top-left',
                f'  x = {x}',
                f'  y = {y}',
                '  width = 20',
                '  height = 20',
                '  is_hidden = false',
                '}',
                '',
            ]
        )

    pos('mc_titlescreen_language_button', 32, 242)
    pos('mc_titlescreen_accessibility_button', 58, 242)

    # right side: hub cards. top-right anchor + sticky_anchor => x is the gap from the right edge (negative = inwards).
    PW, GAP = 170, -24
    panel('hub_panel_news', GAP, 26, PW, 84)
    text(
        'hub_text_news',
        'top-right',
        GAP - 8,
        32,
        PW - 16,
        74,
        menu_text.whats_new(),
    )
    panel('hub_panel_path', GAP, 118, PW, 84)
    text(
        'hub_text_path',
        'top-right',
        GAP - 8,
        124,
        PW - 16,
        74,
        menu_text.journey(),
    )
    panel('hub_panel_tip', GAP, 208, PW, 52)
    text('hub_text_tip', 'top-right', GAP - 8, 213, PW - 16, 44, menu_text.tip())

    Path(C + '/mineshoku_title_screen.txt').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
    print('layout lines', len(out))

    # ================= loading screens (Drippy) =================

    shutil.copy(A + '/mineshoku_menu_bg.png', A + '/loading_bg.png')

    # 2) in-game loading overlay (resource reload): FancyMenu-style layout for Drippy's overlay screen.
    ov = [
        'type = fancymenu_layout',
        '',
        'layout-meta {',
        '  identifier = de.keksuccino.drippyloadingscreen.customization.DrippyOverlayScreen',
        '  render_custom_elements_behind_vanilla = false',
        '  is_enabled = true',
        '  randommode = false',
        '  randomgroup = 1',
        '  randomonlyfirsttime = false',
        '  layout_index = 1000',
        '}',
        '',
        'menu_background {',
        '  instance_identifier = mineshoku_loading_scene',
        '  background_type = image',
        f'  image_path = {SRC("loading_bg.png")}',
        '}',
        '',
        'customization {',
        '  action = backgroundoptions',
        '  keepaspectratio = false',
        '}',
        '',
    ]
    for w in ('mojang_logo', 'progress_bar'):
        ov.extend(
            [
                'vanilla_button {',
                '  element_type = vanilla_button',
                f'  instance_identifier = {w}',
                '  is_hidden = true',
                '}',
                '',
            ]
        )

    def ovel(typ: str, ident: str, anchor: str, x: float, y: float, w: int, h: int, extra: Sequence = ()) -> None:
        """Adds one element to the loading screen layout."""
        ov.extend(
            [
                'element {',
                f'  element_type = {typ}',
                f'  instance_identifier = {ident}',
                f'  anchor_point = {anchor}',
                f'  x = {x}',
                f'  y = {y}',
                f'  width = {w}',
                f'  height = {h}',
                '  sticky_anchor = true',
                *[f'  {e}' for e in extra],
                '}',
                '',
            ]
        )

    ovel('image', 'loading_logo', 'mid-centered', -120, -80, 240, 75, [f'source = {SRC("mineshoku_logo.png")}'])
    ovel('drippy_vanilla_bar', 'loading_bar', 'bottom-centered', -100, -50, 200, 8, ['color = #E8C060'])
    ovel(
        'text_v2',
        'loading_text',
        'bottom-centered',
        -100,
        -36,
        200,
        24,
        [
            'source_mode = direct',
            'source = *Reborn into a world of magic...* {"placeholder":"drippy_gl_percent"}%',
            'interactable = false',
        ],
    )
    Path(C + '/mineshoku_loading_overlay.txt').write_text('\n'.join(ov) + '\n', encoding='utf-8', newline='\n')
    print('loading screens written')


if __name__ == '__main__':
    main()
