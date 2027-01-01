"""Draft art for the vouchers, keepsake, scroll, sigil and Codex Table. Writes only into this folder.

Run from the repository root:  .venv/Scripts/python.exe docs/design/drafts/items/draft_items.py
"""

import json
import random
import zipfile
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from tools.features.interface.codex_art import coin

OUT = Path(__file__).parent
JAR = Path('cache/own/equivalent_access-0.2.1-stories.jar')
ASSETS = 'assets/equivalent_access/'

PALETTE = {
    '.': (0, 0, 0, 0),
    'o': (42, 26, 12, 255),
    'p': (232, 214, 170, 255),
    'P': (248, 236, 200, 255),
    's': (192, 166, 120, 255),
    'i': (110, 82, 48, 255),
    'r': (168, 48, 36, 255),
    'R': (216, 86, 62, 255),
    'd': (100, 24, 20, 255),
    'v': (138, 108, 216, 255),
    'V': (196, 176, 250, 255),
    'k': (52, 36, 88, 255),
    'g': (232, 192, 96, 255),
}

KEEPSAKE = [
    '..oooooooooo....',
    '..oPPPPPPPPPo...',
    '..oPiiiiiiPso...',
    '..oPPPPPPPPso...',
    '..oPiiiiiPPso...',
    '..oPPPPPPPPso...',
    '..oPiiiiiiPso...',
    '..oPPPPPPPPso...',
    '..oPiiiPPPPsooo.',
    '..oPPPPPPPodRRdo',
    '..oPPPPPPPdRrrrd',
    '..oppppppodrggrd',
    '..oooooooodrrrrd',
    '..........odrrdo',
    '..........orodro',
    '..........oo..oo',
]

SCROLL = [
    '................',
    '...........ooo..',
    '..........oPPso.',
    '.........oPPoiso',
    '........oPPPosso',
    '.......oPPPPpoo.',
    '......orPPPpso..',
    '.....oPRrPpso...',
    '....oPPPrrso....',
    '...oPPPpsrro....',
    '..ooPPpso.rRo...',
    '.oPPopso..r.ro..',
    'oPooposo..o.oo..',
    'osoisso.........',
    '.oooso..........',
    '..ooo...........',
]

SIGIL = [
    '.....oooooo.....',
    '...ookvvvvkoo...',
    '..okvvkkkkvvko..',
    '.okvkkkVVkkkvko.',
    '.ovkkkVkkVkkkvo.',
    'okvkVVVVVVVVkvko',
    'ovkkkVkkkkVkkkvo',
    'ovkkVkkggkkVkkvo',
    'ovkkVkkggkkVkkvo',
    'ovkkkVkkkkVkkkvo',
    'okvkVVVVVVVVkvko',
    '.ovkkkVkkVkkkvo.',
    '.okvkkkVVkkkvko.',
    '..okvvkkkkvvko..',
    '...ookvvvvkoo...',
    '.....oooooo.....',
]

NOTE = [
    '................',
    '................',
    'oooooooooooooo..',
    'oPPPPPPPPPPPPo..',
    'ommmmmmmmmmmmo..',
    'oPPPPPPPPPPPPo..',
    'oPiiiiPPPPPPPo..',
    'oPPPPPPPPPPPPo..',
    'oPiiiiPPPPPPPo..',
    'oPPPPPPPPPPPPo..',
    'oPiiiPPPPPPPPo..',
    'oPPPPPPPPPPPPo..',
    'oooooooooooooo..',
    '................',
    '................',
    '................',
]

METALS = {
    'bronze': ('copper', (168, 92, 48)),
    'silver': ('silver', (140, 150, 168)),
    'gold': ('gold', (212, 160, 40)),
    'platinum': ('platinum', (78, 168, 170)),
    'diamond': ('diamond', (60, 150, 220)),
}


def sprite(rows: list[str], extra: tuple[int, int, int] | None = None) -> Image.Image:
    """A 16 by 16 picture from rows of palette keys."""
    image = Image.new('RGBA', (16, 16))
    for y, row in enumerate(rows):
        for x, key in enumerate(row):
            colour = (*extra, 255) if key == 'm' and extra else PALETTE[key.lower() if key == 'O' else key]
            image.putpixel((x, y), colour)
    return image


def voucher(name: str) -> Image.Image:
    """A note sealed with the coin of its metal."""
    metal, edge = METALS[name]
    image = sprite(NOTE, edge)
    image.alpha_composite(coin(metal).convert('RGBA'), (8, 7))
    return image


def grain(base: tuple[int, int, int], seed: int, planks: bool = True) -> Image.Image:
    """A speckled block face, with plank seams if asked."""
    rng = random.Random(seed)
    image = Image.new('RGBA', (16, 16))
    for y in range(16):
        row = rng.uniform(0.9, 1.08)
        for x in range(16):
            factor = row * rng.uniform(0.96, 1.04)
            if planks and y % 5 == 4:
                factor *= 0.7
            image.putpixel((x, y), (*(min(255, int(c * factor)) for c in base), 255))
    return image


def table() -> dict[str, Image.Image]:
    """The Codex Table's eight faces."""
    gold, brass = (232, 192, 96, 255), (184, 136, 48, 255)
    wood = grain((104, 66, 38), 1)
    top = grain((92, 56, 34), 2)
    draw = ImageDraw.Draw(top)
    draw.rectangle((1, 1, 14, 14), outline=brass)
    draw.rectangle((2, 2, 13, 13), fill=(128, 40, 34, 255), outline=(90, 26, 24, 255))
    for x, y in ((1, 1), (14, 1), (1, 14), (14, 14)):
        draw.point((x, y), fill=gold)
    shelf = grain((128, 88, 48), 3)
    draw = ImageDraw.Draw(shelf)
    for x, y in ((3, 3), (10, 4), (5, 10), (11, 11)):
        draw.ellipse((x, y, x + 2, y + 2), fill=gold, outline=(122, 80, 8, 255))
    leather = grain((150, 104, 60), 4, planks=False)
    ImageDraw.Draw(leather).line((0, 5, 15, 5), fill=gold)
    cover = grain((124, 38, 32), 5, planks=False)
    draw = ImageDraw.Draw(cover)
    draw.rectangle((0, 0, 15, 15), outline=brass)
    draw.polygon([(8, 4), (11, 8), (8, 12), (5, 8)], fill=gold)
    pages = grain((236, 220, 180), 6, planks=False)
    draw = ImageDraw.Draw(pages)
    for y in (4, 7, 10, 13):
        draw.line((5, y, 6, y), fill=(168, 140, 96, 255))
        draw.line((9, y, 11, y), fill=(168, 140, 96, 255))
    brass_plate = grain((196, 148, 56), 7, planks=False)
    draw = ImageDraw.Draw(brass_plate)
    draw.rectangle((0, 0, 15, 15), outline=(110, 76, 24, 255))
    return {
        'wood': wood,
        'shelf': shelf,
        'top': top,
        'leather': leather,
        'cover': cover,
        'iron': brass_plate,
        'pages': pages,
        'gold': grain((240, 204, 100), 8, planks=False),
    }


def render(model: dict, textures: dict[str, Image.Image], size: int = 330) -> Image.Image:
    """An isometric view, one ray per pixel, textured by the face each ray hits."""
    image = Image.new('RGBA', (size, size))
    forward = (-0.6124, -0.5, -0.6124)
    right = (0.7071, 0.0, -0.7071)
    up = (-0.3536, 0.866, -0.3536)
    shades = (0.8, 1.0, 0.62)
    scale = size / 27
    for py in range(size):
        for px in range(size):
            a, b = (px - size / 2) / scale, (size / 2 - py) / scale
            origin = [(8, 7, 8)[i] + right[i] * a + up[i] * b - forward[i] * 60 for i in range(3)]
            best = None
            for element in model['elements']:
                low, high = element['from'], element['to']
                near = [((high[i] if forward[i] < 0 else low[i]) - origin[i]) / forward[i] for i in range(3)]
                far = [((low[i] if forward[i] < 0 else high[i]) - origin[i]) / forward[i] for i in range(3)]
                enter, leave = max(near), min(far)
                if enter <= leave and (best is None or enter < best[0]):
                    best = (enter, near.index(enter), element)
            if best is None:
                continue
            distance, axis, element = best
            x, y, z = (origin[i] + forward[i] * distance for i in range(3))
            face = ('east', 'up', 'south')[axis]
            u, v = {'east': (16 - z, 16 - y), 'up': (x, z), 'south': (x, 16 - y)}[face]
            texture = textures[element['faces'][face]['texture'][1:]]
            pixel = texture.getpixel((int(u) % 16, int(v) % 16))
            image.putpixel((px, py), (*(int(c * shades[axis]) for c in pixel[:3]), 255))
    return image


def main() -> None:
    """Writes the drafts and the preview sheet."""
    with zipfile.ZipFile(JAR) as jar:
        model = json.loads(jar.read(ASSETS + 'models/block/codex_table.json'))

        def original(path: str) -> Image.Image:
            """One of the mod's own pictures."""
            return Image.open(BytesIO(jar.read(f'{ASSETS}textures/{path}.png'))).convert('RGBA')

        items = {f'coin_voucher_{name}': voucher(name) for name in METALS}
        items |= {'keepsake': sprite(KEEPSAKE), 'knowledge_scroll': sprite(SCROLL), 'summon_sigil': sprite(SIGIL)}
        old_items = {name: original(f'item/{name}') for name in items}
        blocks = table()
        old_blocks = {name: original(f'block/codex_table_{name}') for name in blocks}

    for name, image in items.items():
        (OUT / 'textures' / 'item').mkdir(parents=True, exist_ok=True)
        image.save(OUT / 'textures' / 'item' / f'{name}.png')
    for name, image in blocks.items():
        (OUT / 'textures' / 'block').mkdir(parents=True, exist_ok=True)
        image.save(OUT / 'textures' / 'block' / f'codex_table_{name}.png')

    font = ImageFont.load_default(14)
    ink = (36, 24, 14, 255)
    sheet = Image.new('RGBA', (920, 880), (226, 208, 168, 255))
    draw = ImageDraw.Draw(sheet)
    labels = ['Bronze', 'Silver', 'Gold', 'Platinum', 'Diamond', 'Keepsake', 'Scroll', 'Sigil']
    for row, (title, group) in enumerate((('Now', old_items), ('Draft', items))):
        top = 20 + row * 150
        draw.text((14, top), f'{title}: vouchers, keepsake, scroll, sigil', fill=ink, font=font)
        for column, (label, image) in enumerate(zip(labels, group.values(), strict=True)):
            left = 14 + column * 112
            sheet.alpha_composite(image.resize((96, 96), Image.NEAREST), (left, top + 22))
            sheet.alpha_composite(image.resize((32, 32), Image.NEAREST), (left + 62, top + 112))
            draw.text((left, top + 124), label, fill=ink, font=font)
    for column, (title, group) in enumerate((('Codex Table now', old_blocks), ('Codex Table draft', blocks))):
        left = 60 + column * 450
        draw.text((left, 340), title, fill=ink, font=font)
        sheet.alpha_composite(render(model, group), (left, 365))
        for index, image in enumerate(group.values()):
            sheet.alpha_composite(image.resize((40, 40), Image.NEAREST), (left + index * 46 - 20, 730))
    sheet.crop((0, 0, 920, 790)).save(OUT / 'item-drafts.png')


if __name__ == '__main__':
    main()
