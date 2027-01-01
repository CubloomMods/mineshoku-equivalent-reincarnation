"""Draws a compass in the three layers the mod stacks: the case, the dial and the turning needle."""

import math

from PIL import Image, ImageDraw

from tools.core.constants.compass import CaseShape, DialMark, NeedleKind
from tools.features.interface.codex_art import Colour
from tools.features.interface.compass_face import CompassFace

SIZE = 32
_MID = 15.5
_INK = (36, 24, 14, 255)
_TAIL = (88, 76, 66, 255)
_GUARD = (224, 176, 60, 255)
_HUB = (240, 226, 190, 255)


def _blank() -> Image.Image:
    """An empty, see-through layer."""
    return Image.new('RGBA', (SIZE, SIZE))


def _shade(colour: Colour, factor: float = 1) -> tuple[int, int, int, int]:
    """The colour made lighter or darker, and solid."""
    red, green, blue = (min(255, int(part * factor)) for part in colour)
    return red, green, blue, 255


def _ring(points: int, radii: tuple[float, ...], turn: float = 0) -> list[tuple[float, float]]:
    """Points round the middle, taking the radii in turn."""
    out = []
    for index in range(points):
        angle = math.radians(turn + index * 360 / points - 90)
        radius = radii[index % len(radii)]
        out.append((_MID + radius * math.cos(angle), _MID + radius * math.sin(angle)))
    return out


_OUTLINES: dict[CaseShape, list[tuple[float, float]]] = {
    CaseShape.ROUND: _ring(48, (15,)),
    CaseShape.GUARD: _ring(32, (11.5, 12.5, 14, 15.5, 16, 15.5, 14, 12.5)),
    CaseShape.SHELL: _ring(6, (15.5,)),
    CaseShape.LEAF: _ring(16, (15.5, 12.5)),
    CaseShape.RIBS: _ring(24, (15.5, 12, 12)),
    CaseShape.STAR: _ring(16, (16, 12.5)),
    CaseShape.STELE: _ring(8, (15.8,), 22.5),
    CaseShape.GATE: [(2, 30), (2, 11), (6, 4), (12, 1), (19, 1), (25, 4), (29, 11), (29, 30)],
    CaseShape.HORNS: [
        (2, 0), (9, 4), (15, 2), (16, 2), (22, 4), (29, 0), (28, 9), (31, 16),
        (27, 26), (16, 31), (15, 31), (4, 26), (0, 16), (3, 9),
    ],
    CaseShape.JAGGED: _ring(14, (15.5, 12.5, 14, 11.5)),
    CaseShape.GEAR: _ring(32, (15.5, 15.5, 12.5, 12.5)),
}  # fmt: skip

# The rank letters, five wide and seven tall.
_LETTERS = {
    'E': ('####.', '#....', '#....', '###..', '#....', '#....', '####.'),
    'D': ('###..', '#..#.', '#...#', '#...#', '#...#', '#..#.', '###..'),
    'C': ('.###.', '#...#', '#....', '#....', '#....', '#...#', '.###.'),
    'B': ('###..', '#..#.', '#..#.', '###..', '#..#.', '#..#.', '###..'),
    'A': ('.###.', '#...#', '#...#', '#####', '#...#', '#...#', '#...#'),
    'S': ('.####', '#....', '#....', '.###.', '....#', '....#', '####.'),
}


def case_layer(shape: CaseShape, colour: Colour) -> Image.Image:
    """The case: lit from the top left, with a dark rim."""
    mask = Image.new('L', (SIZE, SIZE))
    ImageDraw.Draw(mask).polygon(_OUTLINES[shape], fill=255)
    solid = {(x, y) for y in range(SIZE) for x in range(SIZE) if mask.getpixel((x, y))}
    image = _blank()
    for x, y in solid:
        rim = any((x + dx, y + dy) not in solid for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        light = 1.3 if x + y < 24 else 0.7 if x + y > 40 else 1.0
        image.putpixel((x, y), _INK if rim else _shade(colour, light))
    return image


def dial_layer(face: CompassFace) -> Image.Image:
    """The dial with the place's sign, and the rank plate when the place has a rank."""
    image = _blank()
    draw = ImageDraw.Draw(image)
    draw.ellipse((5, 5, 26, 26), fill=_shade(face.dial), outline=_INK)
    line = _shade(face.ink)
    mark = face.mark
    if mark is DialMark.SLASH:
        draw.line((8, 22, 22, 8), fill=line, width=2)
    elif mark is DialMark.WAVES:
        for top in (9, 15, 21):
            for x in range(8, 24):
                image.putpixel((x, top + (0, 0, 1, 1)[x % 4]), line)
    elif mark is DialMark.CROSS:
        draw.line((9, 9, 22, 22), fill=line, width=2)
        draw.line((9, 22, 22, 9), fill=line, width=2)
    elif mark is DialMark.HEX:
        draw.polygon([(11, 9), (20, 9), (24, 16), (20, 22), (11, 22), (7, 16)], outline=line)
        for a, b in (((11, 9), (13, 13)), ((20, 9), (18, 13)), ((20, 22), (18, 18)), ((11, 22), (13, 18))):
            draw.line((*a, *b), fill=line)
        draw.rectangle((13, 13, 18, 18), outline=line)
    elif mark is DialMark.SPIRAL:
        for box in ((8, 8, 23, 23), (11, 11, 20, 20)):
            draw.arc(box, 30, 330, fill=line)
    elif mark is DialMark.CIRCLE:
        draw.ellipse((8, 8, 23, 23), outline=line)
        draw.polygon([(15, 8), (22, 20), (9, 20)], outline=line)
    elif mark is DialMark.SEVEN:
        for across, down in _ring(7, (7.5,)):
            draw.rectangle((round(across) - 1, round(down) - 1, round(across), round(down)), fill=line)
    elif mark is DialMark.EYE:
        draw.polygon([(6, 16), (11, 10), (20, 10), (25, 16), (20, 21), (11, 21)], fill=line)
        draw.rectangle((14, 11, 17, 20), fill=_INK)
    elif mark is DialMark.DUNES:
        draw.arc((3, 17, 19, 31), 220, 320, fill=line)
        draw.arc((13, 19, 29, 33), 220, 320, fill=line)
        draw.ellipse((19, 9, 22, 12), fill=line)
    elif mark is DialMark.PAWS:
        for left in (7, 19):
            for x, y in ((0, 13), (2, 10), (5, 13)):
                draw.rectangle((left + x, y, left + x + 1, y + 1), fill=line)
            draw.rectangle((left + 1, 16, left + 5, 19), fill=line)
    if face.rank is not None:
        _plate(image, face.rank, face.ink)
    return image


def _plate(image: Image.Image, rank: str, colour: Colour) -> None:
    """Puts the rank letter on a plate in the bottom right corner."""
    ImageDraw.Draw(image).rectangle((21, 20, 31, 31), fill=_shade(colour), outline=_INK)
    for row, bits in enumerate(_LETTERS[rank]):
        for column, bit in enumerate(bits):
            if bit == '#':
                image.putpixel((24 + column, 22 + row), _INK)


def needle_layer(kind: NeedleKind, tip: Colour) -> Image.Image:
    """The needle pointing up; the mod turns it round the middle."""
    image = _blank()
    draw = ImageDraw.Draw(image)
    if kind is NeedleKind.BLADE:
        draw.rectangle((14, 4, 17, 14), fill=_shade(tip), outline=_INK)
        draw.rectangle((13, 17, 18, 18), fill=_GUARD, outline=_INK)
        draw.rectangle((14, 19, 17, 24), fill=_TAIL, outline=_INK)
    else:
        draw.polygon([(15, 5), (16, 5), (17, 14), (14, 14)], fill=_shade(tip), outline=_INK)
        draw.polygon([(14, 17), (17, 17), (16, 25), (15, 25)], fill=_TAIL, outline=_INK)
    draw.rectangle((14, 14, 17, 17), fill=_HUB, outline=_INK)
    return image


def layers(face: CompassFace) -> dict[str, Image.Image]:
    """The three pictures of one compass, by the file name the mod looks for."""
    return {
        'case': case_layer(face.shape, face.case),
        'dial': dial_layer(face),
        'needle': needle_layer(face.needle, face.tip),
    }
