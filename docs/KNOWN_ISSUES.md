# Known issues (0.1.0-beta)

Each item says how sure it is. See docs/TEST_REPORT.md for what was and was not run.

## Gameplay and economy
1. **Pacing numbers are provisional.** Prices are solved from an assumed active income (mining, kills, relic drops) and generator income.
   Relic drops dominate the late game and their rates are guesses. Rerun `python tools/economy/solve_prices.py --write` after editing
   `ACTIVE_STAGES` with measured values. Proficiency beyond Intermediate is a model, not observed.
2. **Nine rare items have no loot table or recipe in Mineshoku's data files** and are priced as drops: the four Executioner armour pieces,
   Fenris Fang, Imbued Gem, Labyrinth Circle, Labyrinth Core and Treant Heartwood. They probably drop from code, but this was not
   confirmed. (A tenth, the Ice Blade, turned out to be conjured by a spell and is now excluded.)
3. **Six tiny exploit loops remain**, each worth a few EMC per craft, and three rounding-class lines: 2 andesite from diorite + cobblestone
   (+15), 6 glass to 16 glass panes (+10), 9 gold nuggets to an ingot (+5), 9 iron nuggets to an ingot (+4), 9 ianthium nuggets to an ingot (+4),
   a black iron ingot to 9 nuggets (+3). They are small next to passive income; fix them with recipe edits only if a zero-warning log matters.
4. **Raw ores have no EMC** (deliberate: smelt them first). Spawn eggs, command blocks and other admin items have none either.
5. **Project Expansion's top tiers are astronomically priced** (its final collector is on the order of 10^15 EMC). Not re-measured; treat
   as a very late goal or rebalance.
6. **The Estate was not compared with physical ProjectE and Project Expansion collectors.**
7. Quest tasks for some Mineshoku items (staffs, bracers, katana) assume the mod's forging or loot provides them; not all were play-verified.
8. Mineshoku is alpha (0.1.0-alpha-m195): expect upstream bugs. It shows its soul and race screen on every join until a choice is made.

## Quest book
9. **Interact and Stat tasks are unverified in play** (12 craft stations, Lootr chest, furnace): they load, completion was never seen.
10. **34 manual checkbox tasks remain**; 12 are the Welcome guide, the rest cannot be detected (key presses, claiming land) or await a
    detection source. Rank-up quests could complete themselves from the saved proficiency (not built).
11. Two stat-completed quests (Your First Generator, Pocket Change) have no connecting line from the quest above them, by design.
12. FTB Quests shows the raw command in the tooltip of command rewards. The book no longer uses any; the `Teach` reward still exists.

## Mods and interface
13. **No shader pack is bundled.** Iris is installed; add one yourself.
14. **Three map mods overlap** (Xaero's Minimap, Xaero's World Map, FTB Chunks' map). Not reviewed.
15. The Codex row text, tooltip details and chat filter were changed after the last play and have not been seen in a client.
16. The chat filter hides Mineshoku's raw "Learned spell: ..." line however it is produced, including a command typed by hand.
17. Console noise seen in testing and judged harmless: Mixin warnings about mods that are not installed, Moonlight colour-set messages,
    Curios `example`/`feet` slot errors.

## Tooling
18. The EMC generator needs files that are not in the repository: the downloaded mod jars (`cache/jars`, from `packwright fetch`) and the
    converged ProjectE mapping (`cache/fin3_emc.json`). With them it reproduces the committed `custom_emc.json` exactly.
19. **The pinned add-on release is not published yet.** The pack pins `equivalent_access-0.1.0.jar` by SHA-256 (`pack/addons.lock.json`), but `fetch` returns a 404 until the add-on's `v0.1.0` tag is pushed and its workflow has published the jar. The pinned hash comes from a local, reproducible build; if the published jar differs, run `pin --url` on it. Neither GitHub workflow has run on GitHub yet; their steps were run by hand in clean copies.
