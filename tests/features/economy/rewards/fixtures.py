from packwright.features.economy.model import ChapterWindow
from packwright.features.economy.rewards import RewardSchedule
from packwright.shared.emc_values import EmcValues

from tests.fake_chapter import M
from tools.features.economy.data import GENERATORS

EMC = EmcValues({'minecraft:bread': 100})


def quest(key: str, deps: tuple | list = (), rewards: tuple | list = ()) -> object:
    """A quest with these dependencies and rewards."""
    return M.Quest(key=key, title=key, icon='minecraft:stone', x=0, y=0, deps=list(deps), rewards=list(rewards))


def schedule(*chapters: object, windows: dict | None = None) -> object:
    """The reward schedule of these chapters, each given the same time window."""
    return RewardSchedule(
        chapters, EMC, GENERATORS, windows if windows is not None else {c.key: ChapterWindow(2, 10) for c in chapters}
    )
