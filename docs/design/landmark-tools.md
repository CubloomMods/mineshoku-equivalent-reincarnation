# Landmark files and tools

Where this pack keeps its landmarks and what works on them. The rules are the shared [design](../../ai/standards/domains/minecraft-structures/design.md), [method](../../ai/standards/domains/minecraft-structures/method.md), [generation](../../ai/standards/domains/minecraft-structures/generation.md) and
[building](../../ai/standards/domains/minecraft-structures/building.md) rules.

## Where a place's files live

| State | Folder |
| --- | --- |
| Still being designed | `docs/design/drafts/` |
| Approved by the owner | `places/<name>/`: template (`.nbt`), `landmark.json`, `loot/` |

## How the rules apply here

| Rule | In this pack |
| --- | --- |
| LAND-023 | Mushoku Tensei refuses a `surface_structures` place near a rarer structure; `/steadings check` cannot see that |
| LAND-024 | Set `noMonsterSpawns` to 16 in the place's definition |
| LAND-021 | Building files are read when a world opens |
| BUILD-001 | `packwright build` writes the copy the pack ships into `pack/` |
| BUILD-003 | The shared tool is Packwright; its settings are `landmarks` in `packwright.json` |

## Commands

Run from the pack folder. They come from [Packwright](https://github.com/CubloomMods/Packwright), and their settings are
`landmarks` in `packwright.json`.

| Command | Does |
| --- | --- |
| `python -m packwright landmarks new <id> "<name>"` | Starts an empty place on flat ground |
| `python -m packwright landmarks build [--check]` | Builds the places that have a `recipe.json` |
| `python -m packwright landmarks check` | Anchor, flat edge, monster radius, chests, residents, replaceable blocks |
| `python -m packwright landmarks rename <old> <new>` | Changes an id and ships; lists text still naming the old one |
| `python -m packwright landmarks ship` | Copies every approved place into the pack; `packwright build` runs it |

`rename` does not update `tools/core/constants/places.py` or the quest text: change what it lists, then regenerate.

The two sword dojos, Ranoa University and Rapan are built from parts: a saved building, then a margin.

## Local design tools

Scripts are in `docs/design/build-tools/`; the University's are in its `v2/` folder. They are kept on the
owner's computer only and are not in the repository: they do not meet the coding standards yet.

| File | Does |
| --- | --- |
| `lib.py`, `nbt.py` | Read, edit, check and save templates |
| `view.py` | Eye-level and overhead pictures. No game lighting; banners, beds and chests show as plain blocks, open doors as shut |
| `seal.py` | Holes judged by real block shapes |
| `v2/room.py` | Before and after pictures, live build, verify and save for one section |
| `v2/check.py` | The checks on the University draft |
| `v2/game/compare.py` | The world against the draft, block by block; its test world is set inside the file |
| `v2/proposals/` | Designs drawn in memory, before anything is kept |
| `v2/proposals/swordschool_*.py` | Out of date: old id and positions. Do not run them |

The picture renderer comes from [minecraft-structure-mcp](https://github.com/WebitroHQ/minecraft-structure-mcp)
(MIT licence). Only its loader and renderer are used, with no model calls.

The scripts in `docs/design/scripts/` are first drafts: running them again undoes later changes.

## Gaps in the checks

A script covers only part of the checks in LAND-017. `v2/check.py` has these gaps:

| Gap | Meaning |
| --- | --- |
| Falls are checked in the main block and tower only | The library, outside tower and grounds are unchecked |
| No floor gap, water, ground, edges, in the way or empty check | Do these by eye |
| Glass panes and open doors count as full blocks in `seal.py` | A hole beside one can be missed |

## Still wanted

| Wanted | Why |
| --- | --- |
| Recipes for the other three places | Migurd, Doldia and the monument are not built from parts |
| Walking, holes, light, water and floating blocks in `check` | Only the local scripts cover them |
| Landmarks protected from mob damage, and guards that survive | Mobs break walls and kill the Gate Golems |
