from typing import override

from packwright.features.quests.model import Advancement, Chapter, Custom, Give, Kill, Quest
from packwright.integrations.equivalent_access.rewards import Compass, Voucher


class TutorialChapter(Chapter):
    """First hour: the starter rewards, the Transmutation key, income, finding places and your first fight."""

    key = 'tutorial'
    title = 'First Steps'
    icon = 'minecraft:oak_sapling'
    shape = 'circle'
    accent = (120, 170, 90)
    group = ''

    @override
    def milestones(self) -> list:
        return [
            (
                'first_generator',
                'generators',
                1,
                'income',
                'You now own a generator. It earns EMC every minute, even while you explore.',
            )
        ]

    @override
    def quests(self) -> list[Quest]:
        return [
            Quest(
                'welcome',
                'Reborn',
                'mushoku_tensei:journal',
                0,
                0,
                desc=[
                    'You died, and woke up in a world of swords and sorcery.',
                    'You start with just your Quest Book. Claim the reward for this quest to get a backpack for your first supplies.',
                    'At first login you chose the origin of your soul and your race: every race can reach every goal in this book.',
                ],
                rewards=[Give('sophisticatedbackpacks:backpack'), Voucher(1000)],
                subtitle='Welcome',
            ),
            Quest(
                'kit',
                'Awakening',
                'equivalent_access:knowledge_scroll',
                3,
                0,
                ['welcome'],
                desc=[
                    'Your soul remembers something of the old world: the secret of Equivalent Exchange.',
                    'You do not need a table in your pocket. Press the "{key.equivalent_access.open_codex}" key (rebind it in Options > Controls) to open your Transmutation interface anywhere. The tabs at the top lead to your Estate and more.',
                    'Claim the reward, then right-click the Voucher to bank your starting EMC. You will spend it on your first generator soon. Tick the box once you have opened the interface.',
                ],
                rewards=[Voucher(500)],
            ),
            Quest(
                'stone',
                'Stone Age',
                'minecraft:cobblestone',
                6,
                3,
                ['kit'],
                tasks=[Advancement('minecraft:story/mine_stone')],
                desc=[
                    'Punch a tree for logs, make a crafting table and a wooden pickaxe, then mine stone. This quest completes when you earn the Stone Age advancement.',
                    'Crafting your own tools teaches the basics.',
                ],
                rewards=[Voucher(100)],
            ),
            Quest(
                'iron',
                'Hot Stuff',
                'minecraft:iron_ingot',
                3,
                3,
                ['stone'],
                tasks=[Advancement('minecraft:story/smelt_iron')],
                desc=[
                    'Find iron ore, smelt it in a furnace and take out an iron ingot.',
                    'Remember: ores and raw materials have no EMC on purpose, so they cannot be burned for value. Smelt first, then they are worth 256 EMC each.',
                ],
                rewards=[Give('minecraft:torch', 16), Voucher(250)],
            ),
            Quest(
                'income',
                'Your First Generator',
                'minecraft:crafting_table',
                0,
                6,
                [],
                tasks=[Custom('Own a generator')],
                desc=[
                    'Your soul earns a little EMC every minute just by being alive. Generators earn more, and they exist only in your Codex: nothing is placed in the world.',
                    'Open the Codex ("{key.equivalent_access.open_codex}" key), switch to the Estate tab and buy an Apprentice\'s Workshop with your vouchers. Each one you own earns EMC every minute, and the next one costs a little more.',
                    'Achievements in The Estate chapter reward growing your income.',
                ],
                rewards=[Voucher(100)],
            ),
            Quest(
                'compass',
                'Finding Places',
                'minecraft:compass',
                3,
                6,
                ['income'],
                desc=[
                    "A Surveyor's Compass finds the nearest structure of one kind. Right-click it and it tells you the direction and distance.",
                    'This one is set to villages. Find one, trade, and use its beds and workstations.',
                ],
                rewards=[Compass('#minecraft:village')],
            ),
            Quest(
                'night',
                'Survive the Night',
                'minecraft:iron_sword',
                6,
                6,
                ['compass'],
                tasks=[Kill('minecraft:zombie', 3)],
                desc=[
                    'Night brings monsters. Defeat three zombies with your stone sword. Stay near your shelter and keep some food on you.'
                ],
                rewards=[Give('minecraft:cooked_beef', 8)],
            ),
            Quest(
                'magic',
                'First Magic',
                'mushoku_tensei:high_magic_stone',
                6,
                9,
                ['night'],
                desc=[
                    'Open your player information screen ("{key.mushoku_tensei.open_player_info}") to see your stats and spells. Choose a spell, then use "{key.mushoku_tensei.cast_spell}" to cast it.',
                    'The "{key.mushoku_tensei.cycle_spell}" key opens the spell wheel. Spells need mana and a rank in their school: elementary spells are the place to start.',
                    'Tick the box once you have cast a spell.',
                ],
                rewards=[Give('minecraft:experience_bottle', 8)],
            ),
            Quest(
                'guild',
                "The Adventurers' Guild",
                'minecraft:emerald',
                3,
                9,
                ['magic'],
                desc=[
                    'Adventurers register at the Guild and take ranked requests (F up to S). You may take requests up to one rank above your own.',
                    'Labyrinths are graded E to S too. This compass is set to a rank E labyrinth: use it to find your first one. Do not go in unprepared.',
                    'From here the book branches into themes. The Training shop in the Codex sells Summoning Sigils of what you have defeated.',
                ],
                rewards=[Give('minecraft:emerald', 4), Compass('mushoku_tensei:labyrinth_e'), Voucher(1_000)],
            ),
        ]
