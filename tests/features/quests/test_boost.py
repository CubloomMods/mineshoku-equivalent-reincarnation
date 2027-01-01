"""Boost rewards: their words, their tag and their kinds."""

import unittest

from packwright.integrations.ftbquests.snbt import reward_snbt

from tools.core.constants.paths import OVERRIDES
from tools.features.quests.boost import WORDS, Boost


class BoostTests(unittest.TestCase):
    """Class Boost behaves correctly"""

    def test_the_words_name_what_is_raised(self) -> None:
        self.assertEqual(Boost('practice.water', 20).title(), 'Water practice +20')
        self.assertEqual(Boost('style.sword_god', 10).title(), 'Sword God sword practice +10')
        self.assertEqual(Boost('cast_speed', 0.05).title(), 'Cast speed +5%')
        self.assertEqual(Boost('mana', 30).title(), 'Maximum mana +30')

    def test_the_tag_carries_kind_and_amount(self) -> None:
        self.assertEqual(Boost('practice.water', 20).tag(), 'mineshoku_boost:practice.water:20')

    def test_the_player_sees_words_and_no_command(self) -> None:
        written = reward_snbt(Boost('strength', 0.5), 'A')
        self.assertIn('type: "custom", title: "Strength +0.5"', written)
        self.assertNotIn('command', written)

    def test_a_kind_the_script_lacks_is_refused(self) -> None:
        with self.assertRaises(ValueError):
            Boost('luck', 1)

    def test_the_script_handles_every_kind(self) -> None:
        script = (OVERRIDES / 'kubejs' / 'server_scripts' / 'quest_boosts.js').read_text(encoding='utf-8')
        self.assertEqual([kind for kind in WORDS if f"'{kind}'" not in script], [])


if __name__ == '__main__':
    unittest.main()
