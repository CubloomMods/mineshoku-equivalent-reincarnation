import json
import unittest

import support
from economy.data import COMPASS_PRICE_EMC
from quests import model as M
from quests.chapters import ALL
from repo import EA_CONFIG_DIR
from locator.make_locator import build, display_name, targets

SHOP = build()


class LocatorShopTest(unittest.TestCase):
    def test_every_compass_the_book_gives_can_be_bought_again_once(self):
        given = {r.target for c in ALL for q in c.quests() for r in q.rewards if isinstance(r, M.Compass)}
        sold = [e['stack']['components']['equivalent_access:locate'] for e in SHOP['entries']]
        self.assertEqual(sorted(sold), sorted(given))
        self.assertEqual(len(sold), len(set(sold)))

    def test_ids_are_unique_and_plain(self):
        ids = [e['id'] for e in SHOP['entries']]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(i.replace('_', '').isalnum() for i in ids), ids)

    def test_a_compass_is_sold_without_limit_at_the_set_price(self):
        for entry in SHOP['entries']:
            self.assertEqual((entry['limit'], entry['price'], entry['stack']['id']), (0, COMPASS_PRICE_EMC, 'equivalent_access:surveyor_compass'))

    def test_names_are_readable(self):
        self.assertEqual(display_name('mushoku_tensei:goblin_village'), 'Goblin Village')
        self.assertEqual(display_name('#minecraft:village'), 'Any Village')

    def test_the_order_follows_the_book(self):
        self.assertEqual(targets()[0], '#minecraft:village')

    def test_the_committed_shop_is_what_the_generator_writes(self):
        committed = json.loads((EA_CONFIG_DIR / 'shops' / 'locator.json').read_text(encoding='utf-8'))
        self.assertEqual(committed, json.loads(json.dumps(SHOP)))


if __name__ == '__main__':
    unittest.main()
