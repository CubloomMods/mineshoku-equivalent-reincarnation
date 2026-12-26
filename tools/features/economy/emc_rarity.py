"""Rarity table for drop-only / boss-only items (no crafting recipe).  Single source of truth: edit PRICES here.

Policy (docs/EMC_TABLE.md): items you can only get from drops, bosses or dungeons are priced by rarity band,
from hundreds of thousands (early) to tens of millions (end game). Anything CRAFTED from such an item is priced
at the sum of its rare ingredients plus a labour overhead, so players can never buy a crafted item cheaper than
the rare drops it needs."""

import glob
import json
import zipfile

from tools.core.constants.economy import OVERHEAD
from tools.features.economy.band import Band


def _jar() -> str:
    """The downloaded Mineshoku jar. Raises if it has not been fetched."""
    jars = glob.glob('cache/jars/*mineshoku*.jar')
    if not jars:
        raise SystemExit(
            'emc_rarity: the Mineshoku jar is not in cache/jars (recipes are read from it). Run `packwright fetch` first.'
        )
    return jars[0]


BANDS = [
    Band(
        'early',
        {  # first dungeons, common mobs: 100k - 500k
            'mushoku_tensei:lesser_magic_stone': 100_000,
            'mushoku_tensei:greater_magic_stone': 400_000,
            'mushoku_tensei:executioner_hood': 300_000,
            'mushoku_tensei:executioner_cuirass': 300_000,
            'mushoku_tensei:executioner_greaves': 300_000,
            'mushoku_tensei:executioner_boots': 300_000,
            # salvaged from automaton wrecks, or found in artificer and labyrinth chests
            'mushoku_tensei:ancient_fragment': 100_000,
            'mushoku_tensei:automaton_schematic': 150_000,
            **{'mushoku_tensei:ancient_automaton_' + p: 200_000 for p in ('arm', 'core', 'frame', 'head', 'leg')},
        },
    ),
    Band(
        'mid',
        {  # dragons and strong mobs: 0.5M - 3M
            'mushoku_tensei:mana_crystal': 1_000_000,
            'mushoku_tensei:high_magic_stone': 1_500_000,
            'mushoku_tensei:imbued_gem': 2_000_000,
            'mushoku_tensei:dragon_bone': 800_000,
            **{
                'mushoku_tensei:dragon_scale_' + c: 1_500_000
                for c in ('blue', 'earth', 'red', 'snow_dragon', 'snow_drake', 'wyvern')
            },
        },
    ),
    Band(
        'late',
        {  # bosses: 3M - 15M
            'mushoku_tensei:behemoth_core': 6_000_000,
            'mushoku_tensei:fenris_fang': 8_000_000,
            'mushoku_tensei:treant_heartwood': 8_000_000,
            'mushoku_tensei:blue_dragon_pearl': 10_000_000,
            'mushoku_tensei:red_dragon_heartstone': 12_000_000,
        },
    ),
    Band(
        'end',
        {  # labyrinth bosses / legendary: 15M - 50M
            'mushoku_tensei:labyrinth_circle': 30_000_000,
            'mushoku_tensei:labyrinth_core': 40_000_000,
        },
    ),
]


# Crafted from rare parts AND an ingredient that has no EMC (so ProjectE cannot derive it): manual price = sum of parts.
# archmage_staff = greater_magic_stone 400,000 + diamond_block 73,728 + gold_block 18,432 + echo_shard/amethyst/mage_staff ~ 8,000
MANUAL = {'mushoku_tensei:archmage_staff': 500_000}


def rare_prices() -> dict[str, int]:
    """The price set by hand for each item that only drops or is found."""
    out: dict[str, int] = {}
    for b in BANDS:
        out.update(b.items)
    return out


def _ingredients(recipe: dict) -> dict:
    """Return {item_id: count} for the ingredients of one recipe (shaped, shapeless, smithing, etc.)."""
    counts: dict = {}

    def add(i: object) -> None:
        """Counts one ingredient."""
        counts[i] = counts.get(i, 0) + 1

    def ing_item(x: object) -> str | None:
        """The item id of an ingredient, or None when it is a tag."""
        if isinstance(x, dict):
            return x.get('item') or x.get('id')
        return x if isinstance(x, str) else None

    if 'pattern' in recipe and 'key' in recipe:
        keymap = {k: ing_item(v) if not isinstance(v, list) else ing_item(v[0]) for k, v in recipe['key'].items()}
        for row in recipe['pattern']:
            for ch in row:
                if ch in keymap and keymap[ch]:
                    add(keymap[ch])
    for x in recipe.get('ingredients', []):
        i = ing_item(x if not isinstance(x, list) else x[0])
        if i:
            add(i)
    for k in ('base', 'addition', 'template', 'ingredient', 'input'):
        if k in recipe:
            i = ing_item(recipe[k])
            if i:
                add(i)
    return counts


def derived_prices(prices: dict) -> dict[str, int]:
    """Crafted items that contain rare ingredients: sum of rare ingredient prices + OVERHEAD."""
    out: dict[str, int] = {}
    z = zipfile.ZipFile(_jar())
    for name in z.namelist():
        if not name.startswith('data/mushoku_tensei/recipe/') or not name.endswith('.json'):
            continue
        r = json.loads(z.read(name))
        res = r.get('result')
        res = (res.get('id') or res.get('item')) if isinstance(res, dict) else res
        if not res or res in prices:
            continue
        rare = {i: n for i, n in _ingredients(r).items() if i in prices}
        if rare:
            total = sum(prices[i] * n for i, n in rare.items()) + OVERHEAD
            out[res] = max(out.get(res, 0), total)
    return out


def all_prices() -> dict[str, int]:
    """Explicit values written to custom_emc.json: only the rare drop items themselves."""
    out = rare_prices()
    out.update(MANUAL)
    return out


def derived_items() -> set[str]:
    """Crafted items that contain rare parts. They get NO explicit/pattern value: ProjectE derives them from the recipe,
    which is exactly 'sum of ingredients', so they can never be cheaper (or dearer) than their parts."""
    return set(derived_prices(rare_prices())) - set(MANUAL)


if __name__ == '__main__':
    p = all_prices()
    d = derived_prices(rare_prices())
    print(len(rare_prices()), 'rare,', len(d), 'derived')
    for k, v in sorted(d.items()):
        print('  derived %-45s %s' % (k, f'{v:,}'))
