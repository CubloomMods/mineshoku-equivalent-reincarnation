"""Study: buy the Knowledge a rank needs, one row per school and rank.

A row sets the school's Knowledge to the rank's threshold (`mushoku knowledge <school> set <n>`) and charges only for what is missing, so
Knowledge from treatises or casting lowers the price. It is open from the previous rank's threshold (no skipping ranks) and once the school's
proficiency has reached the rank's, and closes when the threshold is reached (never buys more than the rank needs). The shop checks afterwards
that the Knowledge really is there and refunds otherwise.
"""

from tools.features.shops.gates import Conditions
from tools.integrations.mushoku_tensei.native_rules import FactIds

STUDY_COMMAND = 'mushoku knowledge {school} set {knowledge}'
ICON_TIERS = 5  # Mineshoku treatises come in five tiers; higher ranks show the last


class StudyBuilder:
    def __init__(self, ranks, schools):
        self.ranks, self.label = ranks, {sid: label for sid, label, _ in schools}
        self.conditions = Conditions(self.label)

    def requirements(self, school, index):
        rank = self.ranks[index]
        out = [self.conditions.can_cast()]
        if rank.proficiency:
            out.append(self.conditions.proficiency(school, rank.proficiency))
        if rank.previous_knowledge:
            out.append(self.conditions.knowledge(school, rank.previous_knowledge))
        out.append(
            {
                'fact': FactIds.knowledge(school),
                'below': rank.knowledge,
                'label': '%s study already done' % rank.name.title(),
                'short': 'Studied',
            }
        )
        return out

    def entry(self, school, index):
        rank, name = self.ranks[index], self.label[school]
        return {
            'id': 'study_%s_%s' % (school, rank.name),
            'category': school,
            'name': 'Study: %s' % rank.name.title(),
            'note': 'Study',
            'limit': 0,
            'details': ['%s Knowledge up to %d' % (name, rank.knowledge)],
            'price': {'perMissing': rank.per_knowledge, 'fact': FactIds.knowledge(school), 'target': rank.knowledge},
            'stack': {
                'id': 'mushoku_tensei:treatise',
                'count': 1,
                'components': {'mushoku_tensei:school': school, 'mushoku_tensei:tier': min(index + 1, ICON_TIERS)},
            },
            'commands': [STUDY_COMMAND.format(school=school, knowledge=rank.knowledge)],
            'requires': self.requirements(school, index),
            'verify': [{'fact': FactIds.knowledge(school), 'min': rank.knowledge, 'label': '%s Knowledge' % name}],
        }

    def entries(self, school):
        return [self.entry(school, i) for i in range(len(self.ranks))]
