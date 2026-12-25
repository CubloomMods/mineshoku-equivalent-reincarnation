"""Mineshoku's commands. `%player%` is filled in by the mod that runs the command."""

PLAYER = 'execute as %player% run '


def give_spell(spell):
    return 'mushoku spell give %s' % spell


def set_knowledge(school, knowledge):
    return 'mushoku knowledge %s set %s' % (school, knowledge)
