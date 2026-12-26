# Tools

Set up once (PY-001, versions are pinned in `pyproject.toml`):

```
python -m venv .venv
.venv/Scripts/python -m pip install --group dev
```

Check the code with `.venv/Scripts/ruff format tools tests`, `.venv/Scripts/ruff check tools tests` and `.venv/Scripts/mypy`.

Everything here runs as a module from the **repository root** (`python -m tools...`). Data dumps are in `data/`.

| Folder | Purpose | Main entry points |
|---|---|---|
| `features/progression/` | The quest book: `chapters/` (one class per chapter), `model.py`, `validate.py`, `reward_policy.py`, `configs.py`, `art.py`; see docs/ARCHITECTURE.md. | `python -m tools.features.progression.build` writes the FTB Quests files and the Equivalent Access configs, validating every id. `...progression.outline` writes docs/QUEST_BOOK.md. `...progression.quest_theme` writes the quest-book theme. |
| `features/economy/` | The pack's numbers (`data.py`, typed by `model.py`), price ladders, rewards, the simulator, EMC generation and its exploit loop. Edit numbers here only. | `python -m tools.features.economy.simulate`, `bash tools/features/economy/emc_run.sh <name>`, `python -m tools.features.economy.exploit_report test/server/<name>.log`, `emc_iterate.sh` / `emc_converge.sh` |
| `features/places/` | The Training Hall's residents and the Places shop. | `python -m tools.features.places.make_residents`, `...places.make_locator` |
| `features/shops/` | The Library (Study rows, spell tree) and the Training shop. | `python -m tools.features.shops.make_library`, `...shops.make_training` |
| `features/interface/` | Menu art, loading screens, widget reskin, cover (Pillow). | `make_menu_scene`, `make_menu`, `make_widget_pack`, `make_cover` |
| `integrations/mushoku_tensei/` | What Mineshoku decides: rank thresholds, saved-data paths, loot and rank dumps (needs a JDK). | `dump_loot`, `dump_ranks` |
| `integrations/ftbquests/` | The SNBT writer and quest commands. | |
| `integrations/equivalent_access/` | Equivalent Access's items, conditions, shop files and config files. A change in the mod's formats lands here. | |
| `integrations/steadings/` | Steadings' residents file. | |
| `integrations/projecte/` | Writes `custom_emc.json` and reads ProjectE's exploit warnings. | |
| `shared/` | `registry.py` (what exists in the game, rejects stale dumps), `ids.py`, `instances/` (test instances). | See below. |
| `core/constants/` | Repository paths. | |
| `checks/` | `verify.py` (generated files are current) and `check_release.py` (a release takes every mod from CurseForge). | `python -m tools.checks.verify`, `python -m tools.checks.check_release` |

## Verifying generated files
`python -m tools.checks.verify` regenerates quests, the Library shop and the quest outline in a scratch copy and fails if any committed generated file differs (hand edits, stale files, forgotten regeneration). `python -m unittest discover -s tests -t .` runs the tooling tests. Not covered by verify: `quest_theme.py` and `features/interface/` (need the cached mod jar / art tooling).

## Test instances
The pack is tested in isolated folders under `test/` (git-ignored) so it never touches your own Minecraft installs. One CLI manages them:
```
python -m packwright.features.testing.cli guard client|server      refuses (exit 1) if that instance's java process is running
python -m packwright.features.testing.cli sync-server              locked server mods + own jars + overrides -> test/server
python -m packwright.features.testing.cli sync-overrides           overrides only (fast; used by the EMC loop)
python -m packwright.features.testing.cli sync-client              mods + overrides -> test/client/mc (refuses while the client runs)
python -m packwright.features.testing.cli run-server LOG CMDFILE   scripted console session; log in test/server/LOG.log
```
`CMDFILE` lines are `<seconds to wait> <console command>` (`#` comments allowed); the server needs about 60 s to boot, so wait at least that before the first command.
The jars come from `cache/jars` (`packwright fetch`); a jar of our own that is not on CurseForge yet from the `ownMods` pattern in `packwright.json`. Every command refuses to touch an instance whose game is running, and nothing here ever launches or closes the client: `run_client.sh` is for scripted runs only and starts with the same guard.
The reusable code is `packwright/features/testing/instance.py` (layout described by `InstanceLayout`); the CLI only supplies this pack's paths.

## Rules the generators enforce
- Every item id, kill entity, structure and dimension used by a quest must exist (`data/*`); the dumps must not contain ids of removed mods (`quests/registry.py`).
- Rewards must not defeat the quest they follow: `quests/reward_policy.py` fails the build on a reward item that completes a later quest and on a sigil that summons the next required kill, except the errors listed in `data/reward_ratchet.txt` (a ratchet that only shrinks). It also prints warnings (valuable items, retry sigils).
- Sigils must be whitelisted, deeds must name a real generator, compasses must name a real structure.
- Every quest task is real gameplay detection unless it is a guide page or a key-press lesson: `tests/test_chapters.py` ratchets possession tasks and manual checkboxes so they cannot grow unnoticed.
- Quest ids keep the top bit clear (FTB Quests cannot target larger ids from a command).

`tests/` mirrors `tools/`. Checks that read the whole pack, not one module, are in `tests/content/`.
