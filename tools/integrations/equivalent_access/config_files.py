"""The files under config/equivalent_access: their shapes and how they are written. The numbers come from the caller."""

import json


def generator(spec):
    return {
        'id': spec.id,
        'name': spec.name,
        'icon': spec.icon,
        'baseCost': spec.base_cost,
        'incomePerMinute': spec.income_per_minute,
        'costGrowth': spec.cost_growth,
    }


def stat_milestone(milestone_id, stat, value, message, task, commands, knowledge=None):
    """Reaching `value` of `stat` runs the commands, and can teach a knowledge set."""
    out = {'id': milestone_id, 'stat': stat, 'emc': value}
    if knowledge is not None:
        out['knowledge'] = knowledge
    return {**out, 'message': message, 'task': task, 'commands': commands}


def fact_milestone(milestone_id, requires, task, commands, message=''):
    out = {'id': milestone_id, 'requires': requires, 'task': task, 'commands': commands}
    if message:
        out['message'] = message
    return out


def milestones(facts, entries):
    return {'facts': facts, 'milestones': entries}


def summon(entities, no_loot, cut_items, keep):
    return {
        'allowed': entities,
        'noLoot': no_loot,
        'lootCuts': [{'entities': entities, 'items': cut_items, 'keep': keep}],
    }


def locator(emc_cost, search_radius_chunks):
    return {'emcCost': emc_cost, 'searchRadiusChunks': search_radius_chunks}


def income(base_emc_per_minute, interval_ticks):
    return {'baseEmcPerMinute': base_emc_per_minute, 'intervalTicks': interval_ticks}


def chat_filters(hidden):
    return {'hide': hidden}


def generators(specs):
    return {'generators': [generator(s) for s in specs]}


def write(config_dir, files):
    config_dir.mkdir(parents=True, exist_ok=True)
    for name, content in files.items():
        with open(config_dir / name, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(content, f, indent=2)
