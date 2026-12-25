"""Small layout helper so chapters read as a grid: Book.add(key, title, icon, col, row, ...)."""

from .model import Check, Quest


class Book:
    """Collects quests of one chapter. col/row are grid cells (3 quest-units apart)."""

    def __init__(self):
        self.quests = []

    def add(self, key, title, icon, col, row, deps=(), tasks=None, desc=(), rewards=(), subtitle=None):
        tasks = list(tasks) if tasks else [Check()]
        desc = list(desc)
        for hint in dict.fromkeys(getattr(t, 'hint', '') for t in tasks):  # each distinct hint once, in task order
            if hint:
                desc.append(hint)
        self.quests.append(
            Quest(key, title, icon, col * 3.0, row * 3.0, list(deps), tasks, desc, list(rewards), subtitle)
        )
        return key
