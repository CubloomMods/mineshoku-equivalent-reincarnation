from typing import TYPE_CHECKING, override

if TYPE_CHECKING:
    from packwright.features.quests.model import Quest
from packwright.features.quests.book import Book
from packwright.features.quests.model import Advancement, Chapter, Give, Interact, Item, Stat
from packwright.integrations.equivalent_access.rewards import Voucher


class HomeChapter(Chapter):
    """The quests about building a comfortable home."""

    key = 'comfortable_life'
    title = 'A Comfortable Life'
    icon = 'minecraft:red_bed'
    shape = 'rsquare'
    accent = (120, 170, 90)
    group = 'world'

    @override
    def quests(self) -> list[Quest]:
        b = Book()
        b.add(
            'shelter',
            'A Roof Over Your Head',
            'minecraft:oak_door',
            0,
            0,
            tasks=[Item('minecraft:oak_door', 1, crafted=True)],
            desc=[
                'Build a house. Anything works: a roof, four walls and a door keep most monsters out.',
                'Medieval-style villages and dungeons around the world are worth looting for building ideas.',
            ],
            rewards=[Voucher(250)],
            subtitle='Begin',
        )
        b.add(
            'bed',
            'Sleep Tight',
            'minecraft:red_bed',
            1,
            0,
            ['shelter'],
            tasks=[Advancement('minecraft:adventure/sleep_in_bed')],
            desc=['Sleeping through the night skips the dark and sets your spawn point.'],
            rewards=[Voucher(250)],
        )
        b.add(
            'furnace',
            'Smelting',
            'minecraft:furnace',
            2,
            0,
            ['shelter'],
            tasks=[Item('minecraft:furnace', 1, crafted=True), Stat('minecraft:interact_with_furnace')],
            desc=[
                'The humble furnace. You will replace it soon enough, but every empire starts here.',
                'Craft one, then open it to put something in: the quest finishes when you have used it.',
            ],
            rewards=[Voucher(250)],
        )
        b.add(
            'farm',
            'Your First Crops',
            'minecraft:wheat_seeds',
            3,
            0,
            ['shelter'],
            tasks=[Advancement('minecraft:husbandry/plant_seed')],
            desc=[
                'Plant a seed. Food is cheap in EMC, but a farm keeps you fed without a trip to the Transmutation interface.'
            ],
            rewards=[Voucher(250)],
        )
        b.add(
            'iron',
            'Iron Age',
            'minecraft:iron_ingot',
            0,
            1,
            ['furnace'],
            tasks=[Item('minecraft:iron_ingot', 32)],
            desc=[
                'Iron is worth 256 EMC and the basis of most recipes. Raw ores and ore blocks deliberately have no EMC: smelt them first.'
            ],
            rewards=[Voucher(1_000)],
        )
        b.add(
            'animals',
            'Animal Husbandry',
            'minecraft:wheat',
            1,
            1,
            ['farm'],
            tasks=[Advancement('minecraft:husbandry/breed_an_animal')],
            desc=['Breed a pair of animals. Leather, wool and food all come from a good pen.'],
            rewards=[Voucher(500)],
        )
        b.add(
            'trade',
            'A Fair Price',
            'minecraft:emerald',
            2,
            1,
            ['iron'],
            tasks=[Advancement('minecraft:adventure/trade')],
            desc=[
                'Trade with a villager. Emeralds are worth 16,384 EMC, so a good farm of villagers is its own little fortune.'
            ],
            rewards=[Voucher(1_000)],
        )
        b.add(
            'chest',
            'Sophisticated Storage',
            'sophisticatedstorage:chest',
            3,
            1,
            ['iron'],
            tasks=[Item('sophisticatedstorage:chest', 1, crafted=True)],
            desc=[
                'Sophisticated Storage chests and barrels can be upgraded in place. Link several with a Controller for one big inventory.'
            ],
            rewards=[Voucher(1_000)],
        )
        b.add(
            'backpack',
            'Pack Rat',
            'sophisticatedbackpacks:pickup_upgrade',
            0,
            2,
            ['chest'],
            tasks=[Item('sophisticatedbackpacks:pickup_upgrade', 1, crafted=True)],
            desc=[
                'Your backpack has upgrade slots. A Pickup Upgrade sucks items straight in; later add a Magnet, Restock and Feeding.'
            ],
            rewards=[Voucher(2_500)],
        )
        b.add(
            'controller',
            'One Big Chest',
            'sophisticatedstorage:controller',
            1,
            2,
            ['chest'],
            tasks=[Item('sophisticatedstorage:controller', 1, crafted=True)],
            desc=['The controller ties every chest in range into one searchable inventory.'],
            rewards=[Voucher(2_500)],
        )
        b.add(
            'waystone',
            'Home is Where the Waystone Is',
            'waystones:waystone',
            2,
            2,
            ['bed'],
            tasks=[Item('waystones:waystone', 1, crafted=True)],
            desc=[
                'Waystones are teleport points. Right-click one to activate it, then travel between any you have visited.',
                'Warp Scrolls take you to a waystone from anywhere, so a base with one is never far.',
            ],
            rewards=[Voucher(2_500), Give('waystones:warp_scroll', 3)],
        )
        b.add(
            'claim',
            'Claim Your Land',
            'minecraft:filled_map',
            3,
            2,
            ['waystone'],
            desc=[
                'FTB Chunks lets you claim land so your factories are safe. Press the "{key.ftbchunks.map}" key to open the map, drag over the chunks you want and claim them.',
                'Tick the box when you have claimed your base.',
            ],
            rewards=[Voucher(2_500)],
        )
        b.add(
            'lootr',
            'Treasure Hunter',
            'minecraft:chest',
            0,
            3,
            ['waystone'],
            tasks=[Interact('lootr:lootr_chest', hint='')],
            desc=[
                'Dungeon chests are Lootr chests: everyone who opens one gets their own loot, so no one ever steals from another player.',
                'Open your first Lootr chest in a dungeon to finish this quest.',
            ],
            rewards=[Voucher(2_500)],
        )
        return b.quests
