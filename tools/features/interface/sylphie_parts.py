"""The people and things of Sylphie's tree: the friend, the bullies, their mud and the big tree."""

from tools.features.interface.holding_canvas import HEIGHT, WIDTH, HoldingCanvas
from tools.features.interface.water_ball_parts import (
    INK,
    SKIN,
    disc,
    wave,
)

# Moving pictures in one loop: longer than the others, so the last joke is held.
FRAMES = 48
# The ground everyone stands on.
GROUND = 46
# Sylphie's hair, light and shaded.
GREEN, GREEN_D = '#5fd08a', '#2f9a62'
# The two hats, crown and brim.
BLUE_CAP, RED_CAP = ('#3a6ac8', '#24407a'), ('#d8b030', '#8a6a18')
# Mud, light and dark.
MUD, MUD_D = '#7a5230', '#533620'


def field(art: HoldingCanvas, sky: str, grass: str, hill: str) -> None:
    """The sky, two hills and the ground of one day."""
    art.box(0, 0, WIDTH, HEIGHT, sky)
    disc(art, 64, 66, 30, hill)
    disc(art, 138, 68, 30, hill)
    art.box(0, GROUND - 2, WIDTH, HEIGHT - GROUND + 2, grass)


def tree(art: HoldingCanvas, leaves: str, shade: str, t: int, sway: int = 0) -> None:
    """The big tree, on the left."""
    art.box(6, 18, 9, GROUND - 18, '#6a4226')
    art.box(15, 30, 8, 3, '#6a4226')
    for x, y, r in ((2, 14, 11), (24, 13, 9), (13, 8, 12)):
        disc(art, x + sway, y, r, shade)
        disc(art, x + sway - 1, y - 2, r - 2, leaves)


def sylphie(
    art: HoldingCanvas,
    x: int,
    feet: int,
    t: int,
    face: str = 'calm',
    arms: str = 'down',
    crouch: bool = False,
    muddy: bool = False,
) -> None:
    """Green hair, long ears, a size smaller than her friend."""
    top = feet - (17 if crouch else 23)
    for lx in (x + 4, x + 9):
        art.box(lx, feet - 3, 3, 3, '#5a3a22')
    art.box(x + 3, top + 12, 10, feet - top - 15, '#d8c48a')
    art.box(x + 3, feet - 6, 10, 2, '#8a6a3a')
    art.box(x + 2, top + 3, 12, 10, SKIN)
    art.box(x + 2, top, 12, 5, GREEN)
    art.box(x + 1, top + 3, 3, 8, GREEN_D)
    art.box(x + 12, top + 3, 3, 8, GREEN_D)
    # The long ears of her grandmother's people.
    art.box(x - 2, top + 6, 3, 2, SKIN)
    art.box(x + 15, top + 6, 3, 2, SKIN)
    for ex in (x + 5, x + 9):
        if face in ('shut', 'happy'):
            art.box(ex, top + 7, 3, 1, INK)
        else:
            art.box(ex, top + 6, 2, 4 if face == 'shock' else 2, INK)
    if face == 'happy':
        art.box(x + 6, top + 10, 5, 2, '#5a1a24')
    elif face == 'shock':
        art.box(x + 7, top + 10, 3, 3, '#5a1a24')
    else:
        art.box(x + 7, top + 10, 3, 1, INK)
    if arms == 'up':
        for ax in (x - 1, x + 14):
            art.box(ax, top + 6, 3, 9, SKIN)
    elif arms == 'guard':
        art.box(x, top + 11, 16, 3, SKIN)
    elif arms == 'point':
        art.box(x + 13, top + 14, 7, 3, SKIN)
    else:
        art.box(x + 1, top + 13, 2, 5, SKIN)
        art.box(x + 13, top + 13, 2, 5, SKIN)
    if muddy:
        for dx, dy in ((3, 4), (10, 9), (5, 14), (11, 1)):
            art.box(x + dx, top + dy, 3, 2, MUD)


def bully(
    art: HoldingCanvas,
    x: int,
    feet: int,
    t: int,
    hair: str,
    shirt: str,
    arm: str = 'down',
    face: str = 'mean',
    muddy: bool = False,
    hat_on: tuple[str, str] | None = None,
) -> None:
    """A village boy, standing on `feet`, in his hat if he has one."""
    top = feet - 24
    for lx in (x + 3, x + 9):
        art.box(lx, feet - 4, 3, 4, '#4a3020')
    art.box(x + 2, top + 12, 12, 9, shirt)
    art.box(x + 2, top + 2, 12, 11, SKIN)
    art.box(x + 1, top, 14, 4, hair)
    for ex in (x + 4, x + 9):
        if face == 'mean':
            art.box(ex - 1, top + 5, 4, 1, INK)
        art.box(ex, top + 6, 2, 4 if face == 'shock' else 2, INK)
    art.box(x + 5, top + 10, 5, 3 if face == 'shock' else 1, '#5a1a24')
    if arm == 'up':
        art.box(x - 1, top + 2, 3, 11, SKIN)
    elif arm == 'out':
        art.box(x - 5, top + 13, 8, 3, SKIN)
    else:
        art.box(x, top + 13, 2, 6, SKIN)
    if muddy:
        art.box(x + 1, top, 14, 5, MUD)
        art.box(x + 3, top + 5, 6, 3, MUD_D)
        art.box(x + 8, top + 9, 6, 6, MUD)
        art.box(x + 2, top + 15, 8, 4, MUD_D)
        for i in range(3):
            art.box(x + 3 + i * 4, top + 8 + (t * 2 + i * 5) % 12, 1, 3, MUD)
    if hat_on:
        cap(art, x + 1, top - 3, hat_on)


def cap(art: HoldingCanvas, x: int, y: int, colors: tuple[str, str]) -> None:
    """A bully's hat, crown and brim."""
    art.box(x + 2, y, 10, 4, colors[0])
    art.box(x - 1, y + 3, 16, 2, colors[1])


def clod(art: HoldingCanvas, x: int, y: int, r: int) -> None:
    """A ball of mud."""
    disc(art, x, y, r, MUD_D)
    disc(art, x, y - 1, max(r - 1, 0), MUD)
    if r > 5:
        for i in range(6):
            art.box(x - r // 2 + (i * 5) % r, y - r // 2 + (i * 7) % r, 2, 2, MUD_D)


def arc(t: int, start: int, end: int, p0: tuple[int, int], p1: tuple[int, int], height: int) -> tuple[int, int]:
    """Where a thrown thing is between two frames, on its way from `p0` to `p1`."""
    u = min(max((t - start) / (end - start), 0), 1)
    return (round(p0[0] + (p1[0] - p0[0]) * u), round(p0[1] + (p1[1] - p0[1]) * u - height * 4 * u * (1 - u)))


def chant(art: HoldingCanvas, t: int) -> None:
    """A speech bubble filling with the whole incantation."""
    art.box(112, 2, 38, 27, '#ffffff')
    art.box(108, 24, 5, 3, '#ffffff')
    for row in range(6):
        length = min(max(t * 9 - row * 30, 0), 32)
        for i in range(0, length, 5):
            art.box(115 + i, 5 + row * 4 + (i + row) % 2, 3, 1, INK)


def zed(art: HoldingCanvas, x: int, y: int, size: int) -> None:
    """One Z of a sleeper."""
    art.box(x, y, size, 1, '#ffffff')
    for i in range(size - 2):
        art.box(x + size - 2 - i, y + 1 + i, 1, 1, '#ffffff')
    art.box(x, y + size - 1, size, 1, '#ffffff')


def apple(art: HoldingCanvas, x: int, y: int) -> None:
    """A red apple with its stalk."""
    disc(art, x, y, 3, '#d83a3a')
    art.box(x, y - 5, 1, 2, '#5a3a22')
    art.dot(x - 1, y - 1, '#ff9a8a')


def gust(art: HoldingCanvas, x0: int, y: int, t: int) -> None:
    """A curl of wind."""
    for i in range(0, 26, 2):
        x = x0 + i + (t * 5) % 10
        art.box(x, y + wave(i, 2, 2), 3, 1, '#ffffff')
    disc(art, x0 + 28 + (t * 5) % 10, y - 2, 2, '#ffffff')
