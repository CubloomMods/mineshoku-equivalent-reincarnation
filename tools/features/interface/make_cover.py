"""Procedural, original cover art (no third-party artwork). Output: assets/cover.png (1024x1024) + assets/logo.png (512x512)."""

import math
import random

from PIL import Image, ImageDraw, ImageFilter, ImageFont


def main() -> None:
    """Run the tool; the module doc string says what it does."""
    random.seed(7)
    W = H = 1024
    img = Image.new('RGB', (W, H))
    px = img.load()
    assert px is not None
    for y in range(H):
        t = y / H
        for x in range(W):
            r = int(14 + 60 * t**1.6)
            g = int(10 + 40 * t**1.4)
            b = int(42 + 120 * t**1.2)
            px[x, y] = (r, g, b)
    d = ImageDraw.Draw(img, 'RGBA')
    for _ in range(260):  # stars
        x, y = random.randrange(W), random.randrange(int(H * 0.6))
        a = random.randint(80, 230)
        s = random.choice([1, 1, 2])
        d.ellipse([x, y, x + s, y + s], fill=(255, 255, 235, a))
    # moon
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([700, 90, 900, 290], fill=(255, 240, 200, 160))
    glow = glow.filter(ImageFilter.GaussianBlur(40))
    img.paste(glow, (0, 0), glow)
    d = ImageDraw.Draw(img, 'RGBA')
    d.ellipse([740, 130, 860, 250], fill=(255, 248, 225, 255))
    # magic circle
    cx, cy = 512, 470

    def ring(r: int, w: int, col: tuple) -> None:
        """Draws one circle of the emblem."""
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=w)

    gold = (255, 205, 90, 235)
    cyan = (120, 220, 255, 220)
    for r, w, c in [(330, 4, gold), (318, 2, gold), (250, 3, cyan), (170, 3, gold)]:
        ring(r, w, c)
    for k in range(72):
        angle = k * math.pi / 36
        r1, r2 = 318, 300 if k % 2 else 292
        d.line(
            [
                cx + r1 * math.cos(angle),
                cy + r1 * math.sin(angle),
                cx + r2 * math.cos(angle),
                cy + r2 * math.sin(angle),
            ],
            fill=gold,
            width=2,
        )
    for k in range(12):
        angle = k * math.pi / 6
        tx, ty = cx + 284 * math.cos(angle), cy + 284 * math.sin(angle)
        d.line([tx - 8, ty, tx + 8, ty], fill=cyan, width=3)
        d.line([tx, ty - 10, tx, ty + 10], fill=cyan, width=3)
    for off in (0, math.pi / 6):
        pts = [
            (
                cx + 250 * math.cos(off + k * 2 * math.pi / 3 - math.pi / 2),
                cy + 250 * math.sin(off + k * 2 * math.pi / 3 - math.pi / 2),
            )
            for k in range(3)
        ]
        d.polygon(pts, outline=cyan, width=3)

    # isometric block-city silhouette (EMC empire)
    def iso(x: float, y: float, s: float, top: tuple, left: tuple, right: tuple) -> None:
        """Draws one block seen at an angle."""
        d.polygon([(x, y), (x + s, y + s / 2), (x, y + s), (x - s, y + s / 2)], fill=top)
        d.polygon([(x - s, y + s / 2), (x, y + s), (x, y + 2 * s), (x - s, y + 1.5 * s)], fill=left)
        d.polygon([(x + s, y + s / 2), (x, y + s), (x, y + 2 * s), (x + s, y + 1.5 * s)], fill=right)

    base = 700
    for _i, (dx, dy, h) in enumerate(
        [(-200, 40, 3), (-100, 10, 5), (0, 0, 7), (100, 15, 4), (200, 45, 2), (-300, 90, 1), (300, 95, 2)]
    ):
        for lv in range(h):
            iso(512 + dx, base + dy - lv * 42, 42, (70, 80, 120, 255), (35, 40, 70, 255), (50, 58, 92, 255))
        iso(512 + dx, base + dy - h * 42, 42, (255, 215, 110, 255), (190, 140, 60, 255), (220, 165, 80, 255))
    # beams of EMC
    for dx in (-100, 0, 100):
        d.line([(512 + dx, base - 300), (512 + dx, 120)], fill=(120, 230, 255, 70), width=10)
    # ground fade
    fade = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fade)
    for y in range(780, H):
        fd.line([(0, y), (W, y)], fill=(6, 6, 18, int(255 * (y - 780) / 244)))
    img.paste(fade, (0, 0), fade)
    d = ImageDraw.Draw(img, 'RGBA')

    def font(sz: int, bold: bool = True) -> ImageFont.ImageFont | ImageFont.FreeTypeFont:
        """The first installed font that fits, or Pillow's plain one."""
        for f in ('C:/Windows/Fonts/georgiab.ttf', 'C:/Windows/Fonts/segoeuib.ttf', 'C:/Windows/Fonts/arialbd.ttf'):
            try:
                return ImageFont.truetype(f, sz)
            except Exception:
                pass
        return ImageFont.load_default()

    def center(
        text: str, y: float, f: ImageFont.ImageFont | ImageFont.FreeTypeFont, fill: tuple, shadow: bool = True
    ) -> None:
        """Writes text centred on the image, with a shadow."""
        w = d.textlength(text, font=f)
        if shadow:
            d.text(((W - w) / 2 + 3, y + 3), text, font=f, fill=(0, 0, 0, 200))
        d.text(((W - w) / 2, y), text, font=f, fill=fill)

    center('MINESHOKU', 812, font(96), (255, 222, 130, 255))
    center('EQUIVALENT REINCARNATION', 918, font(40), (170, 230, 255, 255))
    center(
        'Reborn into a world of magic. Build an empire through equivalent exchange.',
        972,
        font(21, False),
        (235, 235, 245, 255),
        False,
    )
    img.save('assets/cover.png')
    img.resize((512, 512), Image.Resampling.LANCZOS).save('assets/logo.png')
    print('ok')


if __name__ == '__main__':
    main()
