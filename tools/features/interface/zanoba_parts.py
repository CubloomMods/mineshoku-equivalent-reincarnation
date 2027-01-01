"""The people and things of the workshop: the prince, the apprentice and the statues."""

from tools.features.interface.eris_parts import (
    GROUND,
)
from tools.features.interface.holding_canvas import HoldingCanvas
from tools.features.interface.water_ball_parts import (
    INK,
    SKIN,
    disc,
)

# Moving pictures in one loop, long enough to hold each last joke.
FRAMES = 48
# The prince's hair.
HAIR = '#7a4a2a'
# The school's blue robe, light and shaded.
ROBE, ROBE_D = '#3a4a8a', '#26325e'
# Wet clay, light and dark.
CLAY, CLAY_D = '#c07a48', '#8a522c'
# Carved stone, light and shaded.
STONE, STONE_D = '#e0dcd0', '#b8b2a4'


def head(art: HoldingCanvas, x: int, top: int, face: str) -> None:
    """The prince's head: bowl of brown hair and round glasses."""
    art.box(x + 2, top + 3, 13, 11, SKIN)
    art.box(x + 1, top, 15, 5, HAIR)
    art.box(x + 1, top + 4, 3, 6, HAIR)
    art.box(x + 13, top + 4, 3, 6, HAIR)
    for ex in (x + 3, x + 9):
        art.box(ex, top + 6, 5, 5, INK)
        art.box(ex + 1, top + 7, 3, 3, '#ffffff' if face == 'shine' else '#bfe4fa')
        if face not in ('shine', 'joy'):
            art.dot(ex + 2, top + 8, INK)
        if face == 'joy':
            art.box(ex + 1, top + 8, 3, 1, INK)
    art.box(x + 8, top + 8, 1, 1, INK)
    if face in ('joy', 'shock', 'shine'):
        art.box(x + 6, top + 12, 5, 2, '#5a1a24')
    else:
        art.box(x + 6, top + 12, 5, 1, INK)


def zanoba(art: HoldingCanvas, x: int, feet: int, t: int, face: str = 'calm', arms: str = 'down') -> None:
    """Tall and thin, in the school's blue. 36 tall."""
    top = feet - 36
    for lx in (x + 4, x + 10):
        art.box(lx, feet - 11, 3, 11, '#2a2430')
    art.box(x + 2, top + 14, 13, 13, ROBE)
    art.box(x + 8, top + 14, 1, 13, '#c8a050')
    head(art, x, top, face)
    if arms == 'out':
        art.box(x - 7, top + 17, 10, 3, SKIN)
    elif arms == 'wide':
        art.box(x - 7, top + 13, 9, 3, SKIN)
        art.box(x + 15, top + 13, 9, 3, SKIN)
    else:
        art.box(x, top + 15, 3, 11, ROBE_D)
        art.box(x + 14, top + 15, 3, 11, ROBE_D)


def kneeling(art: HoldingCanvas, x: int, t: int, face: str, face_left: bool = True) -> None:
    """On his knees, hands together."""
    art.box(x + 2, GROUND - 5, 18, 5, '#2a2430')
    art.box(x + 2, GROUND - 15, 13, 11, ROBE)
    head(art, x, GROUND - 28, face)
    art.box(x - 3 if face_left else x + 13, GROUND - 13, 7, 4, SKIN)


def bowing_down(art: HoldingCanvas, x: int, t: int) -> None:
    """On his knees, throwing his arms up and then his forehead to the floor."""
    down = t % 10 >= 5
    art.box(x + 2, GROUND - 5, 20, 5, '#2a2430')
    if down:
        art.box(x + 2, GROUND - 12, 17, 9, ROBE)
        head(art, x - 9, GROUND - 14, 'joy')
        art.box(x - 16, GROUND - 3, 12, 3, SKIN)
    else:
        art.box(x + 2, GROUND - 16, 13, 12, ROBE)
        head(art, x, GROUND - 30, 'shine')
        for ax in (x - 3, x + 15):
            art.box(ax, GROUND - 34, 3, 18, SKIN)


def figurine(art: HoldingCanvas, x: int, feet: int) -> None:
    """A little witch in a wide hat, on a round base. 16 tall."""
    art.box(x - 5, feet - 2, 11, 2, '#6a4226')
    art.box(x - 3, feet - 8, 7, 6, '#f0f0f8')
    art.box(x - 2, feet - 12, 5, 4, SKIN)
    art.box(x - 3, feet - 11, 1, 5, '#4a78d8')
    art.box(x + 3, feet - 11, 1, 5, '#4a78d8')
    art.box(x - 5, feet - 13, 11, 2, '#2a2430')
    art.box(x - 2, feet - 16, 5, 3, '#2a2430')
    art.dot(x - 1, feet - 10, INK)
    art.dot(x + 1, feet - 10, INK)


def bench(art: HoldingCanvas, x: int, w: int) -> None:
    """A work table on two legs."""
    art.box(x, GROUND - 12, w, 4, '#8a5a34')
    for lx in (x + 2, x + w - 5):
        art.box(lx, GROUND - 8, 3, 8, '#5a3418')


def julie(art: HoldingCanvas, x: int, feet: int, face: str = 'calm') -> None:
    """The little apprentice: orange braids and a green smock."""
    art.box(x + 2, feet - 8, 10, 8, '#5a8a4a')
    art.box(x + 1, feet - 18, 12, 10, SKIN)
    art.box(x, feet - 20, 14, 4, '#e08030')
    for bx in (x - 2, x + 13):
        art.box(bx, feet - 16, 3, 10, '#e08030')
    for ex in (x + 3, x + 8):
        if face == 'happy':
            art.box(ex, feet - 14, 3, 1, INK)
        else:
            art.box(ex, feet - 14, 2, 2, INK)
    art.box(x + 5, feet - 11, 4, 2 if face == 'happy' else 1, '#5a1a24')


def statue(art: HoldingCanvas, x: int, headless: bool) -> None:
    """A tall invented statue of a witch with a staff."""
    art.box(x - 12, GROUND - 5, 25, 5, '#6a4226')
    art.box(x - 7, GROUND - 22, 15, 17, STONE)
    art.box(x - 9, GROUND - 12, 19, 7, STONE)
    art.box(x - 13, GROUND - 32, 2, 27, STONE_D)
    disc(art, x - 12, GROUND - 33, 2, '#8fd0ff')
    art.box(x - 11, GROUND - 19, 5, 3, STONE_D)
    if not headless:
        witch_head(art, x, GROUND - 22)


def witch_head(art: HoldingCanvas, x: int, neck: int) -> None:
    """The statue's head and wide hat, whether or not it is still on."""
    art.box(x - 5, neck - 9, 11, 9, STONE)
    art.box(x - 6, neck - 8, 2, 11, STONE_D)
    art.box(x + 5, neck - 8, 2, 11, STONE_D)
    art.box(x - 9, neck - 11, 19, 3, STONE_D)
    art.box(x - 4, neck - 16, 9, 5, STONE_D)
    art.dot(x - 2, neck - 5, INK)
    art.dot(x + 2, neck - 5, INK)
    art.box(x - 1, neck - 2, 3, 1, INK)
