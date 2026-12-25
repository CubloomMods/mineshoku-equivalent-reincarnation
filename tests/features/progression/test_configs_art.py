import json
import tempfile
import unittest
from pathlib import Path

from tests.support import FakeChapter, small_registry
from tools.core.constants.paths import EA_CONFIG_DIR
from tools.features.progression import art, configs
from tools.features.progression.chapters import ALL
from tools.features.progression.registry import load_registry
from tools.features.progression.validate import Problems


class ConfigsTest(unittest.TestCase):
    def test_chapter_milestones_complete_their_quest_with_a_safe_id(self):
        problems = Problems()
        milestones = configs.build_milestones([FakeChapter()], problems)
        self.assertTrue(
            any('demo/last' in text for text in problems), 'the demo quest has no custom task for a progress bar'
        )
        mine = [m for m in milestones if m['id'] == 'demo_income'][0]
        self.assertEqual((mine['stat'], mine['emc']), ('income', 500))
        quest_id = mine['commands'][0].split()[-1]
        self.assertLess(int(quest_id, 16), 2**63)

    def test_written_files_equal_the_committed_ones(self):
        with tempfile.TemporaryDirectory() as tmp:
            problems = Problems()
            configs.write_all(Path(tmp), ALL, load_registry(), problems)
            self.assertEqual(list(problems), [])
            for name in (
                'generators.json',
                'milestones.json',
                'knowledge_sets.json',
                'summon.json',
                'locator.json',
                'income.json',
                'chat_filters.json',
            ):
                fresh = json.loads((Path(tmp) / name).read_text(encoding='utf-8'))
                committed = json.loads((EA_CONFIG_DIR / name).read_text(encoding='utf-8'))
                self.assertEqual(fresh, committed, name)

    def test_the_chat_filter_hides_mineshokus_raw_learned_line_and_nothing_friendly(self):
        import re

        from tools.features.economy.data import HIDDEN_CHAT

        patterns = [re.compile(p) for p in HIDDEN_CHAT]  # every entry must be a valid regular expression

        def hidden(text):
            return any(p.search(text) for p in patterns)

        self.assertTrue(hidden('Learned spell: mushoku_tensei:water_arrow'))
        self.assertFalse(hidden('You learned Water Arrow.'))
        self.assertFalse(hidden('Your Water magic has reached Intermediate rank!'))
        self.assertFalse(hidden('Learned spell: somebody_elses_mod:thing'), "only Mineshoku's own line is hidden")

    def test_chat_filters_json_is_written_from_the_data(self):
        from tools.features.economy.data import HIDDEN_CHAT

        committed = json.loads((EA_CONFIG_DIR / 'chat_filters.json').read_text(encoding='utf-8'))
        self.assertEqual(committed, {'hide': list(HIDDEN_CHAT)})

    def test_unknown_generator_icon_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            problems = Problems()
            configs.write_all(Path(tmp), [], small_registry(), problems)  # tiny registry lacks the real icons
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
