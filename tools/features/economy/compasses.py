"""Builds the compass list from `places.py` and the landmark files."""

import json
from pathlib import Path

from packwright.integrations.equivalent_access.compass_place import CompassPlace
from packwright.integrations.equivalent_access.places_file import SHOWN, places_file

from tools.core.constants.paths import PLACES
from tools.features.economy.places import LANDMARKS, MINESHOKU
from tools.features.economy.values import MOD


def landmark(place: str, places: Path = PLACES) -> CompassPlace:
    """A landmark's compass, found through Steadings and listed under Mineshoku."""
    price, danger, description = LANDMARKS[place]
    data = json.loads((places / place / 'landmark.json').read_text(encoding='utf-8'))
    # Faces tell places apart, so the story's own creatures come before villagers.
    entities = [slot['entity'] for slot in data['residents'].values()]
    residents = sorted(dict.fromkeys(entities), key=lambda entity: entity == 'minecraft:villager')
    return CompassPlace(
        id='%s:%s' % (MOD, place),
        price=price,
        name=data['name'],
        category='landmarks',
        description=description,
        danger=danger,
        command='steadings locate steadings:%s' % place,
        result='steadings:locate',
        residents=tuple(residents[:SHOWN]),
        loot=treasures(places / place / 'loot'),
    )


def treasures(folder: Path) -> tuple[str, ...]:
    """The items of a place's chests, its treasure first."""
    found: dict[str, None] = {}
    for table in sorted(folder.glob('*.json'), key=lambda file: (file.stem != 'treasure', file.stem)):
        for pool in json.loads(table.read_text(encoding='utf-8'))['pools']:
            found.update((entry['name'], None) for entry in pool['entries'] if 'name' in entry)
    # Mineshoku's items say more of a place than bread does.
    return tuple(sorted(found, key=lambda item: not item.startswith(MOD + ':'))[:SHOWN])


def mineshoku(place: str) -> CompassPlace:
    """One of Mineshoku's own places."""
    name, structures, price, category, danger, creatures, description = MINESHOKU[place]
    return CompassPlace(
        id='%s:%s' % (MOD, place),
        price=price,
        name=name,
        category=category,
        description=description,
        danger=danger,
        structures=tuple('%s:%s' % (MOD, structure) for structure in structures),
        residents=tuple('%s:%s' % (MOD, creature) for creature in creatures),
    )


# The pictures of the page's headings and of Mineshoku in the picker; the mod draws a map or a letter otherwise.
ICONS = {
    'categories': {
        'landmarks': MOD + ':crimson_katana',
        'dungeons': MOD + ':lesser_magic_stone',
        'lairs': MOD + ':red_dragon_heartstone',
        'ruins': 'minecraft:mossy_cobblestone',
    },
    'sources': {MOD: MOD + ':mana_crystal'},
}


def compasses() -> dict[str, object]:
    """The content of the pack's compass file."""
    places = tuple([landmark(place) for place in LANDMARKS] + [mineshoku(place) for place in MINESHOKU])
    return places_file(places) | {'icons': ICONS}
