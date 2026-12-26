"""When can an adventuring player afford the Library? python -m tools.features.economy.simulate [--rewards]

Model: an online player earns the base income plus the generators they own (passive), plus what they bring home from mining, fighting
and relic hunts (active, see ACTIVE_STAGES). They always buy the generator unit with the best payback. `hours_to_afford(price)` picks
the best moment to stop investing and save. Every quest reward worth EMC is added as income inside its chapter's window (economy/rewards.py).
Three playstyles (economy/data.py PLAYSTYLES) pay for Study and spells differently. All hours are estimates from an assumed income, not measurements.
"""

from collections.abc import Sequence
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    pass
import sys
from bisect import bisect_right
from dataclasses import dataclass

from tools.features.economy.data import ACTIVE_STAGES, BASE_EMC_PER_MINUTE, GENERATORS, HAUL_EFFICIENCY, PLAYSTYLES
from tools.features.economy.ladder import RANKS, path_cost
from tools.features.economy.rewards import RewardSchedule

NEVER = float('inf')


class ActiveIncome:
    """EMC per minute earned by playing, as a step function of play time (the stages of ACTIVE_STAGES)."""

    def __init__(
        self, stages: tuple = ACTIVE_STAGES, efficiency: float = HAUL_EFFICIENCY, lumps: Sequence = ()
    ) -> None:
        """`lumps` are one-off payments (minute, emc), such as quest rewards; they must come after minute 0."""
        self.starts = [s.from_hour * 60 for s in stages]
        self.rates = [s.emc_per_hour(efficiency) / 60 for s in stages]
        self.lumps = dict(lumps)
        if any(minute <= 0 for minute in self.lumps):
            raise ValueError('a lump at minute 0 or before would be counted twice')
        self._changes = sorted(
            set(self.starts) | set(self.lumps)
        )  # every minute at which the rate or the balance jumps

    @classmethod
    def none(cls) -> 'ActiveIncome':
        """No active income."""
        return cls(stages=(), efficiency=0)

    def per_minute(self, minute: float) -> float:
        """Active EMC per minute at this minute."""
        rate = 0.0
        for start, r in zip(self.starts, self.rates, strict=True):
            if minute >= start:
                rate = r
        return rate

    def next_change(self, minute: float) -> float:
        """The next minute at which the active income changes, or infinity."""
        at = bisect_right(self._changes, minute)
        return self._changes[at] if at < len(self._changes) else NEVER

    def balance_at(self, minute: float, balance: float, passive_per_minute: float, until: float) -> float:
        """The balance at minute `until` when nothing is bought on the way (lumps at `until` included)."""
        while minute < until:
            end = min(self.next_change(minute), until)
            balance += (passive_per_minute + self.per_minute(minute)) * (end - minute) + self.lumps.get(end, 0)
            minute = end
        return balance

    def advance(self, minute: float, balance: float, passive_per_minute: float, price: float) -> tuple[float, float]:
        """(minute, balance) at the moment the balance first reaches `price`, saving from now on with the given passive income."""
        while balance < price:
            rate = passive_per_minute + self.per_minute(minute)
            end = self.next_change(minute)
            if end == NEVER or balance + rate * (end - minute) >= price:
                return minute + (price - balance) / rate, float(price)
            balance += rate * (end - minute) + self.lumps.get(end, 0)
            minute = end
        return minute, balance


@dataclass(frozen=True)
class Snapshot:
    """The player's EMC and income at one minute."""

    minute: float
    balance: float
    income_per_minute: float  # passive income only (generators and the base income)


class Timeline:
    """The snapshots of one simulated run."""

    def __init__(self, snapshots: list, active: 'ActiveIncome | None' = None) -> None:
        self.snapshots = snapshots
        self.active = active or ActiveIncome.none()

    def hours_to_afford(self, price: float) -> float | None:
        """Earliest time the player could pay `price`, choosing the best moment to stop investing and start saving."""
        best = NEVER
        for snap in self.snapshots:
            minute, _ = self.active.advance(snap.minute, snap.balance, snap.income_per_minute, price)
            best = min(best, minute)
        return best / 60


class EfficientPlayer:
    """A player who buys the generator that pays back fastest."""

    def __init__(
        self,
        generators: Sequence = GENERATORS,
        base_income: float = BASE_EMC_PER_MINUTE,
        starting_emc: float = 0,
        active: 'ActiveIncome | None' = None,
        grants: Sequence = (),
    ) -> None:
        """`grants` are generators given for free (Deeds): (minute, index into `generators`)."""
        self.generators, self.base_income, self.starting_emc = generators, base_income, starting_emc
        self.active = active or ActiveIncome.none()
        self.grants = sorted(grants)

    def run(self, horizon_hours: float = 700) -> 'Timeline':
        """Simulate until the horizon."""
        owned = [0] * len(self.generators)
        minute, balance, passive = 0.0, float(self.starting_emc), float(self.base_income)
        snapshots = [Snapshot(minute, balance, passive)]

        def cost(i: int) -> float:
            return self.generators[i].base_cost * self.generators[i].cost_growth ** owned[i]

        grants = list(self.grants)
        while minute < horizon_hours * 60:
            best = min(range(len(self.generators)), key=lambda i: cost(i) / self.generators[i].income_per_minute)
            price = cost(best)
            when, afterwards = self.active.advance(minute, balance, passive, price)
            if grants and grants[0][0] <= when:
                given_at, index = grants.pop(0)
                balance = self.active.balance_at(minute, balance, passive, max(given_at, minute))
                minute = max(given_at, minute)
                owned[index] += 1
                passive += self.generators[index].income_per_minute
                snapshots.append(Snapshot(minute, balance, passive))
                continue
            minute, balance = when, afterwards
            balance -= price
            owned[best] += 1
            passive += self.generators[best].income_per_minute
            snapshots.append(Snapshot(minute, balance, passive))
        return Timeline(snapshots, self.active)


def reward_schedule() -> 'RewardSchedule':
    """The pack's real reward schedule."""
    from tools.features.economy.rewards import RewardSchedule
    from tools.features.progression.chapters import ALL
    from tools.features.progression.rules import emc_values

    return RewardSchedule(ALL, emc_values(), GENERATORS)


def default_timeline(rewards: bool = True) -> 'Timeline':
    """A run with the pack's numbers, with or without quest rewards."""
    schedule = reward_schedule() if rewards else None
    lumps, grants = (schedule.lumps(), schedule.grants()) if schedule else ((), ())
    return EfficientPlayer(starting_emc=0, active=ActiveIncome(lumps=lumps), grants=grants).run()


def path_rows(timeline: 'Timeline', ranks: Sequence = RANKS, playstyles: Sequence = PLAYSTYLES) -> list:
    """For each rank: its spell price and, per playstyle, what the path costs in all and the hours that takes."""
    rows = []
    for i, r in enumerate(ranks):
        costs = {p.name: path_cost(ranks, i, p.schools, p.found_knowledge) for p in playstyles}
        rows.append(
            (r.name, r.spell_price, {name: (cost, timeline.hours_to_afford(cost)) for name, cost in costs.items()})
        )
    return rows


def main(argv: list[str]) -> int:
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
