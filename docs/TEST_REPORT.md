# Local Test Report - 0.1.0-beta

Environment: Windows 11, Temurin Java 21, isolated dirs `test/server` (dedicated server) and `test/client` (portablemc NeoForge 21.1.268 client). Your own Minecraft installs/saves were never touched.

## Executed and PASSED
| Test | How | Result |
|---|---|---|
| Dependency resolution (server) | started server, read FML errors | Found and fixed missing: MezzConfig (JEI), Cristel Lib (Towns & Towers), Balm (Waystones). After fix: loads to `Done`. |
| Dependency resolution (client) | real client launch | Found and fixed missing CreativeCore (AmbientSounds), which the server run could not catch (client-only mod). |
| Dedicated server startup | 5+ full starts | `Done` every time; no registry errors; only benign warnings (Curios example slots, Moonlight colour sets, Mixin class warnings for absent mods). |
| Clean-room install | wiped config/kubejs, extracted the packaged ZIP's `overrides/` | server starts, quests load, EMC maps, KubeJS 0 errors. |
| Client startup | portablemc launch with all 52 mods | reaches title screen and joins a singleplayer world (Mineshoku soul/race screen shown). |
| KubeJS scripts | server + client logs | 0 errors/warnings. (A syntax error I introduced was caught by this check and fixed.) Client log: `removed 7 recipes` = the 7 removals in `mineshoku_recipes.js`. |
| Quest validity | FTB Quests loader log; generator validation | `Loaded 2 chapter groups, 11 chapters, 101 quests` on server and client; every item id used by tasks/rewards exists in the registry (4531 items dumped by KubeJS). |
| Starter kit distribution | real client, then NBT of saved player | Transmutation Table x1, backpack x1, quest book x1, iron tools, 32 beef, 16 bread, torches, logs; ProjectE EMC = 8192 in the saved `projecte:knowledge`. |
| Duplicate-reward check | reloaded the same world | no second `starter kit granted` log line, inventory unchanged (1 table). Guarded by a persistent KubeJS stage. |
| Persistence | inspected saved player data after exit | kit and EMC present in `playerdata/*.dat`. |
| EMC coverage | ProjectE `pregenerated_emc.json` vs registered items | 3689/4531 (81%) with EMC; remainder documented as exceptions. |
| EMC arbitrage | ProjectE exploit logger, 5 staged passes + converge loop | fixed multi-x loops (gravel/gunpowder, slime, clay, silicon, antimatter); 31 residual lines (rounding class) documented in EMC_BALANCING.md. |

## Verified by the tester (manual, real client)
| Test | Result |
|---|---|
| Quest book on a fresh world after the kit is granted | Reincarnation, A Comfortable Life, Equivalent Exchange and Path of the Swordsman show nothing pre-completed (the kit no longer auto-completes quests). Confirmed by the user in a screenshot. |

## NOT executed / assumptions (need manual play)
- GameTest / automated in-world gameplay tests: not implemented. A headless fake-player harness was not built.
- Starter-kit test used the client's own player; behaviour on a dedicated server with multiple players is the same code path but was not run with a joined client.
- My dev auto-stop script did not fire, so I closed test clients manually; clean-world-exit saves were therefore not exercised with the `/stop` path.
- Gamerules/hunger: removed on request (the pack now uses vanilla rules); nothing to test.
- Quest GUI rendering, task detection and reward claiming (including EMC command rewards) not exercised in-game. Reward EMC uses the same `/projecte emc add` command that the kit executed successfully.
- Automation recipes (Create/Mekanism/IF/MA), AE2 networks, Pipez/Flux in play: only load-time recipe validity was checked.
- Shaders, FPS/memory on your 7900X3D/7800 XT: not measured.
- Interaction between Mineshoku combat/worldgen and structure mods (YUNG's, Towns & Towers): loads, not played.
- Dedicated server with client-only mod behaviour; CurseForge-app import itself (the ZIP follows the documented manifest format but was not imported into the CurseForge app).


## Equivalent Access + new onboarding (user-verified in game, 2026-12-21)
Verified by the tester on a fresh world (screenshots):
- Kit contains no Transmutation Table / EMC; quest "Awakening" gives an EMC Voucher (8,192) and a Knowledge Scroll (Starter).
- Reward items show clean names/tooltips; the old `&6[Mineshoku]` toast and `/projecte ...` command tooltip are gone.
- Voucher adds EMC; Scroll reported "Learned 110 new items"; **Y opens the Transmutation interface with nothing held**.
- Observed EMC 14,543 = 6,351 (kit items burned by the tester) + 8,192 (voucher): arithmetic consistent, not a bug.
Not yet verified: key conflict list for Y in Controls; title fix ("Transmutation Table" instead of "Tablet") - rebuilt, not yet seen in game.
