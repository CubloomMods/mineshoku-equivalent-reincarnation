"""The shapes, dial marks and needles a compass face can take."""

from enum import Enum


class CaseShape(Enum):
    """The outline of a compass case."""

    ROUND = 'round'  # A plain circle.
    GUARD = 'guard'  # A four-lobed sword guard.
    SHELL = 'shell'  # A tortoise shell's hexagon.
    LEAF = 'leaf'  # A ring of leaf points.
    RIBS = 'ribs'  # A ring of bones.
    STAR = 'star'  # An eight-pointed star.
    STELE = 'stele'  # An eight-sided stone.
    GATE = 'gate'  # An arched stone doorway.
    HORNS = 'horns'  # A horned head.
    JAGGED = 'jagged'  # Rough broken wood.
    GEAR = 'gear'  # A toothed wheel.


class DialMark(Enum):
    """The sign painted on a dial."""

    SLASH = 'slash'  # One cut.
    WAVES = 'waves'  # Three lines of water.
    CROSS = 'cross'  # Two cuts.
    HEX = 'hex'  # The plates of a shell.
    PAWS = 'paws'  # Two paw prints.
    DUNES = 'dunes'  # Sand under a sun.
    CIRCLE = 'circle'  # A magic circle.
    SEVEN = 'seven'  # Seven marks in a ring.
    SPIRAL = 'spiral'  # A way down.
    EYE = 'eye'  # A slit eye.


class NeedleKind(Enum):
    """The form of a compass needle."""

    BLADE = 'blade'  # A sword with a gold guard.
    POINT = 'point'  # A plain pointer.
