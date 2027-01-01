"""The six holding scenes. `stage` 0 to 3 is how far the place has grown."""

from collections.abc import Callable

from tools.features.interface.holding_canvas import GROUND, HEIGHT, WIDTH, HoldingCanvas


def buena(art: HoldingCanvas, stage: int) -> None:
    """A farm under the great tree of Buena Village."""
    art.sky('#8ecaf0', '#bae0f7')
    art.hills([(0, 34), (24, 30), (52, 33), (78, 22), (98, 20), (120, 31), (152, 29)], '#568a36')
    art.box(0, GROUND - 6, WIDTH, HEIGHT, '#72ae4c')
    # The great tree on the hill.
    art.box(86, 14, 4, 11, '#6a4226')
    art.box(76, 8, 24, 8, '#2f7d3a')
    art.box(80, 4, 16, 5, '#3f9646')
    art.box(72, 11, 8, 4, '#3f9646')
    art.box(96, 10, 8, 5, '#3f9646')
    art.house(8, 20, 14, '#e6d3a8', '#6a4226', '#8a4a2c', '#6e3820')
    rows = [1, 2, 3, 3][stage]
    for r in range(rows):
        y = 38 + r * 4
        x0, width = 34, [30, 42, 56, 68][stage]
        art.box(x0, y, width, 3, '#7a5230')
        for x in range(x0 + 1, x0 + width - 1, 3):
            art.box(x, y - 2, 1, 3, '#e6c44a')
            art.dot(x + 1, y - 2, '#c9a233')
    art.person(29, '#3266a8')
    if stage >= 1:
        art.person(70, '#7a2f27', '#5a3a22')
    if stage >= 2:
        art.house(110, 20, 16, '#a83a2a', '#6a2418', '#4a2a1c', '#38201a', lit=False)
        art.box(132, GROUND - 22, 8, 22, '#c9ced2')
        art.box(132, GROUND - 24, 8, 2, '#8f979b')
    if stage >= 3:
        art.box(54, 20, 10, 16, '#c9c4b8')
        art.roof(54, 15, 10, 5, '#8a4a2c', '#6e3820')
        art.box(58, 9, 2, 25, '#f4f1e8')
        art.box(47, 20, 24, 2, '#f4f1e8')
        art.box(58, 20, 2, 2, '#3a2418')
        for x in (100, 106):
            art.box(x, 36, 5, 4, '#e6c44a')


def forest(art: HoldingCanvas, stage: int) -> None:
    """A lumber camp that climbs into the Great Forest's trunks."""
    art.sky('#5fa08c', '#8cc0a4', sun=False, cloud=False)
    art.hills([(0, 22), (30, 16), (60, 24), (95, 15), (126, 22), (152, 17)], '#2f6a46')
    art.box(0, GROUND, WIDTH, HEIGHT - GROUND, '#3f7a34')
    trunks = [(10, 9), (62, 11), (118, 9), (88, 6)]
    for x, w in trunks[: 2 + min(stage, 2)]:
        art.box(x, 0, w, GROUND, '#5c3b22')
        art.box(x + 2, 0, 2, GROUND, '#74502f')
        art.box(x - 2, GROUND - 2, w + 4, 2, '#4a2f1a')
        art.box(x - 12, 0, w + 24, 5, '#275c33')
        art.box(x - 7, 5, w + 14, 3, '#33723d')

    def deck(x: int, y: int, w: int) -> None:
        """A railed platform in the trees."""
        art.box(x, y, w, 2, '#a9773f')
        for i in range(x, x + w, 5):
            art.box(i, y - 4, 1, 4, '#6a4a26')
        art.box(x, y - 4, w, 1, '#6a4a26')

    def hut(x: int, y: int) -> None:
        """A hut on a platform."""
        art.box(x, y - 8, 12, 8, '#b98a50')
        art.roof(x, y - 13, 12, 5, '#c9b25a', '#a8923f')
        art.box(x + 4, y - 5, 4, 5, '#33231a')

    for i in range(stage + 1):
        art.box(30 + i * 9, GROUND - 4, 11, 4, '#8a5a30')
        art.box(40 + i * 9, GROUND - 4, 2, 4, '#e0b878')
        if i > 1:
            art.box(34 + i * 7, GROUND - 8, 11, 4, '#8a5a30')
    art.person(24, '#a83a2a', '#c9c9c9')
    art.box(28, 32, 4, 2, '#c9ced2')
    if stage >= 1:
        deck(3, 24, 28)
        hut(5, 24)
    if stage >= 2:
        deck(54, 19, 30)
        hut(72, 19)
        for x in range(31, 55):
            art.dot(x, 24 - (x - 31) * 5 // 23 + (2 if 38 < x < 48 else 0), '#6a4a26')
        art.person(57, '#6a7a2c', '#5a3a22', y=19)
    if stage >= 3:
        deck(110, 23, 30)
        hut(126, 23)
        for x in range(84, 111):
            art.dot(x, 19 + (x - 84) * 4 // 26 + (2 if 92 < x < 102 else 0), '#6a4a26')
        art.person(113, '#3266a8', '#c9c9c9', y=23)
        for x in (33, 100):
            art.box(x, 13, 2, 3, '#ffd24f')
        art.person(104, '#7a2f27')


def windport(art: HoldingCanvas, stage: int) -> None:
    """Boats leaving Wind Port."""
    art.sky('#e8a36a', '#f2c48a')
    art.hills([(0, 16), (12, 14), (20, 24), (34, 22), (44, 40)], '#8c4a36')
    art.box(44, 30, WIDTH - 44, HEIGHT - 30, '#2f7fae')
    for y in range(33, HEIGHT, 5):
        for x in range(50 + (y % 10), WIDTH, 22):
            art.box(x, y, 8, 1, '#5fb0d4')
    art.box(0, GROUND - 8, 46, HEIGHT, '#a8603f')
    art.house(4, 14, 11, '#d8c4a0', '#7a5a3a', '#6a4436', '#563428')
    art.box(40, 32, [20, 30, 42, 54][stage], 2, '#8a5a30')
    for x in range(42, 40 + [20, 30, 42, 54][stage], 9):
        art.box(x, 34, 2, 6, '#6a4226')

    def boat(x: int, y: int, sail: bool = True) -> None:
        """A small boat, with or without its sail."""
        art.box(x, y, 16, 3, '#6a4226')
        art.box(x + 2, y + 3, 12, 1, '#4a2f1a')
        if sail:
            art.box(x + 7, y - 10, 1, 10, '#4a2f1a')
            art.pen.polygon([(x + 8, y - 10), (x + 15, y - 3), (x + 8, y - 3)], fill='#f4efe0')

    art.person(36, '#3266a8', '#3f9a6a', y=32)
    boat(52, 39)
    if stage >= 1:
        boat(98, 36)
        art.house(22, 14, 10, '#d8c4a0', '#7a5a3a', '#4f5f6a', '#3f4d57')
    if stage >= 2:
        boat(78, 44, sail=False)
        for x in (60, 66):
            art.box(x, 27, 5, 5, '#9a6a36')
            art.box(x, 29, 5, 1, '#5a3a22')
        art.person(72, '#7a2f27', y=32)
    if stage >= 3:
        art.box(120, 31, 30, 7, '#5a3822')
        art.box(124, 38, 24, 2, '#3f2616')
        for mx in (128, 140):
            art.box(mx, 10, 1, 21, '#3f2616')
            art.box(mx - 5, 13, 11, 12, '#f4efe0')
            art.box(mx - 5, 18, 11, 1, '#cfc6ae')
        art.box(129, 8, 6, 3, '#a83a2a')
        art.box(90, 14, 6, 18, '#d8d2c2')
        art.box(89, 11, 8, 3, '#6a4436')
        art.box(91, 12, 4, 2, '#ffd24f')


def rapan(art: HoldingCanvas, stage: int) -> None:
    """A dig under the Behemoth's ribs at Rapan."""
    art.sky('#9fd0ea', '#d8e8e0')
    art.hills([(0, 30), (34, 24), (70, 32), (108, 22), (152, 30)], '#d3a95c')
    art.box(0, GROUND - 5, WIDTH, HEIGHT, '#e4c074')
    # The Behemoth's ribs: curved, on a spine.
    bone, shade = '#efe9d6', '#d3ccb2'
    for x, top, reach in ((46, 11, 9), (59, 7, 12), (74, 5, 13)):
        for side, c in ((-1, shade), (1, bone)):
            mid = 74 + side * (74 - x)
            art.pen.line(
                [
                    (74, top),
                    (mid + side * 2, top + 4),
                    (mid + side * reach // 2, top + 11),
                    (mid + side * reach // 2, top + 18),
                    (mid + side, GROUND - 6),
                ],
                fill=c,
                width=2,
            )
    for x in range(68, 82, 4):
        art.box(x, 3, 3, 4, bone)
    art.box(58, GROUND - 13, 20, 13, '#8a6a44')
    art.box(62, GROUND - 10, 12, 10, '#241a14')
    art.box(58, GROUND - 14, 20, 2, '#a8865a')

    def tent(x: int, c: str, shade: str) -> None:
        """A striped tent."""
        for i in range(9):
            art.box(x + 8 - i, GROUND - 9 + i, 2 * i + 2, 1, c if i % 3 else shade)
        art.box(x + 7, GROUND - 4, 4, 4, '#3a2a1c')

    tent(8, '#c8503c', '#a83a2a')
    art.person(30, '#a88a52', '#5a3a22')
    art.box(34, 32, 4, 2, '#c9ced2')
    if stage >= 1:
        tent(108, '#3c78a8', '#2c5c88')
        art.person(81, '#6a7a2c')
        art.box(59, GROUND - 16, 2, 3, '#ffd24f')
        art.box(75, GROUND - 16, 2, 3, '#ffd24f')
    if stage >= 2:
        art.house(126, 18, 13, '#e0c596', '#9a7a4c', '#b88c58', '#9a7040')
        for x in (86, 92):
            art.box(x, 36, 5, 4, '#9a6a36')
            art.box(x + 2, 37, 1, 2, '#ffd24f')
        art.person(100, '#7a2f27', '#c9c9c9')
    if stage >= 3:
        art.house(40, 10, 9, '#e0c596', '#9a7a4c', '#b88c58', '#9a7040', lit=False)
        art.box(132, 36, 10, 4, '#ffd24f')
        art.box(134, 34, 6, 2, '#ffe680')
        art.dot(136, 33, '#ffffff')
        for x in (2, 146):
            art.box(x, 24, 2, 16, '#6a8a3a')
            art.box(x - 4, 21, 10, 3, '#4f7a30')


def guild(art: HoldingCanvas, stage: int) -> None:
    """A guild hall that grows with its town."""
    art.sky('#8ecaf0', '#bae0f7')
    art.hills([(0, 30), (40, 27), (90, 31), (152, 26)], '#7f9a6a')
    art.box(0, GROUND, WIDTH, HEIGHT - GROUND, '#9a968c')
    for y in range(GROUND + 2, HEIGHT, 4):
        for x in range((y % 8), WIDTH, 10):
            art.box(x, y, 6, 2, '#87837a')
    x, w = 52, 46
    floors = [1, 2, 2, 3][stage]
    h = 8 + floors * 7
    y = GROUND - h
    art.box(x, y, w, h, '#e6d3a8')
    for i in range(floors + 1):
        art.box(x, y + i * 7, w, 1, '#5a3822')
    for bx in (x, x + 14, x + w - 15, x + w - 1):
        art.box(bx, y, 1, h, '#5a3822')
    for i in range(floors):
        for wx in (x + 5, x + w - 9):
            art.box(wx, y + 3 + i * 7, 4, 3, '#ffd24f')
    art.roof(x, y - 7, w, 7, '#3f6a8a', '#31566f')
    art.box(x + 18, GROUND - 10, 10, 10, '#4a2f1a')
    art.box(x + 22, GROUND - 10, 1, 10, '#2c1a0e')
    # Crossed swords over the door.
    for i in range(6):
        art.dot(x + 20 + i, GROUND - 17 + i, '#6a6f74')
        art.dot(x + 25 - i, GROUND - 17 + i, '#6a6f74')
    art.box(38, 27, 10, 9, '#8a5a30')
    for px, py in ((40, 29), (44, 30), (41, 33)):
        art.box(px, py, 2, 2, '#f4efe0')
    art.box(42, 36, 2, 4, '#5a3822')
    art.person(30, '#3266a8', '#5a3a22')
    if stage >= 1:
        art.person(104, '#6a7a2c')
        art.box(108, 28, 1, 12, '#c9ced2')
        art.house(8, 16, 12, '#d8c4a0', '#7a5a3a', '#8a4a2c', '#6e3820')
    if stage >= 2:
        for fx in (x - 3, x + w + 2):
            art.box(fx, y - 4, 1, h + 4, '#5a3822')
        art.box(x - 10, y - 4, 7, 10, '#a83a2a')
        art.box(x + w + 3, y - 4, 7, 10, '#a83a2a')
        art.person(116, '#7a2f27', '#d8d0a0')
    if stage >= 3:
        art.house(122, 22, 14, '#d8c4a0', '#7a5a3a', '#6a4436', '#563428')
        art.box(x + w // 2, y - 15, 1, 8, '#5a3822')
        art.box(x + w // 2 + 1, y - 15, 8, 5, '#ffd24f')
        art.person(22, '#6a3a8a', '#c9c9c9')


def zanoba(art: HoldingCanvas, stage: int) -> None:
    """A workshop filling with figurines."""
    art.box(0, 0, WIDTH, HEIGHT, '#6f6a78')
    for y in range(0, GROUND, 6):
        for x in range((y // 6 % 2) * 7, WIDTH, 14):
            art.box(x, y, 13, 5, '#7b7684')
    art.box(0, GROUND, WIDTH, HEIGHT - GROUND, '#8a5f3a')
    for x in range(0, WIDTH, 12):
        art.box(x, GROUND, 1, HEIGHT - GROUND, '#73492a')
    art.box(126, 5, 18, 14, '#3a2418')
    art.box(128, 7, 14, 10, '#ffd98a')
    art.box(134, 7, 1, 10, '#3a2418')

    def figure(x: int, y: int, robe: str, hat: str) -> None:
        """A figurine of a mage."""
        art.box(x + 1, y - 7, 3, 1, hat)
        art.box(x, y - 6, 5, 1, hat)
        art.box(x + 1, y - 5, 3, 2, '#f2c79c')
        art.box(x + 1, y - 3, 3, 2, robe)
        art.box(x, y - 1, 5, 1, '#d8d2c2')

    looks = [('#3c78c8', '#2c4c88'), ('#c8503c', '#8a2f22'), ('#4f9a4a', '#33702f'), ('#c8a03c', '#8a6a22')]
    shelves = [(8, 16), (8, 28), (42, 16), (42, 28)][: stage + 1]
    for i, (sx, sy) in enumerate(shelves):
        art.box(sx, sy, 30, 2, '#5a3822')
        for n in range(3 + (1 if stage >= 2 else 0)):
            figure(sx + 2 + n * 7, sy, *looks[(i + n) % 4])
    art.box(80, 30, 30, 3, '#a9773f')
    for x in (82, 106):
        art.box(x, 33, 3, 9, '#6a4226')
    figure(91, 30, '#c9a27a', '#b8906a')
    art.box(101, 27, 5, 3, '#c9ced2')
    art.person(73, '#3f5a8a', '#b8a060', y=43)
    if stage >= 1:
        art.box(112, 35, 10, 7, '#9a6a36')
        art.box(112, 37, 10, 1, '#5a3822')
        art.box(70, 6, 2, 3, '#ffd24f')
    if stage >= 2:
        art.person(113, '#c9c0b0', '#c8503c', y=46)
    if stage >= 3:
        # A statue taller than a person, on a plinth: an original mage.
        art.box(128, 40, 16, 3, '#d8d2c2')
        art.box(131, 24, 10, 16, '#b87a4a')
        art.box(133, 21, 6, 5, '#d8a070')
        art.box(129, 20, 14, 2, '#8a5a34')
        art.box(132, 16, 8, 4, '#8a5a34')
        art.box(142, 22, 2, 18, '#a8a29a')
        art.box(141, 20, 4, 3, '#ffd24f')


# Each holding's scene, by the holding's id.
SCENES: dict[str, Callable[[HoldingCanvas, int], None]] = {
    'buena_farm': buena,
    'forest_lumber': forest,
    'wind_port_boats': windport,
    'rapan_dig': rapan,
    'adventurer_guild': guild,
    'zanoba_workshop': zanoba,
}
