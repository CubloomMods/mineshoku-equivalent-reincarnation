import json
import unittest

from packwright.shared.ids import hid

from tests.support import M
from tools.core.constants.paths import EA_CONFIG_DIR, QUEST_DIR
from tools.features.progression.chapters import ALL
from tools.features.progression.configs import build_milestones, task_code


class Problems:
    def __init__(self) -> None:
        self.items = []

    def add(self, text: str) -> None:
        self.items.append(text)


def custom_task_codes() -> object:
    return {
        hid('task:%s:%s:%d' % (c.key, q.key, n))
        for c in ALL
        for q in c.quests()
        for n, t in enumerate(q.tasks)
        if isinstance(t, M.Custom)
    }


class ProgressLinkTests(unittest.TestCase):
    """Class ProgressLink behaves correctly"""

    def setUp(self) -> None:
        self.problems = Problems()
        self.milestones = build_milestones(ALL, self.problems)

    def test_every_milestone_names_the_custom_task_it_completes(self) -> None:
        self.assertEqual(self.problems.items, [])
        for m in self.milestones:
            self.assertIn(m['task'], custom_task_codes(), m['id'])

    def test_every_custom_task_has_a_milestone_so_it_has_a_bar(self) -> None:
        self.assertEqual(sorted(custom_task_codes() - {m['task'] for m in self.milestones}), [])

    def test_the_code_is_the_one_written_into_the_quest_book(self) -> None:
        text = (QUEST_DIR / 'chapters' / 'path_of_the_swordsman.snbt').read_text(encoding='utf-8')
        self.assertIn('id: "%s", type: "custom"' % task_code(ALL, 'path_of_the_swordsman', 'conditioning'), text)

    def test_the_different_ways_to_one_goal_share_one_bar_length(self) -> None:
        lengths = {}
        for m in self.milestones:
            first = (m.get('requires') or [None])[0]
            length = m['emc'] if first is None else first.get('min', first.get('count'))
            lengths.setdefault(m['task'], set()).add(length)
        self.assertEqual({t: v for t, v in lengths.items() if len(v) > 1}, {})

    def test_a_quest_without_a_custom_task_is_reported(self) -> None:
        problems = Problems()
        self.assertIsNone(task_code(ALL, 'path_of_the_swordsman', 'blade', problems))
        self.assertEqual(len(problems.items), 1)

    def test_the_committed_milestones_carry_the_tasks(self) -> None:
        committed = json.loads((EA_CONFIG_DIR / 'milestones.json').read_text(encoding='utf-8'))['milestones']
        self.assertEqual([m['task'] for m in committed], [m['task'] for m in self.milestones])


if __name__ == '__main__':
    unittest.main()
