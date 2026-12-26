from typing import override

from packwright.features.quests.model import Chapter, Quest


class WelcomeChapter(Chapter):
    """Showcase: what this modpack is, the world, the controls and how the book works. No gameplay required."""

    key = 'welcome_guide'
    title = 'Welcome'
    icon = 'mushoku_tensei:journal'
    shape = 'rsquare'
    accent = (232, 192, 96)
    group = ''

    @override
    def quests(self) -> list[Quest]:
        return [
            Quest(
                'premise',
                'The Premise',
                'mushoku_tensei:journal',
                0,
                0,
                desc=[
                    'You died, and woke up in a world of swords and sorcery. Mineshoku gives you races, spells, Battle Aura, forging, ranked labyrinths and dragons. ProjectE gives you Equivalent Exchange: everything has an EMC value, and what you learn you can create again.',
                    'EMC is stored on you and never drops when you die. Drop an item into your Codex to learn it, and buy generators on its Estate tab to earn EMC while you explore. Ores and raw materials have no EMC on purpose: smelt them first.',
                    'Nothing here is mandatory in order. Pick the path that sounds fun.',
                ],
                subtitle='Start here',
            ),
            Quest(
                'world',
                'The World',
                'waystones:waystone',
                3,
                0,
                ['premise'],
                desc=[
                    "Dungeons, mineshafts, many village styles and Mineshoku's own labyrinths and dragon lairs wait to be explored. Waystones let you travel between places you have visited, and Lootr gives every player their own copy of dungeon loot.",
                    'Lost? A Surveyor\'s Compass finds the nearest structure of one kind, free to use. JEI shows recipes, Jade shows what you look at, and FTB Chunks opens its map with the "{key.ftbchunks.map}" key.',
                ],
            ),
            Quest(
                'controls',
                'Controls',
                'minecraft:lever',
                6,
                0,
                ['world'],
                desc=[
                    'Open the Codex (Transmutation, Estate): the "{key.equivalent_access.open_codex}" key. Player information: "{key.mushoku_tensei.open_player_info}". Cast: "{key.mushoku_tensei.cast_spell}". Spell wheel: "{key.mushoku_tensei.cycle_spell}".',
                    'Battle Aura: "{key.mushoku_tensei.toggle_touki}" and "{key.mushoku_tensei.cycle_touki_intensity}". Sword technique: "{key.mushoku_tensei.use_technique}" and "{key.mushoku_tensei.cycle_technique}". Dodge: "{key.mushoku_tensei.dodge}". Guard: "{key.mushoku_tensei.guard}". Lock on: "{key.mushoku_tensei.lock_on}".',
                    'The names above are the names in Options > Controls, where every key can be changed.',
                ],
            ),
            Quest(
                'rules',
                'Rules and Rewards',
                'minecraft:clock',
                9,
                0,
                ['controls'],
                desc=[
                    "This pack changes none of Minecraft's rules: difficulty, hunger, sleeping and death work as in vanilla, and you can change them yourself. The challenge is building and scaling your EMC.",
                    'Quests with a checkmark ask you to tick them; the others complete by doing something. Rewards are real items: EMC Vouchers, Knowledge Scrolls, Generator Deeds and compasses. Right-click to use them.',
                    'This is a beta: please report anything odd. Welcome to your second life.',
                ],
            ),
        ]
