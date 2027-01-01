"""Writes each place's own compass into the KubeJS resource pack.

A place without pictures shows Equivalent Access's plain compass.
Run from the repository root:  python -m tools.features.interface.make_compasses
"""

from pathlib import Path

from tools.core.constants.compass import CaseShape, DialMark, NeedleKind
from tools.core.constants.paths import OVERRIDES
from tools.features.interface.codex_art import Colour
from tools.features.interface.compass_art import layers
from tools.features.interface.compass_face import CompassFace

# Where the mod looks for a compass's pictures.
FOLDER = OVERRIDES / 'kubejs' / 'assets' / 'equivalent_access' / 'textures' / 'item' / 'compass'
_CREAM: Colour = (236, 220, 180)
_STONE: Colour = (150, 140, 128)


def _school(look: str, case: Colour, dial: Colour, ink: Colour, mark: DialMark, tip: Colour) -> CompassFace:
    """A sword school: the guard case and blade needle, in the style's colour."""
    return CompassFace(look, CaseShape.GUARD, case, dial, ink, mark, tip, NeedleKind.BLADE)


def _labyrinth(rank: str, metal: Colour) -> CompassFace:
    """A labyrinth: the stone gate, with its rank in its own metal."""
    return CompassFace(
        f'labyrinth_{rank.lower()}', CaseShape.GATE, _STONE, (62, 50, 44), metal, DialMark.SPIRAL, metal, rank=rank
    )


def _dragon(look: str, case: Colour, eye: Colour, shape: CaseShape = CaseShape.HORNS) -> CompassFace:
    """A dragon's ground: the horned case and a slit eye."""
    return CompassFace(look, shape, case, (44, 30, 28), eye, DialMark.EYE, _CREAM)


FACES: tuple[CompassFace, ...] = (
    _school('sword_god_dojo', (184, 58, 42), _CREAM, (214, 120, 100), DialMark.SLASH, (236, 236, 240)),
    _school('water_god_dojo', (58, 112, 190), (206, 228, 240), (74, 140, 200), DialMark.WAVES, (150, 205, 250)),
    _school('north_god_dojo', (118, 82, 168), (224, 212, 236), (146, 110, 190), DialMark.CROSS, (196, 160, 240)),
    CompassFace(
        'migurd_village', CaseShape.SHELL, (112, 128, 76), (196, 180, 128), (104, 100, 60), DialMark.HEX, (64, 124, 214)
    ),
    CompassFace(
        'doldia_village', CaseShape.LEAF, (78, 138, 62), (214, 196, 150), (120, 82, 46), DialMark.PAWS, (226, 142, 48)
    ),
    CompassFace('rapan', CaseShape.RIBS, (232, 222, 196), (224, 184, 112), (160, 112, 60), DialMark.DUNES, (184, 58, 42)),
    CompassFace(
        'ranoa_university', CaseShape.STAR, (184, 136, 48), (52, 44, 84), (138, 108, 216), DialMark.CIRCLE, (232, 192, 96)
    ),
    CompassFace('dragon_monument', CaseShape.STELE, _STONE, (92, 86, 82), (232, 192, 96), DialMark.SEVEN, (220, 72, 56)),
    _labyrinth('E', (150, 104, 62)),
    _labyrinth('D', (196, 112, 70)),
    _labyrinth('C', (172, 176, 184)),
    _labyrinth('B', (214, 224, 232)),
    _labyrinth('A', (236, 192, 76)),
    _labyrinth('S', (110, 214, 220)),
    _dragon('red_dragon', (184, 58, 42), (240, 190, 60)),
    _dragon('blue_dragon', (52, 96, 184), (120, 210, 240)),
    _dragon('earth_dragon', (138, 104, 60), (150, 190, 70)),
    _dragon('snow_dragon', (218, 232, 240), (90, 170, 220)),
    _dragon('snow_drake', (150, 170, 186), (240, 244, 248), CaseShape.ROUND),
    CompassFace('goblin_village', CaseShape.JAGGED, (122, 88, 50), (112, 142, 66), (62, 82, 38), DialMark.CROSS, _CREAM),
    CompassFace(
        'artificer_workshop', CaseShape.GEAR, (184, 112, 70), (214, 196, 150), (110, 78, 52), DialMark.CIRCLE,
        (96, 180, 220),
    ),
)  # fmt: skip


def write(folder: Path) -> int:
    """Writes the three pictures of every compass, and returns how many compasses."""
    for face in FACES:
        target = folder / face.look
        target.mkdir(parents=True, exist_ok=True)
        for name, picture in layers(face).items():
            picture.save(target / f'{name}.png')
    return len(FACES)


def main() -> None:
    """Writes the compasses into the pack."""
    print(f'{write(FOLDER)} compasses')


if __name__ == '__main__':
    main()
