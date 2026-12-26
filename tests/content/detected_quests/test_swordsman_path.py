import json
import unittest

from packwright.integrations.equivalent_access.rewards import Sigil
from packwright.integrations.mushoku_tensei import conditions as when

from tests.content.detected_quests.fixtures import SWORD
from tests.fake_chapter import M
from tools.core.constants.paths import DATA


class SwordsmanPathTests(unittest.TestCase):
    """Class SwordsmanPath behaves correctly"""

    QUESTS = {q.key: q for q in SWORD.quests()}
    DETECTIONS = {d.quest: d for d in SWORD.detections()}

    def test_the_only_checkbox_is_the_lesson_the_game_cannot_see(self) -> None:
        manual = [q.key for q in self.QUESTS.values() if any(isinstance(t, M.Check) for t in q.tasks)]
        self.assertEqual(manual, ['moves'])

    def test_independent_activities_start_in_parallel(self) -> None:
        roots = sorted(q.key for q in self.QUESTS.values() if not q.deps)
        self.assertEqual(roots, ['blade', 'conditioning', 'dummy', 'moves'])

    def test_the_awakening_follows_mineshokus_own_order(self) -> None:
        self.assertEqual(sorted(self.QUESTS['discipline'].deps), ['conditioning', 'dummy'])
        self.assertEqual(self.QUESTS['trial'].deps, ['discipline'])
        self.assertEqual(self.QUESTS['aura'].deps, ['trial'])
        self.assertEqual(self.QUESTS['styles'].deps, ['aura'])
        self.assertEqual(self.QUESTS['technique'].deps, ['styles'])

    def test_the_targets_are_mineshokus_conditioning_and_discipline(self) -> None:
        self.assertEqual(self.DETECTIONS['conditioning'].alternatives, ((when.touki('conditioning', 50),),))
        self.assertEqual(self.DETECTIONS['discipline'].alternatives, ((when.touki('discipline', 100),),))
        self.assertEqual(self.DETECTIONS['trial'].alternatives, ((when.has_skill('mushoku_tensei:touki'),),))

    def test_the_styles_quest_accepts_any_of_the_three_style_skills(self) -> None:
        ((conditions,),) = self.DETECTIONS['styles'].alternatives
        self.assertEqual(
            conditions['of'],
            ['mushoku_tensei:north_god_style', 'mushoku_tensei:sword_god_style', 'mushoku_tensei:water_god_style'],
        )

    def test_the_technique_quest_accepts_any_technique_of_the_mod(self) -> None:
        ids = {t['id'] for t in json.loads((DATA / 'techniques.json').read_text(encoding='utf-8'))}
        ((conditions,),) = self.DETECTIONS['technique'].alternatives
        self.assertEqual(set(conditions['of']), ids)
        self.assertGreaterEqual(len(ids), 5)

    def test_the_aura_rank_is_the_intermediate_proficiency(self) -> None:
        self.assertEqual(self.DETECTIONS['aura_rank'].alternatives, ((when.touki('proficiency', 25),),))

    def test_no_forged_sword_is_given_or_asked_for_here_and_no_sigil_is_given(self) -> None:
        for quest in self.QUESTS.values():
            for task in quest.tasks:
                self.assertFalse(isinstance(task, M.Item) and 'forged_sword' in task.item, quest.key)
            for reward in quest.rewards:
                self.assertFalse(isinstance(reward, Sigil), quest.key)
                self.assertFalse(isinstance(reward, (M.Give, M.GiveStack)) and 'forged' in reward.item, quest.key)

    def test_the_rewards_are_modest_gear_and_food_and_the_bounty(self) -> None:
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

    def test_the_trial_text_names_the_real_condition(self) -> None:
        text = ' '.join(self.QUESTS['trial'].desc)
        self.assertIn('quarter', text)
        self.assertIn('ten hearts', text)
