import json
import unittest

from tests.support import M
from tools.core.constants.paths import DATA, OVERRIDES, ROOT
from tools.features.places.landmarks import HALL, RESIDENTS
from tools.features.places.make_locator import targets
from tools.features.progression.chapters import ALL
from tools.features.progression.chapters.swordsman import SwordsmanChapter
from tools.features.progression.registry import load_registry
from tools.integrations.steadings.residents import residents_file

ENTITIES = frozenset((DATA / 'entity_ids.txt').read_text(encoding='utf-8').split())
COMMITTED = json.loads((OVERRIDES / 'config' / 'steadings' / 'residents.json').read_text(encoding='utf-8'))


class ResidentsTest(unittest.TestCase):
    def test_the_trainer_is_the_sword_teacher_of_the_mod(self):
        self.assertEqual(RESIDENTS['trainer'], 'mushoku_tensei:ghislaine')

    def test_every_resident_is_a_real_entity(self):
        for slot, entity in RESIDENTS.items():
            self.assertIn(entity, ENTITIES, slot)

    def test_slot_names_are_what_steadings_accepts(self):
        for slot in RESIDENTS:
            self.assertRegex(slot, r'^[a-z0-9_]+$')

    def test_the_committed_file_is_what_the_generator_writes(self):
        self.assertEqual(COMMITTED, residents_file(RESIDENTS))

    def test_a_file_lists_only_entities(self):
        self.assertEqual(residents_file({'a': 'm:n'}), {'residents': {'a': {'entity': 'm:n'}}})
        self.assertEqual(residents_file({}), {'residents': {}})


class HallQuestTest(unittest.TestCase):
    QUESTS = {q.key: q for q in SwordsmanChapter().quests()}

    def test_the_hall_is_a_known_structure_and_a_quest_asks_for_it(self):
        self.assertIn(HALL, load_registry().structures)
        quest = self.QUESTS['hall']
        self.assertEqual([t.structure for t in quest.tasks if isinstance(t, M.Structure)], [HALL])

    def test_the_way_arrives_before_the_place(self):
        before = self.QUESTS[self.QUESTS['hall'].deps[0]]
        self.assertEqual([r.target for r in before.rewards if isinstance(r, M.Compass)], [HALL])

    def test_the_quest_names_the_teacher_and_what_she_wants(self):
        text = ' '.join(self.QUESTS['hall'].desc)
        for word in ('Ghislaine', 'Battle Aura', 'sword', 'ingots', 'Intermediate'):
            self.assertIn(word, text)

    def test_the_styles_quest_no_longer_says_nobody_has_to_find_a_teacher(self):
        self.assertNotIn('nobody has to find one', ' '.join(self.QUESTS['styles'].desc))

    def test_the_hall_can_be_bought_a_compass_for(self):
        self.assertIn(HALL, targets(ALL))


class NoOldIdTest(unittest.TestCase):
    def test_nothing_in_the_repository_still_uses_the_old_namespace(self):
        old = 'equivalent_' + 'reincarnation:'  # split so that this file does not match itself
        hits = []
        for folder in ('tools', 'tests', 'data', 'pack/overrides/config', 'docs'):
            for path in (ROOT / folder).rglob('*'):
                if (
                    path.is_file()
                    and path.suffix in ('.py', '.json', '.snbt', '.md', '.txt')
                    and '__pycache__' not in path.parts
                    and old in path.read_text(encoding='utf-8', errors='ignore')
                ):
                    hits.append(path.relative_to(ROOT).as_posix())
        self.assertEqual(hits, [])


if __name__ == '__main__':
    unittest.main()
