"""Builds the skill school files from `magic.py` and the spell dumps."""

import json
from pathlib import Path

from packwright.integrations.mushoku_tensei import ladder
from packwright.integrations.mushoku_tensei.native_rules import NATIVE_RANKS
from packwright.integrations.mushoku_tensei.rank_price import RankPrice
from packwright.integrations.mushoku_tensei.spell_school_builder import SpellSchoolBuilder

from tools.core.constants.paths import DATA
from tools.features.economy import skill_icons
from tools.features.economy.magic import REMOVED_SCHOOLS, SCHOOLS, UNSOLD, rank_prices

# The mod's page shows a requirement's words whether the player meets it or not.
ORIGIN_LABEL = 'Can use magic'


def pictures(data: Path = DATA) -> list[str]:
    """The mod's picture of every school and of every spell the schools teach."""
    spells = json.loads((data / 'spells.json').read_text(encoding='utf-8'))
    schools_art = [skill_icons.art(skill_icons.SCHOOL_ART, school) for school, _, _ in SCHOOLS]
    return schools_art + [
        skill_icons.art(skill_icons.SPELL_ART, spell['id'].split(':')[1])
        for spell in spells
        if not UNSOLD.match(spell['id'])
    ]


def schools(data: Path = DATA) -> dict[str, object]:
    """Each school file by name: the nine of magic, and the removal of the mod's schools the pack drops."""
    spells = json.loads((data / 'spells.json').read_text(encoding='utf-8'))
    names = json.loads((data / 'spell_names.json').read_text(encoding='utf-8'))
    prices = [RankPrice(rank, study, spell) for rank, (study, spell) in rank_prices().items()]
    builder = SpellSchoolBuilder(
        [spell for spell in spells if not UNSOLD.match(spell['id'])],
        names,
        ladder.build_ranks(NATIVE_RANKS, prices),
        {school: name for school, name, _ in SCHOOLS},
    )
    numbers = skill_icons.numbers(pictures(data))
    files: dict[str, object] = {}
    for order, (school, _, color) in enumerate(SCHOOLS, start=1):
        content = builder.school(school, skill_icons.BOOK_ITEM, color, order)
        content['icon'] = skill_icons.stack(numbers[skill_icons.art(skill_icons.SCHOOL_ART, school)])
        _spell_icons(content, numbers)
        _origin_gate(content)
        files[school + '.json'] = content
    return files | {school + '.json': {'remove': True} for school in REMOVED_SCHOOLS}


def _origin_gate(content: dict[str, object]) -> None:
    """Keeps the origin line on the first rank's seal alone: everything else in the school lies behind it."""
    ranks = content['ranks']
    assert isinstance(ranks, list)
    for number, rank in enumerate(ranks):
        seal = [rank['seal']] if 'seal' in rank else []
        for entry in [*rank['skills'], *seal]:
            lines = entry.pop('requires', [])
            if number or entry not in seal:
                lines = [line for line in lines if line.get('fact') != 'origin']
            if lines:
                entry['requires'] = [
                    line | {'label': ORIGIN_LABEL} if line.get('fact') == 'origin' else line for line in lines
                ]


def _spell_icons(content: dict[str, object], numbers: dict[str, int]) -> None:
    """Shows each spell by its own picture instead of its tome."""
    ranks = content['ranks']
    assert isinstance(ranks, list)
    for rank in ranks:
        for skill in rank['skills']:
            spell = skill['verify'][0]['of'][0].split(':')[1]
            skill['icon'] = skill_icons.stack(numbers[skill_icons.art(skill_icons.SPELL_ART, spell)])
