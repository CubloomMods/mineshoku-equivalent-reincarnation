"""Rewards for the road travelled: a teacher's gifts for magic learned, and knowledge for coins saved.

The mod's own rewards stay. Knowledge sets teach vanilla goods only, never monster parts, so those are still hunted.
"""

import json
from pathlib import Path

from packwright.integrations.equivalent_access import conditions
from packwright.integrations.equivalent_access.reward import Reward
from packwright.integrations.equivalent_access.rewards_file import rewards_file
from packwright.integrations.mushoku_tensei.economy_content.magic_schools import taught
from packwright.integrations.mushoku_tensei.native_rules import FactIds
from packwright.integrations.mushoku_tensei.quest_content.story_book import StoryBook

from tools.core.constants.paths import DATA, ROOT

MOD = 'mushoku_tensei'
KNOWLEDGE_SETS = {
    'tier_gold': ['minecraft:gold_ingot', 'minecraft:redstone', 'minecraft:lapis_lazuli', 'minecraft:quartz'],
    'tier_gems': ['minecraft:diamond', 'minecraft:emerald', 'minecraft:netherite_scrap'],
}

# The first spell, then the first of a rank: the reward, its rank ('' is any), the item given and the words shown.
GIFTS = (
    ('first_spell', '', 'mage_staff', "Your first spell. A teacher's first gift: a staff."),
    ('saint_spell', 'saint', 'high_magic_stone', 'A Saint spell. A mana stone to match it.'),
    ('king_spell', 'king', 'sage_staff', 'A King spell. A staff worthy of it.'),
    ('god_spell', 'god', 'archmage_staff', 'A God spell. The staff of an archmage.'),
)


def gift(item: str) -> str:
    """The command that hands the player one of Mineshoku's items."""
    return f'give %player% {MOD}:{item}'


def rewards(data: Path = DATA) -> dict[str, object]:
    """The content of the pack's rewards file."""
    schools = json.loads((ROOT / 'content' / 'economy' / 'schools.json').read_text(encoding='utf-8'))
    spells = taught(schools, json.loads((data / 'spells.json').read_text(encoding='utf-8')))
    gifts = tuple(
        Reward(
            id,
            message,
            requires=[conditions.knows(FactIds.SPELLS, [s['id'] for s in spells if rank in ('', s['rank'])])],
            commands=[gift(item)],
        )
        for id, rank, item, message in GIFTS
    )
    saved = (
        Reward(
            'merchant', 'Fifty gold saved: the Codex now knows gold and its kin.', coins=500000, knowledge='tier_gold'
        ),
        Reward('noble', 'A fortune: the Codex now knows gems.', coins=5000000, knowledge='tier_gems'),
    )
    book = StoryBook.load(ROOT / 'content' / 'quests')
    facts = FactIds.declare([FactIds.SPELLS]) | book.watched_facts()
    content = rewards_file(gifts + saved + book.watched_rewards(), facts)
    # Packwright's writer has no `task` yet, the key that ties a reward to a quest's task.
    tasks = book.watched_tasks()
    entries = content['rewards']
    assert isinstance(entries, list)
    for entry in entries:
        if entry['id'] in tasks:
            entry['task'] = tasks[entry['id']]
    return content
