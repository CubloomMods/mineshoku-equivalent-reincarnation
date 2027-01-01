"""The pack's own quest book loads, and what it leans on outside the book is there."""

import unittest

from packwright.integrations.mushoku_tensei.quest_content.story_book import StoryBook

from tools.core.constants.paths import OVERRIDES, ROOT

BOOK = StoryBook.load(ROOT / 'content' / 'quests')


class QuestContentTests(unittest.TestCase):
    """Class QuestContent behaves correctly"""

    def test_the_game_script_handles_every_boost(self) -> None:
        script = (OVERRIDES / 'kubejs' / 'server_scripts' / 'quest_boosts.js').read_text(encoding='utf-8')
        words = {reward.kind.split('.')[0] for _, reward in BOOK.boosts()}
        self.assertEqual([kind for kind in sorted(words) if f"'{kind}'" not in script], [])

    def test_every_boost_has_its_picture(self) -> None:
        folder = OVERRIDES / 'kubejs' / 'assets' / 'kubejs' / 'textures' / 'gui' / 'quests' / 'boost'
        wanted = {reward.picture().rsplit('/', 1)[1] for _, reward in BOOK.boosts()}
        self.assertEqual(sorted(name for name in wanted if not (folder / name).is_file()), [])

    def test_every_watched_task_is_in_the_written_book(self) -> None:
        folder = OVERRIDES / 'config' / 'ftbquests' / 'quests' / 'chapters'
        written = ''.join(path.read_text(encoding='utf-8') for path in folder.glob('*.snbt'))
        missing = [code for code in BOOK.watched_tasks().values() if f'id: "{code}", type: "custom"' not in written]
        self.assertEqual(missing, [])

    def test_no_quest_waits_for_earned_money_to_see_a_sale(self) -> None:
        self.assertEqual([reward.id for reward in BOOK.watched_rewards() if reward.stat == 'earned'], [])


if __name__ == '__main__':
    unittest.main()
