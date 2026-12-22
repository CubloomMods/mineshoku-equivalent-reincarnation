# PLAN - Mineshoku: Equivalent Reincarnation (0.1.0-beta)

Legend: **[verified]** executed by a script or test, **[played]** seen working in a real client, **[assumed]** reasoned or modelled but not observed,
**[open]** not done.

## What the pack is
A NeoForge 1.21.1 adventure modpack in the spirit of the Mushoku Tensei anime: journeys, a guild, labyrinths, dragons, and growth in
magic and the sword. Economy: ProjectE's EMC plus our own add-on **Equivalent Access**. Vanilla rules (no custom gamerules, difficulty or
hunger). **No machine mods**: they were removed on purpose, and cozy mods were rejected too.

## Decisions (kept unless evidence says otherwise)
- 46 pinned mods (`pack/mods.txt` -> `pack/mods.lock.json`, resolved through the CFWidget mirror). No third-party jar is redistributed.
- EMC is the currency. The Codex (apostrophe) replaces ProjectE's Transmutation screen on the client; ProjectE's rules are untouched.
- Spells are skills, not items: the Library teaches them directly (`mushoku spell give`), gated by Mineshoku's own rank proficiency and a
  skill tree. Tomes and treatises are not sold and have no EMC.
- Proficiency gain is left at Mineshoku's default. [played] about 17 per minute while casting an at-rank spell, Intermediate in about 2 minutes.
- Pacing target: the top of the tree within about 40 online hours; one or two Elementary spells in the first hour; harder after Saint.
- The first spell is an EMC voucher worth one Elementary spell, so the player picks the school.
- A spell can conjure an item (Ice Blade): such items never have EMC and are never quest tasks or rewards (`CONJURED_ITEMS`).

## Status
| Area | State |
|---|---|
| Mod set, lock file, ZIP (45 mods, 1 own jar) | [verified] `packwright check` / `package` |
| Quest book: 14 chapters, 172 quests, all ids validated | [verified] server loads it; validators and tests |
| Quest detection: crafting, kills, structures, advancements | [verified] loads; [played] kills/structures/crafting earlier |
| Quest detection: Interact (12 craft stations, Lootr chest), Stat (furnace) | [assumed] loads, completion never seen |
| EMC: 2,099 of 2,323 items valued, 9 residual exploit lines | [verified] ProjectE mapping run on the 45-mod set |
| Library skill tree (86 spells), prices 1.2k ... 25.6M | [played] teach, charge, locks, melded rule, Learned |
| Library row text (brief lock reason, tooltip details), chat filter, voucher first spell | [verified] tests and server; [open] not yet seen in a client |
| Codex: Exchange, Estate, Library tabs | [played] |
| Estate generators, milestones, vouchers, sigils, compass | [played] earlier sessions |
| Performance (startup, FPS, TPS, memory) | [open] never measured |
| Multiplayer and FTB Teams, existing saves, dedicated-server install | [open] |
| Add-on pinned by SHA-256, reproducible jar, both CI workflows | [verified] steps run by hand in clean copies; [open] never run on GitHub, release unpublished |
| CurseForge app import | [open] |

## Next
1. Push the `equivalent-access` branch that contains the pinned commit (`pack/addons.lock.json`), then confirm both workflows go green on GitHub. The first
   release of the add-on (its own version number) replaces the commit pin with a URL and a hash.
2. Play-test the changes since the last session (voucher first spell, brief row text, chat filter, Interact/Stat quests).
3. Replace the provisional active-income numbers (`tools/economy/data.py`, `ACTIVE_STAGES`) with measured ones, then re-read
   `python tools/economy/simulate.py` and adjust `RANK_PRICES`.
4. Measure startup time, memory, client FPS and server TPS on the isolated instances; test multiplayer and FTB Teams.
5. Decide on overlapping maps (Xaero's two mods and FTB Chunks) and Project Expansion's place in progression.
6. Check where the nine rare items without a data-driven source come from (docs/KNOWN_ISSUES.md).
7. Rank-up quests (Intermediate, Advanced) could complete themselves now that proficiency is readable.

## Open questions for the owner
- The "Packwright replacement investigation": where is it, and does it replace `packwright` for building the ZIP?
- Their measured EMC per hour in a normal session (the pacing model uses assumptions).

## Where to look
README.md (install, build), docs/ARCHITECTURE.md (how it is organised), docs/EMC_BALANCING.md (economy), docs/TEST_REPORT.md (what was run),
docs/KNOWN_ISSUES.md, docs/BETA_CHECKLIST.md, CHANGELOG.md, tools/README.md. Earlier-stage documents: docs/history/.
