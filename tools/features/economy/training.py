"""Sigil prices with this pack's floor, margin and drop rate (data.py)."""

from collections.abc import Sequence
from typing import TYPE_CHECKING

from packwright.features.economy.table_value import table_value
from packwright.integrations.mushoku_tensei.drops import expected_code_drops
from packwright.integrations.mushoku_tensei.training_prices import TrainingPrices

from tools.features.economy.data import SUMMON_CODE_DROP_KEEP, TRAINING_FLOOR_EMC, TRAINING_MARGIN

if TYPE_CHECKING:
    from packwright.features.quests.model import Chapter
    from packwright.shared.emc_values import EmcValues

__all__ = ['TrainingPrices', 'table_value', 'training_prices']


def training_prices(
    chapters: Sequence[Chapter],
    floor: int = TRAINING_FLOOR_EMC,
    loot: dict | None = None,
    emc: EmcValues | None = None,
    loot_margin: float = TRAINING_MARGIN,
    ranks: dict | None = None,
    code_keep: float = SUMMON_CODE_DROP_KEEP,
) -> TrainingPrices:
    """Sigil prices using this pack's floor, margin and drop rate."""
    return TrainingPrices(
        chapters,
        floor,
        loot_margin,
        code_keep,
        loot,
        emc,
        ranks,
        code_drops=expected_code_drops,
        namespace='mushoku_tensei:',
    )
