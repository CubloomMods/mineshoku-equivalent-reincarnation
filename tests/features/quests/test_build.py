"""The whole book names only things the game has."""

import json
import re
import unittest

from tools.core.constants.paths import DATA, PLACES, QUEST_DIR
from tools.features.quests.boost import Boost
from tools.features.quests.build import chapters, reward_names
from tools.features.quests.detections import CHAPTERS, quest_rewards, quest_tasks


def _names(file: str) -> set[str]:
    """The ids listed in a dump file."""
    return set((DATA / file).read_text(encoding='utf-8').split())


class BuildTests(unittest.TestCase):
    """Class Build behaves correctly"""

    ENTRIES = [entry for _, _, _, entries in CHAPTERS for entry in entries]

    def test_every_quest_key_is_used_once(self) -> None:
        keys = [entry.key for entry in self.ENTRIES]
        self.assertEqual(len(keys), len(set(keys)))

    def test_items_creatures_and_places_exist(self) -> None:
        items = set(json.loads((DATA / 'all_items.json').read_text(encoding='utf-8'))['items'])
        creatures = _names('entity_ids.txt')
        places = _names('structure_ids.txt') | {'steadings:' + folder.name for folder in PLACES.iterdir()}
        known = {'item': items, 'kill': creatures, 'place': places}
        named = [(str(entry.check[0]), str(entry.check[1])) for entry in self.ENTRIES if entry.check[0] in known]
        named += [('item', quest.icon) for chapter in chapters() for quest in chapter.quests()]
        named += [
            ('item', gift if ':' in gift else 'mushoku_tensei:' + gift)
            for entry in self.ENTRIES
            for gift in entry.gifts
        ]
        self.assertEqual([pair for pair in named if pair[1] not in known[pair[0]]], [])

    def test_every_watched_quest_has_one_reward(self) -> None:
        watched = [entry for entry in self.ENTRIES if entry.check[0] in ('saved', 'coins', 'stories')]
        self.assertEqual(len(quest_rewards()), len(watched))

    def test_every_watched_task_is_in_the_book(self) -> None:
        written = ''.join(path.read_text(encoding='utf-8') for path in (QUEST_DIR / 'chapters').glob('*.snbt'))
        self.assertEqual(
            [code for code in quest_tasks().values() if f'id: "{code}", type: "custom"' not in written], []
        )

    def test_every_boost_has_a_name_under_its_own_reward(self) -> None:
        names = reward_names(chapters())
        written = ''.join(path.read_text(encoding='utf-8') for path in (QUEST_DIR / 'chapters').glob('*.snbt'))
        keys = re.findall(r'reward\.([0-9A-F]{16})\.title', names)
        self.assertEqual(
            len(keys), sum(isinstance(r, Boost) for c in chapters() for q in c.quests() for r in q.rewards)
        )
        self.assertEqual([key for key in keys if f'id: "{key}", type: "custom"' not in written], [])
        self.assertIn('title: "Maximum mana +30"', names)

    def test_no_quest_waits_for_earned_money_to_see_a_sale(self) -> None:
        self.assertEqual([reward.id for reward in quest_rewards() if reward.stat == 'earned'], [])


if __name__ == '__main__':
    unittest.main()
