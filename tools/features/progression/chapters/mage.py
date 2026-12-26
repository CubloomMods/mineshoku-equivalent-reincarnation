from collections.abc import Callable
from typing import TYPE_CHECKING, override

from tools.core.constants.progression import CHANTLESS

if TYPE_CHECKING:
    from packwright.features.quests.model import Quest
from packwright.features.quests.book import Book
from packwright.features.quests.model import Chapter, Custom, Detection, Give, Interact, Item, Kill
from packwright.integrations.equivalent_access.rewards import Deed, Voucher
from packwright.integrations.mushoku_tensei import conditions as when
from packwright.integrations.mushoku_tensei.native_rules import NORMAL_SCHOOLS

from tools.features.economy.ladder import RANKS, first_spell_stipend
from tools.features.progression.registry import load_spell_ids

# The first quest pays the Study for Elementary magic and one Elementary spell, whichever school the player picks.
FIRST_SPELL_VOUCHER = first_spell_stipend()
RANK = {r.name: r for r in RANKS}


def in_any_school(*conditions: Callable[..., dict]) -> tuple:
    """One alternative per school: the quest is done when the conditions hold in any one school."""
    return tuple(tuple(c(school) for c in conditions) for school in NORMAL_SCHOOLS)


class MageChapter(Chapter):
    """The quests that take a player from the first spell to the highest ranks."""

    key = 'path_of_the_mage'
    title = 'Path of the Mage'
    icon = 'mushoku_tensei:mage_staff'
    shape = 'circle'
    accent = (138, 108, 216)
    group = 'mineshoku'

    @override
    def quests(self) -> list[Quest]:
        b = Book()
        # --- the first steps: Knowledge, a spell, a cast
        b.add(
            'notes',
            'First Notes',
            'minecraft:book',
            0,
            0,
            tasks=[Item('minecraft:book', 1, crafted=True)],
            desc=[
                'Magic here has two halves. Knowledge is what you understand: it comes from treatises, from study in the Library and a little from casting. Proficiency is what you can do: it comes only from casting, school by school.',
                'Both matter. A spell needs the Proficiency to cast its rank and the Knowledge to learn it. Craft a book, the first page of your notes. It is also what a Research Desk is made around.',
                'The Guild pays a stipend for it: just enough for the Study of Elementary magic and one Elementary spell.',
            ],
            rewards=[Voucher(FIRST_SPELL_VOUCHER)],
            subtitle='Begin',
        )
        b.add(
            'study',
            'Study',
            'mushoku_tensei:treatise',
            0,
            1,
            tasks=[Custom('Study a school up to 10 Knowledge')],
            desc=[
                'Open your Codex ("{key.equivalent_access.open_codex}" key), pick the Library tab and choose a school: Water, Fire, Earth, Wind, Healing, Detox, Barrier, Summoning or Unique. Its first row is Study: Elementary. Buy it to raise that school\'s Knowledge to 10.',
                'You pay only for the Knowledge you are missing. A treatise you find or buy from a librarian (tiers 1 to 3 for 8, 16 and 32 emeralds, school at random) adds Knowledge too and makes the Study cheaper.',
                'You choose your first school now; every other school is studied separately.',
            ],
        )
        b.add(
            'first_spell',
            'Your First Spell',
            'mushoku_tensei:spell_tome',
            0,
            2,
            ['study'],
            tasks=[Custom('Learn an Elementary spell')],
            desc=[
                'With 10 Knowledge you can learn an Elementary spell. Buy one in the same school from the Library: buying it teaches it to you directly.',
                'A spell shows what it still needs in its row: the Proficiency of its rank and the Knowledge for it. Open your player information screen ("{key.mushoku_tensei.open_player_info}") to see your spells, and select one.',
                'A mage casts with a staff in hand, so here is a plain one to start with.',
            ],
            rewards=[Give('mushoku_tensei:mage_staff')],
        )
        b.add(
            'first_cast',
            'First Cast',
            'minecraft:fire_charge',
            0,
            3,
            ['first_spell'],
            tasks=[Custom('Cast a spell')],
            desc=[
                'Cast it: use "{key.mushoku_tensei.cast_spell}" (hold to charge for more power, release to cast). Magic costs mana and takes a chant.',
                'Every spell that lands raises the Proficiency of its school. Casting spells below your rank teaches less, so move up when you can.',
            ],
        )
        b.add(
            'goblins',
            'Target Practice',
            'minecraft:bow',
            1,
            3,
            ['first_cast'],
            tasks=[Kill('mushoku_tensei:goblin', 3)],
            desc=[
                'Goblins are weak and numerous: the traditional first opponent. Defeat three with spells.',
                'Identify them with your journal to learn what they are weak against.',
            ],
            rewards=[Give('minecraft:cooked_beef', 8)],
        )
        # --- ranks
        b.add(
            'intermediate',
            'Intermediate Rank',
            'minecraft:experience_bottle',
            0,
            4,
            ['first_cast'],
            tasks=[Custom('Reach 25 Proficiency in a school')],
            desc=[
                'At 25 Proficiency in a school you reach Intermediate rank in it, and a message tells you so. Only practice earns it: no amount of EMC buys Proficiency.',
                'Elementary spells are enough to get there.',
            ],
        )
        b.add(
            'study_inter',
            'Study: Intermediate',
            'mushoku_tensei:treatise',
            0,
            5,
            ['intermediate'],
            tasks=[Custom('Reach 40 Knowledge in a school')],
            desc=[
                'Intermediate spells need 40 Knowledge in their school, and the Intermediate tab of your Magic screen opens at the same number.',
                "Casting alone stops teaching at 30, so the rest comes from study: the Library's Study: Intermediate sells exactly the missing points (it needs Intermediate Proficiency first), and treatises of tier 2 or more add 40 at once.",
                'Treatises turn up in dungeon, mineshaft and temple chests and are sold by librarians.',
            ],
        )
        b.add(
            'chantless',
            'Chantless Casting',
            'minecraft:feather',
            1,
            5,
            ['intermediate'],
            tasks=[Custom('Reach 40 Proficiency in a school')],
            desc=[
                'With 10 Proficiency you may chant shorter ("{key.mushoku_tensei.cycle_chant_mode}"); with 40 you cast without a chant. It is the strongest way to cast, and the whole point of practice.',
                'Reach 40 Proficiency in any school.',
            ],
        )
        b.add(
            'tome',
            'A Spell Tome',
            'mushoku_tensei:spell_tome',
            2,
            5,
            ['intermediate'],
            tasks=[Item('mushoku_tensei:spell_tome', 1)],
            desc=[
                'Spell tomes cannot be crafted, burned or transmuted. They turn up in dungeon chests, and librarian villagers sell them for emeralds.',
                "Read one to learn its spell for free: it still needs the school's Knowledge and Proficiency.",
            ],
            subtitle='Rare',
        )
        for rank, previous, col in (
            ('advanced', 'study_inter', 0),
            ('saint', 'advanced', 0),
            ('king', 'saint', 0),
            ('emperor', 'king', 0),
            ('god', 'emperor', 0),
        ):
            r = RANK[rank]
            row = 6 + ['advanced', 'saint', 'king', 'emperor', 'god'].index(rank)
            b.add(
                rank,
                '%s Rank' % rank.title(),
                'minecraft:enchanted_book',
                col,
                row,
                [previous],
                tasks=[Custom('Reach %s rank' % rank.title())],
                desc=[
                    '%s magic needs %d Proficiency and %d Knowledge in a school.'
                    % (rank.title(), r.proficiency, r.knowledge)
                ],
            )
        # --- the workshop
        b.add(
            'staff',
            'A Proper Staff',
            'mushoku_tensei:mage_staff',
            4,
            0,
            tasks=[Item('mushoku_tensei:mage_staff', 1, crafted=True)],
            desc=[
                'A staff focuses your mana. The one you were given came as a gift: craft one yourself to learn what it takes, because every better staff starts from the same recipe.'
            ],
        )
        b.add(
            'ink',
            'Circle Ink',
            'mushoku_tensei:circle_ink',
            4,
            1,
            ['staff'],
            tasks=[Item('mushoku_tensei:circle_ink', 4, crafted=True)],
            desc=['Magic circles are drawn with ink. Many circles, many scrolls, much ink.'],
        )
        b.add(
            'desk',
            'Research Desk',
            'mushoku_tensei:research_desk',
            4,
            2,
            ['ink'],
            tasks=[Item('mushoku_tensei:research_desk', 1, crafted=True), Interact('mushoku_tensei:research_desk')],
            desc=[
                'The Research Desk is for circle engineering: learn circle patterns and practise drawing them. It has its own knowledge, separate from your magic Knowledge, and some patterns also need Knowledge in a school.'
            ],
            rewards=[Give('minecraft:paper', 16), Give('minecraft:ink_sac', 4)],
        )
        b.add(
            'inscribe',
            'Inscription Table',
            'mushoku_tensei:inscription_table',
            5,
            2,
            ['desk'],
            tasks=[
                Item('mushoku_tensei:inscription_table', 1, crafted=True),
                Interact('mushoku_tensei:inscription_table'),
            ],
            desc=['Inscribe circles onto scrolls and plates. This is the workshop of a circle mage.'],
        )
        b.add(
            'reservoir',
            'Mana Reservoir',
            'mushoku_tensei:mana_reservoir',
            4,
            3,
            ['desk'],
            tasks=[Item('mushoku_tensei:mana_reservoir', 1, crafted=True)],
            desc=[
                'A reservoir stores mana in the world for altars and machines, so a single mage does not have to pay for everything.'
            ],
        )
        b.add(
            'altar',
            'Infusion Altar',
            'mushoku_tensei:infusion_altar',
            4,
            4,
            ['reservoir'],
            tasks=[
                Item('mushoku_tensei:infusion_altar', 1, crafted=True),
                Item('mushoku_tensei:infusion_pedestal', 4, crafted=True),
                Interact('mushoku_tensei:infusion_altar'),
            ],
            desc=[
                'Place an altar surrounded by pedestals, put materials on them and the altar infuses them using nearby mana.',
                'It needs you to know the circle, and enough mana in your reservoirs.',
            ],
        )
        b.add(
            'sage',
            'Sage Staff',
            'mushoku_tensei:sage_staff',
            4,
            5,
            ['altar'],
            tasks=[Item('mushoku_tensei:sage_staff', 1, crafted=True)],
            desc=[
                'A staff for a master. It needs a mana crystal, which is a rare drop worth a million EMC.',
                'Crafting it yourself proves you hunted the crystal.',
            ],
        )
        b.add(
            'archmage',
            'Archmage Staff',
            'mushoku_tensei:archmage_staff',
            4,
            6,
            ['sage', 'advanced'],
            tasks=[Item('mushoku_tensei:archmage_staff', 1, crafted=True)],
            desc=[
                'The staff of an archmage. It wants a greater magic stone and rare materials from the deep Overworld.',
                'The road is long. The reward is power.',
            ],
            rewards=[Deed('tower')],
            subtitle='Capstone',
        )
        return b.quests

    @override
    def detections(self) -> list:
        spells = load_spell_ids()
        out = [
            Detection('mage_study', 'study', in_any_school(lambda s: when.knowledge(s, 10))),
            Detection('mage_first_spell', 'first_spell', ((when.knows_one_of_spells(spells),),)),
            Detection('mage_first_cast', 'first_cast', in_any_school(lambda s: when.proficiency(s, 0.1))),
            Detection(
                'mage_intermediate',
                'intermediate',
                in_any_school(lambda s: when.proficiency(s, RANK['intermediate'].proficiency)),
            ),
            Detection(
                'mage_study_inter',
                'study_inter',
                in_any_school(lambda s: when.knowledge(s, RANK['intermediate'].knowledge)),
            ),
            Detection('mage_chantless', 'chantless', ((when.has_skill(CHANTLESS),),)),
        ]
        for rank in ('advanced', 'saint', 'king', 'emperor', 'god'):
            r = RANK[rank]
            out.append(
                Detection(
                    'mage_' + rank,
                    rank,
                    in_any_school(
                        lambda s, r=r: when.proficiency(s, r.proficiency), lambda s, r=r: when.knowledge(s, r.knowledge)
                    ),
                )
            )
        return out
