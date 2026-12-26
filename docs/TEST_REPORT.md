# Test report - 0.1.0 (45-mod pack)

Environment: Windows 11, Temurin Java 21, isolated instances `test/server` (dedicated server) and `test/client` (portablemc, NeoForge 21.1.268),
both inside the repository folder. Personal Minecraft installs and saves are never touched.
Dates are 2026-12-22 unless stated. **[verified]** = executed by a script or on the server, **[played]** = observed by the owner in a real client.
The report of the earlier 52-mod beta is in docs/history/.

## Automated, executed
| What | Result |
|---|---|
| Pack tooling tests (`python -m unittest discover -s tests -t .`) | all pass: quest model/writer/validator, economy data, price solver, simulation, Library builder, EMC exploit parser, instance manager, docs checks |
| Add-on unit tests (`./gradlew test` in equivalent-access) | all pass: requirements, purchase rules, shop parsing, row text, chat filter |
| Reproducibility gate (`python -m tools.checks.verify`) | every generated file equals what its generator produces |
| Package (`packwright check` / `package`) | 45 mods pinned, 97 override files, exactly one own jar (`equivalent_access-0.1.0.jar`), about 1.8 MB |
| Dedicated server start | reaches `Done`; FTB Quests loads 14 chapters, 172 quests, 0 reward tables, no quest errors |
| `/equivalentaccess shop check library` | all 86 entries resolve (items, teach commands parse, fact paths valid) |
| ProjectE mapping run (`emc_run.sh`) | 2,099 of 2,323 registered items valued (90.4%); 9 exploit lines, none above +15 EMC per craft |
| Reproducible add-on jar | three clean builds, and a build in another folder, give the same SHA-256 (`5f313ca5...d5bd`) |
| CI steps, run by hand in a clean copy with no cache and no sibling build | tests, `verify.py`, `fetch` from a local server (hash checked, a wrong pin refused with no file left), `packwright check` and `package`: all pass; `fetch` from the real URL gives a clean 404 until the release exists |
| Item registry dumps | contain no id of a removed mod (`StaleRegistryError` otherwise) |

## Played (owner, real client)
2026-12-22, new world, Library test:
- Claiming "Your First Spell" taught Water Ball (this reward has since changed, see below); the player screen showed Spells 1/16.
- Library rows show price, **Learned** (green) and **Locked** with the reason in the tooltip. Buying taught the spell, charged EMC and flipped the row.
- Intermediate spells stayed locked until Water proficiency reached 25 (two minutes of casting), and a melded spell (Bora Blast, Water + Wind)
  stayed locked on the missing Wind proficiency. Fire reached Intermediate at about the same pace.
- EMC milestones fired at 2,500 and 25,000 (knowledge sets), and the Estate achievements "A Steady Stream" and "Small Business".
- `/data get entity @s neoforge:attachments` shows Mineshoku's `magic` data; `...proficiency.water 100` returned 3827 for 38.27; the known
  spells are a list of ids. This is what the Library's requirements read.
- Measured: about 17 proficiency per minute while casting an at-rank Elementary spell.
- Found by playing: Ice Blade (conjured by a spell) paid a 2.5M voucher; row text cut off; a duplicate "Learned spell" chat line; two quests
  completing while shown locked; a forced first-spell school. All fixed since, see below.
2026-12-21: Codex Exchange and Estate tabs, tab bar, live Estate numbers, contiguous grid, burn and forget, generator prices, quest groups,
rewards, compass and sigils.

## Fixed after the last play, verified by tests and the server only
Ice Blade removed from EMC and the Relics chapter; stat quests no longer depend on manual quests; the first spell is a voucher; brief lock text
with the sentence in the tooltip; chat filter for the raw "Learned spell" line; `air` removed from the custom EMC file.

## Not tested (assumptions or open)
- **In a client:** the voucher first spell, brief row text, tooltip details, the chat filter, and Interact/Stat quests (craft stations, Lootr chest,
  furnace). They load without errors; completion has never been seen.
- **Proficiency beyond Intermediate:** the 40-hour pacing for the high ranks is a model (anchored on the measured early rate), not observation.
- **Active income:** the EMC-per-hour figures in `tools/features/economy/data.py` are assumptions about a decent player.
- **Performance:** startup time, memory, client FPS, server TPS: never measured. The recommended 8-10 GB is a guess.
- **Multiplayer and FTB Teams**, existing saves, shaders, a dedicated server with real clients.
- **GitHub Actions**: neither workflow (`equivalent-access` build and release, pack `ci`) has run on GitHub.
- **CurseForge app import** of the ZIP (the manifest follows the documented format; never imported).
- **Obtainability** of the rare items listed in docs/KNOWN_ISSUES.md, and the Mineshoku sword teachers (locations and payment).
