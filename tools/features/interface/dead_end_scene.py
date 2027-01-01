"""Dead End: a supper, a guild, a lost pet and a hunt that ends too soon."""

from tools.features.interface.day import NIGHT, NOON, SUNSET
from tools.features.interface.dead_end_parts import (
    beast,
    campfire,
    critter,
    local,
    meat,
    ruijerd,
    sitting,
    turned,
    wasteland,
)
from tools.features.interface.eris_parts import (
    GROUND,
    eris,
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
    splash,
    star,
    wave,
)


def meeting(art: HoldingCanvas, t: int) -> None:
    """Level 1: he offers supper, and then he tries to smile."""
    wasteland(art, '#241c3c', '#7a3a2a', '#4a2430', '#5a2418')
    for x, y in ((20, 6), (52, 12), (86, 5), (118, 10), (142, 4)):
        art.dot(x, y, '#ffffff')
    # The fire between them.
    campfire(art, 66, t)
    asleep = t < 10
    fainted = t >= 34
    if asleep:
        art.box(20, GROUND - 7, 20, 7, NIGHT.tunic)
        art.box(36, GROUND - 10, 11, 10, SKIN)
        art.box(36, GROUND - 12, 11, 4, '#b9833f')
        art.box(39, GROUND - 6, 2, 1, INK)
        for i in range(3):
            k = (t + i * 4) % 12
            art.box(50 + k, 30 - k, 3 + i % 2 * 2, 1, '#ffffff')
    elif not fainted:
        jolt = 3 if 16 <= t < 19 else 0
        child(art, NIGHT, 32, GROUND - jolt, t, 'front', 'shock' if t >= 15 else 'calm')
        if t >= 20:
            art.box(50 + t % 2, GROUND - 20 + (t % 8), 2, 3, '#9fd8ff')
    else:
        art.box(24, GROUND - 7, 20, 7, NIGHT.tunic)
        art.box(12, GROUND - 10, 12, 10, SKIN)
        art.box(12, GROUND - 12, 12, 4, '#b9833f')
        for ex in (15, 20):
            art.dot(ex, GROUND - 6, INK)
            art.dot(ex + 1, GROUND - 5, INK)
            art.dot(ex + 1, GROUND - 6, INK)
        art.box(44, GROUND - 5, 6, 5, '#3a2430')
        for i in range(3):
            star(art, 18 + wave(t, 5, 8, i / 3), GROUND - 17 + wave(t, 5, 2, i / 3 + 0.25), '#ffd020')
    offering = t >= 18
    sitting(art, 102, t, '#7a3a2a', 'smile' if t >= 27 else 'calm', 'offer' if offering else 'down')
    if offering:
        meat(art, 88, GROUND - 15)
    if 15 <= t < 24:
        bang(art, 52, 8, '!')


def joining(art: HoldingCanvas, t: int) -> None:
    """Level 2: the hood slips, and the guild is suddenly empty."""
    art.box(0, 0, WIDTH, HEIGHT, '#b88a5a')
    for y in (10, 22, 34):
        art.box(0, y, WIDTH, 1, '#96673a')
    art.box(104, 4, 34, 16, '#6a4226')
    for x, y in ((107, 6), (118, 7), (128, 6), (112, 13), (124, 13)):
        art.box(x, y, 8, 5, '#f8f0d8')
        art.box(x + 1, y + 2, 5, 1, '#8a8078')
    art.box(0, GROUND, WIDTH, HEIGHT - GROUND, '#6a4a30')
    running = t >= 18
    hiding = t >= 25
    walk = step(t, 0, 14, -34, 0)
    child(art, NOON, 8 + walk, GROUND - (t < 14 and t % 4 < 2), t, 'front', 'shock' if running else 'happy')
    eris(art, 30 + walk, GROUND - (t < 14 and t % 4 >= 2), t, 'happy' if t >= 32 else 'cross', 'crossed')
    x = 54 + walk
    ruijerd(art, x, GROUND, t, 'calm', washed=step(t, 18, 26, 0, 13) if running else 0)
    if running and t < 30:
        for i, dx in enumerate((-1, 3, 13, 17)):
            art.box(x + dx, 16 + (t * 4 + i * 7) % 26, 2, 3, '#3a6ac8')
    if t >= 22:
        art.box(x - 1, GROUND - 1, step(t, 22, 30, 4, 19), 1, '#3a6ac8')
    for i, (lx, shirt, hair) in enumerate(
        ((96, '#6a7a3a', '#c0502a'), (118, '#7a5a8a', '#3a2a20'), (137, '#3a6a8a', '#d8b030'))
    ):
        local(art, lx, GROUND, shirt, hair, step(t, 25 + i, 30 + i, 0, 12))
        if hiding:
            art.dot(lx + 13, GROUND - 9 + (t + i * 3) % 6, '#9fd8ff')
    # One long table, and a mug left shaking on it.
    art.box(90, GROUND - 14, 62, 4, '#7a4a28')
    for x2 in (90, 149):
        art.box(x2, GROUND - 10, 3, 10, '#5a3418')
    mug = 101 + (wave(t, 3, 1) if hiding else 0)
    art.box(mug, GROUND - 20, 6, 6, '#c8a050')
    art.box(mug, GROUND - 21, 6, 2, '#f8f0d8')
    if 25 <= t < 31:
        bang(art, 112, 2, '!')
    if t >= 33:
        bang(art, 74, 2, '?')


def lost_pet(art: HoldingCanvas, t: int) -> None:
    """Level 3: three hunters, one very small quarry."""
    art.box(0, 0, WIDTH, HEIGHT, '#8fd0f4')
    for x, w, h, c in ((0, 40, 28, '#d8a878'), (40, 34, 20, '#c08a60'), (108, 44, 32, '#d8a878')):
        art.box(x, GROUND - h, w, h, c)
        art.box(x, GROUND - h, w, 3, '#8a4a38')
        for wx in range(x + 7, x + w - 6, 13):
            art.box(wx, GROUND - h + 8, 5, 6, '#5a3a48')
    art.box(0, GROUND, WIDTH, HEIGHT - GROUND, '#a89878')
    angry = 16 <= t < 31
    child(art, NOON, 6, GROUND, t, 'front', 'shock' if angry else 'happy' if t >= 36 else 'calm')
    creep = step(t, 0, 15, 10, 0)
    # She is drawn before him, so she passes behind.
    if t < 18:
        eris(art, 64 + creep, GROUND, t, 'shock' if angry else 'cross', 'up' if angry else 'out')
    else:
        run = step(t, 18, 28, 64, 122)
        if t < 28:
            turned(art, run, GROUND - t % 2, t, 'shock', 'up')
        else:
            eris(art, run, GROUND, t, 'shock' if t < 37 else 'cross', 'down')
    lowered = t >= 28
    ruijerd(art, 100, GROUND, t, 'calm', 'offer' if lowered else 'down', spear=not lowered)
    if lowered:
        art.box(52, GROUND - 17, 56, 2, '#e8e8f0')
        art.box(46, GROUND - 18, 6, 4, '#ffffff')
    if t < 32:
        pet_x = step(t, 19, 30, 46, 76) if t >= 19 else 46
        critter(art, pet_x, GROUND - (angry and t % 4 < 2) * 3, t, angry)
    else:
        pet_x = step(t, 32, 36, 76, 68)
        lift = step(t, 32, 34, 0, 22) if t < 34 else step(t, 34, 36, 22, 17)
        critter(art, pet_x, GROUND - lift, 10 if t >= 36 else 0, False)
        if t >= 36:
            for ex in (pet_x - 3, pet_x + 2):
                art.box(ex, GROUND - lift - 7, 2, 3, '#e89030')
                art.box(ex, GROUND - lift - 6, 2, 1, INK)
        if t >= 38:
            for i in range(3):
                k = (t + i * 4) % 12
                art.box(pet_x + 7 + k // 2, 22 - k, 3 + i % 2, 1, '#ffffff')
    if 16 <= t < 22:
        bang(art, 56, 6, '!')


def hunt(art: HoldingCanvas, t: int) -> None:
    """Level 4: it is over before either of them has done anything."""
    wasteland(art, '#f09858', '#a85a30', '#7a3a38', '#7a3a20')
    disc(art, 70, 12, 6, '#ffe070')
    down = t >= 17
    beast(art, t, 1 if down else 0)
    # Still chanting with his eyes shut, long after it is over.
    noticed = t >= 36
    child(art, SUNSET, 6, GROUND, t, 'up' if t < 34 else 'front', 'shock' if noticed else 'shut')
    supper = t >= 27
    if t < 21:
        run = step(t, 0, 17, 30, 46)
        turned(art, run, GROUND - (t < 17 and t % 2), t, 'shock' if t >= 17 else 'cross', 'up')
        if t < 17:
            art.box(run + 15, GROUND - 38, 2, 18, '#e8e8f0')
            art.box(run + 13, GROUND - 22, 6, 2, '#c8a050')
    elif not supper:
        turned(art, step(t, 21, 27, 46, 34), GROUND - t % 2, t, 'cross', 'down')
    else:
        turned(art, 34, GROUND + 4, t, 'happy' if t >= 40 else 'cross', 'down')
        art.box(30, GROUND, 24, HEIGHT - GROUND, '#a85a30')
        art.box(34, GROUND - 3, 20, 4, '#2f3a6a')
    if 13 <= t < 18:
        art.pen.line([(148, 4), (126, 16), (104, 22)], fill='#ffffff', width=3)
    if down and t < 21:
        ruijerd(art, 118, GROUND - 13, t, 'calm')
    elif 21 <= t < 27:
        ruijerd(art, step(t, 21, 27, 112, 76), GROUND - (t % 2), t, 'calm')
    elif supper:
        campfire(art, 58, t)
        sitting(art, 76, t, '#a85a30', 'calm', 'offer' if t >= 29 else 'down')
        if t >= 29:
            # Held over the flames.
            meat(art, 60, GROUND - 16)
    # The ball: it grows, then flies high over supper to where the monster was.
    if t < 30:
        r = step(t, 0, 28, 2, 11)
        x, y = 15, 12
    else:
        r = 8
        x = step(t, 30, 35, 15, 126)
        k = min((t - 30) / 5, 1)
        y = round(12 + 20 * k - 96 * k * (1 - k))
    if t < 35:
        disc(art, x, y, r, '#2f7fd0')
        disc(art, x, y, max(r - 1, 0), '#4fb0f0')
        if r > 4:
            art.box(x - r // 2, y - r // 2, 3, 2, '#e8f8ff')
    elif t < 39:
        splash(art, 126, 32, t - 34)
    if noticed:
        bang(art, 26, 6, '!')
        art.box(24 + t % 2, GROUND - 20 + t % 8, 2, 3, '#9fd8ff')
    if 18 <= t < 22:
        for x in (94, 112, 140, 149):
            disc(art, x, GROUND - 2, 3, '#d8a878')


# One chapter of the journey for each stage of the holding.
LEVELS = (meeting, joining, lost_pet, hunt)


def dead_end_story(art: HoldingCanvas, stage: int, frame: int) -> None:
    """One moving picture of the stage."""
    LEVELS[stage](art, frame)
