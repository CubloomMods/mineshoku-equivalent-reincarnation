import json
import unittest

from packwright.features.quests.validate import Problems
from packwright.integrations.equivalent_access.conditions import fact_ids
from packwright.integrations.ftbquests.ids import quest_id
from packwright.integrations.mushoku_tensei.native_rules import FactIds

from tests.content.detected_quests.fixtures import MILESTONES
from tests.fake_chapter import M
from tools.features.economy.data import EMC_MILESTONES
from tools.features.progression import configs
from tools.features.progression.chapters import ALL


class EveryDetectedQuestTests(unittest.TestCase):
    """Class EveryDetectedQuest behaves correctly"""

    def completing_commands(self) -> object:
        """The command each milestone runs to complete its quest."""
        return ' '.join(c for m in MILESTONES['milestones'] for c in m['commands'])

    def test_every_quest_that_completes_by_itself_is_completed_by_a_milestone(self) -> None:
        commands = self.completing_commands()
        for chapter in ALL:
            for quest in chapter.quests():
                if any(isinstance(t, M.Custom) for t in quest.tasks):
                    self.assertIn(quest_id(chapter.key, quest.key), commands, '%s/%s' % (chapter.key, quest.key))

    def test_a_detection_names_a_quest_of_its_own_chapter_that_cannot_be_ticked(self) -> None:
        for chapter in ALL:
            quests = {q.key: q for q in chapter.quests()}
            for detection in chapter.detections():
                self.assertIn(detection.quest, quests, detection.id)
                self.assertTrue(all(isinstance(t, M.Custom) for t in quests[detection.quest].tasks), detection.id)

    def test_ids_are_unique(self) -> None:
        ids = [m['id'] for m in MILESTONES['milestones']]
        self.assertEqual(len(ids), len(set(ids)))

    def test_every_fact_a_milestone_reads_is_declared_with_its_path(self) -> None:
        for m in MILESTONES['milestones']:
            for fact in fact_ids(m.get('requires', ())):
                self.assertEqual(MILESTONES['facts'][fact], FactIds.path(fact), m['id'])

    def test_the_file_declares_nothing_it_does_not_use(self) -> None:
        used = set()
        for m in MILESTONES['milestones']:
            used |= fact_ids(m.get('requires', ()))
        self.assertEqual(set(MILESTONES['facts']), used)

    def test_the_statistic_milestones_are_still_there(self) -> None:
        self.assertTrue({m.id for m in EMC_MILESTONES} <= {m['id'] for m in MILESTONES['milestones']})

    def test_the_committed_file_is_what_the_generator_writes(self) -> None:
        built = configs.milestones_file(ALL, Problems())
        self.assertEqual(MILESTONES, json.loads(json.dumps(built)))
