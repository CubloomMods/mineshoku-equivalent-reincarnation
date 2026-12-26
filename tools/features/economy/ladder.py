"""The magic ladder of this pack: Mineshoku's thresholds joined with the pack's prices (data.py)."""

from collections.abc import Sequence

from packwright.features.economy import ladder
from packwright.features.economy.ladder import path_cost
from packwright.features.economy.rank import Rank
from packwright.integrations.mushoku_tensei.native_rules import NATIVE_RANKS

from tools.features.economy.data import RANK_PRICES

__all__ = ['RANKS', 'Rank', 'build_ranks', 'first_spell_stipend', 'path_cost']


def build_ranks(natives: Sequence = NATIVE_RANKS, prices: Sequence = RANK_PRICES) -> tuple:
    """The ranks, lowest first."""
    return ladder.build_ranks(natives, prices)


RANKS = build_ranks()


def first_spell_stipend(ranks: Sequence = RANKS) -> int:
    """What the first quest pays."""
    return ladder.first_spell_stipend(ranks)
