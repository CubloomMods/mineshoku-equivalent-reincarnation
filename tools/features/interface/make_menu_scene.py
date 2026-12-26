"""Original procedural menu scene (2560x1080, no text, no hard circles so any stretch looks natural).
Output: pack/overrides/config/fancymenu/assets/mineshoku_menu_bg.png"""

import math
import os
import random
from collections.abc import Callable

from PIL import Image, ImageDraw, ImageFilter


def main() -> None:
    """Run the tool; the module doc string says what it does."""
    random.seed(2026)
    W, H = 2560, 1080
    OUT = 'pack/overrides/config/fancymenu/assets'
    os.makedirs(OUT, exist_ok=True)

    def lerp(a: tuple, b: tuple, t: float) -> tuple:
        """A colour part of the way between two colours."""
        return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

    # ---- sky
    img = Image.new('RGB', (W, H))
    d = ImageDraw.Draw(img)
    stops = [
        (0.0, (6, 7, 28)),
        (0.40, (30, 22, 78)),
        (0.62, (96, 52, 120)),
        (0.78, (208, 110, 116)),
        (0.90, (255, 186, 120)),
    ]
    for y in range(H):
        t = y / H
        for i in range(len(stops) - 1):
            if stops[i][0] <= t <= stops[i + 1][0]:
                u = (t - stops[i][0]) / (stops[i + 1][0] - stops[i][0])
                d.line([(0, y), (W, y)], fill=lerp(stops[i][1], stops[i + 1][1], u))
                break
        else:
            d.line([(0, y), (W, y)], fill=stops[-1][1])

    d = ImageDraw.Draw(img, 'RGBA')
    for _ in range(900):
        x, y = random.randrange(W), random.randrange(int(H * 0.55))
        a = int(230 * (1 - y / (H * 0.55)) ** 0.8) + 20
        s = random.choice([1, 1, 2, 2, 3])
        d.ellipse([x, y, x + s, y + s], fill=(255, 255, 240, min(a, 255)))

    def glow(layer_fn: Callable, blur: float, base: Image.Image = img) -> None:
        """Draws something blurred over an image, to make it shine."""
        L = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        layer_fn(ImageDraw.Draw(L))
        L = L.filter(ImageFilter.GaussianBlur(blur))
        base.paste(L, (0, 0), L)

    # ---- aurora ribbons
    def aurora(dr: ImageDraw.ImageDraw) -> None:
        """Draws the coloured lights in the sky."""
        for k, col in enumerate([(80, 255, 190, 70), (110, 170, 255, 60), (190, 120, 255, 55)]):
            pts_top, pts_bot = [], []
            for x in range(0, W + 40, 40):
                y0 = 160 + k * 90 + 70 * math.sin(x / 330 + k * 1.7) + 30 * math.sin(x / 90 + k)
                pts_top.append((x, y0))
                pts_bot.append((x, y0 + 120 + 40 * math.sin(x / 210 + k)))
            dr.polygon(pts_top + pts_bot[::-1], fill=col)

    glow(aurora, 38)

    # ---- moon (soft, large, low-right) and halo
    MX, MY = 1900, 330

    def halo(dr: ImageDraw.ImageDraw) -> None:
        """Draws the soft ring around the moon."""
        dr.ellipse([MX - 220, MY - 220, MX + 220, MY + 220], fill=(255, 235, 200, 90))

    glow(halo, 70)
    d = ImageDraw.Draw(img, 'RGBA')
    d.ellipse([MX - 78, MY - 78, MX + 78, MY + 78], fill=(255, 247, 225, 255))
    for cx, cy, r in [(MX - 20, MY - 25, 18), (MX + 30, MY + 20, 12), (MX - 35, MY + 28, 9)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(235, 224, 200, 255))

    # ---- floating islands
    def island(cx: float, cy: float, scale: float, towers: int = True) -> None:
        """Draws one floating island with towers."""
        w = int(230 * scale)
        top = cy
        # underside rock
        pts = [(cx - w, top), (cx + w, top)]
        n = 7
        for i in range(n + 1):
            x = cx + w - (2 * w) * i / n
            depth = (1 - abs((i / n) - 0.5) * 2) ** 1.2 * 210 * scale + random.randint(-10, 10) * scale
            pts.append((x, top + 14 * scale + depth))
        d.polygon(pts, fill=(28, 22, 52, 255))
        # grass cap
        d.polygon(
            [
                (cx - w, top),
                (cx + w, top),
                (cx + w - 14 * scale, top + 20 * scale),
                (cx - w + 14 * scale, top + 20 * scale),
            ],
            fill=(36, 70, 70, 255),
        )
        if towers:
            for _k, (dx, h) in enumerate([(-0.45, 70), (-0.1, 130), (0.3, 90)]):
                bx = cx + dx * w
                bw = 26 * scale
                d.rectangle([bx - bw / 2, top - h * scale, bx + bw / 2, top], fill=(22, 18, 44, 255))
                d.polygon(
                    [
                        (bx - bw / 2 - 4 * scale, top - h * scale),
                        (bx, top - (h + 42) * scale),
                        (bx + bw / 2 + 4 * scale, top - h * scale),
                    ],
                    fill=(40, 28, 70, 255),
                )
                for wy in range(int(top - h * scale + 14 * scale), int(top - 8 * scale), int(22 * scale) or 1):
                    d.rectangle([bx - 3 * scale, wy, bx + 3 * scale, wy + 7 * scale], fill=(255, 205, 110, 230))

        # magic glow under island
        def g(dr: ImageDraw.ImageDraw) -> None:
            """Draws the light of the island's windows."""
            dr.ellipse([cx - w * 0.5, top + 150 * scale, cx + w * 0.5, top + 230 * scale], fill=(120, 200, 255, 45))

        glow(g, 60)

    island(520, 300, 0.9)
    island(1250, 210, 0.6)
    island(2150, 560, 0.5)
    d = ImageDraw.Draw(img, 'RGBA')

    # ---- mountains (3 layers)
    def ridge(base_y: float, amp: int, rough: float, seed: int) -> list:
        """The outline of a mountain range; the same seed gives the same shape."""
        random.seed(seed)
        pts = [(0, base_y + random.randint(-amp, amp)), (W, base_y + random.randint(-amp, amp))]

        def mid(a: tuple, b: tuple, a_amp: float, depth: int) -> list:
            """Makes a line jagged by moving its middle point, over and over."""
            if depth == 0:
                return [a, b]
            m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + random.uniform(-a_amp, a_amp))
            return mid(a, m, a_amp * rough, depth - 1)[:-1] + mid(m, b, a_amp * rough, depth - 1)

        return mid(pts[0], pts[1], amp, 8)

    for base, amp, col, haze in [
        (640, 150, (88, 60, 120), 0.35),
        (730, 120, (52, 36, 88), 0.22),
        (820, 90, (30, 22, 60), 0.1),
    ]:
        peaks = ridge(base, amp, 0.55, int(base))
        d.polygon(peaks + [(W, H), (0, H)], fill=col + (255,))
        hz = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(hz).polygon(peaks + [(W, H), (0, H)], fill=(255, 170, 130, int(255 * haze * 0.35)))
        img.paste(hz, (0, 0), hz)
    d = ImageDraw.Draw(img, 'RGBA')

    # ---- foreground hill with a town
    random.seed(5)
    hill = []
    for x in range(0, W + 20, 20):
        hill.append((x, 880 + 60 * math.sin(x / 520 + 0.6) + 30 * math.sin(x / 170)))
    d.polygon(hill + [(W, H), (0, H)], fill=(14, 12, 32, 255))
    for x0 in range(1250, 2300, 70):
        yb = 880 + 60 * math.sin(x0 / 520 + 0.6) + 30 * math.sin(x0 / 170)
        h = random.randint(34, 76)
        w = random.randint(34, 52)
        d.rectangle([x0, yb - h, x0 + w, yb + 6], fill=(22, 17, 44, 255))
        d.polygon(
            [(x0 - 6, yb - h), (x0 + w / 2, yb - h - random.randint(22, 38)), (x0 + w + 6, yb - h)],
            fill=(36, 24, 62, 255),
        )
        for wx in range(x0 + 8, x0 + w - 6, 14):
            if random.random() < 0.7:
                d.rectangle([wx, yb - h + 12, wx + 6, yb - h + 22], fill=(255, 198, 100, 235))
    # the guild tower with a glowing crystal
    tx, ty = 1720, 700
    d.rectangle([tx - 24, ty, tx + 24, 900], fill=(20, 16, 40, 255))
    d.polygon([(tx - 34, ty), (tx, ty - 80), (tx + 34, ty)], fill=(40, 28, 70, 255))
    for wy in range(ty + 24, 880, 40):
        d.rectangle([tx - 4, wy, tx + 4, wy + 14], fill=(255, 205, 110, 240))

    def crystal(dr: ImageDraw.ImageDraw) -> None:
        """Draws one glowing crystal."""
        dr.ellipse([tx - 60, ty - 190, tx + 60, ty - 70], fill=(120, 230, 255, 160))

    glow(crystal, 22)
    d = ImageDraw.Draw(img, 'RGBA')
    d.polygon([(tx, ty - 150), (tx + 14, ty - 118), (tx, ty - 86), (tx - 14, ty - 118)], fill=(190, 245, 255, 255))
    # fireflies / mana motes
    for _ in range(120):
        x, y = random.randrange(W), random.randrange(620, 1060)
        r = random.choice([2, 2, 3, 4])
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 230, 150, random.randint(80, 200)))
    # readability: darken the left third softly (menu column) and the bottom
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    for x in range(int(W * 0.42)):
        od.line([(x, 0), (x, H)], fill=(5, 5, 18, int(170 * (1 - x / (W * 0.42)) ** 1.5)))
    img = Image.alpha_composite(img.convert('RGBA'), ov).convert('RGB')
    img.save(OUT + '/mineshoku_menu_bg.png')
    print('scene ok')


if __name__ == '__main__':
    main()
