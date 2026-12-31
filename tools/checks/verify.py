"""Reproducibility gate: regenerate every generated file in a scratch copy and fail if it differs from the committed one.

Run from anywhere:  python -m tools.checks.verify
Exit code 0 = committed generated files are exactly what the generators produce."""

import sys

from tools.checks.verifier import Verifier
from tools.core.constants.paths import ROOT

# Every generator and the paths (globs, relative to the repo root) it owns.
# NOT covered: tools/features/progression/quest_theme.py and tools/features/interface/* (they need the cached mod jar or art tooling); rerun them by hand.
DEFAULT_GENERATORS = (
    (
        'tools.features.progression.build',
        (
            'pack/overrides/config/ftbquests',
            'pack/overrides/config/equivalent_access',
            'pack/overrides/kubejs/assets/kubejs/textures/gui/quests/bg_*.png',
        ),
    ),
    ('tools.features.shops.make_library', ('pack/overrides/config/equivalent_access/shops/library.json',)),
    ('tools.features.places.make_locator', ('pack/overrides/config/equivalent_access/shops/locator.json',)),
    ('tools.features.shops.make_training', ('pack/overrides/config/equivalent_access/shops/training.json',)),
    ('tools.features.progression.outline', ('docs/QUEST_BOOK.md',)),
    (
        'packwright landmarks ship',
        (
            'pack/overrides/config/steadings/landmarks',
            'pack/overrides/config/steadings/templates',
            'pack/overrides/config/steadings/loot_tables',
        ),
    ),
)


def main() -> int:
    """Regenerates the pack in a scratch copy and fails on any difference from the committed files."""
    report = Verifier(ROOT, DEFAULT_GENERATORS).run()
    for line in report.failed_generators:
        print('GENERATOR FAILED', line)
    for line in report.differences:
        print('STALE', line)
    print('verify: OK' if report.ok else 'verify: FAILED (regenerate and commit, or fix the generator)')
    return 0 if report.ok else 1


if __name__ == '__main__':
    sys.exit(main())
