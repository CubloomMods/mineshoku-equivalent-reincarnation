# Changelog

## Unreleased
- **Library**: a data-driven shop engine (`shops/*.json`, one Codex tab per file) and the pack's Library tab: all 86 Mineshoku spell tomes and 45 treatises, by school, priced by rank (Elementary 15k up to God 15B) and unlocked by income. Prices and Knowledge requirements come from the game's own spell registry (tools/data/spells.json). Verified: all 131 entries resolve on the server (`/equivalentaccess shop check library`).
- Mage chapter: free starter Water Ball tome and treatise, a Library quest; Swordsman chapter: a sword-teacher quest.
- New guide for other pack makers: docs/PACK_MAKERS.md.
- **Estate tab is live**: EMC and buy-button affordability follow your real EMC every tick, and the ledger polls the server twice a second (income, earnings, prices). Row text shortened (`x12  +20/min each`, large incomes as 80k/2.2M) and the buy buttons no longer overlap it.
- **Exchange grid matches ProjectE's fill order**: 12 regular slots (6x2) plus a separate 4-slot Fuel group (coal, charcoal, redstone and other collector fuel always go to the last four slots). "Forgotten!" now shows whenever the Forget slot holds an item.
- **Income is now paid every 10 ticks (twice a second)** instead of once a minute, so EMC climbs smoothly; screens still show EMC per minute. A carry counter keeps the fraction, so slow rates (10 EMC/min = 0.17 EMC/s) lose nothing. `income.json`: `intervalTicks` (the old `intervalSeconds` key is still read).
- Codex Exchange grid: learned items are now contiguous (slots were ordered by menu index, which left gaps); labels no longer overlap the slots.
- **Codex window**: one screen in our style replaces ProjectE's Transmutation screen on the client (same ProjectE menu, so rules/exploit logic unchanged). Exchange and Estate are panels of the same window: tab switching is instant. New tab API for slices (CodexPanel/HubTab).
- **Fixed: milestone quests never completing.** FTB Quests parses ids typed in commands as signed 64-bit numbers, so quest ids starting with 8..F were unreachable by `/ftbquests change_progress`. Generated ids now keep the top bit clear (found in play: owning 8 generators did not complete "Small Business").
- Tab label "Transmutation" shortened to "Transmute" (it was clipped).
- **Adventure focus: machine mods removed** (Create, Mekanism + Generators, Industrial Foregoing + Titanium, Mystical Agriculture + Cucumber, AE2 + GuideME, Flux Networks, Pipez). 56 mods -> 45. Quest book now 14 chapters / 185 quests (the five machine chapters are gone; new adventure chapters planned). The seven recipe-removal fixes were all Mekanism/AE2 and are no longer needed.
- EMC pipeline rerun for the 45-mod set (2,323 items, 90% with EMC, 9 residual rounding lines). Item list rebuilt (tools/data/all_items.json).
- **One Codex key** (apostrophe) with a tab bar: Transmutation (ProjectE's own screen, tabs injected from outside), Estate (generators). Library tab planned. The separate Ledger key is gone.
- Generators recalibrated to a slower curve (cost x1.25 per unit owned; first costs 500 / 8k / 120k / 2M / 30M / 500M / 8B). Simulated efficient player: about 1.4k EMC/min at 10 h, 16k at 50 h, 100k at 100 h.
- Spell tomes and treatises no longer have EMC (cannot be burned or transmuted): all tomes share one item id, so any flat value would be an exploit against cheaper shop prices.
- **Quest book overhaul**: 19 chapters / 252 quests in five themed groups (Start Here, Equivalent Exchange, Mineshoku, Industry, Home and World), every chapter a class. New task variety (kills 1 to 17, structures 0 to 26, advancements, dimensions, auto-completing stat quests, crafted-only items). Boss and structure quests are chained: each visit rewards the compass for the next place and a one-time sigil for the creature. New chapters: The Forge, Labyrinths and Dragons, Relics, Create, Mekanism, Farms and Factories, Logistics, Exploration. Outline: docs/QUEST_BOOK.md.
- Equivalent Access: **generators**. Virtual (nothing in the world), bought with EMC in the Ledger screen (key: semicolon), price rises per unit owned; deeds grant one free. Income Contracts removed. 7 generators in this pack (Apprentice's Workshop to Labyrinth Vault), first-draft numbers.
- EMC vouchers now come in five tiers (bronze, silver, gold, platinum, diamond) by amount.
- Milestones can trigger on income per minute, generators owned and lifetime earnings. New chapter **The Estate** (12 achievements). Tutorial economy rebuilt: backpack only from Reborn; vouchers (about 1,200 EMC in total) pay for the first generator; the starter scroll is no longer given.
- **Vanilla rules**: removed the custom gamerules (keepInventory, no insomnia, 1% sleeping), the forced Easy difficulty and the hunger refill script. Quest text no longer describes them.
- Quest book: new object-oriented quest framework (tools/quests). New *Start Here* group with two chapters: **Welcome** (what the pack is, mod showcase, rules, controls) and **First Steps** (starter rewards, Transmutation key, burning, income, finding places, first fight, magic, Adventurers' Guild). 13 chapters, 125 quests. Reborn/Soul and Blood/Awakening moved out of the old Reincarnation chapter.
- Transmutation key default is now apostrophe (Y collided with Mineshoku's Cling to Wall).
- Equivalent Access: one-time Summoning Sigil (whitelisted creatures only) and reusable Surveyor's Compass (finds the nearest structure; works for Mineshoku labyrinths and dragon lairs, vanilla, YUNG's and Towns & Towers; costs 500 EMC per search in this pack).
- EMC: drop-only/boss-only Mineshoku items (spell tome, magic stones, dragon parts, cores, labyrinth items) now have very high values by rarity band (100k up to 40M) instead of the old size-based guesses; items crafted from them are derived from their recipes so they can never be cheaper than their parts. See docs/EMC_TABLE.md. Pipeline re-run: no new exploit classes (32 residual rounding lines).
- Equivalent Access: passive EMC income (virtual, no block; 10 EMC/min in this pack) raised by Income Contract items, and EMC milestones (2,500 / 25,000 / 250,000) that teach knowledge sets and auto-complete three new quests (Pocket Change, Modest Savings, A Small Fortune).
- Starter kit reduced to the Quest Book; first quest rewards the backpack, stone tools, bread and torches. Starter scroll shrunk to 8 basics; Awakening voucher 2,048 EMC. Iron/coal moved to the first milestone.
- New own mod **Equivalent Access** 0.1.0 (replaces the unreleased hotkeys prototype): key to open ProjectE Transmutation without an item, EMC Voucher item, Knowledge Scroll item + `config/equivalent_access/knowledge_sets.json`, `/equivalentaccess learn`.
- Starter kit no longer includes the Transmutation Table or EMC; the first quest (*Awakening*) rewards a Voucher (8,192 EMC) and a starter Knowledge Scroll.
- Quest EMC rewards are now EMC Voucher items (fixes raw `&` colour codes and `/projecte ...` command text shown in the quest UI).
- Quests: kit items (table, backpack, iron tools, food) no longer auto-complete quests (crafted-only / checkmark tasks).
- UI: FancyMenu (+Konkrete, Melody) and Drippy Loading Screen added. New title hub (auto-scaled), themed NeoForge + in-game loading screens, custom window icon/title, wood-and-gold widget reskin with translucent menu backgrounds, parchment quest-book maps with per-chapter node shapes. (Pending in-game verification.)

## 0.1.0-beta
- Initial beta: NeoForge 21.1.268, Minecraft 1.21.1, 52 pinned mods.
- Mineshoku 0.1.0-alpha-m195 as the core magic/combat system.
- ProjectE + Project Expansion with 1,100+ custom/heuristic EMC values (generated), exceptions documented.
- First-join starter kit with 8192 EMC (once per player), Keep Inventory, easy difficulty, gentle hunger.
- 11-chapter, 101-quest FTB Quests book.
- Recipe fixes for 7 EMC arbitrage loops (Mekanism gravel/gunpowder/slime/clay/silicon).
- Performance: Sodium, Iris, ImmediatelyFast, Entity Culling, FerriteCore, ModernFix.
