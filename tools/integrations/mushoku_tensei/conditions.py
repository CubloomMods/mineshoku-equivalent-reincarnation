"""Conditions for quests and milestones, in Equivalent Access's requirement form, over Mineshoku's saved data (ids: native_rules.FactIds)."""

from tools.integrations.equivalent_access.conditions import at_least, knows
from tools.integrations.mushoku_tensei.native_rules import FactIds


def knowledge(school, minimum):
    return at_least(FactIds.knowledge(school), minimum)


def proficiency(school, minimum):
    return at_least(FactIds.proficiency(school), minimum)


def touki(field, minimum):
    return at_least(FactIds.touki(field), minimum)


def knows_one_of_spells(spell_ids):
    return knows(FactIds.SPELLS, sorted(spell_ids))


def has_skill(skill_id):
    return knows(FactIds.SKILLS, [skill_id])


def has_one_of_skills(skill_ids):
    return knows(FactIds.SKILLS, sorted(skill_ids))


def knows_one_of_techniques(technique_ids):
    return knows(FactIds.TECHNIQUES, sorted(technique_ids))
