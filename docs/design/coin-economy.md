# Coin economy plan

What Equivalent Access 0.2.1 can do and how the pack uses each part, for [task 0006](../tasks/0006.md). A plan, not
yet built. The mod's own guide is in its repository under `docs/guide`.

## Decisions

- No compatibility with old worlds or old config files: everything can be redone (owner, 2026-12-31).
- Start from the mod's defaults and add only what the pack needs (owner, 2026-12-31).

## Capabilities

| Capability | What it can do | Use in this pack | Replaces |
| --- | --- | --- | --- |
| Coins | One to four named coins; a price is a plain number | Asuran copper, silver and gold | EMC |
| Item values | Default values for vanilla items; crafted items are priced from recipes; tags and variant rules | Price only the Mineshoku raw drops and variants, starting from `value report mushoku_tensei` | `custom_emc.json` and the EMC generators |
| Selling | Sells for a percentage, 75 by default; selling an item teaches it | Keep 75 | ProjectE learning |
| Codex | One window, opened by a table, a tablet or a key | Keep all three | The old Codex over ProjectE |
| Skills | Schools with up to 7 ranks of 13 skills; a rank seal can cost per missing level; a skill runs commands and is refunded if they fail; requirements on kills, blocks mined, distance or saved data | One school per magic type, the Study entries as rank seals | The Library shop (149 entries) |
| Estate | Holdings that earn over time, with tiers, caps and pictures; five built in | The built-in five | Our seven generators |
| Bestiary | A sigil for every creature, unlocked by 10 kills and priced from its drops; kill milestones; `shown`, `sigil` and `price` per mod or creature | Show the Mineshoku creatures we allow; set prices only where drops mislead | `summon.json` and the Training shop (22 entries) |
| Compasses | Bought once and returned for free; a page per place with danger, residents, loot and a description; finds Steadings landmarks by command | All eight landmarks, the Mineshoku dungeons and useful vanilla places | The Locator shop (24 entries) and the Surveyor's Compass |
| Rewards | Once a player, on coins, income or saved data; can teach items, run commands and complete an FTB Quests task | Move the 103 milestones | `milestones.json` |
| Knowledge sets | Items taught by a reward or a scroll | Keep our starter and tier sets, with values that exist | `knowledge_sets.json` |
| Shops | Extra tabs that sell items or run commands | None needed at first | Three shop files |
| Vouchers, deeds, scrolls, sigils | Items a quest can give | Swap the old quest rewards for them | EMC vouchers and generator deeds |
| Look | Resource packs replace textures, colours, wording and sounds; three extra looks ship | Keep the default first; decide with screenshots | Our Codex styling |
| Commands | `check` lists every broken entry; `value get`, `set` and `report`; balance and pay | `check` in the server test | Our own EMC checks |

## Build order

1. Pin 0.2.1 and remove ProjectE and Project Expansion, with their quest chapters.
2. Delete the old config files, start a server and read the generated defaults and value report.
3. Price the Mineshoku items.
4. Turn the Library into skill schools.
5. Set up the Bestiary and the compasses.
6. Move rewards, knowledge sets and quest reward items.
7. Replace the EMC tools and tests, check landmark loot, and run `check` in a new server world.

## Limits

- At most 12 skill schools: nine magic types leave room for three of the six built-in ones.
- A creature drop rarer than 1 in 10 is left out of its sigil price.
- The mod ships no values for Mineshoku items.
- Quests only get working rewards here. Their rewrite is a later task.
- A server test shows that files load, not how the game feels.

## To check

- [ ] 0.2.1 is on CurseForge, where the pack downloads mods from.
- [ ] Steadings 0.4.2 answers the compass command for a landmark.
- [ ] The Mineshoku commands used by the Library still work from a skill.
