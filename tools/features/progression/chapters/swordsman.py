from typing import TYPE_CHECKING, override

from tools.core.constants.progression import TOUKI

if TYPE_CHECKING:
    from packwright.features.quests.model import Quest
from packwright.features.quests.book import Book
from packwright.features.quests.model import Chapter, Check, Custom, Detection, Give, Item, Kill, Structure
from packwright.integrations.equivalent_access.rewards import Compass, Voucher
from packwright.integrations.mushoku_tensei import conditions as when

from tools.core.constants.places import SWORD_GOD_DOJO
from tools.features.economy.ladder import RANKS
from tools.features.progression.registry import load_technique_ids

STYLE_SKILLS = ('mushoku_tensei:sword_god_style', 'mushoku_tensei:water_god_style', 'mushoku_tensei:north_god_style')
CONDITIONING, DISCIPLINE = 50, 100  # Mineshoku's own targets (ToukiManager)


class SwordsmanChapter(Chapter):
    """The quests that take a player through the sword styles and Battle Aura."""

    key = 'path_of_the_swordsman'
    title = 'Path of the Swordsman'
    icon = 'mushoku_tensei:forged_sword'
    shape = 'diamond'
    accent = (190, 90, 80)
    group = 'mineshoku'

    @override
    def quests(self) -> list[Quest]:
        b = Book()
        # --- before the aura: three things you can start at once
        b.add(
            'blade',
            'Take Up a Blade',
            'minecraft:stone_sword',
            0,
            0,
            tasks=[Item('minecraft:stone_sword', 1, crafted=True)],
            desc=[
                "Battle Aura (Touki) is a swordsman's magic, and it works with any sword: a stone one is enough to begin, and the sword of a forge only makes it stronger.",
                'Craft a sword. You do not need a forged one yet: the Forge chapter shows how to make a better blade.',
                'The compass you get for it points to a Sword God dojo, where swordsmen practise. Right-click it to see which way to go.',
            ],
            rewards=[Compass(SWORD_GOD_DOJO)],
            subtitle='Begin',
        )
        b.add(
            'conditioning',
            'Conditioning',
            'minecraft:iron_boots',
            1,
            0,
            tasks=[Custom('Condition your body (50)')],
            desc=[
                'Before the Battle Aura can wake, the body has to be ready. Kill hostile monsters in melee: each kill counts when you were hurt in the last ten seconds, and half as much when you were not.',
                'Kills in quick succession count less, so keep moving between fights. Reach %d.' % CONDITIONING,
            ],
            rewards=[Give('minecraft:cooked_beef', 16)],
        )
        b.add(
            'dummy',
            'The Training Dummy',
            'mushoku_tensei:training_dummy',
            2,
            0,
            tasks=[Item('mushoku_tensei:training_dummy', 1, crafted=True)],
            desc=[
                'A dummy of sticks, hay and planks teaches discipline. It will not take your hits until your body is conditioned.',
                'Craft one and set it up somewhere safe.',
            ],
        )
        b.add(
            'hall',
            'The Sword God Dojo',
            'minecraft:hay_block',
            0,
            1,
            ['blade'],
            tasks=[Structure(SWORD_GOD_DOJO)],
            desc=[
                'A Sword God dojo stands here and there in the meadows and woods of Fittoa and Asura, and in the Shirone hills. Follow the compass from "Take Up a Blade"; if you lose it, the Codex sells another.',
                'Ghislaine, the Sword King, teaches there. Once your Battle Aura is awake, hold a sword and right-click her: she teaches the Sword God Style up to 100 proficiency for iron or gold ingots, and wants a minute of rest between lessons. Higher forms need an Intermediate aura.',
                'The Training shop in the Codex sells Summoning Sigils of the creatures you have defeated.',
            ],
        )
        b.add(
            'moves',
            'Dodge, Guard, Parry',
            'minecraft:shield',
            3,
            0,
            tasks=[Check()],
            desc=[
                'Three skills no amount of numbers replace. Dodge with "{key.mushoku_tensei.dodge}". Guard with "{key.mushoku_tensei.guard}", and tap it just before a hit lands to parry.',
                'Practise on something that cannot hurt you much, such as a zombie, until the timing feels natural. The game cannot see these, so tick the box when you can do all three.',
            ],
        )
        # --- the awakening
        b.add(
            'discipline',
            'Discipline',
            'mushoku_tensei:grip_gloves',
            1,
            1,
            ['conditioning', 'dummy'],
            tasks=[Custom('Strike the dummy (100)')],
            desc=[
                'Strike the training dummy again and again. Each hit counts fully when you are rested and less as you tire, so rest between rounds.',
                'It is repetition that counts, not damage. Reach %d.' % DISCIPLINE,
            ],
            rewards=[Give('mushoku_tensei:grip_gloves')],
        )
        b.add(
            'trial',
            'The Trial',
            'minecraft:totem_of_undying',
            1,
            2,
            ['discipline'],
            tasks=[Custom('Win a fight you should have lost')],
            desc=[
                'The aura wakes when you win a fight you should have lost: kill a hostile monster with at least ten hearts of health while you are at or below a quarter of your own.',
                'It is dangerous. Pick a fight you can win, keep food and a way out, and do not trust luck. When it works you will see a message.',
            ],
            rewards=[Give('mushoku_tensei:might_ring')],
        )
        b.add(
            'aura',
            'Battle Aura',
            'mushoku_tensei:might_ring',
            1,
            3,
            ['trial'],
            tasks=[Custom('Turn your Battle Aura on')],
            desc=[
                'The aura is yours. Turn it on with "{key.mushoku_tensei.toggle_touki}" and change its intensity with "{key.mushoku_tensei.cycle_touki_intensity}".',
                'It strengthens and protects you while it burns, drains Touki as it does, and recovers when it is off. Turn it on now.',
            ],
        )
        b.add(
            'aura_rank',
            'Aura Rank',
            'minecraft:experience_bottle',
            0,
            4,
            ['aura'],
            tasks=[Custom('Reach Touki rank Intermediate')],
            desc=[
                'Hitting and being hit with the aura on raises your Touki rank. At 25 you reach Intermediate: a higher intensity, and the forms a teacher keeps for those who are ready.'
            ],
        )
        b.add(
            'styles',
            'Sword Styles',
            'minecraft:iron_sword',
            1,
            4,
            ['aura'],
            tasks=[Custom('Grow a sword style')],
            desc=[
                'Fight with a sword and the aura on and a style grows from how you fight: strike whoever just struck you and it is the Water God style; fight while falling or below half health and it is the North God style; otherwise it is the Sword God style.',
                'At 15 proficiency in a style you learn it. Ghislaine at the Sword God dojo can speed up the Sword God style.',
            ],
        )
        b.add(
            'technique',
            'First Technique',
            'minecraft:iron_sword',
            1,
            5,
            ['styles'],
            tasks=[Custom('Learn a technique')],
            desc=[
                'A style teaches techniques as its proficiency grows. Use one with "{key.mushoku_tensei.use_technique}" and change between them with "{key.mushoku_tensei.cycle_technique}". Each costs Touki and needs a Touki rank.'
            ],
        )
        # --- hunting
        b.add(
            'goblin_village',
            'Goblin Village',
            'minecraft:zombie_head',
            3,
            1,
            ['blade'],
            tasks=[Kill('mushoku_tensei:goblin', 10)],
            desc=[
                'A swordsman earns his rank by fighting. Defeat ten goblins.',
                'Goblin villages are real places in this world: use the compass below if you have not found one yet.',
            ],
            rewards=[Compass('mushoku_tensei:goblin_village')],
        )
        b.add(
            'village',
            'Visit a Goblin Village',
            'minecraft:compass',
            4,
            1,
            ['goblin_village'],
            tasks=[Structure('mushoku_tensei:goblin_village')],
            desc=['Use the compass to find a goblin village and walk in. Take care: they are numerous.'],
        )
        b.add(
            'boars',
            'Boar Hunt',
            'minecraft:porkchop',
            3,
            2,
            ['moves', 'blade'],
            tasks=[Kill('mushoku_tensei:terminate_boar', 1)],
            desc=[
                'Terminate boars are fast, heavy and angry. Dodge their charge and strike as they pass.',
                'Identify one in your journal to see its rank first.',
            ],
        )
        b.add(
            'wolves',
            'Wolves at the Door',
            'minecraft:bone',
            4,
            2,
            ['boars'],
            tasks=[Kill('mushoku_tensei:acid_wolf', 3)],
            desc=['Acid wolves come in packs. Fight with your back to a wall, and keep your aura up.'],
        )
        b.add(
            'executioner',
            'The Executioner',
            'mushoku_tensei:executioner_hood',
            4,
            3,
            ['wolves', 'aura'],
            tasks=[Kill('mushoku_tensei:executioner', 1)],
            desc=[
                'A heavily armoured foe, and the source of the executioner armour set (worth about 300,000 EMC a piece).',
                'The Guild pays a bounty for it.',
            ],
            rewards=[Voucher(25_000)],
        )
        b.add(
            'bracer',
            'God-Style Bracer',
            'mushoku_tensei:sword_god_bracer',
            1,
            6,
            ['technique'],
            tasks=[Item('mushoku_tensei:sword_god_bracer', 1, crafted=True)],
            desc=[
                'Each of the three god styles has a bracer: Sword God, Water God and North God.',
                'It is built around a greater magic stone, a rare drop valued at 400,000 EMC. Craft one when you have hunted it.',
            ],
        )
        b.add(
            'katana',
            'Crimson Katana',
            'mushoku_tensei:crimson_katana',
            2,
            6,
            ['bracer'],
            tasks=[Item('mushoku_tensei:crimson_katana', 1, crafted=True)],
            desc=['A blade of Shirone style. Elegant, deadly, and not cheap to make.'],
        )
        b.add(
            'demon_axe',
            'Demon Lord Axe',
            'mushoku_tensei:demon_lord_axe',
            4,
            4,
            ['executioner'],
            tasks=[Item('mushoku_tensei:demon_lord_axe', 1, crafted=True)],
            desc=[
                "A weapon from a Behemoth's core. It costs about six million EMC in materials, so it is a trophy more than a purchase."
            ],
            subtitle='Capstone',
        )
        return b.quests

    @override
    def detections(self) -> list:
        touki_rank = {r.name: r for r in RANKS}['intermediate'].proficiency
        return [
            Detection('sword_conditioning', 'conditioning', ((when.touki('conditioning', CONDITIONING),),)),
            Detection('sword_discipline', 'discipline', ((when.touki('discipline', DISCIPLINE),),)),
            Detection('sword_trial', 'trial', ((when.has_skill(TOUKI),),)),
            Detection('sword_aura', 'aura', ((when.touki('active', 1),),)),
            Detection('sword_aura_rank', 'aura_rank', ((when.touki('proficiency', touki_rank),),)),
            Detection('sword_styles', 'styles', ((when.has_one_of_skills(STYLE_SKILLS),),)),
            Detection('sword_technique', 'technique', ((when.knows_one_of_techniques(load_technique_ids()),),)),
        ]
