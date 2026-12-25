"""Equivalent Access's items: the id and data component of each one the pack hands out or sells."""

VOUCHER_TIERS = ((1_000, 'bronze'), (10_000, 'silver'), (100_000, 'gold'), (1_000_000, 'platinum'))


def voucher_tier(emc):
    """Tier (look and name) of an EMC voucher by amount: <1k bronze, <10k silver, <100k gold, <1M platinum, else diamond."""
    return next((name for limit, name in VOUCHER_TIERS if emc < limit), 'diamond')


def voucher(emc):
    return 'equivalent_access:emc_voucher_' + voucher_tier(emc), 'equivalent_access:emc', emc


def knowledge_scroll(knowledge_set):
    return 'equivalent_access:knowledge_scroll', 'equivalent_access:set', knowledge_set


def generator_deed(generator):
    return 'equivalent_access:generator_deed', 'equivalent_access:generator', generator


def surveyor_compass(target):
    return 'equivalent_access:surveyor_compass', 'equivalent_access:locate', target


def summon_sigil(entity):
    return 'equivalent_access:summon_sigil', 'equivalent_access:summon', entity


def shop_stack(item):
    """One of the items above, as the stack of a shop row."""
    item_id, component, value = item
    return {'id': item_id, 'count': 1, 'components': {component: value}}
