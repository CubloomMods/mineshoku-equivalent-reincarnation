# PLAN.md - Mineshoku: Equivalent Reincarnation (0.1.0-beta)
[x] verified by execution, [~] done, needs manual play, [ ] not done

## Decisions
- MC 1.21.1 / NeoForge 21.1.268 (Mineshoku is 1.21.1 NeoForge only).
- Mod IDs resolved with the public CFWidget mirror (no CurseForge API key); `pack/mods.txt` -> `mods.lock.json`.
- One digital storage system: AE2. Backpacks/Storage: Sophisticated.
- Automation: Create, Mekanism(+Generators), Industrial Foregoing, Mystical Agriculture, Pipez, Flux Networks, Project Expansion.
- Sodium + Iris (Oculus has no 1.21). No terrain/biome mods (Mineshoku worldgen).
- EMC: recipe-derived + explicit foundations + staged heuristics; exploit loop; MA excluded; ores/raw 0 (ProjectE design).
- Used a staged, reproducible generator (tools/economy/emc_gen.py) instead of hand-edited JSON.

## Status
- [x] 1 Research, base pack (52 mods)
- [x] 2 Server + client launch validation (missing deps found & fixed)
- [x] 3 ProjectE + storage integrated (loads)
- [x] 4 Starter kit / defaults (verified in a real client save)
- [~] 5 Automation: mods present and loading; gameplay chains untested
- [x] 6 EMC mappings + exploit pass (31 residual rounding-class lines documented)
- [x] 7 Quests: 11 chapters / 101 quests loaded, ids validated; GUI untested
- [~] 8 Immersion/perf configs (mods present; no tuned configs beyond defaults; no shader pack)
- [~] 9 Integration tests: see docs/TEST_REPORT.md
- [x] 10 Package: dist/Mineshoku-Equivalent-Reincarnation-0.1.0-beta.zip

## UI direction (decided)
Follow Mineshoku's parchment/wood/gold look (docs/UI_STYLE_GUIDE.md). Done: quest-kit overlap fix (verified), style guide, widget reskin assets
(tools/ui/make_widget_pack.py -> kubejs/assets, NOT yet seen in game). Next: pause/options/world-select via the reskin, title hub rebuild
(auto-scale, cards, Continue), Drippy loading screen, recolor cover/logo, rebindable Transmutation key (small custom mod).

## Outstanding
- FancyMenu custom menu (user request), shader pack, GameTest harness, CurseForge-app import test, EMC rebalance after play, independent review by a second reviewer (only a self-review was done).
