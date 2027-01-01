"""The quests Minecraft cannot check by itself: Equivalent Access watches the player's data and fills their task.

FTB Quests asks for that only once the quests before are done, so a quest never completes out of turn."""

from packwright.integrations.equivalent_access.reward import Reward
from packwright.integrations.ftbquests.ids import hid
from packwright.integrations.mushoku_tensei.native_rules import FactIds

from tools.features.quests import north, road, side
from tools.features.quests.checks import GUILD, STORIES
from tools.features.quests.entry import Entry

CHAPTERS = road.CHAPTERS + north.CHAPTERS + side.CHAPTERS


def _entries() -> list[tuple[str, Entry]]:
    """Every quest with the chapter it is in."""
    return [(chapter, entry) for chapter, _, _, entries in CHAPTERS for entry in entries]


def _path(fact: str) -> str:
    """Where in the player's saved data a fact is kept."""
    if fact.startswith('story_'):
        return STORIES + fact.removeprefix('story_')
    if fact.startswith('guild_'):
        return GUILD + fact.removeprefix('guild_')
    return FactIds.path(fact)


def quest_rewards() -> tuple[Reward, ...]:
    """One reward for every watched quest; `quest_tasks` says which task each one fills."""
    found = []
    for chapter, entry in _entries():
        kind, *rest = entry.check
        message = entry.title
        name = f'quest_{chapter}_{entry.key}'
        if kind == 'saved':
            wanted = [condition for condition in rest if isinstance(condition, dict)]
            found.append(Reward(name, message, requires=wanted))
        elif kind in ('coins', 'stories') and isinstance(rest[0], int):
            found.append(Reward(name, message, coins=rest[0], stat=str(kind)))
    return tuple(found)


def quest_tasks() -> dict[str, str]:
    """The FTB Quests task each reward fills: the quest's first task, by reward id."""
    watched = {reward.id for reward in quest_rewards()}
    return {
        f'quest_{chapter}_{entry.key}': hid(f'task:{chapter}:{entry.key}:0')
        for chapter, entry in _entries()
        if f'quest_{chapter}_{entry.key}' in watched
    }


def quest_facts() -> dict[str, str]:
    """Every fact the watched quests read, with its place in the saved data."""
    wanted = [condition for reward in quest_rewards() for condition in reward.requires]
    names = {str(condition.get('fact') or condition.get('known')) for condition in wanted}
    return {name: _path(name) for name in sorted(names)}
