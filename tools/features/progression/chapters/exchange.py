from typing import TYPE_CHECKING, override

if TYPE_CHECKING:
    from packwright.features.quests.model import Quest
from packwright.features.quests.book import Book
from packwright.features.quests.model import Chapter, Custom, Item
from packwright.integrations.equivalent_access.rewards import Deed, Voucher


class ExchangeChapter(Chapter):
    """The ProjectE core: what EMC is, how to learn and spend it, and the classic Equivalent Exchange gear."""

    key = 'equivalent_exchange'
    title = 'The Exchange'
    icon = 'projecte:philosophers_stone'
    shape = 'hexagon'
    accent = (92, 200, 232)
    group = 'emc'

    @override
    def quests(self) -> list[Quest]:
        b = Book()
        b.add(
            'burn',
            'Learn by Burning',
            'minecraft:coal',
            1,
            0,
            [],
            tasks=[Item('minecraft:coal', 4)],
            desc=[
                'Hold four coal, then drop them into the Transmutation interface. They are gone, but you learn coal for good and gain its EMC.',
                'Anything you have learned can be created again from EMC, whenever you want. Burn one of everything you meet.',
                'Ores and raw materials have no EMC on purpose. Smelt first, then burn.',
            ],
            rewards=[Voucher(500)],
        )
        b.add(
            'exchange',
            'An Even Trade',
            'minecraft:iron_ingot',
            2,
            0,
            ['burn'],
            tasks=[Item('minecraft:iron_ingot', 8)],
            desc=[
                'Iron is worth 256 EMC. Eight ingots are 2,048 EMC, enough for a generator or a tidy stack of tools.',
                'Equivalent exchange means you never lose value: burn something, and the same EMC can build something else.',
            ],
            rewards=[Voucher(500)],
        )
        b.add(
            'stone',
            "The Philosopher's Stone",
            'projecte:philosophers_stone',
            3,
            0,
            ['exchange'],
            tasks=[Item('projecte:philosophers_stone', 1, crafted=True)],
            desc=[
                'The stone transmutes blocks in the world and opens a portable crafting grid.',
                'A tool you will carry for the whole game.',
            ],
            rewards=[Voucher(1_000)],
        )
        b.add(
            'chest',
            'The Alchemical Chest',
            'projecte:alchemical_chest',
            0,
            1,
            ['stone'],
            tasks=[Item('projecte:alchemical_chest', 1, crafted=True)],
            desc=[
                'A chest whose contents are shared with your Alchemical Bags. Put a bag on your back and reach the chest from anywhere.',
                'Good for storing the enormous stacks that an economy generates.',
            ],
            rewards=[Voucher(2_000)],
        )
        b.add(
            'klein',
            'Klein Star',
            'projecte:klein_star_ein',
            2,
            1,
            ['stone'],
            tasks=[Item('projecte:klein_star_ein', 1, crafted=True)],
            desc=[
                'A Klein Star stores EMC inside an item. It is how EMC moves into tools, armour and machines.',
                'Higher stars hold far more EMC.',
            ],
            rewards=[Voucher(2_500)],
        )
        b.add(
            'condenser',
            'The Energy Condenser',
            'projecte:condenser_mk1',
            3,
            1,
            ['klein'],
            tasks=[Item('projecte:condenser_mk1', 1, crafted=True)],
            desc=[
                'Put a target item in the condenser and feed it anything with EMC: it makes the target over time.',
                'This is how you turn junk into diamonds while you do something else.',
            ],
            rewards=[Voucher(5_000)],
        )
        b.add(
            'collector',
            'Energy Collector',
            'projecte:collector_mk1',
            0,
            2,
            ['klein'],
            tasks=[Item('projecte:collector_mk1', 1, crafted=True)],
            desc=[
                'Collectors turn light into EMC, which is the classic way to build an engine out of blocks.',
                'Your Estate also earns EMC without a single block. Collectors are an extra, and they pair well with relays and Klein Stars.',
            ],
            rewards=[Voucher(10_000)],
        )
        b.add(
            'dark_matter',
            'Dark Matter',
            'projecte:dark_matter',
            2,
            2,
            ['condenser'],
            tasks=[Item('projecte:dark_matter', 1)],
            desc=[
                'Dark Matter is the first great material of the exchange: tools, armour and a furnace better than any other.',
                'Condense it with your Energy Condenser or craft it from Aeternalis Fuel.',
            ],
            rewards=[Voucher(10_000)],
        )
        b.add(
            'red_matter',
            'Red Matter',
            'projecte:red_matter',
            3,
            2,
            ['dark_matter'],
            tasks=[Item('projecte:red_matter', 1)],
            desc=['Red Matter is the second tier. It is required for later machines and for the strongest tools.'],
            rewards=[Voucher(50_000)],
        )
        # milestones: EMC held. These quests complete themselves, see EMC_MILESTONES in tools/features/economy/data.py
        b.add(
            'wealth1',
            'Pocket Change',
            'minecraft:iron_ingot',
            0,
            3,
            [],
            tasks=[Custom('Hold 2,500 EMC')],
            desc=[
                'Reach 2,500 EMC in your account. Your soul recalls how to shape iron, copper and coal.',
                'The recipes it teaches still cost EMC to create.',
            ],
            rewards=[Deed('workshop')],
        )
        b.add(
            'wealth2',
            'Modest Savings',
            'minecraft:gold_ingot',
            1,
            3,
            ['wealth1'],
            tasks=[Custom('Hold 25,000 EMC')],
            desc=['Reach 25,000 EMC. You remember gold, redstone, lapis and quartz.'],
            rewards=[Deed('farmstead')],
        )
        b.add(
            'wealth3',
            'A Small Fortune',
            'minecraft:diamond',
            2,
            3,
            ['wealth2'],
            tasks=[Custom('Hold 250,000 EMC')],
            desc=[
                'Reach 250,000 EMC. You now know gems and precious metals. Knowing is not the same as affording: a diamond is 8,192 EMC.'
            ],
            rewards=[Deed('smithy')],
        )
        b.add(
            'tome',
            'Tome of Knowledge',
            'projecte:tome',
            3,
            3,
            ['red_matter', 'wealth3'],
            tasks=[Item('projecte:tome', 1, crafted=True)],
            desc=[
                'The Tome of Knowledge unlocks every item in the game for your Transmutation interface, at once.',
                'It is the end of the exchange. What will you build once everything is within reach?',
            ],
            rewards=[Voucher(1_000_000)],
            subtitle='Capstone',
        )
        return b.quests
