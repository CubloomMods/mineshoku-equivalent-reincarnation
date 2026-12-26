from typing import override

from packwright.features.quests.model import Chapter, Custom, Quest
from packwright.integrations.equivalent_access.rewards import Deed, Voucher


class EstateChapter(Chapter):
    """Achievements for the pack's own economy: generators owned, income per minute, lifetime earnings.
    Every quest is a Custom task completed by a stat milestone (see milestones())."""

    key = 'estate'
    title = 'The Estate'
    icon = 'equivalent_access:generator_deed'
    shape = 'square'
    accent = (232, 192, 96)
    group = 'emc'

    # (stat, value, quest key, title, icon, description, reward)
    TRACKS: list[tuple[str, int, list[tuple]]] = [
        (
            'generators',
            0,
            [
                (
                    3,
                    'small_business',
                    'Small Business',
                    'minecraft:crafting_table',
                    'Own 3 generators in total.',
                    Voucher(500),
                ),
                (
                    25,
                    'estate_owner',
                    'Estate Owner',
                    'minecraft:brewing_stand',
                    'Own 25 generators in total.',
                    Voucher(55_000),
                ),
                (
                    50,
                    'landed_gentry',
                    'Landed Gentry',
                    'minecraft:beacon',
                    'Own 50 generators in total.',
                    Voucher(500_000),
                ),
            ],
        ),
        (
            'income',
            3,
            [
                (
                    100,
                    'steady_stream',
                    'A Steady Stream',
                    'minecraft:gold_nugget',
                    'Reach an income of 100 EMC per minute.',
                    Voucher(1_000),
                ),
                (
                    10_000,
                    'golden_goose',
                    'Golden Goose',
                    'minecraft:gold_block',
                    'Reach an income of 10,000 EMC per minute.',
                    Voucher(110_000),
                ),
                (
                    100_000,
                    'economic_engine',
                    'Economic Engine',
                    'minecraft:emerald_block',
                    'Reach an income of 100,000 EMC per minute.',
                    Voucher(1_000_000),
                ),
            ],
        ),
        (
            'earned',
            6,
            [
                (
                    10_000,
                    'first_fortune',
                    'First Fortune',
                    'minecraft:paper',
                    'Earn 10,000 EMC in total from your income.',
                    Deed('workshop'),
                ),
                (
                    5_000_000,
                    'dynasty',
                    'Dynasty',
                    'minecraft:enchanted_book',
                    'Earn 5,000,000 EMC in total from your income.',
                    [Deed('farmstead'), Deed('tower')],
                ),
                (
                    250_000_000,
                    'beyond_money',
                    'Beyond Money',
                    'minecraft:nether_star',
                    'Earn 250,000,000 EMC in total from your income.',
                    Deed('vault'),
                ),
            ],
        ),
    ]
    NOTES = {
        'generators': 'Open the Codex ("{key.equivalent_access.open_codex}" key) and use the Estate tab to buy more. The price of each generator rises with every one you own.',
        'income': 'Income is your base income plus every generator you own.',
        'earned': 'Only EMC from your income counts, not vouchers or burning items.',
    }

    @override
    def quests(self) -> list[Quest]:
        out = []
        for stat, x, rows in self.TRACKS:
            prev = None
            for i, (_value, key, title, icon, desc, reward) in enumerate(rows):
                out.append(
                    Quest(
                        key,
                        title,
                        icon,
                        x,
                        i * 3,
                        [prev] if prev else [],
                        tasks=[Custom(desc.rstrip('.'))],
                        desc=[desc, self.NOTES[stat]],
                        rewards=reward if isinstance(reward, list) else [reward],
                    )
                )
                prev = key
        return out

    @override
    def milestones(self) -> list:
        return [
            (key, stat, value, key, 'Achievement: %s' % title)
            for stat, x, rows in self.TRACKS
            for (value, key, title, icon, desc, reward) in rows
        ]
