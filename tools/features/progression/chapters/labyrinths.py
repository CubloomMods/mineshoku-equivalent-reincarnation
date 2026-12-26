from typing import TYPE_CHECKING, override

if TYPE_CHECKING:
    from packwright.features.quests.model import Quest
from packwright.features.quests.book import Book
from packwright.features.quests.model import Chapter, Kill, Reward, Structure
from packwright.integrations.equivalent_access.rewards import Compass, Deed, Voucher


class LabyrinthsChapter(Chapter):
    """Structures and bosses. Every visit quest hands out the compass for the next place; every lair gives a one-time sigil."""

    key = 'labyrinths'
    title = 'Labyrinths and Dragons'
    icon = 'mushoku_tensei:labyrinth_core'
    shape = 'octagon'
    accent = (170, 90, 200)
    group = 'mineshoku'

    @override
    def quests(self) -> list[Quest]:
        b = Book()
        b.add(
            'guild',
            "The Adventurers' Guild",
            'mushoku_tensei:guild_emblem',
            0,
            0,
            desc=[
                'Register at the Guild and accept a request. Ranks run F, E, D, C, B, A, S, and you may take requests up to one rank above yours.',
                'Labyrinths use the same grades. A labyrinth shows its grade at the entrance: do not enter above your station.',
                'Tick the box when you have registered.',
            ],
            rewards=[Voucher(500)],
            subtitle='Begin',
        )
        # labyrinths: visit E -> compass D -> ... -> S
        grades = ['e', 'd', 'c', 'b', 'a', 's']
        reward_vouchers = [2_500, 5_000, 10_000, 25_000, 100_000, 500_000]
        prev = 'guild'
        for i, g in enumerate(grades):
            nxt = grades[i + 1] if i + 1 < len(grades) else None
            rewards: list[Reward] = [Voucher(reward_vouchers[i])]
            if nxt:
                rewards.append(Compass('mushoku_tensei:labyrinth_' + nxt))
            if g == 'd':
                rewards.append(Compass('mushoku_tensei:red_dragon_nest'))  # the next quest asks for a dragon nest
            b.add(
                'labyrinth_' + g,
                'Rank %s Labyrinth' % g.upper(),
                'mushoku_tensei:labyrinth_circle',
                i % 3,
                1 + i // 3,
                [prev],
                tasks=[Structure('mushoku_tensei:labyrinth_' + g)],
                desc=[
                    'Find and enter a Rank %s labyrinth. Its guardians guard its core, and its traps teleport the careless.'
                    % g.upper(),
                    'Use your compass: it tells you the direction and distance. Bring food, light and an escape plan.',
                ],
                rewards=rewards,
            )
            prev = 'labyrinth_' + g
        # dragons
        dragons = [
            ('red', 'Red Dragon', 'mushoku_tensei:dragon_scale_red', 'red_dragon_lair', 25_000),
            ('blue', 'Blue Dragon', 'mushoku_tensei:dragon_scale_blue', 'blue_dragon_lair', 25_000),
            ('earth', 'Earth Dragon', 'mushoku_tensei:dragon_scale_earth', 'earth_dragon_lair', 25_000),
            ('snow', 'Snow Dragon', 'mushoku_tensei:dragon_scale_snow_dragon', 'snow_dragon_lair', 25_000),
        ]
        b.add(
            'dragons',
            'Where Dragons Sleep',
            'mushoku_tensei:dragon_bone',
            0,
            3,
            ['labyrinth_d'],
            tasks=[Structure('mushoku_tensei:red_dragon_nest')],
            desc=[
                'Dragons nest in the high places of the world, each kind in its own land. Their scales are worth a million EMC and more.',
                'Your last compass points at a red dragon nest, a surface site in the mountains. Find it: dragons sleep in deeper lairs nearby.',
                'The Training shop in the Codex sells a Summoning Sigil of each dragon, for practice.',
            ],
            rewards=[Compass('mushoku_tensei:red_dragon_lair')],
        )
        col = 1
        for key, name, icon, lair, vouch in dragons:  # noqa: B007
            b.add(
                key + '_lair',
                '%s Lair' % name,
                icon,
                col,
                3,
                ['dragons'],
                tasks=[Structure('mushoku_tensei:' + lair)],
                desc=[
                    'Find the lair of the %s. It is a hostile place: arrive well prepared.' % name,
                    'Come back for the dragon itself when you are ready: the Training shop sells a sigil to practise on first.',
                ],
                rewards=[Voucher(5_000)],
            )
            col += 1
        row = 4
        col = 0
        for key, name, vouch in [
            ('red', 'Red Dragon', 100_000),
            ('blue', 'Blue Dragon', 100_000),
            ('earth', 'Earth Dragon', 100_000),
            ('snow', 'Snow Dragon', 100_000),
        ]:
            b.add(
                key + '_dragon',
                'Slay the %s' % name,
                'minecraft:dragon_breath',
                col,
                row,
                [key + '_lair'],
                tasks=[Kill('mushoku_tensei:%s_dragon' % key, 1)],
                desc=[
                    'Defeat the %s. It breathes, it flies, and it hits hard. Fight on solid ground with a shield and a plan.'
                    % name,
                    'Its scale and bone are worth millions of EMC and cannot be crafted.',
                ],
                rewards=[Voucher(vouch)],
            )
            col += 1  # noqa: SIM113
        b.add(
            'bosses',
            'The Great Beasts',
            'mushoku_tensei:behemoth_core',
            0,
            5,
            ['red_dragon', 'blue_dragon'],
            tasks=[Kill('mushoku_tensei:snow_drake', 1)],
            desc=[
                'Beyond the dragons lie older, stranger things: the Behemoth, the Fenris Wolf and the Elder Treant.',
                'First prove yourself on a lesser dragon: slay a snow drake. Check your Bestiary for where each great beast lives.',
                'The Training shop sells a sigil of each, to practise on.',
            ],
            rewards=[Voucher(10_000)],
        )
        b.add(
            'behemoth',
            'Slay the Behemoth',
            'mushoku_tensei:behemoth_core',
            1,
            5,
            ['bosses'],
            tasks=[Kill('mushoku_tensei:behemoth', 1)],
            desc=['A colossus of rock and hide. Its core is worth six million EMC.'],
            rewards=[Voucher(250_000)],
        )
        b.add(
            'fenris',
            'Slay the Fenris Wolf',
            'mushoku_tensei:fenris_fang',
            2,
            5,
            ['behemoth'],
            tasks=[Kill('mushoku_tensei:fenris_wolf', 1)],
            desc=['A wolf the size of a house, with a fang worth eight million EMC.'],
            rewards=[Voucher(500_000)],
        )
        b.add(
            'treant',
            'Slay the Elder Treant',
            'mushoku_tensei:treant_heartwood',
            3,
            5,
            ['fenris'],
            tasks=[Kill('mushoku_tensei:elder_treant', 1)],
            desc=['Fire is the answer. Its heartwood is worth eight million EMC.'],
            rewards=[Voucher(500_000)],
        )
        b.add(
            'wyverns',
            'Wyvern Hunter',
            'minecraft:phantom_membrane',
            0,
            6,
            ['dragons'],
            tasks=[Kill('mushoku_tensei:wyvern', 3)],
            desc=['The lesser cousins of dragons. Bring a bow.'],
            rewards=[Voucher(10_000)],
        )
        b.add(
            's_rank',
            'S-Rank Challenge',
            'mushoku_tensei:labyrinth_core',
            1,
            6,
            ['labyrinth_s', 'treant'],
            desc=[
                'You have walked the labyrinths and slain the great beasts. The last challenge belongs to you alone.',
                'Tick the box when you are ready for whatever comes next.',
            ],
            rewards=[Voucher(2_000_000), Deed('hall')],
            subtitle='Capstone',
        )
        return b.quests
