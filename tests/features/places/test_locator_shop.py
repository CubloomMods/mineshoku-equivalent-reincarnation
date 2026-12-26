import json
import unittest

from packwright.integrations.equivalent_access.rewards import Compass

from tools.core.constants.paths import EA_CONFIG_DIR
from tools.features.economy.data import (
    COMPASS_DANGEROUS_EMC,
    COMPASS_EARLY_EMC,
    COMPASS_MIDDLE_EMC,
    COMPASS_NAME_MAX,
    COMPASS_PLACES,
)
from tools.features.places.make_locator import build, place, targets
from tools.features.progression.chapters import ALL

SHOP = build()


class LocatorShopTests(unittest.TestCase):
    """Class LocatorShop behaves correctly"""

    def test_every_compass_the_book_gives_can_be_bought_again_once(self) -> None:
        given = {r.target for c in ALL for q in c.quests() for r in q.rewards if isinstance(r, Compass)}
        sold = [e['stack']['components']['equivalent_access:locate'] for e in SHOP['entries']]
        self.assertEqual(sorted(sold), sorted(given))
        self.assertEqual(len(sold), len(set(sold)))

    def test_ids_are_unique_and_plain(self) -> None:
        ids = [e['id'] for e in SHOP['entries']]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(i.replace('_', '').isalnum() for i in ids), ids)

    def test_a_compass_is_sold_without_limit_as_a_surveyors_compass(self) -> None:
        for entry in SHOP['entries']:
            self.assertEqual((entry['limit'], entry['stack']['id']), (0, 'equivalent_access:surveyor_compass'))

    def test_every_place_the_book_names_has_a_tier_and_the_table_has_no_stray_places(self) -> None:
        self.assertEqual(sorted(targets()), sorted(COMPASS_PLACES))

    def test_names_fit_a_shop_row(self) -> None:
        for target, (name, _) in COMPASS_PLACES.items():
            self.assertLessEqual(len(name), COMPASS_NAME_MAX, target)
        names = [n for n, _ in COMPASS_PLACES.values()]
        self.assertEqual(len(names), len(set(names)))

    def test_prices_follow_the_tiers(self) -> None:
        self.assertTrue(COMPASS_EARLY_EMC < COMPASS_MIDDLE_EMC < COMPASS_DANGEROUS_EMC)
        self.assertEqual(
            {p for _, p in COMPASS_PLACES.values()}, {COMPASS_EARLY_EMC, COMPASS_MIDDLE_EMC, COMPASS_DANGEROUS_EMC}
        )
        self.assertEqual(place('minecraft:shipwreck')[1], COMPASS_EARLY_EMC)
        self.assertEqual(place('minecraft:ancient_city')[1], COMPASS_MIDDLE_EMC)
        self.assertEqual(place('mushoku_tensei:labyrinth_s')[1], COMPASS_DANGEROUS_EMC)

    def test_a_place_with_no_tier_stops_the_build(self) -> None:
        with self.assertRaises(KeyError):
            place('mod:unknown')

    def test_a_dangerous_place_is_never_cheaper_than_an_early_one_in_the_shop(self) -> None:
        price = {e['stack']['components']['equivalent_access:locate']: e['price'] for e in SHOP['entries']}
        self.assertGreater(price['mushoku_tensei:labyrinth_s'], price['minecraft:village_plains'])

    def test_the_order_follows_the_book(self) -> None:
        self.assertEqual(targets()[0], '#minecraft:village')

    def test_the_committed_shop_is_what_the_generator_writes(self) -> None:
        committed = json.loads((EA_CONFIG_DIR / 'shops' / 'locator.json').read_text(encoding='utf-8'))
        self.assertEqual(committed, json.loads(json.dumps(SHOP)))


if __name__ == '__main__':
    unittest.main()
