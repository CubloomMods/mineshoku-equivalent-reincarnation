"""The figurine workshop: worship, clay, an apprentice and one hug too strong."""

from tools.features.interface.day import MORNING, NIGHT, NOON, SUNSET
from tools.features.interface.eris_parts import (
    GROUND,
)
from tools.features.interface.holding_canvas import HEIGHT, WIDTH, HoldingCanvas
from tools.features.interface.roxy_lessons_parts import (
    step,
)
from tools.features.interface.water_ball_parts import (
    INK,
    SKIN,
    bang,
    child,
    disc,
    star,
    wave,
)
from tools.features.interface.zanoba_parts import (
    CLAY,
    CLAY_D,
    bench,
    bowing_down,
    figurine,
    julie,
    kneeling,
    statue,
    witch_head,
    zanoba,
)


def courtyard(art: HoldingCanvas, t: int) -> None:
    """Level 1: one look at a figurine, and a prince is on the floor."""
    art.box(0, 0, WIDTH, HEIGHT, '#bfe4fa')
    art.box(0, 10, WIDTH, 36, '#cfc2a8')
    for x in range(6, WIDTH, 30):
        art.box(x, 22, 18, 24, '#8a7c68')
        disc(art, x + 9, 22, 9, '#8a7c68')
    art.box(0, 10, WIDTH, 3, '#96604a')
    art.box(0, GROUND, WIDTH, HEIGHT - GROUND, '#9a9284')
    child(art, MORNING, 38, GROUND, t, 'front', 'happy' if t < 14 else 'calm' if t < 24 else 'shock')
    if t >= 8:
        art.box(55, GROUND - 13, 8, 3, SKIN)
        figurine(art, 66, GROUND - 11)
    walk = step(t, 0, 10, 40, 0)
    if t < 22:
        jolt = 3 if 14 <= t < 17 else 0
        zanoba(art, 100 + walk, GROUND - jolt, t, 'shine' if t >= 14 else 'calm', 'down' if t < 17 else 'wide')
        if 14 <= t < 22:
            bang(art, 119, 4, '!')
    else:
        bowing_down(art, 92, t)
        if t % 10 >= 5:
            for dx in (-12, -6, 18):
                art.box(92 + dx, GROUND + 2, 4, 2, '#e8e0d0')
    if t >= 30:
        art.box(52 + t % 2, 24 + t % 8, 2, 3, '#4fb0f0')


def clay_lesson(art: HoldingCanvas, t: int) -> None:
    """Level 2: his first figurine, and his own great strength."""
    art.box(0, 0, WIDTH, HEIGHT, '#c08a62')
    art.box(0, GROUND, WIDTH, HEIGHT - GROUND, '#6a4630')
    art.box(110, 5, 30, 20, '#6a4226')
    art.box(112, 7, 26, 16, '#f0a060')
    art.box(124, 7, 2, 16, '#6a4226')
    squeeze = t >= 18
    hit = t >= 25
    child(art, SUNSET, 20, GROUND, t, 'front', 'happy' if t < 20 else 'shock' if t < 32 else 'calm')
    zanoba(art, 82, GROUND, t, 'shock' if t >= 20 else 'calm', 'down' if t >= 32 else 'out')
    bench(art, 54, 36)
    if not squeeze:
        # A careful little shape, taking form.
        h = 6 + step(t, 0, 16, 0, 8)
        art.box(68, GROUND - 12 - h, 9, h, CLAY)
        if t >= 10:
            disc(art, 72, GROUND - 14 - h, 4, CLAY)
        art.box(75 + wave(t, 4, 1), GROUND - 20, 6, 4, SKIN)
    else:
        art.box(63, GROUND - 15, 20, 3, CLAY_D)
    if 18 <= t < 24:
        # A fist closing, and clay going everywhere.
        k = t - 18
        art.box(67, GROUND - 24, 13, 11, SKIN)
        for i in range(3):
            art.box(67, GROUND - 21 + i * 3, 13, 1, INK)
        for i, (dx, dy) in enumerate(((-4, -3), (-2, -4), (0, -5), (2, -4), (3, -2), (-3, 1))):
            disc(art, 73 + dx * (k + 2), GROUND - 22 + dy * (k + 1) // 1 + k * k // 3, 3, CLAY if i % 2 else CLAY_D)
        bang(art, 98, 4, '!')
    if 22 <= t < 25:
        for i in range(3):
            disc(art, step(t, 22, 25, 56, 30) + i * 6, 24 + i * 4, 2, CLAY)
    if hit:
        # Small blobs, and his face still showing between them.
        slide = step(t, 30, 46, 0, 4)
        for dx, dy, r in ((22, 24, 2), (33, 30, 3), (28, 37, 2), (21, 34, 2), (35, 22, 2)):
            disc(art, dx, dy + slide, r, CLAY)


def apprentice(art: HoldingCanvas, t: int) -> None:
    """Level 3: the apprentice manages it, and the prince floods the room."""
    art.box(0, 0, WIDTH, HEIGHT, '#d8c09a')
    art.box(0, GROUND, WIDTH, HEIGHT - GROUND, '#7a5a40')
    art.box(8, 5, 30, 20, '#6a4226')
    art.box(10, 7, 26, 16, '#bfe4fa')
    disc(art, 30, 12, 3, '#ffe070')
    child(art, NOON, 10, GROUND, t, 'front', 'happy' if t >= 22 else 'calm')
    casting = 3 <= t < 24
    lifted = t >= 31
    if not lifted:
        x = 44 if t < 28 else step(t, 28, 31, 44, 94)
        julie(art, x, GROUND, 'happy' if t >= 22 else 'calm')
        if casting:
            shake = t % 2
            for ay in (GROUND - 16, GROUND - 9):
                art.box(56 + shake, ay, 9, 3, SKIN)
    bench(art, 60, 28)
    grown = step(t, 4, 22, 0, 16)
    if grown >= 16:
        figurine(art, 72, GROUND - 12)
    else:
        disc(art, 72, GROUND - 13, 3, CLAY_D)
        art.box(70, GROUND - 13 - grown, 5, grown, CLAY)
    if 4 <= t < 24:
        for i in range(5):
            star(art, 72 + wave(t, 5, 10, i / 5), GROUND - 22 + wave(t, 5, 7, i / 5 + 0.25), '#fff4a0')
    if not lifted:
        zanoba(art, 104, GROUND, t, 'calm' if t < 22 else 'shine' if t < 28 else 'joy', 'down' if t < 24 else 'out')
        if 22 <= t < 28:
            bang(art, 123, 4, '!')
    else:
        toss = (0, 2, 4, 5, 4, 2)[t % 6]
        zanoba(art, 110, GROUND, t, 'joy', 'wide')
        # Held out at arm's length, and tossed.
        julie(art, 90, 30 - toss, 'happy')
        for ay in (24 - toss, 27 - toss):
            art.box(103, ay, 12, 3, SKIN)
        for i in range(4):
            star(art, 84 + i * 10, 6 + wave(t, 6, 3, i / 4), '#ffffff')


def masterpiece(art: HoldingCanvas, t: int) -> None:
    """Level 4: the great work, and one hug too strong."""
    art.box(0, 0, WIDTH, HEIGHT, '#3a3050')
    art.box(0, GROUND, WIDTH, HEIGHT - GROUND, '#3a2a30')
    for x in (4, 128):
        for y in (14, 28):
            art.box(x, y, 22, 2, '#6a4226')
            for i in range(3):
                art.box(x + 2 + i * 7, y - 7, 4, 7, ('#c07a48', '#e0dcd0', '#7aa0d8')[i])
    for x in (36, 116):
        art.box(x, 14, 2, 7, '#f8f0d8')
        art.box(x, 10 + t % 4 // 2, 2, 4, '#ffb030')
    broken = t >= 24
    unveiled = t >= 10
    x = 72
    child(art, NIGHT, 18, GROUND, t, 'front', 'happy' if t < 24 else 'calm')
    statue(art, x, broken)
    if not unveiled:
        art.box(x - 15, GROUND - 40, 31, 35, '#a83a3a')
        for fx in range(x - 11, x + 14, 8):
            art.box(fx, GROUND - 38, 2, 33, '#8a2a2a')
    elif t < 14:
        art.box(x - 15, GROUND - 40 + step(t, 10, 13, 0, 32), 31, 4, '#a83a3a')
    run = step(t, 16, 22, 112, 80)
    if t < 30:
        zanoba(
            art,
            run,
            GROUND,
            t,
            'joy' if 18 <= t < 24 else 'shock' if broken else 'shine' if unveiled else 'calm',
            'out' if 20 <= t < 28 else 'wide' if 14 <= t < 20 else 'down',
        )
    else:
        kneeling(art, 84, t, 'shock')
        # His soul leaves quietly.
        k = step(t, 32, 47, 0, 10)
        sx, sy = 103 + wave(t, 8, 2), 19 - k
        for i in range(8):
            art.box(sx - 2 + wave(t + i, 6, 2), sy + 5 + i * 2, 5 - i // 2, 2, '#c8e0ff')
        disc(art, sx, sy, 6, '#e8f4ff')
        for ex in (sx - 3, sx + 1):
            art.box(ex, sy - 2, 2, 2, INK)
        art.box(sx - 1, sy + 2, 3, 3, INK)
    if broken:
        if t < 31:
            flight = (t - 24) / 7
            hx = round(x + (44 - x) * flight)
            neck = round(GROUND - 22 + 14 * flight - 20 * flight * (1 - flight))
        else:
            hx, neck = 44, GROUND - 8
        witch_head(art, hx, neck)
        if t >= 31:
            # Held safely in both hands.
            art.box(34, GROUND - 9, 7, 4, SKIN)
            art.box(48, GROUND - 7, 4, 3, SKIN)
    if 24 <= t < 30:
        bang(art, 104, 4, '!')


# One visit to the workshop for each stage of the holding.
LEVELS = (courtyard, clay_lesson, apprentice, masterpiece)


def zanoba_story(art: HoldingCanvas, stage: int, frame: int) -> None:
    """One moving picture of the stage."""
    LEVELS[stage](art, frame)
