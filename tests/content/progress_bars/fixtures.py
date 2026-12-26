from packwright.integrations.ftbquests.ids import hid

from tests.fake_chapter import M
from tools.features.progression.chapters import ALL


def custom_task_codes() -> object:
    """The task code of every quest that only a command can complete."""
    return {
        hid('task:%s:%s:%d' % (c.key, q.key, n))
        for c in ALL
        for q in c.quests()
        for n, t in enumerate(q.tasks)
        if isinstance(t, M.Custom)
    }
