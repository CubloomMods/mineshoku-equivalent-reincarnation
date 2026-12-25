"""Writes the Equivalent Access configuration (config/equivalent_access/*.json) from the economy data and the chapters' milestones."""

import json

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
from tools.features.economy.drops import CODE_DROP_ITEMS
from tools.features.progression import model as M
from tools.integrations.mushoku_tensei.conditions import fact_ids
from tools.integrations.mushoku_tensei.native_rules import FactIds
from tools.shared.ids import hid, quest_id


def _complete_quest_command(chapter_key, quest_key):
    return 'ftbquests change_progress %%player%% complete %s' % quest_id(chapter_key, quest_key)


def task_code(chapters, chapter_key, quest_key, problems=None):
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


def build_milestones(chapters, problems):
    milestones = []
    for m in EMC_MILESTONES:
        if m.knowledge_set not in KNOWLEDGE_SETS:
            problems.add('milestone %s: unknown knowledge set %s' % (m.id, m.knowledge_set))
        milestones.append(
            {
                'id': m.id,
                'stat': 'emc',
                'emc': m.emc,
                'knowledge': m.knowledge_set,
                'message': m.message,
                'task': task_code(chapters, m.chapter, m.quest, problems),
                'commands': [_complete_quest_command(m.chapter, m.quest)],
            }
        )
    for chapter in chapters:
        for mid, stat, value, quest_key, message in chapter.milestones():
            milestones.append(
                {
                    'id': mid,
                    'stat': stat,
                    'emc': value,
                    'message': message,
                    'task': task_code(chapters, chapter.key, quest_key, problems),
                    'commands': [_complete_quest_command(chapter.key, quest_key)],
                }
            )
        for detection in chapter.detections():
            for n, conditions in enumerate(detection.alternatives):
                milestone = {
                    'id': '%s_%d' % (detection.id, n + 1) if len(detection.alternatives) > 1 else detection.id,
                    'requires': list(conditions),
                    'task': task_code(chapters, chapter.key, detection.quest, problems),
                    'commands': [_complete_quest_command(chapter.key, detection.quest)],
                }
                if detection.message:
                    milestone['message'] = detection.message
                milestones.append(milestone)
    return milestones


def milestone_facts(milestones):
    """The `facts` block: the saved-data paths the milestones' conditions name."""
    return FactIds.declare(i for m in milestones for i in fact_ids(m.get('requires', ())))


def milestones_file(chapters, problems):
    milestones = build_milestones(chapters, problems)
    return {'facts': milestone_facts(milestones), 'milestones': milestones}


def write_all(out_dir, chapters, registry, problems):
    out_dir.mkdir(parents=True, exist_ok=True)
    for name, items in KNOWLEDGE_SETS.items():
        for item in items:
            if not registry.has_item(item):
                problems.add('knowledge set %s: unknown item %s' % (name, item))
    for g in GENERATORS:
        if not registry.has_item(g.icon):
            problems.add('generator %s: unknown icon %s' % (g.id, g.icon))
    files = {
        'knowledge_sets.json': KNOWLEDGE_SETS,
        'generators.json': {'generators': [g.to_config() for g in GENERATORS]},
        'milestones.json': milestones_file(chapters, problems),
        'summon.json': {
            'allowed': ['mushoku_tensei:' + e for e in SUMMONABLE],
            'noLoot': SUMMON_NO_LOOT,
            'lootCuts': [
                {
                    'entities': ['mushoku_tensei:' + e for e in SUMMONABLE],
                    'items': list(CODE_DROP_ITEMS),
                    'keep': SUMMON_CODE_DROP_KEEP,
                }
            ],
        },
        'locator.json': {'emcCost': LOCATOR_EMC_COST, 'searchRadiusChunks': LOCATOR_SEARCH_RADIUS_CHUNKS},
        'income.json': {'baseEmcPerMinute': BASE_EMC_PER_MINUTE, 'intervalTicks': INCOME_INTERVAL_TICKS},
        'chat_filters.json': {'hide': list(HIDDEN_CHAT)},
    }
    for name, content in files.items():
        with open(out_dir / name, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(content, f, indent=2)
