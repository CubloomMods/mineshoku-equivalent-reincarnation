"""The 152x52 picture a holding's page shows, and the shapes every scene shares."""

from PIL import Image, ImageDraw

WIDTH = 152
HEIGHT = 52
GROUND = 40


class HoldingCanvas:
    """One picture being painted in flat pixel art."""

    def __init__(self) -> None:
        """Starts an empty picture."""
        self.image = Image.new('RGB', (WIDTH, HEIGHT))
        self.pen = ImageDraw.Draw(self.image)

    def box(self, x: int, y: int, w: int, h: int, color: str) -> None:
        """Fills a rectangle; an empty one draws nothing."""
        if w > 0 and h > 0:
            self.pen.rectangle([x, y, x + w - 1, y + h - 1], fill=color)

    def dot(self, x: int, y: int, color: str) -> None:
        """Paints one pixel."""
        self.pen.point((x, y), fill=color)

    def sky(self, top: str, low: str, sun: bool = True, cloud: bool = True) -> None:
        """Paints a two-band sky with an optional sun and two clouds."""
        self.box(0, 0, WIDTH, 18, top)
        self.box(0, 18, WIDTH, HEIGHT - 18, low)
        if sun:
            self.box(138, 3, 7, 7, '#ffe15a')
        if cloud:
            for x, y in ((13, 5), (91, 9)):
                self.box(x + 4, y - 2, 7, 2, '#ffffff')
                self.box(x, y, 15, 3, '#ffffff')

    def hills(self, points: list[tuple[int, int]], color: str) -> None:
        """Fills the land under a line of points."""
        self.pen.polygon([(0, HEIGHT), *points, (WIDTH, HEIGHT)], fill=color)

    def roof(self, x: int, y: int, w: int, h: int, color: str, shade: str) -> None:
        """Paints a pitched roof over a wall of width `w`."""
        for i in range(h):
            inset = (h - 1 - i) * 2
            self.box(x - 2 + inset, y + i, w + 4 - inset * 2, 1, color if i % 2 else shade)

    def house(self, x: int, w: int, h: int, wall: str, trim: str, roof: str, shade: str, lit: bool = True) -> None:
        """Paints a house standing on the ground."""
        y = GROUND - h
        self.box(x, y, w, h, wall)
        self.box(x, y, 1, h, trim)
        self.box(x + w - 1, y, 1, h, trim)
        self.roof(x, y - 6, w, 6, roof, shade)
        self.box(x + w // 2 - 2, GROUND - 6, 5, 6, '#3a2418')
        if lit:
            self.box(x + 3, y + 3, 3, 3, '#ffd24f')
            if w > 16:
                self.box(x + w - 6, y + 3, 3, 3, '#ffd24f')

    def person(self, x: int, shirt: str, hair: str = '#e8892c', y: int = GROUND) -> None:
        """Paints a small person standing at `y`."""
        self.box(x, y - 10, 4, 2, hair)
        self.box(x, y - 8, 4, 2, '#f2c79c')
        self.box(x, y - 6, 4, 4, shirt)
        self.box(x, y - 2, 1, 2, '#33231a')
        self.box(x + 3, y - 2, 1, 2, '#33231a')
