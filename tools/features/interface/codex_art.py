"""The pack's own pictures for the Codex: its colours, the scroll window, coins and tablet."""

from PIL import Image, ImageDraw

Colour = tuple[int, int, int]

# The mod draws its Minecraft look in greys. Each grey level becomes a colour of Mineshoku's parchment and wood.
STOPS: tuple[tuple[int, str], ...] = (
    (0, '#1c1006'),
    (62, '#382808'),
    (85, '#503018'),
    (112, '#684828'),
    (139, '#c8ae80'),
    (178, '#b89c70'),
    (198, '#e2d0a8'),
    (220, '#e8d8b4'),
    (255, '#f4e8c8'),
)
# How far apart the channels of a colour may be for it to count as grey.
GREY_SPREAD = 3
METALS = ('gold', 'silver', 'copper', 'platinum', 'emerald', 'diamond')

_COIN = ('..oooo..', '.ohhhho.', 'ohmmmmso', 'ohmmmmso', 'ohmmmmso', 'ohmmmmso', '.osssso.', '..oooo..')
# Each metal has its own stamp, so coins differ by shape as well as colour.
_STAMPS = {
    'gold': ('#7a5008', ((3, 2), (4, 2), (2, 3), (5, 3), (3, 3), (4, 3), (3, 4), (4, 4), (2, 5), (5, 5))),
    'silver': ('#4c5868', ((3, 2), (4, 3), (4, 2), (3, 3), (3, 4), (4, 4), (3, 5))),
    'copper': ('#3a1804', ((3, 3), (4, 3), (3, 4), (4, 4))),
    'platinum': ('#266068', ((3, 2), (2, 3), (4, 3), (3, 4), (3, 3))),
    'emerald': ('#0e4a1c', ((2, 2), (5, 2), (3, 3), (4, 4), (2, 5), (5, 5))),
    'diamond': ('#145080', ((3, 2), (4, 2), (2, 3), (5, 3), (2, 4), (5, 4), (3, 5), (4, 5))),
}
# Outline, highlight, middle and shade of each metal.
_TONES = {
    'gold': ('#5a3a08', '#ffe9a0', '#e8b430', '#a87410'),
    'silver': ('#3c444e', '#f4f8ff', '#b8c4d2', '#7c8898'),
    'copper': ('#4a2008', '#ffbe8c', '#c8713c', '#8c4418'),
    'platinum': ('#1c4a50', '#eaffff', '#8cd8d8', '#4a9aa0'),
    'emerald': ('#0c3c18', '#c0ffcc', '#3cb858', '#1e7a34'),
    'diamond': ('#12406c', '#e4f8ff', '#54c4f0', '#2a82c0'),
}
_TABLET = (
    '................',
    '..oooooooooooo..',
    '.obbbbbbbbbbbbo.',
    '.obgbbbbbbbbgbo.',
    '.obbbbbccbbbbbo.',
    '.obbbbcCCcbbbbo.',
    '.obbbcCWCCcbbbog',
    '.obbbcCCCCcbbbog',
    '.obbbbcCCcbbbbog',
    '.obbbbbccbbbbbo.',
    '.obgbbbbbbbbgbo.',
    '.obbbbbbbbbbbbo.',
    '.opppppppppppPo.',
    '.oPPPPPPPPPPPPo.',
    '..oooooooooooo..',
    '................',
)
_TABLET_COLOURS = {
    'o': '#2a1a0c',
    'b': '#6a2f22',
    'g': '#e8c060',
    'c': '#b88830',
    'C': '#3fb6e8',
    'W': '#e8fbff',
    'p': '#f2e4c0',
    'P': '#c9ae78',
}


def colour(code: str) -> Colour:
    """The channels of a `#rrggbb` colour."""
    return int(code[1:3], 16), int(code[3:5], 16), int(code[5:7], 16)


def is_grey(channels: Colour) -> bool:
    """Whether a colour is one of the mod's greys, and so one to replace."""
    return max(channels) - min(channels) <= GREY_SPREAD


def parchment(level: int) -> Colour:
    """The wood or parchment colour that stands for a grey level from 0 to 255."""
    for (low, first), (high, last) in zip(STOPS, STOPS[1:], strict=False):
        if low <= level <= high:
            share = (level - low) / (high - low)
            start, end = colour(first), colour(last)
            red, green, blue = (round(a + (b - a) * share) for a, b in zip(start, end, strict=True))
            return red, green, blue
    raise ValueError(f'not a grey level: {level}')


def recoloured(picture: Image.Image) -> Image.Image:
    """The picture with its greys turned to wood and parchment; other colours and transparency stay."""
    out = picture.convert('RGBA')
    for y in range(out.height):
        for x in range(out.width):
            pixel = out.getpixel((x, y))
            assert isinstance(pixel, tuple)
            channels = (pixel[0], pixel[1], pixel[2])
            if pixel[3] and is_grey(channels):
                out.putpixel((x, y), (*parchment(channels[0]), pixel[3]))
    return out


def _box(size: tuple[int, int], fill: str, rings: tuple[str, ...], *, rounded: bool = False) -> Image.Image:
    """A filled rectangle with one-pixel rings, outside in; `rounded` leaves the corner pixels out."""
    width, height = size
    out = Image.new('RGBA', size, (*colour(fill), 255))
    draw = ImageDraw.Draw(out)
    for inset, code in enumerate(rings):
        draw.rectangle((inset, inset, width - 1 - inset, height - 1 - inset), outline=colour(code))
    if rounded:
        for place in ((0, 0), (width - 1, 0), (0, height - 1), (width - 1, height - 1)):
            out.putpixel(place, (0, 0, 0, 0))
    return out


def scroll(size: tuple[int, int]) -> Image.Image:
    """A page between two wooden rollers with gold caps, as Mineshoku's scrolls are.

    The rollers are five pixels high: the mod leaves little room above its titles.
    """
    width, height = size
    out = Image.new('RGBA', size, (*colour('#e2d0a8'), 255))
    draw = ImageDraw.Draw(out)
    draw.rectangle((0, 0, 2, height - 1), fill=(0, 0, 0, 0))
    draw.rectangle((width - 3, 0, width - 1, height - 1), fill=(0, 0, 0, 0))
    for x, code in ((3, '#8a6c42'), (4, '#c8ae80'), (width - 4, '#8a6c42'), (width - 5, '#c8ae80')):
        draw.line(((x, 5), (x, height - 6)), fill=colour(code))
    for top in (0, height - 5):
        for row, code in enumerate(('#2a1a0c', '#a07040', '#805830', '#503018', '#2a1a0c')):
            draw.line(((2, top + row), (width - 3, top + row)), fill=colour(code))
        for x in (0, width - 8):
            draw.rectangle((x, top, x + 7, top + 4), fill=colour('#b88830'), outline=colour('#2a1a0c'))
            draw.line(((x + 2, top + 1), (x + 5, top + 1)), fill=colour('#e8c060'))
    return out


def underline(size: tuple[int, int]) -> Image.Image:
    """The search box: a ruled line to write on."""
    width, height = size
    out = Image.new('RGBA', size)
    draw = ImageDraw.Draw(out)
    draw.line(((0, height - 2), (width - 1, height - 2)), fill=colour('#684828'))
    draw.line(((0, height - 1), (width - 1, height - 1)), fill=colour('#c8ae80'))
    return out


# The pictures that are drawn new: fill, rings outside in, and whether the corners are rounded.
_BOXES: dict[str, tuple[str, tuple[str, ...], bool]] = {
    'codex/tab': ('#684828', ('#2a1a0c', '#805830'), True),
    'codex/tab_selected': ('#e2d0a8', ('#2a1a0c', '#b88830'), True),
    'codex/slot': ('#d4bc8c', ('#a8885c',), False),
    'codex/cell': ('#dac59a', ('#e2d0a8', '#b89c70'), True),
    'codex/sell_slot': ('#d4bc8c', ('#b88830', '#684828'), False),
    'codex/button': ('#684828', ('#2a1a0c', '#b88830'), True),
    'skills/button': ('#684828', ('#2a1a0c', '#b88830'), True),
}


def drawn(name: str, size: tuple[int, int]) -> Image.Image | None:
    """The pack's own picture for a sprite at the mod's size, or None when the mod's is only recoloured."""
    if name in ('codex/panel', 'skills/window'):
        return scroll(size)
    if name == 'codex/search':
        return underline(size)
    if name not in _BOXES:
        return None
    fill, rings, rounded = _BOXES[name]
    return _box(size, fill, rings, rounded=rounded)


def _painted(rows: tuple[str, ...], colours: dict[str, str]) -> Image.Image:
    """A picture drawn from rows of letters; a dot is see-through."""
    out = Image.new('RGBA', (len(rows[0]), len(rows)))
    for y, row in enumerate(rows):
        for x, letter in enumerate(row):
            if letter != '.':
                out.putpixel((x, y), (*colour(colours[letter]), 255))
    return out


def coin(metal: str) -> Image.Image:
    """The 8 by 8 coin of one metal."""
    out = _painted(_COIN, dict(zip('ohms', _TONES[metal], strict=True)))
    shade, places = _STAMPS[metal]
    for place in places:
        out.putpixel(place, (*colour(shade), 255))
    return out


def coins() -> Image.Image:
    """All the coins in a row, in the order the mod's font reads them."""
    out = Image.new('RGBA', (8 * len(METALS), 8))
    for index, metal in enumerate(METALS):
        out.paste(coin(metal), (8 * index, 0))
    return out


def tablet() -> Image.Image:
    """The Codex Tablet: a travelling grimoire with a mana crystal."""
    return _painted(_TABLET, _TABLET_COLOURS)
