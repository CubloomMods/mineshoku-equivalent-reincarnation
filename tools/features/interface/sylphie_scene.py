"""Sylphie's tree: mud, a chant, a gust of wind and a parent, over four seasons of one friendship."""

from tools.features.interface.day import MORNING, NOON, SUNSET
from tools.features.interface.holding_canvas import HEIGHT, WIDTH, HoldingCanvas
from tools.features.interface.roxy_lessons_parts import (
    grown_up,
    jet,
    step,
)
from tools.features.interface.sylphie_parts import (
    BLUE_CAP,
    GROUND,
    MUD,
    MUD_D,
    RED_CAP,
    apple,
    arc,
    bully,
    cap,
    chant,
    clod,
    field,
    gust,
    sylphie,
    tree,
    zed,
)
from tools.features.interface.water_ball_parts import (
    INK,
    SKIN,
    bang,
    cat,
    child,
    disc,
    splash,
    star,
    wave,
)


def rescue(art: HoldingCanvas, t: int) -> None:
    """Level 1: mud, a stranger, and a wall of water that falls the wrong way for bullies."""
    field(art, '#c4e6f8', '#8a7048', '#72ae4c')
    for x in (8, 66, 96, 142):
        art.box(x, GROUND + 1, 10, 2, MUD_D)
    hit = t >= 20
    back = step(t, 19, 23, 0, 5)
    for i, (x, hair, shirt, hat) in enumerate(
        ((104 + back, '#c0502a', '#6a7a3a', BLUE_CAP), (126 + back, '#3a2a20', '#7a5a8a', RED_CAP))
    ):
        arm = 'up' if t >= 27 or (t < 10 and (t + i * 3) % 6 < 3) else 'out' if t < 10 else 'down'
        home = step(t, 27, 35, 0, 46)
        bully(
            art,
            x + home,
            GROUND - (home > 0 and (t + i) % 2),
            t,
            hair,
            shirt,
            arm,
            'shock' if t >= 14 else 'mean',
            muddy=hit,
            hat_on=hat,
        )
    saved = t >= 25
    sylphie(
        art, 30, GROUND, t, 'happy' if saved else 'shut', 'down' if saved else 'guard', crouch=not saved, muddy=True
    )
    walk = step(t, 1, 8, -18, 55)
    child(
        art,
        MORNING,
        walk,
        GROUND - (t < 8 and t % 2),
        t,
        'up' if 8 <= t < 20 else 'front',
        'happy' if t >= 24 else 'calm',
    )
    # Clods in the air: the first two reach her, the rest meet the wall.
    for start, y0 in ((0, 26), (3, 30)):
        if start <= t < start + 6:
            clod(art, *arc(t, start, start + 6, (102, y0), (40, 32), 16), 3)
    for start in (8, 10):
        if start <= t < start + 5:
            clod(art, *arc(t, start, start + 5, (102, 28), (86, 26), 8), 3)
    tall = step(t, 8, 12, 0, 34)
    if t < 17:
        if tall:
            art.box(80, GROUND - tall, 9, tall, '#4fb0f0')
            for y in range(GROUND - tall, GROUND, 5):
                art.box(82 + wave(t, 6, 2, y / 20), y, 3, 3, '#8cd0ff')
            art.box(79, GROUND - tall, 11, 3, '#e8f8ff')
        for start, y in ((13, 24), (15, 33)):
            if t >= start:
                art.box(85, y, 5, 5, MUD)
    elif t < 24:
        # Over it goes, mud and all.
        front = step(t, 17, 22, 90, 156)
        high = step(t, 17, 22, 32, 12)
        art.pen.polygon(
            [(80, GROUND), (front - 12, GROUND - high), (front, GROUND - high // 2), (front, GROUND)], fill='#4fb0f0'
        )
        for i in range(8):
            art.box(front - 14 + i * 3, GROUND - high - 3 + (i * 5 + t) % 7, 2, 2, MUD if i % 2 else '#e8f8ff')
    if t >= 22:
        art.box(94, GROUND, 58, 2, MUD)
    if t >= 26 and t % 8 < 6:
        star(art, 24, 20, '#ffe15a')


def lesson(art: HoldingCanvas, t: int) -> None:
    """Level 2: she recites every word; he sleeps through it; an apple does not let him."""
    field(art, '#7fc4f0', '#72ae4c', '#568a36')
    disc(art, 66, 7, 4, '#ffe15a')
    tree(art, '#4aa84a', '#347a3a', t, wave(t, 12, 2) if 28 <= t < 33 else 0)
    asleep = 7 <= t < 31
    hit = t >= 31
    child(
        art,
        NOON,
        24,
        GROUND + (asleep and t % 10 > 6),
        t,
        'up' if 31 <= t < 34 else 'front',
        'shut' if asleep else 'shock' if 31 <= t < 40 else 'calm' if hit else 'happy',
    )
    if 7 <= t < 28:
        for i in range(3):
            k = (t + i * 7) % 20
            zed(art, 42 + k // 2, 24 - k, 3 + i % 2 * 2)
    innocent = t >= 33
    sylphie(
        art,
        86,
        GROUND,
        t,
        'happy' if 19 <= t < 22 or innocent else 'calm' if t >= 22 else 'shut',
        'up' if 4 <= t < 24 else 'point' if 24 <= t < 30 else 'down',
    )
    if t < 18:
        chant(art, t)
        if t % 4 < 2:
            art.box(93, GROUND - 13, 3, 3, '#5a1a24')
    elif t < 28:
        r = step(t, 18, 21, 1, 9) if t < 24 else step(t, 24, 28, 9, 6)
        x, y = (94, 11) if t < 24 else arc(t, 24, 28, (94, 11), (32, 11), 6)
        disc(art, x, y, r, '#2f7fd0')
        disc(art, x, y, max(r - 1, 0), '#4fb0f0')
        if r > 3:
            art.box(x - r // 2, y - r // 2, 2, 2, '#e8f8ff')
    elif t < 32:
        splash(art, 32, 9, t - 26)
    if 22 <= t < 25:
        bang(art, 108, 14, '!')
    if t < 28:
        apple(art, 31, 12)
    elif t < 31:
        apple(art, 31, step(t, 28, 31, 12, 21))
    else:
        apple(art, 31 + step(t, 31, 36, 0, 16), step(t, 31, 36, 21, GROUND - 3))
    if 31 <= t < 37:
        for i in range(3):
            star(art, 31 + (i - 1) * 9, 17 - (i + t) % 2 * 4, '#ffd020')
    if innocent:
        # A note, as if nothing had happened.
        art.box(105, 22 - t % 6 // 2, 2, 7, INK)
        art.box(103, 28 - t % 6 // 2, 3, 3, INK)
        art.box(107, 22 - t % 6 // 2, 3, 2, INK)


def drying(art: HoldingCanvas, t: int) -> None:
    """Level 3: drying off, with rather too much wind."""
    field(art, '#a8c0d0', '#7a9a48', '#5f7a34')
    tree(art, '#6a9a44', '#4a7234', t, wave(t, 4, 1 if t < 8 else 2))
    art.box(106, 17, 2, GROUND - 17, '#7a5030')
    # The line, and the clothes on it.
    art.box(22, 18, 86, 1, '#3a2a20')
    child(art, NOON, 30, GROUND, t, 'front', 'shock' if 14 <= t < 30 else 'calm')
    if t < 8:
        for x in (36, 42):
            art.box(x, 24 + (t * 3 + x) % 16, 1, 3, '#8cd0ff')
    casting = t >= 6
    creep = step(t, 27, 35, 54, 112)
    sylphie(
        art,
        creep,
        GROUND - (t >= 27 and t % 3 == 0),
        t,
        'shock' if 20 <= t < 27 else 'happy' if casting else 'calm',
        'up' if casting and t < 22 else 'down',
    )
    # The big sheet, going the wrong way.
    if t < 17:
        flap = wave(t, 5, 3) if casting else 0
        art.box(84, 19, 10, 7, '#f0f0f0')
        art.box(84 + flap, 26, 10, 6, '#f0f0f0')
    elif t < 23:
        x, y = arc(t, 17, 23, (84, 19), (28, 20), 10)
        art.box(x, y, 16, 10, '#f0f0f0')
        art.box(x + wave(t, 6, 3), y + 8, 14, 7, '#f0f0f0')
    else:
        # He stands very still under it.
        sway = t % 12 // 6
        disc(art, 37 + sway, 26, 9, '#f0f0f0')
        art.box(28 + sway, 26, 19, GROUND - 29, '#f0f0f0')
        for i in range(4):
            art.box(28 + i * 5 + sway, GROUND - 3, 4, 2 - i % 2, '#f0f0f0')
        for x in (36, 42):
            art.box(x + sway, 26, 2, 3, '#a8b0c0')
    mood = 'shock' if t >= 16 else 'mean'
    chase = step(t, 22, 31, 0, 46)
    bully(
        art,
        113 + chase,
        GROUND - (chase > 0 and t % 2),
        t,
        '#c0502a',
        '#6a7a3a',
        'down',
        mood,
        hat_on=BLUE_CAP if t < 16 else None,
    )
    bully(
        art,
        133 + chase,
        GROUND - (chase > 0 and (t + 1) % 2),
        t,
        '#3a2a20',
        '#7a5a8a',
        'down',
        mood,
        hat_on=RED_CAP if t < 18 else None,
    )
    for i, (x, color, w, h) in enumerate(((72, '#3f7a9a', 10, 9), (95, '#a84a3a', 10, 8))):
        start = 15 + i * 2
        flap = wave(t, 5, 3, i / 3) if casting else 0
        if t < start:
            art.box(x, 19, w, h // 2, color)
            art.box(x + flap, 19 + h // 2, w, h - h // 2, color)
        else:
            cx, cy = arc(t, start, start + 11, (x, 19), (166 + i * 6, -14), 4)
            art.box(cx, cy, w, h // 2, color)
            art.box(cx + flap, cy + h // 2, w, h - h // 2, color)
    # The cat hangs on as long as it can.
    if t < 10:
        cat(art, 70, 18, t, 'sleep')
    elif t < 22:
        cat(art, 70 + wave(t, 6, 3), 18 + wave(t, 6, 1), t, 'fright')
    else:
        cat(art, *arc(t, 22, 32, (70, 18), (170, -8), 10), t, 'fright')
    if t >= 16:
        cap(art, *arc(t, 16, 27, (114, 19), (156, -10), 8), BLUE_CAP)
    if t >= 18:
        cap(art, *arc(t, 18, 28, (134, 19), (168, -6), 6), RED_CAP)
    if casting and t < 26:
        strength = step(t, 6, 14, 1, 3)
        for i, y in enumerate((20, 31, 25)[:strength]):
            gust(art, 72 + i * 22, y, t + i * 3)
        for i in range(strength * 4):
            art.box(
                (60 + i * 23 + t * 7) % WIDTH,
                6 + (i * 11) % 34 + wave(t, 3, 2, i / 5),
                2,
                2,
                '#c8a83a' if i % 2 else '#6a9a44',
            )
    if t >= 26:
        bang(art, 48, 10, '?')


def payback(art: HoldingCanvas, t: int) -> None:
    """Level 4: the mud goes back, a parent arrives, and he knows exactly who did it."""
    field(art, '#f0b878', '#a88a3a', '#8a6a2a')
    tree(art, '#e0802a', '#b85a1a', t)
    for i in range(7):
        art.box(30 + (i * 19 + t) % 118, (i * 13 + t * 2) % (GROUND - 2), 2, 2, '#e0802a' if i % 2 else '#c8a030')
    hit = t >= 24
    parent = t >= 27
    hiding = t >= 29
    face = 'shock' if hiding else 'happy' if t >= 27 else 'calm'
    x = step(t, 29, 36, 66, 5)
    if hiding:
        sylphie(art, x, GROUND - (t < 36 and t % 2), t, face)
    # Sitting back against the trunk, legs stretched out.
    child(art, SUNSET, 24, GROUND + 4, t, 'front', 'happy' if 12 <= t < 29 else 'calm')
    art.box(24, GROUND, 24, HEIGHT - GROUND, '#a88a3a')
    art.box(30, GROUND - 2, 15, 3, '#6a4226')
    art.box(44, GROUND - 4, 4, 5, '#4a2e18')
    if t >= 33:
        # A thumb over the shoulder, without getting up.
        art.box(22, 31, 6, 11, INK)
        art.box(19, 26, 6, 8, INK)
        art.box(23, 32, 4, 9, SKIN)
        art.box(20, 27, 4, 6, SKIN)
    bite = t % 16 < 8
    apple(art, 44, 38 if bite else 40)
    if t >= 18:
        disc(art, 46, 37 if bite else 39, 1, '#f8e8c0')
    if not hiding:
        sylphie(art, x, GROUND, t, face, 'point' if 12 <= t < 24 else 'down')
    make_way = step(t, 27, 30, 0, 9)
    back = step(t, 23, 27, 0, 4) - make_way
    push = step(t, 0, 12, 7, 0)
    for i, (bx, hair, shirt) in enumerate(((106, '#c0502a', '#6a7a3a'), (125, '#3a2a20', '#7a5a8a'))):
        bully(
            art,
            bx + back + push - i * (make_way // 3),
            GROUND,
            t,
            hair,
            shirt,
            'out' if t < 14 else 'up' if not hit else 'down',
            'shock' if t >= 14 else 'mean',
            muddy=hit,
        )
    if parent:
        mother = step(t, 27, 31, 158, 135)
        grown_up(art, mother, GROUND - (t < 31 and t % 2), '#8a2a20', '#4a6a8a', True, 1 if t < 31 else 3)
        if t >= 31:
            for ex in (mother + 3, mother + 8):
                art.box(ex, GROUND - 25, 4, 1, INK)
    if t < 14:
        clod(art, step(t, 0, 13, 108, 96), 32, step(t, 0, 6, 5, 12))
    elif t < 22:
        jet(art, 84, step(t, 14, 17, 88, step(t, 17, 22, 88, 118)), t)
        clod(art, step(t, 16, 22, 96, 124), step(t, 16, 22, 32, 24), 12)
    elif t < 27:
        k = t - 21
        for i in range(30):
            mx = 122 + round((i % 11 - 5) * k * 1.6)
            y = 24 + (i * 7) % 11 - 5 + k * k // 2
            if y < GROUND:
                art.box(mx, y, 3, 3, MUD if i % 2 else MUD_D)
    if hit:
        art.box(98, GROUND, 54, 2, MUD)
    if 12 <= t < 16:
        bang(art, 98, 4, '!')
    if t >= 31:
        bang(art, 130, 3, '!')


# One day for each stage of the holding.
LEVELS = (rescue, lesson, drying, payback)


def sylphie_story(art: HoldingCanvas, stage: int, frame: int) -> None:
    """One moving picture of the stage."""
    LEVELS[stage](art, frame)
