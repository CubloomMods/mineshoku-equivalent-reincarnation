"""Quest model. Tasks and rewards know how to serialise themselves to FTB Quests SNBT.

A Chapter subclass declares its identity (key/title/icon/style/group) and builds its quests in `quests()`.
tools/integrations/ftbquests/snbt.py turns chapters into text and build.py writes the files; nothing here touches the filesystem.
"""

from dataclasses import dataclass, field


class Ctx:
    """Helpers injected by the writer so model classes stay free of file/ID concerns."""

    def __init__(self, q, item_snbt):
        self.q, self.item_snbt = q, item_snbt


# ---------------------------------------------------------------- tasks
class Task:
    def snbt(self, tid: str, ctx: Ctx) -> str:
        raise NotImplementedError


class Check(Task):
    def snbt(self, tid, ctx):
        return '{id: "%s", type: "checkmark"}' % tid


@dataclass
class Custom(Task):
    """Completed only by code or command (e.g. an EMC milestone); the player cannot tick it.

    FTB Quests shows a bare colour wheel called "Custom" for such a task, so it carries what the player should read instead: `goal` (the
    task's title; the quest's own title when empty) and `icon` (the quest's icon when empty). The writer fills both in from the quest."""

    goal: str = ''
    icon: str = ''

    def snbt(self, tid, ctx):
        title = ', title: %s' % ctx.q(self.goal) if self.goal else ''
        icon = ', icon: %s' % ctx.item_snbt(self.icon) if self.icon else ''
        return '{id: "%s", type: "custom"%s%s}' % (tid, title, icon)

    def for_quest(self, quest):
        return Custom(self.goal or quest.title, self.icon or quest.icon)


@dataclass
class Advancement(Task):
    advancement: str

    def snbt(self, tid, ctx):
        return '{id: "%s", type: "advancement", advancement: %s, criterion: ""}' % (tid, ctx.q(self.advancement))


@dataclass
class Kill(Task):
    entity: str
    count: int = 1

    def snbt(self, tid, ctx):
        return '{id: "%s", type: "kill", entity: %s, value: %dL}' % (tid, ctx.q(self.entity), self.count)


@dataclass
class Structure(Task):
    structure: str

    def snbt(self, tid, ctx):
        return '{id: "%s", type: "structure", structure: %s}' % (tid, ctx.q(self.structure))


@dataclass
class Biome(Task):
    biome: str

    def snbt(self, tid, ctx):
        return '{id: "%s", type: "biome", biome: %s}' % (tid, ctx.q(self.biome))


@dataclass
class Item(Task):
    """Have the item in your inventory. crafted=True counts only items you crafted yourself (no looting shortcuts)."""

    item: str
    count: int = 1
    crafted: bool = False

    def snbt(self, tid, ctx):
        return '{id: "%s", type: "item", item: %s%s%s}' % (
            tid,
            ctx.item_snbt(self.item),
            (', count: %dL' % self.count) if self.count > 1 else '',
            ', only_from_crafting: true' if self.crafted else '',
        )


@dataclass
class Interact(Task):
    """Right-click a block or an entity in the world (kind: 'block' or 'entity_type'). Proves the player used it, not just owned it.
    `hint` is appended to the quest description by Book.add; pass '' when the description already says what to do."""

    target: str
    kind: str = 'block'
    hint: str = 'Place it and right-click it to finish this quest.'

    def snbt(self, tid, ctx):
        return '{id: "%s", type: "interaction", interaction_type: "%s", to_interact: %s}' % (
            tid,
            self.kind,
            ctx.q(self.target),
        )


@dataclass
class Stat(Task):
    """Reach a vanilla custom statistic (e.g. minecraft:interact_with_furnace)."""

    stat: str
    value: int = 1
    hint: str = ''

    def snbt(self, tid, ctx):
        return '{id: "%s", type: "stat", stat: %s, value: %d}' % (tid, ctx.q(self.stat), self.value)


@dataclass
class Dimension(Task):
    dimension: str  # e.g. minecraft:the_nether

    def snbt(self, tid, ctx):
        return '{id: "%s", type: "dimension", dimension: %s}' % (tid, ctx.q(self.dimension))


# ---------------------------------------------------------------- rewards
class Reward:
    def snbt(self, rid: str, ctx: Ctx) -> str:
        raise NotImplementedError


def _stack(item_id, count=1, components=None):
    comp = (', components: {%s}' % ', '.join('"%s": %s' % kv for kv in components)) if components else ''
    return '{id: "%s", count: %d%s}' % (item_id, count, comp)


@dataclass
class Give(Reward):
    item: str
    count: int = 1

    def snbt(self, rid, ctx):
        return '{id: "%s", type: "item", item: %s}' % (rid, ctx.item_snbt(self.item, self.count))


def voucher_tier(emc: int) -> str:
    """Tier (look and name) of an EMC voucher by amount: <1k bronze, <10k silver, <100k gold, <1M platinum, else diamond."""
    return (
        'bronze'
        if emc < 1_000
        else 'silver'
        if emc < 10_000
        else 'gold'
        if emc < 100_000
        else 'platinum'
        if emc < 1_000_000
        else 'diamond'
    )


@dataclass
class GiveStack(Reward):
    """An item with data components, e.g. a spell tome for one specific spell."""

    item: str
    components: dict
    count: int = 1

    def snbt(self, rid, ctx):
        comps = [(k, ctx.q(v) if isinstance(v, str) else str(v)) for k, v in self.components.items()]
        return '{id: "%s", type: "item", item: %s}' % (rid, _stack(self.item, self.count, comps))


@dataclass
class Teach(Reward):
    """Teaches a Mineshoku spell directly (no tome item), through an FTB Quests command reward run as the player."""

    spell: str  # e.g. mushoku_tensei:water_ball
    title: str = ''

    def snbt(self, rid, ctx):
        command = '/execute as {p} run mushoku spell give %s' % self.spell
        title = ', title: %s' % ctx.q(self.title) if self.title else ''
        return (
            '{id: "%s", type: "command", command: %s, permission_level: 4%s, icon: {id: "mushoku_tensei:spell_tome"}}'
            % (rid, ctx.q(command), title)
        )


@dataclass
class Voucher(Reward):
    emc: int

    def snbt(self, rid, ctx):
        return '{id: "%s", type: "item", item: %s}' % (
            rid,
            _stack(
                'equivalent_access:emc_voucher_' + voucher_tier(self.emc),
                1,
                [('equivalent_access:emc', '%dL' % self.emc)],
            ),
        )


@dataclass
class Scroll(Reward):
    knowledge_set: str

    def snbt(self, rid, ctx):
        return '{id: "%s", type: "item", item: %s}' % (
            rid,
            _stack('equivalent_access:knowledge_scroll', 1, [('equivalent_access:set', ctx.q(self.knowledge_set))]),
        )


@dataclass
class Deed(Reward):
    generator: str  # id from config/equivalent_access/generators.json

    def snbt(self, rid, ctx):
        return '{id: "%s", type: "item", item: %s}' % (
            rid,
            _stack('equivalent_access:generator_deed', 1, [('equivalent_access:generator', ctx.q(self.generator))]),
        )


@dataclass
class Compass(Reward):
    target: str  # structure id or "#ns:tag"

    def snbt(self, rid, ctx):
        return '{id: "%s", type: "item", item: %s}' % (
            rid,
            _stack('equivalent_access:surveyor_compass', 1, [('equivalent_access:locate', ctx.q(self.target))]),
        )


@dataclass
class Sigil(Reward):
    entity: str  # must be on config/equivalent_access/summon.json

    def snbt(self, rid, ctx):
        return '{id: "%s", type: "item", item: %s}' % (
            rid,
            _stack('equivalent_access:summon_sigil', 1, [('equivalent_access:summon', ctx.q(self.entity))]),
        )


# ---------------------------------------------------------------- quests and chapters
@dataclass
class Quest:
    key: str
    title: str
    icon: str
    x: float
    y: float
    deps: list[str] = field(default_factory=list)
    tasks: list[Task] = field(default_factory=lambda: [Check()])
    desc: list[str] = field(default_factory=list)
    rewards: list[Reward] = field(default_factory=list)
    subtitle: str | None = None


@dataclass(frozen=True)
class Detection:
    """Completes the Custom-task quest `quest` by itself when one of the `alternatives` holds. Each alternative is a tuple of conditions in
    Equivalent Access's requirement form (mineshoku/conditions.py), so "in any school" is one alternative per school."""

    id: str
    quest: str
    alternatives: tuple
    message: str = ''


class Chapter:
    """Base class: subclasses set the class attributes and implement quests()."""

    key = ''
    title = ''
    icon = 'minecraft:book'
    shape = 'circle'
    accent = (232, 192, 96)
    group = ''  # group key; '' = default group

    def quests(self) -> list[Quest]:
        raise NotImplementedError

    def milestones(self):
        """Stat triggers that complete this chapter's Custom-task quests: (id, stat, value, quest_key, message)."""
        return []

    def detections(self):
        """Things in the player's saved data that complete this chapter's Custom-task quests: a list of Detection."""
        return []
