import json
import unittest

from tools.core.constants.paths import DATA
from tools.features.economy.estate import HOLDINGS
from tools.features.economy.rewards import KNOWLEDGE_SETS, rewards


class RewardsTests(unittest.TestCase):
    """Class Rewards behaves correctly"""

    REWARDS = rewards()['rewards']

    def test_every_item_taught_or_given_exists(self) -> None:
        items = set(json.loads((DATA / 'all_items.json').read_text(encoding='utf-8'))['items'])
        taught = {item for group in KNOWLEDGE_SETS.values() for item in group}
        given = {c.split()[2].split('[')[0] for reward in self.REWARDS for c in reward.get('commands', [])}
        self.assertEqual(sorted((taught | given) - items), [])

    def test_every_set_named_is_written_or_the_mods(self) -> None:
        named = {reward['knowledge'] for reward in self.REWARDS if 'knowledge' in reward}
        self.assertEqual(sorted(named - set(KNOWLEDGE_SETS)), [])

    def test_a_deed_is_for_a_holding_of_the_estate(self) -> None:
        commands = ' '.join(c for reward in self.REWARDS for c in reward.get('commands', []))
        self.assertIn('holding="%s"' % HOLDINGS[0].id, commands)


if __name__ == '__main__':
    unittest.main()
