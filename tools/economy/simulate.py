"""When can an adventuring player afford the Library? python tools/economy/simulate.py

Model: an online player earns the base income plus the generators they own (passive), plus what they bring home from mining, fighting
and relic hunts (active, see ACTIVE_STAGES). They always buy the generator unit with the best payback. `hours_to_afford(price)` picks
the best moment to stop investing and save. Quest vouchers beyond the tutorial are not counted: they are small next to the prices.
"""
import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from economy.data import ACTIVE_STAGES, BASE_EMC_PER_MINUTE, GENERATORS, HAUL_EFFICIENCY
from economy.ladder import RANKS, path_cost

NEVER = float('inf')


class ActiveIncome:
    """EMC per minute earned by playing, as a step function of play time (the stages of ACTIVE_STAGES)."""

    def __init__(self, stages=ACTIVE_STAGES, efficiency=HAUL_EFFICIENCY):
        self.starts = [s.from_hour * 60 for s in stages]
        self.rates = [s.emc_per_hour(efficiency) / 60 for s in stages]

    @classmethod
    def none(cls):
        return cls(stages=(), efficiency=0)

    def per_minute(self, minute):
        rate = 0.0
        for start, r in zip(self.starts, self.rates):
            if minute >= start:
                rate = r
        return rate

    def next_change(self, minute):
        return min((s for s in self.starts if s > minute), default=NEVER)

    def advance(self, minute, balance, passive_per_minute, price):
        """(minute, balance) at the moment the balance first reaches `price`, saving from now on with the given passive income."""
        while balance < price:
            rate = passive_per_minute + self.per_minute(minute)
            end = self.next_change(minute)
            if end == NEVER or balance + rate * (end - minute) >= price:
                return minute + (price - balance) / rate, float(price)
            balance += rate * (end - minute)
            minute = end
        return minute, balance


@dataclass(frozen=True)
class Snapshot:
    minute: float
    balance: float
    income_per_minute: float     # passive income only (generators and the base income)


class Timeline:
    def __init__(self, snapshots, active=None):
        self.snapshots = snapshots
        self.active = active or ActiveIncome.none()

    def hours_to_afford(self, price):
        """Earliest time the player could pay `price`, choosing the best moment to stop investing and start saving."""
        best = NEVER
        for snap in self.snapshots:
            minute, _ = self.active.advance(snap.minute, snap.balance, snap.income_per_minute, price)
            best = min(best, minute)
        return best / 60


class EfficientPlayer:
    def __init__(self, generators=GENERATORS, base_income=BASE_EMC_PER_MINUTE, starting_emc=0, active=None):
        self.generators, self.base_income, self.starting_emc = generators, base_income, starting_emc
        self.active = active or ActiveIncome.none()

    def run(self, horizon_hours=700):
        owned = [0] * len(self.generators)
        minute, balance, passive = 0.0, float(self.starting_emc), float(self.base_income)
        snapshots = [Snapshot(minute, balance, passive)]
        cost = lambda i: self.generators[i].base_cost * self.generators[i].cost_growth ** owned[i]
        while minute < horizon_hours * 60:
            best = min(range(len(self.generators)), key=lambda i: cost(i) / self.generators[i].income_per_minute)
            price = cost(best)
            minute, balance = self.active.advance(minute, balance, passive, price)
            balance -= price
            owned[best] += 1
            passive += self.generators[best].income_per_minute
            snapshots.append(Snapshot(minute, balance, passive))
        return Timeline(snapshots, self.active)


def tutorial_emc():
    """What the tutorial chapter pays out in vouchers: the player's starting capital when they begin to invest."""
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from quests import model as M
    from quests.chapters import ALL
    return sum(r.emc for c in ALL if c.key == 'tutorial' for q in c.quests() for r in q.rewards if isinstance(r, M.Voucher))


def default_timeline():
    return EfficientPlayer(starting_emc=tutorial_emc(), active=ActiveIncome()).run()


def path_rows(timeline, ranks=RANKS):
    """For each rank: its spell price, what a specialist pays in all to reach it and buy one spell of it, and the hours that takes."""
    rows = []
    for i, r in enumerate(ranks):
        cost = path_cost(ranks, i)
        rows.append((r.name, r.spell_price, cost, timeline.hours_to_afford(cost)))
    return rows


def main():
    start = tutorial_emc()
    timeline = default_timeline()
    print('Efficient adventuring player: %s EMC to start, base %d EMC/min, active income (provisional, %.0f%% of an hour hauling):'
          % (format(start, ','), BASE_EMC_PER_MINUTE, HAUL_EFFICIENCY * 100))
    for stage in ACTIVE_STAGES:
        print('   from hour %-4g %-38s %12s EMC/hour' % (stage.from_hour, stage.name, format(round(stage.emc_per_hour(HAUL_EFFICIENCY)), ',')))
    print('\n%-14s %16s %20s %9s' % ('rank', 'spell price', 'Study + one spell', 'hours'))
    for name, price, cost, hours in path_rows(timeline):
        print('%-14s %16s %20s %9.1f' % (name, format(price, ','), format(round(cost), ','), hours))
    return 0


if __name__ == '__main__':
    sys.exit(main())
