"""The people and things of Roxy's lessons: the front yard, the tutor, and what the spells hit."""

from tools.features.interface.holding_canvas import HEIGHT, WIDTH, HoldingCanvas
from tools.features.interface.water_ball_parts import (
    INK,
    SKIN,
    disc,
    star,
)

# The ground everyone stands on.
GROUND = 46
# The tutor's blue hair, light and shaded.
BLUE, BLUE_D = '#4f8ae0', '#2f5aa8'
# The lawn by day and its shaded hills.
GRASS = ('#72ae4c', '#568a36')


def mix(one: str, two: str, k: float) -> str:
    """A colour part of the way from one to another."""
    return '#' + ''.join(
        f'{round(int(one[i : i + 2], 16) * (1 - k) + int(two[i : i + 2], 16) * k):02x}' for i in (1, 3, 5)
    )


def step(t: int, start: int, end: int, a: int, b: int) -> int:
    """Glides from `a` to `b` between two frames."""
    k = min(max((t - start) / (end - start), 0), 1)
    return round(a + (b - a) * k)


def yard(art: HoldingCanvas, sky: str, grass: tuple[str, str], sun: tuple[int, int, str] | None = None) -> None:
    """The front of the house, with last holding's hole boarded up."""
    art.box(0, 0, WIDTH, HEIGHT, sky)
    if sun:
        disc(art, sun[0], sun[1], 4, sun[2])
    disc(art, 80, 66, 30, grass[1])
    disc(art, 136, 68, 30, grass[1])
    art.box(0, GROUND - 2, WIDTH, HEIGHT - GROUND + 2, grass[0])
    art.box(0, 12, 30, GROUND - 14, '#e6d3a8')
    for x in (0, 28):
        art.box(x, 12, 2, GROUND - 14, '#7a5030')
    for i in range(9):
        art.box(0, 3 + i, 14 + i * 2 + 4, 1, '#8a3a26' if i % 2 else '#a84a30')
    # Somebody's water ball went through here.
    for i in range(3):
        art.box(15 + i % 2, 15 + i * 3, 11, 2, '#a9773f')
        art.dot(16 + i % 2, 15 + i * 3, INK)
    art.box(6, 27, 14, GROUND - 29, '#96673a')
    art.box(17, 35, 2, 2, '#ffe15a')


def board(art: HoldingCanvas, x: int, lesson: int) -> None:
    """A chalkboard on an easel: the sign that school is in."""
    for lx in (x + 2, x + 17):
        art.box(lx, 36, 2, GROUND - 36, '#7a5030')
    art.box(x, 20, 21, 17, '#96673a')
    art.box(x + 2, 22, 17, 13, '#2f5a48')
    if lesson == 1:
        # A drop, and an arrow showing where to throw it.
        art.pen.polygon([(x + 5, 24), (x + 3, 30), (x + 7, 30)], fill='#e8f8ff')
        disc(art, x + 5, 30, 2, '#e8f8ff')
        art.box(x + 9, 28, 6, 1, '#ffffff')
        art.pen.polygon([(x + 14, 25), (x + 17, 28), (x + 14, 31)], fill='#ffffff')
    else:
        disc(art, x + 10, 28, 5, '#e8f8ff')
        disc(art, x + 10, 28, 4, '#2f5a48')
        art.box(x + 8, 33, 5, 1, '#ffffff')


def speech(art: HoldingCanvas, x: int, y: int, t: int, words: bool = True) -> None:
    """A long chant, written out line by line; without words, just dots."""
    art.box(x, y, 23, 12, '#ffffff')
    art.box(x + 14, y + 12, 3, 2, '#ffffff')
    if words:
        for row in range(3):
            length = min(max(t * 4 - row * 10, 0), 19)
            for i in range(0, length, 4):
                art.box(x + 2 + i, y + 2 + row * 3 + i % 8 // 4, 3, 1, INK)
    else:
        for i in range(3):
            art.box(x + 5 + i * 5, y + 6, 3, 3, INK)


def hat(art: HoldingCanvas, x: int, y: int) -> None:
    """The tutor's wide pointed hat."""
    art.box(x, y + 6, 19, 2, '#2e2a3e')
    for i, w in enumerate((3, 5, 7, 9, 11, 11)):
        art.box(x + 9 - w // 2 + (2 if i == 0 else 0), y + i, w, 1, '#3d3852')
    art.box(x + 4, y + 5, 11, 1, '#e8c860')


def roxy(
    art: HoldingCanvas,
    x: int,
    feet: int,
    t: int,
    face: str = 'calm',
    arm: str = 'staff',
    hatless: bool = False,
    wet: bool = False,
) -> None:
    """The young tutor: blue braids, a wide hat, a long staff. 30 tall."""
    top = feet - 30
    for bx in (x + 2, x + 15):
        for i in range(6):
            art.box(bx - (i % 2), top + 11 + i * 2, 3, 2, BLUE if i % 2 else BLUE_D)
    art.box(x + 5, feet - 3, 3, 3, '#5a3a22')
    art.box(x + 11, feet - 3, 3, 3, '#5a3a22')
    art.box(x + 4, feet - 13, 11, 11, '#6a6478')
    art.box(x + 9, feet - 13, 1, 11, '#f0e6cc')
    art.box(x + 4, top + 8, 11, 9, SKIN)
    art.box(x + 3, top + 8, 13, 3, BLUE)
    if wet:
        for bx in (x + 4, x + 8, x + 13):
            art.box(bx, top + 10, 2, 5, BLUE_D)
    eyes = 4 if face == 'shock' else 2
    for ex in (x + 6, x + 11):
        if face == 'shut':
            art.box(ex - 1, top + 13, 3, 1, INK)
        else:
            art.box(ex, top + 12, 2, eyes - (1 if t % 18 == 17 else 0), INK)
    if face == 'shock':
        art.box(x + 7, top + 16, 5, 3, '#5a1a24')
    else:
        art.box(x + 8, top + 16, 3, 1, INK)
    if not hatless:
        hat(art, x, top + 2)
    if arm == 'staff':
        art.box(x + 18, feet - 28, 2, 28, '#7a5030')
        disc(art, x + 19, feet - 29, 2, '#6fd8ff')
        art.box(x + 14, feet - 11, 5, 3, SKIN)
    elif arm == 'raise':
        art.box(x + 18, feet - 40, 2, 28, '#7a5030')
        disc(art, x + 19, feet - 40, 3, '#6fd8ff' if t % 4 < 2 else '#ffffff')
        art.box(x + 14, feet - 16, 5, 3, SKIN)


def grown_up(art: HoldingCanvas, x: int, feet: int, hair: str, cloth: str, long_hair: bool, mouth: int = 1) -> None:
    """A parent, standing on `feet`."""
    top = feet - 30
    art.box(x + 3, feet - 3, 3, 3, '#5a3a22')
    art.box(x + 9, feet - 3, 3, 3, '#5a3a22')
    art.box(x + 2, feet - 16, 11, 14, cloth)
    art.box(x + 2, top + 3, 11, 11, SKIN)
    art.box(x + 1, top, 13, 4, hair)
    if long_hair:
        art.box(x, top + 2, 3, 18, hair)
        art.box(x + 12, top + 2, 3, 18, hair)
    for ex in (x + 4, x + 9):
        art.box(ex, top + 7, 2, 2, INK)
    art.box(x + 6, top + 11, 3, mouth, '#5a1a24')


def tree(art: HoldingCanvas, fallen: int, heal: bool, t: int) -> None:
    """The mother's favourite tree, whole, falling or being healed."""
    art.box(124, 26, 6, GROUND - 26, '#6a4226')
    if fallen <= 0:
        for x, y, r in ((127, 18, 11), (119, 24, 7), (136, 24, 7)):
            disc(art, x, y, r, '#3f9646')
        for x, y in ((122, 16), (132, 22), (128, 10)):
            art.box(x, y, 2, 2, '#e8506a')
    else:
        drop = min(fallen * 5, 20)
        for x, y, r in ((137, 18, 10), (129, 22, 7), (145, 24, 6)):
            disc(art, x + min(fallen, 4), y + drop, r, '#3f9646')
        art.box(124, 24, 2, 3, '#e0b878')
        art.box(128, 25, 2, 2, '#e0b878')
    if heal:
        for k in range(6):
            star(art, 112 + (k * 11 + t * 3) % 34, 8 + (k * 7 + t * 2) % 30, '#8cff8c')


def horse(art: HoldingCanvas, x: int, t: int, state: str = 'calm') -> None:
    """The father's horse, facing left."""
    coat = '#3a3438' if state == 'zapped' else '#b07040'
    mane = '#1a1418' if state == 'zapped' else '#5a3418'
    for lx in (x + 7, x + 11, x + 23, x + 27):
        art.box(lx, GROUND - 9, 3, 9, coat)
        art.box(lx, GROUND - 2, 3, 2, '#2a2020')
    art.box(x + 6, GROUND - 18, 25, 10, coat)
    art.box(x + 31, GROUND - 17, 3, 11, mane)
    art.box(x + 5, GROUND - 25, 7, 11, coat)
    art.box(x - 2, GROUND - 28, 11, 8, coat)
    art.box(x + 5, GROUND - 31, 2, 4, coat)
    art.box(x + 9, GROUND - 26, 4, 10, mane)
    if state == 'zapped':
        art.box(x + 1, GROUND - 27, 4, 4, '#ffffff')
        art.dot(x + 2, GROUND - 25, INK)
        for i in range(9):
            art.box(x + 6 + i * 3, GROUND - 22 - (i + t) % 3, 1, 4, mane)
        for k in range(3):
            rise = (t * 2 + k * 8) % 20
            disc(art, x + 12 + k * 8, GROUND - 22 - rise, 2 + rise // 8, '#a8a4ae')
    else:
        art.box(x + 1, GROUND - 26, 2, 2 if state == 'calm' else 1, INK)
        if state == 'cross':
            art.box(x, GROUND - 28, 4, 1, INK)


def ball(art: HoldingCanvas, x: int, y: int, r: int) -> None:
    """A steady ball of water."""
    disc(art, x, y, r, '#2f7fd0')
    if r > 1:
        disc(art, x, y, r - 1, '#4fb0f0')
    if r > 3:
        art.box(x - r // 2, y - r // 2, 2, 2, '#e8f8ff')


def bolt(art: HoldingCanvas, x: int) -> None:
    """One forked line of lightning, far off."""
    points = [(x, 8), (x - 4, 17), (x + 1, 19), (x - 5, 33)]
    art.pen.line(points, fill='#ffe14a', width=2)


def jet(art: HoldingCanvas, x0: int, x1: int, t: int) -> None:
    """The water cannon: a thick, fast stream."""
    for x in range(x0, x1):
        wob = (x // 3 + t) % 2
        art.box(x, 29 - wob, 1, 9 + wob * 2, '#2f7fd0')
        art.box(x, 31 - wob, 1, 5, '#4fb0f0')
        if (x - t * 4) % 9 < 5:
            art.box(x, 32, 1, 2, '#e8f8ff')
    disc(art, x1, 33, 6 + t % 2, '#8cd0ff')


def icicle(art: HoldingCanvas, x: int, top: int, size: int) -> None:
    """A shard of ice, `size` pixels tall."""
    half = max(size // 4, 1)
    tip, base = top + size, top
    art.pen.polygon([(x - half, base), (x + half, base), (x, tip)], fill='#bfeaff', outline='#5fb4e8')
    art.box(x - half // 2, min(base, tip) + size // 3, 1, size // 3, '#ffffff')
