"""Generates the FTB Quests quest book and the Equivalent Access configuration for Mineshoku: Equivalent Reincarnation.

Usage (from anywhere): python -m tools.features.progression.build
Reads  : tools/features/progression/chapters (the quests), tools/features/economy/data.py (the numbers), data (what exists in the game)
Writes : pack/overrides/config/ftbquests/quests/**, pack/overrides/config/equivalent_access/*.json, parchment art in kubejs/assets
Exit code 1 if any reference does not exist in the game.
"""

import sys

from packwright.features.quests.builder import QuestBuilder
from packwright.features.quests.reward_policy import read_ratchet
from packwright.features.quests.validate import Problems
from packwright.integrations.ftbquests.writer import FtbQuestsWriter

from tools.core.constants.paths import DATA, EA_CONFIG_DIR, QUEST_ART_DIR, QUEST_DIR
from tools.features.progression import configs
from tools.features.progression.chapters import ALL as CHAPTERS
from tools.features.progression.registry import load_registry, load_spell_ids
from tools.features.progression.rules import GROUP_TITLES, reward_policy, validator


def main() -> int:
    """Writes the quest book and Equivalent Access configs into the pack.

    Returns 1 and lists the problems if any id or reward is wrong.
    """
    registry, problems = load_registry(), Problems()
    configs.write_all(EA_CONFIG_DIR, CHAPTERS, registry, problems)
    writer = FtbQuestsWriter(QUEST_DIR, QUEST_ART_DIR, GROUP_TITLES)
    QuestBuilder(validator(registry, problems, spells=load_spell_ids()), writer).build(CHAPTERS)

    report = reward_policy().check(CHAPTERS)
    ratchet = read_ratchet(DATA / 'reward_ratchet.txt')
    for finding in report.unexpected(ratchet):
        problems.add('reward policy: ' + finding.text)
    for key in report.stale(ratchet):
        problems.add('reward_ratchet.txt lists %r, which no longer happens: remove the line' % key)

    print('chapters', len(CHAPTERS), 'quests', sum(len(c.quests()) for c in CHAPTERS))
    print('reward policy: %d known errors (ratchet), %d warnings' % (len(report.errors), len(report.warnings)))
    for finding in report.warnings:
        print('WARN:', finding.text)
    print('validation:', 'FAILED' if problems else 'OK')
    for message in problems:
        print('PROBLEM:', message)
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
