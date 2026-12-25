"""Turns chapters into FTB Quests SNBT text. Pure formatting: no validation, no file access."""

from dataclasses import dataclass

from tools.features.progression.model import Ctx, Custom
from tools.shared.ids import hid, quest_id


def q(text):
    return '"' + text.replace('\\', '\\\\').replace('"', '\\"') + '"'


def item_snbt(item_id, count=1):
    return '{id: %s, count: %d}' % (q(item_id), count) if count != 1 else '{id: %s}' % q(item_id)


CTX = Ctx(q, item_snbt)

# Quest-book sidebar groups: key -> title. Chapters name their group by key; '' is the ungrouped top of the list.
GROUP_TITLES = {'emc': 'Equivalent Exchange', 'mineshoku': 'Mineshoku', 'world': 'Home and World'}
BACKGROUND_PADDING = 7.0  # grid units of parchment around the outermost quests
FEATURED_QUEST_SIZE = 1.4  # first and last quest of a chapter are drawn larger


def group_id(group_key):
    return hid('group:' + group_key) if group_key else ''


@dataclass(frozen=True)
class MapBounds:
    """Size and centre (FTB images are positioned by their centre) of a chapter's parchment, in grid units."""

    cx: float
    cy: float
    width: float
    height: float

    @classmethod
    def around(cls, quests):
        xs, ys = [quest.x for quest in quests], [quest.y for quest in quests]
        return cls(
            (min(xs) + max(xs)) / 2.0,
            (min(ys) + max(ys)) / 2.0,
            (max(xs) - min(xs)) + BACKGROUND_PADDING,
            (max(ys) - min(ys)) + BACKGROUND_PADDING,
        )


def chapter_groups_snbt(used_group_keys):
    entries = [
        '\t\t{id: "%s", title: %s}' % (group_id(key), q(title))
        for key, title in GROUP_TITLES.items()
        if key in used_group_keys
    ]
    return '{\n\tchapter_groups: [\n' + '\n'.join(entries) + '\n\t]\n}\n'


def data_snbt():
    return '{\n\tversion: 13\n}\n'


def chapter_snbt(index, chapter, quests):
    key = chapter.key
    bounds = MapBounds.around(quests)
    lines = [
        '{',
        '\tid: "%s"' % hid('chapter:' + key),
        '\tgroup: "%s"' % group_id(chapter.group),
        '\torder_index: %d' % index,
        '\tfilename: %s' % q(key),
        '\ttitle: %s' % q(chapter.title),
        '\ticon: %s' % item_snbt(chapter.icon),
        '\tdefault_quest_shape: %s' % q(chapter.shape),
        '\tdefault_hide_dependency_lines: false',
        '\timages: [{x: %.1fd, y: %.1fd, width: %.1fd, height: %.1fd, rotation: 0.0d, image: "kubejs:textures/gui/quests/bg_%s.png", order: -1}]'
        % (bounds.cx, bounds.cy, bounds.width, bounds.height, key),
        '\tquests: [',
    ]
    for quest in quests:
        lines += _quest_lines(key, quest, is_featured=quest is quests[0] or quest is quests[-1])
    lines += ['\t]', '}']
    return '\n'.join(lines) + '\n'


def _quest_lines(chapter_key, quest, is_featured):
    lines = ['\t\t{', '\t\t\ttitle: %s' % q(quest.title)]
    if quest.subtitle:
        lines.append('\t\t\tsubtitle: %s' % q(quest.subtitle))
    lines += ['\t\t\ticon: %s' % item_snbt(quest.icon), '\t\t\tx: %.1fd' % quest.x, '\t\t\ty: %.1fd' % quest.y]
    if is_featured:
        lines.append('\t\t\tsize: %sd' % FEATURED_QUEST_SIZE)
    lines.append('\t\t\tdescription: [' + ', '.join(q(text) for text in quest.desc) + ']')
    lines.append('\t\t\tid: "%s"' % quest_id(chapter_key, quest.key))
    if quest.deps:
        lines.append(
            '\t\t\tdependencies: [' + ', '.join('"%s"' % quest_id(chapter_key, dep) for dep in quest.deps) + ']'
        )
    lines.append('\t\t\ttasks: [')
    for n, task in enumerate(quest.tasks):
        task = task.for_quest(quest) if isinstance(task, Custom) else task
        lines.append('\t\t\t\t' + task.snbt(hid('task:%s:%s:%d' % (chapter_key, quest.key, n)), CTX))
    lines += ['\t\t\t]', '\t\t\trewards: [']
    for n, reward in enumerate(quest.rewards):
        lines.append('\t\t\t\t' + reward.snbt(hid('reward:%s:%s:%d' % (chapter_key, quest.key, n)), CTX))
    lines += ['\t\t\t]', '\t\t}']
    return lines
