"""The people and things of Dead End: the warrior, the guild, the lost pet and the monster."""

from PIL import Image, ImageChops

from tools.features.interface.eris_parts import (
    GROUND,
    eris,
)
from tools.features.interface.holding_canvas import HEIGHT, WIDTH, HoldingCanvas
from tools.features.interface.water_ball_parts import (
    INK,
    SKIN,
    disc,
)

# Moving pictures in one loop, long enough to hold each last joke.
FRAMES = 48
# The warrior's hair, light and shaded.
GREEN, GREEN_D = '#3fd0a0', '#1f8a72'
# The warrior's skin.
PALE = '#f0d8c8'


def ruijerd(
    art: HoldingCanvas,
    x: int,
    feet: int,
    t: int,
    face: str = 'calm',
    arm: str = 'down',
    washed: int | None = None,
    spear: bool = True,
) -> None:
    """Tall, green haired, a red jewel on the forehead and a long white spear. 36 tall."""
    top = feet - 36
    for lx in (x + 3, x + 10):
        art.box(lx, feet - 10, 4, 10, '#4a3a30')
    art.box(x + 2, top + 14, 13, 14, '#d8d0b0')
    art.box(x + 2, top + 22, 13, 2, '#8a3a2a')
    if spear:
        art.box(x + 18, top - 2, 2, feet - top + 2, '#e8e8f0')
        art.box(x + 17, top - 6, 4, 6, '#ffffff')
        art.box(x + 17, top, 4, 2, '#8a3a2a')
    art.box(x + 2, top + 3, 13, 11, PALE)
    art.box(x + 1, top, 15, 5, GREEN)
    art.box(x + 1, top + 4, 3, 9, GREEN_D)
    art.box(x + 13, top + 4, 3, 9, GREEN_D)
    if washed is not None:
        # Blue dye, running off from the top down.
        if washed < 5:
            art.box(x + 1, top + washed, 15, 5 - washed, '#3a6ac8')
        for sx in (x + 1, x + 13):
            art.box(sx, top + max(washed, 4), 3, 13 - max(washed, 4), '#24407a')
    art.box(x + 7, top + 4, 3, 2, '#ff3040')
    for ex in (x + 5, x + 10):
        if face == 'smile':
            art.box(ex - 1, top + 7, 3, 1, INK)
        else:
            art.box(ex, top + 7, 2, 2, INK)
    if face == 'smile':
        # A small smile, a little stiff from lack of practice.
        art.box(x + 5, top + 11, 7, 1, INK)
        art.dot(x + 4, top + 10, INK)
        art.dot(x + 12, top + 10, INK)
        for bx in (x + 3, x + 12):
            art.box(bx, top + 9, 2, 1, '#f0a0a0')
    else:
        art.box(x + 6, top + 11, 5, 1, INK)
    if arm == 'offer':
        art.box(x - 8, top + 18, 11, 3, PALE)
    elif arm == 'out':
        art.box(x + 14, top + 18, 8, 3, PALE)
    else:
        art.box(x, top + 16, 3, 10, PALE)


def meat(art: HoldingCanvas, x: int, y: int) -> None:
    """A roast on its stick."""
    art.box(x - 2, y + 3, 14, 1, '#c8a070')
    disc(art, x + 4, y + 2, 4, '#8a4a28')
    disc(art, x + 3, y + 1, 2, '#c8763c')


def wasteland(art: HoldingCanvas, sky: str, ground: str, rock: str, dark: str) -> None:
    """The red land of the Demon Continent: sky, flat topped rocks and cracked ground."""
    art.box(0, 0, WIDTH, HEIGHT, sky)
    for x, w, h in ((-4, 30, 14), (96, 22, 20), (128, 34, 11)):
        for i in range(h):
            art.box(x + i // 2, GROUND - i, max(w - i, 4), 1, rock)
    art.box(0, GROUND, WIDTH, HEIGHT - GROUND, ground)
    for x in range(6, WIDTH, 23):
        art.box(x, GROUND + 2 + x % 3, 8, 1, dark)


def sitting(art: HoldingCanvas, x: int, t: int, ground: str, face: str = 'calm', arm: str = 'down') -> None:
    """Ruijerd cross-legged, spear upright beside him."""
    ruijerd(art, x, GROUND + 7, t, face, arm)
    art.box(x - 2, GROUND, 24, HEIGHT - GROUND, ground)
    art.box(x - 1, GROUND - 4, 19, 5, '#4a3a30')


def turned(art: HoldingCanvas, x: int, feet: int, t: int, face: str, arms: str) -> None:
    """Eris facing right."""
    layer = HoldingCanvas()
    layer.box(0, 0, WIDTH, HEIGHT, '#ff00ff')
    eris(layer, 60, feet, t, face, arms)
    part = layer.image.crop((40, 0, 80, HEIGHT)).transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    # The crop mirrors about the middle of her face, so she stays where she was.
    key = Image.new('RGB', part.size, '#ff00ff')
    mask = ImageChops.difference(part, key).convert('L').point(lambda v: 255 if v else 0)
    art.image.paste(part, (x - 2, 0), mask)


def campfire(art: HoldingCanvas, x: int, t: int) -> None:
    """Three flames over a log."""
    art.box(x - 2, GROUND - 3, 16, 3, '#5a3a22')
    for i, (dx, c) in enumerate(((0, '#ff7020'), (4, '#ffb030'), (8, '#ff5018'))):
        h = 5 + (t + i * 3) % 5
        art.box(x + dx, GROUND - 3 - h, 4, h, c)


def local(art: HoldingCanvas, x: int, feet: int, shirt: str, hair: str, sink: int) -> None:
    """A regular of the guild, `sink` pixels on the way down under the table."""
    scared = sink > 0
    body = 12 - sink
    if body > 0:
        art.box(x + 1, feet - body, 10, body, shirt)
    top = feet - 22 + sink
    art.box(x, top, 12, 10, SKIN)
    art.box(x - 1, top - 2, 14, 4, hair)
    for ex in (x + 2, x + 7):
        if scared:
            art.box(ex, top + 3, 3, 3, '#ffffff')
            art.box(ex + 1, top + 4, 2, 2, INK)
        else:
            art.box(ex + 1, top + 4, 2, 2, INK)
    art.box(x + 4, top + 7, 4, 2 if scared else 1, INK)


def critter(art: HoldingCanvas, x: int, feet: int, t: int, angry: bool) -> None:
    """The lost pet: small, round and orange, until it is not pleased."""
    r = 7 if angry else 5
    disc(art, x, feet - r, r, '#e89030')
    for ex in (x - r + 1, x + r - 4):
        art.box(ex, feet - 2 * r - 2, 3, 4, '#e89030')
    for ex in (x - 3, x + 2):
        art.box(ex, feet - r - 2, 2, 1 if not angry and t % 12 > 9 else 3, INK)
    if angry:
        art.box(x - 3, feet - r + 2, 7, 3, '#5a1a24')
        for i in (0, 2, 4):
            art.dot(x - 2 + i, feet - r + 2, '#ffffff')
        for dx in (-r - 2, 0, r + 2):
            art.box(x + dx, feet - 2 * r - 5, 1, 3, INK)


def beast(art: HoldingCanvas, t: int, fall: int) -> None:
    """A big horned lizard, our own, standing or flat on its side."""
    if fall < 1:
        art.box(104, GROUND - 22, 34, 16, '#6a7a3a')
        art.box(96, GROUND - 30, 20, 16, '#7a8a44')
        for x in (98, 110):
            art.box(x, GROUND - 36, 3, 7, '#f0e8c8')
        art.box(101, GROUND - 26, 4, 3, '#ffe020')
        art.box(96, GROUND - 19, 16, 4, '#5a1a24')
        for x in (97, 102, 107):
            art.box(x, GROUND - 19, 2, 2, '#ffffff')
        for x in (106, 128):
            art.box(x, GROUND - 7, 8, 7, '#566030')
        art.box(136, GROUND - 16, 16, 5, '#6a7a3a')
    else:
        art.box(104, GROUND - 13, 44, 13, '#6a7a3a')
        art.box(96, GROUND - 11, 16, 11, '#7a8a44')
        art.box(100, GROUND - 8, 4, 1, INK)
        art.box(94, GROUND - 4, 7, 3, '#e87080')
        for x in (118, 136):
            art.box(x, GROUND - 19, 7, 7, '#566030')
