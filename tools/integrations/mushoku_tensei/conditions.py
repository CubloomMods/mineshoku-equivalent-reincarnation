"""Conditions for quests and milestones, in Equivalent Access's requirement form, over Mineshoku's saved data (ids: native_rules.FactIds)."""

from tools.integrations.mushoku_tensei.native_rules import FactIds


def knowledge(school, minimum):
    return {'fact': FactIds.knowledge(school), 'min': minimum}


def proficiency(school, minimum):
    return {'fact': FactIds.proficiency(school), 'min': minimum}


def touki(field, minimum):
    return {'fact': FactIds.touki(field), 'min': minimum}


def knows_one_of_spells(spell_ids):
    return {'known': FactIds.SPELLS, 'count': 1, 'of': sorted(spell_ids)}


def has_skill(skill_id):
    return {'known': FactIds.SKILLS, 'count': 1, 'of': [skill_id]}


def has_one_of_skills(skill_ids):
    return {'known': FactIds.SKILLS, 'count': 1, 'of': sorted(skill_ids)}


def knows_one_of_techniques(technique_ids):
    return {'known': FactIds.TECHNIQUES, 'count': 1, 'of': sorted(technique_ids)}


def fact_ids(conditions):
    """Every fact id the conditions read."""
    return {c.get('fact') or c.get('known') or c.get('lacks') for c in conditions}
