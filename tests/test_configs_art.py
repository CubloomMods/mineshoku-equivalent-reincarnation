import json
import tempfile
import unittest
from pathlib import Path

import support
from support import FakeChapter, small_registry
from quests import art, configs
from quests.chapters import ALL
from quests.registry import load_registry
from quests.validate import Problems
from repo import EA_CONFIG_DIR


class ConfigsTest(unittest.TestCase):
    def test_chapter_milestones_complete_their_quest_with_a_safe_id(self):
        milestones = configs.build_milestones([FakeChapter()], Problems())
        mine = [m for m in milestones if m['id'] == 'demo_income'][0]
        self.assertEqual((mine['stat'], mine['emc']), ('income', 500))
        quest_id = mine['commands'][0].split()[-1]
        self.assertLess(int(quest_id, 16), 2 ** 63)

    def test_written_files_equal_the_committed_ones(self):
        with tempfile.TemporaryDirectory() as tmp:
            problems = Problems()
            configs.write_all(Path(tmp), ALL, load_registry(), problems)
            self.assertEqual(list(problems), [])
            for name in ('generators.json', 'milestones.json', 'knowledge_sets.json', 'summon.json', 'locator.json', 'income.json'):
                fresh = json.loads((Path(tmp) / name).read_text(encoding='utf-8'))
                committed = json.loads((EA_CONFIG_DIR / name).read_text(encoding='utf-8'))
                self.assertEqual(fresh, committed, name)

    def test_unknown_generator_icon_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            problems = Problems()
            configs.write_all(Path(tmp), [], small_registry(), problems)   # tiny registry lacks the real icons
            self.assertTrue(any('unknown icon' in m for m in problems))


class ArtTest(unittest.TestCase):
    def test_painting_is_deterministic_and_stale_art_is_cleared(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            art.paint('demo', 7, 7, (10, 20, 30), out)
            first = (out / 'bg_demo.png').read_bytes()
            art.paint('demo', 7, 7, (10, 20, 30), out)
            self.assertEqual(first, (out / 'bg_demo.png').read_bytes())
            (out / 'keep.png').write_bytes(b'x')
            art.clear_stale(out)
            self.assertFalse((out / 'bg_demo.png').exists())
            self.assertTrue((out / 'keep.png').exists(), 'only bg_*.png belongs to the generator')


if __name__ == '__main__':
    unittest.main()
