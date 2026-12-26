"""Writes the Equivalent Access configuration (config/equivalent_access/*.json) from the economy data and the chapters' milestones."""

from collections.abc import Sequence
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from packwright.features.quests.model import Chapter
    from packwright.features.quests.validate import Problems
    from packwright.shared.registry import Registry
from packwright.features.quests import model as M
from packwright.integrations.equivalent_access import config_files
from packwright.integrations.equivalent_access.conditions import fact_ids
from packwright.integrations.ftbquests.commands import complete_quest
from packwright.integrations.ftbquests.ids import hid, quest_id
from packwright.integrations.mushoku_tensei.drops import CODE_DROP_ITEMS
from packwright.integrations.mushoku_tensei.native_rules import FactIds

from tools.features.economy.data import (
    BASE_EMC_PER_MINUTE,
    EMC_MILESTONES,
    GENERATORS,
    HIDDEN_CHAT,
    INCOME_INTERVAL_TICKS,
    KNOWLEDGE_SETS,
    LOCATOR_EMC_COST,
    LOCATOR_SEARCH_RADIUS_CHUNKS,
    SUMMON_CODE_DROP_KEEP,
    SUMMON_NO_LOOT,
    SUMMONABLE,
)


def _complete_quest_command(chapter_key: str, quest_key: str) -> str:
    """The command that marks one quest done for the player."""
    return complete_quest(quest_id(chapter_key, quest_key))


def task_code(
    chapters: Sequence[Chapter], chapter_key: str, quest_key: str, problems: Problems | None = None
) -> str | None:
    """The code FTB Quests gives the custom task of this quest (the one a milestone completes), or None when the quest has no such task."""
    for chapter in chapters:
        if chapter.key != chapter_key:
            continue
        for quest in chapter.quests():
            if quest.key == quest_key:
                for n, task in enumerate(quest.tasks):
                    if isinstance(task, M.Custom):
                        return hid('task:%s:%s:%d' % (chapter_key, quest_key, n))
    if problems is not None:
        problems.add('milestone for %s/%s: the quest has no custom task to show progress on' % (chapter_key, quest_key))
    return None


def build_milestones(chapters: Sequence[Chapter], problems: Problems) -> list[dict]:
    """Every milestone of the economy data and the chapters."""
    milestones = []
    for m in EMC_MILESTONES:
        if m.knowledge_set not in KNOWLEDGE_SETS:
            problems.add('milestone %s: unknown knowledge set %s' % (m.id, m.knowledge_set))
        milestones.append(
            config_files.stat_milestone(
                m.id,
                'emc',
                m.emc,
                m.message,
                task_code(chapters, m.chapter, m.quest, problems),
                [_complete_quest_command(m.chapter, m.quest)],
                knowledge=m.knowledge_set,
            )
        )
    for chapter in chapters:
        for mid, stat, value, quest_key, message in chapter.milestones():
            milestones.append(
                config_files.stat_milestone(
                    mid,
                    stat,
                    value,
                    message,
                    task_code(chapters, chapter.key, quest_key, problems),
                    [_complete_quest_command(chapter.key, quest_key)],
                )
            )
        for detection in chapter.detections():
            for n, conditions in enumerate(detection.alternatives):
                milestones.append(
                    config_files.fact_milestone(
                        '%s_%d' % (detection.id, n + 1) if len(detection.alternatives) > 1 else detection.id,
                        list(conditions),
                        task_code(chapters, chapter.key, detection.quest, problems),
                        [_complete_quest_command(chapter.key, detection.quest)],
                        detection.message,
                    )
                )
    return milestones


def milestone_facts(milestones: list[dict]) -> dict:
    """The `facts` block: the saved-data paths the milestones' conditions name."""
    return FactIds.declare(i for m in milestones for i in fact_ids(m.get('requires', ())))


def milestones_file(chapters: Sequence[Chapter], problems: Problems) -> dict:
    """The milestones, plus where to find each player value they look at."""
    milestones = build_milestones(chapters, problems)
    return config_files.milestones(milestone_facts(milestones), milestones)


def write_all(out_dir: Path, chapters: Sequence[Chapter], registry: Registry, problems: Problems) -> None:
    """Write the Equivalent Access configuration, adding a problem for each unknown id."""
    for name, items in KNOWLEDGE_SETS.items():
        for item in items:
            if not registry.has_item(item):
                problems.add('knowledge set %s: unknown item %s' % (name, item))
    for g in GENERATORS:
        if not registry.has_item(g.icon):
            problems.add('generator %s: unknown icon %s' % (g.id, g.icon))
    creatures = ['mushoku_tensei:' + e for e in SUMMONABLE]
    files = {
        'knowledge_sets.json': KNOWLEDGE_SETS,
        'generators.json': config_files.generators(GENERATORS),
        'milestones.json': milestones_file(chapters, problems),
        'summon.json': config_files.summon(creatures, SUMMON_NO_LOOT, list(CODE_DROP_ITEMS), SUMMON_CODE_DROP_KEEP),
        'locator.json': config_files.locator(LOCATOR_EMC_COST, LOCATOR_SEARCH_RADIUS_CHUNKS),
        'income.json': config_files.income(BASE_EMC_PER_MINUTE, INCOME_INTERVAL_TICKS),
        'chat_filters.json': config_files.chat_filters(list(HIDDEN_CHAT)),
    }
    config_files.write(out_dir, files)
