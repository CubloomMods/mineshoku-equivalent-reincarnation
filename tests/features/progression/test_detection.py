import json
import unittest

from tests.support import M
from tools.core.constants.paths import DATA, EA_CONFIG_DIR
from tools.features.economy.data import EMC_MILESTONES
from tools.features.economy.ladder import RANKS
from tools.features.progression import configs
from tools.features.progression.chapters import ALL
from tools.features.progression.validate import Problems
from tools.integrations.equivalent_access.conditions import fact_ids
from tools.integrations.mushoku_tensei import conditions as when
from tools.integrations.mushoku_tensei.native_rules import NORMAL_SCHOOLS, FactIds, MagicFacts
from tools.shared.ids import quest_id

MILESTONES = json.loads((EA_CONFIG_DIR / 'milestones.json').read_text(encoding='utf-8'))
MAGE = next(c for c in ALL if c.key == 'path_of_the_mage')
SWORD = next(c for c in ALL if c.key == 'path_of_the_swordsman')


class FactIdsTest(unittest.TestCase):
    def test_ids_resolve_to_their_paths(self):
        self.assertEqual(FactIds.path('water_knowledge'), MagicFacts.knowledge('water'))
        self.assertEqual(FactIds.path('unique_proficiency'), MagicFacts.proficiency('unique'))
        self.assertEqual(FactIds.path('touki_conditioning'), 'neoforge:attachments."mushoku_tensei:touki".conditioning')
        self.assertEqual(FactIds.path('sword_techniques'), 'neoforge:attachments."mushoku_tensei:sword".techniques')
        self.assertEqual(FactIds.path('skills'), MagicFacts.SKILLS)

    def test_unknown_ids_and_fields_are_refused(self):
        with self.assertRaises(KeyError):
            FactIds.path('ghost')
        with self.assertRaises(ValueError):
            FactIds.touki('mana')

    def test_declare_is_sorted_and_deduplicated(self):
        facts = FactIds.declare(['water_knowledge', 'spells', 'water_knowledge'])
        self.assertEqual(list(facts), ['spells', 'water_knowledge'])

    def test_every_path_is_inside_the_attachments_so_the_cheap_snapshot_applies(self):
        for fact_id in (
            'water_knowledge',
            'fire_proficiency',
            'spells',
            'skills',
            'origin',
            'sword_techniques',
            'touki_discipline',
            'touki_active',
        ):
            self.assertTrue(FactIds.path(fact_id).startswith('neoforge:attachments.'), fact_id)


class ConditionsTest(unittest.TestCase):
    def test_conditions_are_in_the_requirement_form_of_equivalent_access(self):
        self.assertEqual(when.knowledge('water', 40), {'fact': 'water_knowledge', 'min': 40})
        self.assertEqual(when.touki('conditioning', 50), {'fact': 'touki_conditioning', 'min': 50})
        self.assertEqual(when.has_skill('m:touki'), {'known': 'skills', 'count': 1, 'of': ['m:touki']})
        self.assertEqual(when.knows_one_of_spells({'b', 'a'}), {'known': 'spells', 'count': 1, 'of': ['a', 'b']})

    def test_the_facts_a_set_of_conditions_reads(self):
        self.assertEqual(
            fact_ids([when.knowledge('fire', 1), when.has_skill('x'), when.proficiency('fire', 2)]),
            {'fire_knowledge', 'skills', 'fire_proficiency'},
        )

    def test_the_normal_schools_are_the_ones_the_library_sells(self):
        from tools.features.shops.make_library import SCHOOLS

        self.assertEqual(tuple(s for s, _, _ in SCHOOLS), NORMAL_SCHOOLS)


class EveryDetectedQuestTest(unittest.TestCase):
    def completing_commands(self):
        return ' '.join(c for m in MILESTONES['milestones'] for c in m['commands'])

    def test_every_quest_that_completes_by_itself_is_completed_by_a_milestone(self):
        commands = self.completing_commands()
        for chapter in ALL:
            for quest in chapter.quests():
                if any(isinstance(t, M.Custom) for t in quest.tasks):
                    self.assertIn(quest_id(chapter.key, quest.key), commands, '%s/%s' % (chapter.key, quest.key))

    def test_a_detection_names_a_quest_of_its_own_chapter_that_cannot_be_ticked(self):
        for chapter in ALL:
            quests = {q.key: q for q in chapter.quests()}
            for detection in chapter.detections():
                self.assertIn(detection.quest, quests, detection.id)
                self.assertTrue(all(isinstance(t, M.Custom) for t in quests[detection.quest].tasks), detection.id)

    def test_ids_are_unique(self):
        ids = [m['id'] for m in MILESTONES['milestones']]
        self.assertEqual(len(ids), len(set(ids)))

    def test_every_fact_a_milestone_reads_is_declared_with_its_path(self):
        for m in MILESTONES['milestones']:
            for fact in fact_ids(m.get('requires', ())):
                self.assertEqual(MILESTONES['facts'][fact], FactIds.path(fact), m['id'])

    def test_the_file_declares_nothing_it_does_not_use(self):
        used = set()
        for m in MILESTONES['milestones']:
            used |= fact_ids(m.get('requires', ()))
        self.assertEqual(set(MILESTONES['facts']), used)

    def test_the_statistic_milestones_are_still_there(self):
        self.assertTrue({m.id for m in EMC_MILESTONES} <= {m['id'] for m in MILESTONES['milestones']})

    def test_the_committed_file_is_what_the_generator_writes(self):
        built = configs.milestones_file(ALL, Problems())
        self.assertEqual(MILESTONES, json.loads(json.dumps(built)))


class MagePathTest(unittest.TestCase):
    QUESTS = {q.key: q for q in MAGE.quests()}
    DETECTIONS = {d.quest: d for d in MAGE.detections()}

    def test_nothing_on_the_path_is_a_checkbox(self):
        for quest in self.QUESTS.values():
            self.assertFalse(any(isinstance(t, M.Check) for t in quest.tasks), quest.key)

    def test_the_path_runs_book_study_spell_cast(self):
        self.assertEqual(self.QUESTS['study'].deps, [])
        self.assertEqual(self.QUESTS['first_spell'].deps, ['study'])
        self.assertEqual(self.QUESTS['first_cast'].deps, ['first_spell'])
        self.assertEqual([type(t) for t in self.QUESTS['notes'].tasks], [M.Item])

    def test_a_rank_needs_proficiency_and_knowledge_in_the_same_school(self):
        for rank in RANKS[2:]:
            alternatives = self.DETECTIONS[rank.name].alternatives
            self.assertEqual(len(alternatives), len(NORMAL_SCHOOLS))
            for school, conditions in zip(NORMAL_SCHOOLS, alternatives, strict=True):
                self.assertEqual(
                    conditions, (when.proficiency(school, rank.proficiency), when.knowledge(school, rank.knowledge))
                )

    def test_any_school_means_one_alternative_per_school(self):
        self.assertEqual(len(self.DETECTIONS['study'].alternatives), len(NORMAL_SCHOOLS))
        self.assertEqual(self.DETECTIONS['study'].alternatives[0], (when.knowledge('water', 10),))

    def test_only_the_first_quest_pays_money_and_it_is_the_stipend(self):
        from tools.features.economy.ladder import first_spell_stipend

        vouchers = [(q.key, r.emc) for q in self.QUESTS.values() for r in q.rewards if isinstance(r, M.Voucher)]
        self.assertEqual(vouchers, [('notes', first_spell_stipend())])

    def test_a_spell_tome_is_not_rewarded_for_holding_one(self):
        self.assertEqual(self.QUESTS['tome'].rewards, [])

    def test_the_desk_text_says_what_the_desk_is_for(self):
        text = ' '.join(self.QUESTS['desk'].desc).lower()
        self.assertIn('circle', text)
        self.assertNotIn('advance your magic', text)

    def test_every_quest_text_line_stays_short_enough_to_read(self):
        for quest in self.QUESTS.values():
            for line in quest.desc:
                self.assertLessEqual(len(line), 420, '%s: %s' % (quest.key, line[:60]))


class SwordsmanPathTest(unittest.TestCase):
    QUESTS = {q.key: q for q in SWORD.quests()}
    DETECTIONS = {d.quest: d for d in SWORD.detections()}

    def test_the_only_checkbox_is_the_lesson_the_game_cannot_see(self):
        manual = [q.key for q in self.QUESTS.values() if any(isinstance(t, M.Check) for t in q.tasks)]
        self.assertEqual(manual, ['moves'])

    def test_independent_activities_start_in_parallel(self):
        roots = sorted(q.key for q in self.QUESTS.values() if not q.deps)
        self.assertEqual(roots, ['blade', 'conditioning', 'dummy', 'moves'])

    def test_the_awakening_follows_mineshokus_own_order(self):
        self.assertEqual(sorted(self.QUESTS['discipline'].deps), ['conditioning', 'dummy'])
        self.assertEqual(self.QUESTS['trial'].deps, ['discipline'])
        self.assertEqual(self.QUESTS['aura'].deps, ['trial'])
        self.assertEqual(self.QUESTS['styles'].deps, ['aura'])
        self.assertEqual(self.QUESTS['technique'].deps, ['styles'])

    def test_the_targets_are_mineshokus_conditioning_and_discipline(self):
        self.assertEqual(self.DETECTIONS['conditioning'].alternatives, ((when.touki('conditioning', 50),),))
        self.assertEqual(self.DETECTIONS['discipline'].alternatives, ((when.touki('discipline', 100),),))
        self.assertEqual(self.DETECTIONS['trial'].alternatives, ((when.has_skill('mushoku_tensei:touki'),),))

    def test_the_styles_quest_accepts_any_of_the_three_style_skills(self):
        ((conditions,),) = self.DETECTIONS['styles'].alternatives
        self.assertEqual(
            conditions['of'],
            ['mushoku_tensei:north_god_style', 'mushoku_tensei:sword_god_style', 'mushoku_tensei:water_god_style'],
        )

    def test_the_technique_quest_accepts_any_technique_of_the_mod(self):
        ids = {t['id'] for t in json.loads((DATA / 'techniques.json').read_text(encoding='utf-8'))}
        ((conditions,),) = self.DETECTIONS['technique'].alternatives
        self.assertEqual(set(conditions['of']), ids)
        self.assertGreaterEqual(len(ids), 5)

    def test_the_aura_rank_is_the_intermediate_proficiency(self):
        self.assertEqual(self.DETECTIONS['aura_rank'].alternatives, ((when.touki('proficiency', 25),),))

    def test_no_forged_sword_is_given_or_asked_for_here_and_no_sigil_is_given(self):
        for quest in self.QUESTS.values():
            for task in quest.tasks:
                self.assertFalse(isinstance(task, M.Item) and 'forged_sword' in task.item, quest.key)
            for reward in quest.rewards:
                self.assertFalse(isinstance(reward, M.Sigil), quest.key)
                self.assertFalse(isinstance(reward, (M.Give, M.GiveStack)) and 'forged' in reward.item, quest.key)

    def test_the_rewards_are_modest_gear_and_food_and_the_bounty(self):
        paid = {q.key: [type(r).__name__ for r in q.rewards] for q in self.QUESTS.values() if q.rewards}
        self.assertEqual(
            paid,
            {
                'blade': ['Compass'],
                'conditioning': ['Give'],
                'discipline': ['Give'],
                'trial': ['Give'],
                'goblin_village': ['Compass'],
                'executioner': ['Voucher'],
            },
        )

    def test_the_trial_text_names_the_real_condition(self):
        text = ' '.join(self.QUESTS['trial'].desc)
        self.assertIn('quarter', text)
        self.assertIn('ten hearts', text)


if __name__ == '__main__':
    unittest.main()
