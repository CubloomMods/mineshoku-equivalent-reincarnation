# Landmark files and tools

Where this pack keeps its landmarks and what works on them. The rules are in [Building standards](building-standards.md).

## Where a place's files live

| State | Folder |
| --- | --- |
| Still being designed | `docs/design/drafts/` |
| Approved by the owner | `docs/design/places/<name>/`: template (`.nbt`), `landmark.json`, `loot/` |

## Commands

Run from the pack folder. They come from [Packwright](https://github.com/CubloomMods/Packwright), and their settings are
`landmarks` in `packwright.json`.

| Command | Does |
| --- | --- |
| `python -m packwright landmarks new <id> "<name>"` | Starts an empty place on flat ground |
| `python -m packwright landmarks build [--check]` | Builds the places that have a `recipe.json` |
| `python -m packwright landmarks check` | Anchor, flat edge, monster radius, chests, residents, replaceable blocks |
| `python -m packwright landmarks rename <old> <new>` | Changes an id and ships; lists text still naming the old one |
| `python -m packwright landmarks ship` | Copies every approved place into the pack; `tools.checks.verify` runs it |

`rename` does not update `tools/core/constants/places.py` or the quest text: change what it lists, then regenerate.

The Sword God dojo, Water God dojo and University are built from parts: a saved building, then a margin and the gate path.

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
| Recipes for the other four places | Only the two sword dojos and the University are built from parts |
| Walking, holes, light, water and floating blocks in `check` | Only the local scripts cover them |
| Landmarks protected from mob damage, and guards that survive | Mobs break walls and kill the Gate Golems |
