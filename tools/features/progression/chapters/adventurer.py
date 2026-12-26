from typing import TYPE_CHECKING, override

if TYPE_CHECKING:
    from packwright.features.quests.model import Quest
from packwright.features.quests.book import Book
from packwright.features.quests.model import Advancement, Chapter, Dimension, Item, Kill, Structure
from packwright.integrations.equivalent_access.rewards import Compass, Voucher


class AdventurerChapter(Chapter):
    """Vanilla progression, as real tasks: the Nether, the Stronghold, the End and the bosses."""

    key = 'adventurer'
    title = 'The Adventurer'
    icon = 'minecraft:ender_eye'
    shape = 'rsquare'
    accent = (150, 130, 80)
    group = 'world'

    @override
    def quests(self) -> list[Quest]:
        b = Book()
        b.add(
            'nether',
            'Into the Nether',
            'minecraft:obsidian',
            0,
            0,
            tasks=[Dimension('minecraft:the_nether')],
            desc=[
                'Build a portal and enter the Nether. Bring good armour and plenty of food: the Nether is dangerous.'
            ],
            rewards=[Voucher(5_000)],
            subtitle='Begin',
        )
        b.add(
            'fortress',
            'A Terrible Fortress',
            'minecraft:nether_bricks',
            1,
            0,
            ['nether'],
            tasks=[Structure('minecraft:fortress')],
            desc=[
                'Nether fortresses hold blaze spawners and wither skeletons: blaze rods for brewing and the skulls for a very bad idea.'
            ],
            rewards=[Voucher(5_000), Compass('minecraft:bastion_remnant')],
        )
        b.add(
            'bastion',
            'Bastion Remnant',
            'minecraft:gilded_blackstone',
            2,
            0,
            ['fortress'],
            tasks=[Structure('minecraft:bastion_remnant')],
            desc=['Piglins guard a vault of gold. Wear a piece of gold armour and they will not attack.'],
            rewards=[Voucher(10_000)],
        )
        b.add(
            'netherite',
            'Netherite',
            'minecraft:netherite_ingot',
            3,
            0,
            ['bastion'],
            tasks=[Item('minecraft:netherite_ingot', 1)],
            desc=[
                'Dig for ancient debris deep in the Nether. It has the highest EMC of any normal material: 57,344 per ingot.'
            ],
            rewards=[Voucher(25_000)],
        )
        b.add(
            'eye',
            'Eye Spy',
            'minecraft:ender_eye',
            0,
            1,
            ['fortress'],
            tasks=[Advancement('minecraft:story/follow_ender_eye')],
            desc=['Throw an eye of ender and follow it. It leads to the stronghold.'],
            rewards=[Voucher(10_000), Compass('minecraft:stronghold')],
        )
        b.add(
            'stronghold',
            'The Stronghold',
            'minecraft:end_portal_frame',
            1,
            1,
            ['eye'],
            tasks=[Structure('minecraft:stronghold')],
            desc=['The stronghold holds the portal to the End. Find the room with the portal frame.'],
            rewards=[Voucher(10_000)],
        )
        b.add(
            'warden',
            'Do Not Wake the Warden',
            'minecraft:sculk_catalyst',
            2,
            1,
            ['stronghold'],
            tasks=[Kill('minecraft:warden', 1)],
            desc=[
                'The deepest thing in the world. It is blind, but it hears everything, and it hits for more than a hundred health.',
                'This is optional and almost certainly a bad idea.',
            ],
            rewards=[Voucher(100_000)],
            subtitle='Challenge',
        )
        b.add(
            'wither',
            'The Wither',
            'minecraft:nether_star',
            3,
            1,
            ['netherite'],
            tasks=[Kill('minecraft:wither', 1)],
            desc=['Build it, fight it, win. The nether star it drops is the key to beacons.'],
            rewards=[Voucher(100_000)],
            subtitle='Boss',
        )
        b.add(
            'end',
            'The End',
            'minecraft:end_stone',
            0,
            2,
            ['stronghold'],
            tasks=[Dimension('minecraft:the_end')],
            desc=['Light the portal and jump in. The dragon waits.'],
            rewards=[Voucher(25_000)],
        )
        b.add(
            'dragon',
            'Free the End',
            'minecraft:dragon_head',
            1,
            2,
            ['end'],
            tasks=[Kill('minecraft:ender_dragon', 1)],
            desc=['Destroy the crystals, then fell the dragon. Bring plenty of arrows, and bring blocks to bridge.'],
            rewards=[Voucher(250_000)],
            subtitle='Boss',
        )
        b.add(
            'end_city',
            'End City',
            'minecraft:purpur_block',
            2,
            2,
            ['dragon'],
            tasks=[Structure('minecraft:end_city')],
            desc=['Cities of purpur in the outer End. Ships in the sky hold the elytra.'],
            rewards=[Voucher(50_000)],
        )
        b.add(
            'elytra',
            'Wings',
            'minecraft:elytra',
            3,
            2,
            ['end_city'],
            tasks=[Item('minecraft:elytra', 1)],
            desc=['The only wings in the game. Fly with fireworks and never walk again.'],
            rewards=[Voucher(250_000)],
            subtitle='Capstone',
        )
        return b.quests
