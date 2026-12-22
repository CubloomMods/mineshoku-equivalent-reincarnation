import collections
import json
import unittest

import support
from economy.data import PREREQUISITE_SPELLS, SPELL_RANKS
from economy.model import SpellRank
from repo import DATA, EA_CONFIG_DIR
from library.make_library import MAGIC_DATA, TEACH_COMMAND, LibraryBuilder

SPELLS = json.loads((DATA / 'spells.json').read_text(encoding='utf-8'))
NAMES = json.loads((DATA / 'spell_names.json').read_text(encoding='utf-8'))
SHOP = LibraryBuilder(SPELLS, NAMES).build()
ENTRY = {e['id']: e for e in SHOP['entries']}
RANK = {s['id'].split(':')[1]: s['rank'] for s in SPELLS}
SCHOOL = {s['id'].split(':')[1]: s['school'] for s in SPELLS}


def requirement(entry, kind):
    return [r for r in entry['requires'] if kind in r]


class WhatIsSoldTest(unittest.TestCase):
    def test_every_spell_is_sold_exactly_once(self):
        self.assertEqual(sorted(ENTRY), sorted(s['id'].split(':')[1] for s in SPELLS))
        self.assertEqual(len(SHOP['entries']), len(SPELLS))

    def test_nothing_but_spells_is_sold_no_treatise_no_proficiency(self):
        text = json.dumps(SHOP)
        self.assertNotIn('treatise', text)
        self.assertNotIn('proficiency add', text)
        self.assertNotIn('knowledge', text)

    def test_every_entry_teaches_with_one_command_and_is_bought_once(self):
        for sid, entry in ENTRY.items():
            self.assertEqual(entry['commands'], [TEACH_COMMAND.format(spell='mushoku_tensei:' + sid)], sid)
            self.assertEqual(entry['limit'], 1, sid)

    def test_the_icon_is_the_tome_of_that_spell(self):
        for sid, entry in ENTRY.items():
            self.assertEqual(entry['stack']['components']['mushoku_tensei:spell'], 'mushoku_tensei:' + sid)

    def test_price_follows_rank_and_rises_with_it(self):
        price = {r.name: r.price for r in SPELL_RANKS}
        for sid, entry in ENTRY.items():
            self.assertEqual(entry['price'], price[RANK[sid]], sid)

    def test_entries_are_sorted_by_rank_within_each_school(self):
        order = {r.name: i for i, r in enumerate(SPELL_RANKS)}
        by_school = collections.defaultdict(list)
        for e in SHOP['entries']:
            by_school[e['category']].append(order[RANK[e['id']]])
        for school, ranks in by_school.items():
            self.assertEqual(ranks, sorted(ranks), school)


class SkillTreeTest(unittest.TestCase):
    def test_every_fact_a_requirement_uses_is_declared(self):
        for sid, entry in ENTRY.items():
            for r in entry['requires']:
                self.assertIn(r.get('fact') or r.get('known') or r.get('lacks'), SHOP['facts'], sid)

    def test_fact_paths_point_into_mineshokus_magic_data(self):
        for fact, path in SHOP['facts'].items():
            self.assertTrue(path.startswith(MAGIC_DATA), fact)
        self.assertEqual(SHOP['facts']['water'], MAGIC_DATA + '.proficiency.water')
        self.assertEqual(SHOP['facts']['spells'], MAGIC_DATA + '.spells')

    def test_elementary_spells_need_no_proficiency_and_no_earlier_spell(self):
        for sid, entry in ENTRY.items():
            if RANK[sid] == 'elementary':
                self.assertEqual(requirement(entry, 'fact') + requirement(entry, 'known'), [], sid)

    def test_higher_ranks_need_the_schools_proficiency_threshold(self):
        threshold = {r.name: r.proficiency for r in SPELL_RANKS}
        for sid, entry in ENTRY.items():
            if threshold[RANK[sid]]:
                mins = {r['fact']: r['min'] for r in requirement(entry, 'fact')}
                self.assertEqual(mins[SCHOOL[sid]], threshold[RANK[sid]], sid)

    def test_melded_spells_need_proficiency_in_both_schools(self):
        lightning = {r['fact'] for r in requirement(ENTRY['lightning'], 'fact')}
        self.assertEqual(lightning, {'water', 'wind'})

    def test_the_previous_rank_is_required_and_comes_from_the_same_school(self):
        order = {r.name: i for i, r in enumerate(SPELL_RANKS)}
        for sid, entry in ENTRY.items():
            known = requirement(entry, 'known')
            if not known:
                continue
            (req,) = known
            ranks = {RANK[v.split(':')[1]] for v in req['of']}
            schools = {SCHOOL[v.split(':')[1]] for v in req['of']}
            self.assertEqual(schools, {SCHOOL[sid]}, sid)
            self.assertEqual(len(ranks), 1, sid)
            self.assertLess(order[next(iter(ranks))], order[RANK[sid]], sid)
            self.assertEqual(req['count'], min(PREREQUISITE_SPELLS, len(req['of'])), sid)

    def test_the_previous_rank_is_the_nearest_one_that_exists_in_the_school(self):
        # Barrier has no Advanced spells, so its Saint spell asks for the Intermediate one.
        (req,) = requirement(ENTRY['spirit_sealing_barrier'], 'known')
        self.assertEqual(req['of'], ['mushoku_tensei:physical_shield'])
        self.assertEqual(req['count'], 1)

    def test_every_non_elementary_spell_is_reachable_by_a_chain_down_to_a_free_one(self):
        """Following the prerequisites always ends at an Elementary spell, so no spell is locked behind itself."""
        for sid in ENTRY:
            seen, current = set(), sid
            while True:
                self.assertNotIn(current, seen, sid)
                seen.add(current)
                known = requirement(ENTRY[current], 'known')
                if not known:
                    break
                current = known[0]['of'][0].split(':')[1]
            self.assertEqual(RANK[current], 'elementary', sid)

    def test_a_spell_already_known_is_refused_not_charged(self):
        for sid, entry in ENTRY.items():
            (lack,) = requirement(entry, 'lacks')
            self.assertEqual(lack['value'], 'mushoku_tensei:' + sid)

    def test_god_rank_cannot_be_bought_without_the_whole_chain(self):
        steps, current = [], 'time_travel'
        while requirement(ENTRY[current], 'known'):
            steps.append(RANK[current])
            current = requirement(ENTRY[current], 'known')[0]['of'][0].split(':')[1]
        steps.append(RANK[current])
        self.assertEqual(steps, ['god', 'emperor', 'saint', 'advanced', 'intermediate', 'elementary'])


class NarrowRowTest(unittest.TestCase):
    """The row beside the buy button fits about sixteen characters, so every reason has a brief form and the note is short."""
    ROW_CHARS = 16

    def test_every_requirement_has_a_brief_form_that_fits(self):
        for sid, entry in ENTRY.items():
            for r in entry['requires']:
                if 'fact' in r or 'known' in r:
                    self.assertIn('short', r, sid)
                    self.assertLessEqual(len(r['short']), self.ROW_CHARS, '%s: %s' % (sid, r['short']))

    def test_notes_are_just_the_rank_and_fit(self):
        for sid, entry in ENTRY.items():
            self.assertEqual(entry['note'], RANK[sid].title(), sid)
            self.assertLessEqual(len(entry['note']), self.ROW_CHARS, sid)

    def test_the_mana_cost_moved_to_the_tooltip(self):
        mana = {s['id'].split(':')[1]: s['mana'] for s in SPELLS}
        for sid, entry in ENTRY.items():
            self.assertEqual(entry['details'], ['Mana cost: %g' % mana[sid]], sid)

    def test_the_brief_forms_read_well(self):
        water = next(r for r in ENTRY['water_cannon']['requires'] if 'fact' in r)
        self.assertEqual((water['short'], water['label']), ('Water', 'Water proficiency'))
        known = next(r for r in ENTRY['water_cannon']['requires'] if 'known' in r)
        self.assertEqual(known['short'], 'Know 2 Elem.')

    def test_every_rank_abbreviation_reads_as_a_word_not_a_cut_off_one(self):
        shorts = {r['short'] for e in ENTRY.values() for r in e['requires'] if 'known' in r}
        self.assertEqual(shorts, {'Know 1 Elem.', 'Know 2 Elem.', 'Know 1 Inter.', 'Know 2 Inter.', 'Know 1 Adv.', 'Know 2 Adv.',
                                  'Know 1 Saint', 'Know 2 Saint', 'Know 1 King', 'Know 1 Emp.'})


class BuilderMechanicsTest(unittest.TestCase):
    RANKS = (SpellRank('low', 10, 0), SpellRank('mid', 100, 5), SpellRank('high', 1000, 50))

    def shop(self, spells, count=2):
        return LibraryBuilder(spells, {}, ranks=self.RANKS, prerequisite_count=count, schools=[('s', 'S', 'minecraft:stone')]).build()

    @staticmethod
    def spell(name, rank, secondary=''):
        return {'id': 'm:' + name, 'school': 's', 'rank': rank, 'mana': 5, 'secondary': secondary}

    def test_a_tiny_tree_gets_the_expected_requirements(self):
        shop = self.shop([self.spell('a', 'low'), self.spell('b', 'low'), self.spell('c', 'mid'), self.spell('d', 'high')])
        c = next(e for e in shop['entries'] if e['id'] == 'c')
        self.assertEqual(c['requires'][0], {'fact': 's', 'min': 5, 'label': 'S proficiency', 'short': 'S'})
        self.assertEqual(c['requires'][1]['of'], ['m:a', 'm:b'])
        self.assertEqual(c['requires'][1]['count'], 2)
        d = next(e for e in shop['entries'] if e['id'] == 'd')
        self.assertEqual(d['requires'][1]['of'], ['m:c'])
        self.assertEqual(d['requires'][1]['count'], 1, 'cannot demand two when only one exists')

    def test_names_fall_back_to_the_id(self):
        shop = self.shop([self.spell('fire_ball', 'low')])
        self.assertEqual(shop['entries'][0]['name'], 'Fire Ball')


class CommittedFileTest(unittest.TestCase):
    def test_the_committed_library_equals_the_builder_output(self):
        committed = json.loads((EA_CONFIG_DIR / 'shops' / 'library.json').read_text(encoding='utf-8'))
        self.assertEqual(committed, json.loads(json.dumps(SHOP)))


if __name__ == '__main__':
    unittest.main()
