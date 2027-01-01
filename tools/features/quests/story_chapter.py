"""Turns a chapter's table into a chapter of the quest book."""

from typing import override

from packwright.features.quests import model
from packwright.features.quests.model import Chapter, Quest

from tools.features.quests.boost import Boost
from tools.features.quests.entry import Entry

# Quests in a row before the map starts the next one, and the space between them.
PER_ROW = 5
GAP = 2.5


def task(entry: Entry) -> model.Task:
    """What FTB Quests itself can check, or a task that Equivalent Access completes."""
    kind, *rest = entry.check
    match kind, rest:
        case 'item', [str(name), int(count)]:
            return model.Item(name, count)
        case 'kill', [str(name), int(count)]:
            return model.Kill(name, count)
        case 'place', [str(name)]:
            return model.Structure(name)
        case 'biome', [str(name)]:
            return model.Biome(name)
        case 'stat', [str(name), int(value)]:
            return model.Stat(name, value)
        case (('saved' | 'coins' | 'stories'), _):
            return model.Custom()
    raise ValueError(f'{entry.key} has a check the book cannot ask: {entry.check}')


class StoryChapter(Chapter):
    """One part of the story, its quests in a winding row."""

    def __init__(self, key: str, title: str, icon: str, entries: tuple[Entry, ...], group: str, chained: bool) -> None:
        """`chained` quests open one after another; side quests are all open."""
        self.key, self.title, self.icon, self.group = key, title, icon, group
        self.entries = entries
        self.chained = chained

    @override
    def quests(self) -> list[Quest]:
        quests = []
        for number, entry in enumerate(self.entries):
            row, column = divmod(number, PER_ROW)
            if row % 2:
                column = PER_ROW - 1 - column
            before = [self.entries[number - 1].key] if self.chained and number else []
            rewards: list[model.Reward] = [
                model.Give(gift if ':' in gift else 'mushoku_tensei:' + gift) for gift in entry.gifts
            ]
            rewards += [Boost(kind, amount) for kind, amount in entry.boosts]
            quests.append(
                Quest(
                    entry.key,
                    entry.title,
                    entry.icon,
                    column * GAP,
                    row * GAP,
                    before,
                    [task(entry)],
                    [entry.why, entry.how],
                    rewards,
                )
            )
        return quests
