"""What one holding's page shows, still or moving."""

from collections.abc import Callable
from dataclasses import dataclass

from tools.features.interface.holding_canvas import HoldingCanvas


@dataclass(frozen=True)
class HoldingScene:
    """One holding's pictures."""

    # Paints a stage from 0 to 3 at one frame of the loop.
    draw: Callable[[HoldingCanvas, int, int], None]
    # Pictures in the loop; 1 is a still.
    frames: int = 1
    # Game ticks each picture stays.
    frametime: int = 1
