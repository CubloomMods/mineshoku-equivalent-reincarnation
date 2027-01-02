# Coin economy plan

What Equivalent Access 0.2.1 can do and how the pack uses each part, for [task 0006](../tasks/0006.md). Built by
`tools/features/economy/`. The mod's own guide is in its repository under `docs/guide`.

## Decisions

- No compatibility with old worlds or old config files: everything can be redone (owner, 2026-12-31).
- Start from the mod's defaults and add only what the pack needs (owner, 2026-12-31).

## Capabilities

| Capability | What it can do | Use in this pack | Replaces |
| --- | --- | --- | --- |
| Coins | One to four named coins; a price is a plain number | The mod's default coins | EMC |
| Item values | Default values for vanilla items; crafted items are priced from recipes; tags and variant rules | Price only the Mineshoku raw drops and variants, starting from `value report mushoku_tensei` | `custom_emc.json` and the EMC generators |
| Selling | Sells for a percentage, 75 by default; selling an item teaches it | Keep 75 | ProjectE learning |
| Codex | One window, opened by a table, a tablet or a key | Keep all three | The old Codex over ProjectE |
| Skills | Schools with up to 7 ranks of 13 skills; a rank seal can cost per missing level; a skill runs commands and is refunded if they fail; requirements on kills, blocks mined, distance or saved data | One school per magic type, the Study entries as rank seals | The Library shop (149 entries) |
| Chronicle | Stories that earn over time, with tiers, caps and pictures; five built in | Six places of the story on the default numbers | Our seven generators |
| Bestiary | A sigil for every creature, unlocked by 10 kills and priced from its drops; kill milestones; `shown`, `sigil` and `price` per mod or creature | Show the Mineshoku creatures we allow, with milestones by how dangerous they are | `summon.json` and the Training shop (22 entries) |
| Compasses | Bought once and returned for free; a page per place with danger, residents, loot and a description; finds Steadings landmarks by command | All eight landmarks, the Mineshoku places, and the mod's own vanilla places | The Locator shop (24 entries) and the Surveyor's Compass |
| Rewards | Once a player, on coins, income or saved data; can teach items, run commands and complete an FTB Quests task | A teacher's gifts for spells learned and two rewards for coins saved; the 103 milestones went with the quests | `milestones.json` |
| Knowledge sets | Items taught by a reward or a scroll | The mod's starter, plus woods, gold and gems | `knowledge_sets.json` |
| Shops | Extra tabs that sell items or run commands | None needed at first | Three shop files |
| Vouchers, keepsakes, scrolls, sigils | Items a quest can give | Given by rewards | EMC vouchers and generator keepsakes |
| Look | Resource packs replace textures, colours, wording and sounds; three extra looks ship | Keep the default first; decide with screenshots | Our Codex styling |
| Commands | `check` lists every broken entry; `value get`, `set` and `report`; balance and pay | `check` in the server test | Our own EMC checks |

## Limits

- At most 12 skill schools: nine magic types leave room for three of the six built-in ones.
- A creature drop rarer than 1 in 10 is left out of its sigil price.
- The mod ships no values for Mineshoku items.
- There are no quests until [task 0007](../tasks/0007.md).
- What Mineshoku's own stations make has no price: the mod cannot see those recipes.
- A Library buy taught the spell; the skill schools do the same, and a found tome still works.
- A server test shows that files load, not how the game feels.

## To check

- [x] 0.2.1 is on CurseForge, where the pack downloads mods from.
- [x] Steadings 0.4.2 answers the compass command for a landmark.
- [ ] A bought skill teaches its spell to a real player.
- [ ] Prices feel right in play.

## Forged gear

| Quality | Sells for, times its materials |
| --- | --- |
| Crude | 0.5 |
| Common | 1 |
| Fine | 1.1 |
| Masterwork | 1.25 |
| Legendary | 1.4 |
| Mythic | 1.6 |
| Divine | 2 |

- Common is the normal item, so it pays its materials in full (owner, 2027-01-01).
- Above Common, buying materials, forging and selling makes a profit. The owner accepted this.
- Forged gear that mobs drop sells by the same prices.
- It cannot be bought back, and selling it asks first.
