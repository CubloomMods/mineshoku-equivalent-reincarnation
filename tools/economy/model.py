"""Typed economy definitions. The numbers live in data.py; generators and validators only read them."""
from dataclasses import dataclass


@dataclass(frozen=True)
class GeneratorSpec:
    """A virtual Estate generator (Equivalent Access generators.json)."""
    id: str
    name: str
    icon: str
    base_cost: int
    income_per_minute: int
    cost_growth: float = 1.25

    def __post_init__(self):
        if self.base_cost <= 0 or self.income_per_minute <= 0 or self.cost_growth < 1:
            raise ValueError('generator %s: cost and income must be positive and growth >= 1' % self.id)

    def to_config(self):
        return {'id': self.id, 'name': self.name, 'icon': self.icon, 'baseCost': self.base_cost,
                'incomePerMinute': self.income_per_minute, 'costGrowth': self.cost_growth}


@dataclass(frozen=True)
class EmcMilestone:
    """Holding `emc` grants a knowledge set and completes a quest."""
    id: str
    emc: int
    knowledge_set: str
    chapter: str
    quest: str
    message: str


@dataclass(frozen=True)
class SpellRank:
    """One Mineshoku spell rank: what its tomes cost and the income (EMC/min) at which the shop shows them."""
    name: str
    tome_price: int
    unlock_income: int


@dataclass(frozen=True)
class TreatiseTier:
    tier: int
    price: int
    knowledge_gain: int   # Mineshoku Progression.TREATISE_KNOWLEDGE
    needs: int            # Mineshoku Progression.TREATISE_PREREQUISITE
    unlock_income: int
