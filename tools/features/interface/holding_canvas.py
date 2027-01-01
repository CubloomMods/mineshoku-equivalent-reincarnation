"""The 152x52 picture a holding's page shows, and the shapes every scene shares."""

from PIL import Image, ImageDraw

WIDTH = 152
HEIGHT = 52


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
