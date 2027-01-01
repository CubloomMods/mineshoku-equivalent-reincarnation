"""Rewards for the road travelled: spells learned and coins saved. The mod's own rewards stay.

Knowledge sets teach vanilla goods and Mineshoku's woods only, never monster parts, so those are still hunted.
"""

import json
from pathlib import Path

from packwright.integrations.equivalent_access import conditions
from packwright.integrations.equivalent_access.reward import Reward
from packwright.integrations.equivalent_access.rewards_file import rewards_file
from packwright.integrations.mushoku_tensei.native_rules import FactIds

from tools.core.constants.paths import DATA
from tools.features.economy.magic import UNSOLD
from tools.features.economy.values import MOD, WOODS

KNOWLEDGE_SETS = {
    'woods': ['%s:%s_log' % (MOD, wood) for wood in WOODS],
    'tier_gold': ['minecraft:gold_ingot', 'minecraft:redstone', 'minecraft:lapis_lazuli', 'minecraft:quartz'],
    'tier_gems': ['minecraft:diamond', 'minecraft:emerald', 'minecraft:netherite_scrap'],
}


def voucher(tier: str, coins: int) -> str:
    """The command that hands the player a coin voucher."""
    return 'give %%player%% equivalent_access:coin_voucher_%s[equivalent_access:coins=%d]' % (tier, coins)


def deed(holding: str) -> str:
    """The command that hands the player a holding deed."""
    return 'give %%player%% equivalent_access:holding_deed[equivalent_access:holding="%s"]' % holding


def rewards(data: Path = DATA) -> dict[str, object]:
    """The content of the pack's rewards file."""
    spells = [
        s['id'] for s in json.loads((data / 'spells.json').read_text(encoding='utf-8')) if not UNSOLD.match(s['id'])
    ]

    def learned(count: int) -> list[dict[str, object]]:
        """The condition of knowing this many spells."""
        return [conditions.knows(FactIds.SPELLS, spells, count)]

    return rewards_file(
        (
            Reward(
                'first_spell',
                'Your first spell. Roxy would be proud.',
                requires=learned(1),
                commands=[voucher('silver', 5000)],
            ),
            Reward(
                'ten_spells',
                'Ten spells: your first water ball is yours.',
                requires=learned(10),
                knowledge='woods',
                commands=[deed('first_water_ball')],
            ),
            Reward(
                'forty_spells',
                'Forty spells. The University would take you.',
                requires=learned(40),
                commands=[voucher('platinum', 250000)],
            ),
            Reward(
                'merchant',
                'Fifty gold saved: the Codex now knows gold and its kin.',
                coins=500000,
                knowledge='tier_gold',
            ),
            Reward('noble', 'A fortune: the Codex now knows gems.', coins=5000000, knowledge='tier_gems'),
        ),
        FactIds.declare([FactIds.SPELLS]),
    )
