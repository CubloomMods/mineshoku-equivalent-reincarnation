"""The people and things of the first water ball scene: one upstairs room, whatever the day."""

import math

from PIL import Image, ImageChops

from tools.features.interface.day import Day
from tools.features.interface.holding_canvas import HEIGHT, WIDTH, HoldingCanvas

# Moving pictures in one loop.
FRAMES = 36
# The height of the room's floor, and where its brick wall starts.
FLOOR, WALL = 45, 98
# The child's skin and hair, and the dark of eyes and mouths.
SKIN, HAIR, INK = '#f6cda4', '#b9833f', '#2a2030'


def wave(t: int, cycles: int = 1, size: float = 1.0, shift: float = 0.0) -> int:
    """A value swinging `size` either way, `cycles` times in one loop."""
    return round(size * math.sin(2 * math.pi * (t * cycles / FRAMES + shift)))


def disc(art: HoldingCanvas, x: int, y: int, r: int, c: str) -> None:
    """A filled circle."""
    art.pen.ellipse([x - r, y - r, x + r, y + r], fill=c)


def water(art: HoldingCanvas, x: int, y: int, r: int, t: int) -> None:
    """A wobbling ball of water."""
    wob = wave(t, 6, 1) if r > 3 else 0
    art.pen.ellipse([x - r - wob, y - r + wob, x + r + wob, y + r - wob], fill='#2f7fd0')
    if r > 2:
        art.pen.ellipse([x - r + 2, y - r + 2, x + r - 2, y + r - 2], fill='#4fb0f0')
        art.box(x - r // 2, y - r // 2, max(r // 3, 1), max(r // 3, 1), '#e8f8ff')


def splash(art: HoldingCanvas, x: int, y: int, spread: int) -> None:
    """Drops thrown out to both sides."""
    for dx in (-3, -2, -1, 1, 2, 3):
        art.box(x + dx * spread, y - 4 + abs(dx) + spread, 2, 2, '#4fb0f0')


def star(art: HoldingCanvas, x: int, y: int, c: str = '#fff6a0') -> None:
    """A small four point spark."""
    art.box(x - 2, y, 5, 1, c)
    art.box(x, y - 2, 1, 5, c)


def room(art: HoldingCanvas, day: Day) -> None:
    """The upstairs room on that day, open air beyond the brick wall."""
    night = day.night
    art.box(0, 0, WIDTH, HEIGHT, day.sky)
    if day.sun is None:
        disc(art, 136, 12, 6, '#f4f0d0')
        disc(art, 139, 10, 5, day.sky)
        for x, y in ((114, 6), (122, 20), (146, 27), (128, 31), (117, 30)):
            art.dot(x, y, '#ffffff')
    else:
        x, y, color = day.sun
        disc(art, x, y, 4, color)
    for x, y, r in ((122, 58, 18), (148, 60, 17)):
        disc(art, x, y, r, '#22442c' if night else '#6f9a62')
    for x, y, r in ((116, 52, 8), (127, 49, 7), (149, 53, 7)):
        disc(art, x, y, r, '#1a3824' if night else '#3f9646')
    for i in range(7):
        art.box(138 - i * 2, 42 + i, 4 + i * 4, 1, '#5a2a30' if night else '#a84a30' if i % 2 else '#8a3a26')
    art.box(132, 49, 16, 3, '#6a604c' if night else '#e6d3a8')
    art.box(0, 0, WALL, FLOOR, day.wall)
    for x in (26, 94):
        art.box(x, 0, 4, FLOOR, '#7a5030')
    art.box(0, 0, WALL + 10, 4, '#7a5030')
    art.box(66, 9, 20, 16, '#7a5030')
    art.box(68, 11, 16, 12, day.sky)
    art.box(75, 11, 2, 12, '#7a5030')
    door(art)
    art.box(0, FLOOR, WALL + 10, HEIGHT - FLOOR, day.floor)
    for x in range(4, WALL + 10, 16):
        art.box(x, FLOOR, 1, HEIGHT - FLOOR, '#5a3c22')
    art.box(WALL + 10, FLOOR, 2, HEIGHT - FLOOR, '#3a2414')
    art.box(WALL, 0, 10, FLOOR, '#7c463c' if night else '#b8603f')
    mortar = '#9c8c84' if night else '#d8c4a8'
    for y in range(3, FLOOR, 6):
        art.box(WALL, y, 10, 1, mortar)
        art.box(WALL + (3 if y % 12 < 6 else 7), y - 5, 1, 5, mortar)


def door(art: HoldingCanvas, open_: bool = False) -> None:
    """The door on the left, shut or standing open."""
    art.box(4, 12, 20, FLOOR - 12, '#5a3a22')
    art.box(6, 14, 16, FLOOR - 14, '#f0c878' if open_ else '#96673a')
    if not open_:
        art.box(13, 14, 1, FLOOR - 14, '#7a5030')
        art.box(19, 29, 2, 2, '#ffe15a')


def hole(art: HoldingCanvas, day: Day, size: int) -> None:
    """A ragged opening blown through the brick wall."""
    cy = 24
    for dy in range(-size, size):
        half = 7 + (dy // 3 % 2) * 2 - abs(dy) // 5
        y = cy + dy
        if 4 < y < FLOOR:
            left = WALL - max(half - 5, 0)
            right = WALL + 10 + max(half - 5, 0)
            art.box(left - 2, y, right - left + 4, 1, '#5a2618')
            art.box(left, y, right - left, 1, day.sky)


def child(
    art: HoldingCanvas, day: Day, x: int, feet: int, t: int, arms: str = 'front', face: str = 'calm', cap: bool = False
) -> None:
    """The big headed child, 24 pixels tall, standing on `feet`."""
    top = feet - 24
    art.box(x + 3, feet - 3, 3, 3, '#6a4226')
    art.box(x + 9, feet - 3, 3, 3, '#6a4226')
    art.box(x + 2, feet - 11, 11, 9, day.tunic)
    art.box(x + 2, feet - 6, 11, 1, day.sash)
    art.box(x + 1, top + 2, 13, 11, SKIN)
    art.box(x, top, 15, 4, HAIR)
    art.box(x, top + 4, 3, 5, HAIR)
    art.box(x + 7, top - 2, 3, 2, HAIR)
    if cap:
        art.box(x, top - 1, 15, 4, '#c8d0f0')
        art.box(x - 4, top + 1, 6, 3, '#c8d0f0')
        art.box(x - 5, top + 3, 3, 3, '#ffffff')
    blink = t % 12 == 11
    wide = face == 'shock'
    for ex in (x + 6, x + 11):
        art.box(ex, top + 6 - wide, 2, 1 if blink or face == 'shut' else (3 if wide else 2), INK)
    if wide:
        art.box(x + 8, top + 10, 3, 2, INK)
    elif face == 'happy':
        art.box(x + 7, top + 10, 5, 1, INK)
        art.dot(x + 6, top + 9, INK)
        art.dot(x + 12, top + 9, INK)
    else:
        art.box(x + 8, top + 10, 3, 1, INK)
    if arms == 'front':
        art.box(x + 11, feet - 10, 7, 3, SKIN)
    elif arms == 'up':
        art.box(x - 1, feet - 17, 3, 8, SKIN)
        art.box(x + 13, feet - 17, 3, 8, SKIN)


def turned(art: HoldingCanvas, day: Day, x: int, feet: int, t: int, step: bool) -> None:
    """The child facing left: the same drawing, mirrored."""
    layer = HoldingCanvas()
    layer.box(0, 0, WIDTH, HEIGHT, '#ff00ff')
    child(layer, day, WIDTH - x - 15, feet, t)
    flipped = layer.image.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    key = Image.new('RGB', (WIDTH, HEIGHT), '#ff00ff')
    mask = ImageChops.difference(flipped, key).convert('L').point(lambda v: 255 if v else 0)
    art.image.paste(flipped, (0, 0), mask)
    if step:
        art.box(x + 2, feet - 3, 3, 3, '#6a4226')


def reading(art: HoldingCanvas, day: Day, x: int, t: int) -> None:
    """On their tummy, chin in hand, legs kicking behind."""
    top = FLOOR - 18 + (1 if t % 12 < 6 else 0)
    art.box(x + 12, FLOOR - 8, 13, 8, day.tunic)
    art.box(x + 12, FLOOR - 3, 13, 1, day.sash)
    for i, lift in enumerate((wave(t, 6, 3), -wave(t, 6, 3))):
        kx = x + 23 + i * 5
        art.box(kx, FLOOR - 10 - lift, 3, 8 + lift, SKIN)
        art.box(kx, FLOOR - 13 - lift, 4, 4, '#6a4226')
    art.box(x, top + 2, 13, 11, SKIN)
    art.box(x - 1, top, 15, 4, HAIR)
    art.box(x + 11, top + 4, 3, 6, HAIR)
    art.box(x + 5, top - 2, 3, 2, HAIR)
    for ex in (x + 1, x + 6):
        art.box(ex, top + 8, 2, 2, INK)
    art.box(x + 2, top + 11, 3, 1, INK)
    art.box(x + 5, FLOOR - 5, 10, 3, SKIN)
    art.box(x + 4, FLOOR - 7, 3, 4, SKIN)


def flat(art: HoldingCanvas, day: Day, x: int, t: int) -> None:
    """Knocked over backwards, seeing stars."""
    art.box(x + 10, FLOOR - 7, 10, 7, day.tunic)
    art.box(x + 20, FLOOR - 11, 3, 8, SKIN)
    art.box(x + 20, FLOOR - 13, 4, 3, '#6a4226')
    art.box(x, FLOOR - 11, 12, 11, SKIN)
    art.box(x - 2, FLOOR - 13, 14, 4, HAIR)
    art.box(x - 2, FLOOR - 9, 3, 8, HAIR)
    for ex in (x + 3, x + 8):
        art.box(ex - 1, FLOOR - 7, 3, 1, INK)
        art.box(ex, FLOOR - 8, 1, 3, INK)
    art.box(x + 5, FLOOR - 3, 3, 2, INK)
    for k in range(3):
        star(art, x + 6 + wave(t, 6, 8, k / 3), FLOOR - 19 + wave(t, 6, 2, k / 3 + 0.25), '#ffd020')


def book(art: HoldingCanvas, x: int, y: int, t: int = 11) -> None:
    """The magic book lying open."""
    art.box(x, y, 18, 3, '#8a2f22')
    art.box(x + 1, y - 2, 7, 2, '#f8f0d8')
    art.box(x + 10, y - 2, 7, 2, '#f8f0d8')
    if t % 12 < 3:
        art.box(x + 9, y - 5, 5 - t % 12, 3, '#fffaf0')


def bang(art: HoldingCanvas, x: int, y: int, mark: str) -> None:
    """A speech bubble holding a question or an exclamation mark."""
    art.box(x, y, 9, 11, '#ffffff')
    art.box(x + 2, y + 11, 2, 2, '#ffffff')
    if mark == '!':
        art.box(x + 3, y + 2, 3, 5, '#c8302c')
        art.box(x + 3, y + 8, 3, 2, '#c8302c')
    else:
        art.box(x + 2, y + 2, 5, 2, INK)
        art.box(x + 5, y + 4, 2, 2, INK)
        art.box(x + 3, y + 5, 3, 2, INK)
        art.box(x + 3, y + 8, 3, 2, INK)


def cat(art: HoldingCanvas, x: int, y: int, t: int, mood: str = 'calm') -> None:
    """The family cat, standing or sitting with its paws on `y`."""
    fur = '#4a4658' if mood == 'wet' else '#7a7488'
    squash = 2 if mood == 'wet' else 0
    art.box(x, y - 6 + squash, 10, 6 - squash, fur)
    art.box(x + 6, y - 11 + squash, 7, 6, fur)
    art.box(x + 6, y - 13 + squash * 2, 2, 2, fur)
    art.box(x + 11, y - 13 + squash * 2, 2, 2, fur)
    sway = 0 if mood in ('wet', 'fright') else wave(t, 3, 2)
    if mood == 'wet':
        art.box(x - 5, y - 2, 6, 2, fur)
        for k in range(3):
            art.box(x + 1 + k * 4, y - 4 + (t * 2 + k * 3) % 5, 1, 2, '#6fc4ff')
    else:
        art.box(x - 2, y - 13 + sway, 2, 9 - sway, fur)
    eye = '#ffe15a'
    if mood == 'sleep':
        art.box(x + 7, y - 8, 2, 1, INK)
        art.box(x + 10, y - 8, 2, 1, INK)
    else:
        big = 3 if mood == 'fright' else 2
        art.box(x + 7, y - 9 + squash, 2, big, eye)
        art.box(x + 10, y - 9 + squash, 2, big, eye)
        art.dot(x + 8, y - 8 + squash, INK)
        art.dot(x + 11, y - 8 + squash, INK)
    if mood == 'fright':
        for dx in (-1, 2, 5, 14):
            art.box(x + dx, y - 15 + dx % 3, 1, 3, fur)


def bucket(art: HoldingCanvas, x: int, level: int) -> None:
    """The bucket, filled `level` pixels deep."""
    art.box(x, FLOOR - 11, 15, 11, '#8a8f98')
    art.box(x + 2, FLOOR - 9, 11, 9, '#5a5f68')
    art.box(x + 2, FLOOR - level, 11, level, '#4fb0f0')
    art.box(x - 1, FLOOR - 12, 17, 2, '#c4c9d0')
