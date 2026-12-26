import unittest

from tests.content.texts.fixtures import SHOPS


class ShopRowTextTests(unittest.TestCase):
    """Class ShopRowText behaves correctly"""

    def test_a_study_row_has_one_line_naming_the_goal(self) -> None:
        study = [e for e in SHOPS['library']['entries'] if e['id'].startswith('study_')]
        self.assertEqual(len(study), 63)
        for e in study:
            self.assertEqual(len(e['details']), 1, e['id'])
            self.assertRegex(e['details'][0], r'^\w+ Knowledge up to \d+$', e['id'])

    def test_a_spell_row_has_only_its_mana_cost(self) -> None:
        for e in SHOPS['library']['entries']:
            if not e['id'].startswith('study_'):
                self.assertRegex(e['details'][0], r'^Mana cost: ', e['id'])
                self.assertEqual(len(e['details']), 1, e['id'])

    def test_a_place_row_has_no_detail_lines_using_a_compass_is_free(self) -> None:
        for e in SHOPS['locator']['entries']:
            self.assertEqual(e['details'], [], e['id'])

    def test_no_row_of_any_shop_has_more_than_three_detail_lines(self) -> None:
        for name, shop in SHOPS.items():
            for e in shop['entries']:
                self.assertLessEqual(len(e.get('details', [])), 3, (name, e['id']))
