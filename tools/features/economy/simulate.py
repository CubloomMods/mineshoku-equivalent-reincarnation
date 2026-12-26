"""When can an adventuring player afford the Library? python -m tools.features.economy.simulate [--rewards]

Model: an online player earns the base income plus the generators they own (passive), plus what they bring home from mining, fighting
and relic hunts (active, see ACTIVE_STAGES). They always buy the generator unit with the best payback. `hours_to_afford(price)` picks
the best moment to stop investing and save. Every quest reward worth EMC is added as income inside its chapter's window (Packwright's RewardSchedule).
Three playstyles (economy/data.py PLAYSTYLES) pay for Study and spells differently. All hours are estimates from an assumed income, not measurements.
"""

import sys
from collections.abc import Sequence

from packwright.features.economy.rewards import RewardSchedule
from packwright.features.economy.simulate import ActiveIncome, EfficientPlayer, Snapshot, Timeline
from packwright.integrations.mushoku_tensei.path_rows import path_rows as rows_of

from tools.features.economy.data import (
    ACTIVE_STAGES,
    BASE_EMC_PER_MINUTE,
    CHAPTER_WINDOWS,
    GENERATORS,
    HAUL_EFFICIENCY,
    PLAYSTYLES,
)
from tools.features.economy.ladder import RANKS
from tools.features.progression.chapters import ALL
from tools.features.progression.rules import emc_values

__all__ = [
    'ActiveIncome',
    'EfficientPlayer',
    'Snapshot',
    'Timeline',
    'active_income',
    'default_timeline',
    'path_rows',
    'player',
]


def active_income(lumps: Sequence = ()) -> ActiveIncome:
    """What this pack assumes a player earns by playing. The numbers are guesses, not measurements."""
    return ActiveIncome(ACTIVE_STAGES, HAUL_EFFICIENCY, lumps)


def player(
    generators: Sequence = GENERATORS,
    base_income: float = BASE_EMC_PER_MINUTE,
    starting_emc: float = 0,
    active: ActiveIncome | None = None,
    grants: Sequence = (),
) -> EfficientPlayer:
    """A player with this pack's generators and base income."""
    return EfficientPlayer(generators, base_income, starting_emc, active, grants)


def reward_schedule() -> RewardSchedule:
    """When the real quest book pays out."""

    return RewardSchedule(ALL, emc_values(), GENERATORS, CHAPTER_WINDOWS)


def default_timeline(rewards: bool = True) -> Timeline:
    """A run with the pack's numbers, with or without quest rewards."""
    schedule = reward_schedule() if rewards else None
    lumps, grants = (schedule.lumps(), schedule.grants()) if schedule else ((), ())
    return player(active=active_income(lumps), grants=grants).run()


def path_rows(timeline: Timeline, ranks: Sequence = RANKS, playstyles: Sequence = PLAYSTYLES) -> list:
    """The cost and hours of each rank for this pack's playstyles."""
    return rows_of(timeline, ranks, playstyles)


def main(argv: list[str]) -> int:
    """Prints the assumed income and how long each rank takes to afford."""
    schedule = reward_schedule()
    totals = schedule.totals()
    timeline = default_timeline()
    print(
        'Efficient adventuring player: base %d EMC/min, active income (provisional, %.0f%% of an hour hauling):'
        % (BASE_EMC_PER_MINUTE, HAUL_EFFICIENCY * 100)
    )
    for stage in ACTIVE_STAGES:
        print(
            '   from hour %-4g %-38s %12s EMC/hour'
            % (stage.from_hour, stage.name, format(round(stage.emc_per_hour(HAUL_EFFICIENCY)), ','))
        )
    all_events = schedule.events()
    print(
        '\nQuest rewards counted as income (estimated windows): %s EMC in all'
        % format(sum(e.emc for e in all_events), ',')
    )
    for chapter, kinds in sorted(totals.items(), key=lambda c: -sum(c[1].values())):
        print(
            '   %-24s %14s   %s'
            % (
                chapter,
                format(sum(kinds.values()), ','),
                ', '.join('%s %s' % (k, format(v, ',')) for k, v in sorted(kinds.items())),
            )
        )
    names = [p.name for p in PLAYSTYLES]
    print('\n%-14s %14s' % ('rank', 'spell price') + ''.join('%26s' % ('%s: EMC / hours' % n) for n in names))
    for name, price, per_style in path_rows(timeline):
        print(
            '%-14s %14s' % (name, format(price, ','))
            + ''.join('%26s' % ('%s / %.1f' % (format(round(per_style[n][0]), ','), per_style[n][1])) for n in names)
        )
    if '--no-rewards' in argv:
        bare = default_timeline(rewards=False)
        print('\nSame without quest rewards (hours):')
        for name, _price, per_style in path_rows(bare):
            print('%-14s' % name + ''.join('%26.1f' % per_style[n][1] for n in names))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
