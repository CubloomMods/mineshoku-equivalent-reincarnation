"""Checks a quest book against what exists in the game and against the economy data. Collects problems; never raises."""
from economy.data import GENERATORS, STARTING_ITEMS, SUMMONABLE
from quests import model as M


class Problems:
    def __init__(self):
        self._messages = set()

    def add(self, message):
        self._messages.add(message)

    def __bool__(self):
        return bool(self._messages)

    def __iter__(self):
        return iter(sorted(self._messages))


class QuestValidator:
    def __init__(self, registry, problems, generators=GENERATORS, summonable=SUMMONABLE, starting_items=STARTING_ITEMS):
        self.registry = registry
        self.problems = problems
        self.generator_ids = {g.id for g in generators}
        self.summonable = set(summonable)
        self.starting_items = starting_items

    def check_chapter(self, chapter, quests):
        keys = {quest.key for quest in quests}
        self._item(chapter.key, 'chapter icon', chapter.icon)
        for quest in quests:
            where = '%s/%s' % (chapter.key, quest.key)
            for dep in quest.deps:
                if dep not in keys:
                    self.problems.add('%s: unknown dependency %s' % (where, dep))
            self._item(where, 'icon', quest.icon)
            for task in quest.tasks:
                self._task(where, task)
            for reward in quest.rewards:
                self._reward(where, reward)

    def _item(self, where, what, item_id):
        if not self.registry.has_item(item_id):
            self.problems.add('%s: unknown item %s (%s)' % (where, item_id, what))

    def _task(self, where, task):
        reg = self.registry
        if isinstance(task, M.Item):
            self._item(where, 'task', task.item)
            if task.item in self.starting_items and not task.crafted:
                self.problems.add('%s: %s is owned at login, so the task must be crafted=True' % (where, task.item))
        elif isinstance(task, M.Kill) and task.entity not in reg.entities:
            self.problems.add('%s: unknown entity %s' % (where, task.entity))
        elif isinstance(task, M.Structure) and task.structure not in reg.structures:
            self.problems.add('%s: unknown structure %s' % (where, task.structure))
        elif isinstance(task, M.Dimension) and task.dimension not in reg.dimensions:
            self.problems.add('%s: unknown dimension %s' % (where, task.dimension))

    def _reward(self, where, reward):
        if isinstance(reward, (M.Give, M.GiveStack)):
            self._item(where, 'reward', reward.item)
        elif isinstance(reward, M.Sigil) and reward.entity.split(':')[1] not in self.summonable:
            self.problems.add('%s: sigil %s is not summonable (economy/data.py SUMMONABLE)' % (where, reward.entity))
        elif isinstance(reward, M.Deed) and reward.generator not in self.generator_ids:
            self.problems.add('%s: deed for unknown generator %s' % (where, reward.generator))
        elif isinstance(reward, M.Compass) and not reward.target.startswith('#') and reward.target not in self.registry.structures:
            self.problems.add('%s: compass target %s is not a known structure' % (where, reward.target))
