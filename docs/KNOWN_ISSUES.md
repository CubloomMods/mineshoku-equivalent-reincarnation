# Known Issues (0.1.0-beta)

1. **No shader pack bundled.** Iris is installed; add a pack yourself. (Shader packs are separate CurseForge projects; not resolved/tested.)
2. **No custom main menu yet.** Planned: FancyMenu with a Mineshoku-themed title screen (not added or tested).
3. **EMC rounding residue**: nugget<->ingot loops gain <=4 EMC per craft (inherited from ProjectE integer EMC). See EMC_BALANCING.md for the full residual list.
4. **Mystical Agriculture seeds/essences have no EMC** (deliberate). MA tools/armour/augments also have none.
5. **Ores/raw materials have no EMC** (ProjectE design). Smelt first.
6. **Heuristic EMC values (437 items)** are first-pass numbers for Create/Mineshoku/AE2/Mekanism gear; expect rebalancing after play.
7. **Project Expansion final-tier items are astronomically priced** (final collector ~3.4e15 EMC), a consequence of its own recipes + ProjectE. Treat as a very-late-game goal or rebalance.
8. Quest tasks for some Mineshoku items (staffs, bracers, katana, labyrinth core) assume they are obtainable via the mod's forging/loot; obtainability was not play-verified.
9. Mineshoku shows its soul/race screen on every join until a choice is made (mod behaviour).
10. Console noise: Industrial Foregoing `latex` blockstate warnings, Mixin warnings about mods that are not installed (ModernFix), Curios `example`/`feet` slot errors. All benign in testing.
11. (Removed) The pack no longer changes gamerules, difficulty or hunger: it uses vanilla rules. Change them in-world if you want.
12. Mekanism `antimatter` and `pellet_*` items have no EMC; the Antiprotonic Nucleosynthesizer remains functional but is gated by Mekanism progression.
13. Mineshoku is alpha (0.1.0-alpha-m195): expect upstream bugs.
