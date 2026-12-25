"""Requirement dictionaries in Equivalent Access's form, used by shop rows and milestones (see its PACK_MAKERS)."""


def _labelled(condition, label, short):
    if label is not None:
        condition['label'] = label
    if short is not None:
        condition['short'] = short
    return condition


def at_least(fact, minimum, label=None, short=None):
    return _labelled({'fact': fact, 'min': minimum}, label, short)


def below(fact, limit, label=None, short=None):
    return _labelled({'fact': fact, 'below': limit}, label, short)


def lacks(fact, value, label):
    return {'lacks': fact, 'value': value, 'label': label}


def knows(fact, of, count=1):
    return {'known': fact, 'count': count, 'of': of}


def fact_ids(conditions):
    """Every fact id the conditions read."""
    return {c.get('fact') or c.get('known') or c.get('lacks') for c in conditions}
