"""The words of the title screen that state facts about the pack, made from the pack itself (PACK-005)."""

import json

from tools.core.constants.paths import DATA, ROOT
from tools.features.progression.chapters import ALL
from tools.features.progression.rules import GROUP_TITLES


def whats_new() -> str:
    """The title screen's news box, with the real numbers of chapters, quests and spells."""
    version = json.loads((ROOT / 'packwright.json').read_text(encoding='utf-8'))['version']
    spells = len(json.loads((DATA / 'spells.json').read_text(encoding='utf-8')))
    quests = sum(len(chapter.quests()) for chapter in ALL)
    return (
        f"**WHAT'S NEW - {version}**\n- {len(ALL)} chapters, {quests} quests\n- A tree of {spells} spells\n"
        '- An EMC economy\n- Wood and gold UI'
    )


def journey() -> str:
    """The panel that names the quest book's groups, in book order."""
    groups = dict.fromkeys(chapter.group for chapter in ALL)
    names = [GROUP_TITLES.get(group, 'Start Here') for group in groups]
    return '**YOUR JOURNEY**\n' + '\n'.join(f'{number}. {name}' for number, name in enumerate(names, 1))


def tip() -> str:
    """The title screen's tip box."""
    return '**TIP**\nBurn items in the Codex\nto learn them.'
