"""The colours of one day in the first water ball scene."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Day:
    """How the room, the sky and the child's clothes look."""

    # The sky, also seen through the window and any hole.
    sky: str
    # The plaster of the room.
    wall: str
    # The floorboards.
    floor: str
    # The child's tunic.
    tunic: str
    # The band across the tunic.
    sash: str
    # Where the sun stands and its colour; None shows the moon.
    sun: tuple[int, int, str] | None

    @property
    def night(self) -> bool:
        """Whether the sun is down."""
        return self.sun is None


# The first try.
MORNING = Day('#c4e6f8', '#ead9b0', '#a9773f', '#3f7a9a', '#e8c860', (116, 24, '#ffe15a'))
# Some days later.
NOON = Day('#7fc4f0', '#e6d3a8', '#a9773f', '#4f8a4a', '#e8c860', (134, 5, '#ffe15a'))
# Weeks later.
SUNSET = Day('#f0a468', '#deb886', '#9a6a38', '#a84a3a', '#f0d080', (134, 30, '#ffd080'))
# Months later.
NIGHT = Day('#1c2348', '#8f8272', '#5f4630', '#8c9ad0', '#c8d0f0', None)
