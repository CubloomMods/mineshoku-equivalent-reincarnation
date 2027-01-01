"""What one compass looks like."""

from dataclasses import dataclass

from tools.core.constants.compass import CaseShape, DialMark, NeedleKind
from tools.features.interface.codex_art import Colour


@dataclass(frozen=True)
class CompassFace:
    """The choices that draw one place's compass."""

    # The place's id without its namespace; the mod looks for the pictures under this name.
    look: str
    # The outline of the case.
    shape: CaseShape
    # The colour of the case.
    case: Colour
    # The colour of the dial.
    dial: Colour
    # The colour of the sign, and of the rank plate.
    ink: Colour
    # The sign on the dial.
    mark: DialMark
    # The colour of the needle's tip.
    tip: Colour
    # The form of the needle.
    needle: NeedleKind = NeedleKind.POINT
    # A labyrinth's rank letter, or None for a place without one.
    rank: str | None = None
