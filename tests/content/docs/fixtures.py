import re
from pathlib import Path

from tools.core.constants.paths import ROOT

CURRENT = [ROOT / 'README.md', ROOT / 'PLAN.md', ROOT / 'CHANGELOG.md', ROOT / 'tools' / 'README.md'] + [
    p for p in sorted((ROOT / 'docs').glob('*.md'))
]


GENERATED = {
    'QUEST_BOOK.md',
    'MOD_INVENTORY.md',
}  # written by tools; the first lists chapters, the second the rejected mods


REMOVED = re.compile(
    r'\b(Create|Mekanism|Industrial Foregoing|Titanium|Mystical Agriculture|Cucumber|AE2|Applied Energistics|GuideME|'
    r'Flux Networks|Pipez)\b|\b(ae2|mekanism|industrialforegoing|mysticalagriculture|fluxnetworks|pipez):'
)


EXPLAINS_REMOVAL = re.compile(r'removed|no longer|rejected|earlier|older|52-mod|machine mods|history|was|were', re.I)


NOT_THE_MOD = re.compile(r'Create Custom Profile|Create one back|Create a ')


def lines(path: Path) -> object:
    """The lines of a document."""
    return path.read_text(encoding='utf-8').splitlines()
