from typing import TYPE_CHECKING, override

if TYPE_CHECKING:
    from packwright.features.quests.model import Quest
from packwright.features.quests.book import Book
from packwright.features.quests.model import Chapter, Item
from packwright.integrations.equivalent_access.rewards import Deed, Voucher


class EmcEmpireChapter(Chapter):
    """Project Expansion: links, power flowers and the sixteen collector tiers. Optional, for players who like blocks."""

    key = 'emc_empire'
    title = 'The EMC Empire'
    icon = 'projectexpansion:final_collector'
    shape = 'diamond'
    accent = (92, 200, 232)
    group = 'emc'

    @override
    def quests(self) -> list[Quest]:
        b = Book()
        b.add(
            'basic_collector',
            'Collector, Upgraded',
            'projectexpansion:basic_collector',
            0,
            0,
            tasks=[Item('projectexpansion:basic_collector', 1, crafted=True)],
            desc=[
                'Project Expansion adds sixteen tiers of collectors, relays and power flowers. This is the first collector.',
                'Everything here is optional: your Estate earns EMC without it. These blocks are for building engines you can see.',
            ],
            rewards=[Voucher(2_500)],
            subtitle='Optional',
        )
        b.add(
            'power_flower',
            'Power Flower',
            'projectexpansion:basic_power_flower',
            1,
            0,
            ['basic_collector'],
            tasks=[Item('projectexpansion:basic_power_flower', 1, crafted=True)],
            desc=[
                'A Power Flower generates EMC steadily. It is one of the simplest ways to build a block-based engine.'
            ],
            rewards=[Voucher(5_000)],
        )
        b.add(
            'emc_link',
            'EMC Link',
            'projectexpansion:basic_emc_link',
            2,
            0,
            ['basic_collector'],
            tasks=[Item('projectexpansion:basic_emc_link', 1, crafted=True)],
            desc=[
                'An EMC Link ties a block to your account: items go in, EMC comes out, and you can request items by clicking.',
                'It is the bridge between your factory and your account.',
            ],
            rewards=[Voucher(10_000)],
        )
        b.add(
            'emc_storage',
            'Link Storage',
            'projectexpansion:basic_emc_storage',
            3,
            0,
            ['emc_link'],
            tasks=[Item('projectexpansion:basic_emc_storage', 1, crafted=True)],
            desc=[
                'Stores a large amount of EMC outside your account, handy for machines that should draw their own supply.'
            ],
            rewards=[Voucher(10_000)],
        )
        b.add(
            'relay_up',
            'Better Relays',
            'projectexpansion:dark_relay',
            0,
            1,
            ['basic_collector'],
            tasks=[Item('projectexpansion:dark_relay', 1, crafted=True)],
            desc=['Each tier of relay moves EMC faster and adds a bigger bonus. The next tier is the Dark Relay.'],
            rewards=[Voucher(10_000)],
        )
        b.add(
            'pipe',
            'EMC Pipes',
            'projectexpansion:emc_pipe',
            1,
            1,
            ['emc_link'],
            tasks=[Item('projectexpansion:emc_pipe', 8)],
            desc=[
                'EMC Pipes carry EMC between blocks. Run one from a collector farm into a link and the factory feeds your account.'
            ],
            rewards=[Voucher(10_000)],
        )
        b.add(
            'compressed',
            'Compressed Collectors',
            'projectexpansion:basic_compressed_collector',
            2,
            1,
            ['basic_collector'],
            tasks=[Item('projectexpansion:basic_compressed_collector', 1, crafted=True)],
            desc=[
                'Compressed collectors pack many collectors into one block, saving a lot of space for the same output.'
            ],
            rewards=[Voucher(25_000)],
        )
        b.add(
            'tablet',
            'Arcane Transmutation',
            'projectexpansion:arcane_transmutation_tablet',
            3,
            1,
            ['compressed'],
            tasks=[Item('projectexpansion:arcane_transmutation_tablet', 1, crafted=True)],
            desc=[
                'The Arcane Tablet is the large-scale version of block transmutation, handy for building and terraforming.'
            ],
            rewards=[Voucher(50_000)],
        )
        b.add(
            'mid_collector',
            'Orange Collector (MK 13)',
            'projectexpansion:orange_collector',
            0,
            2,
            ['compressed'],
            tasks=[Item('projectexpansion:orange_collector', 1, crafted=True)],
            desc=[
                'Thirteen tiers up. Output grows enormously with every tier, and so does the price of the materials.'
            ],
            rewards=[Voucher(250_000)],
        )
        b.add(
            'final_collector',
            'The Final Collector',
            'projectexpansion:final_collector',
            1,
            2,
            ['mid_collector'],
            tasks=[Item('projectexpansion:final_collector', 1, crafted=True)],
            desc=[
                'The sixteenth and last collector. Building one is a statement.',
                'Compare what it earns with your Estate income. Which engine do you trust?',
            ],
            rewards=[Voucher(2_000_000), Deed('spring')],
            subtitle='Capstone',
        )
        return b.quests
