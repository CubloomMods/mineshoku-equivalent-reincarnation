"""The pictures of the boost rewards, drawn at 32 x 32: mana as Mineshoku's blue crystal, a gold plus on each."""

import math
from collections.abc import Callable
from pathlib import Path

from PIL import Image, ImageDraw

from tools.features.economy.magic import SCHOOLS

WHITE = '#f4fbff'
ICE, BLUE, DEEP = '#9fd6ff', '#4a8fe0', '#2a57b8'
GOLD, LIGHT = '#d9a62e', '#ffe14d'
Point = tuple[int, int]
DARK, EDGE = '#14182b', (20, 24, 43, 255)


def outline(image: Image.Image) -> Image.Image:
    """A one-pixel dark edge round everything drawn."""
    edged = image.copy()
    alpha = image.getchannel('A').tobytes()
    for x in range(32):
        for y in range(32):
            if alpha[y * 32 + x]:
                continue
            near = ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))
            if any(0 <= a < 32 and 0 <= b < 32 and alpha[b * 32 + a] for a, b in near):
                edged.putpixel((x, y), EDGE)
    return edged


def shard(pen: ImageDraw.ImageDraw, tip: Point, left: Point, right: Point, base: Point) -> None:
    """One crystal shard: a lit face and a shaded face."""
    pen.polygon([tip, left, base], fill=ICE)
    pen.polygon([tip, right, base], fill=BLUE)
    pen.line([tip, base], fill=WHITE)


def crystal(pen: ImageDraw.ImageDraw) -> None:
    """Three shards on a base."""
    shard(pen, (7, 9), (3, 16), (10, 14), (11, 26))
    shard(pen, (25, 11), (21, 16), (28, 18), (20, 26))
    shard(pen, (16, 2), (9, 11), (22, 11), (16, 26))
    pen.polygon([(9, 24), (22, 24), (20, 28), (11, 28)], fill=DEEP)


def mana(pen: ImageDraw.ImageDraw) -> None:
    """The crystal."""
    crystal(pen)


def regen(pen: ImageDraw.ImageDraw) -> None:
    """A shard inside two turning arrows."""
    shard(pen, (16, 7), (11, 13), (21, 13), (16, 25))
    for start, end in ((200, 330), (20, 150)):
        pen.arc((2, 2, 29, 29), start, end, fill=LIGHT, width=3)
    pen.polygon([(24, 2), (29, 11), (20, 11)], fill=LIGHT)
    pen.polygon([(7, 29), (2, 20), (11, 20)], fill=LIGHT)


def strength(pen: ImageDraw.ImageDraw) -> None:
    """A bent arm."""
    skin, shade = '#f0b27a', '#c07a45'
    pen.polygon(
        [
            (3, 27),
            (3, 18),
            (9, 16),
            (14, 19),
            (18, 17),
            (18, 11),
            (16, 9),
            (16, 4),
            (24, 3),
            (27, 7),
            (26, 12),
            (28, 18),
            (27, 24),
            (21, 28),
            (12, 26),
        ],
        fill=skin,
    )
    pen.line([(3, 27), (12, 26), (21, 28), (27, 24)], fill=shade, width=2)
    pen.arc((11, 15, 23, 26), 200, 330, fill=shade, width=2)
    pen.line([(18, 10), (24, 10)], fill=shade)
    pen.line([(19, 5), (19, 8)], fill=shade)
    pen.line([(22, 5), (22, 8)], fill=shade)


def dexterity(pen: ImageDraw.ImageDraw) -> None:
    """A feather."""
    pen.polygon([(27, 3), (28, 9), (22, 17), (14, 23), (9, 24), (10, 18), (16, 9), (22, 4)], fill='#eef2f7')
    pen.polygon([(28, 9), (22, 17), (14, 23), (9, 24), (27, 3)], fill='#bcc7d6')
    pen.line([(3, 29), (26, 5)], fill=GOLD, width=2)
    for x, y in ((14, 14), (18, 10)):
        pen.line([(x, y), (x - 3, y)], fill=DARK)


def cast_speed(pen: ImageDraw.ImageDraw) -> None:
    """A bolt across a magic circle."""
    pen.ellipse((2, 2, 27, 27), outline=BLUE, width=2)
    pen.ellipse((6, 6, 23, 23), outline=ICE, width=1)
    for turn in range(6):
        angle = math.radians(turn * 60 - 90)
        x, y = 14.5 + 10.5 * math.cos(angle), 14.5 + 10.5 * math.sin(angle)
        pen.rectangle((x - 1, y - 1, x + 1, y + 1), fill=ICE)
    pen.polygon([(18, 3), (9, 16), (15, 16), (11, 28), (23, 12), (17, 12), (22, 3)], fill=LIGHT)


def magic_resistance(pen: ImageDraw.ImageDraw) -> None:
    """A shield with a shard."""
    pen.polygon([(4, 3), (27, 3), (27, 17), (16, 29), (15, 29), (4, 17)], fill=GOLD)
    pen.polygon([(7, 6), (24, 6), (24, 16), (16, 25), (15, 25), (7, 16)], fill='#5d3494')
    shard(pen, (16, 8), (11, 13), (21, 13), (16, 21))


def dodge_chance(pen: ImageDraw.ImageDraw) -> None:
    """A runner and the shadow left behind."""

    def runner(shift: int, colour: str, head: str) -> None:
        """One running figure, moved right by `shift`."""
        pen.ellipse((shift + 5, 3, shift + 11, 9), fill=head)
        pen.line([(shift + 7, 10), (shift + 4, 19)], fill=colour, width=5)
        pen.line([(shift + 7, 11), (shift + 13, 15)], fill=colour, width=3)
        pen.line([(shift + 4, 19), (shift + 10, 23), (shift + 9, 28)], fill=colour, width=3)
        pen.line([(shift + 4, 19), (shift, 28)], fill=colour, width=3)

    runner(2, '#6b7590', '#6b7590')
    runner(15, '#c98a4b', '#f0b27a')


def practice(pen: ImageDraw.ImageDraw, main: str = BLUE) -> None:
    """A staff in the school's colour."""
    pen.line([(5, 29), (19, 12)], fill='#8a5a2b', width=3)
    pen.ellipse((15, 2, 29, 16), fill=main)
    pen.ellipse((18, 4, 23, 9), fill=ICE)
    pen.arc((12, 0, 31, 19), 40, 200, fill=GOLD, width=2)


def knowledge(pen: ImageDraw.ImageDraw, main: str = BLUE) -> None:
    """An open book in the school's colour."""
    pen.polygon([(2, 7), (9, 5), (15, 8), (15, 26), (9, 23), (2, 25)], fill='#f3e9cf')
    pen.polygon([(29, 7), (22, 5), (16, 8), (16, 26), (22, 23), (29, 25)], fill='#e4d5ae')
    for y in (11, 15, 19):
        pen.line([(5, y), (12, y)], fill=main)
        pen.line([(19, y), (26, y)], fill=main)
    pen.line([(2, 27), (9, 25), (15, 28), (22, 25), (29, 27)], fill=main, width=2)


def style(pen: ImageDraw.ImageDraw, main: str = '#dfe7ef') -> None:
    """A sword in the style's colour."""
    pen.polygon([(27, 2), (29, 4), (14, 20), (11, 17)], fill=main)
    pen.line([(28, 3), (13, 19)], fill='#8fa2b5')
    pen.line([(7, 15), (16, 24)], fill=GOLD, width=3)
    pen.line([(11, 20), (4, 27)], fill='#8a5a2b', width=3)
    pen.ellipse((2, 26, 6, 30), fill=GOLD)


PLAIN: dict[str, Callable[[ImageDraw.ImageDraw], None]] = {
    'mana': mana,
    'regen': regen,
    'strength': strength,
    'dexterity': dexterity,
    'cast_speed': cast_speed,
    'magic_resistance': magic_resistance,
    'dodge_chance': dodge_chance,
}
# Kinds that take the colour of what they raise.
TINTED: dict[str, Callable[[ImageDraw.ImageDraw, str], None]] = {
    'practice': practice,
    'knowledge': knowledge,
    'style': style,
}
COLOURS = {school: colour for school, _, colour in SCHOOLS} | {
    'sword_god': '#E8574A',
    'water_god': '#4A8FE0',
    'north_god': '#A06BD6',
}


def picture(kind: str) -> Image.Image:
    """The icon of a boost kind, such as `mana` or `practice.water`."""
    group, _, name = kind.partition('.')
    image = Image.new('RGBA', (32, 32))
    if name:
        TINTED[group](ImageDraw.Draw(image), COLOURS[name])
    else:
        PLAIN[group](ImageDraw.Draw(image))
    image = outline(image)
    mark = Image.new('RGBA', (32, 32))
    pen = ImageDraw.Draw(mark)
    pen.rectangle((25, 21, 28, 30), fill=LIGHT)
    pen.rectangle((22, 24, 31, 27), fill=LIGHT)
    image.alpha_composite(outline(mark))
    return image


def file_name(kind: str) -> str:
    """The icon's file, such as `practice_water.png`."""
    return kind.replace('.', '_') + '.png'


def write(folder: Path, kinds: set[str]) -> None:
    """Writes the icon of every kind into `folder`, and removes pictures no reward uses."""
    folder.mkdir(parents=True, exist_ok=True)
    wanted = {file_name(kind) for kind in kinds}
    for old in folder.glob('*.png'):
        if old.name not in wanted:
            old.unlink()
    for kind in sorted(kinds):
        picture(kind).save(folder / file_name(kind), optimize=True)
