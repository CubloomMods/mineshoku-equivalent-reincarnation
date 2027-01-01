"""The pack's creatures, stories and rewards name only what the game has."""

import json
import unittest

from packwright.integrations.mushoku_tensei.economy_content.creature_list import creatures
from packwright.integrations.mushoku_tensei.economy_content.magic_schools import taught
from packwright.integrations.mushoku_tensei.economy_content.reward_list import rewards
from packwright.integrations.mushoku_tensei.economy_content.story_list import stories

from tools.core.constants.paths import DATA, ROOT

CONTENT = ROOT / 'content' / 'economy'
ITEMS = set(json.loads((DATA / 'all_items.json').read_text(encoding='utf-8'))['items'])
SPELLS = json.loads((DATA / 'spells.json').read_text(encoding='utf-8'))


def read(name: str) -> dict:
    """One of the pack's content files."""
    return json.loads((CONTENT / name).read_text(encoding='utf-8'))


class CodexContentTests(unittest.TestCase):
    """Class CodexContent behaves correctly"""

    def test_every_summonable_creature_exists_and_is_no_person(self) -> None:
        found = {creature.id for creature in creatures(read('bestiary.json'))}
        entities = set((DATA / 'entity_ids.txt').read_text(encoding='utf-8').split())
        self.assertEqual(sorted(found - entities), [])
        people = {'mushoku_tensei:' + name for name in ('orsted', 'ghislaine', 'kishirika')}
        self.assertEqual(found & people, set())

    def test_story_names_fit_and_a_dearer_story_earns_more(self) -> None:
        found = stories(read('chronicle.json'))
        for story in found:
            self.assertLessEqual(len(story.name), 16, story.name)
            self.assertIn(story.icon, ITEMS)
        costs = [story.base_cost for story in found]
        incomes = [story.income_per_minute for story in found]
        self.assertEqual((costs, incomes), (sorted(costs), sorted(incomes)))

    def test_rewards_give_teach_and_name_only_what_exists(self) -> None:
        content = read('rewards.json')
        sets = content['knowledgeSets']
        written = rewards(content, taught(read('schools.json'), SPELLS), None)['rewards']
        assert isinstance(written, list)
        given = {c.split()[2].split('[')[0] for reward in written for c in reward.get('commands', [])}
        self.assertEqual(sorted((given | {item for group in sets.values() for item in group}) - ITEMS), [])
        self.assertEqual({reward['knowledge'] for reward in written if 'knowledge' in reward} - set(sets), set())


if __name__ == '__main__':
    unittest.main()
