"""Generates the FTB Quests quest book and the Equivalent Access configuration for Mineshoku: Equivalent Reincarnation.

Usage (from anywhere): python -m tools.features.progression.build
Reads  : tools/features/progression/chapters (the quests), tools/features/economy/data.py (the numbers), data (what exists in the game)
Writes : pack/overrides/config/ftbquests/quests/**, pack/overrides/config/equivalent_access/*.json, parchment art in kubejs/assets
Exit code 1 if any reference does not exist in the game.
"""

import sys
from pathlib import Path

from tools.core.constants.paths import DATA, EA_CONFIG_DIR, QUEST_ART_DIR, QUEST_DIR
from tools.features.economy.emc_values import EmcValues
from tools.features.progression import art, configs
from tools.features.progression.chapters import ALL as CHAPTERS
from tools.features.progression.registry import load_registry, load_spell_ids
from tools.features.progression.reward_policy import RewardPolicy, read_ratchet
from tools.features.progression.validate import Problems, QuestValidator
from tools.integrations.ftbquests import snbt


def write_text(path: Path, text: str) -> None:
    """Write a generated file with fixed line endings."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding='utf-8', newline='\n')


def main() -> int:
    registry, problems = load_registry(), Problems()
    validator = QuestValidator(registry, problems, spells=load_spell_ids())

    art.clear_stale(QUEST_ART_DIR)
    configs.write_all(EA_CONFIG_DIR, CHAPTERS, registry, problems)

    chapter_dir = QUEST_DIR / 'chapters'
    for stale in chapter_dir.glob('*') if chapter_dir.is_dir() else []:
        stale.unlink()
    for index, chapter in enumerate(CHAPTERS):
        quests = chapter.quests()
        validator.check_chapter(chapter, quests)
        bounds = snbt.MapBounds.around(quests)
        art.paint(chapter.key, bounds.width, bounds.height, chapter.accent, QUEST_ART_DIR)
        write_text(chapter_dir / (chapter.key + '.snbt'), snbt.chapter_snbt(index, chapter, quests))
    write_text(QUEST_DIR / 'data.snbt', snbt.data_snbt())
    write_text(QUEST_DIR / 'chapter_groups.snbt', snbt.chapter_groups_snbt({c.group for c in CHAPTERS}))

    report = RewardPolicy(EmcValues.load()).check(CHAPTERS)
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
