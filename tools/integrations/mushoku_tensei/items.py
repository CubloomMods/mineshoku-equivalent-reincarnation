"""Mineshoku's book items, as shop icons."""


def spell_tome(spell):
    return {'id': 'mushoku_tensei:spell_tome', 'count': 1, 'components': {'mushoku_tensei:spell': spell}}


def treatise(school, tier):
    return {
        'id': 'mushoku_tensei:treatise',
        'count': 1,
        'components': {'mushoku_tensei:school': school, 'mushoku_tensei:tier': tier},
    }
