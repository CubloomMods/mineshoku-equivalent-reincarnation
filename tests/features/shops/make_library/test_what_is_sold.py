import collections
import json
import unittest

from packwright.integrations.mushoku_tensei import commands
from packwright.integrations.mushoku_tensei.constants import PLAYER

from tests.features.shops.make_library.fixtures import RANK, RANK_BY_NAME, SHOP, SPELL_ROWS, SPELLS, STUDY_ROWS
from tools.features.economy.ladder import RANKS
from tools.features.shops.make_library import SCHOOLS


class WhatIsSoldTests(unittest.TestCase):
    """Class WhatIsSold behaves correctly"""

    def test_every_spell_is_sold_exactly_once(self) -> None:
        self.assertEqual(sorted(SPELL_ROWS), sorted(s['id'].split(':')[1] for s in SPELLS))

    def test_every_school_has_one_study_row_per_rank(self) -> None:
        self.assertEqual(len(STUDY_ROWS), len(SCHOOLS) * len(RANKS))
        self.assertEqual(set(STUDY_ROWS), {'study_%s_%s' % (s, r.name) for s, _, _ in SCHOOLS for r in RANKS})

    def test_no_treatise_is_for_sale_study_rows_only_use_one_as_their_icon(self) -> None:
        for entry in SHOP['entries']:
            self.assertEqual('treatise' in json.dumps(entry['stack']), entry['id'] in STUDY_ROWS, entry['id'])
            self.assertNotIn('knowledge add', json.dumps(entry))

    def test_every_spell_teaches_with_one_command_and_is_bought_once(self) -> None:
        for sid, entry in SPELL_ROWS.items():
            self.assertEqual(entry['commands'], [PLAYER + commands.give_spell('mushoku_tensei:' + sid)], sid)
            self.assertEqual(entry['limit'], 1, sid)
            self.assertEqual(entry['stack']['components']['mushoku_tensei:spell'], 'mushoku_tensei:' + sid)

    def test_a_spell_costs_what_its_rank_costs(self) -> None:
        for sid, entry in SPELL_ROWS.items():
            self.assertEqual(entry['price'], RANK_BY_NAME[RANK[sid]].spell_price, sid)

    def test_rows_of_a_school_come_in_rank_order_study_before_its_spells(self) -> None:
        order = {r.name: i for i, r in enumerate(RANKS)}
        by_school = collections.defaultdict(list)
        for e in SHOP['entries']:
            if e['id'] in STUDY_ROWS:
                by_school[e['category']].append((order[e['id'].split('_', 2)[2]], 0))
            else:
                by_school[e['category']].append((order[RANK[e['id']]], 1))
        for school, keys in by_school.items():
            self.assertEqual(keys, sorted(keys), school)
