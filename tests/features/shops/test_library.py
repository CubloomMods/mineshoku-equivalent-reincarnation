import collections
import json
import unittest

from tools.core.constants.paths import DATA, EA_CONFIG_DIR
from tools.features.economy.ladder import RANKS
from tools.features.shops.gates import SHORT_SCHOOL
from tools.features.shops.make_library import SCHOOLS, TEACH_COMMAND, LibraryBuilder
from tools.features.shops.study import STUDY_COMMAND
from tools.integrations.mushoku_tensei.native_rules import MANALESS_ORIGIN, NATIVE_RANKS, MagicFacts

SPELLS = json.loads((DATA / 'spells.json').read_text(encoding='utf-8'))
NAMES = json.loads((DATA / 'spell_names.json').read_text(encoding='utf-8'))
SHOP = LibraryBuilder(SPELLS, NAMES).build()
SPELL_ROWS = {e['id']: e for e in SHOP['entries'] if not e['id'].startswith('study_')}
STUDY_ROWS = {e['id']: e for e in SHOP['entries'] if e['id'].startswith('study_')}
RANK = {s['id'].split(':')[1]: s['rank'] for s in SPELLS}
SCHOOL = {s['id'].split(':')[1]: s['school'] for s in SPELLS}
RANK_BY_NAME = {r.name: r for r in RANKS}
ROW_CHARS = 16


def conditions(entry, key):
    return [r for r in entry['requires'] if key in r]


def minimum(entry, fact):
    return [r['min'] for r in entry['requires'] if r.get('fact') == fact and 'min' in r]


class WhatIsSoldTest(unittest.TestCase):
    def test_every_spell_is_sold_exactly_once(self):
        self.assertEqual(sorted(SPELL_ROWS), sorted(s['id'].split(':')[1] for s in SPELLS))

    def test_every_school_has_one_study_row_per_rank(self):
        self.assertEqual(len(STUDY_ROWS), len(SCHOOLS) * len(RANKS))
        self.assertEqual(set(STUDY_ROWS), {'study_%s_%s' % (s, r.name) for s, _, _ in SCHOOLS for r in RANKS})

    def test_no_treatise_is_for_sale_study_rows_only_use_one_as_their_icon(self):
        for entry in SHOP['entries']:
            self.assertEqual('treatise' in json.dumps(entry['stack']), entry['id'] in STUDY_ROWS, entry['id'])
            self.assertNotIn('knowledge add', json.dumps(entry))

    def test_every_spell_teaches_with_one_command_and_is_bought_once(self):
        for sid, entry in SPELL_ROWS.items():
            self.assertEqual(entry['commands'], [TEACH_COMMAND.format(spell='mushoku_tensei:' + sid)], sid)
            self.assertEqual(entry['limit'], 1, sid)
            self.assertEqual(entry['stack']['components']['mushoku_tensei:spell'], 'mushoku_tensei:' + sid)

    def test_a_spell_costs_what_its_rank_costs(self):
        for sid, entry in SPELL_ROWS.items():
            self.assertEqual(entry['price'], RANK_BY_NAME[RANK[sid]].spell_price, sid)

    def test_rows_of_a_school_come_in_rank_order_study_before_its_spells(self):
        order = {r.name: i for i, r in enumerate(RANKS)}
        by_school = collections.defaultdict(list)
        for e in SHOP['entries']:
            if e['id'] in STUDY_ROWS:
                by_school[e['category']].append((order[e['id'].split('_', 2)[2]], 0))
            else:
                by_school[e['category']].append((order[RANK[e['id']]], 1))
        for school, keys in by_school.items():
            self.assertEqual(keys, sorted(keys), school)


class SpellGateTest(unittest.TestCase):
    """A spell can only be bought when it can be cast and found in the Magic screen: Mineshoku's proficiency and the larger Knowledge."""

    def test_the_knowledge_asked_is_enough_to_learn_the_spell_and_to_open_its_tab(self):
        native = {n.name: n for n in NATIVE_RANKS}
        for sid, entry in SPELL_ROWS.items():
            schools = [SCHOOL[sid]] + [s['secondary'] for s in SPELLS if s['id'].endswith(':' + sid) and s['secondary']]
            for school in schools:
                (asked,) = minimum(entry, school + '_knowledge')
                self.assertGreaterEqual(asked, native[RANK[sid]].learn_knowledge, sid)
                self.assertGreaterEqual(asked, native[RANK[sid]].tab_knowledge, sid)

    def test_the_proficiency_asked_is_what_mineshoku_needs_to_cast_the_rank(self):
        for sid, entry in SPELL_ROWS.items():
            rank = RANK_BY_NAME[RANK[sid]]
            asked = minimum(entry, SCHOOL[sid] + '_proficiency')
            self.assertEqual(asked, [rank.proficiency] if rank.proficiency else [], sid)

    def test_a_melded_spell_needs_both_schools_in_proficiency_and_knowledge(self):
        facts = {r['fact'] for r in conditions(SPELL_ROWS['lightning'], 'fact')}
        self.assertEqual(
            facts, {'origin', 'water_proficiency', 'water_knowledge', 'wind_proficiency', 'wind_knowledge'}
        )

    def test_no_spell_asks_for_earlier_spells(self):
        for sid, entry in SPELL_ROWS.items():
            self.assertEqual(conditions(entry, 'known'), [], sid)

    def test_elementary_asks_for_knowledge_but_not_proficiency(self):
        for sid, entry in SPELL_ROWS.items():
            if RANK[sid] == 'elementary':
                self.assertEqual(minimum(entry, SCHOOL[sid] + '_proficiency'), [], sid)
                self.assertEqual(minimum(entry, SCHOOL[sid] + '_knowledge'), [10], sid)

    def test_a_spell_already_known_is_refused_not_charged(self):
        for sid, entry in SPELL_ROWS.items():
            (lack,) = conditions(entry, 'lacks')
            self.assertEqual(lack['value'], 'mushoku_tensei:' + sid)

    def test_the_manaless_origin_cannot_buy_anything(self):
        for entry in SHOP['entries']:
            self.assertEqual(
                entry['requires'][0],
                {
                    'fact': 'origin',
                    'below': MANALESS_ORIGIN,
                    'label': 'Your origin cannot use magic',
                    'short': 'No mana',
                },
            )


class StudyTest(unittest.TestCase):
    def test_a_study_row_sets_the_schools_knowledge_to_the_rank_threshold(self):
        for entry in STUDY_ROWS.values():
            _, school, rank = entry['id'].split('_', 2)
            self.assertEqual(
                entry['commands'],
                [STUDY_COMMAND.format(school=school, knowledge=RANK_BY_NAME[rank].knowledge)],
                entry['id'],
            )

    def test_it_charges_for_what_is_missing_up_to_that_threshold_at_that_ranks_rate(self):
        for entry in STUDY_ROWS.values():
            _, school, rank = entry['id'].split('_', 2)
            self.assertEqual(
                entry['price'],
                {
                    'perMissing': RANK_BY_NAME[rank].per_knowledge,
                    'fact': school + '_knowledge',
                    'target': RANK_BY_NAME[rank].knowledge,
                },
                entry['id'],
            )

    def test_it_is_open_only_between_the_previous_threshold_and_this_one(self):
        for entry in STUDY_ROWS.values():
            _, school, rank = entry['id'].split('_', 2)
            r = RANK_BY_NAME[rank]
            self.assertEqual(
                minimum(entry, school + '_knowledge'),
                [r.previous_knowledge] if r.previous_knowledge else [],
                entry['id'],
            )
            (below,) = [
                c['below'] for c in entry['requires'] if c.get('fact') == school + '_knowledge' and 'below' in c
            ]
            self.assertEqual(below, r.knowledge)

    def test_it_needs_the_proficiency_of_the_rank_it_opens(self):
        for entry in STUDY_ROWS.values():
            _, school, rank = entry['id'].split('_', 2)
            r = RANK_BY_NAME[rank]
            self.assertEqual(
                minimum(entry, school + '_proficiency'), [r.proficiency] if r.proficiency else [], entry['id']
            )

    def test_it_never_sells_the_same_study_twice_and_checks_the_result(self):
        for entry in STUDY_ROWS.values():
            self.assertEqual(entry['limit'], 0)
            _, school, rank = entry['id'].split('_', 2)
            self.assertEqual(
                [(v['fact'], v['min']) for v in entry['verify']],
                [(school + '_knowledge', RANK_BY_NAME[rank].knowledge)],
            )

    def test_a_study_row_never_hands_out_a_spell(self):
        for entry in STUDY_ROWS.values():
            self.assertNotIn('spell', ' '.join(entry['commands']))


class FactsTest(unittest.TestCase):
    def test_every_fact_a_row_uses_is_declared(self):
        for entry in SHOP['entries']:
            for r in (
                entry['requires'] + entry.get('verify', []) + [entry['price']]
                if isinstance(entry['price'], dict)
                else entry['requires'] + entry.get('verify', [])
            ):
                used = r.get('fact') or r.get('lacks')
                if used:
                    self.assertIn(used, SHOP['facts'], entry['id'])

    def test_every_path_is_inside_the_attachments_so_the_cheap_snapshot_applies(self):
        for fact, path in SHOP['facts'].items():
            self.assertTrue(path.startswith('neoforge:attachments.'), fact)
        self.assertEqual(SHOP['facts']['water_knowledge'], MagicFacts.knowledge('water'))
        self.assertEqual(SHOP['facts']['water_proficiency'], MagicFacts.proficiency('water'))
        self.assertEqual(SHOP['facts']['spells'], MagicFacts.SPELLS)


class NarrowRowTest(unittest.TestCase):
    """The row beside the buy button fits about sixteen characters, so every reason has a brief form and the note is short."""

    def brief(self, r):
        return r['short'] + (' %d' % r['min'] if 'min' in r else '')

    def test_every_brief_reason_fits(self):
        for entry in SHOP['entries']:
            for r in entry['requires']:
                if 'fact' in r:
                    self.assertLessEqual(len(self.brief(r)), ROW_CHARS, '%s: %s' % (entry['id'], self.brief(r)))

    def test_proficiency_and_knowledge_read_differently_in_brief(self):
        row = SPELL_ROWS['water_cannon']
        briefs = [self.brief(r) for r in row['requires'] if 'min' in r]
        self.assertEqual(briefs, ['Water prof 25', 'Water know 40'])

    def test_notes_are_short(self):
        for entry in SHOP['entries']:
            self.assertLessEqual(len(entry['note']), ROW_CHARS, entry['id'])

    def test_long_school_names_are_shortened(self):
        self.assertEqual(SHORT_SCHOOL['summoning'], 'Summon')

    def test_the_mana_cost_is_in_the_tooltip(self):
        mana = {s['id'].split(':')[1]: s['mana'] for s in SPELLS}
        for sid, entry in SPELL_ROWS.items():
            self.assertEqual(entry['details'], ['Mana cost: %g' % mana[sid]], sid)


class BuilderMechanicsTest(unittest.TestCase):
    def shop(self, spells):
        from tools.features.economy.ladder import Rank

        ranks = (Rank('low', 0, 10, 0, 1, 10), Rank('mid', 5, 20, 10, 2, 100))
        return LibraryBuilder(spells, {}, ranks=ranks, schools=[('s', 'S', 'minecraft:stone')]).build()

    @staticmethod
    def spell(name, rank):
        return {'id': 'm:' + name, 'school': 's', 'rank': rank, 'mana': 5, 'secondary': ''}

    def test_a_tiny_tree_gets_a_study_row_per_rank_then_its_spells(self):
        shop = self.shop([self.spell('b', 'mid'), self.spell('a', 'low')])
        self.assertEqual([e['id'] for e in shop['entries']], ['study_s_low', 'a', 'study_s_mid', 'b'])

    def test_names_fall_back_to_the_id(self):
        shop = self.shop([self.spell('fire_ball', 'low')])
        self.assertEqual(shop['entries'][1]['name'], 'Fire Ball')


class CommittedFileTest(unittest.TestCase):
    def test_the_committed_library_equals_the_builder_output(self):
        committed = json.loads((EA_CONFIG_DIR / 'shops' / 'library.json').read_text(encoding='utf-8'))
        self.assertEqual(committed, json.loads(json.dumps(SHOP)))


if __name__ == '__main__':
    unittest.main()
