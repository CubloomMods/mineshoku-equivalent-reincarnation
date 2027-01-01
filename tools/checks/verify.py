"""Reproducibility gate: regenerate every generated file in a scratch copy and fail if it differs from the committed one.

Run from anywhere:  python -m tools.checks.verify
Exit code 0 = committed generated files are exactly what the generators produce."""

import sys

from tools.checks.verifier import Verifier
from tools.core.constants.paths import ROOT

# Every generator and the paths (globs, relative to the repo root) it owns.
# NOT covered: tools/features/interface/* (it needs the cached mod jar or art tooling); rerun it by hand.
DEFAULT_GENERATORS = (
    (
        'packwright build',
        (
            'pack/overrides/config/ftbquests',
            'pack/overrides/kubejs/assets/kubejs/textures/gui/quests/bg_*.png',
            'pack/overrides/config/equivalent_access/economy',
            'pack/overrides/config/equivalent_access/skills',
            'pack/overrides/kubejs/assets/skill_icons',
            'pack/overrides/kubejs/assets/minecraft/models',
            'pack/overrides/kubejs/assets/minecraft/atlases',
        ),
    ),
    (
        'tools.features.economy.build',
        (
            'pack/overrides/config/equivalent_access/compasses',
            'pack/overrides/config/equivalent_access/bestiary',
            'pack/overrides/config/equivalent_access/chronicle',
            'pack/overrides/config/equivalent_access/rewards',
        ),
    ),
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
