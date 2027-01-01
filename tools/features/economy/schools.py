"""Builds the skill school files from `magic.py` and the spell dumps."""

import json
from pathlib import Path

from packwright.integrations.mushoku_tensei import ladder
from packwright.integrations.mushoku_tensei.native_rules import NATIVE_RANKS
from packwright.integrations.mushoku_tensei.rank_price import RankPrice
from packwright.integrations.mushoku_tensei.spell_school_builder import SpellSchoolBuilder

from tools.core.constants.paths import DATA
from tools.features.economy.magic import REMOVED_SCHOOLS, SCHOOLS, UNSOLD, rank_prices


def schools(data: Path = DATA) -> dict[str, object]:
    """Each school file by name: the nine of magic, and the removal of the mod's schools the pack drops."""
    spells = json.loads((data / 'spells.json').read_text(encoding='utf-8'))
    names = json.loads((data / 'spell_names.json').read_text(encoding='utf-8'))
    prices = [RankPrice(rank, study, spell) for rank, (study, spell) in rank_prices().items()]
    builder = SpellSchoolBuilder(
        [spell for spell in spells if not UNSOLD.match(spell['id'])],
        names,
        ladder.build_ranks(NATIVE_RANKS, prices),
        {school: name for school, name, _, _ in SCHOOLS},
    )
    files: dict[str, object] = {
        school + '.json': builder.school(school, icon, color, order)
        for order, (school, _, icon, color) in enumerate(SCHOOLS, start=1)
    }
    return files | {school + '.json': {'remove': True} for school in REMOVED_SCHOOLS}
