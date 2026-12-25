import re
import unittest

from tests.support import FakeChapter, M, demo_quests
from tools.core.constants.paths import QUEST_DIR
from tools.features.progression.chapters import ALL
from tools.integrations.ftbquests import snbt
from tools.shared.ids import hid


class TextHelpersTest(unittest.TestCase):
    def test_q_escapes_quotes_and_backslashes(self):
        self.assertEqual(snbt.q('a"b\\c'), '"a\\"b\\\\c"')

    def test_item_snbt_omits_count_of_one(self):
        self.assertEqual(snbt.item_snbt('minecraft:stone'), '{id: "minecraft:stone"}')
        self.assertEqual(snbt.item_snbt('minecraft:stone', 3), '{id: "minecraft:stone", count: 3}')

    def test_ids_are_deterministic_16_hex_with_top_bit_clear(self):
        self.assertEqual(hid('quest:a:b'), hid('quest:a:b'))
        for n in range(3000):
            value = hid('seed%d' % n)
            self.assertRegex(value, r'^[0-9A-F]{16}$')
            self.assertLess(int(value, 16), 2**63, 'FTB Quests cannot target ids with the top bit set from a command')


class SerialisationTest(unittest.TestCase):
    def test_task_serialisation(self):
        self.assertIn('only_from_crafting: true', snbt.task_snbt(M.Item('minecraft:stone', 1, crafted=True), 'T'))
        self.assertNotIn('only_from_crafting', snbt.task_snbt(M.Item('minecraft:stone'), 'T'))
        self.assertIn('count: 4L', snbt.task_snbt(M.Item('minecraft:stone', 4), 'T'))
        self.assertIn('value: 3L', snbt.task_snbt(M.Kill('e:x', 3), 'T'))

    def test_interaction_and_stat_tasks_use_ftb_field_names(self):
        self.assertEqual(
            snbt.task_snbt(M.Interact('lootr:lootr_chest'), 'T'),
            '{id: "T", type: "interaction", interaction_type: "block", to_interact: "lootr:lootr_chest"}',
        )
        self.assertIn('interaction_type: "entity_type"', snbt.task_snbt(M.Interact('a:b', kind='entity_type'), 'T'))
        self.assertEqual(
            snbt.task_snbt(M.Stat('minecraft:interact_with_furnace'), 'T'),
            '{id: "T", type: "stat", stat: "minecraft:interact_with_furnace", value: 1}',
        )

    def test_teach_reward_is_an_ftb_command_reward_run_as_the_player(self):
        text = snbt.reward_snbt(M.Teach('mushoku_tensei:water_ball', 'Learn Water Ball'), 'R')
        self.assertIn('type: "command"', text)
        self.assertIn('command: "/execute as {p} run mushoku spell give mushoku_tensei:water_ball"', text)
        self.assertIn('permission_level: 4', text)
        self.assertIn('title: "Learn Water Ball"', text)
        self.assertNotIn('title', snbt.reward_snbt(M.Teach('a:b'), 'R'))

    def test_map_bounds_centre_and_padding(self):
        bounds = snbt.MapBounds.around(demo_quests())
        self.assertEqual((bounds.cx, bounds.cy), (2.0, 1.0))
        self.assertEqual((bounds.width, bounds.height), (4 + snbt.BACKGROUND_PADDING, 2 + snbt.BACKGROUND_PADDING))

    def test_chapter_text_contents(self):
        text = snbt.chapter_snbt(3, FakeChapter(), demo_quests())
        self.assertIn('order_index: 3', text)
        self.assertIn('title: "A \\"Demo\\" Chapter"', text)
        self.assertIn('subtitle: "The end"', text)
        self.assertIn('description: ["Say \\"hi\\"\\\\there"]', text)
        self.assertEqual(text.count('size: 1.4d'), 2, 'only the first and last quest are drawn large')
        self.assertIn('dependencies: ["%s"]' % snbt.quest_id('demo', 'first'), text)
        self.assertTrue(text.endswith('}\n'))

    def test_groups_file_lists_only_used_groups(self):
        text = snbt.chapter_groups_snbt({'', 'emc'})
        self.assertIn('Equivalent Exchange', text)
        self.assertNotIn('Mineshoku', text)
        self.assertNotIn('Home and World', text)


class CommittedBookTest(unittest.TestCase):
    """The committed quest files must be exactly what the writer produces (verify.py checks the same from outside)."""

    def test_every_committed_chapter_equals_writer_output(self):
        for index, chapter in enumerate(ALL):
            committed = (
                (QUEST_DIR / 'chapters' / (chapter.key + '.snbt')).read_bytes().replace(b'\r\n', b'\n').decode('utf-8')
            )
            self.assertEqual(committed, snbt.chapter_snbt(index, chapter, chapter.quests()), chapter.key)

    def test_all_committed_ids_are_signed_long_safe(self):
        ids = []
        for path in (QUEST_DIR / 'chapters').glob('*.snbt'):
            ids += re.findall(r'id: "([0-9A-F]{16})"', path.read_text(encoding='utf-8'))
        self.assertGreater(len(ids), 500)
        self.assertEqual(len(ids), len(set(ids)), 'object ids must be unique')
        self.assertTrue(all(int(i, 16) < 2**63 for i in ids))

    def test_quest_keys_are_unique_within_each_chapter(self):
        for chapter in ALL:
            keys = [q.key for q in chapter.quests()]
            self.assertEqual(len(keys), len(set(keys)), chapter.key)


if __name__ == '__main__':
    unittest.main()
