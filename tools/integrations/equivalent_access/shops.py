"""Equivalent Access shop files. Each kind of row has its own key order, which the committed files keep."""

import json


def library_entry(*, entry_id, category, name, note, details, price, stack, commands, requires):
    return {
        'id': entry_id,
        'category': category,
        'name': name,
        'note': note,
        'details': details,
        'price': price,
        'limit': 1,
        'stack': stack,
        'commands': commands,
        'requires': requires,
    }


def study_entry(*, entry_id, category, name, note, details, price, stack, commands, requires, verify):
    return {
        'id': entry_id,
        'category': category,
        'name': name,
        'note': note,
        'limit': 0,
        'details': details,
        'price': price,
        'stack': stack,
        'commands': commands,
        'requires': requires,
        'verify': verify,
    }


def per_missing_price(amount, fact, target):
    """A price charged for each point of `fact` still missing up to `target`."""
    return {'perMissing': amount, 'fact': fact, 'target': target}


def training_entry(*, entry_id, category, name, note, price, unlock_stat, unlock_value, details, stack):
    return {
        'id': entry_id,
        'category': category,
        'name': name,
        'note': note,
        'limit': 0,
        'price': price,
        'unlock': {'stat': unlock_stat, 'value': unlock_value},
        'details': details,
        'stack': stack,
    }


def locator_entry(*, entry_id, category, name, note, price, stack):
    return {
        'id': entry_id,
        'category': category,
        'name': name,
        'note': note,
        'limit': 0,
        'price': price,
        'details': [],
        'stack': stack,
    }


def category(category_id, name, icon):
    return {'id': category_id, 'name': name, 'icon': icon}


def shop(*, shop_id, title, icon, order, categories, entries, facts=None):
    head = {'id': shop_id, 'title': title, 'icon': icon, 'order': order}
    if facts is not None:
        head['facts'] = facts
    return {**head, 'categories': categories, 'entries': entries}


def write_shop(config_dir, content):
    out = config_dir / 'shops'
    out.mkdir(parents=True, exist_ok=True)
    (out / (content['id'] + '.json')).write_text(json.dumps(content, indent=1), encoding='utf-8', newline='\n')
