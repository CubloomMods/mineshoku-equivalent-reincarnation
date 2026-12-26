from typing import TYPE_CHECKING, override

if TYPE_CHECKING:
    from packwright.features.quests.model import Quest
from packwright.features.quests.book import Book
from packwright.features.quests.model import Chapter, Interact, Item, Structure
from packwright.integrations.equivalent_access.rewards import Compass, Voucher


class ArtificerChapter(Chapter):
    """The quests that lead from the artificer's workbench to a working automaton and the first Magic Armor."""

    key = 'artificer'
    title = 'The Artificer'
    icon = 'mushoku_tensei:artificer_bench'
    shape = 'gear'
    accent = (90, 160, 180)
    group = 'mineshoku'

    @override
    def quests(self) -> list[Quest]:
        b = Book()
        b.add(
            'bench',
            "The Artificer's Workbench",
            'mushoku_tensei:artificer_bench',
            0,
            0,
            tasks=[
                Item('mushoku_tensei:artificer_bench', 1, crafted=True),
                Interact('mushoku_tensei:artificer_bench'),
            ],
            desc=[
                'Mineshoku lets you build things that move on mana: tools that fight, carry and guard.',
                'This chapter goes from the first workbench to a doll that stands up on its own.',
            ],
            rewards=[Voucher(2_500), Compass('mushoku_tensei:artificer_workshop')],
            subtitle='Begin',
        )
        b.add(
            'workshop',
            'An Abandoned Workshop',
            'mushoku_tensei:ancient_fragment',
            1,
            0,
            ['bench'],
            tasks=[Structure('mushoku_tensei:artificer_workshop')],
            desc=[
                'Others built dolls before you. Follow the compass to an artificer workshop and see what they left.',
                'Its chests can hold parts and schematics worth studying.',
            ],
            rewards=[Voucher(5_000)],
        )
        b.add(
            'research',
            'Research',
            'mushoku_tensei:experiment_bench',
            0,
            1,
            ['bench'],
            tasks=[
                Item('mushoku_tensei:experiment_bench', 1, crafted=True),
                Interact('mushoku_tensei:experiment_bench'),
                Item('mushoku_tensei:doll_research_notes', 1, crafted=True),
            ],
            desc=[
                'Research grows from what you actually do, and the Research Journal records what you have documented.',
                'Set up an Experiment Bench and keep the Automaton Book at hand.',
            ],
            rewards=[Voucher(2_500)],
        )
        b.add(
            'stand',
            'The Joint Test Stand',
            'mushoku_tensei:joint_stand',
            1,
            1,
            ['research'],
            tasks=[Item('mushoku_tensei:joint_stand', 1, crafted=True), Interact('mushoku_tensei:joint_stand')],
            desc=['Every joint and core is tried here before it goes into a body. A trial needs mana.'],
            rewards=[Voucher(2_500)],
        )
        b.add(
            'hinge',
            'A Hinge',
            'mushoku_tensei:calibrated_hinge',
            2,
            1,
            ['stand'],
            tasks=[Item('mushoku_tensei:hinge_assembly', 1, crafted=True)],
            desc=[
                'Craft a Hinge Assembly, mount it on the stand, set its strength and run trials until it is stable.',
                'Too weak and it sags. Too strong and it shakes. A stable run gives you a Calibrated Hinge.',
            ],
            rewards=[Voucher(5_000)],
        )
        b.add(
            'stone',
            'A Core Stone',
            'mushoku_tensei:engraved_core_stone',
            0,
            2,
            ['research'],
            tasks=[Item('mushoku_tensei:core_stone_blank', 1, crafted=True)],
            desc=[
                'Craft a Core Stone Blank and sneak-use it to choose what it will do, then engrave it at a Research Desk with a Loupe.',
                'You need to understand core architecture first.',
            ],
            rewards=[Voucher(5_000)],
        )
        b.add(
            'core',
            'The Automaton Core',
            'mushoku_tensei:automaton_core',
            1,
            2,
            ['stand', 'stone'],
            tasks=[Item('mushoku_tensei:core_frame', 1, crafted=True)],
            desc=[
                'Craft a Core Frame and seat seven engraved stones in it to get an Assembled Core.',
                'Power it up on the Joint Test Stand and find the right current cap: it becomes an Automaton Core.',
            ],
            rewards=[Voucher(25_000)],
        )
        b.add(
            'cradle',
            'The Assembly Stand',
            'mushoku_tensei:assembly_cradle',
            2,
            2,
            ['core'],
            tasks=[
                Item('mushoku_tensei:assembly_cradle', 1, crafted=True),
                Interact('mushoku_tensei:assembly_cradle'),
            ],
            desc=['The body is built here, part by part. The core goes in last.'],
            rewards=[Voucher(5_000)],
        )
        b.add(
            'automaton',
            'It Stands Up',
            'mushoku_tensei:automaton_core',
            3,
            2,
            ['cradle', 'hinge'],
            tasks=[Interact('mushoku_tensei:automaton', 'entity_type', hint='')],
            desc=[
                'Finish the body and stand it up. It starts dormant: feed it a charged Mana Crystal.',
                'It can escort you, stand watch or gather items.',
            ],
            rewards=[Voucher(25_000)],
        )
        b.add(
            'arm',
            "The Artificer's Arm",
            'mushoku_tensei:artificer_arm',
            3,
            1,
            ['hinge'],
            tasks=[Item('mushoku_tensei:artificer_arm', 1, crafted=True)],
            desc=['A gauntlet that moves on mana: the first step toward Magic Armor.'],
            rewards=[Voucher(10_000)],
        )
        b.add(
            'armor',
            'Magic Armor',
            'mushoku_tensei:magic_armor_cuirass',
            4,
            1,
            ['arm'],
            tasks=[Item('mushoku_tensei:magic_armor_cuirass', 1, crafted=True)],
            desc=['Wear the machine yourself. While it runs, the arm costs you nothing extra.'],
            rewards=[Voucher(25_000)],
        )
        return b.quests
