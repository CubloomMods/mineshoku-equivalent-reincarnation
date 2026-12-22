"""The facts and conditions the Library's rows share: Mineshoku's numbers read from the player's saved data."""
from mineshoku.native_rules import MANALESS_ORIGIN, MagicFacts


class LibraryFacts:
    """Fact ids declared in the shop file and the data paths they name."""

    @staticmethod
    def knowledge(school):
        return school + '_knowledge'

    @staticmethod
    def proficiency(school):
        return school + '_proficiency'

    SPELLS = 'spells'
    ORIGIN = 'origin'

    @classmethod
    def declare(cls, schools):
        facts = {}
        for school in schools:
            facts[cls.proficiency(school)] = MagicFacts.proficiency(school)
            facts[cls.knowledge(school)] = MagicFacts.knowledge(school)
        facts[cls.SPELLS] = MagicFacts.SPELLS
        facts[cls.ORIGIN] = MagicFacts.ORIGIN
        return facts


# The row beside the buy button fits about sixteen characters: "<school> prof 2000". Long school names are shortened for it.
SHORT_SCHOOL = {'healing': 'Heal', 'detoxification': 'Detox', 'barrier': 'Barr', 'summoning': 'Summon'}


class Conditions:
    """Requirement dictionaries in the shop file's own form (see Equivalent Access PACK_MAKERS)."""

    def __init__(self, labels):
        self.label = labels      # school id -> display name

    def short(self, school):
        return SHORT_SCHOOL.get(school, self.label[school])

    def proficiency(self, school, minimum):
        name = self.label[school]
        return {'fact': LibraryFacts.proficiency(school), 'min': minimum, 'label': '%s proficiency' % name, 'short': '%s prof' % self.short(school)}

    def knowledge(self, school, minimum):
        name = self.label[school]
        return {'fact': LibraryFacts.knowledge(school), 'min': minimum, 'label': '%s Knowledge (use Study)' % name, 'short': '%s know' % self.short(school)}

    def can_cast(self):
        """Players of the manaless origin cannot cast at all, so nothing in the Library is for them."""
        return {'fact': LibraryFacts.ORIGIN, 'below': MANALESS_ORIGIN, 'label': 'Your origin cannot use magic', 'short': 'No mana'}
