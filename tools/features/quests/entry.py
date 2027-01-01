"""One line of a chapter's table."""

from dataclasses import dataclass

from tools.features.quests.checks import Check


@dataclass(frozen=True)
class Entry:
    """A quest as the tables write it: its place on the map and in the chain comes from its position."""

    # The name the quest ids come from.
    key: str
    # The words on the quest.
    title: str
    # The item the quest shows.
    icon: str
    # What completes it.
    check: Check
    # The story line of the description.
    why: str
    # What the player is to do.
    how: str
    # Item rewards.
    gifts: tuple[str, ...] = ()
    # Number rewards, as kind and amount.
    boosts: tuple[tuple[str, float], ...] = ()
