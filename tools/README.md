# Tools

Everything here is run from the **repository root** (`python tools/...`), never from inside `tools/`.

| Folder | Purpose | Main entry points |
|---|---|---|
| `data/` | Inputs the generators need: the item list of the 45-mod set, structure and entity ids, spell data, ProjectE baseline. Regenerate with the dump scripts described in docs/TEST_REPORT.md. | |
| `quests/` | The quest framework: `chapters/` (one class per chapter), `model.py` (typed tasks and rewards), `snbt.py`, `validate.py`, `registry.py`, `configs.py`, `art.py`; see docs/ARCHITECTURE.md. | `python tools/quests/build.py` writes the FTB Quests files and the Equivalent Access configs, validating every id. `python tools/quests/outline.py` writes docs/QUEST_BOOK.md. `quest_theme.py` writes the quest-book theme. |
| `economy/data.py` | The pack's economy numbers (generators, EMC milestones, knowledge sets, summonable creatures, per-rank Study and spell prices) as typed dataclasses from `economy/model.py`. `economy/ladder.py` joins the prices with Mineshoku's thresholds (`mineshoku/native_rules.py`); `economy/rewards.py` turns quest rewards into income for the simulator. Edit numbers here only; `quests/build.py`, `library/` and `economy/simulate.py` read them. | `python -m unittest discover tests` checks the ladders |
| `library/` | The Library shop. | `python tools/library/make_library.py` writes `pack/overrides/config/equivalent_access/shops/library.json` (Study rows and the spell skill tree) from `data/spells.json` and `economy/ladder.py`. `library/study.py` builds the Study rows, `library/gates.py` the facts and conditions both share. |
| `economy/` | EMC generation, the exploit-checking loop, and the economy model. | `emc_gen.py` (generator), `emc_rarity.py` (rare-item prices), `bash tools/economy/emc_run.sh <name>` (one ProjectE mapping run on the test server, prints the exploit count), `python tools/economy/exploit_report.py test/server/<name>.log` (worst exploits, count-aware), `emc_iterate.sh` / `emc_converge.sh` (staged generation), `python tools/economy/simulate.py` (when an efficient idle player can afford each Library price) |
| `ui/` | Menu art, loading screens, widget reskin, cover art (Pillow). | `make_menu_scene.py`, `make_menu.py`, `make_widget_pack.py`, `make_cover.py` |
| `release/` | `addon.py`: pins the pack's own add-ons (`equivalent_access`, `steadings`) by the Git commit each is built from (`pack/addons.lock.json`, helpers in `lib/sourcepin.py`). `fetch [--key K] [--source DIR]` builds them into `cache/own`, `verify` checks the cache, `pin --key K --source DIR` / `pin --key K --commit SHA` update a pin. `packwright.json` `ownMods` lists one jar per pin. | `python tools/release/addon.py fetch` |
| `locator/` | `make_locator.py` writes the Places shop: a replacement Surveyor's Compass for every place the book hands one out for. | `python tools/locator/make_locator.py` |
| `steadings/` | What this pack asks of the Steadings mod (`landmarks.py`: the hall's id and who stands in its slots); `make_residents.py` writes `pack/overrides/config/steadings/residents.json`. | `python tools/steadings/make_residents.py` |
| `training/` | The Training shop of repeatable Summoning Sigils (prices from `economy/training.py`). | `python tools/training/make_training.py` writes `pack/overrides/config/equivalent_access/shops/training.json`. |
| `mineshoku/` | What Mineshoku itself decides (`dump_loot.py`, `dump_ranks.py` refresh the loot and rank dumps from the pinned jar, needing a JDK): `native_rules.py` (rank thresholds, saved-data paths and the fact ids that name them) and `conditions.py` (conditions over them for quests and shops). | `python -m unittest discover tests` checks them against the spell dump and the pinned build |
| `lib/` | Reusable code with no Mineshoku knowledge: `pinned.py` (download a file only if it matches its pinned hash), `registry.py` (what exists in the game, rejects stale dumps), `instance.py` (test instances), `emc_exploits.py` (reads ProjectE's exploit warnings). | |
| `testing/` | `instance.py` (CLI, see below), `run_client.sh`, window screenshot/close helpers. | See below. |

## Verifying generated files
`python tools/verify.py` regenerates quests, the Library shop and the quest outline in a scratch copy and fails if any committed generated file differs (hand edits, stale files, forgotten regeneration). `python -m unittest discover tests` runs the tooling tests. Not covered by verify: `quest_theme.py` and `ui/*` (need the cached mod jar / art tooling).

## Test instances
The pack is tested in isolated folders under `test/` (git-ignored) so it never touches your own Minecraft installs. One CLI manages them:
```
python tools/testing/instance.py guard client|server      refuses (exit 1) if that instance's java process is running
python tools/testing/instance.py sync-server              locked server mods + own jars + overrides -> test/server
python tools/testing/instance.py sync-overrides           overrides only (fast; used by the EMC loop)
python tools/testing/instance.py sync-client              mods + overrides -> test/client/mc (refuses while the client runs)
python tools/testing/instance.py run-server LOG CMDFILE   scripted console session; log in test/server/LOG.log
```
`CMDFILE` lines are `<seconds to wait> <console command>` (`#` comments allowed); the server needs about 60 s to boot, so wait at least that before the first command.
The jars come from `cache/jars` (`packwright fetch`); the add-on jar from the `ownMods` pattern in `packwright.json`. Every command refuses to touch an instance whose game is running, and nothing here ever launches or closes the client: `run_client.sh` is for scripted runs only and starts with the same guard.
The reusable code is `tools/lib/instance.py` (layout described by `InstanceLayout`); the CLI only supplies this pack's paths.

## Rules the generators enforce
- Every item id, kill entity, structure and dimension used by a quest must exist (`data/*`); the dumps must not contain ids of removed mods (`quests/registry.py`).
- Rewards must not defeat the quest they follow: `quests/reward_policy.py` fails the build on a reward item that completes a later quest and on a sigil that summons the next required kill, except the errors listed in `data/reward_ratchet.txt` (a ratchet that only shrinks). It also prints warnings (valuable items, retry sigils).
- Sigils must be whitelisted, deeds must name a real generator, compasses must name a real structure.
- Every quest task is real gameplay detection unless it is a guide page or a key-press lesson: `tests/test_chapters.py` ratchets possession tasks and manual checkboxes so they cannot grow unnoticed.
- Quest ids keep the top bit clear (FTB Quests cannot target larger ids from a command).
