"""The people and things of the lessons with Eris: pupil, swordswoman and the rich house."""

from collections.abc import Callable

from PIL import Image, ImageChops

from tools.features.interface.day import MORNING
from tools.features.interface.holding_canvas import HEIGHT, WIDTH, HoldingCanvas
from tools.features.interface.water_ball_parts import (
    INK,
    SKIN,
    star,
    wave,
)

# Moving pictures in one loop, long enough to hold each last joke.
FRAMES = 48
# The ground everyone stands on.
GROUND = 46
# The pupil's hair, light and shaded.
RED, RED_D = '#d83830', '#9a1f24'
# The swordswoman's skin.
TAN = '#c98a5c'
# The swordswoman's hair, light and shaded.
SILVER, SILVER_D = '#e8e4f0', '#b0a8c0'


def room(
    art: HoldingCanvas, wall: str, panel: str, floor: str, tile: str, sky: str, windows: tuple[int, ...] = (44, 104)
) -> None:
    """A rich house: panelled wall, tall windows with red curtains, a tiled floor."""
    art.box(0, 0, WIDTH, HEIGHT, wall)
    art.box(0, 30, WIDTH, 13, panel)
    art.box(0, 30, WIDTH, 1, '#c8a050')
    for x in windows:
        art.box(x, 3, 22, 24, '#c8a050')
        art.box(x + 2, 5, 18, 22, sky)
        art.box(x + 10, 5, 2, 22, '#c8a050')
        for cx in (x - 4, x + 20):
            art.box(cx, 2, 6, 27, '#8a2a3a')
            art.box(cx + 2, 2, 1, 27, '#6a1a2a')
    art.box(0, 43, WIDTH, HEIGHT - 43, floor)
    for x in range(0, WIDTH, 16):
        art.box(x, 43, 8, 4, tile)
        art.box(x + 8, 47, 8, 5, tile)


def eris(art: HoldingCanvas, x: int, feet: int, t: int, face: str = 'cross', arms: str = 'down') -> None:
    """Long red hair, a good dress and no patience. 27 tall, facing left."""
    top = feet - 27
    art.box(x + 11, top + 4, 7, 19, RED_D)
    art.box(x + 13, top + 20 + wave(t, 4, 1), 5, 5, RED_D)
    for lx in (x + 4, x + 10):
        art.box(lx, feet - 3, 3, 3, '#3a2430')
    art.box(x + 3, feet - 13, 12, 7, '#2f3a6a')
    art.box(x + 1, feet - 8, 16, 5, '#2f3a6a')
    art.box(x + 1, feet - 4, 16, 1, '#c8a050')
    art.box(x + 2, top + 3, 13, 11, SKIN)
    art.box(x + 1, top, 15, 5, RED)
    art.box(x + 1, top + 4, 3, 6, RED)
    art.box(x + 13, top + 4, 4, 10, RED)
    for ex in (x + 4, x + 9):
        if face == 'happy':
            art.box(ex, top + 8, 3, 1, INK)
        else:
            art.box(ex, top + 7, 2, 4 if face == 'shock' else 2, INK)
    if face == 'cross':
        art.box(x + 3, top + 5, 3, 1, INK)
        art.dot(x + 6, top + 6, INK)
        art.box(x + 9, top + 5, 3, 1, INK)
        art.dot(x + 8, top + 6, INK)
    if face == 'happy':
        art.box(x + 5, top + 11, 6, 2, '#5a1a24')
    elif face == 'shock':
        art.box(x + 6, top + 11, 4, 3, '#5a1a24')
    else:
        art.box(x + 6, top + 11, 4, 1, INK)
    if arms == 'crossed':
        art.box(x + 2, feet - 12, 14, 3, SKIN)
    elif arms == 'punch':
        art.box(x - 12, feet - 12, 15, 4, SKIN)
        art.box(x - 17, feet - 13, 6, 6, SKIN)
    elif arms == 'out':
        art.box(x - 5, feet - 11, 9, 3, SKIN)
    elif arms == 'up':
        art.box(x, top + 6, 3, 10, SKIN)
    else:
        art.box(x + 2, feet - 12, 2, 6, SKIN)


def ghislaine(
    art: HoldingCanvas,
    x: int,
    feet: int,
    t: int,
    fingers: int = 0,
    sitting: bool = False,
    sword: bool = True,
    hands: str = '',
) -> None:
    """The swordswoman: tall, silver haired, beast ears, one eye patched."""
    top = feet - (30 if sitting else 36)
    art.box(x + 12, top + 6, 7, 20, SILVER_D)
    if sitting:
        art.box(x - 3, feet - 10, 20, 4, '#6a4226')
        art.box(x - 2, feet - 6, 3, 6, '#6a4226')
        art.box(x + 13, feet - 6, 3, 6, '#6a4226')
    else:
        art.box(x + 3, feet - 10, 4, 10, '#5a3a22')
        art.box(x + 10, feet - 10, 4, 10, '#5a3a22')
    art.box(x + 2, top + 14, 13, 12 if sitting else 13, '#7a5a3a')
    art.box(x + 2, top + 23, 13, 2, '#3a2a1a')
    art.box(x + 2, top + 3, 13, 11, TAN)
    art.box(x + 1, top + 1, 15, 4, SILVER)
    art.box(x + 13, top + 4, 4, 12, SILVER)
    twitch = 1 if t % 16 > 13 else 0
    for ex, dy in ((x + 1, 0), (x + 12, twitch)):
        art.box(ex, top - 3 + dy, 4, 4, SILVER)
        art.box(ex + 1, top - 2 + dy, 2, 2, '#d89090')
    art.box(x + 4, top + 7, 2, 2, INK)
    art.box(x + 9, top + 6, 4, 4, '#1a1418')
    art.box(x + 2, top + 5, 13, 1, '#1a1418')
    art.box(x + 5, top + 11, 4, 1, INK)
    if sword:
        art.box(x + 16, top + 14, 2, 18, '#c0c8d8')
        art.box(x + 14, top + 14, 6, 2, '#c8a050')
        art.box(x + 16, top + 9, 2, 5, '#5a3a22')
    if hands == 'clap':
        gap = 4 if t % 8 < 4 else 0
        for side in (-1, 1):
            art.box(x + 2 + side * (3 + gap), top + 17, 5, 6, TAN)
        if not gap:
            for dx, dy in ((-7, 14), (-9, 20), (13, 14)):
                art.box(x + dx, top + dy, 3, 1, '#ffffff')
    elif hands == 'candle':
        art.box(x - 6, top + 17, 10, 4, TAN)
        art.box(x - 8, top + 16, 5, 5, TAN)
        art.box(x - 7, top + 9, 4, 8, '#f8f0d8')
    elif fingers:
        # Counting, one finger at a time.
        art.box(x - 4, top + 18, 8, 3, TAN)
        art.box(x - 5, top + 13, 6, 6, TAN)
        for i in range(fingers):
            art.box(x - 6 + i * 2, top + 9 + (i == 0), 1, 4, TAN)


def count(t: int) -> int:
    """How many fingers are up at this frame."""
    return 1 + (t // 6) % 5


def paint(art: HoldingCanvas, draw: Callable[[HoldingCanvas], None], shade: int | None = None) -> None:
    """Draws people apart from the room, so they can be turned dark with soot."""
    layer = HoldingCanvas()
    layer.box(0, 0, WIDTH, HEIGHT, '#ff00ff')
    draw(layer)
    key = Image.new('RGB', (WIDTH, HEIGHT), '#ff00ff')
    mask = ImageChops.difference(layer.image, key).convert('L').point(lambda v: 255 if v else 0)
    image = layer.image.point(lambda v: v * shade // 100) if shade else layer.image
    art.image.paste(image, (0, 0), mask)


def bowing(art: HoldingCanvas, x: int, t: int) -> None:
    """A bow from the waist: legs straight, back level, head low."""
    for lx in (x + 2, x + 8):
        art.box(lx, GROUND - 8, 4, 8, '#6a4226')
    art.box(x + 1, GROUND - 14, 15, 7, MORNING.tunic)
    art.box(x + 12, GROUND - 13, 11, 11, SKIN)
    art.box(x + 12, GROUND - 16, 12, 5, '#b9833f')
    art.box(x + 19, GROUND - 8, 2, 1, INK)


def sat(art: HoldingCanvas, x: int, t: int, day: bool, hair: str, cloth: str, face: int = 1) -> None:
    """Sitting dazed on the floor, legs out towards `face`, stars going round."""
    art.box(x + 2, GROUND - 11, 12, 11, cloth)
    for i in (0, 1):
        lx = x + 13 if face > 0 else x - 7
        art.box(lx, GROUND - 7 + i * 4, 10, 3, '#6a4226' if day else '#3a2430')
    art.box(x + 2, GROUND - 22, 12, 11, SKIN)
    art.box(x + 1, GROUND - 24, 14, 5, hair)
    for ex in (x + 4, x + 10):
        art.box(ex, GROUND - 16, 2, 1, INK)
    art.box(x + 6, GROUND - 13, 4, 2, '#5a1a24')
    for i in range(3):
        star(art, x + 8 + wave(t, 5, 9, i / 3), GROUND - 27 + wave(t, 5, 2, i / 3 + 0.25), '#ffd020')


def slate(art: HoldingCanvas) -> None:
    """The sum on the board."""
    art.box(2, 8, 30, 22, '#96673a')
    art.box(4, 10, 26, 18, '#2f5a48')
    for x in (7, 9):
        art.box(x, 14, 1, 6, '#ffffff')
    art.box(12, 17, 5, 1, '#ffffff')
    art.box(14, 15, 1, 5, '#ffffff')
    art.box(19, 14, 1, 6, '#ffffff')
    art.box(22, 16, 5, 1, '#ffffff')
    art.box(22, 19, 5, 1, '#ffffff')


def big_book(art: HoldingCanvas, x: int, y: int) -> None:
    """A thick open book."""
    art.box(x, y, 16, 11, '#8a2f22')
    art.box(x + 3, y + 2, 11, 7, '#f8f0d8')
    art.box(x + 8, y + 2, 1, 7, '#c8b890')


def candle(art: HoldingCanvas, x: int, t: int, lit: bool = True) -> None:
    """A wall candle with a flickering flame."""
    art.box(x, 14, 2, 7, '#f8f0d8')
    if lit:
        art.box(x, 11 + t % 4 // 2, 2, 3, '#ffb030')
