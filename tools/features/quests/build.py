"""Writes the quest book into the pack. Run: `python -m tools.features.quests.build`."""

from packwright.integrations.ftbquests.ids import hid
from packwright.integrations.ftbquests.snbt import q
from packwright.integrations.ftbquests.writer import FtbQuestsWriter

from tools.core.constants.paths import QUEST_ART_DIR, QUEST_DIR
from tools.features.quests import boost_art, north, road, side
from tools.features.quests.boost import Boost
from tools.features.quests.story_chapter import StoryChapter

GROUP_TITLES = {'road': 'The road', 'side': 'Side chapters'}


def chapters() -> list[StoryChapter]:
    """The book in order: the road, then the side chapters."""
    main_road = [
        StoryChapter(key, title, icon, entries, 'road', chained=True)
        for key, title, icon, entries in road.CHAPTERS + north.CHAPTERS
    ]
    return main_road + [
        StoryChapter(key, title, icon, entries, 'side', chained=False) for key, title, icon, entries in side.CHAPTERS
    ]


def reward_names(book: list[StoryChapter]) -> str:
    """The translation file naming each boost reward: the quest mod ignores a name written on the reward itself."""
    lines = [
        f'\treward.{hid(f"reward:{chapter.key}:{quest.key}:{number}")}.title: {q(reward.title())}'
        for chapter in book
        for quest in chapter.quests()
        for number, reward in enumerate(quest.rewards)
        if isinstance(reward, Boost)
    ]
    return '{\n' + '\n'.join(lines) + '\n}\n'


def main() -> None:
    """Writes every chapter."""
    book = chapters()
    FtbQuestsWriter(QUEST_DIR, QUEST_ART_DIR, GROUP_TITLES).write(book)
    kinds = {kind for chapter in book for entry in chapter.entries for kind, _ in entry.boosts}
    boost_art.write(QUEST_ART_DIR / 'boost', kinds)
    names = QUEST_DIR / 'lang' / 'en_us.snbt'
    names.parent.mkdir(parents=True, exist_ok=True)
    names.write_text(reward_names(book), encoding='utf-8', newline='\n')
    print(f'{sum(len(chapter.entries) for chapter in book)} quests in {len(book)} chapters')


if __name__ == '__main__':
    main()
