"""Generates the FTB Quests quest book (SNBT) for Mineshoku: Equivalent Reincarnation.
Usage: python -I tools/quests/build.py   -> pack/overrides/config/ftbquests/quests/**
Every item id used by a task/reward is validated against tools/data/all_items.json (registered items).
Task kinds: ('item', id, count) detect-only (no consume) | ('check',) checkmark | ('dim', dimension_id)
Reward kinds: ('item', id, count) | ('emc', amount) -> EMC Voucher item | ('knowledge', set_id) -> Knowledge Scroll item | ('deed', generator_id) -> Generator Deed item. Task ('custom',) = completed only by an EMC milestone
"""
import json, hashlib, os, sys, re, zlib
sys.path.insert(0, 'tools')
from quests import model as QM
from quests.chapters import ALL as NEW_CHAPTERS

ITEMS = set(json.load(open('tools/data/all_items.json'))['items'])
OUT = 'pack/overrides/config/ftbquests/quests'
problems = []


def hid(s):
    """16-hex-digit object id. The top bit is cleared: FTB Quests parses ids typed in commands with signed Long.parseLong,
    so an id starting with 8..F is rejected and /ftbquests change_progress (used by our milestones) cannot find that quest."""
    v = int(hashlib.md5(('mineshoku:' + s).encode()).hexdigest()[:16], 16) & 0x7FFFFFFFFFFFFFFF
    return '%016X' % v


def q(s):
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'


OWN_ITEMS = {'equivalent_access:emc_voucher_' + t for t in ('bronze', 'silver', 'gold', 'platinum', 'diamond')} | {'equivalent_access:knowledge_scroll', 'equivalent_access:generator_deed', 'equivalent_access:summon_sigil', 'equivalent_access:surveyor_compass'}  # from our own mod (mods-src/equivalent_access)


def voucher_snbt(amount):
    return '{id: "equivalent_access:emc_voucher_%s", count: 1, components: {"equivalent_access:emc": %dL}}' % (QM.voucher_tier(amount), amount)


def scroll_snbt(set_id):
    return '{id: "equivalent_access:knowledge_scroll", count: 1, components: {"equivalent_access:set": %s}}' % q(set_id)


def deed_snbt(gen):
    return '{id: "equivalent_access:generator_deed", count: 1, components: {"equivalent_access:generator": %s}}' % q(gen)


def _ctx_placeholder():
    pass


def item_snbt(i, n=1):
    if i not in ITEMS and i not in OWN_ITEMS:
        problems.append('unknown item ' + i)
    return '{id: %s, count: %d}' % (q(i), n) if n != 1 else '{id: %s}' % q(i)


# Everything a player already owns at login (our kit + Mineshoku's own gifts). Item tasks for these must only count CRAFTED items,
# otherwise the quest would complete the moment the player logs in.
KIT_ITEMS = {'ftbquests:book', 'mushoku_tensei:journal', 'mushoku_tensei:bestiary'}

CHAPTERS = []
CTX = QM.Ctx(q, item_snbt)
GROUP_TITLES = {'emc': 'Equivalent Exchange', 'mineshoku': 'Mineshoku', 'industry': 'Industry', 'world': 'Home and World'}
GROUPS = {'': ('', '')}
GROUPS.update({k: (t, hid('group:' + k)) for k, t in GROUP_TITLES.items()})
CH_GROUP = {}


def chapter(key, title, icon, quests):
    CHAPTERS.append((key, title, icon, quests))


# quest tuple: (key, title, icon, x, y, deps, tasks, desc, rewards[, subtitle])
# ------------------------------------------------------------------ 1
# All chapters are classes in tools/quests/chapters/ (see ALL there). The tuple format below is still understood by the writer.


CH_STYLE = {
    'reincarnation': ('circle', (232, 192, 96)), 'comfortable_life': ('rsquare', (120, 170, 90)),
    'equivalent_exchange': ('hexagon', (92, 200, 232)), 'mechanical_revolution': ('gear', (196, 120, 70)),
    'digital_storage': ('square', (80, 190, 190)), 'industrial_revolution': ('octagon', (150, 160, 180)),
    'emc_empire': ('diamond', (92, 200, 232)), 'path_of_the_mage': ('circle', (138, 108, 216)),
    'path_of_the_swordsman': ('diamond', (190, 90, 80)), 'adventurer': ('rsquare', (150, 130, 80)),
    'transcendence': ('octagon', (240, 225, 170)),
}
BG_DIR = 'pack/overrides/kubejs/assets/kubejs/textures/gui/quests'


def make_parchment(key, w_units, h_units, accent):
    import random
    from PIL import Image, ImageDraw, ImageFilter
    random.seed(zlib.crc32(key.encode()) & 0xFFFF)   # str hash() differs per run; crc32 keeps the art reproducible
    px = 48
    W, H = int(w_units * px), int(h_units * px)
    img = Image.new('RGB', (W, H), (200, 176, 136))
    d = ImageDraw.Draw(img, 'RGBA')
    for _ in range(int(W * H / 9000)):                       # paper fibre blotches
        x, y, r = random.randrange(W), random.randrange(H), random.randint(14, 60)
        a = random.randint(6, 18)
        c = random.choice([(150, 112, 70), (222, 202, 160), (176, 140, 92)])
        d.ellipse([x - r, y - r, x + r, y + r], fill=c + (a,))
    img = img.filter(ImageFilter.GaussianBlur(5))
    d = ImageDraw.Draw(img, 'RGBA')
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([-W * 0.25, -H * 0.4, W * 0.5, H * 0.45], fill=accent + (46,))   # soft accent glow, top-left
    glow = glow.filter(ImageFilter.GaussianBlur(90))
    img = Image.alpha_composite(img.convert('RGBA'), glow).convert('RGB')
    vig = Image.new('L', (W, H), 0)
    vd = ImageDraw.Draw(vig)
    for i in range(60):                                         # edge vignette
        vd.rectangle([i, i, W - i - 1, H - i - 1], outline=int(150 * (1 - i / 60) ** 2))
    dark = Image.new('RGB', (W, H), (70, 44, 20))
    img = Image.composite(dark, img, vig.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(img, 'RGBA')
    d.rectangle([10, 10, W - 11, H - 11], outline=(104, 72, 40, 255), width=4)      # wood trim
    d.rectangle([18, 18, W - 19, H - 19], outline=(184, 136, 48, 220), width=2)     # gold inner line
    for cx, cy in [(10, 10), (W - 22, 10), (10, H - 22), (W - 22, H - 22)]:          # gold studs
        d.rectangle([cx, cy, cx + 11, cy + 11], fill=(184, 136, 48, 255), outline=(80, 48, 24, 255))
    os.makedirs(BG_DIR, exist_ok=True)
    img.save('%s/bg_%s.png' % (BG_DIR, key))


def write_chapter(idx, key, title, icon, quests):
    keys = {qq[0] for qq in quests}
    lines = []
    lines.append('{')
    lines.append('\tid: "%s"' % hid('chapter:' + key))
    lines.append('\tgroup: "%s"' % GROUPS[CH_GROUP.get(key, '')][1])
    lines.append('\torder_index: %d' % idx)
    lines.append('\tfilename: %s' % q(key))
    lines.append('\ttitle: %s' % q(title))
    lines.append('\ticon: %s' % item_snbt(icon))
    shape, accent = CH_STYLE[key]
    xs = [qq[3] for qq in quests]
    ys = [qq[4] for qq in quests]
    bw, bh = (max(xs) - min(xs)) + 7.0, (max(ys) - min(ys)) + 7.0
    bx, by = (min(xs) + max(xs)) / 2.0, (min(ys) + max(ys)) / 2.0   # FTB chapter images are positioned by their CENTRE
    make_parchment(key, bw, bh, accent)
    lines.append('\tdefault_quest_shape: %s' % q(shape))
    lines.append('\tdefault_hide_dependency_lines: false')
    lines.append('\timages: [{x: %.1fd, y: %.1fd, width: %.1fd, height: %.1fd, rotation: 0.0d, image: "kubejs:textures/gui/quests/bg_%s.png", order: -1}]' % (bx, by, bw, bh, key))
    lines.append('\tquests: [')
    for t in quests:
        k, title2, icon2, x, y, deps, tasks, desc, rewards = t[:9]
        sub = t[9] if len(t) > 9 else None
        for d in deps:
            if d not in keys:
                problems.append('%s: unknown dependency %s in %s' % (key, d, k))
        lines.append('\t\t{')
        lines.append('\t\t\ttitle: %s' % q(title2))
        if sub:
            lines.append('\t\t\tsubtitle: %s' % q(sub))
        lines.append('\t\t\ticon: %s' % item_snbt(icon2))
        lines.append('\t\t\tx: %.1fd' % x)
        lines.append('\t\t\ty: %.1fd' % y)
        if k == quests[0][0] or k == quests[-1][0]:
            lines.append('\t\t\tsize: 1.4d')
        lines.append('\t\t\tdescription: [' + ', '.join(q(dd) for dd in desc) + ']')
        lines.append('\t\t\tid: "%s"' % hid('quest:%s:%s' % (key, k)))
        if deps:
            lines.append('\t\t\tdependencies: [' + ', '.join('"%s"' % hid('quest:%s:%s' % (key, d)) for d in deps) + ']')
        lines.append('\t\t\ttasks: [')
        for n, tk in enumerate(tasks):
            tid = hid('task:%s:%s:%d' % (key, k, n))
            if isinstance(tk, QM.Task):
                lines.append('\t\t\t\t' + tk.snbt(tid, CTX))
            elif tk[0] == 'item':
                cnt = tk[2]
                craft = ', only_from_crafting: true' if tk[1] in KIT_ITEMS else ''
                lines.append('\t\t\t\t{id: "%s", type: "item", item: %s%s%s}' % (
                    tid, item_snbt(tk[1]), (', count: %dL' % cnt) if cnt > 1 else '', craft))
            elif tk[0] == 'custom':
                lines.append('\t\t\t\t{id: "%s", type: "custom"}' % tid)
            elif tk[0] == 'check':
                lines.append('\t\t\t\t{id: "%s", type: "checkmark"}' % tid)
            elif tk[0] == 'dim':
                lines.append('\t\t\t\t{id: "%s", type: "dimension", dimension: %s}' % (tid, q(tk[1])))
        lines.append('\t\t\t]')
        lines.append('\t\t\trewards: [')
        for n, r in enumerate(rewards):
            rid = hid('reward:%s:%s:%d' % (key, k, n))
            if isinstance(r, QM.Reward):
                lines.append('\t\t\t\t' + r.snbt(rid, CTX))
            elif r[0] == 'item':
                lines.append('\t\t\t\t{id: "%s", type: "item", item: %s}' % (rid, item_snbt(r[1], r[2])))
            elif r[0] == 'deed':
                lines.append('\t\t\t\t{id: "%s", type: "item", item: %s}' % (rid, deed_snbt(r[1])))
            elif r[0] == 'knowledge':
                lines.append('\t\t\t\t{id: "%s", type: "item", item: %s}' % (rid, scroll_snbt(r[1])))
            else:
                lines.append('\t\t\t\t{id: "%s", type: "item", item: %s}' % (rid, voucher_snbt(r[1])))
        lines.append('\t\t\t]')
        lines.append('\t\t}')
    lines.append('\t]')
    lines.append('}')
    return '\n'.join(lines) + '\n'


def check_kit_overlap():
    bad = []
    for key, title, icon, quests in CHAPTERS:
        for t in quests:
            for tk in t[6]:
                if isinstance(tk, tuple) and tk[0] == 'item' and tk[1] in KIT_ITEMS:
                    pass  # allowed: serialised with only_from_crafting
    # verify the written files really contain the flag for every kit item task
    for key, *_ in CHAPTERS:
        txt = open('%s/chapters/%s.snbt' % (OUT, key), encoding='utf-8').read()
        in_tasks = False
        for line in txt.splitlines():
            st = line.strip()
            if st.startswith('tasks: ['):
                in_tasks = True
            elif st.startswith('rewards: ['):
                in_tasks = False
            if in_tasks and 'type: "item"' in line and any('"%s"' % i in line for i in KIT_ITEMS) and 'only_from_crafting: true' not in line:
                bad.append(key + ': ' + line.strip()[:90])
    return bad


# EMC milestones: (id, emc threshold, knowledge set, chapter key, quest key, chat message)
MILESTONES = [
    ('pocket_change', 2500, 'tier_iron', 'equivalent_exchange', 'wealth1', 'Your soul remembers how to work iron, copper and coal.'),
    ('modest_savings', 25000, 'tier_gold', 'equivalent_exchange', 'wealth2', 'You remember gold, redstone, lapis and quartz.'),
    ('small_fortune', 250000, 'tier_gems', 'equivalent_exchange', 'wealth3', 'You now know gems and precious metals. Saving up for them is another matter.'),
]

KNOWLEDGE_SETS = {
    'starter': ['minecraft:cobblestone', 'minecraft:dirt', 'minecraft:sand', 'minecraft:gravel', 'minecraft:oak_log',
                'minecraft:oak_planks', 'minecraft:stick', 'minecraft:torch'],
    'tier_iron': ['minecraft:coal', 'minecraft:charcoal', 'minecraft:iron_ingot', 'minecraft:copper_ingot'],
    'tier_gold': ['minecraft:gold_ingot', 'minecraft:redstone', 'minecraft:lapis_lazuli', 'minecraft:quartz'],
    'tier_gems': ['minecraft:diamond', 'minecraft:emerald', 'minecraft:netherite_scrap'],
}


# Creatures a Summoning Sigil may call (fightable monsters and dragons; NOT the story characters Orsted/Ghislaine/Kishirika)
SUMMONABLE = ['goblin', 'behemoth', 'fenris_wolf', 'elder_treant', 'blue_dragon', 'red_dragon', 'earth_dragon', 'snow_dragon', 'snow_drake', 'wyvern',
              'executioner', 'gigantic_jaw', 'twin_death_scorpion', 'terminate_boar', 'succubus', 'almond_anaconda', 'giant_tortoise',
              'luster_grizzly', 'acid_wolf', 'assault_dog', 'pax_coyote', 'wing_goat']
LOCATOR_EMC_COST = 500

# Virtual generators for the Ledger: (id, name, icon, base cost, EMC per minute each, cost growth per owned). First draft; retune after play.
GENERATORS = [
    ('workshop', "Apprentice's Workshop", 'minecraft:crafting_table', 500, 20, 1.25),
    ('farmstead', 'Farmstead', 'minecraft:wheat', 8_000, 120, 1.25),
    ('smithy', 'Smithy', 'minecraft:anvil', 120_000, 1_000, 1.25),
    ('tower', "Alchemist's Tower", 'minecraft:brewing_stand', 2_000_000, 9_000, 1.25),
    ('spring', 'Mana Spring', 'mushoku_tensei:high_magic_stone', 30_000_000, 80_000, 1.25),
    ('hall', 'Guild Hall', 'minecraft:emerald', 500_000_000, 700_000, 1.25),
    ('vault', 'Labyrinth Vault', 'mushoku_tensei:labyrinth_core', 8_000_000_000, 6_000_000, 1.25),
]


def validate_tasks():
    structs = set(open('tools/data/structure_ids.txt').read().split())
    ents = set(open('tools/data/entity_ids.txt').read().split())
    dims = {'minecraft:overworld', 'minecraft:the_nether', 'minecraft:the_end'}
    for key, title, icon, quests in CHAPTERS:
        for row in quests:
            for t in row[6]:
                if isinstance(t, QM.Kill) and t.entity not in ents:
                    problems.append('%s/%s: unknown entity %s' % (key, row[0], t.entity))
                if isinstance(t, QM.Structure) and t.structure not in structs:
                    problems.append('%s/%s: unknown structure %s' % (key, row[0], t.structure))
                if isinstance(t, QM.Dimension) and t.dimension not in dims:
                    problems.append('%s/%s: unknown dimension %s' % (key, row[0], t.dimension))


def validate_rewards():
    """Catch reward targets that would not work in game: sigil entity not whitelisted, compass structure unknown."""
    known = set(open('tools/data/structure_ids.txt').read().split())
    for key, title, icon, quests in CHAPTERS:
        for row in quests:
            for r in row[8]:
                if isinstance(r, QM.Sigil) and r.entity.split(':')[1] not in SUMMONABLE:
                    problems.append('%s/%s: sigil %s is not in SUMMONABLE' % (key, row[0], r.entity))
                if isinstance(r, QM.Deed) and r.generator not in {g[0] for g in GENERATORS}:
                    problems.append('%s/%s: deed for unknown generator %s' % (key, row[0], r.generator))
                if isinstance(r, QM.Compass) and not r.target.startswith('#') and r.target not in known:
                    problems.append('%s/%s: compass target %s is not a known structure' % (key, row[0], r.target))


def write_equivalent_access_config():
    import json
    d = 'pack/overrides/config/equivalent_access'
    os.makedirs(d, exist_ok=True)
    for sets in KNOWLEDGE_SETS.values():
        for i in sets:
            if i not in ITEMS:
                problems.append('unknown item in knowledge set ' + i)
    json.dump(KNOWLEDGE_SETS, open(d + '/knowledge_sets.json', 'w', encoding='utf-8', newline='\n'), indent=2)
    ms = []
    for mid, emc, kset, ch, qk, msg in MILESTONES:
        if kset not in KNOWLEDGE_SETS:
            problems.append('milestone %s: unknown set %s' % (mid, kset))
        ms.append({'id': mid, 'stat': 'emc', 'emc': emc, 'knowledge': kset, 'message': msg,
                   'commands': ['ftbquests change_progress %%player%% complete %s' % hid('quest:%s:%s' % (ch, qk))]})
    for c in NEW_CHAPTERS:
        for mid, stat, value, qk, msg in c.milestones():
            ms.append({'id': mid, 'stat': stat, 'emc': value, 'message': msg,
                       'commands': ['ftbquests change_progress %%player%% complete %s' % hid('quest:%s:%s' % (c.key, qk))]})
    for g in GENERATORS:
        if g[2] not in ITEMS:
            problems.append('generator %s: unknown icon %s' % (g[0], g[2]))
    json.dump({'generators': [{'id': g[0], 'name': g[1], 'icon': g[2], 'baseCost': g[3], 'incomePerMinute': g[4], 'costGrowth': g[5]} for g in GENERATORS]},
              open(d + '/generators.json', 'w', encoding='utf-8', newline='\n'), indent=2)
    json.dump({'milestones': ms}, open(d + '/milestones.json', 'w', encoding='utf-8', newline='\n'), indent=2)
    json.dump({'allowed': ['mushoku_tensei:' + e for e in SUMMONABLE]}, open(d + '/summon.json', 'w', encoding='utf-8', newline='\n'), indent=2)
    json.dump({'emcCost': LOCATOR_EMC_COST, 'searchRadiusChunks': 100}, open(d + '/locator.json', 'w', encoding='utf-8', newline='\n'), indent=2)
    json.dump({'baseEmcPerMinute': 10, 'intervalTicks': 10}, open(d + '/income.json', 'w', encoding='utf-8', newline='\n'), indent=2)


def main():
    for stale in [f for f in os.listdir(BG_DIR) if f.startswith('bg_') and f.endswith('.png')] if os.path.isdir(BG_DIR) else []:
        os.remove(os.path.join(BG_DIR, stale))   # parchment art is regenerated per chapter below
    write_equivalent_access_config()
    for c in reversed(NEW_CHAPTERS):
        CH_STYLE[c.key] = (c.shape, c.accent)
        CH_GROUP[c.key] = c.group
        CHAPTERS.insert(0, (c.key, c.title, c.icon, c.rows()))
    os.makedirs(OUT + '/chapters', exist_ok=True)
    for f in os.listdir(OUT + '/chapters'):
        os.remove(OUT + '/chapters/' + f)
    for idx, (key, title, icon, quests) in enumerate(CHAPTERS):
        open('%s/chapters/%s.snbt' % (OUT, key), 'w', encoding='utf-8', newline='\n').write(write_chapter(idx, key, title, icon, quests))
    open(OUT + '/data.snbt', 'w', newline='\n').write('{\n\tversion: 13\n}\n')
    gl = ['\t\t{id: "%s", title: %s}' % (gid, q(title)) for k in GROUP_TITLES if k in set(CH_GROUP.values()) for title, gid in [GROUPS[k]]]
    open(OUT + '/chapter_groups.snbt', 'w', newline='\n').write('{\n\tchapter_groups: [\n' + '\n'.join(gl) + '\n\t]\n}\n')
    validate_rewards()
    validate_tasks()
    n = sum(len(c[3]) for c in CHAPTERS)
    print('chapters', len(CHAPTERS), 'quests', n)
    for b in check_kit_overlap():
        problems.append('kit overlap -> ' + b)
    print('kit-overlap check:', 'OK' if not any(x.startswith('kit overlap') for x in problems) else 'FAILED')
    for p in sorted(set(problems)):
        print('PROBLEM:', p)
    return 1 if problems else 0


sys.exit(main())
