import json
import unittest

from packwright.integrations.steadings.residents import residents_file

from tools.core.constants.paths import DATA, OVERRIDES
from tools.features.places.landmarks import RESIDENTS

ENTITIES = frozenset((DATA / 'entity_ids.txt').read_text(encoding='utf-8').split())
COMMITTED = json.loads((OVERRIDES / 'config' / 'steadings' / 'residents.json').read_text(encoding='utf-8'))


class ResidentsTests(unittest.TestCase):
    """Class Residents behaves correctly"""

    def test_the_trainer_is_the_sword_teacher_of_the_mod(self) -> None:
        self.assertEqual(RESIDENTS['trainer'], 'mushoku_tensei:ghislaine')

    def test_every_resident_is_a_real_entity(self) -> None:
        for slot, entity in RESIDENTS.items():
            self.assertIn(entity, ENTITIES, slot)

    def test_slot_names_are_what_steadings_accepts(self) -> None:
        for slot in RESIDENTS:
            self.assertRegex(slot, r'^[a-z0-9_]+$')

    def test_the_committed_file_is_what_the_generator_writes(self) -> None:
        self.assertEqual(COMMITTED, residents_file(RESIDENTS))

    def test_a_file_lists_only_entities(self) -> None:
        self.assertEqual(residents_file({'a': 'm:n'}), {'residents': {'a': {'entity': 'm:n'}}})
        self.assertEqual(residents_file({}), {'residents': {}})


if __name__ == '__main__':
    unittest.main()
