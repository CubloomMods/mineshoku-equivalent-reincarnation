import unittest

from packwright.integrations.equivalent_access.conditions import fact_ids
from packwright.integrations.mushoku_tensei import conditions as when
from packwright.integrations.mushoku_tensei.native_rules import NORMAL_SCHOOLS


class ConditionsTests(unittest.TestCase):
    """Class Conditions behaves correctly"""

    def test_conditions_are_in_the_requirement_form_of_equivalent_access(self) -> None:
        self.assertEqual(when.knowledge('water', 40), {'fact': 'water_knowledge', 'min': 40})
        self.assertEqual(when.touki('conditioning', 50), {'fact': 'touki_conditioning', 'min': 50})
        self.assertEqual(when.has_skill('m:touki'), {'known': 'skills', 'count': 1, 'of': ['m:touki']})
        self.assertEqual(when.knows_one_of_spells({'b', 'a'}), {'known': 'spells', 'count': 1, 'of': ['a', 'b']})

    def test_the_facts_a_set_of_conditions_reads(self) -> None:
        self.assertEqual(
            fact_ids([when.knowledge('fire', 1), when.has_skill('x'), when.proficiency('fire', 2)]),
            {'fire_knowledge', 'skills', 'fire_proficiency'},
        )

    def test_the_normal_schools_are_the_ones_the_library_sells(self) -> None:
        from tools.features.shops.make_library import SCHOOLS

        self.assertEqual(tuple(s for s, _, _ in SCHOOLS), NORMAL_SCHOOLS)


if __name__ == '__main__':
    unittest.main()
