"""Roxy's lessons: a water ball, a water cannon, ice and a storm, each with its own weather."""

from tools.features.interface.day import MORNING, NOON, SUNSET
from tools.features.interface.holding_canvas import HEIGHT, WIDTH, HoldingCanvas
from tools.features.interface.roxy_lessons_parts import (
    GRASS,
    GROUND,
    board,
    bolt,
    grown_up,
    hat,
    horse,
    icicle,
    jet,
    mix,
    roxy,
    speech,
    step,
    tree,
    yard,
)
from tools.features.interface.water_ball_parts import (
    SKIN,
    bang,
    book,
    cat,
    child,
    disc,
    splash,
    star,
    water,
    wave,
)


def demonstration(art: HoldingCanvas, t: int) -> None:
    """Lesson one: the chant, the spell, the mother's tree."""
    yard(art, MORNING.sky, GRASS, (142, 6, '#ffe15a'))
    healing = 20 <= t < 28
    fallen = 0 if t < 12 or t >= 27 else min(t - 11, 4)
    tree(art, fallen, healing, t)
    board(art, 32, 1)
    child(art, MORNING, 53, GROUND, t, 'front', 'shock' if 12 <= t < 28 else 'happy')
    sorry = t >= 28
    dip = 3 if sorry and t % 6 < 3 else 0
    roxy(
        art,
        72,
        GROUND + dip,
        t,
        'shut' if t < 9 or sorry else 'shock' if t >= 12 else 'calm',
        'raise' if t < 12 else 'staff',
    )
    if t < 9:
        speech(art, 60, 1, t)
        water(art, 97, 12, 1 + t * 2 // 3, t)
    elif t < 12:
        water(art, 97 + (t - 8) * 10, 12 + (t - 8) * 3, 7, t)
    elif t < 15:
        splash(art, 127, 22, t - 10)
    if sorry:
        art.box(91, 20 + t % 6, 2, 3, '#8cd0ff')
    if t >= 15:
        # The mother mends it herself.
        art.box(6, 27, 14, GROUND - 29, '#3a2418')
        grown_up(art, 5, GROUND - (healing and t % 4 < 2), '#e8c860', '#a83a5a', True, 3 if t < 20 else 1)
        if t < 20:
            bang(art, 21, 2, '!')
        elif healing:
            for i in range(4):
                star(art, 22 + ((t - 19) * 11 + i * 17) % 90, 10 + i * 3, '#8cff8c')


def cannon(art: HoldingCanvas, t: int) -> None:
    """Lesson two: no chant, and a water cannon takes the board away."""
    yard(art, NOON.sky, GRASS, (142, 6, '#ffe15a'))
    hit = t >= 14
    if not hit:
        board(art, 72, 2)
    else:
        # The easel's legs stay behind.
        for x in (74, 89):
            art.box(x, 36, 2, GROUND - 36, '#7a5030')
    firing = 9 <= t < 19
    recoil = step(t, 9, 13, 0, 6) if t < 19 else step(t, 19, 23, 6, 0)
    child(art, NOON, 40 - recoil, GROUND, t, 'up' if 6 <= t < 9 else 'front', 'happy' if t >= 6 else 'calm')
    seen = t >= 9
    struck = t >= 17
    roxy(
        art,
        108,
        GROUND,
        t,
        'shut' if t < 6 else 'shock' if seen else 'calm',
        'raise' if t < 6 else 'staff',
        hatless=struck,
        wet=struck,
    )
    if t < 6:
        speech(art, 88, 1, t + 3)
    elif t < 9:
        speech(art, 56, 1, t, words=False)
        disc(art, 58, 32, t - 4, '#4fb0f0')
    if firing:
        jet(art, 55 - recoil, min(55 + (t - 8) * 9, 74) if t < 14 else 104, t)
    if hit:
        # The board leaves, and takes her hat with it.
        x, y = step(t, 14, 24, 72, 158), step(t, 14, 19, 20, -2)
        if t < 22:
            art.box(x, y, 21, 17, '#96673a')
            art.box(x + 2, y + 2, 17, 13, '#2f5a48')
        if 17 <= t < 24:
            hat(art, step(t, 17, 26, 108, 150), step(t, 17, 22, 18, 0))
        art.box(56, GROUND, 66, 2, '#4fb0f0')
    if 9 <= t < 25:
        bang(art, 130, 14, '!')
    if t >= 25:
        book(art, 104, 36, t)
        bang(art, 130, 14, '?')
    else:
        book(art, 134, GROUND - 3)


def ice(art: HoldingCanvas, t: int) -> None:
    """Lesson three: hers is an icicle, the pupil's is winter."""
    cold = step(t, 18, 28, 0, 100) / 100
    yard(
        art,
        mix('#f0a468', '#aac4e0', cold),
        (mix('#8a9a44', '#dce8f4', cold), mix('#5f7a34', '#b4c8de', cold)),
        (142, 28, mix('#ffd080', '#e8f0f8', cold)),
    )
    reach = step(t, 18, 27, 0, 90)
    if reach:
        art.box(
            max(74 - reach, 30),
            GROUND - 2,
            min(74 + reach, WIDTH) - max(74 - reach, 30),
            HEIGHT - GROUND + 2,
            '#eef6ff',
        )
    if t >= 26:
        # Snow settles on the roof.
        for i in range(9):
            art.box(0, 3 + i, 3, 1, '#eef6ff')
        art.box(0, 2, 18, 2, '#eef6ff')
    frozen = t >= 26
    cat(art, 5, 15, 0 if frozen else t, 'sleep' if t < 20 else 'fright')
    if frozen:
        art.pen.rectangle([1, 0, 22, 17], outline='#dff6ff', width=2)
        art.box(4, 3, 2, 5, '#ffffff')
    shiver = t % 2 if t >= 24 else 0
    child(
        art,
        SUNSET,
        40 + shiver,
        GROUND,
        t,
        'up' if 7 <= t < 20 else 'front',
        'shock' if t >= 22 else 'happy' if t >= 7 else 'calm',
    )
    roxy(art, 98 - shiver, GROUND, t, 'shut' if t < 10 else 'shock', 'staff')
    if t < 7:
        speech(art, 72, 20, t + 2)
    icicle(art, 111, 2, step(t, 1, 6, 2, 12))
    if 10 <= t < 18:
        bang(art, 122, 10, '!')
    if 7 <= t < 15:
        icicle(art, 47, 0, step(t, 7, 13, 2, 21))
    elif t >= 15:
        x, top = step(t, 15, 18, 47, 74), step(t, 15, 18, 0, 14)
        icicle(art, x, top, GROUND - 14 if t >= 18 else 24)
    if frozen:
        # Her feet are staying where they are.
        art.pen.rectangle([99, 36, 119, GROUND], outline='#dff6ff', width=2)
        art.box(102, 39, 2, 4, '#ffffff')
        for x, y in ((101, 24), (114, 25), (104, 18)):
            art.box(x, y, 2, 2, '#ffffff')
    if t >= 22 and t % 8 < 4:
        disc(art, 60, 30, 2, '#ffffff')
        disc(art, 95, 32, 2, '#ffffff')
    if t >= 18:
        for i in range(22):
            art.box((i * 37 + wave(t, 2, 2, i / 7)) % WIDTH, (i * 13 + t) % (GROUND - 2), 1, 1, '#ffffff')
        if t < 24:
            for i in range(4):
                star(art, 74 + (i - 2) * (t - 17) * 5, 40 - i % 2 * 8, '#ffffff')


def graduation(art: HoldingCanvas, t: int) -> None:
    """The exam: the child calls the storm, the teacher only watches, and loses her hat."""
    dark = step(t, 7, 12, 0, 100) / 100 - step(t, 21, 26, 0, 100) / 100
    art.box(0, 0, WIDTH, HEIGHT, '#ffffff' if t == 14 else mix('#8ecaf0', '#2c3458', dark))
    if t >= 24:
        sweep = step(t, 24, 28, 180, 360)
        for i, c in enumerate(('#e85a5a', '#f0b040', '#ffe15a', '#6ac86a', '#5a9ae8')):
            art.pen.arc([20 + i * 2, 4 + i * 2, 132 - i * 2, 90 - i * 2], 180, sweep, fill=c, width=2)
    disc(art, 24, 66, 30, '#568a36')
    disc(art, 132, 70, 34, '#568a36')
    art.box(0, GROUND - 2, WIDTH, HEIGHT - GROUND + 2, '#72ae4c')
    casting = t < 21
    if casting and t < 9:
        # Light gathers between the child's hands, then shoots up.
        if t >= 7:
            art.box(39, 0, 7, 16, '#d8f4ff')
        glow = step(t, 0, 6, 1, 7)
        disc(art, 42, 14, glow, '#6fd8ff')
        disc(art, 42, 14, max(glow - 3, 0), '#ffffff')
        for i in range(5):
            star(art, 42 + wave(t, 5, 15, i / 5), 15 + wave(t, 5, 10, i / 5 + 0.25))
    # The clouds spread out from right above the child.
    spread = step(t, 8, 13, -1, 140) if t < 21 else step(t, 21, 26, 140, -1)
    for i in range(-3, 9):
        if abs(i) * 16 <= spread:
            disc(art, 42 + i * 16 + wave(t, 2, 2), 1, 11, mix('#c8d4e8', '#1c2038', max(dark, 0)))
    if 10 <= t < 23:
        for i in range(30 if 11 <= t < 21 else 10):
            art.box((i * 31 - t * 3) % 152, 12 + (t * 5 + i * 11) % 32, 1, 3, '#8cb8f0')
    if t in (14, 15):
        bolt(art, 96)
    horse(art, 114, t, 'cross' if t >= 25 else 'calm')
    walk = step(t, 25, 29, 70, 87)
    hop = (0, 4, 7, 4)[(t - 29) % 4] if t >= 29 else 0
    child(
        art,
        MORNING,
        34 + (t % 2 if t < 9 else 0),
        GROUND,
        t,
        'up' if casting else 'front',
        'calm' if t < 9 else 'happy',
    )
    roxy(
        art,
        walk,
        GROUND - hop - (25 <= t < 29 and t % 2),
        t,
        'shock' if 9 <= t < 25 or hop else 'calm',
        'none' if t >= 29 else 'staff',
        hatless=t >= 15,
        wet=t >= 15,
    )
    if t >= 15:
        k = step(t, 15, 23, 0, 100) / 100
        x = round(70 + (106 - 70) * k)
        y = round(18 + (7 - 18) * k - 9 * 4 * k * (1 - k))
        hat(art, x, y - (hop > 3) * 3)
    if t >= 29:
        for i in range(4):
            art.box(walk + 14 + i * 2, GROUND - hop - 15 - i * 3, 3, 4, SKIN)


# One lesson for each stage of the holding.
LEVELS = (demonstration, cannon, ice, graduation)


def roxy_lessons(art: HoldingCanvas, stage: int, frame: int) -> None:
    """One moving picture of the stage."""
    LEVELS[stage](art, frame)
