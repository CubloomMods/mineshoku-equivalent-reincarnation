from typing import TYPE_CHECKING, override

if TYPE_CHECKING:
    from packwright.features.quests.model import Quest
from packwright.features.quests.book import Book
from packwright.features.quests.model import Chapter, Item
from packwright.integrations.equivalent_access.rewards import Deed, Voucher


class TranscendenceChapter(Chapter):
    """The last quests, for players who have done nearly everything."""

    key = 'transcendence'
    title = 'Transcendence'
    icon = 'minecraft:nether_star'
    shape = 'octagon'
    accent = (240, 225, 170)
    group = 'world'

    @override
    def quests(self) -> list[Quest]:
        b = Book()
        b.add(
            'beacon',
            'A Beacon in the Dark',
            'minecraft:beacon',
            0,
            0,
            tasks=[Item('minecraft:beacon', 1, crafted=True)],
            desc=[
                'A beacon needs a nether star, glass and obsidian, and a pyramid of metal beneath it.',
                'It is the symbol of a world that is yours.',
            ],
            rewards=[Voucher(100_000)],
            subtitle='Begin',
        )
        b.add(
            'tome',
            'The Tome',
            'projecte:tome',
            1,
            0,
            ['beacon'],
            tasks=[Item('projecte:tome', 1, crafted=True)],
            desc=['The Tome of Knowledge. Everything in the world is now in your hands.'],
            rewards=[Voucher(1_000_000)],
        )
        b.add(
            'legend',
            'Wyrmfang',
            'mushoku_tensei:wyrmfang',
            2,
            0,
            ['beacon'],
            tasks=[Item('mushoku_tensei:wyrmfang', 1, crafted=True)],
            desc=['A blade made of dragon. It costs fourteen million EMC in materials.'],
            rewards=[Voucher(5_000_000)],
        )
        b.add(
            'final',
            'The Final Collector',
            'projectexpansion:final_collector',
            0,
            1,
            ['tome'],
            tasks=[Item('projectexpansion:final_collector', 1, crafted=True)],
            desc=['Sixteen tiers up. The last collector.'],
            rewards=[Voucher(5_000_000)],
        )
        b.add(
            'core',
            'The Labyrinth Core',
            'mushoku_tensei:labyrinth_core',
            1,
            1,
            ['legend'],
            tasks=[Item('mushoku_tensei:labyrinth_core', 1)],
            desc=['The rarest item in the game, valued at forty million EMC. Hold one.'],
            rewards=[Voucher(10_000_000)],
        )
        b.add(
            'ascend',
            'Reborn Again',
            'mushoku_tensei:journal',
            2,
            1,
            ['core', 'final'],
            desc=[
                'You reached the end of the book. A second life was only the beginning.',
                'Thank you for playing the beta. Tell us what to build next.',
            ],
            rewards=[Voucher(10_000_000), Deed('vault')],
            subtitle='The End',
        )
        return b.quests
