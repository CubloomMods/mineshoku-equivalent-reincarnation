# Landmark files and tools

Where this pack keeps its landmarks and what works on them. The rules are in [Building standards](building-standards.md).

## Where a place's files live

| State | Folder |
| --- | --- |
| Still being designed | `docs/design/drafts/` |
| Approved by the owner | `docs/design/places/<name>/`: template (`.nbt`), `landmark.json`, `loot/` |

## Tools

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
| `v2/proposals/swordschool_build.py` | Saves the whole sword school from a backup; safe to run again |
| `v2/proposals/swordschool_check.py` | The checks on the approved sword school |
| `v2/proposals/swordschool_compare.py` | A test world against the approved sword school |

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
| One build script per place | The sword school has one, over a chain of zone scripts; the University does not |
| One check script for any place | The sword school has its own; it should work on every place and the game world |
| Landmarks protected from mob damage, and guards that survive | Mobs break walls and kill the Gate Golems |
