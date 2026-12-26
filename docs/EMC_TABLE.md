# EMC table

How every item gets its value, in one place. The generator is `tools/features/economy/emc_gen.py`; rare items live in `tools/features/economy/emc_rarity.py`.

## Rules (in priority order)
1. **Excluded** - no EMC, on purpose: ores and raw materials (must be smelted first), spawn eggs, creative/admin/utility items, spell tomes and treatises, quest/guide items.
2. **Rare drop-only items** - priced by rarity band (below). *If you can only get it from a drop, a boss or a dungeon, it is expensive, not free and not impossible.*
3. **Crafted from rare parts** - never given a heuristic value. ProjectE derives it from its recipe, so it always costs at least the sum of its parts. (One manual exception: `archmage_staff`, because its recipe contains an amethyst cluster, which has no EMC.)
4. **Explicit values** - hand-set foundations (metals, gems, machine parts that ProjectE cannot derive).
5. **Derived by ProjectE** from recipes (about 1,850 items in the 45-mod pack).
6. **Heuristic patterns** - last resort for items with no derivable recipe, by namespace/name pattern. Any pattern value that the exploit logger flags is dropped (`data/emc_pattern_drop.json`) so ProjectE derives it instead.

## Common value bands (reference)
| Band | Typical EMC | Examples |
|---|---|---|
| Bulk | 1 - 64 | dirt, cobblestone, sand, logs, planks, wool |
| Basic materials | 128 - 2,048 | coal, copper, iron, redstone, gold ingot |
| Gems and key metals | 4,096 - 57,344 | diamond 8,192; emerald 16,384; netherite 57,344; mithril ingot 4,096 |
| Mineshoku parts | 384 - 55,296 | steel 512, black iron 384, magic steel 6,144 |
| Project Expansion | very high | its collectors and matter tiers (final tier about 10^15) |

## Rare drop-only items (Mineshoku)
Early: 100k - 500k. Mid: 0.5M - 3M. Late: 3M - 15M. End: 15M - 50M.

| Band | Item | EMC |
|---|---|---|
| Early | Lesser Magic Stone / Greater Magic Stone | 100,000 / 400,000 |
| Early | Executioner armour pieces (each) | 300,000 |
| Early | Ancient Fragment / Automaton Schematic | 100,000 / 150,000 |
| Early | Ancient Automaton parts (each) | 200,000 |
| Mid | Mana Crystal | 1,000,000 |
| Mid | High Magic Stone | 1,500,000 |
| Mid | Imbued Gem | 2,000,000 |
| Mid | Dragon Bone | 800,000 |
| Mid | Dragon Scales (six kinds, each) | 1,500,000 |
| Late | Behemoth Core | 6,000,000 |
| Late | Fenris Fang, Treant Heartwood | 8,000,000 |
| Late | Blue Dragon Pearl | 10,000,000 |
| Late | Red Dragon Heartstone | 12,000,000 |
| End | Labyrinth Circle / Labyrinth Core | 30,000,000 / 40,000,000 |

Spell tomes and the Ice Blade are deliberately **not** here: tomes have no EMC, and the Ice Blade is conjured by a spell (`CONJURED_ITEMS`), so anyone can make one.

## Crafted from rare parts (derived, examples)
Healing/Wind Circle Scroll about 100k; Barrier Circle Scroll about 400k; bracers about 400k; mage staffs about 1.0 - 1.4M; Demon Lord Axe about 6.0M; Mirror Blade about 3.4M; Aqua Heartia about 11.5M; Wyrmfang about 14.4M; Archmage Staff 500k (manual).

## Built at a workshop station
ProjectE cannot see station recipes, so these are set in `tools/features/economy/emc_workshop.py` to what goes into them. An Automaton Core, with seven engraved stones, is about 2.8M.

## Consequences and caveats
- **Burning pays full value.** Rare drops are worth millions when burned, so boss loot must not be farmable; one-time summon sigils keep it that way. Spell tomes and treatises have NO EMC (they cannot be burned or transmuted): all tomes share one item id, so a flat price would be an exploit against any cheaper shop price.
- **Not yet calibrated against late-game income.** Project Expansion's top collectors may out-earn these prices; retune in `tools/features/economy/emc_rarity.py` after play-testing (one table, rerun the pipeline).
- 9 residual exploit lines remain, all rounding-class (nugget/ingot pairs, glass panes, andesite; at most a few EMC). 2,158 of the pack's 2,403 items have EMC (90%). See `docs/EMC_BALANCING.md`.

## Rerunning
`bash tools/features/economy/emc_iterate.sh` (staged generation) then `bash tools/features/economy/emc_converge.sh cache/pass2_emc.json`. Requires the test server config `usePregenerated = true` (test only, never shipped).
