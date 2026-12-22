"""How long does an efficient idle player need to afford each Library price?  python tools/economy/simulate.py

Model: an online player who earns the base income plus whatever generators they own, never wastes time, and always buys the generator
unit with the best payback (cost / income). Quest vouchers beyond the tutorial, drops and loot are NOT counted: this is a floor on
how fast the economy can go for someone who only invests. `hours_to_afford(price)` picks the best moment to stop investing and save.
"""
import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from economy.data import BASE_EMC_PER_MINUTE, GENERATORS, SPELL_RANKS, TARGET_HOURS, TREATISE_TIERS


@dataclass(frozen=True)
class Snapshot:
    minute: float
    balance: float
    income_per_minute: float


class Timeline:
    def __init__(self, snapshots):
        self.snapshots = snapshots

    def hours_to_afford(self, price):
        """Earliest time the player could pay `price`, choosing the best moment to stop investing and start saving."""
        best = float('inf')
        for snap in self.snapshots:
            wait = 0 if snap.balance >= price else (price - snap.balance) / snap.income_per_minute
            best = min(best, snap.minute + wait)
        return best / 60


class EfficientPlayer:
    def __init__(self, generators=GENERATORS, base_income=BASE_EMC_PER_MINUTE, starting_emc=0):
        self.generators, self.base_income, self.starting_emc = generators, base_income, starting_emc

    def run(self, horizon_hours=700):
        owned = [0] * len(self.generators)
        minute, balance, income = 0.0, float(self.starting_emc), float(self.base_income)
        snapshots = [Snapshot(minute, balance, income)]
        cost = lambda i: self.generators[i].base_cost * self.generators[i].cost_growth ** owned[i]
        while minute < horizon_hours * 60:
            best = min(range(len(self.generators)), key=lambda i: cost(i) / self.generators[i].income_per_minute)
            price = cost(best)
            if balance < price:
                minute += (price - balance) / income
                balance = price
            balance -= price
            owned[best] += 1
            income += self.generators[best].income_per_minute
            snapshots.append(Snapshot(minute, balance, income))
        return Timeline(snapshots)


def tutorial_emc():
    """What the tutorial chapter pays out in vouchers: the player's starting capital when they begin to invest."""
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from quests import model as M
    from quests.chapters import ALL
    return sum(r.emc for c in ALL if c.key == 'tutorial' for q in c.quests() for r in q.rewards if isinstance(r, M.Voucher))


def price_rows(timeline, ranks=SPELL_RANKS, tiers=TREATISE_TIERS, targets=TARGET_HOURS):
    rows = [(r.name + ' tome', r.tome_price, timeline.hours_to_afford(r.tome_price), targets.get(r.name)) for r in ranks]
    rows += [('treatise tier %d' % t.tier, t.price, timeline.hours_to_afford(t.price), None) for t in tiers]
    return rows


def main():
    start = tutorial_emc()
    timeline = EfficientPlayer(starting_emc=start).run()
    print('Efficient idle player, starting with %s EMC (tutorial vouchers), base %d EMC/min' % (format(start, ','), BASE_EMC_PER_MINUTE))
    print('%-20s %16s %10s %10s' % ('item', 'price (EMC)', 'hours', 'design'))
    for name, price, hours, target in price_rows(timeline):
        print('%-20s %16s %10.1f %10s' % (name, format(price, ','), hours, ('%g' % target) if target else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main())
