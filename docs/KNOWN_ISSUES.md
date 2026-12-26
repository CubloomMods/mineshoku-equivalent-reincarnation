# Known issues

Each item says how sure it is. See docs/TEST_REPORT.md for what was and was not run.

## Gameplay and economy
1. **Pacing numbers are provisional.** Hours are estimated from an assumed active income (mining, kills, relic drops) and generator income.
   Relic drops dominate the late game and their rates are guesses. Rerun `python -m tools.features.economy.simulate` after editing
   `ACTIVE_STAGES` with measured values. Proficiency beyond Intermediate is a model, not observed. Library prices are first inputs, not solved.
2. **Seven rare items have no loot table or recipe in Mineshoku's data files** and are priced as drops: the four Executioner armour pieces,
   Imbued Gem, Labyrinth Circle and Labyrinth Core. They probably drop from code, but this was not
   confirmed. (A tenth, the Ice Blade, turned out to be conjured by a spell and is now excluded.)
3. **Six tiny exploit loops remain**, each worth a few EMC per craft, and three rounding-class lines: 2 andesite from diorite + cobblestone
   (+15), 6 glass to 16 glass panes (+10), 9 gold nuggets to an ingot (+5), 9 iron nuggets to an ingot (+4), 9 ianthium nuggets to an ingot (+4),
   a black iron ingot to 9 nuggets (+3). They are small next to passive income; fix them with recipe edits only if a zero-warning log matters.
3b. **Native progression is modelled, not played.** There is no price solver: Library, Study and Training prices are inputs and the simulator reports
   the hours. Mineshoku monsters drop magic stones by guild rank (100,000 to 1,500,000 EMC, rules read from the mod in `economy/drops.py`), so Training sigils are priced from the exact expected drops; only the dragon scale counts are assumed (`SCALES_PER_KILL`). Race caps are only a
   note. FTB Quests accepts a quest completed by command even with open prerequisites. See docs/PLAYTEST.md.
4. **Raw ores have no EMC** (deliberate: smelt them first). Spawn eggs, command blocks and other admin items have none either.
5. **Project Expansion's top tiers are astronomically priced** (its final collector is on the order of 10^15 EMC). Not re-measured; treat
   as a very late goal or rebalance.
6. **The Estate was not compared with physical ProjectE and Project Expansion collectors.**
7. Quest tasks for some Mineshoku items (staffs, bracers, katana) assume the mod's forging or loot provides them; not all were play-verified.
8. Mineshoku is alpha (0.2.0-alpha-m421): expect upstream bugs. It shows its soul and race screen on every join until a choice is made.

## Quest book
9. **Interact and Stat tasks are unverified in play** (12 craft stations, Lootr chest, furnace): they load, completion was never seen.
10. **27 manual checkbox tasks remain**; 12 are the Welcome guide, the rest cannot be detected (key presses, claiming land, dodge/guard/parry)
    or await a detection source. The Mage path and the Swordsman awakening complete themselves from Mineshoku's saved data.
11. Two stat-completed quests (Your First Generator, Pocket Change) have no connecting line from the quest above them, by design.
12. FTB Quests shows the raw command in the tooltip of command rewards. The book no longer uses any; the `Teach` reward still exists.

## Mineshoku 0.2.0
- **Only partly played.** Buying, two Artificer quests and the screens were tried; casting, research and automatons were not.
- **Research cannot be detected by quests.** The Artificer chapter checks crafted inputs instead.
- **Two values are estimates:** the calibrated limb and limb assembly (192 EMC).

## Mods and interface
13. **No shader pack is bundled.** Iris is installed; add one yourself.
14. **Three map mods overlap** (Xaero's Minimap, Xaero's World Map, FTB Chunks' map). Not reviewed.
15. The Codex row text, tooltip details and chat filter were changed after the last play and have not been seen in a client.
16. The chat filter hides Mineshoku's raw "Learned spell: ..." line however it is produced, including a command typed by hand.
17. Console noise seen in testing and judged harmless: Mixin warnings about mods that are not installed, Moonlight colour-set messages,
    Curios `example`/`feet` slot errors.

## Tooling
18. The EMC generator needs files that are not in the repository: the downloaded mod jars (`cache/jars`, from `packwright fetch`) and the
    converged ProjectE mapping (`cache/fin*_emc.json`). With them it reproduces the committed `custom_emc.json` exactly.
19b. **Steadings is verified on a server only.** The hall places, Ghislaine spawns in it and `locate` finds it; the client, the experimental-settings warning at world creation and Ghislaine staying put for hours were not checked. Cristel Lib freezes a landmark's spacing the first time it sees it: after changing it in the jar delete `config/cristellib/steadings/`.
19. **The add-ons are locked releases.** A change in Equivalent Access or Steadings reaches the pack only after that mod publishes a file on CurseForge and `pack/mods.txt` and the lock are updated.
