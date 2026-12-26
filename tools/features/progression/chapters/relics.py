from typing import TYPE_CHECKING, override

if TYPE_CHECKING:
    from packwright.features.quests.model import Quest
from packwright.features.quests.book import Book
from packwright.features.quests.model import Chapter, Item
from packwright.integrations.equivalent_access.rewards import Deed, Voucher


class RelicsChapter(Chapter):
    """Trophies: rare drop-only items (cannot be crafted) and the legendary gear built from them."""

    key = 'relics'
    title = 'Relics'
    icon = 'mushoku_tensei:dragon_scale_red'
    shape = 'square'
    accent = (232, 192, 96)
    group = 'mineshoku'

    TROPHIES = [  # (key, title, item, count, description, reward) - reward is about 5-10% of the item's EMC
        (
            'tome',
            'First Tome',
            'mushoku_tensei:spell_tome',
            1,
            'Spell tomes cannot be crafted, burned or transmuted: you can only find or trade for them.',
            25_000,
        ),
        (
            'greater',
            'A Greater Stone',
            'mushoku_tensei:greater_magic_stone',
            1,
            'A greater stone. Worth 400,000 EMC.',
            50_000,
        ),
        (
            'crystal',
            'Mana Crystal',
            'mushoku_tensei:mana_crystal',
            1,
            'A solid knot of mana. Worth a million EMC.',
            100_000,
        ),
        (
            'high',
            'A High Stone',
            'mushoku_tensei:high_magic_stone',
            1,
            'The highest grade of magic stone. Worth 1,500,000 EMC.',
            380_000,
        ),
        ('gem', 'Imbued Gem', 'mushoku_tensei:imbued_gem', 1, 'A gem alive with mana. Worth 2,000,000 EMC.', 200_000),
        (
            'core',
            'Behemoth Core',
            'mushoku_tensei:behemoth_core',
            1,
            'The heart of a Behemoth. Worth six million EMC.',
            600_000,
        ),
        (
            'pearl',
            'Dragon Pearl',
            'mushoku_tensei:blue_dragon_pearl',
            1,
            'A pearl from a blue dragon. Worth ten million EMC.',
            1_800_000,
        ),
        (
            'heart',
            'Dragon Heartstone',
            'mushoku_tensei:red_dragon_heartstone',
            1,
            'A heartstone of the red dragon. Worth twelve million EMC.',
            1_200_000,
        ),
        (
            'labyrinth',
            'The Labyrinth Core',
            'mushoku_tensei:labyrinth_core',
            1,
            'The core of a labyrinth. Worth 40 million EMC: the rarest thing in the game.',
            4_000_000,
        ),
    ]

    @override
    def quests(self) -> list[Quest]:
        b = Book()
        prev = None
        for i, (key, title, item, count, desc, reward) in enumerate(self.TROPHIES):
            b.add(
                key,
                title,
                item,
                i % 4,
                i // 4,
                [prev] if prev and i % 4 else [],
                tasks=[Item(item, count)],
                desc=[
                    desc,
                    'These items have no recipe: you can only get them by finding or fighting. Hold one to complete this quest.',
                ],
                rewards=[Voucher(reward)],
                subtitle='Trophy' if i == 0 else None,
            )
            prev = key
        b.add(
            'legend',
            'A Legend',
            'mushoku_tensei:wyrmfang',
            2,
            4,
            ['heart', 'pearl'],
            tasks=[Item('mushoku_tensei:wyrmfang', 1, crafted=True)],
            desc=[
                "Wyrmfang is a blade made from a dragon's heartstone and bone. It is valued at over fourteen million EMC.",
                'There is no shortcut: every part of it must be earned.',
            ],
            rewards=[Voucher(5_000_000), Deed('vault')],
            subtitle='Capstone',
        )
        return b.quests
