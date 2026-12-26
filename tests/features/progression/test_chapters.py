"""Structural rules for the quest book. Content choices (which quests exist) are not tested; their shape is."""

import collections
import glob
import json
import re
import unittest
import zipfile
from collections.abc import Callable

from tests.support import M
from tools.core.constants.paths import ROOT
from tools.features.progression.chapters import ALL

# Ratchets: today's counts. A change that adds one must raise the number here on purpose (and say why in the commit).
MAX_POSSESSION_TASKS = {
    'equivalent_exchange': 4,
    'emc_empire': 1,
    'path_of_the_mage': 2,
    'path_of_the_swordsman': 0,
    'forge': 1,
    'relics': 13,
    'comfortable_life': 1,
    'adventurer': 2,
    'transcendence': 1,
}
# path_of_the_mage 0: every step of the magic path is detected from the player's saved data.
MAX_CHECKBOX_QUESTS = {
    'welcome_guide': 12,
    'tutorial': 8,
    'equivalent_exchange': 1,
    'path_of_the_mage': 0,
    'path_of_the_swordsman': 1,
    'labyrinths': 2,
    'comfortable_life': 1,
    'exploration': 1,
    'transcendence': 1,
}
INFORMATIONAL_CHAPTERS = {'welcome_guide'}  # a guide: ticking is the point
VANILLA_CRAFTABLE = {
    'minecraft:beacon',
    'minecraft:book',
    'minecraft:furnace',
    'minecraft:oak_door',
    'minecraft:stone_sword',
}  # recipes live in the game, not in mod jars


def has_cycle(quests: list) -> object:
    deps = {q.key: q.deps for q in quests}
    state = {}

    def visit(key: str) -> bool:
        if state.get(key) == 'done':
            return False
        if state.get(key) == 'open':
            return True
        state[key] = 'open'
        if any(visit(d) for d in deps.get(key, [])):
            return True
        state[key] = 'done'
        return False

    return any(visit(k) for k in deps)


class ChapterShapeTests(unittest.TestCase):
    """Class ChapterShape behaves correctly"""

    def test_chapter_keys_are_unique(self) -> None:
        keys = [c.key for c in ALL]
        self.assertEqual(len(keys), len(set(keys)))

    def test_dependencies_are_acyclic_and_every_chapter_has_a_starting_quest(self) -> None:
        for chapter in ALL:
            quests = chapter.quests()
            self.assertFalse(has_cycle(quests), chapter.key)
            self.assertTrue(any(not q.deps for q in quests), '%s has no quest to start from' % chapter.key)

    def test_no_two_quests_share_a_position(self) -> None:
        for chapter in ALL:
            seen = collections.defaultdict(list)
            for q in chapter.quests():
                seen[(q.x, q.y)].append(q.key)
            clashes = {pos: keys for pos, keys in seen.items() if len(keys) > 1}
            self.assertEqual(clashes, {}, chapter.key)

    def test_every_quest_has_a_task_a_title_and_a_description(self) -> None:
        for chapter in ALL:
            for q in chapter.quests():
                where = '%s/%s' % (chapter.key, q.key)
                self.assertTrue(q.tasks, where)
                self.assertTrue(q.title.strip(), where)
                self.assertTrue(q.desc, where)

    def test_custom_tasks_have_a_milestone_that_completes_them(self) -> None:
        from packwright.features.quests.validate import Problems
        from packwright.shared.ids import quest_id

        from tools.features.progression.configs import build_milestones

        commands = ' '.join(c for m in build_milestones(ALL, Problems()) for c in m['commands'])
        for chapter in ALL:
            for q in chapter.quests():
                if any(isinstance(t, M.Custom) for t in q.tasks):
                    self.assertIn(
                        quest_id(chapter.key, q.key), commands, '%s/%s can never complete' % (chapter.key, q.key)
                    )


# The first quest hands over the Study for Elementary magic and one Elementary spell, so a new player can pick any school.
class FirstSpellTests(unittest.TestCase):
    """Class FirstSpell behaves correctly"""

    def first_spell_rewards(self) -> object:
        chapter = next(c for c in ALL if c.key == 'path_of_the_mage')
        return next(q for q in chapter.quests() if q.key == 'notes').rewards

    def test_the_reward_is_a_voucher_for_the_first_rank_study_and_one_spell(self) -> None:
        from tools.features.economy.ladder import first_spell_stipend

        self.assertEqual([type(r) for r in self.first_spell_rewards()], [M.Voucher])
        self.assertEqual(self.first_spell_rewards()[0].emc, first_spell_stipend())

    def test_the_voucher_cannot_pay_for_the_next_rank(self) -> None:
        from tools.features.economy.ladder import RANKS

        self.assertLess(self.first_spell_rewards()[0].emc, RANKS[1].study_total + RANKS[1].spell_price)

    def test_no_quest_forces_a_school_by_teaching_a_spell(self) -> None:
        for chapter in ALL:
            for q in chapter.quests():
                self.assertFalse([r for r in q.rewards if isinstance(r, M.Teach)], '%s/%s' % (chapter.key, q.key))


class RatchetTests(unittest.TestCase):
    """Class Ratchet behaves correctly"""

    def count(self, predicate: Callable) -> object:
        counts = collections.Counter()
        for chapter in ALL:
            for q in chapter.quests():
                counts[chapter.key] += sum(1 for t in q.tasks if predicate(t))
        return counts

    def test_possession_tasks_do_not_grow(self) -> None:
        counts = self.count(lambda t: isinstance(t, M.Item) and not t.crafted)
        for chapter, n in counts.items():
            if n:
                self.assertLessEqual(
                    n,
                    MAX_POSSESSION_TASKS.get(chapter, 0),
                    '%s: new "have the item" task; prefer crafted=True or a detection task' % chapter,
                )

    def test_manual_checkboxes_do_not_grow_outside_the_guide(self) -> None:
        counts = collections.Counter()
        for chapter in ALL:
            counts[chapter.key] = sum(1 for q in chapter.quests() if any(isinstance(t, M.Check) for t in q.tasks))
        for chapter, n in counts.items():
            self.assertLessEqual(
                n,
                MAX_CHECKBOX_QUESTS.get(chapter, 0),
                '%s: new manual checkbox; prefer real gameplay detection' % chapter,
            )

    def test_guide_chapters_are_the_only_all_checkbox_chapters(self) -> None:
        for chapter in ALL:
            quests = chapter.quests()
            if all(any(isinstance(t, M.Check) for t in q.tasks) for q in quests):
                self.assertIn(chapter.key, INFORMATIONAL_CHAPTERS)


@unittest.skipUnless(glob.glob(str(ROOT / 'cache' / 'jars' / '*.jar')), 'needs the mod jars (run `packwright fetch`)')
class AchievableInSurvivalTests(unittest.TestCase):
    """Class AchievableInSurvival behaves correctly"""

    @staticmethod
    def crafting_results() -> object:
        found = set()
        for jar in glob.glob(str(ROOT / 'cache' / 'jars' / '*.jar')):
            z = zipfile.ZipFile(jar)
            for name in z.namelist():
                if '/recipe/' in name and name.startswith('data/') and name.endswith('.json'):
                    try:
                        data = json.loads(z.read(name))
                    except ValueError:
                        continue
                    if str(data.get('type', '')).endswith(
                        ('crafting_shaped', 'crafting_shapeless', 'generic_wood_storage')
                    ):
                        result = data.get('result')
                        if isinstance(result, dict):
                            found.add(result.get('id') or result.get('item'))
        return found

    def test_every_crafted_item_task_has_a_crafting_recipe(self) -> None:
        craftable = self.crafting_results() | VANILLA_CRAFTABLE
        for chapter in ALL:
            for q in chapter.quests():
                for t in q.tasks:
                    if isinstance(t, M.Item) and t.crafted:
                        self.assertIn(
                            t.item,
                            craftable,
                            '%s/%s: only_from_crafting item has no crafting recipe, so it can never complete'
                            % (chapter.key, q.key),
                        )


if __name__ == '__main__':
    unittest.main()


# The conversions from checkbox/possession to real gameplay detection must stay in place.
class DetectionTests(unittest.TestCase):
    """Class Detection behaves correctly"""

    # The pattern bench, gem cutting table and tailor's loom no longer have a quest of their own (the quest book was cut down).
    STATIONS = [
        'smithing_hearth',
        'smithing_anvil',
        'casting_table',
        'assembly_table',
        'smeltery_controller',
        'magic_stone_refinery',
        'research_desk',
        'inscription_table',
        'infusion_altar',
    ]

    def tasks(self, chapter_key: str, quest_key: str) -> object:
        chapter = next(c for c in ALL if c.key == chapter_key)
        return next(q for q in chapter.quests() if q.key == quest_key).tasks

    def interactions(self) -> object:
        return {t.target for c in ALL for q in c.quests() for t in q.tasks if isinstance(t, M.Interact)}

    def test_every_craft_station_must_be_used_not_only_crafted(self) -> None:
        self.assertTrue({'mushoku_tensei:' + s for s in self.STATIONS} <= self.interactions())

    def test_station_quests_still_require_crafting_it_first(self) -> None:
        crafted = {t.item for c in ALL for q in c.quests() for t in q.tasks if isinstance(t, M.Item) and t.crafted}
        for station in self.STATIONS:
            self.assertIn('mushoku_tensei:' + station, crafted)

    def test_lootr_furnace_dragons_bosses_use_real_detection(self) -> None:
        self.assertEqual([type(t) for t in self.tasks('comfortable_life', 'lootr')], [M.Interact])
        self.assertIn(M.Stat, [type(t) for t in self.tasks('comfortable_life', 'furnace')])
        self.assertEqual([type(t) for t in self.tasks('labyrinths', 'dragons')], [M.Structure])
        self.assertEqual([type(t) for t in self.tasks('labyrinths', 'bosses')], [M.Kill])

    def test_the_nest_the_quest_asks_for_is_the_nest_the_compass_points_at(self) -> None:
        nest = self.tasks('labyrinths', 'dragons')[0].structure
        chapter = next(c for c in ALL if c.key == 'labyrinths')
        compasses = [r.target for q in chapter.quests() for r in q.rewards if isinstance(r, M.Compass)]
        self.assertIn(nest, compasses)


# Quest text names a key binding by its language id ({key.<id>}), never by the letter, so it stays true after a rebind.
class QuestTextKeyNamesTests(unittest.TestCase):
    """Class QuestTextKeyNames behaves correctly"""

    ALLOWED = {
        line.strip()
        for line in (ROOT / 'data' / 'key_lang_ids.txt').read_text(encoding='utf-8').splitlines()
        if line.strip() and not line.startswith('#')
    }
    SUBSTITUTE = re.compile(r'\{(key\.[A-Za-z0-9_.]+)\}')
    HARDCODED = [
        re.compile(p)
        for p in (
            r'(?i)\bapostrophe\b',
            r'\bLeft Alt\b',
            r'(?i)\bmiddle mouse\b',
            r'\b(?:[Pp]ress|[Hh]old|[Tt]ap|[Ww]ith|[Kk]ey)\s+\(?[A-Z]\)?(?![\w\'])',
            r'\([A-Z]\)',
        )
    ]

    def texts(self) -> object:
        for chapter in ALL:
            for quest in chapter.quests():
                for line in [quest.title, quest.subtitle or ''] + list(quest.desc):
                    yield '%s/%s' % (chapter.key, quest.key), line

    def test_no_key_letter_or_key_name_is_written_into_the_text(self) -> None:
        for where, line in self.texts():
            for pattern in self.HARDCODED:
                self.assertIsNone(pattern.search(line), '%s: %r' % (where, line))

    def test_every_key_substitute_is_a_known_binding(self) -> None:
        found = 0
        for where, line in self.texts():
            for key in self.SUBSTITUTE.findall(line):
                found += 1
                self.assertIn(key, self.ALLOWED, where)
        self.assertGreater(found, 0)

    def test_every_listed_binding_has_a_language_entry_in_its_mod(self) -> None:
        mods = {
            'key.mushoku_tensei.': 'cache/jars/10372391-mushoku_tensei-0.1.0-alpha-m195.jar',
            'key.ftbchunks.': 'cache/jars/10122163-ftb-chunks-neoforge-2101.1.25.jar',
        }
        for prefix, jar in mods.items():
            path = ROOT / jar
            if not path.exists():
                self.skipTest('mod jars are not fetched')
            namespace = prefix.split('.')[1]
            with zipfile.ZipFile(path) as z:
                lang = json.loads(z.read('assets/%s/lang/en_us.json' % namespace).decode('utf-8'))
            for key in (k for k in self.ALLOWED if k.startswith(prefix)):
                self.assertIn(key, lang, key)
