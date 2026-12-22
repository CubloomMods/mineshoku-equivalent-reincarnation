# Tools

Everything here is run from the **repository root** (`python tools/...`), never from inside `tools/`.

| Folder | Purpose | Main entry points |
|---|---|---|
| `data/` | Inputs the generators need: the item list of the 45-mod set, structure and entity ids, spell data, ProjectE baseline. Regenerate with the dump scripts described in docs/TEST_REPORT.md. | |
| `quests/` | The quest framework: `chapters/` (one class per chapter), `model.py` (typed tasks and rewards), `snbt.py`, `validate.py`, `registry.py`, `configs.py`, `art.py`; see docs/ARCHITECTURE.md. | `python tools/quests/build.py` writes the FTB Quests files and the Equivalent Access configs, validating every id. `python tools/quests/outline.py` writes docs/QUEST_BOOK.md. `quest_theme.py` writes the quest-book theme. |
| `economy/data.py` | The pack's economy numbers (generators, EMC milestones, knowledge sets, summonable creatures, Library prices) as typed dataclasses from `economy/model.py`. Edit numbers here only; `quests/build.py` and `library/make_library.py` read them. | `python -m unittest discover tests` checks the ladders |
| `library/` | The Library shop. | `python tools/library/make_library.py` writes `pack/overrides/config/equivalent_access/shops/library.json` from `data/spells.json`. |
| `economy/` | EMC generation and the exploit-checking loop (needs the test server and downloaded jars). | `emc_gen.py` (generator), `emc_rarity.py` (rare-item prices), `bash tools/economy/emc_iterate.sh` then `bash tools/economy/emc_converge.sh cache/pass2_emc.json`. |
| `ui/` | Menu art, loading screens, widget reskin, cover art (Pillow). | `make_menu_scene.py`, `make_menu.py`, `make_widget_pack.py`, `make_cover.py` |
| `testing/` | The isolated test instances. `sync_*.py` install mods, `run_server.sh` runs a console session, `shot_window.py` takes window screenshots. | See below. |

## Verifying generated files
`python tools/verify.py` regenerates quests, the Library shop and the quest outline in a scratch copy and fails if any committed generated file differs (hand edits, stale files, forgotten regeneration). `python -m unittest discover tests` runs the tooling tests. Not covered by verify: `quest_theme.py` and `ui/*` (need the cached mod jar / art tooling).

## Test instances
The pack is tested in isolated folders under `test/` (git-ignored) so it never touches your own Minecraft installs.
1. `packwright fetch` downloads the locked jars into `cache/jars` (local testing only).
2. Build the add-on (`../equivalent-access`), then `python tools/testing/sync_server.py` / `sync_client.py`.
3. `bash tools/testing/run_server.sh <log> <cmdfile>`: cmdfile lines are `<seconds> <console command>`; the server needs 40-60 s to boot.

**Never run `sync_client.py` while the test client is running.**

## Rules the generators enforce
- Every item id, kill entity, structure and dimension used by a quest must exist (`data/*`).
- Sigils must be whitelisted, deeds must name a real generator, compasses must name a real structure.
- Quest ids keep the top bit clear (FTB Quests cannot target larger ids from a command).
