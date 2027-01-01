"""The first water ball, over four different days, with a long suffering cat."""

import math

from tools.features.interface.day import MORNING, NIGHT, NOON, SUNSET
from tools.features.interface.holding_canvas import HoldingCanvas
from tools.features.interface.water_ball_parts import (
    FLOOR,
    INK,
    SKIN,
    WALL,
    bang,
    book,
    bucket,
    cat,
    child,
    disc,
    door,
    flat,
    hole,
    reading,
    room,
    splash,
    star,
    turned,
    water,
)


def first_try(art: HoldingCanvas, t: int) -> None:
    """Morning, day one: an enormous effort, one drop, back to the book."""
    room(art, MORNING)
    if t >= 25:
        reading(art, MORNING, 27, t)
        book(art, 6, FLOOR - 3, t)
        if t >= 29:
            bang(art, 31, 8, '?')
        return
    book(art, 6, FLOOR - 3, t if t < 10 else 11)
    if t >= 19:
        k = t - 19
        turned(art, MORNING, 48 - k * 4, FLOOR - k % 2, t, k % 2 == 1)
        return
    shake = t % 2 if 3 <= t < 10 else 0
    child(art, MORNING, 48 + shake, FLOOR, t, 'front', 'shut' if t < 10 else 'shock' if t >= 14 else 'calm')
    if t < 10:
        w = 6 + min(t, 8) * 3
        art.pen.ellipse([56 - w, FLOOR - 2, 56 + w, FLOOR + 4], outline='#40d8ff', width=2)
        for k in range(6):
            if t > k:
                reach = 26 - (t * 5 + k * 7) % 24
                angle = k * math.pi / 3 + 0.3
                star(art, 68 + round(reach * math.cos(angle)), 34 + round(reach * math.sin(angle) * 0.7))
        if t >= 6:
            disc(art, 68, 35, 2 + (t % 2) * 2, '#ffffff')
    elif t < 12:
        disc(art, 68, 35, 2, '#4fb0f0')
    elif t < 15:
        art.box(67, 36 + (t - 12) * 3, 3, 3, '#2f7fd0')
    else:
        spread = t - 14
        for dx in (-spread - 1, spread):
            art.box(68 + dx * 2, FLOOR - 2, 2, 2, '#2f7fd0')
        art.box(67 - spread, FLOOR, 4 + spread * 2, 1, '#2f7fd0')


def bucket_day(art: HoldingCanvas, t: int) -> None:
    """Noon, some days later: the washing says how it has been going."""
    room(art, NOON)
    # Every tunic they own, hung up to dry.
    art.box(30, 7, 34, 1, '#e8e0d0')
    for i, (x, c) in enumerate(((32, '#3f7a9a'), (43, '#a84a3a'), (54, '#3f7a9a'))):
        art.box(x, 8, 7, 7, c)
        art.box(x - 2, 8, 11, 2, c)
        art.box(x + 2 + i, 16 + (t * 2 + i * 7) % 12, 1, 2, '#3c8cd8')
    # The book is safe and dry up on a stool.
    art.box(84, 34, 12, 2, '#6a4226')
    for x in (85, 93):
        art.box(x, 36, 2, 9, '#6a4226')
    art.box(85, 31, 10, 3, '#8a2f22')
    k, step = (t // 8, t % 8) if t < 16 else (2, t - 16)
    level = [2, 5, 9][min(k, 2)]
    sprayed = t >= 29
    child(art, NOON, 46, FLOOR, t, 'front', 'shock' if t >= 22 else 'happy')
    bucket(art, 66, level)
    if t < 16:
        if step < 5:
            water(art, 73, 16, 2 + step, t)
        elif step < 7:
            water(art, 73, 16 + (step - 4) * 8, 6, t)
        else:
            splash(art, 73, FLOOR - 11, 3)
        cat(art, 30, FLOOR, t, 'sleep')
    elif t < 22:
        # The third one has its own ideas.
        water(art, 73 - step * 7, 16 + (step if step > 3 else 0) * 2, 7, t)
        cat(art, 30, FLOOR, t, 'sleep' if step < 3 else 'calm')
    else:
        art.box(24, FLOOR + 1, 30, 3, '#4fb0f0')
        if t < 25:
            art.box(27, 27, 20, 5, '#4fb0f0')
            splash(art, 37, 28, 3)
        cat(art, 30, FLOOR, t, 'wet' if not sprayed or t % 2 else 'fright')
        if 23 <= t < 29:
            bang(art, 42, 19, '!')
        if sprayed:
            # The cat shakes itself all over the culprit.
            for i in range(7):
                reach = (t * 5 + i * 6) % 30
                art.box(38 + reach, 24 + i * 3 + (reach % 5), 2, 2, '#6fc4ff')
                art.box(36 - reach // 2, 22 + i * 3, 2, 2, '#6fc4ff')


def target_day(art: HoldingCanvas, t: int) -> None:
    """Sunset, weeks later: a target, a pile of books, and a cat who has learned."""
    room(art, SUNSET)
    for x, y, r in ((44, 14, 3), (56, 31, 2), (90, 38, 4)):
        disc(art, x, y, r, '#b49a70')
    for r, c in ((10, '#f8f0d8'), (7, '#c8302c'), (4, '#f8f0d8'), (2, '#c8302c')):
        disc(art, 90, 24, r, c)
    for i, c in enumerate(('#8a2f22', '#3a5a8a', '#4a6a3a', '#8a2f22')):
        art.box(60 + i % 2 * 2, FLOOR - 3 - i * 3, 13, 3, c)
    knocked = t >= 27
    if not knocked:
        cheer = 8 <= t < 13
        child(
            art,
            SUNSET,
            30,
            FLOOR - (2 if cheer and t % 2 else 0),
            t,
            'up' if cheer else 'front',
            'happy' if t < 23 else 'shock',
        )
    # Under its umbrella the cat wants no part of this.
    art.box(13, 27, 1, 18, '#6a4226')
    art.pen.pieslice([0, 20, 27, 40], 180, 360, fill='#d04860')
    for x in (4, 13, 22):
        art.box(x, 22 + abs(x - 13) // 4, 1, 8 - abs(x - 13) // 4, '#f0a0b0')
    cat(art, 4, FLOOR, t, 'calm')
    if t < 3:
        water(art, 55, 28, 3 + t * 2, t)
    elif t < 7:
        water(art, 55 + (t - 2) * 7, 26, 7, t)
    elif t < 10:
        splash(art, 88, 22, t - 5)
    elif 13 <= t < 19:
        water(art, 56, 24, 4 + (t - 13) * 2, t)
    elif 19 <= t < 23:
        water(art, 56 + (t - 18) * 7, 24, 13, t)
    elif 23 <= t < 27:
        water(art, 84 - (t - 22) * 10, 27, 12, t)
    if knocked:
        flat(art, SUNSET, 30, t)
        art.box(20, FLOOR + 2, 40, 2, '#4fb0f0')
        if t < 30:
            splash(art, 40, 28, t - 24)


def night_day(art: HoldingCanvas, t: int) -> None:
    """Night, months later: secret practice, and a very sudden nap."""
    room(art, NIGHT)
    # A candle on the stool, and the bucket left lying about.
    art.box(84, 34, 12, 2, '#4a2e1a')
    for x in (85, 93):
        art.box(x, 36, 2, 9, '#4a2e1a')
    disc(art, 90, 25, 6, '#a89470')
    art.box(89, 28, 3, 6, '#f8f0d8')
    art.box(89, 24 + t % 2, 3, 4 - t % 2, '#ffb030')
    if t >= 12:
        hole(art, NIGHT, 20)
    # The bed.
    art.box(46, 38, 36, 4, '#d8d8e8')
    art.box(44, 30, 3, 15, '#4a2e1a')
    art.box(81, 34, 3, 11, '#4a2e1a')
    art.box(46, 41, 36, 2, '#4a2e1a')
    asleep = t >= 21
    if t < 12:
        cat(art, 66, 38, t, 'sleep')
    elif not asleep:
        cat(art, 66, 38 - (9 - abs(t - 16) * 2 if 12 <= t < 21 else 0), t, 'fright')
    if t < 18:
        child(art, NIGHT, 26, FLOOR, t, 'up' if t < 9 else 'front', 'happy' if t < 12 else 'shock', cap=True)
    elif t < 21:
        # One mighty leap into bed.
        k = t - 18
        child(art, NIGHT, 28 + k * 10, FLOOR - 12 + (k - 1) ** 2 * 3, t, 'up', 'shock', cap=True)
    if t < 9:
        water(art, 33, 13, 3 + t, t)
    elif t < 12:
        water(art, 33 + (t - 8) * 22, 14 + (t - 8) * 3, 12, t)
    elif t < 18:
        k = t - 11
        for dx, dy in ((3, -3), (4, -1), (3, 1), (5, -2), (2, -4), (4, 2), (-2, -3), (-1, 2)):
            bx = WALL + 5 + dx * k
            by = 24 + dy * k + k * k // 3
            if by < FLOOR + 3:
                art.box(bx, by, 5, 3, '#8a4a3a')
        if k < 4:
            disc(art, WALL + 5, 24, 18 - k * 4, '#e8f8ff')
    if t >= 17:
        door(art, True)
        art.box(8, 27, 13, 12, '#d8c8e0')
        art.box(6, 36, 17, 9, '#d8c8e0')
        art.box(7, 14, 14, 14, SKIN)
        art.box(6, 10, 16, 6, '#f0f0f8')
        art.box(5, 16, 3, 18, '#e8c860')
        for ex in (10, 16):
            art.box(ex, 18, 3, 4, '#ffffff')
            art.box(ex + 1, 19, 1, 2, INK)
        art.box(12, 23, 5, min(max(t - 17, 2), 5), '#5a1a24')
        art.box(23, 31, 3, 5, '#f8f0d8')
        art.box(23, 27 + t % 2, 3, 4 - t % 2, '#ffb030')
        art.box(20, 34, 4, 3, SKIN)
        if t >= 22:
            bang(art, 27, 4, '!')
    if asleep:
        # Head on the pillow, blanket up, boots still on and sticking out.
        art.box(68, 34, 13, 4, '#ffffff')
        art.box(66, 27, 13, 10, SKIN)
        art.box(65, 25, 15, 4, '#c8d0f0')
        art.box(79, 27, 5, 3, '#c8d0f0')
        art.box(50, 32 + t % 12 // 6, 18, 9, '#a84a6a')
        art.box(46, 34, 5, 4, '#6a4226')
        peek = 28 <= t < 32
        for ex in (69, 74):
            art.box(ex, 31, 3, 1, INK)
        if peek:
            art.box(69, 30, 3, 3, INK)
        else:
            rise = t % 12
            bx, by = 80 + rise // 3, 20 - rise // 2
            art.box(bx, by, 11, 11, '#ffffff')
            art.box(bx + 3, by + 2, 5, 1, INK)
            art.box(bx + 3, by + 8, 5, 1, INK)
            for i in range(5):
                art.dot(bx + 7 - i, by + 3 + i, INK)
        cat(art, 31, FLOOR, t, 'fright')


# One day for each stage of the holding.
LEVELS = (first_try, bucket_day, target_day, night_day)


def water_ball(art: HoldingCanvas, stage: int, frame: int) -> None:
    """One moving picture of the stage."""
    LEVELS[stage](art, frame)
