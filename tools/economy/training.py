"""What a training sigil costs: nothing about the creature's loot (summoned creatures drop nothing), only the Guild bounty a quest pays for killing it."""
from economy.data import TRAINING_BOUNTY_MARGIN, TRAINING_FLOOR_EMC
from quests import model as M


class TrainingPrices:
    def __init__(self, chapters, floor=TRAINING_FLOOR_EMC, margin=TRAINING_BOUNTY_MARGIN):
        self.floor, self.margin = floor, margin
        self._bounty = {}
        for chapter in chapters:
            for quest in chapter.quests():
                paid = sum(r.emc for r in quest.rewards if isinstance(r, M.Voucher))
                for task in quest.tasks:
                    if isinstance(task, M.Kill):
                        self._bounty[task.entity] = self._bounty.get(task.entity, 0) + paid

    def bounty(self, creature):
        """EMC the quest book pays in all for killing this creature (the id without its namespace)."""
        return self._bounty.get('mushoku_tensei:' + creature, 0)

    def price(self, creature):
        return max(self.floor, int(self.bounty(creature) * self.margin))
