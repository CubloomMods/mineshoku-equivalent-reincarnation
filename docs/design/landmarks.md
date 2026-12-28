# Landmarks for pack 0.2.0 (design, nothing built yet)

**Superseded by [task 0003](../tasks/0003.md), which holds the current designs.**

Pack `v0.1.0` stays on Steadings 0.1.0 and waits for CurseForge approval. This work stays off `main` until `v0.1.0` is tagged.

## Places
| Place | Biome | Size | Idea |
| --- | --- | --- | --- |
| Sword Sanctum Dojo (replaces the Training Hall) | Sword Sanctum Peaks | Big | Walled mountain dojo: gate, snowy courtyard, hall with a master's seat, sword racks, quarters. Ghislaine teaches here |
| Doldia village | Great Forest | Big | Treehouses, rope bridges, chief's lodge, guards |
| University outpost | Ranoa Plains | Big | Library tower, lecture hall, research desk, training dummies |
| Migurd village | Demon Wastes | Medium | Stone huts round a well, blue lanterns, mage supplies |
| Water God duelling court | to choose | Medium | Ring over shallow water, fighters who respawn |
| Caravan camp | Begaritt Dunes | Small | Tents, pack animals, magic stone merchant |
| Dragon God's monument | to choose | Small | Lone stone circle with Orsted |

## Decided
- All seven places, in mixed sizes, built from code and adjusted after walking through them.
- Each place gets loot, residents, a quest and a compass.
- Release Steadings 0.2.0 as it is; the upgrade is 0.3.0: [Steadings issue 7](https://github.com/CubloomMods/Steadings/issues/7).

## Proposed, not confirmed
- A rough dojo on Steadings 0.2.0 first, to find what else 0.3.0 needs.
- Equivalent Access 0.2.0: a compass needle that points at the target and can skip destroyed places. This is a mod change, not pack config.
- A Mineshoku add-on mod (new characters, more teachers) only later, not in this release.

## Limits found
- Only Ghislaine, Orsted and Kishirika have their own models, and only Ghislaine teaches. Other residents are vanilla or monster mobs with a name.
- One template per place in Steadings 0.2.0 as it stands, up to 128 blocks wide.

## To check
- Trades and loot against the EMC exploit tests.
- Orsted's behaviour inside a structure.
- Chest contents surviving world generation.
- Big buildings on mountain terrain.
