"""Writes the Equivalent Access configuration (config/equivalent_access/*.json) from the economy data and the chapters' milestones."""
import json

from economy.data import (BASE_EMC_PER_MINUTE, EMC_MILESTONES, GENERATORS, HIDDEN_CHAT, INCOME_INTERVAL_TICKS, KNOWLEDGE_SETS,
                          LOCATOR_EMC_COST, LOCATOR_SEARCH_RADIUS_CHUNKS, MAGIC_STONES, SUMMON_NO_LOOT, SUMMONABLE, TRAINING_CATEGORIES,
                          WEAK_STONE_KEEP)
from mineshoku.conditions import fact_ids
from mineshoku.native_rules import FactIds
from quests.ids import quest_id


def _complete_quest_command(chapter_key, quest_key):
    return 'ftbquests change_progress %%player%% complete %s' % quest_id(chapter_key, quest_key)


def build_milestones(chapters, problems):
    milestones = []
    for m in EMC_MILESTONES:
        if m.knowledge_set not in KNOWLEDGE_SETS:
            problems.add('milestone %s: unknown knowledge set %s' % (m.id, m.knowledge_set))
        milestones.append({'id': m.id, 'stat': 'emc', 'emc': m.emc, 'knowledge': m.knowledge_set, 'message': m.message,
                           'commands': [_complete_quest_command(m.chapter, m.quest)]})
    for chapter in chapters:
        for mid, stat, value, quest_key, message in chapter.milestones():
            milestones.append({'id': mid, 'stat': stat, 'emc': value, 'message': message,
                               'commands': [_complete_quest_command(chapter.key, quest_key)]})
        for detection in chapter.detections():
            for n, conditions in enumerate(detection.alternatives):
                milestone = {'id': '%s_%d' % (detection.id, n + 1) if len(detection.alternatives) > 1 else detection.id,
                             'requires': list(conditions), 'commands': [_complete_quest_command(chapter.key, detection.quest)]}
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


def weak_creatures():
    """The creatures of the first training tab: a sigil's summon of one drops magic stones far less often."""
    return [c for tab, _, _, creatures in TRAINING_CATEGORIES if tab == 'beasts' for c in creatures]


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
        'summon.json': {'allowed': ['mushoku_tensei:' + e for e in SUMMONABLE], 'noLoot': SUMMON_NO_LOOT,
                        'lootCuts': [{'entities': ['mushoku_tensei:' + c for c in weak_creatures()], 'items': list(MAGIC_STONES), 'keep': WEAK_STONE_KEEP}]},
        'locator.json': {'emcCost': LOCATOR_EMC_COST, 'searchRadiusChunks': LOCATOR_SEARCH_RADIUS_CHUNKS},
        'income.json': {'baseEmcPerMinute': BASE_EMC_PER_MINUTE, 'intervalTicks': INCOME_INTERVAL_TICKS},
        'chat_filters.json': {'hide': list(HIDDEN_CHAT)},
    }
    for name, content in files.items():
        with open(out_dir / name, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(content, f, indent=2)
