"""The magic ladder of this pack: Mineshoku's thresholds joined with the pack's prices (data.py)."""

from collections.abc import Sequence

from packwright.integrations.mushoku_tensei import ladder
from packwright.integrations.mushoku_tensei.ladder import path_cost
from packwright.integrations.mushoku_tensei.native_rules import NATIVE_RANKS
from packwright.integrations.mushoku_tensei.rank import Rank

from tools.features.economy.data import RANK_PRICES

__all__ = ['RANKS', 'Rank', 'build_ranks', 'first_spell_stipend', 'path_cost']


def build_ranks(natives: Sequence = NATIVE_RANKS, prices: Sequence = RANK_PRICES) -> tuple:
    """Joins what Mineshoku requires with what this pack charges, lowest rank first."""
    return ladder.build_ranks(natives, prices)


RANKS = build_ranks()


def first_spell_stipend(ranks: Sequence = RANKS) -> int:
    """The EMC the first quest pays: enough to study and buy one first spell."""
    return ladder.first_spell_stipend(ranks)
