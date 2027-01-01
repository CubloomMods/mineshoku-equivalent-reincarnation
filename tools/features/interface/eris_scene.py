"""Tutoring Eris: a first punch, a thrown book, a dance on ice and one candle."""

from tools.features.interface.day import MORNING, NIGHT, NOON, SUNSET
from tools.features.interface.eris_parts import (
    GROUND,
    RED,
    big_book,
    bowing,
    candle,
    count,
    eris,
    ghislaine,
    paint,
    room,
    sat,
    slate,
)
from tools.features.interface.holding_canvas import HEIGHT, WIDTH, HoldingCanvas
from tools.features.interface.roxy_lessons_parts import (
    step,
)
from tools.features.interface.water_ball_parts import (
    INK,
    bang,
    child,
    disc,
    star,
    wave,
)


def greeting(art: HoldingCanvas, t: int) -> None:
    """Level 1: a polite bow meets the answer."""
    room(art, '#e8d8b8', '#b89870', '#8a5a4a', '#a8705a', '#bfe4fa')
    flying = t >= 22
    door_open = t >= 24
    art.box(0, 8, 20, 35, '#c8a050')
    art.box(2, 10, 16, 33, '#2a1c1c' if door_open else '#6a3a2a')
    if not door_open:
        art.box(14, 27, 2, 3, '#ffe15a')
    eris_x = step(t, 12, 19, 96, 70)
    arms = 'punch' if 20 <= t < 28 else 'crossed'
    face = 'happy' if t >= 30 else 'cross'
    ghislaine(art, 128, GROUND, t)
    eris(art, eris_x, GROUND - (12 <= t < 19 and t % 2), t, face, arms)
    if not flying:
        x = step(t, 0, 7, 6, 36)
        if 9 <= t < 17:
            bowing(art, x, t)
        else:
            child(art, MORNING, x, GROUND, t, 'front', 'happy' if t < 18 else 'shock')
    else:
        x = step(t, 22, 28, 36, 2)
        if t < 29:
            child(art, MORNING, x, GROUND - 6 + abs(t - 25), t, 'up', 'shock')
            for i in range(3):
                art.box(x + 20 + i * 4, 30 + i * 5, 9, 1, '#ffffff')
        else:
            sat(art, 2, t, True, '#b9833f', MORNING.tunic)
    if 20 <= t < 25:
        star(art, 54, 32, '#ffffff')
        disc(art, 54, 33, 4, '#ffe15a')


def arithmetic(art: HoldingCanvas, t: int) -> None:
    """Level 2: the book is thrown; the counting is not interrupted."""
    room(art, '#d8c8a8', '#a88860', '#7a5a3a', '#8a6a48', '#7fc4f0', windows=(40, 120))
    slate(art)
    ghislaine(art, 68, GROUND, t, count(t), sitting=True, sword=not 21 <= t < 27)
    eris(
        art,
        116,
        GROUND,
        t,
        'shock' if t >= 24 else 'cross',
        'up' if 12 <= t < 16 else 'out' if 16 <= t < 24 else 'down',
    )
    duck = 18 <= t < 28
    child(
        art,
        NOON,
        22 if duck else 34,
        GROUND + (9 if duck else 0),
        t,
        'up' if duck else 'front',
        'shock' if t >= 18 else 'happy',
    )
    if duck:
        art.box(18, GROUND, 30, HEIGHT - GROUND, '#7a5a3a')
    if t < 16:
        big_book(art, 108 if t < 12 else 112, 32 if t < 12 else 15)
    elif t < 22:
        big_book(art, step(t, 16, 22, 112, 58), step(t, 16, 22, 15, 4))
    else:
        # Two large halves, falling either side of her.
        fall = t - 22
        for x, dx in ((56, -2), (66, 4)):
            y = min(4 + fall * fall // 2 + fall, GROUND - 9)
            hx = x + dx * min(fall, 8) + (0 if dx < 0 else min(fall, 8) * 2)
            art.box(hx, y, 9, 11, '#8a2f22')
            art.box(hx + (2 if dx < 0 else 0), y + 2, 7, 7, '#f8f0d8')
        if t < 32:
            for i in range(7):
                art.box(
                    50 + i * 8 + wave(t, 3, 3, i / 7), min(8 + (t - 22) * 3 + i % 3 * 3, GROUND - 3), 3, 2, '#ffffff'
                )
    if 21 <= t < 25:
        # The cut stays above everyone's heads.
        art.pen.line([(46, 16), (64, 6), (86, 2)], fill='#ffffff', width=2)
    if t >= 30:
        bang(art, 104, 8, '!')


def dancing(art: HoldingCanvas, t: int) -> None:
    """Level 3: his toes have had enough, and the floor turns to ice."""
    room(art, '#c89870', '#90603c', '#6a3a3a', '#7a4848', '#f0a468', windows=(30, 100))
    for x in (8, 70, 82, 142):
        candle(art, x, t + x)
        art.box(x - 2, 21, 6, 2, '#c8a050')
    iced = step(t, 20, 25, 0, 80)
    if iced:
        left = max(68 - iced, 0)
        art.box(left, 43, min(68 + iced, WIDTH) - left, HEIGHT - 43, '#cfeaff')
        for x in range(left + 4, min(68 + iced, WIDTH) - 6, 14):
            art.box(x, 45 + x % 5, 6, 1, '#ffffff')
    ghislaine(art, 130, GROUND, t, hands='clap')
    stomp = t < 20 and t % 7 in (4, 5)
    if t < 26:
        sway = wave(t, 3, 5) if t < 20 else 0
        child(art, SUNSET, 48 + sway, GROUND - (3 if stomp else 0), t, 'front', 'shock' if stomp or t >= 20 else 'calm')
        eris(art, 66 + sway - (3 if stomp else 0), GROUND, t, 'shock' if t >= 22 else 'cross', 'out')
        if stomp:
            star(art, 65 + sway, GROUND - 2, '#ffffff')
            bang(art, 40, 4, '!')
    elif t < 34:
        k = t - 26
        x = 48 - k * 3 if k < 4 else 36 + (k - 4) * 6
        child(art, SUNSET, x, GROUND - 2, t, 'up', 'shock')
        x = 66 + k * 3 if k < 4 else 78 - (k - 4) * 2
        eris(art, x, GROUND - 2, t, 'shock', 'up')
    else:
        sat(art, 58, t, False, '#b9833f', SUNSET.tunic, -1)
        sat(art, 72, t + 8, False, RED, '#2f3a6a', 1)
        art.box(84, GROUND - 22, 4, 16, RED)


def first_spell(art: HoldingCanvas, t: int) -> None:
    """Level 4: she only had to light a candle."""
    burnt = t >= 22
    room(art, '#4a3a58', '#332844', '#3a2a34', '#46323e', '#14182e')
    disc(art, 54, 9, 3, '#f4f0d0')
    if burnt:
        for x, y, r in ((52, -3, 9), (64, -2, 11), (78, -4, 14), (92, -2, 10), (104, -3, 8)):
            disc(art, x, y, r, '#2c2232')
        art.box(62, 35, 22, 2, '#2c2232')
    art.box(64, 36, 18, 3, '#6a4226')
    for x in (66, 78):
        art.box(x, 39, 2, GROUND - 39, '#6a4226')
    art.box(71, 28, 4, 8, '#f8f0d8')
    shade = 55 if burnt else None

    def people(layer: HoldingCanvas) -> None:
        """The three at the table, drawn apart so that soot can darken them."""
        child(layer, NIGHT, 34, GROUND, t, 'front', 'shock' if t >= 14 else 'happy')
        eris(
            layer,
            92,
            GROUND,
            t,
            'happy' if t >= 30 else 'shock' if t >= 16 else 'cross',
            'crossed' if t >= 30 else 'out',
        )
        ghislaine(layer, 128, GROUND, t, hands='candle' if t >= 36 else '')

    paint(art, people, shade)
    if t >= 36:
        # The fresh candle is the one clean thing in the room.
        top = GROUND - 36
        art.box(121, top + 8, 4, 9, '#fff8e8')
        art.box(122, top + 6, 1, 2, INK)
    if burnt:
        # Soot leaves only eyes and teeth.
        for x, y in ((40, 28), (45, 28), (96, 26), (101, 26), (132, 17)):
            art.box(x, y, 2, 2, '#ffffff')
        if t >= 30:
            art.box(97, 30, 6, 2, '#ffffff')
        for x, base in ((38, 20), (98, 17), (134, 5)):
            for i in range(3):
                rise = (t * 2 + i * 6) % 18
                if base - rise > 0:
                    disc(art, x + wave(t, 3, 2, i / 3), base - rise, 1 + rise // 8, '#9a94a8')
        art.box(72, 25, 2, 3, '#ff8030' if t % 6 < 3 else '#ffb030')
    elif t < 14:
        art.box(72, 26 - t % 2, 2, 2, '#ffb030')
        for i in range(step(t, 2, 12, 0, 5)):
            star(art, 73 + wave(t, 4, 12, i / 5), 24 + wave(t, 4, 7, i / 5 + 0.25))
    else:
        r = step(t, 14, 19, 2, 24)
        for x, y, c, k in (
            (73, 24, '#e8401c', 0),
            (73, 25, '#ff8020', 5),
            (73, 26, '#ffd040', 10),
            (73, 27, '#fff4c0', 16),
        ):
            if r > k:
                disc(art, x + wave(t, 6, 2), y, r - k, c)
        if t >= 20:
            art.box(0, 0, WIDTH, HEIGHT, '#ffd890' if t == 20 else '#ff9030')
    if t >= 32:
        bang(art, 114, 6, '!')


# One lesson for each stage of the holding.
LEVELS = (greeting, arithmetic, dancing, first_spell)


def eris_story(art: HoldingCanvas, stage: int, frame: int) -> None:
    """One moving picture of the stage."""
    LEVELS[stage](art, frame)
