from typing import TYPE_CHECKING, override

if TYPE_CHECKING:
    from packwright.features.quests.model import Quest
from packwright.features.quests.book import Book
from packwright.features.quests.model import Chapter, Reward, Structure
from packwright.integrations.equivalent_access.rewards import Compass, Voucher


class ExplorationChapter(Chapter):
    """Visit real structures. Each visit rewards the compass for the next one."""

    key = 'exploration'
    title = 'Exploration'
    icon = 'minecraft:compass'
    shape = 'rsquare'
    accent = (150, 130, 80)
    group = 'world'

    # (key, title, structure id, icon, text, voucher, next compass or None)
    STOPS = [
        (
            'village',
            'A Village',
            'minecraft:village_plains',
            'minecraft:bell',
            'Walk into a village. Trade, sleep, and take what you need.',
            500,
            'betterdungeons:small_dungeon',
        ),
        (
            'small_dungeon',
            'A Small Dungeon',
            'betterdungeons:small_dungeon',
            'minecraft:spawner',
            "A dungeon from YUNG's Better Dungeons. Expect traps, spawners and chests.",
            1_000,
            'bettermineshafts:mineshaft_oak',
        ),
        (
            'mineshaft',
            'The Old Mines',
            'bettermineshafts:mineshaft_oak',
            'minecraft:rail',
            'Abandoned mineshafts hold chests of rails, iron and the occasional surprise.',
            1_000,
            'minecraft:desert_pyramid',
        ),
        (
            'pyramid',
            'Desert Pyramid',
            'minecraft:desert_pyramid',
            'minecraft:sandstone',
            'Beware the pressure plate. Mind the TNT beneath it.',
            2_500,
            'minecraft:pillager_outpost',
        ),
        (
            'outpost',
            'Pillager Outpost',
            'minecraft:pillager_outpost',
            'minecraft:crossbow',
            'Pillagers guard it. Approach with armour and a plan.',
            2_500,
            'minecraft:shipwreck',
        ),
        (
            'shipwreck',
            'A Shipwreck',
            'minecraft:shipwreck',
            'minecraft:oak_boat',
            'Sunken treasure: maps, iron and emeralds.',
            2_500,
            'minecraft:mansion',
        ),
        (
            'mansion',
            'Woodland Mansion',
            'minecraft:mansion',
            'minecraft:totem_of_undying',
            'A mansion in the deep forest, full of illagers. Bring a good sword.',
            10_000,
            'minecraft:ancient_city',
        ),
        (
            'ancient_city',
            'The Ancient City',
            'minecraft:ancient_city',
            'minecraft:sculk_shrieker',
            'Deep beneath the world. Walk softly, and never run.',
            25_000,
            'minecraft:monument',
        ),
        (
            'monument',
            'Ocean Monument',
            'minecraft:monument',
            'minecraft:prismarine_bricks',
            'Guardians and elder guardians keep it. You need water breathing.',
            25_000,
            'minecraft:trial_chambers',
        ),
        (
            'trial',
            'Trial Chambers',
            'minecraft:trial_chambers',
            'minecraft:trial_key',
            'Challenge rooms, spawners, and vaults that need keys. Go with friends.',
            50_000,
            None,
        ),
    ]

    @override
    def quests(self) -> list[Quest]:
        b = Book()
        b.add(
            'compass',
            "Surveyor's Compass",
            'minecraft:compass',
            0,
            0,
            desc=[
                'The compass in your hand points at one kind of structure. Right-click it and it tells you the direction and distance.',
                'Every visit below rewards a compass for the next place. Tick the box when ready.',
            ],
            rewards=[Compass('minecraft:village_plains')],
            subtitle='Begin',
        )
        prev = 'compass'
        for i, (key, title, struct, icon, text, vouch, nxt) in enumerate(self.STOPS):
            rewards: list[Reward] = [Voucher(vouch)]
            if nxt:
                rewards.append(Compass(nxt))
            col, row = (i + 1) % 4, (i + 1) // 4
            b.add(
                key,
                title,
                icon,
                col,
                row,
                [prev],
                tasks=[Structure(struct)],
                desc=[text, 'This quest completes when you arrive.'],
                rewards=rewards,
            )
            prev = key
        return b.quests
