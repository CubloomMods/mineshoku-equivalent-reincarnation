import json
import unittest

from tools.core.constants.paths import DATA
from tools.features.economy.rewards import KNOWLEDGE_SETS, rewards


class RewardsTests(unittest.TestCase):
    """Class Rewards behaves correctly"""

    REWARDS = rewards()['rewards']

    def test_every_item_taught_or_given_exists(self) -> None:
        items = set(json.loads((DATA / 'all_items.json').read_text(encoding='utf-8'))['items'])
        taught = {item for group in KNOWLEDGE_SETS.values() for item in group}
        given = {
            c.split()[2].split('[')[0]
            for reward in self.REWARDS
            for c in reward.get('commands', [])
            if c.startswith('give ')
        }
        self.assertEqual(sorted((taught | given) - items), [])

    def test_every_set_named_is_written_or_the_mods(self) -> None:
        named = {reward['knowledge'] for reward in self.REWARDS if 'knowledge' in reward}
        self.assertEqual(sorted(named - set(KNOWLEDGE_SETS)), [])

    def test_each_gift_needs_a_spell_of_its_rank(self) -> None:
        spells = json.loads((DATA / 'spells.json').read_text(encoding='utf-8'))
        ranks = {spell['id']: spell['rank'] for spell in spells}
        needed = {
            reward['id']: reward['requires'][0]
            for reward in self.REWARDS
            if 'requires' in reward and not reward['id'].startswith('quest_')
        }
        self.assertEqual(sorted(needed), ['first_spell', 'god_spell', 'king_spell', 'saint_spell'])
        for rank in ('saint', 'king', 'god'):
            self.assertEqual({ranks[spell] for spell in needed[rank + '_spell']['of']}, {rank})
        self.assertEqual({condition['count'] for condition in needed.values()}, {1})


if __name__ == '__main__':
    unittest.main()
